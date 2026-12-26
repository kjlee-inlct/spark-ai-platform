#!/usr/bin/env python3
"""The installers tell which disk each need lands on by the device of its directory.

The model cache, Docker's root, a lane's runtime and the flash lane's PLE table can each be on
their own disk, and the checks sum what lands on one. On a box whose ~/.cache/huggingface is a
symlink to another disk (the reference box since 2026-10-13: an external SSD), `stat -c %d` read
the link's own device, the home directory's: install.sh took the cache and Docker for one disk
and checked their sum against the SSD's free space, the flash lane counted its 47.7 GiB PLE table
on the SSD, install-image.sh checked the runtime's room on the SSD, and install-video.sh mixed the
two disks' needs. `stat -L` reads the device the directory really is on.
"""
import os
import pathlib
import re
import subprocess
import tempfile
import unittest
__import__('sys').path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from layout import glob, where  # noqa: E402  (v1.64.2: each file in its role's folder)

REPO = pathlib.Path(__file__).resolve().parents[1]
# every shell script of the repository: the vLLM lanes' room moved from their installers to
# vllm-lane.sh, which a fixed list missed (found in review, 2026-10-16)
SCRIPTS = sorted(p.name for p in glob("*.sh"))


class TheDiskChecksFollowSymlinks(unittest.TestCase):
    def test_no_device_comparison_reads_a_link_itself(self):
        for name in SCRIPTS:
            with self.subTest(script=name):
                bad = [f"{i}: {ln.strip()}" for i, ln in enumerate((REPO / where(name)).read_text().splitlines(), 1)
                       if re.search(r"\bstat\s+-c\s+%d", ln)]
                self.assertEqual(bad, [], f"{name} compares the device of a symlink, not of its target")

    def test_the_scripts_that_compare_disks_follow_the_links(self):
        # and the comparison is there to be checked: none of these passes for want of one
        for name in ("vllm-lane.sh", "lanes.sh"):
            with self.subTest(script=name):
                self.assertRegex((REPO / where(name)).read_text(), r"\bstat\s+-L\s+-c\s+%d", name)
        # P2.3 moved these actual callers to the shared function. Require
        # delegation, sourcing the helper, and the dereferencing stat in it.
        for name in ("install-image.sh", "install-image-h3.sh", "install-video.sh"):
            with self.subTest(script=name):
                source = (REPO / where(name)).read_text()
                self.assertIn('. "$HERE/lanes/lanes.sh"', source)
                self.assertRegex(source, r"(?m)^\s*room_per_disk --setup ")
        for name, call in (("install.sh", 'room_per_disk --setup "HF_CACHE or PLE_DIR"'),
                           ("switch-model.sh", 'room_per_disk --setup "HF_HOME"')):
            with self.subTest(script=name):
                source = (REPO / name).read_text()
                self.assertIn('. "$REPO_DIR/lanes/lanes.sh"', source)
                self.assertIn(call, source)
        helper = (REPO / where("lanes.sh")).read_text().split("room_per_disk(){", 1)[1]
        self.assertRegex(helper.split("\n}\n", 1)[0], r"\bstat\s+-L\s+-c\s+%d")

    def test_a_link_to_another_disk_is_on_that_disk(self):
        # why the flag matters: /dev/shm is a tmpfs, another device than a temporary directory
        with tempfile.TemporaryDirectory(dir="/dev/shm", prefix="disk-check-") as other, \
             tempfile.TemporaryDirectory(prefix="disk-check-home-") as home:
            link = pathlib.Path(home) / "huggingface"
            os.symlink(other, link)
            dev = lambda *a: subprocess.run(["stat", *a, "-c", "%d", str(link)], capture_output=True, text=True, check=True).stdout.strip()
            self.assertEqual(dev(), str(os.stat(home).st_dev), "without -L: the home directory's device")
            self.assertEqual(dev("-L"), str(os.stat(other).st_dev), "with -L: the disk the cache is on")
            self.assertNotEqual(dev(), dev("-L"))

    def test_shared_room_helper_groups_the_resolved_devices(self):
        with tempfile.TemporaryDirectory(dir="/dev/shm", prefix="disk-check-") as other, \
             tempfile.TemporaryDirectory(prefix="disk-check-home-") as home:
            link = pathlib.Path(home) / "huggingface"
            os.symlink(other, link)
            if os.stat(home).st_dev == os.stat(other).st_dev:
                self.skipTest("requires two actual devices for a symlink fixture")
            df = pathlib.Path(home) / "df"
            df.write_text("#!/bin/sh\nprintf 'Avail\\n3221225472\\n'\n")
            df.chmod(0o755)
            script = ('set -euo pipefail\n'
                      'die(){ echo "$*" >&2; exit 1; }\n'
                      f'. "{REPO}/lanes/lanes.sh"\n'
                      'room_per_disk "$1|2|cache" "$2|2|runtime"\n'
                      'echo ROOM-OK\n')
            env = {**os.environ, "PATH": f"{home}:/usr/bin:/bin"}
            separate = subprocess.run(["bash", "-c", script, "room", str(link), home],
                                      env=env, text=True, capture_output=True, timeout=10)
            self.assertEqual(separate.returncode, 0, separate.stderr)
            self.assertIn("ROOM-OK", separate.stdout)
            together = subprocess.run(["bash", "-c", script, "room", str(link), other],
                                      env=env, text=True, capture_output=True, timeout=10)
            self.assertNotEqual(together.returncode, 0)
            self.assertIn("need ~4 GiB", together.stderr)
            self.assertNotIn("ROOM-OK", together.stdout)


if __name__ == "__main__":
    unittest.main()
