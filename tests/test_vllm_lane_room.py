#!/usr/bin/env python3
"""A vLLM lane's room check counts the checkpoints in the unit df counts free space in.

vllm-lane.sh's vlane_room took the checkpoints' share in GB of 10^9 bytes, added the image's
in GiB, and held the sum against df -BG, which counts GiB: a Kolibri-1 install (79 GB of
checkpoint, 32 GiB for the image's pull) asked for 111 GiB free where 106 hold it, and the
Nemotron lanes the same five GiB too many (found in review, 2026-10-16). Every other room check
of the repo counts in GiB (install.sh, install-image.sh, install-video.sh, lanes.sh). The
function runs here as the installers source it, against a fake cache, df and docker.
"""
import os
import pathlib
import subprocess
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
GIB = 1024 ** 3


def run(weights_gb, image_gb, free_gib, cached_bytes=0, mode="full", image_here=False, docker_free="same", devices=None, layout=None, repos=("org/model",)):
    d = pathlib.Path(tempfile.mkdtemp(prefix="vlane-room-"))
    blobs = d / "hf/hub/models--org--model/blobs"
    blobs.mkdir(parents=True)
    (d / "docker-root").mkdir()
    if cached_bytes:
        with open(blobs / ("b" * 64), "wb") as f:
            f.truncate(cached_bytes)
    if layout:
        layout(blobs)
    (d / "bin").mkdir()
    def answer(gib):
        return "exit 1" if gib is None else f'printf "Avail\\n{gib * GIB}\\n"'
    if docker_free == "same":
        docker_free = free_gib
    (d / "bin/df").write_text('#!/bin/bash\ncase "${@: -1}" in\n'
                              f'  "{d}/docker-root") {answer(docker_free)} ;;\n'
                              f'  *) {answer(free_gib)} ;;\nesac\n')
    if devices is not None:
        def device(value):
            return "exit 1" if value is None else f"echo {value}"
        (d / "bin/stat").write_text('#!/bin/bash\ncase "${@: -1}" in\n'
                                    f'  "{d}/docker-root") {device(devices[1])} ;;\n'
                                    f'  *) {device(devices[0])} ;;\nesac\n')
        (d / "bin/stat").chmod(0o755)
    (d / "bin/docker").write_text(
        "#!/bin/sh\n"
        f'[ "$1" = info ] && {{ echo "{d}/docker-root"; exit 0; }}\n'
        f'[ "$1 $2" = "image inspect" ] && exit {0 if image_here else 1}\n'
        "exit 1\n")
    for f in ("df", "docker"):
        (d / "bin" / f).chmod(0o755)
    script = ('set -euo pipefail\ndie(){ echo "DIE: $*"; exit 1; }\n'
              f'. "{REPO}/lanes/lanes.sh"\n. "{REPO}/lanes/vllm-lane.sh"\n'
              f'HF_CACHE="{d}/hf"; WEIGHTS_GB={weights_gb}; IMAGE_GB={image_gb}; LOCAL_IMAGE=local:tag\n'
              f'MODE={mode}; VLANE=kolibri; ENGINE_BIND=127.0.0.1; PORT=30000\n'
              f'vlane_room base:tag {" ".join(repos)}\n'
              'echo "NEED weights=$WEIGHTS_NEED image=$IMAGE_NEED"\necho ROOM-OK\n')
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30,
                       env={"PATH": f"{d}/bin:/usr/bin:/bin", "HOME": str(d)})
    return r.stdout + r.stderr


