# 思い出の写真・動画を「感情に寄りそい、静かに」見せる名前つきパターン集（Memory presentation patterns）

> 作成: 2026-12-10 / 範囲: 思い出の見せ方のパターン（再提示・物語の形式・見た目の比喩・静かな表示・ふたり向け・つらい思い出への配慮）
> 対象: OUR MEMORY（ふたりで写真・動画を**見るだけ**の PWA。2026-12-10 のご決定で、写真のメモ・出来事の文章・アルバムの説明など「書く機能」はすべて削除）
> **調べ方と限界**: WebSearch だけを使いました。WebFetch は research.facebook.com・cmci.colorado.edu・calmtech.com の3か所で名前解決に失敗しました（このセッションのネットワーク制限）。そのため、ほかのサイトの取得は試していません。**このノートの出典は、すべて検索結果の抜粋・要約に基づきます。論文の本文やヘルプページの全文は読めていません。** 本文を読む必要があるものは各節の「Gaps」に書きました。
> 記号: ✅ 複数の出典で一致 / ❓ 未確認、または出典どうしが食い違う / （推論）= 出典のない設計上の判断 / 適合: ◎ good・△ maybe・✕ poor
> 古い情報には（2014年）のように年を付けました。特定の製品と強く結びついたパターンや機能名は、その旨を書いています（まねしない・自分たちの機能名にしないため）。

**早見表（全パターン）**

| 記号 | パターン（英語名・別名） | 日本語名 | 適合 |
|---|---|---|---|
| P1 | On This Day / N years ago today / Flashback | ◯年前の今日・この日の思い出 | ◎ |
| P2 | Featured photo of the day / Featured Photos | 今日の一枚・おすすめの写真 | ◎ |
| P3 | Curated highlights / Auto-generated memories | 自動でまとめた思い出・ハイライト | △ |
| P4 | Recap / Year in review | 1年のふりかえり・まとめ | △ |
| P5 | Anniversary countdown | 記念日カウントダウン | ◎ |
| P6 | Memory notifications | 思い出の通知 | ✕（プッシュ）/ △（アプリ内） |
| P7 | Serendipitous (random) resurfacing | 偶然の再会・ランダムな再提示 | ◎ |
| S1 | Stories format（tap-through, progress segments） | ストーリーズ形式 | △ |
| S2 | Slideshow with music / Memory movie / Montage | 音楽つきスライドショー・思い出のムービー | ◎（名前に注意） |
| S3 | Ken Burns effect（pan and zoom） | ケン・バーンズ効果 | ◎（控えめに） |
| S4 | Cinematic / 2.5D depth / parallax photo | 立体風の写真・視差効果 | ✕ |
| S5 | Title card / Chapters | タイトルカード・章立て | ◎ |
| S6 | Timeline / Chronicle | 年表・時間軸 | ◎ |
| S7 | Journal-like layout（diary page） | 日記風・手帖風の配置 | ◎（文章なしで） |
| V1 | Scrapbook / Collage | スクラップブック風・コラージュ | △ |
| V2 | Polaroid / Instant-film frame | ポラロイド風・チェキ風 | △（白枠のみ） |
| V3 | Photo mat and frame（passe-partout） | マット・額装・余白 | ◎ |
| V4 | Film strip | フィルムストリップ | ✕ |
| V5 | Stacked prints | 写真の束・重ねたプリント | △ |
| V6 | Paper / grain texture | 紙の質感・粒子 | △（背景だけ） |
| V7 | Skeuomorphic vs flat（soft skeuomorphism） | スキューモーフィズムとフラット | △ |
| V8 | Physical photo feel / Tangibility | 紙の写真らしさ・手触り | ◎（考え方として） |
| A1 | Digital photo frame / Ambient mode / Screensaver mode | フォトフレーム表示・アンビエント表示 | ◎ |
| A2 | Calm technology | カームテクノロジー | ◎（原則） |
| A3 | Slow technology | スローテクノロジー | ◎（原則） |
| A4 | Anti-engagement（no infinite feed, streaks, notification pressure） | 注意を奪う設計を避ける | ◎（必須） |
| A5 | Auto-rotating hero / carousel | 自動で切り替わる見出し画像 | △（一時停止つきで） |
| C1 | Two-person private space | ふたりだけの空間 | ◎ |
| C2 | "Together since" day counter | 付き合って◯日・一緒に過ごして◯日 | ◎ |
| C3 | Partner's new photos indicator | 相手の新着 | ◎（数字のバッジなし） |
| C4 | Gentle notifications | 穏やかな通知 | △ |
| C5 | Co-authored memories | ふたりで作る思い出 | △ |
| C6 | Pandora's box / Put-away mode | しまっておく箱 | ◎（安全のため） |
| K1 | Hide person / Show less / Block | 人物を表示しない・一部表示・ブロック | △ |
| K2 | Hide dates / date ranges | 日付・期間を非表示 | ◎ |
| K3 | Feature less | 表示を減らす・おすすめを減らす | ◎ |
| K4 | Turn off featured content / holiday events | おすすめを表示しない・祝日のイベント | ◎ / △ |
| K5 | Snooze / Take a break | しばらく出さない | ◎ |
| K6 | Remove and regenerate | 除いて作り直す | △ |
| K7 | Ask first / Don't pre-fill（empathetic design） | 先に見せない・開くまで待つ | ◎ |
| K8 | Negative-memory classifier | つらい思い出の自動判定 | ✕ |

---

## 1. 再提示（Resurfacing）: ◯年前の今日・今日の一枚・自動の思い出・1年のふりかえり・カウントダウン

### Takeaway
「◯年前の今日」型の再提示は、主要な写真アプリと SNS の定番になっています。振り返りは幸福感を高めるという研究がある一方、元恋人・亡くなった人・つらい日を予告なく出すことが、くり返し害として報告されています。各社は「人・日付を隠す」「減らす」「全部オフ」「通知だけ止める」で対処しています。OUR MEMORY には、日付による単純な規則で選び、通知で押しつけず、隠す操作を最初から用意するやり方が合います。

### Cited Findings

