"""고정된 Git 스냅샷의 인벤토리 검증 (오프라인, 읽기 전용)."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "docs/spark-ai-platform/audits/source-inventory.json"


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)


def revision(root, sha):
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("정확한 commit SHA 필요")
    actual = git(root, "rev-parse", "--verify", sha + "^{commit}").decode().strip()
    if actual != sha:
        raise ValueError("commit SHA 불일치")
    return actual


def tree(root, sha):
    sha = revision(root, sha)
    tree_sha = git(root, "rev-parse", sha + "^{tree}").decode().strip()
    raw = git(root, "ls-tree", "-r", "-t", "-l", "-z", sha)
    entries = {}
    dirs = 0
    for item in raw.split(b"\0"):
        if not item:
            continue
        meta, path = item.split(b"\t", 1)
        mode, kind, oid, size = meta.decode("ascii").split()
        path = path.decode("utf-8")
        if kind == "tree":
            dirs += 1
        else:
            if path in entries:
                raise ValueError("Git tree 중복 경로: " + path)
            entries[path] = (oid, mode, kind, None if size == "-" else int(size))
    return tree_sha, dirs, entries


def validate(doc, tree_sha, dirs, entries, baseline):
    errors = []
    if doc.get("schema_version") != 1 or doc.get("truncated") is not False:
        errors.append("schema 또는 tree 완전성 오류")
    if doc.get("tree_sha") != tree_sha:
        errors.append("tree SHA 불일치")
    if doc.get("counts") != {"entries": dirs + len(entries), "trees": dirs, "files": len(entries)}:
        errors.append("tree 수량 불일치")
    seen = set()
    counts = Counter()
    for row in doc["files"]:
        path = row["path"]
        if path in seen:
            errors.append("중복 경로: " + path)
        seen.add(path)
        actual = entries.get(path)
        reported = (row["blob_sha"], row["mode"], row["type"], row.get("size"))
        if actual is None or actual != reported:
            errors.append("파일 메타데이터 불일치: " + path)
        if actual is not None:
            # v1 baseline_status는 객체 SHA 기준이다. mode/type은 별도 메타데이터 검사.
            status = "ADDED" if path not in baseline else (
                "UNCHANGED" if baseline[path][0] == actual[0] else "CHANGED")
            counts[status] += 1
            if row.get("baseline_status") != status:
                errors.append("기준선 분류 불일치: " + path)
        if row.get("disposition") not in {"KEEP", "EXTEND", "ADAPT", "REFACTOR", "REPLACE", "DEPRECATE", "REVIEW"}:
            errors.append("재사용 분류 오류: " + path)
        for field in ("category", "inspection_level", "rationale"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                errors.append("분석 필드 누락: " + path + ": " + field)
    for path in sorted(entries.keys() - seen):
        errors.append("누락 경로: " + path)
    if dict(counts) != doc.get("baseline_summary"):
        errors.append("기준선 요약 불일치")
    if sorted(doc.get("removed_paths", [])) != sorted(baseline.keys() - entries.keys()):
        errors.append("삭제 경로 불일치")
    return errors


def verify(root, doc):
    sha, dirs, entries = tree(root, doc["input_commit"])
    _, _, baseline = tree(root, doc["baseline_commit"])
    return validate(doc, sha, dirs, entries, baseline)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=DEFAULT)
    parser.add_argument("--repo", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        doc = json.loads(args.inventory.read_text(encoding="utf-8"))
        errors = verify(args.repo, doc)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.CalledProcessError) as exc:
        print(f"인벤토리 검증 실패: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"인벤토리 검증 통과: {len(doc['files'])}개, 기준 {doc['input_commit']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