class AVllmLaneCountsItsRoomInOneUnit(unittest.TestCase):
    def test_the_checkpoints_share_is_in_gib_rounded_up(self):
        # 79 GB is 73.6 GiB: 74 once rounded up, never 79
        self.assertIn("NEED weights=74 image=32", run(79, 32, 0, mode="units"))
        # Bolt's 26 GB and Super VL's 77
        self.assertIn("NEED weights=25 image=35", run(26, 35, 0, mode="units"))
        self.assertIn("NEED weights=72 image=35", run(77, 35, 0, mode="units"))

    def test_the_free_space_that_holds_the_install_is_enough(self):
        # 74 + 32 GiB on one disk: 106 GiB free holds it, 105 does not
        out = run(79, 32, 106)
        self.assertIn("ROOM-OK", out, out)
        out = run(79, 32, 105)
        self.assertIn("DIE: 105 GiB free on the disk of", out)
        self.assertIn("this needs about 106 GiB (74 for the checkpoint, 32 for the image)", out)

    def test_what_the_cache_holds_comes_off_by_bytes(self):
        # 40 GB of the 79 already there: 39 GB, 36.3 GiB, so 37 left to fetch
        self.assertIn("NEED weights=37 image=32", run(79, 32, 0, cached_bytes=40_000_000_000, mode="units"))
        # all of it there: nothing to fetch, whatever the rounding
        self.assertIn("NEED weights=0 image=32", run(79, 32, 0, cached_bytes=79_000_000_000, mode="units"))
        self.assertIn("NEED weights=0 image=32", run(79, 32, 0, cached_bytes=80 * GIB, mode="units"))

    def test_invalid_and_stale_partial_do_not_reduce_demand(self):
        def layout(blobs):
            for name in ("foreign", "b" * 64 + ".incomplete", "c" * 64 + ".incomplete"):
                with open(blobs / name, "wb") as f:
                    f.truncate(40_000_000_000)
            # A final slot exists but is not a valid regular blob.
            (blobs / ("c" * 64)).mkdir()
        self.assertIn("NEED weights=37 image=32", run(79, 32, 0, cached_bytes=40_000_000_000,
                                                    mode="units", layout=layout))

    def test_a_shared_inode_is_not_credit_twice_across_repos(self):
        def layout(blobs):
            other = blobs.parent.parent / "models--org--other" / "blobs"
            other.mkdir(parents=True)
            os.link(blobs / ("b" * 64), other / ("b" * 64))
        self.assertIn("NEED weights=37 image=32", run(79, 32, 0, cached_bytes=40_000_000_000,
                                                    mode="units", layout=layout, repos=("org/model", "org/other")))

    def test_the_line_that_says_it_fits_gives_the_download_in_gb(self):
        # the check counts 74 GiB, and the line still says what is downloaded: 79 GB, 39 of 40 cached
        self.assertIn("checkpoint about 79 GB to download into", run(79, 32, 106))
        self.assertIn("checkpoint about 39 GB to download into", run(79, 32, 106, cached_bytes=40_000_000_000))
        self.assertIn("checkpoint already cached into", run(79, 32, 106, cached_bytes=79_000_000_000))

    def test_an_image_already_here_needs_no_room(self):
        out = run(79, 32, 74, image_here=True)
        self.assertIn("NEED weights=74 image=0", out)
        self.assertIn("ROOM-OK", out)


    def test_same_device_uses_both_observations(self):
        for a, b in ((106, 105), (105, 106), (106, None), (None, 106)):
            with self.subTest(a=a, b=b):
                out = run(79, 32, a, docker_free=b, devices=(42, 42))
                self.assertIn("DIE:", out)
                self.assertNotIn("ROOM-OK", out)
        self.assertIn("ROOM-OK", run(79, 32, 106, docker_free=110, devices=(42, 42)))

    def test_device_identity_must_be_known_when_summing(self):
        for devices in ((None, None), (None, 42), (42, None), ("garbage", "garbage")):
            with self.subTest(devices=devices):
                out = run(79, 32, 106, devices=devices)
                self.assertIn("DIE: unknown disk device", out)
                self.assertNotIn("ROOM-OK", out)

    def test_separate_devices_do_not_share_capacity(self):
        self.assertIn("ROOM-OK", run(79, 32, 74, docker_free=32, devices=(42, 43)))
        self.assertIn("DIE:", run(79, 32, 100, docker_free=31, devices=(42, 43)))
        self.assertIn("DIE:", run(79, 32, 73, docker_free=100, devices=(42, 43)))

    def test_zero_demand_does_not_query_unused_device(self):
        self.assertIn("ROOM-OK", run(79, 32, None, docker_free=32, mode="prepare", devices=(None, 42)))
        self.assertIn("ROOM-OK", run(79, 32, 74, docker_free=None, image_here=True, devices=(42, None)))
        self.assertIn("ROOM-OK", run(79, 32, None, docker_free=None, mode="prepare", image_here=True, devices=(None, None)))


