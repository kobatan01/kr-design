# インタラクションデザインとマイクロインタラクション：操作への反応（押す・待つ・成功・失敗・喜び）と、Web/PWA での実装（2026年12月時点）

> 調査日: 2026-12-10。対象の3つのアプリ: (1) **OUR MEMORY**（2人用の非公開 PWA。写真・動画、LINE 風のチャット、写真へのコメントと絵文字リアクション、カレンダー、地図。iPhone 優先。日本語とタイ語。太い黒のゴシック＋白いカード＋黒いボタン）、(2) **KR EDGE**（個人の FX 取引の記録・分析。Next.js の Web とデスクトップの端末画面。数字が多い）、(3) **タイスタ**（個人のタイ語学習 PWA。レッスン・単語・SRS 復習・発音チェック。画面は日本語）。
>
> **表記**
> - ✅ = ページ本文を取得して読んだ出典。今回 ✅ なのは次の 8 件だけ: Apple HIG「Feedback」「Loading」「Progress indicators」「Buttons」（developer.apple.com の JSON 版）、web.dev「Interaction to Next Paint (INP)」「Building a toast component」「Offline UX design guidelines」、WebKit ブログ「Web Push for Web Apps on iOS and iPadOS」。npm レジストリの canvas-confetti のメタデータ（版と展開サイズ）も直接読んだ。
> - ❓ = 検索結果の抜粋・要約だけで確認した内容（元のページは開けていない）。重要な判断の前に原文を確認すること。
> - 「3つのアプリへの応用」と【判断】は調査者の推論で、出典ではない。
>
> **ネットワークの制限**: この環境からは nngroup.com、m3.material.io、developer.mozilla.org、w3.org、react.dev、motion.dev、lawsofux.com、smashingmagazine.com、css-tricks.com、blog.duolingo.com、about.instagram.com、bundlephobia.com に接続できなかった（セッションのネットワーク設定で許可されていない）。これらの内容はすべて検索抜粋（❓）。NN/g・Material 3・MDN の原文確認が必要なら、これらのホストをセッションのネットワーク設定で許可する必要がある。
>
> **既存ノートとの分担（重複しない）**: 次の内容は `docs/research_notes/UIの配置と動きのパターン/` の 2 つのノートにすでにあるので、ここでは繰り返さず参照だけする。
> - motion_transitions.md: 画面遷移の名前（container transform など）、M3/Apple のイージング・長さ・スプリングのトークン、NN/g の「アニメーションは 100〜500ms」、Saffer の4要素の**定義だけ**（4-7）、ハートの拡大（4-7）、数字のカウントアップ（4-8）、スケルトン/シマーと blur-up/LQIP の**基本**（4-9, 4-10）、`prefers-reduced-motion`・WCAG 2.3.3/2.2.2（5章）、View Transitions・`@starting-style`・`linear()`・WAAPI・Motion の大きさ（LazyMotion 約 4.6kb など）・FLIP・`transform/opacity` の性能規則・Safari の 60fps 制限（6章）。
> - gestures.md: タップ・長押し・スワイプ等の名前、iOS の 350ms タップ遅延と `touch-action: manipulation`（P01）、引っ張って更新（P22）とラバーバンド（P23）、**iOS Web の触覚（Vibration API 非対応、`<input type=checkbox switch>` の抜け道と iOS 26.5 での制限）**、Apple の触覚の種類と HIG の原則、Pointer Events・`touch-action`・`overscroll-behavior`、ジェスチャー系ライブラリ。
>
> **未完了・弱いところ（各章の Gaps に詳細）**: NN/g・Material 3・MDN・W3C の本文はどれも読めていない（すべて ❓）。0.1/1/10 秒の正確な文言、M3 の disabled の 38%、WCAG 2.2.1/4.1.3 の原文、Saffer の細かい原則、NN/g の「喜び（delight）」の理論、トースト系ライブラリと Lottie/Rive のランタイムの gzip 後の大きさ、Duolingo の効果音の設計は未確認のまま。途中で利用上限による中断が1回あった。

このノートが足すもの: 応答時間の科学（0.1/1/10 秒、Doherty 400ms、INP 200ms、React の 300ms）、操作の状態の一覧と M3 の state layer の数値、iOS Safari の `:active`／hover の癖、読み込み表示の使い分けの根拠（Apple の進捗ガイド、Viget の実験、labor illusion）、楽観的 UI（`useOptimistic`、Instagram の3原則）、オフライン表示、トースト/スナックバーの時間とアクセシビリティ、元に戻す vs 確認、インライン検証、バッジ（iOS 16.4 の Badging API）、既読（LINE の由来）、Duolingo の数値、音（`navigator.audioSession`）、お祝い用ライブラリの大きさ。

---

## 1. マイクロインタラクションの枠組みと、小さな反応が「気持ちよさ」を決める理由（Saffer・応答時間の限界・Doherty・INP・体感速度）

### Takeaway
「気持ちいいアプリ」の正体の大部分は**時間**である。**0.1 秒以内に何かが変わる（押した感じ）→ 1 秒以内に結果か「進んでいる」合図 → 10 秒を超えるなら進捗と取り消し**、という階段に、すべての反応を当てはめる。Web では Google の INP（操作から次の描画まで）が **200ms 以下で「良い」**とされ、これが「押したのに反応がない」を測る実用の物差しになる。Saffer の4要素（trigger / rules / feedback / loops & modes）は、この時間の階段の上に「何を・いつ・何回見せるか」を設計する道具。

### Cited Findings

