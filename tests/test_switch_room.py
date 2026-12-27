#!/usr/bin/env python3
"""A switch checks for room before it downloads, and the cockpit gives it the time to.

switch-model.sh can download a whole checkpoint (22 to 136 GB), and a cockpit button can
start it: it checked no free space, blamed HF_TOKEN for any failed download, and the
cockpit's switch job timed out at 30 min, when a flash download alone takes about 23 at
the reference box's 89 MB/s (found in review, 2026-09-24). The switch's own lines run
here against a fake cache and a df stub.
"""
import os
import pathlib
import re
import subprocess
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
TEXT = (REPO / "switch-model.sh").read_text()
START = TEXT.index('DL_NEED_GB="$(ckpt_room_gb ')
BLOCK = TEXT[START:TEXT.index("DL_TOKEN_ARGS=()", START)]

# the room checks read free space through one function, defined once before every
# branch runs; every replay carries it in front of the block it exercises
_lines = TEXT.splitlines(keepends=True)
_at = next(i for i, ln in enumerate(_lines) if ln.startswith("dl_free_gb(){"))
DLFREE = "".join(_lines[_at:_at + 2])


def run(lane, free_gb, cached_gib=0.0, whole=False, raw_df=None):
    d = pathlib.Path(tempfile.mkdtemp(prefix="sw-room-"))
    blobs = d / "hf/hub/models--org--target/blobs"
    blobs.mkdir(parents=True)
    if cached_gib:
        with open(blobs / ("b" * 64), "wb") as f:
            f.truncate(int(cached_gib * 1024 ** 3))
    if whole:                                    # the target's revision whole in the cache
        (d / "hf/hub/models--org--target/snapshots/abc123").mkdir(parents=True)
        (d / "hf/hub/models--org--target/snapshots/abc123/model.safetensors").write_text("w")
    response = f'echo Avail; if [ "$1" = -B1 ]; then echo {free_gb * 1024 ** 3}; else echo {free_gb}G; fi'
    if raw_df is not None:
        response = raw_df
    (d / "df").write_text("#!/bin/sh\n" + response + "\n")
    (d / "df").chmod(0o755)
    script = ('set -euo pipefail\ndie(){ echo "DIE: $*"; exit 1; }\n'
              f'HF_CACHE="{d}/hf"; TARGET_REPO=org/target; TARGET_REV=abc123; TARGET_LANE={lane}\n. "{REPO}/lanes/lanes.sh"\n'
              + DLFREE + BLOCK + "echo ROOM-OK\n")
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30,
                       env={"PATH": f"{d}:/usr/bin:/bin"})
    return r.stdout + r.stderr


class ASwitchChecksForRoom(unittest.TestCase):
    def test_a_flash_switch_without_room_stops_before_anything(self):
        out = run("flash", free_gb=50)
        self.assertIn("DIE: not enough room", out)
        self.assertNotIn("ROOM-OK", out)

    def test_what_is_cached_comes_off_the_need(self):
        self.assertIn("ROOM-OK", run("flash", free_gb=60, cached_gib=126))

    def test_a_checkpoint_already_whole_asks_for_nothing_but_what_its_patches_write(self):
        # 1, as install.sh asks; 10 until v1.59.1, and 180 less what the blobs hold before that (54 for a
        # whole flash checkpoint, found in review, 2026-10-15): with 2 GiB left on the reference box's
        # cache disk, no Load of a lane already there could pass (2026-11-30)
        for lane in ("flash", "27b"):
            self.assertIn("ROOM-OK", run(lane, 1, whole=True))
            self.assertIn("DIE: not enough room", run(lane, 0, whole=True))

    def test_a_27b_switch_with_room_goes_on(self):
        self.assertIn("ROOM-OK", run("27b", free_gb=100))


    # D-P23-10: actual ordinary regressions for the shared floor/UNKNOWN guard.
    def assert_unusable_space_refused(self, response):
        out = run("flash", 1, whole=True, raw_df=response)
        self.assertIn("DIE: not enough room", out)
        self.assertNotIn("ROOM-OK", out)

    def test_sub_gib_is_not_rounded_up(self):
        self.assert_unusable_space_refused(
            'echo Avail; if [ "$1" = -B1 ]; then echo 1073741823; else echo 1G; fi')

    def test_negative_space_is_unknown(self):
        self.assert_unusable_space_refused('echo Avail; echo -1; exit 0')

    def test_failed_df_output_is_unknown(self):
        self.assert_unusable_space_refused('echo Avail; echo 1; exit 1')


