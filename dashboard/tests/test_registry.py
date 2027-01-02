"""Offline tests for registry.py and the presence it feeds.

Two bugs shipped here on 2026-09-08, both found by asking the live cockpit what
it thought was on the box:

  * the flash lane moved to a digest-pinned image, and the image scan asked
    docker only for `{{.Repository}}:{{.Tag}}`. An image pulled by digest carries
    no tag, docker hides untagged images from the default listing, and the
    cockpit reported "image missing" about the very image the lane was running.
  * PIN_MODELS is a fifth list of the served checkpoints, and the two new flash
    targets were not in it, so their presence read "unknown" instead of
    present/absent: exactly the answer an operator needs before switching.

Both are pinned here, and PIN_MODELS is checked against install.sh so a seventh
target cannot be added to the installer and forgotten in the registry.
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
__import__('sys').path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'tests'))
from layout import where  # noqa: E402  (v1.64.2: each file in its role's folder)

HERE = Path(__file__).resolve()
DASH = HERE.parents[1]
REPO = HERE.parents[2]
sys.path.insert(0, str(DASH))
import recipes as rc  # noqa: E402
import registry as rg  # noqa: E402


class DockerImages(unittest.TestCase):
    def test_a_digest_reference_survives_the_parser(self):
        digest = "lmsysorg/sglang@sha256:" + "9" * 64
        rows = rg.parse_docker_images([f"{digest} 30.3GB cdd9649ba1cf"])
        self.assertEqual([r["ref"] for r in rows], [digest])
        self.assertTrue(rows[0]["engine"])

    def test_installer_file_pins_are_declarations_not_byte_evidence(self):
        sha = "a" * 64
        text = f'FILE="model.gguf={sha}:123"\nPROJECTOR="mmproj.gguf={sha}:4"\n'
        self.assertEqual(rg.declared_file_pins(text, ("FILE", "PROJECTOR")), [
            {"path": "model.gguf", "sha256": sha, "size_bytes": 123},
            {"path": "mmproj.gguf", "sha256": sha, "size_bytes": 4}])
        for bad in (text.replace(":123", ":0"), text + f'FILE="model.gguf={sha}:123"\n',
                    text + 'FILE="unverified.gguf=bad"\n',
                    'FILE="unverified.gguf=bad"\n' + text,
                    text + '  FILE=unverified.gguf\n',
                    text.replace("PROJECTOR", "MISSING"), text.replace("model.gguf", "../model.gguf")):
            with self.subTest(bad=bad):
                self.assertEqual(rg.declared_file_pins(bad, ("FILE", "PROJECTOR")), [])

    def test_untagged_and_undigested_rows_are_dropped(self):
        rows = rg.parse_docker_images([
            "<none>:<none> 30.3GB aaaaaaaaaaaa",          # untagged, tag pass
            "lmsysorg/sglang@<none> 30.3GB aaaaaaaaaaaa",  # no digest, digest pass
            "qwen38-flash:v1.6.0-kda 30.3GB bbbbbbbbbbbb",
        ])
        self.assertEqual([r["ref"] for r in rows], ["qwen38-flash:v1.6.0-kda"])

    def test_the_same_image_seen_twice_is_listed_once(self):
        # The caller feeds both passes, and a tagged image appears in both.
        rows = rg.parse_docker_images([
            "qwen38-flash:v1.6.0-kda 30.3GB bbbbbbbbbbbb",
            "qwen38-flash:v1.6.0-kda 30.3GB bbbbbbbbbbbb",
        ])
        self.assertEqual(len(rows), 1)

    def test_short_rows_are_ignored(self):
        self.assertEqual(rg.parse_docker_images(["", "only-one-field", "two fields"]), [])

    def test_the_images_the_vllm_lanes_build_are_ours(self):
        # built on the box, tagged and with no digest: Library did not list them (2026-10-16)
        rows = rg.parse_docker_images([
            "qwen38-nemotron:vllm77154ca6-b12x1.5.1-1ee85ca80e0fc 24.5GB aaaaaaaaaaaa",
            "qwen38-kolibri:vllm0.29.0-aai1.0.0-18372a72249386434 22.1GB bbbbbbbbbbbb",
            "qwen38-nemotron-test:b12x1.5.1 24.5GB cccccccccccc",
        ])
        self.assertEqual([r["engine"] for r in rows], [True, True, False])

    def test_an_image_left_by_a_lanes_own_tag_alone_is_listed(self):
        # `docker rmi` of its digest alone, the one name uninstall.sh --list gave, leaves it under its qwen38-pinned tags:
        # Library no longer listed it, its 36 GB unseen (discussion 78, 2026-11-30)
        digest = "lmsysorg/sglang@sha256:" + "e3" * 32
        rows = rg.parse_docker_images([
            "qwen38-pinned:27b-02dea624d027 36.5GB fd8439732b16", "qwen38-pinned:lfm25-02dea624d027 36.5GB fd8439732b16",
            "postgres:16-alpine 288MB cccccccccccc"])
        self.assertEqual([r["ref"] for r in rg.engine_images(rows)],
                         ["qwen38-pinned:27b-02dea624d027", "qwen38-pinned:lfm25-02dea624d027"])
        # with its digest here, its tags add no row: one image, one name listed, as before
        rows = rg.parse_docker_images(["qwen38-pinned:27b-02dea624d027 36.5GB fd8439732b16", f"{digest} 36.5GB fd8439732b16"])
        self.assertEqual([r["ref"] for r in rg.engine_images(rows)], [digest])

    def test_a_foreign_image_is_not_ours(self):
        rows = rg.parse_docker_images(["postgres:16-alpine 288MB cccccccccccc"])
        self.assertEqual(len(rows), 1)
        self.assertFalse(rows[0]["engine"])


class Presence(unittest.TestCase):
    """presence() answers "is what this recipe needs on the box". A digest-pinned
    image must resolve, and a managed repo that is absent must read False (not
    None), because None means "not knowable" and says nothing useful."""

    def registry_with(self, image_refs, repos):
        return {"images": [{"ref": r} for r in image_refs],
                "managed_repos": sorted(set(rg.PIN_MODELS.values())),
                "models": [{"repo_id": repo, "revisions": [{"rev": rev}]}
                           for repo, rev in repos.items()]}

    def test_a_digest_pinned_image_is_found(self):
        assigns = rc.parse_assignments((REPO / "install.sh").read_text())
        rec = rc.builtin("flash", assigns, rc.load_templates(REPO))
        image = rec["engine"]["image"]
        self.assertIn("@sha256:", image, "the flash lane is expected to be digest-pinned")
        reg = self.registry_with([image], {rec["model"]["repo"]: rec["model"]["revision"]})
        self.assertTrue(rc.presence(rec, reg)["image"])
        self.assertTrue(rc.presence(rec, reg)["model"])
        # and the same recipe against a box that only has a tagged image
        reg2 = self.registry_with(["qwen38-flash:v1.6.0-kda"], {})
        self.assertFalse(rc.presence(rec, reg2)["image"])

    def test_every_flash_target_is_knowable(self):
        assigns = rc.parse_assignments((REPO / "install.sh").read_text())
        templates = rc.load_templates(REPO)
        for rid in ("flash", "flash-nvda", "flash-uncensored"):
            rec = rc.builtin(rid, assigns, templates)
            reg = self.registry_with([], {})   # nothing on the box
            got = rc.presence(rec, reg)["model"]
            self.assertIs(got, False,
                          f"{rid}: a pinned checkpoint that is absent must read False, "
                          f"not {got!r} (unknown), or the operator cannot tell whether "
                          f"switching would work")


class PinModelsCoversInstaller(unittest.TestCase):
    def test_every_served_checkpoint_pin_is_in_pin_models(self):
        text = (REPO / "install.sh").read_text()
        # <PREFIX>_REPO="owner/name" paired with <PREFIX>_REV=<40 hex>.
        # Overridable pins use the <PREFIX>_REPO="${<PREFIX>_REPO:-owner/name}"
        # shape instead (the 27B draft since v1.9): read the default either way.
        # Both regexes capture the PREFIX, so compare prefixes, not full names.
        repos = dict(re.findall(r'^([A-Z0-9_]+)_REPO="([^"$][^"]*)"', text, re.M))
        for p, default in re.findall(r'^([A-Z0-9_]+)_REPO="\$\{\1_REPO:-([^}]+)\}"', text, re.M):
            repos.setdefault(p, default)
        rev_prefixes = set(re.findall(r'^([A-Z0-9_]+)_REV=', text, re.M))
        pairs = {f"{p}_REV": repo for p, repo in repos.items() if p in rev_prefixes}
        self.assertGreaterEqual(len(pairs), 7, pairs)
        for var, repo in pairs.items():
            with self.subTest(var):
                self.assertIn(var, rg.PIN_MODELS,
                              f"install.sh pins {var} for {repo}, and registry.py's "
                              f"PIN_MODELS does not know it: that target's presence "
                              f"reads 'unknown' in the cockpit")
                self.assertEqual(rg.PIN_MODELS[var], repo)

    def test_pin_models_names_nothing_the_installer_dropped(self):
        # every lane's installer since the side lanes' pins joined it (2026-10-14)
        text = "\n".join((REPO / where(f)).read_text() for f in rg.PIN_FILES)
        for var, repo in rg.PIN_MODELS.items():
            with self.subTest(var):
                # re.M explicitly: assertRegex anchors at the start of the whole
                # string, which is never what a shell assignment check wants.
                self.assertTrue(re.search(rf"^{var}=", text, re.M),
                                f"{var} is gone from install.sh")
                self.assertTrue(repo in text, f"{repo} is gone from install.sh")


SIDE_INSTALLERS = ("install-image.sh", "install-video.sh", "install-kolibri.sh", "install-image-h3.sh")


def side_pins(text):
    """{<P>_REV: repo} of a side installer: a 40-hex <P>_REV beside the repo it pins, named
    <P>_REPO or <P> itself (IMAGE_MODEL_PIN beside IMAGE_MODEL_PIN_REV)."""
    repos = dict(re.findall(r'^([A-Z0-9_]+)="([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)"', text, re.M))
    out = {}
    for var in re.findall(r'^([A-Z0-9_]+_REV)="[0-9a-f]{40}"', text, re.M):
        p = var[:-len("_REV")]
        repo = repos.get(p + "_REPO") or repos.get(p)
        if repo:
            out[var] = repo
    return out


class TheCachesTheUnitsName(unittest.TestCase):
    def test_a_mount_and_an_hf_home_are_read_once_each(self):
        texts = ["ExecStart=/usr/bin/docker run -v /data/hf:/root/.cache/huggingface -v /x:/y img",
                 "docker run --rm \\\n  -v /data/hf:/root/.cache/huggingface \\\n  img",
                 "Environment=HF_HOME=/data/hf\nEnvironment=HF_HOME=/other/hf",
                 "Environment=PYTHONUNBUFFERED=1", ""]
        self.assertEqual(rg.cache_dirs(texts), ["/data/hf", "/other/hf"])

    def test_commented_mounts_and_hf_home_do_not_name_live_caches(self):
        texts = ["# example: -v /old/hf:/root/.cache/huggingface\n"
                 "  ;Environment=HF_HOME=/old/hf\n"
                 "ExecStart=/usr/bin/docker run -v /live/hf:/root/.cache/huggingface img\n",
                 "  # HF_HOME=/stale/hf\nEnvironment=HF_HOME=/live/other"]
        self.assertEqual(rg.cache_dirs(texts), ["/live/hf", "/live/other"])


def fake_repo(root, revs, shared=(), refs=None, name="models--o--m"):
    """A Hugging Face cache repo folder: each revision's snapshot links its files to blobs,
    a file named in shared links to the same blob in every revision."""
    import os
    repo = root / name
    (repo / "blobs").mkdir(parents=True)
    for rev, files in revs.items():
        snap = repo / "snapshots" / rev
        snap.mkdir(parents=True)
        for name, data in files.items():
            blob = repo / "blobs" / (name if name in shared else f"{rev[:4]}-{name}")
            blob.write_bytes(data)
            os.symlink(os.path.relpath(blob, snap), snap / name)
    for name, rev in (refs or {}).items():
        (repo / "refs").mkdir(exist_ok=True)
        (repo / "refs" / name).write_text(rev)
    return repo


class CompleteForWhatTheLaneServes(unittest.TestCase):
    """A snapshot is complete for a lane when every index its allow patterns cover has its
    shards: the reference box's MiniMax-H3 keeps Ref2VA's transformer index with none of its
    shards beside the whole FL2VA partition its lane serves, and the registry read that
    revision incomplete (found building the models view, 2026-10-14). The same rule as
    ckpt-fetch.py's complete(), checked against it."""

    def setUp(self):
        import tempfile, json
        self.json = json
        self.root = Path(tempfile.mkdtemp(prefix="registry-complete-"))
        self.addCleanup(__import__("shutil").rmtree, self.root, True)

    def snap(self, parts):
        """{"FL2VA": True, "Ref2VA": False}: each part an index of two shards, whole or not."""
        s = self.root / ("s" + str(len(list(self.root.iterdir()))))
        for part, whole in parts.items():
            d = s / part / "transformer"
            d.mkdir(parents=True)
            (d / "model.safetensors.index.json").write_text(self.json.dumps(
                {"weight_map": {"a": "1.safetensors", "b": "2.safetensors"}}))
            (d / "1.safetensors").write_text("w")
            if whole:
                (d / "2.safetensors").write_text("w")
        (s / "model_index.json").write_text("{}")
        return s

    def ckpt_fetch(self):
        import importlib.util, types
        saved = sys.modules.get("huggingface_hub")
        fake = types.ModuleType("huggingface_hub")
        fake.constants, fake.snapshot_download = types.SimpleNamespace(), None
        sys.modules["huggingface_hub"] = fake
        try:
            spec = importlib.util.spec_from_file_location("ckpt_fetch_parity", REPO / "lanes/ckpt-fetch.py")
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
        finally:
            if saved is None:
                del sys.modules["huggingface_hub"]
            else:
                sys.modules["huggingface_hub"] = saved
        return mod

    def test_only_what_the_patterns_cover_counts(self):
        s = self.snap({"FL2VA": True, "Ref2VA": False})
        self.assertFalse(rg.snapshot_complete(s))
        self.assertTrue(rg.snapshot_complete(s, ["FL2VA/*", "model_index.json"]))
        self.assertFalse(rg.snapshot_complete(s, ["Ref2VA/*", "model_index.json"]))

    def test_index_cannot_count_an_outside_or_oversize_shard_declaration(self):
        s = self.snap({"FL2VA": True})
        idx = s / "FL2VA" / "transformer" / "model.safetensors.index.json"
        outside = self.root / "outside.safetensors"
        outside.write_text("w")
        for shard in ("../../../outside.safetensors", "/tmp/outside.safetensors",
                      "../2.safetensors", "bad\\name.safetensors", 42):
            with self.subTest(shard=shard):
                idx.write_text(self.json.dumps({"weight_map": {"a": shard}}))
                self.assertFalse(rg.snapshot_complete(s))
        idx.write_bytes(b" " * (1024 * 1024 + 1))
        self.assertFalse(rg.snapshot_complete(s))
        idx.write_bytes(b"\xff")
        self.assertFalse(rg.snapshot_complete(s))

    def test_the_same_answer_as_ckpt_fetch(self):
        cf = self.ckpt_fetch()
        for parts in ({"FL2VA": True}, {"FL2VA": False}, {"FL2VA": True, "Ref2VA": False}):
            s = self.snap(parts)
            for allow in (None, ["FL2VA/*", "model_index.json"], ["Ref2VA/*"], ["FL2VA/"]):
                with self.subTest(parts=parts, allow=allow):
                    self.assertEqual(rg.snapshot_complete(s, allow), cf.complete(s, allow))

    def test_a_link_counts_once_its_blob_is_there_with_no_index_too(self):
        # a snapshot of single files whose link points at a blob gone read as whole here, while
        # ckpt-fetch.py, which fetches it, read it as missing (found in review, 2026-10-15)
        cf = self.ckpt_fetch()
        d = Path(tempfile.mkdtemp(prefix="reg-link-"))
        (d / "blobs").mkdir()
        s = d / "snapshots" / ("a" * 40)
        s.mkdir(parents=True)
        (s / "model.safetensors").symlink_to(d / "blobs" / "b1")
        self.assertFalse(rg.snapshot_complete(s))
        self.assertEqual(rg.snapshot_complete(s), cf.complete(s))
        (d / "blobs" / "b1").write_text("w")
        self.assertTrue(rg.snapshot_complete(s))
        self.assertEqual(rg.snapshot_complete(s), cf.complete(s))

    def test_a_gguf_split_in_parts_is_complete_only_with_every_part_whole(self):
        # the Unsloth GGUF lane's checkpoint (v1.48.0): no index, its parts linked as each blob is whole; a fetch cut
        # short between two parts left a model llama.cpp refuses to load, and the Library said it was there. Built
        # here in a temporary folder, so that every runner covers it (GitHub's CI measured registry.py under its
        # floor where only the box's own cache had taken these lines, 2026-11-13)
        d = Path(tempfile.mkdtemp(prefix="reg-gguf-"))
        self.addCleanup(__import__("shutil").rmtree, d, True)
        (d / "blobs").mkdir()
        s = d / "snapshots" / ("c" * 40)
        (s / "UD-Q4_K_XL").mkdir(parents=True)
        (s / "UD-IQ3_XXS").mkdir()
        q4 = [s / "UD-Q4_K_XL" / f"m-UD-Q4_K_XL-0000{i}-of-00004.gguf" for i in range(1, 5)]
        for i, p in enumerate(q4):
            p.symlink_to(d / "blobs" / f"q4-{i}")
        self.assertFalse(rg.snapshot_complete(s), "no blob yet")
        for i in (0, 1, 3):
            (d / "blobs" / f"q4-{i}").write_text("w")
        self.assertFalse(rg.snapshot_complete(s), "the third part's blob is missing")
        (d / "blobs" / "q4-2").write_text("w")
        self.assertTrue(rg.snapshot_complete(s))
        # a quantization the lane does not serve, begun: it counts only where the patterns cover it
        (s / "UD-IQ3_XXS" / "m-UD-IQ3_XXS-00001-of-00004.gguf").write_text("w")
        self.assertFalse(rg.snapshot_complete(s))
        self.assertTrue(rg.snapshot_complete(s, ["UD-Q4_K_XL/"]))
        self.assertFalse(rg.snapshot_complete(s, ["UD-IQ3_XXS/"]))
        # a part removed, a file in one piece, and nothing at all
        q4[1].unlink()
        self.assertFalse(rg.snapshot_complete(s, ["UD-Q4_K_XL/"]))
        one = d / "snapshots" / ("e" * 40)
        one.mkdir()
        self.assertFalse(rg.snapshot_complete(one))
        (one / "draft.gguf").write_text("w")
        self.assertTrue(rg.snapshot_complete(one))
        self.assertFalse(rg.gguf_complete(one, ["other/"]))

    def test_the_video_lane_patterns_are_the_switchs_own(self):
        sw = (REPO / "switch-model.sh").read_text()
        self.assertEqual(rg.video_allow(sw, "fl2va")[0], "FL2VA/*")
        self.assertEqual(rg.video_allow(sw, "ref2va")[0], "Ref2VA/*")
        self.assertIn("model_index.json", rg.video_allow(sw, "fl2va"))