#### P1. On This Day / N years ago today / Flashback（◯年前の今日）
- **別名**: Anniversary resurfacing、Flashback card、Memories（各社共通の総称）。日本語: 「◯年前の今日」「この日の思い出」「思い出」
- **説明**: 過去の同じ月日に撮った写真を、画面上部やカードで見せる。年ごとに束ね、「1年前・2年前…」と順に見せることが多い。
- **使っている製品**: 主要なスマートフォンの写真アプリ、SNS。
  - 大手の写真アプリは2019年9月、ギャラリー上部に「ストーリーズ」形式の丸いアイコンを置き、1年ごとに1つのストーリーにした（右をタップで進む全画面表示）✅ — [TechCrunch 2019](https://techcrunch.com/2019/09/12/google-photos-adds-a-time-traveling-version-of-stories-plus-more-sharing-and-printing-options) / [Engadget 2019](https://www.engadget.com/2019-09-12-google-photos-memories-messaging-prints.html) / [9to5Google 2019](https://9to5google.com/2019/09/12/google-photos-memories/)（2019年の情報）
  - 別の大手の写真アプリの「メモリー」は2016年から — [Android Authority](https://www.androidauthority.com/wrong-google-photos-memories-3517991/) 🔎❓（抜粋のみ）
  - 「On This Day」は、ある大手 SNS の機能名として強く知られている — [TechRadar](https://techradar.com/news/software/facebook-on-this-day-now-lets-you-block-out-those-bad-memories-1306699)。同じ写真アプリにも以前「On this day」があった — [Android Authority](https://www.androidauthority.com/wrong-google-photos-memories-3517991/) 🔎。→ 一般的な言い方にもなっているが、特定の SNS との結びつきが強い名前。
- **良い点**:
  - 技術を使った振り返り（technology-mediated memory）は思い出し方を変えるが、その変化は適応的で、幸福感を高め、効果は長く続いた — [Konrad, Isaacs, Whittaker, ACM TOCHI 2016（Crossref）](https://api.crossref.org/works/10.1145%2F2934667) 🔎
  - 振り返りアプリ「Echo」の3回の配備（44人、記録と振り返り12,000件以上）で、4つの心理指標で幸福感が改善 — [Isaacs et al., CHI 2013（SRI）](https://sri.com/?p=86326) 🔎
  - 振り返りは気分と幸福感を高める（研究者本人の発言）— [APA Monitor 2019](https://www.apa.org/monitor/2019/03/job-konrad) 🔎
- **問題（研究・記事）**:
  - SNS の運営会社自身の研究（2017年）: 思い出をテーマで分類し、暴力・事故・失敗した事業などの投稿を「NegativeMemories」として扱った。人々は見る思い出をもっと操作したがっていた — [Facebook Research blog 2017](https://research.facebook.com/blog/2017/09/facebook-memories-the-research-behind-the-products-that-connect-you-with-your-past/) 🔎（2017年・古い情報。本文は取得できず）
  - 元恋人の表示についての面接調査（19人、CSCW 2019）で「SNS で一番つらいのは On This Day」という声。ブロックや「Take a Break」を使ってもつらい表示は残った。原因は「交際ステータス」「ブロック済み」のような単純な表現に頼る仕組み — [Pinter et al. 2019（PDF）](https://cmci.colorado.edu/idlab/assets/bibliography/pdf/Pinter2019-upsetcon.pdf) / [CU Boulder Today 2020](https://colorado.edu/today/2020/02/13/how-social-media-makes-breakups-much-worse) / [The Conversation](https://theconversation.com/even-after-blocking-an-ex-on-facebook-the-platform-promotes-painful-reminders-132240) / [BPS Research Digest](https://www.bps.org.uk/research-digest/cant-get-over-your-ex-blame-algorithm) 🔎
  - 亡くなった友人の写真が出て泣いた参加者。その体験は「つらいが意味もあった」（bittersweet）— [Lustig, Konrad, Brubaker, CHI 2022（PDF）](https://cmci.colorado.edu/idlab/assets/bibliography/pdf/Lustig2022.pdf) 🔎
- **対策（各社）**: 人を隠す・日付（期間）を隠す・通知の頻度を選ぶ（なしも可）— [AARP 2024](https://www.aarp.org/home-family/personal-technology/info-2024/facebook-stop-showing-memories.html) / [Daily Dot](https://dailydot.com/?p=140418)。写真アプリでは「設定 > 思い出 > 人物とペットを表示しない / 日付を非表示」— [Google フォト ヘルプ](https://support.google.com/photos/answer/9454489) / [ライフハッカー日本版 2023](https://www.lifehacker.jp/article/2310-how-to-hide-someone-in-your-google-photos-memories/)（詳しくは §6）
- **アクセシビリティ**（推論）: 年の切り替えを左右スワイプだけにしない（「前の年」「次の年」のボタンも置く）。「1年前の今日・日付」は画像の上の文字ではなく、読み上げできるテキストにする。
- **PWA 実装メモ**（推論）: 「今日」は端末のタイムゾーンで決める。OUR MEMORY の「午前4時より前は前日」の規則と同じ基準で月日を比べる。2月29日の写真を平年にどう出すかを決めておく。「月日 → 写真」の索引をサーバー側で作り、1日1回キャッシュする。
- **OUR MEMORY への適合**: ◎ good — すでにある。「この日を表示しない」に加えて「期間で隠す」「しばらく出さない」（§6）を足せば、研究で報告された害に対応できる。

#### P2. Featured photo of the day / Featured Photos（今日の一枚・おすすめの写真）
- **別名**: Photo of the day、Daily pick。日本語: 「おすすめの写真」（大手の写真アプリの日本語表記）、「今日の一枚」
- **説明**: 日付に関係なく、ライブラリ全体から毎日1〜数枚を選んで、アプリの上部やウィジェットに出す。
- **使っている製品**: 主要なスマートフォンの写真アプリ（ウィジェットを含む）。ある大手の写真アプリは、メモリーとおすすめの写真を「For You」とウィジェットに出し、「設定 > 写真 > おすすめのコンテンツを表示」で両方を消せる ✅ — [Apple iPad ユーザガイド](https://support.apple.com/is-is/guide/ipad/manage-memories-and-featured-photos-ipad78e2c094/17.0/ipados/17.0) / [iDownloadBlog 2024](https://www.idownloadblog.com/2024/03/19/turn-off-memories-featured-photos-iphone-mac/) / [iPhone Mania](https://iphone-mania.jp/news-493461/)。この設定は端末ごとに変える必要がある — [iDownloadBlog 2024](https://www.idownloadblog.com/2024/03/19/turn-off-memories-featured-photos-iphone-mac/)
- **良い点**: 日付に縛られず、忘れていた写真に出会える（P7 の研究を参照）。
- **問題**: 選ぶ仕組みは写真の意味を知らない（P3・§6）。
- **アクセシビリティ / 実装**（推論）: 選ぶ規則を「日付の種（seed）」で決めると、同じ日には2人の端末で同じ写真が出て、会話のきっかけになる。
- **OUR MEMORY への適合**: ◎ good — 「流れる写真」の「すべての写真から毎日選ぶ」部分がこれにあたる。

#### P3. Curated highlights / Auto-generated memories（自動でまとめた思い出）
- **別名**: Memories、Highlights、Smart albums。日本語: 「思い出」「メモリー」「ハイライト」
- **説明**: 旅行・人物・季節などで写真を自動でまとめ、題名・表紙・音楽をつけて見せる。最近は AI が題名や筋立てを作る。
- **使っている製品**: 主要なスマートフォンの写真アプリ。
  - 2023年8月、大手の写真アプリが、過去の出来事を AI で整理した「スクラップブックのような」タイムラインの画面を下部ナビに追加。保存・自作・写真の追加と削除・隠す・名前の変更・共有・共同作成ができる — [Google blog 2023](https://blog.google/products/photos/google-photos-memories-view/) / [TechCrunch 2023](https://techcrunch.com/2023/08/15/google-photos-adds-a-scrapbook-like-memories-view-feature-aided-by-ai) 🔎（2023年）
  - 2024年（iOS 18.1）から、ある大手の写真アプリは、文章で説明を入力すると思い出のムービーを作る。あいまいな依頼は断られ、作り直した結果にも関係のない写真が混ざった例がある — [Tom's Guide（試用記）](https://www.tomsguide.com/ai/i-used-apple-intelligence-to-create-a-memory-movie-from-my-photos-heres-how-it-went) / [Tom's Guide（使い方）](https://www.tomsguide.com/phones/iphones/how-to-create-a-memory-movie-with-apple-intelligence-on-your-iphone) 🔎
- **問題**: 2014年、SNS の「1年のまとめ」の試作版に、その年に亡くなった6歳の娘の写真が出た。書いた本人はこれを「Inadvertent Algorithmic Cruelty（意図しないアルゴリズムの残酷さ）」と呼び、「理想的で幸せな利用者」の先を見る共感的な設計（empathetic design）を求めた。運営会社の担当者は謝罪した — [Eric Meyer 2014](https://meyerweb.com/eric/thoughts/2014/12/24/inadvertent-algorithmic-cruelty/) / [PBS NewsHour](https://www.pbs.org/newshour/nation/facebooks-inability-human-results-messy-year-review) / [Engadget 2014](https://www.engadget.com/2014-12-27-facebooks-year-in-review-shows-tragic-side-of-software.html)（2014年・古いが、この分野で最もよく引かれる事例）
- **OUR MEMORY への適合**: △ maybe — 「同じ日」「同じ旅行の期間」「お気に入り」など説明できる規則なら ◎。AI がテーマを推測して題名を作る方式は ✕（書く機能を削除した方針に合わず、誤った選択の害がある）。

#### P4. Recap / Year in review（1年のふりかえり）
- **別名**: Year in Review、Recap、年間まとめ。音楽配信サービスの年末企画の名前で知られる形もある（❓ 出典は未確認）。日本語: 「1年のふりかえり」「今年のまとめ」
- **説明**: 年末に、その年のハイライト写真・統計・短い動画をストーリーズ形式で見せる。
- **使っている製品**: 主要な写真アプリ、SNS。
  - 2025年12月の大手の写真アプリの Recap: 思い出の列に出て、12月末までコレクションのタブに固定。顔や写真を除いて作り直せる。自撮りの枚数などの統計、AI による趣味・ハイライト（米国のみ）、最後に共有用の動画・コラージュの列、他社の動画編集アプリへの書き出し — [Google blog 2025](https://blog.google/products/photos/google-photos-2025-recap/) / [TechCrunch 2025-12-03](https://techcrunch.com/2025/12/03/google-photos-2025-recap-turns-to-gemini-to-find-your-highlights) / [9to5Google 2025](https://9to5google.com/2025/12/03/google-photos-2025-recap/) 🔎（2025年・この調査で確認できた最新）
- **問題**: P3 の2014年の事例は、まさにこの「1年のまとめ」で起きた。本人の提案の一つは「利用者が自分の1年の写真を見たいと分かるまで、写真を先に入れない」— [PBS NewsHour](https://www.pbs.org/newshour/nation/facebooks-inability-human-results-messy-year-review) / [Eric Meyer 2014](https://meyerweb.com/eric/thoughts/2014/12/24/inadvertent-algorithmic-cruelty/)
- **OUR MEMORY への適合**: △ maybe — 年末に「ふたりの2026年」を、表紙に写真を出さず、開いたときだけ見せるなら合う。統計・数字・共有への誘導は使わない（推論）。いまの「先月の Memory Movie」の提案も、この系統（月ごとのふりかえり）。

#### P5. Anniversary countdown（記念日カウントダウン）
- **別名**: D-day counter（count down）、Milestone reminder。日本語: 「記念日まであと◯日」
- **説明**: 次の記念日・誕生日までの日数を出す。100日・1年などの節目を自動で数えるものもある。
- **使っている製品**: カップル向けの日数カウンターアプリ。「最初のデートから数える」「次の記念日まで数える」の両方、ホーム画面ウィジェット — [App Store: In Love: Days Counter Widget](https://apps.apple.com/us/app/-/id1584669387)。毎月・100日の節目を内蔵 — [App Store: Anniversary Tracker](https://apps.apple.com/us/app/-/id1570714816)。初めてのキス・結婚・同居など複数のタイマー — [App Store: Togethr](https://apps.apple.com/us/app/-/id6753267956) 🔎（App Store の説明文）
- **問題**（推論）: 節目ごとの派手な演出は「お祝いしなければ」という圧力になる。関係が変わったときに最もつらい表示になる（§5 C6、§6）。
- **OUR MEMORY への適合**: ◎ good — Our Story にある。文字の大きさ・色を控えめにし、隠す設定を用意する。

#### P6. Memory notifications（思い出の通知）
- **説明**: 「新しい思い出があります」「◯年前の今日」をプッシュ通知で知らせる。
- **使っている製品**: 主要な写真アプリ、SNS。ある写真アプリは「設定 > 通知 > 写真 > メモリー」で、アプリ全体の通知は残したまま思い出の通知だけを止められる — [Gadget Hacks](https://ios.gadgethacks.com/how-to/disable-notifications-for-memories-apple-photos-without-turning-notifications-off-for-whole-app-0384388)。SNS は通知の頻度を選べる（なしも可）。ただし通知を止めても思い出の表示自体は止まらない — [AARP 2024](https://www.aarp.org/home-family/personal-technology/info-2024/facebook-stop-showing-memories.html) / [SlashGear](https://www.slashgear.com/1682281/stop-memory-notifications-facebook/)
- **問題**: 「勝手に来る通知を止めたい」という利用者の相談がくり返し出ている — [Apple Community](https://discussions.apple.com/thread/8149762) 🔎。つらさは「予期していたか」「どんな状況で見たか」で変わる（§6 Lustig 2022）。
- **OUR MEMORY への適合**: ✕ poor（プッシュ）/ △ maybe（アプリを開いたときに上部に出すだけ）。

#### P7. Serendipitous / random resurfacing（偶然の再会・ランダムな再提示）
- **別名**: Random memory、Shuffle。日本語: 「ランダムな一枚」「偶然の再会」
- **説明**: 日付と関係なく、ときどき昔の写真をランダムに見せる。
- **研究**: 「Photobox」は、写真共有サービスの持ち主のコレクションから選んだ4〜5枚を、毎月ランダムな時に木箱の中で印刷する家庭用の機器。3家庭で14か月使ってもらった。多くの人は最初「遅さ」にいらだち、速くしたいと言ったが、慣れると気に入った。写真を手がかりに昔の出来事を振り返り、コレクションへの関心が戻った — [Odom et al., CHI 2014（PDF）](https://www.dourish.com/classes/infx161f14/readings/Odom-DesigningForSlowness-CHI2014.pdf) / [CMU News 2014](https://www.cmu.edu/news/stories/archives/2014/april/april23_photobox.html) / [Microsoft Research](https://www.microsoft.com/en-us/research/publication/photobox-on-the-design-of-a-slow-technology) 🔎（2014年）
- **OUR MEMORY への適合**: ◎ good — 「流れる写真」の「毎日選ぶ」部分の根拠になる。量は少なく、ゆっくり。

### Inferences
- OUR MEMORY の上部の「流れる写真」は、P1（1〜3年前の今日）＋ P2（毎日の一枚）＋ P7（偶然の再会）の組み合わせです。**いつも同じ場所（上部）に出て、通知では来ない**ので、Lustig 2022 の「予期しているか（expectedness）」の点で良い作りです。
- 2人のアプリには特有の危険があります。関係が変わった（別れ・死別）場合、アプリの中身全体が「つらい思い出」になります。再提示だけでなく、アプリ全体を「しまう」方法が必要です（§5 C6）。
- 画面の英語表記に「On This Day」を使うより、「A year ago today」「1年前の今日」のような一般的な言い方の方が、特定の SNS の機能名と重なりません。
- 「◯年前の今日」の文言は、お祝いの調子（絵文字・「素敵な思い出！」など）にせず、日付と年数だけの中立的な表現にします（Meyer 2014 の教訓）。

### Gaps
- 2017年の SNS 運営会社の研究ブログと、Lustig 2022 の設計提言の本文は読めませんでした（ネットワーク制限）。NegativeMemories の具体的な基準や数字は不明です。
- タイ語の主要な写真アプリでの「◯年前の今日」の表記は確認できていません（ネイティブ確認が必要）。
- 2月29日の写真を平年にどう扱うかの各社の仕様は見つかりませんでした。
- 大手の写真アプリの2026年時点（iOS 26 以降）の日本語の設定名は、iOS 15〜17 時点の記事・ガイドでしか確認できていません。

---

## 2. 物語の形式（Storytelling formats）: ストーリーズ・音楽つきスライドショー・ケン・バーンズ効果・立体風の写真・章立て・年表・日記風

### Takeaway
物語の形式は「全画面で1枚ずつ、ゆっくり動かし、つなぎ目を溶かす」が基本で、ケン・バーンズ効果とクロスフェードは静かで温かい調子に合います。一方、立体風（2.5D）の写真は特定の大手製品の機能として知られ、境界の崩れや動きの強さがあり、OUR MEMORY には合いません。自動で進む形式は、WCAG 2.2.2 により一時停止の手段が必要です。動きを減らす設定（prefers-reduced-motion）では、動きを止めてフェードだけにします。**注意: OUR MEMORY の「Memory Movie」は、大手の写真アプリの AI 機能の呼び名と同じです。**

### Cited Findings

#### S1. Stories format（ストーリーズ形式）
- **別名**: Tap-through stories、Full-screen stories、Progress segments（上部の区切り線）。日本語: 「ストーリーズ」「ストーリー形式」
- **説明**: 全画面に1枚ずつ表示し、上部の区切り線が時間とともに伸びる。右をタップで次、左で前、長押しで一時停止。
- **使っている製品**: SNS が広めた形式。大手の写真アプリは2019年に「SNS で人気のストーリーズ形式」を思い出の表示に使った — [Engadget 2019](https://www.engadget.com/2019-09-12-google-photos-memories-messaging-prints.html)。2022年に縦スワイプ・動画を増やす改修 — [TechCrunch 2022](https://techcrunch.com/2022/09/14/google-photos-redesigns-its-memories-feature-with-vertical-swiping-more-video-and-other-creative-tools) 🔎。**特定の SNS と強く結びついた形式。**
- **部品の仕様の例**: 自動で進み、上部に進み具合の線、左右タップで前後 — [Framer: StoryCard](https://www.framer.com/marketplace/components/storycard/)。長押しで一時停止 — [Framer: Stories Slider](https://www.framer.com/marketplace/components/stories-slider)。1枚の表示時間を設定できる — [Digia: Story widget](https://docs.digia.tech/ui-building-blocks/widgets/content-display-widgets/story)。区切りは「1ページ = 1区切り」の進み具合の表示 — [Swrve](https://docs.swrve.com/?p=38707) 🔎
- **アクセシビリティ**: 自動で始まり、5秒より長く続き、ほかの内容と並んで表示される動きには、一時停止・停止・非表示の手段が必要（WCAG 2.2.2、レベル A）。フォーカスがある間だけ止まる仕組みは「一時停止の手段」とみなされない — [W3C: Understanding SC 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide)。ストーリーズの部品の情報には、スクリーンリーダー・動きを減らす設定・フォーカスについての記述がほとんどなかった（検索結果の範囲）。
- **PWA 実装メモ**: ストーリーズ部品の作り方の公式な手引きがある — [web.dev: Building a Stories component](https://web.dev/articles/codelab-building-a-stories-component)（内容は未読 ❓）。（推論）区切り線は `transform: scaleX()` のアニメーションで描き、`animationend` で次へ。タップ領域は `<button>` にして「前へ」「次へ」「一時停止」のラベルをつける。
- **OUR MEMORY への適合**: △ maybe — 若い世代には見慣れた形だが、SNS の雰囲気が強い。On This Day をタップしたときの全画面表示に「区切り線なし・自動で進まない（または一時停止しやすい）」形で取り入れるなら合う。

#### S2. Slideshow with music / Memory movie / Montage（音楽つきスライドショー・思い出のムービー）
- **別名**: Memory movie、Montage、Auto-generated video、Slideshow。日本語: 「スライドショー」「思い出のムービー」「メモリームービー」
- **説明**: 選んだ写真・動画を音楽とともに自動で流す。冒頭にタイトル、写真の間はクロスフェード、写真にはゆっくりした拡大・移動（S3）。
- **使っている製品**: 主要なスマートフォンの写真アプリ、動画編集アプリ、デジタルフォトフレーム。ある大手の写真アプリは iOS 18.1 から、文章の説明で「Memory Movie」を作る（対応機種は限られる）— [Tom's Guide](https://www.tomsguide.com/phones/iphones/how-to-create-a-memory-movie-with-apple-intelligence-on-your-iphone) / [MacRumors 2024](https://www.macrumors.com/2024/12/31/revisit-2024-with-memory-maker/) 🔎。Mac 版では曲・題名・長さ・写真を変えられる — [Tom's Guide（試用記）](https://www.tomsguide.com/ai/i-used-apple-intelligence-to-create-a-memory-movie-from-my-photos-heres-how-it-went) 🔎❓
- **良い点**: 結婚式や家族の思い出のスライドショーで、静止写真に物語の雰囲気を与える — [Kapwing 日本語](https://www.kapwing.com/ja/tools/add-effects/ken-burns-effect) / [VIDIO 日本語](https://www.vidio.ai/ja-JP/blog/article/what-is-ken-burns-effect)
- **問題**: 自動の選択が外れる（P3）。
- **アクセシビリティ**: 自動で進む動き → WCAG 2.2.2 の一時停止（上記）。
- **PWA 実装メモ**（推論・❓未確認）: 音つきの再生は、利用者の操作（タップ）から始める必要がある（ブラウザの自動再生の制限）。iPhone の Safari では、動画以外の要素を全画面にする API が使えない可能性がある（この調査では未確認）。
- **OUR MEMORY への適合**: ◎ good — すでにある。**ただし「Memory Movie」は大手の写真アプリの機能の呼び名と同じ**（記事の見出し「iOS 18 Memory Movie」— [Tom's Guide](https://www.tomsguide.com/phones/iphones/how-to-create-a-memory-movie-with-apple-intelligence-on-your-iphone)）。CLAUDE.md の「既存サービスをまねしない」に照らし、一般的な名前（例: 「スライドショー」「思い出の上映」）を検討する余地がある。

#### S3. Ken Burns effect（ケン・バーンズ効果）
- **別名**: Pan and zoom、Slow zoom、Moving zoom。日本語: 「ケン・バーンズ効果」「ゆっくりズーム」
- **説明**: 静止写真の上で始まりの枠と終わりの枠を決め、その間をゆっくり拡大・移動させる。古い写真をこの動きで見せた記録映画の監督の名前から。
- **使っている製品**: 動画編集アプリ（ある大手 OS の付属動画編集アプリに専用の道具がある）、写真アプリのスライドショー、フォトフレーム — [Kapwing 日本語](https://www.kapwing.com/ja/tools/add-effects/ken-burns-effect) / [CineD 日本語](https://www.cined.com/jp/the-story-behind-the-ken-burns-effect-how-a-phone-call-from-steve-jobs-made-documentarys-most-influential-technique-a-household-name/) / [VIDIO 日本語](https://www.vidio.ai/ja-JP/blog/article/what-is-ken-burns-effect)。写真ごとの表示時間を1.5〜5秒で設定できる道具もある — [VIDIO 日本語](https://www.vidio.ai/ja-JP/blog/article/what-is-ken-burns-effect) 🔎
- **問題**: 動きは前庭障害（乗り物酔いのような症状）のある人に負担になる。OS の「視差効果を減らす」設定を `prefers-reduced-motion` で読み取り、違う見せ方にできる — [web.dev: Animation and motion](https://web.dev/learn/accessibility/motion)。ただし、この設定を見るだけでは、設定していない人への一時停止の手段（WCAG 2.2.2）の代わりにならない — [W3C 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide)
- **PWA 実装メモ**（推論）: `transform: scale(1) → scale(1.06)` と小さな `translate` を写真1枚の表示時間（3〜5秒）に合わせて CSS アニメーションで行う（`transform` と `opacity` だけなら合成処理で軽い）。拡大は控えめ（5〜8%）に。`@media (prefers-reduced-motion: reduce)` では拡大・移動をやめ、クロスフェードだけにする。顔が枠の外に出ないよう、終わりの枠は写真の中央寄りにする。
- **OUR MEMORY への適合**: ◎ good — 仕様（「ゆっくりした拡大・移動（控えめ）とクロスフェード」）どおり。

#### S4. Cinematic / 2.5D depth / parallax photo（立体風の写真・視差効果）
- **別名**: 2.5D photo、Depth effect、3D photo。**強く特定の製品と結びついた名前がある**（ある大手の写真アプリの「Cinematic photos」、別の大手 OS の「空間シーン（Spatial Scenes）」）。日本語: 「立体的な写真」「視差効果」
- **説明**: 1枚の写真から奥行きを推定し、手前と奥を少しずらして、カメラが動いたような立体感を出す。
- **使っている製品**:
  - 大手の写真アプリ（2020年12月）: 1枚の画像から奥行きを推定する学習モデルで、カメラの動きと視差を作る。自動で作られ、思い出に出る。設定で止められる。人物の境界での奥行きの正確さに特に弱い — [Google Research blog](https://research.google/blog/the-technology-behind-cinematic-photos/) / [Google blog 2020](https://blog.google/products/photos/new-cinematic-photos-and-more-ways-relive-your-memories/) 🔎（2020年）
  - 大手 OS（2025年・WWDC25 で発表）: 被写体と背景を分け、端末を傾けると背景が動く。対応は一部の新しい機種のみ。ロック画面と写真のウィジェットにも使える — [MacRumors](https://www.macrumors.com/how-to/ios-3d-lock-screen-effect-spatial-scenes/) / [9to5Mac 2025](https://9to5mac.com/2025/06/10/psa-spatial-scenes-will-work-on-any-iphone-running-ios-26/) / [Fortune 2025](https://fortune.com/2025/08/19/apple-ios-26-3d-photos-iphone-wallpaper-spatial-scenes-vision-pro-augmented-reality/) 🔎
- **問題**: 人物の輪郭の崩れ（上記）。動きの強さ（S3 と同じ前庭障害の問題）（推論）。
- **PWA 実装メモ**（推論・❓）: ブラウザで奥行きの推定モデルを動かす必要があり重い。端末の傾きを使うには、iPhone の Safari で利用者の許可が必要と考えられる（この調査では未確認）。
- **OUR MEMORY への適合**: ✕ poor — 「派手な動きは使わない」「原本のまま」の方針に反し、実装も重い。特定製品の印象も強い。

#### S5. Title card / Chapters（タイトルカード・章立て）
- **別名**: Chapter markers、Section title、Intertitle。日本語: 「タイトルカード」「章」「見出し」
- **説明**: スライドショーや年表を「旅行」「季節」「年」などの章に分け、章の始めに短い題名の画面を入れる。
- **使っている製品**: 主要な写真アプリの思い出の画面は「過去の出来事」の単位で並び、名前を変えられる — [Google blog 2023](https://blog.google/products/photos/google-photos-memories-view/) 🔎。
- **OUR MEMORY への適合**: ◎ good — Memory Movie の冒頭のタイトルカード（日付・期間、セリフ体、黒地にフェード）がこれ。書く機能を削除したので、題名は日付・期間・年など自動で決まるものだけにする（推論）。

#### S6. Timeline / Chronicle（年表・時間軸）
- **別名**: Chronicle、Life timeline、Event timeline。日本語: 「年表」「時間軸」「タイムライン」
- **説明**: 縦の細い線の上に、出来事を時間順に並べる。年の見出しを大きく。
- **使っている製品**: 主要な写真アプリの思い出の画面は「過去の出来事のタイムライン」— [TechCrunch 2023](https://techcrunch.com/2023/08/15/google-photos-adds-a-scrapbook-like-memories-view-feature-aided-by-ai) 🔎。カップル向けアプリにも多い（§5）。
- **OUR MEMORY への適合**: ◎ good — Our Story にある。出来事の文章がなくなったので、「日付＋主役の写真」を見出しにした写真中心の年表になる（推論）。

#### S7. Journal-like layout（日記風・手帖風の配置）
- **別名**: Diary page、Day page、Daybook。日本語: 「日記風」「手帖風」
- **説明**: 1日を1ページのように扱い、日付（曜日・月）を見出しにして、その日の写真を並べる。
- **使っている製品**: 日記アプリ・写真アプリの日ごとの表示（この調査では具体的な出典なし）。
- **OUR MEMORY への適合**: ◎ good — 写真の画面の方向「日付の手帖」がこれ。文章がなくても、日付・曜日・何年前かだけで「日記らしさ」は出せる（推論）。

#### 共通の実装メモ（Web の機能の対応状況）
- **View Transition API**（一覧の写真 → 全画面表示へ、同じ写真が広がってつながる「共有要素の遷移」に使える）: Safari 18 のリリースノートに対応と記載 — [WebKit: Safari 18.0](https://webkit.org/blog/15865/webkit-features-in-safari-18/)。同じ文書内の遷移を Safari 18.4 からとする資料もあり、入れ子のグループは Safari で未対応 — [Chrome Developers: View transitions 2025](https://developer.chrome.com/blog/view-transitions-in-2025) 🔎❓（版の記載が食い違う）
- **CSS のスクロール連動アニメーション**（年表のスクロールに合わせて年の数字を薄く動かす等）: Safari 26.0 で対応 — [WebKit: Safari 26.0](https://webkit.org/blog/17333/webkit-features-in-safari-26-0/) / [caniuse](https://caniuse.com/wf-scroll-driven-animations)。（推論）対応していない端末では動かないだけで済むよう、飾りにだけ使う。
- **動きを減らす設定**: `prefers-reduced-motion` で OS の設定を読める — [web.dev](https://web.dev/learn/accessibility/motion)

### Inferences
- OUR MEMORY の Memory Movie（タイトルカード → 3〜5秒の控えめなケン・バーンズ → クロスフェード → 名前と期間で終わる）は、名前つきのパターンでは「Slideshow with music ＋ Ken Burns ＋ Title card」です。静かで温かい調子に合います。**機能名だけは、大手の写真アプリの呼び名と重ならない名前を検討すべきです。**
- 「Our Story」という名前も、ある SNS の機能名と同じだった可能性があります（❓ この調査では未確認）。
- 自動で進む全画面表示では、(1) タップで一時停止・再開、(2) 動きを減らす設定ではフェードだけ、(3) 音は利用者の操作から、の3つを最低限にします。
- ストーリーズ形式の「区切り線」は「急がされる」感じを生みやすいので、OUR MEMORY では「進み具合は小さな点、または表示しない」方が静かです（推論）。

### Gaps
- ストーリーズ形式・自動で進むスライドショーのスクリーンリーダー対応の具体的な手引きは見つかりませんでした。WCAG 2.2.1（時間の調整）が全画面スライドショーにどう当てはまるかは調べていません。
- iPhone の Safari（ホーム画面の PWA を含む）で、画像の要素を全画面にする API・音の自動再生・端末の傾きの許可がどうなっているかは、この調査では確認していません。実機での確認が必要です。
- 内蔵の音楽の権利（スライドショーに使える曲）についての情報は集めていません。

---

## 3. 見た目の比喩（Visual metaphors）: スクラップブック・チェキ風・額装・フィルム・紙の質感

### Takeaway
紙の写真の比喩（額装の余白、白い縁、紙の色）は懐かしさと温かさを生みますが、細部を重ねすぎると「キッチュ（安っぽい飾り）」になり、余白と読みやすさを奪うという批判がくり返されています。OUR MEMORY では、写真そのものは切り抜かず色も変えず、比喩は「余白・紙の色・ほんの少しの影」に留めるのが合います。

### Cited Findings

#### V1. Scrapbook / Collage（スクラップブック風・コラージュ）
- **説明**: 複数の写真を大小に重ね、テープ・手書き風の文字・飾りでページを作る。
- **使っている製品**: 主要な写真アプリが2023年に「スクラップブックのような」思い出の画面を追加。のちに、サムネイルのコラージュ・AI の題名・丸や楕円に切り抜いた画像の表示に変わった — [Google blog 2023](https://blog.google/products/photos/google-photos-memories-view/) / [Android Authority](https://www.androidauthority.com/google-photos-memories-view-ai-3355217) 🔎。コラージュの編集機能 — [Google blog](https://blog.google/products/photos/new-look-for-memories-plus-collage-editor/) 🔎。写真編集アプリにもコラージュ機能が多い — [CyberLink 日本語](https://jp.cyberlink.com/blog/photoeditor-app/1277/best-photo-apps-to-create-cheki-polaroid-style-photos)
- **問題**: 重い背景と細部が余白を奪い、読みやすさを下げる — [Elementor](https://elementor.com/blog/skeuomorphism-ux-design/)。現実の細部が機能の役に立っていないという批判 — [NN/g: Skeuomorphism](https://www.nngroup.com/articles/skeuomorphism/) 🔎
- **アクセシビリティ / 実装**（推論）: 重なりや回転は、切り抜き・読み上げ順の問題を生む。CSS Grid で「大1＋小2」程度の固定の配置なら軽い。
- **OUR MEMORY への適合**: △ maybe — 出来事やアルバムの表紙に「大1枚＋小2枚」程度なら合う。テープ・ステッカー・丸い切り抜きは ✕（切り抜きなしの方針、キッチュの危険）。

#### V2. Polaroid / Instant-film frame（ポラロイド風・チェキ風）
- **説明**: 写真の周りに白い縁（下が広い）をつけ、色あせたフィルター・光漏れを加えて、インスタント写真のように見せる。
- **使っている製品**: 日本の写真加工アプリで定番。白い縁・色あせのフィルター・光漏れが選ぶ時のポイントとして紹介され、150〜290種類以上のフレームを持つアプリもある — [smartlog](https://smartlog.jp/342617) / [Tenorshare 2026](https://www.tenorshare.jp/editing-reviews/how-to-make-instant-photo-style-pictures.html) / [CyberLink 日本語](https://jp.cyberlink.com/blog/photoeditor-app/1277/best-photo-apps-to-create-cheki-polaroid-style-photos) / [App Store: Rect](https://apps.apple.com/us/app/id1528587271) 🔎。日本語では「チェキ風」（特定のカメラの商品名に由来する呼び方）「ポラロイド風」（会社名に由来）。
- **問題**（推論）: フィルターは原本の色を変える（OUR MEMORY の「原本のまま」「写真の画面は HDR」に反する）。インスタント写真の縦横比に合わせると切り抜きが必要になる。使われすぎていて「ありがち」に見える。
- **OUR MEMORY への適合**: △ maybe — 「今日の一枚」など1枚だけの特別なカードに、白い縁と下の余白だけ（色は変えない、切り抜かない）なら合う。一覧（グリッド）には ✕。

#### V3. Photo mat and frame（マット・額装・余白）
- **別名**: Passe-partout、Gallery frame、Matted print。日本語: 「マット」「額装」「余白」
- **説明**: 写真の周りに広めの余白（紙の色）をとり、額に入れた作品のように見せる。
- **出典**: この調査では、このパターンを名前で扱った記事は見つかりませんでした（Gaps）。
- **OUR MEMORY への適合**: ◎ good（推論）— 切り抜きなし・縦横比そのまま・アイボリーの余白という「陽だまりのアルバム」の方向そのもの。

#### V4. Film strip（フィルムストリップ）
- **説明**: 写真を、送り穴のあるフィルムのコマのように並べる。
- **出典**: 具体的な出典なし。
- **OUR MEMORY への適合**: ✕ poor（推論）— 送り穴の飾りは細部の過剰（V1 の批判）にあたり、縦横比も固定されがち。

#### V5. Stacked prints（写真の束・重ねたプリント）
- **説明**: 何枚かの写真を少しずらして重ね、「束」に見せる。アルバムの表紙や、似た写真のまとまりに使う。
- **出典**: 具体的な出典なし。
- **OUR MEMORY への適合**: △ maybe（推論）— アルバムの表紙や「重複の候補」のまとまり（v3.4）に、影を弱く2〜3枚までなら合う。

#### V6. Paper / grain texture（紙の質感・粒子）
- **説明**: 背景に紙の繊維、写真にフィルムの粒子を重ねる。
- **良い点**: 現実の物に似せた見た目は、デジタルに慣れていない人をなじませる助けになる — [UXmatters 2024](https://www.uxmatters.com/mt/archives/2024/11/the-renaissance-of-skeuomorphic-design-in-modern-user-experiences-bridging-the-digital-and-the-physi.php)。いまの復活は製品デザインの「画一化」への反発と結びつけられている — [Creative Bloq](https://www.creativebloq.com/web-design/ux-ui/from-apple-to-airbnb-retro-icon-design-is-making-a-comeback) 🔎
- **問題**: 余白を奪い読みやすさを下げる — [Elementor](https://elementor.com/blog/skeuomorphism-ux-design/)。懐かしさの演出が文化の盗用や搾取的な含みに流れうるという指摘 — [Mediacat](https://mediacat.uk/nostalgia-and-innovation-in-digital-design) 🔎
- **OUR MEMORY への適合**: △ maybe — 背景の紙の色（アイボリー）だけなら ◎。写真の上に粒子を重ねるのは ✕（原本の見え方を変える）。

#### V7. Skeuomorphic vs flat（スキューモーフィズムとフラット）
- **説明**: スキューモーフィズムは現実の物（紙・革・木）をまねた見た目、フラットは飾りを除いた見た目。
- **出典**: スキューモーフィズムは、機能の役に立たない現実の細部で批判された — [NN/g](https://www.nngroup.com/articles/skeuomorphism/)。現実の比喩を捨てすぎると、デザインの相手である人を見失うという慎重な意見もある — [Pratt IxD](https://ixd.prattsi.org/?p=1222) 🔎
- **OUR MEMORY への適合**: △ maybe — 「ほんの少しのスキューモーフィズム」（紙の色・余白・弱い影・セリフ体）は合い、質感の画像や飾りは合わない（推論）。

#### V8. Physical photo feel / Tangibility（紙の写真らしさ・手触り）
- **説明**: 画面の中でも「1枚の紙の写真」を手に取る感覚を大事にする。1枚ずつ見る、急がない。
- **出典**: Photobox は写真を紙に印刷して箱の中に届けることで、昔の出来事を振り返るきっかけになった — [Odom et al., CHI 2014](https://www.dourish.com/classes/infx161f14/readings/Odom-DesigningForSlowness-CHI2014.pdf) 🔎
- **OUR MEMORY への適合**: ◎ good（考え方として）— 見た目の飾りではなく、「1枚を大きく・ゆっくり」で表す。

### Inferences
- OUR MEMORY の方針（切り抜きなし・原本の色・HDR・アイボリー・セリフ体・派手な動きなし）からすると、比喩は「**額装の余白（V3）＋紙の色（V6 の背景だけ）＋特別な1枚だけの白い縁（V2 の縁だけ）**」の3つまでが安全です。
- キッチュになる境目は「写真の上に何かを重ねるか」です。写真の外側（余白・背景）の飾りは控えめなら許され、写真の内側（フィルター・粒子・テープ・切り抜き）は思い出の写真そのものを変えてしまいます（推論）。

### Gaps
- 「Photo mat」「Film strip」「Stacked prints」を名前で論じたデザイン記事・研究は見つかりませんでした。
- 日本語の「エモい」「レトロ」デザインと思い出の見せ方の関係を論じた日本語の記事は、この調査では探しきれていません。

---

## 4. 静かに流す・calm のパターン（Ambient and calm）: フォトフレーム表示・カームテクノロジー・スローテクノロジー・注意を奪う設計を避ける

### Takeaway
「カームテクノロジー」（必要最小限の注意、周辺で伝える、話さなくてもよい）と「スローテクノロジー」（効率ではなく振り返りのための遅さ）は、思い出のアプリの原則としてそのまま使えます。PC・タブレットでの「フォトフレーム表示」は合う一方、自動で切り替わる見出しの画像は、使いやすさの研究で評判が悪く、一時停止の手段が必須です。無限のフィード・連続記録（ストリーク）・通知の圧力は「注意を奪う有害なパターン」として研究されています。

### Cited Findings

#### A1. Digital photo frame / Ambient mode / Screensaver mode（フォトフレーム表示・アンビエント表示）
- **別名**: Photo Frame mode、Ambient slideshow、Screensaver、Idle mode。日本語: 「フォトフレーム」「アンビエントモード」「スクリーンセーバー」
- **説明**: 使っていない画面（PC・タブレット・テレビ・スマートディスプレイ）に、写真をゆっくり流し続ける。
- **使っている製品**: スマートディスプレイ、テレビ用の端末、デジタルフォトフレーム。
  - 大手のスマートディスプレイでは、写真のアルバムを待機中にスライドショーで表示。時刻・天気・写真の情報を出すか、切り替えの速さ、縦長の写真を1枚で出すか「関連する2枚を左右に並べる」か、を選べる。「スライドショーは通信量を使うので、遅い速さを選ぶと節約になる」— [Google Nest ヘルプ](https://support.google.com/googlenest/answer/9136992) / [Chrome Unboxed](https://chromeunboxed.com/google-photos-chromecast-photo-frames-nest-hub) 🔎
  - 2025年2月、この表示をテレビ・タブレット・冷蔵庫・フォトフレームへ広げる API を発表 — [Google Photos Ambient API](https://developers.google.com/photos/ambient/guides/about) / [9to5Google 2025](https://9to5google.com/2025/02/19/google-photos-slideshows/) / [Android Authority](https://androidauthority.com/google-photos-photo-frames-feature-expansion-3528090) 🔎
- **PWA 実装メモ**:
  - 画面が消えないようにする Screen Wake Lock API は、主要なブラウザすべてで使える — [web.dev](https://web.dev/blog/screen-wake-lock-supported-in-all-browsers) / [Chrome Developers](https://developer.chrome.com/docs/capabilities/web-apis/wake-lock)。iOS の Safari は 16.4 から対応 — [caniuse](https://caniuse.com/wake-lock)
  - ただし、iPhone の「ホーム画面に追加した Web アプリ」で動かないという不具合が2023年に報告された（WebKit 側は修正済みと表示、利用者は iOS 17.3 でも未修正と報告）。**いまの iOS での状況は未確認** ❓ — [WebKit Bugzilla 254545](https://bugs.webkit.org/show_bug.cgi?id=254545)
  - （推論）縦長の写真は2枚を左右に並べる、時刻を小さく出すかを選べる、遅い切り替え（20〜60秒）を既定にする、表示用の小さい画像だけを使う（通信量）。
- **OUR MEMORY への適合**: ◎ good — Windows の PC やタブレットを「ふたりのフォトフレーム」にする表示は、見るだけのアプリと相性が良い。iPhone の PWA では画面が消える可能性を前提にする。

#### A2. Calm technology（カームテクノロジー）
- **説明**: 1995年のゼロックス・パロアルト研究所の Weiser と Seely Brown の考えを、Amber Case が2015年の本で8つの原則にまとめた — [Wikipedia: Calm technology](https://en.wikipedia.org/wiki/Calm_technology) / [O'Reilly](https://oreilly.com/content/principles-calm-technology-we-are-not-bad-at-technology-technology-is-bad-at-us) 🔎
- **原則（文言は出典により少し違う）** — [Amber Case: Principles of Calm Technology](https://www.caseorganic.com/post/principles-of-calm-technology) / [Calm Tech Institute](https://www.calmtech.institute/calm-tech-principles) 🔎:
  1. 技術が求める注意は、できるだけ少なく（smallest possible amount of attention）
  2. 技術は知らせ、落ち着きを生む（inform and create calm）
  3. 周辺（periphery）を使う
  4. 技術の最良と人間性の最良を高める（amplify the best of technology and the best of humanity）
  5. 技術は伝えられるが、話す必要はない（can communicate, but doesn't need to speak）
  6. 失敗しても動く（work even when it fails）
  7. 必要な技術の量は、問題を解く最小限（the right amount of technology is the minimum needed）
  8. なじみのある行動を使って新しい行動を導入する（leverage familiar behaviors）— 本の版では「社会の規範を尊重する」とする資料もある ❓
  - ほかに「いくつかの感覚で周りの様子を知らせる」「状態が変わるときに少し待つ・区切りを入れる」— [Amber Case](https://www.caseorganic.com/post/principles-of-calm-technology) 🔎。すべての原則が全製品に必要なわけではない、とされる。
- **日本での展開**: 本は2020年に日本語訳が BNN から出版。2024年に Calm Tech Institute が設立され、京都でも活動 — [Wantedly（AXIS ギャラリーのワークショップ報告）](https://www.wantedly.com/companies/company_588904/post_articles/1067127) / [Calm Tech Institute Kyoto](https://calmtech.institute/kyoto)。時間・注意・人間性を尊重する製品の認証の仕組み — [trendwatching](https://trendwatching.com/innovations/new-seal-of-approval-for-tech-products-that-respect-peoples-time-attention-and-humanity) 🔎
- **OUR MEMORY への適合**: ◎ good（原則として）— 「相手の新着は1行」「お気に入りの印は一覧で出さない（静けさのため）」など、すでに同じ考えで作られている。

#### A3. Slow technology（スローテクノロジー）
- **説明**: 効率ではなく、振り返りと心の休息のための技術。Hallnäs と Redström が2001年に提案 — [Hallnäs & Redström 2001（BibSonomy）](https://bibsonomy.org/bibtex/2206f11fabc33f365197f131732013661/yish) / [Hallnäs: On the philosophy of slow technology](https://acta.sapientia.ro/content/docs/on-the-philosophy-of-slow-technology.pdf) 🔎（2001年）
- **研究**: Photobox（P7）は「遅さ・待つ楽しみ・再訪」のための設計。最初のいらだちのあと受け入れられた — [Odom et al., CHI 2014](https://www.dourish.com/classes/infx161f14/readings/Odom-DesigningForSlowness-CHI2014.pdf) / [CMU News 2014](https://www.cmu.edu/news/stories/archives/2014/april/april23_photobox.html) 🔎
- **OUR MEMORY への適合**: ◎ good（原則として）— 「1日に出す昔の写真は少なく」「ゆっくり切り替える」の根拠になる。

#### A4. Anti-engagement（注意を奪う設計を避ける）
- **避けるもの**: 無限スクロールのフィード、連続記録（ストリーク）、通知の圧力、自動再生。
- **出典**: 無限スクロールとストリークのような報酬を、利用時間を最大にするために心の弱さを突く「注意を奪う有害なパターン（attention-capture damaging patterns）」として分類した研究がある（11のパターン）— [arXiv 2411.12083](https://arxiv.org/html/2411.12083v1) / [Politecnico di Torino（PDF）](https://iris.polito.it/bitstream/11583/2955697/1/dpimpact.pdf) / [CHI 2023（Unpaywall）](https://unpaywall.org/10.1145%2F3544548.3580729) 🔎❓（どの論文の記述かの対応が抜粋では不明確）。SNS は通知のせいで気が散る元になりやすい — [CEUR SOCIALIZE](https://ceur-ws.org/Vol-3957/SOCIALIZE-paper07.pdf) 🔎
- **OUR MEMORY への適合**: ◎ good（必須）— 自分たちの写真の一覧は「終わりのある過去の記録」で、日付のスクロールバーで今どこかが分かるので、SNS の無限フィードとは違う。ストリーク・未読数のバッジ・「毎日見よう」の通知は入れない（推論）。

#### A5. Auto-rotating hero / carousel（自動で切り替わる見出し画像）
- **説明**: 画面上部の大きな画像が、一定時間ごとに自動で切り替わる。
- **問題**: 2013年の使いやすさの調査で、目立つ場所にあっても自動で回る画像の中の内容は見つけてもらえなかった。広告に見えて無視される（バナー・ブラインドネス）。手の動きが不自由な人は、消える前に押せない — [Yale Usability](https://usability.yale.edu/usability-best-practices/hero-imagescarousels) / [Silktide](https://silktide.com/blog/stop-using-carousels-on-websites/) / [Texas A&M](https://web.tamu.edu/?p=1845) / [NN/g: Designing Effective Carousels](https://www.nngroup.com/articles/designing-effective-carousels/) 🔎（調査は2013年）。約半数は実際にうまくいかないが直せる、という EC サイトの調査もある — [Baymard](https://baymard.com/research-articles/homepage-carousel) 🔎
- **アクセシビリティ**: WCAG 2.2.2 の一時停止の手段。ページに動くものが複数あれば、まとめて止める1つの操作がよい — [W3C 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide)。動くものは「最初は止めておく」ことを勧める意見もある — [WebAIM: Carousels](https://webaim.org/techniques/carousels/)
- **OUR MEMORY への適合**: △ maybe — お客様が「流れる写真」を決めておられる（2026-12-08）。研究の批判は主に「情報や宣伝を見つけてもらう」ためのもので、写真を眺める用途とは目的が違う（推論）。ただし、(1) 一時停止ボタン（または長押しで止まる）、(2) 動きを減らす設定では切り替えず1枚、(3) 切り替えは6秒ごとのフェードのみ、は必要。

### Inferences
- OUR MEMORY の「静けさ」は、カームテクノロジーの原則1・3・5（注意は最小・周辺で伝える・話さなくてよい）にそのまま当てはまります。設計の資料にこの名前で書いておくと、今後の判断の基準にできます。
- 「フォトフレーム表示」は、PC（Windows）では Screen Wake Lock が使えるので作りやすく、iPhone の PWA では画面が消えることを前提に「消えても困らない」作りにします（原則6「失敗しても動く」）。
- 流れる写真の切り替え（6秒）は、フォトフレーム表示ではもっと遅く（20〜60秒）するのが自然です（スマートディスプレイも速さを選べる）（推論）。

### Gaps
- calmtech.com / Calm Tech Institute の原則の正確な最新の文言は、ページを取得できず確認できていません（抜粋のみ）。
- 大手 OS のスマートフォンの「スタンバイ」表示（充電中の横向き表示）での写真の扱いは、検索結果に出ませんでした。
- iPhone の PWA での Screen Wake Lock の現在の動作は未確認です（実機での確認が必要）。

---

## 5. ふたり・家族向けのパターン: ふたりだけの空間・一緒に過ごした日数・相手の新着・穏やかな通知

### Takeaway
カップル向けアプリでは「一緒に過ごして◯日」と記念日のカウントダウンが定番です。研究では、恋人どうしのデジタルの思い出は別れのあとに強いつらさの元になり、消すことにも強い抵抗があることが分かっています。そこで「ふたりの思い出をまとめて、しばらく見えない所にしまう（Pandora's Box）」という設計が提案されています。ふたりのアプリには、楽しく見せるパターンと同時に「しまう」パターンが必要です。

### Cited Findings

#### C1. Two-person private space（ふたりだけの空間）
- **説明**: 2人だけが入れる、写真・記念日・予定の共有の場所。
- **研究**: 別れのあとのデジタルの持ち物の研究で、設計の提案の一つに「共有の持ち物のためのデジタルの空間」が挙げられている — [Sas & Whittaker, CHI 2013（PDF）](https://eprints.lancs.ac.uk/id/eprint/60831/4/Design_for_Forgetting_final.pdf) 🔎
- **OUR MEMORY への適合**: ◎ good — アプリの土台そのもの。

#### C2. "Together since" day counter（付き合って◯日・一緒に過ごして◯日）
- **別名**: Love counter、Days together、D-day（count up）。日本語: 「付き合って◯日」「一緒に過ごして◯日」
- **使っている製品**: カップル向けの日数カウンターアプリ。始めた日からの日数を、年・月・週・日に分けて見せる — [App Store: Days Together](https://apps.apple.com/us/app/-/id6756401738)。ウィジェットで数え上げ・数え下げ — [App Store: In Love](https://apps.apple.com/us/app/-/id1584669387)。100日・1年などの節目、西暦と旧暦 — 検索結果の App Store の説明 🔎
- **OUR MEMORY への適合**: ◎ good — Our Story にある（言語ごとに表現を変える仕様）。数字を大きくしすぎず、節目でお祝いの画面を勝手に出さない（推論）。

#### C3. Partner's new photos indicator（相手の新着）
- **説明**: 相手が新しく写真を追加したことを、一覧の上に1行で知らせる。
- **出典**: この調査では、このパターンを名前で論じた記事は見つかりませんでした。カームテクノロジーの「話さなくても伝えられる」「周辺で伝える」に合う — [Amber Case](https://www.caseorganic.com/post/principles-of-calm-technology) 🔎
- **OUR MEMORY への適合**: ◎ good — すでにある。数字の赤いバッジや「◯件の未読」は使わない（推論）。

#### C4. Gentle notifications（穏やかな通知）
- **説明**: 通知を出す場合も、頻度を少なく、時間帯を選び、中身（写真）をロック画面に出さない。
- **出典**: 「状態が変わるときに少し待つ・区切りを入れる」— [Amber Case](https://www.caseorganic.com/post/principles-of-calm-technology) 🔎。写真アプリは思い出の通知だけを別に止められる — [Gadget Hacks](https://ios.gadgethacks.com/how-to/disable-notifications-for-memories-apple-photos-without-turning-notifications-off-for-whole-app-0384388)。SNS は頻度を選べる — [AARP 2024](https://www.aarp.org/home-family/personal-technology/info-2024/facebook-stop-showing-memories.html)
- **OUR MEMORY への適合**: △ maybe — 既定はオフ。使うなら「相手の新着」だけ、1日1回まで、写真なしの文言（推論）。

#### C5. Co-authored memories（ふたりで作る思い出）
- **説明**: 1つの思い出（出来事・アルバム）に、2人がそれぞれ写真を足していく。
- **出典**: 主要な写真アプリの思い出の画面では、共有した相手が写真・動画を足して「共同作成」できる — [Google blog 2023](https://blog.google/products/photos/google-photos-memories-view/) 🔎
- **OUR MEMORY への適合**: △ maybe — 2人とも投稿できるので、すでに自然にそうなっている。書く機能の削除により、足せるのは写真・動画だけ（推論）。

#### C6. Pandora's box / Put-away mode（しまっておく箱）
- **説明**: 関係にまつわるデジタルの痕跡を1か所に集め、気持ちに距離ができるまで見えない所にしまう。消すかどうかは後で決める。
- **研究**: 恋愛の別れを経験した24人への面接。デジタルの持ち物はしばしば感情を強く呼び起こし、つらいものだった。対処は「全部消す」「全部残す」「時間をおいて選んで消す」に分かれ、結果も違った。忘れたいのに「消すこと」には強く抵抗する人がいた（特に別れを告げられた側）。設計の提案は「Pandora's Box」（痕跡を集めて、別れから距離ができるまで隠す）、自動で集める仕組み、自分を抑える道具など — [Sas & Whittaker, CHI 2013（PDF）](https://eprints.lancs.ac.uk/id/eprint/60831/4/Design_for_Forgetting_final.pdf) / [ScienceDaily 2013](https://www.sciencedaily.com/releases/2013/05/130509154550.htm) 🔎（2013年）
- 関連: 元恋人をブロックしても、相手の友人・家族が「知り合いかも」に出続けた。仕組みが「交際ステータス」のような単純な表現に頼っているため — [CU Boulder Today 2020](https://colorado.edu/today/2020/02/13/how-social-media-makes-breakups-much-worse) 🔎
- **OUR MEMORY への適合**: ◎ good（安全のため）— 縁起の良い話ではないが、2人のアプリでは「消さずに、しまう」選択肢（再提示・カウンター・記念日を一括で止め、データはそのまま残す）が、研究から見て最も大事な配慮。原本を長く残すという OUR MEMORY の目的とも矛盾しない（推論）。

### Inferences
- 2人のアプリでは「誰の設定か」が問題になります。片方が「この日を出さない」にしたとき、相手の画面からも消すのか。**再提示の設定は1人ずつ（自分の画面だけ）にする方が安全**です。相手が隠した理由を知らされない方がよい場面もあります（SNS でも、人を隠しても相手には知らされない — [AARP 2024](https://www.aarp.org/home-family/personal-technology/info-2024/facebook-stop-showing-memories.html)）（推論）。
- 死別も考えておく必要があります（Lustig 2022 の亡くなった友人の例）。その場合、記念日のカウントダウンや「一緒に過ごして◯日」は特につらくなりうるので、C6 で一括して止められるようにします（推論）。

### Gaps
- 韓国などで盛んな「100日記念」の文化と、カップル向けアプリの関係を示す出典は見つかりませんでした。
- タイで使われているカップル向けアプリの例・表現は調べていません。
- 「相手の新着」を名前で扱った研究・記事は見つかりませんでした。

---

## 6. つらい思い出への配慮（Sensitive-content controls）と、懐かしさの設計の手引き

### Takeaway
各社の配慮は「人を隠す（減らす/ブロック）」「日付・期間を隠す」「表示を減らす」「全部オフ」「通知だけ止める」「除いて作り直す」の6種類にまとまります。懐かしさの心理学では、懐かしさは「ほろ苦いが、主に良い、人とのつながりの感情」で、落ち込みや孤独のときに起きやすいとされます。CHI 2022 の研究は、ほろ苦い表示の受け止め方を左右するのは「予期していたか」「どんな状況で見たか」「気持ちの意味づけができるか」の3つだとしています。

### Cited Findings

#### K1. Hide person / Show less / Block（人物を表示しない・一部表示・ブロック）
- **日本語の表記**: 「人物とペットを表示しない」、その中の「一部表示」（グループ写真以外では出さない）と「ブロック済み」— [ライフハッカー日本版 2023](https://www.lifehacker.jp/article/2310-how-to-hide-someone-in-your-google-photos-memories/) / [Google フォト ヘルプ](https://support.google.com/photos/answer/9454489) / [Android Headlines 2024](https://www.androidheadlines.com/2024/08/google-photos-now-lets-you-block-a-persons-face-from-memories.html) 🔎
- 効く範囲について出典が食い違う: 公式ヘルプは「おすすめの思い出の列」に効くとし、別の記事は「作成物や検索にも効く」とする ❓ — [Google フォト ヘルプ](https://support.google.com/photos/answer/9454489) / [Android Police 2021](https://www.androidpolice.com/2021/05/31/how-to-hide-people-pets-dates-and-certain-creation-types-in-google-photos-memories/)
- 別の大手の写真アプリ: 人物ごとに「表示を減らす」「表示しない」（iOS 15 以降）— [PHILE WEB 2022](https://www.phileweb.com/sp/review/column/202201/18/1502.html) 🔎。SNS: 人の名前を入れて隠す。相手には知らされない。友達でなくてもよい — [AARP 2024](https://www.aarp.org/home-family/personal-technology/info-2024/facebook-stop-showing-memories.html)
- **OUR MEMORY への適合**: △ maybe — 顔の認識がなければ実現できない。代わりに「写真ごと」に隠す（K3）で足りる場面が多い（推論）。

#### K2. Hide dates / date ranges（日付・期間を非表示）
- **出典**: 「日付を非表示」で特定の日や期間を指定。古い記事では「非表示の期間を設定」。その期間の写真は思い出に出なくなる — [ライフハッカー日本版](https://www.lifehacker.jp/article/2310-how-to-hide-someone-in-your-google-photos-memories/) / [Google フォト ヘルプ](https://support.google.com/photos/answer/9454489) 🔎。1日から数か月・数年まで複数の期間を指定できる — [Android Police 2021](https://www.androidpolice.com/2021/05/31/how-to-hide-people-pets-dates-and-certain-creation-types-in-google-photos-memories/)。SNS では「新しい期間を追加」で始まりと終わりを指定 — [AARP 2024](https://www.aarp.org/home-family/personal-technology/info-2024/facebook-stop-showing-memories.html)。設定は写真を消すものではない — [ライフハッカー日本版 2026](https://www.lifehacker.jp/article/2602-google-photos-settings-that-made-it-less-annoying/) 🔎
- **OUR MEMORY への適合**: ◎ good — 「この日を表示しない」を「期間」に広げる。隠した日の一覧を設定画面で見て、いつでも戻せるようにする（推論）。

#### K3. Feature less（表示を減らす・おすすめを減らす）
- **出典**: ある大手の写真アプリでは、メモリーを長押しして「Feature Less（表示を減らす）」を選ぶと、特定の日・場所・人がおすすめの写真とメモリーに出る頻度が下がる。Mac では「Feature Fewer Memories Like This」。**一度減らした人を元に戻すには、メモリーの設定全体をリセットする必要がある** — [Apple: Personal Safety User Guide](https://support.apple.com/guide/personal-safety/ipsa4c9edc62/web)。リセットは「設定 > アプリ > 写真 > 提案されたメモリーをリセット」— 同上 🔎
- **OUR MEMORY への適合**: ◎ good — 写真1枚ごとの「流れる写真に出さない」。**大手のアプリの「全部リセットしないと戻せない」点は反面教師**にし、出さない写真の一覧から1枚ずつ戻せるようにする（推論）。

#### K4. Turn off featured content / holiday events（おすすめを表示しない・祝日のイベント）
- **出典**: 「設定 > 写真 > おすすめのコンテンツを表示」をオフにするとメモリーとおすすめの写真が消える。「祝日のイベントを表示」をオフにすると、住む国・地域の祝日のメモリーが出なくなる（別のスイッチ）— [Apple iPad ユーザガイド](https://support.apple.com/is-is/guide/ipad/manage-memories-and-featured-photos-ipad78e2c094/17.0/ipados/17.0) / [iDownloadBlog 2024](https://www.idownloadblog.com/2024/03/19/turn-off-memories-featured-photos-iphone-mac/) / [iPhone Mania](https://iphone-mania.jp/news-493461/) 🔎（「祝日のイベントを表示」の日本語表記は未確認 ❓）
- **OUR MEMORY への適合**: ◎ good（全部オフ）— すでに「流れる写真」をオフにできる。祝日は △ — 日本とタイの2つの国の祝日があり、2人にとって意味のある日は違うので、自動で祝日を使うより Our Story の記念日を使う方が合う（推論）。

#### K5. Snooze / Take a break（しばらく出さない）
- **出典**: SNS の「Take a Break」（相手を一時的に見えにくくする機能）を使っても、元恋人のつらい表示は残った — [CU Boulder Today 2020](https://colorado.edu/today/2020/02/13/how-social-media-makes-breakups-much-worse) 🔎。思い出の再提示そのものを「◯日間止める」機能の出典は、この調査では見つかりませんでした。
- **OUR MEMORY への適合**: ◎ good（推論）— 「しばらく昔の写真を出さない（7日・30日・自分で戻すまで）」。つらい時期（病気・家族の不幸）に、設定を探さずに上部から1タップで止められると良い。

#### K6. Remove and regenerate（除いて作り直す）
- **出典**: 2025年の1年のふりかえりでは、顔や写真を除いてから作り直せる — [Google blog 2025](https://blog.google/products/photos/google-photos-2025-recap/) / [9to5Google 2025](https://9to5google.com/2025/12/03/google-photos-2025-recap/) 🔎
- **OUR MEMORY への適合**: △ maybe — Memory Movie を見ている途中で「この写真を抜く」ができると良い（推論）。

#### K7. Ask first / Don't pre-fill（先に見せない・開くまで待つ）
- **出典**: 2014年の事例を受けた提案「利用者が見たいと分かるまで、写真を先に入れない」。理想的な利用者の先を見る「共感的な設計」 — [PBS NewsHour](https://www.pbs.org/newshour/nation/facebooks-inability-human-results-messy-year-review) / [Eric Meyer 2014](https://meyerweb.com/eric/thoughts/2014/12/24/inadvertent-algorithmic-cruelty/)
- **OUR MEMORY への適合**: ◎ good — 1年のふりかえりや「先月の Memory Movie」の提案は、写真ではなく文字（期間）だけの表紙にして、開いたときに初めて写真を見せる（推論）。

#### K8. Negative-memory classifier（つらい思い出の自動判定）
- **出典**: SNS の運営会社は、投稿をテーマで分類し「NegativeMemories」を作った（2017年）— [Facebook Research blog 2017](https://research.facebook.com/blog/2017/09/facebook-memories-the-research-behind-the-products-that-connect-you-with-your-past/) 🔎
- **OUR MEMORY への適合**: ✕ poor — 文章がない写真だけでは判定の根拠が乏しく、機械学習の費用もかかる。2人だけのアプリなら、利用者自身の操作（K2・K3・K5）で足りる（推論）。

#### 懐かしさ（nostalgia）の心理学 — 良い懐かしさと、ほろ苦い懐かしさ
- 懐かしさは、長く病気のように扱われてきたが、2000年ごろから研究で見直された — [Wildschut & Sedikides 2022（PDF）](https://www.southampton.ac.uk/~crsi/Wildschut%20&%20Sedikides,%202022.pdf) 🔎
- 定義: 「自己意識的で、ほろ苦いが主に良い、根本的に社会的な感情」— [Sedikides et al. 2015（PDF）](https://www.southampton.ac.uk/~crsi/Sedikides%20et%20al_Advances_2015.pdf) 🔎
- 懐かしい話はほろ苦いが、悪い感情より良い感情の表現がずっと多く、語り手のそばには親しい人がいることが多い — [Sedikides, Wildschut, Arndt, Routledge 2006（PDF）](https://eprints.soton.ac.uk/40350/1/UNPUBSedikides_Wildschut_Arndt_Routledge_2006.pdf) 🔎
- 働き: 人とのつながりを強める、自分への評価を高める、良い気分を生む（2006年の研究）。さらに意味（存在）・未来に向かう働き。これらは良い気分とは別に働く — [Wildschut & Sedikides 2022](https://www.southampton.ac.uk/~crsi/Wildschut%20&%20Sedikides,%202022.pdf) / [Sedikides et al. 2015](https://www.southampton.ac.uk/~crsi/Sedikides%20et%20al_Advances_2015.pdf) 🔎
- きっかけ: 落ち込んだ気分や孤独のような状態で起きやすい — [Sedikides et al. 2015](https://www.southampton.ac.uk/~crsi/Sedikides%20et%20al_Advances_2015.pdf) 🔎
- 注意: これらの出典の多くは同じ研究者たちのもので、彼らの枠組みを反映している。

#### ほろ苦い表示（bittersweet content）の受け止め方を左右する3つ
- 面接調査から、ほろ苦い表示の受け止め方を左右する3つの要素: (1) 予期していたか（expectedness）、(2) 見た状況（context of viewing）、(3) 気持ちの意味づけ（affective sense-making）— [Lustig, Konrad, Brubaker, CHI 2022（VIVO）](https://vivo-cub.colorado.edu/display/pubid_333252) / [Crossref: 10.1145/3491102.3502049](https://api.crossref.org/works/10.1145%2F3491102.3502049) / [Aminer](https://www.aminer.org/pub/6287042a5aee126c0f5b6c65/designing-for-the-bitersweet-improving-sensitive-experiences-with-recommender-systems) 🔎。思い出の影響は人によって同じではなく、幅広い必要に合わせることは未解決の課題 — 同上 🔎

### Inferences（OUR MEMORY 向けの手引き）
- **予期（expectedness）**: 昔の写真は「Memories の上部」という決まった場所にだけ出し、プッシュ通知・ロック画面・ウィジェットには出さない。
- **状況（context of viewing）**: 職場や電車でつらい写真が急に大きく出ないよう、アプリを開いた瞬間に動画の音を出さない、全画面にしない。昔の写真は「タップしたら大きく」にする。
- **意味づけ（affective sense-making）**: 自動で次へ進めず、その1枚に留まれるようにする（タップで止まる・戻れる）。書く機能は削除されたので、意味づけは「ふたりで一緒に見る・話す」に任せる。
- **操作の段階**: 1枚（K3: 流れる写真に出さない）→ 期間（K2）→ しばらく（K5）→ 全部オフ（K4）→ アプリごとしまう（C6）。どれも元に戻せ、何を隠したかを自分だけが一覧で見られるようにする。
- **文言**: 中立的に（「1年前の今日」「2025年12月」）。お祝いの言葉・絵文字・「素敵な思い出！」は使わない。
- **2人の設定**: 再提示の設定は1人ずつ。相手には知らせない。
- 懐かしさは「人とのつながり」を強める感情なので、2人で写っている写真・2人が同じ日に撮った写真を優先して選ぶ規則は、心理学の知見と合う（推論）。

### Gaps
- Lustig 2022 の具体的な設計提言、2017年の SNS 運営会社の研究の数字は、本文を取得できず確認できていません。cmci.colorado.edu と research.facebook.com をネットワーク設定で許可すれば読めます。
- 思い出の再提示を「◯日間止める」機能を持つ製品の例・研究は見つかりませんでした。
- 懐かしさの心理学で、タイ・日本の文化差（懐かしさの感じ方の違い）を扱った研究は探していません。
- 日本語の UX 記事で「思い出の再提示の害」を論じたものは見つかりませんでした（見つかったのは設定方法の記事のみ）。
- 2026年時点の各社の最新の設定名（特に iOS 26 以降の日本語表記）は、この調査では確かめきれていません。