VID_START = TEXT.index('VID_WANT_GB="$(grep')
VID_END = TEXT.index("  # ckpt-fetch.py, the one fetch", VID_START)
VID_BLOCK = TEXT[VID_START:VID_END]


def run_video(free_gb, cached_gib=0.0, caches_there=False, home_disk_gb=None, repo_dir=REPO, whole=False, same_device=False, raw_df=None, stat_body=None, invalid_blob=False):
    """home_disk_gb: $HOME on another disk than the cache, with that free (df and stat stubs); repo_dir:
    where the switch reads install-video.sh; whole: the fl2va partition is whole in the cache."""
    d = pathlib.Path(tempfile.mkdtemp(prefix="sw-room-"))
    blobs = d / "hf/hub/models--MiniMaxAI--MiniMax-H3/blobs"
    blobs.mkdir(parents=True)
    if whole:
        snap = d / "hf/hub/models--MiniMaxAI--MiniMax-H3/snapshots/abc123"
        (snap / "FL2VA/transformer").mkdir(parents=True)
        (snap / "model_index.json").write_text("{}")
        (snap / "FL2VA/transformer/config.json").write_text("{}")
        (snap / "FL2VA/transformer/model.safetensors").write_text("w")
    if cached_gib:
        with open(blobs / ("b" if invalid_blob else "b" * 64), "wb") as f:
            f.truncate(int(cached_gib * 1024 ** 3))
    (d / "home").mkdir(exist_ok=True)
    # the two caches the runtime writes at its first start, already written (lanes.sh)
    if caches_there:
        for sub, gib in (("sglang/diffusion/host_spill", 12), ("sgl_diffusion/decode_dtype_store", 5)):
            (d / "home/.cache" / sub).mkdir(parents=True)
            with open(d / "home/.cache" / sub / "w.bin", "wb") as f:
                f.truncate(gib * 1024 ** 3)
    (d / "df").write_text(f"#!/bin/sh\necho Avail; if [ \"$1\" = -B1 ]; then echo {free_gb * 1024 ** 3}; else echo {free_gb}G; fi\n")
    if home_disk_gb is not None:
        (d / "home").mkdir(exist_ok=True)
        (d / "df").write_text('#!/bin/bash\necho Avail\ncase "${@: -1}" in ' + f'"{d}/home"*) if [ "$1" = -B1 ]; then echo {home_disk_gb * 1024 ** 3}; else echo {home_disk_gb}G; fi ;; *) if [ "$1" = -B1 ]; then echo {free_gb * 1024 ** 3}; else echo {free_gb}G; fi ;; esac\n')
        (d / "stat").write_text('#!/bin/bash\ncase "${@: -1}" in ' + f'"{d}/home"*) echo 2 ;; *) echo 1 ;; esac\n')
        (d / "stat").chmod(0o755)
    if same_device or stat_body:
        (d / "stat").write_text("#!/bin/sh\n" + (stat_body or "echo 1") + "\n")
        (d / "stat").chmod(0o755)
    if raw_df:
        (d / "df").write_text("#!/bin/sh\n" + raw_df + "\n")
    (d / "df").chmod(0o755)
    script = ('set -euo pipefail\ndie(){ echo "DIE: $*"; exit 1; }\n'
              f'REPO_DIR="{repo_dir}"; HF_CACHE="{d}/hf"; HOME="{d}/home"; VID_MODEL=MiniMaxAI/MiniMax-H3; '
              f'VID_MODEL_DIR="{d}/hf/hub/models--MiniMaxAI--MiniMax-H3"; VID_REV=abc123; VID_VARIANT=fl2va\n. "{REPO}/lanes/lanes.sh"\n'
              + DLFREE + VID_BLOCK + 'echo "NEED=$VID_WANT_GB"; echo ROOM-OK\n')
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30,
                       env={"PATH": f"{d}:/usr/bin:/bin"})
    return r.stdout + r.stderr


