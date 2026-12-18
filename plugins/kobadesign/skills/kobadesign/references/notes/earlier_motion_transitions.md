# UI のモーション・アニメーション・画面遷移パターン：名前つきカタログと Web での実装（2026年12月時点）

> 調査日: 2026-12-10。対象: OUR MEMORY（2人用・閲覧専用の写真/動画 PWA。Next.js 16 / React 19 / Tailwind CSS 4。主に iPhone の Safari とホーム画面 PWA、ほかに Android・Windows PC のブラウザ）。
> 表記: **【判断】** = 調査者の推論による OUR MEMORY への適合判定（good / maybe / poor）。出典はなく、Inferences と同じ扱い。**（❓検索抜粋のみ）** = 本文を取得できず、検索結果の抜粋だけに基づく主張。**（❓一般知識・未再確認）** = 広く知られているが、本調査では出典を取得できなかった主張。
> ✅ 本文を直接取得して確認した出典（この10件だけ）: MDC-Android の Motion.md、AndroidX の StandardMotionTokens.kt / ExpressiveMotionTokens.kt、MaterialSharedAxis.java、Apple HIG: Motion（JSON 版）、React の CHANGELOG.md、Next.js の View Transitions ガイド（GitHub canary ブランチ）、WCAG Understanding 2.3.3 / 2.2.2（w3c/wcag GitHub）、WebKit Features in Safari 26.0、Safari 27 Release Notes（JSON 版）、WebKit: News from WWDC26。
> ❓ それ以外の出典（Apple Support、caniuse、web.dev、Chrome for Developers、MDN、WebKit のほかの記事と Bugzilla、motion.dev、NN/g、Wikipedia など）は、❓ の表記がなくても**検索結果の抜粋に基づく**。重要な判断に使う前に、元のページを開いて確かめること。
> 本環境のネットワーク制限で取得できなかったサイト: m3.material.io、www.w3.org、react.dev、nextjs.org、wwdcnotes.com、codelabs.developers.google.com、unpkg.com / app.unpkg.com。Material 3 は GitHub 上の Material Components for Android（MDC-Android）と AndroidX のソースで、WCAG は GitHub 上の w3c/wcag リポジトリの Understanding 文書で、React / Next.js は GitHub の CHANGELOG とドキュメントのソースで代わりに確認した。Apple HIG は developer.apple.com の JSON 版で取得できた。
> 既存仕様との関係: SCREEN_SPECIFICATION.md では「読み込み中は Sand 色の下地をフェード、回転アイコンは使わない」「Memories 上部の流れる写真は6秒ごとにふわっと入れ替わる」「Memory Movie は1枚3〜5秒、控えめな拡大・移動とクロスフェード、黒地にタイトルカードをフェード」と決まっている（/home/user/memory-eve/docs/phase1/SCREEN_SPECIFICATION.md 93行・158行・485〜486行）。以下の判断はこれを前提にしている。

---

## 1. 画面遷移パターン（Transition patterns）：名前・定義・違い

### Takeaway
画面遷移の名前は、2画面の関係の強さで選ぶ。共通の物（同じ写真など）がある場合は **shared element / container transform / zoom**、場所や順序の関係がある場合は **shared axis（X・Y・Z）/ push**、関係がない場合は **fade through**、画面内で出入りする部品は **fade**。OUR MEMORY の中心になる動きは、サムネイル→写真ビューアの shared element（iOS の zoom transition に近い動き）と、タブ間の fade through またはクロスフェード。どちらも 2026年12月時点の iPhone Safari では View Transitions API（Safari 18.0 以降）と React 19.3 の `<ViewTransition>` で実装できる。

### Cited Findings

#### 早見表
| パターン（英） | 日本語名 | 主な定義元 | 一言で | OUR MEMORY【判断】 |
|---|---|---|---|---|
| Shared element transition / Hero animation | 共有要素の遷移 / ヒーローアニメーション | Android（Compose）、Flutter Hero、Web View Transitions | 両方の画面にある同じ物を、つながった1つの物として動かす | good |
| Container transform | コンテナ変換 | Material Design | カードなどの「入れ物」が広がって次の画面になる | maybe（アルバム→アルバム詳細） |
| Shared axis (X/Y/Z) | 共有軸 | Material Design | 出る画面と入る画面が同じ軸（横・縦・奥行き）に沿って動く | maybe |
| Fade through | フェードスルー | Material Design | 先に消えて、少し拡大しながら現れる。関係のない画面どうし | good（タブ切り替え） |
| Fade | フェード | Material Design | 画面内の部品（ダイアログ・メニュー・トースト）の出入り | good |
| Crossfade / Dissolve | クロスフェード / ディゾルブ | Apple（Reduce Motion の置き換え先）、映像編集 | 2つの画面を重ねて同時に入れ替える | good（動きを減らす設定の代わりにも） |
| Morph | モーフ / モーフィング | React `<ViewTransition share>`、M3 Expressive の形状モーフ | 形や大きさを連続的に変える | maybe〜poor |
| Zoom transition | ズームトランジション | Apple iOS 18（SwiftUI / UIKit） | タップしたサムネイルが広がって次の画面になる。戻るときは縮む | good（ただし動きを減らす設定ではクロスフェードに） |
| Push / Slide | プッシュ / スライド（横移動） | iOS のナビゲーション標準 | 次の画面が横から入り、前の画面が押し出される | maybe |
| Sheet presentation | シート / ボトムシート（日本では「ハーフモーダル」とも呼ばれる・慣用） | Apple、Material | 下からせり上がる部分的な画面 | good（情報・SNS・投稿シート） |
| Expand / collapse | 展開・折りたたみ / アコーディオン | 各種 | その場で高さが伸び縮みする | good（情報パネル） |

