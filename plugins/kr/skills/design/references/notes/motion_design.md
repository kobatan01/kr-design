# モーションデザインの引き出し：原則・名前つき遷移カタログ・具体的な数値・Web/PWA での実装（2026年12月時点）

> 調査日: 2026-12-10。目的: 動きを「名前＋数値（長さ・イージング・スプリング）」で提案できるようにし、Next.js / React の PWA（iPhone の Safari を含む）での作り方を決められるようにする。
> **前提の既存ノート**: `docs/research_notes/UIの配置と動きのパターン/motion_transitions.md`（以下「既存ノート」）。そこにある内容（M3 のイージング・長さ・スプリングのトークン表、shared axis の 450ms、Apple HIG の原則、WCAG 2.3.3 / 2.2.2、Reduce Motion の置き換え表、View Transitions の Safari 18〜27 の修正、120Hz と 60fps 制限など）は**くり返さない**。本ノートは「足りなかったもの」＝ (1) 遷移ごとの既定値（ソースコードの数値）、(2) スプリングの換算（Apple / Motion / React Spring / M3 を同じ物差しで）、(3) 2026年12月時点の対応バージョン表（MDN の互換データ）、(4) ライブラリの大きさの実測、(5) 評価の高いアプリ、(6) 3つのアプリへの応用、を足す。
> **記号**: ✅ = ページ本文・ソースコード・データファイルそのものを読んで確認した。❓ = 検索結果の抜粋だけ、または確認できなかった。「（計算）」= 調査者が ✅ の数値から計算した値（式を書いた）。「（実測）」= 調査者がこの環境で測った値。
> **取得できなかったサイト**（このセッションのネットワーク設定で接続できない）: emilkowal.ski、rauno.me、joshwcomeau.com、nngroup.com、telegram.org、motion.dev、react.dev、w3.org、m3.material.io。これらに頼る主張はすべて ❓。代わりに GitHub 上のソース（MDC-Android、Ionic、Vaul、Sonner、Emil Kowalski の skills リポジトリ）、npm のパッケージ本体、Apple のドキュメントの JSON 版、MDN の browser-compat-data（BCD）と caniuse のデータファイルを直接読んだ。
> **3つのアプリの前提**: OUR MEMORY の `web/package.json` は next 16.5.1 / react 19.3.1 / tailwindcss 4.3.5（✅ 手元のファイルで確認）。KR EDGE とタイスタのリポジトリは今回は開いていない（依頼文の説明だけを前提にした）。

---

## 1. 動きの原則：Material / M3 Expressive / Apple / ディズニーの12原則 / 目的のある動き

### Takeaway
どの流派も「動きには目的が要る（場所の連続性・状態の変化・反応・説明・急な変化をやわらげる）」「よく使う操作ほど動かさない」「入るときは減速、出るときは速く短く」で一致している。M3 Expressive と Apple の新しい流儀はどちらも**スプリング（物理）を2つの数字で指定する**方向に寄っており、Apple の `bounce` と Motion（旧 Framer Motion）の `bounce` は同じ定義（減衰比 = 1 − bounce）であることをソースで確認できた。

### Cited Findings
- **目的の一覧（Emil Kowalski 流）**: 「Valid purposes for motion: spatial consistency, state indication, explanation, feedback, preventing jarring change. "It looks cool" on a frequently-seen element is not valid.」✅ — [emilkowalski/skills: review-animations/STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)（ファイル冒頭に「Distilled from Emil Kowalski's design engineering philosophy」とあり、本人の記事そのものではない。作成日は GitHub API に接続できず未確認）
- **使う頻度で動かすかを決める表** ✅（同上）:

| 1日に使う回数 | 判断 |
|---|---|
| 100回以上（キーボードショートカット、コマンドパレット） | 動かさない（「No animation. Ever.」） |
| 数十回（ホバー、一覧の移動） | なくす、または大きく減らす |
| ときどき（モーダル、ドロワー、トースト） | 標準の動き |
| まれ・初回（オンボーディング、お祝い） | 楽しさを足してよい |

  - 同ファイルは「Never animate keyboard-initiated actions」「Raycast has no open/close animation — correct for something used hundreds of times a day」と書いている ✅。
