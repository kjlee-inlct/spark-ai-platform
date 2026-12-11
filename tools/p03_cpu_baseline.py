"""P0.3 reviewed, bounded CPU-only subset. Not the inherited full suite."""
import ast
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "lanes/patch-yarn.py", "lanes/patch-kv.py",
    "tests/test_patch_yarn.py", "tests/test_patch_kv.py",
    "tools/p03_runner_probe.py", "tools/p03_cpu_baseline.py",
)
CASES = (
    ("tests/test_patch_yarn.py", None, "test_patch_yarn: OK"),
    ("tests/test_patch_kv.py", 15, None),
)


def main():
    if (os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted"
            or platform.machine() != os.environ.get("EXPECTED_ARCH")):
        print("Refused: expected hosted runner architecture", flush=True)
        return 2
    for name in FILES:
        ast.parse((ROOT / name).read_text(encoding="utf-8"), filename=name)
    print(json.dumps({"gate": "ast", "files": list(FILES), "rc": 0}), flush=True)
    failures = 0
    for name, expected, marker in CASES:
        with tempfile.TemporaryDirectory(prefix="p03-cpu-") as scratch:
            env = {"PATH": os.defpath, "HOME": scratch, "TMPDIR": scratch,
                   "LANG": "C.UTF-8", "PYTHONDONTWRITEBYTECODE": "1"}
            argv = [sys.executable, "-B", str(ROOT / name)]
            try:
                p = subprocess.run(argv, cwd=scratch, env=env, capture_output=True,
                                   text=True, timeout=90)
                out = p.stdout + "\n" + p.stderr
                counts = re.findall(r"^Ran (\d+) tests? in ", out, re.M)
                actual = int(counts[0]) if len(counts) == 1 else None
                passed = p.returncode == 0 and (
                    marker in out if marker else actual == expected and
                    bool(re.search(r"^OK\s*$", out, re.M)))
                result = {"test": name, "argv": argv, "rc": p.returncode,
                          "declared": expected, "ran": actual, "marker": marker,
                          "passed": passed, "stdout": p.stdout, "stderr": p.stderr}
            except subprocess.TimeoutExpired:
                result = {"test": name, "argv": argv, "rc": None,
                          "passed": False, "error": "timeout"}
            print(json.dumps(result, sort_keys=True), flush=True)
            failures += not result["passed"]
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