class WhatARevisionTakes(unittest.TestCase):
    """Library's Size said 268.8 GiB for the reference box's MiniMax-H3, whose one revision
    takes 134.1 on disk (2026-10-15): its snapshot links 192 files to 80 blobs (its partitions
    share their weights), and each file was counted. A revision counts each of its blobs once;
    two revisions sharing a blob each count it, and the repo's disk once."""

    def setUp(self):
        import tempfile
        self.root = Path(tempfile.mkdtemp(prefix="registry-size-"))
        self.addCleanup(__import__("shutil").rmtree, self.root, True)

    def test_weight_link_scope_rejects_external_blob_without_claiming_bytes(self):
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x"}})
        snap = repo / "snapshots" / ("a" * 40)
        link = snap / "w.safetensors"
        outside = self.root / "foreign.safetensors"
        outside.write_bytes(b"x")
        link.unlink()
        link.symlink_to(outside)
        (m,) = rg.scan_hf_cache(self.root)
        self.assertTrue(m["revisions"][0]["scan_complete"])
        self.assertFalse(m["revisions"][0]["weight_link_scope_complete"])
        self.assertFalse(m["revisions"][0]["complete"])
        self.assertTrue(rg.snapshot_complete(snap), "presence alone still has its original meaning")

    def test_outside_index_is_not_parsed_during_inventory(self):
        repo = fake_repo(self.root, {"a" * 40: {
            "model.safetensors.index.json": b'{"weight_map":{"a":"w.safetensors"}}',
            "w.safetensors": b"x",
        }})
        idx = repo / "snapshots" / ("a" * 40) / "model.safetensors.index.json"
        outside = self.root / "foreign.index.json"
        outside.write_text('{"weight_map":{"a":"w.safetensors"}}')
        idx.unlink()
        idx.symlink_to(outside)
        with patch.object(rg, "_index_shards", side_effect=AssertionError("external index read")):
            (model,) = rg.scan_hf_cache(self.root)
        self.assertFalse(model["revisions"][0]["weight_link_scope_complete"])
        self.assertFalse(model["revisions"][0]["complete"])

    def test_weight_link_scope_accepts_shared_store_through_repo_blob(self):
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x"}})
        blob = next((repo / "blobs").iterdir())
        shared = self.root / "blobs" / "ab" / "digest"
        shared.parent.mkdir(parents=True)
        shared.write_bytes(b"x")
        blob.unlink()
        blob.symlink_to(shared)
        (m,) = rg.scan_hf_cache(self.root)
        self.assertTrue(m["revisions"][0]["weight_link_scope_complete"])
        self.assertTrue(m["revisions"][0]["complete"])

    def test_weight_link_scope_accepts_whole_repository_relocation(self):
        moved_hub = self.root / "other-disk"
        moved_hub.mkdir()
        moved = fake_repo(moved_hub, {"a" * 40: {"w.safetensors": b"x"}})
        logical = self.root / moved.name
        logical.symlink_to(moved, target_is_directory=True)
        (model,) = rg.scan_hf_cache(self.root)
        self.assertTrue(model["revisions"][0]["weight_link_scope_complete"])
        self.assertTrue(rg.weight_links_scoped(logical / "snapshots" / ("a" * 40)))

    def test_index_named_nonstandard_shard_through_own_blob_is_scoped(self):
        rev = "a" * 40
        repo = fake_repo(self.root, {rev: {
            "model.safetensors.index.json": b'{"weight_map":{"a":"shard.bin"}}',
            "shard.bin": b"x",
        }})
        snap = repo / "snapshots" / rev
        (model,) = rg.scan_hf_cache(self.root)
        self.assertTrue(model["revisions"][0]["weight_link_scope_complete"])
        self.assertTrue(model["revisions"][0]["complete"])
        self.assertTrue(rg.weight_links_scoped(snap))

    def test_two_files_on_one_blob_take_it_once(self):
        import os
        repo = fake_repo(self.root, {"a" * 40: {"part1.safetensors": b"x" * 100, "config.json": b"{}"}})
        snap = repo / "snapshots" / ("a" * 40)
        os.symlink(os.readlink(snap / "part1.safetensors"), snap / "part2.safetensors")   # a second file, the same blob
        (m,) = rg.scan_hf_cache(self.root)
        self.assertEqual(m["revisions"][0]["bytes"], 102)
        self.assertEqual(m["disk_bytes"], 102)

    def test_repository_blob_identity_includes_device(self):
        # A relocated blob/shared store can have the same inode number on a
        # different filesystem. No actual device or mount is required here.
        from types import SimpleNamespace
        from unittest.mock import patch
        repo = fake_repo(self.root, {"a" * 40: {"config.json": b"{}", "w.safetensors": b"x" * 10}})
        blobs = sorted((repo / "blobs").iterdir())
        self.assertEqual(len(blobs), 2)
        original = Path.stat

        def stat(path, *args, **kwargs):
            st = original(path, *args, **kwargs)
            if path in blobs:
                return SimpleNamespace(st_dev=blobs.index(path) + 1, st_ino=42, st_size=st.st_size,
                                       st_blocks=st.st_blocks, st_mode=st.st_mode, st_mtime=st.st_mtime)
            return st

        with patch.object(Path, "stat", stat):
            (m,) = rg.scan_hf_cache(self.root)
        self.assertEqual(m["disk_bytes"], 12)

    def test_two_names_on_one_device_and_inode_count_once(self):
        import os
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        blobs = repo / "blobs"
        blob = next(blobs.iterdir())
        os.link(blob, blobs / "another-name")
        (m,) = rg.scan_hf_cache(self.root)
        self.assertEqual(m["disk_bytes"], 10)

    def test_partial_logical_and_allocated_are_distinct(self):
        import os
        import time
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        blobs = repo / "blobs"
        final = next(blobs.iterdir())
        partial = blobs / "old.incomplete"
        with partial.open("wb") as f:
            f.truncate(8 * 1024 * 1024)  # sparse logical bytes, not allocated bytes
        os.utime(partial, (time.time() - 3600, time.time() - 3600))
        os.link(partial, blobs / "alias.incomplete")
        fresh = blobs / "fresh.incomplete"
        fresh.write_bytes(b"abc")
        (m,) = rg.scan_hf_cache(self.root)
        self.assertEqual(m["disk_bytes"], 10)
        self.assertEqual(m["partial_bytes"], 8 * 1024 * 1024 + 3)
        self.assertEqual(m["allocated_bytes"], sum(p.stat().st_blocks * 512 for p in (final, partial, fresh)))
        self.assertEqual((m["incomplete"], m["active"]), (3, 1))
        self.assertTrue(m["blob_scan_complete"])
        self.assertEqual(rg.hub_bytes(self.root), {rg.mount_of(final): m["allocated_bytes"]})

    def test_bad_blob_entries_mark_the_observation_partial(self):
        import os
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        blobs = repo / "blobs"
        final = next(blobs.iterdir())
        (blobs / "folder.incomplete").mkdir()
        (blobs / "broken.incomplete").symlink_to(blobs / "missing")
        os.mkfifo(blobs / "fifo")
        (m,) = rg.scan_hf_cache(self.root)
        self.assertFalse(m["blob_scan_complete"])
        self.assertEqual((m["incomplete"], m["active"], m["partial_bytes"]), (2, 0, 0))
        self.assertEqual(m["disk_bytes"], 10)
        self.assertEqual(m["allocated_bytes"], final.stat().st_blocks * 512)
        self.assertEqual(rg.hub_bytes(self.root), {rg.mount_of(final): m["allocated_bytes"]})

    def test_unreadable_blob_is_not_a_complete_zero(self):
        from unittest.mock import patch
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        blob = next((repo / "blobs").iterdir())
        original = Path.stat

        def denied(path, *args, **kwargs):
            if path == blob:
                raise PermissionError("fixture")
            return original(path, *args, **kwargs)

        with patch.object(Path, "stat", denied):
            (m,) = rg.scan_hf_cache(self.root)
        self.assertFalse(m["blob_scan_complete"])
        self.assertEqual((m["disk_bytes"], m["partial_bytes"], m["allocated_bytes"]), (0, 0, 0))

    def test_partial_alias_of_final_does_not_duplicate_allocated_bytes(self):
        import os
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        final = next((repo / "blobs").iterdir())
        os.link(final, final.with_name("alias.incomplete"))
        (m,) = rg.scan_hf_cache(self.root)
        self.assertEqual((m["disk_bytes"], m["partial_bytes"]), (10, 10))
        self.assertEqual(m["allocated_bytes"], final.stat().st_blocks * 512)

    def test_missing_blob_directory_is_known_empty_for_existing_repo(self):
        (self.root / "models--o--m").mkdir()
        (m,) = rg.scan_hf_cache(self.root)
        self.assertTrue(m["blob_scan_complete"])
        self.assertEqual((m["disk_bytes"], m["partial_bytes"], m["allocated_bytes"]), (0, 0, 0))

    def test_missing_blob_link_is_not_known_empty(self):
        repo = self.root / "models--o--m"
        repo.mkdir()
        (repo / "blobs").symlink_to(self.root / "missing")
        (m,) = rg.scan_hf_cache(self.root)
        self.assertFalse(m["blob_scan_complete"])

    def test_unlistable_blob_directory_keeps_existing_failure_boundary(self):
        from unittest.mock import patch
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        original = Path.iterdir

        def denied(path):
            if path == repo / "blobs":
                raise PermissionError("fixture")
            return original(path)

        with patch.object(Path, "iterdir", denied):
            with self.assertRaises(PermissionError):
                rg.scan_hf_cache(self.root)

    def test_hub_only_nonregular_files_does_not_report_an_occupied_mount(self):
        import os
        blobs = self.root / "models--o--m" / "blobs"
        blobs.mkdir(parents=True)
        os.mkfifo(blobs / "pipe")
        self.assertEqual(rg.hub_bytes(self.root), {})

    def test_root_listing_failure_is_not_an_empty_cache(self):
        from unittest.mock import patch
        with patch.object(Path, "iterdir", side_effect=PermissionError("fixture")):
            with self.assertRaises(PermissionError):
                rg.scan_hf_cache(self.root)

    def test_unreadable_snapshot_entry_is_unknown(self):
        from unittest.mock import patch
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})
        snap = repo / "snapshots" / ("a" * 40)
        original = Path.stat

        def denied(path, *args, **kwargs):
            if path == snap / "w.safetensors":
                raise PermissionError("fixture")
            return original(path, *args, **kwargs)

        with patch.object(Path, "stat", denied):
            (m,) = rg.scan_hf_cache(self.root)
        self.assertFalse(m["snapshot_scan_complete"])
        self.assertFalse(m["revisions"][0]["scan_complete"])

    def test_walk_error_is_not_a_complete_snapshot(self):
        from unittest.mock import patch
        repo = fake_repo(self.root, {"a" * 40: {"w.safetensors": b"x" * 10}})

        def failed_walk(path, **kwargs):
            if kwargs.get("onerror"):
                kwargs["onerror"](PermissionError("fixture"))
            return iter(())

        with patch.object(rg.os, "walk", failed_walk):
            (m,) = rg.scan_hf_cache(self.root)
        self.assertFalse(m["snapshot_scan_complete"])
        self.assertFalse(m["revisions"][0]["complete"])

    def test_unreadable_index_is_unknown_not_an_incomplete_download(self):
        from unittest.mock import patch
        repo = fake_repo(self.root, {"a" * 40: {"model.safetensors.index.json": b'{"weight_map":{"x":"w.safetensors"}}',
                                                "w.safetensors": b"x"}})
        idx = repo / "snapshots" / ("a" * 40) / "model.safetensors.index.json"
        original = Path.open

        def denied(path, *args, **kwargs):
            if path == idx:
                raise PermissionError("fixture")
            return original(path, *args, **kwargs)

        with patch.object(Path, "open", denied):
            (m,) = rg.scan_hf_cache(self.root)
        self.assertFalse(m["snapshot_scan_complete"])
        self.assertFalse(m["revisions"][0]["complete"])

    def test_a_blob_two_revisions_share_counts_in_each(self):
        fake_repo(self.root, {"a" * 40: {"config.json": b"same", "w.safetensors": b"x" * 10},
                              "b" * 40: {"config.json": b"same", "w.safetensors": b"y" * 20}}, shared={"config.json"})
        (m,) = rg.scan_hf_cache(self.root)
        self.assertEqual([r["bytes"] for r in m["revisions"]], [14, 24])
        self.assertEqual(m["disk_bytes"], 34)


