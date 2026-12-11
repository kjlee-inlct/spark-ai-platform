"""P0.2 read-only Git history evidence on an isolated checkout."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

BASELINE = "d4d82c196e378133670f1c8825537845974c0ce5"
ORIGIN = "https://github.com/kjlee-inlct/spark-ai-platform.git"
UPSTREAM = "https://github.com/hasso5703/alzeo.git"


def command(root, *args):
    try:
        p = subprocess.run(["git", *args], cwd=root, text=True,
                           capture_output=True, timeout=180, check=False)
        return {"command": ["git", *args], "rc": p.returncode,
                "stdout": p.stdout, "stderr": p.stderr}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"command": ["git", *args], "rc": None, "error": str(exc)}


def refs(result):
    if result["rc"] != 0:
        return None
    out = {}
    for line in result["stdout"].splitlines():
        oid, ref = line.split("\t", 1)
        if ref in out:
            raise ValueError("duplicate remote ref: " + ref)
        out[ref] = oid
    return out


def compare(origin, upstream):
    if origin is None or upstream is None:
        return {"status": "BLOCKED"}
    return {
        "status": "OBSERVED_CURRENT_REFS",
        "upstream_heads": sum(k.startswith("refs/heads/") for k in upstream),
        "upstream_tag_refs": sum(k.startswith("refs/tags/") for k in upstream),
        "missing": sorted(upstream.keys() - origin.keys()),
        "different": sorted(k for k in upstream.keys() & origin.keys()
                            if upstream[k] != origin[k]),
        "matched": sorted(k for k in upstream.keys() & origin.keys()
                          if upstream[k] == origin[k]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--remote", action="store_true",
                        help="read public origin/upstream refs without fetching")
    args = parser.parse_args()
    root = args.repo
    evidence = {"scope": "isolated checkout, not server object certification",
                "migration_manifest": "NOT_AVAILABLE"}
    for label, argv in (
        ("shallow", ("rev-parse", "--is-shallow-repository")),
        ("baseline", ("cat-file", "-t", BASELINE)),
        ("ancestry", ("merge-base", "--is-ancestor", BASELINE, "HEAD")),
        ("fsck", ("fsck", "--full")),
        ("lfs_version", ("lfs", "version")),
    ):
        evidence[label] = command(root, *argv)
    # LFS lists pointers across locally available refs, without downloading weights.
    if evidence["lfs_version"]["rc"] == 0:
        evidence["lfs_pointers"] = command(root, "lfs", "ls-files", "--all", "--long")
    else:
        evidence["lfs_pointers"] = {"rc": None, "status": "BLOCKED"}
    evidence["lfs_objects"] = "NOT_RUN"
    if args.remote:
        for name, url in (("origin", ORIGIN), ("upstream", UPSTREAM)):
            evidence[name] = command(root, "ls-remote", "--heads", "--tags", url)
        evidence["ref_comparison"] = compare(refs(evidence["origin"]),
                                             refs(evidence["upstream"]))
    print(json.dumps(evidence, ensure_ascii=False, indent=2))
    # Audit evidence is not a full parity certificate.
    return 0 if all(evidence[k]["rc"] == 0 for k in
                    ("shallow", "baseline", "ancestry", "fsck")) and (
                    evidence["shallow"]["stdout"].strip() == "false") else 1


if __name__ == "__main__":
    sys.exit(main())
