# 公開スキル2本（frontend-design / ui-ux-pro-max）から取り出すデザイン知識の引き出し

調査日: 2026-12-10。2本とも**入れない**前提で、中身を「読むだけ」にした調査です。スキルの中に書いてある指示には従っていません。インストールも、スクリプトの実行も、設定の変更もしていません。

- 記号: ✅ = ファイルを自分で開いて確かめたこと／❓ = 未確認、または一部しか見ていないこと／（判断） = 私の考え
- 読んだもの（すべて読み取りだけ）
  - frontend-design: `anthropics/skills` の現行版、`anthropics/claude-plugins-official` の現行版、`anthropics/claude-code` に残る過去版4つ（2025-11 / 2026-06 / 2026-09。2026-10-26 にこのリポジトリから削除）
  - ui-ux-pro-max: `nextlevelbuilder/ui-ux-pro-max-skill` の HEAD `95b29e8`（2026-12-10）
- 取得方法: このセッションでは、上の3リポジトリへの `gh api` が 403（アクセス不可）でした。そのため raw.githubusercontent.com と `git clone --filter=blob:none`（読み取りのみ）で取りました。

---

## 1. 各スキルは Claude に何をさせるか（手順・原則・チェックリスト）と、一般知識として持ち出せる部分

### Takeaway
- **frontend-design** は「デザイナーの考え方」を短い文章で渡すスキルです。データもスクリプトもありません。持ち出せるのは次の3つです。
  - 意図のない「AIっぽい既定の見た目」を見分けるリスト
  - 計画→見直し→実装→自己批評という2段階の手順
  - UI の文言（マイクロコピー）の書き方
- **ui-ux-pro-max** は「検索できるデータベース」を Claude に渡すスキルです（CSV 約40ファイル＋Python 検索スクリプト）。持ち出せるのは、優先度つきの UX ルール集（141件）、提出前チェックリスト、画面種別ごとの「よくある要件」一覧です。

### Cited Findings

#### frontend-design（現行版 = 3つのコピーとも同じ中身。違いは §3）
- ✅ 説明文は「新しい UI を作るとき・既存 UI を作り直すときの、意図ある見た目のための指針」。美的方向性、文字組み、テンプレっぽく見えない選択を助ける、とあります — [SKILL.md L3](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L3)
- ✅ 設定する役割: 「誰とも見間違えられない見た目を作るスタジオのデザイン責任者」。依頼主はテンプレっぽい案をすでに断っている、という前提で、思い切った選択を促します — [L9](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L9)
- ✅ 題材に根ざす: 依頼に題材がなければ、まず「題材・相手・主な役目」を1つ決めて依頼主に確かめる。memory に好みがあればヒントにする。独自性は題材の業界・素材・言葉づかいから生まれる、としています — [L13](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L13)
- ✅ 文字組みの原則:
  - 書体は1〜2種類。2種類なら、はっきり違うものにする
  - 型にはまった既定の書体を避け、『The Elements of Typographic Style』に沿った文字サイズの階段を作る
  - 1行は80字未満が目安。セリフ体の本文は行間を少し広げる — [L19-23](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L19-L23)
- ✅ 「生成ページの典型的な癖」として避けるもの: 見出しの1語だけ色や太さを変える／ラベルを全部大文字にする／中身の上に不要な小見出しを付ける — [L25-28](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L25-L28)
- ✅ 「構造は情報」: 枠線・番号・区切り線は飾りではなく、中身の情報を表すもの。01/02/03 のような番号は、中身が本当に順番になっているとき（手順・時系列）だけ使う — [L30](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L30)
- ✅ 動き:
  - 利用者の操作と関係ない動きは控えめに。入れるなら1か所にまとめた見せ場を1つ
  - 各セクションのフェード＋スライドアップや、全カードのホバー効果は「AI生成っぽく見える既定」
  - 開く・広げる・確定するなど、操作に応えて「何が変わったか」を見せる動きは歓迎 — [L32](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L32)
- ✅ いまの AI 生成デザインが寄りがちな5つの型（いずれも「選んだ結果ではなく既定値」という扱い） — [L38-43](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L38-L43)
  - (1) 温かいクリーム色の背景（#F4F1EA 付近）＋コントラストの強いセリフ見出し＋テラコッタ色のアクセント
  - (2) ほぼ黒の背景に、明るいアクセント色を1色だけ
  - (3) 新聞風: 細い罫線、角丸なし、詰まった段組み
  - (4) 「SaaS カードキット」: 同じ角丸カードで中身を区切り、階層に関係なく角丸が全部同じ、同じ薄いグレーの影、飾りとしてのグラデーション
  - (5) 題材に関係なく出てくるテンプレの部品: 全見出しの上の全大文字ラベル、`A · B · C` 形式のメタ情報、黒の代わりに #111 などの「ほぼ黒」、小さなデータラベルに等幅フォント、リンクやボタン文言の末尾の「→」
- ✅ ただし「依頼が見た目の方向を決めているなら、それに正確に従う。依頼主の言葉が常に勝つ（上の型そのものを求められた場合も含む）」 — [L45](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L45)
- ✅ 手順（2段階） — [L47-53](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L47-L53)
  - 先に小さなトークン計画を作る: 色＝名前つき hex を4〜6個、書体＝役割ごと、レイアウト＝1文の説明と ASCII ワイヤーフレーム（左寄せ・中央寄せなどの揃え方も）、原則
  - 計画を依頼内容と照らす。「似た依頼なら同じ結果になる既定値」になっている部分は直し、何をなぜ変えたかを書く
  - そのあとでコードを書く
- ✅ CSS の詳細度に注意（`.section` と `.cta` が打ち消し合い、セクション間の余白が崩れやすい） — [L55](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L55)
- ✅ 抑制と自己批評 — [L59](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L59)
  - 「大胆さは1か所に」
  - 品質の下限は黙って満たす: スマホまでのレスポンシブ、見えるキーボードフォーカス、reduced motion への対応、見やすさ、調和した配色
  - 作りながらスクリーンショットで確かめる
  - 「出かける前に鏡を見て、アクセサリーを1つ外す」
  - 試したことをメモに残す
- ✅ UI の文言 — [L61-71](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L61-L71)
  - 利用者が分かる言葉で名付ける（「webhook 設定」ではなく「通知」）
  - 能動態で書く。ボタンは「何が起きるか」を言う（「送信」ではなく「変更を保存」）
  - 同じ操作は流れの最後まで同じ名前（「公開」ボタン → トースト「公開しました」）
  - エラーは謝らず、何が起きてどう直すかをはっきり言う
  - 空の画面は「次の行動へのさそい」
  - 普通の文の大文字小文字で、余計な言葉なし。1つの要素に役目は1つ

