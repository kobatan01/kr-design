#!/usr/bin/env python3
"""kobadesign を 1 つのファイル（kobadesign.skill）にまとめる。

Claude のアカウント（claude.ai の設定のスキル）に保存すると、どの会話・どのセッションでも
kobadesign を呼び出せるようになる。Python 3 の標準の機能だけで動く（ほかに何も入れなくてよい）。

使い方:
    python3 .claude/skills/kobadesign/scripts/make_skill_file.py [出力先のフォルダ]

出力先を書かなければ、いまいるフォルダに kobadesign.skill を作る。
中身は「kobadesign/」フォルダごとの zip。node_modules・__pycache__ などは入れない。
"""
import fnmatch
import re
import sys
import zipfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"node_modules", "__pycache__", ".git"}
SKIP_FILES = {".DS_Store", "package-lock.json"}
SKIP_GLOBS = {"*.pyc"}
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}


def check_frontmatter(skill_md: Path) -> list:
    """SKILL.md の頭（--- で囲んだ所）が、保存できる形かを確かめる。"""
    problems = []
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["SKILL.md の頭に --- で囲んだ name と description がありません"]
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    extra = set(fields) - ALLOWED_KEYS
    if extra:
        problems.append(f"使えない項目があります: {', '.join(sorted(extra))}")
    name = fields.get("name", "")
    desc = fields.get("description", "")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        problems.append("name は英小文字・数字・ハイフンで 64 文字まで")
    if name != SKILL_DIR.name:
        problems.append(f"name（{name}）とフォルダ名（{SKILL_DIR.name}）がちがいます")
    if not desc:
        problems.append("description がありません")
    if len(desc) > 1024:
        problems.append(f"description が長すぎます（{len(desc)} 文字。1024 文字まで）")
    if "<" in desc or ">" in desc:
        problems.append("description に < や > は使えません")
    return problems


def skip(rel: Path) -> bool:
    if any(part in SKIP_DIRS for part in rel.parts):
        return True
    if len(rel.parts) > 1 and rel.parts[1] == "evals":
        return True
    if rel.name in SKIP_FILES:
        return True
    return any(fnmatch.fnmatch(rel.name, g) for g in SKIP_GLOBS)


def main() -> int:
    out_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    skill_md = SKILL_DIR / "SKILL.md"
    if not skill_md.exists():
        print("SKILL.md が見つかりません:", skill_md)
        return 1
    problems = check_frontmatter(skill_md)
    if problems:
        print("まとめられません:")
        for p in problems:
            print(" -", p)
        return 1
    if sum(1 for _ in SKILL_DIR.rglob("SKILL.md")) != 1:
        print("SKILL.md が 2 つ以上あります。1 つだけにしてください。")
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{SKILL_DIR.name}.skill"
    count = 0
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(SKILL_DIR.rglob("*")):
            if not f.is_file():
                continue
            rel = f.relative_to(SKILL_DIR.parent)
            if skip(rel):
                continue
            # 日時を固定して、中身が同じなら毎回同じファイルになるようにする（自動実行で無駄な保存をしない）
            info = zipfile.ZipInfo(rel.as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, f.read_bytes())
            count += 1
    size = target.stat().st_size
    print(f"できました: {target}（{count} ファイル、{size / 1024 / 1024:.1f} MB）")
    print("claude.ai の設定のスキルで、このファイルを保存（アップロード）すると、どの会話でも使えます。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
