# 01 UI UX Pro Max（ui-ux-pro-max-skill）— 手元のデザイン辞書と、デザインシステムの自動づくり
> 出どころ: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill（`main` のコミット `95b29e8`、2026-12-10）。写し: このスキルの `vendor/ui-ux-pro-max/`（`PROVENANCE.md` に詳しく）　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 手元の CSV（表のファイル）を検索して、スタイル・配色・書体・UX のルール・グラフ・アイコン・動き・23 種類の作り方（スタック）ごとの決まりを出す辞書。インターネットを使わない（Python 3 だけ）。
- `--design-system` で「この種類のアプリなら、このパターン・スタイル・色・書体・効果・避けること」を一度に出す。
- kobadesign では、これを **材料** として使い、3つのアプリの決まりから作る `scripts/design_system.py` と組み合わせる。
- 提案するとき:
  - 新しいアプリ・新しい画面の「見た目の出発点」がほしいとき（`--app custom`）
  - 「この部品の UX の決まりは？」（例: 下タブは何個まで、エラーはどこに出す）を根拠つきで知りたいとき（`--domain ux`）
  - Next.js・shadcn など、作り方ごとの注意を知りたいとき（`--stack`）
  - 色の組み合わせが読めるか（コントラスト）を数字で確かめたいとき

## 2. できること（全部）

### 2-1. 検索できる分野（`--domain`、12 個。行の数は写しで数えた）
| 分野 | 中身 | 行 |
|---|---|---|
| `product` | アプリの種類ごとのおすすめ（スタイル・色・パターン）。`--rtl` で右から左の言語に合うかも | 194 |
| `style` | UI のスタイル（ミニマル・グラスモーフィズム・ブルータリズム・ベントーなど）。CSS の言葉・作るときの点検表・AI への指示文つき | 89 |
| `color` | アプリの種類ごとの配色（primary・on-primary・背景・カード・muted・枠・destructive・ring など 16 の役割） | 194 |
| `typography` | 書体の組み合わせ（Google Fonts の読み込み・Tailwind の設定つき） | 74 |
| `google-fonts` | Google Fonts の書体を1つずつ（分類・太さ・ライセンスの表 1934 書体） | 1934 |
| `landing` | ランディングページの組み立て・CTA（押してほしいボタン）の置き方 | 34 |
| `chart` | グラフの種類とライブラリのおすすめ・色の注意 | 25 |
| `ux` | UX のルール（してよい・いけない・コード例・大事さ） | 141 |
| `icons` | アイコンのおすすめと import の書き方（ほぼ Phosphor） | 105 |
| `gsap` | GSAP の動きのひな形（ホバー・スクロール・時間差・画面の切り替え・パララックス・読み込み） | 20 |
| `react` | React・Next.js の速さのルール | 44 |
| `web` | アプリの画面のルール（iOS・Android・React Native。safe area・押せる大きさ など） | 32 |

### 2-2. 作り方ごとの決まり（`--stack`、23 個）
`html-tailwind`・`react`・`nextjs`・`astro`・`vue`・`nuxtjs`・`nuxt-ui`・`svelte`・`angular`・`laravel`・`swiftui`・`react-native`・`flutter`・`jetpack-compose`・`shadcn`・`threejs`・`javafx`・`wpf`・`winui`・`avalonia`・`uno`・`uwp`・`pyside6-qss`（各 49〜83 行。`nextjs` は「nextjs 16.2」向け、確認日 2026-08-13）

### 2-3. デザインシステムを作る（`--design-system`）
- `product`・`style`・`color`・`landing`・`typography` を合わせて探し、**判断のルール**（`ui-reasoning.csv` の 194 行。「この種類なら必ず○○」「△△は避ける」）を当てて、パターン・スタイル・色 16 役割・書体・効果・避けること・仕上げの点検表を出す。
- 出し方: `-f ascii`（画面用）・`-f markdown`・`--json`
- 残す: `--persist`（`design-system/<名前>/MASTER.md`）、`--page dashboard`（ページだけの上書き `pages/dashboard.md`）、`--output-dir`（置き場所）、`--force`（上書き。お客様の許可なしに使わない）
- トークン: `--tokens dtcg`（W3C の Design Tokens の JSON）・`--tokens css`（`:root` の CSS 変数）
- 見本: `--preview`（`preview.html`。コントラストの印つき。Google Fonts を読む `<link>` が入る）
- 3つのつまみ（1〜10）: `--variance`（中央・控えめ ↔ 大胆・左右非対称）、`--motion`（控えめ ↔ 複雑。GSAP のひな形がつく）、`--density`（ゆったり ↔ 詰める。余白の段を変える。7 以上は管理画面の形）
- 言葉と向き: `--lang`（ar・he・zh-Hant など）・`--direction` / `--ui-direction`（ltr・rtl）
- 選ぶ数 `-n`（1〜20）、`--full`（省略しない）、`--rtl`（style・product だけ）

