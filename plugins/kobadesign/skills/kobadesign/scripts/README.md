# scripts — kobadesign の道具

## この中のもの

- `check_ui.cjs` — 画面の見本（HTML）やアプリのページを iPhone くらいの大きさで開き、点検する。写真・エラー・使いやすさ（axe-core）・文字の色の差・小さすぎる押す所を、日本語でまとめる。
- `make_skill_file.py` — このスキルを `kobadesign.skill` にまとめる。
- `package.json` — `check_ui.cjs` が使う axe-core だけを書いたもの。`node_modules/` は Git に入れない（`.gitignore`）。

## 用意（1回だけ）

```bash
npm i --prefix .claude/skills/kobadesign/scripts
```

- 入るのは axe-core だけ（約 3.4MB）。入れなくても動くが、使いやすさと色の差は調べない（入れ方を日本語で表示して続ける）。
- playwright は別に要る。Claude のクラウドのセッションには最初から入っている（`require('playwright')` が動く。`playwright install` はしない）。自分のパソコンでは `npm i -D playwright` と `npx playwright install chromium`。
- axe-core は、(1) この `scripts/node_modules`、(2) いまいるフォルダの `node_modules` の順に探す。
- スキルのフォルダに書きこめないとき（アカウントに保存したスキルなど）は、作業用のフォルダで `npm i axe-core` をしてから、そのフォルダで `check_ui.cjs` を動かす（(2) で見つかる）。

## 使い方

```bash
node .claude/skills/kobadesign/scripts/check_ui.cjs <file.html か URL> \
  [--out 結果のフォルダ] [--width 390 --height 844] [--frames ".phone"] \
  [--locale ja-JP] [--reduced-motion] [--scale 2] [--min 44]
```

- 見本の HTML 1枚: `node …/check_ui.cjs mock.html`
- 何台も並べた見本のボード: `--frames ".phone" --width 1394 --height 1000`（枠ごとに分けて報告し、枠ごとの写真も撮る）
- 動いているアプリ: `node …/check_ui.cjs http://localhost:3000/ja`（先に `npm run dev` などで開いておく）
- タイ語で: `--locale th-TH`。「視差効果を減らす」で: `--reduced-motion`
- `--out` がなければ、一時フォルダ（`/tmp/check_ui/<名前>-<時刻>/`）に置く。

## 結果の読み方

画面に短いまとめが出る。くわしくは `check_ui.json`。写真は `screenshot.png`（ページ全体）と `frame-N.png`（枠ごと）。

| まとめの行 | 意味 | 目安 |
|---|---|---|
| エラー | コンソールのエラー・ページのエラー（止まった JavaScript）・読み込めなかったファイル | 0 件が目標 |
| 使いやすさ（axe） | WCAG 2.0/2.1/2.2 の A・AA と best-practice の規則で見つかった問題。重さは 重大 critical・深刻 serious・中 moderate・軽 minor | 重大・深刻は直す |
| 目で確かめが要る | axe が決められなかった所（背景が写真やグラデーションの文字など） | 写真を見て人が判断 |
| 文字の色の差 | コントラスト比。ふつうの文字は 4.5:1、大きい文字は 3:1 が必要 | いちばん低い所から直す |
| 小さすぎる押す所 | button・リンク・role="button"・入力欄などで、幅か高さが 44 CSS px 未満のもの。文の中のリンクは数えない | 0 個が目標（HIG の 44pt） |
| 枠ごと | `--frames` の枠ごとの件数 | どの画面に問題が多いか |

## 気をつけること

- 機械で分かるのは一部だけ。読み上げ（VoiceOver）の順番、言葉の分かりやすさ、指で押しやすい配置、動きの気持ちよさは、人が見て確かめる。
- 押す所の大きさは見えている箱で測る。`::before` などで押せる範囲を広げている所は小さく出ることがある。
- 見本が `div` だけで作られていると、押す所を数えられない（「0 個」と出る）。
- ブラウザは Chromium。iPhone の Safari と同じではない。Safari に近い確認は Playwright の webkit で（`references/toolbox/17-playwright.md`）。
- トレース（操作の記録）は取らない。Service Worker は止めて開く（古い控えでなく、いまの中身を調べるため）。

