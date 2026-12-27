"""Spark AI Platform의 경량 검증. 외부 서비스나 운영 자원을 사용하지 않는다."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = "docs/spark-ai-platform/"
ENTRY = ("AGENTS.md", "agent.md", "rules.md", "task.md", "CLAUDE.md", "GEMINI.md")
LINK = re.compile(r"\]\((?!https?:|mailto:|#|/)([^)#\s]+)(?:#[^)\s]*)?\)")
ROW = re.compile(r"^\| \[[ x]\] \|")
TASK = re.compile(r"^(?:P\d+(?:\.\d+)*|GOV-\d+)$")

# P2.2 체크 3 원본 패치 범위 수용 후에도 D1~D5 합성 자산은 DEFER/HOLD로 보호한다.
# 기준: 2e0553282be7af4613a9c34b9b353afe4d9b9e94.
# P2.3 D-P23-08: profile-pins만 실제 수정본 provenance로 갱신; 보호 대상/알고리즘 불변.
# CHECK: PIN-DISPOSITION-D-P23-08-10.md 및 CHECK-3-E-ROOT-VIDEO-ROOM.md.
# 3-E root/Video 및 P3.1 D-P31-03 root audit reader exact source 처분; 원본 3개 합성 blob 및 신규 경로 차단 유지.
# 기존 제품 및 기존 관측 파일의 최소 패치는 허용; 합성 자산 채택/신규 경로는 실제 필요와
# 기존 caller/참조/권리/회귀 근거를 검토한 별도 명시 정책 변경 없이는 금지한다.
P22_HELD_BLOBS = {
    "core/compatibility/legacy_profiles.py": "c584f1058d23a383c7b4bff3a4e8a9e7e6ca5251",
    "core/resources/memory_estimate.py": "3059c9ad2c9148fca0e801b4886b760367b628ac",
    "core/resources/memory_types.py": "5f417b497580dd6dd1db92a1efa123048f3529f4",
    "tests/fixtures/p1/legacy/profile-pins.json": "aa052a7324f232ab65100aa5e8b49dcedb64da3e",
}
P22_RESOURCE_PATHS = frozenset((
    "core/resources/__init__.py",
    "core/resources/collection.py",
    "core/resources/fake_reader.py",
    "core/resources/freshness.py",
    "core/resources/gpu_observation.py",
    "core/resources/gpu_parsers.py",
    "core/resources/host_observation.py",
    "core/resources/host_parsers.py",
    "core/resources/memory_estimate.py",
    "core/resources/memory_types.py",
    "core/resources/observation.py",
    "core/resources/observation_ports.py",
    "core/resources/ownership.py",
    "core/resources/parsers.py",
))


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root).decode("utf-8")


def paths(root):
    return git(root, "ls-files", "-z").split("\0")[:-1]


def validate(root, names):
    errors = []
    seen = {}
    known = set(names)
    for name in names:
        parts = name.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            other = seen.setdefault(prefix.casefold(), prefix)
            if other != prefix:
                errors.append(f"대소문자 경로 충돌: {other}, {prefix}")
    for name in ENTRY + (DOCS + "workflow/CURRENT.md", DOCS + "workflow/GIT-WORKFLOW.md",
                          DOCS + "workflow/TASK-BRANCH-PR-MAP.md"):
        if name not in known:
            errors.append(f"필수 문서 누락: {name}")
    for name in names:
        if not name.endswith(".md") or not (name in ENTRY or name.startswith(DOCS)):
            continue
        text = (root / name).read_text(encoding="utf-8")
        prose = re.sub(r"```[\s\S]*?```|`[^`]*`", "", text)
        for match in LINK.finditer(prose):
            target = unquote(match.group(1))
            if any(ch in target for ch in "$*{<"):
                continue
            resolved = (root / name).parent / target
            try:
                relative = resolved.resolve().relative_to(root.resolve()).as_posix()
            except ValueError:
                errors.append(f"저장소 외부 링크: {name}: {target}")
                continue
            if relative not in known and not any(p.startswith(relative + "/") for p in known):
                errors.append(f"링크 대상 누락: {name}: {target}")
    task_file = root / "task.md"
    if task_file.is_file():
        ids, deps, branches = set(), {}, set()
        for line in task_file.read_text(encoding="utf-8").splitlines():
            if not ROW.match(line):
                continue
            cols = [x.strip() for x in line.strip("|").split("|")]
            if len(cols) != 8:
                errors.append(f"Task 열 개수 오류: {line}")
                continue
            checked, tid, _, state, dependency, plan, branch, _ = cols
            if not TASK.fullmatch(tid) or tid in ids:
                errors.append(f"Task ID 오류 또는 중복: {tid}")
            ids.add(tid)
            if state not in {"TODO", "IN_PROGRESS", "BLOCKED", "DONE"} or (checked == "[x]") != (state == "DONE"):
                errors.append(f"Task 상태 불일치: {tid}")
            deps[tid] = {d.strip() for d in dependency.split(",") if d.strip() not in {"", "—", "-", "NONE"}}
            link = LINK.search(plan)
            if not link or link.group(1) not in known:
                errors.append(f"Task 계획 누락: {tid}")
            if branch in branches:
                errors.append(f"브랜치 중복: {branch}")
            branches.add(branch)
        if not ids:
            errors.append("Task 행 없음")
        for tid, required in deps.items():
            if required - ids or tid in required:
                errors.append(f"Task 의존성 오류: {tid}: {required - ids}")
        def visit(tid, active, done):
            if tid in active:
                errors.append(f"Task 의존성 순환: {tid}")
                return
            if tid in done or tid not in deps:
                return
            active.add(tid)
            for dep in deps[tid]:
                visit(dep, active, done)
            active.remove(tid)
            done.add(tid)
        done = set()
        for tid in ids:
            visit(tid, set(), done)
    return sorted(set(errors))


def validate_source_review_hold(root, names, held=P22_HELD_BLOBS,
                                resource_paths=P22_RESOURCE_PATHS):
    """SOURCE_ONLY 보류 경계: 기존 파일 변경/삭제 및 신규 자원 모듈 추가 차단.

    Git blob identity는 기준 소스의 정확한 일치 확인용이다. 이 검사는
    설계 적합성이나 권한을 자동 인증하지 않으며 CI 자체의 변경은 검토 대상이다.
    다른 기존 자원 관측 파일의 독립적인 수정은 차단하지 않는다.
    """
    errors = []
    known = set(names)
    for name, expected in held.items():
        if name not in known:
            errors.append(f"P2.2 원본 계승 재평가 보류: 보호 경로 누락 {name}")
            continue
        try:
            raw = (root / name).read_bytes()
        except OSError:
            errors.append(f"P2.2 원본 계승 재평가 보류: 읽기 실패 {name}")
            continue
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
        if blob != expected:
            errors.append(f"P2.2 원본 계승 재평가 보류: 보호 경로 변경 {name}")
    for name in sorted(known):
        if name.startswith("core/resources/") and name not in resource_paths:
            errors.append(f"P2.2 원본 계승 재평가 보류: 신규 자원 경로 {name}")
    return errors


def syntax(root, names, base):
    if base and re.fullmatch(r"[0-9a-f]{40}", base) and base != "0" * 40:
        changed = set(git(root, "diff", "--name-only", "-z", base, "HEAD").split("\0"))
        names = [p for p in names if p in changed]
    for name in names:
        p = root / name
        if name.endswith(".py"):
            ast.parse(p.read_bytes(), filename=name)
        elif name.endswith(".sh"):
            subprocess.run(["bash", "-n", str(p)], check=True)
        elif name.endswith(".json"):
            json.loads(p.read_text(encoding="utf-8"))
    print(f"변경 경로 문법 검사 대상: {len(names)}개 (Python/Shell/JSON만 검사)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--syntax", action="store_true")
    parser.add_argument("--base", default="")
    args = parser.parse_args()
    names = paths(ROOT)
    if args.syntax:
        syntax(ROOT, names, args.base)
        return 0
    errors = validate(ROOT, names) + validate_source_review_hold(ROOT, names)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"문서/Task/경로 검사 통과: {len(names)}개 추적 경로")
    return 0


if __name__ == "__main__":
    sys.exit(main())
