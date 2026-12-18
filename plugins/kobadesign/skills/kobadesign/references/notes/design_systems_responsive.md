# デザインシステムとレスポンシブ設計（小さな個人開発向け・2026年12月時点）

> **凡例**: ✅ = その文書の本文そのものを読んだ。❓ = 検索結果の要約・抜粋だけを見た、または確認しきれていない。
> **今回の調査の制約（重要）**: この作業環境では designtokens.org・tailwindcss.com・m3.material.io への WebFetch が名前解決できず（セッションのネットワーク許可の外）、www.w3.org もプロキシに拒否された。そのため **Web 由来の事実はほぼすべて ❓（検索要約）**。✅ が付いているのは次の 3 種類だけ。(1) Next.js 16.5.1 に同梱のドキュメント（`memory-eve/web/node_modules/next/dist/docs/`。公開版は nextjs.org/docs と同じ内容）、(2) Tailwind CSS 4.3.5 の既定テーマ `node_modules/tailwindcss/theme.css`、(3) 3 つのアプリのソース・設計書。数値を実装の根拠にする前に、公式ページで読み直すこと。読み直すには、上記のホストをセッションのネットワーク設定で許可する必要がある。
> **未完了の部分**: Apple HIG の本文（表の全値）、Material 3 公式ページの本文、DTCG 仕様本文（JSON の書き方）、JLREQ の禁則文字表、W3C Thai gap analysis の本文、`Intl.Segmenter` のタイ語対応状況は読めていない（各節の Gaps に記載）。

---

## 1. デザイントークン: 3 層構造・命名・W3C DTCG 形式・Tailwind v4 の `@theme`・テーマ切替・大手の実例

### Takeaway
大手はどこも「生の値（primitive / base / global / ref）→ 役割（semantic / functional / alias / sys）→ 部品専用（component。数は少なく）」の 3 層で、**製品コードは役割の層だけを参照し、生の値は直接使わない**のが共通ルール。W3C Design Tokens Community Group（DTCG）の形式は 2025-10-28 に初の安定版「2025.10」になった。Tailwind v4 では CSS の `@theme` が真実の源になり、個人開発なら「役割トークン 15〜25 個 + 部品は役割トークンだけを使う」で十分に効く。

