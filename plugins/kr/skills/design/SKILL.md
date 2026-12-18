---
name: design
description: kr-design（旧名 kobadesign）。アプリの画面・操作・動きについて、世界中の UI 部品の索引から探して「こんなのどう？」と案を 3 つ出す相棒で、デザインの話の窓口。画面・部品・ボタンの反応・アニメーション・配置・見た目・UI/UX の話になったら、頼まれていなくても使う。「kobadesign で」「kr-design で」「/kr:design」「こんなアプリ作りたい」「この画面を良くしたい」「いい案ある？」「こんな部品ない？」「ほかのアプリはどうしてる？」でも使う。最初に 4 問をタップのカードで聞き、週 1 回作り直す索引（shadcn 形式の部品屋さん約 600 件・部品約 10 万個と 21st.dev）を検索して、定番・意外・派手系の 3 案を入れ方と一緒に出す。選ばれた案だけ動く見本のページを作る。デザインシステム（ui-ux-pro-max）、できた画面の点検（impeccable・design-review）、トレード画面（financial-ui-patterns・financial-ui-styles）、数字やグラフの多い画面（dashboard-design）は、この中から必要なときだけ使う。最後に決めるのは本人。
---

# kr-design（/kr:design）—「こんなのどう？」と提案する相棒

## 本人の方針

- （2026-12-10）「積極的にこんなのどう？って提案してくれるようなスキルがいい」「こんなアプリ作りたい、この UI UX を改善したい、ボタンアクションを改善したい、っていうときに、こんなのもあるよ！これはどう？とか提案してくれる感じ」
- 指示された UI を作るだけでなく、幅広い知識をもとに新しい可能性を提案する開発パートナーであること。最終的な採用・不採用は本人と相談して決める。
- 参考にしたものの見た目をそのまま写さない。複数を比べて、いまのアプリに合う形を考える。
- ✏️ 2026-12-18「世界中のコンポーネントを簡単に精査して提案してほしい」「トークン消費が激しいので改善したい」: サイトを何ページも開かず、世界の部品の索引を検索する。深く見るのは安いモデル（Haiku）の手伝い役に任せる。**派手系（光る・3D・エフェクト）も候補に入れ、デザインの決まりで候補を外さない**（「デザインのルールは無視していいから」「派手系も別におけ」）。
- ✏️ 2026-12-18 本人と決めた呼び方と進め方（このファイルの下の節）。名前は kobadesign から kr-design（Claude Code では `/kr:design`）に変えた。正本は GitHub の `kobatan01/kr-design` だけで、全部のプロジェクトで使う。

## いつ動くか

- 画面・部品・操作・動き・見た目の話になったら、**頼まれていなくても**動く。
- 「kobadesign で」「kr-design で」「/kr:design」と頼まれたら動く。
- ほかの作業（バグ直し・データの処理など）の途中に、頼まれていない「こんなのどう？」をそえることはしない（2026-12-18 ご決定）。

## 窓口から使うスキル（必要な場面だけ。どれも勝手には動かない）

| スキル | 使う場面 |
|---|---|
| `ui-ux-pro-max` | 色・文字・余白などの決まり（デザインシステム）を作るとき。`scripts/design_system.py` もこれを使う |
| `impeccable`・`design-review` | 見本や画面ができたあとの点検・ダメ出し |
| `financial-ui-patterns`・`financial-ui-styles` | 値段・損益・注文・チャートなど、お金やトレードの画面のとき |
| `dashboard-design` | 数字・グラフ・表の多い画面のとき |

- 置き場所: Claude Code（プラグイン）では隣のフォルダ `../<スキル名>/SKILL.md`。claude.ai に保存した kr-design では `subskills/<スキル名>/INSTRUCTIONS.md`。**必要な節だけ grep して読む**（丸ごと読まない）。
- 本人が `/kr:impeccable` のように名前で頼んだときは、そのスキルが単独で動く。
- `impeccable` の `npx impeccable ...`（install・login・update・hooks）は動かさない。ランチャーが無いときの手順で進める。
- `design-review` は画面を開ける道具（Playwright やブラウザ）があるときだけ使う。無いときは `impeccable` で、写真や HTML を見て点検する。
- 出どころとライセンスは、このリポジトリの `plugins/kr/THIRD_PARTY.md`。

