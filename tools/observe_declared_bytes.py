#!/usr/bin/env python3
"""Read-only, explicit byte comparison for one native target's installer pins.

This can stream entire model files. It observes only declared files at this
instant and never changes Registry state, Load readiness or an artifact owner.
"""
import argparse
import json
import sys
from pathlib import Path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="native target listed in the switch lane")
    parser.add_argument("--cache", required=True, help="exact cache directory listed by the native Registry")
    args = parser.parse_args(argv)

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dashboard"))
    import cockpit  # noqa: E402 (read-only importer; main/service is not started)

    observed = cockpit.observe_target_declared_bytes(args.target, args.cache)
    print(json.dumps(observed, sort_keys=True))
    return 0 if observed["all_declared_match"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
