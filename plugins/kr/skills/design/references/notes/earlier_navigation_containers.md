# アプリ構造・ナビゲーション・コンテナの「名前の付いたUIパターン」カタログ（一般論／2026年12月時点）

> 調査日: 2026-12-10。対象: 写真専用ではない一般的な構造パターン。
> 方法: Apple HIG は英語版・日本語版とも DocC の JSON（`developer.apple.com/tutorials/data/...`）で本文を直接取得【一次】。Android / Material は developer.android.com の Markdown 版を直接取得【一次】。ブラウザ対応状況は MDN browser-compat-data（GitHub 上の JSON、2026-12-10 時点の main）と Safari リリースノートを直接取得【一次】。
> m3.material.io・nngroup.com・benfrain.com・qiita.com・zenn.dev・fluent2.microsoft.design・MDN 本体などはこの環境から取得できず、WebSearch の要約・抜粋のみで確認したものは **【検索抜粋のみ】** と明記した。2024年以前の情報は **【旧】** と明記。
> 確認度の対応: 【一次】＝ ✅ 確認済み（原文を取得して確認）／【検索抜粋のみ】＝ ❓ 未確認（検索の要約・抜粋のみ）／「推論」＝ 調査者の判断で、出典の主張ではない。
> 和名の凡例: **【Apple公式和名】**＝Apple HIG 日本語版のページ名・本文の訳語。**【通称】**＝日本の実務で使われる呼び方（出典がある場合は付記、取れなかった場合は「出典未取得」）。
> OUR MEMORY の前提: 2人用・閲覧中心の写真/動画 PWA（Next.js 16 / React 19 / Tailwind CSS 4）。主に iPhone（Safari とホーム画面 Web アプリ）、他に Android・Windows PC。日本語・タイ語。落ち着いた・温かい・懐かしいトーン。現行案は `docs/phase1/SCREEN_SPECIFICATION.md`（2026-12-07）。

---

## 1. ナビゲーションのパターン（タブバー、大きなタイトル、ナビゲーションスタック、サイドバー／レール／ドロワー、分割ビュー、パンくず、セグメント、タブ、戻る操作）

### Takeaway
4〜6個の最上位セクションを行き来する小さなアプリでは、スマホは「常に見えるタブバー（3〜5項目、ラベル付き、操作ではなく移動専用）」、広い画面は「サイドバー／ナビゲーションレール」に切り替える組み合わせが、Apple・Google 両方の現行ガイドで推奨されている。ハンバーガー（隠れたナビゲーション）は発見されにくく、Material 3 Expressive では標準のナビゲーションドロワー自体が非推奨扱いになったと報じられている。

### Cited Findings

#### 1-1. Tab bar（タブバー）／Bottom navigation／Navigation bar（Material）
- 名称: 英 *Tab bar*（Apple）、*Navigation bar*（Material 3。旧称 *Bottom navigation*）。和 **タブバー【Apple公式和名】**（HIG日本語版のページ名「タブバー」、概要「タブバーを使うと、アプリのトップレベルのセクション間を移動できます。」） — [HIG日本語版 タブバー](https://developer.apple.com/jp/design/human-interface-guidelines/tab-bars)。「ボトムナビゲーション」「下タブ」は【通称・出典未取得】。
- 定義: 「A tab bar lets people navigate between top-level sections of your app」。各セクションの中の移動状態を保ったまま切り替えられる（"preserving the current navigation state within each section"） — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)（変更履歴: 2025-07-28 Liquid Glass 追加、2025-12-16 Liquid Glass 更新、2026-06-08 用語と図版を更新）。
- 使い方（HIG）:
  - 「Use a tab bar to support navigation, not to provide actions」。現在の画面の要素に作用する操作はツールバーへ — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
  - 各セクションへ移動してもタブバーを表示し続ける（隠すと今どこにいるか分からなくなる）。例外は一時的なモーダルが覆う場合 — 同上
  - タブ数は少ないほど移動しやすい。複雑な構造ならサイドバー、またはサイドバーに変形できるタブバーを検討 — 同上
  - 「Avoid overflow tabs」: 収まらないと末尾が *More* タブになり、隠れたタブは気付かれにくい — 同上
  - 「Don't disable or hide tab bar buttons」。セクションが空なら理由を説明する — 同上
  - ラベルを付ける（可能なら1語）。コンパクト幅ではアイコンの下にラベル、レギュラー幅では横並び — 同上
  - バッジ（赤い楕円＋白文字）は重要な情報だけに使う — 同上
  - コンテンツが色鮮やかなら、タブバーは単色（モノクロ）寄りにし、アクセントとコンテンツの色を近づけない — 同上
  - iOS: タブバーは画面下に浮かび、Liquid Glass の上に項目が載る。アクセサリ（ミュージックのミニプレーヤー等）付きなら下スクロールで最小化でき、タブをタップするか最上部へ戻ると解除。末尾に専用の検索タブを置ける — 同上
  - iPadOS: タブバーは画面上部付近。固定表示か、サイドバーに変換できるボタン付き（sidebarAdaptable）を選べる。ユーザーがタブをカスタマイズできる場合も既定は5個以下が目安 — 同上
