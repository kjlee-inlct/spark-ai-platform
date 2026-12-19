"""Isolated, fixed-registration P1 SOURCE_ONLY acceptance runner.

The manifest is an independent oracle, never an executable selector.
Child audit guards and injected effect probes cover controlled synthetic cases;
they are not an OS sandbox or evidence for arbitrary production side effects.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, replace
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time
import unittest
import uuid

from p1_acceptance import (
    CaseKey, CaseOutcome, RunContext, SPY_NAMES, Status, collect_outcomes,
    evaluate_acceptance, load_manifest, _digest, _sha, _uint,
)

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = Path(__file__).with_name("p1_acceptance.py")
MANIFEST = ROOT / "tests/fixtures/p1/acceptance_manifest.json"
CASE_TIMEOUT = 120
RUN_TIMEOUT = 600


class Probe:
    """Count explicit evaluated checks and attempted injected effects."""
    def __init__(self):
        self.checks = 0
        self.failed = False
        self.identity = None
        self.spies = dict.fromkeys(SPY_NAMES, 0)

    def check(self, condition):
        self.checks += 1
        if condition is not True:
            self.failed = True
            raise AssertionError("CHECK_FAILED")

    def identify(self, observed: bytes):
        if type(observed) is not bytes or self.identity is not None:
            self.failed = True
            raise ValueError("IDENTITY_INPUT")
        self.identity = "sha256:" + hashlib.sha256(observed).hexdigest()

    def effect(self, name):
        if name not in self.spies:
            self.failed = True
            raise ValueError("UNKNOWN_EFFECT")
        self.spies[name] += 1
        self.failed = True
        raise PermissionError("FORBIDDEN_EFFECT")


def install_audit_guard(probe):
    """Worker-only, deny covered operations before they execute."""
    writes = (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
    mutation = {"os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.chmod",
                "os.chown", "os.link", "os.symlink", "os.truncate", "os.utime",
                "os.chdir", "os.setxattr", "os.removexattr"}
    process = {"subprocess.Popen", "os.system", "os.spawn", "os.exec",
               "os.posix_spawn", "os.fork", "os.forkpty", "pty.spawn", "ctypes.dlopen"}

    def audit(event, args):
        if event == "open":
            mode, flags = args[1], args[2]
            if ((isinstance(mode, str) and any(c in mode for c in "wax+"))
                    or (type(flags) is int and flags & writes)):
                probe.effect("host_write")
            probe.effect("secret")  # all new reads are forbidden in these pure cases
        if event in mutation:
            probe.effect("host_write")
        if event in process:
            probe.effect("subprocess")
        if event.startswith("socket."):
            probe.effect("network")

    sys.addaudithook(audit)


def _positive(probe):
    observed = b"ledger-fixture-a"
    probe.identify(observed)
    probe.check(observed.startswith(b"ledger-"))
    probe.check(observed.endswith(b"-a"))


def _negative(probe):
    observed = b"ledger-fixture-b"
    probe.identify(observed)
    try:
        load_manifest({"schema_version": 1, "scope": "SOURCE_ONLY", "cases": []})
    except ValueError as exc:
        probe.check(str(exc) == "MANIFEST_EMPTY")
    else:
        probe.check(False)
    probe.check(observed.endswith(b"-b"))


# Explicit code registration; independent of the JSON case inventory.
REGISTRY = (
    (CaseKey("HARNESS", "ledger-positive", "synthetic-a"), _positive),
    (CaseKey("HARNESS", "ledger-negative-rejection", "synthetic-b"), _negative),
)
# Frozen known-answer values from independent fixture bytes, not worker output.
EXPECTED_IDENTITIES = {
    CaseKey("HARNESS", "ledger-positive", "synthetic-a"):
        "sha256:a9f67ed0dcd63ff389f730b2cddabc17d074806377b16df71aadd91de02f62b3",
    CaseKey("HARNESS", "ledger-negative-rejection", "synthetic-b"):
        "sha256:16357b5d94b9d1b5e9a6edad4943147f292d345d8399bd3abd7599f19af97218",
}


def execute_case(key, callback, *, guarded=False):
    probe = Probe()
    if guarded:
        install_audit_guard(probe)
    start = time.monotonic_ns()
    status, reason = Status.PASS, None
    try:
        callback(probe)
    except unittest.SkipTest:
        status, reason = Status.SKIPPED, "CASE_SKIPPED"
    except Exception:
        status, reason = Status.FAIL, "CASE_EXCEPTION"
    if probe.failed or any(probe.spies.values()):
        status, reason = Status.FAIL, "CHECK_OR_EFFECT_FAILED"
    if status is Status.PASS and (not probe.checks or probe.identity is None):
        status, reason = Status.FAIL, "INCOMPLETE_CASE"
    return (CaseOutcome(key, status, probe.checks, time.monotonic_ns() - start,
                        probe.identity, reason), probe.spies)


def _strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("DUPLICATE_JSON_KEY")
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=pairs)


def _worker(index):
    key, callback = REGISTRY[index]
    outcome, spies = execute_case(key, callback, guarded=True)
    print(json.dumps({"outcome": asdict(outcome), "spies": spies}, sort_keys=True))
    return 0 if outcome.status is Status.PASS else 1


def _decode_worker(raw, key):
    data = _strict_json(raw)
    if type(data) is not dict or set(data) != {"outcome", "spies"}:
        raise ValueError("WORKER_SHAPE")
    row, spies = data["outcome"], data["spies"]
    if type(row) is not dict or set(row) != {"key", "status", "assertion_count",
                                           "duration_ns", "identity", "error_code"}:
        raise ValueError("WORKER_OUTCOME")
    observed_key = CaseKey(**row["key"])
    outcome = CaseOutcome(observed_key, Status(row["status"]), row["assertion_count"],
                          row["duration_ns"], row["identity"], row["error_code"])
    if observed_key != key or not outcome.valid():
        raise ValueError("WORKER_IDENTITY")
    if (type(spies) is not dict or set(spies) != set(SPY_NAMES)
            or not all(_uint(value) for value in spies.values())):
        raise ValueError("WORKER_SPIES")
    return outcome, spies


def supervise(index, timeout=CASE_TIMEOUT):
    """Only the registered child can run; timeout kills/reaps that child."""
    key, _ = REGISTRY[index]
    if timeout <= 0:
        return CaseOutcome(key, Status.NOT_RUN, 0, 0, None, "RUN_DEADLINE"), None, 124
    argv = [sys.executable, "-B", "-s", "-E", str(SCRIPT), "--worker", str(index)]
    env = {k: os.environ[k] for k in ("SystemRoot", "WINDIR", "TEMP", "TMP", "LANG")
           if k in os.environ}
    start = time.monotonic_ns()
    try:
        child = subprocess.run(argv, cwd=ROOT, env=env, stdin=subprocess.DEVNULL,
                               capture_output=True, timeout=timeout, check=False)
        if len(child.stdout) > 65536 or child.stderr:
            raise ValueError("WORKER_OUTPUT")
        outcome, spies = _decode_worker(child.stdout, key)
        if child.returncode != (0 if outcome.status is Status.PASS else 1):
            raise ValueError("WORKER_EXIT")
        return outcome, spies, child.returncode
    except subprocess.TimeoutExpired:
        reason, code = "CASE_TIMEOUT", 124
    except (OSError, ValueError, TypeError, KeyError, OverflowError):
        reason, code = "WORKER_INVALID_OR_UNAVAILABLE", 125
    return CaseOutcome(key, Status.BLOCKED, 0, time.monotonic_ns() - start,
                       None, reason), None, code


def execute_registered(specs, context, *, case_timeout=CASE_TIMEOUT, run_timeout=RUN_TIMEOUT):
    expected_commands = tuple(("python", "-B", "-s", "-E", "tests/p1_acceptance.py",
                               "--worker", str(index)) for index in range(len(REGISTRY)))
    expected_context = replace(context, commands=expected_commands,
                               exit_codes=(0,) * len(REGISTRY))
    deadline = time.monotonic() + run_timeout
    results, codes = [], []
    totals = dict.fromkeys(SPY_NAMES, 0)
    complete = True
    for index in range(len(REGISTRY)):
        outcome, counts, code = supervise(index, min(case_timeout, deadline - time.monotonic()))
        results.append(outcome)
        codes.append(code)
        if counts is None:
            complete = False
        else:
            for name, count in counts.items():
                totals[name] += count
    # Missing observations must not be silently replaced by measured zero.
    if not complete:
        totals = {name: count for name, count in totals.items() if count}
    actual_context = replace(expected_context, exit_codes=tuple(codes))
    run = collect_outcomes(actual_context, tuple(results), totals)
    assessment = evaluate_acceptance(run, specs, EXPECTED_IDENTITIES, expected_context)
    return run, assessment


def _git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True,
                          stdin=subprocess.DEVNULL, capture_output=True,
                          text=True, timeout=10).stdout.strip()


def checkout_identity(base):
    if not _sha(base) or _git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("DIRTY_OR_INVALID_BASE")
    head, tree = _git("rev-parse", "HEAD"), _git("rev-parse", "HEAD^{tree}")
    if not _sha(head) or not _sha(tree):
        raise ValueError("INVALID_GIT_IDENTITY")
    _git("merge-base", "--is-ancestor", base, head)
    return head, tree


def report_path(value):
    # Reports are isolated, exclusive new files outside the source checkout.
    path = Path(value).resolve()
    roots = [Path(tempfile.gettempdir()).resolve()]
    if os.environ.get("RUNNER_TEMP"):
        roots.append(Path(os.environ["RUNNER_TEMP"]).resolve())
    if (path.suffix != ".json" or not path.parent.is_dir() or path.exists()
            or path.is_relative_to(ROOT) or not any(path.is_relative_to(root) for root in roots)):
        raise ValueError("REPORT_PATH")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="P1 controlled SOURCE_ONLY acceptance")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--base")
    parser.add_argument("--report")
    parser.add_argument("--worker", type=int, choices=range(len(REGISTRY)),
                        help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.worker is not None:
        if any(x is not None for x in (args.manifest, args.base, args.report)):
            parser.error("worker arguments cannot be combined")
        return _worker(args.worker)
    if not all((args.manifest, args.base, args.report)):
        parser.error("--manifest, --base and --report are required")
    try:
        if args.manifest.resolve() != MANIFEST.resolve():
            raise ValueError("MANIFEST_PATH")
        path = report_path(args.report)
        head, tree = checkout_identity(args.base)
        specs = load_manifest(_strict_json(MANIFEST.read_bytes()))
        context = RunContext(
            uuid.uuid4().hex, head, tree, args.base, platform.python_version(),
            sys.platform, (), (), "p1-ledger-v1", "isolated-source-only",
            datetime.now(timezone.utc).isoformat(),
        )
        run, result = execute_registered(specs, context)
        if checkout_identity(args.base) != (head, tree):
            raise ValueError("CHECKOUT_CHANGED")
        with path.open("x", encoding="utf-8") as report:
            json.dump({"run": asdict(run), "assessment": asdict(result)}, report,
                      indent=2, sort_keys=True)
            report.write("\n")
        print(f"scope=SOURCE_ONLY status={result.status} cases={result.actual_count}/{result.required_count}")
        print(f"run={run.context.run_id} head={head} tree={tree} base={args.base} "
              f"python={run.context.python_version} platform={run.context.platform} "
              f"assertions={sum(case.assertion_count for case in run.cases)} "
              f"spy_observations={len(run.spies)} spy_attempts={sum(count for _, count in run.spies)}")
        return 0 if result.status is Status.PASS else 1
    except (OSError, ValueError, TypeError, subprocess.SubprocessError):
        print("SOURCE_ONLY acceptance blocked: invalid input, checkout or report", file=sys.stderr)
        return 2