H3_START = TEXT.index('H3_HAVE_B="$(')
H3_END = TEXT.index('nothing was changed). Free some space first, or point HF_HOME at a bigger disk."', H3_START)
H3_BLOCK = TEXT[H3_START:TEXT.index("\n", H3_END) + 1]


def run_h3(free, *, whole=False, encoder=None, entries=(), aliases=(), raw_df=None,
           alternate_home=False):
    """Replay only the actual H3 admission block, with sparse tempdir fixtures."""
    with tempfile.TemporaryDirectory(prefix="sw-h3-room-") as tmp:
        d = pathlib.Path(tmp)
        root = d / ("selected-hf" if alternate_home else "hf")
        hub = root / "hub"
        model = hub / "models--MiniMaxAI--MiniMax-H3-Image"
        snap = model / "snapshots/abc123"
        (snap / "transformer").mkdir(parents=True)
        for f in ("model_index.json", "transformer/config.json"):
            (snap / f).write_text("{}")
        if whole:
            (snap / "transformer/model.safetensors").write_text("w")
        if encoder:
            enc = hub / "models--MiniMaxAI--MiniMax-H3/snapshots/enc1" / encoder
            enc.mkdir(parents=True)
            (enc / "model.safetensors.index.json").write_text('{"weight_map": {"a": "1.safetensors"}}')
            (enc / "1.safetensors").write_text("w")
        blobs = model / "blobs"
        blobs.mkdir()
        for name, gib, mtime in entries:
            with (blobs / name).open("wb") as f:
                f.truncate(gib * 1024 ** 3)
            os.utime(blobs / name, (mtime, mtime))
        for name, source in aliases:
            (blobs / name).hardlink_to(blobs / source)
        # For an installed unit with another HF_HOME, the default cache must not
        # supply either credit or free space. Fail the df stub on the wrong path.
        response = raw_df if raw_df is not None else (
            f'case "${{@: -1}}" in "{root}") echo Avail; echo {free * 1024 ** 3};; *) exit 1;; esac')
        (d / "df").write_text("#!/bin/bash\n" + response + "\n")
        (d / "df").chmod(0o755)
        script = ('set -euo pipefail\ndie(){ echo "DIE: $*"; exit 1; }\n'
                  f'HF_CACHE="{d}/hf"; H3_HF="{root if alternate_home else ""}"; H3_MODEL=MiniMaxAI/MiniMax-H3-Image; H3_REV=abc123; WEIGHTS_GB=64; ENCODER_GB=63\n'
                  f'H3_MODEL_DIR="{model}"\n'
                  f'IMAGE_H3_ENCODER_PIN=MiniMaxAI/MiniMax-H3; IMAGE_H3_ENCODER_PIN_REV=enc1\n. "{REPO}/lanes/lanes.sh"\n'
                  + DLFREE + H3_BLOCK + 'echo "NEED=$H3_NEED"; echo ROOM-OK\n')
        return subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30,
                              env={"PATH": f"{d}:/usr/bin:/bin"})