class WhatADeleteRemoves(unittest.TestCase):
    """A stray revision is deleted with the blobs only it links to: a blob another revision
    shares stays, and so does a revision a ref names, which a load by name reads."""

    def setUp(self):
        import tempfile
        self.root = Path(tempfile.mkdtemp(prefix="registry-delete-"))
        self.addCleanup(__import__("shutil").rmtree, self.root, True)
        self.a, self.b = "a" * 40, "b" * 40

    def test_only_the_blobs_no_other_revision_shares(self):
        repo = fake_repo(self.root, {self.a: {"config.json": b"same", "w.safetensors": b"x" * 10},
                                     self.b: {"config.json": b"same", "w.safetensors": b"y" * 20}},
                         shared={"config.json"})
        plan = rg.deletion_plan(repo, self.b)
        self.assertNotIn("refused", plan)
        self.assertEqual([Path(b).name for b in plan["blobs"]], ["bbbb-w.safetensors"])
        self.assertEqual(plan["bytes"], 20)

    def test_a_revision_a_ref_names_is_refused(self):
        repo = fake_repo(self.root, {self.a: {"w.safetensors": b"x"}}, refs={"main": self.a})
        self.assertIn("refs/main", rg.deletion_plan(repo, self.a)["refused"])

    def test_malformed_ref_and_walk_error_refuse(self):
        from unittest.mock import patch
        repo = fake_repo(self.root, {self.a: {"w.safetensors": b"x"}}, refs={"main": "../escape"})
        self.assertIn("refused", rg.deletion_plan(repo, self.a))
        (repo / "refs" / "main").write_text(self.b)
        def fail(path, **kwargs):
            kwargs["onerror"](PermissionError("fixture"))
            return iter(())
        with patch.object(rg.os, "walk", fail):
            self.assertIn("refused", rg.deletion_plan(repo, self.a))

    def test_named_ref_is_missing_or_valid_never_an_alias(self):
        root = self.root / "refs"
        root.mkdir()
        main = root / "main"
        self.assertIsNone(rg.read_ref(main))
        main.write_text(self.a + "\n")
        self.assertEqual(rg.read_ref(main), self.a)
        main.write_text("../" + self.a)
        with self.assertRaises(ValueError):
            rg.read_ref(main)
        main.unlink()
        main.symlink_to(root / "missing")
        with self.assertRaises(OSError):
            rg.read_ref(main)

    def test_a_revision_not_in_the_cache_is_refused(self):
        repo = fake_repo(self.root, {self.a: {"w.safetensors": b"x"}})
        self.assertIn("refused", rg.deletion_plan(repo, self.b))
        self.assertIn("refused", rg.deletion_plan(repo, "../" + self.a))


