> kobadesign の引き出し。元の資料: MEMORY-EVE `docs/reports/UI UX デザイン知識の引き出し.md`（2026-12-10 作成・足した日 2026-12-10、✏️ 2026-12-12 紙吹雪の設定を ✅ に。部品・道具 17 個は `toolbox/`）。中で出てくる `docs/research_notes/...` のノートは、このスキルでは `references/notes/` にあります。

# 「なぜ使いやすいか」を3つのアプリの引き出しにする

調査日: 2026-12-10 ／ 対象: OUR MEMORY・KR EDGE・タイスタ ／ 元にした調査ノート: `docs/research_notes/UI UX デザイン知識の引き出し/` の7つと、前の調査 `docs/research_notes/UIの配置と動きのパターン/`

使いやすいと言われるアプリに共通していたのは、見た目の新しさではなく、「押したらすぐ反応する」「同じ所をもう一度押せば取り消せる」「数で競わせない」「休んでも罰しない」といった**操作の約束**でした。時間の目安ははっきりしています。押した見た目は 0.1 秒以内、押してから次の画面が描かれるまでは 0.2 秒以内が「良い」とされます（✅ [web.dev: INP](https://web.dev/articles/inp)）。通信の結果は待たずに先に見せ、失敗したときだけ近くで知らせるのが基本です。動きは「何のための動きか」と「1日に何回使うか」で選びます。何百回も使う操作は動かさず、まれな場面だけを楽しくします。iPhone らしい画面の動きは `cubic-bezier(0.32,0.72,0,1)` という曲線と 0.4〜0.54 秒ほどの長さで表せ、OUR MEMORY の「派手な動きは使わない」とも両立します。アプリごとにいちばん効く引き出しは、OUR MEMORY が「数を出さない小さな反応」と「iPhone のホーム画面版のくせへの備え」、KR EDGE が「速さと、いつもの自分との比較」、タイスタが「その場の正誤と、休んでも切れない続ける仕組み」だと考えます（判断）。どれも決まりではなく選べる案で、最終的な形はお客様と相談して決めます。

> **この報告の読み方**
> ✅ は、ページや出典を実際に読んで確かめたことです。❓ は、検索の抜粋で見ただけで、本文までは確かめていないことです。（判断）は、調べた事実をもとにした私の考えです。
> 書いてある案はすべて「引き出し（選べる案）」です。決まりではありません。使うか使わないかは、お客様と相談して決めます。
> OUR MEMORY について、前の報告「UIの配置と動きのパターン」（2026-12-10 のご決定より前に書いたもの）と違うところは、2026-12-10 のご決定（見た目は案3、タブは5つ、右下の黒い ＋、思い出は正方形の3列）に合わせました。
> 英語のパターン名は、最初に出たところで短く日本語で説明します。5章に一覧表があります。

## 1. 好かれるアプリは、見た目より「操作の約束」で使いやすくなっている

メッセージのアプリで長く使われている作法は、「間違えても怖くない」ように作られています。iPhone のメッセージでは、吹き出しへのリアクション（Tapback）は **1人1つ** で、同じものをもう一度押すと外れます。重なったリアクションを押すと、誰が付けたかが分かります（✅ [Apple サポート: Tapback](https://support.apple.com/guide/iphone/react-with-tapbacks-iph018d3c336/ios)）。返信したい吹き出しを **右にスワイプ** すると、引用して返せます（✅ [Apple サポート: 送信と返信](https://support.apple.com/guide/iphone/send-and-reply-to-messages-iph82fb73ba3/ios)）。予約した送信は、会話の中に「まだ送っていない」見た目で残り、送る前なら直したりやめたりできます（✅ [Apple Newsroom 2024-06-10](https://www.apple.com/newsroom/2024/06/ios-18-makes-iphone-more-personal-capable-and-intelligent-than-ever/)）。使いやすい理由は2つあります。押した場所でそのまま取り消せること（押す所と戻す所が同じ）と、送る前の状態が目に見えることです（判断）。

相手が決まっているアプリは、**設定を減らす**ことで使いやすくしています。Between は連絡先が恋人1人だけで、共有カレンダーは「設定も同期もいらない」と説明しています（✅ [between.us](https://between.us/)）。Locket は写真がホーム画面のウィジェットに届きます。友だちは **20人まで** で、リアクションは「数えない・記録しない」としています（✅ [App Store: Locket](https://apps.apple.com/app/id1600525061)）。Google フォトのパートナー共有は、共有する範囲を「全期間／この日以降」「すべての写真／選んだ人が写っている写真」から選べ、通知も切れます（✅ [Google フォト ヘルプ](https://support.google.com/photos/answer/7378858?hl=en)）。Apple の写真アプリの地図は、サムネイルを押すとその場所の写真がすべて出ます。位置情報のない写真は地図に出ません（✅ [Apple サポート: 場所で見る](https://support.apple.com/guide/iphone/browse-photos-and-videos-by-location-iph390138909/ios)）。ふたりだけのアプリでは「誰と共有するか」を毎回選ばせる必要がありません。これがいちばん大きな手がかりです（判断）。

反発を受けた変更にも、共通点があります。Apple の写真アプリは、iOS 18（2024年）でタブをなくして1つの画面にまとめました。そして iOS 26（2025年）で「ライブラリ」と「コレクション」のタブを戻しました（✅ [Apple Newsroom 2025-06-09](https://www.apple.com/newsroom/2025/06/apple-elevates-the-iphone-experience-with-ios-26/)。反発の詳しい様子は ❓ [TechCrunch 2025-06-09](https://techcrunch.com/2025/06/09/after-user-backlash-apple-brings-back-tabs-to-the-photos-app-in-ios-26/)）。Duolingo が学習の道を1本道（path）にした変更（2022年）や、ハートをエナジーに変えた変更（2025年）にも、不満の声が出たと報じられています（❓ [PiunikaWeb](https://piunikaweb.com/blog/duolingo-app-update-with-path-ui-faces-backlash-from-users)、❓ [change.org](https://www.change.org/p/duolingo-hearts-not-energy)）。取引アプリの Robinhood は、取引のあとの紙吹雪の演出を、ゲームのようだという批判を受けて 2021-03-31 に外したと報じられました（❓ [CNBC 2021-03-31](https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html)）。ここから2つの教訓が引き出せます。慣れた道を消すときは、代わりの道が同じ回数のタップで届くかを確かめること。お金や体のような重い行為には、お祝いの演出を付けないことです（判断）。

道具のアプリでは、「速さ」と「データを失わないこと」が好かれる理由になっています。Notion は、ブロックの型を「Turn into（変換）」で変えても中身が消えません（✅ [Notion: データモデル](https://www.notion.com/blog/data-model-behind-notion)）。Vercel は 2026年の刷新で、大きさを変えたり隠したりできるサイドバーと、同じページを「全体」と「1つのプロジェクト」で切り替える「Projects as filters」を入れました（✅ [Vercel changelog](https://vercel.com/changelog/dashboard-navigation-redesign-rollout)）。2019年にはブラウザのタブの小さなアイコン（ファビコン）で処理の状態を見せ、2022年には描画の時間を約 270ms から約 90ms に縮めています（✅ [Vercel blog 2019](https://vercel.com/blog/dashboard-redesign)、✅ [Vercel blog 2022](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)）。Apple の Vitals は、夜の心拍などを本人の「いつもの範囲」と比べ、**2つ以上が外れたときだけ** 知らせます。Training Load は直近7日を28日と比べて5段階の言葉で示し、運動の記録（リング）を休んでも連続記録は切れません（✅ [Apple Newsroom 2024-06](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/)）。キーボードで何でも呼び出せる「コマンドパレット」（Superhuman や Linear の Cmd+K）も、速さで好かれている例として挙げられています（❓ [Superhuman blog](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)、❓ [Linear changelog](https://linear.app/changelog/2019-12-18-new-command-menu)）。

こうした例は、よく知られた UX の原則で説明できます。Nielsen の10のヒューリスティクス（「今の状態を見せる」「取り消しの出口を用意する」など）や、Laws of UX にまとめられた法則があります。大きく近いボタンほど速く押せる Fitts の法則、選択肢が多いほど迷う Hick の法則、人はほかのアプリでの慣れを持ち込む Jakob の法則、体験はいちばん強い所と終わり方で記憶される Peak-end の法則などです。ただし、どれも本文までは確かめられませんでした（❓ [NN/g: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)、❓ [Laws of UX](https://lawsofux.com/)）。確かめられた Apple の文章の手引きは、ボタンは動詞で書く、言葉の型をそろえる、空の画面には次の一歩を書く、エラーは近くに・責めずに・直し方を書く、としています（✅ [HIG Writing](https://developer.apple.com/design/human-interface-guidelines/writing)）。

## 2. 気持ちよさの大半は「時間」で決まる：押す・待つ・成功・失敗

応答の速さには、昔から3つの目安があります。0.1秒なら「すぐ反応した」と感じ、1秒なら考えが途切れず、10秒を超えると注意が離れる、というものです（❓ [NN/g: Response Times](https://www.nngroup.com/alertbox/response-times.html)）。0.4秒以内に返すと作業がはかどるという Doherty のしきい値もよく引かれますが、「どこでも通じる定数ではない」という批判もあります（❓ [Laws of UX: Doherty Threshold](https://lawsofux.com/doherty-threshold/)、❓ [Kent Beck](https://newsletter.kentbeck.com/p/the-precious-eyeblink)）。確かめられた数値は2つです。web.dev は、押してから次の画面が描かれるまでの時間（INP）を、**200ms 以下なら良い、200〜500ms は改善が必要、500ms を超えると悪い** としています。これは通信が終わるまでではなく、「次の描画」までを測ります（✅ [web.dev: INP](https://web.dev/articles/inp)）。同じ web.dev の RAIL は、入力への反応を **100ms 以内** にするよう勧めています（✅ [web.dev: RAIL](https://web.dev/articles/rail)）。つまり、「押した見た目」は通信を待たずに必ず出す、が最初の約束です（判断）。React の Suspense は、読み込み表示がちらつかないよう、300ms ほどまとめて出す仕組みを持つとされます（❓ [facebook/react PR #26802](https://github.com/facebook/react/pull/26802)）。

押した感じは、小さな部品の作り方で決まります。Apple は、ボタンの当たり判定を少なくとも **44×44pt** にし、自前のボタンには必ず押した状態を付けるよう書いています。ないと反応がないように感じるからです。すぐ終わらない操作では、ボタンの中に回転表示（くるくる）を出し、文言も変えます。消すような「壊す操作」はシステムの赤にし、たとえよく選ばれても目立つ主ボタンにはしません。目立つボタンは読まずに押されるからです（✅ [HIG Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)）。Web では、押したときに `scale(0.97)` ほど少し縮め、160ms ほどで戻す型があります（✅ [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)）。Google の Material は、マウスを乗せた・選んだ・押した状態を、色を薄く重ねる層（state layer）で表します。濃さは、マウスを乗せたとき 8%、キーボードで選んだときと押したとき 10%、ドラッグ中 16% のようです（❓ [Flutter の state.json](https://flutter.googlesource.com/mirrors/flutter/+/ab928834af66c8fc64c5295d2bc622f7a331e0d7/dev/tools/gen_defaults/data/state.json)）。iPhone の Safari には、くせが2つ報告されています。タッチのリスナーがないと押した状態（`:active`）が付かないことがあり、タップのあとにマウスを乗せた見た目（hover）が残ることがあります（❓ [WebKit Bug 138816](https://bugs.webkit.org/show_bug.cgi?id=138816)）。hover の見た目は `@media (hover: hover) and (pointer: fine)` で囲み、マウスのときだけにするのが一般的な対策です（❓ 同）。キーボードで動かしたときだけ枠を出す `:focus-visible` は、Safari 15.4 から使えるとされます（❓ [WebKit: Safari 15.4](https://webkit.org/blog/12445/new-webkit-features-in-safari-15-4/)）。iPhone の Web アプリは振動（Vibration API）を使えないと報告されています（❓ [caniuse: Vibration](https://caniuse.com/vibration)）。Apple も、触覚は色・文字・音と組み合わせる補助としています（✅ [HIG Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)）。

待たせるときは、待ち時間の長さと、長さが分かるかどうかで表示を選びます。Apple は「できるだけ早く何かを出す」「長さが分かるなら何％かを出す」「進み方を正直に（90％まで5秒、残り10％に5分は、ごまかしに感じる）」「くるくるから途中でバーに形を変えない」としています（✅ [HIG Loading](https://developer.apple.com/design/human-interface-guidelines/loading)、✅ [HIG Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators)）。引っ張って更新（pull to refresh）については、「自動でも更新し、毎回の更新を人の責任にしない」と書いています（✅ [HIG Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators)）。スケルトン（Skeleton Loading。中身が来る前に、形だけを灰色で見せる表示）は速く感じさせると思われがちです。しかしある実験では、体感の待ち時間がスケルトン 2.82秒、くるくる 2.41秒、白い画面 2.29秒で、スケルトンがいちばん長く感じられたと報告されています（❓ [Viget](https://viget.com/articles/a-bone-to-pick-with-skeleton-screens)）。スケルトンは「速く見せる魔法」ではありません。「どこに何が来るかを先に見せ、画面のずれを防ぐ道具」として使うのがよいと考えます（判断）。

押した結果を先に見せて裏で送る作り方を、「楽観的 UI（optimistic UI）」と呼びます。Instagram の創業者の一人は、速く感じさせる原則として「楽観的に操作する」「先に読み込む」「誰も見ていないときに送る」の3つを挙げたとされます（❓ [Speaker Deck](https://speakerdeck.com/mikeyk/secrets-to-lightning-fast-mobile-design)）。React の `useOptimistic` は、失敗すると表示を自動で元に戻します。ただし失敗したことは知らせないので、知らせ方は自分で作る必要があります（❓ [react.dev: useOptimistic](https://react.dev/reference/react/useOptimistic)）。電波がないときについて web.dev は、画面全体を灰色にしない、保存は順番待ち（キュー）に入れて「あとで同期します」と見た目を変えて伝える、と勧めています（✅ [web.dev: Offline UX](https://web.dev/articles/offline-ux-design-guidelines)）。ただし iPhone は、ブラウザが裏で同期する仕組み（Background Sync）に対応していないとされます（❓ [caniuse: Background Sync](https://caniuse.com/background-sync)）。そのため、端末に順番待ちを保存し、アプリを開いたときに送り直す作りが要ります（判断）。

成功と失敗の伝え方にも型があります。Apple は、伝え方の強さを情報の重要さに合わせ、状態はその項目の近くに出す、としています。人は成功を期待しているので、**失敗したときだけ知らせれば足りる** ことが多いとも書いています。予想どおりの削除には警告を出しません（Finder はゴミ箱に入れるたびに警告しない）（✅ [HIG Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)）。画面の下に短く出るお知らせ（トースト、スナックバー）について、web.dev の作例は、表示 **3秒** と前後 0.3秒のフェード、読み上げ用の `<output>` と `role="status"`、動きを減らす設定ではスライドしない、幅は `min(25ch, 90vw)`、としています（✅ [web.dev: toast](https://web.dev/articles/building/a-toast-component)）。Material は自動で消えるまで 4〜10秒を目安にし（❓ [material.io: Snackbars](https://material.io/components/snackbars)）、Flutter は「元に戻す」などの操作が付いたスナックバーを自動で消さないように変えたとされます（❓ [Flutter](https://docs.flutter.dev/release/breaking-changes/snackbar-with-action-behavior-update)）。Apple も、時間で消える UI は最小限にするよう求めています（✅ [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)）。「警告を出すくらいなら、元に戻すを用意せよ」という古い主張もあります（❓ [A List Apart: Raskin](https://alistapart.com/article/neveruseawarning)）。元に戻すでは、何が戻るのかを示し、戻した結果を見せます（✅ [HIG Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)）。入力欄の確認はその場で行います（✅ [HIG Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data)）。ただし、書いている途中で早すぎる赤を出さないのがよいとされます（❓ [Baymard](https://baymard.com/blog/inline-form-validation)、2009年の22人の実験 ❓ [A List Apart: Wroblewski](https://alistapart.com/article/inline-validation-in-web-forms/)）。web.dev は、入力の見本（プレースホルダー）をラベルの代わりにしない、ラベルは欄の上に置く、送信ボタンは1回押したら押せなくする、数字は `type="text"` と `inputmode` で入れさせる、としています（✅ [web.dev: Sign-in form](https://web.dev/articles/sign-in-form-best-practices)、✅ [web.dev: Payment and address form](https://web.dev/articles/payment-and-address-form-best-practices)）。

通知とバッジは、iPhone のホーム画面版でも使えます。iOS 16.4 から、ホーム画面に追加した Web アプリで通知（Web Push）とアイコンの数字（`navigator.setAppBadge`）が使えます。通知の許可は、人の操作（タップ）に応じて求める必要があります（✅ [WebKit: Web Push for Web Apps](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)）。iOS 18.4 からは、より壊れにくい形の通知（Declarative Web Push）も使えます（✅ [WebKit: Declarative Web Push](https://webkit.org/blog/16535/meet-declarative-web-push/)）。Apple は、通知に機微な情報を入れない、バッジは未読の通知の数だけに使う、同じことを何度も送らない、としています（✅ [HIG Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)）。急ぎの通知（Time Sensitive）は、1時間以内に関わることだけに使います（✅ [HIG Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)）。web.dev は、最悪なのはアプリを開いた直後に許可を求めることだとしています。一度ブロックされると再び求められないので、まず自前の説明を出し、そのあと本物の許可を出す「二段構え」を勧めています（✅ [web.dev: Push permissions UX](https://web.dev/articles/push-notifications-permissions-ux)）。

続ける仕組みとお祝いは、効く一方で、重荷にもなります。Duolingo は、連続記録（ストリーク）を賭ける仕組みで7日後の継続率が 14% 上がった、毎日の目標と連続記録を切り離して14日後の継続率が 3.3% 上がった、休んでも切れない「フリーズ」がある、と説明しているようです（❓ [Duolingo: streaks](https://making.duolingo.com/how-streaks-keep-duolingo-learners-committed-to-their-language-goals)、❓ [Duolingo Blog: Improving the streak](https://blog.duolingo.com/improving-the-streak)）。Apple は 2024年に、リングを休んでも連続記録が切れない仕組みを足しました（✅ [Apple Newsroom 2024-06](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/)）。LINE の「既読」は、災害のときに無事を伝えるために生まれたとされます（❓ [LINEヤフー](https://www.lycorp.co.jp/ja/sustainability/csr/article/005/)）。一方で「既読無視」がつらいという声もあります（❓ [国立国会図書館サーチ](https://ndlsearch.ndl.go.jp/en/books/R000000004-I027958629)）。紙吹雪のライブラリ canvas-confetti は 2026-12 時点で 1.9.4 です（✅ [npm](https://registry.npmjs.org/canvas-confetti/latest)）。動きを減らす設定で止める `disableForReducedMotion` は、既定では「止めない」になっているとされるので、明示が要ります（❓ [README](https://raw.githubusercontent.com/catdad/canvas-confetti/master/README.md)。✏️ 2026-12-12: 既定が false であることを README で確かめた ✅ → `toolbox/08-magic-ui.md`）。iPhone で効果音が消音スイッチとどう関わるかは、`navigator.audioSession` で変えられるとされます（❓ [caniuse: AudioSession](https://caniuse.com/mdn-api_audiosession_type)）。

## 3. 動きは「目的」と「1日に使う回数」で選び、数字で相談する

動きを足すかどうかは、まず「何のための動きか」と「1日に何回使うか」で決めます。動きの点検表（Emil Kowalski の STANDARDS.md）は、1日に100回以上使う操作（キーボードの近道、コマンドパレット）は動かさない、数十回使う操作は減らす、ときどきの操作（モーダル、ドロワー、トースト）は標準の動き、まれな場面（初回の案内、お祝い）だけ楽しさを足してよい、としています。よく使うランチャー（Raycast）に開閉の動きがないのは正しい、とも書いています（✅ [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)）。Apple も、よく使う操作に余計な動きを足さない、動きは途中で止められるようにする、人を待たせない、としています（✅ [HIG Motion](https://developer.apple.com/design/human-interface-guidelines/motion)）。

長さと曲線の目安も、同じ点検表にあります。UI の動きはふつう 300ms 未満です。ツールチップ（小さな説明の吹き出し）は 125〜200ms、ドロップダウン（押すと開く選択肢）は 150〜250ms、モーダル（画面の上の小窓）とドロワー（端から引き出す板）は 200〜500ms です。UI には「ゆっくり始まる」ease-in を使いません。入ってくる動きは `cubic-bezier(0.23,1,0.32,1)`（すぐ動き出し、最後にゆっくり）、画面の中で形が変わる動きは `cubic-bezier(0.77,0,0.175,1)`、ドロワーは `cubic-bezier(0.32,0.72,0,1)` です。現れるときは `scale(0)` からではなく、`scale(0.9〜0.97)` と透明から始めます。一覧を時間差で出す（スタッガー）なら1つごとに 30〜80ms、指で払って閉じるのは速さが約 0.11 を超えたとき、ぼかしは 20px 未満、とあります。動きを減らす設定では「ゼロにする」のではなく、「少なく、やさしく」します（✅ [STANDARDS.md](https://raw.githubusercontent.com/emilkowalski/skills/main/skills/review-animations/STANDARDS.md)）。出ていく動きを入る動きより速くする、という考えもあります（❓ [Atlassian Design: Motion](https://atlassian.design/foundations/motion)）。

iPhone らしさは、数字に直せます。SwiftUI の標準の動き（`Animation.default`）は、iOS 17 から「弾まないばね」（response 0.55、dampingFraction 1.0）です（✅ [Apple: Animation.default](https://developer.apple.com/documentation/swiftui/animation/default)）。Apple の「弾み（bounce）」と、Web の動きのライブラリ Motion の bounce は、同じ定義（揺れの収まり＝1−bounce）です（✅ [Motion のソース](https://github.com/motiondivision/motion)）。Apple の例 `Spring(duration: 0.5, bounce: 0.3)` は、ばねの強さ（stiffness）157.9、減衰（damping）17.6 に当たります（✅ [Apple: Spring](https://developer.apple.com/documentation/swiftui/spring)）。計算すると、Motion の「見た目の長さ」（visualDuration）は Apple の duration を 1.2 で割った値になります。また、Motion が何も指定しないときの横・縦の動きは約12%行き過ぎます。弾ませたくないなら `bounce: 0` を書く必要があります（判断。計算による）。Web で iPhone の画面の動きを再現した Ionic は、画面を進む動き（push）を **540ms・`cubic-bezier(0.32,0.72,0,1)`**、シートを **500ms**、後ろの画面が少し縮むシート（card modal）の縮みを **0.915 倍** にしています（✅ [Ionic: ios.transition.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/utils/transition/ios.transition.ts)、✅ [Ionic: modal ios.enter.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/components/modal/animations/ios.enter.ts)、✅ [Ionic: swipe-to-close.ts](https://raw.githubusercontent.com/ionic-team/ionic-framework/main/core/src/components/modal/gestures/swipe-to-close.ts)）。下から引き出すドロワーの部品 Vaul は、0.5秒・同じ曲線で、指を離したときの速さ 0.4、引いた距離 25% を閉じる目安にしています。トーストの部品 Sonner は、表示 4000ms、同時に3枚、出入り 400ms です（✅ [Vaul](https://raw.githubusercontent.com/emilkowalski/vaul/main/src/constants.ts)、✅ [Sonner](https://raw.githubusercontent.com/emilkowalski/sonner/main/src/index.tsx)）。

Google の Material の値も確かめました。カードが広がって次の画面になる container transform は、入る 500ms・戻る 400ms です。別の中身に入れ替わる fade through は 450ms で、入る側は 92% の大きさから始まります。ふつうのフェードは入る 400ms・出る 150ms、後ろの画面の縮み（elevation scale）は 0.85 倍です（✅ [MaterialContainerTransform.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialContainerTransform.java)、✅ [MaterialFadeThrough.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialFadeThrough.java)、✅ [MaterialFade.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialFade.java)、✅ [MaterialElevationScale.java](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/transition/MaterialElevationScale.java)）。Material 3 の新しい弾む表現（Expressive）は 18〜24歳に好まれました。一方で Google 自身が「落ち着いた控えめな版を好む強い少数派がいた。利用者の必要から始めよ」と書いています（✅ [Android: Benefits of expressive design](https://developer.android.com/design/ui/wear/guides/get-started/benefits)）。

よく名前が出る動きを、易しく言い直しておきます。フェード（Fade）は、ふわっと出る・消える動きです。スライド（Slide）は、横や下から入る動きです。ズーム（Zoom）は、小さな所から広がる動きです。共有要素の切り替え（Shared Element Transition）は、一覧の写真がそのまま大きくなって次の画面になるように、同じ物を2つの画面でつなぐ動きです。リップル（Ripple）は、押した所から波紋が広がる Material の押した反応です。ただし今回のノートには、リップルの数値の出典がありません（一般知識）。スケルトン（Skeleton Loading）は2章のとおりです。

iPhone のブラウザでも、動きの道具はそろってきました。2026-12-10 時点の対応表（MDN の互換データ）では、次のとおりです。同じページ内の View Transitions（画面の切り替えをなめらかにつなぐ機能）は Safari 18、ページをまたぐものと種類の指定は Safari 18.2 からです。ばねに近い曲線を書ける `linear()` は Safari 17.2、現れるときの最初の見た目を書ける `@starting-style` は Safari 17.5、スクロールに連動した動きは Safari 26、Navigation API は Safari 26.2 からです。一方、高さを `auto` まで動かす `interpolate-size` は Safari では試験版だけ、要素の一部だけで View Transition を起こす機能は Chrome 147 だけです（✅ [BCD: Document](https://github.com/mdn/browser-compat-data/blob/main/api/Document.json)、✅ [BCD: easing-function](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/easing-function.json)、✅ [BCD: starting-style](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/starting-style.json)、✅ [BCD: animation-timeline](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/animation-timeline.json)、✅ [BCD: interpolate-size](https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/interpolate-size.json)、✅ [BCD: Navigation](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Navigation.json)）。React は 19.3 で `<ViewTransition>` を正式な機能にしました（✅ [React CHANGELOG](https://raw.githubusercontent.com/facebook/react/main/CHANGELOG.md)）。Next.js の手引きは、動きを減らす設定では位置の動きだけを消し、フェードは残すほうがよい、横のスライドが動きに弱い人にいちばんつらい、としています（✅ [Next.js: View Transitions](https://raw.githubusercontent.com/vercel/next.js/canary/docs/01-app/02-guides/view-transitions.mdx)）。写真については、Safari 27 で「切り替わりの途中の画像の色が崩れる（sRGB になる）」問題が直りました（✅ [WebKit: Safari 27](https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/)）。そのため、それより前の iPhone では、HDR の写真が開く瞬間だけ色が変わって見えるおそれがあります（判断）。体への配慮では、WCAG 2.3.3（AAA）が「操作で起きる動きは止められるように」を求め、背景と手前が違う速さで動くパララックスを不要な動きの例に挙げています（✅ [WCAG 2.3.3](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/animation-from-interactions.html)）。

動きのライブラリの大きさは、今回実際に測りました（圧縮後の gzip）。Motion を全部入れると 55.9KB、必要な分だけ後で読み込む形（LazyMotion と m）なら 6.8KB、Web 標準の動きだけを使う motion/mini は 3.3KB でした。GSAP は 27.7KB、react-spring は 17.2KB、lottie-web は 78.6KB です。dotLottie は 12.9KB に加えて WASM が 492KB、Rive は WASM だけで 380KB〜1.00MB でした。数字が回る NumberFlow は 6.2KB です（✅ 実測。測り方は調査ノート `motion_design.md` の 4-3。[npm: motion](https://www.npmjs.com/package/motion) ほか）。画面の切り替えはブラウザの機能（追加 0KB）で、指で動かす所だけライブラリを遅れて読み込む、という組み合わせが軽くて済みます（判断）。

相談をしやすくするために、動きの値に名前を付けた案（トークン）を用意しておきます。これは決定ではなく、実機で触って直すための出発点です（判断）。

| 名前（案） | 値 | 使う場面 | 元にした数値 |
|---|---|---|---|
| `--motion-press` | 120ms、`cubic-bezier(0.23,1,0.32,1)`、`scale(0.97)` | 押した反応 | STANDARDS.md の 160ms・0.97 ✅ |
| `--motion-fast` | 160ms | 小さな切り替え、選んだ印 | STANDARDS.md ✅ |
| `--motion-base` | 220ms | 吹き出しの登場、月の切り替え | STANDARDS.md の「300ms 未満」✅ |
| `--motion-exit` | 150ms、`cubic-bezier(0.3,0,0.8,0.15)` | 出ていく動き | Material のフェードの「出る 150ms」✅ |
| `--motion-screen` | 400ms、`cubic-bezier(0.32,0.72,0,1)` | 画面の切り替え、写真を開く | Ionic 540ms ✅、Material 400〜500ms ✅ |
| `--motion-sheet` | 500ms、同じ曲線 | シート、ドロワー | Ionic・Vaul の 500ms ✅ |
| `--spring-calm` | Apple の書き方で duration 0.4・bounce 0（Motion なら visualDuration 0.33、CSS の `linear()` なら約 600ms） | 指を離したあとの戻り、写真の左右送り | Apple・Motion ✅ と計算 |
| `--spring-lively` | duration 0.35・bounce 0.1（stiffness 322、damping 32.3） | タブの選んだ印、リアクション | 計算 |

## 4. 画面の組み立ては、名詞で整理し、名前のあるパターンで案を出す

画面の組み立ては、機能（動詞）ではなく「物（名詞）」から考えると整理しやすくなります。たとえば写真・会話・予定・旅行・場所を先に並べ、それぞれの関係（旅行には写真と予定と場所がある、など）を決めてから画面に割り当てます。この考え方は OOUX（物を中心にした UX）や ORCA と呼ばれます（❓ [LogRocket: OOUX](https://blog.logrocket.com/ux-design/object-oriented-ux-ooux/)）。項目の分け方を利用者に並べてもらうカードソートは、15人ほどで傾向が見えるとされます（❓ [NN/g: Card Sorting](https://www.nngroup.com/articles/card-sorting-definition/)）。階層は深すぎても平らすぎても迷いやすく（❓ [NN/g: Flat vs. Deep](https://www.nngroup.com/articles/flat-vs-deep-hierarchy/)）、少しずつ見せる段階的開示は2段までがよいとされます（❓ [NN/g: Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)）。確かめられた Apple の手引きでは、次のことが分かりました。開閉ボタン（disclosure button）は1画面に1つまでにします（✅ [HIG Disclosure controls](https://developer.apple.com/design/human-interface-guidelines/disclosure-controls)）。アプリを開き直したら、前の状態をスクロールの位置まで戻します（✅ [HIG Launching](https://developer.apple.com/design/human-interface-guidelines/launching)）。その作業だけの設定は、設定画面ではなくその画面の中に置きます（✅ [HIG Settings](https://developer.apple.com/design/human-interface-guidelines/settings)）。日付などを選ぶために別の画面へ移らせません（✅ [HIG Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers)）。検索では何を探すのか（範囲）を示し、最近の検索と候補を出し、検索の履歴はプライバシーに配慮します（✅ [HIG Searching](https://developer.apple.com/design/human-interface-guidelines/searching)）。

移動の仕組み（ナビゲーション）は、画面の幅と行き先の数で選びます。Apple はタブバーを「大きな区分の間を移動するもの」とし、操作のためには使わない、ラベルを付ける、隠さない、と書いています（✅ [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)）。Android は下のナビの項目を3〜5個としています（✅ [Android: Layout and navigation patterns](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns)。2〜5個とする資料もあります ❓ [SAP](https://www.sap.com/design-system/fiori-design-android/v26-4/components/m3-standard-components/navigation-bar/usage)）。iOS 26 のタブバーは中身の上に浮かぶ形になりました（✅ [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)）。スクロールで小さくする動きはアプリが選ぶもので、iPhone の既定は「小さくしない」です（✅ [SwiftUI: TabBarMinimizeBehavior.automatic](https://developer.apple.com/documentation/swiftui/tabbarminimizebehavior/automatic)）。広い画面では、一覧と詳細を左右に並べる「リストと詳細（list-detail、master-detail）」が基本です。Android は、幅が変わったときにどちらを残すかまで決めています。主な中身と補助を並べる「supporting pane」は主が約 2/3、広い幅では 70/30 です。カードを並べる「feed」は、1列の最小幅（例 180dp）を決めて、入るだけ列を増やします（✅ [Android: Canonical layouts](https://developer.android.com/guide/topics/large-screens/large-screen-canonical-layouts)）。パソコンでは、左のサイドバーを畳める形（❓ [Fluent 2 Nav](https://fluent2.microsoft.design/components/web/react/core/nav/usage)）や、キーボードで何でも呼べるコマンドパレット（❓ [Superhuman](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)）が使われます。iPhone のホーム画面版の Web アプリは、外のリンクから直接開いてもらう手段がほぼなく、外からの入口は通知くらいだとされます（❓ [firt.dev](https://firt.dev/notes/pwa-ios/)）。

数字をまとめて見せる画面（ダッシュボード）では、Apple の手引きが役に立ちます。大事な情報を見るのに操作を必須にしない、グラフの上に1文の要約を置く、棒グラフの縦軸は0から始める、色だけで区別しない、すべてのデータがグラフである必要はない、としています（✅ [HIG Charts](https://developer.apple.com/design/human-interface-guidelines/charts)、✅ [HIG Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data)）。古典的な考え方もあります。「1画面で一目で見張れる」（Few）、「まず全体、次に絞り込み、詳細は求められたら」（Shneiderman）、「単語くらいの大きさの小さなグラフ」（Tufte の sparkline）です（❓ [UXmatters](https://www.uxmatters.com/mt/archives/2007/04/book-review-information-dashboard-design.php)、❓ [Shneiderman 1996](https://webspace.science.uu.nl/~telea001/uploads/VACourse/Shneiderman96.pdf)、❓ [Tufte](https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/)）。表は、列の見出しで並べ替え、列の幅を変えられ、行の色を交互にすると読みやすくなります（✅ [HIG Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)）。行の高さは 32/40/48px の3段がよく使われ（❓ [Carbon](https://carbondesignsystem.com/components/data-table/style)）、ゆったりした段を既定にする設計もあります（❓ [Cloudscape](https://cloudscape.design/foundation/visual-foundation/content-density/)）。長い一覧の続きは、自動で読み込み続ける無限スクロールやページ送りより、「もっと見る」ボタンがいちばん好評だったという調査があります（❓ [Baymard](https://baymard.com/blog/external-load-more-vs-pagination-vs-infinite-scrolling)）。AI の結果を見せるときは、結果のすぐ近くで直す・戻す・やり直すができるようにし、生成中は何をしているかを具体的に言う、と Apple は書いています（✅ [HIG Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)）。

2025〜2026年の流行は3つです。Apple の Liquid Glass（すりガラスのような透ける素材）、Google の Material 3 Expressive（大きく弾む表現）、そしてタイルを大小に並べるベントー（Bento Grid、弁当箱のような格子）です。Liquid Glass は読みにくさの批判を受け、iOS 26.1 で色付き（ティント）の選択が足されたと報じられています（❓ [NN/g: Liquid Glass](https://www.nngroup.com/articles/liquid-glass/)、❓ [TechCrunch 2025-10-20](https://techcrunch.com/2025/10/20/apple-will-let-users-roll-back-the-liquid-glass-look-with-new-tinted-option)）。ベントーは、機能が4〜8個で重要度に差があるときに合い、タイルの大きさが4種類を超えると扱いにくいとされます（❓ [SaaSFrame](https://www.saasframe.io/md/blog/designing-bento-grids-that-actually-work-a-2026-practical-guide)、❓ [Camoa](https://camoa.github.io/dev-guides/css/css-craft/bento-grid/)）。流行は、それが解決することが自分のアプリの困りごとと合うときだけ使います。写真の上にすりガラス越しの文字を置く場合は、読みやすさを実機で確かめるべきだと考えます（判断）。

デザインシステム（色・文字・余白・部品の決まりごとをまとめたもの）では、値に名前を付けた「デザイントークン」を、素の値 → 役割 → 部品の3層で持つのが主流です（❓ [Material Web: color](https://material-web.dev/theming/color)）。W3C のコミュニティは、2025-10 にトークンの共通の書き方の初の安定版を出したとされます（❓ [W3C DTCG](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)）。3つのアプリはすべて Tailwind 4 の `@theme` を使っていて、型はできています。Tailwind 4.3.5 の既定は、余白が 4px（0.25rem）単位、画面幅の区切りが 640/768/1024/1280/1536px です（✅ 同梱の `node_modules/tailwindcss/theme.css` を読んだ）。OUR MEMORY では、色の名前が「ivory（アイボリー）」のまま中身は白（#fdfbf8）になっていて、名前と中身がずれ始めています（✅ `web/src/app/globals.css`）。また書体は、Zen Kaku Gothic New と Anuphan を太さ 400 と 500 だけ読み込んでいます（✅ `web/src/app/fonts.ts`）。そのため案3の太い見出し（700/900）は、ブラウザが細い字を無理に太らせた形で出ている可能性が高いです（判断）。部品の土台では、shadcn/ui の既定が 2026-07 に Base UI に変わり、Radix も引き続き使えるとされます（❓ [shadcn/ui changelog](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default)）。デザインの決まりを AI にも読める1つの文書にまとめる「DESIGN.md」という形も出てきています（❓ [The Decoder](https://the-decoder.com/googles-open-source-design-md-gives-ai-agents-a-prompt-ready-blueprint-for-brand-consistent-design/)）。

画面の大きさへの対応（レスポンシブ）では、全体の骨組み（ナビの形や段の数）は画面幅の区切りで変え、カードや表の中身は置かれた箱の幅（コンテナクエリ）で変えるのが今の型です。Android の幅の区切りは 600/840/1200/1600dp とされます（❓ [Android: Window size classes](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes)）。OUR MEMORY が PC 用に切り替える 75rem（1200px）は、この区切りの1つと同じ値です（✅ `web/src/app/globals.css`）。iPhone の画面の高さの単位は、ツールバーが出ている状態の `svh`、引っ込んだ状態の `lvh`、今の状態の `dvh` があり、どれも画面のキーボードには影響されないとされます（❓ [web.dev: viewport units](https://web.dev/blog/viewport-units)）。Next.js では `viewportFit: 'cover'` で画面いっぱいに描き、セーフエリア（画面の角や下のバーの安全な余白）の変数で避けます（✅ [Next.js: generateViewport](https://nextjs.org/docs/app/api-reference/functions/generate-viewport)）。ただし iOS 26 のホーム画面版では、不具合の報告が続いています。キーボードを一度開くと位置が 24px ずれたままになる、セーフエリアの値が 0 になる、高さの単位が下の余白を除かない、などです（❓ [Apple Forums 800125](https://developer.apple.com/forums/thread/800125)、❓ [WebKit 301994](https://bugs.webkit.org/show_bug.cgi?id=301994)、❓ [WebKit 292603](https://bugs.webkit.org/show_bug.cgi?id=292603)、❓ [WebKit 254868](https://bugs.webkit.org/show_bug.cgi?id=254868)）。報告されている回避は、入力欄を画面に固定（fixed）せず、縦に並べた箱の最後に置くことと、`visualViewport` で見えている範囲を測ることです（❓ 同）。

文字の組み方では、日本語とタイ語で気を付けることが違います。日本語では、文節で折り返す `word-break: auto-phrase` は Chrome 119 だけで、Safari は試験版だけです。行の長さをそろえる `text-wrap: balance` は Safari 17.5、最後の行に1文字だけ残るのを防ぐ `pretty` は Safari 26、行頭に小さな「ゃ」などを置かない `line-break: strict` は Safari 8、和文と英数字の間を少し空ける `text-autospace` は Safari 18.4 からです（✅ [BCD: word-break](https://github.com/mdn/browser-compat-data/blob/main/css/properties/word-break.json)、✅ [BCD: text-wrap-style](https://github.com/mdn/browser-compat-data/blob/main/css/properties/text-wrap-style.json)、✅ [BCD: line-break](https://github.com/mdn/browser-compat-data/blob/main/css/properties/line-break.json)、✅ [BCD: text-autospace](https://github.com/mdn/browser-compat-data/blob/main/css/properties/text-autospace.json)）。タイ語は単語の間に空白がなく、母音や声調の記号が文字の上下に重なります（✅ [W3C sealreq: Thai](https://github.com/w3c/sealreq)）。そのため行間を広めに取り、単語に分けるときは `Intl.Segmenter`（Safari 14.1 から）を使います（✅ [BCD: Intl.Segmenter](https://github.com/mdn/browser-compat-data/blob/main/javascript/builtins/Intl/Segmenter.json)）。タイスタはすでにタイ語の行間を 1.6 以上にしています（✅ `study-language/docs/DESIGN_SYSTEM.md`）。

だれでも使えるようにする（アクセシビリティ）の数値は、確かめられたものが多くあります。Apple は押せる大きさを 44×44pt（最小 28×28pt）とし、間隔は枠のある部品で約 12pt、枠のない部品で約 24pt としています（✅ [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)）。文字は本文の既定 17pt、最小 11pt です。Apple の点検ツールは 17pt までの文字に 4.5:1、18pt 以上と太字に 3:1 のコントラストを求めます（✅ [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)、✅ [HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography)）。Web の基準 WCAG 2.2 は、押せる大きさを 24×24 CSS px（2.5.8、AA。間隔などの例外あり）と 44（2.5.5、AAA）にしています。ドラッグでしかできない操作には別の手段を用意し（2.5.7）、キーボードで選んだ物が隠れないようにし（2.4.11）、選んだ枠は 2px・3:1 を目安にします（2.4.13）。幅 320px で横スクロールなしに読め（1.4.10。地図と表は例外）、文字は 4.5:1（大きい文字は 3:1）、部品やアイコンは 3:1 です（1.4.3、1.4.11）。ほかに、文字の間隔を広げても崩れない（1.4.12）、ヘルプの位置をそろえる（3.2.6）、同じ入力を2回させない（3.3.7）、覚えさせない認証（3.3.8）があります（✅ [w3c/wcag: 2.5.8](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/target-size-minimum.html)、✅ [2.5.5](https://github.com/w3c/wcag/blob/main/understanding/21/target-size-enhanced.html)、✅ [2.5.7](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/dragging-movements.html)、✅ [2.4.11](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/focus-not-obscured-minimum.html)、✅ [2.4.13](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/focus-appearance.html)、✅ [1.4.10](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/reflow.html)、✅ [1.4.3](https://github.com/w3c/wcag/blob/main/understanding/20/contrast-minimum.html)、✅ [1.4.11](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/non-text-contrast.html)、✅ [1.4.12](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/text-spacing.html)、✅ [3.2.6](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/consistent-help.html)、✅ [3.3.7](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/redundant-entry.html)、✅ [3.3.8](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/accessible-authentication-minimum.html)）。色の意味は国や市場で違うことがあり、値上がりを赤で表す慣習と緑で表す慣習があるとされます（❓ [Tech at Bloomberg](https://www.techatbloomberg.com/blog/designing-the-terminal-for-color-accessibility/)）。WCAG 3 の草案からは、新しいコントラストの計算方法（APCA）が外れたとされます（❓ [W3C: WCAG 3 Working Draft](https://www.w3.org/WAI/news/2026-03-03/wcag3)）。

## 5. カタログ：名前のある UI パターンと動きの一覧

この章は、相談のときに指さして使うための一覧です。「3つのアプリでの使いどころ」は、OM が OUR MEMORY、KR が KR EDGE、TS がタイスタです。使いどころは私の案（判断）で、数値の欄にだけ ✅／❓ を付けています。

### 5-1. UI パターン（画面の配置と部品）

| パターン | 日本語の説明 | 向いている場面 | 3つのアプリでの使いどころ | 数値（ノートにあるもの） |
|---|---|---|---|---|
| Dashboard（ダッシュボード） | 大事な数字や状態を1画面にまとめた画面 | 毎日まず見る要約 | OM: ホームの「今日のふたり」をカード3〜5枚で。KR: 中心の画面。今の状態と分析を分ける。TS: 今日の復習・連続日数・苦手の3つだけ | 操作しなくても要点が読めること（✅ HIG Charts） |
| Sidebar（サイドバー） | 画面の左に縦に並ぶ行き先の一覧 | パソコンの広い画面、行き先が多いとき | OM: PC の幅だけ5つのタブと設定を左に。KR: 道具箱と Terminal の主なナビ（畳める）。TS: PC で左に | OM の切り替えは 75rem＝1200px（✅ globals.css） |
| Top Navigation（上のナビ） | 画面の上の題名と少しのボタン | 題名と主な操作 | OM: 題名と右に少しの操作だけ。KR: 道具・口座・検索の共通の帯。TS: レッスン中は「閉じる」と進み具合だけ | — |
| Tab Bar（タブバー）／浮いたカプセル型 | 画面の下に並ぶ、大きな区分の切り替え | スマホで3〜5の行き先を1回で | OM: 決定済みの5つ。KR: スマホ版を作るなら4つ。TS: 4〜5つ、復習の残りをバッジで | 3〜5個（✅ Android）、各 44pt 以上（✅ HIG）、iPhone の既定は縮めない（✅ SwiftUI） |
| Card（カード） | 1つの話題を角丸の箱にまとめたもの | 種類の違う情報を並べる | OM: 決定済みの白い角丸カード（24px）。KR: 1枚に1つの指標。TS: レッスン1件、単語カード | 部品の線・アイコンは 3:1（✅ WCAG 1.4.11） |
| Grid（グリッド、格子） | 同じ大きさの物を縦横に並べる | 写真、同じ種類の物がたくさん | OM: 思い出の正方形3列（決定済み）。KR: ダッシュボードのタイル。TS: 単語帳、文字の表 | 1列の最小幅を決めて列を増やす。例 180dp（✅ Android） |
| List（リスト） | 1行に1つずつ縦に並べる | 文字の多い項目、設定 | OM: トーク・リスト・Wiki・設定。KR: スマホの取引履歴。TS: 単語・レッスンの一覧 | 行の高さ 32/40/48px（❓ Carbon） |
| Split View／Master-Detail（リストと詳細） | 左に一覧、右に選んだ物の詳細 | 広い画面で一覧と中身を行き来 | OM: PC のトーク・Wiki。KR: 取引一覧と詳細。TS: PC の単語帳 | 主と補助は約 2/3 対 1/3、広い幅で 70/30（✅ Android） |
| Modal／Dialog（モーダル、ダイアログ） | 今の画面の上に出て、答えるまで先に進めない小窓 | 取り消せない操作の確認だけ | OM: ゴミ箱からの完全削除だけ。KR: 取引の削除など。TS: レッスンを途中でやめる確認 | 予想どおりの削除には警告しない（✅ HIG Feedback） |
| Drawer／Side sheet（ドロワー、横のシート） | 画面の端から引き出す板 | 補助の情報、絞り込み | OM: PC で写真の情報を右に。KR: 選んだ取引の詳細と絞り込みを右に。TS: ほぼ不要 | 200〜500ms（✅ STANDARDS.md） |
| Bottom Sheet（ボトムシート、下から出る板） | 下からせり上がり、半分と全体で止まる板 | 短い作業、地図の場所カード | OM: マップの場所カード、リアクション、投稿。KR: スマホの絞り込み。TS: 単語を押すと意味と発音 | 半分と全体の2段、下スワイプで閉じる（✅ HIG Sheets）、500ms（✅ Ionic） |
| Accordion（アコーディオン、開閉） | 見出しを押すと中身が開く | 長い補足、よくある質問 | OM: Wiki の長い項目、旅行の持ち物。KR: 手法のメモ、細かい設定。TS: 文法の補足、答えを見る | 開閉ボタンは1画面に1つまで（✅ HIG Disclosure controls） |
| Dropdown／Menu／Popover（ドロップダウン、メニュー、ポップオーバー） | 押すと小さな選択肢の窓が出る | 「⋯」の操作、短い選択 | OM: 「⋯」で編集・削除。スマホの選択はシートで。KR: 通貨ペアは文字で絞れる選択（Combobox）。TS: 表記の切り替え | 150〜250ms（✅ STANDARDS.md）。iPhone の幅ではポップオーバーを使わない（✅ [HIG Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers)） |
| Bento Grid（ベントー） | 大小のタイルを弁当箱のように並べる | 機能が4〜8個で重要度に差がある要約 | OM: ホームに使うかは相談（写真一覧には使わない）。KR: ダッシュボードにあり得る。TS: 学習ホームにあり得る | 4〜8個（❓）、タイルの大きさは4種類まで（❓） |
| FAB（浮かぶ丸いボタン） | 右下に浮かぶ、いちばん大事な操作のボタン | 「追加」など1つの主な操作 | OM: 決定済みの右下の黒い ＋。KR: Web では不要。TS: 不要（「復習を始める」の大きなボタンで足りる） | 同時に1つの操作だけ（✅ Android）、44pt 以上（✅ HIG） |
| Segmented control（セグメント、切り替えボタン） | 2〜5個のつながったボタンで見方を切り替える | 同じ物の見方の切り替え | OM: 思い出の切り替え、カレンダーの「予定／思い出」（決定済み）。KR: チャートの期間、表の密度。TS: 練習のモード | iPhone では約5個まで（前の調査のノート。今回は確かめ直していない） |
| Chips／Filter pills（チップ、丸い絞り込みボタン） | 丸い小さなボタンで条件を足したり外したりする | 絞り込み | OM: 思い出の絞り込み（決定済み）。KR: 口座・期間。TS: 品詞・レベル | — |
| Command palette（コマンドパレット） | キーボードで呼び出し、文字で探して実行する窓 | パソコンで何度も使う道具 | KR: 中心の近道。OM・TS: 不要 | 開閉は動かさない（✅ STANDARDS.md） |
| Toast／Snackbar（トースト、スナックバー） | 画面の下に短く出て消えるお知らせ | 保存した、送れなかった、元に戻す | OM: 「消しました・元に戻す」。KR: 通知の成立。TS: レッスン中は使わない | 3秒＋0.3秒（✅ web.dev）、4000ms・同時に3枚（✅ Sonner）、4〜10秒（❓ Material） |
| Data table（データ表） | 行と列の表 | 数字の比較、並べ替え | KR: 取引と成績。OM・TS: ほぼ不要 | 列見出しで並べ替え、行の色を交互に（✅ HIG Lists and tables） |
| Map＋Cluster＋Sheet（地図、ピンのまとめ、下の板） | 重なったピンを数でまとめ、押すと下に場所カード | 写真の場所 | OM: マップのおすすめ案 | 重なるピンはまとめる、選んだピンを区別する、iOS では場所カードをシートで（✅ HIG Maps） |
| Chat（チャット、会話） | 吹き出しが時間の順に並ぶ | ふたりの会話 | OM: トーク（決定済み）。KR: AI 分析の会話を作るなら。TS: 会話の練習 | 結果の近くで直す・やり直す（✅ HIG Generative AI、AI の場合） |
| Load more／Infinite scroll（もっと見る、無限スクロール） | 続きを読み込む方法 | 長い一覧 | OM: 写真は続けて、トークは上へ自動。KR: 取引はページ送り。TS: 単語は「もっと見る」 | 「もっと見る」が最も好評（❓ Baymard） |
| Empty state（空の画面） | まだ何もないときの画面 | 最初の1回 | 3つとも、次の一歩を書く | ✅ HIG Writing |
| Pull to refresh（引っ張って更新） | 一覧を下に引いて新しくする | 新しい物が届く一覧 | OM: トーク・思い出。ただし自動でも更新する | 自動でも更新する（✅ HIG Progress indicators） |

### 5-2. 動き（モーション）

| 動き | 日本語の説明 | 向いている場面 | 3つのアプリでの使いどころ | 数値（ノートにあるもの） |
|---|---|---|---|---|
| Fade（フェード） | ふわっと出る・消える | 中身の入れ替え、動きを減らす設定の代わり | OM: タブの中身。KR: チャートの切り替えに 120〜150ms（判断）。TS: カードの代わり | 入る 400／出る 150ms（✅ Material）、0.3秒（✅ web.dev のトースト） |
| Slide／Push（スライド、押し出し） | 横や下から入ってくる | 階層を進む・戻る | OM: 写真の左右送り。TS: レッスンの次へ | iOS の push 540ms・`(0.32,0.72,0,1)`（✅ Ionic） |
| Shared axis（同じ向きに少しずれる切り替え） | 少しだけ横にずれながら入れ替わる | 月や手順の前後 | OM: カレンダーの月を 24px＋フェード 220ms。TS: 手順を 30px・300ms（どちらも判断） | — |
| Zoom／Container transform（ズーム、カードが広がる） | 小さな物が広がって次の画面になる | 一覧から詳細へ | OM: カレンダーの日付からその日へ（相談） | 入る 500／戻る 400ms（✅ Material） |
| Shared Element Transition（共有要素の切り替え） | 同じ物が2つの画面をまたいでつながる | 写真の一覧から写真の画面へ | OM: 写真を開く・閉じる（いちばん効く場面） | 400ms・`(0.32,0.72,0,1)`（判断。元は ✅ Ionic）。Safari 18 から（✅ BCD） |
| Fade through（入れ替わるフェード） | 一度消え、少し大きくなりながら出る | 関係の薄い画面の切り替え、タブ | OM: タブを控えめに（出る 90ms・入る 160ms、判断） | 450ms、92% から（✅ Material） |
| Sheet（シートのせり上がり） | 下から板が上がる | 投稿、場所カード | OM: ＋ から投稿のシート | 500ms（✅ Ionic・Vaul）、閉じる目安は速さ 0.4・距離 25%（✅ Vaul） |
| Card modal（後ろが縮むシート） | 後ろの画面が少し縮んで奥へ下がる | iOS らしい重ね方 | OM: 派手になりやすいので使わない案（判断） | 0.915 倍（✅ Ionic）、Material は 0.85 倍（✅） |
| Press feedback（押した反応） | 押した瞬間に少し縮む・色が変わる | すべての押せる物 | 3つとも | `scale(0.97)`・160ms（✅ STANDARDS.md）、色の層 8/10/10/16%（❓） |
| Ripple（リップル、波紋） | 押した所から波紋が広がる | Android らしさを出すとき | 3つとも使わない案（iPhone 優先と合わないため、判断） | 出典なし |
| Skeleton Loading（スケルトン） | 中身の形だけ灰色で先に見せる | 形が決まった読み込み | OM: 一覧の最初。KR: 表の行 | 体感はくるくるより長いという実験（❓ Viget） |
| Spinner／Progress（くるくる、進み具合のバー） | 待ち時間の表示 | 長さが分からない／分かる待ち | OM: 大きな写真の送信は何％で。TS: 発音の判定中 | 途中で形を変えない（✅ HIG）。300ms たっても終わらないときだけ出す（判断、元は ❓ React） |
| Stagger（スタッガー、時間差） | 一覧を少しずつずらして出す | 最初の表示だけ | OM: 使わない案。TS: 選択肢の登場 | 1つごとに 30〜80ms（✅ STANDARDS.md） |
| Spring（スプリング、ばね） | 指を離した勢いを引き継いで止まる | 指で動かした物の戻り | OM: 写真の送りを弾まずに。TS: カードを払う | Apple の既定 0.55/1.0（✅）、0.5/0.3 → 157.9/17.6（✅） |
| Value flash（数字の色の点滅） | 値が変わった瞬間だけ色を付けて消す | 更新され続ける数字 | KR: 価格と損益 | 400〜600ms で消す（判断） |
| Number roll（数字が回る） | 桁がくるっと入れ替わる | 1日に数回変わる数 | KR: 今日の損益。TS: 連続日数 | NumberFlow 6.2KB（✅ 実測） |
| Card flip（カードをめくる） | 立体的に裏返す | 単語カードの表と裏 | TS | 350ms（判断） |
| Swipe deck（カードを払う） | 指で左右に払って評価する | 覚えた／まだ | TS | 速さが約 0.11 を超えたら飛ばす（✅ STANDARDS.md） |
| Shake（ゆれ） | 左右に小さく揺れる | 間違い | TS | 出典なし（±6px・300ms は判断） |
| Confetti（紙吹雪） | お祝いの粒が舞う | まれな節目だけ | TS: 節目。OM: 記念日に使うかは相談。KR: 使わない | canvas-confetti 1.9.4（✅）、動きを減らす設定で止めるのは明示が要る（✏️ ✅ 既定は止めない → toolbox/08） |
| Typing indicator（入力中の点） | 相手が入力中に点が揺れる | 会話 | OM: 使うかは相談 | 1.2秒で順番に（判断） |

### 5-3. 数値の早見表

| 項目 | 数値 | 印 |
|---|---|---|
| 押した見た目を出すまで | 100ms 以内 | ✅ web.dev RAIL |
| 押してから次の描画まで（INP） | 良い 200ms 以下、要改善 200〜500ms、悪い 500ms 超 | ✅ web.dev INP |
| 応答の3つの限界 | 0.1秒／1秒／10秒 | ❓ NN/g |
| Doherty のしきい値 | 400ms | ❓ Laws of UX |
| 押せる大きさ（iOS） | 44×44pt（最小 28×28pt）。間隔は枠ありで約 12pt、枠なしで約 24pt | ✅ HIG |
| 押せる大きさ（WCAG） | 24×24 CSS px（AA）、44（AAA） | ✅ WCAG 2.5.8／2.5.5 |
| 文字（iOS） | 本文の既定 17pt、最小 11pt | ✅ HIG |
| コントラスト | 文字 4.5:1（大きい文字・太字 3:1）、部品とアイコン 3:1、選んだ枠 2px・3:1 | ✅ WCAG・HIG |
| 横スクロールなし | 幅 320px で読める（地図と表は例外） | ✅ WCAG 1.4.10 |
| UI の動きの長さ | ふつう 300ms 未満。ツールチップ 125〜200、ドロップダウン 150〜250、モーダル・ドロワー 200〜500ms | ✅ STANDARDS.md |
| iOS らしい曲線と長さ | `cubic-bezier(0.32,0.72,0,1)`。push 540ms、シート 500ms | ✅ Ionic |
| Apple の標準のばね | response 0.55・dampingFraction 1.0（iOS 17 から） | ✅ Apple |
| ばねの換算 | duration 0.5・bounce 0.3 → stiffness 157.9・damping 17.6 | ✅ Apple |
| Motion と Apple の換算 | visualDuration ≒ duration ÷ 1.2。指定なしの横・縦の動きは約12%行き過ぎる | 判断（計算） |
| トーストの表示時間 | 3秒＋0.3秒（web.dev）、4000ms（Sonner）、4〜10秒（Material） | ✅／✅／❓ |
| 下のナビの数 | 3〜5個 | ✅ Android |

## 6. OUR MEMORY：小さな反応で「相手がいる」を感じさせ、iPhone のくせに備える

OUR MEMORY は、2026-12-10 のご決定で見た目と骨組みが決まっています。太い黒の Zen Kaku Gothic New、白い角丸カード（24px）、浮いたカプセル型のタブバー、黒いボタンと右下の黒い ＋、ホームの上だけの淡いピンクと薄紫のグラデーション、地の色 #FDFBF8 です。タブはホーム・思い出・トーク・カレンダー・マップの5つです。思い出は正方形の3列と灰色の切り替えボタンと丸い絞り込みボタン、写真の画面は白い画面に大きな角丸カードと下のリアクション・コメント・固定の入力欄、トークは LINE のような1つの会話、カレンダーは「予定／思い出」の切り替えです。マップは検討中で、写真のピン・まとめ・下の板の案をおすすめしています。動きは「派手な動きは使わない」のまま、全ページが決まってからお客様と決めます。下の表は、この骨組みに差し込める引き出しです。

| 番号 | 場面 | アイデア（引き出し） | 元になった事実 |
|---|---|---|---|
| M1 | 全体 | 見出し用に Zen Kaku Gothic New の 700（と 900）、タイ語の Anuphan の太い字を読み込む。タイ語の見出しは行間 1.5 以上 | 今は 400/500 だけ（✅ fonts.ts）。太字は合成の可能性（判断）。タイ語は記号が上下に重なる（✅ W3C） |
| M2 | 全体 | 白い地と白いカードの境目に、1px の線か薄い影の決まり（`--line`・`--shadow-card`）を作る。色の名前を ivory から役割名（bg・surface・ink・line）へ重ねる | ivory の名前と中身のずれ（✅ globals.css）。地とカードの差が小さい（判断） |
| M3 | タブバー | 各タブ 44pt 以上。下から `calc(12px + セーフエリア)` 浮かせる。スクロールで縮めない。最後のカードがタブに隠れない下の余白を取る | 44pt（✅ HIG）。iPhone の既定は縮めない（✅ SwiftUI）。今のトーストは `calc(84px + セーフエリア)`（✅ globals.css） |
| M4 | ＋（FAB） | 読み上げ用の名前（「追加」）、タブバーとの間隔、押した反応を付ける。＋を押したまま動かして、離した所で追加先を決める近道は上級者向けの案 | 同時に1つの操作（✅ Android）、間隔（✅ HIG Accessibility）、Things の Magic Plus（❓ [Cultured Code](https://culturedcode.com/things/features/)） |
| M5 | 写真の画面 | 下に固定した入力欄は、fixed をやめて縦並びの最後に置き、`visualViewport` で補正する。入力中はタブバーを隠す | iOS 26 のキーボードとセーフエリアの不具合報告（❓ Apple Forums・WebKit） |
| M6 | 写真の画面 | ダブルタップは拡大のままにする。リアクションは長押しか、写真の下の決まった列で付ける | 長押しで反応する作法（✅ Tapback）、拡大との取り合い（判断） |
| M7 | トーク・写真 | リアクションは1人1つ、同じものを押すと消える、重なりを押すと誰か分かる。右スワイプで返信。どれも「⋯」からも同じことができる | iMessage（✅）、ドラッグ以外の手段（✅ WCAG 2.5.7） |
| M8 | リアクション | 数は出さず、「どちらが付けたか」だけを出す | Locket の「数えない・記録しない」（✅） |
| M9 | トーク | 送ったらすぐ吹き出しを出し、送信中→送信済→既読と変える。電波がなければ「つながったら送ります」と見た目を変える。iPhone は裏で同期できないので、端末に順番待ちを保存し、開いたときに送る | Offline UX（✅ web.dev）、楽観的 UI（❓ Instagram・React）、Background Sync なし（❓） |
| M10 | 通知 | 通知の中身は既定で「新しいメッセージ」だけ（出すかは設定で）。バッジは未読のトークだけ。許可は最初のメッセージを送ったあとに、自前の説明→本物の許可の順 | HIG Notifications（✅）、WebKit（✅）、web.dev の二段構え（✅） |
| M11 | 削除 | 写真・メッセージ・リストの削除は確認なしで「元に戻す」を長めに出す。ゴミ箱からの完全削除と、相手の画面からも消える操作だけ2段の確認 | HIG Feedback・Undo（✅）、取り返しの難しい操作は2回確認（✅ HIG Accessibility）、操作付きは自動で消さない（❓ Flutter） |
| M12 | 今日の質問・ひとりごと | 答えなくても罰も催促もなし。続いた日数を出すなら、休んでも切れない形に | Apple のリング（✅）、Duolingo への反発（❓）、既読無視の負担（❓） |
| M13 | カレンダー | ペアにした時点で共有済み（設定も同期もいらない）。日付を押すとその日のシートが下から出る | Between（✅）、別の画面に移らないピッカー（✅ HIG Pickers） |
| M14 | 生理 | 相手に見せる範囲を選べるように（全部／予定日だけ／見せない）。通知に中身を出さない | Google フォトの範囲の選択（✅）、機微な情報を通知に入れない（✅ HIG Notifications）、適用は判断 |
| M15 | マップ | 写真のピン＋数でまとめる＋下の場所カード。選んだピンをはっきり区別する。サムネイルを押すとその場所の全部。「位置情報のない写真は地図に出ません（◯枚）」と書く。地図と一覧を切り替えられる | HIG Maps（✅）、Apple 写真（✅）、地図と一覧の往復（❓ Airbnb） |
| M16 | ホーム | 軽い要約をカード3〜5枚で（次の予定、今日の質問、未読、相手から届いた最新の1枚）。週に1文のまとめ | 1文の要約（✅ HIG Charting data）、ホームに届く写真（✅ Locket）、枚数は判断 |
| M17 | 旅行・リスト・Wiki | 旅行を「まとめ役」にして、写真・予定・場所・リストをつなぐ。リスト・Wiki・チェックリストの型を変えても中身が消えない | OOUX（❓）、Notion の Turn into（✅） |
| M18 | 検索 | 検索の範囲（思い出・トーク・Wiki）を示し、最近の検索を出し、履歴は消せるように | HIG Searching（✅） |
| M19 | 開き直し | アプリを開き直したら、前の画面とスクロールの位置に戻す | HIG Launching（✅） |
| M20 | 動き（あとで相談） | 3章のトークン案と 5-2 を出発点にする。写真を開く共有要素 400ms、タブは控えめなフェード、シート 500ms、動きを減らす設定ではフェードだけ。Motion を使うなら `bounce: 0` を書く。Safari 27 より前で HDR の色を確かめる | 3章の出典（✅）、Next.js の手引き（✅）、WebKit（✅）、値は判断 |
| M21 | 文字 | 日本語の見出しに `text-wrap: balance`、本文に `pretty`、行頭の禁則に `line-break: strict` | BCD（✅） |

**まず相談したいこと（OUR MEMORY）**

| 番号 | お客様への質問 | 選べる案 |
|---|---|---|
| 1 | 見出しの太い字を正式に読み込みますか | A: 700 だけ ／ B: 700 と 900 ／ C: 今のまま |
| 2 | 写真へのリアクションは、どう付けたいですか | A: 長押し ／ B: 写真の下の決まった列 ／ C: 両方 |
| 3 | リアクションの数を見せますか | A: どちらが付けたかだけ ／ B: 数も出す ／ C: 何も出さない |
| 4 | トークの「既読」を出しますか | A: 「既読」と時刻 ／ B: 小さな印だけ ／ C: 出さない |
| 5 | 通知にメッセージの中身を出しますか | A: 「新しいメッセージ」だけ ／ B: 最初の数文字も ／ C: 設定で選ぶ |
| 6 | 今日の質問の「続いた日数」を出しますか | A: 出さない ／ B: 出す（休んでも切れない） ／ C: ふたりの合計だけ |
| 7 | 生理の記録を、相手にどこまで見せますか | A: 全部 ／ B: 予定日だけ ／ C: 見せない（本人が選ぶ） |
| 8 | マップに、位置情報のない写真の数を出しますか | A: 出す ／ B: 出さない |
| 9 | ホームに何を、何枚並べますか | 例: 次の予定・今日の質問・未読・相手から届いた1枚・週のまとめから選ぶ |

## 7. KR EDGE：速さと「いつもの自分との比較」で、判断を助ける

KR EDGE は、Next.js の Web の道具箱と、デスクトップの Terminal（Electron 38、Vite、React）の2つの面を持ちます。データが多く、キーボードをよく使います。ソースを読むと、Web は `bg・surface・ink・profit・loss` などの役割の名前で色を持ち、Terminal は本文が 12px で、ローソク足の色を A（緑の上げ・赤の下げ）と B（青の上げ）で切り替えられ、売りは赤・買いは青に固定されています（✅ `kr-edge/src/app/globals.css`、`terminal/src-next/theme.css`）。つまり色の源が2つあります。下の表は、この土台に差し込める引き出しです。

| 番号 | 場面 | アイデア（引き出し） | 元になった事実 |
|---|---|---|---|
| K1 | 全体 | コマンドパレット（Cmd+K）で、道具・通貨ペア・口座・設定を文字で呼ぶ。開閉は動かさない | Superhuman・Linear（❓）、1日100回以上は動かさない（✅ STANDARDS.md） |
| K2 | 速さ | 取引データを端末側に持ち、絞り込みと並べ替えを 100ms 以内に。画面の外の重いグラフは、見えてから描く | RAIL（✅）、Vercel の 270→90ms と遅れて描く工夫（✅） |
| K3 | いつもの自分 | 直近7日を28日と比べ、「かなり少ない〜かなり多い」の5段階の言葉で示す。2つ以上が外れたときだけ知らせる | Apple の Vitals・Training Load（✅） |
| K4 | 振り返り | 決済のあとに1回押すだけで「自信」や「きつさ」を1〜10で記録し、成績との関係を見る | Training Load の 1〜10 の自己評価（✅） |
| K5 | グラフ | グラフの上に1文の要約。棒グラフは縦軸を0から。色だけで区別しない。操作しなくても値が読める | HIG Charts・Charting data（✅） |
| K6 | お祝い | 取引に紙吹雪や派手な音を付けない。記録を続けた節目などだけ、静かに示す | Robinhood の撤去（❓）、重い行為には祝わない（判断） |
| K7 | 口座 | 口座は「移動先」ではなく「絞り込み」にする。同じページのまま「全口座／口座A」を1回で切り替える | Vercel の Projects as filters（✅） |
| K8 | Terminal | 画面の並び（レイアウト）に名前を付けて保存・切り替えできるように | TradingView の名前付きレイアウト（❓ [TradingView](https://www.tradingview.com/support/solutions/43000692404-layouts-charts-drawings-indicators-and-their-interaction/)） |
| K9 | 数字の更新 | 値はすぐ変え、上がった・下がったの色を一瞬だけ付けて 400〜600ms で消す。位置は動かさない。数字は等幅にする | 業務の画面は「きびきび」（✅ STANDARDS.md）、値は判断 |
| K10 | 色 | 上げ下げ・損益・売買を別々の色の名前にする。A/B の切り替えは残し、符号（+/−）と ▲▼ を必ず並べて書く | 今の A/B（✅）、国や市場で赤と緑の意味が違う（❓ Bloomberg）、色だけで区別しない（✅ HIG Charts） |
| K11 | 色の源 | Web と Terminal の色を、共通の `tokens.css` 1つから取る。生の色コードを書いたら機械で止める | 色の源が2つ（✅）、Terminal の「ここ以外で色の数字を書かない」というコメント（✅） |
| K12 | 表 | 列見出しで並べ替え、列の幅を変えられ、行の色を交互に。密度は「ゆったり 40px（既定）／詰める 32px」 | HIG Lists and tables（✅）、Carbon・Cloudscape（❓） |
| K13 | 状態 | マウスを乗せた行・選んだ行・キーボードの位置を、別の見た目に（薄い背景／左の縦線と背景／輪郭線）。キーボードの枠は 2px・3:1 で、隠れない | WCAG 2.4.11・2.4.13（✅） |
| K14 | 取り込み | ファイルの取り込みは「読み込み（何％）→ 確認（何件・重複）→ 取り込み」の3段。くるくるからバーに形を変えない | HIG Progress indicators（✅）、段の分け方は判断 |
| K15 | 状態の表示 | 処理中やエラーを、ブラウザのタブの小さなアイコンで見せる | Vercel 2019（✅） |
| K16 | AI 分析 | 結果の近くで直す・やり直すができるように。生成中は何をしているかを具体的に書く | HIG Generative AI（✅） |

**まず相談したいこと（KR EDGE）**

| 番号 | お客様への質問 | 選べる案 |
|---|---|---|
| 1 | コマンドパレットを入れますか。どのキーで呼びますか | A: Cmd/Ctrl+K ／ B: 別のキー ／ C: 入れない |
| 2 | 「いつもの自分」と比べる期間と指標は | 期間 A: 7日対28日 ／ B: 30日対90日。指標の例: 取引回数・平均ロット・平均損失・保有時間・連敗数 |
| 3 | 上げ下げの色の既定はどちらにしますか | A: 緑の上げ（今の A） ／ B: 青の上げ（今の B） |
| 4 | 表の詰め具合の既定は | A: ゆったり ／ B: 詰める |
| 5 | 数字が変わったときに色を一瞬付けますか | A: 付ける ／ B: 付けない ／ C: 設定で選ぶ |
| 6 | Terminal に名前付きのレイアウトは要りますか | A: 要る ／ B: 今は要らない |

## 8. タイスタ：その場の正誤と、休んでも切れない続ける仕組み

タイスタは、shadcn/ui（new-york）と Radix、Tailwind 4.3.3、Next.js 15.5.26、アイコンは lucide-react で作られています（✅ `study-language/components.json`、`package.json`）。色・文字の決まりは3層のトークンで整理され、正誤は「アイコン＋文字＋色」の3つで伝え、タイ語の行間は 1.6 以上、「読みを表示」ボタンは 44px です（✅ `study-language/docs/DESIGN_SYSTEM.md`）。土台はすでに大手と同じ型なので、引き出しは主に「学ぶ流れ」と「続ける仕組み」です。

| 番号 | 場面 | アイデア（引き出し） | 元になった事実 |
|---|---|---|---|
| T1 | 正誤 | 答えた瞬間に、選んだ場所で正誤を出す（色＋✓/✗＋文字）。100ms 以内、通信を待たない。次のカードと音声は先に読み込む | RAIL（✅）、近くで伝える（✅ HIG Feedback）、先に読み込む（❓ Instagram） |
| T2 | 単語 | 文の中の単語を押すと、意味と発音が下のシートに出る。タイ語は空白がないので `Intl.Segmenter` で単語に分ける | 単語の意味が押して見られないという Ling への不満（✅ [App Store: Ling](https://apps.apple.com/us/app/id1299519848?l=en-us)）、W3C（✅）、Segmenter（✅） |
| T3 | 表示の段階 | タイ文字・読み・意味を、段階的に出したり消したりできる | タイ文字も出してほしいという声（✅ Ling のレビュー）、段階的開示（❓） |
| T4 | 声調 | 自分の声と手本の音の高さを、線で並べて見せる | 5つの声調の音声認識（✅ Ling）、音の高さの線（❓ [声調アプリ](https://apps.apple.com/us/app/id1064086189)） |
| T5 | 復習 | 評価は2つのボタン（覚えた／まだ）でもよい。カードを指で払っても評価でき、ボタンでも同じことができる | Anki の「2つだけでよい」（❓ [Anki Manual](https://docs.ankiweb.net/studying.html)）、払う目安（✅ STANDARDS.md）、WCAG 2.5.7（✅） |
| T6 | 5分モード | 1回5分、キーボードを使わずタップ中心で終わる練習 | Drops（✅ [App Store: Drops](https://apps.apple.com/us/app/learn-japanese-drops/id1227950969)） |
| T7 | 間違えた語 | 最近間違えた語を、自動で練習に戻す | Ling の練習の仕組み（✅） |
| T8 | 続ける仕組み | 連続日数と「お休み」（休んでも切れない）を最初から。毎日の目標と連続記録を分け、曜日ごとに目標を変えられる | Apple のリング（✅）、Duolingo の実験（❓） |
| T9 | 罰なし | 間違いの回数で学習を止めない（回数の制限を作らない） | Duolingo のエナジーへの反発（❓） |
| T10 | お祝い | 7日・30日・レッスン完了などの節目だけ。動きを減らす設定で止める指定を明示する | まれな場面だけ楽しく（✅ STANDARDS.md）、canvas-confetti の既定（✏️ ✅ 止めない → toolbox/08） |
| T11 | 音 | 効果音と発音が、消音スイッチでどうなるかを決める（実機で確かめる） | `navigator.audioSession`（❓） |
| T12 | バッジと通知 | 今日の復習の残りを、アイコンのバッジに出す。通知の許可は最初のレッスンのあとに | WebKit（✅）、web.dev の二段構え（✅） |
| T13 | マイク | 発音の練習を始めるときに、なぜマイクが要るかを先に説明してから許可を出す | 通知の二段構え（✅ web.dev）を応用（判断） |
| T14 | 文字と動き | タイ語の行間 1.6 以上は今のまま。タイ文字を含むカードの拡大は 1.04 くらいまでに抑える | DESIGN_SYSTEM（✅）、記号が重なる（✅ W3C）、値は判断 |
| T15 | 入力のある問題 | 下に固定した主ボタンは、書き取りなど入力のある画面では fixed をやめ、縦並びの最後に置く | iOS 26 の不具合報告（❓） |
| T16 | 時間制限 | 早押しや時間制限は、オフにできるように | 時間で消える UI を最小限に（✅ HIG Accessibility） |
| T17 | 振り返り | 週に1文の要約と小さなグラフ。押すと同じ見た目の大きなグラフ | HIG Charting data（✅） |

**まず相談したいこと（タイスタ）**

| 番号 | お客様への質問 | 選べる案 |
|---|---|---|
| 1 | 復習の評価ボタンはいくつにしますか | A: 2つ（覚えた／まだ） ／ B: 4つ ／ C: 設定で選ぶ |
| 2 | 連続日数の「お休み」は、どう使えるようにしますか | A: 月に数回まで ／ B: 曜日を決めて休み ／ C: 連続日数を出さない |
| 3 | 読みの表記の既定は | A: ローマ字 ／ B: カナ ／ C: 両方 |
| 4 | お祝いの強さは | A: 節目だけ紙吹雪 ／ B: 文字と色だけ ／ C: なし |
| 5 | 消音スイッチがオンでも発音を鳴らしますか | A: 鳴らす ／ B: 鳴らさない ／ C: 設定で選ぶ |
| 6 | アイコンのバッジに復習の残りを出しますか | A: 出す ／ B: 出さない |

## 9. この調査の限界

このセッションのネットワークでは、読めなかったサイトがあります。nngroup.com、m3.material.io、www.w3.org、developer.mozilla.org、linear.app、figma.com、lawsofux.com、motion.dev、react.dev、emilkowal.ski、blog.duolingo.com、tailwindcss.com、ui.shadcn.com、designtokens.org、fluent2.microsoft.design、baymard.com、smashingmagazine.com、techcrunch.com、theverge.com、bloomberg.com、macrumors.com、9to5mac.com、help.line.me、lycorp.co.jp、bundlephobia.com などです。WCAG は GitHub の原稿（w3c/wcag）で、ブラウザの対応表は GitHub の互換データ（mdn/browser-compat-data）で代わりに確かめました。それでも NN/g、Material 3 のサイト、Laws of UX、Duolingo、Linear、Figma の数値や主張は、検索の抜粋（❓）にとどまっています。とくに、応答時間の3つの限界、Doherty の 400ms、Material の色の層の濃さ、スケルトンの実験、Duolingo の継続率、カードソートの人数、ベントーの目安は、元の本文で確かめ直す余地があります。

利用者のテストはしていません。3つのアプリごとの値（長さ・曲線・閾値・枚数など）は、出典の値を出発点にした私の案です。iPhone のホーム画面版（iOS 26 と 27）、Android、Windows の実機で触って直す必要があります。iOS 26 のキーボードとセーフエリアの不具合、`:active` のくせ、振動ができないこと、裏で同期できないことは、開発者の報告や対応表の抜粋に頼っていて、Apple の公式な説明は見つかっていません。iOS 27 で写真アプリや Safari の `:active`・振動がどう変わったかも、調べきれていません。KR EDGE とタイスタのソースは、色・文字・部品の土台の部分だけを読みました。ライブラリの大きさは今回の測り方（1つの入口だけ、gzip 後）による値で、公式の数字とは違うことがあります。リップル（Ripple）の数値は、ノートに出典がありません。

## 結論

3つのアプリの違いは、見た目より「その操作を1日に何回するか」と「その操作がどれだけ重いか」にあります（判断）。この2つで並べると、同じ引き出しから違う答えが出ます。KR EDGE の操作は回数が多く、お金がかかる重いものです。だから動かさず、速くし、祝わず、いつもの自分との比較で静かに知らせるのが合います。タイスタの操作は回数が多く、軽いものです。だから正誤はその場で速く返し、まれな節目だけを楽しくし、休んでも切れない仕組みで続けやすくします。OUR MEMORY の操作は回数は多くありませんが、ふたりの思い出という意味で、気持ちの上では重いものです。だから派手な動きより、押した所で取り消せる安心と、数を出さない小さな反応で「相手がいる」と感じられることが効く、と考えます。

もう1つの気づきは、いちばん大きな危険がデザインの好みではなく、iPhone のホーム画面版の Web アプリのくせ（キーボードとセーフエリア、押した状態、通知の許可、裏の同期）にあることです（判断）。どの案を選んでも、ここで崩れると使いにくく感じます。案を決める前に、実機で触れる小さな試作で確かめるのが近道です。どの引き出しを開けるかは、お客様と一緒に決めます。