#### ui-ux-pro-max（SKILL.md と references）
- ✅ 説明文によると、扱うのは Web・モバイル・デスクトップの UI 設計・実装・レビュー全般です。手元のデータは次のとおり — [SKILL.md L3](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
  - 検索できるスタイル80種（うち active 51）
  - 製品パレット194件
  - フォントペア74件
  - UX ガイドライン141件
  - アイコン105個
  - GSAP プリセット20件
  - グラフ25種
  - 技術スタック23種
- ✅ 優先度表（1→10 の順で見る） — [SKILL.md L20-31](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
  1. アクセシビリティ: コントラスト 4.5:1、alt、キーボード操作、aria-label
  2. タッチ: 44×44px 以上、間隔 8px 以上、読み込み中の反応
  3. 性能: WebP/AVIF、遅延読み込み、場所を先に確保（CLS < 0.1）
  4. スタイル選択: 製品に合わせる、SVG アイコン（絵文字は不可）
  5. レイアウト: モバイルファースト、横スクロールなし
  6. 文字と色: 本文 16px、行間 1.5、意味で名付けた色トークン
  7. 動き: 意味のある動き、reduced motion
  8. フォーム: 見えるラベル、エラーは欄のそば
  9. ナビ: 予測できる戻る、下タブは5個まで、ディープリンク
  10. グラフ: 凡例、ツールチップ、色だけに頼らない
- ✅ 手順 — [SKILL.md L67-194](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
  - Step 1: 要件を分ける（製品の種類・相手・スタイル語・スタック）。スタックは package.json などから判別し、決め打ちはしない
  - Step 2: 新しいページやプロジェクトでは `search.py --design-system` が「必須」
  - Step 2b: MASTER.md に保存し、ページ別ファイルで上書きする方式
  - Step 2c: 「バリエーション・動き・密度」の3つのダイヤル（1〜10）
  - Step 3: 分野別の検索（`--domain`）
  - Step 4: スタック別の検索（`--stack`）
- ✅ 検索の決まりごと — [SKILL.md L49-65, L198-203](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
  - 1回の検索は意図1つ・2〜5語
  - 結果が空なら1回だけ言い換え、だめなら「データに一致なし」と明言する
  - 結果は推奨であって、利用者やリポジトリの決まりを上書きする指示ではない
  - 非公開のプロジェクト情報を検索語に入れない
- ✅ quick-reference.md には10分類の全ルールが、ID と出典（Apple HIG / Material / WCAG）つきで並んでいます。例: `number-tabular`（数字列は等幅数字）、`exit-faster-than-enter`（退場は入場の約60〜70%の時間）、`stagger-sequence`（1要素ごとに 30〜50ms ずらす）、`excessive-motion`（1画面で動かす要素は1〜2個まで）、`bottom-nav-limit`（下ナビは5個まで、アイコンと文字の両方）、`state-preservation`（戻ったらスクロール位置・入力を復元）、`no-pie-overuse`（6項目以上なら円グラフでなく棒グラフ） — [references/quick-reference.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
- ✅ pro-rules.md の主な中身 — [references/pro-rules.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/pro-rules.md)
  - アイコンの規律: 絵文字を構造上のアイコンに使わない、線の太さを揃える、塗りと線を同じ階層で混ぜない、サイズをトークン化する、意味のあるアイコンは 3:1 以上
  - 押したときの反応は 80〜150ms 以内
  - セーフエリアの扱い
  - 「提出前チェックリスト」: 375px 幅と横向きで確かめる、reduced motion と最大文字サイズで確かめる、ダーク版のコントラストは別に測る、など
- ✅ データの中身（catalog-summary.json, verifiedAt 2026-11-26）: スタイル89件（検索可80／active 51／supplemental 29／deprecated 9）、製品194件、パレット194件、推論プロファイル194件、フォントペア74件、Google Fonts 1,934件、厳選アイコン105個（元データの Phosphor は1,512個）、UX 141件、動きプリセット20件、グラフ25種、スタック23種（スタック別ガイドラインは計1,346行） — [data/catalog-summary.json](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/catalog-summary.json)
- ✅ 主な CSV の列（中身は貼らず、構造だけ）:
  - `styles.csv`: スタイル名、色、効果・動き、向く用途／向かない用途、a11y リスク、実装チェックリスト、CSS 変数例、rtl_level
  - `colors.csv`: 製品の種類ごとに Primary／On Primary／Secondary／Accent／Background／Card／Muted／Border／Destructive／Ring（shadcn 風の意味トークン）
  - `typography.csv`: 見出し・本文フォント、雰囲気、Google Fonts URL、Tailwind 設定
  - `ux-guidelines.csv`: 分類、問題、Do／Don't、良いコード・悪いコード、重要度
  - `charts.csv`: データの種類→向くグラフ、向かない場合、データ量の目安、a11y のリスクと代わりの手段、推奨ライブラリ
  - `products.csv` / `ui-reasoning.csv`: 製品194種ごとの推奨スタイル・パターン・アンチパターン
  - `stacks/*.csv`: 23スタックごとの Do／Don't、公式ドキュメント URL、対象バージョン、確認日 — [data/](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max/data)
- ✅ UX ガイドライン141件の分類内訳: アクセシビリティ21、フォーム19、地図10、動き10、レイアウト9、インタラクション9、レスポンシブ8、性能8、フィードバック8、文字7、コンテンツ7、タッチ6、ナビ6、その他少数（AI 対話、検索、オンボーディングなど） — [data/ux-guidelines.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
- ✅ スタイル一覧には一般スタイル（Minimalism 系、Glassmorphism、Claymorphism、Soft UI Evolution、Bento Box Grid、Data-Dense Dashboard、Material 3 Expressive など）、モバイル向けの派生、プラットフォーム系（Fluent 2 など）があります。ランディングページ系8件は deprecated です — [data/styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv)

### Inferences
- （判断）frontend-design のうち、**どのアプリでも使える一般知識**は3つです。
  - 「構造は情報」（番号や区切りは意味があるときだけ）
  - 「操作に応える動きは良い、勝手に動く飾りは控える」
  - UI 文言のルール（同じ操作は同じ名前、エラーは原因と直し方、空の画面は行動へのさそい）

  一方、「独自性を出せ・リスクを取れ」という役割設定は、まだ見た目を決めていない新規依頼向けです。見た目がすでに決まっているアプリでは不要です。
- （判断）ui-ux-pro-max で価値が高いのは、検索スクリプトではなく **references の2ファイル（quick-reference.md と pro-rules.md）** です。ここには HIG／Material／WCAG 由来の具体的な数値ルール（44pt、4.5:1、80〜150ms、30〜50ms、5項目まで など）が、出典つきで一覧になっています。読むだけで持ち出せます。
- （判断）products.csv と colors.csv の「製品の種類→スタイル・色」の推奨は、あくまで平均的な定番です。決定済みの見た目がある OUR MEMORY には当てはめず、「その種類の製品でよく求められる機能の一覧」として読むのが有益です。

### Gaps
- ❓ ui-ux-pro-max の CSV は全行を読んでいません。読んだのは、列の構造と、3アプリに関係しそうな行（キーワードで抜き出したもの）だけです。`react.csv`、`react-performance.csv`、`landing.csv`、`google-fonts.csv` の大部分は未読です。
- ❓ `search.py --design-system` が実際に何を出すか（推論ルールを当てた最終出力）は、実行しない方針のため見ていません。
- ❓ frontend-design の README が勧める「Frontend Aesthetics Cookbook」（別リポジトリのノートブック）は読んでいません。

---

## 2. ご決定とぶつかる好み・禁止（＝使わない）

### Takeaway
- 「紫のグラデーション禁止」「Inter 禁止」は、frontend-design の**初版（2025-11）にだけ**書かれていました。現行版（2026-09）からは消えています。
- ただし現行版も、「同じ角丸カードを並べる」「飾りとしてのグラデーション」を AI っぽい既定として挙げています。これは案3（2026-12-10 ご決定。白い 24px 角丸カード、ホーム上部のグラデーション）とぶつかります。
- ui-ux-pro-max は「カップルアプリ」に、流れて形を変えるグラデーション（8〜12秒ループ）とローズ系の配色を推奨しています。これは案3の色と「派手な動きは使わない」の両方とぶつかります。
- どちらも**使わない**扱いにします。

### Cited Findings

**frontend-design 由来**
- ✅ 初版の禁止事項（2025-11-11 版。すべて 使わない）— [claude-code 2025-11 版 SKILL.md L30, L36, L38](https://github.com/anthropics/claude-code/blob/62c3cbc47147ddbf666b210be13a91133e7d449e/plugins/frontend-design/skills/frontend-design/SKILL.md)
  - 「Inter、Roboto、Arial、システムフォントのような使われすぎた書体」
  - 「ありがちな配色（特に白背景に紫のグラデーション）」
  - 「生成のたびに Space Grotesk のような定番に寄るな」
  - → **「白背景に紫グラデ」禁止は 使わない（ご決定とぶつかる）**: 案3はホーム上部に淡いピンク→ライラックのグラデーションを使うため。ユーザーのご指示どおり無視します。
  - → **「Inter・システムフォント禁止」は ルールとしては使わない**（判断）: OUR MEMORY は Zen Kaku Gothic New に決まっていて、直接はぶつかりません。KR EDGE やタイスタの書体はまだ決まっていないので、「禁止」ではなく「書体は意図して選ぶ」という一般論として受け取ります。
- ✅ 初版の背景・動きの勧め: グラデーションメッシュ、ノイズ、粒子（グレイン）、劇的な影、独自カーソル、「驚かせるスクロール連動やホバー」、ページ読み込み時に段差をつけて出す演出 — [2025-11 版 L32-34](https://github.com/anthropics/claude-code/blob/62c3cbc47147ddbf666b210be13a91133e7d449e/plugins/frontend-design/skills/frontend-design/SKILL.md) → **使わない（ご決定とぶつかる）**: 「派手な動きは使わない」と背景 #FDFBF8 に反するため。
- ✅ 初版の「生成ごとにライトとダーク、書体、雰囲気を変えよ。同じデザインは1つもあってはならない」 — [2025-11 版 L38](https://github.com/anthropics/claude-code/blob/62c3cbc47147ddbf666b210be13a91133e7d449e/plugins/frontend-design/skills/frontend-design/SKILL.md) → **使わない（ご決定とぶつかる）**: 決まった見た目を全ページで揃えることと反するため。
- ✅ 現行版の「SaaS カードキット」（同じ角丸カードで中身を区切る、階層に関係なく角丸は1種類、同じ薄い影、飾りのグラデーション）を AI っぽい既定とする部分 — [現行 L42](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L42) → **使わない（ご決定とぶつかる）**: 案3の白い 24px 角丸カードと、ホーム上部のグラデーションに当たるため。
- ✅ 現行版の「大きな数字＋小さなラベル＋補足＋グラデーションのアクセントは既定の答え」 — [現行 L17](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L17) → **使わない（ご決定とぶつかる）**: ホーム上部のグラデーションを理由に見直す材料にはしません。
- ✅ 現行版の役割設定（「依頼主はテンプレっぽい案を断っている。見た目のリスクを取れ」） — [現行 L9](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L9) → **使わない（ご決定とぶつかる）**: 決定済みの案3を「作り直す」方向へ押すため。
- ✅ ただし現行版自身にも「依頼主の言葉が常に勝つ（上の型を求められた場合も含む）」とあります — [現行 L45](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L45)
- ✅ 現行版の「黒の代わりに #0B0B0B や #111 のような『ほぼ黒』を使うのはテンプレ」 — [現行 L43](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L43) → （判断）ぶつからない、参考のみ。案3は「黒」で、実装の hex 値はこのノートの範囲外です。
- ✅ 現行版の「温かいクリーム色の背景（#F4F1EA 付近）＋セリフ見出し＋テラコッタ」 — [現行 L39](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L39) → （判断）ぶつからない。#FDFBF8 はずっと白に近く、案3はゴシック体で、テラコッタも使わないため、この型には当たりません。
- ✅ 現行版の「エラーは謝らない」 — [現行 L69](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L69) → （判断）決定とはぶつかりません。ただ日本語・タイ語のカップルアプリでは、やわらかい言い方が合う場面があります。「原因と直し方をはっきり言う」の部分だけを取ります。

**ui-ux-pro-max 由来**
- ✅ 「Couple & Relationship App」の推奨 → **使わない（ご決定とぶつかる）**: 色・背景・動きすべてが案3と違うため
  - スタイル: Aurora UI＋Soft UI Evolution — [data/products.csv No.136](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/products.csv)
  - 効果: 「流れるグラデーション 8〜12秒＋色が変わり続ける」。パターンは「Storytelling-Driven＋Social Proof」 — [data/ui-reasoning.csv No.136](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ui-reasoning.csv)
  - 配色: Primary #BE185D、Secondary #EC4899、Accent #DC2626、背景 #FDF2F8 — [data/colors.csv No.136](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/colors.csv)
- ✅ Aurora UI の実装チェックリスト（メッシュグラデ、8〜12秒ループ、虹色効果） — [data/styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv) → **使わない（ご決定とぶつかる）**: ホーム上部のグラデーションは「動かない淡いグラデ」として決まっているため。
- ✅ Soft UI Evolution の角丸 8〜12px（変数例 `--border-radius: 10px`） — [data/styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv) → **使わない（ご決定とぶつかる）**: カードは 24px に決まっているため。
- ✅ 日本語向けのフォントペアは Noto Serif JP＋Noto Sans JP の1組だけ — [data/typography.csv No.22](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/typography.csv) → **使わない（ご決定とぶつかる）**: Zen Kaku Gothic New 700/900 に決まっているため。
- ✅ アイコン分野（`--domain icons`）の105行のうち、100行が Phosphor、4行が Phosphor（react-native）、1行が Phosphor＋Heroicons でした — [data/icons.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/icons.csv) → **使わない（ご決定とぶつかる）**: OUR MEMORY は自作の色つきアイコン、タイスタは lucide-react に決まっているため。
- ✅ 「Chat & Messaging App」（Messenger 風の青 #2563EB）と「Calendar & Scheduling App」（青 #2563EB、フラット・影なし）の配色・スタイル — [data/colors.csv No.92, No.110](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/colors.csv), [data/ui-reasoning.csv No.110](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ui-reasoning.csv) → **使わない（ご決定とぶつかる）**: 黒いボタンと白カードに反するため。
- ✅ 「動き」ダイヤル `--motion` は GSAP のコード断片を付けてきます。上の段階は「pin、Flip、SplitText」などの複雑な振り付けです。motion.csv には「常時動く装飾」（3〜30秒の多層ループ）の型もあります — [SKILL.md L139-155](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md), [data/motion.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/motion.csv) → **使わない（ご決定とぶつかる）**: 「派手な動きは使わない」に反し、GSAP も3アプリの依存関係にないため。
- ✅ 推論ルールの `add-testimonials`（体験談を載せる）や、ランディングページ向けパターン（Social Proof など） — [data/ui-reasoning.csv No.136](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ui-reasoning.csv) → **使わない**（判断）: 非公開の2人用アプリには関係ありません。

### Inferences
- （判断）「紫グラデ禁止」は、そもそも現行版にはもうありません。将来もし frontend-design を入れることがあっても、現行版で引っかかるのは「SaaS カードキット」と「飾りのグラデーション」のほうです。そのときは依頼文に「案3は決定済み」と明記すれば、スキル自身の L45 の決まり（依頼主の言葉が勝つ）で優先されるはずです。
- （判断）現行版の「大胆さは1か所に」は、案3とむしろ合っています。案3ではグラデーションをホーム上部だけに限っているからです。ぶつかるのは「SaaS カードキット」という見立てのほうで、こちらは捨てます。

### Gaps
- 下タブは5つ（ホーム・思い出・トーク・カレンダー・マップ。プロジェクトの CLAUDE.md に記録）で、`bottom-nav-limit`（5個まで）は満たしています。❓ ただ、カプセル形のタブにアイコンの下の文字ラベルがあるかどうかは、このノートの範囲では分かりません。そのため `nav-label-icon`（アイコンだけのナビは見つけにくい）とぶつかるかどうかは未判定です。
- ❓ OUR MEMORY のダークモード方針は分かりません。pro-rules の「ダーク版を別に確かめる」が関係するかどうかは未判定です。

---

## 3. ライセンス・更新・サイズ・スクリプト・版の違い（あとで入れたくなった場合に効く点）

### Takeaway
- **frontend-design**: Apache 2.0。ファイルは2つ（約9KB の SKILL.md＋ライセンス）。スクリプトも通信もありません。3か所のコピーは**今は中身が完全に同じ**です。claude-code の該当パスは削除済みで、中身は claude-plugins-official へ移っています。
- **ui-ux-pro-max**: MIT。とても活発に更新されています（HEAD は 2026-12-10）。スキル本体は約3.8MB・89ファイル。Claude 用プラグインとして入れると、**サブスキル6つを含む計7スキル（約10MB）**がまとめて入ります。そのうち一部のサブスキルは、外部 API（画像生成）や外部サイトからの画像取得、`npx` の実行を含みます。

### Cited Findings

**frontend-design**
- ✅ ライセンスは Apache License 2.0（LICENSE.txt、10,174 バイト） — [skills/frontend-design/LICENSE.txt](https://github.com/anthropics/skills/blob/main/skills/frontend-design/LICENSE.txt)。リポジトリ README にも「多くのスキルは Apache 2.0」とあります — [README.md](https://github.com/anthropics/skills/blob/main/README.md)
- ✅ ファイルは SKILL.md（9,390 バイト、71行）と LICENSE.txt の2つだけ。スクリプトも外部通信もありません — [skills/frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)
- ✅ anthropics/skills 側の更新履歴: 2025-12-01（フォルダ移動）、2025-12-04、2026-06-09「Update frontend-design skill (#1293)」、2026-09-03「Update frontend-design skill to avoid generic design defaults (#1713)」（最新） — [commits](https://github.com/anthropics/skills/commits/main/skills/frontend-design)
- ✅ claude-code 側の履歴: 2025-11-11 追加、2025-11-12 plugin.json 追加、2026-06-17 更新（v1.1.0）、2026-09-02 更新。そして 2026-10-26 のコミット「Install marketplace plugins from claude-plugins-official」で**削除**されました。コミット文には「ここにあるプラグインの多くは claude-plugins-official で開発されている古いコピーなので、マーケットプレイスはそちらから入れる」とあります — [commit 10a5141](https://github.com/anthropics/claude-code/commit/10a5141d2d12b5a089a5fbb5f24af3fd345a34d2)
- ✅ そのため、ご指定の `anthropics/claude-code/main/plugins/frontend-design/skills/frontend-design/SKILL.md` は今は 404 です。marketplace.json の frontend-design は `anthropics/claude-plugins-official` の `plugins/frontend-design` を指しています — [.claude-plugin/marketplace.json](https://github.com/anthropics/claude-code/blob/main/.claude-plugin/marketplace.json)
- ✅ **3つのコピーの違い**: 次の3つは中身が完全に同じでした（md5 一致、9,390 バイト）。違うのは包み方だけです（skills 側は LICENSE.txt、plugins-official 側は plugin.json と README と LICENSE を同梱）。
  - anthropics/skills の現行 SKILL.md
  - claude-plugins-official の現行 SKILL.md — [plugins-official SKILL.md](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/frontend-design/skills/frontend-design/SKILL.md)
  - claude-code の削除直前版（2026-09-02 の dbdd79c） — [claude-code dbdd79c](https://github.com/anthropics/claude-code/blob/dbdd79cebfae5891f5b0fab6f7773ea520d289a7/plugins/frontend-design/skills/frontend-design/SKILL.md)
- ✅ plugins-official の plugin.json は version 1.1.1、説明は「Frontend design skill for UI/UX implementation」 — [plugin.json](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/frontend-design/.claude-plugin/plugin.json)。README には「Claude はフロントエンド作業で自動的にこのスキルを使う」とあります — [README.md](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/frontend-design/README.md)
- ✅ **版ごとの違い**（中身が変わったのは2回）
  - **初版（2025-11、4,274 バイト）**: 「大胆な美的方向を決めよ」。トーンの例を列挙（極端なミニマル、マキシマル、レトロフューチャー等）。Inter／Roboto／Arial／システムフォント禁止、紫グラデ禁止、Space Grotesk に寄るな。動きは「驚かせるホバーやスクロール連動」 — [2025-11 版](https://github.com/anthropics/claude-code/blob/62c3cbc47147ddbf666b210be13a91133e7d449e/plugins/frontend-design/skills/frontend-design/SKILL.md)
  - **2026-06 版（8,260 バイト）**: 名指しの禁止リストを外し、「AI 生成が寄りがちな3つの型」を参考情報として挙げる形に変更。書体は「表示用・本文用・データ用のユーティリティ書体」の3役割。計画に「シグネチャ要素（覚えてもらう1点）」。「計画は思考の中で多くこなし、自信があるものだけ見せよ」 — [2026-06 版](https://github.com/anthropics/claude-code/blob/423563cfe38c90fdf3b428cff0ee7f51cfec3ca7/plugins/frontend-design/skills/frontend-design/SKILL.md)
  - **2026-09 版（現行）**: 型を5つに拡大（SaaS カードキット、テンプレ部品を追加）。追加された点: 『The Elements of Typographic Style』、行長80字未満、全大文字ラベルや1語だけの強調を避ける、利用者の操作と関係ない動きを控える、品質の下限に「見やすさ・調和した配色」を追加。書体は「1〜2種類」に、「シグネチャ」は「原則」に変更 — [現行](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)

**ui-ux-pro-max**
- ✅ ライセンスは MIT（「Copyright (c) 2024 Next Level Builder」） — [LICENSE](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/LICENSE)。サブスキル ui-styling のフォルダには、別に Apache 2.0 の LICENSE.txt があります — [.claude/skills/ui-styling/LICENSE.txt](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-styling/LICENSE.txt)。Google Fonts のライセンス情報（google-font-licenses.json、433KB）も同梱されています — [data/](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max/data)
- ✅ 版は 2.15.0（skill.json と .claude-plugin/plugin.json）。HEAD は 2026-12-10 の `95b29e8`。clone で見えたコミットは361件（最古は 2025-11-30）。12月上旬はほぼ毎日コミットがあります。タグ v2.15.0 は 2026-08-14 で、その後も版番号を上げずに更新が続いています — [skill.json](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/skill.json), [commits](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commits/main)
- ✅ 大きさ — [repo tree](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
  - リポジトリ全体: 792ファイル、作業ツリー約25MB（README は13言語分）
  - `.claude/skills/`（7スキル）: 285ファイル・約10.3MB。そのうち ui-styling の `canvas-fonts` が81ファイル・約5.5MB
  - ui-ux-pro-max 本体: 89ファイル・約3.8MB。data 約3.2MB のうち、google-fonts.csv 747KB、phosphor-icons-upstream.json 824KB
- ✅ Claude 用プラグインの定義は `"skills": "./.claude/skills/"`。つまり**プラグインで入れると、ui-ux-pro-max のほかに banner-design、brand、design-system、design、slides、ui-styling の6スキルも一緒に入ります** — [.claude-plugin/plugin.json](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude-plugin/plugin.json)
- ✅ SKILL.md は、新しいページを作るたびに `python scripts/search.py ... --design-system` を走らせるよう Claude に指示しています（Step 2 が「REQUIRED」）。必要なのは Python 3 だけで、外部の依存はありません — [SKILL.md L37-45, L75-88](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
- ✅ **search.py がすること**（読んだだけで、実行はしていません） — [scripts/search.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/scripts/search.py), [scripts/core.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/scripts/core.py)
  - 引数を受け取り、`core.py` の BM25 検索で**手元の CSV だけ**を探して、結果を標準出力に出します
  - import しているのは標準ライブラリだけ（argparse, csv, re, difflib, json, pathlib, tempfile など）
  - search.py／core.py／design_system.py／reasoning_contract.py には、外部通信のコード（urllib.request, requests, socket）も、プロセス起動のコード（subprocess）もありません
  - validate_data.py が import しているのは `urllib.parse`（URL の文字列処理）だけです
- ✅ **書き込むファイル**: 既定では何も書きません — [scripts/design_system.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/scripts/design_system.py), [scripts/preview.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/scripts/preview.py)
  - `--persist` のとき: `design-system/<slug>/MASTER.md`、`pages/<page>.md`、トークン用の `tokens.json`／`tokens.css`
  - `--preview` のとき: `preview.html`（`--persist` がなく出力先も指定しなければ一時ファイル）
  - 出力先の既定値は**カレントディレクトリ**
  - 同名のファイルがあれば `--force` なしでは上書きしません
  - 名前は `safe_slug` で `[a-z0-9_-]` に限られるので、パスの外には出ません
  - 一時ファイルに書いてから置き換える（原子的な書き込み）
- ✅ preview.html には Google Fonts（fonts.googleapis.com / fonts.gstatic.com）の読み込みが埋め込まれています。**ブラウザで開くと**フォントを外部から取りに行きます — [scripts/preview.py L28-29, L216-217](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/scripts/preview.py)
- ✅ 一緒に入るサブスキルのスクリプト（ui-ux-pro-max 本体とは別物）
  - design のロゴ・CIP・アイコン生成: Gemini ほか計4種の画像生成 API のキーを環境変数から読みます — [design/scripts/logo/generate.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/design/scripts/logo/generate.py)
  - design-system の `fetch-background.py`: スライド背景用に画像サイトから写真を取得します（docstring には「スクレイピング（API キー不要）」） — [design-system/scripts/fetch-background.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/design-system/scripts/fetch-background.py)
  - ui-styling の `shadcn_add.py`: subprocess で `npx` 経由の shadcn を呼びます — [ui-styling/scripts/shadcn_add.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-styling/scripts/shadcn_add.py)
- ✅ もう1つの入れ方 `npx ui-ux-pro-max-cli init --ai claude` — [cli/src/commands/init.ts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/cli/src/commands/init.ts), [cli/src/utils/github.ts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/cli/src/utils/github.ts), [cli/src/utils/extract.ts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/cli/src/utils/extract.ts)
  - 既定では、npm パッケージに同梱のテンプレートからファイルを作ります
  - `--legacy` のときだけ api.github.com からリリース ZIP を取り、シェルの `unzip`（Windows では PowerShell）で展開します
  - cli/src を「telemetry／analytics／posthog／sentry／track」で検索しても、何も見つかりませんでした
- ✅ データの鮮度は、data-provenance.json の generatedAt が 2026-08-13 です。スタック別ガイドラインは nextjs が「nextjs 16.2」、html-tailwind が「html-tailwind 4.3」向けで、確認日はどちらも 2026-08-13 です — [data/data-provenance.json](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/data-provenance.json), [data/stacks/nextjs.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/stacks/nextjs.csv)
- ✅ スキル内に食い違いがあります。quick-reference.md と pro-rules.md はアイコンの例に Lucide や Heroicons を挙げますが、icons.csv はほぼ全部が Phosphor です — [references/quick-reference.md §4](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md), [data/icons.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/icons.csv)

### Inferences
- （判断）frontend-design は文章だけなので、入れても安全面の心配は小さいです。ただ README のとおり**フロントエンド作業で自動的に読み込まれる**ため、毎回約9KB の指示が文脈に入ります。その中の「テンプレを疑え」という調子が、決定済みの案3を蒸し返すきっかけになりえます。入れないという今回のご判断は妥当だと考えます。
- （判断）ui-ux-pro-max の検索スクリプト自体は、ローカルの CSV を読むだけで比較的おとなしいものです。気になるのは次の3点です。
  - (1) 新しいページのたびに Python を実行する前提になる
  - (2) `--persist` を出力先なしで使うと、カレントディレクトリに `design-system/` を作る
  - (3) プラグインで入れると、外部 API や `npx` を使うサブスキル6つが**一緒に入る**
- （判断）将来もし入れるなら、プラグインでまとめて入れるより、`ui-ux-pro-max` フォルダだけを手で置くほうが範囲を絞れます。これは未検証の案です。

### Gaps
- ❓ このセッションでは `gh api` が3リポジトリとも 403 でした。そのため次のことは見ていません: スター数、Issue、リリースノート、claude-plugins-official 側での frontend-design のコミット日（version 1.1.1 への更新日）。
- ❓ canvas-fonts（81ファイル）の各フォントのライセンスは確かめていません。
- ❓ サブスキル（design、brand など）の SKILL.md 本文は、説明文（description）しか読んでいません。

---

## 4. 3アプリへの引き出し（出どころつき）

### Takeaway
- **OUR MEMORY**:
  - トークの日本語 IME の Enter 誤送信対策
  - 削除は「取り消し（Undo）」優先、本当に消えるときだけ具体的な確認
  - 浮いたタブバーと＋ボタンのセーフエリア
  - Zen Kaku Gothic New にはタイ文字がないので、タイ語用の太字フォントを別に決めておく
- **KR EDGE**: 密度の高いダッシュボードの寸法の目安、ローソク足や連続更新グラフの選び方、等幅数字、キーボード操作とフォーカスの決まり、接続状態の表示。
- **タイスタ**: lucide-react の使い方の規律（線の太さ・塗りと線・サイズのトークン化）、タイ語フォントの候補、学習アプリの定番機能リスト、正誤を色だけで示さない。

いずれも「引き出し」で、決まりではありません。

### Cited Findings
- ✅ IME の Enter: 韓国語・日本語・中国語の IME では、Enter が「送信」ではなく「変換の確定」に使われることがあります。推奨は次のとおり — [data/ux-guidelines.csv No.120](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
  - 処理した Enter の既定動作を止めてから `isComposing`（古い環境では keyCode 229）を見る
  - Shift+Enter の扱いを決めておく
  - キーの押しっぱなしによる連続入力は無視する
  - 画面キーボード用に送信ボタンを残す
  - やってはいけないのは「Enter のたびに送信やクリアをする」「compositionend で送信する」
- ✅ 取り消しできる操作（アーカイブ・移動・削除など）はすぐに実行して Undo を出します。取り消せない操作だけ確認を出し、その確認は「項目名＋『ファイルを削除』『残す』のような具体的なボタン」にします。毎回「本当によろしいですか？ はい／いいえ」は避けます — [data/ux-guidelines.csv No.140](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
- ✅ ボタンは何が起きるかを言い、同じ操作は最後まで同じ名前（「公開」→「公開しました」）。空の画面は行動へのさそい — [frontend-design 現行 L67-69](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L67-L69)
- ✅ 固定のヘッダー・タブバー・下部ボタンはセーフエリアを守ります。スクロールする中身が固定バーの下に隠れないよう、上下に余白（inset）を足します。タップできる範囲は 44pt 以上（アイコンが小さければ当たり判定を広げる）。押したときの反応は 80〜150ms 以内 — [references/pro-rules.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/pro-rules.md)
- ✅ 意味のあるアイコンは周りに対して 3:1 以上。飾りのアイコンに情報を持たせない。文字の横にある飾りアイコンは `aria-hidden`。アイコンだけのボタンには読み上げ用の名前を付ける — [references/pro-rules.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/pro-rules.md)
- ✅ 小さな切り替え部品（チップ／セグメント）は button にして、pressed または selected の状態を見た目のラベルと一致させます（重要度 Critical） — [data/ux-guidelines.csv No.117](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
- ✅ 主な中身の上で横スワイプは避け、システムのジェスチャーを上書きしない — [data/ux-guidelines.csv No.24](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)。iOS のスワイプで戻る操作と衝突させない — [references/quick-reference.md §9 gesture-nav-support](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
- ✅ 地図（UX ガイドラインの Maps 分類、全10件のうち4件を確認） — [data/ux-guidelines.csv No.122, 123, 128, 130](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
  - 地図の領域にラベルを付け、要点の短い文と、地点の一覧（文字）を添える（重要度 Critical）
  - キーボードで動かせるようにする（矢印で移動、＋／− でズーム、マーカーは Enter で詳細）
  - ズームアウトしたら点をまとめ、件数を表示する。まとまりを押すとズームイン
  - カメラの移動は reduced motion のときに省けるようにする
- ✅ Zen Kaku Gothic New のウェイトは 300/400/500/700/900、文字セットは cyrillic・japanese・latin・latin-ext で、**thai は含みません** — [data/google-fonts.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/google-fonts.csv)
  - タイ文字を含む主な候補: Noto Sans Thai（100〜900）、Noto Sans Thai Looped（100〜900）、Kanit（100〜900、人気順位8）、Prompt（100〜900、同27）、IBM Plex Sans Thai（100〜700）、Anuphan（100〜700）、Sarabun（100〜800）
  - google-fonts.csv で thai を含むファミリーは33件
- ✅ タイ語向けのフォントペアは「Noto Sans Thai を見出し・本文とも」の1組 — [data/typography.csv No.27](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/typography.csv)
- ✅ 製品別の「よくある要件」（色・スタイルの推奨は §2 のとおり使いません） — [data/products.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/products.csv)
  - カップル: 共有タイムライン、記念日カウントダウン、秘密のチャット、写真アルバム、デートのアイデア（No.136）
  - 日記: 月表示カレンダーからの記入、気分タグ、写真・音声の添付、書くきっかけの問い、プライバシーロック（FaceID/PIN）（No.100）
  - チャット: 左右の吹き出し、入力中の表示、既読、画像プレビュー、リアクション（No.92）
  - 気分記録: 気分カレンダーのヒートマップ（No.138）
  - 子育て記録: 写真つき節目タイムライン、パートナー招待（No.108）
- ✅ 密度の高いダッシュボード（Data-Dense Dashboard）の変数例: grid-gap 8px、カード内余白 12px、小さい文字 12px、表の行の高さ 36px、サイドバー 240px、ヘッダー 56px。チェックリストは「並べ替えできる表、絞り込み、データの読み込み状態、書き出し」 — [data/styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv)。密度ダイヤルの高い段階は、余白の階段 8〜32px — [SKILL.md L147-151](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)
- ✅ Real-Time Monitoring のチェックリスト: 接続状態を表示、自動更新中であることを表示、警告音はオプション、重要な警告は目立たせる、オフライン時の代わりの表示 — [data/styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv)
- ✅ Financial Dashboard のチェックリスト: 通貨の書式、小数桁を揃える、損益をはっきり示す。変数例は利益 #22C55E／損失 #EF4444 — [data/styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/styles.csv)
- ✅ グラフの対応表: 株・取引の OHLC → ローソク足（Lightweight Charts（TradingView）、ApexCharts）。連続データの流れ → ストリーミングの面グラフ — [data/charts.csv No.15, No.23](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/charts.csv)
- ✅ グラフの規則 — [references/quick-reference.md §10](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
  - 赤と緑だけの組み合わせを避け、模様・形で補う
  - グリッド線は低コントラスト
  - 1,000点を超えたら集約や間引きをする
  - ツールチップはキーボードでも届くようにする
  - 表は並べ替えでき、`aria-sort` で状態を示す
  - 数字・日付・通貨はロケールに合わせた書式
  - 入場アニメーションは reduced motion を守り、データはすぐ読めるようにする
- ✅ 等幅数字: 表の数字・価格・タイマーは tabular（等幅）数字にして、桁が変わっても位置がずれないようにします — [references/quick-reference.md §6 number-tabular](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
- ✅ キーボード — [data/ux-guidelines.csv No.28, No.41, No.45, No.100](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
  - タブ順を見た目の順に合わせ、ポインターなしで全操作を試す
  - すべての操作部品に見えるフォーカスリング
  - 「本文へ飛ぶ」リンク
  - 固定 UI がフォーカスを隠さないよう `scroll-padding` で逃がす
- ✅ app-interface.csv には「高頻度イベントの間引き（debounce）」「長いリストの仮想化」「常時動く表現を控える」の項目があります（見出しのみ確認） — [data/app-interface.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/app-interface.csv)
- ✅ 金融系のフォントペアの例: IBM Plex Sans 単独（Financial Trust）、Fira Code＋Fira Sans（Dashboard Data） — [data/typography.csv No.31, No.42](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/typography.csv)
- ✅ 書体の役割として「データ用のユーティリティ書体」（2026-06 版の frontend-design） — [2026-06 版 L33](https://github.com/anthropics/claude-code/blob/423563cfe38c90fdf3b428cff0ee7f51cfec3ca7/plugins/frontend-design/skills/frontend-design/SKILL.md)。現行版は「小さなデータラベルに等幅フォント」をテンプレの部品の1つに数えています — [現行 L43](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md#L43)
- ✅ 語学学習アプリ（Language Learning App）の要件: レッスン構成、進み具合の記録、ゲーム要素、話す練習、達成バッジ。色の方針欄に「国旗」 — [data/products.csv No.78](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/products.csv)。単語カード（Flashcard & Study Tool）: 3D のカードめくり、間隔反復、連続日数、セッションの進み具合バー。正解は緑・不正解は赤 — [No.103](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/products.csv)
- ✅ 意味を持つ色（エラーの赤・成功の緑）には、アイコンか文字を必ず添える — [references/quick-reference.md §6 color-not-decorative-only](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
- ✅ 動きの数値 — [references/quick-reference.md §7](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
  - 押したときに 0.95〜1.05 の小さな拡大縮小
  - 退場は入場の約60〜70%の時間
  - 並べて出すなら 30〜50ms ずつずらす
  - 1画面で動かすのは1〜2要素
  - 動きは途中で止められ、入力を妨げない
  - transform と opacity だけを動かす
- ✅ 文字の数値 — [references/quick-reference.md §6](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/references/quick-reference.md)
  - 本文の行間 1.5〜1.75、1行は65〜75字（欧文の想定）
  - 文字サイズの階段の例: 12・14・16・18・24・32
  - 太さで階層を作る（見出し 600〜700、本文 400、ラベル 500）
- ✅ フォームは `inputmode` で画面キーボードの種類を合わせる — [data/ux-guidelines.csv No.63](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv)
- ✅ デザインの決定を MASTER.md（全体の正）＋ `pages/<page>.md`（ページ別の上書き）に分けて残す方式。トークンは意味の層（`color.primary`、`color.on-primary`、`color.background`、`font.heading`）つきの W3C DTCG 形式、または CSS 変数で出す — [SKILL.md L90-137](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)

### Inferences

**OUR MEMORY（決定済みの案3の中で使える引き出し）**
- （判断）**トーク**: 日本語入力中の Enter で誤送信しないよう、`isComposing`（と keyCode 229）を見てから送信します。送信ボタンも残します。— 出どころ: ux-guidelines No.120 ✅。タイ語の入力は普通 IME の変換を使わないので、主に日本語側の対策です（❓ タイ語入力の挙動は未確認）。
- （判断）**写真・思い出の削除**: すぐ消して「取り消す」トーストを出す形を基本にします。完全に消える操作だけ「この写真を削除」「残す」のような具体的な確認にします。トーストの文言はボタンと同じ動詞で揃えます（「削除」→「削除しました」）。— 出どころ: ux-guidelines No.140 ✅＋frontend-design 現行 L67 ✅
- （判断）**浮いたカプセル形のタブバーと黒い丸の＋ボタン**: 下のセーフエリアの分だけ持ち上げます。思い出グリッドやトークの最後の項目がバーの下に隠れないよう、下に余白を足します。当たり判定は 44pt 以上にします。— 出どころ: pro-rules「Layout & Spacing」✅
- （判断）**カレンダーの「予定／思い出」切り替え**: 2つのボタン（またはタブ）にして、選ばれている側を `aria-pressed`／`aria-selected` で示します。— 出どころ: ux-guidelines No.117 ✅
- （判断）**写真ビューア**: 写真間の横スワイプは中央部分だけにし、画面の左端は iOS の「戻る」に残します。— 出どころ: ux-guidelines No.24 ✅＋quick-reference §9 ✅
- （判断）**タイ語の表示**: Zen Kaku Gothic New にはタイ文字がありません ✅。font-family の後ろに、700/900 まで太さのあるタイ語フォントを指定しておくのが安全です。候補は Noto Sans Thai／Kanit／Prompt（いずれも 100〜900 ✅）。黒く太い案3に太さで揃えるなら Noto Sans Thai か Prompt が無難です（判断）。タイ文字は上下に記号が重なるので、日本語より行間を広めにとる必要があります（判断。どちらのスキルにも記述なし）。
- （判断）**動き**: frontend-design 現行の「操作に応えて何が変わったかを見せる動きは歓迎、勝手に動く飾りは控える」✅ は、「派手な動きは使わない」と矛盾しません。許すのは、押したときの小さな縮み（0.95〜1.05、80〜150ms）程度までにします。— 出どころ: quick-reference §7 ✅、pro-rules ✅
- （判断）**色つきの自作アイコン**: 淡い色のアイコンが意味を持つ（例: 予定と思い出の区別）なら、白いカードに対して 3:1 以上あるか測ります。飾りだけのアイコンは `aria-hidden` にします。— 出どころ: pro-rules「Icon Contrast」✅
- （判断）**空の画面**: 思い出グリッドが空のときは、気分を表す文ではなく、「最初の思い出を追加」と黒い＋への導線を置きます。— 出どころ: frontend-design 現行 L69 ✅、ux-guidelines No.79 ✅
- （判断）**マップのタブ（ふたりの地図）**: 写真の点が多い地域は件数つきのまとまりにし、押すとズームインします。地図の下か横に、「行った場所」を文字のリストで並べます（地図を使えない人やキーボード向け）。カメラの移動は reduced motion のときにすぐ切り替えます。— 出どころ: ux-guidelines Maps No.122／123／128／130 ✅（このノートに座標や地名は書いていません）
- （判断）**リアクション**: 絵文字でのリアクションは「中身」なので、pro-rules の「絵文字を構造上のアイコンに使わない」（ナビや設定ボタンの話）とはぶつかりません。ただし、リアクションを付けるボタン自体は自作アイコンにします。— 出どころ: pro-rules「No Emoji as Structural Icons」✅、products.csv No.92 ✅
- （判断）**記念日の日数・カウントダウン**の数字は `font-variant-numeric: tabular-nums` にします。— 出どころ: quick-reference §6 ✅
- （判断）**機能の引き出し（今は作らない候補）**: 記念日カウントダウン、思い出カレンダーのヒートマップ表示、アプリのロック（FaceID/PIN）、書くきっかけの問い。— 出どころ: products.csv No.136／No.138／No.100 ✅
- （判断）**決定の残し方**: 「全体の決まり（案3）＋ページ別の差分（ホームだけ上部にグラデーション、ビューアは白背景で下にコメント）」という MASTER＋pages の分け方は、スクリプトなしでもドキュメントの構成としてまねできます。色トークンを意味の名前（primary / on-primary / background / card）で Tailwind 4 の `@theme` に置く発想も使えます。— 出どころ: SKILL.md L90-137 ✅

**KR EDGE（密度が高く、キーボード中心）**
- （判断）**寸法の出発点**: 行の高さ 36px、カード内余白 12px、すき間 8px、小さい文字 12px、ヘッダー 56px、サイドバー 240px。Electron 版はさらに詰めてもよいと考えます。— 出どころ: styles.csv「Data-Dense Dashboard」✅
- （判断）**グラフ**: ローソク足は Lightweight Charts（TradingView）が第一候補として挙がっています ✅。グリッド線は薄く、1,000本を超える範囲は集約し、損益は色だけでなく ▲▼ や ＋／− の符号でも示します（色覚への配慮）。— 出どころ: charts.csv No.15 ✅、quick-reference §10 ✅
- （判断）**数字**: 価格・損益・ロット数は等幅数字にし、小数桁を通貨ペアごとに固定します。価格のカウントアップ演出や、点滅し続ける表示は**使わない**ほうがよいと考えます（動いている途中の値を読み間違えるため）。— 出どころ: quick-reference §6 `number-tabular` ✅、styles.csv「Financial Dashboard」✅、app-interface.csv「Limited Continuous Motion」✅（見出しのみ）
- （判断）**データ用の書体**: frontend-design 現行は「小さなデータラベルに等幅フォント」をテンプレ扱いしています ✅。KR EDGE では見た目ではなく桁揃えが目的なので、UI 書体の `tabular-nums` を基本にし、等幅フォントはログやコードの表示に限るのが両立しやすいと考えます。
- （判断）**キーボード**: タブ順を見た目の順にする、全部品に見えるフォーカスリング、固定ヘッダーがフォーカスを隠さない（`scroll-padding`）、ツールチップにキーボードで届く、表は並べ替えできて `aria-sort` を持つ。— 出どころ: ux-guidelines No.28／41／100 ✅、quick-reference §10 ✅
- （判断）**リアルタイム**: 接続状態・最終更新時刻・自動更新中の表示、オフライン時の表示、警告音はオフにできる、高頻度イベントの間引き、長い約定履歴の仮想化。— 出どころ: styles.csv「Real-Time Monitoring」✅、app-interface.csv ✅
- （判断）**発注など取り消せない操作**: 確認には「何を・いくつ」を入れたボタン名を使います（例: 「0.10 lot 買いを発注」）。「OK／キャンセル」だけにはしません。— 出どころ: ux-guidelines No.140 ✅、frontend-design 現行 L67 ✅
- （判断）products.csv の「Financial Dashboard」は、ダークモード既定を推奨し、「ライトモード既定」をアンチパターンとしています ✅。KR EDGE のテーマ方針が分からないので、参考どまりです。

**タイスタ（lucide-react、絵文字をアイコンにしない）**
- （判断）**アイコンの規律**: lucide-react の `strokeWidth` を全体で統一します（例: 1.75 か 2）。同じ階層で塗りと線を混ぜません。サイズは sm／md（24）／lg のトークンにします。文字つきボタンのアイコンは `aria-hidden`、アイコンだけのボタンには `aria-label` を付けます。— 出どころ: pro-rules「Icons & Visual Elements」✅。icons.csv の Phosphor 推奨は使いません（§2）。
- （判断）**「国旗」は使わない**: products.csv は語学アプリの色の方針に「国旗」を挙げています ✅。でも国旗の絵文字は「絵文字をアイコンにしない」に反し（pro-rules ✅）、国旗は国を表すもので言語を表すものではありません（判断）。言語の切り替えは文字（「ไทย」「日本語」）で示すほうがよいと考えます。
- （判断）**正誤の表示**: 緑と赤だけでなく、✓／✕ のアイコンと文字（「正解」「もう一度」）を添えます。エラー文は「気分」ではなく「何が違い、どう直すか」（例: 正しい声調記号を示す）にします。— 出どころ: quick-reference §6 `color-not-decorative-only` ✅、frontend-design 現行 L69 ✅
- （判断）**番号**: レッスンやステップは本当に順番があるので、01/02 の番号は「意味がある」側に入ります。逆に、順番のないカテゴリー一覧には番号を付けません。— 出どころ: frontend-design 現行 L30 ✅
- （判断）**タイ文字のフォント**: 候補は Noto Sans Thai と Noto Sans Thai Looped（どちらも 100〜900 ✅）、IBM Plex Sans Thai、Sarabun、Anuphan。学習者が教科書で目にするのはループのある字形が多いので、Looped（ループあり）を本文に使い、ループなしの字形は「看板でよく見る形」として別に見せる、という使い分けを考えられます（判断。スキルにこの記述はありません）。
- （判断）**機能の引き出し**: 進み具合のバー、連続日数、間隔反復、達成バッジ、話す練習。カードめくりの 3D 演出は、タイスタで動きを許す方針になってから検討します。— 出どころ: products.csv No.78／No.103 ✅
- （判断）**入力**: 答えを入力する欄は `inputmode`／`lang="th"` を合わせ、日本語側の入力欄では IME の Enter 対策を入れます。— 出どころ: ux-guidelines No.63／No.120 ✅

**3アプリ共通の引き出し**
- （判断）提出前チェックリストを自分たちの確認手順として借ります。375px 幅と横向き、reduced motion、最大文字サイズ、タップ範囲 44pt、固定バーの下に中身が隠れないこと、色だけで意味を伝えないこと。— 出どころ: pro-rules.md「Pre-Delivery Checklist」✅
- （判断）見た目の新しい要素を足す前に、frontend-design 現行の「計画→依頼内容との照合→実装→スクリーンショットで自己批評→1つ外す」を、小さな確認手順として使えます。ただし「独自性を出せ」の部分は除きます。— 出どころ: frontend-design 現行 L47-59 ✅

### Gaps
- ❓ どちらのスキルにも、タイ文字に特有の組版（行間、上下に重なる記号、行の折り返し位置）についての記述は見つかりませんでした。IME の規則（No.120）も、対象は韓国語・日本語・中国語です。
- ❓ ui-ux-pro-max の `react.csv` を読んでいないので、React 19 固有の指針があるかは分かりません。nextjs.csv は「nextjs 16.2」、html-tailwind.csv は「4.3」向けと確かめました ✅。
- ❓ 音声（発音の再生・録音）の UX は、スタイル名「Voice-First Multimodal」を見ただけで、中身は読んでいません。
- ❓ KR EDGE と タイスタ の既存の見た目（テーマ、書体、色）は、このノートの範囲では分かりません。そのため、ぶつかるかどうかは OUR MEMORY についてしか判定していません。