#### 1-1. 応答時間の3つの限界（Nielsen, 0.1 秒 / 1 秒 / 10 秒）
- NN/g の「3つの応答時間の限界」は、遅い応答では「待ちがもうすぐ終わる」ことをアニメーションで示し、**長い遅れには percent-done（何％終わったか）表示**を使う、と要約されている ❓ — [NN/g: Progress Indicators（検索抜粋）](https://nngroup.com/articles/progress-indicators)、[NN/g video: The 3 Response Time Limits in Interaction Design（検索抜粋）](https://www.nngroup.com/videos/3-response-time-limits-interaction-design/)、[NN/g video: Mask Interaction Delays with Progress Indicators（検索抜粋）](https://www.nngroup.com/videos/progress-indicators/)
- 応答が **10 秒を超えるときは進捗表示（できれば percent-done のバー）を出す**、という Nielsen の記述が、Nielsen 自身のブログ（UX Tigers）に再掲されている ❓ — [UX Tigers: Progress indicators（検索抜粋）](https://www.uxtigers.com/post/progress-indicators)。10 秒が「注意を作業に保てる限界」だという Nielsen の研究を Smashing Magazine も引いている ❓ — [Smashing Magazine: Best Practices For Animated Progress Indicators（2016、検索抜粋）](https://www.smashingmagazine.com/2016/12/best-practices-for-animated-progress-indicators)
- 0.1 秒が「直接動かしている」と感じる限界であることは、既存ノート motion_transitions.md の 2-6 に記載済み（SAP Fiori・Val Head 経由）。
- 【未確認】よく引かれる「2〜10 秒は looped（くるくる）、10 秒以上は percent-done」の正確な境目は、NN/g の本文で確認できなかった（Gaps）。

#### 1-2. Doherty threshold（ドハティのしきい値, 400ms）
- 出典は Walter J. Doherty と Ahrvind J. Thadani の IBM 技術報告「The Economic Value of Rapid Response Time」（1982）。それまで「2 秒」とされていた目標を **400ms** にし、応答が速くなると生産性が応答時間の短縮以上に上がった、とされる ❓ — [Laws of UX: Doherty Threshold（検索抜粋）](https://lawsofux.com/doherty-threshold/)、[Computer History Museum のアーカイブ資料（検索抜粋）](https://archive.computerhistory.org/resources/access/text/2024/03/102751398-05-01-acc.pdf)、[O'Reilly: Laws of UX, Chapter 10（検索抜粋）](https://oreilly.com/library/view/laws-of-ux/9781492055303/ch10.html)
- 批判: 400ms ちょうどで注意が切れるという研究はなく、「普遍的な定数」ではなく実用の目安だ、という指摘（Kent Beck）❓ — [Kent Beck: The Precious Eyeblink（検索抜粋）](https://newsletter.kentbeck.com/p/the-precious-eyeblink?open=false)
- 原典（1982 年の報告書）は本調査で読めていない。数字は二次資料による ❓。

#### 1-3. INP（Interaction to Next Paint）＝ Web で「押したら反応する」を測る物差し
- しきい値（ページ読み込みの **75 パーセンタイル**、モバイルと PC は別々に集計）: **良い = 200ms 以下、改善が必要 = 200〜500ms、悪い = 500ms 超** ✅ — [web.dev: Interaction to Next Paint (INP)](https://web.dev/articles/inp)
- 中身は3つ: **input delay**（イベント処理が始まるまで）、**processing duration**（処理そのもの）、**presentation delay**（処理が終わってから画面に出るまで）✅ — 同上
- 「ブラウザは視覚的な反応を、次に描く frame で見せる」。INP は「次の描画がどれだけ妨げられたか」を測り、ネットワークの取得などの最終的な結果は測らない ✅ — 同上。→ つまり**「押した直後の見た目の変化」さえ速ければ、通信が遅くても INP は良くなる**。
- 計測用の JS（web-vitals）は、ページを離れるときに操作の **98 パーセンタイル**を取り、50 回の操作ごとに最も遅い1回を除外する ✅ — 同上。記事の公開は 2022-05-06、最終更新 2025-09-02 ✅ — 同上。

#### 1-4. React の Suspense の「300ms のまとめ表示」
- React は、待っていた中身の準備ができても、**最後に fallback（読み込み表示）が出た／入れ替わった時から 300ms たつまで**表示を待つ（定数 `FALLBACK_THROTTLE_MS`）。画面がちらちら入れ替わる（thrash）のを防ぐため。以前は 500ms だった ❓ — [ecosistemastartup.com の解説（検索抜粋）](https://ecosistemastartup.com/?p=125956)、[React 19.3.1 のソース解説（juejin、検索抜粋）](https://juejin.cn/post/7697136186276495370)、[facebook/react PR #26802（検索抜粋）](https://redirect.github.com/facebook/react/pull/26802)
- React 19.0.0 でこの抑制が効きすぎるという issue がある ❓ — [facebook/react issue #31819（検索抜粋）](https://github.abyssskb.workers.dev/facebook/react/issues/31819)
- 最新の React（19.3 系）で今も 300ms かは、ソースで未確認（Gaps）。

#### 1-5. Saffer の4要素の「使い方」（定義は既存ノート 4-7）
- 4要素の定義（trigger・rules・feedback・loops and modes）と出典は motion_transitions.md 4-7 を参照（[O'Reilly: Microinteractions](https://www.oreilly.com/library/view/microinteractions/9781449342760/)）。
- Apple HIG の Feedback は、フィードバックが伝えるものを「今の状態」「大事な操作の成否」「悪い結果になりうる操作への警告」「間違いを直す機会」の4つに分け、**「情報の重要さに、伝え方（の強さ）を合わせる」**のが最も効果的だとする。状態は受け身の形で（見たいときに見られるように）、データが失われる警告は割り込んで出す ✅ — [Apple HIG: Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)
- 同 HIG: 「色・文字・音・触覚」の複数の手段で伝えると、消音中・画面を見ていない・VoiceOver の人にも届く。状態は対象のすぐ近くに出す。アラートは多用すると効かなくなる。**大事な操作の完了だけを確認表示し、たいていは「失敗したときだけ知らせれば足りる」**（人は成功を期待しているから）✅ — 同上

#### 1-6. 「待ち」は短くするだけでなく、見せ方で価値が変わる（labor illusion）
- Buell & Norton「The Labor Illusion: How Operational Transparency Increases Perceived Value」（Management Science 57(9), 2011, pp.1564–1579）: サイトが「努力していること」を見せる（operational transparency）と、**同じ結果でも、すぐ結果が出るサイトより待ちの長いサイトのほうが好まれることがある**。旅行予約と出会い系の 5 つの実験。努力の知覚が「お返しの気持ち（reciprocity）」を生む ❓ — [INFORMS（検索抜粋）](https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.1110.1376)、[IDEAS/RePEc（検索抜粋）](https://ideas.repec.org/a/inm/ormnsc/v57y2011i9p1564-1579.html)
- 効果量や限界条件は抜粋では分からない（Gaps）。

### Inferences
- **時間の予算（3つのアプリ共通の目安、推論）**:
  - 0〜100ms: 押した見た目（`:active`・state layer・少し縮む）。ここは**ネットワークを待たずに必ず出す**。
  - 100〜400ms: 楽観的な結果（いいね・送信済みの吹き出し・チェック）を出しきる。Doherty の 400ms を「操作→意味のある結果」の上限に使う。
  - 400ms〜1s: 何も出さないか、ボタン内の小さな進行表示（Apple のボタン内 activity indicator）。**React の 300ms と合わせ、「すぐ終わる待ち」に読み込み表示を一瞬だけ出して消す（ちらつき）を避ける**。
  - 1〜10s: スケルトン or 不定のスピナー＋「何をしているか」の短い文。
  - 10s 超: 進捗バー（何％・残り時間）＋取り消し／後で続ける。
- **INP を「気持ちよさの KPI」に**: 3つとも Next.js なので、Vercel の Speed Insights などで INP を見れば「押したのに反応しない」を数値で追える（推論。Vercel 側の機能は本調査で未確認）。
- labor illusion は「わざと遅くする」根拠ではなく、「どうしても待つ処理（例: 発音の判定、取引の集計）では、何をしているかを段階で見せると不満が減る」根拠として使うのが妥当。

#### 3つのアプリへの応用（1章）
- **OUR MEMORY**: チャット送信・リアクション・コメントは「100ms 以内に吹き出し/絵文字が出る」を必須に（楽観的 UI、3章）。写真のアップロードは 10 秒を超えうるので、枚数と％の進捗＋「あとで続けても大丈夫」の文。HIG に従い、成功は静かに（送信済みの小さな印だけ）、失敗だけはっきり。
- **KR EDGE**: データの多い画面ほど INP が悪化しやすい（フィルター変更で大きな表を再描画するなど）。入力への反応（選択状態の変化）を先に描き、重い再計算は `useTransition`／`useDeferredValue` で後ろに回す（推論）。集計に数秒かかる分析は「取引 1,240 件を読み込み中 → 損益を計算中」と段階を出す（labor illusion の良い使い方）。
- **タイスタ**: 解答ボタンを押した瞬間の正誤表示は 100ms 以内（ローカルで判定できる）。発音チェックのようにサーバや音声処理で数秒かかるものは「録音 → 判定中 → 結果」の段階表示。SRS の「次のカード」は先読みしておき、0 待ちにする（Instagram の「先に読み込む」、3章）。

### Gaps
- NN/g の「Response Times: The 3 Important Limits」「Progress Indicators」の本文は取得できず（nngroup.com が許可されていない）、0.1/1/10 秒の正確な文言と「2〜10 秒は looped」の境目は未確認。
- Doherty & Thadani（1982）の原典は未読。
- React 19.3 系の `FALLBACK_THROTTLE_MS` の現在の値はソース未確認。
- Saffer の本にある細かい原則（例: "Don't start from zero"、"Bring the data forward"、signature moment など）は、今回出典を取得できなかったので本文に載せていない。

---

## 2. 操作の状態（hover / pressed / focus / selected / disabled / dragged）と押したときの反応、タッチでの hover、触覚

### Takeaway
すべての押せる部品に、少なくとも **既定・hover（マウスのみ）・pressed・focus-visible・disabled** の5状態を用意する。Apple は「独自のボタンには必ず押した状態を付ける。ないと反応がないように感じる」と明言し、当たり判定は **44×44pt 以上**。Material 3 は状態を「state layer（色を薄く重ねる層）」で表し、**hover 8%・focus 10%・pressed 10%・dragged 16%** の不透明度を使う。iOS Safari では `:active` がそのままでは付かないことがあり、hover が「くっついたまま」になる癖があるので、`@media (hover: hover)` と `touchstart` の空リスナーで対処する。触覚は iPhone の Web ではほぼ使えない（gestures.md 参照）ので、見た目で補う。

### Cited Findings

#### 2-1. Apple HIG: 押した状態と当たり判定
- 「As a general rule, a button needs a hit region of at least **44x44 pt** — in visionOS, 60x60 pt」✅ — [Apple HIG: Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)
- 「**Always include a press state for a custom button.** Without a press state, a button can feel unresponsive, making people wonder if it's accepting their input.」✅ — 同上
- システムのボタンは、操作の状態・アクセシビリティ・外観の変化を最初から持っている ✅ — 同上
- **ボタン内の activity indicator**（iOS/iPadOS）: すぐ終わらない操作では、ボタンの中に回転表示を出し、文言も変える（例: 「Checkout」→「Checking out…」）。画像があれば隠す ✅ — 同上
- **破壊的な操作**: 破壊的なボタンはシステムの赤。「たとえ一番選ばれそうでも、破壊的な操作に primary（目立つ）役割を与えない。目立つボタンは読まずに押されることがあるため」✅ — 同上
- visionOS ではシステムが触覚を出さないため、標準コントロールの「聞き慣れた音」が特に大事 ✅ — 同上。HIG の更新履歴: 2025-12-16「Liquid Glass 向けに更新」、2025-06-09「ボタンのスタイルと内容」✅ — 同上

#### 2-2. Material 3: state layer（状態の層）の不透明度
- M3 の状態の層の不透明度（Flutter が M3 のトークンから生成するデータ）: **hover 0.08、focus 0.10、pressed 0.10、dragged 0.16**。古い版では focus と pressed が 0.12 だった（新しい版で 0.10 に）❓ — [Flutter の gen_defaults/data/state.json（検索抜粋）](https://flutter.googlesource.com/mirrors/flutter/+/ab928834af66c8fc64c5295d2bc622f7a331e0d7/dev/tools/gen_defaults/data/state.json)、[旧版（検索抜粋）](https://flutter.googlesource.com/mirrors/flutter/+/a5d5cd7a7bc6b77f438e3bf427b415e8dd915cfb/dev/tools/gen_defaults/data/state.json)
- 無効（disabled）の部品は hover・focus・drag・press を受けない、という一般的な指針 ❓ — 同上の検索結果。**disabled の「中身 38%・容器 12%」の数値は今回の検索で確認できなかった**（Gaps）。
- ほかの企業のデザインシステムは別の値を使う（例: eBay は pressed 8%）❓ — [eBay Playbook: Interaction states（検索抜粋）](https://playbook.ebay.com/foundations/interaction-states)
- Material 2 の「states」ページ（m2.material.io/go/design-states）も検索で出たが本文未確認 ❓ — [Material 2: States（検索抜粋）](https://m2.material.io/go/design-states)
- **M3 Expressive（2025）の「押すと形が変わる」**: Google の Wear OS 向けの紹介（2025-08）は、流れるような動きは主に **shape morphing（形の変形）** で作るとし、例として「9 のボタンを押すと左端が左へ伸び、8 のボタンが幅を縮めて場所をあける」を挙げる ❓ — [Android Developers Blog: Introducing Material 3 Expressive for Wear OS（2025-08、検索抜粋）](https://android-developers.googleblog.com/2025/08/introducing-material-3-expressive-for-wear-os.html?hl=ja)。Flutter の第三者パッケージは「押すとスプリングで角丸が縮む（squish）、hover で広がる、トグルで形が変わる、押したボタンが広がり隣が縮む」と説明 ❓ — [pub.dev: m3e_buttons（検索抜粋）](https://pub.dev/packages/m3e_buttons)。Jetpack Compose の material3 1.5 に、押したときの形の変形（実験的・明示的に有効化）があり、例のスプリングは damping ratio 0.4・stiffness 900、というブログの説明 ❓ — [DEV: Spice up your Compose button（検索抜粋）](https://dev.to/hyuwah/spice-up-your-compose-button-23i5)。公式の仕様ページは未確認。

#### 2-3. iOS Safari の `:active` と hover の癖
- iOS Safari は、要素（または祖先）に touch のイベントリスナーがないと `:active` を付けないことがある。よくある対処は `document.addEventListener('touchstart', () => {}, { passive: true })` か `<body ontouchstart="">` ❓ — [WebKit Bug 138816 ほか（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=138816)、[privacy.sexy の MobileSafariActivePseudoClassEnabler.ts（検索抜粋）](https://codeclimate.com/github/undergroundwires/privacy.sexy/src/presentation/bootstrapping/Modules/MobileSafariActivePseudoClassEnabler.ts/source)、[Apple: Safari Web Content Guide – Handling Events（旧資料、検索抜粋）](https://developer.apple.com/library/ios/DOCUMENTATION/AppleApplications/Reference/SafariWebContent/HandlingEvents/HandlingEvents.html)
- まだ完全には直っていない報告: 2024 年に「iOS / Safari 17.6.1 でボタンに `:active` が付かない」、2026 年に「スクロール中に `:active` が壊れる」という WebKit の報告がある ❓ — [WebKit Bug 281755（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=281755)、[WebKit Bug 310540（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=310540)
- クリックの対象にならない要素で `:active` が外れない、という報告（2021）❓ — [WebKit Bug 221366（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=221366)
- **sticky hover**: iOS ではタップ後に `:hover` が残る（「:hover is sticky on iOS」という WebKit の報告）。`@media (hover: hover)` で hover のスタイルを包むのが一般的な対策 ❓ — 同上の検索結果（対策は検索要約による。仕様の確認は Gaps）
- 灰色のタップ強調を消して自前の `:active` を使うには `-webkit-tap-highlight-color` ❓ — 同上の検索結果
- web.dev「Add touch to your site」にも関連の解説がある ❓ — [web.dev: Add touch to your site（検索抜粋）](https://web.dev/articles/add-touch-to-your-site.md.txt)

#### 2-3b. `:focus-visible` と hover/pointer のメディアクエリの対応（2026 年時点）
- `:focus-visible`: **Safari 15.4 で対応**（Apple のリリースノート「ブラウザが描くときだけフォーカスの印をスタイルする」）。caniuse は iOS Safari を「3.2〜14.8 非対応、15〜15.3 は既定で無効、15.4 以降対応」とする ❓ — [Apple: Safari 15.4 Release Notes（検索抜粋）](https://developer.apple.com/documentation/safari-release-notes/safari-15_4-release-notes)、[WebKit: New WebKit Features in Safari 15.4（検索抜粋）](https://webkit.org/blog/12445/new-webkit-features-in-safari-15-4/)、[caniuse: :focus-visible（検索抜粋）](https://caniuse.com/css-focus-visible)、[Igalia: :focus-visible is shipping in Safari/WebKit（2022-04-08、検索抜粋）](https://blogs.igalia.com/mrego/2022/04/08/focus-visible-is-shipping-in-safari-webkit/)
- `@media (hover)`／`(pointer)`: caniuse は iOS Safari を 9 以降対応とする ❓ — [caniuse: Media Queries: interaction media features（検索抜粋）](https://caniuse.com/css-media-interaction)。ただし iOS 13.4（外部マウス・トラックパッド対応）で「マウスをつないでも hover のメディアクエリが変わらない」という 2020 年の報告があり、直ったかは未確認 ❓ — [WebKit Bug 209292（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=209292)
- 一般的な型は `@media (hover: hover) and (pointer: fine)` で hover のスタイルを包むこと ❓ — 同上の検索要約

#### 2-4. 触覚（haptics）
- iOS Safari・ホーム画面の Web アプリは 2026 年 12 月時点で Vibration API 非対応。`<input type=checkbox switch>` の触覚を使う抜け道は iOS 26.5 で「本物の指のタップ」だけに制限された — **詳細と出典は gestures.md「フィードバック（触覚・見た目・音）」の章**を参照（ここでは繰り返さない）。
- Apple HIG（Feedback）は「色・文字・音・触覚を組み合わせると、消音・画面外・VoiceOver の人にも届く」とし、触覚は単独で頼るものではない ✅ — [Apple HIG: Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)

### Inferences
- **状態の実装の型（Tailwind 4 / CSS、推論）**:
  ```css
  .btn { transition: transform 120ms ease-out, background-color 120ms; -webkit-tap-highlight-color: transparent; }
  @media (hover: hover) and (pointer: fine) { .btn:hover { background: color-mix(in srgb, currentColor 8%, var(--bg)); } }
  .btn:active { transform: scale(0.97); background: color-mix(in srgb, currentColor 10%, var(--bg)); }
  .btn:focus-visible { outline: 2px solid currentColor; outline-offset: 2px; }
  .btn:disabled, .btn[aria-disabled="true"] { opacity: .38; }
  @media (prefers-reduced-motion: reduce) { .btn:active { transform: none; } }
  ```
  - 8%/10% は M3 の state layer の値を借りたもの。38% は Material の慣習（未確認、Gaps）。
  - `:active` の縮みは `transform` だけを動かす（既存ノート 6-11 の性能規則）。
  - iOS 用に、アプリの一番外側で passive な `touchstart` の空リスナーを1つ登録する。
  - 押した瞬間を確実に出したいとき（`:active` が信用できない場面）は、`pointerdown` で `data-pressed` を付け、`pointerup`/`pointercancel`/`pointerleave` で外す（React Aria の `usePress` も同じ考え方。React Aria は本調査で未確認）。
- **disabled より「押せるが理由を言う」**: Apple HIG は「実行できない命令は、なぜできないかを分かるように」とする（2-1 の Feedback）。送信ボタンを灰色で無反応にするより、押したら「本文を入力してください」を出すほうが親切（推論）。

#### 3つのアプリへの応用（2章）
- **OUR MEMORY**（黒いボタン＋白いカード）: 黒いボタンは、押すと**少し縮む（0.97）＋わずかに明るくなる（黒→#222 程度）**。白いカードは押すと影が消えて 1〜2px 沈む。M3 の色の層は黒地では見えにくいので、黒地は「明るくする」、白地は「暗くする」と逆にする。写真のサムネイルは縮みだけ（色を重ねると写真の色が変わる）。リアクションの絵文字は押した瞬間にその絵文字だけ 1.2 倍。iPhone 優先なので hover は `@media (hover: hover)` の中だけ（PC で見るときのため）。
- **KR EDGE**（デスクトップ端末あり）: マウス中心なので hover・focus-visible・selected の差がとても大事。表の行は hover で薄く色、選択行ははっきり（左に縦線＋背景）、キーボード移動の focus はさらに別（輪郭線）。**3つの状態を色だけで区別しない**。発注・決済のような重い操作は、破壊的な見た目（赤）＋ primary にしない（Apple の指針）。ドラッグ（チャートの範囲選択など）中は dragged 16% 相当の濃い層。
- **タイスタ**: 選択肢ボタンは「押した（pressed）→ 選んだ（selected）→ 正解/不正解（結果の色＋アイコン）」の3段。結果は色だけでなく ✓/✗ と文字で（色覚の多様性）。押した瞬間に縮み、結果は 100ms 以内。

### Gaps
- m3.material.io の state layer・disabled の公式ページは取得できず、数値は Flutter のトークンデータ（検索抜粋）による。disabled の 38%/12% は未確認。
- iOS Safari の `:active`／sticky hover の挙動を、iOS 26〜27 の公式資料で確認できなかった（WebKit Bugzilla の報告のみ）。実機での確認が必要。
- `:focus-visible`・`@media (hover)` の対応版は caniuse・Apple の検索抜粋による（2-3b）。`any-hover`／`any-pointer` の対応と、iPad＋トラックパッドでの hover の値は未確認。
- M3 Expressive の押したときの形の変形は、Google の公式仕様（m3.material.io）を取得できず、Wear OS のブログと第三者パッケージの抜粋による。Web 向けの公式実装（material-web）の対応は未確認。

---

## 3. 読み込みのパターン（スケルトン / スピナー / 進捗バー / シマー / blur-up / 楽観的 UI / ストリーミング / 体感速度の工夫 / オフラインと再試行）

### Takeaway
「何を出すか」は**待ち時間の長さ**と**長さが分かるか**で決まる。Apple は「何かをできるだけ早く出す」「長さが分かるなら determinate（何％）、分からないなら indeterminate（くるくる）」「進み方を正直に（90% まで 5 秒、残り 10% に 5 分は、ごまかしに感じる）」「くるくるからバーに形を変えない」とする。スケルトンが体感を速くするという証拠は弱く、Viget の実験では**スケルトンがスピナーより遅く感じられた**。一番効くのは「待たせない」こと: 楽観的 UI（Instagram の「操作を楽観的に行う・先に読み込む・誰も見ていないときに送る」）と、React の `useOptimistic`（失敗すると自動で元に戻る）。PWA では、オフラインを「灰色にして全部止める」のではなく、使えるものと使えないものを分け、保存は「あとで同期します」と伝える。

### Cited Findings

#### 3-1. Apple HIG: Loading（読み込み）
- 冒頭: 「The best content-loading experience finishes before people become aware of it.」✅ — [Apple HIG: Loading](https://developer.apple.com/design/human-interface-guidelines/loading)
- **Show something as soon as possible.** 何も出さずに待たせると、アプリの不具合と受け取られる。プレースホルダの文字・図・アニメーションを先に出し、中身が来たら入れ替える ✅ — 同上
- **Let people do other things while they wait.** 裏で読み込み、ほかの操作をできるようにする ✅ — 同上
- どうしても長いなら、ヒントや新機能紹介など「見て面白いもの」を出す。残り時間をできるだけ正確に見積もる ✅ — 同上
- 「一瞬〜2 秒より長い」読み込みには progress indicator を使う。長さが分かれば determinate、分からなければ indeterminate ✅ — 同上
- 更新履歴: 2024-06-10 に「進捗の見せ方」を追加、2025-06-09 に大きな素材を裏でダウンロードする指針に改訂 ✅ — 同上

#### 3-2. Apple HIG: Progress indicators（進捗表示）
- **When possible, use a determinate progress indicator.** 不定の表示は「どれだけかかるか」を推測させない。determinate なら「待つ・後でやる・やめる」を決められる ✅ — [Apple HIG: Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators)
- **進み方を正直に**: 「Showing 90 percent completion in five seconds and the last 10 percent in 5 minutes can make people wonder if your app is still working and can even feel deceptive.」進む速さをならす ✅ — 同上
- **動かし続ける**: 止まった表示は「固まった」と結びつけられる。本当に止まったら、理由とできることを伝える ✅ — 同上
- **不定 → 確定へ切り替える**（長さが分かった時点で）。ただし**円形（スピナー）からバーへは形を変えない**（大きさも形も違うので混乱する）✅ — 同上
- 説明文は正確・短く。「loading」「authenticating」のようなあいまいな語は価値が少ない ✅ — 同上
- いつも同じ場所に出す。副作用なく止められるなら Cancel、途中まで失うなら Pause も。取り消しで進みが失われるなら確認を出す ✅ — 同上
- **Refresh control（引っ張って更新）**: 「自動更新もする。毎回の更新を人の責任にしない」。タイトルは更新方法の説明ではなく、価値のある情報（Podcast の「最終更新」など）だけ ✅ — 同上。※引っ張って更新の Web での実現性は gestures.md P22 を参照。
- macOS では、背景の処理や狭い場所（テキスト欄の中、ボタンの横）にはスピナー、スピナーにラベルは普通いらない ✅ — 同上。更新履歴: 2023-09-12 ✅ — 同上

#### 3-3. スケルトン vs スピナー：実験の結果は「スケルトンが勝つとは限らない」
- **Viget（2017）**: モバイルで 136 人に、同じ長さの待ちを「スピナー」「スケルトン」「白い画面」で見せた。体感の待ち時間の平均は **スケルトン 2.82 秒、スピナー 2.41 秒、白い画面 2.29 秒**。「すぐ読み込まれた」に同意したのはスケルトン 59%、スピナー 74%。Viget は「スケルトンは目新しく注意を引くので、待ちが長く感じられた」と解釈 ❓ — [Viget: A Bone to Pick with Skeleton Screens（検索抜粋）](https://viget.com/articles/a-bone-to-pick-with-skeleton-screens)
- **Mejtoft ほか（ECCE 2018, "The effect of skeleton screens"）**: 二次資料の要約が食い違う（「スケルトンのほうが体感速度・使いやすさが高い」とするものと、「初めての人はスピナー版のほうが速く記事を見つけた」とするもの）❓ — [NN/g: Skeleton Screens の参考文献（検索抜粋）](https://nngroup.com/articles/skeleton-screens/)、[DEV: Skeleton screens vs spinners（検索抜粋）](https://dev.to/helloashish99/skeleton-screens-vs-spinners-perceived-load-time-1nlj)
- まとめの論評: どの研究も標本が小さく、どちらにも大きく安定した差は示されていない。慣れと待ちの長さで向きが変わる ❓ — 同上
- 既存ノート 4-9 の「Smashing 2018 は blur-up の効果を示す研究を見つけられなかった」とも合う。

#### 3-4. 楽観的 UI（Optimistic UI）
- **Instagram（Mike Krieger, 2011 年 Warm Gun の講演「Secrets to Lightning Fast Mobile Design」）**: 3つの原則 **「1. 操作を楽観的に行う（perform actions optimistically）2. 適応的に先読みする（adaptively pre-load content）3. 誰も見ていないときにデータを送る（move bits when no-one's watching）」**。いいね・コメント・フォローはサーバの返事を待たずに成功として表示。写真は、利用者がキャプションを書いている間にアップロードを始めておく ❓ — [Speaker Deck: mikeyk（検索抜粋）](https://speakerdeck.com/mikeyk/secrets-to-lightning-fast-mobile-design)、[High Scalability: 3 Secrets to Lightning Fast Mobile Design at Instagram（検索抜粋）](https://highscalability.com/3-secrets-to-lightning-fast-mobile-design-at-instagram/)、[Cult of Mac（検索抜粋）](https://www.cultofmac.com/164285/the-clever-trick-instagram-uses-to-upload-photos-so-quickly/)。講演年は 2011 とする資料と 2012 とする資料がある ❓ — [Medium: Designing Latency（検索抜粋）](https://medium.com/better-by/designing-latency-ad5c45ff39fe)
- **React 19 の `useOptimistic`**: Action が失敗（throw）しても Transition は終わり、React は「今の本当の値」で描き直すので、**楽観的な値は自動で捨てられる（元に戻る）**。ただし**エラーは知らせてくれない**ので、失敗の表示は自分で作る。Transition の中（`<form action>`、`useActionState`、`startTransition`）で呼ぶ必要があり、外で呼ぶと警告が出る ❓ — [react.dev: useOptimistic（検索抜粋）](https://react.dev/reference/react/useOptimistic)、[SitePoint: useOptimistic production patterns（検索抜粋）](https://www.sitepoint.com/react-useoptimistic-production-patterns-for-instant-ui-updates/)
- 速く何度も押されたときに楽観的 UI が崩れる（Next.js 16）という体験記がある ❓ — [DEV: My Next.js 16 optimistic UI looked perfect, then someone clicked it five times fast（検索抜粋）](https://dev.to/shubhradev/my-nextjs-16-optimistic-ui-looked-perfect-then-someone-clicked-it-five-times-fast-b2c)

#### 3-5. オフライン・再試行（PWA）
- web.dev「Offline UX design guidelines」（Mustafa Kurtuldu・Thomas Steiner、2016-11-10）✅ — [web.dev: Offline UX design guidelines](https://web.dev/articles/offline-ux-design-guidelines)
  - 今の状態と「それでも何ができるか」を両方伝える。例文: 「You seem to have a bad network connection. Not to worry! Messages will be sent when the network is restored.」✅
  - 状態が変わったらすぐ知らせる。オフラインで使える準備ができたら、邪魔しない短い通知（スナックバー/トースト）✅
  - 問題がアプリ側か利用者側かを言い分ける。「offline」という語は技術に詳しくない人に誤解されやすいので、行動の言葉で ✅
  - オフラインで使える部分に印を付け、接続が必要な機能（購入ボタンなど）だけ無効にし、閲覧は残す ✅
  - **画面全体を灰色にしない**（灰色は「無効」の意味なので、何が使えるか分からなくなる）。色だけに頼らず、文字・アイコン・レイアウトでも ✅
  - 保存は止めずにキューに積み、**オフラインでの保存は、オンラインの保存と見た目を変えて**「保存した・あとで同期する」を伝える ✅
  - 接続が戻ったら自動で同期し、データの状態（同期済みか）を、うるさくならない範囲で示す ✅
  - 読み込み中はスケルトンや脈打つ（pulsing）プレースホルダで、壊れたと思われたり二重送信されたりするのを防ぐ ✅
  - 再試行の間隔（backoff）や回数の具体は書かれていない ✅（書かれていないことを確認）
- 2016 年の記事で古いが、原則は今も通用する（推論）。
- **Background Sync は iPhone で使えない**: caniuse は Background Sync を iOS Safari 3.2〜26.5 で非対応、`background-sync` の権限は iOS 27.2 まで非対応とする。WebKit の要望バグは未解決。Apple のフォーラムでは「iOS は対応していないが、アプリを開き直すと同期されるようだ。自分で同期を扱う必要がある」❓ — [caniuse: Background Sync API（検索抜粋）](https://caniuse.com/background-sync)、[caniuse: Permissions API background-sync（検索抜粋）](https://caniuse.com/mdn-api_permissions_permission_background-sync)、[WebKit Bug 201866（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=201866)、[Apple Developer Forums 694805（検索抜粋）](https://developer.apple.com/forums/thread/694805)
- web-features explorer の Safari の「support」は Apple の標準化での立場で、実装済みという意味ではない。「Safari 16.4 以降で Periodic Background Sync が動く」という 2026 年のブログは caniuse と矛盾し、信頼できない ❓ — [web-features explorer（検索抜粋）](https://web-platform-dx.github.io/web-features-explorer/opposed)、[kubaik.github.io（検索抜粋・信頼性低）](https://kubaik.github.io/pwas-hit-parity-in-2026/)
- iOS での代わり: アプリを開き直したとき・前面に戻ったとき（`visibilitychange`）・`online` イベントで送信待ちのキューを流す（Workbox の issue・Habr の記事が自前の代替を説明）❓ — [GoogleChrome/workbox issue 2516（検索抜粋）](https://github.com/GoogleChrome/workbox/issues/2516)、[Habr（検索抜粋）](https://habr.com/en/articles/915896)

### Inferences
- **読み込み表示の選び方（推論のまとめ）**:
  | 待ち | 長さが分かる | 出すもの |
  |---|---|---|
  | 〜300ms | — | 何も出さない（押した見た目だけ）。React の throttle と同じ考え |
  | 300ms〜数秒、画面の形が決まっている | いいえ | 動かないスケルトン（または代表色の下地）。シマーは控えめに |
  | 300ms〜数秒、ボタンの操作 | いいえ | ボタン内のスピナー＋文言の変化（Apple） |
  | 数秒〜、ファイル送信・一括処理 | はい | 進捗バー（％・件数）＋取り消し |
  | 不明→途中で分かる | 途中から | 同じ形のまま不定→確定へ（スピナー→バーに変えない） |
- スケルトンは「体感を速くする魔法」ではなく、**レイアウトのずれ（CLS）を防ぎ、どこに何が来るかを先に教える**道具として使う（推論。Viget の結果から、目立つシマーは逆効果になりうる）。
- **楽観的 UI の適用範囲**: 失敗しにくく、失敗しても取り返しがつく操作（いいね・リアクション・既読・並べ替え・メモ）。お金・削除・外部送信は楽観的にしない（推論）。
- **楽観的 UI の失敗の見せ方（推論）**: 元に戻すだけだと「消えた」と混乱するので、(1) 失敗した項目に小さな「!」と「再送」を残す（チャット）、または (2) 元に戻したうえでトースト「送れませんでした・再試行」。

#### 3つのアプリへの応用（3章）
- **OUR MEMORY**:
  - チャット: 送信を押したら**即座に吹き出しを出し**、状態を「送信中（時計）→ 送信済み → 既読」に（4章の既読）。オフラインなら「接続が戻ったら送ります」の小さな印で吹き出しを残す（web.dev の例文そのもの）。**iPhone には Background Sync がない**ので、送信待ちは IndexedDB に保存し、`online`・前面に戻ったとき・アプリを開いたときに流す。アプリを閉じたままでは送られないことを、送信待ちの印で正直に見せる。
  - 絵文字リアクション・写真へのコメント: `useOptimistic` で即表示。失敗時は戻して「送れませんでした」。
  - 写真のアップロード: Instagram の「書いている間に先に送る」を応用し、写真を選んだ瞬間にアップロードを始め、キャプション・アルバム選びの間に進める。進捗は枚数と％。
  - 写真一覧: 既存の「Sand 色の下地をフェード」（スケルトンの一種、動かない）を維持。カレンダー・地図は枠を先に描き、中身を後から。
- **KR EDGE**: 取引データの取り込み（CSV など）は determinate の進捗＋件数。チャートは軸と枠を先に出し、データを後から（スケルトンより「空のチャートの形」）。価格のような**リアルタイムの値に楽観的 UI は使わない**（間違った数字は害が大きい）。表の再計算中は、古い値を薄くして残し（`useDeferredValue` の考え方）、白くしない。
- **タイスタ**: レッスンと単語は Service Worker で先にキャッシュし、オフラインでも復習できるようにする（web.dev の「使える部分に印」）。SRS の評価（覚えた/まだ）は楽観的に記録してキューに積み、オンラインで同期。発音チェックがオフラインで使えないなら、そのボタンだけ無効＋理由の文。

### Gaps
- NN/g の Skeleton Screens 記事の本文（種類の分け方・推奨の境目）は取得できなかった。
- Mejtoft ほか（2018）の原文は未読で、結果の向きが二次資料で食い違っている。
- `useOptimistic` の公式ページ（react.dev）は取得できず、検索抜粋による。
- Next.js の `loading.tsx`／ストリーミング（Suspense の境界）の最新の公式記述は今回取得していない（nextjs.org が許可されていない）。Suspense の fallback を `<ViewTransition>` で包む例は既存ノート motion_transitions 6-4 にある。
- Background Sync の iOS 非対応は caniuse の検索抜粋による（3-5）。caniuse の本文は未取得。

---

## 4. 結果のフィードバック（トースト/スナックバーと元に戻す、インライン検証、成功の表示、エラー、空の状態、バッジ、チャットの送信・既読）

### Takeaway
成功は**小さく・その場で**（Apple: 人は成功を期待しているので、大事な操作だけ確認する）。失敗は**理由と直し方**を。取り消せる操作は確認ダイアログより**「元に戻す」付きのスナックバー**（Raskin「警告を出すくらいなら undo を」）。スナックバーは 4〜10 秒が Material の目安だが、**操作ボタン付きのものは自動で消さない／長くする**のがアクセシビリティ上の流れ（Flutter は自動で消さない方式に変更）。フォームのインライン検証は、成功率・速さを上げたという古典的な実験（Etre と Wroblewski）がある。バッジは iOS 16.4 以降、ホーム画面の Web アプリで `navigator.setAppBadge` が使える。LINE の「既読」は東日本大震災の経験から「返信できなくても読んだと伝われば安心」という目的で入った。

### Cited Findings

#### 4-1. トースト / スナックバー
- web.dev（Adam Argyle）の定義: トーストは**受け身で操作のない**、操作の結果を知らせるメッセージ。アラート・プロンプト・通知（操作が要る・重要・システムの出来事）とは別 ✅ — [web.dev: Building a toast component](https://web.dev/articles/building/a-toast-component)
- 同記事の実装: スクリーンリーダーが読み上げる `<output>` 要素＋念のため `role="status"`。表示 **3 秒**（`--_duration: 3s`）＋前後に 0.3 秒のフェード/スライド。動きを減らす設定ではスライドなし（フェードだけ）、既存のトーストが場所をあける FLIP も動きが許されるときだけ。画面下端から積み、`pointer-events` を受けない（下を押せる）。幅は `min(25ch, 90vw)` ✅ — 同上
- Material のスナックバー: 自動で消えるのは **4〜10 秒**が目安（ある M3 実装の既定は 5,000ms）。**Undo（元に戻す）**の操作を勧め、閉じるボタンは不要（自動で消えるので）❓ — [material.io: Snackbars（検索抜粋）](https://material.io/components/snackbars)、[MDC-Android: Snackbar.md（検索抜粋）](https://github.com/material-components/material-components-android/blob/master/docs/components/Snackbar.md)
- **操作付きのスナックバーの時間**: Android Compose は「Undo などがあるなら少し長く」、Angular Material は「操作があるなら duration を設定しない（スクリーンリーダーの人がたどり着く時間が要る）」、Flutter は**操作付きのスナックバーを自動で消さない**方式に変更した（アクセシビリティのため）❓ — [Android Developers: Snackbar（検索抜粋）](https://developer.android.com/develop/ui/compose/components/snackbar?authuser=6)、[Angular Material: Snack bar（検索抜粋）](https://material.angular.io/components/snack-bar)、[Flutter: SnackBar with action no longer auto-dismisses（検索抜粋）](https://docs.flutter.dev/release/breaking-changes/snackbar-with-action-behavior-update)
- WCAG 2.2.1 Timing Adjustable（時間制限は止める・延ばす・調整できること）との関係は、検索結果に原文がなく未確認（Gaps）。

#### 4-2. 確認ダイアログより「元に戻す」
- Aza Raskin「Never Use a Warning When you Mean Undo」（A List Apart, Issue 241, 2007）: 警告を大きく・うるさくしても、うっかり「OK」を押すのは止まらない。本当の解決は undo ❓ — [A List Apart（検索抜粋）](https://alistapart.com/article/neveruseawarning)
- 慣れ（habituation）: 確認に慣れると読まずに OK を押すようになる、という論評 ❓ — [ignorethecode: Nobody Reads your Dialog Boxes（検索抜粋）](https://ignorethecode.net/blog/2008/10/31/nobody-reads)、[Microsoft: To Confirm is Useless, to Undo Divine（MSDN Magazine 2005、検索抜粋）](https://learn.microsoft.com/en-us/archive/msdn-magazine/2005/march/%7B-end-bracket-%7D-to-confirm-is-useless-to-undo-divine)
- Apple HIG: 予想外で取り返しのつかないデータ損失の前には警告する。**削除が「予想どおりの結果」なら警告しない**（Finder はゴミ箱に入れるたびに警告しない）✅ — [Apple HIG: Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)

#### 4-3. インライン検証（フォーム）
- Luke Wroblewski「Inline Validation in Web Forms」（A List Apart, Issue 291, 2009）: ロンドンの Etre と、22 人に登録フォームの 6 種類の変化形を試した。インライン検証のある版で、速く・成功しやすく・間違いが少なく・満足が高かった。視線計測でも、見つめる回数と時間が減った ❓ — [A List Apart: Inline Validation in Web Forms（検索抜粋）](https://alistapart.com/article/inline-validation-in-web-forms/)
- よく引かれる数字「成功率 +22%、エラー −22%、満足度 +31%、完了時間 −42%」は二次資料にあり、原文の抜粋では確認できなかった ❓ — [Zuko: Inline validation（検索抜粋）](https://www.zuko.io/blog/inline-validation-in-online-forms)
- 「エラーだけ出す」方式の議論 ❓ — [Smashing Magazine: Form-Field Validation: The Errors-Only Approach（2012、検索抜粋）](https://www.smashingmagazine.com/2012/06/27/form-field-validation-errors-only-approach/)

#### 4-4. 成功・失敗の伝え方（Apple）
- 大事な操作の完了だけ確認表示する。人は成功を期待しているので、**失敗したときだけ知らせれば足りる**ことが多い ✅ — [Apple HIG: Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)
- 実行できないときは、できないことと理由を示す（Maps の例）✅ — 同上
- 状態は対象のすぐ近くに統合して出す（文脈を離れずに分かる）✅ — 同上

#### 4-5. バッジ（未読数）と通知
- iOS/iPadOS 16.4 から、**ホーム画面に追加した Web アプリ**で Badging API（`navigator.setAppBadge()` / `clearAppBadge()`）が使える。前面にいる間と、裏で push を処理している間に数を更新できる。通知が許可されると、アイコンにその時点の数がすぐ出る。設定は「通知」の設定で ✅ — [WebKit: Web Push for Web Apps on iOS and iPadOS（2023-02-16）](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
- Web Push の許可を求めるのは、**利用者の直接の操作（「通知を受け取る」ボタンのタップなど）への応答**でなければならない ✅ — 同上。通知はロック画面・通知センター・Apple Watch に出て、集中モードとも連動する ✅ — 同上

#### 4-6. 既読（read receipt）と送信状態
- LINE の「既読」は、東日本大震災（2011）の経験から「**相手に返信する余裕がなくても、既読と分かれば安心する**」という災害時の要請で付けられた、と報道されている（朝日新聞 2016-03-12 を J-CAST が引用、文春オンライン、ASCII も同旨）❓ — [J-CAST（2016）（検索抜粋）](https://www.j-cast.com/2016/03/15261397.html)、[文春オンライン（検索抜粋）](https://bunshun.jp/articles/-/43833)、[週刊アスキー（検索抜粋）](https://weekly.ascii.jp/elem/000/004/046/4046439/)
- LINE ヤフーは、LINE が「緊急時に電話回線が落ちてもインターネットで大事な人とつながれる」サービスとして作られ、2011-06-23 に公開されたと説明 ❓ — [LINEヤフー: LINEを活用した災害に負けない持続可能な社会の実現（検索抜粋）](https://www.lycorp.co.jp/ja/sustainability/csr/article/005/)
- 注意: 「震災当日の親子の LINE」という出回った画像は、LINE の開始前なので作り話、と J-CAST は指摘 ❓ — [J-CAST（検索抜粋）](https://www.j-cast.com/2016/03/15261397.html)

#### 4-7. エラーメッセージと空の状態（NN/g ほか）
- NN/g「Error-Message Guidelines」: **12 の指針を「見える（visibility）」「伝わる（communication）」「効率（efficiency）」の3群**に分ける。よいメッセージは、人が読める言葉で、問題を短く正確に述べ、直し方を示し、**利用者を責めない**。**色やアニメーションだけでエラーを示さない**。まだ間違えていないうちにエラーを出さない（早すぎるエラー）❓ — [NN/g: Error-Message Guidelines（検索抜粋）](https://www.nngroup.com/articles/error-message-guidelines/)、[NN/g video: Error Messages: 4 Guidelines（検索抜粋）](https://www.nngroup.com/videos/error-message-communication-guidelines/)、[NN/g: Error messages scoring rubric（検索抜粋）](https://www.nngroup.com/articles/error-messages-scoring-rubric/)、[NN/g: Hostile error messages（検索抜粋）](https://www.nngroup.com/articles/hostile-error-messages/)
- Microsoft: 原因が分かっているエラーには、原因ごとに別のメッセージを書く ❓ — [Microsoft: Error message guidelines（検索抜粋）](https://learn.microsoft.com/en-us/windows/win32/debug/error-message-guidelines)
- NN/g の空の状態: 空の状態は、**自信を高め、仕組みを学ばせ、主な作業をすぐ始めさせる**機会。「Designing Empty States in Complex Applications: 3 Guidelines」という記事もある ❓ — [NN/g: Empty state interface design（検索抜粋）](https://nngroup.com/articles/empty-state-interface-design)、[NN/g video: Empty States in Application Design: 3 Guidelines（検索抜粋）](https://www.nngroup.com/videos/empty-states-in-application-design-guidelines/)
- IBM Carbon: 空の状態の要素はブロックとして左寄せ（小さなタイルは例外）❓ — [Carbon: Empty states pattern（検索抜粋）](https://carbondesignsystem.com/patterns/empty-states-pattern/)

### Inferences
- **成功の強さの段階（推論）**: (0) 何も出さない（リストに項目が増えるだけで十分）→ (1) その場の小さな変化（ボタンが ✓ に 1 秒変わる）→ (2) トースト（画面外の結果、例: 「アルバムに追加しました・元に戻す」）→ (3) お祝い（5章。めったにない達成だけ）。日常の操作は (0)〜(1)。
- **元に戻すの実装（推論）**: 削除は「すぐ非表示＋スナックバー『削除しました・元に戻す』＋数秒後に本当に削除（またはゴミ箱へ）」。操作付きなので Flutter の流れに合わせ、**自動で消える時間を長め（例 8〜10 秒）＋フォーカスやタッチ中は止める**。OUR MEMORY にはすでにゴミ箱があるので、undo とゴミ箱の二重の安全網になる。
- トーストの `role="status"`（polite）はスクリーンリーダーの読み上げを割り込ませない。エラーで即座に知らせたいときだけ `role="alert"`（推論・一般的な慣習。WAI-ARIA の原文は未確認）。
- **インライン検証のタイミング（推論）**: 入力中に赤を出す（まだ書いている途中の「早すぎるエラー」）のは避け、**欄を離れたとき（blur）に検証、エラーが出た後は入力のたびに再検証して、直った瞬間に消す**（"reward early, punish late" として知られる考え方。出典未確認）。
- **既読は「安心」の機能だが、圧にもなる**: OUR MEMORY は 2 人だけの関係で、既読の意味は LINE の文化をそのまま引き継ぐ（日本語・タイ語の利用者とも LINE に慣れている）。

#### 3つのアプリへの応用（4章）
- **OUR MEMORY**:
  - チャットの状態: 送信中（薄い時計）→ 送信済み（なし、または小さな ✓）→ **既読**（LINE と同じ「既読」の文字＋時刻。タイ語は LINE タイ版の表記「อ่านแล้ว」に合わせるのが自然。LINE タイ版の正式表記は未確認）。失敗は赤い「!」＋タップで再送/削除。
  - 写真の削除・アルバムから外す: 確認ダイアログではなく undo 付きスナックバー（ゴミ箱もある）。**完全削除（ゴミ箱を空にする）だけは確認**（予想外で取り返しがつかないので Apple の指針どおり）。
  - バッジ: ホーム画面の PWA では `setAppBadge(未読数)`。ただし 2 人だけのアプリで数字が増え続けると圧になるので、「チャットの未読のみ」を数える（コメント・リアクションは数えずアプリ内の点だけ）。通知の許可はオンボーディングの後、「相手から届いたら知らせる」ボタンのタップで求める（iOS の要件）。
  - 空の状態（NN/g の「すぐ始めさせる」）: 「まだ写真がありません」だけでなく、黒いボタン「最初の思い出を追加」で行動に誘う。トーク・リスト・Wiki・カレンダーも、空のときに「最初の1つ」を作るボタンと、2 人で使う例を1行。相手側の空（相手がまだ何も書いていない）は責める言い方にしない。
  - エラー: 「アップロードに失敗しました」ではなく、原因ごとに「Wi-Fi が切れました。つながったら続きから送ります」「Google ドライブの容量がいっぱいです（残り 0 GB）」のように、原因と次の行動を（NN/g・Microsoft）。
- **KR EDGE**: 取引の記録を保存したら、その行が一瞬ハイライト（その場の変化）で十分。インポートの失敗は「何行目の何が・どう直すか」を出す（Apple の「理由を示す」）。数値の入力欄（ロット・価格）は blur で検証し、範囲外は理由を書く。削除は undo 付き。デスクトップでは通知・バッジより画面内のステータス行（Apple の「状態は近くに」）。
- **タイスタ**: 正誤は「その場」で（選択肢自体が緑/赤＋✓/✗、正解を示す）。トーストは使わない（レッスン中に画面下に出ると気が散る）。毎日の復習の残り枚数を PWA のバッジに（`setAppBadge(残り枚数)`）出すのは、学習の習慣づけに効く可能性がある（推論）。ただし多すぎる数字は逆に重荷になるので上限表示（例: 「99+」）。

### Gaps
- NN/g のエラーメッセージ・空の状態の記事は検索抜粋だけ（4-7）。12 の指針の全文、空の状態の「3つの指針」の中身は未確認。Material 3 の Badge の仕様（最大桁数など）は未取得。
- WCAG 2.2.1（Timing Adjustable）と 4.1.3（Status Messages）の原文確認はしていない（w3.org が許可されていない）。
- WhatsApp などの「✓ / ✓✓ / 青い ✓✓」の公式の意味は今回未確認。
- LINE タイ版の「既読」の表記は未確認。

---

## 5. 喜び（delight）とゲーム化のフィードバック（Duolingo、ストリーク、音、お祝い、ハートの破裂、引っ張って更新、ラバーバンド、控えめにする）

### Takeaway
ゲーム化の効果は実験で示されている（Duolingo: ストリークを賭ける「Streak Wager」で **7 日後の継続率 +14%**、毎日の目標とストリークを切り離して **14 日後の継続率 +3.3%・日々の学習者 +1%**）。ただし数字は Duolingo の規模・文脈のもの。お祝いは「めったにない・意味のある達成」にだけ使い、日常の操作には付けない（Apple: よく使う操作に動きを足しすぎない — 既存ノート 2-7）。音は iOS では消音スイッチの扱いに注意（Safari 16.4 以降の `navigator.audioSession`）。ハートの破裂・引っ張って更新・ラバーバンドの動きそのものは、既存ノート（motion_transitions 4-7、gestures P22・P23）を参照。

### Cited Findings

#### 5-1. Duolingo のストリーク（連続記録）の実験
- **Streak Wager（ストリークを賭ける）**の A/B テスト: レッスンの最後に、アプリ内通貨を払って「7 日続ける」と約束し、成功すれば倍で返るアイテムを出した。提示されたグループは戻ってくる回数とレッスン数が増え、**1 日後・7 日後・14 日後の継続率がすべて有意に上がり、7 日後が最大の +14%** ❓ — [Duolingo Engineering: How streaks keep Duolingo learners committed（検索抜粋）](https://making.duolingo.com/how-streaks-keep-duolingo-learners-committed-to-their-language-goals)
- **毎日の目標とストリークを切り離した**実験: 14 日後の継続率 +3.3%、日々の学習者数 +1%、ストリーク中の新規学習者の割合 +19% ❓ — [Duolingo Blog: Improving the streak（検索抜粋）](https://blog.duolingo.com/improving-the-streak)
- **Streak Freeze**（1 日休んでも連続が切れない）: 休んだ日も続けられるようにするもので、同時に 2 つまで装備できるようになった ❓ — [Duolingo Blog: How the Duolingo streak builds habit（検索抜粋）](https://blog.duolingo.com/how-duolingo-streak-builds-habit)。「ストリークが切れそうな人の離脱を 21% 減らした」という数字は第三者のポートフォリオにあるだけで、一次資料なし ❓ — [jiwonvyoo.github.io（検索抜粋）](https://jiwonvyoo.github.io/portfolio/case/duolingo/duo.html)
- Duolingo のストリークの研究ページもある ❓ — [Duolingo Blog: Duolingo streak research（検索抜粋）](https://blog.duolingo.com/duolingo-streak-research/)

#### 5-2. Duolingo のキャラクターと動き
- レッスン中のキャラクターは Rive で作られ、口の形（20 種類以上）を音声認識で得た音素のタイミングに合わせる。正解が続いたときの「ごほうび」の挿入アニメーション、レッスン終わりにキャラクターが画面を歩く演出がある ❓ — [Duolingo Blog: World character visemes（検索抜粋）](https://blog.duolingo.com/world-character-visemes)、[Duolingo Blog: Building character（検索抜粋）](https://blog.duolingo.com/ko/building-character/)、[Rive: Duolingo's AI-powered video call brings Lily to life（検索抜粋）](https://rive.app/blog/duolingo-s-ai-powered-video-call-brings-lily-to-life)
- Duolingo のデザインチームの投稿として「音がなくても、すべてのアニメーションに『拍（beat）』を持たせる」という原則が紹介されている（LinkedIn の二次資料）❓ — [LinkedIn: Inside Design Studio #5（検索抜粋）](https://mx.linkedin.com/in/enriquetllz)
- Apple の「Behind the Design: Duolingo」記事もある（本文未確認）❓ — [Apple Developer: Behind the Design: Duolingo（検索抜粋）](https://developer.apple.com/news/?id=jhkvppla)
- Duolingo の効果音（正解音・レッスン完了音）の設計についての一次資料は見つからなかった（Gaps）。

#### 5-3. 音（iOS の Web での注意）
- Safari の `navigator.audioSession.type` の既定は `ambient` で、**端末が消音のとき Web の音も鳴らない**。iOS 17 以降は `navigator.audioSession.type = "playback"` で消音スイッチに関係なく鳴らせる、と WebKit の技術者のコメントが紹介されている ❓ — [WebKit Bug 237322（検索抜粋）](https://auto-bugs.webkit.org/show_bug.cgi?id=237322)、[WebKit Bug 264473（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=264473)
- caniuse: AudioSession の `type` は iOS Safari **16.4〜26.6 で対応**、3.2〜16.3 は非対応。Chrome などは非対応。仕様は W3C の作業草案で、実装は Safari だけ ❓ — [caniuse: AudioSession API: type（検索抜粋）](https://caniuse.com/mdn-api_audiosession_type)、[W3C: Audio Session（検索抜粋）](https://w3c.github.io/audio-session/)、[MDN: Audio Session API（検索抜粋）](https://developer.mozilla.org/en-US/docs/Web/API/Audio_Session_API)
- 注意: iOS 18 で `transient` 型が「再生されるが音が出ない」報告、`speechSynthesis` の音量の下がり（ducking）は `audioSession.type` で直らない報告 ❓ — [WebKit Bug 278598（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=278598)
- Apple HIG（Feedback）: 複数の手段で伝えると、消音中の人にも届く（= 音だけに頼らない）✅ — [Apple HIG: Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)

#### 5-4. お祝い用の部品とライブラリ
- **canvas-confetti**: 2026-12 時点の最新版 1.9.4、ISC ライセンス、npm の展開サイズ 92,370 バイト（gzip 後の大きさではない）✅ — [npm registry: canvas-confetti/latest](https://registry.npmjs.org/canvas-confetti/latest)。README には `disableForReducedMotion`（真偽値、**既定は false**）があり、true にすると動きを減らす設定の人には紙吹雪を出さず、`confetti()` の Promise はすぐ解決する。`confetti.create(canvas, globalOptions)` でも指定できる。作者は「将来の大きな版で既定を変えるかもしれない」と書いている ❓ — [canvas-confetti README（検索抜粋）](https://raw.githubusercontent.com/catdad/canvas-confetti/master/README.md)、[issue 228（既定値への異論、検索抜粋）](https://www.github.com/catdad/canvas-confetti/issues/228)。比較: tsParticles の confetti は同じオプションの既定が true ❓ — [@tsparticles/confetti README（検索抜粋）](https://unpkg.com/@tsparticles/confetti@4.5.0/README.md)
- **Instagram のダブルタップでいいね**: 2011 年に導入され、それ以前は投稿の下の小さなハートを押す必要があった、とするマーケティングブログが1件あるだけで、裏付けなし ❓（信頼性低）— [postplanify: Double tap on Instagram（検索抜粋）](https://postplanify.com/blog/double-tap-on-instagram)。ダブルタップで大きなハートが画面に飛び出す、と報道 ❓ — [Telangana Today（検索抜粋）](https://telanganatoday.com/instagram-has-a-new-animation-when-you-like-posts)。再現記事は「ハートを拡大してから少し縮めて弾ませる」と説明 ❓ — [HackerNoon: Recreating the Instagram double tap（2020、検索抜粋）](https://hackernoon.com/recreating-the-instagram-double-tap-with-javascript-bev3tfc)
- **Rive vs Lottie**: Rive は「同じアニメーションの Rive ファイルは Lottie の JSON の 10〜15 分の 1」と主張（例: 240KB の Lottie を 16KB に）。ベンダーの資料 ❓ — [Rive: Rive as a Lottie alternative（検索抜粋）](https://rive.app/blog/rive-as-a-lottie-alternative)。Rive の Web ランタイムの大きさの大部分は WASM で、軽量版（lite）もある。WASM を同梱するか実行時に取りに行くかは資料が食い違う ❓ — [Rive Docs: Runtime sizes（検索抜粋）](https://rive.app/docs/runtimes/runtime-sizes)、[Rive Web WASM Runtime（検索抜粋）](https://docsearch.algolia.com/mcp/docs/repo/rive-app/rive-wasm)
- dotLottie は圧縮形式で、多くの場合 JSON＋素材の束より小さい（LottieFiles）❓ — [LottieFiles: Introducing dotLottie Runtimes（検索抜粋）](https://lottiefiles.com/blog/dotlottie/how-dotlottie-runtimes-solve-lottie)
- lottie-web・dotlottie-web・Rive の Web ランタイムの具体的な KB は、今回の資料では得られなかった（Gaps）。

### Inferences
- **控えめな喜びの規則（推論）**:
  1. **頻度に反比例させる**: 毎回の操作（いいね・送信）は 150〜250ms の小さな動き（既存ノート 4-7）。めったにない達成（100 日連続、記念日）だけ大きなお祝い。
  2. **1 回きり**: 同じお祝いは何度も見せない（2 回目からは短縮か省略）。
  3. **止められる・飛ばせる**: お祝いの最中も次の操作ができる（Apple「アニメーションの終わりを待たせない」— 既存ノート 2-7）。
  4. **動きを減らす設定では紙吹雪を出さない**（静止画のバッジや文字に置き換える）。
  5. **音は既定でオフ**か、学習アプリのように音が中身の一部なら「効果音」設定を分ける。
- Duolingo の数字は「ゲーム化すれば伸びる」ではなく、「連続の仕組みを**切れにくく・やさしく**すると伸びる」（Freeze、目標との切り離し）と読むのが妥当。罰ではなく保護の設計。

#### 3つのアプリへの応用（5章）
- **OUR MEMORY**: ゲーム化はしない（2 人の思い出に点数や連続記録は合わない）。喜びは**意味のある瞬間だけ**: 記念日（付き合って ○ 日）を開いたときに一度だけ、太字の数字が静かに現れる（カウントアップは既存ノート 4-8 の「初回だけ 1 秒以内」）。相手の写真へのダブルタップで小さなハート（粒子の破裂はしない — 既存ノート 4-7 の判断）。音は使わない。紙吹雪は使うなら記念日の一度だけで、canvas-confetti なら **`disableForReducedMotion: true` を必ず指定**（既定は false なので、指定しないと動きを減らす設定の人にも降る）。
- **KR EDGE**: お祝いは**害になりうる**（勝ちトレードで紙吹雪は、過剰な取引・ギャンブル的な行動を強める恐れ。推論）。反応は事実だけ: 損益の数字の色、目標の達成は静かなチェック。「ルールを守った日数」（損切りを守った・取引日誌を書いた）のように、**結果ではなく行動**に連続記録を付けるのは、Duolingo の仕組みを健全に使う道（推論）。
- **タイスタ**: Duolingo 型の仕組みが最も合う。(1) 毎日の復習の連続記録＋「お休み券」（Freeze）を最初から、(2) 毎日の目標とストリークを分ける（Duolingo の +3.3% の実験）、(3) 正解は短い効果音（`audioSession` を考え、タイ語の発音の再生と効果音の音量を分ける）、(4) レッスン完了は 1〜2 秒の短いお祝い（飛ばせる）、(5) 100 日などの節目だけ大きく。発音の音声は消音スイッチでも聞きたいので `navigator.audioSession.type = "playback"` を検討（iOS 16.4〜、実機確認が必要）。

### Gaps
- Duolingo の効果音・お祝いの頻度の設計を書いた一次資料は見つからなかった。Duolingo のブログ（blog.duolingo.com）は許可されていないホストで、本文は未読。
- Instagram のダブルタップでいいねの導入時期（2011 年説）は、信頼性の低い1件のブログしか見つからなかった。Instagram の公式の説明は未確認（about.instagram.com が許可されていない）。
- NN/g の「A Theory of User Delight」などの喜びの理論は未取得（**未完了**）。
- canvas-confetti の `useWorker` などほかのオプション、lottie-web・dotlottie-web・@rive-app の gzip 後の大きさは未確認。
- ピーク・エンドの法則（Kahneman）を UI のお祝いの配置に使う根拠は未調査。

---

## 6. Web での実装（CSS の状態・Pointer Events・`prefers-reduced-motion`・`touch-action`・iOS Safari の癖・PWA の機能・ライブラリと大きさ）

### Takeaway
道具の大部分はすでに既存ノート（motion_transitions 6章、gestures の実装章）にある。このノートで足す実装の要点は、(1) **`:active` は iOS で信用しきれないので、`touchstart` の passive な空リスナー、または `pointerdown` で自前の pressed 状態**、(2) **hover は `@media (hover: hover)` に閉じ込める**、(3) **楽観的 UI は React 19 の `useOptimistic`＋自前のエラー表示**、(4) **トーストは `<output>`/`role="status"`、操作付きは長めかつ止められるように**、(5) **バッジは iOS 16.4 以降のホーム画面 PWA で `setAppBadge`**、(6) **音は `navigator.audioSession`（Safari 16.4〜）**、(7) INP を計測して「押した感じ」の遅れを数値で見ること。

### Cited Findings
- INP の3つの部分と 200ms のしきい値（1-3）✅ — [web.dev: INP](https://web.dev/articles/inp)
- トーストの実装（`<output>`、`role="status"`、3 秒＋0.3 秒、reduced motion ではスライドなし、`pointer-events` を受けない、`min(25ch, 90vw)`）✅ — [web.dev: Building a toast component](https://web.dev/articles/building/a-toast-component)
- Badging API と Web Push（iOS 16.4、ホーム画面の Web アプリ、許可はユーザーの操作で）✅ — [WebKit: Web Push for Web Apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
- iOS の `:active` の条件（touch リスナー）、sticky hover、`-webkit-tap-highlight-color` ❓ — [WebKit Bug 138816（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=138816)、[WebKit Bug 310540（検索抜粋）](https://bugs.webkit.org/show_bug.cgi?id=310540)
- `useOptimistic` の自動の巻き戻しとエラーを知らせない点 ❓ — [react.dev: useOptimistic（検索抜粋）](https://react.dev/reference/react/useOptimistic)
- React Suspense の 300ms のまとめ表示 ❓ — [facebook/react PR #26802（検索抜粋）](https://redirect.github.com/facebook/react/pull/26802)
- `navigator.audioSession`（iOS Safari 16.4〜26.6 対応、既定 `ambient`）❓ — [caniuse: AudioSession type（検索抜粋）](https://caniuse.com/mdn-api_audiosession_type)
- 既存ノートで済んでいる実装（ここでは繰り返さない）: 350ms のタップ遅延と `touch-action: manipulation`（gestures P01）、Pointer Events・`touch-action`・`overscroll-behavior`（gestures 実装章）、`prefers-reduced-motion` の置き換え方（motion 5-5）、`@starting-style`・View Transitions・WAAPI・Motion の LazyMotion の大きさ・`transform/opacity` の規則・Safari の 60fps 制限（motion 6章）、触覚（gestures フィードバック章）。

### Inferences
- **押した状態のフック（React、推論のスケッチ）**:
  ```tsx
  // :active が iOS で付かない場面の保険。data-pressed を CSS で使う
  function usePressed<T extends HTMLElement>() {
    const [pressed, set] = useState(false);
    const on = () => set(true), off = () => set(false);
    return { 'data-pressed': pressed || undefined,
      onPointerDown: on, onPointerUp: off, onPointerCancel: off, onPointerLeave: off } as const;
  }
  ```
  CSS は `[data-pressed], :active { transform: scale(.97) }`。スクロール開始で `pointercancel` が来るので、スクロール中に押した見た目が残らない（推論。`touch-action` の値によって `pointercancel` の挙動が変わる報告が gestures.md にある）。
- **楽観的なリアクション（推論のスケッチ）**:
  ```tsx
  const [optimistic, addOptimistic] = useOptimistic(reactions, (cur, r: Reaction) => [...cur, r]);
  async function react(emoji: string) {
    startTransition(async () => {
      addOptimistic({ emoji, by: me, pending: true });
      const res = await addReaction(photoId, emoji);   // Server Action
      if (!res.ok) toast.error('送れませんでした', { action: { label: '再試行', onClick: () => react(emoji) } });
    });
  }
  ```
  失敗すると `optimistic` は自動で元に戻るので、トーストで理由と再試行を出す（`useOptimistic` はエラーを知らせない）。連打対策に、同じ絵文字の二重送信は無視する。
- **読み込み表示のちらつき防止（推論）**: React の Suspense はすでに 300ms のまとめ表示を持つ。自前のスピナー（ボタン内など）も「300ms たっても終わらなければ出す・一度出したら最低 400〜500ms は出す」にすると、すぐ終わる処理でスピナーが一瞬だけ出るのを防げる（Doherty の 400ms と合わせた目安。研究上の根拠は Gaps）。
- **ライブラリの選び方（推論）**:
  - 状態・押した感じ・トーストの出入り: **CSS だけ**（`:active`、`@starting-style`、`transition`）。JS ライブラリは要らない。
  - リアクションのハート・数字の変化・リストの出入り: Motion（LazyMotion＋`m` で軽く — 既存ノート 6-9）。
  - キャラクター・状態を持つアニメーション（タイスタのマスコット）: Rive（ファイルが小さく、状態機械で「正解/不正解/待ち」を切り替えられる）。ランタイムの重さは実測が必要。
  - 一度きりの紙吹雪: canvas-confetti を**動的 import**（お祝いのときだけ読み込む）＋`disableForReducedMotion: true`（既定は false）。
  - 送信待ちのキュー: iPhone に Background Sync がないので、IndexedDB＋`online`／`visibilitychange` で自前に流す（3-5）。
  - トーストのライブラリ（Sonner など）の大きさとアクセシビリティは今回未確認（Gaps）。

#### 3つのアプリへの応用（6章）
- **OUR MEMORY**: iPhone のホーム画面 PWA が主なので、(1) `touchstart` の空リスナー＋`-webkit-tap-highlight-color: transparent`、(2) `useOptimistic` をチャット・リアクション・コメントに、(3) `setAppBadge` は未読チャット数、(4) 通知の許可は明示のボタンで、(5) 音は使わないので `audioSession` は不要、(6) 黒いボタンの押した状態は CSS だけ。iOS 26/27 の実機で `:active`・スクロール中の押した見た目を確認。
- **KR EDGE**: デスクトップ中心なので `:hover`・`:focus-visible` が主役。重い表の更新は `useTransition`/`useDeferredValue` で INP を守る（1章）。楽観的 UI は記録・タグ付け・メモだけ。デスクトップ端末（Electron/Tauri などかは未確認）では OS の通知・バッジは別の仕組みになる。
- **タイスタ**: 正誤表示はローカルで即時（ネットワークを待たない）。効果音・発音の再生は `navigator.audioSession` を設定し、消音スイッチの扱いを決める（実機確認）。マスコットを入れるなら Rive を動的 import。SRS の結果送信は楽観的にキューへ。復習残り枚数を `setAppBadge` に。

### Gaps
- `:focus-visible`（Safari 15.4〜）と `@media (hover)`（iOS 9〜）は 2-3b のとおり（検索抜粋）。`any-hover`／`any-pointer` は未確認。
- Background Sync / Periodic Background Sync は iOS で非対応（3-5、caniuse の検索抜粋）。
- Sonner・react-hot-toast・React Spring・lottie-web・dotlottie-web・@rive-app/canvas(-lite) の gzip 後の大きさは未確認（bundlephobia.com が許可されていない）。
- React Aria の `usePress`（iOS の押した状態の扱いを含む）の公式の説明は未取得。
- iOS 27（Safari 27）で `:active`・Vibration API・触覚に変化があったかは、今回の検索では確認できなかった（gestures.md の時点の情報が最新）。