class TheH3ImageSwitchChecksForRoomToo(unittest.TestCase):
    def assert_room(self, free, need, ok, **kwargs):
        r = run_h3(free, **kwargs)
        out = r.stdout + r.stderr
        if ok:
            self.assertEqual(r.returncode, 0, out)
            self.assertIn("ROOM-OK", out)
            self.assertIn(f"NEED={need}\n", out)
        else:
            self.assertNotEqual(r.returncode, 0, out)
            self.assertIn("DIE: not enough room", out)
            self.assertIn(f"about {need} GiB needed (nothing was changed)", out)
            self.assertNotIn("ROOM-OK", out)

    def test_weights_already_whole_ask_for_nothing_but_their_small_files(self):
        # 10 until v1.59.1, with nothing to fetch (2026-11-30)
        for whole, encoder, free, need, ok in (
            (True, "text_encoder", 2, 1, True), (True, None, 2, 64, False),
            (False, "text_encoder", 2, 64, False),
        ):
            with self.subTest(whole=whole, encoder=encoder):
                self.assert_room(free, need, ok, whole=whole, encoder=encoder)

    def test_unrelated_blob_does_not_grant_room(self):
        self.assert_room(10, 64, False, encoder="text_encoder",
                         entries=(("unrelated", 64, 1),))
        self.assert_room(64, 64, True, encoder="text_encoder",
                         entries=(("unrelated", 64, 1),))

    def test_stale_partial_and_final_are_not_added(self):
        b = "a" * 64
        for entries in (
            ((b + ".11111111.incomplete", 54, 1), (b + ".22222222.incomplete", 4, 2)),
            ((b, 4, 1), (b + ".incomplete", 54, 2)),
        ):
            with self.subTest(entries=entries):
                self.assert_room(10, 60, False, encoder="text_encoder", entries=entries)

    def test_aliases_are_credited_only_once(self):
        b = "a" * 64
        self.assert_room(10, 37, False, encoder="text_encoder",
                         entries=((b, 27, 1),), aliases=(("b" * 64, b),))

    def test_valid_partial_and_encoder_budget_are_preserved(self):
        entries = (("a" * 64 + ".incomplete", 54, 1),)
        for folder in ("text_encoder", "FL2VA/text_encoder", "Ref2VA/text_encoder"):
            with self.subTest(folder=folder):
                self.assert_room(10, 10, True, encoder=folder, entries=entries)
                self.assert_room(9, 10, False, encoder=folder, entries=entries)
        self.assert_room(72, 73, False, entries=entries)
        self.assert_room(73, 73, True, entries=entries)
        self.assert_room(127, 127, True)

    def test_selected_hf_home_and_unknown_free_space(self):
        self.assert_room(64, 64, True, encoder="text_encoder", alternate_home=True)
        for raw in ("echo Avail; echo 1073741823",
                    "echo Avail; echo -1", "echo Avail; echo 1073741824; exit 1"):
            with self.subTest(raw=raw):
                self.assert_room(1, 1, False, whole=True, encoder="text_encoder", raw_df=raw)