class SharedDiskRoom(unittest.TestCase):
    """Exercise the original shared shell functions with synthetic df/stat results."""

    def probe(self, commands):
        with tempfile.TemporaryDirectory(prefix="shared-room-") as tmp:
            root = pathlib.Path(tmp)
            for name in ("a", "b", "c"):
                (root / name).mkdir()
            script = (
                'set -euo pipefail\n'
                'die(){ echo "DIE: $*"; exit 1; }\n'
                f'. "{REPO}/lanes/lanes.sh"\n'
                f'cd "{root}"\n' + commands
            )
            return subprocess.run(["bash", "-c", script], capture_output=True, text=True,
                                  timeout=15, env={"PATH": "/usr/bin:/bin", "HOME": tmp})

    def test_hf_estimate_never_credits_failed_or_invalid_helper_output(self):
        for raw, rc, expected in (("42", 0, 42), ("42", 1, 0), ("-1", 0, 0),
                                  ("1+2", 0, 0), ("9223372036854775808", 0, 0),
                                  ("1\\n2", 0, 0), ("", 0, 0)):
            with self.subTest(raw=raw, rc=rc):
                result = self.probe(f'python3(){{ printf "{raw}\\n"; return {rc}; }}\n'
                                    'hf_repo_bytes a')
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), str(expected))

    def test_available_bytes_are_floored_to_gib(self):
        for raw, expected in (("0", "0"), (str(GIB - 1), "0"),
                              (str(GIB), "1"), (str(2 * GIB - 1), "1"),
                              ("9223372036854775807", "8589934591")):
            with self.subTest(raw=raw):
                r = self.probe(f'df(){{ [ "$1" = -B1 ] || return 1; printf "Avail\\n  {raw}\\n"; }}\n'
                               'printf "<%s>\\n" "$(free_gb_at a/future)"')
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(r.stdout.strip(), f"<{expected}>")

    def test_failed_or_invalid_df_is_unknown(self):
        for result, rc in (("-1", 0), ("12G", 0), ("1 2", 0), ("1\\n2", 0),
                           ("9223372036854775808", 0), ("", 0),
                           (str(GIB), 1)):
            with self.subTest(result=result, rc=rc):
                r = self.probe(f'df(){{ printf "Avail\\n{result}\\n"; return {rc}; }}\n'
                               'printf "<%s>\\n" "$(free_gb_at a)"')
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(r.stdout.strip(), "<>")

    def test_same_disk_conservative_and_unknown_is_sticky(self):
        for a, b, expected in ((5, 9, False), (9, 5, False),
                               (None, 9, False), (9, None, False), (6, 8, True)):
            with self.subTest(a=a, b=b):
                def reply(value):
                    return "return 1" if value is None else f'printf "Avail\\n{value * GIB}\\n"'
                r = self.probe('stat(){ echo 42; }\n'
                               f'df(){{ case "${{@: -1}}" in a) {reply(a)};; b) {reply(b)};; esac; }}\n'
                               'room_per_disk "a|3|image" "b|3|weights"\necho ROOM-OK')
                self.assertEqual(r.returncode == 0, expected, r.stdout + r.stderr)
                if expected:
                    self.assertIn("ROOM-OK", r.stdout)
                else:
                    self.assertIn("DIE:", r.stdout)

    def test_separate_devices_and_zero_demand(self):
        r = self.probe('stat(){ case "${@: -1}" in a) echo 42;; b) echo 43;; *) return 1;; esac; }\n'
                       f'df(){{ printf "Avail\\n{3 * GIB}\\n"; }}\n'
                       'room_per_disk "a|3|image" "b|3|weights" "c|0|cached"\necho ROOM-OK')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("ROOM-OK", r.stdout)

    def test_unknown_device_and_invalid_demand_refused(self):
        for part, stat in (("a|1|image", "return 1"), ("a|1|image", 'echo garbage'), ("a|1|image", "echo 42; return 1"),
                           ("a|oops|image", "echo 42"), ("a|9223372036854775808|image", "echo 42")):
            with self.subTest(part=part, stat=stat):
                r = self.probe(f'stat(){{ {stat}; }}\n'
                               f'df(){{ printf "Avail\\n{GIB}\\n"; }}\n'
                               f'room_per_disk "{part}"\necho ROOM-OK')
                self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("DIE:", r.stdout)

    def test_sum_overflow_is_refused(self):
        r = self.probe('stat(){ echo 42; }\n'
                       'df(){ printf "Avail\\n9223372036854775807\\n"; }\n'
                       'room_per_disk "a|8589934591|image" "b|1|weights"\necho ROOM-OK')
        self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("DIE: disk demand exceeds supported range", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
