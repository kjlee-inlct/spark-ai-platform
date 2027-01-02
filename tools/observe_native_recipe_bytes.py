#!/usr/bin/env python3
"""Explicit read-only Hub revision and local byte audit for a native Recipe.

This may stream all files in the model and DFLASH repositories. It never
certifies the Recipe's complete selected artifact manifest or actual alias.
"""
import argparse
import json
import sys
from pathlib import Path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe_id", help="native built-in Recipe ID")
    parser.add_argument("--cache", required=True, help="exact installed Lane cache directory")
    args = parser.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dashboard"))
    import cockpit  # noqa: E402 (read-only importer; service is not started)

    observed = cockpit.observe_native_recipe_revisions(args.recipe_id, args.cache)
    print(json.dumps(observed, sort_keys=True))
    return 0 if observed["all_source_files_match"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