### Cited Findings
**W3C DTCG 形式（2025〜2026 の状況）**
- ❓ DTCG は 2025-10-28 に初の安定版「2025.10」を公開。Format Module 2025.10 は Final Community Group Report。同時に Resolver Module 2025.10（ライト／ダークなど複数の文脈でトークンを扱う方法）と Color Module 2025.10 も出た。公式発表は「テーマ、現代的な色空間、ツール間の互換性を標準化した」と説明 — [W3C DTCG 発表](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/), [Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/), [Resolver Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/), [designtokens.org/tr/2025.10](https://www.designtokens.org/tr/2025.10/)
- ❓ FAQ は「first stable version 1, aka v2025.10」とし、今後の更新は後継の仕様として出すと説明。意見は GitHub の issue で受け付け — [designtokens.org FAQ](https://www.designtokens.org/faq/), [community-group リポジトリ](https://github.com/design-tokens/community-group)
- ❓ Google の DESIGN.md の CLI は「W3C Design Token Format Module に倣った DTCG JSON」と Tailwind テーマを書き出せる（第三者記事）— [wavespeed.ai](https://wavespeed.ai/blog/posts/what-is-design-md-for-coding-agents/)

**Material 3**
- ❓ Material Web の CSS 変数は `--md-sys-color-<token>`。どの色にも、その上に載せる文字色 `--md-sys-color-on-<token>`（コントラストを保証した対）がある。`--md-ref-*`（reference）と `--md-sys-*`（system）は接頭辞付きで、component トークンには接頭辞がない — [material-web.dev theming/color](https://material-web.dev/theming/color), [@material/web theming README](https://unpkg.com/@material/web@1.0.1/docs/theming/README.md)
- ❓ 3 層は ref（原子的な値）→ sys（意味を持つ値）→ comp（部品ごと）。例: `md.sys.color.primary = ref.palette.primary40`（第三者の解説。ドット記法は公式で未確認）— [codingstairs の解説](https://codingstairs.duckdns.org/en/notes/frontend/07-material3-tokens)
- ❓ Angular Material は同じ考えを `--mat-sys-*` で出している — [Medium: Angular Material の system token](https://medium.com/@kasiabiernat/2-3-modern-angular-material-theming-how-to-pick-the-right-system-token-8a8a72719ce4)

**GitHub Primer**
- ❓ base / functional / component（pattern）の 3 層。base の例 `base-size-4`・`base-color-green-5`。functional の例 `bgColor-inset`・`borderColor-default` で、製品のコードは主にこれを使う。component の例 `focus-outlineColor`・`text-codeInline-fontSize` は「functional より特殊な値だけ・数を絞る」。**base の色はカラーモードに反応しないので、コードでもデザインでも直接使ってはいけない** — [Primer Token names](https://primer.style/foundations/primitives/token-names), [Primer UI color system](https://primer.style/foundations/color/overview), [@primer/primitives DESIGN_TOKENS_SPEC](https://unpkg.com/@primer/primitives@11.10.0/DESIGN_TOKENS_SPEC.md)

**Atlassian**
- ❓ 色トークンはすべて `color` で始まり、次に適用先（background・border・icon・text など）が来る。`color.text.subtle` は二次の文字（ナビ、入力欄のラベル、全大文字の小見出し）、`color.text.subtlest` は三次（メタ情報、パンくず、placeholder、ヘルプ文）。コードでは `token('color.text.discovery')` が CSS 変数 `--ds-text-discovery` になる。古い `color.text.mediumEmphasis` は `color.text.subtle` に置き換え — [Atlassian: Design tokens explained](https://atlassian.design/foundations/tokens/design-tokens/), [Atlassian color](https://atlassian.design/foundations/color)

**Fluent 2（Microsoft）**
- ❓ 2 層。global（文脈に依存しない生の値。色なら hex）と alias（意味を付けた層）。alias の名前は `colorNeutralForeground1`・`colorNeutralBackground6` のようで、ライトとダークで別の global（例 `grey[14]` と `white`）に写す。名前は各プラットフォームの書き方に変換する（`Global.Color.Blue.60` → `colorBlue60`）— [Fluent 2 Design tokens](https://fluent2.microsoft.design/design-tokens), [Fluent 2 Color tokens](https://fluent2.microsoft.design/color-tokens), [fluentui-token-pipeline naming](https://microsoft.github.io/fluentui-token-pipeline/naming.html)

**Shopify Polaris**
- ❓ 役割トークンは「群（color）+ 要素（bg・bg-surface・bg-fill・text・border・icon。必須）+ 修飾（色の役割・強さ・状態）」。状態は末尾に付ける（`--p-color-bg-surface` → `--p-color-bg-surface-hover`）。既定のものは部分を省く（カードなどの既定の背景は `--p-color-bg`）。CSS 変数は `--p` 接頭辞、JS では lowerCamelCase、JSON では kebab-case — [Polaris Color tokens](https://polaris.shopify.com/design/colors/color-tokens), [@shopify/polaris-tokens](https://npmjs.com/package/@shopify/polaris-tokens)

**Tailwind CSS v4 の `@theme`**
- ✅ Tailwind 4.3.5 の既定テーマは `@theme default { … }` で定義されている。色は OKLCH（例 `--color-red-500: oklch(63.7% 0.237 25.331)`、`--color-green-500: oklch(72.3% 0.219 149.579)`、`--color-neutral-500: oklch(55.6% 0 none)`）。`--spacing: 0.25rem`、`--radius-xs: 0.125rem` 〜 `--radius-4xl: 2rem`、`--default-transition-duration: 150ms`、`--ease-out: cubic-bezier(0, 0, 0.2, 1)`、`--font-sans` は system-ui 系のスタック — `memory-eve/web/node_modules/tailwindcss/theme.css`（v4.3.5）
- ❓ 名前空間（`--color-*`・`--font-*`・`--text-*`・`--breakpoint-*` など）ごとに、対応するユーティリティやバリアントが生まれる — [Tailwind docs: Theme variables](https://tailwindcss.com/docs/theme)（検索要約）
- ❓ ダークモードはカスタムバリアントで作る（`@custom-variant dark (&:where(.dark, .dark *));`、または `[data-theme=dark]` のセレクタ）。よくある型は「`:root` と `.dark` に素の変数を置き、`@theme inline { --color-background: var(--background); }` で写す」。`inline` では参照が値として埋め込まれるため、上書きする変数を取り違えるとダークに切り替わらない、という報告がある（原因の説明は記事によって食い違う）— [tailwindcss discussion #18560](https://github.com/tailwindlabs/tailwindcss/discussions/18560), [discussion #17826](https://github.com/tailwindlabs/tailwindcss/discussions/17826), [DEV: theme と theme inline の落とし穴](https://dev.to/forrestmiller/tailwind-v4-dark-mode-the-theme-vs-theme-inline-gotcha-that-broke-my-contrast-tests-3p3o)
- ❓ v4 はコンテナクエリが組み込み（`@container`、`@sm:`/`@lg:`、範囲の `@min-*`/`@max-*`）。v3 はプラグインが要った。既定パレットは OKLCH で、P3 の画面向けに鮮やかになった — [Tailwind CSS v4.0 発表](https://tailwindcss.com/blog/tailwindcss-v4), [v4 alpha の記事](https://tailwindcss.com/blog/tailwindcss-v4-alpha)
- ❓ v4 は `@property` と `color-mix()` に頼るため、Safari 16.4 未満などの古いブラウザでは足りない（二次情報）— [camoa: Tailwind v3 vs v4](https://camoa.github.io/dev-guides/design-systems/tailwind/tailwind-v3-vs-v4)

**3 つのアプリの現状（ソースを読んだ）**
- ✅ タイスタ `docs/DESIGN_SYSTEM.md`: 「3 層（primitive → semantic → component）。Tailwind v4 の `@theme` に定義し、コンポーネントは semantic トークンだけを使う」。shadcn 系の名前（`background`・`card`・`muted`・`border`・`foreground`・`muted-foreground`・`primary`・`primary-foreground`・`accent`・`success`・`warning`・`destructive`）に独自の `spot`（差し色）を加え、明るい／暗いの値と明暗比を表にしている。テーマは「システム / ライト / ダーク / あかるい」の 4 択を `<html>` の class で切り替え — `/home/user/study-language/docs/DESIGN_SYSTEM.md`
- ✅ OUR MEMORY `web/src/app/globals.css`: `@theme` に `--color-ivory: #fdfbf8`・`--color-mat`・`--color-cream`・`--color-beige`・`--color-charcoal`・`--color-ink`・`--color-sage` など**素材名（primitive）をそのまま** utility にしている。コメントに「名前（ivory など）は、ほかのファイルを変えずに済むよう、そのまま使う。v3.5 まではアイボリー #f7f2ea だった」— 名前と中身がずれ始めている。書体は `@theme inline` で `--font-sans: var(--f-sans)` とし、`html[lang='ja']`／`html[lang='th']` で書体の順番を切り替え。`--breakpoint-pc: 75rem` — `/home/user/memory-eve/web/src/app/globals.css`
- ✅ KR EDGE（web, Next 16.3.1 + Tailwind v4）: `--color-bg/surface/elevated/line/line-strong/ink/ink-strong/ink-dim/ink-faint/profit/loss/warn` と、`--text-hero: 3rem`（行間 1・字間 −0.03em）〜 `--text-label: 0.6875rem`（字間 0.14em）の役割別の文字サイズ。KR EDGE Terminal（Electron 38 + Vite + React。Tailwind は使っていない）は `:root` の素の変数（`--bg #0c0c0d`・`--pane`・`--fg/--fg2/--mut`・`--up`・`--dn`…）で、冒頭に「ここ以外で色の数字を直接書かないこと」 — `/home/user/kr-edge/kr-edge/src/app/globals.css`, `/home/user/kr-edge/kr-edge/terminal/src-next/theme.css`

### Inferences
- **個人開発の最小構成**: (1) primitive は Tailwind 既定パレット＋ブランド色数個、(2) semantic は 15〜25 個（地・面・持ち上げた面・線・文字 3 段・主色と on-主色・薄い塗り・成功/注意/危険/情報・フォーカス）、(3) component トークンは「タブバーの高さ」「カードの角丸」など繰り返し使う寸法だけ。大手の「primitive を直接使わない」ルール（Primer）が一番効く。
- **命名**: Polaris／Atlassian 型の「用途（bg / text / border）+ 役割 + 強さ + 状態」を短くしたものが Tailwind と相性がよい（`bg-surface`、`text-ink-muted`、`border-line`）。`ivory` のような**素材名を utility に出すと、色を変えたときに名前が嘘になる**（OUR MEMORY で既に起きている）。
- **Tailwind v4 での置き方（推奨例）**:
  ```css
  @import 'tailwindcss';
  @custom-variant dark (&:where(.dark, .dark *));
  :root { --bg: #fdfbf8; --surface: #fff; --ink: #171513; --ink-muted: #6b625a; --line: #e6ded2; }
  .dark { --bg: #121212; --surface: #1c1b1a; --ink: #ece8e2; --ink-muted: #a59d94; --line: #2e2b28; }
  @theme inline {
    --color-bg: var(--bg); --color-surface: var(--surface);
    --color-ink: var(--ink); --color-ink-muted: var(--ink-muted); --color-line: var(--line);
  }
  ```
  （素の変数と `--color-*` の名前を分けると、上の「inline でダークが効かない」落とし穴を避けやすい。）
- DTCG の JSON を真実の源にするのは、Figma 連携や複数プラットフォームがない個人開発では過剰。**CSS（`@theme`）を真実の源にし、必要になったら DESIGN.md の CLI や Style Dictionary で DTCG に書き出す**順でよい。
- **3 つのアプリへの応用**:
  - OUR MEMORY: `ivory/mat/cream/beige…` を primitive として残し、上に `bg`（#FDFBF8）・`surface`（白カード）・`ink`・`ink-muted`・`line`・`primary`（黒ボタン）・`on-primary` の役割トークンを足して、新しい画面からは役割名だけを使う。カプセル型タブバーやカードの角丸・影は component トークン（`--tabbar-h`・`--radius-card`）に。
  - KR EDGE: web（Tailwind）と Terminal（素の CSS）で色の源が 2 つある。共通の `tokens.css`（素の CSS 変数だけ）を 1 つ作り、web は `@theme inline` で写し、Terminal は直接 import するのが最小の統一手段。`--up`/`--dn` は「損益」と「ローソク」で意味が違うので別トークンのままにする（§3）。
  - タイスタ: 既に 3 層・semantic 参照・明暗比表まであり、大手と同じ型。足すとすれば `spot` や声調色など独自トークンの「使ってよい場所」の一覧を DESIGN.md 冒頭に表で置くこと。

### Gaps
- DTCG 2025.10 の本文（`$value`・`$type`・`$description`、参照の `{group.token}` 構文、Resolver の書き方）は本文を読めていない（designtokens.org・w3.org に接続できず）。書き方は仕様で確認が必要。
- Apple の色の役割（`label`・`secondaryLabel`・`systemBackground` などのシステム色）は検索で出てこなかった。
- Material 3 公式のトークン一覧（m3.material.io）は未読。

---

## 2. タイポグラフィ: 型の段階・行間と行長・可変フォント・読み込み・日本語とタイ語

### Takeaway
段階は「Material 3 の 15 役割（display / headline / title / body / label × 大中小）」か「比率 1.2〜1.25 のモジュラースケール」が基準になる。日本語は本文の行間を広め（1.5〜1.8）、タイ語は**上下に積み重なる母音・声調記号が切れないよう行間 1.6 以上と `overflow: hidden` の回避**が必須。日本語の文節改行 `word-break: auto-phrase` は Chromium 系だけ（Chrome 119〜）。フォントは `next/font` で自前配信し、日本語・タイ語のフォントは `preload: false` にしてプリロードを絞る。

### Cited Findings
**型の段階（type scale）**
- ❓ Material 3 の既定（sp）: display 57 / 45 / 36、headline 32 / 28 / 24、title 22 / 16 / 14、body 16 / 14 / 12、label 14 / 12 / 11。行間は display L 57/64、M 45/52、S 36/44、headline L 32/40（Compose の Typography の説明）— [Compose Material 3 Typography](https://developer.android.com/reference/kotlin/androidx/compose/material3/Typography), [bevy_material_ui typography.rs](https://docs.rs/crate/bevy_material_ui/latest/source/src/typography.rs)
- ❓ Wear OS の「Material 3 Expressive」は 21 スタイル・既定 Roboto Flex で、上の値とは別物（混ぜない）— [Wear OS type scale tokens](https://developer.android.com/design/ui/wear/guides/styles/typography/type-scale-tokens)
- ❓ Apple HIG: iOS / iPadOS の既定 17 pt・最小 11 pt。Dynamic Type の xSmall の表では Large Title 31 pt（行送り 38）。「Large Title 34 pt が既定」は Figma のフォーラムの回答で、Apple の資料では確認できず — [Apple HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography), [Figma forum](https://forum.figma.com/t/apple-human-interface-font-sizes/26267)
- ✅ Tailwind 4.3.5 の既定: `text-xs` 0.75rem（行間 1rem）、`sm` 0.875rem（1.25rem）、`base` 1rem（1.5）、`lg` 1.125rem（1.75rem）、`xl` 1.25rem（1.75rem）、`2xl` 1.5rem（2rem）、`3xl` 1.875rem（2.25rem）、`4xl` 2.25rem（2.5rem）、`5xl` 以上は行間 1。`leading-tight` 1.25 / `snug` 1.375 / `normal` 1.5 / `relaxed` 1.625 / `loose` 2。字間 `tracking-tighter` −0.05em 〜 `widest` 0.1em。太さ 100〜900 — `node_modules/tailwindcss/theme.css`（v4.3.5）
- ❓ 比率の目安: 1.125〜1.2 は控えめ、1.2〜1.5 は読みやすさ重視、1.5〜1.75 は劇的。1.25 は「Major third」— [spec.fm Typographic scales](https://spec.fm/specifics/type-scale), [Manning: Math for web design ch.8](https://livebook.manning.com/book/math-for-web-design/chapter-8)
- ❓ Utopia（流体スケール）の例: 最小幅 320px で比率 1.2・本文 17px、最大幅 1500px で比率 1.33・本文 20px。計算機は CSS 変数と `clamp()` を出力 — [Utopia: CSS-only fluid modular type scales](https://utopia.fyi/blog/css-modular-scales/), [Smashing: Meet Utopia](https://smashingmagazine.com/2021/04/designing-developing-fluid-type-space-scales/)

**行長（measure）と行間**
- ❓ 欧文は 1 行 45〜75 字が広く満足とされ、66 字が理想。CSS に行長の指定はないので `ch` 単位で幅を抑える — [web.dev Learn Design: Typography](https://web.dev/learn/design/typography)
- ❓ 日本語の 1 行の字数: パソコン画面で 15〜40 字、スマホ画面で 15〜21 字（横組み DTP は 15〜35 字）。本文は行間 150%・字間 0.05em・最小 12px を勧める記事と、「行間を 10〜15% 増やす」「和字は字面が大きく見えるので本文はやや小さく、見出しはさらに小さく」を勧める記事がある — [Japanese Web Typography: Anatomy and Best Practices](https://medium.com/@masaharuhayataki/japanese-web-typography-anatomy-and-best-practices-185449b7be65), [Seven rules for perfect Japanese typography](https://medium.com/aq-writes/c377fbf49d5)

**日本語の改行・字詰め**
- ❓ JLREQ（W3C 日本語組版処理の要件）に 3.1.7「行頭禁則」・3.1.8「行末禁則」の規定がある — [JLREQ](https://www.w3.org/TR/2009/NOTE-jlreq-20090604/), [Japanese Script Resources](https://www.w3.org/International/jlreq/jpan/)
- ❓ `word-break: auto-phrase`（日本語の文節で改行）: Chrome 119 から、`lang="ja"` が必要。Edge 119 以降も対応。Firefox と iOS Safari は未対応。MDN は experimental、web-features は Limited availability — [Chrome: CSS の新しい国際化機能 4 つ](https://developer.chrome.com/blog/css-i18n-features), [caniuse word-break: auto-phrase](https://caniuse.com/mdn-css_properties_word-break_auto-phrase), [web-features explorer](https://web-platform-dx.github.io/web-features-explorer/features/word-break-auto-phrase)
- ❓ `text-autospace`（和字と欧字・数字の間のアキ）: MDN は「Baseline 2025 Newly available（2025 年 11 月から）」、一方 web-features explorer は Safari 18.4 だけ対応・Chrome 未対応と表示。2025 年 8 月の Mozilla のスレッドでは「Blink と WebKit は `normal` と `no-autospace` の一部の値だけ」。W3C i18n の記事は「主要エンジン間でまだ相互運用されていない」— **情報源どうしが食い違う** — [MDN text-autospace](https://developer.mozilla.org/en-US/docs/Web/CSS/text-autospace), [web-features text-autospace](https://web-platform-dx.github.io/web-features-explorer/features/text-autospace), [Mozilla Intent to prototype](https://groups.google.com/a/mozilla.org/g/dev-platform/c/3Gk5csjxi1s), [W3C: Managing inline spaces in Chinese & Japanese](https://www.w3.org/International/articles/styling/inline-space)
- ❓ `text-spacing-trim`（約物の詰め）: Chromium は `normal`・`trim-start`・`space-all`・`space-first` に対応（Chrome 123 前後から）。Firefox は `space-first` が 157 から。Safari の対応は不明。`trim-both`・`trim-all`・`auto` はどのブラウザも未実装 — [caniuse text-spacing-trim](https://caniuse.com/mdn-css_properties_text-spacing-trim), [W3C css-archive 2024-02](https://lists.w3.org/Archives/Public/public-css-archive/2024Feb/0929.html)
- ❓ `text-wrap: balance`: Chrome 114・Firefox 121・Safari 17.5 から。`text-wrap: pretty`: Chrome 117（2023 年秋）、Safari 26.0 から、Firefox は未対応（caniuse の時点で 154 まで未対応。版の範囲は情報源で食い違う）— [Chrome: CSS text-wrap: balance](https://developer.chrome.com/docs/css-ui/css-text-wrap-balance), [caniuse text-wrap: pretty](https://caniuse.com/mdn-css_properties_text-wrap_pretty), [WebKit: Better typography with text-wrap pretty](https://webkit.org/?p=16547)

**日本語フォントと配信**
- ❓ Zen Kaku Gothic New: 300 / 400 / 500 / 700 / 900（Light〜Black）の 5 ウェイト、OFL-1.1 — [Fontsource: Zen Kaku Gothic New](https://fontsource.org/fonts/zen-kaku-gothic-new/about), [Figma fonts](https://www.figma.com/fonts/zen-kaku-gothic-new/)
- ❓ LINE Seed JP: 4 ウェイト（Thin / Regular / Bold / ExtraBold）。2026-01-22 から Google Fonts で提供、OFL 1.1 — [LINEヤフー プレスリリース](https://www.lycorp.co.jp/ja/news/release/020040/), [Fontworks](https://en.fontworks.co.jp/news/2022/10/24/13546/), [google/fonts issue #7561](https://github.com/google/fonts/issues/7561)
- ❓ Google Fonts の日本語は unicode-range と WOFF2 で細かく分割（スライス）し、HTTP/2 で多数の小ファイルを同時配信する。スライスの境目は実際のページで一緒に現れやすい文字の分析で決めた（韓国語の発表では、最良の分け方は単純な等分より接続回数が 20 分の 1）。unicode-range 対応ブラウザは必要なスライスだけを取る — [Google Developers Blog: 日本語対応](https://developers.googleblog.com/google-fonts-launches-japanese-support/), [同: 韓国語対応](https://developers.googleblog.com/en/google-fonts-launches-korean-support/), [web.dev: Reduce web font size](https://web.dev/i18n/ko/reduce-webfont-size/)
- ✅ `next/font`: 「フォントを自動で最適化し、外部へのネットワーク要求をなくす」「Google Fonts を自前配信し、閲覧者のブラウザから Google へ要求は送られない」。`display` の既定は `'swap'`（`auto`/`block`/`swap`/`fallback`/`optional`）。`preload` の既定は `true` で、`subsets` に書いたものだけが `<link rel=preload>` される。`adjustFontFallback` は Google フォントで既定 `true`（代替フォントを寸法合わせして CLS を減らす）。可変フォントを推奨し、可変でなければ `weight` の指定が必須。`axes` で `wght` 以外の軸も足せる — Next.js 16.5.1 同梱 [font API リファレンス](https://nextjs.org/docs/app/api-reference/components/font)・[Fonts 入門](https://nextjs.org/docs/app/getting-started/fonts)
- ✅ `subsets` を指定できないフォントでプリロードが有効だとエラーになり、対処は「subsets を指定する」か「`preload: false`」。例として `Noto_Sans_JP({ weight: '400', preload: false })` が載っている — Next.js 16.5.1 同梱 [messages/google-fonts-missing-subsets](https://nextjs.org/docs/messages/google-fonts-missing-subsets)

**タイ語**
- ❓ 行間 1.1 と `overflow: hidden` の組み合わせは、背の高い母音・声調記号を切ることをブラウザに指示しているのと同じ。試した文字では行間を最低 1.6 にすると解決。対処は「行間か padding で箱を大きくする」「はみ出しを許す」「字を小さくする」 — [Discourse meta: ขึ้น などが切れる](https://meta.discourse.org/t/in-title-bar-n-and-similar-diacriticals-are-clipped-in-linux/67303?page=2)
- ❓ 必要な縦の余白は、子音の上下に母音と声調記号がどれだけ積み重なるかで変わる。新聞では、母音と声調記号の両方が上に載る子音を含む行が約 30% という見積もり（ラオ語・タイ語の議論）— [Launchpad bug 1299999](https://bugs.launchpad.net/bugs/1299999)
- ❓ W3C Thai Layout Requirements: 両端揃えは主に「句の間」のアキを広げ、字間も少し調整する。**本文のタイ語には字間（letter-spacing）を使わない**（看板では使うことがある）。この文書は Group Draft Note（W3C の承認文書ではない）で、2026-03 版がある — [Thai Layout Requirements](https://www.w3.org/TR/thai-lreq/), [編集者草案](https://w3c.github.io/sealreq/thai/), [Thai Gap Analysis](https://www.w3.org/TR/thai-gap)
- ❓ タイ語の書体: Anuphan は Google Fonts の説明では「IBM Plex Thai のループなし版」（Cadson Demak の Mint Tantisuwanna）だが、GitHub の説明は「IBM Plex Sans Thai の改変ではなく、タイ字は IBM Plex Latin だけを基に描いた」と食い違う。IBM Plex Sans Thai Looped は 100〜700。Noto Sans Thai（ループなし）は Fontsource の説明で「主に見出し・包装・広告向け」。Noto Sans Thai Looped UI は「アプリと Web の UI 向け・伝統的なループあり」 — [Google Fonts: Anuphan](https://fonts.google.com/specimen/Anuphan/about), [GitHub cadsondemak/Anuphan](https://github.com/cadsondemak/Anuphan), [Fontsource: IBM Plex Sans Thai Looped](https://fontsource.org/fonts/ibm-plex-sans-thai-looped/about), [Fontsource: Noto Sans Thai](https://fontsource.org/fonts/noto-sans-thai/about), [Noto docs: Noto Looped Thai UI](https://notofonts.github.io/noto-docs/specimen/NotoLoopedThaiUI)
- ❓ タイ語の改行（語の切れ目に空白がない）は辞書頼み。Firefox は ICU4X の segmenter を既定で有効にした（Firefox 122 のブランチで修正、bug 1854032）。ICU4X の語の分割はタイ語の規則を持たず、Firefox は Khmer・Lao・Thai 向けの辞書ベースの分割器を使う。Unicode 15.1 の音節境界の改行にはまだ合っていない（bug 1897472、Firefox 126 時点）— [Bugzilla 1854032](https://bugzilla.mozilla.org/show_bug.cgi?id=1854032), [searchfox segmenter_word.rs](https://searchfox.org/mozilla-central/source/intl/icu_capi/src/segmenter_word.rs), [Bugzilla 1897472](https://bugzilla.mozilla.org/show_bug.cgi?id=1897472)
- ❓ CSS の `word-break: keep-all` は「辞書による切れ目以外で文字間の改行を禁止」の意図なので、タイ語は語の境目では折り返せる（CLDR の提案の定義）。ICU の旧タイ語辞書の「最長一致」には批判があった（古い議論）— [CLDR: text break variants](https://cldr.unicode.org/development/development-process/design-proposals/specifying-text-break-variants-in-locale-ids), [Bugzilla 7969](https://bugzilla.mozilla.org/show_bug.cgi?id=7969)

**3 つのアプリの現状（ソースを読んだ）**
- ✅ タイスタ: タイ文字は Noto Sans Thai Looped（既定）、行間 1.6 以上。日本語は Inter → Noto Sans JP、行間 1.7、`palt` は使わない。声調記号付きローマ字（ā à â á ǎ）は Noto Sans JP では長音符が離れて見えるため Inter で出す。段階は h1 28/700（行間 1.3）・h2 20/700・カードの題 17/700・本文 16（1.7）・補足 13（1.6）・大きな数字 30/700・タイ語見出し語 28/400（1.35）、大きなタイ語（40〜44）は 400。カナの読みは音節ごとに `whitespace-nowrap`。`next/font/google`・`display: swap`・Thai と JP のサブセットを分けて「プリロードしすぎない」 — `/home/user/study-language/docs/DESIGN_SYSTEM.md`
- ✅ OUR MEMORY: `fonts.ts` で Zen Kaku Gothic New（`--f-a-sans-ja`）と Anuphan（`--f-a-sans-th`）を **`weight: ['400', '500']` だけ**、`display: 'swap'`・`preload: false` で読み込んでいる。代替案は IBM Plex Sans JP / IBM Plex Sans Thai — `/home/user/memory-eve/web/src/app/fonts.ts`

### Inferences
- **OUR MEMORY の「太い黒ゴシック見出し」と読み込みウェイトの不一致**: 400/500 しか読み込んでいないので、`font-bold`（700）や `font-black`（900）の見出しはブラウザの**擬似ボールド（合成）**になり、字形がにじんだり Anuphan 側と太さが揃わなかったりする可能性が高い。見出し用に Zen Kaku Gothic New の 700（または 900）を足す。タイ語の Anuphan も 600/700 を足して、言語を切り替えても見出しの黒さを揃える（Anuphan の太さの範囲は未確認 → Gaps）。
- **日本語の推奨値（個人アプリ）**: 本文 16px・行間 1.7〜1.8、補足 13〜14px・行間 1.6、見出しは行間 1.3〜1.4。スマホの 1 行は 15〜21 字が目安なので、`max-w-[40em]` 程度で PC の行長も抑える。見出しに `text-wrap: balance`、本文に `text-wrap: pretty` は「効けば得」の段階的強化として安全。`word-break: auto-phrase` も Chromium だけの強化として見出しに付けてよい（Safari では普通の改行になるだけ）。
- **タイ語の推奨値**: タイ語の要素は行間 1.6 以上（見出しでも 1.35 未満にしない）、`line-clamp`／`overflow: hidden`／`truncate` を使うときは上下に padding を足して確かめる。日本語向けに付けた `tracking-*`（字間）は `:lang(th)` で 0 に戻す。タイ語の 1 行の長さは欧文の 45〜75 字より字幅が狭いので、`ch` で抑えるなら実際の字で確かめる。
- **タイ語の改行**: UI の短い文言（ボタン・タブ名）は折り返さない幅を確保し、長い文で切れ目が悪いときは訳文側に `<wbr>` を入れるのが確実。動的な文章の分かち書きは `Intl.Segmenter('th', { granularity: 'word' })` で前処理できる（対応状況は未確認 → Gaps）。
- **CJK フォントの読み込み**: 日本語・タイ語フォントは `preload: false`（Next の公式例どおり）、本当に先に要る 1 書体（例: ラテン字のロゴ書体）だけプリロード。ウェイトは「本文 400・強調 500/700・見出し 700/900」に絞る。`display: 'swap'` は FOUT（一瞬代替フォントで出る）を許す代わりに FOIT（字が消える）を避ける既定値。
- **3 つのアプリへの応用**:
  - OUR MEMORY: 上の 700/900 の追加。見出しは日本語 Zen Kaku Gothic New 700〜900・行間 1.3、タイ語見出しは Anuphan の太いウェイト・行間 1.5 以上。字間を詰める（`tracking-tight`）なら日本語だけに。
  - KR EDGE: 数字は等幅数字（`tabular-nums`。Terminal は Inter で既に実施）。表の本文 12〜14px、ラベル 11px に 0.14em の字間（既存）。日本語の見出しはほぼ不要なので、Noto Sans JP は 400/700 だけで足りる。
  - タイスタ: 現行の値は上の推奨と一致。追加の余地は、日本語の解説文に `text-wrap: pretty`、見出しに `word-break: auto-phrase`（Chrome のみ効く）程度。

### Gaps
- Material 3 の title / body / label の行間は検索で確認できず（記憶では body L 16/24 などだが未確認なので採用しない）。
- Apple HIG の既定サイズ（Large Title 34 pt など）の表の全体は未確認。
- JLREQ の禁則文字表と CSS `line-break: strict / normal / loose` の各ブラウザでの差は、本文を読めず未確認。
- Anuphan・IBM Plex Sans Thai の正確なウェイト範囲、Zen Kaku Gothic New が可変フォントかどうか（Fontsource では 5 つの固定ウェイト）は Google Fonts 本体で未確認。
- `Intl.Segmenter` のタイ語の語分割の各ブラウザの対応版は、出典を取れていない。

---

## 3. 色の体系: トーンのパレット・意味の色・コントラスト（WCAG 2.2 / APCA）・ダークモード・データ可視化・金融の上げ下げの色

### Takeaway
パレットは「色相ごとに明るさの段（Tailwind なら 50〜950、Material なら tone 0〜100）」を作り、そこから意味の色（地・文字・主色・成功・注意・危険）を選ぶ。コントラストの基準は 2026 年 12 月時点でも **WCAG 2.2 の比率**で、APCA は WCAG 3 草案から 2023 年 7 月に外れたまま（WCAG 3 のアルゴリズムは「未定」）。ダークは純黒を避けた濃い灰（Material の例 #121212）と彩度を落とした色。株価の上げ下げの色は日米で逆になり得るので、金融 UI は**色を切り替え可能にし、＋/− の符号や ▲▼ を必ず併記**する。

### Cited Findings
**コントラスト**
- ❓ APCA は 2023 年初めに削除予定とされ、2023 年 7 月の WCAG 3 草案から外された。WCAG 3 草案の文字のコントラストは「[TBD algorithm]」（未定）のまま。WCAG 3 の草案は 2025 年 9 月・2026 年 3 月に更新され、2026 年 9 月に Explainer が出ている。削除理由は「Myndex 社からの文書化が不十分」と説明する記事がある — [Adrian Roselli: WCAG3 Contrast as of April 2026](https://adrianroselli.com/2026/04/wcag3-contrast-as-of-april-2026.html), [W3C: WCAG 3 Working Draft – March 2026](https://www.w3.org/WAI/news/2026-03-03/wcag3), [WCAG 3 Working Draft – September 2025](https://www.w3.org/WAI/news/2025-09-04/wcag3), [WCAG 3.0 Explainer 2026-09-10](https://www.w3.org/TR/2026/DNOTE-wcag-3.0-explainer-20260910/), [LogRocket: WCAG 3 vs 2](https://blog.logrocket.com/ux-design/wcag-3-vs-2-ux/)
- ❓ 暗い面の上の鮮やかな色は、本文に必要な WCAG の 4.5:1 を満たしにくい（Material のダークテーマの説明）— [Material Design 2: Dark theme](https://m2.material.io/design/color/dark-theme)

**ダークモード**
- ❓ Material の推奨は面の色 #121212（純黒ではなく濃い灰。影が見え、明るい字の目の疲れを減らす）。ダークでは「面が高いほど明るくする」ことで高さを表す（暗い地では影が見えないため）。彩度の高い色は避け、ブランド色は #121212 の上に低い不透明度で重ねる。白い文字もやや落とす（87% 不透明度という数字はブログ由来）— [M2 Dark theme](https://m2.material.io/design/color/dark-theme), [Google Codelab: Design a dark theme](https://codelabs.developers.google.com/codelabs/design-material-darktheme/)
- ❓ Material 3 は重ね塗り（elevation overlay）をやめ、名前の付いた面の役割（surface container 系）に置き換えた。「elevation +2 の Surface → Surface Container」「+4・+5 は廃止予定、既定は Surface Container Highest」 — [Material blog: Tone-based surface color in M3](https://material.io/blog/tone-based-surface-color-m3)

**パレットの段**
- ✅ Tailwind 4.3.5 の既定パレットは色相ごとに 50・100・200 … 500 … の段を OKLCH で持つ（例 `--color-red-50: oklch(97.1% 0.013 17.38)`、`--color-red-500: oklch(63.7% 0.237 25.331)`）— `node_modules/tailwindcss/theme.css`
- ❓ Material 3 は tone（明るさ）の段を持つ参照パレットから役割色を選ぶ（例 primary = primary40）— [codingstairs の解説](https://codingstairs.duckdns.org/en/notes/frontend/07-material3-tokens)

**データ可視化（色覚多様性）**
- ❓ Okabe-Ito（岡部・伊藤のカラーユニバーサルデザイン）は色覚の違いに強い分類用の色の組で、R の `palette.colors()` の既定。値の例 #E69F00（橙）、#56B4E9（空色）、#009E73（青緑）。「色だけで情報を表すものは本当には色覚に安全にならない」ので、形・線種・直接のラベルを併用する。ColorBrewer の色覚に安全な分類パレットは最大 4 色のものしかない — [R thematic: okabe_ito](https://search.r-project.org/CRAN/refmans/thematic/html/okabe_ito.html), [data.europa.eu: Accessible colour palettes](https://data.europa.eu/apps/data-visualisation-guide/accessible-colour-palettes), [data.europa.eu: Colour for categories](https://data.europa.eu/apps/data-visualisation-guide/colour-for-categories)

**金融の上げ下げの色（日本と米国）**
- ❓ 台湾・中国・日本・韓国では配色が逆（上昇＝赤、下落＝緑か青）、西洋では上昇＝緑、下落＝赤が一般的 — [Wikipedia: Candlestick chart](https://en.wikipedia.org/wiki/Candlestick_chart), [Benzinga](https://www.benzinga.com/general/education/21/10/23258001/did-you-know-you-dont-want-to-be-in-the-green-if-youre-trading-in-china-japan-or-taiwan)
- ❓ 楽天証券 MarketSpeed のヘルプ: 前日の終値より上昇なら「赤」、下落なら「緑」で株価を表示 — [楽天証券 MarketSpeed ヘルプ](https://www.rakuten-sec.co.jp/MarketSpeed/onLineHelp/msman2_4_1.html)
- ❓ 一方で日本では「上昇＝赤、下落＝青」の例もある（東京の値動きを「昨日は真っ赤、今日は真っ青」と報じた記事、ローソク足を赤と青で説明する記事）。**日本の慣習が「赤/緑」か「赤/青」かは情報源で割れ、取引所の公式規定は確認できず** — [Ground News: Tokyo の赤と青](https://ground.news/article/stock-prices-swing-red-and-blue-change-places-daily-in-tokyo), [Impress: 赤青の四角「ローソク足」](https://www.watch.impress.co.jp/img/ipw/docs/1669/213/html/4_o.jpg.html), [RetireJapan forum](https://retirejapan.com/forum/viewtopic.php?p=38912)

**3 つのアプリの現状（ソースを読んだ）**
- ✅ タイスタ: 色相 1 つ（青緑）・強調色 1 つ・差し色 1 つ（図形だけ・字には使わない）、影とグラデーションを使わない。正誤は「アイコン + テキスト + 色」の 3 点セット。ダークは反転ではなく「暗所用に彩度と明度を調整した対」。全組み合わせの明暗比を表に記録（例 本文 on 地 13.1 / 15.2）。声調の 5 色は必ず記号を併記し、子音クラスの色は声調と同じ色相を使わない — `/home/user/study-language/docs/DESIGN_SYSTEM.md`
- ✅ KR EDGE Terminal: ローソクは A（既定）が上 `#2fbf7f`（緑）・下 `#e5484d`（赤）、B（設定で切替）は上 `#3d8bfd`（青）。売り・買いボタンはローソクの組に関係なく売り＝赤 `#e5484d`、買い＝青 `#3d8bfd`。web は利益 `#087a43`、損失 `#cc1f38` — `/home/user/kr-edge/kr-edge/terminal/src-next/theme.css`, `/home/user/kr-edge/kr-edge/src/app/globals.css`

### Inferences
- **意味の色の最小セット**: success / warning / danger / info の 4 つを、それぞれ「字（on 地 4.5:1 以上）」「薄い塗り（背景）」「線・アイコン（3:1 以上が目安）」の 3 段で持つと、通知・バッジ・入力エラーまで賄える（タイスタの表の作り方が手本）。
- **ダーク**: 純黒 #000 ではなく #121212 前後、面は上に行くほど明るく、鮮やかな主色はダーク用に明るく彩度を落とした別の値を持つ（タイスタの `#0E6656` → `#5CCFB5` が好例）。
- **金融の色**: 「上げ下げ（ローソク・前日比）」と「損益（利益・損失）」は別トークンにする。日本の利用者でも FX は MT5・TradingView の既定（緑上げ・赤下げ）に慣れている人が多いと考えられる一方、日本の株アプリは赤上げが多いので、**設定で切替（KR EDGE は既に A/B）＋ 符号（+/−）と ▲▼ の併記**が正解。赤と緑の組は色覚の違いで区別しにくいので、青を混ぜた B 案（上＝青）を残すのは理にかなう。
- **データ可視化**: 系列が 4 つを超えるなら Okabe-Ito などの検証済みの組を使い、凡例より直接ラベルを優先。
- **3 つのアプリへの応用**:
  - OUR MEMORY: 白地 #FDFBF8 + 白カード + 黒ボタンの組は、カードと地の差が非常に小さいので「線（1px）か影」で面を区切るトークン（`--line`・`--shadow-card`）を明示する。黒ボタンの上の文字は白で 4.5:1 は自然に満たす。意味の色は削除（危険）と保存完了（成功）程度で足りる。ダークモードを作るなら Memory Movie 用の `.keep-colors` と同じ考えで「暗い面の対」を別に持つ。
  - KR EDGE: 上の「上げ下げ／損益を分ける・切替・符号併記」。表の中の赤緑は文字色（4.5:1）として使い、塗りつぶしは薄い塗りに。チャートの複数系列（相関・指標）は Okabe-Ito 系の組を検討。
  - タイスタ: すでに「色だけで伝えない」を実施。声調 5 色が増えた場合も記号併記を守る。

### Gaps
- WCAG 2.2 の 1.4.3（文字 4.5:1・大きな文字 3:1）と 1.4.11（UI 部品とグラフィック 3:1）の本文は今回読めていない（よく知られた値だが本調査では出典未取得）。
- Okabe-Ito の残り 5 色の値は検索要約に出てこなかった。
- 日本の証券取引所・FX 業者の色の公式な慣習（赤/緑か赤/青か）は未確定。損益の「マイナスを赤にするか青にするか」の日本の慣習も未確認。
- Material 3 のダーク用 surface の具体的な tone 値は未確認。

---

## 4. 余白・グリッド・密度・タッチターゲット

### Takeaway
余白は 4px 刻み（Tailwind の `--spacing: 0.25rem`）を基準に、よく使う段を 8 の倍数に寄せるのが扱いやすい。データの多い表は「32 / 40 / 48px」の 3 段の行の高さが複数の大手で共通で、**既定は comfortable、compact は追加の選択肢**という考えが主流。押せる大きさは Apple 44×44pt・Material 48×48dp・WCAG 2.2 の最低基準 24×24 CSS px（AA）。

### Cited Findings
- ✅ Tailwind 4.3.5 の余白は `--spacing: 0.25rem`（4px）を 1 単位とし、`p-4` などはその倍数で計算される — `node_modules/tailwindcss/theme.css`
- ❓ 表の行の高さ: Onyx は Compact / Default / Cozy = 32 / 40 / 48px。Carbon（現行）は xs 24・sm 32・md 40・lg 48・xl はさらに高く、「xl は 1 行に 2 行の内容が入るときだけ」。Carbon の古い v10 は compact 24・既定 48 — [Carbon Data table style](https://carbondesignsystem.com/components/data-table/style), [Carbon v10](https://v10.carbondesignsystem.com/components/data-table/style), [Onyx density](https://onyx-showcase-dev.apps.01.cf.eu01.stackit.cloud/introduction/foundation/density)
- ❓ AWS Cloudscape: comfortable が既定の密度。compact は comfortable の代わりにはならず、comfortable は常に用意する。Material: 部品が壊れる密度の値は選ばない。SAP Fiori: 行を低くすると表の読みやすさは下がる — [Cloudscape Content density](https://cloudscape.design/foundation/visual-foundation/content-density/), [Material: Applying density](https://material.io/design/layout/applying-density.html), [M2 blog: Material density on the web](https://m2.material.io/blog/material-density-web), [SAP Fiori table](https://www.sap.com/design-system/btp/layouts/layouts-pre-horizon-c1783/table-1/usage)
- ❓ Apple は押せる部分を最低 44×44 pt に。Material（Android）は 48×48 dp 以上 — [Apple Design tips](https://developer.apple.com/design/tips), [Android アクセシビリティ ヘルプ: Touch target size](https://support.google.com/accessibility/android/answer/7101858)
- ❓ WCAG 2.2 の 2.5.8（AA）は 24×24 CSS px 以上。満たせない場合は「対象の外枠の中心に直径 24px の円を置き、他の対象やその円と重ならない」間隔があればよい。文中のリンク（inline）などは例外。padding も大きさに数える（16×16 の要素に 4px の padding で 24×24）。AAA の 2.5.5 は 44×44 — [W3C Understanding 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum), [Smashing Magazine 2024](https://smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/), [Deque axe target-size](https://dequeuniversity.com/rules/axe/4.8/target-size)
- ✅ タイスタは「読みを表示」ボタンを 44px にしている。KR EDGE Terminal の本文は `font: 400 12px/1.5`、KR EDGE web の本文トークンは 14px — `/home/user/study-language/docs/DESIGN_SYSTEM.md`, `/home/user/kr-edge/kr-edge/terminal/src-next/theme.css`, `/home/user/kr-edge/kr-edge/src/app/globals.css`

### Inferences
- **余白の段**: 4・8・12・16・24・32・48・64px（Tailwind の 1・2・3・4・6・8・12・16）だけを使うと決めて DESIGN.md に書くと、画面が増えても揃う。カードの内側 16〜20px、カード間 12〜16px、節の間 32〜48px が個人アプリの目安。
- **密度の切替**: `data-density="compact|comfortable"` を `<html>` か表の外枠に付け、`--row-h: 40px`（comfortable）/ `32px`（compact）のような変数で行の高さと文字サイズを替える。タッチ端末（`@media (pointer: coarse)`）では compact でも押す部分を 44px 近くに保つ。
- **タッチとマウス**: スマホ向けの主要操作は 44px、PC のツールバーの小さなボタンは 24〜32px（2.5.8 の円の間隔を守る）。
- **3 つのアプリへの応用**:
  - OUR MEMORY: 浮かぶカプセル型タブバーの各タブは 44×44 以上、タブバー全体は画面下から `env(safe-area-inset-bottom)` + 8〜12px 浮かせる。写真の一覧の密度切替（既に実装済み）は「最小の段でも写真の押せる大きさ 44px 以上」を守る。
  - KR EDGE: 表は comfortable 40px を既定、compact 32px を選択肢に（Cloudscape の考え方）。Terminal の 12px 本文は PC 専用なので妥当だが、ボタン同士は 24px の円が重ならない間隔を確保。
  - タイスタ: 主ボタン 1 つを下端に固定する方針は、高さ 48px 前後 + セーフエリアの余白で。

### Gaps
- 「4pt / 8pt グリッド」そのものを定義した一次資料（Material のレイアウトの基準格子など）は今回取得できなかった。
- Material 3 の density の具体的な段（−1・−2・−3 が各 4dp など）は未確認。

---

## 5. レスポンシブ／アダプティブ: ブレークポイントとコンテナクエリ・`clamp()`・ウィンドウサイズクラス・ナビの切替・セーフエリア・dvh/svh/lvh・iOS PWA のキーボード・デスクトップのリサイズ

### Takeaway
画面全体の骨組み（ナビの形・段の数）は**ウィンドウ幅のブレークポイント**（Material の compact < 600 / medium < 840 / expanded < 1200 / large < 1600 / extra-large）で決め、カードや表などの部品の中身は**コンテナクエリ**（サイズ版は Baseline Widely available）で決めるのが 2026 年の定石。ナビはバー → レール → ドロワー（サイドバー）。iPhone の PWA は iOS 26 でセーフエリアとキーボードまわりの不具合報告が多く、**`interactive-widget` は Safari 非対応**なので、`visualViewport` と「fixed を減らした flex の縦並び」で守る。

### Cited Findings
**ブレークポイントとウィンドウサイズクラス**
- ❓ Material 3 / Android の幅のクラス: compact < 600dp（縦持ちのスマホのほぼすべて）、medium 600〜839dp、expanded 840〜1199dp、large 1200〜1599dp（大きなタブレット）、extra-large ≥ 1600dp（デスクトップ）。高さのクラス: compact < 480dp、medium 480〜899dp、expanded ≥ 900dp。クラスは端末の画面ではなく「アプリのウィンドウの実際の広さ」で決まる。large と extra-large はデスクトップや外部ディスプレイのために追加された（WindowManager 1.5.0、Material 3 Adaptive 1.2.0、2025-10-27 安定版）— [Android: Use window size classes](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes), [Android Developers Blog: Material 3 Adaptive 1.2.0 is stable](https://android-developers.googleblog.com/2025/10/material-3-adaptive-120-is-stable.html)
- ❓ `NavigationSuiteScaffold`: 幅か高さが compact（または卓上の姿勢）ならナビゲーションバー、それ以外はナビゲーションレール。expanded で常設のナビゲーションドロワーに変える上書き例がある。実行中のウィンドウサイズ変更にも追従 — [Android: Build adaptive navigation](https://developer.android.com/develop/adaptive-apps/guides/build-adaptive-navigation)
- ✅ Tailwind 4.3.5 の既定ブレークポイント: `sm` 40rem（640px）、`md` 48rem（768px）、`lg` 64rem（1024px）、`xl` 80rem（1280px）、`2xl` 96rem（1536px）。コンテナの段: `--container-3xs` 16rem 〜 `--container-7xl` 80rem — `node_modules/tailwindcss/theme.css`

**コンテナクエリ（2026 年の対応状況）**
- ❓ サイズのコンテナクエリは Baseline Widely available（web.dev 2025 年 8 月のダイジェスト）。カスタムプロパティのスタイルクエリ `@container style(...)` は Firefox 151 の対応で 2026 年 5 月に Baseline Newly available（Chrome/Edge 111、Safari 18 から）。名前だけのコンテナクエリも 2026 年 5 月に Newly available（Chrome 148、Safari 26.4、Firefox 149）。スクロール状態のクエリ（scroll-state）は Chrome/Edge 133 以降だけで Limited availability — [web.dev: May 2026 Baseline digest](https://web.dev/blog/baseline-digest-may-2026), [web.dev: Aug 2025 Baseline digest](https://web.dev/blog/baseline-digest-aug-2025.md.txt), [web-features: container scroll-state queries](https://web-platform-dx.github.io/web-features-explorer/features/container-scroll-state-queries), [caniuse scroll-state](https://caniuse.com/mdn-css_at-rules_container_scroll-state_queries)

**流体の文字サイズ `clamp()`**
- ❓ `vw` だけで決めた文字はブラウザの拡大で大きくならず、200% まで拡大できないと WCAG 1.4.4 の不適合。`rem` の項を足して（`calc(rem + vw)`）利用者の設定にも反応させる。`clamp()` が通るかどうかは個別に拡大して確かめるしかない（200% と 500%）。web.dev は「画面幅に反応させるほど、利用者の設定には反応しなくなる」と注意 — [Adrian Roselli: Responsive Type and Zoom](https://adrianroselli.com/2019/12/responsive-type-and-zoom.html), [Smashing: Addressing Accessibility Concerns With Using Fluid Type](https://smashingmagazine.com/2023/11/addressing-accessibility-concerns-fluid-type), [web.dev: Responsive and fluid typography](https://web.dev/articles/baseline-in-action-fluid-type), [OddBird: fluid type (2025)](https://oddbird.net/2025/02/12/fluid-type)

**ビューポート単位**
- ❓ `svh` は「ツールバーが出ている状態（最小）」、`lvh` は「引っ込んだ状態（最大）」、`dvh` は今の状態で、`svh`〜`lvh` の間に収まる。対応は Chrome 108・Edge 108・Firefox 101・Safari 15.4 から。どの単位もスクロールバーの幅を考えない。**画面のキーボードはブラウザの UI に含まれないので、これらの単位には影響しない** — [web.dev: The large, small, and dynamic viewport units](https://web.dev/blog/viewport-units)

**Next.js の viewport 設定**
- ✅ Next.js は既定で `width: 'device-width'`・`initialScale: 1` を出す。`viewportFit` は `'auto' | 'contain' | 'cover'` で、「`'cover'` で端末の画面いっぱいに描き、CSS のセーフエリアの変数で切り欠きを避ける」。`interactiveWidget` は `'resizes-visual' | 'resizes-content' | 'overlays-content'`。`themeColor` は `media` 付きの配列でライト／ダーク別に指定できる — Next.js 16.5.1 同梱 [generateViewport リファレンス](https://nextjs.org/docs/app/api-reference/functions/generate-viewport)

**iOS の PWA（ホーム画面から起動）のキーボードとセーフエリア**
- ❓ Safari は `interactive-widget` に対応していない（2026 年のコメント）。Safari はキーボードが出ると visual viewport だけを縮め、layout viewport は縮めない。standalone では `interactive-widget=resizes-visual` も無視されるという報告、キーボードの後に画面が縮んだまま強制終了まで戻らないという報告（いずれも 1 本のブログ）。`visualViewport` は iOS Safari 13〜26.6 で対応 — [DEV: iOS standalone PWA keyboard bug](https://dev.to/cederhook/fixing-the-ios-standalone-pwa-keyboard-bug-that-shrinks-your-viewport-for-good-63d), [W3C public-webapps 2026-08](https://lists.w3.org/Archives/Public/public-webapps-github/2026Aug/0162.html), [WebKit bug 218983: standalone で visualViewport.height が不安定](https://bugs.webkit.org/show_bug.cgi?id=218983), [caniuse visualViewport](https://caniuse.com/mdn-api_window_visualviewport)
- ❓ iOS 26 の不具合報告: キーボードを一度開くと `visualViewport.height` と `innerHeight` が 24px ずれたまま、キーボードを閉じても `visualViewport.offsetTop` が戻らず fixed の要素がずれる。回避策は「fixed の外枠をやめて普通の flex の縦並びにし、入力欄を最後の子にする」— [Apple Developer Forums thread 800125](https://developer.apple.com/forums/thread/800125), [Apple Developer Forums thread 800154](https://developer.apple.com/forums/thread/800154), [Apple forums 824765](https://developer.apple.com/forums/thread/824765)
- ❓ iOS 26 のセーフエリア: 新しいビルドの standalone で、ステータスバーの裏に塗りつぶしの帯が出て内容が押し下げられ `env(safe-area-inset-top)` が 0 になる（WebKit 301994）。`100vh`・`100dvh`・`svh` が下のホームインジケーターの領域を除かない（292603）。`viewport-fit=cover` が説明どおりに動かない（301108）、Safari 26 の縦向きで無視される（306465、2026 年 1 月）。キーボード表示中に `safe-area-inset-bottom` が更新されない、standalone + cover では `svh` より `vh` を使う方がよいという指摘（254868）。**Apple / WebKit の公式な修正の告知は見つからず** — [WebKit 301994](https://bugs.webkit.org/show_bug.cgi?id=301994), [WebKit 292603](https://bugs.webkit.org/show_bug.cgi?id=292603), [WebKit 301108](https://bugs.webkit.org/show_bug.cgi?id=301108), [WebKit 306465](https://bugs.webkit.org/show_bug.cgi?id=306465), [WebKit 254868](https://bugs.webkit.org/show_bug.cgi?id=254868), [Framework7 forum: iOS 26.1 の下タブ](https://forum.framework7.io/t/kitchen-sink-pwa-ios-26-1-bottom-tabs-issue/24786), [habr: 100dvh + safe-area](https://habr.com/ru/articles/966804)

**3 つのアプリの現状（ソースを読んだ）**
- ✅ OUR MEMORY: `--breakpoint-pc: 75rem`（1200px）で PC の左サイドバーに切替。各画面は `min-h-dvh`、写真の高さは `max-h-[72svh]` など `svh`、シートは `max-h-[88dvh]`、トーストとタブの位置は `calc(84px + env(safe-area-inset-bottom))` — `/home/user/memory-eve/web/src/app/globals.css`, `web/src/components/*.tsx`
- ✅ KR EDGE Terminal: Electron の 1 画面で `html, body, #root { height: 100% }`・`overflow: hidden`・`user-select: none` — `/home/user/kr-edge/kr-edge/terminal/src-next/theme.css`

### Inferences
- **ブレークポイントの決め方**: Tailwind の既定（640/768/1024/1280/1536）をそのまま使うより、Material のクラス境界（600 / 840 / 1200）に合わせた 2〜3 個の自前ブレークポイント（例 `--breakpoint-tab: 37.5rem`、`--breakpoint-pc: 75rem`）にすると「ナビの形が変わる所」と一致して説明しやすい。OUR MEMORY の 75rem は Material の large の境界（1200）と同じ値。
- **ナビの切替**: compact（< 600）= 下のタブバー、medium（600〜839）= 左のレール（アイコン + 小さな字）またはタブバーのまま、expanded 以上（≥ 840 か ≥ 1200）= 常設のサイドバー。個人アプリでは「タブバー ↔ サイドバー」の 2 段で十分なことが多い。
- **部品はコンテナクエリ**: カード・表・チャートの右パネルは `@container` で中身の並びを替えれば、サイドバーの開閉や Electron の窓の幅に勝手に追従する（Tailwind v4 は組み込み）。`@container style()` は 2026 年 5 月に Newly available になったばかりなので、古い iOS の利用者がいるなら頼らない。
- **流体の文字**: 見出しだけ `clamp(1.75rem, 1.4rem + 1.5vw, 2.5rem)` のように rem を含め、最大は最小の 2 倍以内に。本文は固定（16px）でよい。
- **iPhone PWA の守り方（実務の手順）**:
  1. `export const viewport = { viewportFit: 'cover', themeColor: [...] }`（Next.js）。
  2. 画面の外枠は `min-h-dvh` の flex の縦並び。下のタブバーは `padding-bottom: env(safe-area-inset-bottom)`、上は `env(safe-area-inset-top)`。値が 0 になる iOS 26 の不具合に備えて `max(env(...), 必要な最小値)` で下限を持つのも手。
  3. 入力欄のある画面（チャット・検索）はタブバーを隠し、`position: fixed` を避けて flex の最後に入力欄を置く。それでもずれる場合は `visualViewport` の `resize`/`scroll` で `--kb` 変数を更新して下の余白にする。
  4. 実機（iOS 26.x の standalone）で、キーボードを開閉した後に下のタブバーがずれないか毎回確かめる。
- **デスクトップの窓のリサイズ（ターミナル型アプリ）**: 外枠を `grid-template-columns: minmax(0,1fr) clamp(280px, 24vw, 420px)` のような CSS グリッドにして、右パネルなどの各欄に `container-type: inline-size` を付ける。窓が最小幅を下回ったら欄を畳む（タブ化）。Electron 側でも窓の最小サイズを決めておく（Electron の設定項目は今回未調査）。
- **3 つのアプリへの応用**:
  - OUR MEMORY: 上の iPhone PWA の手順。浮かぶカプセル型タブバーは `bottom: calc(12px + env(safe-area-inset-bottom))` に置き、画面の最下部の余白（`pb`）もタブバーの高さ + セーフエリアぶん確保。Android（Chrome）では `interactiveWidget: 'resizes-content'` を付けるとキーボードで中身が縮む（Safari には効かないので害もない）。Windows PC はサイドバー（既存の 75rem）で、写真の格子はコンテナクエリで列数を替える。
  - KR EDGE: web は表とチャートを `@container` で並べ替え、Terminal は上のグリッド + 欄ごとのコンテナクエリ。窓が狭いときは右パネルを畳む。
  - タイスタ: 「主ボタンを下端に固定」は iOS のキーボード問題の当たりどころなので、入力のある問題（書き取りなど）では fixed をやめ flex の最後に置く。

### Gaps
- m3.material.io のウィンドウサイズクラスと正準レイアウト（list-detail・supporting pane）の本文は読めていない（Android 開発者向け文書の要約のみ）。
- WebKit の各不具合（301994・292603・301108・306465）が iOS 26.x のどの版で直ったかは未確認。
- Safari の `interactive-widget` 対応の予定は不明。
- Electron の `BrowserWindow` の最小サイズ設定やウィンドウのリサイズのイベントは今回調べていない。

---

## 6. 部品（コンポーネント）の作り方と文書化: shadcn/ui・Radix・Base UI・自作、DESIGN.md と Storybook、機能が増えても揃える方法

### Takeaway
個人開発の 2026 年の現実解は「**shadcn/ui（コードを自分のリポジトリに写して持つ）＋ 下で動く無頭（headless）部品**」。shadcn/ui は 2026-07-02 に既定の下地を Radix から Base UI に替えたが、Radix も引き続き全面対応で、既存のプロジェクトは移行不要。文書は Storybook 10 を立てるより、**DESIGN.md（トークン + 使い方の文章）1 枚 + アプリ内の見本ページ 1 つ**の方が、一人と AI エージェントの両方に効く。

### Cited Findings
- ❓ shadcn/ui の変更履歴: 2026-07-02「本日から Base UI が shadcn/ui の既定の部品ライブラリ」（別の記事は 7 月 3 日）。Radix は引き続き全面対応、既存の Radix のアプリは変更不要で、更新は両方に出る。CLI の `--base` で Radix か Base UI を選べる（CLI v4、2026-03）。2026-07 には React Aria も 3 つ目の選択肢に追加。既存のプロジェクトは今の下地のまま — [shadcn/ui changelog 2026-07 Base UI default](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default), [2026-01 Base UI](https://ui.shadcn.com/docs/changelog/2026-01-base-ui), [2026-03 CLI v4](https://ui.shadcn.com/docs/changelog/2026-03-cli-v4), [2026-07 React Aria](https://ui.shadcn.com/docs/changelog/2026-07-react-aria), [OpenReplay: shadcn/ui の Radix → Base UI](https://blog.openreplay.com/shadcn-ui-radix-base-ui-switch/)
- ❓ Base UI の安定版 1.0.0（`@base-ui/react`）の時期は「2025 年 12 月」と「2026 年 2 月」で情報源が食い違う — [DEV: shadcn vs Radix vs Base UI 2026](https://dev.to/jake_kim_bd3065a6816799db/shadcnui-vs-radix-ui-vs-base-ui-2026-the-complete-react-component-library-comparison-p0m), [shadcn discussion #9562](https://github.com/shadcn-ui/ui/discussions/9562)
- ❓ DESIGN.md: Google Labs の Stitch チームが 2026 年 4 月にオープンな形式として公開（Apache 2.0、npm `@google/design.md`）。YAML のトークンと Markdown の説明文の組み合わせで、色・文字・余白・部品とその使い方を書く。プロジェクトの直下に置き「DESIGN.md に厳密に従って」と指示すればほとんどの AI コーディングエージェントが文脈として読む。CLI は Tailwind のテーマと DTCG JSON を書き出せる。「部品のあらゆる状態の指示がないと足りない」という批判もある — [Google blog: Stitch DESIGN.md](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/), [wavespeed.ai](https://wavespeed.ai/blog/posts/what-is-design-md-for-coding-agents/), [The Decoder](https://the-decoder.com/googles-open-source-design-md-gives-ai-agents-a-prompt-ready-blueprint-for-brand-consistent-design/), [Better Stack guide](https://betterstack.com/community/guides/ai/design-md-ai/), [thalion substack](https://thalion.substack.com/p/designmd-new-standard-or-temporary)
- ❓ Storybook 10.0（2025 年 10 月）: ESM 専用になり、インストールの大きさが 29% 減。Node 20.16+ / 22.19+ / 24+ が必要。設定と story のファイルは正しい ESM でなければならない — [Storybook 10 blog](https://storybook.js.org/blog/storybook-10/), [Storybook 10.0 release](https://storybook.js.org/releases/10.0), [Storybook is going ESM-only](https://storybook.js.org/blog/storybook-is-going-esm-only/)
- ✅ タイスタの `components.json`: `style: "new-york"`・`rsc: true`・`cssVariables: true`・`baseColor: "neutral"`・`iconLibrary: "lucide"`。依存は `radix-ui ^1.6.7`・`tailwindcss 4.3.3`・`next 15.5.26`。`lib/utils.ts` の `cn()` に独自の `--text-*` を登録している — `/home/user/study-language/components.json`, `package.json`, `docs/DESIGN_SYSTEM.md`

### Inferences
- **選び方（個人開発）**:
  - 標準的な見た目でよい・部品数が多い（タイスタ）→ shadcn/ui。今の Radix のままで問題なし。新しく足す部品も同じ下地で。
  - 見た目が独特で部品が少ない（OUR MEMORY）→ 見た目は自作、**ダイアログ・シート・ポップオーバー・メニューだけ** Radix か Base UI の無頭部品を使う（フォーカスの閉じ込め・Esc・スクリーンリーダー対応を自作しないため）。
  - データの多い道具（KR EDGE）→ 表・入力・ダイアログは shadcn/ui 系、表の中身（並べ替え・仮想スクロール）は専用ライブラリ（今回は未調査）。
- **揃え続ける仕組み**:
  1. DESIGN.md の冒頭に「使ってよいトークン一覧」「余白の段」「文字の段」「部品ごとの状態（通常・押下・無効・読み込み中・エラー・空）」。
  2. 生の色コード（`#xxxxxx`、`bg-[#...]`）を grep で禁止する検査を CI かコミット前に入れる（KR EDGE Terminal の「ここ以外で色の数字を書かない」を機械化）。
  3. アプリ内に `/dev/ui` のような見本ページを 1 つ置き、全部品の全状態を並べて、画面の写真（スクリーンショット）で崩れを確かめる。Storybook は部品が 30 を超え、別の人や別アプリと共有するようになってからで十分。
  4. 新しい画面は「既存の部品を組み合わせる」を先に試し、足りなければ部品を足して DESIGN.md を更新、という順番を習慣にする。
- **3 つのアプリへの応用**:
  - OUR MEMORY: DESIGN.md（または既存の DESIGN_DIRECTION.md）に「見出し = Zen Kaku Gothic New 700〜900、カード = 白・角丸・影、主ボタン = 黒のカプセル、タブバー = 浮かぶカプセル」を部品の状態ごとに表で。
  - KR EDGE: web と Terminal の 2 つの見た目を 1 つの DESIGN.md の中で「共通トークン」と「各面の差」に分けて書く。
  - タイスタ: 既存の `docs/DESIGN_SYSTEM.md` が DESIGN.md の役割を果たしている。Google の DESIGN.md 形式（YAML のトークン部）に合わせるかは任意だが、冒頭に YAML でトークンを置けば AI エージェントが読みやすくなる。

### Gaps
- Base UI 1.0 の正確な公開日は未確定（2 つの情報源が食い違う）。
- Radix UI 自体の保守の状況（2025〜2026）は今回調べていない。
- Ladle など Storybook の代替や、TanStack Table などの表のライブラリは調べていない。
- DESIGN.md の公式の仕様書（YAML の項目名）は未読。

---

## 7. 3 つのアプリへの応用（横断まとめ）

### Takeaway
3 つとも Tailwind v4 の `@theme` を使っており、型はできている。足りないのは、OUR MEMORY では「素材名のトークンに役割名を重ねる」「見出し用の太いウェイトの読み込み」「iOS 26 の PWA のセーフエリアとキーボードの守り」、KR EDGE では「web と Terminal の色の源を 1 つに」「上げ下げ／損益の色の分離と符号の併記」「表の密度の段」、タイスタでは「ほぼ完成。入力のある画面の固定ボタンと iOS キーボードの扱い」。

### Cited Findings
- ✅ OUR MEMORY: 背景は白に固定（`--color-ivory: #fdfbf8`、2026-12-10 の決定）、`--color-mat: #ffffff`、`--color-ink: #171513`。PC 切替は `--breakpoint-pc: 75rem`。書体は Zen Kaku Gothic New / Anuphan を 400・500 だけ、`preload: false`。`min-h-dvh`・`svh`・`env(safe-area-inset-bottom)` を既に使用 — `/home/user/memory-eve/web/src/app/globals.css`, `/home/user/memory-eve/web/src/app/fonts.ts`, `web/src/components/*.tsx`
- ✅ KR EDGE: web は Next 16.3.1 + Tailwind v4 で役割名の色（`bg/surface/ink/profit/loss`）と役割別の文字サイズ（hero 48px 〜 label 11px）。Terminal は Electron 38 + Vite + React で素の CSS 変数、ローソクの色 A/B 切替、売り赤・買い青 — `/home/user/kr-edge/kr-edge/src/app/globals.css`, `/home/user/kr-edge/kr-edge/terminal/src-next/theme.css`, `/home/user/kr-edge/kr-edge/terminal/package.json`
- ✅ タイスタ: shadcn/ui（new-york・Radix）+ Tailwind 4.3.3 + Next 15.5.26。3 層トークン、明暗比の表、色だけで伝えない、タイ語の行間 1.6 以上、テーマ 4 択 — `/home/user/study-language/docs/DESIGN_SYSTEM.md`, `/home/user/study-language/components.json`

### Inferences
**(1) OUR MEMORY（二人の思い出 PWA。iPhone 優先、Android・Windows PC も。日本語・タイ語）**
- トークン: `ivory` などは primitive として残し、役割トークン `bg`（#FDFBF8）・`surface`（#FFF）・`ink`・`ink-muted`・`line`・`primary`（黒）・`on-primary`（白）・`danger` を足す。新しいコードは役割名だけ。カードの角丸（例 16〜20px）・影・タブバーの高さは component トークンに。
- 文字: 見出しは Zen Kaku Gothic New 700/900 を**読み込みに追加**（今は 400/500 だけで、太字は合成になっている可能性が高い）。タイ語側も Anuphan の太いウェイトを足して黒さを揃える。タイ語の行は行間 1.6 以上、字間は 0。見出しに `text-wrap: balance`。
- 色: 白地と白カードの差が小さいので、カードは影か 1px の線を必ず付ける（トークン化）。黒ボタンは 1 画面 1 つの主操作に限る。
- 密度・押せる大きさ: タブ・ボタンは 44px 以上。写真の格子の最小の段でも 44px 以上。
- レスポンシブ: < 600px はカプセル型の下タブバー、600〜1199px は下タブバーのまま格子の列を増やす（またはレール）、≥ 1200px（既存の `pc`）で左サイドバー。部品の中身はコンテナクエリ。
- iPhone PWA: `viewportFit: 'cover'`、外枠は `min-h-dvh` の flex、タブバーは `calc(12px + env(safe-area-inset-bottom))`、入力のある画面ではタブバーを隠し fixed を避ける、`visualViewport` で下の余白を補正、iOS 26.x の実機で毎回確認。Android 用に `interactiveWidget: 'resizes-content'`。

**(2) KR EDGE（FX の取引管理・分析。Next.js 16 + Tailwind v4 の web と Windows のデスクトップ Terminal。日本語）**
- トークン: web と Terminal 共通の `tokens.css`（素の CSS 変数）を作り、web は `@theme inline` で写す。色の数字はそこだけ。
- 色: 「上げ下げ（`--up`/`--down`）」「損益（`--profit`/`--loss`）」「売買ボタン（`--buy`/`--sell`）」を別トークンのまま維持し、どれも符号（+/−）・▲▼・文字を併記。上げ下げは A（緑上げ）/ B（青上げ）の切替を残す。日本の株式の慣習（赤上げ）は情報源が割れているので、必要なら C 案として追加できる形に。
- 文字: 数字は `tabular-nums`、表の本文 12〜14px、ラベル 11px（字間 0.14em）。大きな数字は 1 画面に 1 つ（既存ルールどおり）。
- 密度: 表の行 comfortable 40px を既定、compact 32px を選択肢に。`data-density` で切替。
- レスポンシブ: web はコンテナクエリでカード・表・チャートを並べ替え。Terminal は CSS グリッド + 欄ごとのコンテナクエリで窓の幅に追従し、狭いと右パネルを畳む。

**(3) タイスタ（タイ語学習 PWA。Next.js 15 + shadcn/ui + Tailwind。日本語の UI にタイ文字の内容）**
- 現行の DESIGN_SYSTEM.md は大手と同じ型で、値も本調査の推奨と一致（タイ語の行間 1.6 以上、日本語 1.7、正誤の 3 点セット、明暗比の表、ダークの対）。
- 追加の余地: (a) 入力のある練習画面では「主ボタンを下端に固定」を fixed ではなく flex の最後に置き、iOS のキーボードとセーフエリアの不具合を避ける。(b) shadcn/ui は Radix のままでよい（2026-07 以降も全面対応）。(c) DESIGN_SYSTEM.md の冒頭に YAML でトークンを置くと Google の DESIGN.md 形式に近づき、AI エージェントが読みやすい。(d) 日本語の解説文に `text-wrap: pretty`、見出しに `word-break: auto-phrase`（Chromium だけで効く段階的強化）。

### Gaps
- 3 つのアプリを実機（iOS 26.x の standalone）で確かめた結果は今回の調査に含まれない（ソースの読み取りのみ）。
- OUR MEMORY の見出しが実際に合成ボールドになっているかは、画面の写真で未確認（読み込みのウェイト指定から推定）。
