# タッチジェスチャーと直接操作のパターン（名前付きカタログ）と、iPhone の Web アプリ（PWA）での実現性

> 調査日: 2026-12-10（調査担当: Claude）。対象: OUR MEMORY（2人用の写真・動画を「見る」PWA。Next.js 16 / React 19 / Tailwind CSS 4。主に iPhone の Safari とホーム画面の Web アプリ、ほかに Android・Windows のブラウザ。画面は日本語・タイ語）。
> 読み方:
> - ✅ = 一次資料（Apple HIG・WebKit ブログ）の本文を取得して確認した内容。
> - ❓（検索抜粋） = 検索結果の抜粋だけで確認した内容。元のページは開けていない。実機・原文での確認が必要。
> - ❓（一般知識） = 出典を取得できなかった一般的な知識。下書きの判断材料にとどめ、確認が必要。
> - 「適合（判断）」は調査者の推論。出典ではない。
> - ネットワークの制限: この環境から w3.org・developer.mozilla.org・photoswipe.com・haptics-web.vercel.app は取得できなかった（名前解決できず）。これらの内容は検索結果の抜粋のみ。開けたのは developer.apple.com（HIG の JSON 版）と webkit.org。
> - 画面仕様の現状（読み取りのみ）: 一覧でピンチ・Ctrl＋ホイール・ボタンによる3段階の密度変更、長押しで複数選択、右端の日付スクロールバー（ドラッグ中に吹き出し）、写真の画面で左右スワイプ・ピンチ・ダブルタップ拡大・下スワイプで閉じる（PC は ← → と Esc）、アルバムの手動並べ替え（長押しで移動）がある（[SCREEN_SPECIFICATION.md](../../phase1/SCREEN_SPECIFICATION.md) §4-2・§5-3・S05）。

---

## 基本のジェスチャーと、写真まわりのジェスチャー（名前付きカタログ）

### Takeaway
Apple HIG が標準とするのは tap・swipe・drag・touch and hold（長押し）・double tap・zoom（ピンチ）・rotate で、「よく知られたジェスチャーをアプリ独自の意味に使わない」「独自ジェスチャーを大事な操作の唯一の方法にしない」が原則。写真アプリの定番（左右スワイプで送る、ピンチ／ダブルタップで拡大、下スワイプで閉じる、ピンチで一覧の密度変更、日付つきの高速スクロール）は Web でも作れる。ただし iPhone では、Safari 自身のページ拡大・端からのスワイプで戻る・長押しの画像メニューと必ずぶつかるので、ジェスチャーごとに抑え方を決める必要がある。

### Cited Findings

