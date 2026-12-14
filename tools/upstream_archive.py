#!/usr/bin/env python3
"""Private, append-only upstream Git archive. No checkout, push, LFS or submodule fetch."""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import uuid

SOURCES = {
    "r01": ("https://github.com/hasso5703/alzeo.git", (
        "d4d82c196e378133670f1c8825537845974c0ce5",
        "56c3b64d7d5c8728bbc2ee8361f7553fef3658d4")),
    "r02": ("https://github.com/TheAwaken1/Spark-Studio.git", (
        "6062680394b43e487a175c55c877350929fad2b6",)),
    "r03": ("https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama.git", (
        "eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd",)),
}
SHA = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
TIMEOUT = 900


def git(path: Path | None, *args: str, local: bool = False) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1",
               GIT_NO_REPLACE_OBJECTS="1")
    cmd = ["git", "-c", "gc.auto=0", "-c", "maintenance.auto=false",
           "-c", "core.hooksPath=/dev/null", "-c", "protocol.allow=never",
           "-c", "protocol.https.allow=always"]
    if local:
        cmd += ["-c", "protocol.file.allow=always"]
    if path is not None:
        cmd += ["-C", str(path)]
    result = subprocess.run(cmd + list(args), env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            timeout=TIMEOUT, check=False)
    if result.returncode:
        raise RuntimeError(f"git {args[0]} rc={result.returncode}: {result.stderr.strip()[-500:]}")
    return result.stdout


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def refs(repo: Path) -> dict[str, str]:
    return {ref: sha for sha, ref in (line.split(" ", 1) for line in git(
        repo, "for-each-ref", "--format=%(objectname) %(refname)").splitlines())}


def preserve(repo: Path, repo_id: str, sha: str) -> str:
    if not SHA.fullmatch(sha):
        raise ValueError("Invalid Git object ID")
    target = f"refs/archive/{repo_id}/{sha}"
    current = refs(repo).get(target)
    if current is not None and current != sha:
        raise RuntimeError("Immutable archive ref mismatch")
    if current is None:
        git(repo, "update-ref", target, sha, "0" * len(sha))
    return target


def remote_refs(url: str, *, local: bool = False) -> tuple[str, dict[str, str]]:
    head = ""
    advertised = {}
    for line in git(None, "ls-remote", "--symref", url, "HEAD", "refs/heads/*",
                    "refs/tags/*", local=local).splitlines():
        sha, ref = line.split("\t", 1)
        if not SHA.fullmatch(sha):
            continue
        if ref == "HEAD":
            head = sha
        elif ref.startswith(("refs/heads/", "refs/tags/")) and not ref.endswith("^{}"):
            advertised["refs/upstream/" + ref.removeprefix("refs/")] = sha
    if not head or not advertised:
        raise RuntimeError("Upstream HEAD/refs not available")
    return head, advertised


def write_json(path: Path, data: dict) -> None:
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")


def destination(path: Path) -> Path:
    path = path.expanduser().resolve()
    if any((parent / ".git").exists() or
           ((parent / "AGENTS.md").is_file() and (parent / "docs" / "spark-ai-platform").is_dir())
           for parent in (path, *path.parents)):
        raise RuntimeError("Archive destination must be outside a development repository")
    return path


def private_dir(path: Path) -> Path:
    path = path.expanduser().resolve()
    path.mkdir(parents=True, mode=0o700, exist_ok=True)
    if path.stat().st_uid != os.getuid() or path.stat().st_mode & 0o077:
        raise RuntimeError(f"Directory must be owned by you and private (chmod 700): {path}")
    return path


