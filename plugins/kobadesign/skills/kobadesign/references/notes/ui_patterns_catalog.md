# UI パターン・カタログ（名前で提案するための引き出し）— Web・デスクトップ・モバイル（2026年12月時点）

> 調査日: 2026-12-10。目的: 設計の相談で「パターンの名前」で提案できるように、各パターンの定義・使う時／避ける時・モバイルとデスクトップの違い・アクセシビリティ（a11y）の落とし穴・有名な例・3つのアプリへの応用を1か所にまとめる。
>
> **既存ノートとの関係**: `research_notes/UIの配置と動きのパターン/` の `navigation_containers.md`（以下 **NC**）、`gallery_layouts.md`（**GL**）、`gestures.md`（**GS**）、`motion_transitions.md`（**MT**）にある内容は繰り返さず「→ NC 2-3」のように参照だけ付けた。ここでは既存ノートに無いもの（新しいパターン、例、a11y、デスクトップでの振る舞い、2025〜2026 年の変更）だけを足している。
>
> **確認度の記号**: ✅ ＝ ページ本文を取得して読んだ／❓ ＝ 検索結果の要約・抜粋だけ、または確認できなかった／〔推論〕＝ 調査者の判断（出典の主張ではない）／〔一般知識・未確認〕＝ 出典を取得していない一般的な知識（❓ と同じ扱い。設計判断の前に確認が必要）。
>
> **取得方法**: Apple HIG は DocC の JSON（`developer.apple.com/tutorials/data/design/human-interface-guidelines/<ページ名>.json`）を直接取得して本文を読んだ ✅。SwiftUI の API 文書（`developer.apple.com/documentation/...md`）も直接取得 ✅。Android（Compose のコンポーネント文書、canonical layouts、Wear OS の Material 3 Expressive 解説）は developer.android.com の Markdown 版を直接取得 ✅。
>
> **到達できなかったサイト（重要）**: nngroup.com、w3.org、ui.shadcn.com、m3.material.io、fluent2.microsoft.design、mobbin.com、baymard.com、ui-patterns.com、smashingmagazine.com、radix-ui.com は、このセッションのネットワーク設定で許可されておらず本文を読めなかった。これらに基づく記述はすべて検索要約による ❓。✅ にするには、セッションのネットワーク設定でこれらのホストを許可してから再取得する必要がある（別のホストにある写しを探して回避することはしていない）。
>
> **中断について**: 調査の途中で検索の利用上限に一度当たり、再開後に残りを調べた。調べ切れなかった部分は各 Gaps に「未調査」と書いた。
>
> **3アプリの略号**:
> - **OM** ＝ OUR MEMORY（2人用の思い出 PWA。写真・動画、LINE のような会話、コメント・リアクション、カレンダー、マップ、リスト・Wiki・旅行。iPhone 主体、日本語・タイ語。浮いたカプセル型の5タブ〔ホーム・思い出・トーク・カレンダー・マップ〕、白い角丸カード、右下の黒い＋）
> - **KR** ＝ KR EDGE（個人の FX 取引の管理・分析。Next.js の Web ツール群＋デスクトップ端末。データが多い、チャート中心、日本語）
> - **TS** ＝ タイスタ（個人のタイ語学習 PWA。レッスン・単語・SRS 復習・発音。日本語 UI）

---

## 1. 中心の16パターン（Dashboard／Sidebar／Top Navigation／Tab Bar〔浮いたカプセル型を含む〕／Card／Grid／List／Split View／Master-Detail／Modal・Dialog／Drawer〔ナビドロワーとサイドシート〕／Bottom Sheet〔ディテント・ハーフ〕／Accordion／Dropdown・Menu・Popover／Bento Grid／FAB）: 定義・使う／避ける・モバイルとデスクトップ・例

### Takeaway
16個のうち、タブバー・サイドバー・分割ビュー・モーダル・ボトムシート・メニュー・FAB の基本は既存ノート（NC・GL）に HIG と Material の根拠がそろっている。今回新しく分かった要点は4つ。(1) Android の canonical layouts（list-detail／supporting pane／feed）は、画面幅が変わったときに「何を見せ、何を隠し、どの状態を残すか」まで具体的に決めている ✅。(2) iOS 26 の浮いたタブバーは「スクロールで小さくなる」のが既定ではなく、アプリ側で選ぶもの（iOS の既定は最小化しない）✅。(3) ダッシュボードとチャートは「一目で・1画面で・操作しなくても要点が分かる」が共通の原則で、HIG Charts は印（マーク）ごとの読み上げラベルや色だけに頼らない表現まで具体的に書いている ✅。(4) ベントーとアコーディオンは「中身の重要度に差がある／一部だけ読まれる」ときに限って有効 ❓。

### Cited Findings

