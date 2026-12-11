"""Characterize inherited missing-revision behavior on synthetic caches only."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "patch-yarn.py": "8107d7d0df69b726a8fcf615afb04b30f498bba2",
    "patch-kv.py": "d8ad6ff2bbe1d0db3f5e5be9b742a19ac4535cf6",
}
REPO = "fixture/model"
PRESENT = "a" * 40
MISSING = "b" * 40


def blob_sha(path):
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def observe(name):
    script = ROOT / "lanes" / name
    sha = blob_sha(script)
    if sha != EXPECTED[name]:
        raise RuntimeError(f"Unreviewed source: {name} {sha}")
    with tempfile.TemporaryDirectory(prefix="p03-revision-") as tmp:
        root = Path(tmp)
        cache = root / "cache"
        snap = cache / "hub/models--fixture--model/snapshots" / PRESENT
        snap.mkdir(parents=True)
        cfg = snap / "config.json"
        original = {"text_config": {"max_position_embeddings": 262144,
                                    "rope_parameters": {"rope_theta": 10000000}},
                    "quantization_config": {"quant_method": "modelopt"}}
        cfg.write_text(json.dumps(original), encoding="utf-8")
        before = cfg.read_bytes()
        argv = [sys.executable, "-I", "-B", str(script), str(cache), REPO, MISSING]
        env = {"PATH": os.defpath, "HOME": tmp, "TMPDIR": tmp, "LANG": "C.UTF-8"}
        p = subprocess.run(argv, cwd=tmp, env=env, capture_output=True,
                           text=True, timeout=30)
        after = cfg.read_bytes()
        report = {"script": name, "blob_sha": sha, "requested": MISSING,
                  "present": PRESENT, "argv": argv, "rc": p.returncode,
                  "changed": before != after,
                  "before_sha256": hashlib.sha256(before).hexdigest(),
                  "after_sha256": hashlib.sha256(after).hexdigest(),
                  "after_window": json.loads(after)["text_config"]["max_position_embeddings"],
                  "backup_created": (snap / "config.json.pre-yarn").exists(),
                  "missing_created": (snap.parent / MISSING).exists(),
                  "stdout": p.stdout, "stderr": p.stderr}
        if name == "patch-yarn.py":
            matched = (p.returncode == 0 and report["changed"]
                       and report["after_window"] == 1010000
                       and report["backup_created"] and not report["missing_created"]
                       and "falling back" in p.stdout)
            report["safety_contract"] = "FAIL" if matched else "UNEXPECTED"
            report["classification"] = "INHERITED_DEFECT_REPRODUCED" if matched else "UNEXPECTED"
        else:
            matched = (p.returncode == 1 and not report["changed"]
                       and not report["backup_created"] and not report["missing_created"]
                       and "no cached config.json" in p.stderr)
            report["safety_contract"] = "PASS" if matched else "UNEXPECTED"
            report["classification"] = "FAIL_CLOSED_CONTROL" if matched else "UNEXPECTED"
        report["observation_matched"] = matched
        print(json.dumps(report, sort_keys=True), flush=True)
        return matched


def main():
    if (os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted"
            or platform.machine() != os.environ.get("EXPECTED_ARCH")):
        print("Refused: expected hosted runner architecture")
        return 2
    results = [observe(name) for name in EXPECTED]
    # Success means evidence matched, NOT that the YaRN safety contract passed.
    return int(not all(results))


if __name__ == "__main__":
    sys.exit(main())
