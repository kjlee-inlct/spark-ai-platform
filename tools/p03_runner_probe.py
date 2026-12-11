"""Read-only capability probe; no packages, services, or models are installed."""
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile


def command(argv):
    try:
        result = subprocess.run(argv, capture_output=True, text=True, timeout=10)
        return {"rc": result.returncode, "output": result.stdout.strip()[:300]}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"rc": None, "error": type(exc).__name__}


def main():
    arch = platform.machine()
    with tempfile.TemporaryDirectory(prefix="p03-probe-") as tmp:
        report = {
            "arch": arch,
            "expected_arch": os.environ.get("EXPECTED_ARCH"),
            "python": platform.python_version(),
            "node": command(["node", "--version"]),
            "git": command(["git", "--version"]),
            "head": command(["git", "rev-parse", "HEAD"]),
            "hosted_runner": os.environ.get("RUNNER_ENVIRONMENT") == "github-hosted",
            "tools": {name: bool(shutil.which(name)) for name in
                      ("bash", "ss", "shellcheck", "ruff", "unshare", "docker")},
            "modules": {name: importlib.util.find_spec(name) is not None for name in
                        ("yaml", "coverage", "hypothesis", "jinja2", "PIL", "typesafe_sdk")},
            "scratch_writable": os.access(tmp, os.W_OK),
            "network_namespace": command(["unshare", "-Urn", "true"]),
        }
    print(json.dumps(report, sort_keys=True))
    return int(not (report["hosted_runner"] and arch == report["expected_arch"]
                    and report["scratch_writable"] and report["head"]["rc"] == 0))


if __name__ == "__main__":
    sys.exit(main())
