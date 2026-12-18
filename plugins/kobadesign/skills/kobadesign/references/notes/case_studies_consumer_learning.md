# 好かれているアプリは「なぜ」使いやすいのか ― SNS・チャット・写真・語学・音楽・旅行アプリのケーススタディと、OUR MEMORY／KR EDGE／タイスタへの応用（2026-12-10 時点）

> **作成**: 2026-12-10（調査時点。各アプリの刷新の日付は本文に付けた）
> **範囲**: Instagram・LINE・iMessage／WhatsApp・Apple 写真・Google フォト・Between・BeReal／Locket・Duolingo・Anki・ほかの語学アプリ（Busuu・Speak・Ling・Drops・CapWords・タイ語の声調アプリ）・Spotify／Apple Music・Airbnb。
> **前の調査との関係**: `docs/research_notes/UIの配置と動きのパターン/memory_presentation.md`（思い出の再提示・物語の形式・見た目の比喩・calm／slow technology・ふたり向けのパターン・つらい思い出への配慮）と `coupply_analysis.md`（COUPPLY の機能と UI、「タブはラベル付きで少なく」「刷新は段階的に」など）は読んだうえで、**同じ内容は繰り返さない**。Google フォト／Apple 写真の「思い出（Memories）」の見せ方、ケン・バーンズ効果、1年のふりかえりなどは memory_presentation.md を見てください。
> **記号**:
> - ✅ = WebFetch でページ本文を取得して確認した。ただし取得ツールは小さなモデルの要約を通すので、引用は原文と一字一句同じでない可能性が少しある。
> - ❓ = 検索結果の抜粋・要約だけで、本文は読めていない。または確認できなかった。
> - （判断）= 出典のない私の推論・提案。
> **調べ方の限界（重要）**: このセッションのネットワークは許可リスト制でした。techcrunch.com・macrumors.com・9to5mac.com・nngroup.com・blog.duolingo.com・lycorp.co.jp・help.line.me・engineering.atspotify.com は名前解決できず、theverge.com は取得を断られました。**これらのサイトの内容はすべて ❓（検索の抜粋だけ）** です。本文を読めたのは apple.com／support.apple.com／apps.apple.com／developer.apple.com／support.google.com／blog.google／between.us です。help.instagram.com は本文が空で読めませんでした。途中で利用上限に達して一度中断したため、調べきれなかった部分は各節の「Gaps」に書きました。
> **前提にした各アプリの仕様**:
> - OUR MEMORY：`memory-eve/CLAUDE.md`（2026-12-10 ✏️）に従う。「写真・動画そのものは見るだけ（写真のメモ・出来事の文章・アルバムの説明はなし）。会話・コメント・リアクション・今日の質問・ひとりごと・リスト・Wiki・旅行・予定のカレンダー・生理・リマインダー・タイムライン・ふたりの地図は足す」。下のタブはホーム・思い出・トーク・カレンダー・マップ。iPhone が中心で、日本語とタイ語。※memory_presentation.md の冒頭には「書く機能はすべて削除」とあるが、その後の CLAUDE.md の決定で会話やコメントが加わった。本ノートは新しい方に従った。
> - KR EDGE：ウェブは「道具箱」（ログイン・口座の初期設定・記録の取り込み・GOALS・SETTINGS）。毎日の判定・振り返り・分析・ニュースはデスクトップの KR EDGE Terminal（2026-10-23 から）。
> - タイスタ：自分専用のタイ語学習 PWA。日本語の画面。レッスン・単語・SRS 復習・発音チェック。v2 では 2 人・2 コース・ペア機能（`study-language/docs/MULTI_COURSE.md` §5）。
> **まねしないこと**: ほかのサービスの名前・ロゴ・キャラクター・アイコン・文言はコピーしない。提案は「なぜ効くのか」を借りて、形を変えたものだけにした。

**早見表（アプリ → 効いている決定 → 主な応用先）**

| アプリ | 使いやすさ・楽しさを生んでいる決定（要約） | 主な応用先 |
|---|---|---|
| iMessage | リアクションは1人1つ、同じものをもう一度タップで外す。右スワイプで引用返信。予約送信は会話の中に「まだ送っていない」見た目で残り、送る前なら直せる ✅ | OUR MEMORY のトーク、KR EDGE の取り消し |
| LINE | 「既読」は返信できない相手でも「読んだ」と伝えるため（災害時の安心）❓。長押しでリアクション、同じ絵文字で取り消し ❓。タイではスタンプの文化が強い ❓ | OUR MEMORY のトーク |
| WhatsApp | リアクションを6種から始め、2か月後に全絵文字へ広げた。1メッセージに1つ ❓ | OUR MEMORY のトーク |
| Instagram | いいね数を隠す設定（他人の投稿・自分の投稿ごと）❓。2022年の全画面フィードは反発で撤回 ❓。2025年のタブ変更は最初は選択制 ❓ | OUR MEMORY・KR EDGE（数字を隠す） |
| Apple 写真 | iOS 18（2024）でタブをなくし1画面に → 反発 → iOS 26（2025）で Library／Collections のタブを復活 ✅。地図は「写真のサムネイルをタップ → その場所の全部」「近くの写真を表示」✅ | OUR MEMORY のマップ・ナビ全体 |
| Google フォト | パートナー共有は「全部／特定の人だけ／この日以降」を選べ、相手は自動保存、通知は切れる ✅。Ask Photos は遅さと質で一時停止し、従来の検索の速さを取り戻して再開 ❓ | OUR MEMORY のタイムライン・検索、KR EDGE の AI 分析 |
| Between | 連絡先は恋人1人だけ。共有カレンダーは「設定も同期もいらない」✅ | OUR MEMORY のカレンダー |
| Locket | ホーム画面のウィジェットに写真が届く。友だちは20人まで。リアクションは「数えない・記録しない」✅ | OUR MEMORY のホーム・リアクション |
| BeReal | 1日1回、ランダムな時刻の通知、2分以内に撮る ❓。「命令口調」「遅れても困らない」「機能の足しすぎ」で失速 ❓ | OUR MEMORY の今日の質問、KR EDGE の毎日の点検 |
| Duolingo | 「教育ではなく楽しさと動機づけの会社」✅。木から1本道（path）へ（2022）✅／❓。正解のたびの音と小さな動き ❓。登録を後ろにずらして DAU 約20%増 ❓。ハートからエナジーへ（2025）で反発 ❓ | タイスタ全体、KR EDGE の続ける仕組み |
| Anki | 4つの評価ボタン。迷うなら「Again／Good」の2つだけでよいと公式に案内 ❓。「Hard」の誤用が問題 ❓ | タイスタの復習、KR EDGE の振り返り |
| Drops／Ling／声調アプリ | 5分で終わる、絵だけで意味を伝える、キーボードを使わずスワイプとタップ ✅。タイ語の5つの声調を音声認識で判定、間違えた語だけ戻ってくる ✅。自分と手本の音の高さを線で並べる ❓ | タイスタ |
| Spotify／Apple Music | 2023年の縦スクロールのホームは「探しにくい」「音つきで自動再生」と不評 ❓。ミニプレーヤーを下に固定、スワイプで曲送り ❓ | OUR MEMORY のホーム、動画の自動再生 |
| Airbnb | 地図＋下から引き出す一覧（段階で止まる）、地図を動かすと一覧も変わる ❓。2025年は入口を3つの大きな絵のアイコンに ❓ | OUR MEMORY のマップ・旅行、KR EDGE のチャートと一覧 |

---

## 1. アプリごとに、使いやすさ・楽しさを生んでいる具体的な決定は何か（根拠つき）

### Takeaway
好かれているアプリの「使いやすさ」は、見た目よりも **(a) 1つの操作に1つの意味（長押し＝リアクション、右スワイプ＝返信など）、(b) 自分でやったことは同じ操作で取り消せる、(c) 小さく速い1回分（5分のレッスン、1日1枚）、(d) 数字より「誰が・見た」を伝える、(e) 少人数の閉じた輪** という決定から生まれている。根拠を本文で確認できたのは Apple・Google・Between・Locket・Drops・Ling・Duolingo（Apple の記事）で、Instagram・LINE・Spotify・Airbnb の多くは検索の抜粋だけ（❓）。

### Cited Findings