#### 1-1. Dashboard（ダッシュボード）— 新規
- **定義**: NN/g は2種に分ける。**operational dashboard**（運用型。すぐ判断する、時間に敏感な作業のために情報を速く渡す。例: サーバーの稼働、患者のバイタルの監視）と **analytical dashboard**（分析型。分析と意思決定のための一目の情報で、時間の緊急性は低い）。どちらも「一目で・1画面で」見られることが要る ❓ — [NN/g: Dashboards（dashboards-preattentive）](https://www.nngroup.com/articles/dashboards-preattentive/)
- NN/g: 量は「長さ」と「2次元の位置」で表すと人が前注意的（意識する前）に速く読み取れる。単純で行動につながるダッシュボードにツリーマップは向かない ❓ — [NN/g 動画: Data Visualizations for Dashboards](https://www.nngroup.com/videos/data-visualizations-dashboards/)、[NN/g 記事](https://www.nngroup.com/articles/dashboards-preattentive/)
- 研究: 144 個のダッシュボードを分析して 42 のデザインパターンにまとめた論文（Bach ほか）。Stephen Few の「監視用（多くは静的）／分析用」の区別も引いている ❓ — [arXiv 2205.00757](https://arxiv.org/pdf/2205.00757v2)
- **HIG Charts**（ダッシュボードの部品としてのチャートの原則。2022-09-23 新設）✅ — [HIG Charts](https://developer.apple.com/design/human-interface-guidelines/charts)
  - 良いチャートはデータの中の「いくつかの要点」を強調する。タイトルとサブタイトルで主なメッセージを要約する（例: 天気の「1時間以内の降水」）
  - **重要な情報を見るのに操作を必須にしない**。例: 株価アプリは選んだ期間の折れ線を最初から見せ、細部だけ操作で出す
  - 印が指で狙えないほど小さいときは、プロット領域全体を当たり判定にして、なぞって値を出す（スクラブ）
  - 棒グラフは Y 軸の下限を 0 にすると高さで比べやすい。意味のある最小・最大がある量（電池 0〜100%）は固定範囲、幅が大きく変わる量（ヘルスケアの歩数）は動的範囲
  - 目盛りは 0, 5, 10 のような見慣れた数列に。グリッド線は多すぎず少なすぎず
  - 色だけで区別しない。積み上げ棒には区切り線
  - コンパクト環境ではプロットの幅を最大にし、縦軸のラベルを短く、単位はタイトル側へ。Y 軸を末尾側（右）に置くと先頭側の縁がそろう
  - アクセシビリティ: 画像と違い、重要な印や操作できる要素ごとに読み上げラベルが要る。Swift Charts は Audio Graphs（音でグラフを伝える）を既定で備える。ラベルに「急に」「ほぼ」などの主観語を使わず実際の値を書く。「6/6」より「June 6」、「60m」より「60 minutes」。見えている軸・目盛りの文字は支援技術から隠してよい。データの変化はアニメーション以外の方法でも知らせる
- **使う／避ける**〔推論〕: 使う＝複数の指標を毎回同じ場所で見比べたい（監視・振り返り）。避ける＝見る指標が1〜2個しかない（大きな数字1つで足りる）、または毎回ちがう問いを立てる探索（表＋フィルターの方が速い）。
- **モバイル／デスクトップ**: Android の supporting pane は主内容が約 2/3、補助が残り。medium 幅は半々、expanded 幅は 70/30、compact 幅は主内容の下かボトムシートへ ✅ — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)。ダッシュボードのタイルも compact では1列に積むのが自然〔推論〕。
- **例**: Apple のヘルスケア・株価・天気（HIG Charts の本文で例示）✅。Stripe・Google Analytics などの管理画面〔一般知識・未確認〕。
- **環境内の資料**: この作業環境には `dashboard-design`、`financial-ui-patterns`、`financial-ui-styles`、`dataviz`、`lightweight-charts` のスキルがある（スキル一覧で確認）。KR EDGE ではこちらも併用できる。

#### 1-2. Sidebar（サイドバー）— 既存 → NC 1-4。追加分だけ
- 既存: HIG（狭ければタブバー、階層は2段まで、隠せるように）、Android（展開幅ではナビゲーションレール）、M3 Expressive のドロワー非推奨の報道、NN/g の「隠れたナビは発見率が約半分」→ NC 1-4。
- 追加: iPadOS・macOS のメールは「分割ビューの中に表（テーブル）」を置く。階層を進むリストは、通った経路が分かるよう選んだ行を強調し続ける（選択肢のリストは一瞬強調してチェックマーク）✅ — [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)
- 追加: macOS の設定ウインドウはサイドバーではなく、カスタマイズできないツールバーで「ペイン」を切り替える。現在のボタンを常に示し、ウインドウ名を現在のペイン名にし、最後に見たペインを復元する ✅ — [HIG Settings](https://developer.apple.com/design/human-interface-guidelines/settings)（最終更新 2024-06-10）
- **a11y の落とし穴**〔一般知識・未確認〕: `<nav>` の中のリンク一覧にし、現在地は `aria-current="page"`。サイト内の移動に `role="menu"` を使わない（W3C APG はメニューのロールをアプリの操作メニュー用と位置付けている。APG 本体は今回到達できず）。アイコンだけに畳む「折りたたみサイドバー」は、畳んでもアクセシブルネーム（読み上げ名）とツールチップを残す。
- **例**〔一般知識・未確認〕: Slack、Linear、Notion、Gmail（Web）、Finder、VS Code。

#### 1-3. Top Navigation（上部ナビゲーション／トップアプリバー／ヘッダーのナビ）— 一部新規
- Material の app bar は2種。**top app bar**（画面上端。タイトル、主要な操作、一部のナビ）と **bottom app bar**（画面下端。主にナビ。contained FAB などで主要な操作も持てる）✅ — [Android: App bars](https://developer.android.com/develop/ui/compose/components/app-bars)
- top app bar は4型。**Small**（ナビや操作が少ない画面）、**Center aligned**（主な操作が1つの画面）、**Medium**（中くらい）、**Large**（ナビや操作が多い画面）。`scrollBehavior` でスクロール時の反応（縮む・隠れる）を決める ✅ — 同上
- iOS のナビゲーションバーと大きなタイトル → NC 1-2。上部タブ（兄弟の内容の切り替え）→ NC 1-8。パンくず → NC 1-6。
- Web のデスクトップでナビをハンバーガーに隠すのは「古い・使いにくい」とする記事が多い。ただし非常に大きなメニューなら例外とする意見もある ❓ — [Design Shack: 10 Web Design Trends We're Already Over](https://designshack.net/articles/graphics/5-web-design-trends-were-already-over)、[trend timeline（信頼度低）](https://some-claude-skills-classic.pages.dev/docs/skills/design_critic/references/trend-timeline)
- **a11y の落とし穴**〔一般知識・未確認〕: 開閉するサブメニュー（メガメニュー含む）は「ボタン＋`aria-expanded`」の disclosure 型で作るのが APG の推奨とされる。`menu`／`menubar` ロールを付けると矢印キーで動くことを約束してしまうので、Web サイトの移動には使わない。
- **例**〔一般知識・未確認〕: apple.com のグローバルナビ、GitHub のヘッダー、Stripe のメガメニュー。

#### 1-4. Tab Bar（タブバー）／Floating capsule tab bar（浮いたカプセル型タブバー）— 既存 → NC 1-1。追加分だけ
- 既存: 3〜5項目、移動専用（操作を入れない）、ラベル付き、隠さない、検索タブ、iPadOS のサイドバー変換、M3 の navigation bar → NC 1-1。
- 追加（HIG 本文。2025-07-28 Liquid Glass を追加、2025-12-16 Liquid Glass を更新、2026-06-08 用語と図版を更新）✅ — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
  - iOS のタブバーは画面下で内容の上に浮き、項目は Liquid Glass の背景に載り、下の内容がのぞく
  - アクセサリ付き（ミュージックのミニプレーヤーなど）は、下スクロールでタブバーを小さくし、アクセサリをその横に並べられる。タブをタップするか先頭までスクロールすると戻る
  - 項目が収まらないと、右端の項目にフェードをかけて切る。スクロールが必要なほど多いと左端にもフェード
  - 既定では、現在のタブの中身が1つのメインビューだけなら、タブバーはスクロールで画面外へ出られる（TV アプリの Watch Now・Movies などの例）
- 追加（SwiftUI の API、iOS 26.0 以降）✅: `tabBarMinimizeBehavior(_:)` で最小化を指定する（例は `.onScrollDown`＝下スクロールで縮む）。既定の `.automatic` は **iOS・iPadOS・tvOS・watchOS では最小化しない**。visionOS は目をそらすと、macOS はウインドウが狭いと最小化 — [SwiftUI: tabBarMinimizeBehavior(_:)](https://developer.apple.com/documentation/swiftui/view/tabbarminimizebehavior(_:))、[SwiftUI: TabBarMinimizeBehavior.automatic](https://developer.apple.com/documentation/swiftui/tabbarminimizebehavior/automatic)
- 実装の不具合報告: `NavigationStack(path:)` を使うタブで最小化しない（Xcode 26 beta 7）、起動時に最初のタブが一瞬見えてから復元したタブへ動く（FB23998635）、など ❓ — [Apple Developer Forums 799604](https://developer.apple.com/forums/thread/799604)、[839224](https://developer.apple.com/forums/thread/839224)、[788854](https://developer.apple.com/forums/thread/788854)
- 批判: NN/g は iOS 26 の App Store のタブバーで「検索が場所を取り、カテゴリが押し込まれた」例を挙げ、慣習を置き換えた新しい形が必ずしも良くないと指摘 ❓ — [NN/g: Liquid Glass Is Cracked, and Usability Suffers in iOS 26](https://www.nngroup.com/articles/liquid-glass/)
- **a11y の落とし穴**〔推論・一般知識〕: (1) 浮いたバーの下に最後の行やカードが隠れる → スクロール領域の下余白を「バーの高さ＋`env(safe-area-inset-bottom)`＋すき間」にする。(2) 写真の上ではガラス越しのラベルが読みにくい（→ NC 5-1 の clear 変種と 35% の減光層）。(3) 現在のタブを `aria-current` で伝える。(4) タイ語のラベルは長くなりやすいので短い1語を用意する。
- **例**: ミュージック・写真・TV（HIG）✅、App Store（NN/g）❓。

#### 1-5. Card Layout（カード型レイアウト）— 既存 → NC 3-1。追加分だけ
- Android の正準レイアウト **Feed** では「カードとリストがよく使われる部品」。同じ大きさで並べるとグループに見え、周りより大きくすると注目を集める（大きさと位置で関係を表す）✅ — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)
- shadcn/ui は 2025-10 にリストやカードの「行」を作る **Item** を追加（ボタンやドロップダウンなどの操作を含められる）❓ — [shadcn/ui changelog: 2025-10 new components](https://ui.shadcn.com/docs/changelog/2025-10-new-components)
- **a11y の落とし穴**〔一般知識・未確認〕: カード全体をリンクにしつつ中に ♡ や ⋯ のボタンを入れると、操作要素の入れ子になり、読み上げとタップ範囲が壊れる。対策は「見出しのリンクを擬似要素でカード全体に広げ、内側のボタンを前面に出す」など。カードの見出しは本物の見出し要素にする。
- **例**〔一般知識・未確認〕: Google Discover、ヘルスケアの「概要」、Airbnb の宿カード。

#### 1-6. Grid Layout（グリッド）— 既存 → GL 1、NC 3-2。追加分だけ
- Android Feed: `GridCells.Adaptive(minSize = 180.dp)` のように「1列の最小幅」を決め、入るだけ列を増やす。全幅の見出しや区切りは `maxLineSpan`。compact 幅では1列（`LazyColumn` と同じ）になる ✅ — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)
- 同格のページが 10 を超えるなら、ドット（ページコントロール）で順に送るより、好きな順に開けるグリッドを検討 ✅ — [HIG Page controls](https://developer.apple.com/design/human-interface-guidelines/page-controls)
- 写真のグリッド（均等・ジャスティファイド・メーソンリー等）→ GL 1。

#### 1-7. List View（リスト）— 既存 → NC 3-2・3-3。追加分だけ
HIG Lists and tables の本文 ✅ — [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)（最終更新 2023-06-21 ＝ 古め）
- 文字は行（リスト）で見せるのが読みやすい。大きさがばらばら、または画像が多いならコレクション（グリッド）へ
- iOS・iPadOS では項目を選ぶ前に編集モードに入る。削除や追加ができなくても並べ替えは喜ばれる
- 選択のフィードバック: 階層を進むリストは選んだ行を強調し続ける。選択肢のリストは一瞬強調してチェックマーク
- 行の文は短く。幅が狭いときは**中間の省略記号**（先頭と末尾を残す）の方が区別しやすいことがある
- 情報ボタン（行の detail disclosure ボタン）は情報を見せるだけ。下の階層へ進むのは disclosure indicator（›）
- 行の末尾に › などがある表に、ABC・五十音の**索引**を付けない（隣り合って誤タップする）
- 行数はなるべく絞る。ただし大量を期待される場面では、関連の高いものを出しつつ「もっと見る」手段を用意
- 詳細を縦スワイプで次々送る操作は、詳細画面が短い（スクロールしない）ときだけ成り立つ
- **例**: iOS の設定（リストの階層）、メール ✅（HIG の本文で例示）。
- **a11y の落とし穴**〔一般知識・未確認〕: Web では `<ul>/<li>`、行の中に操作が並ぶなら表やグリッドの意味付け。スワイプ操作には代わりの操作を（→ 本ノート 2-12、GS P19）。

#### 1-8. Split View（分割ビュー）／1-9. Master-Detail（List-detail、一覧と詳細）— 既存 → NC 1-5。追加分だけ
- Android の **List-detail** ✅ — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)
  - expanded 幅では一覧と詳細を左右に同時に表示。一覧で選ぶと詳細が切り替わる。詳細の中のリンクは詳細ペインの中で開く
  - medium・compact 幅ではどちらか一方。一覧で選ぶと詳細に置き換わり、戻るで一覧
  - 幅が変わっても状態を保つ: 広い → 狭いでは **詳細を残して一覧を隠す**。詳細だけの状態から広がると、一覧＋詳細（一覧では該当の項目を選択状態に）。一覧だけの状態から広がると、一覧＋**詳細の空欄（プレースホルダ）**
  - 向くもの: メッセージ、連絡先、メディアの閲覧など「一覧から選ぶと補足が出る」もの
  - compact で詳細だけを見せているときの「戻る」は、幅と選択状態に依存するので、アプリ全体のナビゲーションとは別に扱う（`BackHandler`）
- Android の **Supporting pane**（補助ペイン）✅ — 同上
  - 主内容が約 2/3、補助ペインが残り。medium は半々、expanded は 70/30、compact は主内容の下かボトムシートへ（メニューやボタンで出す）
  - list-detail との違い: 補助ペインの内容は主内容と一緒のときだけ意味がある（例: 文書＋レビューのコメント、動画＋関連動画、編集ツール＋パレット・効果）。list-detail の詳細は単独でも意味がある（例: 商品一覧の中の商品説明）
- **例**: メール（HIG）✅、メッセージアプリ（Android）✅、Slack・Outlook・Finder のカラム表示〔一般知識・未確認〕。
- **a11y の落とし穴**〔一般知識・未確認〕: 境目をドラッグで動かすなら、APG の「Window Splitter」パターン相当（キーボードで幅を変える）を。狭い幅で詳細に切り替わったら、詳細の見出しにフォーカスを移す。

#### 1-10. Modal / Dialog（モーダル／ダイアログ）— 既存 → NC 2-1・2-2・2-7。追加分だけ
- HIG Feedback: 知らせ方は重要度に合わせる。状態は受け身の表示で、データ損失の警告は作業を中断してでも。**予期した結果としてのデータ損失（Finder でファイルを捨てる等）には毎回警告しない**。重要な完了（Apple Pay の決済）は確認を見せる。実行できない操作は理由を示す（マップ「同じ地点の間の経路は出せない」）✅ — [HIG Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)
- HIG Pickers: 「ピッカーを出すために画面を切り替えない」。編集中の欄の近く（画面下部かポップオーバー）に出す ✅ — [HIG Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers)
- Android の日付ピッカーは **Docked**（画面内に埋め込む。専用のダイアログが邪魔に感じる狭い画面向け）／**Modal**（ダイアログで集中させる）／**Modal input**（文字入力＋モーダル）の3型 ✅ — [Android: Date pickers](https://developer.android.com/develop/ui/compose/components/datepickers)。＝同じ機能を「埋め込む」か「モーダルにする」かを選べる例。
- WCAG 1.4.13（ホバー・フォーカスで出る内容）は、フォーカスを奪うモーダルダイアログを対象外としている ❓ — [W3C Understanding SC 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus)
- **a11y の落とし穴**〔一般知識・未確認（APG 到達不可）〕: 開いたら中へフォーカス、Tab は中で循環、Esc で閉じる、閉じたら開いたボタンへフォーカスを戻す、背景は `inert`。Web の `<dialog>.showModal()` がこの大半を担う（ブラウザ対応 → NC 2-12）。
- **例**〔一般知識・未確認〕: 完全削除の確認、ログイン切れ、共有。

#### 1-11. Drawer（ナビゲーションドロワー／サイドシート）— 既存 → NC 1-4・2-11。追加分だけ
- **呼び名の混乱に注意**〔一般知識・未確認〕: Material の *Navigation drawer* は横から出るナビ。shadcn/ui の *Drawer* は下から出る引き出し（Vaul ベース。スマホのボトムシート相当）で、横から出るものは *Sheet* と呼ぶ。Fluent 2 の *Drawer* は横のパネル。→ 相談では「左のナビドロワー」「右のサイドシート」「下のドロワー（ボトムシート）」と方向まで言うと誤解がない。
- Android: supporting pane の補助内容は compact 幅でボトムシートやサイドシートに入れ、メニューやボタンで出す ✅ — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)
- **a11y の落とし穴**〔一般知識・未確認〕: モーダルのドロワーはフォーカスを閉じ込めて背景を不活性に。非モーダルのサイドシート（背景も触れる）は閉じ込めない。どちらも見える閉じるボタンと Esc を。
- **例**〔一般知識・未確認〕: Gmail の旧 Android 版のナビドロワー、Google ドライブの詳細サイドパネル、Figma の右パネル。

#### 1-12. Bottom Sheet（ボトムシート／ディテント／ハーフシート）— 既存 → NC 2-3。追加分だけ
- HIG Maps（2024-12-18 に place card〔場所カード〕の指針を追加）✅ — [HIG Maps](https://developer.apple.com/design/human-interface-guidelines/maps)
  - 場所カードの表示形式: automatic／callout（full・compact）／caption／**sheet**。full callout は **iOS ではシート**、iPadOS・macOS ではポップオーバーになる
  - 場所カードを出しても地図上の位置が見えるように（オフセットで場所を指す）
  - 下から引き上げる自前のカードがある場合、Apple のロゴと法的リンクは「カードが一番低く止まる位置」の 10pt 上に置く
- 地図＋ボトムシートの一般形は「peek（少し見える）／half（半分）／full（全画面）」の3段に止まる ❓ — [VP0: Airbnb style bottom sheet](https://vp0.com/blogs/airbnb-style-bottom-sheet-react-native)（ベンダーのチュートリアル）
- **例**〔一般知識・未確認〕: Apple マップ、Google マップ、Airbnb の地図検索、ミュージックの再生中画面。

#### 1-13. Accordion（アコーディオン）／Disclosure（開閉）— 新規（段階的開示の総論 → NC 3-5）
- HIG Disclosure controls ✅ — [HIG Disclosure controls](https://developer.apple.com/design/human-interface-guidelines/disclosure-controls)
  - よく使うものは上に常に見せ、高度な機能は既定で隠す
  - **Disclosure triangle（開閉三角）**: 閉じていると先頭側から内向き、開くと下向き。何が出るか分かるラベルを付ける（例「詳細オプション」）。例: Keynote の書き出しの詳細、Finder のリスト表示の階層
  - **Disclosure button（開閉ボタン）**: 閉じていると下向き、開くと上向き。操作対象の近くに置く。**1つの画面に1つまで**
  - iOS・iPadOS・visionOS では SwiftUI の `DisclosureGroup`。tvOS・watchOS は非対応
- NN/g: アコーディオンを避ける5つの場面（利用者が大半の内容を必要とする／ページに見える内容がほとんど無くなる／内容が多階層／うまく区切れない 等）❓ — [NN/g 動画: Accordions: 5 Scenarios to Avoid Them](https://www.nngroup.com/videos/avoid-accordions/)
- デスクトップで利用者が複数を開くことになるなら使わない。重要な情報を閉じた中に入れない ❓ — [University of St Andrews: When to avoid accordions](https://digitalcommunications.wp.st-andrews.ac.uk/2024/02/14/when-to-avoid-accordions-on-web-pages/)、[HubSpot: Accordion design](https://blog.hubspot.com/website/accordion-design)
- 開閉の印は「キャレット（∨）」が矢印や＋より分かりやすい、という NN/g の調査があるとする二次情報 ❓（原典は未確認）— [HubSpot](https://blog.hubspot.com/website/accordion-design)
- 向くもの: FAQ、商品詳細、設定など「選んで読む」長い内容と、スクロールを減らしたいモバイル ❓ — [Shopify: Accordion UI design](https://www.shopify.com/id/blog/accordion-ui-design)
- **a11y の落とし穴**〔一般知識・未確認（APG 到達不可）〕: 見出し要素の中に `<button aria-expanded aria-controls>` を置く。Web 標準の `<details>/<summary>` も可。閉じた中身をページ内検索で開く `hidden="until-found"` は Safari 26.2 で部分対応（→ NC 2-12）。
- **例**: Keynote・Finder（HIG）✅、各種 FAQ ページ〔一般知識〕。

#### 1-14. Dropdown / Menu / Popover（ドロップダウン・メニュー・ポップオーバー）— 既存 → NC 2-4・2-5。追加分だけ
- Android: ドロップダウンメニューは「アイコン・テキスト欄などを押して、一時的な面に出たリストから選ぶ」もの。⋮ などから開く `DropdownMenu` と、テキスト欄に付く `ExposedDropdownMenuBox`（＝選択欄・コンボボックス）を区別 ✅ — [Android: Menus](https://developer.android.com/develop/ui/compose/components/menu)
- HIG Pickers: 選択肢が短いならピッカーではなく**プルダウンボタン**（ピッカーは中〜長いリスト向けで、短いと見た目が重い）。値は予測できる順に（国名を ABC 順など）。時刻の「分」は 60 を割り切れる刻み（15 分など）に減らせる ✅ — [HIG Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers)
- **用語の区別**〔一般知識・未確認〕: Radix・shadcn/ui では「DropdownMenu（操作の一覧）」「Select（値を1つ選ぶ）」「Combobox（入力して絞り込んで選ぶ）」「Popover（任意の内容を浮かせる）」「HoverCard（ホバーでプレビュー）」「ContextMenu（右クリック・長押し）」が別の部品。名前で提案するときにこの区別を使うと、実装とずれない。
- **a11y の落とし穴**〔一般知識・未確認〕: 値を選ぶ部品に `menu` ロールを使わない（選択状態が伝わらない）。ポップオーバーは呼び出しボタンに `aria-expanded`、Esc で閉じてフォーカスを戻す。
- **例**〔一般知識・未確認〕: Google スプレッドシートのツールバー、Notion の「⋯」。

#### 1-15. Bento Grid（ベントー・グリッド）— 既存 → GL 1-6。追加分だけ
- 落とし穴: タイルの大きさが4種類を超えると管理しにくい、小さいタイルに重い内容、小さい画面での代替がない ❓ — [Camoa dev guide: Bento grid](https://camoa.github.io/dev-guides/css/css-craft/bento-grid/)
- デスクトップからモバイルへの作り替えは「別のページを作るよう」になりがち。横に4枚並んだカードは縦長の画面では窮屈 ❓ — [Pixso: Bento grids](https://pixso.net/articles/bento-grids/)（デザインツール企業の記事）
- 「機能が4〜8個あり、重要度にばらつきがある」ときに合う ❓ — [SaaSFrame: Bento grid practical guide（2026）](https://www.saasframe.io/md/blog/designing-bento-grids-that-actually-work-a-2026-practical-guide)
- 流行の寿命: 「すでに人気のピーク」とする専門家の意見を紹介しつつ、レスポンシブも昔は流行と呼ばれたと付け加える記事 ❓ — [WebDesignerDepot: What is the Bento UI Trend](https://webdesignerdepot.com/what-is-the-bento-ui-trend-and-how-can-you-get-started)
- 利用者テストやアクセシビリティの研究は、検索では見つからなかった ❓。
- **a11y の落とし穴**〔一般知識・未確認〕: CSS Grid の配置で「見た目の順」と「HTML の順（読み上げ・Tab の順）」がずれやすい（WCAG 1.3.2・2.4.3 に関係）。小さい画面で1列に戻すときは、順番も意味の順に。
- **例**〔一般知識・未確認〕: Apple の製品発表のまとめスライド、機能紹介ページ（Apple・Linear・Vercel など）。

#### 1-16. Floating Action Button（FAB）— 既存 → NC 4-1。追加分だけ
- Android: bottom app bar は主にナビゲーションだが、「contained floating action button」などで主要な操作も持てる ✅ — [Android: App bars](https://developer.android.com/develop/ui/compose/components/app-bars)
- 既存: Material では画面で最も重要な1つの操作。FAB menu（2〜6個）。Apple HIG に同名の部品はない → NC 4-1。
- **配置と a11y の落とし穴**〔一般知識・未確認〕: (1) 最後の行やカードの右下を隠す → 下余白を足す。(2) タブバーと近い／重なると、親指の範囲にタブと＋が密集して誤タップ。(3) アイコンだけなのでアクセシブルネーム（「新しく追加」など）が必須。(4) Tab キーの順番で最初か最後かを決めておく。
- **例**〔一般知識・未確認〕: Gmail（作成）、Google カレンダー（＋）、Google マップ。

### Inferences

**3つのアプリへの応用（1行ずつ）**〔推論〕

| パターン | OM（OUR MEMORY） | KR（KR EDGE） | TS（タイスタ） |
|---|---|---|---|
| Dashboard | ホームを「今日のふたり」（次の予定・今日の質問・未読のトーク・思い出1枚）の軽い要約にする。数字の羅列にせずカード3〜5枚まで | 中心のパターン。運用型（今のポジション・証拠金・本日の損益）と分析型（月次成績・勝率・ドローダウン）を別画面にし、量は長さと位置で、ラベルは実際の値で | 「今日の復習の枚数・連続日数・苦手な声調」の3指標だけ。グラフは週の棒1本で足りる |
| Sidebar | PC 幅だけ5タブ＋設定を左に（NC の判断と同じ） | デスクトップ端末の主ナビ。ツールが増えるので「グループ見出し＋折りたたみ」型、選択中を強調し続ける | PC で「レッスン・単語・復習・発音・設定」を左に |
| Top navigation | 上はタイトル＋右に少数の操作だけ（移動は下のタブ） | Web ツール群の共通ヘッダー（ツール切替・口座切替・検索）。Small 型で高さを抑える | レッスン中は「× 閉じる＋進み具合」だけの最小ヘッダー |
| Tab bar（浮いたカプセル） | 決定済みの5タブは HIG の上限内で good。下余白、写真の上のコントラスト、タイ語ラベルの長さを確認。縮める動きは iOS でも任意なので、静けさ優先なら縮めない | スマホ版を作るなら4タブ（ダッシュボード・記録・分析・設定）。デスクトップでは使わない | 4〜5タブ（ホーム・レッスン・復習・単語・設定）。復習の残り数をバッジで |
| Card | 決定済みの白い角丸カード。「カード全体がリンク＋中に♡ボタン」の入れ子に注意 | KPI カードは1枚に1指標。カードの中に表を詰め込まない | レッスン1件＝カード1枚、単語カード（表と裏） |
| Grid | 思い出の写真（GL）、マップの場所一覧の2列 | ダッシュボードのタイル（最小幅から列数を自動で） | 単語帳、文字表（子音 44 字）の格子 |
| List | トーク一覧、リスト・Wiki・旅行の項目、設定。› と情報ボタンを使い分ける | 取引履歴（スマホ）、ツール一覧。中間省略で通貨ペア名や ID を残す | 単語リスト、レッスン一覧（完了のチェック） |
| Split view / list-detail | PC のトーク（会話一覧＋会話）、Wiki（項目一覧＋本文）。スマホは片方だけ、戻るで一覧 | 取引一覧＋詳細（チャート付き）。supporting pane で「チャート＋メモ・注文情報」 | PC の単語帳（一覧＋詳細）、レッスン本文＋補助ペイン（単語・文法メモ） |
| Modal / dialog | 完全削除など取り消せない操作だけ。日付の入力は画面内に埋め込むピッカー | 取引の削除・口座変更など不可逆な操作だけ。数値入力はモーダルにせず画面内で | レッスン途中で閉じるとき「進み具合が消える」確認だけ |
| Drawer / side sheet | ナビドロワーは不要（タブで足りる）。PC の写真の情報だけ右サイドシート | 右サイドシートに「選んだ取引の詳細」「フィルター」。左ナビドロワーは不要 | 不要。PC で単語の詳細を右シートに出す程度 |
| Bottom sheet | マップの場所カード、写真の情報、リアクション選択、コメント入力。ミディアム＋ラージ | スマホ版のフィルター・並べ替え。デスクトップはポップオーバーかサイドシート | 単語をタップ → 意味と発音をミディアムのシートで（本文を隠し切らない） |
| Accordion | Wiki の長い項目、旅行の持ち物の分類、設定の詳細。全部読む画面には使わない | 手法ノートの章、ツールの詳細設定。数値の要約は外に出す | 文法の補足、例文の「答えを見る」、FAQ |
| Dropdown / menu / popover | 「⋯」メニュー（編集・削除）。スマホのリアクション選択はシートで | 通貨ペアの選択は Combobox（入力で絞る）、表の行の「⋯」 | 表記（ローマ字・カナ）の切替は Select、短い選択はプルダウン |
| Bento grid | ホームの要約に maybe（タイル4〜6個、重要度に差があるとき）。写真一覧には使わない | ダッシュボードに maybe（大きい損益タイル＋小さい指標）。分析は表とチャート優先 | 学習ホームに maybe。タイルの大きさは2〜3種類まで |
| FAB | 決定済みの右下の黒い＋。操作は「追加」1つ。タブごとに意味が変わるならラベル付きに。最後のカードを隠さない下余白 | Web では不要（ヘッダーの主ボタンで）。スマホ版なら「取引を記録」1つだけ | 不要（「復習を始める」の大きなボタンの方が明快） |

- **言い分けの提案**〔推論〕: 相談では「ボトムシート（ミディアム）」「下のドロワー」「右のサイドシート」「左のナビドロワー」「ポップオーバー」と、方向と高さまで言うと、HIG・Material・shadcn の用語のずれ（1-11）を避けられる。
- **list-detail の状態ルールは Web でもそのまま使える**〔推論〕: Next.js では選んだ項目の ID を URL に持たせると、幅が変わっても Android の3つの規則（狭くなったら詳細を残す、など）を自然に満たせる。OM の PC 版トーク・Wiki、KR の取引一覧、TS の単語帳に共通。
- **ダッシュボードは「操作しなくても要点が読める」を最優先**〔推論〕: HIG Charts の「重要な情報に操作を必須にしない」は KR の損益表示に直結。ホバーでしか値が出ないチャートは、スマホとキーボード利用で読めない。

### Gaps
- NN/g・W3C APG・Fluent 2・m3.material.io は到達できず、APG の accordion／dialog／menu／window splitter の具体的なキー操作は一般知識だけで ❓。
- 「有名アプリの例」の大半は一般知識で、画面は確認していない（Mobbin・Page Flows は到達不可）。
- NN/g のダッシュボード記事は本文を読めていない（検索要約のみ）。
- ベントーについて「サイトの約 67% が使う」という数字が検索要約に出たが、出典元が特定できず採用しなかった。

---

## 2. カタログに加えるべき他の強いパターン（セグメント、チップ、検索、コマンドパレット、トースト、バナー、ツールチップ・コーチマーク、ステッパー・ウィザード、カルーセル、無限スクロール対ページ送り対「もっと見る」、引っ張って更新、行のスワイプ、長押しメニュー、インライン編集、データ表、カンバン、タイムライン・フィード、カレンダー、地図＋ピンのまとめ＋ボトムシート、チャット、固定ヘッダー、空の状態、段階的開示、ヒーロー、設定画面 ほか）

### Takeaway
既存ノートで扱っていない中で、3つのアプリに効くのは「コマンドパレット（KR）」「データ表（KR）」「チャット（OM）」「カレンダー（OM・TS）」「地図＋ピンのまとめ＋場所カード（OM）」「インライン編集（OM の Wiki・リスト、KR のメモ）」「ステッパー／ウィザード（TS のレッスン）」「設定画面（3つ共通）」。一覧の続きを読ませる方法は、Baymard の 2016 年の調査で「もっと見る」ボタンが最も好評、無限スクロールは広く眺めるが1件をよく見なくなる ❓。地図は HIG が「重なったピンはまとめ（クラスタ）、拡大すると展開」「選んだものをはっきり区別」「自前の部品は地図とのコントラストを」と明記 ✅。ドラッグ操作（カンバン・並べ替え）には、WCAG 2.5.7 によりドラッグしない代わりの操作が要る ❓。生成 AI の画面は、HIG が 2025 年に新設し 2026-06-08 に「結果を直せる・戻せる」「生成中に具体的な状況を言う」を追加した ✅。

### Cited Findings

#### 2-1. Segmented control（セグメントコントロール）— 既存 → NC 1-7
- 既存で十分（iPhone では約5個まで、名詞のラベル、操作と状態を混ぜない、Material の multi-select は2〜5個でそれ以上はチップ）。
- **用語の落とし穴**〔一般知識・未確認〕: Web の ARIA では、表示する内容を切り替えるなら `tablist`、値を1つ選ぶなら `radiogroup` と、見た目が同じでも意味付けが違う。

#### 2-2. Chips / Filter pills（チップ／フィルターの丸ボタン）— 既存 → NC 4-3
- 既存で十分（Assist／Filter／Input／Suggestion の4種、iOS のスコープバーとトークン）。

#### 2-3. Search patterns（検索: すぐ検索・範囲付き検索・最近の検索）— 一部新規
- HIG Searching（2025-06-09 再編、2026-06-08 用語と推奨の更新）✅ — [HIG Searching](https://developer.apple.com/design/human-interface-guidelines/searching)
  - 検索が重要なら目立つ位置に（メモは下部ツールバーに検索欄、写真と Apple TV は専用の検索タブ）
  - アプリ内の内容は「1か所」から全部探せるのが望ましい。区画がはっきり分かれるアプリでは、その場の絞り込みとしてのローカル検索も有用（ミュージックの「ライブラリ」内の検索は今の画面のフィルターとして働く）
  - **今の検索範囲をはっきり示す**（プレースホルダー、スコープバー、タイトル。メールは常にどのメールボックスを検索中か示す）
  - **入力前に最近の検索、入力中に予測候補**を出すと、速く・少ない入力で探せる
  - **検索履歴はプライバシーに配慮**。他人に見られたくない場合があるので、出すなら消す手段を
- Android: search bar は「常に見えている検索欄」で、検索がアプリの主目的のときに推奨。展開（expanded）すると候補や絞り込み結果を出す ✅ — [Android: Search bar](https://developer.android.com/develop/ui/compose/components/search-bar)
- 検索の置き場所（タブ・ツールバー・インライン）→ NC 4-4。
- **a11y の落とし穴**〔一般知識・未確認〕: すぐ検索（入力のたびに結果が変わる）は、結果の件数を `aria-live="polite"` で知らせる。候補の一覧は combobox のパターン（矢印で移動、Enter で決定、Esc で閉じる）。日本語・タイ語の変換中（IME の未確定中）に検索を走らせない（`compositionend` を待つ）。

#### 2-4. Command palette（コマンドパレット、Cmd+K／Ctrl+K）— 新規
- 定義: キーボードで呼び出す検索窓に、画面の移動・操作・設定をまとめて打ち込んで実行する部品。Maggie Appleton は「command bar」と呼んで流行を論じた ❓ — [Maggie Appleton: Command K Bars](https://maggieappleton.com/command-bar)、[MacStories: 'Command-K Bars' as a Modern Interface Pattern](https://www.macstories.net/linked/command-k-bars-as-a-modern-interface-pattern/)
- Superhuman の設計指針: すべての操作をパレットから見つけられる「1つの家」にする。同じショートカットで開閉（トグル）。Cmd+K が文字編集の「リンク挿入」と衝突する場面では、2回押しでパレットを開く ❓ — [Superhuman: How to build a remarkable command palette](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)
- 慣習: Cmd+K（Windows・Linux は Ctrl+K）が標準で、Linear・Raycast・GitHub Primer・cmdk などが採用。Figma は Cmd+/、Slack は慣習から外れる ❓ — [CSS-Tricks](https://css-tricks.com/?p=351868)、[get-design-done spec（信頼度低）](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/components/command-palette.md)
- 操作: Esc で閉じる、矢印で移動、Enter で実行。入力に合わせて絞り込み。開いた画面に応じて候補を絞ることも ❓ — [techinterview.org](https://www.techinterview.org/post/3233475212/build-command-palette-cmd-k/)、[DEV: keyboard-first command palette](https://dev.to/therizwansaleem/building-a-keyboard-first-command-palette-in-the-frontend-56pg)
- a11y: WAI-ARIA の combobox パターン＋結果の件数を polite のライブ領域で ❓ — [get-design-done spec（信頼度低）](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/components/command-palette.md)
- 注意: まだ誰もが知る慣習ではないので、製品に合わせて意図して使う ❓ — [Outdraw Academy: Command Palette](https://outdraw-academy.gitbook.io/ux-patterns/command-palette)
- 関連する慣習: 設定は Command-,（カンマ）で開く ✅ — [HIG Settings](https://developer.apple.com/design/human-interface-guidelines/settings)
- 部品: shadcn/ui の Command（cmdk ベース）〔一般知識・未確認〕。2025-10 に、キーの表示部品 **Kbd／KbdGroup** が追加された ❓ — [shadcn/ui changelog 2025-10](https://ui.shadcn.com/docs/changelog/2025-10-new-components)
- **モバイル／デスクトップ**〔推論〕: デスクトップ専用の加速手段。タッチ端末では物理キーボードがない前提で、同じ機能をボタンや検索から必ず使えるようにする。
- **例**: Linear、Raycast、Superhuman、VS Code（Cmd+Shift+P）、GitHub ❓・〔一般知識〕。

#### 2-5. Toast / Snackbar（トースト／スナックバー）— 既存 → NC 2-8
- 既存で十分（エラーには不向き、Undo 付きは自動で消さないか長め、Fluent は「必須の操作に使わない」）。
- 追加: HIG Feedback「状態の知らせは、その項目の近く（画面の中）に組み込むと、作業を離れずに分かる」✅ — [HIG Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)
- 部品: shadcn/ui は Toast を Sonner に置き換えた〔一般知識・未確認〕。

#### 2-6. Banner / Message bar（バナー／お知らせ帯）— 既存 → NC 2-9
- 既存で十分（持続する状態に。Fluent の重大度順）。追加: HIG Feedback「アラートは重要で、できれば行動できる情報だけ。使いすぎると効果を失う」✅ — [HIG Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)

#### 2-7. Tooltip / Coach mark（ツールチップ／コーチマーク）— 既存 → NC 2-10・3-8。追加分だけ
- Android のツールチップは2種。**Plain**（アイコンボタンの要素や操作を短く説明）と **Rich**（機能の価値など詳しい説明。タイトル・リンク・ボタンを含められる）✅ — [Android: Tooltip](https://developer.android.com/develop/ui/compose/components/tooltip)
- WCAG 1.4.13（レベル AA）: ホバー・フォーカスで現れる内容は **dismissible**（ポインタやフォーカスを動かさずに消せる。Esc が典型）、**hoverable**（その内容の上にポインタを移しても消えない）、**persistent**（ホバー・フォーカスが外れる／利用者が消す／情報が無効になるまで残る）。技法に `role="tooltip"`、`:hover` と `:focus` の併用 ❓ — [W3C Understanding SC 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus)、[W3C Technique SCR39](https://www.w3.org/WAI/WCAG22/Techniques/client-side-script/SCR39)
- **落とし穴**〔推論〕: タッチ端末にホバーは無いので、ツールチップにしか無い情報を作らない（アイコンにはラベルを付ける）。

#### 2-8. Stepper / Wizard（ステッパー／ウィザード）— 新規
- **用語の落とし穴**: Apple の *Stepper* は「＋／−の2つの区画で値を増減する部品」で、値そのものは表示しない。値が大きく変わるならテキスト欄と組み合わせる。macOS では Shift＋クリックで10倍刻みなども可 ✅ — [HIG Steppers](https://developer.apple.com/design/human-interface-guidelines/steppers)。一方、Material や Web で言う *stepper* は「手順の何段目か」を示す進み具合の表示（ウィザード用）〔一般知識・未確認〕。→ 相談では「段階表示（ステップインジケーター）」と「数の増減（＋−）」を言い分ける。
- NN/g: ウィザードは「決まった順に入力させる段階的な手順で、後の段は前の入力に依存しうる」。**初心者やまれな手順（初期設定など）向け**で、他の入力方式よりクリック数（操作コスト）が増えうる ❓ — [NN/g: Wizards: Definition and Design Recommendations](https://www.nngroup.com/articles/wizards/)
- Microsoft の古い Windows ウィザード指針（Windows 7 時代のまま更新されていない）❓ — [Microsoft: Wizards（Win32 UX guide）](https://learn.microsoft.com/en-ie/Windows/Win32/uxguide/win-wizards)
- **a11y の落とし穴**〔一般知識・未確認〕: 段を移ったら新しい段の見出しにフォーカスを移し、「3段中2段目」を文字でも伝える。戻ると入力が消える作りにしない。

#### 2-9. Carousel（カルーセル）— 既存 → GL 3-2。追加分だけ
- HIG Page controls（カルーセルのドット）✅ — [HIG Page controls](https://developer.apple.com/design/human-interface-guidelines/page-controls)
  - 順番のある平らなページの移動に使う。階層や順不同の関係には使わない（サイドバーや分割ビューへ）
  - 画面の下中央に置く。**約10個を超えると数えられない** → グリッドなど好きな順に開ける形を
  - iOS ではドットをタップ（前後へ）かなぞる（スクラブ）。なぞる間はページ送りのアニメーションをしない（ちらつき・遅れ）
  - 独自の印の画像は2種類まで（例: 天気の現在地 `location.fill`）。印に色を付けない（現在ページとの区別が弱まる）
  - 背景の3型: automatic（触っている間だけ）／prominent（常に。主ナビのときだけ）／minimal（無し。なぞる操作は付けない）
- 2026 年の記事では「自動で動くカルーセルは古い」とされるが、数値の出典は示されていない ❓ — [trend timeline（信頼度低）](https://some-claude-skills-classic.pages.dev/docs/skills/design_critic/references/trend-timeline)

#### 2-10. Infinite scroll vs Pagination vs "Load more"（無限スクロール／ページ送り／「もっと見る」）— 新規
- Baymard の 2016 年の EC 調査（Smashing Magazine に転載）❓ — [Smashing Magazine 2016](https://smashingmagazine.com/2016/03/pagination-infinite-scrolling-load-more-buttons)、[Baymard: Testing Pagination Against Infinite Scrolling and 'Load More' Buttons](https://baymard.com/blog/external-load-more-vs-pagination-vs-infinite-scrolling)
  - **無限スクロール**: カテゴリ全体の広さを素早く見せられ、閲覧した商品数は最多。ただし止まるきっかけがないので「流し見」が増え、1件をよく見なくなる
  - **「もっと見る」ボタン**: 最も好評。1回押す手間で、1件ずつをより注意して見る。推奨は「1まとまりを自動で読み込み、その後に『もっと見る』」の組み合わせ（検索結果とモバイルに推奨）
  - **ページ送り**: 一覧の閲覧量が最も少なかった
  - 注意: 約10年前の調査
- 初期に読み込む件数は業種・PC/モバイルで10倍以上違う。モバイルでは15〜30件を一度に読み込む、という推奨 ❓ — [Baymard: Number of items loaded by default](https://baymard.com/blog/number-of-items-loaded-by-default)
- HIG Lists: 長いリストは関連の高い項目を出し、残りを見る手段を用意 ✅ — [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)
- NN/g にも「無限スクロールの使い時・避け時」の記事があるが本文は未読 ❓ — [NN/g: Infinite Scrolling Tips](https://www.nngroup.com/articles/infinite-scrolling-tips/)、[NN/g: Alternatives to Pagination](https://www.nngroup.com/articles/alternatives-pagination-listing-pages/)
- **落とし穴**〔一般知識・未確認〕: 無限スクロールだとフッター（会社情報・設定へのリンク）に届かない。詳細から戻ったとき位置が失われる（Safari 27 の scroll anchoring・状態保存 → NC 3-3）。読み上げ利用者には新しく足された件数を知らせる（ARIA の `feed` ロールという選択肢もある）。
- 写真の大量一覧の技術（仮想スクロール等）→ GL 6。

#### 2-11. Pull-to-refresh（引っ張って更新）— 既存 → GS P22
- 追加: Android の `PullToRefreshBox` は「内容の先頭で下へ引っ張ると更新」。`isRefreshing`（更新中か）と `onRefresh`（更新の処理）が必須 ✅ — [Android: Pull to refresh](https://developer.android.com/develop/ui/compose/components/pull-to-refresh)
- **a11y**〔一般知識・未確認〕: 引っ張る操作だけにせず、更新ボタンやメニューにも同じ操作を。

#### 2-12. Swipe actions on list rows（行のスワイプ操作）— 既存 → GS P19
- 追加: WCAG 2.5.7（ドラッグ操作）は、ドラッグで行う機能に「1回のタップ・クリックでできる代わり」を求める（例: カンバンの移動にメニュー）❓ — [W3C Understanding SC 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)。行のスワイプはドラッグの一種なので、同じ操作を「⋯」メニューや詳細画面にも置く〔推論〕。HIG も「コンテキストメニューの項目はメイン UI でも使えるように」→ NC 2-5。

#### 2-13. Context menu / Long-press（長押しのメニュー）— 既存 → NC 2-5、GS P04・P05
- 既存で十分。

#### 2-14. Inline editing（インライン編集、その場で編集）— 新規
- 定義: 画面を移らず、表示されている値をその場で編集して保存する。決まった標準は無く、各デザインシステムが個別に定義している ❓（以下すべて検索要約）
- Iterable: Tab でフォーカスでき、Enter か Space で編集モード。鉛筆アイコンだけでなく、表示状態全体をクリック可能に。フォーカスが外れたら保存（余分な保存操作を足さない）❓ — [Iterable Aurora: Inline editing](https://aurora.iterable.com/latest/patterns/inline-editing-EW5rvZvh)
- PatternFly: 鉛筆の切り替え（ツールチップ付き）と、保存・取り消しのボタン群 ❓ — [PatternFly: Inline edit](https://patternfly.org/components/inline-edit/design-guidelines)
- SaaS Frame: 利用者が「編集できる」と気付き、「いつ確定したか」が分かり、保存できなかったとき回復できること ❓ — [SaaS Frame: Inline editing](https://www.saasframe.io/patterns/inline-editing)
- Atlassian: InlineEdit は内部に form を持つので Form の中に入れ子にしない（アクセシビリティ違反・誤動作）❓ — [Atlassian Forge: Inline edit](https://developer.atlassian.com/platform/forge/ui-kit/components/inline-edit/)
- 『Designing Web Interfaces』: 見える「編集」リンクなど明示がないと、支援技術は機能を見つけにくい ❓ — [O'Reilly: In-Page Editing](https://www.safaribooksonline.com/library/view/designing-web-interfaces/9780596155353/ch01.html)
- Pega: 表の中のインライン編集はアクセシブルにするのが難しく、APG の例も現実の複雑さに足りない ❓ — [Pega: Inline editing tables](https://community.pega.com/blog/navigating-complexity-inline-editing-tables)
- 関連: Cloudscape（AWS）にもインライン編集のパターンがある ❓ — [Cloudscape: Inline edit](https://cloudscape.design/patterns/resource-management/edit/inline-edit/)
- **モバイル／デスクトップ**〔推論〕: デスクトップの表やフォームで効果大。スマホでは指の精度とキーボードで画面が隠れるため、1項目の編集シートの方が安全なことが多い。

#### 2-15. Data table（データ表: 固定ヘッダー、列の並べ替え、密度の切り替え）— 新規
- HIG Lists and tables（表の部分）✅ — [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)
  - 列見出しをクリックするとその列で並べ替え、もう一度で逆順
  - 列幅を変えられるように（切れた値を見るため）
  - 幅の広い表では行の色を交互に（行を横にたどりやすい）
  - 列見出しは名詞か短い名詞句、句読点なし
  - 階層のあるデータは表ではなくアウトライン（開閉三角付き）
- 検索要約（ブログ・デザインシステム）❓ — [SetProduct: Data table UI design 2026](https://www.setproduct.com/blog/data-table-ui-design)、[SaaS UI: data table UX patterns](https://saasui.design/blog/saas-data-table-ux-patterns)、[21st.dev: React data table components](https://21st.dev/blog/react-data-table-components)、[LogRocket: Data table design best practices](https://blog.logrocket.com/ux-design/data-table-design-best-practices/)
  - **固定ヘッダー**（縦スクロールでも列名が見える）と**先頭列の固定**（横スクロールでも行の名前が見える）
  - 並べ替え: どの列がどちら向きかを見せる。`aria-sort` と見える印。ページを送っても並べ替えを保つ
  - **密度の切り替え**: 読む用の「ゆったり」と、一度に多く見たい人の「コンパクト」を利用者の設定に。目安として運用系の表は行の高さ 32〜36px、一覧系は 48〜56px（React 向けの解説、1つの情報源）
- **a11y の落とし穴**〔一般知識・未確認〕: 見た目だけの表（div の格子）にせず `<table>`、`<th scope>`。行全体のクリックとセル内のボタンの入れ子に注意。色（赤字・緑字）だけで損益を表さず、符号（＋/−）も。

#### 2-16. Kanban board（カンバン）— 新規
- WCAG 2.5.7（ドラッグ操作、WCAG 2.2 で追加、レベル AA）の解説自体が、カンバンの例を挙げる: 列の間をドラッグで移せるタスクボードは、タップ・クリックで出るメニューからも別の列へ移せるようにする。文字入力による代替も可。キーボード操作（2.1.1）は別に評価される（タッチ端末の利用者は物理キーボードを使わないかもしれない）❓ — [W3C Understanding SC 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)、[Silktide: 2.5.7 Dragging Movements](https://silktide.com/accessibility-guide/the-wcag-standard/2-5/input-modalities/2-5-7-dragging-movements/)
- 実例の失敗: Jira（Server）で「課題をキーボードで列の間に移せない」という不具合報告 ❓ — [Atlassian Jira: JRASERVER-73377](https://jira.atlassian.com/browse/JRASERVER-73377)
- Atlassian の Pragmatic drag and drop にはアクセシビリティの指針ページがある ❓ — [Atlassian: Pragmatic drag and drop accessibility guidelines](https://atlassian.design/components/pragmatic-drag-and-drop/accessibility-guidelines/)
- 実装の勧め（二次情報）: ドラッグしない方法を先に作り、ドラッグは後から足す強化として扱う。並べ替えの結果を `aria-live` で知らせる ❓ — [ezud: Accessible drag & drop alternatives](https://ezud.com/accessible-drag-drop-alternatives/)
- 並べ替え・ドラッグ＆ドロップのジェスチャー → GS P20。
- **例**〔一般知識・未確認〕: Trello、Jira、GitHub Projects、Linear。

#### 2-17. Timeline / Feed（タイムライン／フィード）— 一部新規
- Android の正準レイアウト **Feed**: 同等の内容要素を設定可能なグリッドに並べ、大量の内容を手早く見せる。1列から複数列まで幅に合わせて変わる。ニュースや SNS に特に向く ✅ — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)
- 日付で区切るタイムライン＋固定見出し、密度の段階、日付スクロールバー → GL 2-1〜2-3。
- **a11y**〔一般知識・未確認〕: 読み込みで増え続けるフィードには ARIA の `feed` ロール（記事単位で移動）という定義がある（APG は到達不可）。

#### 2-18. Calendar views（カレンダー: 月・週・予定一覧）と日付ピッカー — 新規
- SAP Fiori（iOS・Android）は **月表示を既定**、もう1つの主な形として**週表示**。Android 版には、取っ手を下にスワイプして週 ↔ 月を行き来する「展開できる表示」がある ❓ — [SAP Fiori for iOS: Calendar](https://www.sap.com/design-system/fiori-design-ios/v25-11/components/calendar/usage)、[SAP Fiori for Android: Calendar](https://www.sap.com/design-system/fiori-design-android/v26-1/components/calendar/usage)
- Canonical（Ubuntu、2013 年＝古い）: 月表示の下に予定一覧（agenda）。左右スワイプで日を移り、上スクロールで月が1週間の行に縮んで予定の場所が広がる。月表示は「予定を詰め込む場」ではなく「日を選ぶ道具」とし、予定は週表示で見せる ❓ — [Ubuntu: Solving multiple calendar views](https://ubuntu.com/blog/solving-multiple-calendar-views)、[Ubuntu: Calendar key journeys](https://ubuntu.com/blog/app-patterns-applied-calendar-key-journeys)、[Ubuntu: Calendar app visuals](https://ubuntu.com/blog/calendar-app-visuals)
- モバイルのカレンダーで最も難しいのは情報の密度 ❓ — [Smashing Magazine 2015: Redesigning a calendar for Android](https://www.smashingmagazine.com/2015/07/redesigning-a-calendar-experience-for-android/)
- HIG の日付ピッカー（iOS・iPadOS）は4つの表示形式 ✅ — [HIG Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers)
  - **Compact**（値を表示するボタン → 押すとモーダルでカレンダーと時刻）＝場所が少ないとき
  - **Inline**（時刻だけならホイール、日付と時刻ならカレンダーを画面に埋め込む）
  - **Wheels**（回るホイール。キーボード入力も可）
  - **Automatic**（システムが選ぶ）
  - 表示される値と順番は端末の言語・地域で変わる
- Android の日付ピッカーは Docked／Modal／Modal input と、期間を選ぶ `DateRangePicker` ✅ — [Android: Date pickers](https://developer.android.com/develop/ui/compose/components/datepickers)
- 写真カレンダー・ヒートマップ → GL 2-5。
- **a11y の落とし穴**〔一般知識・未確認〕: 月の格子は `grid` として矢印キーで日を移動、各日のラベルに「12月10日 水曜日 予定2件」のように読み上げ文を。予定の有無を色の点だけで表さない。
- **例**〔一般知識・未確認〕: Google カレンダー（予定リスト・日・3日・週・月）、Apple のカレンダー、Fantastical（自然文で入力）。

#### 2-19. Map with clustered pins + bottom sheet（地図＋ピンのまとめ＋ボトムシート）— 新規
- HIG Maps ✅ — [HIG Maps](https://developer.apple.com/design/human-interface-guidelines/maps)（2022-09-23 統合、2024-12-18 場所カードを追加）
  - 地図は操作できるように（拡大・移動など）。地図を覆う操作できない要素は期待を裏切る
  - 強調の型: **default**（彩度の高い標準）／**muted**（彩度を落とす。情報の多い自前の内容を目立たせたいとき）
  - 探しやすく: 検索＋カテゴリでの絞り込み
  - **選んだものをはっきり**（輪郭と色の変化）
  - **重なったピンはまとめる（クラスタ）**。1つのピンで近くの複数地点を表し、拡大すると順に個々の地点に分かれる
  - 自前のピン（annotation）はアプリの見た目に合わせてよい。色や中のアイコン・文字（2〜3文字まで）を変えられる
  - 自前のボタンと地図のコントラストを（細い縁取り・薄い影・合成モード）
  - Apple のロゴと法的リンクを常には隠さない（左右 7pt、上下 10pt の余白）。下から出る自前のカードがあるなら、カードの一番低い停止位置の 10pt 上に
  - 場所カード（シート型・吹き出し型など）→ 本ノート 1-12
  - 屋内地図: 拡大率に応じて詳細を増やす。会場の外へ行き過ぎないようスクロールを制限
- Airbnb の Android アプリは 2013 年ごろ独自のピン画像とクラスタを導入。クラスタは重なるピンを「何件か」を示す1つのピンにまとめ、同時に描くピンを減らして速くする ❓ — [Google Maps Platform blog 2013](https://mapsplatform.googleblog.com/2013/05/map-of-week-airbnb-for-android.html)
- 目安: 数十件を超えるとクラスタが必要、数百件では個別ピンは読めず遅い ❓ — [VP0: custom marker cluster UI](https://vp0.com/blogs/google-maps-custom-marker-cluster-ui-mobile)（ベンダー記事）
- 宿泊検索では正確な位置が関連性の判断に重要（地図と一覧を並べる根拠）❓ — [Baymard: Accommodations split view](https://baymard.com/blog/accommodations-split-view)。Airbnb は浮いた「地図に切り替え」ボタンを試験した（リークされた A/B テスト1件）❓ — [GoodUI](https://www.goodui.org/leaks/airbnb-discovers-a-better-way-to-let-customers-explore-listings/)
- **a11y の落とし穴**〔一般知識・未確認〕: 地図は支援技術で使いにくいので、同じ地点を必ず**リストでも**見られるように（地図／リストの切り替え）。ピンにはアクセシブルネーム（場所名・件数）。
- **例**: Apple マップ（HIG）✅、Google マップ、Airbnb、食べログ〔一般知識・未確認〕。

#### 2-20. Chat UI（チャット: 吹き出し・まとめ・既読・リアクション・返信の引用・入力中の表示）— 新規（すべて検索要約 ❓）
- **まとめ表示（grouping）**: 続けて送ったメッセージは1件ずつ独立させず重ねてまとめる。自分と相手で吹き出しの色や「しっぽ」を変えると、名前を読まなくても誰か分かる。グループでは吹き出し全体ではなく名前に色を ❓ — [CometChat: Chat app design best practices](https://www.cometchat.com/blog/chat-app-design-best-practices)、[UXPin: Chat UI design 2026](https://www.uxpin.com/studio/blog/chat-user-interface-design/)
- **入力中の表示（typing indicator）**: アニメーションだけでなく「〇〇さんが入力中」の文も。表示し続けず時間切れで消す ❓ — [Tabler: Chat](https://docs.tabler.io/ui/components/chat)、[Salesforce Lightning: Messaging UI](https://lightningdesignsystem.com/guidelines/messaging-ui/message-entries)
- **既読・入力中はプライバシー**: どちらも全員がオフにできるように。消えない入力中表示や望まない既読は信頼を損なう ❓ — [SaaS UI: chat messaging UX patterns](https://www.saasui.design/blog/saas-chat-messaging-ux-patterns)
- **返信の引用（reply／quote）**: メッセージのメニューから「返信」で、特定のメッセージに文脈付きで応える ❓ — [CometChat UI Kit: Core features](https://www.cometchat.com/docs/ui-kit/react/core-features)
- **AI チャット**: 文字を届いた順に流し（ストリーミング）、長い回答には「生成を止める」を ❓ — [UXPin](https://www.uxpin.com/studio/blog/chat-user-interface-design/)
- 生成 AI 全般の HIG（2025-06-09 新設、2026-06-08 更新）✅ — [HIG Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
  - どこで AI を使っているか知らせる。人が書いたと誤解させない
  - **生成結果を直す・戻すのを簡単に**（Edit・Undo・Retry・Adjust を結果の近くに）、直したことが反映されたと伝える（2026-06-08 追加）
  - **生成中は具体的に**（「処理中…」ではなく「材料の代わりを探しています」）（2026-06-08 追加）
  - 出力への感想（フィードバック）を送れるように
- **a11y の落とし穴**〔一般知識・未確認〕: 新着は `role="log"`（または polite のライブ領域）で知らせるが、自分の送信や大量の履歴読み込みで読み上げが洪水にならないように。リアクションは絵文字だけでなく「❤️ 2人」のような読み上げ名を。長押しでしか出ない操作（返信・リアクション）は「⋯」ボタンでも出す。
- **例**〔一般知識・未確認〕: LINE、iMessage、WhatsApp、Slack（スレッド返信）、Messenger。

#### 2-21. Sticky header / Collapsing large title（固定ヘッダー／縮む大きなタイトル）— 既存 → NC 1-2・3-3
- 追加: Material の top app bar は `scrollBehavior` でスクロールに応じて縮む・隠れる（Medium・Large 型）✅ — [Android: App bars](https://developer.android.com/develop/ui/compose/components/app-bars)

#### 2-22. Empty state（空の状態）— 既存 → NC 3-6
- 追加: shadcn/ui は 2025-10 に空の状態専用の **Empty** 部品を追加（データの無いリスト・表・ページ向け）❓ — [shadcn/ui changelog 2025-10](https://ui.shadcn.com/docs/changelog/2025-10-new-components)
- 追加: HIG Loading「読み込みが終わるまで何も出さないと、内容の無さを不具合と受け取られる。できるだけ早く何か（仮の文字・図・アニメーション）を出し、届いた順に置き換える」✅ — [HIG Loading](https://developer.apple.com/design/human-interface-guidelines/loading)（2025-06-09 更新）。スケルトン等 → GL 5。

#### 2-23. Progressive disclosure（段階的開示）— 既存 → NC 3-5
- 追加: HIG Disclosure controls（本ノート 1-13）✅。

#### 2-24. Hero header（ヒーロー）— 既存 → GL 3-1
- 既存で十分。

#### 2-25. Settings screens（設定画面）— 新規
- HIG Settings ✅ — [HIG Settings](https://developer.apple.com/design/human-interface-guidelines/settings)（最終更新 2024-06-10）
  - 最も多くの人に最善になる**既定値**を。設定しなくても始められるように
  - **設定の数を減らす**（多すぎると近寄りにくく、探しにくい）
  - 期待どおりの開き方（物理キーボードでは Command-,）
  - 自動で分かること（ダークモード中か、つながった機器）を設定で聞かない
  - **システム全体の設定（アクセシビリティ、スクロールの挙動、認証方法など）を自前で重複させない**（他アプリにも効くと誤解させる）
  - 自前の設定画面には「一般的で、めったに変えない」ものだけ
  - **作業に固有の選択（表示の出し入れ、並べ替え、絞り込み）は、その画面の中で**変えられるように（設定画面に置くと文脈から切り離され、結果も見えない）
  - macOS: 設定ウインドウのペイン切り替え、最後のペインを復元（本ノート 1-2）
- iOS の設定アプリはリストの階層で選ばせる ✅ — [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)
- **a11y の落とし穴**〔一般知識・未確認〕: トグル（スイッチ）は `role="switch"` と状態の読み上げ。ラベルを押してもトグルが切り替わるように（当たり判定を行全体に）。

#### 2-26. Badge（バッジ）— 新規（簡単に）
- Android: 他の部品の上に小さく状態や数を出す。用途は通知数、未読メッセージ、作業の状態（完了・進行中・失敗）、カートの数、新着 ✅ — [Android: Badges](https://developer.android.com/develop/ui/compose/components/badges)
- HIG: タブバーのバッジは重要な情報だけ → NC 1-1。
- **a11y**〔一般知識・未確認〕: 数字だけ読ませず「未読 3 件」とアイコンのラベルに含める。

#### 2-27. Progress indicator / Spinner（進み具合の表示）— 新規（簡単に）
- Android: **Determinate**（どれだけ進んだか正確に）と **Indeterminate**（進み具合に関係なく動き続ける）。用途は読み込み・アップロード・長い処理 ✅ — [Android: Progress indicators](https://developer.android.com/develop/ui/compose/components/progress)
- HIG Loading: 長さが分かるなら determinate。長くかかるなら、待つ間に見るもの（ヒント・新機能）を ✅ — [HIG Loading](https://developer.apple.com/design/human-interface-guidelines/loading)
- shadcn/ui は 2025-10 に **Spinner** を追加（単独でもボタンの中でも）❓ — [shadcn/ui changelog 2025-10](https://ui.shadcn.com/docs/changelog/2025-10-new-components)

### Inferences

**3つのアプリへの応用（1行ずつ）**〔推論〕

| パターン | OM（OUR MEMORY） | KR（KR EDGE） | TS（タイスタ） |
|---|---|---|---|
| Segmented control | 思い出の「すべて／写真／動画」、カレンダーの「月／週／予定」 | チャートの期間（1日・1週・1月）、表の「ゆったり／コンパクト」 | 「ひらく／きく／話す」の練習モード切替 |
| Chips / filter pills | マップの絞り込み（行った／行きたい）、リストの分類 | 通貨ペア・戦略・勝ち負けでの絞り込み（複数選択） | 単語の品詞・レベル・タグ |
| Search（すぐ・範囲・最近） | 写真・会話・Wiki を1か所で。最近の検索は2人の端末で見られるので消せるように（HIG のプライバシー指摘） | 取引・メモの全文検索。範囲（期間・口座）を常に表示 | 単語を日本語・タイ文字・ローマ字のどれでも。IME 確定を待ってから検索 |
| Command palette | 不要（スマホ主体） | **強く推奨**（デスクトップ端末）。Ctrl+K で「通貨ペアへ移動」「ツールを開く」「取引を記録」。同じ機能はボタンでも | PC で「単語を探す・レッスンへ」程度の maybe |
| Toast / snackbar | 「ゴミ箱に入れました［元に戻す］」。エラーには使わない | 保存完了など。約定や損失に関わる重要通知には使わずバナーかダイアログ | 「今日の復習が終わりました」 |
| Banner | オフライン・保存先の容量・同期中 | 「データ取得が止まっています」「API 期限切れ」を画面上部に持続表示 | 「オフライン: 音声は保存済みの分だけ再生できます」 |
| Tooltip / coach mark | スマホでは使わない。PC のアイコンボタンの説明だけ | 列見出しや指標の定義（例: プロフィットファクターとは）。Esc で消える・上に乗っても消えない | 声調記号の意味を初回だけ控えめに |
| Stepper / wizard | 初回設定（相手との接続・保存先）だけ段階式。＋−の Stepper は旅行の人数などに | 口座の初期登録、データ取り込みの手順 | レッスン本体が段階式（説明 → 例 → 練習 → まとめ）。段の表示と「戻っても消えない」 |
| Carousel | 「流れる写真」は GL の判断どおり手動送り優先。ドットは10個まで | 不要（数値を隠す） | 例文や発音のカードを手で送る。10枚を超えるならグリッドへ |
| Infinite / pagination / load more | 写真は仮想スクロールの連続（GL）。トークの過去分は上方向の自動読み込み | 取引履歴は**ページ送りか件数指定**（位置が再現でき、集計と照合しやすい） | 単語一覧は「もっと見る」（覚えた数が区切りで分かる） |
| Pull-to-refresh | トークと思い出の更新に。ボタンでも更新できるように | Web では不要（自動更新＋更新ボタン） | 不要に近い（データはほぼ手元） |
| Swipe actions | トーク一覧の「既読にする／ピン留め」。同じ操作を「⋯」にも | スマホの取引一覧で「メモ／削除」。デスクトップは行のボタン | 単語の「覚えた／もう一度」を左右スワイプ＋ボタン併記 |
| Context menu / long-press | メッセージ長押しで返信・リアクション・コピー（「⋯」でも出す） | 右クリックメニュー（行・チャート） | 単語の長押しで「単語帳に追加」 |
| Inline editing | Wiki・リスト・旅行の項目をその場で直す（スマホは1項目のシートで） | 取引のメモ・タグを表の中で直す。保存の確定を見せ、失敗時に戻せる | 自分用メモ・覚え方のヒントを単語の詳細で |
| Data table | 不要（リストで足りる） | **中心のパターン**。固定ヘッダー、先頭列固定、列の並べ替え（`aria-sort`）、列幅変更、密度切替、損益は色＋符号 | 不要（単語の比較表を作るなら簡易版） |
| Kanban | 旅行の準備（やること／済み）に maybe。移動は「⋯ → 移動先」でも | 取引のアイデアを「監視中／エントリー済み／決済済み」で管理するなら maybe | 不要 |
| Timeline / feed | タイムライン機能そのもの。日付の固定見出し（GL 2） | 取引の時系列ログ（約定・メモ・スクリーンショット） | 学習の記録 |
| Calendar views | 月表示＋下に予定一覧（agenda）が基本。上スクロールで月を1週に縮める。思い出は点ではなく写真のサムネ | 経済指標カレンダー（予定一覧が主、週表示）。月表示は損益のヒートマップに | 復習の予定・連続日数のヒートマップ |
| Map + clusters + sheet | マップ機能そのもの。ピンのまとめ、選んだピンの強調、場所カードはボトムシート、地図／リストの切り替え。位置情報の扱いは慎重に | 不要 | 不要 |
| Chat UI | トーク機能そのもの。連続のまとめ、左右の色、返信の引用、リアクション、既読と入力中は2人とも任意で切れるように | AI 分析チャットを作るなら HIG 生成 AI（直す・やり直す、具体的な進行表示） | AI 会話練習を作るなら同上＋音声の再生ボタン |
| Sticky / collapsing header | 各タブの大きなタイトルが縮む（NC の判断どおり） | 表の固定ヘッダー、ツールのヘッダーは常に小さく | レッスン一覧の大きなタイトル |
| Empty state | 「まだ思い出がありません」＋最初の1枚への導線。読み込み中に「0件」を出さない | 「取引がありません」＋取り込みの導線 | 「今日の復習はありません」＋新しいレッスンへ |
| Settings screens | 項目を少なく。言語・通知・保存先・2人の接続。文字サイズなど OS の設定を重複させない | 口座・データ元・表示単位。表の密度や列の表示はその画面の中で | 表記（ローマ字・カナ）、1日の目標、音声の速さ。復習画面の表示切替は画面内で |
| Badge | トークの未読、カレンダーの今日の予定 | アラートの件数 | 復習の残り枚数 |
| Progress / spinner | アップロードは determinate（何枚中何枚） | データ取得・計算 | レッスンの進み具合バー、音声の読み込み |

- **KR EDGE の中核は「データ表＋ダッシュボード＋コマンドパレット＋list-detail」**〔推論〕: デスクトップ端末として、マウスを使わずに移動・記録できるコマンドパレットと、並べ替え・固定ヘッダー・密度切替のある表が最も効く。
- **OUR MEMORY の新機能はほぼ名前のあるパターンに対応**〔推論〕: トーク＝Chat UI、カレンダー＝月＋予定一覧、マップ＝クラスタ＋場所カードのシート、Wiki・リスト＝list-detail＋インライン編集、旅行＝カンバン（maybe）＋アコーディオン。
- **タイスタの中核は「ウィザード型のレッスン＋カード（SRS）＋小さな学習ダッシュボード」**〔推論〕。

### Gaps
- Baymard と NN/g の無限スクロール記事は本文未読（Baymard の調査は 2016 年で古い）。
- チャット UI の根拠はベンダー（CometChat・UXPin など）の記事が中心で、利用者調査の一次資料は見つからなかった。LINE・iMessage の具体的な仕様（まとめる間隔、既読の出し方）は未調査。
- カレンダーの根拠は SAP Fiori と 2013〜2015 年の記事で、Google カレンダー・Apple カレンダーの現行の公式な解説は見つからなかった（未調査）。
- W3C APG（combobox・grid・feed・tooltip・window splitter など）の本文は到達できず、a11y の具体は一般知識のみ。
- 「Mobbin でのパターンごとの実例」は到達できず未調査。

---

## 3. 2025〜2026 年に流行しているもの・古く見えるもの（ベントー、グラスモーフィズム／Liquid Glass、Material 3 Expressive など）と、それが持ち込む問題

### Takeaway
2025〜2026 年の大きな流れは「Liquid Glass（Apple、2025-06 発表）」と「Material 3 Expressive（Google、2025-05 発表）」の2つ。Liquid Glass は読みやすさの批判を受け、iOS 26.1（2025-10）で「クリア／ティント（色付き）」の選択が追加され ❓、iOS 27 ではさらに強さを選べるようになったと報じられた（→ NC 5-1）❓。M3 Expressive は Google 自身の研究で「好み・見た目の評価が大きく上がる」とするが、「落ち着いた控えめな版を好む強い少数派がいる」とも明記している ✅。ベントーはピーク説があり、コマンドパレットは SaaS で広がり中、ニューモーフィズム・自動カルーセル・デスクトップのハンバーガーは古く見える、とする記事が多い ❓（多くはブログで根拠は弱い）。

### Cited Findings

#### 3-1. Liquid Glass（iOS 26〜）— 基本 → NC 5-1・5-2・5-3。追加分だけ
- HIG の Tab bars は 2025-07-28 に Liquid Glass の指針を追加、2025-12-16 に更新、2026-06-08 に用語と図版を更新 ✅ — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- NN/g「Liquid Glass Is Cracked, and Usability Suffers in iOS 26」: 何かの上に何かを重ねると見えにくくなる（最も古いユーザビリティの知見の1つ）。内容を主役にするはずが内容を覆っている。確立した慣習を、必ずしも良くない新しい形で置き換えている（例: App Store のタブバー）❓ — [NN/g](https://www.nngroup.com/articles/liquid-glass/)、[OSnews による紹介](https://www.osnews.com/story/143522/liquid-glass-is-cracked-and-usability-suffers-in-ios-26/)
- ほかの評価は割れる: Heise「要素が透けると読みやすさが落ちる」、Fast Company が引用した人間工学の研究者 Charles Mauro「iOS 26 の最大の人間工学上の問題」、Engadget は好意的、UX Planet の筆者は数日で慣れたと書く ❓ — [Heise](https://heise.de/-10439829)、[Fast Company（転載）](https://fastcompanyme.com/?p=41660)、[Engadget: iOS 26 preview](https://www.engadget.com/mobile/smartphones/ios-26-preview-liquid-glass-is-more-than-just-a-visual-refresh-172155733.html)、[UX Planet: iOS 26 beyond Liquid Glass](https://uxplanet.org/ios-26-beyond-liquid-glass-f1e41306a57b)
- **iOS 26.1（2025-10、beta 4 で初登場）**: 設定 ＞ 画面表示と明るさ ＞ Liquid Glass に「**クリア**（既定）／**ティント**」の2択。ティントは不透明度とコントラストを上げる。OS 全体（アプリ・ロック画面の通知）に効くが、Liquid Glass を完全には消さない。Apple はベータ利用者の要望に応えたと説明 ❓ — [MacRumors 2025-10-20](https://www.macrumors.com/2025/10/20/ios-26-1-transparency-option-liquid-glass/)、[TechCrunch 2025-10-20](https://techcrunch.com/2025/10/20/apple-will-let-users-roll-back-the-liquid-glass-look-with-new-tinted-option)、[9to5Mac 2025-10-20](https://9to5mac.com/2025/10/20/ios-26-1-beta-4-adds-new-setting-to-tone-down-liquid-glass-transparency/)、[Daring Fireball](https://daringfireball.net/linked/2025/10/21/ios-26-1-beta-4-liquid-glass-tinted-option)
- Apple は 2025-11 に Liquid Glass のデザインギャラリーを公開 ❓ — [MacRumors 2025-11-06](https://www.macrumors.com/2025/11/06/apple-liquid-glass-design-gallery/)
- iOS 27（WWDC 2026）でスライダーで強さを選べるようになったとの報道 → NC 5-1 ❓。
- Web では `prefers-reduced-transparency` が Safari 未対応で、iOS の「透明度を下げる」や「ティント」を Web から検知できない → NC 5-3 ✅（BCD による）。

#### 3-2. Material 3 Expressive（2025-05〜）— 基本 → NC 5-4。追加分だけ
- Android 公式（Wear OS の解説ページ）✅ — [Android: Benefits of expressive design](https://developer.android.com/design/ui/wear/guides/get-started/benefits)
  - 「Google のデザインシステムで最も研究された更新」。2022 年から3年間、**数十の研究、数百のデザイン、世界の数万人の参加者**
  - 方法: 視線計測、アンケートとフォーカスグループ、実験、ユーザビリティ
  - 部品ごとに研究: 待ち時間が短く感じる進み具合の表示、ボタンをどこまで大きくできるか（タップ時間の改善）、新しい floating toolbar
  - タップ領域の大きさや色のコントラストなど、多くの点で既存の基準を上回るようにした
  - 表現的なデザインは特に **18〜24 歳**に好まれる
  - 表現的な案は基準案より、好み（約 100% 増）と見た目の評価（最大 170% 増）で上回った
  - ただし「**落ち着いた控えめな版を好む強い少数派**がいた。必ず利用者の必要から始めよ」「見た目の装飾のために中核の機能を損なうな」
- Google 自身の発表では「46 の研究、1万8千人超」「重要な要素を最大4倍速く見つけた」「高齢の利用者も若い人と同じ速さで見つけた」❓ — [Google Design: Better, easier, emotional UX](https://design.google/library/expressive-material-design-google-research)。別の Google Research 論文は「48 人・10 アプリで、正しい要素への注視が 33% 速く、課題の完了が 20% 速い」❓ — [Google Research: Usability Hasn't Peaked](https://research.google/pubs/usability-hasnt-peaked-exploring-how-expressive-design-overcomes-the-usability-plateau/)
- **数字の食い違い**: Android 公式は「数十の研究・数万人」とぼかし、Google Design は「46・1万8千人超」、論文は「48 人」。測った指標も条件も別。どれも Google 自身の結果で、独立した追試は見つからなかった ❓。

#### 3-3. Bento grid（ベントー）
- 「すでにピーク」とする専門家の声を紹介する記事 ❓ — [WebDesignerDepot](https://webdesignerdepot.com/what-is-the-bento-ui-trend-and-how-can-you-get-started)。問題点 → 本ノート 1-15。

#### 3-4. Glassmorphism・Neumorphism・Hamburger・Carousel（古く見えるか）
- ニューモーフィズム（柔らかく浮き出たボタン）は 2020 年の流行で今は古いとする記事。一方「コントラストが強く状態がはっきりした、集中用の画面なら合う」とする 2026 年の記事も ❓ — [Design Shack](https://designshack.net/articles/graphics/5-web-design-trends-were-already-over)、[daisyUI: 18 UI design trends for 2026](https://trends.daisyui.com/ui-design-trends-2026/)
- グラスモーフィズムは評価が割れる。「読みやすさとコントラストを改善して復活」とする記事と、「勢いを失いつつある」とする設計者調査の紹介がある ❓ — [daisyUI 2026](https://trends.daisyui.com/ui-design-trends-2026/)、[Lyssna: UX design trends](https://www.lyssna.com/blog/ux-design-trends-for-2024/)、[LogRocket: Do UX design trends even matter?](https://blog.logrocket.com/ux-design/flat-brutalist-glassy-do-ux-design-trends-even-matter)
- デスクトップのハンバーガー、自動カルーセルは「古い」とする記事 ❓（数値の出典なし）— [trend timeline（信頼度低）](https://some-claude-skills-classic.pages.dev/docs/skills/design_critic/references/trend-timeline)、[zenn: 10 Outdated UX/UI Trends](https://zenn.dev/uxuidesignblog/articles/2a95d353977852)

#### 3-5. 広がっているもの
- **コマンドパレット**: 「Cmd+K は新しいハンバーガーメニュー（SaaS で広がっている）」という記事 ❓ — [DEV: CMD+K is the new hamburger menu](https://dev.to/thekitbase/cmdk-is-the-new-hamburger-menu-why-command-palettes-are-taking-over-saas-81d)
- **生成 AI の画面**: HIG が 2025-06-09 に「Generative AI」ページを新設、2026-06-08 に「結果を直す・戻す」「生成中の具体的な知らせ」を追加 ✅ — [HIG Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- **shadcn/ui の拡充**: 2025-10 に Spinner・Kbd・Button Group・Input Group・Field・Item・Empty の7部品。Radix だけでなく Base UI・React Aria とも組み合わせられると説明 ❓ — [shadcn/ui changelog 2025-10](https://ui.shadcn.com/docs/changelog/2025-10-new-components)。変更履歴には「2025-07 universal registry」「2026-03 luma」「2026-03 CLI v4」の項目名も見えた（中身は未確認）❓ — [shadcn/ui changelog 2026-03 luma](https://ui.shadcn.com/docs/changelog/2026-03-luma)

### Inferences
- **流行が持ち込む問題の共通点**〔推論〕: (1) 透明・重ねる表現（Liquid Glass、グラスモーフィズム）は読みやすさを落とし、Apple 自身が 26.1 で「ティント」を、27 で強さの調整を足して後退した。(2) 表現的な形と動き（M3 Expressive）は若い層に好まれる一方、落ち着きを好む少数派がはっきりいる。(3) ベントーは画面幅ごとに作り直しが要り、HTML の順と見た目の順がずれやすい。(4) 流行は OS の更新で古くなる（iOS の見た目を Web でまねると、次の iOS で浮く）。
- **OM**: 決定済みの「白い面＋浮いたカプセルのタブバー＋黒いボタン」は、ガラスを強く使わなければ流行の寿命に左右されにくい。タブバーを半透明にするなら「ティント」相当（十分に不透明）を既定に。M3 Expressive の「落ち着いた版を好む少数派」は、「派手な動きは使わない」という決定の裏付けになる。
- **KR**: データの多い画面に透明効果は不向き（数字の読みやすさが最優先）。流行に合わせるべきはコマンドパレットと密度切替のある表で、見た目の流行は追わない方がよい。
- **TS**: 学習アプリは「楽しさ」が続ける力になるので、M3 Expressive 的な弾む表現（正解時の動きなど）は一部なら合う。ただし `prefers-reduced-motion` で止める。

### Gaps
- NN/g の Liquid Glass 記事の本文は未読（検索要約のみ）。iOS 27 の Liquid Glass の変更の Apple 一次資料は未取得（NC と同じ）。
- 「2026 年に古いもの」についての信頼できる調査（利用者テスト）は見つからなかった。ブログの意見が中心。
- Material 3 Expressive の m3.material.io の本文（navigation bar・FAB menu・toolbar の正式な使い分け）は到達不可。

---

## 4. 後で使うパターン集・参考資料

### Takeaway
一次資料として「確実に読める」のは Apple HIG（JSON で本文取得可、各ページに変更履歴の日付がある）と Android の Compose・canonical layouts の文書 ✅。実例のギャラリーは Mobbin（実在アプリの画面・フロー）、Page Flows（フローの録画）、UI-Patterns.com（パターン解説）、考え方の本として Refactoring UI ❓。部品の実装と a11y の基準は W3C ARIA APG と WCAG の Understanding 文書、実装の部品は shadcn/ui＋Radix ❓（このセッションでは本文に到達できず）。

### Cited Findings
- **Apple HIG** ✅: 本ノートで読んだページ — Maps（2024-12-18）、Settings（2024-06-10）、Steppers、Page controls、Disclosure controls、Lists and tables（2023-06-21）、Charts（2022-09-23）、Pickers（2023-06-05）、Searching（2026-06-08）、Tab bars（2026-06-08）、Sheets（2026-03-24）、Generative AI（2026-06-08）、Loading（2025-06-09）、Feedback — [HIG トップ](https://developer.apple.com/design/human-interface-guidelines/)。本文は `https://developer.apple.com/tutorials/data/design/human-interface-guidelines/<ページ名>.json` で取得できた。日本語版もある（→ NC）。
- **Android／Material 3** ✅: Compose のコンポーネント文書（app bars、menu、tooltip、badges、progress、date pickers、search bar、pull to refresh など）は Material のページへのリンクを含み、`.md.txt` で本文を取れる — [Android: Compose components](https://developer.android.com/develop/ui/compose/components)。canonical layouts は「Material の指針から派生」と明記 — [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)。m3.material.io 本体は到達不可。
- **Mobbin** ❓: 実在のアプリから画面・UI 要素・フローを検索できる。ある紹介では「1,100 超のアプリの 60 万超の画面・フロー・パターン」。料金の記載は情報源で食い違う。用語集（例: Command Palette）もある — [Mobbin](https://mobbin.com/)、[coolcuration: Mobbin vs alternatives](https://coolcuration.com/cool/services-mobbin-vs-alternatives)、[Mobbin glossary: Command palette](https://mobbin.com/glossary/command-palette)
- **Page Flows** ❓: 利用者の流れ（フロー）の録画に特化。「旧 Screenlane」「2024 年に Screenlane と Page Collective が統合」という二次情報（要確認）— [SaaSHub: Page Flows vs Refactoring UI](https://www.saashub.com/compare-page-flows-vs-refactoring-ui)、[Product Hunt: Page Flows alternatives](https://www.producthunt.com/products/page-flows/alternatives)
- **UI-Patterns.com** ❓: Web・iOS・Android・Mac 向けのデザインパターンを手で集めたコレクション — [DesignerUp: best collections of real UX design patterns](https://designerup.co/blog/the-best-collections-of-real-ux-design-patterns/)。**食い違い**: この紹介記事の要約は作者を「Phillippe Hong」としたが、調査者の一般知識では運営者は Anders Toxboe。要約の取り違えの可能性が高く、未確認。
- **Refactoring UI** ❓: Adam Wathan と Steve Schoger の本。デザインの素養が無い開発者向けに、見栄えを良くする具体的な手法を説く（パターン集ではなく考え方の本）— [SaaSHub](https://www.saashub.com/compare-page-flows-vs-refactoring-ui)
- **NN/g** ❓: 本ノートで参照したが本文は読めなかった記事 — Liquid Glass、Dashboards、Accordions、Wizards、Infinite scrolling。
- **Baymard Institute** ❓: EC の大規模なユーザビリティ調査（一覧の読み込み、宿泊検索の地図など）— [Baymard](https://baymard.com/blog/external-load-more-vs-pagination-vs-infinite-scrolling)
- **W3C（WCAG Understanding、APG）** ❓: 1.4.13（ホバー・フォーカスの内容）、2.5.7（ドラッグ）を参照 — [W3C WCAG 2.2 Understanding](https://www.w3.org/WAI/WCAG22/Understanding/)。APG のパターン一覧（Accordion、Alert、Alert Dialog、Breadcrumb、Button、Carousel、Checkbox、Combobox、Dialog、Disclosure、Feed、Grid、Landmarks、Link、Listbox、Menu・Menubar、Menu Button、Meter、Radio Group、Slider、Spinbutton、Switch、Table、Tabs、Toolbar、Tooltip、Tree View、Treegrid、Window Splitter）は〔一般知識・未確認〕（www.w3.org に到達できず）。
- **shadcn/ui** ❓: 部品をパッケージではなくコピーして使う方式。Radix・Base UI・React Aria と組み合わせられる（2025-10 の説明）— [shadcn/ui changelog 2025-10](https://ui.shadcn.com/docs/changelog/2025-10-new-components)
- **個別パターンで役立ったデザインシステム** ❓: Cloudscape（インライン編集）、PatternFly（インライン編集）、Atlassian（インライン編集、ドラッグ＆ドロップの a11y）、SAP Fiori（カレンダー）、Salesforce Lightning（メッセージ UI）、Iterable Aurora（インライン編集）— 各節のリンク参照。
- **作業環境のスキル**（スキル一覧で確認）: `dashboard-design`、`financial-ui-patterns`、`financial-ui-styles`、`dataviz`、`lightweight-charts`、`ui-ux-pro-max`、`ux-designer`、`ui-styling`（shadcn/ui＋Tailwind）、`design-review`。

### Inferences
- **使い分けの提案**〔推論〕:
  - 「規則・数値・a11y」を確かめる → Apple HIG（日付付きで最新を追える）、Android の文書、WCAG Understanding、APG。
  - 「実在アプリでどう見えるか」を集める → Mobbin（画面）、Page Flows（流れ）。ただし CLAUDE.md の約束どおり、ほかのサービスの名前・文言・画像は使わず「なぜ使いやすいか」だけを持ち帰る。
  - 「パターンの名前と解説」 → UI-Patterns.com、本カタログ。
  - 「見た目を整える手法」 → Refactoring UI。
  - 「部品の実装と a11y の既定」 → shadcn/ui＋Radix（KR の Next.js、OM・TS の Web 実装）。
- **アプリ別**: OM はカップル・メッセージ・写真のアプリ群を Mobbin で、HIG（タブバー・シート・地図）を基準に。KR は環境内の `financial-ui-patterns`・`dashboard-design` スキル＋データ表のデザインシステム（Cloudscape・PatternFly）を基準に。TS は語学・学習アプリの流れを Page Flows で、ウィザードとカードの a11y は APG で。

### Gaps
- Mobbin・Page Flows・UI-Patterns.com・Refactoring UI・Radix・Fluent 2 の公式ページは到達できず、規模・料金・作者などは検索要約だけ（一部食い違いあり）。
- Fluent 2 の部品一覧、Carbon（IBM）・Polaris（Shopify）・GOV.UK Design System など他の主要デザインシステムは未調査。
- 本文を読むには、セッションのネットワーク設定で nngroup.com、w3.org、ui.shadcn.com、m3.material.io、fluent2.microsoft.design、mobbin.com、baymard.com、ui-patterns.com、smashingmagazine.com、radix-ui.com の許可が必要。
