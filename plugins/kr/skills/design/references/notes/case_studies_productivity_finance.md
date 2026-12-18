# 定評ある生産性・デスクトップ・ダッシュボード・金融/トレードアプリの事例研究と、3 アプリへの応用アイデア

調査日: 2026-12-10　／　記入ルール:
- ✅ = ページ本文そのものを読んで確認した事実
- ❓ = 検索結果の要約・抜粋でしか見ていない、または確認しきれなかった事実
- （判断） = 調査者の推論・提案（事実ではない）
- 名前・ロゴ・アイコン・文言のコピーは提案しない。どれも「考え方を借りて作り直す」提案にとどめる。

> **この調査の制約（必読）**: このクラウド環境のネットワーク許可リストの都合で、linear.app・figma.com・nngroup.com・bloomberg.com・theverge.com は本文を取得できなかった（DNS 解決が拒否された）。そのため Linear・Figma・NN/g・Bloomberg・Robinhood 報道などは **検索要約（❓）頼み**。本文を読めた（✅）のは notion.com・vercel.com・apple.com（Newsroom）・developer.apple.com（HIG）・web.dev の各ページのみ。
> **未完了の部分**: Stripe Dashboard 本体の情報密度、TradingView のアラート UX の細部、Koyfin のデザイン判断の一次情報、日本の「上昇＝赤」慣習の出典、Figma マルチプレイヤーの本文、Linear 2024 UI 刷新記事の本文は確認できていない（各 Gaps 参照）。

---

## 問い 1：各アプリについて、使いやすさ・楽しさを生む具体的な判断（3〜6 個）は何か

### Takeaway
評価の高いアプリに共通するのは「見た目」より **速さ（100ms 以内の反応・待たない UI）・キーボード/コマンド中心の操作・強い初期値と少ない選択肢・ユーザーの基準と比べた要約・一貫性** の 5 点。楽しさ（delight）は機能の上に薄く乗せる飾りではなく、操作の手応え（ドラッグで置き場所を決める、ドアを開けるような小さなアニメーション）として作られている。

### Cited Findings

