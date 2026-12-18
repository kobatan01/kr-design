#!/usr/bin/env python3
"""claude.ai に保存する用の 1 ファイル（kr-design.skill）を作る。

プラグイン（Claude Code）では、このスキルは「design」という名前で、窓口から使うスキル
（ui-ux-pro-max・impeccable など）は隣のフォルダにある。claude.ai のスキルは 1 フォルダ
なので、ここでは次の形にまとめる:

    kr-design/
      SKILL.md            ← このスキルの SKILL.md（name を kr-design に変えたもの）
      references/ scripts/ ...
      subskills/<名前>/   ← 窓口から使うスキル。SKILL.md は INSTRUCTIONS.md という名前にする
                             （1 つのスキルに SKILL.md は 1 つだけ、という決まりのため）

ふだんは GitHub の自動実行が作るので、手で動かさなくてよい。Python 3 の標準の機能だけで動く。

使い方:
    python3 plugins/kr/skills/design/scripts/make_skill_file.py [出力先のフォルダ]
"""
import fnmatch
import re
import sys
import zipfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent  # plugins/kr/skills/design
SKILLS_DIR = SKILL_DIR.parent  # plugins/kr/skills
OUT_NAME = "kr-design"
SUBSKILLS = ["ui-ux-pro-max", "impeccable", "design-review", "financial-ui-patterns", "financial-ui-styles", "dashboard-design"]
SKIP_DIRS = {"node_modules", "__pycache__", ".git", "evals"}
SKIP_FILES = {".DS_Store", "package-lock.json"}
SKIP_GLOBS = {"*.pyc"}
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # 中身が同じなら毎回同じファイルにする（自動実行で無駄な保存をしない）


def frontmatter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return m, fields


def main_skill_md() -> str:
    """name を kr-design に変え、claude.ai で使えない項目を外した SKILL.md を返す。"""
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    m, fields = frontmatter(text)
    if m is None:
        raise SystemExit("SKILL.md の頭に --- で囲んだ name と description がありません")
    lines = []
    for line in m.group(1).splitlines():
        key = line.split(":", 1)[0].strip() if ":" in line and not line.startswith((" ", "\t")) else None
        if key == "name":
            line = f"name: {OUT_NAME}"
        elif key and key not in ALLOWED_KEYS:
            continue
        lines.append(line)
    desc = fields.get("description", "")
    if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
        raise SystemExit("description が無いか、1024 文字を超えているか、< > が入っています")
    return "---\n" + "\n".join(lines) + "\n---\n" + text[m.end():]


def skip(rel: Path) -> bool:
    if any(part in SKIP_DIRS for part in rel.parts):
        return True
    if rel.name in SKIP_FILES:
        return True
    return any(fnmatch.fnmatch(rel.name, g) for g in SKIP_GLOBS)


def add(z: zipfile.ZipFile, arcname: str, data: bytes) -> None:
    info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    z.writestr(info, data)


def main() -> int:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{OUT_NAME}.skill"
    count = 0
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        add(z, f"{OUT_NAME}/SKILL.md", main_skill_md().encode("utf-8"))
        count += 1
        for f in sorted(SKILL_DIR.rglob("*")):
            rel = f.relative_to(SKILL_DIR)
            if not f.is_file() or rel.as_posix() == "SKILL.md" or skip(rel):
                continue
            add(z, f"{OUT_NAME}/{rel.as_posix()}", f.read_bytes())
            count += 1
        for name in SUBSKILLS:
            sub = SKILLS_DIR / name
            if not (sub / "SKILL.md").exists():
                raise SystemExit(f"窓口から使うスキル {name} が見つかりません: {sub}")
            for f in sorted(sub.rglob("*")):
                rel = f.relative_to(sub)
                if not f.is_file() or skip(rel):
                    continue
                arc = "INSTRUCTIONS.md" if rel.as_posix() == "SKILL.md" else rel.as_posix()
                add(z, f"{OUT_NAME}/subskills/{name}/{arc}", f.read_bytes())
                count += 1
    with zipfile.ZipFile(target) as z:
        if sum(1 for n in z.namelist() if n.endswith("/SKILL.md") or n == "SKILL.md") != 1:
            raise SystemExit("SKILL.md が 2 つ以上入ってしまいました")
    size = target.stat().st_size
    print(f"できました: {target}（{count} ファイル、{size / 1024 / 1024:.1f} MB）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