- **Emil Kowalski のブログ「Great Animations」**: ease-out が自然な動きに最適（速く始まり最後に遅くなるので、すぐ反応したように感じる）、UI の動きはふつう 300ms より短く ❓ — [emilkowal.ski/ui/great-animations](https://emilkowal.ski/ui/great-animations)（本文は取得できず、検索抜粋のみ）。同じ人の「You don't need animations」は、作る前に「その動きは何のためか」を問うこと、速く回るスピナーは同じ待ち時間でも速く感じること、を述べている ❓ — [emilkowal.ski/ui/you-dont-need-animations](https://emilkowal.ski/ui/you-dont-need-animations)。
- **入りより出を速く**: Atlassian の motion の原則は、出ていく動きを入る動きより速くして、閉じた物が作業の邪魔をしないようにすると述べている ❓ — [Atlassian Design: Motion](https://atlassian.design/foundations/motion)。Material の `MaterialFade` も入りが 400ms、出が 150ms と非対称（§3 ✅）。
- **Material の「ふつう」と「Expressive」の違い**: M3 のスプリングは spatial（位置・大きさ）と effects（不透明度・色）に分かれ、Expressive は spatial だけ減衰を下げて弾ませる（既存ノート §2-3 ✅）。Material Components for Android の文書は「Spatial springs cover animations that move something on screen」「Effects springs cover non-spatial properties such as opacity」と説明している ❓（検索抜粋。既存ノートで本文確認済みの [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md) と同じ内容）。
- **Apple の既定の動きはスプリング**: SwiftUI の `Animation.default` は iOS 17 以降 `spring(response: 0.55, dampingFraction: 1.0, blendDuration: 0.0)`。iOS 17 より前は `easeInOut` ✅ — [Apple: Animation.default](https://developer.apple.com/documentation/swiftui/animation/default)（JSON 版を取得）。
- **Apple の bounce = Motion の bounce**: Motion 15 のソースに「Maps bounce to a damping ratio as SwiftUI does: 0 is critically damped, and it approaches undamped towards 1 and infinitely overdamped towards -1」とあり、式は bounce ≥ 0 のとき 減衰比 = 1 − bounce、bounce < 0 のとき 1 / (1 + bounce) ✅ — npm `motion@15.0.2` が使う `motion-dom` の `animation/generators/spring.mjs`（[npm: motion](https://www.npmjs.com/package/motion)、[GitHub: motiondivision/motion](https://github.com/motiondivision/motion)）。
- **ディズニーの12原則の UI 版のまとめ**は既存ノート §3-6 / §3-7 にある。今回、Raphael Salaja の「userinterface-wiki」に「12 principles of animation」のページがあることだけ確認した ❓ — [userinterface-wiki: 12 principles of animation](https://mintlify.com/raphaelsalaja/userinterface-wiki/animation/12-principles-of-animation)（本文未取得）。
- **物らしさ（Physicality）の規則** ✅ — [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md):
  - 「Never `scale(0)`」。現れるときは `scale(0.9–0.97)` + `opacity: 0` から。
  - ポップオーバーは押した場所から広げる（`transform-origin` をきっかけの位置に）。モーダルは画面の中央からでよい。
  - 押したときの反応は `:active` で `scale(0.97)`、`transition: transform 160ms`（0.95〜0.98 の範囲）。
  - 「Asymmetric timing」: 利用者が決めている間はゆっくり、システムが反応するときは速く（例: 長押しで削除のオーバーレイは押す間 2s linear、離すと 200ms）。
  - 「Cohesion」: 遊びのある部品は弾ませてよい、業務のダッシュボードは「crisp and fast」に。

### Inferences
- **ディズニーの12原則を UI の数値に落とすと**（推論）:

| 原則 | UI での意味 | 具体値の例（出典は §3） |
|---|---|---|
| Slow in / slow out | イージング | 入る: `cubic-bezier(0.05,0.7,0.1,1)`（M3 emphasized decelerate）。出る: `cubic-bezier(0.3,0,0.8,0.15)` |
| Timing | 長さ | 小さな部品 100〜200ms、シート 400〜500ms、全画面 400〜540ms |
| Anticipation | 予備動作 | 押した瞬間の `scale(0.97)`（決定の前ぶれ） |
| Follow through / overlapping | スプリングのわずかな行き過ぎ、親子の時間差 | bounce 0.1〜0.2（行き過ぎ 0.15〜1.5%）、子は 30〜80ms 遅れ |
| Arc | 曲線の軌道 | Material container transform の ARC パス（§3 の閾値） |
| Staging | 1画面で目立つ動きは1つ | 共有要素だけ動かし、ほかはフェード |
| Squash & stretch / Exaggeration | 誇張 | 子ども向け・お祝いだけ（M3 Expressive の fast spatial bounce 0.4 相当） |
| Secondary action | 付随する動き | 背景の暗転（シートの背後の `opacity`）、前の画面の縮小（0.915） |

- 「よく使う操作ほど動かさない」は、KR EDGE（キーボード中心の分析端末）で特に効く。OUR MEMORY やタイスタは「ときどき〜まれ」の操作が多く、標準の動きを付けてよい範囲が広い。

### Gaps
- NN/g の「動きの目的」系の記事（feedback / state change / navigation / signifier など）は nngroup.com に接続できず、本文を確認できなかった。
- m3.material.io の現在の「Transition patterns」ページの名前（Forward and backward / Lateral / Top level など、既存ノートの記憶ベースの記述）は今回も確認できなかった。
- Material の M2 時代の原則「Informative / Focused / Expressive」は調査者の記憶（❓一般知識・未再確認）で、出典を取得していない。

---

## 2. 名前つき遷移カタログ：いつ使い、既定値はいくつか

### Takeaway
既存ノートの11パターン（shared element、container transform、shared axis、fade through、fade、crossfade、morph、zoom、push、sheet、expand）に、**ソースコードで確かめた既定値**（Material の4つの遷移、Ionic が再現した iOS の push とシート、Vaul / Sonner の値）と、**新しい名前**（elevation scale、card modal（背後が縮むシート）、cube、card stack / swipe deck、page curl、matched geometry、text-to-bubble morph、number roll、value flash、shake、press feedback、origin-aware popover、clip-path reveal、blur-masked crossfade）を足した。選び方は「2画面の関係」と「使う頻度」で決める。

### Cited Findings

#### 2-1. 既定値つきの遷移の早見表
| 名前（英） | 日本語 | いつ使う | 既定の値（出典） | 確認 |
|---|---|---|---|---|
| Container transform | コンテナ変換 | カード→詳細、検索欄→全画面 | 入る 500ms（`motionDurationLong2`）、戻る 400ms（`motionDurationMedium4`）、emphasized。フェードの区間: 入るとき進行の 0〜25%、戻るとき 60〜90%。形（角丸）のマスク: 入る 0〜75%、戻る 30〜90%。既定のフェードは `FADE_MODE_IN`（「only fade in the incoming content, without changing the opacity of the outgoing content」）。ほかに OUT / CROSS / THROUGH（THROUGH は「sequentially fade out ... and fade in」） | ✅ [MaterialContainerTransform.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialContainerTransform.java) |
| Container transform（ARC パス） | 弧を描くコンテナ変換 | 曲線の軌道で動かしたいとき | 入るとき: フェード 10〜40%、拡大 10〜100%、形 10〜90%。戻るとき: フェード 60〜90%、形 20〜90% | ✅ 同上 |
| Fade through | フェードスルー | 関係のない画面（下のタブ切り替え） | 450ms（`motionDurationLong1`）、emphasized。入る側は 92% から拡大。出る側は縮まない。区切り 0.35（出る側は進行の 0〜35% で消え、入る側は 35〜100% で現れる） | ✅ [MaterialFadeThrough.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialFadeThrough.java)、[FadeThroughProvider.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/FadeThroughProvider.java)（`createDisappear` / `createAppear` の startFraction・endFraction で確認） |
| Fade（Material） | フェード（画面内の出入り） | ダイアログ、メニュー、FAB | 入る 400ms（`motionDurationMedium4`、emphasized decelerate）、出る 150ms（`motionDurationShort3`、emphasized accelerate）。入る側は 80% から拡大し、不透明度は最初の 30% で終わる | ✅ [MaterialFade.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialFade.java) |
| Elevation scale | 奥行きの縮小 | container transform などの背後の画面を少し縮める | 85%（0.85）まで縮む／85% から戻る | ✅ [MaterialElevationScale.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialElevationScale.java) |
| Shared axis X/Y/Z | 共有軸 | 順序・階層のある移動 | 450ms、emphasized（既存ノート §1-3） | ✅（既存ノート） |
| iOS push / pop（Web での再現） | プッシュ / ポップ | 階層を下りる・戻る | 540ms、`cubic-bezier(0.32,0.72,0,1)`。新しい画面は右 99.5% → 0。前の画面は 0 → 左 −33% へ動き、不透明度 1 → 0.8。戻るときは逆 | ✅ [Ionic: ios.transition.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/utils/transition/ios.transition.ts) |
| Android 風のページ遷移（Web での再現） | 下から少し上がって現れる | Android 風の画面の切り替え | 入る 280ms `cubic-bezier(0.36,0.66,0.04,1)`、下から上へ移動＋不透明度 0.01→1。出る 200ms `cubic-bezier(0.47,0,0.745,0.715)` | ✅ [Ionic: md.transition.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/utils/transition/md.transition.ts) |
| Sheet / modal present（iOS） | シート / モーダルのせり上がり | 作成・情報・設定の一時的な画面 | 500ms、`cubic-bezier(0.32,0.72,0,1)`、`translateY(100vh)` → 0、背景は 0.01 → 指定の濃さ。閉じるときも 500ms | ✅ [Ionic: modal ios.enter.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/components/modal/animations/ios.enter.ts)、[ios.leave.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/components/modal/animations/ios.leave.ts) |
| Card modal（背後が縮むシート） | カード型シート | iOS 13 以降の「後ろの画面が少し縮んで奥へ下がる」シート | 背後の画面が 0.915 倍に縮む（`MIN_PRESENTING_SCALE`）。下へ引いて閉じる操作の閾値 0.5 | ✅ [Ionic: swipe-to-close.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/components/modal/gestures/swipe-to-close.ts) |
| Drawer（Vaul） | 下から出るドロワー | モバイルの Web で iOS 風のシート | 0.5s、`cubic-bezier(0.32,0.72,0,1)`。速さの閾値 0.4（指を離したときの速さ。単位は px/ms と思われるが未確認）、閉じる距離の閾値 0.25（高さの 25%）。背後の角丸 8px、重ねたときのずれ 16px、背後を下げる上端の余白 26px | ✅ [Vaul: constants.ts](https://raw.githubusercontent.com/emilkowalski/vaul/main/src/constants.ts)、[style.css](https://raw.githubusercontent.com/emilkowalski/vaul/main/src/style.css) |
| Toast（Sonner） | トースト | 保存完了などの短い知らせ | 表示 4000ms、同時に見せるのは3枚、間隔 14px、横幅 356px、スワイプで消す閾値 45px、外すまで 200ms。動きは `transform 400ms`・`opacity 400ms`・`height 400ms`、出現は `300ms ease` | ✅ [Sonner: index.tsx](https://raw.githubusercontent.com/emilkowalski/sonner/main/src/index.tsx)、[styles.css](https://raw.githubusercontent.com/emilkowalski/sonner/main/src/styles.css) |
| Staggered entrance | スタッガー（時間差の登場） | 一覧の最初の表示 | 1要素ごとに 30〜80ms。例: 各要素 300ms、`translateY(8px)` から、遅れ 50ms・90ms（間隔を均一にしない） | ✅ [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md) |
| Press feedback | 押し込み | ボタン・カード・タブ | `scale(0.97)`、160ms（0.95〜0.98） | ✅ 同上 |
| Origin-aware popover | 起点から開くポップオーバー | メニュー、ツールチップ | `scale(0.9〜0.97)` + 不透明度 0 から、`transform-origin` は押した場所。ツールチップ・小さなポップオーバー 125〜200ms、ドロップダウン 150〜250ms | ✅ 同上 |
| Clip-path reveal | クリップで現れる | スクロールでの表示、長押しで削除、比較スライダー | `clip-path: inset(0 0 100% 0)` → `inset(0 0 0 0)` | ✅ 同上 |
| Blur-masked crossfade | ぼかしでなじませるクロスフェード | 2つの状態が重なって見えてしまうとき | 切り替えの間だけ `filter: blur(2px)`。20px 未満に（重いブラーは特に Safari で高くつく） | ✅ 同上 |

#### 2-2. 値の出典がアプリの観察・第三者に限られるもの
- **Zoom transition（iOS 18 以降）**: タップしたセルが次の画面に「morph」し、遷移の最初から途中まで、いつでもつかんで動かせる（continuously interactive）。同じ UI 要素が画面に残るので連続性が高まる ❓ — [WWDC24 10145](https://developer.apple.com/videos/play/wwdc2024/10145/?time=127)（既存ノート §1-8 の補足）。
- **Matched geometry**: SwiftUI の `matchedGeometryEffect`。同じ ID の2つのビューの位置と大きさをつなげる（❓一般知識・未再確認）。Web では View Transitions の同名要素、Motion の `layoutId` が同じ役割（推論）。
- **Cube（キューブ遷移）**: Instagram のストーリーで、次の人のストーリーへ横にスワイプすると、立方体を回すように面が切り替わる。指の動き（pan）で回転が進む ❓ — [Medium: Building Instagram Stories](https://medium.com/@yousefkama/d14763682e98)、[Swiper: Cube slider（CSS の 3D transform で各スライドを立方体の面に置く）](https://studio.swiperjs.com/templates/cube-slider)。Instagram 自身の説明は見つからなかった。
- **Text-to-bubble morph（入力欄→吹き出し）**: Telegram（2021年6月）は iOS で、送った文字が入力欄から吹き出しへ形を変えながら移り、スタンプや絵文字はキーボードからチャットへ「跳ねて」移る。電池を減らさない軽い動きにした、と告知 ❓ — [Telegram Blog: Animated Backgrounds](https://telegram.org/blog/animated-backgrounds)。Android 版の開発コンテスト（2021）は、短文・長文・リンクのプレビュー・絵文字・スタンプ・写真・音声・動画・連続送信のそれぞれに送信の動きを作り、部品ごとの値を調整できるエディタを求めていた ❓ — [Telegram Android Contest 2021 Round 2](https://contest.com/docs/android2021-r2)。文字の色は「入力欄の色 → 送信した吹き出しの文字色」に変える（逆の色にしてしまう不具合が報告・修正された）❓ — [Telegram Bugs #7616](https://bugs.telegram.org/c/7616)。
- **Draggable insert（Things 3 の Magic Plus）**: 右下の ＋ をタップすると新規作成、ドラッグすると一覧の好きな位置に新しい項目を差し込める ❓ — [MacStories: Things 3 review（2017）](https://www.macstories.net/reviews/things-3-beauty-and-delight-in-a-task-manager/)。2025年9月の「Things for OS 26」で、このボタンは指の動きに合わせて形が少し歪む「liquid」な性質になった ❓ — [Cultured Code Blog](https://culturedcode.com/things/blog/2025/09/things-for-os-26/)。
- **Number roll / animated number**: `@number-flow/react` は数字の桁ごとの入れ替わりを動かすライブラリで、本体に `prefers-reduced-motion: reduce` の判定が入っている ✅（調査者が npm の 0.6.2 をバンドルして文字列を確認）— [npm: @number-flow/react](https://www.npmjs.com/package/@number-flow/react)。

### Inferences
- **選び方の決定木（推論）**:
  1. 同じ物（写真・カード）が前後の画面にある → shared element / zoom / container transform。
  2. 順序・階層がある → push（階層）か shared axis X（手順）・Y（縦に並ぶ物）・Z（親子）。
  3. 関係がない → fade through（Material）か短いクロスフェード。
  4. 今の画面の上に一時的に出す → sheet / card modal / popover / toast。
  5. 1日に何十回も使う → 動かさない、または 100〜150ms の不透明度だけ。
- **page curl（ページめくり）・cube・3D の card flip** は「本・ストーリー・カード」という比喩が強いときだけ使う。WCAG の Understanding 2.3.3 は「prefers-reduced-motion で無効になるページめくり」を例に挙げている（既存ノート §5-3 ✅）。回転は前庭系のトリガーになりやすい（既存ノート §5-2 ❓）ので、動きを減らす設定では必ずクロスフェードに置き換える。
- **card stack / swipe deck（カードの山を左右に払う）**: 一番上のカードが指に追従し、横の移動量に比例して少し回転し、閾値を越えるか速く払うと飛んでいき、下のカードが 0.95 → 1 に拡大して前へ出る（よく知られた形。❓一般知識）。閾値は Vaul の「距離 25% または速さ 0.4」や STANDARDS.md の「速さ > 約 0.11 で閉じる」（§3）を出発点に実機で調整する。
- **value flash（数字が変わった瞬間に背景色を一瞬つけて消す）** と **shake（誤りで左右に震える）** は、出典で値を確かめられなかった（Gaps）。どちらも「色・不透明度だけ」「小さく短く」にすれば M3 の effects（弾まない）に当たる。

### Gaps
- page curl（iBooks 風）、Apple Music のミニプレーヤー → 全画面の展開、Arc の動きについて、信頼できる出典を取得できなかった。
- Vaul の速さの閾値 0.4 の単位（px/ms か）をコードの使われ方まで追って確かめていない。
- value flash と shake の推奨値（長さ・振幅・回数）の公式なガイドラインは見つからなかった。
- Instagram・Telegram の実際の長さやイージングは非公開（Telegram はオープンソースだが、今回はコードを読んでいない）。

---

## 3. 具体的な数値：長さ・イージング・スプリングと、その換算

### Takeaway
スプリングは流派ごとに書き方が違うが、すべて「質量1のばね（stiffness・damping）」に直せる。Apple の `duration` はばねの周期 2π/√stiffness、`bounce` は 1 − 減衰比で、Apple 自身の例（duration 0.5・bounce 0.3 → stiffness 157.9・damping 17.6）がこの式と一致する。Motion の `visualDuration` は Apple の duration の **1/1.2**（同じ見た目にするには Apple の値を 1.2 で割る）。落ち着いたアプリの基準は「bounce 0〜0.1、周期 0.3〜0.45s」、イージングなら `cubic-bezier(0.32,0.72,0,1)`（iOS 風）か `cubic-bezier(0.23,1,0.32,1)`（強い ease-out）。

### Cited Findings

#### 3-1. Apple（SwiftUI）の既定値 ✅
| API | 既定値 | 出典 |
|---|---|---|
| `Animation.default`（iOS 17 以降） | `spring(response: 0.55, dampingFraction: 1.0, blendDuration: 0)` | [Animation.default](https://developer.apple.com/documentation/swiftui/animation/default) |
| `spring(response:dampingFraction:blendDuration:)` | response 0.5、dampingFraction 0.825、blendDuration 0。「each animation will be replaced by their successor, preserving velocity」 | [spring(response:dampingFraction:blendDuration:)](https://developer.apple.com/documentation/swiftui/animation/spring(response:dampingfraction:blendduration:)) |
| `interactiveSpring(...)` | response 0.15、dampingFraction 0.86、blendDuration 0.25。「intended for driving interactive animations」 | [interactiveSpring](https://developer.apple.com/documentation/swiftui/animation/interactivespring(response:dampingfraction:blendduration:)) |
| `Spring(duration:bounce:)` | duration 0.5、bounce 0.0 | [Spring init(duration:bounce:)](https://developer.apple.com/documentation/swiftui/spring/init(duration:bounce:)) |
| `.smooth` / `.snappy` / `.bouncy`（`(duration:extraBounce:)` 版） | どれも duration 0.5、extraBounce 0.0。smooth =「no bounce」、snappy =「small amount of bounce」、bouncy =「higher amount of bounce」 | [smooth(duration:extraBounce:)](https://developer.apple.com/documentation/swiftui/animation/smooth(duration:extrabounce:)) ほか |
| `Spring` の換算の例 | `Spring(duration: 0.5, bounce: 0.3)` → mass 1.0、stiffness 157.9、damping 17.6。`Spring(mass: 1, stiffness: 100, damping: 10)` → duration 0.63、bounce 0.5 | [Spring](https://developer.apple.com/documentation/swiftui/spring) |

#### 3-2. Motion（旧 Framer Motion）15.0.2 のソースの値 ✅
出典: npm [motion@15.0.2](https://www.npmjs.com/package/motion)（2026-12-08 更新）が使う `motion-dom` の `animation/generators/spring.mjs` と `animation/utils/default-transitions.ts`（パッケージ内のソースマップに元の TypeScript がある）。
- 物理の既定値: stiffness 100、damping 10、mass 1.0（既存ノートの「stiffness の既定値は 1 か 100 か食い違う」は、v15 では **100** と確定）。
- 長さで指定するときの既定値: duration 800ms、bounce 0.3。`visualDuration` の既定値 0.3s。
- `visualDuration` の換算: 角振動数 = 2π / (visualDuration × 1.2)、stiffness = その2乗、damping = 2 × 減衰比 × √stiffness（bounce が負のときは過減衰の補正が入る）。
- **何も指定しないときの既定の動き**: `x`・`y`・`rotate` などの transform → スプリング stiffness 500・damping 25・restSpeed 10。`scale` → stiffness 550・damping 30（行き先が 0 なら臨界減衰）。それ以外の値（opacity・色など）→ `ease: [0.25, 0.1, 0.35, 1]`・0.3s（コメント「a slightly shallower version of the default browser easing curve」）。3つ以上のキーフレーム → 0.8s。
- スプリングを WAAPI で動かすとき、曲線を CSS の `linear(...)` に変換して渡す（`generateLinearEasing`）。GPU で動かせる値は `opacity`・`clipPath`・`filter`・`transform` の4つ。色は WAAPI（sRGB で混ぜる）と JS（線形の色空間で混ぜる）で混ぜ方が違い、途中で止めると色が跳ぶので対象外、とコメントにある。

#### 3-3. React Spring 10 の既定値 ✅
出典: npm [@react-spring/core](https://www.npmjs.com/package/@react-spring/core)（`@react-spring/web@10.1.2` に含まれる `constants.ts`）。`tension` = stiffness、`friction` = damping、既定の mass 1。
| プリセット | tension / friction |
|---|---|
| default | 170 / 26 |
| gentle | 120 / 14 |
| wobbly | 180 / 12 |
| stiff | 210 / 20 |
| slow | 280 / 60 |
| molasses | 280 / 120 |

#### 3-4. Web で iOS らしさを再現する値（Ionic / Vaul / Sonner）✅
- iOS の push: 540ms・`cubic-bezier(0.32,0.72,0,1)`。iOS のシート: 500ms・同じ曲線。Vaul のドロワー: 0.5s・同じ曲線（§2-1 の表）。つまり **`cubic-bezier(0.32,0.72,0,1)` が Web での「iOS の画面の動き」の定番**。STANDARDS.md もこれを `--ease-drawer`（「iOS-like drawer curve (Ionic)」）として挙げている ✅ — [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)。
- Sonner は「少し遅め、ease-out ではなく `ease`」で上品に感じさせている、と STANDARDS.md は説明している ✅（同上）。

#### 3-5. 長さ・イージングの推奨表（STANDARDS.md）✅
- 長さ: 押した反応 100〜160ms、ツールチップ・小さなポップオーバー 125〜200ms、ドロップダウン・セレクト 150〜250ms、モーダル・ドロワー 200〜500ms。「UI animations stay under 300ms」で、モーダル・ドロワー・シート・トーストは例外。「A 180ms dropdown feels more responsive than a 400ms one」。
- イージングの選び方: 入る・出る → ease-out、画面内で動く・形が変わる → ease-in-out、ホバー・色 → ease、一定の動き（流れる文字・進捗）→ linear。「Never ease-in on UI」。
- 強い曲線: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`、`--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)`、`--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)`。CSS 組み込みのイージングは「too weak」。
- スプリング: Apple 流 `{ type: "spring", duration: 0.5, bounce: 0.2 }` を推奨。bounce は 0.1〜0.3 に抑え、多くの UI では弾ませない（指で払って閉じる操作と遊びのある操作だけ）。
- 中断: CSS の transition は途中で行き先を変えられるが、`@keyframes` は 0 からやり直しになる。何度も起きる動き（トーストの追加、トグル）には transition を使う。

#### 3-6. Material の長さ（遷移ごと）✅
§2-1 の表のとおり: container transform 500 / 400ms、fade through 450ms、shared axis 450ms、fade 400 / 150ms。曲線はすべて emphasized 系（値は既存ノート §2-1）。

### Inferences
- **スプリングの換算表（計算）**: 式は 周期 T = 2π/√stiffness（Apple の duration に相当）、減衰比 ζ = damping / (2√stiffness)、Apple・Motion の bounce = 1 − ζ（ζ ≤ 1 のとき）、Motion の visualDuration = T / 1.2、行き過ぎ（overshoot）= exp(−πζ/√(1−ζ²))。

| 設定 | stiffness | damping | ζ | bounce 相当 | T（Apple duration） | Motion visualDuration | 行き過ぎ |
|---|---|---|---|---|---|---|---|
| SwiftUI `.default` | 130.5 | 22.85 | 1.00 | 0 | 0.55s | 0.46s | 0% |
| SwiftUI `spring()` 既定 | 157.9 | 20.73 | 0.825 | 0.175 | 0.50s | 0.42s | 約 1.0% |
| SwiftUI `interactiveSpring` | 1754.6 | 72.05 | 0.86 | 0.14 | 0.15s | 0.125s | 約 0.5% |
| Apple 例 duration 0.5 / bounce 0.3 | 157.9 | 17.6 | 0.70 | 0.3 | 0.50s | 0.42s | 約 4.6% |
| STANDARDS.md 例 0.5 / 0.2 | 157.9 | 20.1 | 0.80 | 0.2 | 0.50s | 0.42s | 約 1.5% |
| M3 Standard fast / default / slow spatial | 1400 / 700 / 300 | 67.4 / 47.6 / 31.2 | 0.90 | 0.1 | 0.17 / 0.24 / 0.36s | 0.14 / 0.20 / 0.30s | 約 0.15% |
| M3 Expressive fast spatial | 800 | 33.9 | 0.60 | 0.4 | 0.22s | 0.19s | 約 9.5% |
| M3 Expressive default / slow spatial | 380 / 200 | 31.2 / 22.6 | 0.80 | 0.2 | 0.32 / 0.44s | 0.27 / 0.37s | 約 1.5% |
| M3 effects fast / default / slow | 3800 / 1600 / 800 | 123 / 80 / 56.6 | 1.00 | 0 | 0.10 / 0.16 / 0.22s | — | 0% |
| React Spring default | 170 | 26 | 0.997 | 約 0 | 0.48s | 0.40s | ほぼ 0% |
| React Spring gentle | 120 | 14 | 0.64 | 0.36 | 0.57s | 0.48s | 約 7.3% |
| React Spring wobbly | 180 | 12 | 0.45 | 0.55 | 0.47s | 0.39s | 約 21% |
| React Spring stiff | 210 | 20 | 0.69 | 0.31 | 0.43s | 0.36s | 約 5% |
| React Spring slow / molasses | 280 | 60 / 120 | 1.79 / 3.59 | 負（過減衰） | — | — | 0% |
| Motion 物理の既定 | 100 | 10 | 0.50 | 0.5 | 0.63s | 0.52s | 約 16% |
| Motion の x・y の既定 | 500 | 25 | 0.56 | 0.44 | 0.28s | 0.23s | 約 12% |
| Motion の scale の既定 | 550 | 30 | 0.64 | 0.36 | 0.27s | 0.22s | 約 7.3% |

  - 読み取れること: **Motion は何も指定しないと x・y が約12%行き過ぎる**（弾む）。落ち着いた UI では、Motion を使うときに必ず `bounce: 0`（または Apple の `.smooth` 相当）を明示する必要がある。React Spring の default はほぼ臨界減衰で弾まない。
  - Apple の bounce 0.15（snappy の例として WWDC でよく出る値、❓）は行き過ぎが約0.6%で、目ではほぼ分からない。「弾んで見える」のは bounce 0.3（約4.6%）あたりから。
- **CSS だけでスプリングを使う（`linear()`、計算）**: 上の式で曲線を計算し、0.1% 以内に落ち着くまでの時間を長さにした。
  - Apple `duration 0.4, bounce 0`（弾まない・落ち着く）→ 長さ **587ms**（≒600ms）:
    `linear(0, 0.079, 0.236, 0.403, 0.551, 0.671, 0.764, 0.833, 0.883, 0.919, 0.944, 0.962, 0.974, 0.983, 0.988, 0.992, 0.995, 0.997, 0.998, 0.998, 1)`
  - Apple `duration 0.5, bounce 0.15`（ごくわずかに行き過ぎる）→ 長さ **696ms**（≒700ms）:
    `linear(0, 0.036, 0.122, 0.233, 0.352, 0.467, 0.573, 0.666, 0.745, 0.81, 0.862, 0.903, 0.935, 0.958, 0.975, 0.987, 0.995, 1.001, 1.004, 1.006, 1.006, 1.006, 1.006, 1.005, 1.004, 1.004, 1.003, 1.002, 1.002, 1.001, 1)`
  - 注意: 長さの後半はほとんど動かないので、体感の長さは周期（0.4s / 0.5s）に近い。`linear()` は Safari 17.2 以降（§4）。Safari 17.2 で `linear()` の弾みが失われる不具合の報告があった（既存ノート §6-7、修正は未確認）ので、実機で確かめる。
- **3つのアプリで共有できるモーション・トークンの案（推論）**:

| トークン | 値 | 用途 |
|---|---|---|
| `--motion-press` | 120ms `cubic-bezier(0.23,1,0.32,1)`、`scale(0.97)` | 押した反応 |
| `--motion-fast` | 160ms 同上 | ホバー、小さなポップオーバー、色の変化 |
| `--motion-base` | 220ms 同上 | ドロップダウン、トースト以外の小さな出入り、タブの中身のフェード |
| `--motion-exit` | 150ms `cubic-bezier(0.3,0,0.8,0.15)` | 出ていく物（入りより短く） |
| `--motion-screen` | 400ms `cubic-bezier(0.32,0.72,0,1)` | 画面の切り替え・共有要素 |
| `--motion-sheet` | 500ms `cubic-bezier(0.32,0.72,0,1)` | シート・ドロワー |
| `--spring-calm` | Apple duration 0.4 / bounce 0（Motion なら `visualDuration: 0.33, bounce: 0`、CSS なら上の `linear()` で 600ms） | 指を離した後の戻り・閉じ |
| `--spring-lively` | Apple duration 0.35 / bounce 0.1（stiffness 322、damping 32.3） | タブの選択の印、小さな部品 |

### Gaps
- SwiftUI の `.snappy` / `.bouncy` の**基準の bounce の値**は、ドキュメントに数値がない（extraBounce の既定 0 だけが分かる）。WWDC23 の例の 0.15 / 0.3 がそのまま使われているかは未確認。
- iOS の UIKit の標準の push（UINavigationController）の実際の長さ・曲線の公式な数値は見つからなかった。Ionic の 540ms は Ionic による再現値。
- 行き過ぎ（%）は減衰振動の標準的な式による計算で、各ライブラリの実際の描画（休止の判定 restSpeed など）とは少し違う。

---

## 4. Web / PWA での実装（2026年12月の対応状況、React / Next.js、ライブラリの比較、FLIP）

### Takeaway
2026年12月10日時点で、**View Transitions（同じ文書内）・types・`view-transition-class`・`match-element`・スクロール連動アニメーション・`linear()`・`@starting-style`・Navigation API が、Chrome・Safari・Firefox の現行版すべてにそろった**（Firefox はスクロール連動が 159＝2026-10-27、ページをまたぐ View Transitions が MDN では 162＝2026-12-08）。Chrome だけにあるのは、要素単位の View Transitions（`element.startViewTransition`、Chrome 147）、入れ子のグループ（`view-transition-group`、140）、`waitUntil`（144）、`interpolate-size` / `calc-size()`（129）。ライブラリは、**まず 0KB（CSS・View Transitions・WAAPI）で作り、指で動かす所だけ Motion を遅延読み込み**が Next.js の PWA に合う。Lottie / Rive は WASM が 0.4〜1MB（gzip）あり、お祝いなど一部だけに。

### Cited Findings

#### 4-1. 対応バージョン表（✅ MDN browser-compat-data の main ブランチ と caniuse のデータファイルを 2026-12-10 に取得）
iOS の Safari は BCD では「Safari と同じ（mirror）」。現行版: iOS Safari 27.2（2026-10-26、27.3 はベータ）、Firefox 162（2026-12-08）、Chrome 159（2026-12-08）✅ — [BCD browsers/safari_ios.json](https://raw.githubusercontent.com/mdn/browser-compat-data/main/browsers/safari_ios.json)、[firefox.json](https://raw.githubusercontent.com/mdn/browser-compat-data/main/browsers/firefox.json)、[chrome.json](https://raw.githubusercontent.com/mdn/browser-compat-data/main/browsers/chrome.json)。

| 機能 | Chrome | Safari / iOS | Firefox | 出典 |
|---|---|---|---|---|
| View Transitions（同じ文書内）`document.startViewTransition` | 111（2023-03-07） | 18.0 | 144（2025-10-14） | [caniuse data: view-transitions](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/view-transitions.json)、[BCD api/Document](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Document.json) |
| `startViewTransition({ update, types })`（types） | 125（2024-05-14） | 18.2（2024-12-11） | **147（2026-01-13）** | BCD api/Document、[BCD api/ViewTransition](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/ViewTransition.json) |
| ページをまたぐもの `@view-transition { navigation: auto }` | 126（2024-06-11） | 18.2 | **BCD: 162（2026-12-08）**／caniuse: 144〜164 を「部分対応（Level 1 のみ）」 | [BCD css/at-rules/view-transition](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/view-transition.json)、[caniuse data: cross-document-view-transitions](https://raw.githubusercontent.com/Fyrd/caniuse/main/features-json/cross-document-view-transitions.json)（**食い違い**） |
| `view-transition-class` | 125 | 18.2 | 144 | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/view-transition-class.json) |
| `view-transition-name: match-element` | 137（2025-05-27） | 18.4（2025-03-31） | 144 | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/view-transition-name.json) |
| `document.activeViewTransition` | 142 | 26.2（2025-12-12） | 147 | BCD api/Document |
| 要素単位（scoped）`element.startViewTransition` | **147（2026-04-07）** | なし | なし | [BCD api/Element](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Element.json) |
| 入れ子のグループ `view-transition-group`（CSS プロパティ） | 140 | なし | なし | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/view-transition-group.json) |
| `ViewTransition.waitUntil()` | 144 | なし | なし | BCD api/ViewTransition |
| Navigation API | 102 | **26.2** | 147 | [BCD api/Navigation](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Navigation.json) |
| スクロール連動 `animation-timeline: scroll()/view()` | 115（2023-07-18） | 26.0 | **159（2026-10-27）** | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/animation-timeline.json) |
| WAAPI の `timeline` / `rangeStart` / `rangeEnd` | 85 / 115 | 16 / 26 | 159 | BCD api/Element |
| `Element.animate()`（WAAPI） | 36 | **13.1** | 48 | BCD api/Element（既存ノートの「13.1（❓）」を確認） |
| `linear()` イージング | 113 | 17.2 | 112 | [BCD css/types/easing-function](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/easing-function.json) |
| `@starting-style` | 117 | 17.5 | 129（2024-08-06） | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/starting-style.json) |
| `transition-behavior: allow-discrete` | 117 | 17.4 | 129 | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/transition-behavior.json) |
| `display` を transition できる | 117 | 18 | なし | 同上 |
| `interpolate-size`（`height: auto` へ動かす） | 129 | **Technology Preview のみ** | なし | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/interpolate-size.json) |
| `calc-size()` | 129 | なし | なし | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/calc-size.json) |
| `::details-content` | 131 | 18.4 | 143 | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/selectors/details-content.json) |
| `sibling-index()` | 138 | 26.2 | 154（2026-08-18） | [BCD](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/sibling-index.json) |

- 既存ノートで「InfoQ の記事は日付が合わない」とした Firefox のスクロール連動は、BCD では **Firefox 159 = 2026-10-27** で、InfoQ の内容と一致した ✅。
- 既存ノートの Gaps「`interpolate-size` / `calc-size()` の Safari 対応」は、**2026年12月時点の正式版 Safari では未対応**（Technology Preview のみ）✅。iPhone で高さ 0 → auto を動かすなら、`grid-template-rows: 0fr → 1fr` か、高さを測って transform / WAAPI で動かす必要がある（推論）。

#### 4-2. React / Next.js
- React 19.3 で `<ViewTransition>` が正式機能、Next.js の App Router は設定なしで使える、という点は既存ノート §6-3 / §6-4 ✅。OUR MEMORY は next 16.5.1 / react 19.3.1 なので、この条件を満たす ✅（`web/package.json`）。
- 既存ノートどおり、React の View Transition は `startTransition`・Suspense・`useDeferredValue` で起き、ふつうの `setState` では起きない。ブラウザの戻る / 進むではアニメーションしない ✅（既存ノート §6-3、§6-2）。

#### 4-3. ライブラリの比較（大きさは調査者の実測 ✅）
測り方: 2026-12-10 に npm から各パッケージを取得（`--ignore-scripts`）、esbuild 0.28.2 で `--bundle --minify --format=esm`、`process.env.NODE_ENV="production"`、react / react-dom は外部扱い、`gzip -9` の大きさ。1つの import だけの最小の入口で測った。Next.js（Turbopack / webpack）での実際の大きさとは違いうる。

| ライブラリ（版、npm 更新日） | 入口 | min | gzip | 補足 |
|---|---|---|---|---|
| motion 15.0.2（2026-12-08） | `motion`（motion/react の全機能コンポーネント） | 156.0KB | **55.9KB** | 公式の「約34kb」より大きく出た（測り方の違いと思われる。❓） |
| 同 | `LazyMotion` + `m` + `domAnimation` | 97.7KB | 37.3KB | |
| 同 | `LazyMotion` + `m` のみ（機能は後から読み込む） | 16.4KB | **6.8KB** | 最初の読み込みを小さくする形 |
| 同 | `animate`（`motion/mini`、WAAPI だけ） | 8.6KB | **3.3KB** | 既存ノートの mini 3.3kb と一致 |
| 同 | `animate`（`motion`、hybrid） | 79.8KB | 30.2KB | |
| gsap 3.15.1（2026-11-30） | `gsap` コア | 71.1KB | **27.7KB** | |
| 同 | コア + ScrollTrigger + Flip | 141.0KB | 54.3KB | |
| @react-spring/web 10.1.2（2026-11-26） | `useSpring` + `animated` | 42.7KB | **17.2KB** | |
| lottie-web 5.13.0（**2025-05-21 から更新なし**） | 全部入り | 308.9KB | 78.6KB | |
| 同 | `lottie_light`（SVG のみ） | 172.2KB | 48.8KB | |
| @lottiefiles/dotlottie-web 0.83.2（2026-12-09） | `DotLottie` | 58.9KB | 12.9KB | **別に WASM 1.23MB（gzip 492KB）**。WebGL 版・WebGPU 版の WASM は gzip 541KB・550KB |
| @rive-app/canvas 2.59.0（2026-12-09） | `Rive` | 399.9KB | 100.5KB | **別に WASM 2.41MB（gzip 1.00MB）** |
| @rive-app/canvas-lite 2.59.0 | `Rive` | 237.5KB | 66.9KB | **別に WASM 923KB（gzip 380KB）** |
| @number-flow/react 0.6.2（2026-07-18） | `NumberFlow` | 18.4KB | **6.2KB** | 数字の桁の入れ替わり。reduced motion に対応 |

- **GSAP は無料**: パッケージの README に「Thanks to Webflow, GSAP is now 100% FREE including ALL of the bonus plugins like SplitText, MorphSVG ... even for commercial use!」とある。ライセンスは「Standard 'no charge' license」✅ — [npm: gsap の README](https://www.npmjs.com/package/gsap)、[GSAP Standard License](https://gsap.com/standard-license)（ライセンス本文は取得していない。条件の細部は❓）。
- **Motion の hardware acceleration**: STANDARDS.md は「Motion shorthands are hardware-accelerated from `motion` 14.2」（それより前は `x`/`y`/`scale` が rAF でメインスレッド）、「Layout animations (`layout`, `layoutId`) run on the main thread in every version」と書いている ✅ — [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)。v15 のソースで GPU 対象が opacity・clipPath・filter・transform であることは §3-2 ✅。
- **Motion の reduced motion**: `MotionConfig` に `reducedMotion` の設定があり、各要素に渡されている ✅（`framer-motion/dist/es/components/MotionConfig/index.mjs` などに `reducedMotion` の受け渡しがあることを確認。`"user"` などの値の意味は motion.dev に接続できず未確認）。
- **CSS と JS の使い分け**: 「CSS animations beat JS under load — they run off the main thread」「Use CSS for predetermined motion, JS for dynamic/interruptible」「WAAPI gives JS control with CSS performance」✅ — [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)。

#### 4-4. FLIP と共有要素
- FLIP の考え方は既存ノート §6-10。View Transitions はブラウザが前後のスナップショットを撮って FLIP 的に動かす。Motion の `layout` / `layoutId` は JS で FLIP を行い、メインスレッドで動く ✅（STANDARDS.md の記述）。
- Chrome 147 の `element.startViewTransition` は、画面全体ではなく一部の要素の中だけで View Transition を起こせる ✅（BCD に Chrome 147 から、Safari・Firefox はなし）。iPhone では使えないので、OUR MEMORY では使わない（推論）。

### Inferences
- **Next.js（App Router）の PWA での選び方（推論）**:

| やりたいこと | 第1候補（0KB） | JS が要るときの第2候補 |
|---|---|---|
| 画面遷移（一覧→詳細の共有要素、タブ） | React `<ViewTransition>` + CSS（`::view-transition-*`） | — |
| シート・ダイアログ・ポップオーバー・トースト | `<dialog>` / popover + `@starting-style` + `allow-discrete`、または Sonner（トースト） | 指で引いて閉じるなら Vaul 相当（Motion の drag） |
| 押した反応・ホバー・色 | CSS transition | — |
| 指で動かす（下へ引いて閉じる、カードを払う、ピンチ） | Pointer Events + `element.style.transform`（WAAPI で戻す） | Motion（`LazyMotion` + `m`、6.8KB から。必要な画面だけ `domAnimation` / `domMax` を後読み） |
| 並び替え・同じ画面の中の大きさの変化 | View Transitions（同じ文書内） | Motion `layout`（メインスレッド） |
| スクロールで現れる・進む | `animation-timeline: view()`（全ブラウザ対応済み） | GSAP ScrollTrigger（54KB、マーケティング用） |
| 数字の変化 | 何もしない＋`font-variant-numeric: tabular-nums` | NumberFlow（6.2KB） |
| 絵のアニメーション（お祝い、オンボーディング） | CSS / SVG / 動画（mp4・WebM のループ） | dotLottie（12.9KB + WASM 492KB）か Rive lite（66.9KB + WASM 380KB）を、その画面だけで遅延読み込み |

- React Spring は Motion と役割が重なり、iOS 風の duration / bounce の書き方もないので、新しく入れる理由は薄い（推論）。GSAP はタイムラインの細かい制御と ScrollTrigger が強みで、アプリの UI よりも LP や説明アニメーションに向く（推論）。
- iOS 版の Safari 26.2 で Navigation API が入ったので、Next.js を使わない画面でも「進む / 戻る」の向きを `navigation.addEventListener('navigate', ...)` で判断できるようになった（推論。Next.js の App Router では既存ノートの `transitionTypes` を使う）。
- Firefox の types 対応は 147（2026-01）で、既存ノートの「Firefox の types の欠落で React の遷移が動かない可能性」は、2026年12月時点の現行版では解消している ✅（BCD）。

### Gaps
- ページをまたぐ View Transitions の Firefox 対応は、BCD（162 で対応）と caniuse（144〜164 を部分対応）で食い違っている。Firefox 162 のリリースノートは確認していない。
- Motion の公式の大きさ（約34kb / 4.6kb）と実測（55.9KB / 6.8KB）の差の理由は確かめていない。Next.js の実ビルドで測る必要がある。
- ホーム画面の PWA（standalone）で、View Transitions とスクロール連動が Safari の画面と同じように動くかを明記した資料は、今回も見つからなかった。
- `motion/react` の `MotionConfig reducedMotion="user"` の正確な挙動（どの値を止めるか）は、motion.dev に接続できず未確認。

---

## 5. パフォーマンスとアクセシビリティ（既存ノートにない点だけ）

### Takeaway
既存ノートの「transform / opacity だけ」「`will-change` は控えめに」「Reduce Motion では位置の動きをやめ、不透明度は残す」「Safari は rAF を約60fps に制限、ホーム画面の PWA も 60fps」に加え、(1) 親の CSS 変数で子の transform を動かさない、(2) ブラーは 20px 未満（Safari で重い）、(3) ホバーの動きは `(hover: hover) and (pointer: fine)` の中だけ、(4) 指の操作は pointer capture と複数の指の無視、(5) スクロール連動も ProMotion で 60Hz に制限されているという報告、を足す。

### Cited Findings
- **親の CSS 変数で子を動かさない**: 「Don't drive child transforms via a CSS variable on the parent — it recalcs styles for all children. Set transform directly on the element.」✅ — [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)。
- **例外**: transform / opacity が原則だが、`clip-path` と、測った高さで動かすアコーディオンは「documented exceptions」✅（同上）。
- **ブラー**: クロスフェードのなじませには `blur(2px)` 程度、「Keep blur < 20px (heavy blur is expensive, especially Safari)」✅（同上）。
- **ホバーの扱い**: 「gate hover motion — touch fires false hovers on tap」として `@media (hover: hover) and (pointer: fine)` の中だけでホバーの動きを付ける ✅（同上）。iPhone でタップ後にホバーの見た目が残る問題を避ける。
- **指の操作の規則** ✅（同上）: 距離の閾値だけにせず速さ（距離 / 経過 ms）で判断し「> ~0.11」で閉じる。端を越えて引っ張ると、遠くへ行くほど動きが小さくなる（damping at boundaries）。ドラッグが始まったら pointer capture。始まった後の2本目の指は無視する。見えない壁で止めず、だんだん重くする。
- **Reduced motion の考え方**: 「Reduced motion means fewer and gentler animations, not zero — keep transitions that aid comprehension, remove movement/position changes.」例として、reduce のときは transform の動きをやめて `opacity` の 0.2s のフェードにする ✅（同上）。React では Motion の `useReducedMotion()` で閉じた位置を `-100%` → `0` に変える例 ✅（同上）。
- **確認の方法**: 長さを 2〜5倍にして見る、DevTools の Animations パネルで1コマずつ、指の操作は実機（開発サーバーに IP でつなぎ、Safari のリモート開発ツール）、翌日に見直す ✅（同上）。
- **ProMotion（120Hz）とスクロール連動**: ProMotion の画面でも、スクロール連動アニメーションは「threaded animation resolution」が入るまで既定で 60Hz で更新される（WebKit bug 250970 で追跡）❓ — [WebKit Bug 250970](https://bugs.webkit.org/show_bug.cgi?id=250970)（検索抜粋のみ）。2023年の別の WebKit の報告では、iPhone 13 Pro で GPU で動く CSS アニメーションも 60fps に制限されていた ❓（検索抜粋。バグ番号を特定できず）。2026年に Web アプリが 120Hz になったという WebKit のリリースノートは見つからなかった ❓ — [MacRumors](https://www.macrumors.com/how-to/enable-smoother-120hz-browsing-in-safari/)、[WebKit Bug 272226](https://bugs.webkit.org/show_bug.cgi?id=272226)。
- **Motion の GPU 化の範囲**: 色は GPU で動かさない（途中で止めると色が跳ぶため）✅（§3-2 のソース）。

### Inferences
- iPhone の PWA では、120Hz を前提にしない。60fps でもなめらかに見えるよう、**動く距離を小さく・長さを短めに**（大きな距離を速く動かすほど、60fps のコマ落ちが目立つ）。
- `prefers-reduced-motion: reduce` の置き換えは、既存ノート §5-5 の表に加えて、**押した反応の `scale(0.97)` は残してよい**（位置が変わらない小さな変化）か、色の変化だけにするかを、アプリごとに決める。
- KR EDGE のように数字が頻繁に変わる画面では、変化のたびの動きが「自動で更新される情報」（WCAG 2.2.2、既存ノート §5-4）になりうる。価格の点滅などは、止める・弱める設定を用意する（推論）。

### Gaps
- iOS 27 の Safari・ホーム画面の PWA で、CSS アニメーション・View Transitions が 120Hz で描かれるかの公式な情報は見つからなかった（実機の TestUFO などで確かめる必要がある）。
- 「速さ > 約 0.11 で閉じる」の単位（px/ms と思われる）を、Sonner のコード（`Math.abs(swipeAmount) / timeTaken`）以外で確認していない。

---

## 6. 評価の高いアプリの動き：何をしていて、なぜ気持ちよいか

### Takeaway
よく褒められる動きの共通点は、(1) **指に直接ついてくる**（レールに沿って動かすのではなく、指の下に物がある）、(2) **途中でつかめる・戻せる**、(3) **送った物・開いた物がどこから来てどこへ行ったかが見える**（入力欄→吹き出し、サムネイル→全画面）、(4) **毎日何百回も使う所は動かさない**、の4つ。ただし、ほとんどのアプリは内部の値を公開しておらず、出典は WWDC・公式ブログ・第三者の再現に限られる（多くが ❓）。

### Cited Findings
- **iOS の写真アプリ（開く・閉じる）**: iOS 18 の zoom transition は、タップしたセルが次の画面に morph し、遷移中ずっと操作でき、同じ UI 要素が画面に残ることで連続性を高める ❓ — [WWDC24 10145](https://developer.apple.com/videos/play/wwdc2024/10145/?time=127)。Apple の古いサンプルコード「PhotoTransitioning」は、1本指で下へ引いて閉じる、遷移の途中で写真に指を置いて止める、を `UIViewPropertyAnimator` で作った「fully interactive and interruptible」な遷移として説明している ❓ — [Apple: PhotoTransitioning sample](https://developer.apple.com/library/archive/samplecode/PhotoTransitioning/Introduction/Intro.html)。再現記事は、写真が縦のレールに沿ってではなく指についてくる「direct manipulation」が気持ちよさの理由だとしている ❓ — [Medium: Create transition and interaction like iOS Photos app](https://medium.com/@masamichiueta/create-transition-and-interaction-like-ios-photos-app-2b9f16313d3)。
- **Instagram のストーリー**: 人から人へは立方体を回す 3D の切り替え（cube）、指の横の動きで回る ❓ — [Medium: Building Instagram Stories](https://medium.com/@yousefkama/d14763682e98)。Instagram の公式な説明は見つからなかった。
- **Telegram**: 送った文字が入力欄から吹き出しへ形を変えて移り、スタンプ・絵文字はキーボードから跳ねて移る（2021年6月）。電池を減らさない軽い動きにした ❓ — [Telegram Blog](https://telegram.org/blog/animated-backgrounds)。部品ごとの値を調整できるエディタを開発コンテストで求めた（＝細かい調整を重ねている）❓ — [Contest 2021](https://contest.com/docs/android2021-r2)。
- **Things 3**: ＋ボタンをドラッグして好きな場所に項目を差し込む（Magic Plus）。レビューは「動きを見るためだけに引っ張りたくなる」と書いている ❓ — [MacStories](https://www.macstories.net/reviews/things-3-beauty-and-delight-in-a-task-manager/)。OS 26 向けの更新で、指の動きに合わせて少し形が歪む ❓ — [Cultured Code Blog（2025-09）](https://culturedcode.com/things/blog/2025/09/things-for-os-26/)。
- **Linear**: Linear の design engineer の Emil Kowalski は、UI の動きは 300ms 未満、動きは体感の速さを上げ利用者の操作につながっているべき、と述べている ❓ — [emilkowal.ski: You don't need animations](https://emilkowal.ski/ui/you-dont-need-animations)。第三者の分析は、Linear が速く感じる理由を、動きよりも、手元のデータ（local-first）・小さな更新・抑制に求めている ❓ — [DEV: Why Linear feels fast](https://dev.to/0xgosu/why-linear-feels-fast-local-data-small-updates-and-product-discipline-1m53)。
- **Raycast**: 開く・閉じる動きがない。1日に何百回も使う物には正しい ✅ — [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)。
- **Sonner（トースト）・Vaul（ドロワー）**: Web で「よくできた動き」の代表として広く使われるライブラリで、値は §2-1 ✅。

### Inferences
- **なぜ気持ちよいかの分解（推論）**:

| アプリ | 名前で言うと | 気持ちよさの理由 | 3つのアプリで使える形 |
|---|---|---|---|
| iOS 写真 | zoom + interactive dismiss（parenting：引く量に合わせて縮小と背景の透明化） | 元の位置へ戻る（場所の記憶）、指の下に写真がある、途中で戻せる | OUR MEMORY の写真ビューア |
| Instagram ストーリー | cube（3D の回転） | 「次の人」という区切りが体で分かる。同じ人の中は単純なタップ送り | タイスタのレッスンの区切り（ただし Reduce Motion ではクロスフェード） |
| Telegram | text-to-bubble morph | 自分の送った物の行き先が見える | OUR MEMORY のトーク（簡略版で） |
| Things 3 | draggable FAB（ドラッグで差し込み） | ボタンが「物」として扱える、置く場所を自分で決められる | OUR MEMORY のリスト・予定の追加（将来の案） |
| Linear / Raycast | 動かさない勇気 | よく使う所が速い | KR EDGE 全体 |

- Apple Music（ミニプレーヤー → 全画面）は container transform、Arc は空間の連続性の例としてよく挙がるが、今回は出典を取れなかった（Gaps）。

### Gaps
- Apple Music・Arc の動きについて、具体的な出典を取得できなかった。
- iOS の写真アプリの実際の値（長さ、閉じる閾値）は Apple が公開しておらず、第三者の再現だけ。
- Rauno Freiberg の「Invisible Details of Interaction Design」、Josh W. Comeau のスプリングの解説は、サイトに接続できず読めなかった（中断できる動き・慣性・空間の一貫性の具体例が載っているはず）。

---

## 7. 3つのアプリへの応用

### Takeaway
3つとも「0KB の CSS + View Transitions」を土台にし、指で動かす所だけ JS（Motion を遅延読み込み、または自作の Pointer Events）にする。OUR MEMORY は「写真が主役、弾まない、iOS の曲線」、KR EDGE は「ほぼ動かさない、色だけで知らせる」、タイスタは「カードを指で払う、正解・不正解の反応、まれなお祝いだけ楽しく」。数値は §2〜§3 の出典を出発点にし、実機で調整する。

### Cited Findings
- この節の値の出典: Material の遷移の既定値（§2-1 ✅）、Ionic / Vaul / Sonner の値（§2-1 ✅）、STANDARDS.md の長さ・曲線・指の操作の規則（§3-5・§5 ✅）、Apple と Motion のスプリング（§3-1・§3-2 ✅）、対応バージョン（§4-1 ✅）、ライブラリの大きさ（§4-3 ✅ 実測）。
- OUR MEMORY の方針「派手な動きは使わない」、下のタブ（ホーム・思い出・トーク・カレンダー・マップ）、浮いたカプセルのタブバー、右下の黒い ＋ は、`/home/user/memory-eve/CLAUDE.md` に書かれている ✅。既存の仕様（読み込みは下地色からフェード、流れる写真は6秒ごと、Memory Movie は控えめな拡大とクロスフェード）は既存ノートの冒頭 ✅。

### Inferences

#### 7-1. OUR MEMORY（2人の思い出 PWA、iPhone 優先、Next.js 16.5 / React 19.3）
| 場面 | 動きの名前 | 値の提案（推論） | 動きを減らす設定 |
|---|---|---|---|
| 写真グリッド → 写真ビューア | shared element（zoom 風） | `<ViewTransition name={"photo-"+id}>`。`::view-transition-group(*)` に 400ms・`cubic-bezier(0.32,0.72,0,1)`（または弾まないスプリングの `linear()` 600ms）。背景の黒は最初の 30% で 0→1（Material Fade の「不透明度は 30% で終わる」に合わせる） | 200ms のクロスフェード |
| ビューアを閉じる（下へ引く） | interactive dismiss + parenting | 指の下に写真。引いた距離 d に合わせて `scale(1 − 0.25·p)`（p = d / 画面の高さ、下限 0.75）、背景の不透明度 1 − 2p。離したとき「d > 高さの 25%」か「速さ > 0.4」（Vaul と同じ出発点）なら閉じる＝グリッドの元のセルの位置へ縮んで戻る（FLIP、400ms 同曲線）。そうでなければ `--spring-calm`（bounce 0）で戻す。2本目の指は無視、pointer capture | 引く操作はそのまま、閉じるときはフェード |
| 写真を左右に送る | 横のページング | 指に追従、離したら速さを引き継いで `--spring-calm`。弾まない | 即時の切り替え＋フェード 150ms |
| 下の5つのタブ | fade through（控えめ） | 出る側 90ms で消え、入る側は 160ms で 0.98→1 に拡大しながら現れる（Material の 450ms・0.92 は OUR MEMORY には長く大きい）。カプセルの選択の印は `--spring-lively`（duration 0.35 / bounce 0.1）で横へ移動。アイコンは押したとき `scale(0.92〜0.95)` 120ms | 印の移動なし、中身は 150ms のフェード |
| 右下の黒い ＋ → 投稿シート | press feedback + sheet（card modal は使わない） | ＋は `:active` で `scale(0.95)`。シートは 500ms・`cubic-bezier(0.32,0.72,0,1)`、背景は 0→40% 程度の暗さ。背後を 0.915 に縮める card modal は「派手」になりやすいので使わない（maybe） | 200ms のフェード |
| トーク（LINE 風）: 自分のメッセージ | 入力欄→吹き出し（簡略版の morph） | Telegram のような本物の形の変化は工数が大きい（maybe）。まずは新しい吹き出しを `translateY(8px)`+opacity 0 から 220ms `cubic-bezier(0.23,1,0.32,1)` で。右下（送った側）を `transform-origin` に | フェードのみ |
| トーク: 相手のメッセージ・リアクション | fade + 小さな scale | 吹き出しは同上（左下を起点）。リアクションは `scale(0.8)`→1、`--spring-lively`。粒子が飛ぶ表現は使わない | 色・不透明度のみ |
| トーク: 入力中の表示（…） | ループ（状態の表示） | 3つの点の不透明度 0.3↔1 を 1.2s で順番に。入力中だけ | 静止した「入力中」の文字 |
| カレンダー: 月の切り替え | shared axis X（小さく） | 横に 24px + フェード、220ms。左右のスワイプは指に追従 | クロスフェード |
| カレンダー: 日付 → その日の思い出 | container transform か sheet | 日付のセルからシートが上がる（500ms）。セルが広がる container transform は maybe | フェード |
| マップ: ピン | fade + 小さな落下 | ピンは `translateY(-8px)`→0 + opacity、200ms。選択したピンは `scale(1.15)` 160ms。下の情報シートは段階（スナップ）つきのドロワー | ピンは即時表示 |
| 写真の読み込み・流れる写真・Memory Movie | 既存ノートどおり | （変更なし） | （既存ノート §5-5） |

- 実装の組み合わせ: (1) 画面遷移・タブは React `<ViewTransition>`（0KB）。(2) シート・トーストは `<dialog>` / popover + `@starting-style`（0KB）か Sonner。(3) 写真ビューアの指の操作だけ Motion の `LazyMotion` + `m`（6.8KB から）か自作。Motion を使うなら **bounce: 0 を明示**（既定の x・y は約12%行き過ぎる。§3）。(4) 写真の色: View Transition のスナップショットは Safari 27 より前は sRGB（既存ノート §6-1）なので、HDR / P3 の写真が遷移中だけ色が変わらないか iOS 26 と 27 の実機で見る。

#### 7-2. KR EDGE（個人の FX 分析。Next.js の Web とデスクトップの端末。データが多く、数字が更新され続ける）
| 場面 | 動きの名前 | 値の提案（推論） |
|---|---|---|
| キーボードの操作・コマンドパレット・画面の切り替え | 動かさない | 1日に何百回も使うので 0ms（Raycast と同じ考え）。どうしても付けるなら不透明度だけ 100ms |
| 価格・損益の数字の更新 | value flash（色だけ） | 数字は `tabular-nums` で幅を固定し、値は即時に変える。上がった・下がった色の背景を一瞬つけ、400〜600ms で消す（effects＝弾まない）。動かすのは色・不透明度だけで、位置は動かさない |
| 1日に数回しか変わらない集計（今日の損益、勝率） | number roll | NumberFlow（6.2KB、reduced motion 対応）。ティックごとに変わる価格には使わない（うるさく、遅れて見える） |
| チャートの時間足の切り替え | crossfade（短い） | 120〜150ms のクロスフェード、または即時。十字線（crosshair）・ツールチップは指・マウスに直接ついて、イージングなし |
| パネルの開閉・ドロワー | expand / sheet | 150〜200ms、`cubic-bezier(0.23,1,0.32,1)`。`height: auto` へは `grid-template-rows: 0fr→1fr`（Safari は `interpolate-size` 未対応）。デスクトップ（Chrome）だけなら `interpolate-size` も使える |
| 通知（アラートの成立） | toast | Sonner の値（400ms、4秒表示）。重要な通知は自動で消さない |
| 設定 | アプリ内の「動きを減らす」 | OS の設定とは別に、点滅を止める・弱めるスイッチ（WCAG 2.2.2 の「自動で更新される情報」に配慮） |

- STANDARDS.md の Cohesion の考え方（「a professional dashboard should be crisp and fast」、§1）に合わせ、弾むスプリングは使わない。

#### 7-3. タイスタ（タイ語学習 PWA：単語カード、SRS の復習、レッスン）
| 場面 | 動きの名前 | 値の提案（推論） | 動きを減らす設定 |
|---|---|---|---|
| カードをめくる（表＝タイ語、裏＝意味） | card flip（3D） | `rotateY(180deg)`、350ms `cubic-bezier(0.77,0,0.175,1)`（画面内の形の変化なので ease-in-out）、`backface-visibility: hidden`、親に `perspective: 1000px` 程度 | 150ms のクロスフェード |
| SRS の評価（覚えた / まだ） | swipe deck（カードを払う） | カードは指に追従し、横の移動量に比例して最大 ±10° 傾く。離したとき「速さ > 約 0.11」か「横に 35% 以上」で飛ばす（速さを引き継いで画面外へ）。足りなければ `--spring-lively` で中央へ戻す。下のカードは 0.95→1 に拡大して前へ | ボタンで評価、カードはフェードで入れ替え |
| 正解 | feedback（色＋小さな scale） | 緑の色、`scale(1→1.04→1)` 200ms。音・触覚（PWA では限られる）で補う | 色だけ |
| 不正解 | shake（ゆれ） | 左右 ±6px を3往復、300ms 程度（出典なし。実機で調整） | 色と文字のみ |
| レッスンの手順を進む・戻る | shared axis X | 横に 30px + フェード、300ms emphasized decelerate。戻るときは逆向き | クロスフェード |
| 進捗バー | progress | `transform: scaleX()` 300ms ease-out（width を動かさない） | 即時 |
| 連続日数・レッスン完了 | number roll + お祝い（まれ） | 連続日数は NumberFlow。紙吹雪などのお祝いは「まれ」なので楽しくしてよいが、dotLottie（WASM 492KB）や Rive（WASM 380KB〜）を1つの演出のためだけに入れるのは重い。CSS / 小さな canvas か、短い動画で | 静止した「完了」表示 |
| 発音の再生中 | 状態のループ | 再生中だけ波形や点を動かす。止まったら止める | 静止アイコン |

- タイ文字は声調記号などが上下に重なるので、`scale` で文字を動かすと一瞬にじむことがある（推論。実機で確認）。文字を含むカードの拡大は 1.04 程度に抑える。

### Gaps
- 3つのアプリの提案値は、出典の値を出発点にした推論で、実機（iPhone の Safari とホーム画面の PWA、Android、Windows）で触って調整する必要がある。
- KR EDGE とタイスタのリポジトリ（Next.js のバージョン、既存の動き）は今回開いていない。React 19.3 / Next.js の View Transitions が使えるかは、それぞれの `package.json` で確かめる必要がある。
- value flash・shake・カードを払う閾値の、公式なガイドラインの数値は見つからなかった。
- 地図ライブラリの視点移動（flyTo など）の長さは、使うライブラリが決まっていないため調べていない。