## design_system.py（デザインシステムを作る）

3つのアプリの決まった値から、色・文字・余白・角丸・影・動きのトークンと、説明書・見本・コントラストの表を作る。Python 3 の標準ライブラリだけで動き、インターネットもアプリのリポジトリも使わない（決まった値はこのファイルの中の `PRESETS` に写してある。写した日 2026-12-10）。

```bash
python3 -B .claude/skills/kobadesign/scripts/design_system.py --app om|kr|ts|custom [--brief "…"] [--out 書き出すフォルダ]
```

- `--app om` OUR MEMORY（案3）／ `kr` KR EDGE（ウェブの道具箱の明るい色＋Terminal の暗い色）／ `ts` タイスタ（翡翠・暗い・あかるい）
- `--app custom` 新しいアプリ。`--brief` に JSON ファイル（`{"name","query","colors","fonts","radius","do","dont"}`）か、文（英語がよく当たる）。文のときは `vendor/ui-ux-pro-max/`（UI UX Pro Max の写し）で色と書体の案を出す。写しが無ければ既定の値で作る。
- om・kr・ts で `--brief "photo grid gallery touch"` のように書くと、UI UX Pro Max の UX ルールを「参考（❓）」として説明書の最後に足す。決まった値は変えない。決まりとぶつかる言葉（OM ならグラデーション・弾む・アイコン集など）を含む結果は外す。
- `--out` がなければ、いまの場所の `kobadesign-<app>/` に置く。スキルのフォルダの中には書かない（止める）。
- `-B` は `__pycache__` を作らないため（スクリプトの中でも止めている）。

書き出すもの:

| ファイル | 中身 |
|---|---|
| `tokens.css` | CSS の変数（`:root`。KR は `.kr-terminal`、TS は `.dark`・`.bright` も）。動きを減らす設定の `@media` つき |
| `theme.css` | Tailwind CSS v4 の `@theme`（`bg-…` `rounded-card` `text-title` `ease-enter` などになる。tailwindcss 4.3.5 で読み込めることを確かめた） |
| `DESIGN_SYSTEM.md` | 日本語の説明書: 色と役割・文字の大きさ・余白・角丸・影・動き（長さと曲線）・部品の決まり・する／しない・コントラスト・まだ決まっていないこと。値ごとに出どころ（決定・いまの値・見本・補った・案）つき |
| `preview.html` | 見本: 色・文字・ボタン（ふつう／押したとき／押せないとき）・カード・切り替え・下タブ・トースト・余白・動き・コントラスト。外の書体やサイトは読まない |
| `contrast.md` | 文字と地の組ごとの比。本文 4.5:1 未満・大きな文字と部品 3:1 未満を **NG** にする |

- 動きの数字は `references/knowledge.md` §3（`--motion-press` 120ms・`--motion-fast` 160ms・`--motion-base` 220ms・`--motion-exit` 150ms・`--motion-screen` 400ms・`--motion-sheet` 500ms・曲線4つ・ばね2つを CSS の `linear()` に計算）。アプリの決まりが先: KR は大きさを変えない 150／220ms、TS は 150／200／250ms で動きを減らす設定は 0ms、OM は弾む動きを出さない。
- OM では、ご決定とぶつかる値（アイボリー・ずっと動く飾り・弾む動き・アイコン集・外の書体・ぼかし）が CSS や見本に出そうになると、書き出さずに止める。
- 見本を見るとき: Playwright で幅 1200 の写真を撮る（`check_ui.cjs` でも点検できる）。
- アプリの決まりが変わったら、このファイルの `PRESETS` の値を直す（出どころの印も）。