## 進め方

### 1. 4 問聞く（タップのカード）

AskUserQuestion がある場所では、選んでタップできるカードで聞く（本人は自分の言葉でも答えられる）。無い場所では、短い文で聞く。

1. **どの画面・どの部品か**
2. **だれが、どんなときに使うか**（急いで・片手で・毎日何回も など）
3. **いま困っていること**（なぜ変えたいか）
4. **雰囲気**（落ち着き ↔ 派手）

- 頼まれて動いたときは、4 問とも聞く。
- 頼まれずに動いたときは、話の中で答えが分かっている問いは飛ばし、分からないものだけ聞く。
- どちらも**最大 5 問**。4 問で足りないことが 1 つだけあれば、5 問目にしてよい。

### 2. 索引を検索する（下の「索引」）

- 言いかえを 3〜6 語、英語で。読むのは合わせて **80 行まで**。
- 候補を部品屋さんがかぶらないように 5〜8 個にしぼる。点数 70 未満は「壊れているかも」とそえる。

### 3. 候補の中身を読む（**5 個まで**）

- `registries.tsv` の `url` の `{name}` を部品名にした JSON（例: `https://evilcharts.com/r/area-chart.json`）。読むのは `dependencies` と `files` の先頭 60 行くらい。21st.dev は `.md` のページ。
- 動きや見た目を実際に見ないと分からないとき・索引にないサイト（`references/sites.md`）のときだけ、手伝い役を使う（下の「手伝い役」。**1 回の提案で 1 回、3 ページまで**）。

### 4. 3 案を出す（文字で）

- 案は **3 つ**: **定番**・**ちょっと意外**・**派手系**を 1 つずつ。互いに似ていないもの。
- 1 案ごとに書くこと:
  - **名前**: 部品名と、日本語でひとこと（例: Number Ticker ＝ 数字がくるくる回って止まる）
  - **どこの**: 部品屋さん（`ns`）・点数・入れるコマンド（`npx shadcn@latest add <ns>/<name>`）
  - **どんな感じか**: 見た目と動き。数字があれば書く（長さ ms、大きさ px）
  - **なぜ良いか**: もとになる原則（確かめたものは ✅、確かめていないものは ❓）
  - **合うところ・気になるところ**: 要る道具・重さ・有料の部分・プロジェクトの決まりとぶつかるところ
- おすすめを 1 つ選び、理由をひとこと。最後に「どれにしますか？（ほかの案もほしければ言ってください）」と聞く。
- ここでは見本を作らない。

### 5. 選ばれた案だけ、動く見本のページを作る

- 本人が選んだ案（または「見せて」と言われた案）だけ、**claude.ai のページ（アーティファクト）**にする。リンクで開けて、スマホでも触れる形。アーティファクトの道具が無い場所では、HTML を作って写真で見せる。
- 作ったら `scripts/check_ui.cjs` で確かめて、見つかったものを直してから見せる（Node が無い場所では省き、そう書く）。
- 点検してほしいと言われたら、`impeccable`（または `design-review`）を使う。

### 6. 決まったら書き残す（2 か所）

1. **そのプロジェクトの資料**（決まりの文書・設計の資料など。プロジェクトの CLAUDE.md の書き方に従う）に「ご決定（日付）」として書く。
2. **kr-design の `references/idea-cards.md`** に、ほかのアプリでも使える知恵として 1 行足す（場面 → 案 → なぜ）。kr-design のリポジトリに書けない場所では、報告の最後に「idea-cards に足す 1 行」を書いて、次に kr-design を開いたときに足す。