- 使い方（Android/Material）: ナビゲーションバーは同じ階層の行き先を **3〜5個** 持てる。大画面ではナビゲーションレールに置き換わる。ドロワーは5個超を持てるが、コンパクト幅では上部まで指を伸ばす必要があり、ナビゲーションバーほど理想的ではない — [Android: Layout and navigation patterns](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns)
- `NavigationSuiteScaffold` の既定: 幅か高さが compact（またはテーブルトップ姿勢）ならナビゲーションバー、それ以外はナビゲーションレール — [Android: Build adaptive navigation](https://developer.android.com/develop/adaptive-apps/guides/build-adaptive-navigation)
- Material 3 Expressive では従来のナビゲーションバーが非推奨になり、高さの低い "flexible navigation bar" に置き換えられたと報道 — [9to5Google 2025-05-14](https://9to5google.com/2025/05/14/material-3-expressive-navigation/)【検索抜粋のみ】
- iOS 27（WWDC 2026）について、事前報道（Bloomberg 経由）では「iOS 26 で分離した検索タブを他のタブと再統合する」計画が伝えられた — [9to5Mac 2026-05-12](https://9to5mac.com/2026/05/12/ios-27-to-make-key-design-changes-to-streamline-liquid-glass-report/)【検索抜粋のみ・事前報道】。一方、2026-06-08 更新後の HIG 本文は依然「A tab bar can include a dedicated search tab at the trailing end」と記載 — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)【一次】

#### 1-2. Navigation bar with Large title（大きなタイトル）／Collapsing header（折りたたみヘッダー）
- 名称: 英 *Navigation bar*（iOS でナビゲーション用のツールバーの呼び名）、*Large title*、Material では *Top app bar*（large / medium）。和 **ツールバー【Apple公式和名】**、**大きなタイトル【Apple公式和名】**（HIG日本語版ツールバー: 「大きなタイトルを使用する。デフォルトでは、ユーザがコンテンツのスクロールを開始すると大きなタイトルが標準タイトルに遷移し、一番上までスクロールすると大きなタイトルに戻って…」） — [HIG日本語版 ツールバー](https://developer.apple.com/jp/design/human-interface-guidelines/toolbars)
- HIG: 「In iOS, a navigation-specific toolbar is sometimes called a navigation bar.」2025-06-09 にナビゲーションバーの指針がツールバーのページに統合 — [HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- HIG: 大きなタイトルはスクロール開始で標準タイトルに縮み、最上部で戻る（現在地を思い出させる） — 同上
- HIG: タイトルは15文字未満を目安に簡潔に。「Don't title windows with your app name」 — 同上
- HIG: ツールバーの背景色や色付きコントロールは控え、必要なら scroll edge effect で区切る — 同上
- Web 実装の材料: `position: sticky` は Safari 13 から接頭辞なしで対応 — [MDN BCD css/properties/position.json](https://github.com/mdn/browser-compat-data/blob/main/css/properties/position.json)。スクロール連動アニメーション（`animation-timeline`）は Safari 26 から — [MDN BCD animation-timeline](https://github.com/mdn/browser-compat-data/blob/main/css/properties/animation-timeline.json)、[WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)

#### 1-3. Navigation stack（push / pop、階層ナビゲーション）と戻る操作
- 名称: 英 *Navigation stack*／*Hierarchical navigation*／*Drill-down*、*Back button*。和【通称・出典未取得】「プッシュ遷移」「階層型ナビゲーション」「ドリルダウン」。
- HIG: 「Use the standard Back and Close buttons」。標準の Back で階層をさかのぼり、Close でモーダルを閉じる。標準記号を使い、"Back" "Close" という文字ラベルは使わない — [HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- HIG: シートの Back ボタンは多段フローの前の段へ戻るためのもので、シートを閉じるためではない — [HIG Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)
- ホーム画面 Web アプリ（standalone）での「左端スワイプで戻る」は、報告が iOS のバージョンにより食い違い（iOS 11.3 で効かない、iOS 12.2 で効いた、全画面では無効など）、公式文書は見つからない — [Apple Developer Forums 99579](https://developer.apple.com/forums/thread/99579)、[Discourse Meta: Back button in iOS PWA](https://meta.discourse.org/t/back-button-in-ios-pwa/93909)、[WebKit Bug 149015](https://bugs.webkit.org/show_bug.cgi?id=149015)【検索抜粋のみ・一部旧】
- 画面遷移アニメーション: `document.startViewTransition()` は Safari 18、ページ間（クロスドキュメント）の `@view-transition` は Safari 18.2 から — [MDN BCD api/Document.json](https://github.com/mdn/browser-compat-data/blob/main/api/Document.json)、[MDN BCD @view-transition](https://github.com/mdn/browser-compat-data/blob/main/css/at-rules/view-transition.json)

#### 1-4. Sidebar（サイドバー）／Navigation rail（ナビゲーションレール）／Navigation drawer（ドロワー）／Hamburger menu（ハンバーガーメニュー）
- 名称と和名: **サイドバー【Apple公式和名】** — [HIG日本語版 サイドバー](https://developer.apple.com/jp/design/human-interface-guidelines/sidebars)。*Navigation rail*（Material、縦の細い帯）。*Navigation drawer*（Material、横から引き出す）＝**ドロワー／ドロワーメニュー【通称】**（「引き出し」の意、ハンバーガーとセットで使われることが多い）、*Hamburger menu*＝**ハンバーガーメニュー【通称】** — [UXPin 日本語版](https://www.uxpin.com/studio/jp/?p=30851)、[ITreview 用語](https://www.itreview.jp/words/hambagamenyu)【検索抜粋のみ】
- HIG サイドバー:
  - 縦横に大きなスペースが要る。狭いならタブバーなどの方がよい — [HIG Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars)（2026-06-08 更新）
  - iOS/iPadOS では「Consider using a tab bar first」 — 同上
  - 階層は原則2段まで。より深ければ分割ビューで中間リストを挟む — 同上
  - サイドバーを隠せるようにする。Liquid Glass 層に浮かせ、豊かなコンテンツをサイドバーの下まで広げる — 同上
- HIG レイアウト: 「Keep functionality the same as size classes change」。広い空間ではタブバーからサイドバーへ切り替える等で見える機能量を変えてよいが、機能自体は変えない — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)（2026-09-09 更新）
- Android: 小さい窓はナビゲーションバー、展開幅（タブレット全画面など）は左右で持ったとき届きやすいナビゲーションレール — [Android: Build adaptive navigation](https://developer.android.com/develop/adaptive-apps/guides/build-adaptive-navigation)。ナビゲーションドロワーは「横からのスワイプまたはメニューアイコンで出すスライドインメニュー」 — [Android: Navigation drawer](https://developer.android.com/develop/ui/compose/components/drawer)
- Material 3 Expressive で標準ナビゲーションドロワーは非推奨、代わりに **expanded navigation rail**（展開レール）を推奨。レールは collapsed / expanded の2形態 — [9to5Google](https://9to5google.com/2025/05/14/material-3-expressive-navigation/)、[SAP Fiori for Android: M3 Navigation drawer](https://www.sap.com/design-system/fiori-design-android/v26-4/components/m3-standard-components/navigation-drawer/usage)【検索抜粋のみ】
- NN/g 定量調査: 隠れたナビゲーション（ハンバーガー等）は、見えている／一部見えているナビゲーションより発見されにくく、発見率がほぼ半分に。2015年12月、179人（スマホ80人・PC99人） — [NN/g: Hamburger Menus and Hidden Navigation](https://www.nngroup.com/articles/hamburger-menus/)、[NN/g: Find navigation on mobile](https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/)、[NN/g 動画](https://www.nngroup.com/videos/hamburger-menus/)【検索抜粋のみ・旧（2016年）】
- 後年の NN/g: アイコン自体は多くの人がメニューと認識できる。問題は「隠れた内容を探しに行かない」こと — [NN/g: Hamburger menu icon recognizability](https://www.nngroup.com/articles/hamburger-menu-icon-recognizability/)【検索抜粋のみ】

#### 1-5. Split view（分割ビュー）／Master-detail（List-detail）
- 名称: 英 *Split view*（Apple）、*List-detail*（Android canonical layout の呼称）、*Master-detail*（旧来の呼称）。和 **分割ビュー【Apple公式和名】**（「分割ビューは、複数の隣接するコンテンツパネルの表示を管理します」） — [HIG日本語版 分割ビュー](https://developer.apple.com/jp/design/human-interface-guidelines/split-views)
- HIG: 「Prefer using a split view in a regular — not a compact — environment」。iPhone 縦向きのような compact 環境では難しい — [HIG Split views](https://developer.apple.com/design/human-interface-guidelines/split-views)
- WWDC25: サイドバーは inset になり Liquid Glass で作られ、コンテンツがその下を流れる。分割ビューでは各ペインが独自の scroll edge effect を持てるが高さを揃える — [WWDC25「Get to know the new design system」](https://developer.apple.com/videos/play/wwdc2025/356/)

#### 1-6. Breadcrumbs（パンくずリスト）
- 名称: 英 *Breadcrumbs*、和「パンくずリスト」【通称・出典未取得】。今回の取得範囲（HIG・Android）では iOS/Android アプリ向けの定義は見つからなかった（主に Web サイトの階層表示の慣習）。→ Gaps 参照。

#### 1-7. Segmented control（セグメントコントロール）／Segmented button
- 名称: 英 *Segmented control*（Apple）、*Segmented button*（Material）。和 **セグメントコントロール【Apple公式和名】**（「2つ以上のセグメントが直線状に並んだもので、それぞれがボタンとして機能します」） — [HIG日本語版 セグメントコントロール](https://developer.apple.com/jp/design/human-interface-guidelines/segmented-controls)。「セグメンテッドコントロール」も【通称】。
- HIG: 密接に関連する選択肢に使う。iPhone では約5個まで、広い画面で5〜7個まで。1つのコントロールで文字と画像を混ぜない。ラベルは名詞。関連するサブビューの切り替えにも使える。選択状態を表すものと操作を混ぜない — [HIG Segmented controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls)
- Material: single-select と multi-select。multi-select は2〜5項目、それ以上や複雑な選択はチップへ — [Android: Segmented button](https://developer.android.com/develop/ui/compose/components/segmented-button)

#### 1-8. Tabs（画面上部のタブ／タブビュー）
- 名称: 英 *Tabs*（Material、上部タブ）、*Tab view*（Apple、主に macOS 等の同一領域内の切替）。
- Android: Material 3 の Tabs と bottom app bar は「二次ナビゲーション」で、主ナビゲーションを補うか子画面に出す。タブは兄弟コンテンツをまとめる — [Android: Layout and navigation patterns](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns)
- HIG タブビュー: 密接に関連する内容に使う。ラベルは名詞。6個を超えない — [HIG Tab views](https://developer.apple.com/design/human-interface-guidelines/tab-views)

### Inferences

| パターン | 和名 | OUR MEMORY 適合 | 理由（推論） |
|---|---|---|---|
| Tab bar（下部） | タブバー | **good** | 4〜5セクションをスマホで1タップ移動。HIG・Android とも3〜5項目推奨と合致。 |
| タブバーに「＋」(操作) を入れる | — | **poor** | HIG が「タブバーは移動用、操作は不可」と明記。現行案の中央「＋（投稿）」はこれに反する。閲覧専用なら不要、投稿を残すならヘッダー右のボタンか、ページ内の主ボタンへ。 |
| Large title + collapsing header | 大きなタイトル | **good** | 「Memories」等の見出しが落ち着いた印象を作り、スクロールで縮むのは iOS ユーザーに馴染む。Web では sticky＋スクロール連動アニメーション（Safari 26+）で再現可能。対応外ブラウザでは縮まないだけで済む（段階的強化）。 |
| Navigation stack | 階層ナビゲーション | **good** | アルバム → アルバム詳細 → 写真、のような浅い階層に合う。standalone では戻るジェスチャーが信頼できないため、**画面内の「‹」戻るボタンを必ず置く**のが安全。 |
| Sidebar（PC） | サイドバー | **good** | 6項目を常時表示でき、隠れたナビゲーションの欠点がない。現行案（1200px以上）と一致。 |
| Navigation rail（タブレット/中間幅） | ナビゲーションレール | **maybe** | 600〜1199px 程度の中間幅（iPad 縦・小さい PC 窓）で、タブバーとサイドバーの中間として有効。ただしラベルが短くなるのでタイ語の長さに注意。 |
| Navigation drawer / Hamburger | ドロワー／ハンバーガーメニュー | **poor** | 主要セクションが少ないので隠す理由がない。NN/g の発見率低下、M3 Expressive での非推奨報道とも合う。 |
| Split view / list-detail | 分割ビュー | **maybe** | PC の Albums（一覧＋詳細）や Settings（項目一覧＋内容）には自然。スマホでは使わない。 |
| Breadcrumbs | パンくずリスト | **poor** | 階層が2〜3段しかなく、「戻る」とタイトルで足りる。 |
| Segmented control | セグメントコントロール | **good** | 「すべて／写真／動画」や表示密度など、2〜5個の相互排他の切替に最適。iPhone では5個以下。 |
| Top tabs | 上部タブ | **maybe** | Our Story の「これまで／これから」など兄弟コンテンツ切替に使えるが、セグメントで足りることが多い。 |

- Web 実装メモ（推論）: タブバーは `<nav aria-label="…">` 内のリンク群とし、現在地に `aria-current="page"`。`position: fixed; bottom: 0;` と `padding-bottom: env(safe-area-inset-bottom)`（`viewport-fit=cover` 前提）を使う。Next.js の App Router では各タブを別ルートにし、タブ内のスクロール位置を保持すると HIG の「各セクションの移動状態を保つ」に近づく。
- iPhone の Safari（ブラウザ内）では Safari 自身の下部バーと自前タブバーが縦に並ぶ可能性があるため、`@media (display-mode: standalone)`（iOS 12.2+）でホーム画面版とブラウザ版の余白を分けるのが無難（実機確認が必要）。

### Gaps
- iOS 27 で実際にタブバー（検索タブ、最小化）がどう変わったかの Apple 一次資料は取得できず（事前報道のみ）。HIG の 2026-06-08 更新「Updated terminology and art」の具体的な差分も不明。
- iOS 26/27 のホーム画面 Web アプリで左端スワイプ戻るが確実に動くかは、公式情報なし。実機検証が必要。
- パンくずリスト、上部タブの M3 現行指針（m3.material.io）は取得不可。
- Fluent 2 の Nav コンポーネントは「Preview」と検索抜粋にあるのみで詳細未確認 — [Fluent 2 React components](https://fluent2.microsoft.design/components/web/react/)【検索抜粋のみ】。

---

## 2. コンテナとオーバーレイ（モーダル、シート／ボトムシートとディテント、ポップオーバー、メニュー、アクションシート、アラート、トースト／スナックバー、バナー、ツールチップ、インスペクタ）

### Takeaway
「一時的で短い作業」はシート（スマホは下から、ミディアム/ラージのディテント）、「重要で取り消せない判断」だけアラート、「完了の知らせ＋取り消し」はスナックバー（Undo 付き）、「状態のお知らせ」はバナー（メッセージバー）、ポップオーバーは広い画面専用、という役割分担が各ガイドで一致している。Web では `<dialog>`（Safari 15.4+）、`popover` 属性（Safari 17+）、CSS アンカー配置（Safari 26+）、`command`/`commandfor`（Safari 26.2+）が iPhone Safari で使えるが、`<dialog closedby>`・`CloseWatcher`・`popover="hint"` は 2026-12 時点で Safari 27.3 ベータ扱い、`interestfor` は未対応。

### Cited Findings

#### 2-1. Modality（モーダル表示）総論
- 名称: 英 *Modality*／*Modal view*。和 **モダリティ【Apple公式和名】**（「専用のモードでコンテンツを表示して…親ビューを操作することはできず、明示的にアクションを行わないと閉じることはできません」） — [HIG日本語版 モダリティ](https://developer.apple.com/jp/design/human-interface-guidelines/modality)【旧: 最終更新 2023-12-05】
- HIG: 明確な利点があるときだけ使う。短く単純に。「アプリの中のアプリ」にしない。閉じ方を明確に。データ損失の恐れがあれば閉じる前に確認。複数のモーダルを同時に見せない — [HIG Modality](https://developer.apple.com/design/human-interface-guidelines/modality)
- HIG: 動画・写真・カメラなど没入的な内容や複雑な作業には **full-screen modal** が向く — 同上
- NN/g: すべてのオーバーレイで「見える閉じるボタン」と「システムの戻る操作」の両方に対応するよう勧める — [NN/g: Bottom Sheets](https://www.nngroup.com/articles/bottom-sheet/)【検索抜粋のみ】。オーバーレイの誤操作による閉じは代表的なモバイルの問題 — [NN/g: Accidental Dismissal of Overlays](https://www.nngroup.com/articles/accidental-overlay-dismissal/)【検索抜粋のみ】

#### 2-2. Full-screen modal／Immersive viewer（全画面モーダル、フルスクリーンモード）
- 和名: **フルスクリーンモード【Apple公式和名】** — [HIG日本語版 フルスクリーンモード](https://developer.apple.com/jp/design/human-interface-guidelines/going-full-screen)
- HIG: 写真の全画面表示や文書閲覧のように内容が主役のときは、ツールバーやナビゲーションを一時的に隠してよい。ただし必須の操作は出し続けるか簡単に再表示できるようにし、隠した UI を確実に戻せる方法を用意 — [HIG Going full screen](https://developer.apple.com/design/human-interface-guidelines/going-full-screen)、[HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- HIG: スライドショー等は離れたら自動一時停止し、戻ったら続きから — [HIG Going full screen](https://developer.apple.com/design/human-interface-guidelines/going-full-screen)

#### 2-3. Sheet（シート）／Bottom sheet（ボトムシート）／ハーフモーダル／Detents（ディテント）
- 名称: 英 *Sheet*（Apple）、*Bottom sheet*（Material: standard / modal）、*Page sheet*・*Form sheet*（iPadOS の表示スタイル）。和 **シート【Apple公式和名】**、**ディテント**・**グラバー**【Apple公式和名】（「シートは自動的にラージのディテントに対応します。これにミディアムのディテントを追加すると…」「グラバーは小さな水平インジケータ」） — [HIG日本語版 シート](https://developer.apple.com/jp/design/human-interface-guidelines/sheets)。**ボトムシート**（Android 日本語ドキュメントの用語。「標準のボトムシート」「モーダル ボトムシート」） — [Android: ボトムシート（日本語）](https://developer.android.com/develop/ui/compose/components/bottom-sheets?hl=ja)【検索抜粋のみ】。**ハーフモーダル【通称】**: 日本の実務記事で「ボトムシート」と並べて使われる呼び方（Action Sheet を「半モーダルビュー」と併記するメモもある） — [Scrapbox: Modals / Dialog](https://scrapbox.io/nagata/Modals_%2F_Dialog)、[Classmethod: デザイナーが集まってモーダルUIを話し合ってみた](https://dev.classmethod.jp/articles/modalui_meeting/)、[brainy.ink: modal vs bottom sheet（日本語）](https://brainy.ink/paper/modal-vs-bottom-sheet/ja)【検索抜粋のみ。厳密な定義の差は確認できず】
- HIG 定義: 「A sheet helps people perform a scoped task that's closely related to their current context」 — [HIG Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)（2026-03-24 ボタン配置の指針更新）
- HIG: iOS/iPadOS のシートはモーダルにも非モーダルにもなれる（例: メモの書式シート） — 同上
- HIG ディテント: ラージ＝完全展開、ミディアム＝その約半分。ミディアムを加えると段階的開示に使える（例: 共有シート）。全高が有用な内容（メール作成など）ではミディアムを付けない — 同上
- HIG: サイズ変更可能なシートにはグラバーを付ける。グラバーはタップでディテントを巡回でき、VoiceOver でも操作できる — 同上
- HIG: 下方向スワイプで閉じられるようにする。未保存の変更があれば確認する。表示するシートは同時に1枚。Done には必ず Cancel か Back を対にする。Cancel/Done/Back の3つ同時は避ける。単一ビューのシートでは Cancel を上部ツールバーの先頭側、Done を末尾側 — 同上
- WWDC25: シートを上にドラッグして注目が移ると、Liquid Glass は少し引いて不透明になり大きくなる。メインの流れを中断する作業では Liquid Glass と減光レイヤーを組み合わせる — [WWDC25 #356](https://developer.apple.com/videos/play/wwdc2025/356/)
- NN/g: ボトムシートはモーダル（背景にスクリム、操作をブロック）と非モーダル（背景を操作できる。例: 地図アプリ）がある。最小化時は非モーダルで、展開するとモーダルになるものも多い。重ねない、長い内容に使わない。下スワイプで閉じることを知らない人がいるので見える閉じるボタンも置く — [NN/g: Bottom Sheets](https://www.nngroup.com/articles/bottom-sheet/)【検索抜粋のみ】
- Android: モーダルボトムシートは `ModalBottomSheet`、状態は `SheetState` — [Android: Bottom sheets](https://developer.android.com/develop/ui/compose/components/bottom-sheets)

#### 2-4. Popover（ポップオーバー）
- 和名: **ポップオーバー【Apple公式和名】**（「コントロールまたはインタラクティブな領域をクリックまたはタップしたときに、ほかのコンテンツに重なって一時的に表示されるビュー」） — [HIG日本語版 ポップオーバー](https://developer.apple.com/jp/design/human-interface-guidelines/popovers)
- HIG: 少量の情報・機能に使う。矢印は呼び出し元を指し、呼び出し元を覆わない。同時に1つ、入れ子にしない。上に別のビューを重ねない（アラートを除く）。警告には使わない（見落とされる）。**compact 幅（iPhone）では使わず**、広い画面に限る — [HIG Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers)
- HIG: 非モーダルのポップオーバーは外側タップで不意に閉じられるので、自動で閉じるときは作業内容を保存する — 同上
- Fluent 2: Popover は「操作したときに現れ、ブロックせずに補足情報を示す小さな面」 — [Fluent 2 components](https://fluent2.microsoft.design/components/web/react/)【検索抜粋のみ】

#### 2-5. Menu（メニュー）／Pull-down button（プルダウンボタン）／Context menu（コンテキストメニュー）
- 和名: **メニュー**、**プルダウンボタン**、**コンテキストメニュー【Apple公式和名】** — [HIG日本語版 メニュー](https://developer.apple.com/jp/design/human-interface-guidelines/menus)、[プルダウンボタン](https://developer.apple.com/jp/design/human-interface-guidelines/pull-down-buttons)、[コンテキストメニュー](https://developer.apple.com/jp/design/human-interface-guidelines/context-menus)
- HIG メニュー: よく使う項目を先頭に、関連項目をグループに。長すぎない。サブメニューは控えめに1階層まで。状態を表す項目はラベル切替かチェックマークで — [HIG Menus](https://developer.apple.com/design/human-interface-guidelines/menus)（2026-06-08 更新）
- HIG コンテキストメニュー: アプリ全体で一貫して提供。**項目は必ずメイン UI でも使えるようにする**。破壊的な項目は末尾にまとめて警告。iOS では内容のプレビューを添えられる。同じ項目にコンテキストメニューと編集メニューを両方付けない — [HIG Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus)
- Web: Safari 27 でカスタマイズ可能な `<select>`（`appearance: base-select`、`<selectedcontent>`）に対応 — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。Safari 27.2 で `::field-content` 追加 — [Safari 27.2 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27_2-release-notes)

#### 2-6. Action sheet（アクションシート）
- 和名: **アクションシート【Apple公式和名】**（「ユーザが開始したアクションに関連する選択肢を表示するモーダルビュー」） — [HIG日本語版 アクションシート](https://developer.apple.com/jp/design/human-interface-guidelines/action-sheets)
- HIG: 意図的な操作に関わる選択肢には（アラートやメニューではなく）アクションシート。控えめに使う。破壊的な選択肢は destructive スタイルで上部に。スクロールさせない — [HIG Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets)

#### 2-7. Alert（アラート）／Confirmation dialog（確認ダイアログ）
- 和名: **アラート【Apple公式和名】** — [HIG日本語版 アラート](https://developer.apple.com/jp/design/human-interface-guidelines/alerts)。「確認ダイアログ」は【通称・出典未取得】。
- HIG: 控えめに。情報だけのアラートは避ける。**よくある・取り消せる操作には、破壊的でもアラートを出さない**（例: メールやファイルの削除）。アプリ起動時に出さない（見つけやすい別の方法で）。OK を既定ボタン名にしない。意図せず選ぶ破壊的操作のボタンは destructive スタイル — [HIG Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)
- NN/g: 確認ダイアログは誤操作を防げるが、最善の確認でも残る誤りのために破壊的操作には Undo を用意すべき — [NN/g: Confirmation Dialogs](https://www.nngroup.com/articles/confirmation-dialog/)、[NN/g: User Control and Freedom](https://www.nngroup.com/articles/user-control-and-freedom/)【検索抜粋のみ】

#### 2-8. Toast（トースト）／Snackbar（スナックバー）＋Undo
- 名称: 英 *Snackbar*（Material）、*Toast*（Android 旧来・Web・Fluent）。和 **スナックバー**（Android 日本語ドキュメント） — [Android: スナックバー（日本語）](https://developer.android.com/develop/ui/compose/components/snackbar?hl=ja)【検索抜粋のみ】、**トースト【通称】** — [Scrapbox: Toast トースト Snackbar スナックバー UI](https://scrapbox.io/kii-cafe/Toast%20%E3%83%88%E3%83%BC%E3%82%B9%E3%83%88%20Snackbar%20%E3%82%B9%E3%83%8A%E3%83%83%E3%82%AF%E3%83%90%E3%83%BC%20UI)【検索抜粋のみ】
- Android: スナックバーは画面下部の短い通知で、操作のフィードバックを示す。例「メールを削除した後に確認と **Undo** を出す」。任意のアクションと表示時間を指定できる — [Android: Snackbar](https://developer.android.com/develop/ui/compose/components/snackbar)
- Compose の既定では、アクション付きスナックバーは「indefinite（自動で消えない）」 — [Expo docs: Jetpack Compose Snackbar](https://docs.expo.dev/versions/latest/sdk/ui/jetpack-compose/snackbar)【検索抜粋のみ】
- Angular Material: アクション付きスナックバーには表示時間を設定しないよう勧める（スクリーンリーダー利用者のため） — [Angular Material Snack bar](https://material.angular.io/components/snack-bar)【検索抜粋のみ】
- NN/g: スナックバー（トースト）は「一時的な非モーダルの対話要素で、多くは処理の状態を知らせ、短時間で自動的に消える」。受け身の情報には向くが**エラーには不向き**（5秒で消えたエラーに気付かず5分待った例） — [NN/g: Indicators, Validations, and Notifications](https://www.nngroup.com/articles/indicators-validations-notifications/)、[NN/g: UI Elements Glossary](https://www.nngroup.com/articles/ui-elements-glossary/)【検索抜粋のみ】
- Fluent 2: Toast は必須でないフィードバック用。「Don't use toasts for necessary actions」 — [Fluent 2 Toast](https://fluent2.microsoft.design/components/web/react/core/toast/usage)【検索抜粋のみ】

#### 2-9. Banner（バナー）／Message bar（メッセージバー）／Inline notice（お知らせ帯）
- 名称: 英 *Banner*（Material 旧来）、*Message bar*（Fluent 2）。和「バナー」「お知らせ帯」【通称・出典未取得】。
- Fluent 2: Message bar はページ・ドロワー・ダイアログ・カードなど面全体の重要な状態を伝える。複数なら error → warning → success → info の順。時間に敏感で別の場所に関わるならトースト、破壊的操作を止めるならダイアログ — [Fluent 2 Message bar](https://fluent2.microsoft.design/components/web/react/messagebar/usage)【検索抜粋のみ】
- HIG（関連）: 起動時にアラートで知らせる代わりに、見つけやすい形で情報を示すよう求めている — [HIG Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)

#### 2-10. Tooltip（ツールチップ）
- 名称: 英 *Tooltip*、和「ツールチップ」【通称・出典未取得】。
- Fluent 2: 短い文脈情報にはドロワーではなくツールチップかポップオーバー — [Fluent 2 Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage)【検索抜粋のみ】
- Web: ホバー/フォーカスで出す宣言的な `interestfor` 属性は Chrome 142（実験的）のみで Safari 未対応。`popover="hint"` は Safari 27.3（2026-12 時点でベータ） — [MDN BCD html/elements/button.json](https://github.com/mdn/browser-compat-data/blob/main/html/elements/button.json)、[MDN BCD html/global_attributes.json](https://github.com/mdn/browser-compat-data/blob/main/html/global_attributes.json)、[MDN BCD browsers/safari.json（27.2 current, 27.3 beta）](https://github.com/mdn/browser-compat-data/blob/main/browsers/safari.json)

#### 2-11. Inspector（インスペクタ）／Side sheet（サイドシート）／Info panel
- HIG: ツールバーの末尾側には「近くのインスペクタを開くボタン」などが入る — [HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)。サイドバーやインスペクタが背景画像を覆う場合は background extension effect で画像を鏡映・ぼかして下に広げられる — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- NN/g: サイドシートもモーダル／非モーダルがある — [NN/g: UI Elements Glossary](https://www.nngroup.com/articles/ui-elements-glossary/)【検索抜粋のみ】

#### 2-12. Web 実装の共通事実（iPhone Safari、2026-12 時点）
- Safari の版: 27.2 が current（BCD 記載の公開日 2026-10-26）、27.3 は beta — [MDN BCD browsers/safari.json](https://github.com/mdn/browser-compat-data/blob/main/browsers/safari.json)
- `<dialog>`: Safari 15.4。`closedby` 属性（外側タップ等の閉じ方を宣言）: Safari **27.3**（ベータ）、Chrome 134、Firefox 141 — [MDN BCD html/elements/dialog.json](https://github.com/mdn/browser-compat-data/blob/main/html/elements/dialog.json)
- `popover` 属性: Safari 17、Chrome 114、Firefox 125。`showPopover({source})`: Safari 26 — [MDN BCD global_attributes](https://github.com/mdn/browser-compat-data/blob/main/html/global_attributes.json)、[MDN BCD api/HTMLElement.json](https://github.com/mdn/browser-compat-data/blob/main/api/HTMLElement.json)
- `command` / `commandfor`（Invoker Commands。`request-close` 含む）: Safari 26.2 — [MDN BCD html/elements/button.json](https://github.com/mdn/browser-compat-data/blob/main/html/elements/button.json)
- `CloseWatcher`（Android の戻る/Esc 統合）: Safari 27.3（ベータ）、Chrome 126 — [MDN BCD api/CloseWatcher.json](https://github.com/mdn/browser-compat-data/blob/main/api/CloseWatcher.json)
- CSS アンカー配置（`anchor-name`、`position-area`、`anchor()`、`position-try`）: Safari 26 で導入、26.1・26.2 で改善 — [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)、[WebKit Features for Safari 26.1](https://webkit.org/blog/17541/webkit-features-for-safari-26-1/)【26.1/26.2 の改善内容は検索抜粋のみ】、[MDN BCD anchor-name](https://github.com/mdn/browser-compat-data/blob/main/css/properties/anchor-name.json)。Safari 27 で `position-anchor: normal/none` と変形を考慮したアンカー配置を追加 — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。Safari 27.2 で「モーダル `<dialog>` 内のアンカー配置要素がスクロール時に画面外へ行き見えなくなる」不具合を修正 — [Safari 27.2 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27_2-release-notes)
- Safari 26.0: `<dialog>` が `toggle` イベントに対応 — [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)。Safari 26.5: `:open` 擬似クラス — [WebKit Features for Safari 26.5](https://webkit.org/?p=17938)【検索抜粋のみ】
- Safari 27.0: `display` のトランジションで popover と `<dialog>` の閉じアニメーションが崩れる不具合を修正。popover の light dismiss の不具合を修正 — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)
- Safari 26 以降、`<dialog>`／popover（を含む fixed 要素）を表示すると、その背景色がブラウザ UI の色付けを上書きする、と報告 — [WebKit Bug 301756](https://bugs.webkit.org/show_bug.cgi?id=301756)、[Ben Frain](https://benfrain.com/ios26-safari-theme-color-tab-tinting-with-fixed-position-elements/)【検索抜粋のみ】
- `hidden="until-found"`（折りたたみ内容をページ内検索で開く）: Safari 26.2（部分対応） — [MDN BCD global_attributes](https://github.com/mdn/browser-compat-data/blob/main/html/global_attributes.json)

### Inferences

| パターン | 和名 | OUR MEMORY 適合 | 理由・Web メモ（推論） |
|---|---|---|---|
| Full-screen modal（写真ビューア） | 全画面モーダル | **good** | HIG が写真・動画に向くと明記。UI の一時非表示＋タップで再表示。閉じる「‹」/「×」を常に用意。 |
| Sheet / Bottom sheet（ミディアム＋ラージ） | シート／ボトムシート／ハーフモーダル | **good** | 共有・絞り込み・写真情報など短い作業に。`<dialog>.showModal()` でフォーカス閉じ込めと背景の不活性化を得て、下スワイプ閉じは自前 JS。高さは `dvh`/`svh`、下余白に `env(safe-area-inset-bottom)`。グラバーは `<button>` にして VoiceOver で操作可能に。閉じるボタンも置く（NN/g）。 |
| 非モーダルのシート | 非モーダルシート | **maybe** | 地図のように背景を触りながら見る用途がない限り不要。複雑さに見合わない。 |
| Popover | ポップオーバー | **maybe**（PC のみ good） | HIG は compact 幅で非推奨。スマホではシートに置き換え、PC では `popover`＋アンカー配置（Safari 26+/Chrome/Firefox 147+）。 |
| Menu / Pull-down | メニュー／プルダウン | **good** | 「⋯」から「アルバムに追加」「共有」等。`popover`＋`command` で軽く実装可。項目は少なく、破壊的項目は末尾。 |
| Context menu（長押し） | コンテキストメニュー | **maybe** | 便利だが HIG は「メイン UI にも同じ操作を」と要求。iOS Safari の画像長押しには標準の吹き出しがあるため、上書きするなら慎重に（実機確認要）。 |
| Action sheet | アクションシート | **good** | 「ゴミ箱へ」等の選択肢提示に。スマホでは下からのシート型で、Cancel を必ず。 |
| Alert / confirmation | アラート／確認ダイアログ | **maybe**（限定的に good） | ゴミ箱に入れる程度の取り消せる操作には出さず Undo で。完全削除・相手の写真に関わる操作など本当に取り消せないものだけに。ボタンは「完全に削除」等の動詞で、OK は使わない。 |
| Snackbar with Undo | スナックバー（取り消し付き） | **good** | 「ゴミ箱に入れました［元に戻す］」。ただし現行案の「3秒表示」は Undo 付きには短すぎる可能性が高い（NN/g の見落とし事例、Angular/Compose の「アクション付きは自動で消さない」既定）。アクション付きは長め（または手動で閉じるまで）にし、`role="status"`／`aria-live="polite"` で読み上げ。WCAG 2.2.1（時間調整）との関係は要確認。 |
| Toast（情報のみ） | トースト | **good** | 「12枚を保存しました」程度の完了通知。エラーには使わずバナーへ。 |
| Banner / message bar | バナー／お知らせ帯 | **good** | 容量警告・接続切れ・オフラインなど持続する状態に最適。現行案の「お知らせ帯」と一致。重大度順に並べる（Fluent）。 |
| Tooltip | ツールチップ | **poor**（スマホ）／maybe（PC） | タッチにホバーがない。PC のアイコンボタン補足のみ。`interestfor` は Safari 未対応なので `title` か自前実装。 |
| Inspector panel | インスペクタ | **maybe**（PC のみ） | PC の写真ビューアで右に「情報」パネルを出す用途。スマホではシートで代替。 |

### Gaps
- Material 3 の現行スナックバー表示時間（m3.material.io）は取得できず、数値の推奨は資料間で一致しない（4〜10秒、無期限など）。
- `<dialog>` を下からのシートに見せた場合の iOS Safari での背景スクロール固定・キーボード表示時の挙動については、一次資料を得られなかった。実機での検証項目。
- iOS 26 以降の「アクションシートが呼び出し元から出る」等の見た目の変化は、今回の HIG 本文抽出では確認できず。
- WCAG 2.2.1（Timing Adjustable）の原文は w3.org に到達できず未確認。

---

## 3. コンテンツ配置（カード、リスト対グリッド、固定見出し付きセクションリスト、F型・Z型、段階的開示、空の状態、初回データなしのオンボーディング、コーチマーク）

### Takeaway
写真の一覧は「標準的なグリッド（行・格子）」を基本に、日付などの見出しで区切り、スクロール中は見出しを上に固定するのが定石。読ませる画面は「意味のある見出しで区切る（レイヤーケーキ型の走査を促す）」、高度な機能は段階的開示で後ろへ、空の画面は必ず理由と次の一歩を示す。チュートリアルやコーチマークは効果が乏しく、最小限・後から呼び出せる形が推奨される。

### Cited Findings

#### 3-1. Card UI（カード型UI）
- 名称: 英 *Card*、和「カード型UI」「カードUI」【通称・出典未取得】。
- HIG: 関連する項目は余白・コンテナの形・区切り線でグループ化する。コントロールとコンテンツを区別し、Liquid Glass はコンテンツ層には使わない（コンテンツ層は標準マテリアル） — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)、[HIG Materials](https://developer.apple.com/design/human-interface-guidelines/materials)
- WWDC25: 「階層は装飾ではなくレイアウトとグループ化で表現する」 — [WWDC25 #356](https://developer.apple.com/videos/play/wwdc2025/356/)

#### 3-2. List vs Grid（リストとグリッド）／Collection（コレクション）
- 和名: **リストとテーブル**、**コレクション【Apple公式和名】**（「順序の付いたコンテンツのセットを管理して、カスタマイズ可能な視覚に訴えるレイアウトで表示」） — [HIG日本語版 コレクション](https://developer.apple.com/jp/design/human-interface-guidelines/collections)、[HIG日本語版 リストとテーブル](https://developer.apple.com/jp/design/human-interface-guidelines/lists-and-tables)
- HIG: 「Use the standard row or grid layout whenever possible」。独自レイアウトは混乱を招く。**レイアウトを動的に変えるときは注意し、閲覧・操作中の変更はなるべく避ける**（変化が追えるように） — [HIG Collections](https://developer.apple.com/design/human-interface-guidelines/collections)
- HIG（グリッド全般）: 間隔を一定に。部分的に隠れたはみ出し要素は左右対称に — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

#### 3-3. Sectioned list with sticky headers（固定見出し付きセクションリスト）
- 名称: 英 *Sectioned list*／*Grouped list*／*Sticky (pinned) section header*。和「スティッキーヘッダー」「固定見出し」【通称・出典未取得】。
- HIG: iOS の grouped スタイルはヘッダー・フッターで区切りと階層を伝える — [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)
- HIG: automatic の scroll edge effect は「固定されたテーブル見出し（pinned table headers）」等に、より不透明な区切りを与える — [HIG Scroll views](https://developer.apple.com/design/human-interface-guidelines/scroll-views)（2026-06-08 更新）
- Web: `position: sticky` は Safari 13+ — [MDN BCD position](https://github.com/mdn/browser-compat-data/blob/main/css/properties/position.json)。Safari 27 で「overflow コンテナ内の sticky 要素が重なり順を誤る」退行を修正、また sticky 内の子にアンカーした要素の不具合を修正 — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)
- Web: Safari 27 で **scroll anchoring** を有効化（上側に内容が挿入・削除されてもスクロール位置が跳ねない） — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)

#### 3-4. F-pattern / Z-pattern / Layer-cake pattern（視線の走査パターン）
- 名称: 英 *F-shaped pattern*、*Layer-cake pattern*、*Z-pattern*。和「F型」「Z型」【通称・出典未取得】。
- NN/g: F型は、目を引く強い手掛かりがないときの既定の走査。小見出しや箇条書きのない文字の多いページで起きやすい。行の3語目は最初の2語よりずっと読まれない — [NN/g: F-Shaped Pattern…Still Relevant](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)【検索抜粋のみ】
- NN/g: レイヤーケーキ型（見出し・小見出しを拾い、必要な所だけ本文を読む）は最も効率的。ただし見出しが内容を正しく表すときだけ — [NN/g: Layer-Cake Pattern](https://www.nngroup.com/articles/layer-cake-pattern-scanning/)【検索抜粋のみ】
- HIG: 人は上から下・先頭側から末尾側へ読むので、重要な項目を上と先頭側に置く。RTL は標準部品に任せる — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- Z型について NN/g の一次記事は今回見つからず（→ Gaps）。

#### 3-5. Progressive disclosure（段階的開示）
- 和名: 「段階的開示」「プログレッシブ・ディスクロージャー」【通称・出典未取得】。Apple 日本語版では関連部品に **開閉コントロール【Apple公式和名】** — [HIG日本語版 開閉コントロール](https://developer.apple.com/jp/design/human-interface-guidelines/disclosure-controls)
- HIG: 開閉三角・メニュー・入れ子のビューで最初に見せる量を減らす — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)。iPhone のシートではミディアムのディテントで段階的開示ができる — [HIG Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)。開閉ボタンは1ビューに1つまで — [HIG Disclosure controls](https://developer.apple.com/design/human-interface-guidelines/disclosure-controls)
- NN/g: 高度・まれな機能を二次画面に移して学びやすくする手法 — [NN/g: 20 Years](https://www.nngroup.com/articles/nielsen-norman-group-20-years/)【検索抜粋のみ】

#### 3-6. Empty state（空の状態／エンプティステート）
- 和名: **エンプティステート【通称】**（ideal / empty / loading / error / partial の「5つのUI状態」の1つとして扱う解説あり） — [Scrapbox: The five UI states](https://scrapbox.io/koushisa/The%20five%20UI%20states)【検索抜粋のみ】
- HIG: タブのセクションが空でもタブを隠さず、空である理由を説明する — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- NN/g: 空の画面を空白のまま放置しない（混乱と自信低下を招く）。状態の説明（結果なし／エラー／処理中の区別）、学習の手掛かり、主要タスクへの直接の導線を置く。読み込み完了前に誤って「データなし」と出すのは特に有害 — [NN/g: Designing Empty States](https://www.nngroup.com/articles/empty-state-interface-design/)【検索抜粋のみ】

#### 3-7. Onboarding / Zero-data onboarding（オンボーディング／初回の空データ）
- 和名: **オンボーディング【Apple公式和名】** — [HIG日本語版 オンボーディング](https://developer.apple.com/jp/design/human-interface-guidelines/onboarding)【旧: 最終更新 2024-06-10】
- HIG: 体験しながら学べるのが理想。必要なら速く・楽しく・任意に。単一の流れより文脈ごとのヒントの集合を検討。チュートリアルは任意にし、飛ばした人に再表示しない（後で見つけられるように）。不要な設定は後回しにし妥当な既定値を — [HIG Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding)
- NN/g: モバイルのチュートリアルは課題の速さや成功率を上げず、むしろ難しく感じさせる — [NN/g: Mobile Tutorials](https://www.nngroup.com/articles/mobile-tutorials/)、[NN/g: Onboarding Tutorials vs. Contextual Help](https://www.nngroup.com/articles/onboarding-tutorials/)【検索抜粋のみ】

#### 3-8. Coach marks（コーチマーク）／Instructional overlay／Teaching tip
- 名称: 英 *Coach mark*、*Instructional overlay*（NN/g）、*Teaching popover*（Microsoft 系）。和「コーチマーク」【通称・日本語の出典は今回見つからず】。
- NN/g: できるだけ短く、主要タスクか変わった操作に絞る。本物の UI と見分けがつく見た目に。初めてその機能に出会う時に控えめに。簡単に閉じられ、後で呼び出せるように。あくまで「あればよい」要素 — [NN/g: Instructional Overlays and Coach Marks](https://www.nngroup.com/articles/mobile-instructional-overlay/)【検索抜粋のみ】
- Microsoft 系: Teaching popover は新機能を学ばせるための、UI の上に出る部品（タイトル・本文・主/副ボタン） — [Teaching popover](https://microsoft.github.io/coreai-design-system/components/TeachingPopover/)【検索抜粋のみ。Fluent 2 本体ではなく関連デザインシステムの記載】

### Inferences

| パターン | 和名 | OUR MEMORY 適合 | 理由（推論） |
|---|---|---|---|
| Card UI | カード型UI | **maybe** | 「On This Day」「次の記念日」「Our Story の出来事」など1件ずつ意味のある塊には good。写真グリッド自体をカードで囲むのは装飾過多で poor（プロジェクトの CLAUDE.md も「カードだらけの画面」を避けると定めている）。 |
| Grid（justified / 等幅） | グリッド | **good** | 写真の主表示。HIG の「標準の行・格子を使う」に合う。 |
| List | リスト | **good**（設定・アルバム一覧・ストレージ） | 文字情報中心の画面は grouped リストが分かりやすい。 |
| 密度の動的変更（ピンチ） | — | **maybe** | 便利だが HIG は「閲覧中のレイアウト変更に注意」。変更時に基準の写真の位置を保つアニメーションが前提。 |
| Sticky section headers | 固定見出し | **good** | 年・月・日の現在地表示。現行案と一致。`position: sticky`＋Safari 27 の scroll anchoring が追い風。 |
| Layer-cake（見出し主導） | — | **good** | Our Story や Settings は見出しで区切り、日本語・タイ語とも見出しの冒頭に要点を。 |
| F / Z pattern | F型・Z型 | **maybe** | 写真アプリは画像主体で文章走査の理論はあまり効かない。ログイン画面や空状態など文章が主の画面のみ参考程度。 |
| Progressive disclosure | 段階的開示 | **good** | 写真の詳細情報・保存状態・HDD 情報などは「情報」シートの奥へ。静けさの方針に合う。 |
| Empty state | 空の状態 | **good（必須）** | Favorites・Albums・検索結果・ゴミ箱で、理由＋次の一歩を短い文で。読み込み中に「0件」を出さない。 |
| Zero-data onboarding | 初回の空データ | **good** | 最初の思い出がない状態を、説明画面の連続ではなく「最初の1枚を見る／追加する」導線で。 |
| Coach marks | コーチマーク | **poor**（基本は不要） | 2人用で機能も少なく、効果の根拠が弱い。使うなら「ピンチで密度変更」など見えない操作1〜2個だけ、1回だけ、閉じやすく。 |

### Gaps
- Z型パターンの一次的な根拠（NN/g 等）は見つからず。一般に広く語られるが出典未確認。
- カード UI の NN/g 定義記事は取得できず。
- 「カード型UI」「スティッキーヘッダー」「コーチマーク」の日本語での標準的な定義元は見つからなかった。

---

## 4. コントロール（FAB、ツールバー、チップ／フィルターチップ、検索バーの置き場所、選択モード／複数選択バー）

### Takeaway
FAB は Material 由来で「画面で最も重要な1つの操作」用、iOS の HIG には同名の部品はない。iOS の作法では操作はツールバー（上または下、グループは3つまで、主操作は1つ）に置く。検索は「タブ」「下部ツールバー」「上部ツールバー」「内容と並ぶインライン」の4系統があり、絞り込みはスコープバー／トークン（iOS）またはフィルターチップ（Material）。

### Cited Findings

#### 4-1. FAB（Floating action button／フローティングアクションボタン）
- 名称: 英 *Floating action button (FAB)*、*Extended FAB*（ラベル付き）、*FAB menu*（M3 Expressive）。和「FAB」「フローティングアクションボタン」【通称・出典未取得】。Material 固有の部品（Apple HIG には同名の部品なし。HIG のページ一覧に該当なし）。
- Android: 最重要の操作に FAB。**同時に1つの操作だけ**。複数サイズとラベル付きの拡張形がある。Scaffold で固定しスクロール中も見せる — [Android: Layout and navigation patterns](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns)
- Android（M3 Expressive）: FAB menu は FAB から2〜6個の関連操作を浮かせて出す。拡張 FAB とは併用しない。例ではリストを下へスクロールするとトグル FAB を隠す — [Android: FAB menu](https://developer.android.com/develop/ui/compose/components/fab-menu)
- M3 Expressive では floating toolbar と FAB の組み合わせが示された — [9to5Google: M3 Expressive toolbars](https://9to5google.com/2025/05/18/material-3-expressive-toolbars/)【検索抜粋のみ】

#### 4-2. Toolbar（ツールバー）／Bottom toolbar／Floating toolbar
- 和名: **ツールバー【Apple公式和名】**（「よく使われるコマンド、コントロール、ナビゲーション、検索にアクセスできる便利なコンポーネント」） — [HIG日本語版 ツールバー](https://developer.apple.com/jp/design/human-interface-guidelines/toolbars)
- HIG: ツールバーは画面上端か下端。内容は「タイトル」「ナビゲーション（戻る・検索）」「操作」。タブバーは領域間の移動専用で別物 — [HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- HIG: 詰め込みすぎない。More メニューは本当に必要なときだけ。グループは最大3つ。文字ボタンと記号ボタンを隣接させない（1つのボタンに見える）。主操作（Done 等）は `.prominent` で1つだけ、末尾側。記号は枠なしのシステム記号を優先 — 同上
- WWDC25: 「Select」と共有アイコンのように記号と文字を同じグループにしない。主操作は別グループで色付き — [WWDC25 #356](https://developer.apple.com/videos/play/wwdc2025/356/)
- Android: Compose の horizontal floating toolbar は画面上のどこにでも浮かせられ、ナビゲーションと主要操作を並べる — [Android: Toolbar](https://developer.android.com/develop/ui/compose/components/toolbar)【本文は取得済みだが詳細未精読・検索抜粋で補足】

#### 4-3. Chips / Filter chips（チップ／フィルターチップ）、Scope bar（スコープバー）、Tokens（トークン）
- Android: チップは4種。**Assist**（作業の補助）、**Filter**（選択肢から内容を絞る。選択時チェック）、**Input**（入力値。× で削除）、**Suggestion**（最近の行動・入力に基づく提案） — [Android: Chip](https://developer.android.com/develop/ui/compose/components/chip)
- HIG: スコープバーは明確なカテゴリ間で検索範囲を絞る。既定は広い範囲から。トークンは検索語を1つの塊として表示・編集でき、後続語のフィルターとして働く。トークンは検索候補と組み合わせると学びやすい — [HIG Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)（2026-06-08 更新）
- 和名: **検索フィールド【Apple公式和名】** — [HIG日本語版 検索フィールド](https://developer.apple.com/jp/design/human-interface-guidelines/search-fields)。「チップ」「フィルターチップ」は【通称・出典未取得】。

#### 4-4. Search placements（検索の置き場所）
- HIG（iOS）の入口は3種＋α:
  - **Search as a tab（検索タブ）**: 標準タブ型（検索の着地ページで候補や発見を促す）と、ボタン外観型（タップで即キーボード、終われば元のタブへ戻る一時的な体験） — [HIG Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)
  - **Search in a toolbar**: 下部ツールバー（余裕があれば下が届きやすい。タップでキーボードの上に検索欄）か上部ツールバー（ナビゲーションバー）のボタン — 同上
  - **Inline search（スコープ検索）**: その画面の内容だけを検索・絞り込むとき、対象のリストの上に置き、スクロール時は上部ツールバーへの固定を検討 — 同上
- HIG: 入力と同時に検索開始。最近の検索や予測候補（search suggestions）を示す。結果は関連度順・分類。プレースホルダーで検索対象を示す — 同上
- Android: Compose の search bar（`SearchBar`／ドッキング型）— [Android: Search bar](https://developer.android.com/develop/ui/compose/components/search-bar)【文書は取得、詳細未精読】

#### 4-5. Selection mode / Multi-select bar（選択モード／複数選択バー）
- 名称: 英 *Selection mode*、*Edit mode*、*Contextual action bar*（Android 旧称）。和「選択モード」「複数選択」【通称・出典未取得】。
- HIG/WWDC25 で直接の部品定義は今回取得できず。関連: 操作はツールバーへ（タブバーには置かない）、記号と文字（「Select」）を同じグループにしない — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)、[WWDC25 #356](https://developer.apple.com/videos/play/wwdc2025/356/)。コンテキストメニューの項目はメイン UI（例: メールの選択時ツールバー）でも使えるように — [HIG Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus)

### Inferences

| パターン | 和名 | OUR MEMORY 適合 | 理由（推論） |
|---|---|---|---|
| FAB | フローティングアクションボタン | **poor**（閲覧専用なら）／maybe（投稿を残すなら Android 向けに） | iPhone 主体では iOS の作法（ツールバー/ヘッダー右の「＋」）の方が自然。写真の上に常時浮くボタンは静けさの方針に反する。 |
| FAB menu | FAB メニュー | **poor** | 主操作が少ない。 |
| Top toolbar（ヘッダー） | ツールバー／ナビゲーションバー | **good** | タイトル＋検索＋☁（保存状態）＋アバター。グループ3つ以内に収まっている。タイトル15文字未満の目安はタイ語で要注意。 |
| Bottom toolbar（ビューア・選択時） | 下部ツールバー | **good** | 写真ビューア（♡・共有・情報・⋯）と選択モードの操作に。タブバーと同時表示はしない（選択中はタブバーをツールバーに置き換える）。 |
| Filter chips | フィルターチップ | **maybe** | 検索結果やアルバムの絞り込み（年・投稿者・写真/動画）に。単一選択で2〜5個ならセグメントの方が簡潔。 |
| Scope bar / tokens | スコープバー／トークン | **maybe** | 検索画面で「場所」「アルバム」「人」などの範囲指定に。データ量が少ないうちは過剰。 |
| Search tab | 検索タブ | **maybe** | タブ枠が埋まるので、OUR MEMORY ではヘッダーの🔍 → 検索画面（着地ページで「最近の検索」「年」候補）の方が現行構成と両立しやすい。 |
| Inline scoped search | インライン検索 | **good**（Albums・Settings 内） | 1画面内の絞り込み。 |
| Selection mode + bar | 選択モード＋複数選択バー | **good** | 長押し/「選択」で入り、下部に操作バー、上部に「n件選択中」「キャンセル」。閲覧専用でも「お気に入り」「アルバムに追加」「共有」は残る可能性。 |

### Gaps
- M3 の FAB・チップ・トップアプリバーの最新指針（m3.material.io）、M3 Expressive の docked/floating toolbar の正式な使い分けは直接取得できず。
- iOS の選択モード（編集モード）に関する HIG の明文は今回見つけられず。

---

## 5. ビジュアルシステムの名前（Liquid Glass と半透明マテリアル、Material 3 Expressive、セーフエリア、レイアウトマージン、8ポイントグリッド、ブレークポイント／ウィンドウサイズクラス）

### Takeaway
Liquid Glass は Apple が 2025年に導入した「コンテンツの上に浮く操作層」用のマテリアルで、タブバー・ツールバー・サイドバー・シートなど機能要素だけに使い、コンテンツ層には使わない。Web では `backdrop-filter` のぼかしで「すりガラス」程度は再現できるが、屈折表現は Safari で再現困難、さらに Safari は `prefers-reduced-transparency` に未対応なので「透明度を下げる」設定を Web 側で検知できない。ブレークポイントは Android の window size class（600/840/1200/1600dp）と Tailwind 4 の既定値（640/768/1024/1280/1536px）が参照点になる。

### Cited Findings

#### 5-1. Liquid Glass（リキッドグラス）と Standard materials
- 和名: Apple 日本語版でも「Liquid Glass」（英字のまま）、ページ名は **マテリアル【Apple公式和名】** — [HIG日本語版 マテリアル](https://developer.apple.com/jp/design/human-interface-guidelines/materials)
- 定義: 「Liquid Glass forms a distinct functional layer for controls and navigation elements — like tab bars and sidebars — that floats above the content layer」。下のコンテンツが透けてスクロールして見える — [HIG Materials](https://developer.apple.com/design/human-interface-guidelines/materials)（2025-06-09 追加、2025-09-09 更新）
- 「Don't use Liquid Glass in the content layer」（スライダーやトグルの一時的な状態は例外）。コンテンツ層（アプリ背景など）は標準マテリアル — 同上
- 「Use Liquid Glass effects sparingly」。カスタムコントロールへの多用は内容から注意をそらす — 同上
- 2つの変種: **regular**（背景をぼかし輝度を調整、文字の多い部品＝アラート・サイドバー・ポップオーバー向け。多くのシステム部品はこれ）と **clear**（高透明、写真・動画など豊かなメディアの上に浮く部品向け）。clear を明るい背景の上に置くなら **35% の暗いディミング層**を検討 — 同上
- 見た目はユーザーの設定（Liquid Glass の好みの外観、**透明度を下げる**・**コントラストを上げる**）で変わる — 同上
- iOS/iPadOS は Liquid Glass に加え、標準マテリアル ultra-thin / thin / regular / thick の4種を提供 — 同上
- WWDC25: 「Liquid Glass defines a new functional layer in the UI, floating above your content」。要素はコンテンツとの明確な分離が必要 — [WWDC25 #356](https://developer.apple.com/videos/play/wwdc2025/356/)
- HIG Layout: コントロールの下に単色や半透明の背景色を敷くのではなく、scroll edge effect で浮かせる — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- iOS 27（WWDC 2026）: ユーザーが Liquid Glass の強さをスライダーで選べるようになった、Liquid Glass 採用済みアプリは再コンパイルなしで改善を受ける、と報道 — [MacRumors 2026-06-10](https://www.macrumors.com/2026/06/10/how-liquid-glass-is-changing-in-ios-27/)、[Neowin](https://www.neowin.net/news/apple-finally-brings-the-slider-for-liquid-glass-and-many-other-changes/)【検索抜粋のみ】

#### 5-2. Scroll edge effect（スクロールエッジエフェクト）、Concentricity（同心円状の角丸）
- 和名: **スクロールエッジエフェクト【Apple公式和名】** — [HIG日本語版 スクロールビュー](https://developer.apple.com/jp/design/human-interface-guidelines/scroll-views)
- HIG: 浮いている UI の下にスクロールビューがあるときだけ使う。装飾ではなく、覆ったり暗くしたりしない。1ビューに1つ。automatic スタイルを優先 — [HIG Scroll views](https://developer.apple.com/design/human-interface-guidelines/scroll-views)（2026-06-08 更新）
- WWDC25: 硬い区切り線をやわらかなぼかしに置き換える。iOS/iPadOS では soft が既定、hard は主に macOS — [WWDC25 #356](https://developer.apple.com/videos/play/wwdc2025/356/)
- WWDC25: 同心円状（concentric）の形は「親の角丸半径から余白を引いて」内側の半径を計算する。**スマホのレイアウトでは画面端との間に余分なマージンを取ったカプセル形を使う** — 同上
- HIG Toolbars: 標準部品の角丸はバーの角と同心円状。カスタム部品もそれに合わせる — [HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)

#### 5-3. Web での Liquid Glass 近似
- `backdrop-filter`: Safari 18 から接頭辞なし（`-webkit-` 付きは Safari 9 から） — [MDN BCD backdrop-filter](https://github.com/mdn/browser-compat-data/blob/main/css/properties/backdrop-filter.json)
- `prefers-reduced-transparency`: **Safari 未対応**（Chrome 118）。`prefers-contrast` は Safari 14.1、`prefers-reduced-motion` は Safari 10.1 — [MDN BCD @media](https://github.com/mdn/browser-compat-data/blob/main/css/at-rules/media.json)
- ぼかし＋彩度の「すりガラス」は広く再現可能だが、屈折（refraction）は CSS だけでは再現できず、SVG フィルターを `backdrop-filter: url()` で渡す手法は Safari で描画されない、機能検出も当てにならない、との報告。段階的に「単色/半透明 → すりガラス → 屈折（描画できる環境のみ）」とする提案 — [Frontend Masters: Liquid Glass on the Web](https://frontendmasters.com/blog/?p=6644)、[DEV: Liquid glass on the web, 6 ways](https://dev.to/devyatov/liquid-glass-on-the-web-6-ways-to-build-it-with-css-and-svg-3m07)、[buildmvpfast: backdrop-filter recipes 2026](https://www.buildmvpfast.com/blog/liquid-glass-css-backdrop-filter-recipes-2026)、[Apple Developer Forums 801694](https://developer.apple.com/forums/thread/801694)【検索抜粋のみ。ブログ・フォーラム中心】
- 高性能 Mac でもスクロールがカクつく Chrome 専用デモの報告があり、性能面の懸念 — 同上【検索抜粋のみ】

#### 5-4. Material 3 Expressive（マテリアル3エクスプレッシブ）
- 2025年5月発表の Material 3 の拡張。ナビゲーションドロワーの非推奨と展開レールへの移行、高さを抑えた flexible navigation bar、floating toolbar、FAB menu、button groups（形が変わり互いに反応するボタン群）などが報じられた — [9to5Google（ナビゲーション）](https://9to5google.com/2025/05/14/material-3-expressive-navigation/)、[9to5Google（ツールバー）](https://9to5google.com/2025/05/18/material-3-expressive-toolbars/)【検索抜粋のみ】、[Android: FAB menu](https://developer.android.com/develop/ui/compose/components/fab-menu)【一次】

#### 5-5. Safe area（セーフエリア）とレイアウトマージン
- HIG: 「A safe area defines the area within a window that isn't covered on the edge by a hardware feature or another view within the window, like a toolbar, tab bar, or status bar」。Dynamic Island 等に内容や操作を隠されないよう必須 — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- HIG: 標準の余白（margins）と読みやすい文字幅のためのレイアウトガイドがある。システム定義のセーフエリア・マージン・ガイドを尊重する — 同上
- Web: `env(safe-area-inset-*)` は Safari 11 から — [MDN BCD css/types/env.json](https://github.com/mdn/browser-compat-data/blob/main/css/types/env.json)
- Web: 小・大・動的ビューポート単位（`svh`/`lvh`/`dvh` ほか）は Safari 15.4 から — [MDN BCD css/types/length.json](https://github.com/mdn/browser-compat-data/blob/main/css/types/length.json)。定義: small＝ブラウザ UI が展開された状態、large＝格納された状態、dynamic＝その時の状態に追従。動的値は 60fps では更新されず、ブラウザにより間引き・デバウンスされる — [web.dev: The large, small, and dynamic viewport units](https://web.dev/blog/viewport-units)

#### 5-6. 8-point grid（8ポイントグリッド）
- 2026-09-09 更新の HIG Layout 本文（今回取得分）には 8pt グリッドの規定は見当たらない — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)。Material の 4dp/8dp 基準グリッドの現行文書（m3.material.io）は取得できず（→ Gaps）。

#### 5-7. Breakpoints（ブレークポイント）／Size classes（サイズクラス）／Window size classes（ウィンドウサイズクラス）
- Apple: 横・縦それぞれ compact / regular の2値。「デバイス種別や向きではなくサイズクラスでレイアウトを決める」 — [HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- Android/Material: 幅 compact <600dp（縦向きスマホの 99.96%）、medium 600–839dp、expanded 840–1199dp、large 1200–1599dp、extra-large ≥1600dp。高さ compact <480dp、medium 480–899dp、expanded ≥900dp。デバイス判定（isTablet）に使わない。large/XL はデスクトップ向けに追加された区分 — [Android: Use window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)
- Tailwind CSS 4 の既定: `--breakpoint-sm: 40rem`（640px）、`md: 48rem`（768px）、`lg: 64rem`（1024px）、`xl: 80rem`（1280px）、`2xl: 96rem`（1536px） — [tailwindcss theme.css](https://github.com/tailwindlabs/tailwindcss/blob/main/packages/tailwindcss/theme.css)

#### 5-8. iPhone Safari／ホーム画面 Web アプリの現況（2026-12）
- iOS/iPadOS 26 以降、**ホーム画面に追加したすべてのサイトが既定で Web アプリとして開く**（追加時に「Web アプリとして開く」をオフにできる）。マニフェストは必須でなくなり、インストール可能性の要件はゼロ — [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)
- `theme-color`: 「From Safari 26, the theme color is only used for installed web apps」 — [MDN BCD html/elements/meta.json（注記）](https://github.com/mdn/browser-compat-data/blob/main/html/elements/meta.json)。ブラウザ内の Safari 26 は上部バーの色を html/body の背景色から取り、端に近い fixed 要素の色にも影響されると多数報告 — [Ben Frain](https://benfrain.com/ios26-safari-theme-color-tab-tinting-with-fixed-position-elements/)、[WebKit Bug 301756](https://bugs.webkit.org/show_bug.cgi?id=301756)、[Apple Developer Forums 801239](https://developer.apple.com/forums/thread/801239)【検索抜粋のみ】
- `@media (display-mode: standalone)`: iOS Safari 12.2 から — [MDN BCD @media](https://github.com/mdn/browser-compat-data/blob/main/css/at-rules/media.json)
- Safari 27.0 は新機能より品質重視（WWDC26 で 525 件の修正と説明、正式版では約850件と報道） — [WebKit: News from WWDC26](https://webkit.org/?p=17967)、[9to5Mac 2026-09-17](https://9to5mac.com/2026/09/17/webkit-blog-breaks-down-whats-new-with-safari-27-for-developers-including-mcp-support/)【検索抜粋のみ】

### Inferences
- **Liquid Glass の Web 近似は「控えめに、操作層だけ」なら maybe、全面的には poor。** 根拠: HIG 自身が「控えめに」「コンテンツ層に使わない」と言い、Web では屈折が Safari で出ず、`prefers-reduced-transparency` を Safari で検知できないため「透明度を下げる」利用者に配慮できない。OUR MEMORY ではタブバー・ヘッダー・ビューアの操作だけに、十分に不透明（文字の読みやすさ優先）な `backdrop-filter: blur() saturate()` を使い、アプリ内設定（例: 「すりガラス効果を減らす」）か `prefers-contrast: more` で単色に切り替えるのが安全。写真の上のボタンは HIG の clear 変種＋35%ディミング層の考え方（暗い下敷き）を借りると読みやすい。iOS 27 で利用者が Glass の強さを選べるようになった（報道）ことからも、「強いガラス」を Web で再現する必要は薄い。
- **特定製品の見た目の模倣は避ける**: Liquid Glass は Apple の OS UI と強く結びついた表現であり、Web で「iOS そっくり」を狙うと OS 更新（iOS 27 の調整など）で古びる。OUR MEMORY の「温かい・懐かしい」トーンには、紙・アイボリーの不透明な面＋柔らかい影の方が合う可能性が高い（デザイン判断）。
- **Scroll edge effect の Web 版**: ヘッダー下端に短いグラデーション（背景色→透明）や軽いぼかしを置く手法で近似できる（推論）。硬い区切り線より静かな印象。
- **Concentricity**: 角丸は「外側半径 − 内側余白 = 内側半径」で計算すると、カード内の写真やボタンの角が揃い、落ち着いて見える（WWDC25 の考え方を Web の CSS 変数で再現可能）。
- **Material 3 Expressive**: Android 利用時の違和感を避ける参考にはなるが、OUR MEMORY の主対象は iPhone で、トーン（落ち着き）も Expressive の「弾む・形が変わる」方向とは逆。**参考程度（maybe）**。
- **セーフエリア**: `viewport-fit=cover`＋`env(safe-area-inset-*)` を、タブバー下端・ヘッダー上端・全画面ビューアの操作群・ボトムシート下端に必ず適用（good・必須）。
- **高さ**: 画面いっぱいの領域は `100dvh` より `100svh`（初期表示で欠けない）を基本に、ボトムシートの最大高は `svh` 基準、など用途で使い分ける（動的値は更新が間引かれるため、スクロール中に高さが変わる要素へ `dvh` を多用しない）。
- **ブレークポイント案**（推論）: スマホ <600px（タブバー）、600〜1199px（ナビゲーションレール or アイコン＋短いラベルのサイドバー）、≥1200px（フルサイドバー。現行案と一致し、Android の large 区分とも一致）。Tailwind 4 既定の `lg`(1024)/`xl`(1280) とはずれるため、`--breakpoint-*` を上書きして 600/840/1200 に揃えると Material・Apple の考え方と整合しやすい。
- **8ポイントグリッド**: 根拠文書は今回確認できないが、余白を 4 の倍数（4/8/12/16/24/32）に揃える運用は Tailwind 4 の spacing（既定 0.25rem 刻み）とも相性が良い（推論・要確認）。
- **iPhone Safari の色**: ブラウザ内では `theme-color` が効かないため、`html`/`body` の背景色をアプリの地色（アイボリー等）に設定し、上下端に濃い色の fixed 要素を置かないと、Safari の UI が意図しない色になりにくい（報告ベースの推論・実機確認要）。

### Gaps
- iOS 27 の Liquid Glass 変更（スライダー等）の Apple 一次資料（WWDC26 セッション、HIG の差分）は取得できず、報道のみ。
- Material 3（m3.material.io）のレイアウト・余白（マージン16/24dp 等）・4dp/8dp グリッドの現行値は直接確認できず。
- iOS で「透明度を下げる」設定を Web から検知する方法は、`prefers-reduced-transparency` 未対応のため現状なし（BCD 上）。今後の Safari 対応予定は不明。
- Safari 26/27 のブラウザ表示時に、ページ側の `position: fixed; bottom: 0` のタブバーと Safari の浮遊タブバーがどう重なるかの公式説明は見つからず、実機確認が必要。

---

## 6. 小さな個人アプリ（主要4〜6セクション、スマホ主体＋PC）での良い実践

### Takeaway
「スマホ: 下部タブバー（3〜5、ラベル付き、移動専用）＋上部ヘッダー（大きなタイトル→縮小、右に少数の操作）／PC: 常時表示のサイドバー（中間幅はレール）」「詳細は階層ナビゲーション」「短い作業はシート、写真は全画面」「取り消せる操作は確認なし＋Undo スナックバー」「状態はバナー」「空の状態を丁寧に」が、Apple・Google・NN/g の指針を重ねたときの共通解。ハンバーガー、FAB、コーチマーク、強い Liquid Glass 模倣は、この規模・トーンでは優先度が低い。

### Cited Findings
- タブバーは移動専用・常時表示・ラベル付き・隠さない・無効化しない・More タブを避ける — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- ナビゲーションバーは3〜5、大画面ではレール。ドロワーは5超でも理想的でない — [Android: Layout and navigation patterns](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns)
- iOS/iPadOS ではまずタブバーを検討し、広い空間ではサイドバーへ。機能はサイズで変えない — [HIG Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars)、[HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- 隠れたナビゲーションは発見率がほぼ半減【旧・検索抜粋のみ】 — [NN/g](https://www.nngroup.com/articles/hamburger-menus/)
- 取り消せる操作にアラートを出さない — [HIG Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)。Undo 付きスナックバーの例 — [Android: Snackbar](https://developer.android.com/develop/ui/compose/components/snackbar)
- ポップオーバーは compact 幅で使わない — [HIG Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers)
- オンボーディングは任意・短く・文脈ヒント中心 — [HIG Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding)
- 空の状態は理由と次の一歩を示す — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)、[NN/g: Empty States](https://www.nngroup.com/articles/empty-state-interface-design/)【検索抜粋のみ】
- 色鮮やかなコンテンツの上ではタブバー・ツールバーは単色寄りに — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)、[HIG Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- iOS 26 以降、ホーム画面に追加したサイトは既定で Web アプリとして開く — [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)

### Inferences

#### 6-1. OUR MEMORY への総合適合一覧（1行判定）
| パターン（英／和） | 判定 | 一言理由 |
|---|---|---|
| Tab bar／タブバー | good | 4〜5セクションをスマホで1タップ、iOS・Android 共通の型 |
| タブバー中央の「＋」操作 | poor | HIG が「タブバーに操作を置かない」と明記 |
| Large title／大きなタイトル | good | 落ち着いた見出し、スクロールで縮小 |
| Navigation stack／階層ナビゲーション | good | 浅い階層。standalone 用に画面内の戻るボタン必須 |
| Sidebar／サイドバー（PC） | good | 全項目常時表示、現行案と一致 |
| Navigation rail／ナビゲーションレール（中間幅） | maybe | iPad・狭い PC 窓に有効、ラベル長に注意 |
| Drawer・Hamburger／ドロワー・ハンバーガーメニュー | poor | 少数セクションを隠す理由がない |
| Split view／分割ビュー | maybe | PC の Albums・Settings 限定 |
| Breadcrumbs／パンくずリスト | poor | 階層が浅い |
| Segmented control／セグメントコントロール | good | 2〜5個の表示切替に最適 |
| Top tabs／上部タブ | maybe | セグメントで足りることが多い |
| Full-screen modal／全画面（写真ビューア） | good | 写真・動画に最適と HIG が明記 |
| Sheet with detents／シート（ハーフモーダル） | good | 共有・絞り込み・情報 |
| Popover／ポップオーバー | maybe | PC のみ |
| Menu／メニュー（⋯） | good | 少数の副次操作 |
| Context menu／コンテキストメニュー（長押し） | maybe | 主 UI と重複必須、iOS 標準の長押しとの競合に注意 |
| Action sheet／アクションシート | good | 破壊的操作の選択肢 |
| Alert／アラート | maybe | 取り消せない操作だけ |
| Snackbar + Undo／スナックバー（取り消し付き） | good | 確認ダイアログの代わり。表示時間は長めに |
| Toast／トースト（情報） | good | 完了通知のみ、エラーには使わない |
| Banner／バナー（お知らせ帯） | good | 容量・接続・オフラインなど持続状態 |
| Tooltip／ツールチップ | poor（スマホ）/ maybe（PC） | タッチにホバーなし |
| Inspector／インスペクタ | maybe | PC ビューアの情報パネル |
| Card UI／カード型UI | maybe | 意味ある1件（On This Day 等）だけ |
| Grid／グリッド | good | 写真一覧の基本 |
| Sticky headers／固定見出し | good | 年月日の現在地 |
| F/Z pattern | maybe | 文章主体の画面のみ参考 |
| Progressive disclosure／段階的開示 | good | 静けさを保つ |
| Empty state／空の状態 | good（必須） | 各一覧・検索・ゴミ箱 |
| Coach marks／コーチマーク | poor | 効果の根拠が弱い。使うなら1〜2個だけ |
| FAB／フローティングアクションボタン | poor | iOS 主体・閲覧中心に合わない |
| Toolbar／ツールバー（上・下） | good | ヘッダー操作、ビューア・選択時の下部操作 |
| Filter chips／フィルターチップ | maybe | 検索・絞り込みが増えたら |
| Search（ヘッダー🔍→検索画面＋候補） | good | 現行構成と両立、最近の検索・年で候補 |
| Selection mode／選択モード | good | 長押し/「選択」、選択中は下部に操作バー |
| Liquid Glass 近似（backdrop-filter） | maybe（控えめ）/ poor（全面） | 操作層だけ・十分不透明に。Safari で透明度低減を検知不可 |
| Material 3 Expressive | maybe | Android 利用時の参考のみ、トーンが異なる |
| Safe area 対応 | good（必須） | ノッチ・ホームインジケータ・浮遊 UI |
| Window size classes 準拠のブレークポイント | good | 600/840/1200 で整理 |

#### 6-2. 現行の SCREEN_SPECIFICATION（2026-12-07）との照合（推論）
- 依頼文では「閲覧専用（書き込み・コメントなし）」とあるが、現行仕様にはタブバー中央の「＋（投稿）」、Memory Notes の入力欄、投稿シート（S03）、複数選択の「ゴミ箱へ」等が残っている。**閲覧専用に確定するなら「＋」タブは削除**し、タブバーは Memories / Albums / Our Story / Favorites の4項目（HIG・Android の3〜5の範囲）にするのが最も素直。投稿を残す場合でも、HIG に従えば「＋」はタブバーではなくヘッダー右（ツールバー項目）や空の状態の主ボタンへ移すのが正攻法。
- ヘッダー右の ☁（Storage）とアバター（Settings）は、ツールバーの「末尾側に重要項目」「グループ3つまで」に収まり good。ただし ☁ が状態で色・形を変えるのは「バッジは重要情報だけ」の考え方に沿って、要対応時のみ目立たせるのが良い（現行案の方針と一致）。
- 「トースト 3秒」は、Undo を伴うものには短すぎる可能性が高い（NN/g の見落とし事例、Compose/Angular の既定）。情報だけのトーストは3〜4秒、Undo 付きは長め（または手動で閉じるまで）に分けるのが無難。
- お知らせ帯（バナー）を持続状態に、トーストを一過性の完了に、という現行の役割分担は Fluent の Message bar／Toast の区分と一致し good。
- PC 1200px 以上でサイドバーという現行の閾値は、Android の large 区分（1200dp）と一致。600〜1199px の扱い（iPad・狭い窓）が未定義なら、レール型の中間レイアウトを足すと隙間が埋まる。
- タイ語は文字が長くなりやすい。タブラベルを「1語」（HIG）に保つため、英語セリフ体の名前＋小さな現地語、という現行の二段表記は文字溢れ対策として理にかなうが、`aria-label` は表示言語に合わせる必要がある（推論）。

#### 6-3. Web/PWA 実装の要点（iPhone Safari、2026-12、推論を含む）
- モーダル系は `<dialog>.showModal()` を基本に（Safari 15.4+）。外側タップで閉じる `closedby="any"` は Safari 27.3 がまだベータのため、当面は自前のクリック判定で補う。
- 軽いメニュー・PC のポップオーバーは `popover` 属性（Safari 17+）＋CSS アンカー配置（Safari 26+）。開閉ボタンは `command`/`commandfor`（Safari 26.2+）で JS を減らせるが、古い iOS への配慮が要るなら `popovertarget` を併用。
- タブバー・ヘッダー・ボトムシートの余白は `env(safe-area-inset-*)`、全高は `svh` 中心。
- 画面遷移は View Transitions（Safari 18/18.2+）で「階層を進む/戻る」の方向を表現できるが、`prefers-reduced-motion`（Safari 10.1+）で控えめに。
- ブラウザ内（非インストール）表示では `theme-color` が効かないので、`html`/`body` 背景をアプリの地色に。インストール版では `theme-color` が使われる（BCD 注記）。
- standalone では戻る UI をブラウザに頼れないので、すべての下層画面に「‹」戻るボタン、すべてのモーダルに閉じるボタンを置く。

### Gaps
- 2人用・閲覧中心の写真アプリに特化したナビゲーションのユーザビリティ研究は見つからなかった（一般指針からの推論）。
- タイ語ラベルの実際の幅（タブバー・ヘッダー）に関する定量的な指針は未調査。実機・実フォントでの確認が必要。
- NN/g の記事群は本文を取得できず、検索抜粋のみ。数値（発見率半減など）は2016年発表の旧データ。
- Fluent 2・M3 公式サイトは本文未取得。これらのドメイン（m3.material.io、www.nngroup.com、fluent2.microsoft.design ほか）を許可すれば一次確認が可能。