class TheVideoSwitchChecksForRoomToo(unittest.TestCase):
    """145 GB of fl2va weights behind a button, under a serving engine: the video
    branch skipped the room check the text branch had learned (reviews, 2026-09-28).
    The need is read from install-video.sh, so the two files drift together."""

    def test_a_video_switch_without_room_stops_before_anything(self):
        # this box's real numbers of 2026-09-28: 90 GB free, empty cache, 145 needed
        out = run_video(free_gb=90)
        self.assertIn("DIE: not enough room", out)
        self.assertNotIn("ROOM-OK", out)

    def test_the_complete_cache_of_a_real_box_answers_without_a_die(self):
        self.assertIn("ROOM-OK", run_video(free_gb=90, cached_gib=135))

    def test_a_partition_already_whole_asks_for_nothing_but_its_small_files(self):
        # it asked 10 of a cache whose disk had 2 left, with nothing to fetch (2026-11-30)
        self.assertIn("ROOM-OK", run_video(free_gb=2, caches_there=True, whole=True))
        self.assertIn("DIE: not enough room", run_video(free_gb=2, caches_there=True))

    def test_a_video_switch_with_room_goes_on(self):
        self.assertIn("ROOM-OK", run_video(free_gb=200))

    def test_the_caches_of_its_first_start_count_with_the_checkpoint(self):
        # 150 GB free, nothing cached: 135 for the checkpoint passed, and its first start then
        # wrote 17 more onto a disk with 15 left (found in review, 2026-10-15); written already,
        # they take nothing more
        out = run_video(free_gb=150)
        self.assertIn("DIE: not enough room", out)
        self.assertIn("12 for the runtime's transformed weights; 5 for the decoder's converted weights", out)
        out = run_video(free_gb=150, caches_there=True)
        self.assertIn("NEED=135", out)
        self.assertIn("ROOM-OK", out)

    def test_the_caches_on_another_disk_are_summed_there(self):
        # $HOME on its own disk with 15 GB free: 12 and 5 passed one by one (found in review,
        # 2026-10-15)
        out = run_video(free_gb=200, home_disk_gb=16)
        self.assertIn("DIE: not enough room or unknown disk for the video lane's first start", out)
        self.assertIn("needs about 17 GiB there", out)
        # each folder named, not the last one alone (found in review, 2026-10-15)
        self.assertIn("/home/.cache/sglang/diffusion/host_spill and ", out)
        self.assertIn("/home/.cache/sgl_diffusion/decode_dtype_store, and this lane", out)
        self.assertIn("NEED=135", run_video(free_gb=200, home_disk_gb=17))
        self.assertIn("16 GiB free", out)

    def test_same_device_minimum_and_unknown(self):
        out = run_video(200, home_disk_gb=1, same_device=True)
        self.assertIn("1 GiB free", out)
        self.assertIn("needs about 152 GiB", out)
        self.assertNotIn("ROOM-OK", out)
        for raw in ('echo Avail; case "$*" in *home*) exit 1;; *) echo 214748364800;; esac',
                    'echo Avail; case "$*" in *home*) echo 214748364800;; *) exit 1;; esac',
                    'echo Avail; echo -1', 'echo Avail; echo 1073741823'):
            with self.subTest(raw=raw):
                out = run_video(200, raw_df=raw, same_device=True)
                self.assertIn("DIE: not enough room", out)
                self.assertNotIn("ROOM-OK", out)

    def test_missing_device_and_invalid_blob(self):
        for out in (run_video(200, stat_body="echo bogus"),
                    run_video(90, cached_gib=135, invalid_blob=True)):
            self.assertIn("DIE: not enough room", out)
            self.assertNotIn("ROOM-OK", out)

    def test_without_install_video_sh_it_asks_the_same_room(self):
        # its fallback, when install-video.sh or its WEIGHTS_GB line cannot be read, is that number in
        # GiB: it said 145, the GB install-video.sh counted before v1.20.0 (found 2026-11-10)
        want = re.search(r"^WEIGHTS_GB=(\d+);", (REPO / "lanes/install-video.sh").read_text(), re.M).group(1)
        with tempfile.TemporaryDirectory(prefix="sw-room-norepo-") as nowhere:
            out = run_video(free_gb=200, caches_there=True, repo_dir=nowhere)
        self.assertIn("install-video.sh: No such file", out, "the switch did not look where it was pointed")
        self.assertIn(f"NEED={want}", out)
        self.assertIn("ROOM-OK", out)


class TheCockpitGivesItTheTime(unittest.TestCase):
    def test_the_switch_job_outlives_a_flash_download(self):
        cockpit = (REPO / "dashboard/cockpit.py").read_text()
        block = cockpit[cockpit.index('"switch": {'):]
        # ended for not moving, not for taking long (2026-11-30): its cap is a day, and an hour of nothing ends it
        self.assertEqual(re.search(r'"timeout":\s*(.+?),\n', block).group(1), 'JOB_CAP_S, "idle": JOB_IDLE_S')
        idle, cap = map(int, re.search(r"(?m)^JOB_IDLE_S, JOB_CAP_S = (\d+), (\d+)$", cockpit).groups())
        self.assertGreaterEqual(cap, 12 * 3600, "145 GB at 4 MB/s is 10 h")
        self.assertGreaterEqual(idle, 1800, "a layer of an image, a copy of 33 GB say nothing for long")


if __name__ == "__main__":
    unittest.main(verbosity=2)
