#!/usr/bin/env python3
"""Library's Delete of a whole repository (registry.repo_deletion_plan, apply_repo_deletion), on a Hugging Face cache
of the test's own: each real file counted and removed once; a blob of the cache's shared store (hub/blobs/<xx>/<sha>,
whose .refs names the repository blobs that link to it) removed only when every repository it serves goes; the part
another lane reads kept whole (MiniMax-H3's text_encoder/, which MiniMax-H3-Image loads: the disk cleanup of
2026-11-16 kept it by hand); a link out of the cache removed, never what it points at (the engram table of the same
cleanup was a link into a study folder); a repository a download writes to now left alone."""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
import registry as rg  # noqa: E402

REV = "a" * 40


def write(p: Path, data: bytes):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def link(src: Path, target: Path):
    src.parent.mkdir(parents=True, exist_ok=True)
    os.symlink(os.path.relpath(target, src.parent), src)


def blocks(*paths):
    """The bytes of files as the disks line counts them: st_blocks * 512."""
    return sum(os.stat(p).st_blocks * 512 for p in paths)


class Cache:
    """A hub folder: repositories whose files are their own blobs, or blobs of the shared store."""

    def __init__(self, root: Path):
        self.hub = root / "hub"
        self.hub.mkdir(parents=True)

    def repo(self, name, files, shared=None, rev=REV):
        """files: {snapshot path: bytes}, each its own blob; shared: {snapshot path: sha}, a repository blob that
        links to the shared store's blob of that sha (created by store())."""
        repo = self.hub / f"models--o--{name}"
        snap = repo / "snapshots" / rev
        for i, (rel, data) in enumerate(sorted(files.items())):
            blob = repo / "blobs" / f"{name}{i:03d}"
            write(blob, data)
            link(snap / rel, blob)
        for rel, sha in sorted((shared or {}).items()):
            blob = repo / "blobs" / sha
            if not blob.is_symlink():
                link(blob, self.hub / "blobs" / sha[:2] / sha)
            link(snap / rel, blob)
        (repo / "refs").mkdir(parents=True, exist_ok=True)
        (repo / "refs" / "main").write_text(rev)
        return repo

    def store(self, sha, data, owners):
        b = self.hub / "blobs" / sha[:2] / sha
        write(b, data)
        Path(str(b) + ".refs").write_text("".join(f"models--o--{o}/blobs/{sha}\n" for o in owners))
        Path(str(b) + ".lock").write_text("")
        return b


