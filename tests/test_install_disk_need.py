#!/usr/bin/env python3
"""install.sh measures what is left to download, on the disk it will land on.

huggingface_hub creates a checkpoint's snapshot folder before the first byte of its
first file (file_download.py, 1.31.0, the version in the pinned image), and install.sh
read "a snapshot folder exists" as "the checkpoint is cached": its disk need dropped from
180 to 10 GB, so a flash download interrupted at 74 GB of 124, then resumed, was checked
against 10 and could fill the disk. The PLE table the flash lane writes at every boot
(47.7 GiB) was checked against HF_CACHE's disk, never PLE_DIR's (found in review,
2026-09-24).

The installer's own lines run here against a fake cache, with df and stat answered by
stubs where a test needs two disks.
"""
import json
import pathlib
import subprocess
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
TEXT = (REPO / "install.sh").read_text()
START = TEXT.index("NEED_GB=45; DOCKER_NEED_GB=")      # its value is TheRoomCoversAPullsPeak's
END = TEXT.index("\n# A secondary run shares the port", START)
BLOCK = TEXT[START:END]
SHARDS = [f"model-0000{i}-of-00004.safetensors" for i in range(1, 5)]


def cache(root, shards_done, blob_gb=0.0, index=True):
    """A repo folder the way huggingface_hub leaves it: blobs, and a snapshot whose
    files are links to them, a link appearing only once its blob is whole."""
    repo = root / "hub" / "models--org--model"
    snap = repo / "snapshots" / "abc123"
    blobs = repo / "blobs"
    snap.mkdir(parents=True)
    blobs.mkdir(parents=True)
    if index:
        (snap / "model.safetensors.index.json").write_text(json.dumps(
            {"weight_map": {f"t{i}": s for i, s in enumerate(SHARDS)}}))
    for i, s in enumerate(SHARDS[:shards_done]):
        (blobs / f"b{i}").write_bytes(b"x")
        (snap / s).symlink_to(f"../../blobs/b{i}")
    if blob_gb:
        with open(blobs / ("a" * 64 + ".incomplete"), "wb") as f:
            f.truncate(int(blob_gb * 1024 ** 3))       # sparse: the legacy logical resume estimate
    return root


def run(lane, root, free_gb=1000, ple_other_disk=None, draft="", *,
        docker_free=None, same_device=False, raw_df=None, stat_body=None,
        units=0, docker_info=None, image_cached=False, shared_other=False):
    t = pathlib.Path(tempfile.mkdtemp(prefix="disk-need-bin-"))
    ple = root / ("otherdisk" if ple_other_disk is not None else "ple")
    ple.mkdir(exist_ok=True)
    if ple_other_disk is not None:
        ple = ple / "ple"
        ple.mkdir(exist_ok=True)
    docker = root / ("otherdisk/docker" if shared_other else "docker")
    docker.mkdir(parents=True, exist_ok=True)
    devices = ('case "$*" in *otherdisk*) echo 99;; *docker*) echo 2;; *) echo 1;; esac'
               if not same_device else "echo 1")
    df = f'''echo Avail
case "$*" in
  *docker*) echo {(docker_free if docker_free is not None else (ple_other_disk if shared_other else free_gb)) * 1024 ** 3} ;;
  *otherdisk*) echo {(ple_other_disk if ple_other_disk is not None else free_gb) * 1024 ** 3} ;;
  *) echo {free_gb * 1024 ** 3} ;;
esac'''
    info = docker_info if docker_info is not None else f'echo "{docker}"; exit 0'
    fake = f'''case "$1 $2" in
      "info --format") {info} ;;
      "image inspect") exit {0 if image_cached else 1} ;;
      *) exit 1 ;;
    esac'''
    for name, body in (("stat", stat_body or devices), ("df", raw_df or df), ("docker", fake)):
        (t / name).write_text("#!/bin/sh\n" + body + "\n")
        (t / name).chmod(0o755)
    script = (f'PATH="{t}:$PATH"\nset -euo pipefail\ndie(){{ echo "DIE: $*"; exit 1; }}\n. "{REPO}/lanes/lanes.sh"\n'
              f'HF_CACHE="{root}"; MODEL_REPO=org/model; MODEL_REV=abc123; LANE={lane}; DRAFT2_REPO={draft}; DRAFT2_REV=d\n'
              f'PLE_DIR="{ple}"; UNITS_ONLY={units}; IMAGE=i; FLASH_IMAGE=f\n'
              + BLOCK + '\necho "NEED=$NEED_GB PLE=$PLE_NEED_GB DOCKER=$DOCKER_NEED_GB"\n')
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=60)
    out = r.stdout + r.stderr
    for ln in out.splitlines():
        if ln.startswith("NEED="):
            return int(ln.split()[0][5:]), out
    return None, out