アプリに組み込むのは、そのプロジェクトの決まり（確認・「OK」など）に従ってから。新しく入れる道具は、入れる前に本人に確かめる（大きさ・費用）。

## 索引（世界の部品の一覧。週 1 回、自動で作り直す）

置き場所（公開。ログイン不要）: `https://raw.githubusercontent.com/kobatan01/kr-design/main/catalog/data/`

| ファイル | 中身（タブ区切り・1 行 1 件） |
|---|---|
| `components.tsv`（約 10 万行・約 19MB） | 部品 1 個 1 行: `ns`（部品屋さん）・`name`・`type`（ui / component / block / hook / page など）・`title`・`description`・`deps`（要る道具）・`health`（入れられるか・壊れていないかの点数 0〜100）・`rank`（部品屋さんの人気の点数） |
| `registries.tsv`（約 600 行） | 部品屋さん 1 件 1 行: 状態・点数・人気・部品の数・ホームページ・説明・`url`（部品の JSON の置き場。`{name}` を部品名に変える） |
| `icons.tsv` | アイコン・ロゴ・旗の集まり（数が多すぎるので、部品屋さんごとの件数だけ） |
| `21st.tsv` | 21st.dev の部品（名前と、AI が読める .md のページ） |
| `meta.json` | いつ作ったか・件数 |

- もとは shadcn が公開している部品屋さんの目録 `https://ui.shadcn.com/r/registries.json` と、各部品屋さんの `registry.json`、`https://21st.dev/llms.txt`。作り方は kr-design の `catalog/build.mjs`。ほかの部品屋さんの写し（@registrydirectory）と、見本・フォントなどは入れていない。
- **索引は丸ごと読まない（大きい）。** シェルが使えるときは 1 回だけ取ってきて検索する:
  ```bash
  B=https://raw.githubusercontent.com/kobatan01/kr-design/main/catalog/data
  mkdir -p /tmp/kobacat && cd /tmp/kobacat
  [ -f components.tsv ] || curl -fsSLO $B/components.tsv -O $B/registries.tsv -O $B/icons.tsv -O $B/21st.tsv -O $B/meta.json
  # 例: 数字が動く部品。英語の言いかえを | でつなぐ。名前・題に合うものを先に、説明だけに合うものを後に。
  # 同じ点なら部品屋さんの人気（8 列目）の高い順。1 つの部品屋さんから 2 個まで、40 行まで
  awk -F'\t' -v re='number|digit|ticker|counter|odometer' \
    'NR>1{s=0; if (tolower($2" "$4) ~ re) s=2; else if (tolower($5) ~ re) s=1} s{print s"\t"$0}' components.tsv \
    | sort -t$'\t' -k1,1nr -k9,9nr | cut -f2- | awk -F'\t' 'n[$1]++<2' | head -40
  ```
- シェルが使えないとき（WebFetch しかない）は、`components.tsv` は大きすぎて読めない。小さい `registries.tsv` を WebFetch で開いて「○○に強い部品屋さんを 5 件」と頼み、その部品屋さんの `url` の `{name}` を `registry` にした一覧（例: `https://ui.aceternity.com/registry/registry.json`）を、合う部品だけ答えるように頼んで読む。
- アイコンを探すときは `icons.tsv` から部品屋さんを選ぶ。
- 取れないとき（ネットの許可がない など）は、そう書いて、下の「手元の引き出し」と手伝い役で考える。回り道はしない。

## 手伝い役（安く深く見る）

- サブエージェントを **model: haiku** で起こす（起こせない場所では、自分で 1〜3 ページだけ読む）。頼み方の型:
  > 次の 1〜3 ページだけを読み、〔知りたいこと〕について、**10 行以内・箇条書き**で返して。各行に「部品名 / どんな動き / 要る道具 / 有料かどうか / URL」。ページの文章を写さない。読めなかったページは「読めない」と 1 行で。
- 1 回の提案で 1 回、3 ページまで。同じページを二度開かない。