class DeleteRepo(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="registry-delete-repo-"))
        self.addCleanup(__import__("shutil").rmtree, self.root, True)
        self.c = Cache(self.root)

    def test_whole_repository_and_its_lock_folder(self):
        repo = self.c.repo("m", {"config.json": b"{}", "model.safetensors": b"x" * 1000})
        (self.c.hub / ".locks" / repo.name).mkdir(parents=True)
        plan = rg.repo_deletion_plan(repo)
        self.assertTrue(plan["whole"])
        want = blocks(*(repo / "blobs").iterdir())
        self.assertEqual(plan["bytes"], want)
        self.assertEqual(rg.apply_repo_deletion(plan), want)
        self.assertFalse(repo.exists())
        self.assertFalse((self.c.hub / ".locks" / repo.name).exists())

    def test_a_repository_linked_from_another_disk_goes_with_its_link(self):
        far = Cache(self.root / "interne").repo("h3", {"te.bin": b"z" * 64})
        link = self.c.hub / far.name
        os.symlink(far, link)
        plan = rg.repo_deletion_plan(link)
        self.assertEqual((plan["whole"], plan["bytes"]), (True, blocks(far / "blobs" / "h3000")))
        rg.apply_repo_deletion(plan)
        self.assertFalse(os.path.lexists(link))
        self.assertFalse(far.exists())
        self.assertTrue((self.root / "interne" / "hub").is_dir(), "only the repository goes, not its cache")

    def test_shared_blob_goes_only_with_its_last_repository(self):
        sha, other = "b" * 64, "c" * 64
        alone = self.c.store(sha, b"y" * 500, ["m"])
        both = self.c.store(other, b"z" * 300, ["m", "n"])
        repo = self.c.repo("m", {"config.json": b"{}"}, {"a.safetensors": sha, "b.safetensors": other})
        keeper = self.c.repo("n", {"config.json": b"{}"}, {"b.safetensors": other})
        plan = rg.repo_deletion_plan(repo)
        # its own blob, and the shared blob it alone uses; never the one repository n still links to
        self.assertEqual(plan["bytes"], blocks(repo / "blobs" / "m000", alone))
        self.assertEqual(plan["shared"], [os.path.realpath(alone)])
        rg.apply_repo_deletion(plan)
        for f in (alone, Path(str(alone) + ".refs"), Path(str(alone) + ".lock")):
            self.assertFalse(f.exists(), f)
        self.assertEqual((keeper / "snapshots" / REV / "b.safetensors").read_bytes(), b"z" * 300)
        # and n's blob no longer names m in its .refs
        self.assertEqual(Path(str(both) + ".refs").read_text(), f"models--o--n/blobs/{other}\n")

    def test_shared_blob_without_owners_said_is_kept(self):
        sha = "d" * 64
        b = self.c.store(sha, b"w" * 100, [])
        Path(str(b) + ".refs").write_text("")
        repo = self.c.repo("m", {}, {"w.safetensors": sha})
        plan = rg.repo_deletion_plan(repo)
        self.assertEqual((plan["bytes"], plan["shared"]), (0, []))
        rg.apply_repo_deletion(plan)
        self.assertTrue(b.exists())

    def test_shared_sidecar_missing_visible_owner_is_not_reclaimable(self):
        sha = "b" * 64
        b = self.c.store(sha, b"x" * 100, ["m"])
        repo = self.c.repo("m", {}, {"a.safetensors": sha})
        self.c.repo("n", {}, {"a.safetensors": sha})
        plan = rg.repo_deletion_plan(repo)
        self.assertEqual((plan["bytes"], plan["shared"], plan["refs_rewrite"]), (0, [], {}))
        self.assertTrue(b.exists())

    def test_direct_snapshot_shared_alias_is_not_reclaimable(self):
        sha = "b" * 64
        b = self.c.store(sha, b"x" * 100, ["m"])
        repo = self.c.repo("m", {}, {"a.safetensors": sha})
        other = self.c.repo("n", {"config.json": b"{}"})
        link(other / "snapshots" / REV / "direct.safetensors", b)
        plan = rg.repo_deletion_plan(repo)
        self.assertEqual((plan["bytes"], plan["shared"], plan["refs_rewrite"]), (0, [], {}))

    def test_symlink_sidecar_is_preserved(self):
        sha = "b" * 64
        blob = self.c.store(sha, b"x", ["m"])
        repo = self.c.repo("m", {}, {"a.safetensors": sha})
        refs = Path(str(blob) + ".refs")
        original = refs.with_suffix(".outside")
        refs.rename(original)
        refs.symlink_to(original)
        plan = rg.repo_deletion_plan(repo)
        self.assertEqual((plan["shared"], plan["refs_rewrite"]), ([], {}))

    def test_unknown_direct_plan_and_hub_allocation(self):
        from unittest.mock import patch
        repo = self.c.repo("m", {"w.safetensors": b"x"})
        original = Path.iterdir
        def denied(path):
            if path == repo / "blobs":
                raise PermissionError("fixture")
            return original(path)
        with patch.object(Path, "iterdir", denied):
            self.assertIn("refused", rg.repo_deletion_plan(repo))
            errors = []
            self.assertEqual(rg.hub_bytes(self.c.hub, errors=errors), {})
            self.assertTrue(errors)

    def test_hardlink_does_not_claim_reclaim_credit(self):
        repo = self.c.repo("m", {"w.safetensors": b"x"})
        blob = next((repo / "blobs").iterdir())
        os.link(blob, self.root / "external")
        self.assertEqual(rg.repo_deletion_plan(repo)["bytes"], 0)

    def test_part_another_lane_reads_is_kept_whole(self):
        files = {f"text_encoder/model-{i}.safetensors": bytes([i]) * 100 for i in range(3)}
        files.update({f"transformer/model-{i}.safetensors": bytes([10 + i]) * 1000 for i in range(4)})
        files["model_index.json"] = b"{}"
        repo = self.c.repo("h3", files)
        plan = rg.repo_deletion_plan(repo, keep=["text_encoder/*"])
        self.assertFalse(plan["whole"])
        snap = repo / "snapshots" / REV
        kept = [os.path.realpath(p) for p in snap.rglob("*") if p.is_symlink()
                and "text_encoder" in str(p.relative_to(snap))]
        gone = [os.path.realpath(p) for p in snap.rglob("*") if p.is_symlink()
                and "text_encoder" not in str(p.relative_to(snap))]
        self.assertEqual((plan["bytes"], plan["kept_bytes"]), (blocks(*gone), blocks(*kept)))
        rg.apply_repo_deletion(plan)
        snap = repo / "snapshots" / REV
        self.assertEqual(sorted(str(p.relative_to(snap)) for p in snap.rglob("*") if p.is_symlink()),
                         [f"text_encoder/model-{i}.safetensors" for i in range(3)])
        self.assertTrue(all(p.exists() for p in snap.rglob("*")), "a kept link broken")
        self.assertEqual(len(list((repo / "blobs").iterdir())), 3)
        self.assertFalse((snap / "transformer").exists())

    def test_the_snapshots_real_files_the_deletion_removes_are_counted(self):
        # a config an installer rewrote is a real file in the snapshot, and the original it kept as .pre-yarn
        # another: the deletion removes them too, and the plan counts their bytes in blocks, as the disks line
        # (hub_bytes) counts them, shown in the same view (revue of v1.51.0, 2026-11-19)
        repo = self.c.repo("m", {"model.safetensors": b"x" * 1000})
        snap = repo / "snapshots" / REV
        write(snap / "config.json", b'{"rope": "yarn"}')
        write(snap / "config.json.pre-yarn", b'{"rope": null}')
        plan = rg.repo_deletion_plan(repo)
        want = blocks(repo / "blobs" / "m000", snap / "config.json", snap / "config.json.pre-yarn")
        self.assertEqual(plan["bytes"], want, plan)
        self.assertEqual(rg.apply_repo_deletion(plan), want)
        self.assertFalse(repo.exists())
        # in a kept part: its real files are counted as kept, in blocks too
        repo = self.c.repo("h3", {"text_encoder/config.json": b'{"k": 1}', "model.safetensors": b"y" * 100})
        snap = repo / "snapshots" / REV
        write(snap / "text_encoder" / "config.json.rewritten", b'{"k": 2}')
        plan = rg.repo_deletion_plan(repo, keep=["text_encoder/*"])
        kept = [os.path.realpath(p) for p in snap.rglob("*") if p.is_symlink()
                and "text_encoder" in str(p.relative_to(snap))]
        gone = [os.path.realpath(p) for p in snap.rglob("*") if p.is_symlink()
                and "text_encoder" not in str(p.relative_to(snap))]
        self.assertEqual(plan["kept_bytes"], blocks(*kept, snap / "text_encoder" / "config.json.rewritten"), plan)
        self.assertEqual(plan["bytes"], blocks(*gone), plan)
        rg.apply_repo_deletion(plan)
        self.assertTrue((snap / "text_encoder" / "config.json.rewritten").exists())
        self.assertFalse((snap / "model.safetensors").exists())

    def test_link_out_of_the_cache_goes_alone(self):
        outside = self.root / "etudes" / "table.gguf"
        write(outside, b"t" * 700)
        repo = self.c.repo("g", {"config.json": b"{}"})
        link(repo / "snapshots" / REV / "engram" / "table.gguf", outside)
        # and a blob of the repository itself that links out of the cache: counted nowhere, its file kept
        link(repo / "blobs" / ("f" * 64), outside)
        link(repo / "snapshots" / REV / "big.gguf", repo / "blobs" / ("f" * 64))
        plan = rg.repo_deletion_plan(repo)
        self.assertEqual(plan["bytes"], blocks(repo / "blobs" / "g000"))   # the link out of the cache frees nothing
        rg.apply_repo_deletion(plan)
        self.assertEqual(outside.read_bytes(), b"t" * 700)

    def test_a_folder_this_user_may_not_change_refuses_before_anything_goes(self):
        repo = self.c.repo("m", {"config.json": b"{}", "sub/w.bin": b"w" * 10})
        locked = repo / "snapshots" / REV / "sub"
        os.chmod(locked, 0o555)
        self.addCleanup(os.chmod, locked, 0o755)
        if os.access(locked, os.W_OK):
            self.skipTest("run as root: every folder is writable")
        plan = rg.repo_deletion_plan(repo)
        self.assertIn("may not change", plan.get("refused", ""), plan)
        self.assertTrue((locked / "w.bin").exists())

    def test_the_cache_folder_of_a_linked_repository_must_be_writable_too(self):
        far = Cache(self.root / "interne").repo("h3", {"te.bin": b"z" * 64})
        link = self.c.hub / far.name
        os.symlink(far, link)
        os.chmod(self.c.hub, 0o555)
        self.addCleanup(os.chmod, self.c.hub, 0o755)
        if os.access(self.c.hub, os.W_OK):
            self.skipTest("run as root: every folder is writable")
        self.assertIn("may not change", rg.repo_deletion_plan(link).get("refused", ""))
        self.assertTrue((far / "blobs").is_dir(), "nothing went")

    def test_a_download_in_progress_is_refused(self):
        repo = self.c.repo("m", {"config.json": b"{}"})
        part = repo / "blobs" / ("e" * 64 + ".incomplete")
        part.write_bytes(b"p")
        self.assertIn("refused", rg.repo_deletion_plan(repo))
        old = time.time() - rg.ACTIVE_S - 60
        os.utime(part, (old, old))
        self.assertEqual(rg.repo_deletion_plan(repo)["bytes"], blocks(repo / "blobs" / "m000", part))   # the interrupted download's file goes too

    def test_not_a_repository(self):
        (self.c.hub / "blobs").mkdir(exist_ok=True)
        self.assertIn("refused", rg.repo_deletion_plan(self.c.hub / "blobs"))
        self.assertIn("refused", rg.repo_deletion_plan(self.c.hub / "models--o--absent"))

    def test_mount_of_names_a_mount(self):
        self.assertTrue(os.path.ismount(rg.mount_of(self.root)))