class TheNeedIsWhatIsLeft(unittest.TestCase):
    def tmp(self):
        return pathlib.Path(tempfile.mkdtemp(prefix="disk-need-"))

    def test_a_snapshot_folder_alone_is_not_a_cached_checkpoint(self):
        need, out = run("27b", cache(self.tmp(), shards_done=0))
        self.assertEqual(need, 45, out)

    def test_a_whole_checkpoint_asks_for_nothing_but_what_its_patches_write(self):
        # 10 until v1.59.1: a box whose cache disk is full of whole checkpoints (2 GiB left on the reference box,
        # 2026-11-30) could not update at all, though nothing was to come
        for lane in ("27b", "flash"):
            root = cache(self.tmp(), shards_done=4)
            (root / "ple").mkdir()
            (root / "ple" / "ple_table_0.bin").write_text("t")      # (the flash lane's table is there)
            need, out = run(lane, root)
            self.assertEqual(need, 1, out)

    def test_a_27b_whose_draft_is_still_to_come_asks_its_room(self):
        root = cache(self.tmp(), shards_done=4)
        need, out = run("27b", root, draft="org/draft")
        self.assertEqual(need, 10, out)
        snap = root / "hub" / "models--org--draft" / "snapshots" / "d"
        snap.mkdir(parents=True)
        (snap / "model.safetensors").write_text("w")
        need, out = run("27b", root, draft="org/draft")
        self.assertEqual(need, 1, out)

    def test_an_interrupted_download_is_charged_what_is_left(self):
        """The 2026-09-18 case: 74 GB of the flash checkpoint in cache, no PLE table yet."""
        need, out = run("flash", cache(self.tmp(), shards_done=2, blob_gb=74))
        self.assertEqual(need, 180 - 74, out)
        self.assertIn("PLE=50", out)

    def test_a_single_file_checkpoint_counts_when_its_file_is_there(self):
        root = cache(self.tmp(), shards_done=0, index=False)
        snap = root / "hub/models--org--model/snapshots/abc123"
        (root / "hub/models--org--model/blobs/whole").write_bytes(b"x")
        (snap / "model.safetensors").symlink_to("../../blobs/whole")
        need, out = run("27b", root)
        self.assertEqual(need, 1, out)


class ThePleTableIsCheckedOnItsOwnDisk(unittest.TestCase):
    def test_a_ple_dir_on_a_full_disk_is_refused(self):
        root = cache(pathlib.Path(tempfile.mkdtemp(prefix="disk-need-")), shards_done=4)
        need, out = run("flash", root, ple_other_disk=20)
        self.assertIsNone(need, out)
        self.assertIn("PLE_DIR", out)

    def test_a_ple_dir_on_its_own_roomy_disk_adds_nothing_here(self):
        root = cache(pathlib.Path(tempfile.mkdtemp(prefix="disk-need-")), shards_done=4)
        need, out = run("flash", root, ple_other_disk=500)
        self.assertEqual(need, 1, out)


class ThePleTableAndTheImageOnOneDisk(unittest.TestCase):
    """The cache on a disk of its own (the reference box's SSD), Docker's images and the PLE table
    on the home disk: their needs add up there. Checked apart, 60 GB free passed 50 for the table
    and 49 for the image (found in review, 2026-10-15)."""
    def run_section(self, other_free):
        root = cache(pathlib.Path(tempfile.mkdtemp(prefix="disk-need-")), shards_done=4)
        return run("flash", root, ple_other_disk=other_free, shared_other=True)[1]

    def test_their_sum_is_asked_on_their_disk(self):
        out = self.run_section(98)
        self.assertIn("needs about 99 GiB there", out)
        self.assertIn("50 for the flash lane's PLE table; 49 for the 32 GiB Docker image", out)
        self.assertIn("NEED=1 PLE=50 DOCKER=49", self.run_section(99))


class RootRoomBoundary(unittest.TestCase):
    def root(self):
        return cache(pathlib.Path(tempfile.mkdtemp(prefix="root-room-")), 4)

    def test_same_device_minimum(self):
        need, out = run("27b", self.root(), free_gb=100, docker_free=54, same_device=True)
        self.assertIsNone(need, out)
        self.assertIn("54 GiB free", out)
        self.assertIn("about 55 GiB", out)
        self.assertEqual(run("27b", self.root(), free_gb=100, docker_free=55, same_device=True)[0], 1)

    def test_unknown_is_sticky_and_sub_gib_is_not_rounded_up(self):
        for raw in ('echo Avail; echo -1', 'echo Avail; echo 9999999999999999999',
                    'echo Avail; echo 1073741823',
                    'echo Avail; echo 107374182400; exit 1',
                    'echo Avail; case "$*" in *docker*) echo 107374182400;; *) exit 1;; esac',
                    'echo Avail; case "$*" in *docker*) exit 1;; *) echo 107374182400;; esac'):
            with self.subTest(raw=raw):
                need, out = run("27b", self.root(), same_device=True, raw_df=raw)
                self.assertIsNone(need, out)
                self.assertIn("DIE:", out)

    def test_unknown_device_and_docker_root(self):
        for options in ({"stat_body": "echo 1; exit 1"}, {"stat_body": "echo invalid"},
                        {"docker_info": "echo /var/lib/docker; exit 1"},
                        {"docker_info": "echo relative; exit 0"}):
            with self.subTest(options=options):
                need, out = run("27b", self.root(), **options)
                self.assertIsNone(need, out)
                self.assertIn("unknown", out)

    def test_units_only_needs_no_disk_observation(self):
        need, out = run("flash", self.root(), units=1, raw_df="exit 5",
                        stat_body="exit 5", docker_info="exit 5")
        self.assertEqual(need, 0, out)
        self.assertIn("PLE=0 DOCKER=0", out)

    def test_invalid_partial_is_not_credit(self):
        root = cache(pathlib.Path(tempfile.mkdtemp(prefix="root-room-")), 0)
        with open(root / "hub/models--org--model/blobs/invalid.incomplete", "wb") as f:
            f.truncate(100 * 1024 ** 3)
        self.assertEqual(run("27b", root)[0], 45)


if __name__ == "__main__":
    unittest.main(verbosity=2)