class PinModelsCoversEveryLane(unittest.TestCase):
    """The registry knew the text lanes' checkpoints only: the image, video and Kolibri
    lanes' weights read as "other models", with no pin and no status, so nothing could say
    which of their revisions a lane serves and which is stray (found building the models
    view, 2026-10-14)."""

    def test_every_side_installer_pin_is_in_pin_models(self):
        seen = 0
        for f in SIDE_INSTALLERS:
            for var, repo in side_pins((REPO / where(f)).read_text()).items():
                seen += 1
                with self.subTest(f=f, var=var):
                    self.assertEqual(rg.PIN_MODELS.get(var), repo)
        self.assertEqual(seen, 8)   # the image and its Turbo, the video and its adapter, Kolibri twice, MiniMax-H3-Image and its text encoder

    def test_the_pins_are_read_where_every_lane_writes_them(self):
        self.assertTrue({where(f) for f in ("install.sh", "switch-model.sh", *SIDE_INSTALLERS)} <= set(rg.PIN_FILES), rg.PIN_FILES)
        for var in rg.PIN_MODELS:
            with self.subTest(var):
                self.assertTrue(any(re.search(rf"^\s*{var}=", (REPO / where(f)).read_text(), re.M) for f in rg.PIN_FILES),
                                f"{var} is pinned in none of {rg.PIN_FILES}")

    def test_the_pins_of_every_lane_the_registry_lists_are_known(self):
        # the embeddings lanes' revisions read "unmanaged" in Library, whatever the box pinned: their installers were in
        # neither list (review of v1.60.0)
        sys.path.insert(0, str(REPO))
        sys.path[1:1] = [str(REPO / d) for d in ("lanes", "servers", "clients", "tools", "bench")]  # v1.64.2: modules in their role's folder
        import lane_registry
        for name, lane in lane_registry.LANES.items():
            if lane["installer"] == "install-speech.sh":
                continue            # its recognizers' revisions are in the arms of a case, which check-pins.sh reads
            with self.subTest(name):
                self.assertIn(where(lane["installer"]), rg.PIN_FILES)
                pins = rg.parse_pins((REPO / where(lane["installer"])).read_text())
                self.assertTrue(pins)
                self.assertEqual(set(pins) - set(rg.PIN_MODELS), set())

    def test_a_side_lane_revision_is_pinned_or_stray(self):
        pins = rg.parse_pins((REPO / "lanes/install-kolibri.sh").read_text())
        models = rg.classify([{"repo_id": "Aleph-Alpha/Kolibri-1", "disk_bytes": 1,
                               "revisions": [{"rev": pins["KOLIBRI_FP8_REV"]}, {"rev": "f" * 40}]}], pins)
        self.assertTrue(models[0]["managed"])
        self.assertEqual([r["status"] for r in models[0]["revisions"]], ["pinned", "stray"])


    def test_a_revision_two_lanes_pin_is_named_by_the_lane_that_owns_it(self):
        # MiniMax-H3's commit: the video lane's checkpoint, and the MiniMax-H3-Image lane's text encoder (v1.50). The
        # first variable names it, as the pin files read in order: the later one overwrote it (review of v1.50)
        pins = {}
        for f in rg.PIN_FILES:
            pins.update(rg.parse_pins((REPO / where(f)).read_text()))
        rev = pins["VIDEO_MODEL_PIN_REV"]
        self.assertEqual(pins["IMAGE_H3_ENCODER_PIN_REV"], rev, "the two lanes pin one commit")
        models = rg.classify([{"repo_id": "MiniMaxAI/MiniMax-H3", "disk_bytes": 1, "revisions": [{"rev": rev}]}], pins)
        self.assertEqual((models[0]["revisions"][0]["status"], models[0]["revisions"][0]["pin"]),
                         ("pinned", "VIDEO_MODEL_PIN_REV"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