def capture(repo_id: str, url: str, pins: tuple[str, ...], root: Path,
            bundle_root: Path, *, restore: bool = False,
            permission_hash: str | None = None, local: bool = False) -> dict:
    """Capture advertised branches/tags + exact pins, retaining earlier ref objects."""
    folder = private_dir(root / repo_id)
    repo = folder / "mirror.git"
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    output = private_dir(bundle_root / repo_id) / stamp
    output.mkdir(mode=0o700)
    result = {"repo_id": repo_id, "url": url, "capture_utc": stamp,
              "scope": "advertised heads/tags and pinned commits; Git objects only",
              "status": "BLOCKED", "restore": "NOT_RUN", "permission_sha256": permission_hash,
              "lfs_payloads": "NOT_RUN", "submodule_repositories": "NOT_RUN",
              "pin_results": {}, "mirror": str(repo)}
    with (folder / "capture.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            identity = folder / "identity.json"
            if not identity.exists():
                if repo.exists():
                    raise RuntimeError("Unregistered existing repository")
                git(None, "init", "--bare", str(repo))
                write_json(identity, {"repo_id": repo_id, "url": url})
            if json.loads(identity.read_text()) != {"repo_id": repo_id, "url": url}:
                raise RuntimeError("Archive identity mismatch")
            if repo.is_symlink() or git(repo, "rev-parse", "--is-bare-repository").strip() != "true":
                raise RuntimeError("Expected a private bare repository")
            if ((repo / "objects/info/alternates").exists() or
                (repo / "objects/info/http-alternates").exists() or
                any((repo / "objects/pack").glob("*.promisor"))):
                raise RuntimeError("External/partial Git object store not accepted")
            # Archive old refs before tracking refs can move. Never prune.
            for ref, sha in refs(repo).items():
                if ref.startswith("refs/upstream/"):
                    preserve(repo, repo_id, sha)
                elif ref.startswith("refs/archive/") and ref != f"refs/archive/{repo_id}/{sha}":
                    raise RuntimeError("Archive namespace/identity mismatch")
            head, advertised = remote_refs(url, local=local)
            result.update(observed_head=head, observed_refs=advertised)
            git(repo, "fetch", "--atomic", "--no-tags", "--no-recurse-submodules", url,
                "+refs/heads/*:refs/upstream/heads/*", "+refs/tags/*:refs/upstream/tags/*", local=local)
            actual = refs(repo)
            for ref, sha in actual.items():
                if ref.startswith("refs/upstream/"):
                    preserve(repo, repo_id, sha)
            if any(actual.get(ref) != sha for ref, sha in advertised.items()):
                raise RuntimeError("Upstream refs changed during capture; preserved fetched refs, retry with new observation")
            missing = []
            for sha in dict.fromkeys((*pins, head)):
                try:
                    try:
                        git(repo, "cat-file", "-e", sha + "^{commit}")
                    except RuntimeError:
                        git(repo, "fetch", "--no-tags", "--no-recurse-submodules", url, sha, local=local)
                    if git(repo, "rev-parse", sha + "^{commit}").strip() != sha:
                        raise RuntimeError("Not exact commit")
                    protected = preserve(repo, repo_id, sha)
                    tree = git(repo, "rev-parse", sha + "^{tree}").strip()
                    inventory = output / (sha + "-tree.txt")
                    inventory.write_text(git(repo, "ls-tree", "-r", "-t", "--full-tree", sha), encoding="utf-8")
                    result["pin_results"][sha] = {"ref": protected, "tree": tree,
                                                  "inventory": inventory.name,
                                                  "inventory_sha256": digest(inventory),
                                                  "tree_entries": len(inventory.read_text().splitlines())}
                except (RuntimeError, subprocess.TimeoutExpired) as exc:
                    missing.append(sha)
                    result["pin_results"][sha] = {"status": "BLOCKED", "reason": str(exc)}
            if (git(repo, "rev-parse", "--is-shallow-repository").strip() != "false" or
                any((repo / "objects/pack").glob("*.promisor"))):
                raise RuntimeError("Shallow/partial archive not accepted")
            git(repo, "fsck", "--full")
            result["fsck"] = "PASS"
            expected = refs(repo)
            result["retained_refs"] = expected
            result["bundle_on_distinct_device"] = repo.stat().st_dev != output.stat().st_dev
            bundle = output / "source.bundle"
            git(repo, "bundle", "create", str(bundle), "--all")
            listed = {ref: sha for sha, ref in (line.split(" ", 1) for line in git(
                repo, "bundle", "list-heads", str(bundle)).splitlines())}
            if any(listed.get(ref) != sha for ref, sha in expected.items()):
                raise RuntimeError("Bundle refs mismatch")
            # Verify in an empty repo, so a missing prerequisite cannot be hidden.
            with tempfile.TemporaryDirectory(prefix="verify-", dir=output) as tmp:
                empty = Path(tmp) / "verify.git"
                git(None, "init", "--bare", str(empty))
                git(empty, "bundle", "verify", str(bundle))
                result["bundle_verify"] = "PASS"
                result.update(bundle=str(bundle), bundle_sha256=digest(bundle), bundle_bytes=bundle.stat().st_size)
                if restore:
                    git(empty, "fetch", "--no-tags", "--no-recurse-submodules", str(bundle),
                        "refs/*:refs/*", local=True)
                    if refs(empty) != expected:
                        raise RuntimeError("Offline restored refs mismatch")
                    git(empty, "fsck", "--full")
                    result["restore"] = "PASS"
            result.update(ref_count=len(expected),
                          status="PARTIAL" if missing else ("RESTORE_VERIFIED" if restore else "ARCHIVE_VERIFIED"))
        except (RuntimeError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
            result["reason"] = str(exc)
        finally:
            write_json(output / "manifest.json", result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Private archive directory outside the development repository")
    parser.add_argument("--bundle-root", type=Path, help="Private backup directory, preferably on an independent disk")
    parser.add_argument("--repo", choices=SOURCES, action="append", help="Repeat; default all three")
    parser.add_argument("--confirm-private-storage-and-rights", action="store_true", required=True,
                        help="Confirm authority and rights for private source/history preservation at the chosen location")
    parser.add_argument("--r03-permission-file", type=Path, help="Locally retained author permission, scope checked by operator; only hash recorded")
    parser.add_argument("--restore-check", action="store_true", help="Optional isolated offline fetch/fsck; no checkout or product execution")
    args = parser.parse_args()
    os.umask(0o077)
    try:
        root = private_dir(destination(args.root))
        bundle_path = destination(args.bundle_root or root / "bundles")
        if any(root / repo_id in (bundle_path, *bundle_path.parents) for repo_id in SOURCES):
            parser.error("bundle directory must be separate from mirror directories")
        bundles = private_dir(bundle_path)
    except (OSError, RuntimeError) as exc:
        parser.error(str(exc))
    failed = False
    summary = {}
    for repo_id in dict.fromkeys(args.repo or SOURCES):
        proof = None
        if repo_id == "r03":
            if not args.r03_permission_file or not args.r03_permission_file.is_file() or not args.r03_permission_file.stat().st_size:
                print("r03 BLOCKED: local author permission/scope evidence required", file=sys.stderr)
                summary[repo_id] = {"status": "BLOCKED", "reason": "Missing local permission/scope evidence"}
                failed = True
                continue
            proof = digest(args.r03_permission_file)
        try:
            result = capture(repo_id, *SOURCES[repo_id], root, bundles,
                             restore=args.restore_check, permission_hash=proof)
            summary[repo_id] = {"status": result["status"], "bundle": result.get("bundle"),
                                "reason": result.get("reason"), "restore": result["restore"]}
            print(repo_id, json.dumps(summary[repo_id], ensure_ascii=False))
            failed |= result["status"] not in ("ARCHIVE_VERIFIED", "RESTORE_VERIFIED")
        except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as exc:
            print(f"{repo_id} BLOCKED: {exc}", file=sys.stderr)
            summary[repo_id] = {"status": "BLOCKED", "reason": str(exc)}
            failed = True
    write_json(root / ("run-" + uuid.uuid4().hex + ".json"), summary)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
