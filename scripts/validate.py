#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md and optionally regenerate the README skill table.

Usage:
    python3 scripts/validate.py              # validate only (CI)
    python3 scripts/validate.py --fix-readme # validate + rewrite README table
No third-party dependencies.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
START, END = "<!-- SKILLS:START -->", "<!-- SKILLS:END -->"


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            return None
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    body = text[end + 4 :].lstrip("\n")
    return meta, body


def check(skill_dir: Path) -> tuple[list[str], dict[str, str]]:
    errors: list[str] = []
    f = skill_dir / "SKILL.md"
    if not f.is_file():
        return [f"{skill_dir.name}: SKILL.md 없음"], {}
    parsed = parse_frontmatter(f.read_text(encoding="utf-8"))
    if parsed is None:
        return [f"{skill_dir.name}: frontmatter(--- ... ---) 형식 오류"], {}
    meta, body = parsed
    name, desc = meta.get("name", ""), meta.get("description", "")
    if not NAME_RE.match(skill_dir.name):
        errors.append(f"{skill_dir.name}: 폴더 이름은 소문자·숫자·하이픈만")
    if name != skill_dir.name:
        errors.append(f"{skill_dir.name}: name '{name}' 이 폴더 이름과 다름")
    if len(name) > 64:
        errors.append(f"{skill_dir.name}: name 64자 초과")
    if not desc:
        errors.append(f"{skill_dir.name}: description 비어 있음")
    elif len(desc) > 1024:
        errors.append(f"{skill_dir.name}: description 1024자 초과")
    if "<" in desc or ">" in desc:
        errors.append(f"{skill_dir.name}: description에 < > 사용 불가")
    if desc.startswith("("):
        errors.append(f"{skill_dir.name}: 템플릿 description을 그대로 둠")
    if len(body.strip()) < 200:
        errors.append(f"{skill_dir.name}: 본문이 너무 짧음 (200자 이상)")
    if "예" not in body and "example" not in body.lower():
        errors.append(f"{skill_dir.name}: 예시가 없음")
    return errors, meta


def build_table(rows: list[tuple[str, str]]) -> str:
    lines = ["| 스킬 | 설명 |", "|---|---|"]
    for name, desc in rows:
        lines.append(f"| [{name}](skills/{name}/SKILL.md) | {desc.replace('|', '/')} |")
    return "\n".join(lines)


def main() -> int:
    fix = "--fix-readme" in sys.argv
    all_errors: list[str] = []
    rows: list[tuple[str, str]] = []
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    for d in dirs:
        errs, meta = check(d)
        all_errors += errs
        if not errs:
            rows.append((meta["name"], meta["description"]))

    readme = README.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        all_errors.append("README: SKILLS:START/END 표시가 없음")
    else:
        head, rest = readme.split(START, 1)
        _, tail = rest.split(END, 1)
        new = f"{head}{START}\n{build_table(rows)}\n{END}{tail}"
        new = re.sub(r"skills-\d+-blue", f"skills-{len(rows)}-blue", new)
        if new != readme:
            if fix:
                README.write_text(new, encoding="utf-8")
                print("README 스킬 표를 갱신했습니다.")
            else:
                all_errors.append("README 스킬 표가 최신이 아님: `python3 scripts/validate.py --fix-readme` 실행")

    if all_errors:
        print("❌ 검사 실패")
        for e in all_errors:
            print("  -", e)
        return 1
    print(f"✅ 스킬 {len(rows)}개 검사 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
