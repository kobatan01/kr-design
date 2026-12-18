# このフォルダの出どころ（UI UX Pro Max の写し）

## どこから
- 元: GitHub `nextlevelbuilder/ui-ux-pro-max-skill`（https://github.com/nextlevelbuilder/ui-ux-pro-max-skill）
- 取った版: `main` のコミット `95b29e8302d486bb41278b3e0d3602637d7e059a`（2026-12-10、「fix(search): note ignored --max-results and --full in --design-system mode (#663)」）。版の番号は 2.15.0（`skill.json`）。
- 写した日: 2026-12-10
- 写した元のフォルダ: `src/ui-ux-pro-max/`（元の正本。`data/` と `scripts/`）と `.claude/skills/ui-ux-pro-max/`（`SKILL.md` と `references/`）。この2つの `data/`・`scripts/` は、元のリポジトリの中で同じ中身でした（diff で確かめた）。
- KR EDGE（`kr-edge/.claude/skills/ui-ux-pro-max/`）にある写しより新しい版です（あちらには `preview.py`・`pyside6-qss` が無く、データも少し古い）。

## ライセンス
- MIT License（`LICENSE` に原文。「Copyright (c) 2024 Next Level Builder」）。写す・直す・配ることができる。写すときは、この著作権の行と許可の文を一緒に置くこと。
- データの中身:
  - `google-font-licenses.json` は、Google Fonts の各書体のライセンスの**一覧表**（書体のファイルは入っていない）。1934 書体のうち OFL 1894、Apache 2.0 35、UFL 5（google/fonts の METADATA.pb、リビジョン 038b637 から作った表）。書体を使うときは、その書体のライセンスに従う。
  - `phosphor-icons-upstream.json` は、Phosphor アイコン（@phosphor-icons/core 2.1.1）の**名前と import の書き方の一覧**（絵は入っていない）。
  - `data-provenance.json` は、データの各行がどの資料（公式ドキュメントなど）をもとにしたかの記録（58 件、作った日 2026-08-13）。

## 入れたもの
- `scripts/`: `search.py`（検索の入口）、`core.py`（BM25 検索）、`design_system.py`（デザインシステムを作る）、`reasoning_contract.py`（判断ルールの読み取り）、`preview.py`（preview.html を作る）、`validate_data.py`（データの点検）
- `data/`: CSV 13 個、`stacks/` の CSV 23 個、JSON 4 個（上の3つと `catalog-summary.json`）
- `references/`: `quick-reference.md`（UX ルール全部）、`pro-rules.md`（アプリの仕上げの点検表）
- `UPSTREAM-SKILL.md`: 元の `SKILL.md`。名前を変えたのは、別のスキルとして読み込まれないようにするため。中の `scripts/search.py` などの道のりは、このフォルダから見たものとして読む。
- `LICENSE`: 元の MIT の原文

## 入れなかったもの（とその理由）
- `scripts/tests/`（約 480KB）: 元の開発用のテスト。使うときには要らない。
- `__pycache__/`: Python が自動で作るもの。動かすときは `python3 -B`（作らない）を使う。
- 元のリポジトリの `scripts/refresh-google-fonts.py`・`refresh-icon-catalog.py` など: `refresh-google-fonts.py` はインターネットの Google Fonts API を呼ぶため（外のサービスにつながるものは入れない約束）。
- 一緒に入るサブスキル6つ（banner-design・brand・design・design-system・slides・ui-styling）: 画像生成 API のキーを使う、外のサイトから画像を取る、`npx` を動かす、などがあるため。また UI UX Pro Max 本体の機能ではない。
- `cli/`（ほかの AI ツールに入れるための道具）、`templates/platforms/`（ほかの AI ツール用の設定）、README（13 言語）、画像のフォルダ: 動かすのに要らない。

## インターネットを使うか
- `scripts/` の6つは Python 3 の標準ライブラリだけを使う。通信（urllib.request・requests・socket）もプロセス起動（subprocess）も無い（2026-12-10 に grep で確かめた）。手元の CSV を読むだけ。
- 1つだけ注意: `--preview` で作る `preview.html` は、書体を Google Fonts から読む `<link>` を含む。**ブラウザで開いたとき**だけ外へ取りに行く（つながらなければ、ふつうの書体で表示される）。

## 動くことの確かめ（2026-12-10、このフォルダから実行）
- `search.py` の 12 の分野（style・color・typography・chart・ux・icons・landing・product・gsap・react・web・google-fonts）と `--stack nextjs` で結果が出た。
- `--design-system` で「private couple photo memories app」「FX forex trading dashboard analytics」（`--density 8 --tokens css --preview --persist`）「language learning flashcards app」が作れた。
- `design_system.py "fintech trading dashboard"` が動いた。`validate_data.py` は「OK: validated 12 domain files, 23 stack files, and ui-reasoning.csv」。

## 新しくしたいとき
1. 元のリポジトリを取り、`src/ui-ux-pro-max/data`・`scripts` と `.claude/skills/ui-ux-pro-max/references`・`SKILL.md` を、上と同じ形で写し直す（tests と __pycache__ は入れない）。
2. `python3 -B scripts/validate_data.py` が OK になるか見る。
3. このファイルのコミットと日付を書き直す。