#### 0. 定義元と、日本語の呼び方の土台
- Apple HIG（Gestures）は標準ジェスチャーとして tap・swipe・drag・touch and hold・double tap・zoom・rotate を挙げ、iOS/iPadOS 固有として「3本指スワイプ＝取り消し／やり直し」「3本指ピンチ＝コピー／ペースト」「4本指スワイプ＝アプリ切り替え（iPadOS）」「シェイク＝取り消し」を挙げる ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)（取得は [JSON 版](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/gestures.json)）
- HIG の原則（原文）: "Avoid using a familiar gesture like tap or swipe to perform an action that's unique to your app; similarly, avoid creating a unique gesture to perform a standard action like activating a button or scrolling a long view." ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- HIG: 独自ジェスチャーは "Add custom gestures only when necessary." で、条件は「見つけやすい・やりやすい・ほかと区別できる・大事な操作の唯一の方法ではない」。ショートカット用のジェスチャーは "supplement standard gestures, not replace them" ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- HIG: "Handle gestures as responsively as possible."（動作中に結果を予測できるフィードバックを出す）、"Indicate when a gesture isn't available."、"Avoid conflicting with gestures that access system UI." ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- Material Design 2 は、ジェスチャーを「ナビゲーション（tap、scroll and pan、drag、swipe、pinch）」「アクション（tap、long press、swipe）」「変形（transform: pinch・double tap での拡大、pick-up-and-move など）」に分ける ❓（検索抜粋） — [Material Design 2: Gestures](https://m2.material.io/design/interaction/gestures)
- Material 3 のジェスチャー専用ページは検索で見つからなかった（Gaps 参照）。
- 日本語の一般的な呼び方: タップ（触れてすぐ離す）、ロングタップ／ロングタッチ（触れたまま待つ）、スワイプ（触れたまま滑らせる）、フリック（素早くはじく）、ピンチイン／ピンチアウト（2本指を閉じる＝縮小／開く＝拡大）、ドラッグ（触れたまま目的の位置まで動かす） ❓（検索抜粋） — [楽天モバイル スマ活](https://network.mobile.rakuten.co.jp/sumakatsu/contents/articles/2025/00357/)、[アプリブ](https://app-liv.jp/articles/126446/)、[smartwatchlife.jp](https://www.smartwatchlife.jp/42922)、[au 取扱説明書](https://www.au.com/online-manual/guide/lgv36/m_01_01_01.html)
- スワイプとフリックの違い: スクロールでは、スワイプは指に合わせて止まり、フリックははらった勢いで流れる（日本語の解説記事の説明） ❓（検索抜粋） — [アプリブ](https://app-liv.jp/articles/126446/)
- 英語では「pinch in / pinch out」より「pinch to zoom」「pinch open / pinch closed」（Material）が普通。日本語の「ピンチイン＝縮小・ピンチアウト＝拡大」は和製の言い方として定着している ❓（一般知識。Material の pinch open/closed は [Material 1 Gestures](https://m1.material.io/patterns/gestures.html) の検索抜粋）

#### P01 Tap（タップ）
- 英名・別名: tap, single tap, press（Material は press と書くこともある）／日本語: タップ
- 説明: 触れてすぐ離す。選ぶ・開く・ボタンを押す。
- 定義元: Apple HIG の標準ジェスチャー ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。Material 2 のナビゲーション／アクションのジェスチャー ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)
- 慣習: 一覧の写真をタップ → 写真の画面を開く。写真の画面で写真をタップ → 上下のボタン類の表示・非表示（下の P16）。
- Web・iOS の注意: iOS の WebKit には「ダブルタップかどうかを待つための約350ms の遅れ」があったが、`width=device-width` の viewport で初期倍率のとき、または `touch-action: manipulation` の要素では、すぐにクリックになる（2015年の記事。古い情報） ✅ — [WebKit: More Responsive Tapping on iOS（2015-12-15）](https://webkit.org/blog/5610/more-responsive-tapping-on-iOS/)
- 適合（判断）: **good** — すべての基本。押したときの見た目の反応（少し沈む・明るさが変わる）を必ず付ける。

#### P02 Double tap / Double-tap to zoom（ダブルタップ／ダブルタップで拡大）
- 英名・別名: double tap, double-tap to zoom, tap-to-zoom toggle／日本語: ダブルタップ、ダブルタップで拡大
- 説明: すばやく2回タップ。写真の画面では「拡大 ↔ 元の大きさ」を切り替える。タップした位置を中心に拡大するのが一般的。
- 定義元: Apple HIG の標準ジェスチャー ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。Material: 「ダブルタップで拡大、または拡大段階を切り替える」 ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)
- 慣習: 写真ビューアのライブラリでも既定。PhotoSwipe v5 の `doubleTapAction` の既定は `'zoom'`（2段目の拡大率へ）で、`false` にするとタップの待ち時間がなくなる ❓（検索抜粋。公式サイトは取得できず、ミラーの説明） — [PhotoSwipe: Click and tap actions](https://photoswipe.com/click-and-tap-actions)、[PhotoSwipe 型定義](https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/types/photoswipe.d.ts)。yet-another-react-lightbox の Zoom プラグインもピンチ・ダブルタップ・スワイプ（パン）に対応 ❓（検索抜粋） — [YARL Zoom plugin](https://yet-another-react-lightbox.com/plugins/zoom)
- Web・iOS の注意: 1回タップ（P16 のボタン表示切り替え）とダブルタップを同じ写真に割り当てると、1回タップの判定を待つ遅れが必ず生まれる（上の WebKit の遅れと同じ理屈） ✅ — [WebKit 2015](https://webkit.org/blog/5610/more-responsive-tapping-on-iOS/)。ページ全体のダブルタップ拡大は `touch-action: manipulation` で止められる（同上）。
- アクセシビリティ: ピンチ（2本指）の代わりとして、ダブルタップや「＋／−」ボタンが 1本指の代替になる（WCAG 2.5.1 の地図の例は＋／−ボタン） ❓（検索抜粋） — [WCAG 2.2 Understanding 2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures)
- 適合（判断）: **good** — 写真の画面の拡大。仕様の「ピンチ・ダブルタップで拡大」と一致。

#### P03 Double-tap and drag / One-finger zoom（ダブルタップして上下にドラッグで拡大縮小）
- 英名・別名: one-finger zoom, quick zoom, double-tap-and-hold then drag／日本語: 定まった名前はない（「片手ズーム」などと呼ばれる ❓（一般知識））
- 説明: 2回目のタップで指を離さず、上下に動かして拡大率を連続で変える。片手で拡大できる。
- 定義元: 地図アプリで広く知られる操作 ❓（一般知識）。WCAG 2.5.1 の第三者の解説が、＋／−ボタンと並ぶ「ダブルタップ・押したまま上下」の例を挙げる ❓（検索抜粋） — [Calgary: 2.5.1 Pointer gestures](https://summit-prd-cdn.calgary.ca/user-experience-design/accessibility/web-content-accessibility-guidelines-2-1/operable-principle/251-pointer-gestures.html)
- 発見しやすさ: 見た目の手がかりがなく、知っている人しか使わない。
- 適合（判断）: **maybe** — あれば便利だが必須ではない。作るなら写真の画面だけ。主要ライブラリが標準で持つかは未確認。

#### P04 Long press / Touch and hold（長押し／ロングタップ）
- 英名・別名: long press, touch and hold（Apple の用語）, press and hold, long tap／日本語: 長押し、ロングタップ、ロングタッチ
- 説明: 触れたまま一定時間待つ。iOS ではコンテキストメニュー（P05）、Android では「選択モードに入る」に使われることが多い。
- 定義元: Apple HIG の標準ジェスチャー（touch and hold） ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。Material 2 は長押しを「多くの人が自分では見つけない追加のモードへの入口」として扱う ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)。古い Android の仕様は「項目を選ぶ」に使い、コンテキストメニューには使わないとしていた（2014年ごろ。古い情報） ❓（検索抜粋） — [旧 Android design: Gestures（ミラー）](https://spot.pcc.edu/~mgoodman/developer.android.com/design/spec/patterns/gestures.html)
- 慣習: 写真の一覧で「長押し → 選択モード（チェック印）」は Android 系で強い慣習。iOS 系では「選択」ボタンが先にあり、長押しはメニューになりがち ❓（一般知識）。
- Web・iOS の注意:
  - iOS Safari は長押しで `contextmenu` イベントを出さない（独自メニューが作りにくい） ❓（検索抜粋） — [WebKit Bug 213953](https://bugs.webkit.org/show_bug.cgi?id=213953)
  - 画像を長押しすると Safari 自身の画像メニュー（保存・共有など）が出る。`-webkit-touch-callout: none` で抑えるが、標準外のプロパティで、iOS 15 や iOS 26.1 で効かないという報告がある ❓（検索抜粋） — [MDN: -webkit-touch-callout](https://developer.mozilla.org/docs/Web/CSS/-webkit-touch-callout)、[Apple Developer Forums: iOS 26.1](https://developer.apple.com/forums/thread/808606)、[Apple Developer Forums: iOS 15](https://developer.apple.com/forums/thread/691021)
  - iOS 15 では長押しで拡大鏡（文字選択）が出る退行があり、`-webkit-user-select: none` が対策として挙がった ❓（検索抜粋） — [WebKit Bug 231161](https://bugs.webkit.org/show_bug.cgi?id=231161)
  - `-webkit-touch-callout: none` の画像を長押しすると余計な `mousedown` が出る ❓（検索抜粋） — [WebKit Bug 220642](https://bugs.webkit.org/show_bug.cgi?id=220642)
  - 回避策として「`touchstart` でタイマー開始、`touchmove`/`touchend` で取り消し」で長押しを自作した例がある（iOS 13 当時） ❓（検索抜粋） — [Leaflet issue 6817](https://www.github.com/Leaflet/Leaflet/issues/6817)
- アクセシビリティ・発見しやすさ: 長押しは見えない操作。Apple HIG はコンテキストメニューの項目を「本体の画面にも置く」よう求める（P05）。
- 適合（判断）: **good（条件つき）** — 仕様の「長押しで複数選択」は妥当。ただし iPhone でも見える「選択」ボタンを置く（長押しは近道にする）。画像の長押しメニューを抑える CSS が効かない iOS がある前提で、実機確認を必須にする。

#### P05 Context menu with preview（プレビューつきコンテキストメニュー）
- 英名・別名: context menu, contextual menu, preview + menu。旧 3D Touch 時代の「Peek and Pop」は iPhone 固有の古い名前（3D Touch 搭載機の時代。古い情報 ❓（一般知識））／日本語: コンテキストメニュー
- 説明: 長押しで、対象の縮小プレビューと操作の一覧が浮かび、背景が暗くなる。
- 定義元: Apple HIG: iOS/iPadOS では touch and hold で出し、プレビューを添えられる。プレビューはタップで開く・ドラッグで動かすこともできる。"Always make context menu items available in the main interface, too."、"Aim for a small number of menu items."、グループは3つ程度まで ✅ — [Apple HIG: Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus)
- Web・iOS の注意: `contextmenu` が出ないため、長押しの自作が必要（P04）。Safari の画像メニューと競合する。
- 適合（判断）: **poor** — 長押しはすでに「選択モード」に使っている。同じ操作に2つの意味を持たせない。操作は「⋯」メニューに置く。

#### P06 Swipe / Flick（スワイプ／フリック）
- 英名・別名: swipe, flick, fling（Android の用語）／日本語: スワイプ、フリック
- 説明: 1本指で滑らせる・はじく。方向に意味を持たせる（送る・閉じる・表示する）。
- 定義元: Apple HIG の標準ジェスチャー ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。Material 2 ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)
- 慣習: 判定は「距離のしきい値」と「速さ（フリック）」の両方で行い、しきい値に届かなければ元に戻る（Material の swipe to dismiss も「しきい値を越えたら確定」） ❓（検索抜粋） — [Material 1 Gestures](https://m1.material.io/patterns/gestures.html)
- 注意: NN/g は、同じアプリの中でスワイプの意味がばらつくこと、iOS の「戻る」スワイプと競合することを問題として挙げる ❓（検索抜粋） — [NN/g: Contextual Swipe](https://www.nngroup.com/articles/contextual-swipe/)
- 適合（判断）: **good** — ただし意味を「写真の画面の左右＝前後の写真」「下＝閉じる」の2つに絞る。

#### P07 Drag / Pan（ドラッグ／パン）
- 英名・別名: drag, pan（表示範囲を動かす）, pick-up-and-move（Material の「持ち上げて動かす」）／日本語: ドラッグ、パン
- 説明: 触れたまま動かす。拡大した写真の中で見る位置を動かす（パン）、項目を運ぶ（ドラッグ）。
- 定義元: Apple HIG の標準ジェスチャー ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。Material 2 の scroll and pan / drag ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)
- Web 実装: Motion の drag は既定で慣性あり（`dragMomentum`）、`dragConstraints`（範囲）、`dragElastic`（範囲外への伸び 0〜1）、`dragDirectionLock`（最初に動いた方向に固定）を持つ ❓（検索抜粋。既定値はミラーの説明） — [Motion: React drag](https://motion.dev/docs/react-drag)、[Motion: drag()](https://motion.dev/docs/drag)
- 適合（判断）: **good** — 拡大した写真のパンは必須。方向の固定（縦か横か）を最初の数 px で決めると、スクロール・左右送り・下スワイプが混ざらない。

#### P08 Pinch to zoom（ピンチで拡大・縮小／ピンチイン・ピンチアウト）
- 英名・別名: pinch to zoom, pinch-zoom, pinch open / pinch close, zoom（Apple HIG の表記）／日本語: ピンチイン（縮小）・ピンチアウト（拡大）、ピンチズーム
- 説明: 2本指を開いて拡大、閉じて縮小。拡大は指の中点を中心に、連続的に変わる。
- 定義元: Apple HIG（zoom） ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。Material: 「ピンチは拡大率をなめらかに変える。ダブルタップは段階を切り替える」 ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)
- 慣習: 最小倍率より小さくすると少し縮んで跳ね返る、最大倍率を超えると抵抗がかかる（ラバーバンド。P23） ❓（一般知識）。
- Web・iOS の注意:
  - iOS 10 以降の Safari は、ユーザーのピンチ拡大について `user-scalable=no`・`minimum-scale`・`maximum-scale` を無視する ❓（検索抜粋。WebKit の iOS 10 の発表を引いた issue） — [MESHRIK issue 211](https://github.com/Bjorkan/MESHRIK/issues/211)
  - ページ拡大を止めて写真だけを拡大するには、Safari 固有の `gesturestart`／`gesturechange`（必要なら `gestureend`）で `preventDefault()` する方法が Apple の旧資料と多くの解説にある ❓（検索抜粋。Apple の資料はアーカイブ） — [Apple: Safari Web Content Guide – Handling Events](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/HandlingEvents/HandlingEvents.html)、[jonstuebe/trash PR 29](https://github.com/jonstuebe/trash/pull/29)
  - 写真の領域には `touch-action: none`（すべて自前）や `pan-x pan-y`（ピンチだけ止める）を宣言する ❓（検索抜粋） — [jonstuebe/trash PR 29](https://github.com/jonstuebe/trash/pull/29)、[MDN: touch-action](https://developer.mozilla.org/Web/CSS/touch-action)
  - ライブラリの実装例: PhotoSwipe v5 にならった実装では「同時に扱うポインターを2本までに制限（3本指で基準がずれるのを防ぐ）」「move/up/cancel を window で受ける」「`touch-action: none`」 ❓（検索抜粋） — [huggingface/chat-ui のコミット（semanticdiff）](https://app.semanticdiff.com/gh/huggingface/chat-ui/commit/2ef6c831a386a9a03488339cddef1145dc363630)
  - yet-another-react-lightbox 3.17.1 の変更点に「Zoom プラグイン使用中はページ拡大を防ぐ」「タッチパッドの左右スワイプでブラウザが戻る／進むのを防ぐ」がある ❓（検索抜粋） — [socket.dev: YARL 3.17.1 diff](https://socket.dev/npm/package/yet-another-react-lightbox/diff/3.17.1)
- アクセシビリティ: 2本指は WCAG 2.5.1 の対象（1本指の代替が必要）。ページ全体の拡大を止めるとロービジョンの人が困る（eBay は「ゲーム・画像編集・地図のような場合だけ」とする） ❓（検索抜粋） — [eBay: Disabling pinch to zoom（アンチパターン）](https://opensource.ebay.com/evo-web/accessibility/anti-patterns/disabling-pinch-to-zoom)
- 適合（判断）: **good** — 写真の画面には必須。ページ拡大を止めるのは写真の領域だけにし、画面全体では止めない。

#### P09 Pinch to change grid density（ピンチで一覧の密度を変える）
- 英名・別名: pinch to zoom the grid, zoomable grid, pinch-to-change-layout。Windows の「Semantic Zoom」は、ピンチで「細かい一覧 ↔ まとめた一覧（グループ）」を切り替える同系統の名前（Microsoft 固有の用語 ❓（一般知識））。年・月・日の段階を行き来する写真の一覧は、大手の写真アプリで強く知られた形／日本語: ピンチで表示の大きさ（密度）を変える、ピンチで年・月・日を切り替える
- 説明: 一覧でピンチアウト → 写真が大きく少なく、ピンチイン → 小さく多く。段階（3段階など）で切り替え、指の下の写真が画面の同じあたりに残るようにする。
- 定義元: Material の旧ジェスチャー表に「pinch open で畳んだ内容を広げる、pinch closed で畳む」がある ❓（検索抜粋） — [Material 1 Gestures](https://m1.material.io/patterns/gestures.html)。Apple HIG に一覧の密度変更そのものの記述は見つからなかった。
- 慣習: 連続的な拡大ではなく「段階のスナップ」にすることが多い。段階が変わる瞬間に触覚の「カチッ」を付けるのがネイティブアプリの定番（Apple の Selection 触覚に相当） ✅（触覚の種類のみ） — [Apple HIG: Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)
- Web・iOS の注意: P08 と同じく `gesturestart` の抑止と `touch-action` が必要。@use-gesture の資料も「Safari ではネイティブの `gesturestart`／`gesturechange` を止める必要がある場合がある」「Ctrl＋ホイール拡大の端末では `target` オプションを使う」とする ❓（検索抜粋。公式サイトのミラー） — [@use-gesture docs（docsearch ミラー）](https://docsearch.algolia.com/mcp/docs/repo/pmndrs/use-gesture)
- アクセシビリティ: 2本指なので WCAG 2.5.1 の代替が必要。ボタンでの切り替えがあれば満たせる（地図の＋／−の例と同じ考え方） ❓（検索抜粋） — [WCAG 2.2 Understanding 2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures)
- 適合（判断）: **good** — すでに実装済み（ピンチ・Ctrl＋ホイール・ボタン）。ボタンがあるので 2.5.1 の代替もある。画面全体の拡大は止めないよう、抑止は一覧の範囲だけにする。

#### P10 Swipe to page between photos（左右スワイプで前後の写真へ）
- 英名・別名: horizontal paging, swipe to navigate, pager, carousel, filmstrip paging／日本語: 左右スワイプで写真を送る、ページング、カルーセル
- 説明: 写真の画面で横に動かすと隣の写真が指についてくる。半分以上、または速いフリックで次へ。届かなければ戻る。
- 定義元: Material 2 の swipe（ナビゲーション） ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)。ライブラリの標準機能（PhotoSwipe・yet-another-react-lightbox。YARL には `controller.disableSwipeNavigation` がある） ❓（検索抜粋） — [YARL Documentation（ミラー）](https://scriptagc.wasmer.app/https_yet-another-react-lightbox_com/documentation)
- 慣習: 写真と写真の間に少し隙間を置く。拡大中は、写真の端まで動かしてから隣へ移る（パンから送りへの引き継ぎ） ❓（一般知識）。
- Web・iOS の注意: 画面の左端から始めると、Safari／ホーム画面の Web アプリの「戻る」スワイプと競合する（Q3 参照）。CSS の scroll-snap で作ると、iOS で慣性が効かない等の WebKit バグ報告がある（P25）。
- 適合（判断）: **good** — 仕様どおり。PC は ← →。

#### P11 Swipe down to dismiss / Interactive dismissal（下スワイプで閉じる）
- 英名・別名: swipe down to dismiss, pull down to close, drag to dismiss, interactive dismissal（UIKit で使われる言い方 ❓（一般知識））／日本語: 下スワイプで閉じる、下に引いて閉じる
- 説明: 写真を下に引くと、写真が指についてきて小さくなり、背景が薄くなる。離すと一覧の元の位置へ戻る（閉じる）か、元に戻る。
- 定義元: PhotoSwipe v5 の `closeOnVerticalDrag`（既定 true。型の説明では拡大していないときのみ） ❓（検索抜粋） — [PhotoSwipe Options](https://photoswipe.com/options)、[PhotoSwipe 型定義](https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/types/photoswipe.d.ts)。yet-another-react-lightbox の `controller.closeOnPullDown`／`closeOnPullUp`（本体の既定値は未確認、Lite 版は既定 true） ❓（検索抜粋） — [yet-another-react-lightbox-lite](https://www.npmjs.com/package/yet-another-react-lightbox-lite)、[YARL Documentation（ミラー）](https://scriptagc.wasmer.app/https_yet-another-react-lightbox_com/documentation)
- 判定の例: lightGallery 3 の実装は「勢いを見込んだ移動量が画面の高さの 40% を超えたら閉じる」「最低 40px 動いてから判定」 ❓（検索抜粋） — [lightgallery 3.0.0 gestures.d.ts](https://cdn.jsdelivr.net/npm/lightgallery@3.0.0/types/headless/gestures.d.ts)
- アクセシビリティ: 閉じるボタン（‹ や ×）と Esc を必ず置く（ドラッグなので WCAG 2.5.7 の代替が必要）。
- Web・iOS の注意: 下方向の動きは、ページのスクロールやラバーバンドと競合する。写真の画面を固定表示にし、背面のスクロールを止める。ホーム画面の Web アプリで `overflow: hidden` の body が期待どおり動かないという WebKit バグ報告がある ❓（検索抜粋） — [WebKit Bug 259568](https://bugs.webkit.org/show_bug.cgi?id=259568)
- 適合（判断）: **good** — 仕様どおり。ただし C「日付の手帖」は写真の下に日付やメモが続く縦スクロールの画面なので、「写真を下に引く＝閉じる」と「画面を下にスクロールして詳しく見る」の向きが逆になり、ページ最上部でだけ下スワイプで閉じる、など条件を決める必要がある。

#### P12 Pinch to close（ピンチインで閉じる）
- 英名・別名: pinch to close, pinch-to-dismiss／日本語: ピンチインで閉じる
- 説明: 元の大きさの写真をさらにピンチインすると、背景が薄くなり、離すと閉じる。
- 定義元: PhotoSwipe v5 の `pinchToClose`（既定 true。「縮めるにつれて背景が薄くなり、終えると閉じる」） ❓（検索抜粋） — [PhotoSwipe Options](https://photoswipe.com/options)、[PhotoSwipe 型定義](https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/types/photoswipe.d.ts)
- 適合（判断）: **maybe** — 拡大を戻すつもりで閉じてしまう誤操作が起きうる。下スワイプと閉じるボタンがあれば不要。試作で試すなら、しきい値を深めに。

#### P13 Swipe up for details / Bottom sheet（上スワイプで詳細）
- 英名・別名: swipe up for info, pull-up sheet, bottom sheet with detents（段階つきシート）／日本語: 上スワイプで詳細、ボトムシート
- 説明: 写真の画面で上に引くと、日時・場所・メモなどのパネルが下から出る。
- 定義元: 写真アプリで広く使われる形（特定の製品と強く結びつく） ❓（一般知識）。仕様の元の Cinema 案にあった（§5-1・5-2）。
- Web・iOS の注意: 内側のパネルの端でスクロールが外側へ伝わらないよう `overscroll-behavior: contain`（Safari 16 以降） ✅ — [WebKit: Safari 16.0](https://webkit.org/blog/13152/webkit-features-in-safari-16-0/)
- 適合（判断）: **maybe** — 決定済みの C「日付の手帖」では詳細が写真の下に最初から並ぶので、ふつうの縦スクロールで足りる。上スワイプのシートは、暗い全画面の拡大表示（C の検討事項）を作る場合だけ。

#### P14 Shared element transition / Zoom transition（一覧の写真がそのまま拡大して開く）
- 英名・別名: shared element transition, hero transition, container transform（Material の動きの名前 ❓（一般知識））, zoom transition／日本語: 共有要素の遷移、拡大して開く
- 説明: タップした縮小画像が、そのまま写真の画面の位置まで動いて大きくなる。閉じるときは逆に戻る。下スワイプで閉じる操作（P11）と組で使う。
- Web 実装: View Transitions API は Safari 18.0 で同じ文書内、Safari 18.2 で文書をまたぐ遷移（`@view-transition`）に対応 ❓（検索抜粋。18.2 は WebKit の記事） — [WebKit: Safari 18.2](https://webkit.org/blog/16301/webkit-features-in-safari-18-2/)、[Chrome: Cross-document view transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)
- 適合（判断）: **good** — 仕様の「タップした写真がそのまま拡大（約280ms）」に一致。指で途中まで動かす「途中で止められる閉じ方」は View Transitions だけでは作りにくく、自前のアニメーションが必要（推論）。

#### P15 Pan a zoomed photo with edge resistance（拡大した写真を動かす）
- 英名・別名: pan, scroll within zoomed content, rubber-band at edges／日本語: パン、拡大中に動かす
- 説明: 拡大中は1本指で見る位置を動かす。写真の端を越えると抵抗がかかり、離すと戻る。
- 定義元: Material 2 の scroll and pan ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)。YARL Zoom はスワイプでパン、タッチパッドではスクロールとドラッグ ❓（検索抜粋） — [YARL Zoom plugin](https://yet-another-react-lightbox.com/plugins/zoom)
- 適合（判断）: **good** — ライブラリに任せる部分。

#### P16 Tap to toggle chrome / Immersive mode（タップでボタン類を隠す・出す）
- 英名・別名: tap to hide/show controls, chrome toggle, immersive mode, full-screen toggle／日本語: タップで表示を切り替える、没入表示
- 説明: 写真の画面で写真を1回タップすると、上下のボタンや文字が消えて写真だけになる。もう一度で戻る。
- 定義元: PhotoSwipe の `tapAction` 等のオプションでよく設定される ❓（検索抜粋） — [PhotoSwipe: Click and tap actions](https://photoswipe.com/click-and-tap-actions)
- 注意: ダブルタップ拡大と同居すると1回タップに遅れが出る（P02）。
- 適合（判断）: **maybe** — 明るい紙の C の画面では不要。暗い全画面の拡大表示を作るなら good。

#### P17 Drag to select / Slide to select / Paint selection（なぞって複数選択）
- 英名・別名: drag to select, slide to select, swipe to select, paint selection, multi-select by dragging／日本語: なぞって選択、スライドして複数選択
- 説明: 選択モードで、写真の上を指でなぞると、通った写真がまとめて選ばれる（なぞった最初の写真が選択済みなら、まとめて外れる）。画面の上下端に近づくと自動でスクロールする。
- 定義元: UIKit は iOS 13 から、表やコレクションで「2本指のパンで複数選択」を標準で持つ。同じ2本指でなぞると選択を外せる。縦スクロールの一覧では、1本指を横に動かして選択を広げることもできる ❓（検索抜粋） — [Apple: Selecting multiple items with a two-finger pan gesture](https://developer.apple.com/documentation/uikit/selecting-multiple-items-with-a-two-finger-pan-gesture)、[Better Programming: iOS 13 multi-selection gestures](https://medium.com/better-programming/ios-13-multi-selection-gestures-in-tableview-and-collectionview-619d515eef16)。1本指のなぞり選択と端での自動スクロールは、ライブラリ（DragSelectCollectionView など）で作られてきた ❓（検索抜粋） — [CocoaPods: DragSelectCollectionView](https://cocoapods.org/pods/DragSelectCollectionView)
- Web・iOS の注意: Web にこの標準機能はない。縦スクロールと区別するため「選択モード中だけ」「最初の動きが横なら選択、縦ならスクロール」と決める必要がある（推論）。
- アクセシビリティ: ドラッグなので WCAG 2.5.7 の代替（1枚ずつタップで選ぶ）が必要。タップで選べれば満たす。
- 適合（判断）: **maybe** — 「Memory Movie を作る」「アルバムに追加」でまとめて選ぶ場面には便利。ただし誤操作とスクロールとの競合が起きやすい。第一段階は「タップで1枚ずつ＋日の見出しの『この日をすべて選ぶ』」で足り、なぞり選択は後回しが無難。

#### P18 Two-finger gestures（2本指の操作）
- 英名・別名: two-finger pan（複数選択）, two-finger scroll（トラックパッド）, rotate（回転）, two-finger tap／日本語: 2本指で操作
- 説明と定義元: 回転は Apple HIG の標準ジェスチャー ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)。2本指パンの複数選択は iOS 13 の UIKit ❓（検索抜粋） — [Apple: two-finger pan](https://developer.apple.com/documentation/uikit/selecting-multiple-items-with-a-two-finger-pan-gesture)。3本指（取り消し・コピー）はシステム ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- Web・iOS の注意: Web では2本指は Safari のピンチ処理に直結する。検索抜粋では「touch-action を制限しても Safari が複数指でパンする」という WebKit バグ報告への言及もあった（どのバグか特定できず、Gaps） ❓（検索抜粋）。
- 適合（判断）: **poor**（ピンチ以外） — 写真の回転は「見るだけ」のアプリに不要。2本指パンは一覧のピンチ（P09）とぶつかる。

#### P19 Swipe actions on list items（行のスワイプで操作）
- 英名・別名: swipe actions, swipe to reveal, swipe to delete, contextual swipe／日本語: スワイプで操作（削除など）
- 定義元: Material: 行のスワイプは「スクロールと直交する方向」で、しきい値を越えたら確定 ❓（検索抜粋） — [Material 1 Gestures](https://m1.material.io/patterns/gestures.html)。iOS の「スワイプで現れるボタン」は見た目の手がかりがなく、存在を知らないと使えない（研究） ❓（検索抜粋） — [Pong & Malacria: Swipe-revealed hidden widgets in iOS](https://hal.archives-ouvertes.fr/hal-02293836)
- 適合（判断）: **poor** — 見るためのアプリで、隠れた削除操作は不要。ゴミ箱へは確認つきの見えるボタンで。

#### P20 Drag and drop / Reorder（ドラッグ＆ドロップ・並べ替え）
- 英名・別名: drag and drop, long-press-to-drag reorder, pick-up-and-move／日本語: ドラッグ＆ドロップ、長押しして並べ替え
- 定義元: Material 2: 長押ししてからドラッグで並べ替え ❓（検索抜粋） — [Material 2](https://m2.material.io/design/interaction/gestures)
- アクセシビリティ: WCAG 2.5.7 により、並べ替えには「上へ・下へ」ボタンなどドラッグしない代替が必要。キーボードの代替だけでは不十分 ❓（検索抜粋） — [GOV.UK guide to WCAG: 2.5.7](https://alphagov.github.io/guide-to-wcag/sc/2.5.7.html)、[香港政府 ハンドブック 2.5.7](https://www.digitalpolicy.gov.hk/en/our_work/digital_government/digital_inclusion/accessibility/promulgating_resources/handbook/wcag2aa/9_16_dragging_movements.html)
- 適合（判断）: **maybe** — アルバムの手動並べ替え（仕様 S05）と PC の写真追加のドロップに限る。並べ替えには「上へ・下へ」または「先頭へ」の代替ボタンを。

#### P21 Edge swipe back（端からスワイプして戻る）
- 英名・別名: edge swipe back, swipe-back, interactive pop gesture（UIKit ❓（一般知識））, back swipe。Android は「予測型戻る（Predictive back）」 ❓（検索抜粋） — [Android: Predictive back design](https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back)／日本語: 画面の左端からスワイプして戻る、エッジスワイプ
- 説明: 画面の左端から右へスワイプすると前の画面へ戻る。Safari のタブでは前のページ（と右端から進む）。
- 定義元・Web の状況: Q3 の「Safari／PWA との衝突」にまとめた（iOS 12.2 から、ホーム画面の Web アプリでも端からのスワイプで戻る・進むができる、という報告など）。
- 適合（判断）: **good（システムに任せる）／poor（自作）** — 自作のスワイプで戻るは作らない。左端から始まる横の独自ジェスチャーも置かない。見える「‹」ボタンを常に置く。

#### P22 Pull to refresh（プルトゥリフレッシュ／引っ張って更新）
- 英名・別名: pull to refresh, pull-down-to-refresh, swipe to refresh（Android の部品名 ❓（一般知識））／日本語: プルトゥリフレッシュ、引っ張って更新
- 説明: 一番上でさらに下に引くと、くるくるが出て内容を読み直す。
- 定義元・Web の状況: `overscroll-behavior` で Chrome のページ更新の引っ張りを止めたり変えたりできる（Chrome の記事は「iOS でラバーバンドを止める」を Safari の実装待ちの条件つきで書いている。古い記事） ❓（検索抜粋） — [Chrome for Developers: Take control of your scroll](https://developer.chrome.com/blog/overscroll-behavior)。iOS では `overscroll-behavior: none/contain` で Safari の引っ張って更新が止まらないという WebKit バグ（Safari 16 で報告、iOS 18 beta でも再現、2024年7月時点で NEW） ❓（検索抜粋） — [WebKit Bug 275947](https://bugs.webkit.org/show_bug.cgi?id=275947)。ホーム画面の Web アプリでは Safari の引っ張って更新が使えない、という複数のフォーラム報告（公式の記述ではない） ❓（検索抜粋） — [Discourse Meta: iOS PWA pull to refresh](https://meta.discourse.org/t/ios-pwa-app-pull-to-refresh/343262)、[TMS Support: Pull-to-refresh](https://support.tmssoftware.com/t/pull-to-refresh-again/26279)
- 適合（判断）: **poor** — 2人の新着は自動で読み込み、「相手の新着」の1行（仕様 §4-2）で知らせれば足りる。自作すると iOS のラバーバンドと二重になりやすい。どうしても必要なら設定画面やエラー時の「再読み込み」ボタンで。

#### P23 Momentum scrolling / Rubber banding / Scroll chaining（慣性スクロール・ラバーバンド・スクロールの連鎖）
- 英名・別名: momentum (inertial / kinetic) scrolling, rubber banding / overscroll bounce, scroll chaining／日本語: 慣性スクロール、ラバーバンド（バウンス）、スクロールの連鎖
- 説明: 指を離した後も勢いで流れて止まる（慣性）。端を越えると伸びて跳ね返る（ラバーバンド）。内側の領域が端に着くと外側が動き出す（連鎖）。
- 定義元: `overscroll-behavior` は「スクロール領域の端に着いたときに何が起きるか」を決め、連鎖を止められる。Safari 16 で対応 ✅ — [WebKit: Safari 16.0](https://webkit.org/blog/13152/webkit-features-in-safari-16-0/)
- 適合（判断）: **good（ブラウザに任せる）** — 自作しない。ボトムシートや吹き出しの内側には `overscroll-behavior: contain`。慣性の再現は Motion の `dragMomentum`／`dragTransition`（慣性の設定）で足りる ❓（検索抜粋） — [Motion: React drag](https://motion.dev/docs/react-drag)

#### P24 Fast scroll / Scrubber with date bubble（日付つきの高速スクロール）
- 英名・別名: fast scroller, scroll thumb, scrubber, date scrubber, index bar / section index（iOS の表の右端の索引 ❓（一般知識））／日本語: 日付スクロールバー、高速スクロール、スクロールつまみ
- 説明: 画面の右端のつまみをドラッグすると長い一覧を一気に移動でき、ドラッグ中は「2025年3月」のような吹き出しが出る。
- 定義元: Android の ListView にあった fast scroll と section index を RecyclerView に持ち込むライブラリが多数あり、吹き出しの文字は「位置 → ラベル」を返す仕組み（`PopupTextProvider` など）で決める ❓（検索抜粋） — [L4Digital/FastScroll](https://www.github.com/L4Digital/FastScroll)、[zhanghai/AndroidFastScroll（docsearch）](https://docsearch.algolia.com/mcp/docs/repo/zhanghai/androidfastscroll)、[timusus/RecyclerView-FastScroll](https://www.github.com/timusus/RecyclerView-FastScroll)
- アクセシビリティ: つまみのドラッグは WCAG 2.5.7 の対象だが、ふつうのスクロールとつまみの軌道のタップ（その位置へ飛ぶ）が代替になる（推論）。
- 適合（判断）: **good** — 仕様にあり。仮想スクロールと組み合わせるなら、月ごとの件数から長さを先に決める（仕様どおり）。

#### P25 Scroll snapping / Paging（スクロールスナップ）
- 英名・別名: scroll snap, paging, snap points, carousel／日本語: スクロールスナップ、ページ送り
- 説明: スクロールが写真1枚ずつなどの位置でぴたりと止まる。
- Web・iOS の注意: WebKit に「iOS で CSS Scroll Snap が慣性スクロールを無効にする」（Bug 243582、2022）、「`scroll-snap-stop: always` がスムーススクロール時に効かない」（Bug 228686、iOS 15 beta）、「iOS 16.3.1 でもスナップのデモが不安定」（Bug 253195）などの報告がある。2026年時点の状態は確認できなかった ❓（検索抜粋） — [WebKit Bug 243582](https://bugs.webkit.org/show_bug.cgi?id=243582)、[WebKit Bug 228686](https://bugs.webkit.org/show_bug.cgi?id=228686)、[WebKit Bug 253195](https://bugs.webkit.org/show_bug.cgi?id=253195)
- 適合（判断）: **maybe** — 「流れる写真」の横並びや小さなカルーセルなら CSS のスナップで十分。写真の画面の左右送りは、拡大・下スワイプとの組み合わせがあるため、ライブラリ（JS）の送りのほうが安定（推論）。

#### P26 Tap status bar to scroll to top（上端をタップして先頭へ）
- 英名・別名: scroll to top, status bar tap／日本語: ステータスバーをタップして一番上へ
- 説明: iPhone の画面の最上部（時刻のあたり）をタップすると一覧の先頭に戻る。
- Web の注意: Safari では文書全体のスクロールには効くが、内側の `overflow` のスクロール領域には効かないことがある ❓（一般知識。出典未取得）。
- 適合（判断）: **good** — 仮想スクロールでも「文書全体のスクロール」を使っていれば、何もしなくても使える可能性が高い。実機で確認する。

#### P27 Scrub a video（動画のシーク）
- 英名・別名: scrubbing, seek bar / scrubber, timeline scrub／日本語: シーク、シークバー
- 説明: 動画の再生位置のつまみを動かす。軌道のタップでもその位置へ飛ぶ。
- アクセシビリティ: スライダーのドラッグは WCAG 2.5.7 の対象で、軌道のタップなどドラッグしない代替があればよい（推論。2.5.7 の考え方は [W3C Understanding 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements) ❓（検索抜粋））。
- 適合（判断）: **good** — 仕様の「動画: シーク可能（部分取得）」。

#### P28 Shake, three-/four-finger gestures, rotate（システムのジェスチャー）
- 定義元: シェイクで取り消し、3本指で取り消し・コピー、4本指でアプリ切り替え（iPadOS）はシステムのジェスチャー ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- 適合（判断）: **poor** — 使わない・上書きしない。

### Inferences
- 写真アプリで「名前で呼べる」定番は次の組み合わせ: **tap で開く → shared element transition で拡大 → 左右 swipe（paging）で送る → pinch / double tap で拡大 → pan で動かす → swipe down（interactive dismissal）で一覧の元の位置へ戻る**。一覧側は **pinch で密度変更（段階スナップ）→ fast scroller で年月へ飛ぶ → long press で選択モード（＋見える「選択」ボタン）**。
- OUR MEMORY の仕様はほぼこの定番どおりで、足りないのは「各ジェスチャーの見える代替（ボタン）」と「iOS Safari の邪魔（ページ拡大・戻るスワイプ・画像の長押しメニュー）の抑え方」の明文化。
- C「日付の手帖」の写真の画面は縦にスクロールする紙のページなので、Cinema 型の「下スワイプで閉じる」「上スワイプで詳細」と方向がぶつかる。「写真部分を下に引いたら閉じる（ページ最上部のときだけ）」「詳細はふつうのスクロール」と決めるのが自然。
- 適合のまとめ（判断）:

| パターン | 適合 | 一言 |
|---|---|---|
| Tap | good | 基本 |
| Double-tap to zoom | good | 写真の画面だけ |
| One-finger zoom（ダブルタップして上下） | maybe | 隠れ機能 |
| Long press → 選択モード | good（条件つき） | 見える「選択」ボタンも |
| Context menu with preview | poor | 長押しの意味が重なる |
| Swipe / Flick | good | 意味を2つに絞る |
| Drag / Pan | good | 拡大中のパン |
| Pinch to zoom（写真） | good | 抑止は写真の領域だけ |
| Pinch to change grid density | good | 実装済み、ボタンあり |
| Paging swipe | good | 左端から始めない |
| Swipe down to dismiss | good | C の縦スクロールと条件づけ |
| Pinch to close | maybe | 誤って閉じやすい |
| Swipe up for details | maybe | C では不要 |
| Shared element transition | good | View Transitions（Safari 18+） |
| Tap to toggle chrome | maybe | 暗い全画面のときだけ |
| Drag to select | maybe | 後回しでよい |
| Two-finger / rotate | poor | ピンチと競合 |
| Swipe actions on items | poor | 見るためのアプリに不要 |
| Drag and drop / reorder | maybe | アルバムの並べ替えだけ、代替ボタン必須 |
| Edge swipe back | good（システム）/ poor（自作） | 見える戻るボタン |
| Pull to refresh | poor | 自動更新＋新着の1行 |
| Momentum / rubber band | good | ブラウザに任せる |
| Fast scroller（日付） | good | 仕様どおり |
| Scroll snap | maybe | 小さな横並びだけ |
| Status bar tap to top | good | 文書スクロールなら自然に効く（要確認） |
| Video scrub | good | 軌道タップも |
| Shake / 3本指 / 4本指 | poor | システム用 |

### Gaps
- Material 3（m3.material.io）のジェスチャーのページは見つからず、Material の記述は m1・m2（旧版）の検索抜粋のみ。
- Apple HIG の iOS の節に「端からのスワイプ」の記述はなかった（取得した要約では、端のスワイプの例は watchOS のみ）。
- PhotoSwipe・yet-another-react-lightbox の公式サイトは取得できず、オプションの既定値（特に YARL 本体の `closeOnPullDown` の既定値、PhotoSwipe の `doubleTapAction` の既定値）は検索抜粋とミラーのみ。
- 「Semantic Zoom」「interactive dismissal」「interactive pop gesture」「container transform」「status bar tap to top」の正確な定義元は今回取得していない（一般知識として記載）。
- ダブルタップして上下にドラッグする拡大（P03）を、主要な Web の写真ライブラリが標準で持つかは未確認。

---

## フィードバック（触覚・見た目・音）と、iPhone の Web アプリで触覚が使えるか

### Takeaway
iOS の Safari・ホーム画面の Web アプリは、2026年12月時点でも Vibration API（`navigator.vibrate`）に対応していない。唯一の抜け道だった「`<input type="checkbox" switch>` を叩くと Safari 18 以降で1回の触覚が出る」仕組みは、iOS 26.5 から「本物の指のタップ」でしか鳴らなくなったと報告されており、プログラムから鳴らすことはできない。OUR MEMORY では触覚に頼らず、見た目の反応（押した感じ・指についてくる動き・段階が変わるときの小さな動き）で伝えるのが妥当。

### Cited Findings
- Apple の触覚の種類（ネイティブ）: Notification（Success／Warning／Error）、Impact（Light／Medium／Heavy／Rigid／Soft）、Selection（値が変わっていることを示す） ✅ — [Apple HIG: Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)
- HIG の原則: "Use system-provided haptic patterns according to their documented meanings."、"Prefer using haptics to complement other feedback"（触覚の強さ・鋭さをアニメーションに合わせる）、"Avoid overusing haptics."、"Make haptics optional."（切っても楽しめるように） ✅ — [Apple HIG: Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)
- Vibration API: caniuse は iOS Safari を 3.2〜26.5 まで「非対応」とする ❓（検索抜粋） — [caniuse: Navigator API vibrate](https://caniuse.com/mdn-api_navigator_vibrate)、[caniuse: Vibration API](https://caniuse.com/vibration)。W3C の実装報告でも iOS/iPadOS の WebKit は未実装 ❓（検索抜粋） — [W3C Vibration API implementation report](https://w3c.github.io/vibration/reports/implementation.html)。「iOS Safari で動いた」という MDN の互換データへの報告が1件あるが、Safari の版が書かれておらず caniuse と矛盾する（裏付けなし） ❓（検索抜粋） — [mdn/browser-compat-data issue 29166](https://github.com/mdn/browser-compat-data/issues/29166)
- Safari 18（iOS 18）: "WebKit for Safari on iOS 18 adds haptic feedback for `<input type=checkbox switch>`." "now when a user taps a switch control on iPhone, a single tap is felt" ✅ — [WebKit: Safari 18.0](https://webkit.org/blog/15865/webkit-features-in-safari-18-0/)
- `switch` 属性は標準外（Ionic の issue） ❓（検索抜粋） — [ionic-framework issue 29942](https://github.com/ionic-team/ionic-framework/issues/29942)。`switch` コントロール自体は Safari 17.4 で入ったとする説明がある（触覚は 18 から） ❓（検索抜粋） — [iOS Haptics Tester](https://rapidtoolset.com/en/tool/ios-haptics-tester)
- 抜け道: 見えない switch のチェックを付けたり外したりして触覚を鳴らすライブラリ（browser-haptic、web-haptics など）が出た。Maximiliano Firtman も「Vibration API なしの iOS の Web の触覚。見えない switch を切り替えるハック」と紹介 ❓（検索抜粋） — [Maximiliano Firtman（X）](https://x.com/firt/status/2028807962295230776)、[KemalEmirhan/browser-haptic](https://github.com/KemalEmirhan/browser-haptic)
- iOS 26.5 の変更: WebKit の変更（bug 309082、コミット fc1ef83）で、プログラムからの `label.click()` は「信頼されないクリック」として switch に届き、触覚が出なくなった、と開発者の PR が説明 ❓（検索抜粋） — [mxerf/tappt PR 5](https://github.com/mxerf/tappt/pull/5)、[tracknstick.com PR 189](https://github.com/jayvicsanantonio/tracknstick.com/pull/189)
- 26.5 以降の回避: 透明な label（中に見えない switch）をボタンの上に重ね、ユーザー自身のタップで switch を切り替える方式に各ライブラリが移った（ios-haptics 3.x、2026年9〜10月） ❓（検索抜粋） — [Muna0001/oh-a-twill PR 9](https://github.com/Muna0001/oh-a-twill/pull/9)、[m1ckc3s/project-fathom](https://github.com/m1ckc3s/project-fathom)
- 26.5 以降の制限: 複数回の振動パターンは1回に落ちる。iOS には強さの調整がなく、どのプリセットも同じ感触 ❓（検索抜粋） — [tappt PR 5](https://github.com/mxerf/tappt/pull/5)、[browser-haptic](https://github.com/KemalEmirhan/browser-haptic)
- 反対の報告: Flarum の issue は「プログラムでの回避策は知られておらず、iOS の経路は 26.5 から事実上使えない」とする（重ねる方式が出る前の報告の可能性） ❓（検索抜粋） — [flarum/framework issue 4694](https://github.com/flarum/framework/issues/4694)
- Android: Chrome などは Vibration API を持つ（「限定的な対応」と分類） ❓（検索抜粋） — [web-features explorer: vibration](https://web-platform-dx.github.io/web-features-explorer/features/vibration)
- これらはどれも Apple の公式文書ではなく、開発者の報告・ライブラリの説明。26.5 の挙動は実機で確かめるべき、と検索結果自体も注意している ❓（検索抜粋） — [DEV Community: Web Vibration API on Android and iPhone](https://dev.to/wingo-ui/web-vibration-api-haptic-feedback-on-android-and-iphone-32bk)

### Inferences
- iPhone の Web で「ネイティブのような触覚」を作ることは、2026年12月時点で**頼れる方法がない**。重ねる方式は「指がその透明な label に触れたときだけ1回鳴る」ので、ピンチで密度の段階が変わった瞬間・下スワイプで閉じるしきい値を越えた瞬間など、**ジェスチャーの途中で鳴らすことはできない**。ちょうど触覚が欲しい場面で使えない。
- さらに、見えない switch を画面に重ねると、VoiceOver が「スイッチ」として読む・タップの当たり判定が変わる・Apple が再び塞ぐ、といった危険がある（推論）。**勧めない**。
- 代わりの見た目のフィードバック（すべて CSS／Motion で作れる）:
  - 押したとき: 少し縮む（scale 0.97 前後）・少し暗くなる（`:active`）。
  - 指についてくる: 下スワイプで写真が小さくなり背景が薄くなる、左右送りで隣の写真が見える。
  - しきい値を越えた: 越えた瞬間に写真がわずかに「吸い付く」、背景の透明度が段階的に変わる。
  - 密度の段階が変わった: 段階名（「日ごと」「月ごと」）を一瞬表示する。
  - 動きを減らす設定（`prefers-reduced-motion`）のときは、移動・拡大の動きを短いフェードに置き換える。
- 音は、静かで落ち着いた雰囲気（WARM & ELEGANT・派手な動きを使わない）の方針と合わない。使わないのが妥当（推論）。
- Android だけで `navigator.vibrate` を使うのは技術的にはできるが、iPhone と体験が分かれる。使うなら「設定でオン」の小さなおまけにとどめる（HIG の "Make haptics optional." と同じ考え方）。

### Gaps
- Apple・WebKit による、iOS 26.5 の switch の触覚の変更についての公式の記述は見つからなかった（WebKit のバグ番号は開発者の PR の記述のみ）。
- haptics-web.vercel.app（26.5 以降も動くとする説明）は取得できなかった。
- Chrome for Android で `navigator.vibrate` にユーザー操作が必要かなどの条件は、今回確認していない。
- iOS の Web Audio が消音スイッチで鳴らなくなるかなど、音のフィードバックの条件は調べていない。

---

## Web での実装（Pointer Events・touch-action・overscroll-behavior・gesture イベント・visualViewport・Safari／PWA との衝突・scroll-snap・ライブラリ）

### Takeaway
iPhone の Safari でも、Pointer Events（Safari 13〜）、`touch-action`（iOS 13〜すべての値）、`overscroll-behavior`（Safari 16〜）、View Transitions（Safari 18.0〜、文書をまたぐのは 18.2〜）が使えるので、写真ビューアの基本は作れる。注意点は、(1) ページのピンチ拡大は viewport の指定では止まらず、Safari 固有の `gesturestart` を止める必要があること、(2) Safari のタブでもホーム画面の Web アプリでも、左端からのスワイプで「戻る」が動き、Web からは止められないこと、(3) ホーム画面の Web アプリには引っ張って更新がないこと、(4) iOS 26 からは、ホーム画面に追加したサイトはすべて既定で Web アプリとして開くこと、(5) 長押し・セーフエリア・scroll-snap に版ごとのバグ報告が多いこと。

### Cited Findings

#### Pointer Events・touch-action・タップの遅れ
- Safari 13 で Pointer Events と Visual Viewport API に対応。マウス・トラックパッド・タッチ・Apple Pencil を同じ形で扱える。Safari 13.1 では「マウスやトラックパッドはタッチイベントを出さないので、タッチイベントに頼らない」よう案内 ❓（検索抜粋） — [WebKit: New WebKit Features in Safari 13](https://webkit.org/blog/9674/new-webkit-features-in-safari-13/)、[WebKit: Safari 13.1](https://webkit.org/blog/10247/new-webkit-features-in-safari-13-1)
- `touch-action`: caniuse は iOS Safari を「9.3〜12.5 は一部対応（`auto` と `manipulation` のみ）、13 以降は対応」とする。`manipulation` は 9.3 から ❓（検索抜粋） — [caniuse: CSS touch-action](https://caniuse.com/css-touch-action)、[caniuse: touch-action: manipulation](https://caniuse.com/mdn-css_properties_touch-action_manipulation)。`pinch-zoom` の値の iOS 対応は確認できなかった — [caniuse: touch-action: pinch-zoom](https://caniuse.com/mdn-css_properties_touch-action_pinch-zoom)
- 古い記事（CSS-Tricks）は「Safari は touch-action 非対応」と書いているが、上の caniuse と矛盾する古い情報 ❓（検索抜粋） — [CSS-Tricks: touch-action](https://css-tricks.com/almanac/properties/t/touch-action)
- `touch-action: manipulation` の要素では `pointercancel` が出ないという WebKit のバグ報告がある、と検索結果の要約が述べた（バグ番号は特定できず、Gaps） ❓（検索抜粋） — [caniuse: touch-action: manipulation](https://caniuse.com/mdn-css_properties_touch-action_manipulation)
- タップの約350ms の遅れと、`width=device-width`・`touch-action: manipulation` での解消（2015年、古い情報） ✅ — [WebKit: More Responsive Tapping on iOS](https://webkit.org/blog/5610/more-responsive-tapping-on-iOS/)
- @use-gesture の資料: スクロールを止めるには `preventDefault()` より CSS（縦だけなら `touch-action: pan-y`、すべて自前なら `none`）を勧める ❓（検索抜粋） — [@use-gesture docs（docsearch ミラー）](https://docsearch.algolia.com/mcp/docs/repo/pmndrs/use-gesture)

#### ページの拡大を止めて、写真だけを拡大する
- iOS 10 以降、`user-scalable=no` などはユーザーのピンチ拡大に効かない ❓（検索抜粋） — [MESHRIK issue 211](https://github.com/Bjorkan/MESHRIK/issues/211)
- Safari 固有の `gesturestart`／`gesturechange` で `preventDefault()`（Apple の旧資料、アーカイブ） ❓（検索抜粋） — [Apple: Safari Web Content Guide – Handling Events](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/HandlingEvents/HandlingEvents.html)
- @use-gesture: Safari のピンチでは `gesturestart`／`gesturechange` を止める必要がある場合がある。Ctrl＋ホイールの拡大も `target` オプションで ❓（検索抜粋） — [@use-gesture docs（docsearch ミラー）](https://docsearch.algolia.com/mcp/docs/repo/pmndrs/use-gesture)
- MDN: `touch-action: none` はブラウザの拡大機能を妨げることがあり、アクセシビリティ上の問題 ❓（検索抜粋） — [MDN: touch-action](https://developer.mozilla.org/Web/CSS/touch-action)

#### overscroll-behavior と引っ張って更新
- `overscroll-behavior` は Safari 16 で対応。「スクロール領域の端に着いたときに何が起きるか」を決め、連鎖を止める ✅ — [WebKit: Safari 16.0](https://webkit.org/blog/13152/webkit-features-in-safari-16-0/)
- iOS で `overscroll-behavior` が Safari の引っ張って更新を止めない（WebKit Bug 275947、2024年7月時点で NEW）。ホーム画面の Web アプリでは引っ張って更新自体がない、とフォーラムで報告 ❓（検索抜粋） — [WebKit Bug 275947](https://bugs.webkit.org/show_bug.cgi?id=275947)、[Discourse Meta](https://meta.discourse.org/t/ios-pwa-app-pull-to-refresh/343262)

#### Safari／ホーム画面の Web アプリの「戻る」スワイプとの衝突
- iOS 11.3 当時、ホーム画面に追加した Web アプリでは戻る・進むのスワイプが効かなかった（古い情報） ❓（検索抜粋） — [Apple Developer Forums: No back gesture on PWA iOS 11.3](https://developer.apple.com/forums/thread/99579)
- iOS 12.2 で、PWA とアプリ内ブラウザに「端からのスワイプで戻る・進む」が入った（Firtman） ❓（検索抜粋） — [Maximiliano Firtman: What's new on iOS 12.2 for PWAs](https://medium.com/@firt/whats-new-on-ios-12-2-for-progressive-web-apps-75c348f8e945)
- ネイティブアプリと違い、画面の一番左の端からでないと効かない（フォーラムの観察） ❓（検索抜粋） — [Discourse Meta: Back button in iOS PWA](https://meta.discourse.org/t/back-button-in-ios-pwa/93909?page=4)
- 前の履歴があるときだけ戻れる。直接開いた画面では JS の代わりの戻る操作が必要、という報告 ❓（検索抜粋） — [TrentiStefano/Alfred issue 122](https://github.com/TrentiStefano/Alfred/issues/122)
- ホーム画面の Web アプリでは、このスワイプを（ネイティブの WKWebView のように）止める方法がない。`history.replaceState()` で履歴を作らなければスワイプは起きないが、独自の画面遷移と相性が悪い（2022年の W3C の議論） ❓（検索抜粋） — [W3C public-webapps-github（2022-06）](https://lists.w3.org/Archives/Public/public-webapps-github/2022Jun/0288.html)、[w3c/pointerevents issue 358](https://github.com/w3c/pointerevents/issues/358)。2025年のコメントに「端の近くのタッチでスワイプを取り消す」JS の方法が出ているが、効果は未確認 ❓（検索抜粋） — [W3C public-webapps-github（2025-05）](https://lists.w3.org/Archives/Public/public-webapps-github/2025May/0270.html)
- 矛盾: 検索結果の要約の一つは「ホーム画面の Web アプリにはシステムの戻るスワイプがない」としたが、同じ要約が引く報告は「履歴があれば効く」という内容で、上の iOS 12.2 の情報とも合わない。**「履歴があるときに、画面の左端から効く」**が最も確からしいが、iOS 26 の実機で確かめる必要がある。
- WCAG 2.5.1 は、ブラウザが持つ戻る・進むの横スワイプなど、利用者側の仕組みのジェスチャーを対象外とする ❓（検索抜粋） — [WCAG 2.1 Understanding 2.5.1](https://www.w3.org/WAI/WCAG21/Understanding/pointer-gestures)

#### iOS 26 のホーム画面の Web アプリ・セーフエリア
- iOS 26／iPadOS 26 から、ホーム画面に追加したサイトは、既定ですべて Web アプリとして開く（追加時に「Web アプリとして開く」を切れば従来のブックマーク） ✅ — [WebKit: Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)。同旨の報道 ❓（検索抜粋） — [heise online](https://heise.de/-10749652)
- ホーム画面の Web アプリでは画面の端まで描かれるので、下のボタン類はホームインジケーターにかからないよう `env(safe-area-inset-bottom)` で余白を取る ❓（検索抜粋） — [Progressier: iOS safe area simulator](https://progressier.com/ios-safe-area-simulator)
- セーフエリアのバグ報告: ホーム画面の Web アプリで `safe-area-inset-bottom` が 0 になる（2022）、iOS 26.0→26.1 で上の余白が 0 になった、`100vh`・`100dvh`・`svh` が下の帯を除けない、キーボード表示中に更新されない ❓（検索抜粋） — [WebKit Bug 236445](https://bugs.webkit.org/show_bug.cgi?id=236445)、[WebKit Bug 301994](https://bugs.webkit.org/show_bug.cgi?id=301994)、[WebKit Bug 292603](https://bugs.webkit.org/show_bug.cgi?id=292603)、[WebKit Bug 254868](https://www2.webkit.org/show_bug.cgi?id=254868)
- 画面下端のスワイプ（ホームへ戻る）とページのジェスチャーの関係について、権威ある資料は見つからなかった（Gaps）。

#### 長押し・コンテキストメニュー
- iOS Safari は `contextmenu` を出さない。`-webkit-touch-callout: none` は標準外で、iOS 26.1 で効かないという報告 ❓（検索抜粋） — [WebKit Bug 213953](https://bugs.webkit.org/show_bug.cgi?id=213953)、[Apple Developer Forums 808606](https://developer.apple.com/forums/thread/808606)

#### scroll-snap の安定性
- iOS で scroll-snap が慣性を無効にする（2022）、`scroll-snap-stop: always` の不具合（iOS 15 beta）、iOS 16.3.1 でも不安定、iOS 16.5 で一部改善、という WebKit の報告。2026年の状態は不明 ❓（検索抜粋） — [WebKit Bug 243582](https://bugs.webkit.org/show_bug.cgi?id=243582)、[WebKit Bug 228686](https://bugs.webkit.org/show_bug.cgi?id=228686)、[WebKit Bug 253195](https://bugs.webkit.org/show_bug.cgi?id=253195)、[WebKit Bug 253056](https://bugs.webkit.org/show_bug.cgi?id=253056)

#### Safari 26.0 で関係しそうな変更
- スクロール連動アニメーション（scroll-driven animations）、アンカー位置指定に対応。ジェスチャーやマウスでの選択中に自動スクロールで選択が更新されない不具合を修正 ✅ — [WebKit: Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/)
- 同記事には scroll-snap・タッチ・Pointer Events・触覚・overscroll・セーフエリアの新しい記述はなかった ✅ — 同上

#### ライブラリ
- **@use-gesture/react**: drag・pinch・wheel などのフック。Safari のピンチの注意（上記）、CSS の `touch-action` を勧める ❓（検索抜粋） — [@use-gesture docs（docsearch ミラー）](https://docsearch.algolia.com/mcp/docs/repo/pmndrs/use-gesture)
- **Motion（旧 Framer Motion）**: `drag`、`dragMomentum`（既定で慣性あり）、`dragConstraints`、`dragElastic`（0〜1）、`dragDirectionLock`、`dragTransition`（慣性の設定）。React 以外向けの `drag()` もある ❓（検索抜粋） — [Motion: React drag](https://motion.dev/docs/react-drag)、[Motion: drag()](https://motion.dev/docs/drag)。ピンチの資料ページ（motion.dev/docs/pinch）の存在は検索結果で見えたが中身は未確認 — [Motion: pinch](https://motion.dev/docs/pinch)
- **PhotoSwipe v5**: `pinchToClose`（既定 true）、`closeOnVerticalDrag`（既定 true）、`doubleTapAction`（既定 `'zoom'`）。ピンチで閉じるときは背景が徐々に薄くなる ❓（検索抜粋） — [PhotoSwipe Options](https://photoswipe.com/options)、[PhotoSwipe 型定義](https://cdn.jsdelivr.net/npm/photoswipe@5.4.4/dist/types/photoswipe.d.ts)
- **yet-another-react-lightbox**: Zoom プラグイン（ピンチ・ダブルタップ・スワイプでパン、タッチパッドのスクロールとドラッグ、`scrollToZoom`、`minZoom`）。`controller.closeOnPullDown`／`closeOnPullUp`／`closeOnBackdropClick`／`disableSwipeNavigation`。3.17.1 でページ拡大とタッチパッドでの戻る・進むを防ぐ修正 ❓（検索抜粋） — [YARL Zoom plugin](https://yet-another-react-lightbox.com/plugins/zoom)、[YARL Documentation（ミラー）](https://scriptagc.wasmer.app/https_yet-another-react-lightbox_com/documentation)、[socket.dev: 3.17.1 diff](https://socket.dev/npm/package/yet-another-react-lightbox/diff/3.17.1)
- **lightGallery 3**: 下スワイプで閉じる判定に「勢いを見込んだ移動量が画面の高さの 40%」「最低 40px」 ❓（検索抜粋） — [lightgallery 3.0.0 gestures.d.ts](https://cdn.jsdelivr.net/npm/lightgallery@3.0.0/types/headless/gestures.d.ts)

### Inferences
- **推奨の土台（推論）**: ジェスチャーは Pointer Events で統一し（タッチイベントに頼らない）、各領域に `touch-action` を宣言する。
  - 一覧（タイムライン）: `touch-action: pan-y`（縦スクロールだけブラウザ、ピンチは自前）＋ Safari 用に一覧の範囲で `gesturestart`／`gesturechange` を止める。PC は `wheel` の `ctrlKey`（`{ passive: false }` で登録）。
  - 写真の画面の写真部分: `touch-action: none`（すべて自前、またはライブラリ任せ）。
  - それ以外（設定画面など）: 何も止めない（ページ拡大を残す）。
- **iOS のページ拡大との両立**: 画面全体で拡大を止めると、文字を拡大したい人が困る。止めるのは「一覧」と「写真」の範囲だけにする。`visualViewport.scale` が 1 でない（ページが拡大されている）ときは、アプリ側のピンチを動かさない、という守り方もできる（Visual Viewport API は Safari 13〜）。
- **戻るスワイプとの共存**: 左右送り・なぞり選択・一覧のピンチは、画面の左端（数十 px）から始まった動きを無視する。写真の画面を開くときは `history.pushState` で履歴を1つ積み、端からのスワイプ（システム）で戻ったら写真の画面を閉じる、という形にすると、システムのジェスチャーと意味がそろう（推論。iOS 26 の実機で要確認）。
- **ライブラリの選び方**: 写真の画面は、ピンチ・パン・ダブルタップ・下スワイプ・左右送りの組み合わせが難しいので、自作より PhotoSwipe v5 か yet-another-react-lightbox（React 19 対応は別途確認）を土台にするのが安全。ただし C「日付の手帖」の明るい紙の画面は既製の暗いライトボックスと形が違うので、「紙の画面（ふつうのページ）」＋「写真をタップしたときだけ開く拡大用の全画面（ライブラリ）」の2段にすると、ライブラリの強みを使いやすい。
- 一覧のピンチ（すでに実装済み）は @use-gesture か自作の Pointer Events のままでよい。Motion は「下スワイプで閉じる」「共有要素の動き」の見た目づくりに向く。
- `scroll-snap` は小さな横並び（流れる写真など）に限り、写真の画面の左右送りには使わない。
- ホーム画面の Web アプリでの確認項目: 端からのスワイプで戻る、引っ張って更新がないこと、セーフエリア（上・下）、長押しの画像メニューが出ないこと、ページ拡大が一覧と写真の範囲でだけ止まること、を iOS 26.x の実機で確認する。

### Gaps
- iOS 13 の Pointer Events 導入時の不具合（ポインターキャプチャなど）の報告が WebKit Bugzilla にあると検索結果の要約が述べたが、どのバグかを特定できず、今も残るかも不明。
- `touch-action: pinch-zoom` の iOS Safari での対応、および `touch-action` を制限しても Safari が複数指でパンするという WebKit バグの特定（検索抜粋では番号不明）。
- iOS Safari が `document` などへの `touchstart`／`touchmove` を既定で passive にするかどうか（Chrome には同様の介入がある）は、今回の資料で確認できなかった。MDN にも届かなかった。
- iOS 26 でのホーム画面の Web アプリの戻るスワイプの挙動を、2026年の一次資料で確認できなかった（最新の根拠は 2025年のコメント）。
- 画面下端（ホームインジケーター）のスワイプと、ページ内の下端付近のジェスチャーの関係について、権威ある資料は見つからなかった。
- scroll-snap の WebKit バグが 2026年時点で直っているか不明。
- macOS Safari のトラックパッドのピンチが `gesture*` イベントと `ctrlKey` 付きの `wheel` のどちらで届くか、ブラウザごとの正確な違いは確認できなかった。

---

## アクセシビリティと発見しやすさ（WCAG 2.5.1・2.5.7、VoiceOver、PC のキーボード、隠れたジェスチャー）

### Takeaway
WCAG 2.2 では、2本指（ピンチ）やなぞる動き（2.5.1、レベル A）と、ドラッグ（2.5.7、レベル AA、2.2 で追加）について、**ボタンなど1本指・1回押すだけの代わりの方法**を必ず用意する必要がある。キーボードの代替だけでは満たさない。Web には VoiceOver の「カスタムアクション」に当たる確立した仕組みがまだない（`aria-actions` は ARIA 1.3 の提案段階で、Safari はフラグの後ろ）ので、すべての操作を見えるボタンとして置くのが確実。見えないジェスチャーは知らない人には存在しないのと同じなので、近道として使い、主な道はボタンにする。

### Cited Findings
- WCAG 2.5.1 Pointer Gestures（レベル A）: 複数の指（multipoint）や経路（path-based）のジェスチャーで動く機能は、本質的に必要な場合を除き、1本指で経路のない操作でも使えなければならない。例: ピンチで拡大できる地図に＋／−ボタン ❓（検索抜粋） — [WCAG 2.2 Understanding: Pointer Gestures](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures)
- 2.5.1: キーボードの操作など、ポインター以外の方法での代替は、この基準を満たすのに十分ではない ❓（検索抜粋） — [WCAG 2.1 Understanding: Pointer Gestures](https://www.w3.org/WAI/WCAG21/Understanding/pointer-gestures)
- 2.5.1 の対象は作者が作ったジェスチャーで、OS・ブラウザ・支援技術のジェスチャー（ブラウザの戻る・進むの横スワイプなど）は対象外 ❓（検索抜粋） — 同上
- WCAG 2.5.7 Dragging Movements（レベル AA、WCAG 2.2 で追加）: ドラッグで行う機能に、ドラッグしない1本指の代替があれば満たす。代替そのものがドラッグであってはならない。ブラウザ・OS が提供するドラッグや本質的に必要なドラッグは除外 ❓（検索抜粋） — [WCAG 2.2 Understanding: Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)、[GOV.UK guide to WCAG 2.5.7](https://alphagov.github.io/guide-to-wcag/sc/2.5.7.html)
- 2.5.7 の例: 並べ替えの各項目に「上へ・下へ」の矢印を付ける。キーボードの代替は 2.5.7 を満たす方法にならない（ポインターでの代替が必要） ❓（検索抜粋） — [GOV.UK guide to WCAG 2.5.7](https://alphagov.github.io/guide-to-wcag/sc/2.5.7.html)、[香港政府 ハンドブック](https://www.digitalpolicy.gov.hk/en/our_work/digital_government/digital_inclusion/accessibility/promulgating_resources/handbook/wcag2aa/9_16_dragging_movements.html)
- 2.5.7 は 2.5.1 と分担（ジェスチャーは 2.5.1、ドラッグは 2.5.7） ❓（検索抜粋） — [WCAG 2.2 Understanding: Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)
- Apple HIG: "Give people more than one way to interact with your app."（声・キーボード・スイッチコントロールなどを使う人がいる。特定のジェスチャーを使えると決めつけない） ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)
- Apple HIG: コンテキストメニューの項目は本体の画面にも置く ✅ — [Apple HIG: Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus)
- SAP Fiori のガイドは、ナビゲーションや破壊的な操作をピンチに結び付けないこと、拡大にキーボードやボタンの代替を置くことを勧める ❓（検索抜粋） — [SAP Fiori: Gestures](https://www.sap.com/design-system/fiori-design-web/v1-142/foundations/interaction/gestures)
- `aria-actions`: 要素に関係する副次の操作（タブの閉じる、メールの削除など）を、id のリストで支援技術に伝える提案。2026年8月時点で WAI-ARIA 1.3 への採用が提案されている段階。Firefox は出荷済み、Chrome 151 が Windows・macOS・Linux で対応、Safari はフラグの後ろ、という報告。macOS の VoiceOver では「アクションのメニューがある」と読まれた。クリックやキーボードの動作は自動では付かない ❓（検索抜粋） — [azukiazusa.dev: aria-actions 属性](https://azukiazusa.dev/blog/aria-actions-attribute)、[提案（gist）](https://gist.github.com/smhigley/8dbe67f834cc472e3a14bf6b289e6f0c)、[Chromium: Intent to Ship aria-actions](https://groups.google.com/a/chromium.org/g/blink-dev/c/DNE6dB1AS0Y)
- 発見しやすさ: NN/g は、文脈によるスワイプの問題として「どこでスワイプできるかの手がかり（シグニファイア）がない」「同じアプリの中で意味がばらつく」「iOS の戻るスワイプと競合する」を挙げ、使いすぎないよう勧める ❓（検索抜粋） — [NN/g: Contextual Swipe](https://www.nngroup.com/articles/contextual-swipe/)
- iOS のスワイプで現れる部品は見た目の手がかりがなく、存在を知らないと使えない（研究） ❓（検索抜粋） — [Pong & Malacria（HAL）](https://hal.archives-ouvertes.fr/hal-02293836)。ボタンに見た目の手がかりを付けると、ダブルタップなどの操作に気づきやすくなり、考える負担も減った（博士論文） ❓（検索抜粋） — [Pong 2020 博士論文（リール大学）](https://pepite-depot.univ-lille.fr/LIBRE/EDSPI/2020/50376-2020-Pong.pdf)
- 実務の記事: 知らないジェスチャーは試されないので、オンボーディングや手順の案内で教える。決まった正解はない ❓（検索抜粋） — [UX Planet: How to communicate hidden gestures](https://uxplanet.org/how-to-communicate-hidden-gestures-in-mobile-app-e55397f4006b)
- Material には「ジェスチャーの教え方（Gesture education）」の旧ガイドがある（中身は未取得） — [Material 1: Gesture education](https://m1.material.io/growth-communications/gesture-education.html)
- Apple HIG: ジェスチャーが使えないときはそれと分かるようにする（でないと固まったと思われる） ✅ — [Apple HIG: Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures)

### Inferences
- **OUR MEMORY のジェスチャーと、必要な見える代替（推論）**:

| ジェスチャー | WCAG | 見える代替（スマホ） | PC のキーボード・マウス |
|---|---|---|---|
| 一覧のピンチで密度変更 | 2.5.1 | 密度のボタン（実装済み） | Ctrl＋ホイール、ボタン、`+`/`-` キーも候補 |
| 写真のピンチ拡大 | 2.5.1 | ダブルタップ、＋／−または「拡大」ボタン | ホイール／Ctrl＋ホイール、`+`/`-`/`0` |
| 写真のパン（拡大中） | 2.5.7 | 拡大の中心はダブルタップの位置で決まる。動かすボタンは任意 | 矢印キー（拡大中）、マウスのドラッグ |
| 左右スワイプで前後の写真 | 2.5.7（ドラッグ） | 左右の「‹ ›」ボタン（見えるもの） | ← → |
| 下スワイプで閉じる | 2.5.7 | 閉じるボタン（‹ や ×） | Esc |
| 長押しで選択モード | （時間のかかる1点の操作。2.5.1・2.5.7 の対象外と考えられる） | 「選択」ボタン | 選択ボタン、Shift＋クリックでの範囲選択も候補 |
| なぞって複数選択（作る場合） | 2.5.7 | 1枚ずつタップ、「この日をすべて選ぶ」 | Shift／Ctrl＋クリック |
| 日付スクロールバーのドラッグ | 2.5.7 | ふつうのスクロール、軌道のタップ、年月の一覧（検索 S11） | PageUp/PageDown、Home/End |
| アルバムの並べ替え（長押しで移動） | 2.5.7 | 「上へ・下へ」ボタン | 同じボタン |

- **VoiceOver**: 写真1枚ごとに「お気に入り」「選択」などのカスタムアクションを付ける方法は、Web ではまだ頼れない（`aria-actions` は Safari でフラグの後ろ）。写真の画面のボタン類を、VoiceOver で順に辿れる普通のボタンとして置くのが確実。左右送りは、写真の画面の「次へ」「前へ」ボタンで行える。
- **発見しやすさ**: 2人だけのアプリなので、長いオンボーディングより、(1) 最初に写真の画面を開いたとき、隣の写真が少しのぞく・小さく動いて戻る程度の控えめな動きのヒントを1回だけ出す、(2) 一覧の密度ボタンを見える場所に置き、ピンチは近道として気づかれればよいものにする、(3) 設定の「使い方」に、ジェスチャーと日本語・タイ語の名前（例: 「ピンチ（2本指で広げる・つまむ）」）の一覧を置く、が釣り合う。どれも派手な動きは避ける方針と合う。
- **隠れたジェスチャーの危険**: どの操作もジェスチャー「だけ」にしない。特に「ゴミ箱へ」のような取り返しにくい操作は、絶対にジェスチャー（スワイプやピンチ）に結び付けない（SAP・Apple HIG の考え方と一致）。

### Gaps
- w3.org に届かなかったため、WCAG 2.5.1・2.5.7 の Understanding の本文（十分な達成方法の一覧、長押しの扱い）は検索抜粋でしか確認していない。長押しが 2.5.1 の対象外という判断は推論。
- iOS の VoiceOver が Web のカスタムジェスチャー（ピンチ・スワイプ）をどう扱うか（VoiceOver 中はシングルタップ等が置き換わる）を、一次資料で確認していない。
- Material のジェスチャー教育ガイドと、NN/g のジェスチャーの発見しやすさの記事の本文は取得していない。
- 日本語・タイ語の利用者に向けた、ジェスチャー名の表記の慣習（タイ語の呼び方など）は今回の範囲外で調べていない。