#### 1-1. Shared element transition / Hero animation（共有要素の遷移）
- **英語名・別名**: shared element transition、hero animation（Flutter の `Hero` ウィジェット）、matched geometry（SwiftUI の `matchedGeometryEffect`）、Keynote の「Magic Move」（❓一般知識・未再確認）。
- **日本語名**: Android Developers の日本語版では「共有要素の遷移」— [Compose での共有要素の遷移](https://developer.android.com/develop/ui/compose/animation/shared-elements?hl=ja)。「ヒーローアニメーション」もカタカナで使われる（❓一般知識・未再確認）。
- **説明**: 「一貫したコンテンツを持つコンポーザブル間をシームレスに遷移する方法」で、主にナビゲーションで使う。Compose には `SharedTransitionLayout`、`Modifier.sharedElement()` がある — [Android Developers（日本語、❓検索抜粋のみ）](https://developer.android.com/develop/ui/compose/animation/shared-elements?hl=ja)。
- **Web での仕組み**: View Transitions では、前後の画面で同じ名前（`view-transition-name` / React の `name`）を持つ要素が対応付けられる。Next.js のガイドは「React finds elements with the same name on the old and new pages, then animates between their size and position automatically」と説明している — [Next.js View Transitions guide（GitHub のソース）](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。
- **使う / 使わない**: 一覧→詳細（写真グリッド→ビューア、アルバムのカバー→アルバム詳細）で、同じ画像が両方に出る場合に使う。共通の物がない遷移には使わない（その場合は fade through）。
- **アクセシビリティ**: 小さなサムネイルが全画面に広がる動きは「拡大（zoom）」にあたる。iOS の「視差効果を減らす（Reduce Motion）」では、システムの画面遷移が zoom や slide ではなく dissolve（ディゾルブ）になる — [Apple Support](https://support.apple.com/en-us/HT202655)。
- **Web 実装（iPhone Safari, 2026-12）**: 同じ文書内の View Transitions は Safari 18 から対応 — [Chrome for Developers: What's new in view transitions (2025)](https://developer.chrome.com/blog/view-transitions-in-2025)。React 19.3（2026-09-09）で `<ViewTransition>` が正式機能になった — [React CHANGELOG](https://raw.githubusercontent.com/facebook/react/main/CHANGELOG.md)。
- **OUR MEMORY【判断】**: **good**。写真グリッド→写真ビューア（S01→S02）の中心にする。閲覧専用アプリでは「どの写真を開いたか」が分かり続けることが一番大事なため。

#### 1-2. Container transform（コンテナ変換）
- **英語名・別名**: container transform。Android では `MaterialContainerTransform`。
- **日本語名**: 「コンテナ変換」— Android Developers 日本語版の Compose サンプル集でこの語が使われている（[❓検索抜粋のみ](https://developer.android.com/develop/ui/compose/animation/shared-elements/additional-samples?hl=ja)）。
- **説明（Material）**: 「Used for transitions between UI elements that include a container. It creates a visible connection between two elements, such as a card expanding into a details page, or a search bar expanding into full search.」 — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。Android のリファレンスは、コンテナ間の shared element transition と説明している（[❓検索抜粋のみ](https://developer.android.com/reference/com/google/android/material/transition/package-summary)）。
- **shared element との違い**: shared element は「同じ中身（写真）」を動かす。container transform は「入れ物（カードの枠・角丸・背景）」の大きさと形を変え、中身は途中で入れ替わる（Material の説明からの整理。中身の入れ替え方の詳細仕様は m3.material.io が取得できず未確認）。
- **使う / 使わない**: カード→詳細、検索欄→全画面検索、FAB→画面。共通の「入れ物」がない場合は使わない。
- **アクセシビリティ**: 画面いっぱいに広がる動きなので、動きを減らす設定ではクロスフェードに置き換える（5章）。
- **Web 実装**: View Transitions で、カードの要素と詳細画面のルート要素に同じ名前を付ければ近い動きになる。中身が違うと、既定では古い画像と新しい画像が引き伸ばされながらクロスフェードする（❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **maybe**。アルバム一覧→アルバム詳細（S04→S05）や、Our Story の出来事カード→出来事詳細（S06→S07）に合う。ただし角丸や文字まで形を変えると目立つので、カバー写真だけの shared element で十分なことが多い。

#### 1-3. Shared axis（共有軸：X / Y / Z）
- **英語名**: shared axis（X-axis / Y-axis / Z-axis）。Android では `MaterialSharedAxis`。
- **日本語名**: 「共有軸」— [Android 用マテリアル モーション codelab 日本語版（❓検索抜粋のみ）](https://codelabs.developers.google.com/codelabs/material-motion-android?hl=ja)。
- **説明（Material）**: 「Used for elements with a spatial or navigational relationship. It applies a shared transformation along the x, y, or z axis, such as onboarding steps (x), a stepper (y), or parent-child navigation (z).」 — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。
- **軸ごとの定義（ソースの javadoc）**: X =「a horizontal slide and fade」、Y =「a vertical slide and fade」、Z =「a scale and fade」。前に進む向きでは、X は左へ、Y は上へ動き、Z は「scale out」する。既定の長さはテーマの `motionDurationLong1`（=450ms）、イージングは `motionEasingEmphasizedInterpolator` — [MaterialSharedAxis.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialSharedAxis.java)。透明度の変化には fade through の考え方を使う — [material.io The motion system（M2 時代・❓検索抜粋のみ）](https://material.io/design/motion/the-motion-system.html)。
- **Z 軸は階層の上下**: 「Z-axis transitions indicate moving one level upward or downward in an app's hierarchy」（[❓検索抜粋のみ](https://codelabs.developers.google.com/codelabs/material-motion-android?hl=ja)）。
- **使う / 使わない**: 手順のある画面（初回設定のステップ）、前後関係がはっきりしたページ。タブのように順序の意味がない切り替えには使わない。
- **アクセシビリティ**: 横・縦の移動は Apple の「クロスフェードトランジションを優先（Prefer Cross-Fade Transitions）」で dissolve に置き換えられる種類の動き — [WWDC19 Session 244（❓検索抜粋のみ）](https://developer.apple.com/videos/play/wwdc2019/244/)。
- **Web 実装**: View Transitions の types（`nav-forward` / `nav-back` など）で向きを切り替える（6章）。
- **OUR MEMORY【判断】**: **maybe**。初回設定（S00 のライブラリ作成→招待）に X 軸が合う。それ以外ではほとんど使わない。

#### 1-4. Fade through（フェードスルー）
- **日本語名**: 「フェードスルー」。Material の codelab 日本語版では「相互に強力な関係を持たない UI 要素間の移行」と説明されている（[❓検索抜粋のみ](https://codelabs.developers.google.com/codelabs/material-motion-android?hl=ja)）。
- **説明（Material）**: 「Used for elements that do not have a strong relationship to each other. Examples include switching bottom navigation destinations, tapping a refresh icon, or opening an account switcher.」 — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。
- **動きの順序**: 出ていく要素が先に消え、入ってくる要素が 92% から 100% に拡大しながら現れる。0% からではなく 92% から始めるのは、遷移に注意を引きすぎないため — [material.io The motion system（M2 時代・❓検索抜粋のみ）](https://material.io/design/motion/the-motion-system.html)。
- **crossfade との違い**: fade through は「消える→現れる」の順番に分かれていて、関係のない2つの画面が重なって見える時間がない。crossfade は両方を同時に重ねる（Material の説明と Apple の dissolve の説明からの整理）。
- **使う / 使わない**: 下のタブ切り替え（Memories / Albums / Our Story / Favorites）、更新、設定の切り替え。同じ写真が両方にある遷移には使わない（その場合は shared element）。
- **アクセシビリティ**: 透明度の変化と小さな拡大だけなので、前庭系のトリガーになりにくい種類（5章: 不透明度の変化は危険な動きの一覧に入らない）。
- **Web 実装**: View Transitions の `::view-transition-old(root)` / `::view-transition-new(root)` に、遅らせた opacity と `scale(.92)→1` の keyframes を付ける（一般的な書き方。❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **good**。タブ切り替えの基本にする。拡大の 92% は控えめにして 96〜98% にするか、拡大なしのフェードだけでも「静かで温かい」トーンに合う。

#### 1-5. Fade（フェード：画面内の出入り）
- **説明（Material）**: 「Used for elements that enter or exit within the screen bounds, such as a dialog, menu, snackbar, or FAB.」 — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。
- **日本語名**: フェード（フェードイン・フェードアウト）。
- **使う / 使わない**: トースト（S01 の「12枚の思い出を保存しました」）、メニュー、ダイアログ、お知らせ帯。画面全体の切り替えには fade through を使う。
- **OUR MEMORY【判断】**: **good**。仕様で決まっている写真の読み込み表示（Sand 色の下地からフェード）もこの仲間。

#### 1-6. Crossfade / Dissolve（クロスフェード / ディゾルブ）
- **定義**: 古い画面と新しい画面を重ね、片方の不透明度を下げ、もう片方を上げて同時に入れ替える。映像編集では dissolve と呼ぶ。
- **Apple での位置づけ**: Reduce Motion を有効にすると「Screen transitions and effects use the dissolve effect instead of zoom or slide effects」 — [Apple Support: Reduce screen motion](https://support.apple.com/en-us/HT202655)。「Prefer Cross-Fade Transitions」は Reduce Motion を有効にした後に出てくる追加の設定で、横にスライドする部品の動きを dissolve に置き換える — [WWDC19 Session 244（❓検索抜粋のみ）](https://developer.apple.com/videos/play/wwdc2019/244/)、[Apple Support: Reduce screen motion（インド版、❓検索抜粋のみ）](https://support.apple.com/en-in/111781)。
- **Web**: View Transitions の既定のアニメーションは、古いスナップショットと新しいスナップショットのクロスフェード（❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **good**。Memories 上部の「流れる写真」（6秒ごと）、Memory Movie の写真の切り替え、動きを減らす設定のときの代わりの動きとして使う。

#### 1-7. Morph（モーフ）
- **意味が2つある**: (a) 大きさ・位置・形を連続的に変える遷移全般。React / Next.js では shared element の動きを `share="morph"` のようなクラス名で調整する。ガイドの記述は「Adding `share="morph"` with `default="none"` customizes the morph」— [Next.js View Transitions guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。(b) 図形そのものの形の変化（SVG パスのモーフ、M3 Expressive の形状モーフ）。M3 Expressive の形状モーフの仕様は m3.material.io を取得できず未確認。
- **OUR MEMORY【判断】**: (a) は shared element の一部として **good**、(b) の形状モーフは **poor**（目立ち、遊びの印象が強く、落ち着いたトーンに合わない）。

#### 1-8. Zoom transition（ズームトランジション、iOS 18 以降）
- **定義元**: WWDC24「Enhance your UI animations and transitions」（Session 10145）で、iOS 18 の新しいナビゲーション遷移として紹介された。タップしたセルが広がって、次の画面に変わる（モーフする）— [WWDC24 10145](https://developer.apple.com/videos/play/wwdc2024/10145/)。
- **作り方（SwiftUI）**: 押し出される側の画面に zoom 型のナビゲーション遷移を指定し、元になる部品に `matchedTransitionSource` を付ける。zoom のクロージャはズームインとズームアウトの両方で実行されるため、ビューを直接持たず、安定した ID を渡す — [WWDC24 10145（❓検索抜粋のみ）](https://developer.apple.com/videos/play/wwdc2024/10145/?time=310)。遷移の途中でも操作できる（中断できる）と説明されている（中国語版ページの要約からの❓検索抜粋のみ）。
- **既知の問題**: 初期ベータから動きが変わった、戻るスワイプでツールバーが乱れる、といった報告がある — [Apple Developer Forums 757710](https://developer.apple.com/forums/thread/757710)、[同 774524](https://developer.apple.com/forums/thread/774524)。Expo のドキュメントは、ヘッダーのある画面どうしでは zoom を避けるよう勧めている — [Expo Router: Zoom transition（❓検索抜粋のみ）](https://docs.expo.dev/router/advanced/zoom-transition/)。
- **shared element との違い**: zoom はナビゲーション全体（次の画面全体）が元のセルから広がり、戻るときはそのセルへ縮んで戻る。shared element は画像など一部の要素だけを対応付け、ほかの部分は別に動く（WWDC24 の説明からの整理）。
- **製品との結びつき**: サムネイルから全画面に広がる動きは、iOS の写真アプリの体験として強く知られている（❓一般知識・未再確認）。見た目をそのまま真似るのではなく、一般的な「サムネイルから広がる」パターンとして扱う。
- **Web 実装**: Web には zoom 専用の API はない。View Transitions で「サムネイル画像」と「ビューアの画像」に同じ名前を付けると、ほぼ同じ見た目になる。下へドラッグして閉じる操作などのジェスチャーでの中断は、View Transitions では作れないため、Pointer Events と transform で自作する（推論。6章参照）。
- **OUR MEMORY【判断】**: **good**（サムネイル→ビューア）。ただし「下へスワイプで閉じる」を指に合わせて動かす部分は **maybe**（工数が大きい）。動きを減らす設定ではクロスフェードに置き換える。

#### 1-9. Push / Slide（プッシュ / スライド）
- **説明**: 次の画面が横から入り、前の画面が押し出される（または少し遅れて動く）。iOS の階層ナビゲーションの標準（❓一般知識・未再確認）。
- **Apple HIG の原則**: 「Strive for realistic feedback motion that follows people's gestures and expectations.」上から引き下ろして出した画面を横へのスライドで閉じさせない、という例がある — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。
- **Web 実装の注意**: Next.js では向き（進む・戻る）は自動では決まらない。`<Link transitionTypes={['nav-back']}>` などで自分で指定する。ブラウザの戻る/進むと `router.back()` では、このアニメーションは起きない — [Next.js View Transitions guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。同じガイドは「方向のあるスライドが、動きに敏感な人にとって最もリスクが高い」と書いている（同上）。
- **iPhone 特有**: iOS Safari の端からの戻るスワイプには、ブラウザ自身のアニメーションがある。その上に自前の遷移を重ねると二重になる（6-2）。
- **OUR MEMORY【判断】**: **maybe**。階層を下りる（アルバム→アルバム詳細、設定→設定の中）ときだけ使う。タブ切り替えには使わない。ブラウザの戻る操作は OS とブラウザに任せる。

#### 1-10. Sheet presentation（シート表示 / ボトムシート）
- **日本語名**: シート、ボトムシート。部分的な高さのシートは日本の現場で「ハーフモーダル」と呼ばれることが多い（慣用・一般知識）。
- **Material の位置づけ**: 画面の一部を占める動き（bottom sheets、navigation drawers）には `motionSpringDefaultSpatial`（damping 0.9 / stiffness 700）を使う — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。
- **Apple の原則**: 出てきた方向へ戻して閉じる（上の HIG の例と同じ考え方）— [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。
- **Web 実装**: `<dialog>` と `@starting-style`、`transition-behavior: allow-discrete` で、JS なしで出入りを動かせる（Safari 17.5 / 17.4 以降、6-6）。閉じるときの遷移は初期の Safari で効かなかった。Safari 27 では「`display` の遷移で popover や `<dialog>` を閉じるときの動きがおかしい」問題が修正された — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。
- **OUR MEMORY【判断】**: **good**。写真の情報・Memory Notes、SNS シート（S14）、投稿シート（S03）に使う。少し弾む（オーバーシュートする）スプリングは避け、減衰しきる動き（overshoot なし）にする。

#### 1-11. Expand / collapse（展開・折りたたみ / アコーディオン / disclosure）
- **説明**: その場で要素の高さが伸び縮みし、中身が現れる・隠れる。
- **Material**: container transform の例「a search bar expanding into full search」は、画面全体まで広がる場合にあたる — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。
- **Web 実装**: `height: auto` へのアニメーション（`interpolate-size` / `calc-size()`、`::details-content`）の Safari での対応状況は、今回は調べていない（Gaps）。`grid-template-rows: 0fr → 1fr` を使う方法は多くのブラウザで動く（❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **good**（情報パネル、保存状態の詳細、設定の補足説明）。

### Inferences
- OUR MEMORY の遷移は、次の3つでほぼすべて足りる。(1) **shared element（zoom 風）**: サムネイル→ビューア、カバー→アルバム詳細。(2) **fade through またはクロスフェード**: タブ、言語切り替え、無関係な画面。(3) **fade / sheet**: トースト、メニュー、情報、シート。shared axis や push は、階層を下りる場面に限って使う。
- 「静かで懐かしい」トーンには、fade through の拡大幅を小さくする（92% より 96〜98%）、shared element でオーバーシュートさせない、横移動を減らす、の3つが効く。
- 閲覧専用アプリなので「どの写真から来て、どこへ戻るか」を見失わせないことが一番大事。そのため、戻るときにグリッドの元の位置へ縮んで戻る動き（zoom の戻り）の価値が高い。

### Gaps
- m3.material.io を取得できなかったため、Material 3 の現在の「Transition patterns」ページでの名称は確認できていない。調査者の記憶では M3 は Container transform / Forward and backward / Lateral / Top level / Enter and exit などの名前で整理し直しているが、未確認。
- container transform の既定の長さとフェードの区切り（中身が入れ替わる割合）は、ソースで確認できなかった。
- WWDC24 の zoom transition の細部（下へスワイプ・ピンチで閉じる操作、途中で止める操作）は、セッション本文を取得できず、❓検索抜粋のみ。
- `height: auto` のアニメーション（`interpolate-size`、`calc-size()`）の Safari での対応は未調査。

---

## 2. 物理とタイミング（スプリング・イージング・長さ・中断・速度の引き継ぎ）

### Takeaway
長さとイージングで決める方式（Material 3 のトークン、CSS の cubic-bezier）と、スプリングで決める方式（Material 3 Expressive のモーション物理、Apple の duration / bounce、Motion ライブラリ）がある。スプリングは途中で行き先が変わっても速度をつなげられるので、指の動きに追従する動きに向く。OUR MEMORY の落ち着いたトーンには、位置の動きは「ほぼ弾まない」スプリング（Material の standard 相当の damping 0.9、Apple の bounce 0〜0.1）、色や不透明度は弾まない（damping 1.0）、UI の長さは 200〜300ms、全画面の動きは 350〜500ms が目安になる（推論）。

### Cited Findings

#### 2-1. Material 3 のイージングトークン
出典: [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)（easing / duration の仕組みは MDC-Android 1.6.0 以降）

| トークン | 値 |
|---|---|
| Standard | `cubic-bezier(0.2, 0, 0, 1)` |
| Standard decelerate | `cubic-bezier(0, 0, 0, 1)` |
| Standard accelerate | `cubic-bezier(0.3, 0, 1, 1)` |
| Emphasized | 1本の cubic-bezier では書けないパス: `M 0,0 C 0.05, 0, 0.133333, 0.06, 0.166666, 0.4 C 0.208333, 0.82, 0.25, 1, 1, 1` |
| Emphasized decelerate | `cubic-bezier(0.05, 0.7, 0.1, 1)` |
| Emphasized accelerate | `cubic-bezier(0.3, 0, 0.8, 0.15)` |
| Linear | `cubic-bezier(0, 0, 1, 1)` |

- 一般に、入ってくる要素には decelerate（だんだん遅く）、出ていく要素には accelerate（だんだん速く）、画面内で動いて止まる要素には standard / emphasized を使う（Material の命名の一般的な使い分け。M3 公式ページでは未再確認）。
- Emphasized は2本の曲線をつないだ形なので、CSS では `linear()` で近似するか、`cubic-bezier(0.2, 0, 0, 1)` で代用することになる（推論）。

#### 2-2. Material 3 の長さ（duration）トークン
出典: [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)

| 区分 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Short | 50ms | 100ms | 150ms | 200ms |
| Medium | 250ms | 300ms | 350ms | 400ms |
| Long | 450ms | 500ms | 550ms | 600ms |
| Extra long | 700ms | 800ms | 900ms | 1000ms |

- Material の shared axis の既定は `motionDurationLong1`（450ms）と emphasized — [MaterialSharedAxis.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialSharedAxis.java)。
- 【古い情報】Material Design 1（2014〜2017年頃）は、ウェアラブルの長さをモバイルより約30%短くするとしていた（モバイル 300ms → ウェアラブル 210ms）— [Material Design 1: Duration & easing（❓検索抜粋のみ）](https://m1.material.io/motion/duration-easing.html)。

#### 2-3. Material 3 のスプリングトークン（モーション物理 / Motion physics）
- MDC-Android は「physics motion system」をバージョン 1.13.0 以降で提供している。スプリングは damping と stiffness で決まる。動く大きさ・距離で速さ（fast / default / slow）を選び、位置や大きさの変化には **spatial**、色や不透明度には **effects** を使う。effects は「オーバーシュートしてはいけない」 — [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。
- 用途（MDC-Android の説明）: fast spatial = 小さな部品（スイッチ、ボタン）、default spatial = 画面の一部（ボトムシート、ナビゲーションドロワー）、slow spatial = 全画面のアニメーション — 同上。
- Jetpack Compose Material 3 のトークン（AndroidX のソース）:

| トークン | Standard（`StandardMotionTokens`） damping / stiffness | Expressive（`ExpressiveMotionTokens`） damping / stiffness |
|---|---|---|
| Fast spatial | 0.9 / 1400 | 0.6 / 800 |
| Default spatial | 0.9 / 700 | 0.8 / 380 |
| Slow spatial | 0.9 / 300 | 0.8 / 200 |
| Fast effects | 1.0 / 3800 | 1.0 / 3800 |
| Default effects | 1.0 / 1600 | 1.0 / 1600 |
| Slow effects | 1.0 / 800 | 1.0 / 800 |

出典: [StandardMotionTokens.kt](https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/StandardMotionTokens.kt)、[ExpressiveMotionTokens.kt](https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ExpressiveMotionTokens.kt)
- つまり **M3 Expressive の「Expressive」スキームは、位置の動きだけ damping を下げて弾ませ、柔らかくしている**。effects（色・不透明度）は両方とも弾まない（上の表から読み取れること）。
- M3 Expressive の codelab は「New: Motion physics. Easier-to-implement motion system for more customizable transitions—powered by tokens」と紹介している（[❓検索抜粋のみ](https://codelabs.developers.google.com/codelabs/mdc-102-objc)）。
- 第三者の Flutter パッケージには、トークンの数値が違うもの（spatial default が 380/0.8 のもの、700/0.9 のもの）がある。これは Expressive と Standard の違いと一致する — [pub.dev MaterialSpringMotion（❓検索抜粋のみ）](https://pub.dev/documentation/flutter_floating_bottom_bar/latest/flutter_floating_bottom_bar/MaterialSpringMotion-class.html)。物理方式を使うのは一部の部品（ボタン、ローディング表示、スイッチなど）だけで、ほかは easing / duration のまま、とする第三者の記述もある（❓検索抜粋のみ・公式未確認）。

#### 2-4. Apple のスプリング（duration / bounce と response / dampingFraction）
- WWDC23「Animate with springs」（Session 10158）は、スプリングの指定を **duration（長さ）と bounce（弾み）** の2つにした。duration を長くするとゆっくりになり、bounce を上げると弾む。bounce の範囲は −1.0〜1.0。例: `withAnimation(.spring(duration: 0.6, bounce: 0.2))`。同じ指定は UIKit と Core Animation でも使える。プリセットは `.smooth`・`.snappy`・`.bouncy` — [WWDC23 10158](https://developer.apple.com/videos/play/wwdc2023/10158/)（内容は❓検索抜粋のみ）。
- Apple の `Spring` のドキュメント: smooth =「predefined duration and no bounce」、snappy =「small amount of bounce」、bouncy =「higher amount of bounce」— [SwiftUI Spring](https://developer.apple.com/documentation/swiftui/spring)、[Animation.smooth](https://developer.apple.com/documentation/swiftui/animation/smooth)（❓検索抜粋のみ）。セッションの例では、弾みが小さいスプリングを `duration 0.5, bounce 0.15`、大きいスプリングを `duration 0.5, bounce 0.3` としている（プリセット内部の値そのものではない）— 同上。
- 古い指定方法 `spring(response:dampingFraction:blendDuration:)` も残っている — [SwiftUI Animation](https://developer.apple.com/documentation/swiftui/animation)（❓検索抜粋のみ）。UIKit にも `animate(springDuration:bounce:initialSpringVelocity:...)` がある — [UIKit ドキュメント](https://developer.apple.com/documentation/uikit/uiview/animatewithspringduration:bounce:initialspringvelocity:delay:options:animations:completion:)。
- iOS 17 以降、SwiftUI の既定のアニメーションはスプリングになった、という記述が検索結果にあった（❓検索抜粋のみ。どのページの記述かを特定できず、具体的な値も未確認）。

#### 2-5. Motion ライブラリ（旧 Framer Motion）のスプリング指定
- `visualDuration` と `bounce` で指定するか、`stiffness` / `damping` / `mass` で直接指定する。後者を指定すると bounce と duration は上書きされる。bounce は 0 = 弾まない、1 = 非常に弾む — [motion.dev: spring](https://motion.dev/docs/spring)、[motion.dev: Vue transitions](https://motion.dev/docs/vue-transitions)（❓検索抜粋のみ）。例: `type: "spring", visualDuration: 0.5, bounce: 0.25` — [motion.dev: React transitions（❓検索抜粋のみ）](https://motion.dev/docs/react-transitions)。
- `stiffness` の既定値は資料によって 1 と 100 で食い違っている（❓検索抜粋のみ）。単位（秒 / ミリ秒）も、`spring()` 関数で直接指定する場合とで違うという記述がある。実装時に公式ドキュメントで確かめる必要がある。
- Apple の duration / bounce と Motion の visualDuration / bounce は、同じ「長さ＋弾み」の考え方。デザイナーとエンジニアが同じ2つの数字で話せる（推論）。

#### 2-6. 推奨される長さ（小さな動き・大きな動き）
- NN/g: 多くの UI アニメーションは **100〜500ms**。複雑さと移動距離で決める。モーダルが入ってくるなら 200〜300ms。500ms になると「real drag（もたつき）」に感じ始める — [NN/g: Executing UX Animations: Duration and Motion Characteristics](https://www.nngroup.com/articles/animation-duration/)（❓検索抜粋のみ）。
- 100ms は「自分が直接動かしている」と感じる限界（NN/g の応答時間の考え方を SAP Fiori と Val Head が引用）— [SAP Fiori: Motion design（❓検索抜粋のみ）](https://www.sap.com/design-system/fiori-design-web/v1-84/foundations/visual/motion-design)、[Val Head: How fast should your UI animations be?（❓検索抜粋のみ）](https://valhead.com/?p=2978)。
- Val Head は「200〜500ms から始めるのがよい」としている — 同上。
- Material は、スプリングの速さを動く大きさ・距離で選ぶ（小さな部品は fast、全画面は slow）— [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)。

#### 2-7. 中断可能・ジェスチャー駆動・速度の引き継ぎ（Interruptible / gesture-driven / velocity hand-off）
- WWDC18「Designing Fluid Interfaces」（Session 803）。紹介記事によると、流れるようなインターフェースは「responsive, interruptible, and redirectable（すぐ反応し、途中で止められ、向きを変えられる）」で、スプリングは速く自然に見えるので動きのモデルとしてよい — [Apple WWDC18 803](https://developer.apple.com/videos/play/wwdc2018/803/)、[Nathan Gitter: Building Fluid Interfaces](https://medium.com/@nathangitter/building-fluid-interfaces-ios-swift-9732bb934bf5)（【古い情報】2018年）。
- 「Rewarding Momentum」の例: 引き出しの弾みが、指を離したときの速さで変わる — [GitHub: nathangitter/fluid-interfaces](https://github.com/nathangitter/fluid-interfaces)。
- **Projection（投射）**: 指を離した速さから、物が止まる位置を予測する処理を、Apple は projection と呼んでいる — [Christian Schnorr: Gestures in Fluid Interfaces — On Intent and Projection](https://medium.com/ios-os-x-development/gestures-in-fluid-interfaces-on-intent-and-projection-36d158db7395)。
- Apple HIG: 「Let people cancel motion.」「don't make people wait for an animation to complete before they can do anything, especially if they have to experience the animation more than once.」「In apps, generally avoid adding motion to UI interactions that occur frequently.」 — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。
- Web の CSS transition は、途中で行き先を変えると今の値から新しい遷移を始める。ただし速度は引き継がれない（❓一般知識・未再確認）。速度を引き継ぐには、JS のスプリング（Motion など）で、ジェスチャーの終わりの速度を初速として渡す必要がある（推論）。

### Inferences
- **スプリングの数値を「長さ」に直す目安（推論・要検証）**: 質量 1 のバネの振動周期 T = 2π / √stiffness を使うと、M3 のトークンはおよそ次の「体感の長さ」になる。fast effects 3800 ≈ 0.10s、default effects 1600 ≈ 0.16s、fast spatial 1400 ≈ 0.17s、slow effects / Expressive fast spatial 800 ≈ 0.22s、default spatial 700 ≈ 0.24s、Expressive default spatial 380 ≈ 0.32s、slow spatial 300 ≈ 0.36s、Expressive slow spatial 200 ≈ 0.44s。実際に止まりきるまでの時間はこれより長い。
- **damping と bounce の対応（推論・要検証）**: 弾む側では Apple の bounce ≈ 1 − dampingRatio と考えると、M3 Standard（0.9）は bounce 0.1、Expressive default（0.8）は 0.2、Expressive fast（0.6）は 0.4 に相当する。この対応式は WWDC23 で説明されていたと記憶しているが、セッション本文を取得できず確認できていない（Gaps）。
- **OUR MEMORY の推奨値（推論）**:
  - 不透明度・色（フェード、写真の読み込み表示）: 弾まない。150〜300ms。`cubic-bezier(0.2, 0, 0, 1)`（standard）または ease-out。
  - 小さな部品（お気に入りのハート、ボタンの押し込み）: 100〜200ms。弾みはごく小さく（bounce 0〜0.1）。
  - シート・パネル: 250〜400ms。damping 0.9〜1.0 相当。
  - サムネイル→ビューア（全画面）: 350〜500ms。bounce 0（M3 slow spatial 相当で damping を 1.0 に近づける）。
  - 雰囲気の動き（流れる写真のクロスフェード、Memory Movie）: 800ms〜1.5s のクロスフェード。ゆっくりした拡大・移動は 3〜5秒（既存仕様）で linear または ease-in-out。
  - M3 Expressive の弾むスプリング（damping 0.6〜0.8）は、「落ち着いた・懐かしい」トーンには派手すぎる。
- 写真ビューアの「下へドラッグして閉じる」「横スワイプで次の写真」は、指を離したときの速度で、閉じる・戻るを決め、その速度でスプリングを続ける（projection と velocity hand-off）。ここは CSS だけでは作れず、JS が必要。

### Gaps
- m3.material.io の「Easing and duration」「Motion physics」の公式ページを取得できなかった。トークンの用途の公式文言（どの長さをどの大きさに使うか）は、MDC-Android の文書とソースで代わりに確認した。
- WWDC23 の duration / bounce から mass / stiffness / damping への変換式（調査者の記憶では stiffness = (2π / duration)²、damping = 4π(1 − bounce) / duration、bounce ≥ 0 のとき）と、「perceptual duration（体感の長さ）」の定義は、セッション本文を取得できず確認できていない。
- SwiftUI のプリセット（smooth / snappy / bouncy）の内部の数値は未確認。
- Motion ライブラリの stiffness の既定値と、visualDuration の単位は、資料どうしが食い違っている。

---

## 3. 振り付け（Choreography）：時間差、順番、連続性、12原則

### Takeaway
複数の要素の動きを組み立てる名前つきの考え方は、**Offset & delay（時間差・スタッガー）**、**Sequencing（順番）**、**Continuity（連続性）**、**Parenting（親子の連動）**、**Follow-through and overlapping action（フォロースルーとオーバーラップ）** など。UI 向けには Issara Willenskomer の「UX in Motion」12原則が、ディズニーの12原則を UI 用に作り直したものとしてよく引用される。OUR MEMORY では、時間差は「グリッドが最初に現れるときだけ、短く」が合う（推論）。

### Cited Findings

#### 3-1. Staggered entrance / Offset & delay（スタッガー / 時間差の登場）
- **日本語名**: スタッガー、時間差（アニメーション）（慣用・一般知識）。
- **定義（UX in Motion）**: 複数の要素が同じ速さ・同じ時間に動くと、利用者はそれらを1つのまとまりと見て、それぞれの役割に気づきにくい。時間をずらすと「関係はあるが別の物」と伝わる — [Toptal: Motion design principles（❓検索抜粋のみ）](https://www.toptal.com/designers/ux/motion-design-principles)。
- **使う / 使わない**: 一覧の最初の表示、カードが数枚並ぶとき。毎回のスクロールや、何百枚もの写真グリッドには使わない（遅く感じる。推論）。
- **アクセシビリティ**: 動きを減らす設定では、時間差をやめて全部を一度にフェードさせる（推論）。
- **Web 実装**: `animation-delay: calc(var(--i) * 40ms)`。Safari 26.2 以降は `sibling-index()` で、番号を JS で付けなくてもよい — [WebKit Features for Safari 26.2（❓検索抜粋のみ）](https://webkit.org/?p=17640)。Safari 27 で、`@keyframes` の中の `sibling-index()` / `sibling-count()` が兄弟の増減に合わせて計算し直されるよう修正された — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。
- **OUR MEMORY【判断】**: **maybe**。Albums の一覧やアップロード完了時のサムネイル数枚には合う。写真グリッド全体には **poor**。

#### 3-2. Sequencing（順番）
- **定義**: 出ていく物が先、入ってくる物が後。fade through の「先に消えて、後から現れる」はその代表 — [material.io The motion system（M2 時代・❓検索抜粋のみ）](https://material.io/design/motion/the-motion-system.html)。
- Material 2 には「Choreography」というページがあった — [m2.material.io: Choreography（ページの存在のみ確認・本文未取得）](https://m2.material.io/design/motion/choreography.html)。
- **OUR MEMORY【判断】**: **good**（Memory Movie のタイトルカード→写真→最後の名前、の順番の作りにも使える）。

#### 3-3. Continuity（連続性 / object constancy）
- **考え方**: 画面が変わっても「同じ物は同じ物として見え続ける」ようにして、利用者が迷わないようにする。shared element・container transform・zoom の目的そのもの（Material の container transform は「creates a visible connection between two elements」— [MDC-Android Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md)）。
- Apple HIG の「people's gestures and expectations に従う」も同じ方向 — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。
- **OUR MEMORY【判断】**: **good**（設計の最上位の原則として使う）。

#### 3-4. Parenting（親子の連動）
- **定義（UX in Motion）**: ある UI 要素の値（位置・大きさなど）を別の要素に結び付けて、親の変化が子に伝わるようにする。ジェスチャーなどのリアルタイムな操作で特に役立つ — [prototypr.io: A guide to motion design principles（❓検索抜粋のみ）](https://prototypr.io/post/a-guide-to-motion-design-principles)、[Toptal（❓検索抜粋のみ）](https://www.toptal.com/designers/ux/motion-design-principles)。
- **OUR MEMORY【判断】**: **good**（写真ビューアを下へドラッグすると、写真が小さくなり、背景が透明になる、という連動に使う）。

#### 3-5. Follow-through and overlapping action（フォロースルーとオーバーラッピングアクション）
- ディズニーの12原則の1つ。主の動きが止まった後も、付いている部分が少し遅れて動き続け、止まる（❓一般知識・未再確認）。UI では「パネルが止まった後に中身が少し遅れて落ち着く」、スプリングの小さなオーバーシュートがこれにあたる（推論）。
- **OUR MEMORY【判断】**: **poor〜maybe**。弾みや揺れは落ち着いたトーンに合いにくい。使うなら、ほとんど見えないくらい小さく。

#### 3-6. アニメーションの12原則（ディズニーの12原則）と UI
- 12原則（Frank Thomas と Ollie Johnston『The Illusion of Life』1981年）: squash and stretch、anticipation、staging、straight ahead / pose to pose、follow through and overlapping action、slow in and slow out、arc、secondary action、timing、exaggeration、solid drawing、appeal（❓一般知識・未再確認）。
- UI では、**slow in / slow out**（= イージング）、**timing**（= 長さ）、**staging**（= 注目させたい物だけを動かす）、**follow through**（= スプリング）、**arc**（= 曲線の軌道）がそのまま使える。squash and stretch や exaggeration は、遊びのある UI 以外では使わない（推論）。
- Willenskomer は、ディズニーの12原則は UI のモーションにそのまま当てはまらないと主張し、UI 用の12原則を作った — [Adobe Blog: Redesigning the 12 Principles of Animation for Motion Design](https://blog.adobe.com/en/publish/2016/11/08/redesigning-the-12-principles-of-animation-for-motion-design)（❓検索抜粋のみ、【古い情報】2016年）。

#### 3-7. UX in Motion の12原則（Issara Willenskomer, 2017）
- マニフェストは2017年に公開され、12の原則を挙げている — [UX in Motion Manifesto（Medium）](https://medium.com/ux-in-motion/creating-usability-with-motion-the-ux-in-motion-manifesto-a87a4584ddc)、[UX Magazine](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto)（❓検索抜粋のみ）。
- 確認できた原則: **Easing**（物理的な物の加速・減速にならう。等速の動きは不自然）、**Offset & Delay**、**Parenting** — [uxdesign.cc: A guide to motion design principles（❓検索抜粋のみ）](https://uxdesign.cc/a-guide-to-motion-design-principles-7f05f10ccd79)、[Toptal（❓検索抜粋のみ）](https://www.toptal.com/designers/ux/motion-design-principles)。
- 残りの9つは、調査者の記憶では Transformation、Value Change、Masking、Overlay、Cloning、Obscuration、Parallax、Dimensionality、Dolly & Zoom。原典で確認できていない（Gaps）。

### Inferences
- OUR MEMORY の振り付けの方針（推論）: (1) 1つの画面で同時に目立って動く物は1つだけ（staging）。(2) 時間差は最初の表示に限り、1要素あたり 30〜50ms、全体で 300ms 以内。(3) 写真が主役なので、UI の部品は写真より先に落ち着かせる。(4) 弾みや揺れは使わない。
- 「懐かしさ」は、弾む動きではなく、ゆっくりしたクロスフェードや、少し長めのフェード（映画のディゾルブ）で表すほうが合う。

### Gaps
- UX in Motion の12原則のうち、9つは原典（Medium）を取得できず、名前を確認できていない。
- Material 2 / 3 の「Choreography」ページの本文（時間差の具体的な値など）は取得できなかった。

---

## 4. 装飾的・情緒的な動き（パララックス、Ken Burns、スライドショー、奥行き、雰囲気、スクロール連動、マイクロインタラクション、数字、読み込み）

### Takeaway
OUR MEMORY のトーン（静か・温かい・懐かしい）に最も合うのは、**クロスフェードのスライドショー**、控えめな **Ken Burns 効果**、**ぼかしからの読み込み（blur-up）／下地色からのフェード**。**パララックス**、**2.5D の奥行き効果**、**シマー（光が流れるスケルトン）**、派手なハートの破裂は、前庭系への負担や派手さの点で合いにくい。動き続けるもの（スライドショー、Ken Burns）は、WCAG 2.2.2 の一時停止の仕組みと、動きを減らす設定での代わりの表示が必須になる。

### Cited Findings

#### 4-1. Parallax（パララックス / 視差効果）
- **定義**: 「Parallax scrolling occurs when backgrounds move at a different rate to foregrounds」— [WCAG Understanding 2.3.3（w3c/wcag GitHub）](https://raw.githubusercontent.com/w3c/wcag/main/understanding/21/animation-from-interactions.html)。
- **アクセシビリティ**: WCAG は、パララックスを不要な動きの代表例として挙げ、サイト全体で不要な動きをオフにする設定を例にしている（同上）。Val Head も、パララックスや多方向の動きは前庭系のトリガーになりやすいと述べている — [Val Head: Making Motion Inclusive（スライド・❓検索抜粋のみ）](https://noti.st/valhead/PkWS2k/slides)。iOS の Reduce Motion は、壁紙やアイコンの視差効果も止める — [Apple Support](https://support.apple.com/en-us/HT202655)。
- **Web 実装**: CSS のスクロール連動アニメーション（Safari 26 以降、6-5）で JS なしに作れる。
- **OUR MEMORY【判断】**: **poor**。写真アプリでは、写真そのものが主役なので、背景のずれは不要。前庭系のリスクもある。

#### 4-2. Ken Burns effect（ケン・バーンズ効果 / パン＆ズーム）
- **定義**: 静止画にパン（横移動）とズームを加える映像技法。ドキュメンタリー監督の Ken Burns がよく使ったことから名前が付いた。Apple の iMovie と Final Cut Pro には「Ken Burns」という名前の機能があり、ほかの編集ソフトでは多くが「pan and zoom」と呼ぶ — [Wikipedia: Ken Burns effect](https://en.wikipedia.org/wiki/Ken_Burns_effect)（❓検索抜粋のみ）。
- **日本語名**: 「ケン・バーンズ効果」「Ken Burns エフェクト」（❓一般知識・未再確認）。
- **用途**: 動画がないとき、写真に動きを付けて見る人を引き付け、注目させたい被写体へ目を導く（同上）。
- **アクセシビリティ**: ゆっくりした拡大と移動でも、画面全体が動く。動きを減らす設定では、静止画とクロスフェードだけにする（Apple が zoom を dissolve に置き換える考え方と同じ — [Apple Support](https://support.apple.com/en-us/HT202655)）。
- **Web 実装**: `@keyframes` で `transform: scale(1) translate(0,0)` → `scale(1.08) translate(-2%, -1%)` を 3〜5秒、`linear` または `ease-in-out`。transform だけを動かすので GPU で合成される（6-11）。
- **OUR MEMORY【判断】**: **good**（Memory Movie。既存仕様「ゆっくりした拡大・移動（控えめ）とクロスフェード」はこのパターン）。拡大は 1.05〜1.10 倍程度に抑え、顔を切らないように中心を選ぶ（推論）。

#### 4-3. Crossfade slideshow（クロスフェードのスライドショー / 自動で入れ替わる写真）
- **定義**: 写真を一定の間隔で、クロスフェードで入れ替える。カルーセルのうち、横移動しない種類。
- **アクセシビリティ（重要）**: 自動で始まり、ほかのコンテンツと並んで表示される「自動で進むもの」は、WCAG 2.2.2 の「auto-updating」にあたる。一時停止・停止・非表示、または更新の頻度を変える仕組みが必要で、auto-updating には「5秒の例外」がない — [WCAG Understanding 2.2.2（w3c/wcag GitHub）](https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/pause-stop-hide.html)。
- **OUR MEMORY【判断】**: **good**（Memories 上部の「流れる写真」）。ただし一時停止ボタン（またはタップで止まる、などの見える仕組み）を必ず付ける（5章）。

#### 4-4. Depth / 2.5D / spatial photo effect（奥行き効果 / 2.5D / 空間写真風）
- **説明**: 1枚の写真から奥行きを推定し、前景と背景を分けて、傾けたりスクロールしたりすると立体的にずれて見える効果。パララックスの一種。
- **アクセシビリティ**: パララックスと同じリスク（4-1）。
- **製品との結びつき**: iOS のロック画面などの写真の立体効果として知られている（❓一般知識・未再確認）。
- **Web 実装**: 深度マップと WebGL、または複数レイヤーの transform で作れる（一般知識）。iOS Safari の端末の傾き（DeviceOrientation）は許可が必要（❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **poor**。作るのが重く、前景・背景の分離が失敗すると思い出の写真が崩れて見える。前庭系のリスクもある。

#### 4-5. Ambient motion（雰囲気の動き / アンビエント）
- **説明**: 操作と関係なく、ゆっくり続く背景の動き（色のゆらぎ、光、粒子など）。
- **Apple HIG**: 「Don't add motion for the sake of adding motion. Gratuitous or excessive animation can distract people and may make them feel disconnected or physically uncomfortable.」 — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。visionOS の項では、ずっと続く揺れ（特に約 0.2Hz）を避けるよう書かれている（同上）。
- **WCAG**: 自動で始まり、5秒を超えて、ほかのコンテンツと並んで動くものには、一時停止などの仕組みが必要 — [WCAG Understanding 2.2.2](https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/pause-stop-hide.html)。
- **OUR MEMORY【判断】**: **poor**（写真以外の背景の動きは不要）。写真そのもののゆっくりした入れ替わりで十分。

#### 4-6. Scroll-driven reveal（スクロール連動の表示 / スクロールで現れる）
- **説明**: 要素が画面に入るにつれて、フェードやスライドで現れる。CSS では `animation-timeline: view()` を使う。WebKit の説明: `view()` は要素が画面に入ったときに始まり、例では `animation-range: 0% 50%` で、見えはじめから画面の半分まで進む間に動く — [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)、[WebKit: A guide to Scroll-driven Animations with just CSS](https://www.webkit.org/blog/17101/a-guide-to-scroll-driven-animations-with-just-css/)。
- **アクセシビリティ**: スクロールに合わせた動きは、前庭系の症状を起こしうる — [WCAG Understanding 2.3.3](https://raw.githubusercontent.com/w3c/wcag/main/understanding/21/animation-from-interactions.html)。
- **OUR MEMORY【判断】**: **maybe**。不透明度だけの、ごく短い表示（下からせり上がらない）なら合う。写真グリッドでは、画像の読み込み表示（4-10）と重なるので、どちらか一方にする。

#### 4-7. Micro-interactions（マイクロインタラクション）: お気に入りのハートなど
- **定義**: Dan Saffer が名付けた概念（著書『Microinteractions』2013/2014年）。**trigger（きっかけ）・rules（決まり）・feedback（反応）・loops and modes（繰り返しとモード）** の4つでできている — [O'Reilly: Microinteractions](https://www.oreilly.com/library/view/microinteractions/9781449342760/)、[Built In（❓検索抜粋のみ）](https://builtin.com/design-ux/microinteractions)。
- **Apple HIG**: 「Aim for brevity and precision in feedback animations.」 — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。SF Symbols のアニメーションの利用も勧めている（同上）。
- **お気に入り（ハート）**: タップで小さく拡大して戻る（scale 1→1.15→1、150〜250ms）、色の変化。粒子が飛び散る「破裂」型は、特定の SNS の表現として強く知られている（❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **good**（控えめな拡大と色の変化）。粒子の破裂は **poor**。お気に入りは、写真ビューア（S02）でよく使う操作なので、Apple HIG の「よく使う操作に動きを足しすぎない」にも従う。

#### 4-8. Number / count animation（数字のカウントアップ / ローリング数字）
- **説明**: 数字が 0 から目的の値まで増えて見える（カウントアップ）、桁ごとに縦に回る（odometer / ローリング）。
- **OUR MEMORY での場面**: Our Story の「一緒に過ごした日数」、Storage の容量。
- **アクセシビリティ**: 途中の数字がスクリーンリーダーに読まれないよう、最終の値だけを読ませる。動きを減らす設定では、最初から最終の値を出す（推論）。
- **Web 実装**: `@property` で登録した整数のカスタムプロパティを、CSS の `counter()` で表示してアニメーションさせる方法と、JS（Motion の `animate` で数値を動かす）がある（❓一般知識・未再確認）。
- **OUR MEMORY【判断】**: **maybe**。日数カウンターを初めて見たときに1回だけ、1秒以内なら温かさが出る。毎回動くとうるさい。

#### 4-9. Loading: Skeleton screen / Shimmer（スケルトンスクリーン / シマー）
- **説明**: 本当の中身の形をした灰色の箱を先に出す。シマーは、その上を光の帯が流れ続けるもの。
- **使い分け**: 画像の URL が描画時に分からないカードの一覧などには CSS のシマーのスケルトン、写真には blur-up が向く。スケルトンの形は本物に合わせる — [Placeholder Strategies（❓検索抜粋のみ）](https://camoa.github.io/dev-guides/media/image-media-craft/placeholder-strategies)。
- **WCAG**: 読み込み表示だけが画面の唯一の内容なら、5秒を超えても一時停止の仕組みは不要 — [WCAG Understanding 2.2.2](https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/pause-stop-hide.html)。
- **OUR MEMORY【判断】**: スケルトン（形だけ・動かない）は **good**、流れ続けるシマーは **poor**（既存仕様「回転するアイコンは使わない」と同じ考えで、動き続ける読み込み表示は避ける）。

#### 4-10. Loading: Blur-up / LQIP / dominant-color fade-in（ぼかしからの読み込み / 低画質プレースホルダ / 代表色からのフェード）
- **説明**: とても小さく圧縮した画像（Low-Quality Image Placeholder、LQIP）をぼかして先に出し、本物の画像が届いたら入れ替える。「blur-up」とも呼ぶ — [Medium のエンジニアの解説（【古い情報】2015年頃）](https://medium.com/@jmperezperez/how-medium-does-progressive-image-loading-fd1e4dc1ee3d)、[Mux: Blurry image placeholders on the web（2024年）](https://www.mux.com/blog/blurry-image-placeholders-on-the-web)。
- **効果の根拠は弱い**: Smashing Magazine（2018年）は、ぼやけたサムネイルを先に出すと体感速度が上がることを示す研究は見つからなかった、と書いている — [Smashing Magazine: Progressive Image Loading and User Perception](https://www.smashingmagazine.com/2018/02/progressive-image-loading-user-perceived-performance/)。
- **注意点**: プレースホルダの色が本物の写真の主な色と違うと、入れ替わるときに不快に見える。幅と高さ（または aspect-ratio）を指定して、レイアウトがずれないようにする。動きを減らす設定では、入れ替えを一瞬にしてもよい — [Placeholder Strategies（❓検索抜粋のみ）](https://camoa.github.io/dev-guides/media/image-media-craft/placeholder-strategies)。
- **OUR MEMORY【判断】**: **good**。既存仕様の「Sand 色の下地をフェードで表示」は dominant-color（固定色）版。代表色（写真ごとの平均色）や小さなぼかし画像を DB に持てば、さらに自然になる。フェードは 200〜300ms、不透明度だけ。

### Inferences
- OUR MEMORY の情緒的な動きは「写真そのものがゆっくり変わる」ことに集中させる。UI の部品は静かに保つ。
- Memories 上部の「流れる写真」と Memory Movie は、2.2.2 の対象になるかどうかが違う。前者は、ほかのコンテンツと並んで自動で入れ替わるので、一時停止の仕組みが必要。後者は全画面で、利用者が自分で始める再生なので、2.2.2 の「並んで表示される」に当たらない可能性が高い。ただし使いやすさのために一時停止は付ける。
- 写真グリッドでは、スクロール連動の表示と、写真の読み込みのフェードを両方付けると、スクロールのたびに画面がちらつくように見える。読み込みのフェードだけにするのがよい。

### Gaps
- 写真の奥行き効果（iOS の空間シーンなど）の Apple の公式の説明と、Web での一般的な作り方は、出典を取得できなかった。
- ハートなどのマイクロインタラクションの長さについて、公式のガイドラインの数値は見つからなかった（NN/g の 100〜500ms の範囲を当てはめた）。
- blur-up とスケルトンのどちらが体感速度で優れるかの実証研究は見つからなかった（Smashing 2018 も「見つからない」と述べている）。

---

## 5. アクセシビリティ（prefers-reduced-motion、前庭障害、WCAG 2.3.3・2.2.2、置き換え方）

### Takeaway
動きを減らす設定（iOS の「視差効果を減らす（Reduce Motion）」→ CSS の `prefers-reduced-motion: reduce`）では、**拡大・横移動・パララックス・弾みを、クロスフェードか即時の切り替えに置き換える**。これは Apple 自身が OS で行っている置き換えと同じ。WCAG 2.2.2（レベル A）は、自動で動く・入れ替わるものに一時停止の仕組みを求める。OUR MEMORY では「流れる写真」に直接関係する。WCAG 2.3.3（レベル AAA）は、操作がきっかけの動きをオフにできることを求めている。

### Cited Findings

#### 5-1. prefers-reduced-motion と iOS の設定
- iOS の Reduce Motion を有効にすると、画面の遷移と効果が zoom や slide ではなく dissolve になり、壁紙・アプリ・通知が傾きに合わせて動く視差効果も止まる — [Apple Support: Reduce screen motion](https://support.apple.com/en-us/HT202655)。
- 「Prefer Cross-Fade Transitions」は Reduce Motion を有効にすると出てくる追加の設定で、最初はオフ。有効にすると、横にスライドして出入りする UI の動きが dissolve になる — [WWDC19 Session 244（❓検索抜粋のみ）](https://developer.apple.com/videos/play/wwdc2019/244/)、[Apple Support: Reduce screen motion（インド版、❓検索抜粋のみ）](https://support.apple.com/en-in/111781)。
- iOS 18 で、Safari のタブ一覧の zoom が Reduce Motion でもクロスフェードに置き換わらなくなり、iOS 18.2 で直ったらしいという報告がある — [Michael Tsai: The Ongoing Battle for Vestibular Accessibility（2024-11）](https://mjtsai.com/blog/2024/11/11/the-ongoing-battle-for-vestibular-accessibility/)。
- Web では `@media (prefers-reduced-motion: reduce)` で検出する。Val Head は、このメディアクエリが true のときに、より安全な効果に置き換えるよう勧めている — [Smashing Magazine: Designing With Reduced Motion For Motion Sensitivities（2020）](https://www.smashingmagazine.com/2020/09/design-reduced-motion-sensitivities)。WebKit も、Reduce Motion に合わせた Web のデザインを解説している — [WebKit: Responsive Design for Motion（【古い情報】2017年）](https://webkit.org/?p=7551)。
- Next.js のガイドは、いちばん簡単な方法として `prefers-reduced-motion: reduce` の中でアニメーションの長さを消すことを挙げ、「A more refined approach would preserve crossfades and opacity transitions while removing positional movement」と書いている — [Next.js View Transitions guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。

#### 5-2. 前庭障害（vestibular disorders）とトリガーになる動き
- 大きな Web アニメーションは、めまいや内耳の問題がある人に、吐き気・片頭痛・めまいを起こしうる — [A List Apart: Designing Safer Web Animation For Motion Sensitivity（Val Head、【古い情報】2015年）](https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity)（❓検索抜粋のみ）。
- WCAG は、スクロールがきっかけの動きが前庭系の症状（めまい・吐き気・頭痛）を起こしうると説明している — [WCAG Understanding 2.3.3](https://raw.githubusercontent.com/w3c/wcag/main/understanding/21/animation-from-interactions.html)。
- トリガーになりやすい動き: 速さの違う動き・多方向の動き・パララックス、回転や渦の効果 — [Val Head: Making Motion Inclusive（スライド・❓検索抜粋のみ）](https://noti.st/valhead/PkWS2k/slides)、[WebKit: Responsive Design for Motion（「Trigger: Spinning and Vortex Effects」の節、❓検索抜粋のみ）](https://webkit.org/?p=7551)。
- 一般に安全とされるもの: 色の変化、不透明度のフェード、小さな動きは、トリガーの一覧に入らない。「motion animation」には色・ぼかし・不透明度の変化は含まれない — [Val Head スライド（❓検索抜粋のみ）](https://noti.st/valhead/PkWS2k/slides)。
- Apple HIG（visionOS の項）: 大きな物を動かすときは、半透明にするかコントラストを下げる。場所を移すときはフェードを使う。ずっと続く揺れを避ける — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。

#### 5-3. WCAG 2.3.3 Animation from Interactions（レベル AAA、WCAG 2.1 で追加）
- 達成基準の文言（w3.org を取得できなかったため、既知の正式な文言を記載。本調査では再確認できていない）: 「Motion animation triggered by interaction can be disabled, unless the animation is essential to the functionality or the information being conveyed.」
- Understanding 文書の要点: 目的は「Users are not harmed or distracted by motion」。機能や情報に欠かせないアニメーションは許される。スクロールで新しい内容が画面に入ること自体は欠かせない動き。例: サイト全体で不要な動きをオフにできるパララックス、`prefers-reduced-motion` で無効になるページめくり。対応方法は「不要なアニメーションを避ける」「オフにする操作を用意する」「OS やブラウザの動きを減らす機能を使う」のいずれか — [WCAG Understanding 2.3.3（w3c/wcag GitHub）](https://raw.githubusercontent.com/w3c/wcag/main/understanding/21/animation-from-interactions.html)。
- 達成方法の技術（Techniques）の一覧は、取得したソースには含まれていなかった（テンプレートで読み込まれる部分のため）。調査者の記憶では C39「Using the CSS prefers-reduced-motion query to prevent motion」がある（未再確認）。

#### 5-4. WCAG 2.2.2 Pause, Stop, Hide（レベル A）
- 達成基準の文言（w3.org を取得できなかったため、既知の正式な文言の要約。本調査では再確認できていない）: 動く・点滅する・スクロールする情報で、(1) 自動で始まり、(2) 5秒を超えて続き、(3) ほかのコンテンツと並んで表示されるものには、一時停止・停止・非表示の仕組みが必要。自動で更新される情報で、(1) 自動で始まり、(2) ほかのコンテンツと並んで表示されるものには、一時停止・停止・非表示、または更新頻度を変える仕組みが必要。どちらも、その動きが欠かせない活動の一部である場合は除く。
- Understanding 文書の要点: 5秒は、注意を引くには十分長く、待てないほど長くはない長さとして選ばれた。自動で更新される情報には「5秒の例外」がない。自動で進むプレゼンテーションやメッセージは、時間で自動更新される情報として扱う。ページに動く要素が複数あるときは、まとめて止められる1つの操作を勧めている。読み込み中のアニメーションが画面の唯一の内容なら、5秒を超えても仕組みは不要 — [WCAG Understanding 2.2.2（w3c/wcag GitHub）](https://raw.githubusercontent.com/w3c/wcag/main/understanding/20/pause-stop-hide.html)。

#### 5-5. 置き換え方（動きを減らす設定のとき）
Apple の OS の置き換え（zoom・slide → dissolve、視差効果 → 停止 — [Apple Support](https://support.apple.com/en-us/HT202655)）と、Next.js のガイドの「位置の動きを除き、クロスフェードと不透明度は残す」— [Next.js guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx) を、OUR MEMORY のパターンに当てはめた表（各行の置き換え先は推論）:

| 通常の動き | 動きを減らす設定での置き換え |
|---|---|
| サムネイル→ビューアの zoom / shared element | 200ms 前後のクロスフェード（位置と大きさは変えない） |
| 横の push / slide、shared axis X・Y | クロスフェード |
| fade through の 92% 拡大 | 拡大なしのフェード |
| シートのせり上がり | フェード（または短い距離だけ） |
| Ken Burns（拡大・移動） | 静止画のままクロスフェードだけ |
| 流れる写真の自動入れ替え | 自動再生を止めて静止画1枚＋手動で進める（または入れ替えの間隔を長くしクロスフェードのみ） |
| パララックス・奥行き効果 | 使わない（静止） |
| スタッガーの登場 | 全部を一度にフェード、または即時表示 |
| スプリングの弾み | 弾まない（damping 1.0）か、即時 |
| シマー | 動かないスケルトン |
| 数字のカウントアップ | 最初から最終の値 |
| ハートの拡大 | 色の変化だけ |

- Apple HIG は「Make motion optional」とし、動きだけで大事な情報を伝えないよう、触覚（haptics）や音での補助を勧めている — [Apple HIG: Motion](https://developer.apple.com/design/human-interface-guidelines/motion)。

### Inferences
- OUR MEMORY の「流れる写真」（6秒ごとの自動入れ替え、Memories の上部でほかの内容と並ぶ）は、WCAG 2.2.2（レベル A）の「自動で更新される情報」にあたると考えられる。**写真の上か近くに、見える一時停止 / 再生ボタンを置く**ことが必要。設定画面のオフだけでは、その場で止められないので不十分になる可能性が高い。
- `prefers-reduced-motion: reduce` のときは「全部の動きを消す」より「位置の動きだけを消し、不透明度の変化は残す」ほうが、何が起きたか分かりやすい（Apple と Next.js のガイドが同じ方向）。
- 2人だけのアプリでも、相手や自分が将来 Reduce Motion を使う可能性はある。Reduce Motion は乗り物酔いしやすい人や、バッテリーを気にする人も使う（❓一般知識・未再確認）。最初から置き換え表を組み込むのは小さな工数で済む。
- iOS には「Prefer Cross-Fade Transitions」に対応する Web のメディアクエリがない（Web では `prefers-reduced-motion` の1つだけ）。そのため、reduce のときは、横移動もクロスフェードにまとめて置き換えるのが安全。

### Gaps
- w3.org を取得できなかったため、2.3.3 と 2.2.2 の正式な文言と、Techniques（C39 など）の一覧は、GitHub の Understanding 文書と調査者の記憶によっている。
- iOS の「Prefer Cross-Fade Transitions」の状態を Web から検出する方法は見つからなかった（存在しないと思われるが未確認）。
- iOS 26 / 27 の Reduce Motion で、Safari の動き（タブ一覧の zoom など）がどう置き換わるかの最新の状況は未確認。

---

## 6. Web での実装状況（2026年12月時点。iPhone Safari を中心に）

### Takeaway
2026年12月時点で、OUR MEMORY に必要な道具は iPhone Safari にそろっている。**View Transitions**（同じ文書内は Safari 18.0、ページをまたぐものと types・`view-transition-class` は Safari 18.2、`match-element` は 18.4）、**React 19.3 の `<ViewTransition>`**（2026-09-09 に正式機能。Next.js の App Router は設定なしで使えると最新ガイドに書かれている）、**スクロール連動アニメーション**（Safari 26.0）、**`@starting-style`**（17.5）と **`transition-behavior: allow-discrete`**（17.4）、**`linear()` イージング**（17.2）。注意点は、(1) iOS の戻るスワイプとの二重アニメーション、(2) Safari は既定で `requestAnimationFrame` を約 60fps に制限していて、ホーム画面の Web アプリにも影響する、(3) `linear()` で作ったスプリングの Safari での見え方の確認。

### Cited Findings

#### 6-1. View Transitions API（対応表）
| 機能 | Safari（iOS） | ほかのブラウザ | 出典 |
|---|---|---|---|
| 同じ文書内（`document.startViewTransition`） | 18.0 | Firefox 144 で対応し、2025-10 に Baseline Newly available | [Chrome: View transitions in 2025](https://developer.chrome.com/blog/view-transitions-in-2025)、[web.dev: Same-document view transitions are now Baseline newly available](https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available) |
| ページをまたぐもの（`@view-transition { navigation: auto; }`、`pageswap` / `pagereveal`） | 18.2 | Chrome / Edge 126。Firefox は未対応（Chrome の資料による） | [WebKit Features in Safari 18.2](https://webkit.org/blog/16301/webkit-features-in-safari-18-2/)、[WebKit: Two lines of Cross-Document View Transitions code](https://webkit.org/blog/16967/two-lines-of-cross-document-view-transitions-code-you-can-use-on-every-website-today/)、[Chrome: Cross-document view transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document) |
| View transition types（`types`） | 18.2〜 | Firefox の最初の実装には types がない | [caniuse: @view-transition types](https://caniuse.com/mdn-css_at-rules_view-transition_types)、[web.dev（Firefox の制限）](https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available) |
| `view-transition-class` | 18.2〜 | — | [caniuse: view-transition-class](https://caniuse.com/mdn-css_properties_view-transition-class) |
| `view-transition-name: match-element`（自動命名） | 18.4 | — | [Chrome: View transitions in 2025](https://developer.chrome.com/blog/view-transitions-in-2025)（caniuse の行は未確認） |
- Chrome の `navigation: auto` は、同じオリジンの、ブラウザの UI から始めたものではない移動で動く。Safari の `auto` の動きが Chrome と完全に同じかは確認できなかった — [Chrome: Cross-document view transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)。
- Safari 26.2 で、`::view-transition` 疑似要素が animation の timing・play-state・iteration-count・direction を継承するよう修正された — [Safari 26.2 Release Notes（❓検索抜粋のみ）](https://developer.apple.com/documentation/safari-release-notes/safari-26_2-release-notes)。
- Safari 27（2026-09-14）での修正: View Transition 中に CSS ルールを足すとグループのアニメーションが最後の状態に飛ぶ問題、描画前に離れた文書で `pagereveal` が誤って起きる問題 — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。スナップショットが sRGB で保存され、sRGB 以外の色で表示が崩れる問題、GPU で動いている transform のアニメーションの古い値を撮ってしまう問題 — [WebKit: News from WWDC26（Safari 27 beta）](https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/)。
- 【写真アプリに関係】スナップショットの色空間の修正は、HDR や Display P3 の写真を扱う OUR MEMORY に関係する（Safari 27 より前では、遷移中だけ写真の色が変わって見える可能性がある。推論）。

#### 6-2. iOS Safari の戻るスワイプと二重アニメーション
- iOS Safari の端からの戻るスワイプには、止められないブラウザ自身のアニメーションがあり、その上に自前の遷移を重ねると二重になる — [Turbo での対処例（2024-10）](https://jch.github.io/posts/2024-10-14-customize-turbo-view-transitions.html)、[Double View Transition in Safari（コミュニティ Q&A）](https://www.answeroverflow.com/m/1366341666864107571)。
- `NavigateEvent.hasUAVisualTransition` / `PopStateEvent.hasUAVisualTransition` で、ブラウザがすでに遷移を見せたかを判定し、自前の遷移を省ける — [MDN: NavigateEvent.hasUAVisualTransition](https://developer.mozilla.org/docs/Web/API/NavigateEvent/hasUAVisualTransition)。iOS Safari は 18.0 以降で `PopStateEvent.hasUAVisualTransition` に対応 — [caniuse](https://caniuse.com/mdn-api_popstateevent_hasuavisualtransition)。iOS 17.4 で端のスワイプのときに値が入らないという不具合報告があった — [WebKit Bug 271684](https://lists.webkit.org/pipermail/webkit-unassigned/2024-March/1156863.html)。
- Safari 18.4 では、スライドして戻る操作のとき、ページをまたぐ自前の遷移は抑えられるようだ、という報告がある — [W3C public-css-archive 2025-05](https://lists.w3.org/Archives/Public/public-css-archive/2025May/0282.html)。
- Next.js の App Router では、ブラウザの戻る / 進むと `router.back()` で `<ViewTransition>` のアニメーションは起きない — [Next.js View Transitions guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。

#### 6-3. React `<ViewTransition>`（React 19.3 で正式機能）
- React 19.3.0（2026-09-09）の CHANGELOG の「New React Features」に「`<ViewTransition />`: Adds `<ViewTransition />` and `addTransitionType` APIs to power View Transition animations in React」とある — [React CHANGELOG](https://raw.githubusercontent.com/facebook/react/main/CHANGELOG.md)。React 19.2.0（2025-10-01）では「upcoming」と書かれていた（同上）。19.2 系の最後のパッチは 19.2.7（2026-06-01）（同上）。
- React の公式ブログ「React 19.3」（2026-09-09）は、View Transitions と Fragment Refs が正式になったと告知している — [react.dev/blog/2026/09/09/react-19-3（❓検索抜粋のみ）](https://react.dev/blog/2026/09/09/react-19-3)。それまでは Canary / Experimental だった — [React Labs（2025-04-23）](https://react.dev/blog/2025/04/23/react-labs-view-transitions-activity-and-more)。View Transitions は React DOM だけで使える — [tproger（❓検索抜粋のみ）](https://tproger.ru/articles/view-transitions-i-fragment-refs-v-react-19-3-na-primerah)。
- 【食い違い】react.dev の `<ViewTransition>` のリファレンスページは、検索結果では「Canary / Experimental のみ」と表示されていた。19.3 より前の内容が検索エンジンに残っていると考えられる — [react.dev: ViewTransition（❓検索抜粋のみ）](https://react.dev/reference/react/ViewTransition)。
- アニメーションが起きるきっかけ: Transition（`startTransition`）、Suspense、`useDeferredValue`。普通の `setState` では起きない。`name` が同じ要素を shared element として扱う。`enter` / `exit` / `share` / `default` に、CSS のクラス名（`view-transition-class`）を渡して見た目を変える — [Next.js View Transitions guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。
- ブラウザの対応: 「React's integration uses newer View Transitions API features (transition types and `view-transition-class`), available in Chromium 125+ and recent Safari and Firefox versions.」「Some animations may behave differently in Safari.」「Without browser support, your application works normally; the transitions do not animate.」 — 同上。

#### 6-4. Next.js 16 との組み合わせ
- 最新の Next.js ガイド（GitHub の canary ブランチ、2026-12 取得）: 「View transitions work in the App Router with no configuration.」「React 19.3 includes the `<ViewTransition>` component and `addTransitionType` API used in this guide.」`<Link>`・`router.push()`・`router.replace()` による移動は Transition なので、追加の設定なしで動く。`<Link transitionTypes={['nav-back']}>` で向きを指定できる。Suspense の fallback を `<ViewTransition exit="slide-down" default="none">` で包み、読み込み後の中身を `<ViewTransition enter="slide-up" default="none">` で包む例がある — [Next.js View Transitions guide](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)。
- 【食い違い】Next.js の設定のリファレンスページは `experimental: { viewTransition: true }` を「currently experimental and subject to change, it is not recommended for production」と書いている — [nextjs.org: viewTransition（❓検索抜粋のみ）](https://nextjs.org/docs/app/api-reference/config/next-config-js/viewTransition)。16.2 系のドキュメントでは「only required to enable deeper integration with Next.js features」となっている — [next@16.2.7 同梱ドキュメント（❓検索抜粋のみ）](https://unpkg.com/next@16.2.7/dist/docs/01-app/03-api-reference/05-config/01-next-config-js/viewTransition.md)。npm には next@16.3.8 のドキュメントもある（検索結果より）。
- Next.js の App Router は、内部に同梱した React（canary 系）を使う（❓一般知識・未再確認）。そのため、どの React の機能が使えるかは、package.json の React のバージョンより、Next.js のバージョンで決まる可能性がある。
- 非公式の記事には、トップレベルの `viewTransition: true` や `unstable_ViewTransition` を使うものがあるが、公式ドキュメントと合わない（❓検索抜粋のみ）。

#### 6-5. CSS scroll-driven animations（スクロール連動アニメーション）
- Safari 26.0（2025-09-15）で対応。`animation-timeline: scroll()` / `view()`、`animation-range`（`-start` / `-end`）— [Safari 26 Release Notes（❓検索抜粋のみ）](https://developer.apple.com/documentation/safari-release-notes/safari-26-release-notes)、[WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)。
- `animation-timeline` は `animation` の一括指定より後に書く必要がある（一括指定で上書きされるため）— [WWDC25 Session 233（❓検索抜粋のみ）](https://developer.apple.com/videos/play/wwdc2025/233/)。
- Safari 26.5 で、view timeline の 0% / 100% 付近の進み具合の値と、`animation-play-state: paused` で止まらない問題が修正された — [Safari 26.5 Release Notes（❓検索抜粋のみ）](https://developer.apple.com/documentation/safari-release-notes/safari-26_5-release-notes)。Safari 27 で `view-timeline-inset` の直列化が修正された — [WebKit: News from WWDC26](https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/)。
- 【古い情報・要注意】以前の WebKit Bugzilla には「Safari のスクロール連動アニメーションには GPU による高速化がない」という記述があったが、現在も正しいかは不明（❓検索抜粋のみ）。
- 【信頼性が低い】Firefox がスクロール連動アニメーションを既定で有効にし（Firefox 159、2026-10-27）、Baseline Newly available になった、という InfoQ の記事がある — [InfoQ（❓検索抜粋のみ）](https://infoq.com/news/2026/12/firefox-159-scroll-animations)。Firefox の4週ごとのリリース周期（Firefox 144 = 2025年10月）から数えると、159 は 2026年12月中旬ごろになり、日付が合わない。MDN の Firefox 実験的機能のページは、設定フラグの裏にあるとしていた（時期不明）— [MDN: Experimental features in Firefox](https://developer.mozilla.org/Firefox/Experimental_features)。

#### 6-6. `@starting-style` と `transition-behavior: allow-discrete`
- `@starting-style`: Safari 17.5 — [WebKit Features in Safari 17.5](https://webkit.org/?p=15383)。`transition-behavior`（`allow-discrete` を含む）: Safari 17.4 — [WebKit Features in Safari 17.4](https://webkit.org/blog/15063/)。web.dev は、両方とも Safari 17.5 で Baseline Newly available になったとしている — [web.dev: Now in Baseline: animating entry effects](https://web.dev/blog/baseline-entry-animations)。一括指定 `transition` の中に `allow-discrete` を書く方法が勧められている — 同上、[MDN: transition-behavior](https://developer.mozilla.org/docs/Web/CSS/transition-behavior)。
- 用途: `display: none` との切り替えや、`<dialog>` / popover の出入りを、JS なしでフェードさせる。
- 閉じるときの遷移が効かないという2024年半ばの報告があり、のちに Safari 18.4 で直ったというコメントがある — [WebKit Bug 275184](https://bugs.webkit.org/show_bug.cgi?id=275184)。Safari 27 でも、`display` の遷移で popover / `<dialog>` を閉じるときの動きが修正された — [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。

#### 6-7. `linear()` イージングでスプリングを近似する
- `linear()` は Safari 17.2、Chrome / Edge 113、Firefox 112 で対応。点を細かく並べると、弾みやスプリングの曲線を CSS だけでかなり正確に近似できる。JS のイージング関数や SVG の曲線を `linear()` に変換するツールがある — [Chrome for Developers: linear() easing function](https://developer.chrome.com/docs/css-ui/css-linear-easing-function)。
- 2023年12月の WebKit の不具合報告: Safari 17.2 では `linear()` の弾みが失われる（Chrome と Firefox では正しく表示される）— [WebKit Bug 266848](https://lists.webkit.org/pipermail/webkit-unassigned/2023-December/1139815.html)。直ったかどうかは確認できなかった。
- Safari 27.3 のリリースノートには、`linear()` や `steps()` を使うアニメーションも、remote layer tree で GPU により高速化される、という記述がある — [Safari 27.3 Release Notes（❓検索抜粋のみ・2026年12月時点で正式公開か未確認）](https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes)。

#### 6-8. Web Animations API（WAAPI）
- `element.animate(keyframes, options)` で、JS から CSS アニメーションと同じ仕組みを動かす。web.dev は、CSS のアニメーションと（ネイティブに対応している場合の）Web Animations は、メインスレッドとは別の「compositor thread」で処理されることが多く、メインスレッドが忙しくても動き続ける、と説明している — [web.dev: Animations and performance](https://web.dev/articles/animations-and-performance)。
- Safari 27 で、`AnimationEvent` と `TransitionEvent` に `animation` プロパティが追加された（イベントから対応する `Animation` オブジェクトを取れる）— [Safari 27 Release Notes](https://developer.apple.com/documentation/safari-release-notes/safari-27-release-notes)。
- Safari が WAAPI に対応したのは 13.1（2020年）（❓一般知識・未再確認）。

#### 6-9. Motion ライブラリ（旧 Framer Motion）
- 大きさ（公式資料の数字が少しずつ違う）: すべての機能を含む `motion` コンポーネントは約 34kb。`LazyMotion` と `m` を使うと、最初の読み込みは約 4.6kb（llms.txt）、「5kb 未満」（Framer のドキュメント）、「最小 6kb」（LazyMotion のページ）。`useAnimate` の mini 版は 3.3kb、hybrid 版は 23kb（第三者の資料では mini 2.3kb とするものもある）— [motion.dev: Reduce bundle size](https://motion.dev/docs/react-reduce-bundle-size)、[motion.dev: LazyMotion](https://motion.dev/docs/react-lazy-motion)、[motion.dev: Vue LazyMotion](https://motion.dev/docs/vue-lazymotion)、[motion.dev/llms.txt](https://motion.dev/llms.txt)（いずれも❓検索抜粋のみ）。
- スプリングの指定方法は 2-5 のとおり。
- 動きを減らす設定への対応（`MotionConfig` の `reducedMotion="user"`）や、WAAPI を使って GPU で動かす「hybrid engine」の仕組みは、本調査では出典を取得できなかった（❓一般知識・未再確認）。

#### 6-10. FLIP technique（FLIP 法）
- **First, Last, Invert, Play** の頭文字。要素の最初の位置（First）と最後の位置（Last）を測り、差を transform で打ち消して最初の位置に見せ（Invert）、transform を 0 に戻すアニメーションを再生する（Play）。レイアウトの変化を、軽い transform のアニメーションに置き換える方法。Paul Lewis が2015年に名付けた（❓一般知識・未再確認、元記事は https://aerotwist.com/blog/flip-your-animations/ 。本調査では取得していない）。
- View Transitions、Motion の `layout` アニメーション、React の `<ViewTransition>` は、内部で同じ考え方を自動化したものと考えられる（推論）。
- **OUR MEMORY【判断】**: View Transitions がない古いブラウザ向けや、グリッドの密度変更（ピンチでサムネイルの大きさを変える）のような同じ画面の中の並び替えに **maybe**。

#### 6-11. パフォーマンスの規則
- `transform` と `opacity` だけを動かすと、レイアウトや描画（paint）をやり直さず、合成（compositing）の段階だけで済む。形や位置を変えるプロパティ（layout）や描画を起こすプロパティを動かすのは特に重い — [web.dev: How to create high-performance CSS animations](https://web.dev/articles/animations-guide)、[web.dev: Animations and performance](https://web.dev/articles/animations-and-performance)。
- `will-change` は控えめに、性能の問題が出たときだけ使う。使いすぎると資源を無駄にして、かえって遅くなる。たまにしか変わらない要素には、変わる直前に JS で付け、終わったら外す — 同上。
- Safari 26.0 で `will-change: view-transition-name` が重ね合わせの文脈（stacking context）と backdrop root を作るよう修正された — [WebKit Features in Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)。

#### 6-12. 120Hz（ProMotion）と Safari
- Safari は既定で、120Hz の画面でもページの更新と `requestAnimationFrame` を約 60fps に制限している。隠れた機能フラグ「Prefer Page Rendering Updates near 60fps」をオフにすると 120Hz になる（設定 → アプリ → Safari → 詳細 → Feature Flags）— [WebKit Bug 272165](https://bugs.webkit.org/show_bug.cgi?id=272165)、[MacRumors](https://macrumors.com/how-to/enable-smoother-120hz-browsing-in-safari/)、[gori.me（日本語）](https://gori.me/?p=173098)。
- このフラグは Safari だけに効き、ホーム画面の Web アプリや WKWebView には効かない（ホーム画面の Web アプリは既定で 60fps）— [WebKit Bug 272226](https://bugs.webkit.org/show_bug.cgi?id=272226)。iPhone 16 Pro では 120Hz の `requestAnimationFrame` が使えないという報告もある（独立に確認できず）— [WebKit Bug 280183](https://bugs.webkit.org/show_bug.cgi?id=280183)。
- Apple の公式な説明は見つからなかった（WebKit の不具合報告、報道、利用者のテストによる）。

### Inferences
- **OUR MEMORY の実装の組み合わせ（推論）**:
  1. 画面遷移: React 19.3 の `<ViewTransition>`（Next.js 16 の App Router）。サムネイルとビューアの画像に同じ `name`（例: `photo-${id}`）。タブ切り替えは types（`tab`）で fade through 風のクラスを当てる。階層を下りるときだけ `nav-forward` / `nav-back`。
  2. 動きを減らす設定: `@media (prefers-reduced-motion: reduce)` で `::view-transition-group(*)` の位置の動きを消し、`::view-transition-old/new` のクロスフェードだけを残す。
  3. シート・メニュー・トースト: `<dialog>` / popover と `@starting-style`、`transition-behavior: allow-discrete`。JS のライブラリは不要。
  4. 写真ビューアのジェスチャー（下へドラッグして閉じる、横スワイプ）: Pointer Events と transform で自作するか、Motion の `LazyMotion` + `m` を写真ビューアだけで読み込む（初回の読み込みを増やさない）。
  5. Memory Movie と流れる写真: CSS の `@keyframes`（transform と opacity だけ）。60fps 制限の影響を受けにくい。
  6. 写真の読み込み: 代表色の下地 → 画像の `onload` で opacity 0→1（200〜300ms）。
- ホーム画面の PWA でも、`requestAnimationFrame` に頼る JS のアニメーションは 60fps に制限される。そのため、ゆっくりした写真の動きは CSS / WAAPI に任せるほうが、なめらかさで不利にならない（GPU で合成される CSS アニメーションが 120Hz で動くかどうかは Gaps）。
- Android（Chrome）と Windows（Chrome / Edge）は View Transitions と types に対応している。Windows の Firefox は types がないため、React の types を使った遷移は、方向のない既定のクロスフェードになるか、動かない可能性がある（推論。Next.js のガイドは「対応していなければ普通に動き、アニメーションしないだけ」としている）。
- HDR / Display P3 の写真では、Safari 27 より前の View Transition のスナップショットが sRGB だった問題で、遷移中だけ色が変わって見える可能性がある。実機（iOS 26 と iOS 27）での確認が必要。
- Safari の戻るスワイプとの二重アニメーションは、Next.js の App Router では「ブラウザの戻るではアニメーションしない」仕様のため、起きにくい。自前で `popstate` に遷移を付けない。

### Gaps
- react.dev と nextjs.org を取得できなかったため、`<ViewTransition>` の公式リファレンスの最新の内容と、Next.js 16.3 系で `experimental.viewTransition` がまだ必要かは、GitHub の canary ブランチのガイドと検索抜粋によっている。package.json の Next.js のバージョンで、実際に確認する必要がある。
- ホーム画面の PWA（standalone 表示）で、View Transitions（同じ文書内）が Safari の画面と同じように動くかを明記した資料は見つからなかった。実機での確認が必要。
- GPU で合成される CSS アニメーションや View Transitions が、iPhone の Safari / PWA で 120Hz で描かれるかどうか（`requestAnimationFrame` の 60fps 制限と同じかどうか）は、資料が見つからなかった。
- Safari 27.3 のリリースノートが、2026年12月時点で正式公開か、ベータかは確認できなかった。
- `interpolate-size` / `calc-size()`（`height: auto` へのアニメーション）と、`::details-content` の Safari での対応は未調査。
- Firefox のスクロール連動アニメーションの正式な対応バージョンは、信頼できる出典で確認できなかった（InfoQ の記事は日付が合わない）。