#### 1-1. Instagram（フィード・投稿・いいね・ストーリーズ・DM）
- いいね数を隠す設定が3種類ある ❓: 「設定 → いいねとシェアの数」で**他人の投稿の数を隠す**。投稿の前に「詳細設定」で**その投稿のいいね・再生数を隠す**（本人には合計が見える）。プロフィールの「自分のいいね」で、**自分が付けたいいねを誰が見られるか**（全員・フォロー中・親しい友達・なし）を選ぶ — [Hide or unhide like counts](https://help.instagram.com/113355287252104/)、[Manage who can see your likes](https://help.instagram.com/963701761845404/)（本文は空で読めず、検索の要約のみ）
- 2025年のナビの変更 ❓: 2025年9月末、インドで「Reels を先に」の画面を試験。Mosseri 氏は「ここ数年の成長の大半は Reels と DM」と説明。タブは「ストーリーズとフィード → Reels → DM」の順になり、タブの間を左右スワイプで移れる。作成ボタンは左上へ。最初は選択制で、Mosseri 氏は変更に「慣れるまで時間がかかることがある」と述べた。11月には広く展開 — [Meta Newsroom 2025-09](https://about.fb.com/news/2025/09/in-india-instagram-debuts-a-reels-first-experience-for-its-mobile-app/)、[Engadget](https://www.engadget.com/social-media/instagram-tests-new-layout-that-puts-the-spotlight-on-reels-and-dms-215407062.html)、[RMIT 2025-11](https://www.rmit.edu.au/news/media-releases-and-expert-comments/2025/nov/instagram-updates)
- ダブルタップでいいねを誰が・いつ・なぜ設計したかは、信頼できる出典が見つからなかった（Gaps 参照）— 検索結果は一般的な解説ブログのみ ❓ [Cal Poly blog](https://grandavehousing.calpoly.edu/blog/double-tap-to-like-instagrams-heart-feature-explained-1764798441)

#### 1-2. LINE（日本・タイのチャット）
- 「既読」は、**相手が緊急時で返信すらできなくても、読んだことが伝わるように**付けた機能と説明されている ❓。J-CAST（2016-03-15）は朝日新聞（2016-03-12）の報道を引き、「返信する余裕がなくても、既読と分かれば安心する」という災害時の要請から実装されたと紹介。同じ記事は、ネットで広まった「震災の親子のLINE」の話は創作の可能性が高いとも書く — [J-CAST 2016](https://www.j-cast.com/2016/03/15261397.html)、学術論文でも安否確認のためと説明 ❓ [IGI Global](https://new.igi-global.com/article/nobody-read-or-reply-your-messages/198333)
- LINE は 2011-06-23 公開。運営会社は東日本大震災で通信が乱れた経験から生まれたと説明 ❓ — [LINEヤフー サステナビリティ](https://www.lycorp.co.jp/ja/sustainability/csr/article/005/)、[Business Insider](https://www.businessinsider.in/how-japans-most-popular-messaging-app-emerged-from-the-2011-earthquake/articleshow/28713054.cms)。**食い違い**: Wikipedia のノートでは「開発は震災より前から」という異論がある ❓ — [Talk:Line](https://en.wikipedia.com/wiki/Talk:Line_(application))
- 「既読無視」「未読無視」という言葉ができるほど、既読表示は心理的な負担にもなった（論文の題名のみ確認）❓ — [国立国会図書館サーチ「既読無視と未読無視」](https://ndlsearch.ndl.go.jp/en/books/R000000004-I027958629)
- ヘルプの要約では「通知を受け取った時点で『既読』が付く場合があり、必ずしも開いたとは限らない」とあるが、要約の読み違いの可能性があり未確認 ❓ — [LINE ヘルプ](https://help.line.me/line/smartphone/?contentId=20021705)
- リアクション ❓（第三者の解説）: メッセージを**長押し → メニューの上に並んだ絵文字をタップ**。**同じ絵文字をもう一度タップで取り消し**、別の絵文字で変更。送信から7日以内なら変更・削除できる — [luft.co.jp](https://www.luft.co.jp/media/use-themhow-to-cancel-change/)
- 送信取消 ❓: メッセージ・スタンプ・画像・動画・ボイス・URL・位置情報・ファイルを取り消せるが、**相手のスマートフォンに出た通知は取り消せない** — [gori.me](https://gori.me/line/line-news/101911)
- タイのスタンプ文化 ❓（2016〜2018年ごろの記事が中心で古い）: タイは LINE スタンプのダウンロード収入で世界3位の市場。クリエイターズスタンプは2014年からタイに登場し、約4万6千セットを12万人以上のタイ人が作った。人気の理由は「かわいい絵」と「はっきりした気持ちの表現」。キャラクターがなく**文字だけのスタンプ**も伸びている — [Nation Thailand](https://www.nationthailand.com/business/30372632)、[Bangkok Post](https://www.bangkokpost.com/business/general/1311251)。2026-07-15 付の LINE の発表「アジアでどう愛されているか」もあるが本文未読 ❓ — [LINE PR](https://www.linecorp.com/pr/news/global/20260715/)

#### 1-3. iMessage と WhatsApp（リアクション・返信・メディア）
- iMessage の Tapback ✅（バージョン表記なし。ページのリンクには iOS 27 の版がある）: メッセージを**ダブルタップまたは長押し**。ハート・👍・👎・笑い・!!・? と、**どの絵文字・ステッカー・ミー文字でも**付けられる。「**1つのメッセージに付けられる Tapback は1つ**」。複数の人が付けると重なって表示され、**その重なりをタップすると誰が付けたかが上に出る**。「**自分が付けたものだけ変更・削除できる**」。消すときは「**同じ Tapback をもう一度タップ**（強調表示が消える）」 — [Apple サポート: Tapback](https://support.apple.com/guide/iphone/react-with-tapbacks-iph018d3c336/ios)
- iMessage の返信 ✅: 「**返信したい吹き出しを右にスワイプ**」または長押し →「返信」。返信は元のメッセージを引用し、混み合った会話を追いやすくする。グループでは全員に見える。個別に返したいときは相手のアイコンから。「**会話に戻るには、ぼかした背景をタップ**」 — [Apple サポート: 送信と返信](https://support.apple.com/guide/iphone/send-and-reply-to-messages-iph82fb73ba3/ios)
- iOS 18（2024-06-10 発表）✅: Tapback を「**どの絵文字・ステッカーにも**」拡大。文字の効果（文字・語・絵文字を動かす）と太字など。**予約送信**:「予約したメッセージは会話の中に独自の見た目で残り、いつでも編集・取り消しできる」 — [Apple Newsroom 2024-06-10](https://www.apple.com/newsroom/2024/06/ios-18-makes-iphone-more-personal-capable-and-intelligent-than-ever/)
- iOS 26（2025-06-09 発表）✅: グループで「入力中」の表示、投票が役立ちそうな場面で投票を提案、会話の背景 — [Apple Newsroom 2025-06-09](https://www.apple.com/newsroom/2025/06/apple-elevates-the-iphone-experience-with-ios-26/)
- WhatsApp のリアクション ❓: 2022年2月のベータは**6種類**（👍❤️😂😮😢🙏）から。2022年5月に一般公開、**長押しで選ぶ**、1メッセージに1つ、消えるメッセージに付けたリアクションは一緒に消える。2022年7月に**すべての絵文字**へ拡大 — [GSMArena 2022-05](https://www.gsmarena.com/whatsapp_message_reactions_rolling_out-news-54219.php)、[GSMArena 2022-07](https://m.gsmarena.com/you_can_now_react_to_whatsapp_messages_with_any_emoji-news-55008.php)、[MacRumors 2022-02](https://www.macrumors.com/2022/02/02/whatsapp-message-reactions-iphone-coming/)

#### 1-4. Apple 写真（iOS 18／26 の刷新と反発、地図）
- iOS 18（2024-06-10 発表、同年9月に公開）✅:「**史上最大の刷新**」。「単純化した**1つの画面**に見慣れたグリッド」「アルバムを作らなくてもテーマで見られる**コレクション**」「よく使うコレクションを**ピン留め**」「毎日入れ替わるハイライトの**カルーセル**」「アプリ全体で**自動再生**」「ライブラリは人それぞれなので**カスタマイズ**できる」 — [Apple Newsroom 2024-06-10](https://www.apple.com/newsroom/2024/06/ios-18-makes-iphone-more-personal-capable-and-intelligent-than-ever/)
- Apple の説明 ❓: Human Interface Design の Billy Sorrentino 氏は、アプリの中を探し回る代わりに AI に支えられた1つの画面にした、狙いは「**手間（friction）を取り除く**」ことだと述べた — [9to5Mac 2024-07-05 インタビュー](https://9to5mac.com/2024/07/05/ios-18-photos-app-redesign-interview/)、[heise](https://heise.de/-9794786)、[Engadget](https://www.engadget.com/how-apple-redesigned-its-photos-app-around-customization-120038901.html)
- 反発 ❓: 公開から2か月たっても評価が割れた（MacRumors 2024-11-21）。iOS 18 に上げない人や、昔の画面を再現する有料アプリまで出た — [MacRumors 2024-11-21](https://www.macrumors.com/2024/11/21/apples-photos-app-overhaul-controversial/)、[TechCrunch 2025-06-09](https://techcrunch.com/2025/06/09/after-user-backlash-apple-brings-back-tabs-to-the-photos-app-in-ios-26/)
- iOS 26（2025-06-09 発表）✅:「写真アプリは **Library と Collections の別々のタブ**に」 — [Apple Newsroom 2025-06-09](https://www.apple.com/newsroom/2025/06/apple-elevates-the-iphone-experience-with-ios-26/)。発表で Craig Federighi 氏は「多くの方が写真アプリのタブを恋しく思っていました」と述べた ❓、検索のタブもある ❓、ただし iOS 18 以前に完全に戻ったわけではない ❓。Tom's Guide は「12か月で2度目の刷新」と書いた ❓ — [9to5Mac 2025-06-09](https://9to5mac.com/2025/06/09/ios-26s-photos-app-re-adds-the-tab-bar-a-major-design-reversal/)、[Tom's Guide](https://www.tomsguide.com/phones/iphones/ios-26-has-brought-yet-another-photos-app-overhaul-for-your-iphone-heres-how-its-different)
- Liquid Glass の狙い ✅:「**内容にもっと集中できる**」「**すぐに見慣れた**感じのまま、より表情豊かで楽しく」 — [Apple Newsroom 2025-06-09](https://www.apple.com/newsroom/2025/06/apple-elevates-the-iphone-experience-with-ios-26/)
- 場所で見る（地図）✅:「Library → 並べ替えとフィルタ → 地図を表示」。「**位置情報（GPS）が埋め込まれた写真・動画だけ**が出る」。「ピンチで拡大・縮小、ドラッグで別の場所」。「**写真のサムネイルをタップすると、その場所で撮った写真・動画をすべて表示**」。写真の場所を見ているときは「**近くの写真を表示**」。コレクション（旅行など）からも「その他 → 地図を表示」 — [Apple サポート: 場所で見る](https://support.apple.com/guide/iphone/browse-photos-and-videos-by-location-iph390138909/ios)。**食い違い**: 別の Apple ページの要約では「Collections のピン留めの下の Map コレクション」から開くとあり、版によって入口が違う可能性がある ❓（同じ URL の地域版）
- 同じサポートページの版の選択肢には iOS 27 があった ✅（2026年秋の iOS 27 で写真アプリがどう変わったかは調べられていない → Gaps）

#### 1-5. Google フォト（パートナー共有・Ask Photos・共有アルバム）
- パートナー共有 ✅: 共有する範囲は「**全期間／この日以降**」と「**すべての写真／選んだ人が写っている写真だけ**」、ほかのアプリの写真を含めるかも選ぶ。「バックアップされると**自動で共有**」。相手は「自分のアカウントに保存」を選ぶと自動で保存でき、**共有が続く限り相手の容量を使わない**。自分の編集・削除は、相手が保存済みのコピーには影響しない。止め方は3段階（**全部やめる／パートナーを外す／1枚だけ外す**）。**通知は切れる**。限界として「顔での絞り込みは完全でない」「日付が間違った写真は範囲外でも共有されることがある」「**一度に1人とだけ**」と書いてある — [Google フォト ヘルプ](https://support.google.com/photos/answer/7378858?hl=en)
- 変更の経緯 ❓: 2024年11月にほかのアプリ由来の画像（スクリーンショットなど）を共有しない変更 → 不評 → 2025年3月に「ほかの Android アプリの内容を含める」切り替えで復活 — [9to5Google 2024-11-14](https://9to5google.com/2024/11/14/google-photos-partner-sharing-other-apps-change/)、[9to5Google 2025-03-06](https://9to5google.com/2025/03/06/google-photos-partner-sharing-from-other-apps-screenshots-change/)
- 共有アルバム ✅: 端末に関係なく「見る・コメント・いいね・追加」ができる。「思い出を共有」は**共有の要望で1番多かった**（Dave Loxton 氏、PM、2022-12-13） — [Google blog 2022-12-13](https://blog.google/products/photos/share-with-google-photos/)
- Ask Photos ✅（Jeremy Selier 氏、2024-05-14）: 質問を理解 → 探し方を計画 → 写真の中身を見て関係を判断 → 答えと写真を選ぶ。「**訂正や追加の情報を覚えて次に生かす**」。「試験的で、すべて正しいわけではない」と明記。プライバシーについて「広告には使わない」「人が会話を読むのは乱用対応などまれな場合だけ」「写真の外の生成 AI の学習には使わない」。**2026-10-16 の追記**で、連携をオンにした場合は「ほかの Google の体験の個人化」に使われ、設定によっては広告や生成 AI の学習にも使われうる、と変わった — [Google blog 2024-05-14（2026-10-16 追記あり）](https://blog.google/products/photos/ask-photos-google-io-2024/)
- Ask Photos の一時停止 ❓: 2025年6月初め、PM の Jamie Aspinall 氏が X で「**遅さ（latency）・質・UX の点で、あるべき姿に達していない**」と書き、ごく少人数の段階で展開を止めた。新版は「**元の検索の速さと再現率を取り戻す**」。報道では、複雑な質問の処理が「beach」「dog」のような単純な検索まで遅くしていた。6月下旬に従来の検索と AI を組み合わせて再開 — [Engadget](https://www.engadget.com/ai/google-has-paused-the-ask-photos-rollout-182409437.html)、[Android Authority](https://www.androidauthority.com/google-photos-ask-photos-pause-3563859)、[TechCrunch 2025-06-26](https://techcrunch.com/2025/06/26/google-photos-merges-classic-search-with-ai-to-speed-up-results)

#### 1-6. Between（カップルアプリ）
- ✅ 公式サイト:「恋人どうしのためのアプリ」。**連絡先は恋人1人だけ**（The New Yorker の引用）。チャット（スタンプ・顔文字・GIF の自撮り）、写真・動画・メモの**共有の思い出**（機種変更しても残る）、無料通話、**記念日**（初めて会った日・記念日・旅行）、**共有カレンダーは「設定も同期もいらない」**。© 2025 DLT Partners Inc. 利用者数や公開日は書かれていない — [between.us](https://between.us/)

#### 1-7. BeReal と Locket（親しい人とのやりとり）
- BeReal の設計 ❓: **毎日ランダムな時刻に通知**、**2分以内**に前と後ろのカメラで同時に撮る。撮り直しと遅れた投稿には印が付く — [Bournemouth Univ. 論文 PDF](https://eprints.bournemouth.ac.uk/41574/3/Rise%20and%20fall%20of%20BeReal.pdf)、[Dazed](https://www.dazeddigital.com/life-culture/article/61166/1/why-did-bereal-fail-social-media-instagram-authenticity)
- BeReal の失速の理由として挙げられたもの ❓: 遅れて投稿しても「困ることがない」、指示が「命令口調（bossy）」、1日1枚なので戻ってくる理由が少ない、本来の魅力から離れる機能の追加、有名人やブランドの参加。2022年8月に月間7,350万人とされるが、数字は出典で違い、BeReal は外部推計に反論した。2024年6月に Voodoo が買収 — [Platformer](https://platformer.news/how-bereal-missed-its-moment)、[TechCrunch 2023-09-29](https://techcrunch.com/2023/09/29/bereal-pushes-back-at-report-that-its-losing-steam-says-it-now-has-25m-daily-users)、[Dazed](https://www.dazeddigital.com/life-culture/article/61166/1/why-did-bereal-fail-social-media-instagram-authenticity)
- Locket ✅（App Store の説明）:「親しい友だちの写真が**ホーム画面に直接届くウィジェット**」「スマートフォンのロックを外すたびに新しい写真が見られる」「仲良くいられるよう、**友だちは20人まで**」「撮りためた写真は**履歴**になる」「**見たよ、と伝える**リアクションを送れる」「**リアクションは数えないし、記録もしない**」「毎月末に**まとめの動画**」。評価 4.8（60.1万件）。プライバシー表示には追跡に使うデータの項目もある — [App Store: Locket Widget](https://apps.apple.com/app/id1600525061)
- Locket の始まり ❓: 開発者 Matt Moss 氏が**恋人への誕生日プレゼント**として作った（遠距離になってもつながるため）。2022年1月1日に公開、TikTok で広まった。2022年の App Store Awards で Cultural Impact — [VnExpress](https://e.vnexpress.net/news/tech/personalities/how-a-gift-for-his-girlfriend-changes-locket-founder-matt-moss-s-life-5106478.html)、[TechCrunch 2022-01-11](https://techcrunch.com/2022/01/11/locket-an-app-for-sharing-photos-to-friends-homescreens-hits-the-top-of-the-app-store)、[App Store Awards 2022](https://apps.apple.com/us/story/id1647059807)（このページは 404 で本文未確認）

#### 1-8. Duolingo（レッスンの流れ・反応・連続日数・音・マスコット・はじめの体験）
- ✅ Apple「Behind the Design: Duolingo」（2023-06-05）: デザイン担当 VP の Ryan Sims 氏「**Duolingo の秘密は、教育の会社ではなく、楽しさと動機づけの会社だということ**」「楽しさがいちばん大事」。キャラクターは「人々が Duo とどうつながるかを見て」作られ、**全体を通して同じ人物に出会う**世界にした（物語が矛盾しないよう書く担当者がいる）。以前の「木」の形では「同じ時間、同じ数のレッスンをしても、**2人が違う場所に行き着く**」ので、「**path（1本の道）**」に作り直した（「製品戦略の完全な再起動」）。レッスンは「**きびきびと軽く**、繰り返しで言葉の土台を作る」。記事の地の文では「**正解したときのキャラクターの小さな動き自体がごほうび**」 — [Apple Developer 2023-06-05](https://developer.apple.com/news/?id=jhkvppla)
- 2023年の Apple Design Awards「Delight and Fun」部門の受賞 ❓ — [Apple Developer 検索結果](https://developer.apple.com/design/awards/2023/)
- 登録を後ろにずらす ❓: 登録画面をレッスンの後（ひと区切りの後）に移しただけで **DAU が約20%増えた**、と First Round のインタビューを引く記事。一次資料ではない — [Taplytics](https://taplytics.com/blog/duolingo-ab-test-onboarding)
- はじめに「最初から始める」か「**実力判定テストで先へ飛ぶ**」かを選ぶ ❓ — [Duolingo blog](https://blog.duolingo.com/duolingo-101-how-to-learn-a-language-on-duolingo)
- 動きの作り方 ❓: 連続日数の節目のお祝いアニメは、**ラフを何度も作ってリズムと勢いを詰める** — [Duolingo blog: streak milestone](https://blog.duolingo.com/streak-milestone-design-animation)。デザイナーの投稿として「何かを感じさせる」「**音がなくても、どのアニメにも『拍（beat）』を持たせる**」「**飾りのための飾りはしない**」（SNS の投稿で公式文書ではない）❓ — 検索結果の要約
- 音 ❓: 正解のたびの短い音が「進んでいる」合図になる、という第三者の分析 — [The Cognitive Load](https://thecognitiveload.substack.com/p/a-40-day-duolingo-streak)

#### 1-9. Anki と SRS（復習の画面）
- ❓ 公式マニュアル: 4つのボタン（Again／Hard／Good／Easy）を使いにくいなら、**Again（間違い）と Good（正解）の2つだけ使ってよい**。Easy は学習中のカードをすぐ復習段階へ移す。Hard は今の段階を繰り返す — [Anki Manual: Studying](https://docs.ankiweb.net/studying.html)、[Deck Options](https://docs.ankiweb.net/deck-options.html)
- ❓ FSRS（新しい間隔の計算方式）で問題になったのは**評価の誤用**: 忘れたのに Hard を押す人がいる。フォーラムでは「Again＝不正解、Hard／Good／Easy＝正解、と UI で分かるようにして」という要望。ボタン名を変えたい要望や、「Pass／Fail の2つだけ」にするアドオンもある — [Anki Forums: misusing Hard](https://forums.ankiweb.net/t/how-to-prevent-users-from-misusing-hard-ideas-are-welcome/49092.md)、[Forums: change UI](https://forums.ankiweb.net/t/add-a-setting-to-modfiy-the-text-of-the-answer-keys-labels/60581)、[passfail2](https://github.com/lambdadog/passfail2)

#### 1-10. ほかの語学アプリ（Drops・Ling・タイ語の声調アプリ・Speak・Busuu・CapWords）
- Drops ✅（App Store の説明、日本語版）:「**毎日5分のレッスン**」「**100% 絵**：絵が直接意味を運ぶ」（母語を通さない）「**キーボード入力はとても遅い。すばやいスワイプとタップを**」「ゲームがなぜ楽しいかを抽出した」。評価 4.8（約2千件）。間隔反復の記述はなかった — [App Store: Drops](https://apps.apple.com/us/app/learn-japanese-drops/id1227950969)
- Ling（タイ語）✅: 200以上の**短いレッスン**。「**音声認識でタイ語の5つの声調**の正しい発音を身につける」。タイ文字を1か所にまとめた**文字のタブ**。復習タブの「練習する語」は**最近間違えた語の一覧**で、正解すると外れ、間違えた語は「定着するまで」戻ってくる。365日までの連続日数の節目、ホーム画面の連続日数ウィジェット、年末のまとめ。評価 4.7（3.4千件）。**レビューの不満**: 2019年「単語をタップして意味を見られない」「間違えた問題で英訳が出ない」、2020年「会話の吹き出しで丁寧な言い方とくだけた言い方が混ざる」「ローマ字の横にタイ文字も出してほしい」 — [App Store: Ling Thai](https://apps.apple.com/us/app/id1299519848?l=en-us)
- タイ語の声調アプリ ❓（App Store／Google Play の説明のみ）: glot.it は**手本の声と自分の音の高さを線で比べる**＋文字のなぞり書き。Ravela Thai は「発音ラボ」で自分の音の高さとネイティブを並べる。Thai Language Tones はマイクに話すと**音の高さの線をその場で描く** — [glot.it](https://play.google.com/store/apps/details?id=com.glotit.app)、[Ravela Thai](https://apps.apple.com/app/id6794005769)、[Thai Language Tones](https://apps.apple.com/us/app/id1064086189)
- Speak ❓: 「使える表現を学ぶ → **口が自動で動くまで練習** → AI の先生と会話で使う」の3段。第三者のレビューでは、会話のあとのフィードバックが短い、上級では繰り返しが退屈 — [LanguaTalk 2026](https://languatalk.com/blog/speak-app-review/)
- Busuu ❓: AI の判定に加えて**ほかの学習者（ネイティブ）が添削する**仕組み。返事はすぐには来ない — [Toolradar](https://toolradar.com/compare/speak-vs-busuu)
- CapWords ✅（予告文のみ）: 「**ステッカーが中心**の語学アプリ」。Apple Design Award 受賞。画面写真の説明は「赤いマグカップのステッカーに『Taza』の文字」「アンプ・アイスティー・アヒル・恐竜のおもちゃ…のステッカー」 — [Apple Hello Developer 2025-12](https://developer.apple.com/hello/december25/)（本文の記事は未読）

#### 1-11. Spotify と Apple Music（ホームの個人化・再生画面）
- 2023年3月の縦スクロールのホーム ❓: Spotify の説明は「本格的に聴く前に**試してみたい**次の世代の聴き手のため」「フィードで過ごす時間を最大化しているわけではない」。不満は「どこまでもスクロールする」「音楽を見つけにくい」「**最近再生した**・**もう一度聴く**の欄がなくなった」「カードが**音つきで自動再生**」 — [Trusted Reviews](https://www.trustedreviews.com/opinion/the-spotify-redesign-is-a-mess-4312654)、[Tom's Guide](https://www.tomsguide.com/opinion/spotifys-redesign-is-so-bad-im-considering-switching-to-apple-music)、[Spotify Community](https://community.spotify.com/t5/App-Features/New-UI-on-iPhone-main-feed-is-horrible/td-p/5512238)
- 再生画面 ❓: リピートボタンを前面から「…」のメニューへ移す実験が批判され、元に戻した — [PhoneArena](https://www.phonearena.com/news/spotify-repeat-button-now-playing-screen-app-update_id114354)。Spotify は普通のタブバーと**下に固定したミニプレーヤー**に戻った — [MacStories](https://www.macstories.net/ios/spotify-brings-back-the-tab-bar-on-ios/)
- Apple Music ❓: iOS 26 で下の小さなミニプレーヤー、iOS 26.1 ベータで**ミニプレーヤーを左右スワイプして曲送り** — [RouteNote](https://routenote.com/blog/?p=106048)。YouTube Music は 2026年4月、再生画面の下半分に再生キュー、どこからでも上へスワイプで半分まで引き出せる形に — [9to5Google 2026-04-23](https://9to5google.com/2026/04/23/youtube-music-split-now-playing-redesign/)

#### 1-12. Airbnb（検索・地図と下から引き出す一覧・お気に入り）
- 地図＋一覧の形 ❓（開発者向け解説であり Airbnb の公式資料ではない）: **全画面の地図の上に、引き出せる一覧**。一覧は「少し見える／半分／全体」の段階（detent）で止まる。**地図を動かすと一覧が更新**され、地図が常に後ろにあるので場所の感覚を失わない。実装上は「一覧がスクロールできるうちは一覧を、いちばん上に来たら一覧そのものを動かす」受け渡しが要る — [vp0 tutorial](https://vp0.com/blogs/airbnb-style-bottom-sheet-react-native)、[Bubble forum](https://forum.bubble.io/t/bottom-sheet-a-native-feeling-swipe-up-drawer-with-snap-points/400179.md)。Airbnb の地図検索の研究の要約として「人はすべてのピンを見ない。場所と**まとまり（クラスタ）**で見て回る」「地図か一覧かで行動が変わる」 — [techscoop](https://techscoop.substack.com/p/how-airbnb-made-map-search-smarter)
- 2025年冬のリリース ❓: 地図に近くの名所・飲食店を表示、条件の**少し外の候補**を3種類の横スクロール列で見せる検索 — [Airbnb News](https://news.airbnb.com/product-releases/airbnb-2025-winter-release/)
- 2025年5月の刷新 ❓: アプリを開くと**3つのアイコン（家・ホテルの呼び鈴・気球）**が入口。レトロで立体的な絵。誰が描いたかは記事で食い違う（元 Apple のデザイナー〔Wired〕／社内チーム〔It's Nice That〕）。Bloomberg は「平らなデザインの終わり」と書いた — [It's Nice That](https://www.itsnicethat.com/articles/airbnb-app-redesign-140525)、[Bloomberg 2025-06-13](https://www.bloomberg.com/news/articles/2025-06-13/apple-airbnb-ditch-flat-app-icons-for-new-3d-ui-design)
- 2026年 ❓: AI 検索、旅行タブに**予約と近くの場所を並べた地図** — [TechCrunch 2026-09-30](https://techcrunch.com/2026/09/30/airbnb-adds-ai-search-more-social-features/)、[Airbnb 2026 fall update](https://news.airbnb.com/airbnb-2026-fall-update)

### Inferences
- （判断）**iMessage・LINE・WhatsApp は同じ「文法」に収束している**: 長押し（iMessage はダブルタップも）でリアクション、1人1つ、同じものをもう一度押すと消える。この「**押したものを同じ所でもう一度押せば戻る**」対称性が、取り消しの説明を不要にしている。
- （判断）**Locket と Instagram の「数を隠す」は同じ問題への答え**: 数字は比較と不安を生む。Locket は最初から数えず、Instagram は後から隠す設定を足した。ふたりだけのアプリでは数そのものに意味がない。
- （判断）**Between・Locket・Google フォトのパートナー共有は「輪を小さく固定する」ことで設定を減らしている**: 相手が1人（または20人まで）と決まっていれば、「誰に見せるか」を毎回聞かなくてよい。Between の「設定も同期もいらない」カレンダーはこの結果。
- （判断）**Apple 写真の地図は「地図 → その場所の写真の一覧」という一往復が中心**で、地図の上で細かく操作させない。サムネイルを押せば一覧、一覧から「近くの写真」で地図の外へ広げる。
- （判断）**Duolingo の楽しさは「派手さ」より「リズム」**: きびきびしたレッスン、正解のたびの小さな動きと音、節目だけの大きなお祝い。デザイナーの「どの動きにも拍を」「飾りのための飾りはしない」はそれを言い表している（❓の出典）。
- （判断）**Drops・Ling・声調アプリは、スマートフォンでの語学の弱点（入力が遅い・声調が見えない）を正面から外している**: キーボードを使わない、音の高さを線で見せる。

### Gaps
- Instagram のダブルタップでいいねの設計者・導入時期・理由は、信頼できる一次資料が見つからなかった。ストーリーズの操作（左右タップで送る・長押しで止める）や DM の設計の意図も、今回は調べられなかった（利用上限による中断）。
- LINE の「アルバム」「ノート」「返信（リプライ）」の設計意図、タイでの利用者数（最新）は未調査。LINE の公式ヘルプは本環境から読めなかった。
- Apple 写真のグリッドのピンチ拡大縮小（段階の数・日付見出し）と、iOS 27（2026年秋）での変化は未調査。
- Google フォトの思い出（Memories）は memory_presentation.md にあるため省いた。Ask Photos の UI（入力欄の位置・回答の見せ方）は本文で確認できていない。
- Spotify のホームの個人化（どの列をどの順で出すか）について、Spotify の公式なデザインやエンジニアリングの記事は本環境から読めなかった。
- Airbnb のお気に入り（ハート・Wishlist）の設計、Airbnb 公式のデザインブログの内容は見つけられなかった。
- Between の画面の細部（タブ構成・通知）、ほかのカップルアプリ（Paired など）は未調査。
- Speak・Busuu・Drops にタイ語のコースがあるかは確認できなかった。

---

## 2. 批判された選択と、そこから学べること

### Takeaway
反発を受けた変更には共通点がある。**(1) 慣れた道（タブ・最近の項目・選べる自由）を消した、(2) 罰や圧力を強めた、(3) 速かった基本の操作を遅くした、(4) 小さく親密だったものに外のもの（推薦・有名人）を混ぜた**。立て直した例は、慣れた道を戻す（Apple 写真のタブ、Spotify のタブバー）、選択制にする（Instagram 2025）、基本の速さを先に取り戻す（Ask Photos）という形だった。

### Cited Findings
| 時期 | アプリ | 変更 | 反応と結果 | 出典 |
|---|---|---|---|---|
| 2022-07 | Instagram | 全画面フィードと推薦の投稿を増やす | 「Instagram を Instagram に戻して」の署名が数日で20万超（有名人も共有）。Mosseri 氏は最初は続けると言ったが、全画面フィードの試験をやめ、推薦を「一時的に減らす」と表明。「一歩下がって立て直す」 ❓ | [NBC News](https://www.nbcnews.com/tech/tech-news/instagram-responds-backlash-changes-kim-kardashian-kylie-jenner-joined-rcna40027)、[Engadget](https://www.engadget.com/instagram-full-screen-feed-recommended-posts-185859342.html)、[Fortune](https://fortune.com/2022/07/29/instagram-changes-adam-mosseri-admits-algorithm-not-good-enough-following-kylie-jenner-criticism/) |
| 2022-08〜 | Duolingo | 選べる「木」から1本道の「path」へ | 長年の利用者が「選べなくなった」と反発、連続日数をやめた人も。Duolingo は「正しい使い方が分からないという声をよく聞いた」と説明、内部の数字では利用は同等、元に戻さない ❓ | [NBC News](https://www.nbcnews.com/tech/tech-news/duolingos-update-redesign-luis-von-ahn-interview-rcna44655)、[PiunikaWeb](https://piunikaweb.com/blog/duolingo-app-update-with-path-ui-faces-backlash-from-users) |
| 2023-03 | Spotify | 縦スクロールのホーム | 「探しにくい」「最近再生が消えた」「音つき自動再生」。リピートボタンを奥へ移した実験は批判で戻した ❓ | 1-11 の出典 |
| 2023〜2024 | BeReal | 1日1回・ランダム時刻・2分 | 「命令口調」「遅れても困らない」「機能の足しすぎ」「有名人とブランド」で失速、2024年6月に売却 ❓ | 1-7 の出典 |
| 2024-09 | Apple 写真（iOS 18） | タブをなくし1画面に、カルーセル、自動再生 | 評価が割れ、上げない人や昔の画面を再現する有料アプリまで。2025-06 の iOS 26 で Library／Collections のタブを戻した ✅（戻した事実）／❓（反発の詳細） | 1-4 の出典 |
| 2024-11 | Google フォト | パートナー共有からほかのアプリの画像を外す | 2025-03 に「含める」切り替えで戻した ❓、現在のヘルプにその項目がある ✅ | 1-5 の出典 |
| 2025-06 | Google フォト（Ask Photos） | AI の検索 | 「遅さ・質・UX がまだ」と PM が認めて一時停止、従来の検索の速さを取り戻して再開 ❓ | 1-5 の出典 |
| 2025-07 | Duolingo | 無料版のハートをエナジーに | エナジーは25、正解でも減るという不満、署名活動、700日超の連続日数でやめた例。Duolingo の説明は「1つの間違いでハート1つ失うのは、学びを支える最善の方法ではなかった」。展開は段階的 ❓ | [Android Authority](https://www.androidauthority.com/quitting-duolingo-energy-system-3599842/)、[Duolingo blog](https://blog.duolingo.com/duolingo-energy/)、[change.org](https://www.change.org/p/duolingo-hearts-not-energy) |
| 2025-09〜11 | Instagram | Reels と DM を前に、タブ間をスワイプ | 最初は選択制、「慣れるまで時間がかかる」と事前に認めた ❓ | 1-1 の出典 |
| 2026-10 | Google フォト（Ask Photos） | プライバシーの説明を追記 | 2024年の「広告に使わない」などの説明に、連携をオンにした場合は個人化・広告・学習に使われうる、という追記 ✅ | [Google blog](https://blog.google/products/photos/ask-photos-google-io-2024/) |
| 継続 | LINE | 既読表示 | 「既読無視」という言葉ができるほどの心理的な負担 ❓（論文の題名） | [NDL](https://ndlsearch.ndl.go.jp/en/books/R000000004-I027958629) |
| 継続 | Anki | 4つの評価ボタン | Hard の誤用で FSRS の計算が狂う。ラベル変更や2ボタン化の要望 ❓ | 1-9 の出典 |
| 2019〜2020 | Ling | 単語の意味をタップで見られない、間違えても訳が出ない、丁寧・くだけた言い方が混在 | App Store のレビュー ✅ | [App Store: Ling](https://apps.apple.com/us/app/id1299519848?l=en-us) |

### Inferences
- （判断）**教訓1：慣れた道を消すときは、代わりの道が「同じ数のタップ」で届くか確かめる**。Apple 写真も Spotify も、消したのは「よく使う場所へ1回で行ける道」だった。カスタマイズできることは、良い既定の代わりにならない（iOS 18 は「カスタマイズできる」と説明していた ✅ のに反発を受けた）。
- （判断）**教訓2：大きく変えるときは選択制で始め、「慣れが要る」と先に言う**。Instagram 2025 は 2022 の失敗の後で、この順にした。
- （判断）**教訓3：罰で続けさせる仕組みは、強めた瞬間に反発が来る**。Duolingo のエナジー、BeReal の「遅れ」の印。続けさせたいなら、休んでも失うものが小さい形にする。
- （判断）**教訓4：AI の新機能は、いちばん単純な使い方を遅くしてはいけない**。Ask Photos は「dog」の検索が遅くなったことが致命的だった。AI は「速い基本の道」の横に置く。
- （判断）**教訓5：親密さが売りのものに、外のもの（推薦・有名人・ブランド）を混ぜると価値が壊れる**。Instagram 2022 の推薦、BeReal の有名人。
- （判断）**教訓6：約束（とくにプライバシー）は後から変えると信用を失う**。Ask Photos の 2026-10 の追記は、最初の説明と違う方向。最初から「何に使わないか」を狭く正確に書く。
- （判断）**教訓7：1本道は迷いを減らすが、選ぶ自由を奪うと上級者が離れる**。Duolingo は「正しい使い方が分からない」初心者の問題を解いた代わりに、自由に選びたい人を失いかけた。本線＋寄り道できる道、の両方を置く。
- （判断）**教訓8：見るための表示（既読・連続日数）は、圧力にもなる**。LINE の既読は安心のためだったが、「既読無視」を生んだ。見せる情報には、隠す・弱める逃げ道を用意する。

### Gaps
- Instagram の 2025 年のナビ変更が、2026-12 時点で全員に強制になったかは確認できなかった。
- Duolingo のエナジーがその後どう調整されたか（撤回・変更）は確認できなかった。
- Apple 写真 iOS 18 の反発を数字で示す調査（満足度など）は見つからなかった。

---

## 3. すぐれたアプリに繰り返し現れるパターン

### Takeaway
調べたアプリに何度も出てきたのは、**「長押し＝その物への反応」「同じ場所で取り消せる」「小さな1回分」「数より誰が」「閉じた小さな輪」「地図と一覧の往復」「慣れた道を残す」「速い基本の道の横に新機能」「その場ですぐの反応（正解・見たよ）」** の9つ。どれも見た目の話ではなく、操作の約束ごと。

### Cited Findings
| パターン | 現れた例（出典） |
|---|---|
| P1. 長押し（またはダブルタップ）＝そのメッセージへの反応・メニュー | iMessage ✅ [Tapback](https://support.apple.com/guide/iphone/react-with-tapbacks-iph018d3c336/ios)、LINE ❓ [luft](https://www.luft.co.jp/media/use-themhow-to-cancel-change/)、WhatsApp ❓ [GSMArena](https://www.gsmarena.com/whatsapp_message_reactions_rolling_out-news-54219.php) |
| P2. 同じ場所でもう一度押せば取り消し（対称な取り消し）。自分のものだけ変えられる | iMessage ✅、LINE ❓。予約送信は会話の中に残り、送る前なら直せる・やめられる ✅ [Newsroom 2024](https://www.apple.com/newsroom/2024/06/ios-18-makes-iphone-more-personal-capable-and-intelligent-than-ever/) |
| P3. 右スワイプで引用返信、背景をタップで戻る | iMessage ✅ [返信](https://support.apple.com/guide/iphone/send-and-reply-to-messages-iph82fb73ba3/ios) |
| P4. 小さな1回分（5分、1日1枚、きびきびしたレッスン） | Drops ✅、Duolingo ✅ [Behind the Design](https://developer.apple.com/news/?id=jhkvppla)、Ling ✅、BeReal ❓ |
| P5. 数を出さない・隠せる。誰が反応したかは見せる | Locket ✅「数えない・記録しない」、Instagram ❓ いいね数を隠す、iMessage ✅ 重なりをタップで誰か |
| P6. 閉じた小さな輪で、設定を減らす | Between ✅ 1人だけ、Locket ✅ 20人まで、Google フォトのパートナー共有 ✅ 1人だけ |
| P7. 地図 ↔ 一覧の往復（地図で場所、一覧で中身） | Apple 写真 ✅ サムネイル → その場所の全部、近くの写真。Airbnb ❓ 地図を動かすと一覧が変わる |
| P8. 慣れた道を残す・戻す | Apple 写真 iOS 26 ✅、Spotify のタブバーとミニプレーヤー ❓、Instagram 2025 の選択制 ❓ |
| P9. 新機能（AI）は速い基本の道の横に | Ask Photos の一時停止と再開 ❓ |
| P10. その場ですぐの反応（正解の動き・音、見たよ） | Duolingo ✅（動き）／❓（音）、Locket ✅「見たよ」と伝えるリアクション、Ling ✅ 間違えた語が戻る |
| P11. 段階的に選べる共有の範囲（全部／人／日付）と、3段階の止め方 | Google フォト ✅ |
| P12. 内容が主役、操作の部品は控えめ | Liquid Glass の狙い「内容にもっと集中」✅ [Newsroom 2025](https://www.apple.com/newsroom/2025/06/apple-elevates-the-iphone-experience-with-ios-26/) |

### Inferences
- （判断）P1〜P3 は「チャットの共通語」になっているので、**自分のアプリで別の意味を与えると、ほかのアプリの習慣とぶつかる**。たとえば写真の画面でダブルタップを「いいね」にすると、写真アプリの習慣（ダブルタップで拡大）とぶつかる可能性がある（写真アプリのダブルタップ拡大は本調査では出典未確認 ❓）。
- （判断）P5 と P6 は親密なアプリの土台。人数を固定すれば、数を出す意味も、公開範囲の設定も要らなくなる。
- （判断）P4 と P10 は語学アプリの土台。「1回が短い」と「1問ごとにすぐ反応」がそろうと、続けやすさが生まれる。逆に罰（P3 の反対：エナジー、遅れの印）は続けやすさを壊す（2節）。
- （判断）P8 と P9 は、どのアプリでも「変えるときの約束」として使える。

### Gaps
- 「その場ですぐの反応」に触覚（振動）を使う設計は、出典が見つからなかった。とくに iPhone の Safari／ホーム画面のウェブアプリで振動が使えるかは、本調査では確認していない（❓。使えない前提で設計するのが安全、という判断にとどめる）。
- NN/g などの研究機関のケーススタディは本環境から読めず、パターンの効果を数字で示せていない。

---

## 4. 3つのアプリへの具体的な応用アイデア

### Takeaway
- **OUR MEMORY**：チャットの共通語（長押しで反応・同じ所で取り消し・右スワイプで返信）をトークと写真の両方で同じにする。数は出さず「どちらが・見た」を出す。地図は「その場所の写真の一覧」への一往復を中心にする。今日の質問は罰も急かしもない形にする。
- **KR EDGE**：続ける仕組みは「勝った日」ではなく「ルールを守った日・記録した日」に付ける。チャートと取引一覧を地図と一覧のように連動させる。AI の分析は速い絞り込みの横に置く。
- **タイスタ**：1問ごとにすぐ反応し、間違えたら必ず意味と音を出す。タイ語の単語はどこでもタップで読み・意味・音。声調は線で見せる。復習の評価は2つのボタンを既定に。罰はなし。

### Cited Findings（アイデアの元になった事実。詳細と出典は1〜3節）
- 1人1つのリアクション、同じものを押すと消える、押すと誰が付けたか見える ✅（iMessage）
- 右スワイプで引用返信、背景タップで戻る ✅（iMessage）
- 予約したメッセージは会話の中に独自の見た目で残り、送る前は編集・取り消しできる ✅（iMessage）
- 既読は「返信できなくても読んだと伝わる」安心のため ❓（LINE）。「既読無視」の負担 ❓
- 送信取消は相手の端末の通知までは消せない ❓（LINE）
- タイではスタンプの文化が強く、文字だけのスタンプも伸びている ❓
- リアクションは「数えない・記録しない」、ホーム画面に届く、20人まで、毎月のまとめ動画 ✅（Locket）
- 共有カレンダーは「設定も同期もいらない」、連絡先は1人だけ ✅（Between）
- 共有の範囲を「全期間／この日以降」「全部／人」で選び、通知は切れる。止め方は3段階 ✅（Google フォト）
- 地図はピンチとドラッグ、サムネイルで「その場所の全部」、「近くの写真」、GPS のない写真は出ない ✅（Apple 写真）
- 地図を動かすと一覧が変わる、一覧は段階で止まる ❓（Airbnb 型）
- Ask Photos は遅さで止まり、基本の検索の速さを取り戻して再開 ❓
- タブをなくした刷新は戻された ✅／❓（Apple 写真）、選択制で始めた ❓（Instagram 2025）
- 自動再生は「アプリ全体で」（Apple 写真 iOS 18 ✅）→ Spotify では音つき自動再生が不評 ❓
- BeReal の「ランダムな時刻」「遅れの印」「命令口調」への不満 ❓
- Duolingo：「楽しさと動機づけ」、1本道、きびきびしたレッスン、正解の小さな動き ✅。登録を後ろへ ❓。エナジーへの反発 ❓。動きには拍、飾りのための飾りはしない ❓
- Anki：迷うなら2ボタン、Hard の誤用 ❓
- Drops：5分、絵、キーボードを使わない ✅。Ling：5つの声調を音声認識、間違えた語が戻る、タップで意味が見られない・訳が出ないという不満、タイ文字とローマ字を並べてほしいという要望 ✅。声調アプリ：自分と手本の音の高さの線 ❓
- Speak：表現 → 口が動くまで練習 → 会話 ❓。Busuu：人による添削 ❓。CapWords：身の回りの物のステッカーに単語 ✅（予告文のみ）
- Instagram：いいね数を隠す設定 ❓

### Inferences

#### 4-1. OUR MEMORY（ふたりだけの思い出 PWA、iPhone 中心、日本語・タイ語）

| # | アイデア（すべて（判断）） | 元になった事実 |
|---|---|---|
| M1 | **「長押し＝反応」をアプリ全体で1つの約束にする**。トークのメッセージも、写真の画面も、コメントも、長押しで同じ形の反応の列が出る。1人1つ、同じものをもう一度押すと外れ、別のものを押すと置き換わる。説明の文章を出さなくても覚えられる。 | iMessage ✅、LINE ❓、WhatsApp ❓ |
| M2 | **反応の数字は出さない。代わりに「どちらが付けたか」を小さな顔（アイコン）で出す**。ふたりしかいないので「1」「2」に意味はない。押すと、誰がいつ付けたかが出る。 | Locket ✅、iMessage ✅、Instagram ❓ |
| M3 | **写真の画面のダブルタップは「拡大」のままにし、「いいね」にしない**。反応は長押し（M1）か、画面の下の決まった位置のボタンで。写真アプリの習慣とぶつからないようにするため。ただし思い出の一覧（大きなカードの時系列）だけは、ダブルタップでハートを付けてもよいか、試作で確かめる。 | 3節 P1 の推論、Instagram の習慣（出典は弱い ❓） |
| M4 | **右スワイプで引用返信**。引用の部分をタップすると元のメッセージまで戻って一瞬光る。写真への返信は、写真の小さな縮小版を引用に入れる（「この写真のこと」と分かる）。 | iMessage ✅ |
| M5 | **既読は「安心のための合図」として小さく出し、時刻は出さない**。「既読無視」の圧力を弱めるため。設定で既読を出さないこともできるが、その場合は自分も相手の既読が見えない（公平さのため。WhatsApp に同じ考え方があるとされるが本調査では未確認 ❓）。 | LINE ❓（安心・既読無視） |
| M6 | **送信取消をつけるなら、プッシュ通知の本文は既定で「新しいメッセージ」だけにする**。取り消しても相手の通知に残る問題を避け、ロック画面での見られ方の心配も減る。本文を出すかは設定で選ぶ。 | LINE ❓（通知は取り消せない） |
| M7 | **予約送信・リマインダーは、会話の中に「まだ送っていない」見た目（点線の枠など）で置き、送る前はその場で直せる・やめられる**。記念日のメッセージを前もって用意する使い方に合う。 | iMessage ✅ |
| M8 | **写真へのコメントは、写真を上に残したまま下から引き出す一覧に**。少し見える段階では最新の1件と反応、引き上げると全部。写真を隠さないので「何の話か」を見失わない。 | Airbnb 型の段階 ❓、Apple 写真の内容優先 ✅ |
| M9 | **ふたりの地図は「場所 → その場所の写真の一覧」の一往復を中心にする**。ピンのまとまりをタップすると、下の一覧がその場所の写真のグリッドになる。地図を動かすと一覧の「この範囲の写真」も変わる。写真の画面からは「このあたりの写真」で地図の外へ広げる。 | Apple 写真 ✅、Airbnb ❓ |
| M10 | **地図に出ない写真があることを正直に書く**。「位置情報のない写真は地図に出ません（◯枚）」と出し、押すとその写真の一覧へ。※資料・ログに位置を書かない約束は守る（画面の上の表示だけ）。 | Apple 写真 ✅（GPS のある写真だけ） |
| M11 | **今日の質問は「決まった穏やかな時刻」に1回だけ、急かさない**。遅れの印、連続日数の罰、「あと◯分」の表示はつけない。ふたりとも答えたら互いの答えが見える、という形にすると「先に答えた方が損」にならない（この形は他のカップルアプリでよく見るが本調査では未確認 ❓）。 | BeReal の失敗 ❓、Duolingo エナジーの反発 ❓ |
| M12 | **相手のタイムライン（新着）は、種類ごとに通知の入・切を選べる**（写真・コメント・ひとりごと・予定・生理など）。共有の範囲を細かく分けた Google フォトのように、まず「全部」を既定にして、あとで絞れる。 | Google フォト ✅ |
| M13 | **カレンダーは、ペアにした時点で「設定なしで共有」から始める**。外部カレンダーとの連携は後から。生理の記録は、相手に見せる範囲（予定日だけ／何も見せない）を本人が選べるようにする（生理アプリの設計は未調査 → Gaps）。 | Between ✅ |
| M14 | **ホームのいちばん上を「相手から届いた最新の1枚（またはひとりごと）」の小さな窓にする**。Locket のウィジェットの考え方を、アプリの中で実現する。iPhone のホーム画面のウィジェットは、PWA では作れない前提で考える（未確認 ❓）。 | Locket ✅ |
| M15 | **動画は一覧では音を出さない（自動再生するなら無音）。音は写真の画面を開いたときだけ**。 | Spotify ❓、Apple 写真の自動再生 ✅ |
| M16 | **タイ語・日本語の「文字のスタンプ」をふたりで作れるようにする**。タイでは文字だけのスタンプも好まれる ❓。既存のキャラクターは使わず、ふたりの言葉・手書き・自分たちで描いた絵だけ。大きく表示して、反応の列（M1）にも置ける。 | LINE（タイ）❓、iMessage でステッカーを反応にできる ✅ |
| M17 | **5つのタブは固定し、大きく変えるときは「新しい見た目を試す」の選択制で始める**。coupply_analysis.md の「刷新は段階的に」の具体化。 | Apple 写真 ✅／❓、Instagram 2025 ❓ |
| M18 | **検索は日付・場所・アルバム・「どちらが反応した」で一瞬で絞れるものを先に作る**。将来 AI の検索を足すなら、その横に置き、単純な検索を遅くしない。外部の AI に写真を送るなら「何に使わないか」を最初に狭く正確に書き、あとで広げない。 | Ask Photos ❓／✅（2026 の追記） |

#### 4-2. KR EDGE（個人用の FX 取引管理・分析。ウェブの道具箱＋デスクトップの Terminal）

| # | アイデア（すべて（判断）） | 元になった事実 |
|---|---|---|
| K1 | **連続日数は「勝った日」ではなく「ルールを守った日」「記録をつけた日」に付ける**。取引した日を数えると、取引を増やす方向に押してしまう。休む日（取引しない判断）も「守った日」に数える。 | Duolingo の連続日数 ✅、その裏の反発 ❓ |
| K2 | **罰で続けさせない**。記録を忘れた日に赤い印や「途切れました」を大きく出さない。続けやすさは「すぐ終わる1回分」（K3）で作る。 | Duolingo エナジー ❓、BeReal の遅れの印 ❓ |
| K3 | **毎日の振り返りを「1件ずつ、2つのボタン」にする**。取引を1枚ずつ出し「ルール通り／ルール違反」を押すだけ。違反は数日後にもう一度出てくる（復習の仕組みを振り返りに使う）。ボタンの意味は文字ではっきり書く（4つの評価で誤用が起きた Anki の教訓）。 | Anki ❓、Ling の「間違えた語が戻る」✅、Drops の短い1回 ✅ |
| K4 | **金額を隠す表示を用意する**。損益を金額ではなく R（リスクの何倍か）や％で見せる切り替え。数字が感情を動かすのを弱める。 | Instagram のいいね数を隠す ❓、Locket の「数えない」✅ |
| K5 | **チャートと取引一覧を地図と一覧のように連動させる**。チャートの見えている期間を動かすと一覧がその期間の取引になり、一覧の行に触れるとチャート上の印が光る。印をクリックすると、その取引の詳細が下（またはわき）に出る。 | Apple 写真の地図 ✅、Airbnb ❓ |
| K6 | **AI の分析は「速い絞り込み」の横に置く**。通貨ペア・時間帯・手法のタグでの絞り込みは一瞬で返し、AI の要約は押したときだけ作る。AI が遅くても基本の画面は止めない。 | Ask Photos ❓ |
| K7 | **Terminal の画面の配置を大きく変えるときは、選択制で始めて「元の配置に戻す」を常に置く**。 | Apple 写真 ✅／❓、Spotify ❓、Instagram ❓ |
| K8 | **道具箱の初期設定は1本道のチェックリストにし、経験者は飛ばせる**。「正しい使い方が分からない」を減らす1本道と、飛ばせる判定テストの組み合わせ。 | Duolingo path ✅、判定テスト ❓ |
| K9 | **取り消しは「同じ場所でもう一度」とその場の取り消し**。タグを外すのは同じタグをもう一度押す。取り込み・削除は、しばらく「元に戻す」を画面に残す。予定した操作（予約した記録など）は、実行前ならその場で直せる。 | iMessage ✅ |
| K10 | **毎日の点検は「自分で決めた時刻」に、飛ばせる形で**。ランダムな時刻や命令口調にしない。 | BeReal ❓ |
| K11 | **楽しさは「過程」をほめるときだけ使う**。記録が終わった、ルールを守った、にだけ小さな動き。利益が出たことを派手に祝わない（賭けごとの気分を強めないため）。動きは短く、飾りのための飾りはしない。 | Duolingo ✅（楽しさ）／❓（拍・飾り） |

#### 4-3. タイスタ（自分専用のタイ語学習 PWA、日本語の画面）

| # | アイデア（すべて（判断）） | 元になった事実 |
|---|---|---|
| T1 | **1問ごとに、画面の下からすぐ結果を出す**。正解なら短い動き（と、設定で切れる短い音）。不正解なら**必ず正しい答えをタイ文字・読み（カタカナと声調）・意味・音声で出す**。「次へ」は大きなボタン1つ。 | Duolingo ✅／❓、Ling の不満「間違えても訳が出ない」✅ |
| T2 | **タイ語の単語は、どの画面でもタップで「読み・意味・音・単語帳に追加」**。 | Ling の不満「タップで意味が見られない」✅ |
| T3 | **表示の段階を選べる**：タイ文字だけ／タイ文字＋読み／読みだけ。覚えた語から読みを薄くしていく。会話の例文で丁寧・くだけた言い方が混ざらないよう、どちらかの印を付ける。 | Ling の要望・不満 ✅ |
| T4 | **発音チェックは、手本と自分の音の高さを2本の線で並べ、声調の名前を出す**。合否の点数だけにしない。どこがずれたかが見えると、直し方が分かる。 | 声調アプリ ❓、Ling の5声調の音声認識 ✅ |
| T5 | **復習の評価は既定で2つ「覚えてなかった／覚えてた」**。慣れたら「簡単だった」を足せる設定。ボタンに「次はいつ出るか」を小さく出すかは試作で確かめる。 | Anki ❓ |
| T6 | **「5分だけ」モード**：絵と音とタップとスワイプだけで、キーボードは使わない。タイ語の入力は書く練習の画面だけにする。 | Drops ✅ |
| T7 | **レッスンの最後に、その回で間違えた語だけの短い「もう一度」**。正解したら外れ、間違えたらまた出る。 | Ling ✅ |
| T8 | **本線（単語の本線）は1本道にしつつ、寄り道を許す**。今日の1歩は迷わず押せる位置に置き、ほかのレッスンや分野も一覧から自由に選べる。 | Duolingo path ✅（迷いを減らす）／❓（選べない不満） |
| T9 | **ハート・エナジーのような罰はつけない**。連続日数は「休みの日」を許す形にし、途切れても大きく責めない。 | Duolingo エナジー ❓ |
| T10 | **表現 → 口が動くまで → 使う、の3段**：レッスンの要の表現を、聞く → まねて言う（何度でも）→ 短い会話の役割練習（録音した会話でよく、AI は必須でない）。 | Speak ❓ |
| T11 | **ペア（v2）で、相手がネイティブとして手伝える**：タイ語を学ぶ人と日本語を学ぶ人のペアなので、相手が手本の音を録音したり、作った文を直したりできる。返事は急がない。MULTI_COURSE.md §5 の「クイズを送る」と同じ場所に置ける。 | Busuu の人による添削 ❓ |
| T12 | **身の回りの物の写真で単語カードを作る**：撮った写真から物を切り出し、タイ語の単語と音を付けて自分の単語帳に。自分の写真なので権利の心配がない。 | CapWords ✅（予告文のみ） |
| T13 | **お祝いは節目だけ、短く**：1レッスンの終わりと連続日数の節目だけ。動きには拍を持たせ、飾りのための飾りはしない。「動きを減らす」設定（prefers-reduced-motion）を守る。 | Duolingo ✅／❓ |
| T14 | **登録・設定の質問を最初に並べない**。自分専用アプリなので登録の問題は小さいが、初めて開いたときは「まず1問」から始め、レベルや表示の好みは後で聞く。 | Duolingo の登録を後ろへ ❓ |

#### 3つのアプリに共通の約束（判断）
- **長押し＝その物への反応・メニュー、同じ所でもう一度＝取り消し**を各アプリの中で統一する。
- **数字は必要なときだけ**。比べる相手がいない（ふたり・自分ひとり）なら、数より「誰が・いつ・どうだった」を出す。
- **大きな変更は選択制で始め、元に戻す道を残す**。
- **新しい賢い機能は、速い基本の道の横に置く**。

### Gaps
- 生理の記録（OUR MEMORY のカレンダー）のプライバシー設計は、専用アプリ（Clue・Flo など）を調べておらず、M13 の「見せる範囲」は推論だけ。
- iPhone のホーム画面に置いたウェブアプリ（PWA）で、ホーム画面のウィジェット、アイコンのバッジ、振動が使えるかは、本調査では確かめていない（M14・T1 は使えない前提の提案）。実装の前に webkit.org・caniuse.com で確認が必要。
- 「ふたりとも答えたら見える」形の今日の質問（M11）が、ほかのカップルアプリで実際にどう作られ、どう評価されているかは未調査。
- KR EDGE 向けの提案（K1〜K11）は、取引アプリそのもののケーススタディではなく、消費者アプリからの類推。取引の画面の正しさ（価格・損益の表示）は、リポジトリの financial-ui-patterns のスキルなど別の資料で確かめる必要がある。
- 本環境から読めなかったサイト（TechCrunch・MacRumors・9to5Mac・NN/g・Duolingo のブログ・LINE ヤフー・LINE ヘルプ・Spotify Engineering）の本文を読めば、❓ の多くを ✅ にできる。読むにはセッションのネットワーク設定でこれらのホストを許可する必要がある（このノートの作成ではネットワーク設定は変えていない）。