#### Linear（速さ・キーボード・コマンドメニュー・楽観的 UI）
- ❓ コマンドメニューは 2019-12-18 の changelog で導入。「Linear の中核コンポーネントの 1 つで、どのコマンドも数回のキー入力で実行できる」と説明 — [Linear changelog 2019-12-18](https://linear.app/changelog/2019-12-18-new-command-menu)
- ❓ 公式ブログ「invisible details」で「Linear では速さをとても大事にしている。マウスを逆 L 字に動かすのは 1〜2 秒の差でも、何度も繰り返すと積み重なる」と述べ、サブメニューへのカーソル移動中に別項目が誤って開かないよう「安全領域（safe area）」を設けた — [Linear: invisible details](https://linear.app/now/invisible-details)
- ❓ 同記事は「ショートカットを忘れた人はコマンドメニューを開いて長い一覧から探すことになる」問題も扱う — [Linear: invisible details](https://linear.app/blog/invisible-details)
- ❓ 「速く感じる」理由の説明として、第三者分析は「操作 → まずローカルの状態を即更新 → 取引をキューに積む → サーバーと同期 → 差分を受け取る」という local-first の同期エンジン（メモリ上のオブジェクトグラフ + IndexedDB 永続化）を挙げる。ただし Linear 自身の資料ではなく、講演と逆解析からの推定 — [performance.dev: What makes Linear feel instant](https://performance.dev/what-makes-linear-feel-instant), [reverse-linear-sync-engine](https://docsearch.algolia.com/mcp/docs/repo/wzhudev/reverse-linear-sync-engine), [InfoQ: local-first sync engine](https://infoq.com/presentations/local-first-sync-engine)
- ❓ Linear Method は「ソフトウェア作りのクラフトの衰退」への応答として書かれ、短い反復サイクル・儀式の削減・意見の強い初期プロセスが決定コストを減らす、という考え方を示す（要約経由） — [The Linear Method](https://linear.app/method), [echai.ventures 要約](https://echai.ventures/startingup/r/linear-method-practices-for-building--r-linear-method-practices-for-building)
- ❓ 第三者ガイドの「キー処理 50ms 未満」という数値は出典なし。採用しない — [fastshortcuts.com](https://fastshortcuts.com/shortcuts/linear/)

#### Notion（ブロック・スラッシュコマンド・サイドバー）
- ✅ すべての内容は「ブロック」。各ブロックは ID・properties・type・content（子ブロック ID の順序付き配列）・parent を持つ。ユーザーは `+` ボタンか `/` スラッシュメニューからブロックの種類を選んで追加する — [Notion: The data model behind Notion's flexibility](https://www.notion.com/blog/data-model-behind-notion)
- ✅ 「Turn into（変換）」で型を変えても**データは消えない**。「ブロックの型を変えても properties と content は変わらない」。To-do のチェック状態は見出しに変換すると無視されるが、元に戻すと復活する — 同上
- ✅ インデントは見た目ではなく**構造**（「インデントはレンダーツリーの構造の反映」）。前のブロックの子になる。トグルは開いたときだけ子を表示、ページは別ページに子を表示 — 同上
- ✅ 2022-03-02 のサイドバー刷新（Teams）: 部署や期間限定プロジェクトを「チーム」としてサイドバーに置き、下部のボタンでチームを探す/参加する/外すことができ、「集中できるように」関係ないものを隠せる — [Notion: New sidebar design](https://www.notion.com/blog/new-sidebar-design)
- ❓ 2026-03-26（Notion 3.4）でサイドバーを全面再設計（オプトイン）。理由は「サイドバーが混みすぎた」。ページ・エージェントとの会話・会議・通知の 4 タブに分け、表示するセクションを選べる — [Notion releases 2026-03-26](https://www.notion.com/releases/2026-03-26)
- ❓ ヘルプ: サイドバーの項目は表示/非表示/並べ替えが可能。隠しても削除されず、**チームメイトの表示は変わらない** — [Notion help: Customize your sidebar](https://www.notion.com/help/customize-your-sidebar)

#### Things 3（落ち着いたデザイン・Magic Plus・アニメーション）
- ❓ Magic Plus ボタンは既定で右下。タップで新規 To-do/プロジェクト/エリアのメニュー、**ドラッグすると新しい項目を置く場所をその場で決められる**（Inbox に落とす、既存プロジェクトに落とす、リストの行間に挿入する） — [9to5Mac: Things 3 launch](https://9to5mac.com/2017/05/18/things-3-mac-iphone-ipad-watch/), [MacStories review](https://www.macstories.net/reviews/things-3-beauty-and-delight-in-a-task-manager/)
- ❓ プロジェクト内では Magic Plus で「見出し」も作れる、と公式機能ページ。v3.22 のリリースノートでは「+ ボタンをドラッグしやすいようにリスト下部の余白を広げた」 — [Cultured Code: features](https://culturedcode.com/things/features/), [App Store](https://apps.apple.com/gb/app/things-3/id904237743)
- ❓ 「Today」の中に「This Evening（今夜）」区分があり、昼と夜のタスクを 1 画面で分ける。公式は「その日の後半まで手を付けない To-do がよくある」と理由を説明 — [MacStories review](https://www.macstories.net/reviews/things-3-beauty-and-delight-in-a-task-manager/), [Cultured Code: features](https://culturedcode.com/things/features/)
- ❓ Today / This Evening / Someday のような**ゆるい言葉の区分**が人の自然な予定の立て方に合い、硬直的でなく落ち着いた印象を作る、という評 — [The Brooks Review: Things 3](https://brooksreview.net/2017/08/things-3)
- ❓ アニメーション・タイポグラフィ・触覚フィードバックが「Apple 純正のような感触」を作る、という評 — [Asian Efficiency: Things 3 review](https://www.asianefficiency.com/task-management/things-3-review/)
- ❓ 注意: 公式機能ページは「the all-new Things」と書いており、Things 3 以後の大型改修の可能性がある（Magic Plus の細部が当初と違う可能性） — [Cultured Code: features](https://culturedcode.com/things/features/)

#### Arc（サイドバー・Spaces・楽しさ）
- ❓ Arc は「Web のための OS」を掲げ、横タブを縦のサイドバーに置き換え、**新しさ順ではなく文脈（用途）で整理**する — [Wikipedia: Arc](https://en.wikipedia.org/wiki/Arc_(web_browser)), [blakecrosley.com: Arc](https://blakecrosley.com/guides/design/arc)
- ❓ Spaces はサイドバー内のタブのまとまりで、Space ごとにピン留めタブ・ブックマーク・**テーマ色**を持ち、仕事と私用を分けやすい — [How-To Geek](https://www.howtogeek.com/888738/ways-arc-transforms-your-web-browser-experience/), [TidBITS 2023-05-01](https://tidbits.com/2023/05/01/arc-will-change-the-way-you-work-on-the-web/)
- ❓ 2023-10 に Spaces・フォルダ・Split View を Arc 非利用者とも共有可能に — [TechCrunch 2023-10-27](https://techcrunch.com/2023/10/27/startup-browser-maker-arc-now-lets-you-share-spaces-folders-and-split-views-with-non-arc-users/)
- ❓ 2024 年末に Arc の追加開発を止めて AI ブラウザ Dia に注力すると発表、2025 年に保守モード入り — [Wikipedia: Arc](https://en.wikipedia.org/wiki/Arc_(web_browser))

#### Raycast（コマンドパレット）
- ❓ 2022 年の公式ブログ「A fresh look and feel」で、デザイン原則は **fast・simple・delightful の 3 つ**で、大きな機能から小さな細部まで現れるべき、と述べる — [Raycast blog: A fresh look and feel](https://raycast.com/blog/a-fresh-look-and-feel)
- ❓ 第三者分析: 拡張機能が同じフォーム部品とナビゲーションの型を共有するため、第三者製でも純正のように感じる — [blakecrosley.com: Raycast](https://blakecrosley.com/guides/design/raycast)

#### Superhuman（速さ・オンボーディング・キーボード）
- ❓ 公式ブログ: 「100ms ルール」は目標ではなく**上限**で、可能な限り 50ms 未満を狙う。100ms は Gmail 作者 Paul Buchheit の「即時に感じる閾値」 — [Superhuman blog: built for speed](https://blog.superhuman.com/superhuman-is-built-for-speed/)
- ❓ Cmd+K（Ctrl+K）で「Superhuman Command」が開き、どの操作もすぐ実行でき、**次回のためにショートカットも覚えられる** — [Superhuman help: Shortcuts and Cmd+K](https://help.superhuman.com/article/478-superhuman-command), [Superhuman blog: command palette](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)
- ❓ コマンドパレット設計の公式ガイド: (1) 同じショートカットで開閉、(2)「パレットを中心に置く」— ボタンやメニューに値しない機能もパレットなら出せる、(4) あいまい一致 — "open" で "Open" に、"opn" や "oepn" でも当たるべき — [Superhuman blog: How to build a remarkable command palette](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)
- ❓ オンボーディングは製品ツアーではなく**約 30 分のコーチングセッション**で、ショートカットを教え「マウスに触らない」よう促す — [Superhuman blog: coaching session](https://blog.superhuman.com/the-fastest-way-to-inbox-zero-a-single-coaching-session/), [Contrary Research](https://research.contrary.com/reports/superhuman)

#### Figma（マルチプレイヤー・ツールバー）
- ❓ 2024 年の UI3 でツールバーを画面下部に浮かせ、キャンバスを広く取った。「Minimize UI」（Shift + \）でナビゲーションとプロパティパネルを畳める。最小化中でもオブジェクトを選ぶとプロパティパネルが一時的に開く — [Figma help: Navigating UI3](https://help.figma.com/hc/articles/23954856027159), [Figma blog: Our approach to designing UI3](https://www.figma.com/blog/our-approach-to-designing-ui3/), [Fast Company](https://www.fastcompany.com/91145720/figma-update-ui-more-powerful-than-ever)
- ❓ フォーラムでは下部ツールバーへの批判が多い（左→右・上→下の作業の流れを妨げる、暗い背景と見分けにくい、レイヤーとツールバーを別々に隠したい）。一方「空いていた縦スペースを活用している」と肯定する声も — [Figma forum: UI3 feedback](https://forum.figma.com/t/ui3-feedback/77610/10)
- （マルチプレイヤーの技術記事 [How Figma's multiplayer technology works](https://www.figma.com/blog/how-figmas-multiplayer-technology-works/) は本文を取得できず → Gaps）

#### Stripe（ドキュメント設計）
- ❓ API リファレンスは「左にナビ・中央に説明・右にコードサンプル」の 3 カラムを広めた。新版ではコードが固定カード、説明がスクロール — [Medium: Stripe's new API reference](https://medium.com/the-oxford-comma/stripes-new-api-reference-documentation-e6b1fc46896d), [apidog](https://apidog.com/blog/stripe-docs/)
- ❓ ログイン中はコードサンプルに**自分のテスト用 API キーが差し込まれ**、そのまま実行できる — [docsio: Stripe API docs teardown](https://docsio.co/blog/stripe-api-docs-teardown), [Mintlify: Stripe docs](https://mintlify.com/blog/stripe-docs)
- ❓ ドキュメントは Markdoc + React で、チェックリストや折りたたみなどの対話要素を持ち「マニュアルではなくアプリのように」感じさせる — [Stripe blog: How Stripe builds interactive docs with Markdoc](https://stripe.com/blog/markdoc)
- ❓ 「3 カラムの形が教訓なのではなく、全言語・全エンドポイントに整えたサンプルを書き続ける作業量こそが本質」という分析 — [docsio](https://docsio.co/blog/stripe-api-docs-teardown)

#### Vercel ダッシュボード
- ✅ 2019-11-20 の刷新: 概要ページに本番デプロイと最新デプロイの状態、Git 連携、本番へのリンクを置いた。デプロイ詳細画面では**ブラウザタブのファビコンが「待機中/ビルド中/エラー/完了」を表す**ので、別タブからでも状態が分かる。全画面をデスクトップとモバイル両対応に — [Vercel blog: Dashboard redesign](https://vercel.com/blog/dashboard-redesign)
- ✅ 同刷新で First Meaningful Paint を 1.2 秒以上短縮、不要な再レンダーを 20% 削減。API・アセット・アバターの origin への preconnect、重要 API 呼び出しの優先度上げ、React コンポーネントのメモ化、**リアルタイム更新に SWR** を使用 — 同上
- ✅ 2022-08-09「ダッシュボードを 2 倍速くした方法」: Lighthouse 51 → 94。`isLoggedIn()` が 1 回の描画で 400 回以上呼ばれていたのを直して描画時間を約 270ms → 約 90ms。`slugify` のメモ化で約 200ms 短縮。画面外の重いコンポーネントは IntersectionObserver で見えてから描画 — [Vercel blog: twice as fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)
- ✅ 2026-02-26 にナビゲーション刷新が全員の既定に（❓ オプトイン β は 2026-01-22）。横タブを**サイズ変更でき隠せるサイドバー**へ、チーム/プロジェクト間で**一貫したタブ**、よく使う流れに沿った並べ替え、「**Projects as filters**」= 同じページのチーム版とプロジェクト版を 1 クリックで切替、モバイルは**片手操作向けの浮いた下部バー** — [Vercel changelog: dashboard navigation redesign rollout](https://vercel.com/changelog/dashboard-navigation-redesign-rollout), [Vercel changelog: new dashboard navigation available](https://vercel.com/changelog/new-dashboard-navigation-available)

#### Apple Health / Apple Fitness（リング・要約・トレンド）
- ✅ HIG: Activity rings は Move・Exercise・Stand の 1 日の進み具合を表す。**その 3 つ以外のデータに使わない／1 人分だけを表す／どこでも見た目を同じに保つ（色を変えない・黒背景）／装飾やブランディングに使わない／システムと同じ通知を重ねて送らない** — [Apple HIG: Activity rings](https://developer.apple.com/design/human-interface-guidelines/activity-rings.md)（変更履歴 2024-03-29 / 2023-12-05）
- ✅ HIG（Charting data）: 新しい形のグラフは読み方を教える。例として Watch のペアリング時、**リングを 1 本ずつアニメーションさせて**どの指標に対応するかを示す — [Apple HIG: Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data.md)
- ✅ HIG: Health の Trends 画面は小さなグラフで最近の傾向を見せ、タップで開いた拡大版も**同じ様式・色・マーク・注釈**を使って関係を強める — 同上
- ✅ 2024-06 watchOS 11: Vitals アプリは夜間の心拍・呼吸数・手首温度・睡眠・血中酸素を「本人の**いつもの範囲**」と比べ、**2 つ以上の指標が範囲外のときだけ通知**し、生活の他の要素との関係も示す — [Apple Newsroom 2024-06](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/)
- ✅ 同: Training Load は直近 7 日を 28 日の基準と比べ「かなり下・下・安定・上・かなり上」の 5 段階で示す。各ワークアウトの「きつさ」を 1〜10 で本人が評価（有酸素は推定値を出し本人が修正可）— 同上
- ✅ 同: リングを 1 日・1 週・1 か月以上**一時停止しても連続記録（ストリーク）が途切れない**。曜日ごとに目標を変えられる。Fitness アプリの Summary タブは表示する指標を本人が選べる — 同上
- ❓ リングのデザインは「何百もの案」を経て決まった（社内メモ報道）。Jay Blahnik は「一般的なトラッカーは数字で見せるが、我々は全体を**視覚**を中心に設計した」「儀式になるほど単純に」「リーダーボードではなく支えることに重点」と語った — [Engadget 2015-03-10](https://www.engadget.com/2015/03/10/apple-watch-activity-design/), [9to5Mac: Blahnik memo](https://9to5mac.com/2015/03/09/jay-blahnik-memo/), [MobiHealthNews](https://www.mobihealthnews.com/news/jay-blahnik-what-separates-apple-watch-other-fitness-trackers)
- ❓ Health アプリ: Summary タブに「Highlights（ハイライト）」と「Trends（傾向）」、よく見るカテゴリをピン留め・並べ替え可能。傾向の通知はオンにできる（iOS の版によって名称が違う） — [Apple Support: View your data in Health](https://support.apple.com/guide/iphone/view-your-health-data-iphe3d379c32/ios), [Apple Support 104997](https://support.apple.com/en-us/104997)

#### TradingView（チャート UX・ウォッチリスト・レイアウト・アラート）
- ❓ 「レイアウト」は個別に保存できる作業空間で、チャート・設定・描画・インジケーターを含む。1 レイアウトに 1〜16 チャート（上限はプランで異なる）。チャートごとに設定は独立 — [TradingView: layouts quick guide](https://in.tradingview.com/support/solutions/43000746975-tradingview-layouts-a-quick-guide/), [TradingView: layouts, charts, drawings](https://www.tradingview.com/support/solutions/43000692404-layouts-charts-drawings-indicators-and-their-interaction/)
- ❓ ボタン 1 つで**シンボル・クロスヘア・時間足・時刻・描画をレイアウト内の全チャートで同期**できる。描画は「レイアウト内同期」と「全レイアウト同期」の 2 段階 — 同上
- ❓ インジケーターはレイアウト間で持ち越さないが、文脈メニューから「レイアウト全体に追加」できる — 同上
- ❓ **ウォッチリストとアラートはレイアウトに保存されない**（作業空間とは独立した資産）。右ツールバーにウォッチリスト・アラート・スクリーナー・カレンダーをまとめる — 同上, [Getting started with Supercharts](https://www.tradingview.com/support/solutions/43000746464-getting-started-with-supercharts/)
- ❓ デスクトップ版はマルチモニターの作業空間を保存・復元できる — [TradingView Desktop](https://www.tradingview.com/scripts/pc/)

#### Robinhood（単純さと、紙吹雪の炎上・撤去）
- ❓ 紙吹雪（confetti）は初取引・初入金・Gold 加入などの節目で降る演出だった。2021-03-31 に廃止を発表し、浮遊する幾何学図形の新しいお祝い演出に置き換えた — [CNBC 2021-03-31](https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html), [Bloomberg 2021-03-31](https://www.bloomberg.com/news/articles/2021-03-31/robinhood-ditches-its-confetti-animation-following-criticism), [AP via Click2Houston](https://www.click2houston.com/business/2021/03/31/robinhood-cans-the-confetti-unveils-new-celebratory-designs/), [InvestmentNews](https://www.investmentnews.com/robinhood-drops-the-confetti-but-advisers-arent-convinced-204828)
- ❓ 会社側は「新しい投資家への前向きな強化だった」とし、批判が「励ます」という本来の目的から気をそらすものになったと説明 — 同上
（批判の中身は問い 2 で扱う）

#### Bloomberg Terminal（密度・キーボード・色の約束）
- ❓ 「アンバー（琥珀色）は基本の文字色。アンバーと黒の組み合わせは我々そのもので、ブランドとして守っている」（Bloomberg の Ali Jeffery） — [Tech at Bloomberg: Designing the Terminal for color accessibility](https://www.techatbloomberg.com/blog/designing-the-terminal-for-color-accessibility/)
- ❓ 緑は概ね「上昇」、赤は「下落」。ただし赤と緑の正負の意味は**西洋の金融慣習**によるものと明記 — 同上
- ❓ 色覚多様性のユーザーは約 2 万人と推定。第 1 色覚（deuteranopia）シミュレーションでは赤と緑がほぼ同じに見え、代替色・高コントラスト色のほうが見分けやすいと結論 — 同上
- ❓ UX 標準は文書化・社内共有され、新入社員は各部署で Terminal の UI 規約の研修を受ける — 同上, [Bloomberg UX: Consistency: More than just a buzzword (2020-08-11)](https://www.bloomberg.com/ux/2020/08/11/consistency-more-than-just-a-buzzword/)
- （「How Bloomberg Terminal UX designers conceal complexity」は本文取得できず → Gaps）

#### Koyfin（現代的な金融ダッシュボード）
- ❓ 空のダッシュボードか、ウィジェット入りテンプレートから始められる。ウィジェットはサイズ変更・ドラッグ移動可 — [Koyfin help: My Dashboards](https://koyfin.com/help/mydashboards-myd)
- ❓ レイアウトからインターフェースの色まで全面カスタマイズ可能。サイドバーから銘柄をドラッグして分析に加える — [Koyfin](https://koyfin.com/), [Koyfin: Custom Dashboards](https://koyfin.com/features/custom-dashboards)
- ❓ 差別化は「全部を一から組ませず、目的別の整えた画面（テンプレート）を最初から用意する」点、という評 — [DEV Community: Koyfin review](https://dev.to/pickuma/koyfin-review-a-financial-data-terminal-that-costs-a-fraction-of-bloomberg-1mn1)

#### 日本のアプリ・サービス
- ❓ **freee**: デザインシステム「vibes」を GitHub で公開（React コンポーネント + CSS）。アクセシビリティのノウハウを社会に広げる狙い。原則→ガイドライン→部品という順ではなく、**現場で必要な部品から作り始めた** — [GitHub: freee/vibes](https://github.com/freee/vibes), [CodeZine](https://codezine.jp/news/detail/26757), [Speaker Deck: デザインシステムの設計とアクセシビリティの実現](https://speakerdeck.com/ymrl/dezainsisutemufalseshe-ji-toakusesibiriteifalseshi-xian)
- ❓ **メルカリ**: 2024-09 の「AI 出品サポート」は写真を撮ってカテゴリーを選ぶと AI がタイトル・説明・価格・状態を入力し、**最短 3 タップ**で出品。自動入力は正確とは限らないので**出品前に編集できる**。段階的に既定オン、カメラ画面でオフにして手入力に戻せる。背景は「商品情報の入力が負担」というアンケート結果 — [メルカリ公式ニュース](https://jp-news.mercari.com/info/40429), [Impress Watch](https://www.watch.impress.co.jp/docs/news/1622732.html)
- ❓ **SmartNews**: 上部の色付きタブを左右スワイプで切替。記事は「Web」と「Smart」の 2 表示があり、Smart は飾り・写真・関連リンクを省いた**読みやすく即座に開く表示**。後年の「SmartView First」では 2 タップで高速表示に切り替える流れ — [SmartNews: Introducing SmartView First](https://business.smartnews.com/blog/introducing-smartview-first-read-more-faster), [screenwise: The Smart View trade-off](https://screenwiseapp.com/media/smartnews-app)
- ❓ **PayPay**: 2024-04 のホーム刷新で、上部カードを**左右スワイプして支払元（残高/クレジット）を切替**、「ウォレット」で残高・ポイント・利用可能額を一覧し**表示/非表示を切替可能**、バーコード下に取引履歴を 1 タップ。2021 の刷新では支払カードが縦回転するアニメーションで QR/バーコードを素早く切替、スクロールで下部固定ボタンが消える — [PayPay お知らせ 2024-04-24](https://paypay.ne.jp/notice/20240424/f-home-renewal/), [Web担当者Forum](https://webtan.impress.co.jp/n/2024/04/24/46926), [PayPay お知らせ 2021-06-11](https://paypay.ne.jp/notice/20210611/01/)

### Inferences
- （判断）Linear・Superhuman・Raycast に共通する「速さ」は、①反応を待たせない（楽観的更新・ローカルデータ）、②手を動かす距離を減らす（キーボード、安全領域）、③迷う時間を減らす（コマンドパレット＋あいまい検索）の 3 層でできている。見た目の速さ（アニメーションを短くする）だけでは足りない。
- （判断）Things 3 の Magic Plus と Notion の「Turn into」は、どちらも「作る前に種類や場所を決めさせない／決め直しても失わない」設計。入力の心理的コストを下げる効果が大きい。
- （判断）Apple Health/Fitness の強みは「数字」ではなく「本人のいつもの範囲との比較」と「1 文の要約」。グラフを読む力を前提にしていない。
- （判断）Vercel の 2026 年刷新（サイドバー化・一貫したタブ・Projects as filters）は、範囲（チーム全体 or 1 プロジェクト）を切り替える操作を「場所の移動」ではなく「フィルター」として扱う発想。口座が複数ある FX 管理にそのまま応用しやすい。
- （判断）日本のサービスは「入力を減らす（メルカリ）」「表示を軽くする（SmartNews）」「よく使う 1 つの操作をホームの最上段に（PayPay）」という“手間を消す”方向の工夫が目立つ。派手な演出より実用の短縮。

### Gaps
- Linear の UI 刷新記事（2024 年とされる）、Linear Method 本文、Figma マルチプレイヤー記事、Bloomberg の「complexity を隠す」記事は、環境のネットワーク制限で本文を読めなかった。いずれも本文で確認し直す必要がある。
- Stripe Dashboard 本体（情報密度・表・フィルター）のデザイン判断の一次情報は見つけられず、ドキュメント設計のみ。
- TradingView のアラート作成 UX（条件の組み方・通知の出し方）の詳細は未確認。
- Koyfin は公式マーケティングと書評サイトのみで、デザインチームの発言や使いやすさ調査は見つからなかった。
- Arc については The Browser Company 自身の設計思想の文章を読めておらず、第三者の解説のみ。Arc/The Browser Company のその後（買収報道など）は今回の検索で確認していない。
- LINE Pay は今回調べていない（PayPay のみ）。freee の公式「デザイン原則」本文は見つからなかった。

---

## 問い 2：批判・失敗から学べることは何か（Robinhood の紙吹雪、密度の高い端末 vs 初心者向け UI など）

### Takeaway
「操作を祝う演出」は、その操作を**増やしたい行動**として強化してしまう。金融では、取引回数を祝うことが規制当局の問題提起にまでつながった。また「慣れた人の速さ」と「初めての人の分かりやすさ」は衝突しやすい（Figma UI3 の反発）。変更は小さく、慣習は文書化して守る（Bloomberg）が教訓。

### Cited Findings
- ❓ マサチューセッツ州証券局は 2020-12-16 に Robinhood を行政手続きで訴え、ゲーム化が繰り返し取引を促したと主張。訴状は「**取引のたびに紙吹雪が画面に降り**、顧客は待機リストの順位を上げるためにアプリを繰り返し操作するよう促される」と記載。州の受託者規則で証券会社を訴えた初の例とされる — [MSD Complaint E-2020-0047 (PDF)](https://www.sec.state.ma.us/divisions/securities/download/MSD-Robinhood-Financial-LLC-Complaint-E-2020-0047.pdf), [Fortune 2020-12-16](https://fortune.com/2020/12/16/robinhood-regulators-complaint-novice-investors/), [InvestmentNews](https://www.investmentnews.com/fintech/robinhood-accused-of-manipulating-customers-by-massachusetts-regulator/200482)
- ❓ 2021-02-18 の米下院公聴会でも紙吹雪が取り上げられた — [CNBC 2021-03-31](https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html)
- ❓ 同意命令によれば紙吹雪の使用は 2021-03-31 に停止。2024-01 の和解で、マサチューセッツの顧客には今後お祝い画像を使わないこと、独立したコンプライアンス顧問を置くことなどを約束 — [MSD: RH Consent Order (PDF)](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf), [Boston Globe 2024-01-18](https://www.bostonglobe.com/2024/01/18/business/robinhood-agrees-pay-75-million-settle-complaints-over-its-sales-practices/)
  - **数字の食い違い**: 検索要約は和解金を「7,500 万ドル」としたが、記事 URL の表記（pay-75-million）は「750 万ドル（$7.5 million）」の可能性が高い。本文未確認のため金額は確定させない。
- ❓ アドバイザーからは「紙吹雪はスケープゴートで、本当の原動力は手数料無料の取引だ」という批判も — [InvestmentNews](https://www.investmentnews.com/robinhood-drops-the-confetti-but-advisers-arent-convinced-204828)
- ❓ Robinhood は「自己判断型のブローカーで、投資推奨はしていない」と反論 — [Fortune 2020-12-16](https://fortune.com/2020/12/16/robinhood-regulators-complaint-novice-investors/)
- ✅ 対照例として Apple は、リングを一時停止しても連続記録が途切れない仕組みを 2024 年に追加（休むことを罰しない） — [Apple Newsroom 2024-06](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/)
- ❓ Apple のリングは「リーダーボードではなく支え」を重視したと Blahnik — [MobiHealthNews](https://www.mobihealthnews.com/news/jay-blahnik-what-separates-apple-watch-other-fitness-trackers)
- ❓ Figma UI3（2024）の下部ツールバーは「作業の流れを妨げる」「背景と見分けにくい」「小さく薄い操作部品」などの批判が繰り返し出た — [Figma forum: UI3 feedback](https://forum.figma.com/t/ui3-feedback/77610/10)
- ❓ Bloomberg は赤緑の意味が西洋の慣習であること、色覚多様性ユーザー約 2 万人には赤緑が見分けにくいことを認め、代替色を検討 — [Tech at Bloomberg](https://www.techatbloomberg.com/blog/designing-the-terminal-for-color-accessibility/)
- ❓ Arc は熱心な支持を得たが、2024 年末に開発縮小を発表（理由は新製品 Dia への集中） — [Wikipedia: Arc](https://en.wikipedia.org/wiki/Arc_(web_browser))
- ❓ メルカリの AI 出品は「自動入力は正確とは限らない」前提で編集可能にし、オフにして手入力へ戻す道も残した — [メルカリ公式ニュース](https://jp-news.mercari.com/info/40429)

### Inferences
- （判断）**何を祝うかは、何を増やしたいかの宣言**。取引・入金・ログイン回数を祝うと「回数を増やせ」というメッセージになる。祝うなら「ルールを守った」「振り返りを書いた」「休んだ」のような**望ましい過程**にするべき。
- （判断）ストリーク（連続記録）は強い動機付けだが、休みを罰すると不安や無理を生む。Apple の「一時停止しても途切れない」は良い落としどころ。
- （判断）密度の高い端末（Bloomberg）と初心者向けアプリ（Robinhood）は対立ではなく「誰が・どれだけの頻度で使うか」の違い。毎日長時間使う本人専用ツールなら密度を上げてよいが、色の意味・略語・キー操作は**文書化して一貫させる**ことが前提。
- （判断）大きな UI 変更は熟練者ほど反発する（Figma UI3）。段階的に出す・元の配置に戻せる・畳めるようにする（Figma の Minimize UI、Notion 3.4 のオプトイン、Vercel の β 期間）が緩衝材になる。
- （判断）AI の自動入力は「提案として表示し、確定前に直せる」形にすると信頼を損ねにくい（メルカリ）。

### Gaps
- The Verge の Robinhood 記事、Bloomberg の記事本文は取得できず、各社報道の要約のみ。和解金額は本文未確認。
- Robinhood の紙吹雪が実際に取引頻度を増やしたという**定量データ**は見つからなかった（訴状の主張と報道のみ）。
- 「密度の高い端末 vs 初心者向け UI」を比較したユーザー調査（NN/g など）は、nngroup.com が遮断されて読めなかった。

---

## 問い 3：データ可視化・ダッシュボード UX で繰り返し現れる原則

### Takeaway
「まず全体、次に絞り込み、詳細は求められたら」（Shneiderman）、「1 画面で一目で監視」（Few）、「単語サイズの小さなグラフ」（Tufte の sparkline）、「グラフの上に 1 文の要約」「本人の基準との比較」（Apple）が中核。反応は 100ms 以内（web.dev RAIL）。色だけに意味を持たせない。

### Cited Findings
- ❓ Shneiderman（1996）「The Eyes Have It」の Visual Information Seeking Mantra: **Overview first, zoom and filter, then details-on-demand**。タスクは overview・zoom・filter・details-on-demand・relate・history・extract の 7 つ（history = 操作履歴で戻る・やり直す） — [Shneiderman 1996 (PDF)](https://webspace.science.uu.nl/~telea001/uploads/VACourse/Shneiderman96.pdf), [UMD](https://sites.umiacs.umd.edu/node/17412)
- ❓ Stephen Few の定義（2004）: ダッシュボードとは「1 つ以上の目的に必要な最重要情報を、**1 画面にまとめて配置し、一目で監視できる**ようにした視覚表示」。短期記憶の限界から、スクロールや画面切替なしを推奨。さらに「ダッシュボードはデータ探索・分析・照会レポートのためのものではない」と区別（分析用の多グラフ画面は “faceted analytical display” と別名） — [Tableau: What the heck is a dashboard (PDF)](https://www.tableau.com/sites/default/files/webinars/what_the_heck_is_a_dashboard_anyways.pdf), [Dundas](https://dundas.com/support/blog/so-what-exactly-is-a-dashboard), [UXmatters book review](https://www.uxmatters.com/mt/archives/2007/04/book-review-information-dashboard-design.php)
- ❓ Tufte の sparkline: 「data-intense, design-simple, word-sized graphics（データが濃く、デザインは簡素で、単語の大きさのグラフ）」。1983 年に原型、2006 年に命名 — [Edward Tufte: Sparkline theory and practice](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/), [Wikipedia: Sparkline](https://en.wikipedia.org/wiki/Sparkline)
- ✅ Apple HIG（Charting data, 2022-09-23 新設）:
  - 「グラフは簡潔に保ち、詳細を見るかどうかは本人に選ばせる」。データを詰め込みすぎない。段階的に明かす — [Apple HIG: Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data.md)
  - 「**すべてのデータがグラフである必要はない**。単にデータを渡すだけなら、スクロール・検索・並べ替えできるリストや表を」 — 同上
  - 「説明テキストを足して理解を助ける」。例: 天気アプリは 24 時間予報の上に「1 時間以内に小雨の可能性」と**今必要な要約**を出す — 同上
  - データをマクロ（合計・平均）・中間（有用な部分集合）・個別点（注目すべき値）の 3 段階で見て、表示する補助情報を探す — 同上
  - 同じ目的のグラフは様式を揃え、違いを強調したいときだけ変える。同じデータを別の角度で見せる複数グラフは種類・色・注釈・配置を揃える — 同上
  - 一般的なグラフ（棒・折れ線）を優先。新しい形は読み方を教える — 同上
- ✅ Apple Vitals / Training Load: 絶対値ではなく**本人の「いつもの範囲」や 28 日基準との比較**で示し、5 段階の言葉で状態を言う。通知は複数指標が同時に外れたときだけ — [Apple Newsroom 2024-06](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/)
- ✅ web.dev RAIL: 入力への反応は **100ms 以内**（イベント処理は 50ms 以内）、アニメーションは 1 フレーム 10ms 以内（60fps）、アイドル作業は 50ms 単位。知覚の目安: 0–100ms は「即時」、100–1000ms は「自然な流れ」、1 秒超で集中が切れ、10 秒超で諦める。なお現在は Core Web Vitals が推奨と注記 — [web.dev: RAIL](https://web.dev/articles/rail)
- ✅ リアルタイム更新: Vercel は 2019 年の刷新でリアルタイムなデータ更新に SWR（stale-while-revalidate 方式）を採用 — [Vercel blog: Dashboard redesign](https://vercel.com/blog/dashboard-redesign)
- ❓ 上昇＝緑・下落＝赤は「西洋の金融慣習」。赤緑は第 1 色覚で見分けにくい — [Tech at Bloomberg](https://www.techatbloomberg.com/blog/designing-the-terminal-for-color-accessibility/)
- ❓ TradingView は複数チャートでクロスヘア・時刻を同期（small multiples 的に同じ時刻を比較できる） — [TradingView: layouts](https://www.tradingview.com/support/solutions/43000692404-layouts-charts-drawings-indicators-and-their-interaction/)

### Inferences
- （判断）KPI の階層は「1 文の要約 → 本人基準との比較（いつも通り/多い/少ない）→ 小さな傾向グラフ（sparkline）→ タップで詳細グラフ（同じ様式）→ 表」の順が、Apple と Shneiderman の両方に合う。
- （判断）「監視（毎日見る）」と「分析（掘る）」は画面を分ける（Few）。KR EDGE の「端末」の朝画面は監視用、レビュー画面は分析用に分けるのが筋。
- （判断）ちらつかないリアルタイム更新は、「古い値を表示したまま裏で更新し、変わった値だけ短く強調する」方式（SWR の考え方）にすると良い。値の変化の強調は色だけでなく矢印・符号を併用。
- （判断）上昇/下落色は国・文化で逆になりうるため、設定で選べるようにし、色以外の手がかり（+/−、▲▼）を必ず付ける。

### Gaps
- NN/g のダッシュボード記事（前注意属性など）は本文取得不可。
- 日本の証券アプリで「上昇＝赤」が一般的かどうかは、信頼できる出典を見つけられなかった（検索要約は「一般にそう言われる」と述べたが裏付けなし）。タイの慣習も未調査。
- 価格の点滅（tick flash）やちらつき防止の具体的な実装ガイドの一次情報は見つからなかった。

---

## 問い 4：デスクトップ/Web のパワーユーザー向けアプリに共通するパターン

### Takeaway
**コマンドパレット（同じキーで開閉・あいまい検索・ショートカットも教える）**、**サイズ変更・非表示できるサイドバー**、**名前を付けて保存できる作業レイアウト（複数ペイン・同期）**、**範囲を「移動」ではなく「フィルター」で切り替える**、**状態をタブやファビコンにも出す**、**UI を畳んで作業面を広げる**が繰り返し現れる。

### Cited Findings
- ❓ コマンドパレット: Linear（2019-12 導入、どのコマンドも数キーで実行）、Superhuman（Cmd+K で全操作＋ショートカットを学べる）、同じショートカットで開閉・アプリのどこからでも・あいまい一致 — [Linear changelog](https://linear.app/changelog/2019-12-18-new-command-menu), [Superhuman blog](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/), [Superhuman help](https://help.superhuman.com/article/478-superhuman-command)
- ❓ パレットは「ボタンやメニューに値しない機能も出せる」ので、画面をすっきり保てる — [Superhuman blog](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)
- ✅ Vercel（2026）: サイズ変更・非表示できるサイドバー、階層をまたいで一貫したタブ、「Projects as filters」で同じページの全体版/個別版を 1 クリック切替 — [Vercel changelog](https://vercel.com/changelog/dashboard-navigation-redesign-rollout)
- ✅ Vercel（2019）: 状態をブラウザタブのファビコンで表示 — [Vercel blog](https://vercel.com/blog/dashboard-redesign)
- ❓ TradingView: 名前付きレイアウト（1〜16 チャート）、シンボル・クロスヘア・時間足・時刻・描画の同期、ウォッチリスト/アラートはレイアウトから独立、デスクトップ版でマルチモニターを保存・復元 — [TradingView: layouts](https://in.tradingview.com/support/solutions/43000746975-tradingview-layouts-a-quick-guide/), [TradingView Desktop](https://www.tradingview.com/scripts/pc/)
- ❓ Koyfin: ウィジェットのドラッグ配置・サイズ変更、目的別テンプレートから開始 — [Koyfin help](https://koyfin.com/help/mydashboards-myd)
- ❓ Figma UI3: Shift + \ で周囲のパネルを畳み作業面を最大化、選択したときだけ必要なパネルを一時的に出す — [Figma help: Navigating UI3](https://help.figma.com/hc/articles/23954856027159)
- ❓ Notion: サイドバーの表示/非表示/並べ替えは自分の表示だけに影響し、共有相手には影響しない — [Notion help](https://www.notion.com/help/customize-your-sidebar)
- ❓ Arc: 用途別 Space ごとにピン留めと色を持つ縦サイドバー — [TidBITS](https://tidbits.com/2023/05/01/arc-will-change-the-way-you-work-on-the-web/)
- ❓ Linear: サブメニューの「安全領域」でマウス移動の誤作動を防ぐ — [Linear: invisible details](https://linear.app/now/invisible-details)
- ❓ 操作履歴（history）は情報探索の基本タスクの 1 つ（戻る・やり直す・繰り返す） — [Shneiderman 1996](https://webspace.science.uu.nl/~telea001/uploads/VACourse/Shneiderman96.pdf)
- ✅ 速さは機能: Vercel は不要な関数呼び出し・再描画を削り、Lighthouse 51→94、描画 270ms→90ms — [Vercel blog: twice as fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)

### Inferences
- （判断）パワーユーザー向けの要は「画面を増やす」ことではなく「**どこからでも 1 か所（パレット）に来られる**」こと。ボタンを減らしても機能を失わない。
- （判断）作業レイアウトの保存は「用途の名前」（朝の判断・週末の振り返り など）で保存させると、初心者でも意味が分かる。
- （判断）ショートカットは覚えさせるより「パレットの各行の右端に小さく表示して、自然に覚えてもらう」ほうがプログラミング知識の少ない利用者に向く。
- （判断）元に戻す（Undo）を全操作に用意すると、確認ダイアログを減らせる（「本当に削除しますか？」より「削除しました・元に戻す」）。ただし今回 Undo 設計の一次情報は得られていない。

### Gaps
- Figma のマルチプレイヤー時の Undo（自分の操作だけ戻す等）の一次情報は読めなかった。
- リサイズ可能パネルの最小幅・保存方法などの実装上の推奨値は調べていない。

---

## 問い 5：3 つのアプリへの具体的な応用アイデア（すべて（判断）／形の流用ではなく考え方の翻案）

### Takeaway
OUR MEMORY は「入力を軽く・失敗を怖くなく・祝いは控えめに」、KR EDGE は「本人の基準と比べる要約・取引回数を祝わない・作業レイアウトとパレット」、タイスタは「休んでも途切れない目標・即時フィードバック・1 文の振り返り」が柱になる。

### Cited Findings
（根拠は問い 1〜4 の該当項目。ここでは対応関係だけ示す）
- 楽観的更新・100ms 目標 — [web.dev RAIL](https://web.dev/articles/rail) ✅, [Superhuman](https://blog.superhuman.com/superhuman-is-built-for-speed/) ❓
- 置き場所をドラッグで決める追加ボタン — [9to5Mac](https://9to5mac.com/2017/05/18/things-3-mac-iphone-ipad-watch/) ❓
- 型を変えてもデータが消えない — [Notion](https://www.notion.com/blog/data-model-behind-notion) ✅
- 本人基準との比較・2 指標以上で通知・5 段階表現・休んでも途切れない — [Apple Newsroom](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/) ✅
- グラフ上の 1 文要約・小グラフと拡大グラフの様式統一 — [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/charting-data.md) ✅
- 範囲をフィルターとして切替・サイドバー・片手用下部バー・ファビコンで状態 — [Vercel](https://vercel.com/changelog/dashboard-navigation-redesign-rollout) ✅, [Vercel 2019](https://vercel.com/blog/dashboard-redesign) ✅
- 名前付きレイアウト・同期 — [TradingView](https://www.tradingview.com/support/solutions/43000692404-layouts-charts-drawings-indicators-and-their-interaction/) ❓
- 祝う対象の選び方 — Robinhood 事例（問い 2）❓
- 自動入力＋確定前に編集 — [メルカリ](https://jp-news.mercari.com/info/40429) ❓

### Inferences

#### (1) OUR MEMORY（カップル用 PWA・iPhone 中心・日本語/タイ語）
1. **送ったら即表示（楽観的 UI）**（判断）: チャット・写真・予定は押した瞬間に一覧へ出し、端に小さな「送信中」印だけ付ける。失敗時はその項目に「もう一度送る」を出す。根拠: Linear の local-first、RAIL 100ms。
2. **「＋」を置いた場所に作る**（判断）: 下部の追加ボタンは、タップ＝いつものメニュー、長押ししてカレンダーの日付・リスト・旅行の日程へドラッグ＝その場所に新規作成。ただし iPhone のスクロール操作とぶつかるので「上級者向けの近道」に留め、通常のタップ操作だけで全部できるようにする。現在の方向（右下の黒い ＋、CLAUDE.md 2026-12-10）にそのまま足せる。根拠: Things の Magic Plus（形はまねず、考え方だけ）。
3. **リスト/Wiki の項目は「種類を変えても消えない」**（判断）: 「メモ」→「チェック項目」→「見出し」→「行きたい場所（地図ピン付き）」に変えても入力済みの内容を保持し、戻せば元通り。根拠: Notion「Turn into」の properties 保持。
4. **2 人の「今週のまとめ」を 1 文で**（判断）: 例「今週は 3 日会って、写真は 42 枚」。グラフは不要、文が主役。日本語・タイ語それぞれ自然な文を用意（直訳しない）。根拠: Apple HIG の要約テキスト、Health Highlights。
5. **祝いは控えめ・記念日だけ・オフにできる**（判断）: アップロードや投稿のたびの演出はしない（回数を増やす圧力になる）。付き合った日・旅行初日などの節目だけ、短く静かな演出。連続記録（○日連続投稿）は作らない、作るなら「休んでも途切れない」。根拠: Robinhood の教訓、Apple のリング一時停止。
6. **PC 版はパレットで「日付・場所・アルバム・人」へ飛ぶ**（判断）: Ctrl/⌘+K で「2025 旅行」「誕生日」などを入力（場所の名前でも探せるが、資料には具体的な地名を書かない）。ひらがな/カタカナ/ローマ字/タイ文字の揺れに強いあいまい検索（タイ語の声調記号の有無を無視するなど）。各行に対応ショートカットを小さく表示。根拠: Superhuman のパレット規則。
7. **サイドバーの表示は自分だけの設定**（判断）: 片方が「旅行」を隠しても相手の画面は変わらない、と画面上で明示。根拠: Notion ヘルプ。
8. **片手用の浮いた下部バー**（判断）: iPhone ではよく使う 4〜5 個だけを親指の届く位置に。根拠: Vercel 2026 のモバイル下部バー。
9. **PC のタブ表示で送信状況**（判断）: 大量アップロード中はタブのタイトル/アイコンに残数（例「(12) 送信中」）を出し、別タブでも分かるように。根拠: Vercel のステータス・ファビコン。
10. **地図は「全体 → 絞り込み → 詳細」**（判断）: 最初は 2 人が行った国/都市の全体、ピンチで地域、ピンをタップで写真の詳細。根拠: Shneiderman の情報探索マントラ。

#### (2) KR EDGE（個人 FX 管理・分析：Next.js の「道具箱」＋デスクトップ「端末」、6,000 件以上の取引、日本語 UI、バンコク時間）
1. **「いつもの自分」との比較で警告**（判断）: 直近 7 日を 28 日（または 90 日）基準と比べ、取引回数・平均ロット・平均損失・保有時間・連敗数などを「かなり少ない/少ない/いつも通り/多い/かなり多い」の 5 段階の言葉で表示。**2 つ以上が同時に外れたときだけ**通知（例: 回数が多い＋ロットが大きい＝熱くなっている可能性）。根拠: Apple Vitals・Training Load（✅）。
2. **取引後の「自信度/きつさ」1〜10 の自己評価**（判断）: 決済後に 1 タップで記録し、レビュー画面で成績との関係を見る。根拠: Training Load の主観的努力度入力（✅）。
3. **取引回数や勝ちを祝わない**（判断）: 祝う（褒める）のは「決めたルールを守った」「振り返りを書いた」「休むと決めた日に休んだ」こと。根拠: Robinhood の教訓（取引回数の強化が規制問題に）。
4. **朝の画面は「監視」専用、レビューは「分析」専用**（判断）: 端末の朝画面は 1 画面・スクロールなしで「今日の注意点 1〜3 行＋口座状況＋予定ニュース」。掘り下げは別画面。根拠: Few のダッシュボード定義。
5. **グラフの上に 1 文の要約**（判断）: 例「今週は損切り幅が平均の 1.4 倍」。グラフを読めなくても判断できる。小さな傾向グラフをタップすると同じ色・同じ様式の大きなグラフへ。根拠: Apple HIG（✅）。
6. **表に sparkline**（判断）: 通貨ペア別の表に、行ごとの直近 30 取引の損益推移を単語サイズで。根拠: Tufte。
7. **名前付き作業レイアウト**（判断）: 端末で「朝の判断」「週末の振り返り」「ニュース確認」などの配置を保存・切替。複数チャートは通貨ペア・時刻・カーソル位置を同期するボタン。ウォッチリストと警告（アラート）はレイアウトから独立して保存。マルチモニター配置も記憶。根拠: TradingView（❓）。
8. **コマンドパレット＋ショートカットの自然な学習**（判断）: Ctrl+K で「USDJPY」「先週」「インポート」「目標」などを入力して移動・実行。各行にキーを表示。プログラミング知識がなくても「探せば必ずある」状態に。根拠: Superhuman / Linear。
9. **口座は「移動」ではなく「フィルター」**（判断）: 道具箱で「全口座」⇔「口座 A」を 1 クリックで切替え、同じページのまま数字が変わる。根拠: Vercel「Projects as filters」（✅）。
10. **MT5 レポート取り込みは「自動読み取り → 確認・修正 → 確定」の 3 段**（判断）: 取り込み前にプレビュー（件数・期間・重複・読めなかった行）を見せ、直せる状態で確定。取り込み中はタブに進捗表示。根拠: メルカリの AI 出品（編集前提）、Vercel のファビコン。
11. **6,000 件でも絞り込みは 100ms 以内**（判断）: 取引データを端末側（IndexedDB 等）に持ち、フィルター・並べ替えはサーバーを待たない。画面外の重いグラフは見えてから描く。根拠: RAIL（✅）、Vercel の遅延描画（✅）、Linear の local-first（❓）。
12. **上昇/下落色は設定で選べ、色以外の印も必ず付ける**（判断）: 既定は「利益＝緑系・損失＝赤系」でも、日本式に慣れていれば逆にできる設定。+/−・▲▼を併記し、色覚に配慮した色を選ぶ。根拠: Bloomberg の色覚配慮（❓）。日本の慣習自体は未確認（問い 3 Gaps）。
13. **表示ルールを 1 枚の約束ごと（色・略語・時刻表記）にまとめる**（判断）: 本人と Claude が守る「端末の表記ルール」文書。例: 時刻は常にバンコク時間で、市場セッション（東京/ロンドン/NY）を併記。根拠: Bloomberg の UX 標準の文書化と研修（❓）。

#### (3) タイスタ（タイ語学習 PWA・日本語 UI）
1. **3 つの日課目標（新出・復習・発音）＋休んでも途切れない**（判断）: 曜日ごとに目標量を変えられ、旅行や体調不良の日は「お休み」にしても連続記録が切れない。見た目は Apple のリングに似せない（HIG も他用途での複製を禁止）— 例えば 3 段の横バーや葉っぱの成長など独自の形で。根拠: Apple Newsroom（✅）、HIG（✅）。
2. **答えた瞬間のフィードバック**（判断）: 正誤の表示・音声再生は 100ms 以内。次のカードの音声は先に読み込んでおく。根拠: RAIL（✅）。
3. **PC ではキーボードだけで復習**（判断）: スペースで答えを見る、1〜4 で評価、R で音声再生。画面下に小さくキー表示。スマホでは親指の届く大きな下部ボタン。根拠: Superhuman/Linear のキーボード中心。
4. **週の振り返りを 1 文で**（判断）: 例「今週は声調の聞き分けの正答率が先週より 8% 上がりました」。小グラフ → タップで同じ様式の詳細。根拠: Apple HIG（✅）。
5. **弱点の知らせは「複数のサインが重なったとき」だけ**（判断）: 例: 正答率の低下＋回答時間の増加が同じ単語群で同時に起きたら「この単語群を見直しましょう」。1 つの指標の揺れで毎回通知しない。根拠: Apple Vitals の 2 指標ルール（✅）。
6. **溜まった復習枚数で圧倒しない**（判断）: 「期限切れ 300 枚」ではなく「今日の 20 枚」。残りは「いつか」に回す落ち着いた言葉で。根拠: Things のゆるい区分（❓）。
7. **祝うのは学びの節目だけ**（判断）: 「アプリを開いた回数」ではなく「声調 5 種を全部聞き分けられた」「100 語覚えた」など。オフにできる。根拠: Robinhood の教訓。
8. **読み物は「すっきり表示」**（判断）: レッスン本文で、タイ文字だけ／読み（カタカナ・ローマ字）付き／訳付き を切替える軽い読書モード。根拠: SmartNews の Smart 表示（❓）。
9. **単語カードは「形を変えても消えない」**（判断）: 単語 → 例文カード → 聞き取り問題 → 発音練習 に変えても、録音・メモ・学習履歴を保持。根拠: Notion（✅）。
10. **写真から単語カードの下書き**（判断・要実現性確認）: 看板やメニューの写真から文字を読み取り、意味と読みを自動で下書き、確定前に直せる。根拠: メルカリの「自動入力＋編集」（❓）。
11. **検索は表記揺れに強く**（判断）: ローマ字の揺れ（例: 長音・有気音の書き方の違い）や声調記号の有無を無視してヒット。根拠: Superhuman のあいまい一致規則（❓）。

#### 3 アプリ共通の「やらないこと」（判断）
- 他社の名前・ロゴ・アイコン・文言・特徴的な形（リングそのもの、紙吹雪、特定ボタンの見た目）をまねない。考え方（置き場所で決める・基準と比べる・祝う対象を選ぶ）だけを借りる。
- 回数を増やすための演出（取引・投稿・ログインを祝う）をしない。
- 色だけで意味を伝えない。

### Gaps
- 上記はすべて調査者の提案で、利用者テストはしていない。特に「長押しドラッグで作成」は iPhone の PWA でスクロール・戻るジェスチャーと衝突しないか試作で確かめる必要がある。
- KR EDGE の「いつもの自分との比較」に使う指標と閾値（何日の基準・どの程度で「多い」とするか）は、6,000 件の実データで分布を見てから決める必要がある。
- 日本の「上昇＝赤」慣習、タイの慣習の出典が未確認のため、KR EDGE の既定色は本人の好みで決めるのが安全。
