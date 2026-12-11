"""Spark AI Platform의 경량 검증. 외부 서비스나 운영 자원을 사용하지 않는다."""
import argparse
import ast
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
    errors = validate(ROOT, names)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"문서/Task/경로 검사 통과: {len(names)}개 추적 경로")
    return 0


if __name__ == "__main__":
    sys.exit(main())