class UpstreamVerdict(unittest.TestCase):
    """What deleting a cached revision loses, read against the Hub's file list for that revision (blob ids, LFS
    sha256): the check verif_hf.py made by hand for the disk cleanup of 2026-11-16, its traps included."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="registry-upstream-"))
        self.addCleanup(__import__("shutil").rmtree, self.root, True)
        self.snap = self.root / "models--o--m" / "snapshots" / REV
        self.blobs = self.root / "models--o--m" / "blobs"

    def linked(self, rel, data, name=None):
        git, sha = self.hashes(data)
        blob = self.blobs / (name or sha)
        write(blob, data)
        link(self.snap / rel, blob)
        return git, sha

    def written(self, rel, data):
        write(self.snap / rel, data)

    @staticmethod
    def hashes(data):
        import hashlib
        return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest(), hashlib.sha256(data).hexdigest()

    def sib(self, rel, data, lfs=True):
        git, sha = self.hashes(data)
        return {"rfilename": rel, "blobId": git, "size": len(data),
                **({"lfs": {"sha256": sha, "size": len(data)}} if lfs else {})}

    def test_identical_by_name_and_by_content(self):
        w, c = b"w" * 50, b'{"a": 1}'
        self.linked("model.safetensors", w)
        # a small file a tool cached under its sha256 rather than its git id: the same once its content is hashed
        self.linked("config.json", c)
        v = rg.upstream_verdict(self.snap, [self.sib("model.safetensors", w), self.sib("config.json", c, lfs=False)])
        self.assertEqual((v["same"], v["identical"]), (2, True))
        self.assertEqual(v["observed_hash_matches"], ["config.json", "model.safetensors"])
        self.assertEqual(v["name_only"], [])

    def test_a_small_named_blob_with_changed_bytes_is_not_identical(self):
        original = b"a" * 24
        wrong = b"b" * len(original)
        self.linked("model.safetensors", wrong, name=self.hashes(original)[1])
        v = rg.upstream_verdict(self.snap, [self.sib("model.safetensors", original)])
        self.assertEqual((v["same"], v["differs"], v["identical"]),
                         (0, ["model.safetensors"], False))
        self.assertEqual((v["observed_hash_matches"], v["name_only"]), ([], []))

    def test_external_named_link_is_not_read_or_certified(self):
        data = b"foreign"
        foreign = self.root / "outside" / self.hashes(data)[1]
        write(foreign, data)
        link(self.snap / "model.safetensors", foreign)
        with patch.object(rg, "_hashes", side_effect=AssertionError("external bytes read")):
            v = rg.upstream_verdict(self.snap, [self.sib("model.safetensors", data)])
        self.assertEqual((v["unverified"], v["identical"]), (["model.safetensors"], False))

    def test_declared_byte_reader_matches_only_the_selected_pins(self):
        a, b = b"first weight", b"second weight"
        self.linked("selected/one.gguf", a)
        self.linked("selected/two.gguf", b)
        pins = [{"path": path, "sha256": self.hashes(data)[1], "size_bytes": len(data)}
                for path, data in (("selected/one.gguf", a), ("selected/two.gguf", b))]
        result = rg.observe_declared_bytes(self.snap, pins)
        self.assertEqual(result["scope"], "declared_only")
        self.assertTrue(result["all_declared_match"])
        self.assertEqual([r["status"] for r in result["files"]], ["match", "match"])
        write(self.blobs / self.hashes(a)[1], b"wrong weight")
        result = rg.observe_declared_bytes(self.snap, pins)
        self.assertFalse(result["all_declared_match"])
        self.assertEqual([r["status"] for r in result["files"]], ["mismatch", "match"])

    def test_exact_revision_listing_reads_lfs_and_git_blob_bytes(self):
        weight, config = b"weight bytes", b"{}"
        self.linked("model.safetensors", weight)
        self.linked("config.json", config)
        listing = rg.hub_source_listing("o/m", REV, [
            self.sib("model.safetensors", weight), self.sib("config.json", config, lfs=False)])
        verdict = rg.verify_hub_revision_bytes(self.snap, listing)
        self.assertTrue(verdict["all_source_files_match"])
        self.assertFalse(verdict["artifact_selection_complete"])
        self.assertEqual({r["path"]: r["observed_sha256"] for r in verdict["files"]},
                         {"model.safetensors": self.hashes(weight)[1], "config.json": self.hashes(config)[1]})
        empty = b""
        self.linked("empty.json", empty)
        with_empty = rg.hub_source_listing("o/m", REV, [
            self.sib("model.safetensors", weight), self.sib("config.json", config, lfs=False),
            self.sib("empty.json", empty, lfs=False)])
        self.assertTrue(rg.verify_hub_revision_bytes(self.snap, with_empty)["all_source_files_match"])
        (self.snap / "config.json").unlink()
        self.linked("config.json", b"[]")
        self.assertFalse(rg.verify_hub_revision_bytes(self.snap, listing)["all_source_files_match"])

    def test_revision_listing_rejects_missing_extra_unknown_and_foreign_links(self):
        data = b"weight bytes"
        self.linked("model.safetensors", data)
        listing = rg.hub_source_listing("o/m", REV, [self.sib("model.safetensors", data)])
        for changed in ({**listing, "files": listing["files"] + [{"path": "missing", "size_bytes": 1,
                          "digest_kind": "sha256", "digest": "a" * 64}]},
                        {**listing, "files": listing["files"] + [listing["files"][0]]},
                        {**listing, "files": [{**listing["files"][0], "digest_kind": "unknown"}]},
                        {**listing, "immutable_revision": "b" * 40}):
            with self.subTest(changed=changed):
                self.assertFalse(rg.verify_hub_revision_bytes(self.snap, changed)["all_source_files_match"])
        self.linked("extra", b"local-only")
        self.assertFalse(rg.verify_hub_revision_bytes(self.snap, listing)["all_source_files_match"])

    def test_invalid_later_declaration_prevents_any_byte_read_or_partial_rows(self):
        data = b"selected weight"
        self.linked("model.gguf", data)
        pin = {"path": "model.gguf", "sha256": self.hashes(data)[1],
               "size_bytes": len(data)}
        with patch.object(rg.hashlib, "sha256", side_effect=AssertionError("bytes read")):
            for invalid in ({**pin, "path": "../outside"},
                            {**pin, "sha256": "invalid"},
                            {**pin, "size_bytes": True}):
                result = rg.observe_declared_bytes(self.snap, [pin, invalid])
                self.assertEqual(result, {"scope": "declared_only", "all_declared_match": False,
                                          "files": []})

    def test_declared_byte_reader_allows_the_scoped_shared_blob(self):
        data = b"shared weight"
        sha = self.hashes(data)[1]
        shared = self.root / "blobs" / sha[:2] / sha
        write(shared, data)
        link(self.blobs / sha, shared)
        link(self.snap / "model.gguf", self.blobs / sha)
        result = rg.observe_declared_bytes(self.snap, [{"path": "model.gguf", "sha256": sha,
                                                       "size_bytes": len(data)}])
        self.assertTrue(result["all_declared_match"])
        self.assertEqual(result["files"][0]["storage_scope"], "shared_blob")
        self.assertEqual(result["files"][0]["owner_refs"], "unknown")
        refs = Path(str(shared) + ".refs")
        refs.write_text(f"models--o--m/blobs/{sha}\n")
        result = rg.observe_declared_bytes(self.snap, [{"path": "model.gguf", "sha256": sha,
                                                       "size_bytes": len(data)}])
        self.assertEqual(result["files"][0]["owner_refs"], "consistent")
        another = self.root / "models--o--other" / "blobs" / sha
        link(another, shared)
        result = rg.observe_declared_bytes(self.snap, [{"path": "model.gguf", "sha256": sha,
                                                       "size_bytes": len(data)}])
        self.assertTrue(result["all_declared_match"], "owner uncertainty must not falsify observed bytes")
        self.assertEqual(result["files"][0]["owner_refs"], "unknown")

    def test_shared_refs_sidecar_is_bounded_and_never_follows_a_link(self):
        refs = self.root / "blob.refs"
        refs.write_bytes(b"x" * ((1 << 20) + 1))
        self.assertIsNone(rg._refs_lines(refs))
        refs.unlink()
        foreign = self.root / "foreign-refs"
        foreign.write_text("models--o--m/blobs/sha\n")
        refs.symlink_to(foreign)
        with patch.object(Path, "read_text", side_effect=AssertionError("external sidecar read")):
            self.assertIsNone(rg._refs_lines(refs))

    def test_shared_owner_graph_changing_during_observation_is_unknown(self):
        data = b"weight"
        sha = self.hashes(data)[1]
        shared = self.root / "blobs" / sha[:2] / sha
        write(shared, data)
        blob = self.blobs / sha
        link(blob, shared)
        link(self.snap / "model.gguf", blob)
        foreign = self.root / "outside" / sha
        write(foreign, data)

        def changed(*args):
            blob.unlink()
            link(blob, foreign)
            return True

        with patch.object(rg, "_shared_owner_refs_consistent", side_effect=changed):
            result = rg.observe_declared_bytes(self.snap, [{"path": "model.gguf", "sha256": sha,
                                                           "size_bytes": len(data)}])
        self.assertFalse(result["all_declared_match"])
        self.assertEqual(result["files"][0]["owner_refs"], "unknown")
        self.assertEqual(result["files"][0]["status"], "unknown")
        self.assertNotIn("observed_sha256", result["files"][0])

    def test_owner_sidecar_error_after_hash_cannot_leave_match(self):
        data = b"scoped shared weight"
        sha = self.hashes(data)[1]
        shared = self.root / "blobs" / sha[:2] / sha
        write(shared, data)
        link(self.blobs / sha, shared)
        link(self.snap / "model.gguf", self.blobs / sha)
        with patch.object(rg, "_shared_owner_refs_consistent", side_effect=OSError("moving")):
            result = rg.observe_declared_bytes(self.snap, [
                {"path": "model.gguf", "sha256": sha, "size_bytes": len(data)}])
        self.assertFalse(result["all_declared_match"])
        self.assertEqual(result["files"][0]["status"], "unknown")
        self.assertNotIn("observed_sha256", result["files"][0])

    def test_declared_byte_reader_allows_a_relocated_repository(self):
        data = b"relocated weight"
        sha = self.hashes(data)[1]
        self.linked("model.gguf", data)
        repo = self.snap.parent.parent
        moved = self.root / "moved" / repo.name
        moved.parent.mkdir()
        repo.rename(moved)
        repo.symlink_to(moved, target_is_directory=True)
        result = rg.observe_declared_bytes(self.snap, [{"path": "model.gguf", "sha256": sha,
                                                       "size_bytes": len(data)}])
        self.assertTrue(result["all_declared_match"])

    def test_declared_byte_reader_never_opens_external_link_or_unsafe_path(self):
        data = b"outside"
        foreign = self.root / "outside" / self.hashes(data)[1]
        write(foreign, data)
        link(self.snap / "model.gguf", foreign)
        pin = {"path": "model.gguf", "sha256": self.hashes(data)[1], "size_bytes": len(data)}
        with patch.object(rg.hashlib, "sha256", side_effect=AssertionError("foreign bytes read")):
            result = rg.observe_declared_bytes(self.snap, [pin])
        self.assertEqual(result["files"], [{"path": "model.gguf", "status": "unknown",
                                           "storage_scope": "unknown", "owner_refs": "unknown"}])
        self.assertFalse(result["all_declared_match"])
        self.assertEqual(rg.observe_declared_bytes(self.snap, [{**pin, "path": "../model.gguf"}])["files"], [])
        self.assertEqual(rg.observe_declared_bytes(self.snap, [{**pin, "size_bytes": True}])["files"], [])

    def test_declared_byte_reader_rejects_external_second_hop(self):
        data = b"foreign shared blob"
        sha = self.hashes(data)[1]
        foreign = self.root / "outside" / sha
        write(foreign, data)
        link(self.blobs / sha, foreign)
        link(self.snap / "model.gguf", self.blobs / sha)
        pin = {"path": "model.gguf", "sha256": sha, "size_bytes": len(data)}
        with patch.object(rg.hashlib, "sha256", side_effect=AssertionError("foreign bytes read")):
            result = rg.observe_declared_bytes(self.snap, [pin])
        self.assertEqual(result["files"], [{"path": "model.gguf", "status": "unknown",
                                           "storage_scope": "unknown", "owner_refs": "unknown"}])

    def test_configs_the_installers_rewrite(self):
        orig, patched = b'{"rope": null}', b'{"rope": "yarn"}'
        self.written("config.json", patched)
        self.written("config.json.pre-yarn", orig)
        v = rg.upstream_verdict(self.snap, [self.sib("config.json", orig, lfs=False)])
        self.assertEqual((v["same"], v["rewritten"], v["identical"]), (1, ["config.json"], True))
        # the original kept beside it is what the Hub must still serve
        self.written("config.json.pre-yarn", b'{"rope": "other"}')
        v = rg.upstream_verdict(self.snap, [self.sib("config.json", orig, lfs=False)])
        self.assertEqual((v["differs"], v["identical"]), (["config.json.pre-yarn"], False))

    def test_a_file_changed_here_that_no_installer_writes_is_a_loss(self):
        # a tokenizer config or a chat template edited in place: the Hub cannot give it back
        self.written("tokenizer_config.json", b'{"edited": true}')
        v = rg.upstream_verdict(self.snap, [self.sib("tokenizer_config.json", b'{"edited": false}', lfs=False)])
        self.assertEqual((v["rewritten"], v["differs"], v["identical"]), ([], ["tokenizer_config.json"], False))
        # what patch-kv.py writes is rewritten here
        self.written("hf_quant_config.json", b'{"kv": "FP8"}')
        v = rg.upstream_verdict(self.snap, [self.sib("hf_quant_config.json", b'{"kv": null}', lfs=False)])
        self.assertEqual(v["rewritten"], ["hf_quant_config.json"])

    def test_a_linked_blob_the_hub_no_longer_serves(self):
        self.linked("model.safetensors", b"old" * 10)
        v = rg.upstream_verdict(self.snap, [self.sib("model.safetensors", b"new" * 10)])
        self.assertEqual((v["differs"], v["identical"]), (["model.safetensors"], False))

    def test_absent_upstream_and_a_broken_link(self):
        self.linked("extra.bin", b"e")
        link(self.snap / "gone.bin", self.blobs / "nothing")
        v = rg.upstream_verdict(self.snap, [self.sib("gone.bin", b"g")])
        self.assertEqual((v["absent"], v["differs"], v["identical"]), (["extra.bin"], ["gone.bin"], False))

    def test_a_large_file_named_otherwise_stays_unverified(self):
        data = b"L" * 300
        self.linked("big.bin", data, name="not-its-hash")
        old, rg.HASH_MAX = rg.HASH_MAX, 100
        self.addCleanup(setattr, rg, "HASH_MAX", old)
        v = rg.upstream_verdict(self.snap, [self.sib("big.bin", data)])
        self.assertEqual((v["unverified"], v["identical"]), (["big.bin"], False))

    def test_shared_store_blob_named_otherwise(self):
        data = b"s" * 40
        git, sha = self.hashes(data)
        store = self.root / "blobs" / "13" / ("1" * 64)
        write(store, data)
        link(self.blobs / sha, store)
        link(self.snap / "w.bin", self.blobs / sha)
        old, rg.HASH_MAX = rg.HASH_MAX, 10                   # by its names alone, not by its content
        self.addCleanup(setattr, rg, "HASH_MAX", old)
        v = rg.upstream_verdict(self.snap, [self.sib("w.bin", data)])
        self.assertTrue(v["identical"])
        self.assertEqual((v["name_only"], v["observed_hash_matches"]), (["w.bin"], []))



class HubBytes(unittest.TestCase):
    """Library's disks: the bytes a cache's blobs hold on each disk, each real file once, on the disk it really is."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="registry-hub-bytes-"))
        self.addCleanup(__import__("shutil").rmtree, self.root, True)
        self.c = Cache(self.root)

    def test_a_shared_blob_once_and_a_linked_repository_by_its_real_files(self):
        # two disks cannot be made here: the reference box's (SSD 303.0 GiB, its own disk 62.1 for MiniMax-H3, linked
        # from the cache on the SSD) read as du reads each (2026-11-17)
        sha = "b" * 64
        self.c.store(sha, b"y" * 8192, ["m", "n"])
        self.c.repo("m", {"a.bin": b"x" * 4096}, {"s.bin": sha})
        self.c.repo("n", {}, {"s.bin": sha})
        far = Cache(self.root / "interne").repo("h3", {"te.bin": b"z" * 4096})
        os.symlink(far, self.c.hub / far.name)
        got = rg.hub_bytes(self.c.hub)
        # the shared store's .refs too, as du counts them (a block each)
        shared = self.c.hub / "blobs" / sha[:2] / sha
        files = [shared, Path(str(shared) + ".refs"), self.c.hub / "models--o--m" / "blobs" / "m000", far / "blobs" / "h3000"]
        self.assertEqual(got, {rg.mount_of(self.root): sum(os.stat(f).st_blocks * 512 for f in files)})

if __name__ == "__main__":
    unittest.main()