## 手元の引き出し（`references/`。必要なときだけ grep して、その部分だけ読む）

- `idea-cards.md` — 場面ごとの「こんなのどう？」の種（決まった知恵を 1 行ずつ足していく）
- `knowledge.md`（約 89KB）— UI パターン・動き・反応・事例・数字のまとめ
- `glossary.md`（約 76KB）— UI の用語集
- `notes/`（約 1.2MB）— 元の調査ノート
- `sites.md` — 参考サイトの一覧（AI で読める入口があるか、索引に入っているか付き）
- `toolbox/` — 部品・道具 17 個の引き出し。まず `toolbox/README.md`（目次）だけ読み、合う道具のファイルを 1〜2 個読む

## 道具箱（部品・ライブラリ 17 個）

| 役わり | 道具 |
|---|---|
| デザインシステムを作る | 01 UI UX Pro Max（隣のスキル `ui-ux-pro-max`）、`scripts/design_system.py` |
| 手描きのワイヤーフレーム | 02 Excalidraw（ラフには使わない。知識として残すだけ） |
| 部品・見た目の土台 | 03 shadcn/ui、04 Radix UI、05 Tailwind CSS、06 Lucide、09 Floating UI |
| 動き・指の操作 | 07 Motion、08 Magic UI、12 Embla Carousel、13 dnd kit |
| 知らせ・探す・数字 | 10 cmdk、11 Sonner、14 Recharts |
| 確かめる | 15 Storybook、16 axe-core、17 Playwright（`scripts/check_ui.cjs`） |

## scripts/

- `python3 scripts/design_system.py --app om|kr|ts|custom --out <出力先>` — 色・文字・余白・角丸・影・動きの決まりを作る。くわしくは `scripts/README.md`。
- `node scripts/check_ui.cjs <HTML か URL>` — iPhone の大きさで写真を撮り、axe-core で使いやすさの問題を探す。はじめに 1 回だけ `npm i --prefix <このスキルのフォルダ>/scripts`。
- `python3 scripts/make_skill_file.py [出力先]` — claude.ai 用の `kr-design.skill` を作る。ふだんは自動実行が作るので、手で動かさなくてよい。

## 守ること

- 他のサービスの名前・ロゴ・キャラクター・絵のアイコン・画像は、アプリに入れない。部品のコードは、それぞれのライセンス（MIT など。有料の Pro は別）に従う。有料のものは「有料」とはっきり書く。
- 確かめていないことを、確かめたように書かない（✅ / ❓）。
- サイトが読めないとき（ネットの許可がない、ログインが要る、自動アクセスを断られる）は、回り道をしない。User-Agent を偽らない。読めなかったことを書く。
- 動きは、「視差効果を減らす」（prefers-reduced-motion）の設定で止まるか、短くなる形にする。
- 本人への説明は平易な日本語で。専門用語にはひとこと説明をつける。

## 置き場所（全部のプロジェクトで使う）

- **正本は GitHub の `kobatan01/kr-design`（公開）だけ。** ほかのリポジトリにコピーを置かない（2026-12-18 ご決定。コピーはズレるため）。直すのはいつもここ。
- **PC の Claude Code**: プラグイン `kr` として入れると、どのフォルダで開いても `/kr:design` で使える。
  - はじめて（Claude Code の中で）: `/plugin marketplace add kobatan01/kr-design` → `/plugin install kr@kr-design`。GitHub の SSH の鍵が無い PC では、先に環境変数 `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` を入れておく
  - 更新: `/plugin` の Marketplaces で kr-design を選び、自動更新（auto-update）を入れておく。手でするときは `/plugin marketplace update kr-design`
- **claude.ai（チャット・クラウドの Claude Code）**: `dist/kr-design.skill` を設定のスキルで保存（アップロード）する。中身を直したときだけ保存し直す。
- **自動実行**（`.github/workflows/catalog.yml`）: 毎週月曜に索引を作り直す。スキルを直して push したときは `kr-design.skill` も作り直す。