### 2-4. 決まりの読みもの（`vendor/ui-ux-pro-max/references/`）
- `quick-reference.md`: 10 の分野を大事な順に（1 使いやすさ CRITICAL、2 指で押す・反応 CRITICAL、3 速さ、4 スタイル、5 画面の広さ、6 文字と色、7 動き、8 入力と反応、9 移動、10 グラフ）。141 のルールの説明。
- `pro-rules.md`: アプリの仕上げの点検表（アイコン・押した反応・明暗のコントラスト・safe area・使いやすさ）。
- `UPSTREAM-SKILL.md`: 元の手順（何を検索するか、0 件のときは作らない、など）。

### 2-5. そのほか
- `validate_data.py`: データの点検（列・重複・JSON）。
- 検索は BM25（言葉の当たり方で並べる）＋正規表現。分野を省くと自動で選ぶ（外れることがあるので、分野は書く）。

## 3. 事実（✅/❓）
- ✅ ライセンス MIT（「Copyright (c) 2024 Next Level Builder」）。写す・直すことができる。写しの `vendor/ui-ux-pro-max/LICENSE` に原文。— [LICENSE](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/LICENSE)
- ✅ 版 2.15.0（`skill.json`）。HEAD は 2026-12-10 の `95b29e8`。更新はとても活発（clone で 361 コミット）。
- ✅ 写しのスクリプトは標準ライブラリだけ。通信（urllib.request・requests・socket）もプロセス起動（subprocess）も無い（2026-12-10 grep）。`refresh-google-fonts.py`（Google Fonts API を呼ぶ）は写していない。
- ✅ 写しの大きさ 3.5MB・51 ファイル（テストと `__pycache__` は除いた）。データの元の記録 `data-provenance.json` は 58 件、作った日 2026-08-13。
- ✅ データのライセンス: `google-font-licenses.json` は書体ごとのライセンスの一覧（OFL 1894・Apache 2.0 35・UFL 5）。書体そのものは入っていない。`phosphor-icons-upstream.json` は名前と import の一覧で、絵は入っていない。
- ✅ 写しから動かして確かめた（2026-12-10）: 12 分野すべて・`--stack nextjs`・`--design-system`（カップルの写真アプリ／FX の取引ダッシュボード `--density 8 --tokens css --preview --persist`／語学アプリ）・`validate_data.py`（OK）。
- ✅ React 19・Next.js 15/16 とは関係しない（アプリに何も入れない。Python で文と値を出すだけ）。出てくる Next.js の決まりは「nextjs 16.2」向け。
- ✅ iPhone の PWA の注意: 道具自体は関係ない。`--preview` の HTML はブラウザで開くと Google Fonts を取りに行く（つながらなければ、ふつうの書体）。
- ✅ 使いやすさ: 優先度 1 が「使いやすさ（コントラスト 4.5:1・代わりの文字・キーボード）」。`preview.html` はコントラストの比を出す。
- ❓ 元の SKILL.md は「新しいページのたびに `--design-system` を走らせる（REQUIRED）」と書くが、kobadesign は軽く使う方針なので、頼まれたとき・新しいアプリのときだけ使う（判断）。

## 4. 3つのアプリで
- いまの状態:
  - OM: アプリには入っていない。kobadesign の `vendor/` に写しがある（このスキルの中だけ）。
  - KR: `kr-edge/.claude/skills/ui-ux-pro-max/` に古い写し（`preview.py`・`pyside6-qss` なし）。
  - TS: `study-language/.claude/skills/ui-ux-pro-max/`（KR と同じ古いデータ）と、サブスキルの `design-system`・`ui-styling`。DESIGN_SYSTEM.md で「Minimalism & Swiss Style」を採用、推奨 1 位のクレイモーフィズムは不採用。
- 使いどころ:
  - OM: UX のルールを根拠に使う（押せる大きさ 44pt・下タブ 5 個まで・エラーは近くに など）。見た目のおすすめは使わない（下の表）。
  - KR: `chart`（ローソク足・損益のグラフ）と `ux`（表・数字）の根拠。見た目は `terminal-design-rules.md` が先。
  - TS: `ux`（フォーム・正誤・読み上げ）、`--stack shadcn`・`nextjs`。
- **ご決定とぶつかるので使わない**（`notes/skills_frontend_design_ui_ux_pro_max.md` §2）:

| UI UX Pro Max のおすすめ | ぶつかる決まり |
|---|---|
| 「Couple & Relationship App」: Aurora UI＋Soft UI、8〜12 秒で流れるグラデーション、ローズの配色（#BE185D・背景 #FDF2F8）、Storytelling＋Social Proof | OM 案3（地は白 #FDFBF8・黒・グラデーションはホームの上だけで動かない・派手な動きは使わない） |
| 書体 Baloo 2＋Comic Neue（カップルの検索で出た）、日本語は Noto Serif JP＋Noto Sans JP だけ | OM は Zen Kaku Gothic New 700・900 |
| Soft UI の角丸 8〜12px | OM のカードは 24px |
| アイコンはほぼ Phosphor | OM は自分たちで描く色つき、TS は lucide-react |
| チャット・カレンダーの青 #2563EB・フラット | OM の黒いボタンと白いカード |
| `--motion` の上の段（pin・Flip・SplitText）、`motion.csv` のずっと動く飾り、GSAP | OM「派手な動きは使わない」、KR「アニメーションを足さない」。GSAP は3アプリに無い |
| 体験談・Social Proof などランディングの型 | 2人だけの非公開アプリ・個人用の道具には関係ない |
| 語学アプリにクレイモーフィズム（Claymorphism・内と外の影） | TS「影・グラデーションは使わない」 |

## 5. 入れ方
- もう入っている（`vendor/ui-ux-pro-max/`）。アプリには何も入れない。Python 3 があれば動く。
- 新しくするとき: 元のリポジトリの `src/ui-ux-pro-max/data`・`scripts` と `.claude/skills/ui-ux-pro-max/references`・`SKILL.md` を写し直し、`python3 -B scripts/validate_data.py` が OK か見て、`PROVENANCE.md` の日付とコミットを直す。tests と `__pycache__` は入れない。
- 動かすときは `python3 -B`（`__pycache__` をスキルの中に作らない）。書き出し先は `--out` / `--output-dir` でスキルの外にする。

## 6. レシピ（コマンド。スキルのフォルダ `.claude/skills/kobadesign/` から）

1. 3つのアプリの決まりから、トークン・Tailwind の @theme・説明書・見本・コントラスト表を作る
```bash
python3 -B scripts/design_system.py --app om --out /tmp/kd-om
python3 -B scripts/design_system.py --app kr --out /tmp/kd-kr
python3 -B scripts/design_system.py --app ts --brief "flashcard review quiz feedback" --out /tmp/kd-ts
```

2. 新しいアプリの出発点を、UI UX Pro Max の案から作る（文でも、JSON でも）
```bash
python3 -B scripts/design_system.py --app custom --brief "habit tracker minimal calm" --out /tmp/kd-new
python3 -B scripts/design_system.py --app custom --brief /tmp/brief.json --out /tmp/kd-new2
# brief.json の例: {"name":"見本","query":"habit tracker minimal","colors":{"primary":"#0F766E"},"radius":{"card":20},"dont":["絵文字のアイコン"]}
```

3. UX の決まりを根拠つきで探す（1つの目的・2〜5 語。英語がよく当たる）
```bash
V=vendor/ui-ux-pro-max/scripts
python3 -B $V/search.py "back button navigation" --domain ux -n 3
grep -n "bottom-nav" vendor/ui-ux-pro-max/references/quick-reference.md   # 下タブは5個まで、などは読みものの方
python3 -B $V/search.py "error message near field" --domain ux
python3 -B $V/search.py "candlestick trading real-time" --domain chart
python3 -B $V/search.py "safe area touch target" --domain web
```

4. 作り方ごとの注意（Next.js・shadcn・React の速さ）
```bash
python3 -B $V/search.py "image optimization lazy" --stack nextjs
python3 -B $V/search.py "dialog form accessible" --stack shadcn
python3 -B $V/search.py "rerender memo list" --domain react
```

5. 元の道具でデザインシステムを丸ごと（トークン・見本つき。スキルの外に書く）
```bash
python3 -B $V/search.py "FX trading journal dashboard" --design-system -p "FX Journal" \
  --density 8 --tokens css --preview --persist --output-dir /tmp/uupm-fx
```

## 7. 気をつけること・確かめ方
- 出てきた答えは「おすすめ」。プロジェクトの決まり → お客様のご決定 → kobadesign → UI UX Pro Max の順に優先する。上の表のものは出てきても使わない。
- 0 件や外れたときは、言葉を絞って1回だけやり直す。それでもだめなら「データに無かった」と言う（作り話にしない）。
- `--persist` は `--output-dir` を必ず書く（書かないと、いまの場所に `design-system/` を作る）。`--force` はお客様の許可なしに使わない。
- アプリの名前・2人の名前・写真の中身など、個人のことを検索の言葉に入れない。
- 確かめ方: `python3 -B vendor/ui-ux-pro-max/scripts/validate_data.py` が「OK: validated 12 domain files, 23 stack files…」。`scripts/design_system.py` は書き出しのあとにコントラストの NG を数で出す。OM で決まりとぶつかる値（アイボリー・ずっと動く飾り・アイコン集・外の書体など）が出そうになると、書き出しを止める。
- `preview.html` は外のものを読まない。Playwright で幅 1200 の写真を撮って見る。
