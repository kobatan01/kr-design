# UX の原則・情報設計（IA）・ナビゲーション設計の「引き出し」（2026年12月時点）

> 調査日: 2026-12-10。目的: 使いやすさの原則と方法を「名前つき」で集め、あとで名前で提案できるようにする。決まりで縛るためのものではない。
> 既存ノート `docs/research_notes/UIの配置と動きのパターン/navigation_containers.md`（以下「既存ノート」）の内容（タブバー・サイドバー・ドロワー・シート・アラート・スナックバー・空の状態・コーチマーク・Liquid Glass・セーフエリア・ブレークポイント等）は繰り返さない。重なる所は「既存ノート §番号」と書いて参照だけにした。
> 取得できた一次資料: Apple HIG（英語版を DocC の JSON で本文取得）、W3C WCAG 2.2 の達成基準本文と Understanding（W3C の GitHub リポジトリ `w3c/wcag` の原稿を取得）、web.dev、WebKit ブログ、MDN browser-compat-data（GitHub）、W3C 国際化（タイ語 `w3c/sealreq`・日本語 `w3c/jlreq` の GitHub 原稿）。
> 取得できなかったもの: nngroup.com、lawsofux.com、www.w3.org、m3.material.io、fluent2.microsoft.design、baymard.com、smashingmagazine.com、developer.mozilla.org は、このセッションのネットワーク設定で許可されておらず本文を読めなかった（WebSearch の要約・抜粋のみ）。これらを許可すれば ❓ の多くを ✅ にできる。
> 記号: ✅＝ページ本文そのものを読んで確認。❓＝検索の要約・抜粋だけ、または確認できなかったもの。「推論」＝調査者の判断で出典の主張ではない。
> 3つのアプリ: (1) **OUR MEMORY**＝2人用の写真・動画 PWA（原本保存、LINE 風トーク、写真へのコメント・リアクション、カレンダー、地図、リスト・Wiki・旅行など）。iPhone 優先、日本語・タイ語。下のタブ5つ（ホーム・思い出・トーク・カレンダー・マップ）、白いカード、太いゴシック見出し。(2) **KR EDGE**＝個人の FX 取引の管理・分析ツール（Next.js の Web「道具箱」＋デスクトップの端末アプリ）。データの多いダッシュボードとチャート、日本語、利用者は1人でプログラミングの知識は少ない。(3) **タイスタ**＝個人用タイ語学習 PWA（レッスン、単語、間隔反復の復習、発音チェック）、日本語 UI。

---

## 1. 名前のついたユーザビリティ原則・ヒューリスティクスは、画面設計で具体的に何を意味するか

### Takeaway
実務で効くのは「Nielsen の10ヒューリスティクス（評価の物差し）」と「Laws of UX（心理学の法則を設計の言葉にしたもの）」の2系統で、数値に落とせるのは主に **押す的の大きさ（Fitts の法則 → iOS 44×44pt、WCAG 24×24px／推奨 44×44px）**、**応答時間（0.1秒・1秒・10秒、Doherty の 400ms）**、**選択肢の数（Hick の法則）** の3つ。Apple HIG はこれらを「伝え方の強さを情報の重要度に合わせる」「よくある操作に動きを足さない」「前回の状態を復元する」といった具体的な指示として書いている。

### Cited Findings

#### 1-1. Nielsen の10ユーザビリティ・ヒューリスティクス（Jakob Nielsen）
- 10項目の名前 ❓ — [NN/g: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)（本文未取得、検索要約のみ）
  1. **Visibility of System Status**（システム状態の可視化：今なにが起きているかを適切な時間内に知らせる）
  2. **Match Between the System and the Real World**（実世界との一致：利用者のことばと概念で話す）
  3. **User Control and Freedom**（利用者の主導権と自由：取り消し・やり直し・非常口）
  4. **Consistency and Standards**（一貫性と標準：同じものは同じに、プラットフォームの慣習に従う）
  5. **Error Prevention**（エラーの予防）
  6. **Recognition Rather than Recall**（再生より再認：覚えさせず、見て選ばせる）
  7. **Flexibility and Efficiency of Use**（柔軟性と効率：上級者向けの近道）
  8. **Aesthetic and Minimalist Design**（美的で最小限のデザイン：不要な情報で大事な情報を薄めない）
  9. **Help Users Recognize, Diagnose, and Recover from Errors**（エラーの認識・診断・回復を助ける）
  10. **Help and Documentation**（ヘルプとドキュメント）
- 「heuristics」と呼ぶのは、具体的なガイドラインではなく広い経験則だから。ヒューリスティック評価はどの原則集でも行えるが、NN/g はこの10個を推奨 ❓ — 同上、[NN/g: How to Conduct a Heuristic Evaluation](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/)
- エラー予防: よいエラーメッセージより、エラーが起きやすい条件を除くか、危険な操作の前に確認を入れる方がよい ❓ — 同上（検索要約）
- 再認: 人の短期記憶は限られるので、選択肢と情報を見える所に置き、思い出させない ❓ — 同上、[NN/g: Memory Recognition and Recall](https://www.nngroup.com/articles/recognition-and-recall/)
- 一貫性の欠如は新しいことを学ばせ、認知負荷を上げる ❓ — 同上
- NN/g は各ヒューリスティックをチェック項目にした「Heuristic Evaluation Workbook」（PDF）を公開 ❓ — [Workbook PDF](https://media.nngroup.com/media/articles/attachments/Heuristic_Evaluation_Workbook_1_Fillable.pdf)

#### 1-2. Laws of UX（Jon Yablonski の法則集）
すべて lawsofux.com 本文は未取得。検索要約の範囲 ❓ — [Laws of UX](https://lawsofux.com/)
- **Fitts's law（フィッツの法則）**: 的に触るまでの時間は、的までの距離と的の大きさで決まる（遠くて小さい的ほど遅く、外しやすい） ❓（一般的な定義。lawsofux 本文未確認）。数値化された指針は ✅ で下記 1-4・5章。
- **Hick's law（ヒックの法則）**: 判断にかかる時間は選択肢の数と複雑さとともに増える。Hick と Hyman の1952年の研究に由来 ❓ — [Laws of UX](https://lawsofux.com/)（検索要約）
- **Jakob's law（ヤコブの法則）**: 利用者は大半の時間をほかのサイトで過ごすので、自分のサイトも知っているサイトと同じように動くことを期待する ❓ — 同上
- **Miller's law（ミラーの法則）**: 人が作業記憶に保てるのは平均で約7±2個 ❓ — 同上。注意: 名前と定義を取り違えた二次資料（Brainscape のカード）がある ❓ — 検索要約。lawsofux 自身がこの数を「メニューを7個に制限する根拠」に使うことを戒めているかは未確認（→ Gaps）。
- **Tesler's law（テスラーの法則、複雑さ保存の法則）**: どのシステムにも減らせない複雑さがあり、動かすことはできても消せない ❓ — 同上
- **Doherty threshold（ドハティのしきい値）**: 人も機械も互いを待たない速さ（400ms 未満）で応答すると生産性が上がる。Thadani らの研究に由来 ❓ — 同上。資料により「厳格な上限」として扱うものと「しきい値」とするものがある ❓ — 同上
- **Peak-end rule（ピーク・エンドの法則）**: 体験は平均ではなく、最も強い瞬間と終わり方で評価される ❓ — 同上
- **Zeigarnik effect（ツァイガルニク効果）**: 未完了・中断した作業は完了した作業より思い出されやすい ❓ — 同上
- **Aesthetic-usability effect（美的ユーザビリティ効果）**: 見た目のよいデザインは使いやすいと評価されやすい。小さな使いにくさは許されやすいが、大きな問題は許されない ❓ — 同上、[Shopify: UX laws](https://www.shopify.com/partners/blog/ux-laws)
- **Goal-gradient effect（目標勾配効果）**: ゴールに近づくほど到達への意欲が上がる。進捗バーやチェックリストで使われる ❓ — 同上
- **Postel's law（ポステルの法則、堅牢性原則）**: 受け取るものには寛容に、送るものには厳格に ❓ — 同上（入力フォームでは「表記ゆれを受け入れて内部で正規化する」と読める＝推論）
- 名前だけ索引（定義は lawsofux 本文未確認 ❓）: Serial position effect（系列位置効果）、Von Restorff effect（孤立効果）、Law of proximity / similarity / common region / uniform connectedness / Prägnanz（ゲシュタルトの法則群）、Chunking（チャンク化）、Cognitive load（認知負荷）、Choice overload（選択過多）、Selective attention（選択的注意）、Pareto principle（パレートの法則）、Occam's razor（オッカムの剃刀）、Parkinson's law（パーキンソンの法則）、Mental model（メンタルモデル）、Working memory（作業記憶）、Flow（フロー） — [Laws of UX](https://lawsofux.com/)

#### 1-3. 応答時間の3つの限界（Nielsen）
- **0.1秒**: 自分が直接操作していると感じられる限界。**1秒**: 思考の流れが途切れない限界（待っていることには気付く）。**10秒**: 注意を保てる限界。これを超えると他のことを考え始める ❓ — [NN/g: Response Times (alertbox)](https://www.nngroup.com/alertbox/response-times.html)、[NN/g 動画](https://www.nngroup.com/videos/3-response-time-limits-interaction-design/)（検索要約）
- 二次資料: 2〜5秒なら「処理中」表示で足りる、10秒を超えるなら進捗率と中断の手段が必要 ❓ — [Innovaccer: Response time](https://design.innovaccer.com/foundations/response-time)、[Educative](https://www.educative.io/answers/what-are-response-times-in-ui)（検索要約）

#### 1-4. Apple HIG が原則を具体的な指示にしている箇所
- **Feedback（フィードバック）** ✅ — [HIG Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)
  - 伝え方を情報の重要度に合わせる。状態は受け身に（見たいときに見られる形で）、データ損失の警告は割り込んで知らせる。
  - 状態の表示は、それが説明する項目の近くに統合する（例: メールの受信箱のツールバーに最終更新と未読数）。
  - アラートは重大で、できれば行動できる情報だけに。乱用すると効かなくなる。
  - **予期しない取り返しのつかないデータ損失だけ警告する。削除が期待どおりの結果なら警告しない**（Finder はゴミ箱に入れるたびに警告しない）。
  - 完了の確認は重要な操作だけに（人は成功を期待しているので、失敗したときだけ知ればよい）。
  - 実行できない命令には、できない理由を示す。
  - 色・文字・音・触覚の複数で伝え、消音中・画面を見ていない・VoiceOver 利用者にも届くようにする。
- **Motion（モーション）** ✅（2025-09-09 に Liquid Glass の指針を追加） — [HIG Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
  - 目的のある動きだけ。過剰な動きは気を散らし、身体的な不快も招く。
  - 動きを任意にする（動きだけで重要な情報を伝えない。触覚・音で補う）。
  - 動きは指の動作と期待に合わせる（上から引き下ろして出したものを横スワイプで閉じさせない）。
  - **頻繁に起きる UI 操作には動きを足さない**。
  - **動きを取り消せるようにし、アニメーションの終わりを待たせない**。
  - Liquid Glass の動きは直接タッチに対してより強く反応する（システム部品の説明）。
- **Launching（起動）** ✅ — [HIG Launching](https://developer.apple.com/design/human-interface-guidelines/launching)
  - すぐ起動する。人は数秒以上待ちたくない。
  - **再起動時に前の状態を復元する**（スクロール位置まで細かく）。
  - 起動画面（launch screen）は最初の画面とほぼ同じにし、文字・ロゴ・広告を入れない（切り替わりのちらつきを防ぐ）。スプラッシュが必要ならオンボーディングの最初に（2024-06-10 追加）。
- **Loading（読み込み）** ✅（2025-06-09 改訂） — [HIG Loading](https://developer.apple.com/design/human-interface-guidelines/loading)
  - 「最良の読み込みは、人が気付く前に終わる」。何も表示せずに待たせると不具合と受け取られるので、**仮の文字・図形（プレースホルダー）をすぐ出し、届いた順に置き換える**。
  - 待つ間も他の操作ができるようにする。
  - 長くかかるなら、終わる時間が分かるときは確定型（determinate）、分からないときは不確定型（indeterminate）の進捗表示。

#### 1-5. 段階的開示の追加知識（既存ノート §3-5 の補足）
- NN/g: 段階的開示は、まず重要な選択肢だけを見せ、専門的な選択肢を二次画面に回す。初心者のミスを防ぎ時間を節約する。難しいのは「一次と二次の切り分け」。**開示の段が2段を超える設計はたいてい使いにくい**（段の間で迷う） ❓ — [NN/g: Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)（検索要約）
- **Staged disclosure（段階的提示＝ウィザード型）**: 一連の手順を順に進み、各段で一部だけを見せる。手順どうしの依存が少ないときに向き、行き来が必要な相互依存の手順には向かない ❓ — 同上
- **Training wheels UI（補助輪 UI）**: 初心者向けに一部機能を制限した状態から始める考え方（NN/g に記事あり、本文未確認） ❓ — [NN/g: Training Wheels UI](https://www.nngroup.com/articles/training-wheels-user-interface/)

### Inferences

#### 原則 → 画面のルールの早見表（推論。数値は出典つきの値だけ）
| 名前（英／和） | 画面での具体的な意味 | 数値の目安 |
|---|---|---|
| Fitts's law／フィッツの法則 | よく押すものは大きく、指の近く（スマホは画面下）に。危険なボタンはよく押すボタンから離す | iOS 44×44pt（最小 28×28pt）✅、WCAG 2.5.8 24×24 CSS px ✅、2.5.5 44×44 CSS px ✅（→5章） |
| Hick's law／ヒックの法則 | 1画面の選択肢を減らし、既定値・おすすめを先に出す。メニューは分類して並べる | タブ3〜5（既存ノート §1-1） |
| Jakob's law／ヤコブの法則 | 独自の操作を発明しない。iPhone の作法（左上の戻る、下スワイプで閉じる、長押しメニュー）に合わせる | — |
| Miller's law／ミラーの法則・チャンク化 | 長い数字やリストはまとまりに分ける（例: 12桁を4桁ずつ）。「7個まで」を機械的な上限にしない | 7±2 ❓ |
| Tesler's law／複雑さ保存の法則 | 減らせない複雑さは利用者ではなくシステム（既定値・自動計算・自動分類）が引き受ける | — |
| Doherty threshold／ドハティのしきい値 | 押したら 0.4 秒以内に何かが変わる（楽観的 UI、押下状態、スケルトン） | 400ms ❓、0.1/1/10 秒 ❓ |
| Peak-end rule／ピーク・エンド | フローの「山場」と「終わり」を丁寧に（完了画面、まとめ、ふり返り） | — |
| Zeigarnik effect／ツァイガルニク効果 | 途中の作業を「続きから」で見せる。ただし未完了表示で責め立てない | — |
| Goal-gradient／目標勾配 | 進捗バー・残り数（「あと3問」）で終わりを見せる | — |
| Aesthetic-usability／美的ユーザビリティ | 見た目の質は信頼と寛容さを生むが、大きな問題は隠せない。見た目の改善を使いにくさの言い訳にしない | — |
| Postel's law／ポステルの法則 | 入力は寛容に（全角数字・空白・ハイフン入りを受け付けて正規化）、表示は一定の形式で | — |
| Recognition over recall／再生より再認 | 最近使ったもの・候補・アイコン＋ラベルを見せる。前の画面の情報を次の画面でも見せる | — |
| Visibility of system status／状態の可視化 | 保存中・同期済み・オフラインを、項目の近くに控えめに表示（HIG Feedback） | — |
| User control & freedom／主導権 | 取り消し（Undo）・やり直し・キャンセル・閉じるを常に用意。アニメーションを待たせない | — |
| Progressive disclosure／段階的開示 | 最初は主要機能だけ、詳細は「詳しく」「⋯」へ。段は2段まで | 2段 ❓ |

#### 3つのアプリへの応用
- **OUR MEMORY**
  - Fitts＋Jakob: 下の浮いたタブバーと右下の黒い「＋」は親指の届く範囲で理にかなう。リアクションの絵文字列は小さくなりがちなので、各ボタンを 44pt、最低でも 24px＋間隔を確保（推論）。
  - Hick: 「これ1つ」で機能が増えるほど、ホームに全部を並べたくなる。ホームは「今日の質問」「次の予定」「この日の思い出」など今日に関係するものだけ、他は各タブやリンク先へ（推論）。
  - Doherty: トークの送信は押した瞬間に吹き出しを出し（楽観的 UI）、送信中→送信済みを小さく示す。写真の原本アップロードは長いので、確定型の進捗と「バックグラウンドで続けられる」ことを示す（HIG Loading ✅ に沿う推論）。
  - Peak-end: 思い出カレンダーや「この日の思い出」で、ふり返りの最後に1枚の大きな写真や2人の一言で締めると体験の印象が上がる可能性（推論）。
  - Feedback（HIG）: 写真をゴミ箱へ入れるのは「期待どおりの削除」なので確認ダイアログを出さず、取り消しで守る（HIG Feedback ✅、既存ノート §2-7/2-8）。
  - Launching（HIG）: PWA を開き直したら、前に見ていたタブとスクロール位置に戻す（HIG ✅ の推論的適用）。
- **KR EDGE**
  - Visibility of system status: データの最終更新時刻・端末アプリとの接続状態・計算中を、該当するパネルの近くに常時小さく出す（HIG Feedback の「状態を項目の近くに」✅ に沿う推論）。
  - Match real world: FX の用語（pips、ロット、ドローダウン等）はそのまま使い、初出に短い説明（ツールチップは PC で有効。既存ノート §2-10）（推論）。
  - Miller/チャンク化: KPI は「成績」「リスク」「習慣」など3〜5個のまとまりに分ける。数値は桁区切りと符号（+/−）を必ず付ける（推論）。
  - Tesler: ロット計算・損益換算など減らせない複雑さは画面側で自動計算し、入力は最小限に（推論）。
  - Flexibility & efficiency: プログラミング知識が少ない1人用でも、慣れるとキーボード操作が速い。PC ではショートカットとコマンドパレット（→3章）を上級者向けの近道として足す（推論）。
  - 応答時間: チャートのホバー・ズームは 0.1 秒以内が理想、集計の再計算が1秒を超えるならスケルトン、10秒を超えるなら進捗と中止ボタン（NN/g の3限界 ❓ に基づく推論）。
- **タイスタ**
  - Goal-gradient: レッスン・復習に「あと N 枚」「今日の目標まで○%」を表示（推論）。
  - Zeigarnik: 中断したレッスンをホームの一番上に「続きから」で出す（推論）。ただし「未完了」を赤字で責めない。
  - Peak-end: 復習の終わりに正答数・覚えた単語・次の復習日を短く見せ、最後の1問をやや易しい問題にする設計も検討の余地（推論。学習効果との関係は未調査）。
  - **再生 vs 再認の区別（重要）**: 画面操作（ナビゲーション・設定）は再認（見て選ぶ）にし、学習課題そのもの（単語の想起テスト）は意図的に再生（思い出す）を使う。ヒューリスティクスの「再生より再認」は学習内容には当てはめない（推論）。
  - Motion（HIG）: 正解のアニメーションは毎回出るので短く・控えめに（「頻繁な操作に動きを足さない」✅）。

### Gaps
- NN/g の10ヒューリスティクス本文（各項目の公式説明文と最終更新日）、Laws of UX 各ページの本文（定義・出典論文・Takeaways）は、ホストが許可されておらず未取得。
- Miller の法則を「メニュー7個まで」の根拠にしてよいか（lawsofux の注意書きの有無）は未確認。
- Doherty のしきい値（1982年の IBM 論文）の原典は未確認。
- 応答時間の NN/g 記事の正確な URL・更新日は未確認（検索結果は旧 alertbox URL を含む）。

---

## 2. 情報設計（IA）: 内容と機能をどう整理し、機能が増えても分かりやすさを保つか

### Takeaway
IA の基本手順は「利用者の頭の中の分類を知る（カードソート）→ 構造案を作る → 構造だけで見つけられるか試す（ツリーテスト）」。機能が増える「何でもアプリ」化への対策は、**機能（動詞）ではなく対象（名詞＝オブジェクト）で整理する OOUX**、**深さと幅の釣り合い（深すぎも長すぎもだめ）**、**段階的開示（2段まで）**、**ラベルの言葉を統一する（HIG Writing）** の組み合わせ。

### Cited Findings

#### 2-1. Card sorting（カードソート）と Tree testing（ツリーテスト）
- カードソート: 項目を書いたカードを、参加者が自分にとって自然なグループに分ける。利用者のメンタルモデル（頭の中の分類）に合う IA を作る材料になる。参加者を増やすほど得るものは減るが、**少なくとも15人** ❓ — [NN/g: Card Sorting](https://www.nngroup.com/articles/card-sorting-definition/)、[NN/g: Card Sorting vs Tree Testing](https://www.nngroup.com/articles/card-sorting-tree-testing-differences/)（検索要約）
- ツリーテスト: 文字だけの階層（ツリー）で「○○はどこにありますか」を探させ、構造そのものの分かりやすさを評価する。位置・色・画像などの手掛かりがないので、ラベルと構造の弱点が出る ❓ — [NN/g: Tree Testing](https://www.nngroup.com/videos/tree-testing/)（検索要約）
- 順序: カードソートが先（発見・案出し）、ツリーテストが後（検証） ❓ — [NN/g: differences](https://www.nngroup.com/articles/card-sorting-tree-testing-differences/)
- 道具: カードソートは Optimal Sort、ツリーテストは Treejack がよく使われる ❓ — 検索要約（[Bentley UX Center](https://bentley.edu/centers/user-experience-center/card-sorting/tree-testing)）

#### 2-2. Hierarchy（階層）: Flat vs Deep（浅く広い vs 深く狭い）と Information scent（情報の匂い）
- 深い階層は内容に届きにくく、他の条件が同じなら使いにくい。一方で平らすぎる（長いメニュー）と全部を読まずに最適な項目を見落とす。**どちらの極端も失敗する** ❓ — [NN/g: Flat vs. Deep Hierarchies](https://www.nngroup.com/articles/flat-vs-deep-hierarchy/)（検索要約）
- 平らな階層は、区別しやすく見て分かるカテゴリがあるときによく働く ❓ — 同上
- 深い階層には、下の階層へ直接行く近道（「よく見られる項目」「五十音順」など）を用意する ❓ — 同上
- Information scent: 人はリンクの文言と周りの文脈から、その先に何があるかを判断する。IA のよくある失敗の多くは匂いの弱さに起因する（NN/g「3 Common IA Mistakes」） ❓ — [NN/g: Navigation topic](https://www.nngroup.com/topic/navigation/)（検索要約）

#### 2-3. Object-Oriented UX（OOUX、オブジェクト指向 UX）と ORCA
- OOUX: 画面の流れ（動詞）を考える前に、システムの「オブジェクト（名詞）」とその関係・属性を先に整理する方法。提唱者 Sophia Prater ❓ — [A List Apart: OOUX](https://alistapart.com/article/ooux-a-foundation-for-interaction-design/)、[LogRocket: OOUX](https://blog.logrocket.com/ux-design/object-oriented-ux-ooux/)（検索要約）
- **ORCA** ＝ **O**bjects（オブジェクト）・**R**elationships（関係）・**C**alls-to-action（操作）・**A**ttributes（属性）。各項目を何周か回して詰め、最後にスケッチでまとめる。関係はナビゲーションの形を決め、CTA はオブジェクトごとの操作（役割ごとの CTA 表）、属性はオブジェクトの持つ項目（Object map にまとめる） ❓ — 同上、[athenahealth (Medium)](https://medium.com/athenahealth-design/how-to-build-a-better-product-using-object-oriented-ux-part-two-329142792fc7)
- 注意: ORCA を別の4語に展開する記事（UXtweak）もあり、上記 Prater の展開とは異なる ❓ — 検索要約

#### 2-4. Labeling（ラベル付け）と言葉の一貫性 — Apple HIG Writing（2025-12-16 改訂）✅ — [HIG Writing](https://developer.apple.com/design/human-interface-guidelines/writing)
- アプリの「声（voice）」を決め、場面に応じて「調子（tone）」を変える（支払いエラーと目標達成では調子が違う）。
- はっきり、少ない言葉で。迷ったら声に出して読む。専門用語と性別に偏った言葉を避け、ローカライズを前提に書く。
- 各画面の目的を考え、最重要の情報を先に。1画面に複数の考えを詰めず、画面を分けることも検討。
- ボタンとリンクのラベルはほぼ常に**動詞**（「送信」の方が凝った表現より伝わる）。
- **言葉のパターンを作る**（一貫性が親しみを生む）。複数画面の流れは「始める」で入り、ボタン名で次の段を示す。
- **所有代名詞（my / your）は控えめに**（「お気に入り」で「あなたのお気に入り」と同じ意味が伝わる）。使うなら視点を混ぜない（2025-12-16 追加）。
- 設定のラベルは実用的に。必要なら「オンにすると何が起きるか」を説明する。設定へ誘導するときは場所を説明せず、直接のリンク・ボタンを置く。
- 空の画面には次の一歩を示す。

#### 2-5. 機能が増えるときの複雑さ（"everything app" の危険）に関する手掛かり
- NN/g は段階的開示を、機能過多の画面への主な対策として扱っている（機能を削らずに後ろへ回す）。一方、毎日使う機能を奥に埋めると毎回「操作の税金」を払わせる失敗になる、という指摘もある ❓ — [NN/g: Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)、[UX Tigers](https://uxtigers.com/post/progressive-disclosure)（検索要約）。NN/g に「feature creep」専題の記事は見つからなかった ❓。
- HIG Assistive Access（認知の障がいのある人向けの簡略モード）の指針: アプリの中核機能を特定し、重要でない流れと UI を外す／複数手順の流れは1画面1操作に分ける／取り返しの難しい操作は2回確認する ✅（2025-06-09 追加） — [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- HIG Onboarding: 重要でない設定やカスタマイズは後回しにし、妥当な既定値ですぐ使えるようにする ✅ — [HIG Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding)
- HIG Cognitive: 覚えやすく一貫した操作。独自ジェスチャーより、人がすでに知っているシステムのジェスチャーを優先 ✅ — [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- タブは少ないほど移動しやすい、More タブは避ける（既存ノート §1-1 ✅）。

### Inferences

#### IA を作る手順の提案（推論）
1. **オブジェクトの洗い出し（OOUX の O）**: 機能名ではなく名詞を列挙する。
2. **関係の線を引く（R）**: どのオブジェクトから何へ行けるか。これがリンク・ナビゲーションの元になる。
3. **操作（C）と属性（A）**: 各オブジェクトでできること・持つ項目。属性の一覧は一覧画面の並べ替え・絞り込みの候補になる。
4. **小さなカードソート**: 利用者が1〜2人の個人アプリでは15人の統計は取れない。代わりに「本人にカードを分けてもらう」「タブ名とその中身を声に出して説明してもらう」軽い版で、ラベルとグループを本人の言葉に合わせる（推論。少人数での妥当性の研究は未確認）。
5. **ツリーテストの簡易版**: 「○○を見たいとき、どのタブを押しますか」を10問ほど本人に聞き、迷った所のラベルや置き場所を直す（推論）。

#### 3つのアプリへの応用
- **OUR MEMORY**（機能が最も多く、「これ1つ」の危険がいちばん大きい）
  - オブジェクト候補（推論）: 写真・動画／思い出の日（その日のまとまり）／メッセージ（トーク）／コメント・リアクション／予定／場所／リスト／Wiki ページ／旅行／リマインダー／生理の記録／今日の質問と答え／ひとりごと。
  - 関係の例（推論）: **旅行** は「期間（カレンダー）・場所（マップ）・写真（思い出）・持ち物リスト・メモ（Wiki）」を束ねるハブになりうる。旅行専用のタブを作らず、旅行ページから各タブの該当箇所へ双方向リンクでつなぐと、タブ5つのまま機能を増やせる。
  - 置き場所の考え方（推論）: 「時間の軸」＝カレンダー（予定・生理・リマインダー・思い出カレンダー）、「空間の軸」＝マップ（場所・旅行の足跡）、「会話」＝トーク（メッセージ・今日の質問・ひとりごとは会話の一種として扱える）、「記録」＝思い出（写真・動画・タイムライン）、ホーム＝今日の入口（ハブ）。リスト・Wiki はホームのカード → 一覧、または各オブジェクトからのリンクで入る。
  - ラベル（HIG Writing ✅ の適用）: 「わたしたちの○○」のような所有表現を付けず短く。日本語とタイ語で同じパターン（名詞1語）にそろえる。
  - 段階的開示: 生理の記録のように相手に見せる範囲が繊細な機能は、ホームに出さず深めの階層＋明確なラベルに（推論）。
- **KR EDGE**
  - オブジェクト候補（推論）: 取引（トレード）／口座／通貨ペア／戦略（ルール）／分析レポート／チャート／日誌／アラート。「道具箱」は機能（ツール）の並びになりがちだが、オブジェクトで束ねると「この通貨ペアの成績・チャート・日誌」を1か所で見られる。
  - 平ら vs 深い: ツールが10を超えたら、サイドバーを「記録する／分析する／振り返る／設定」のような3〜5グループに分け、グループ内は平らに（NN/g の「極端を避ける」❓ に沿う推論）。よく使うツールは「最近使った」「ピン留め」で近道を作る。
  - Web 道具箱と端末アプリで同じオブジェクト名・ラベルを使う（一貫性、HIG Writing の言葉のパターン ✅）。
- **タイスタ**
  - オブジェクト候補（推論）: レッスン／単語（カード）／例文／復習セッション／発音の記録／文法項目。単語は「レッスンで出会う → 単語帳に入る → 復習に出る → 発音を練習する」とすべての画面をつなぐ中心のオブジェクト。どの画面からでも単語の詳細に1タップで行けるのが OOUX 的な設計。
  - 階層: 「コース → ユニット → レッスン」の3段が上限の目安（推論）。深くなるなら「続きから」「今日の復習」の近道をホームに。

### Gaps
- NN/g のカードソート・ツリーテスト・Flat vs Deep・Information scent の本文（参加者数、成功率の目安、例）は未取得。
- 1〜2人の利用者しかいない個人アプリで IA を検証する方法についての研究は見つからなかった（上記は推論）。
- 「Information Architecture for the Web and Beyond」（Rosenfeld/Morville/Arango）の4要素（組織化・ラベリング・ナビゲーション・検索システム）や「Don't Make Me Think」（Krug）の要約は、信頼できる要約ページを今回取得していない。
- メンタルモデル（mental model）の NN/g 定義記事は未取得。

---

## 3. ナビゲーション設計: タブバー／サイドバー／ドロワー／上部ナビ／ハブ＆スポーク、深さと幅、戻る・履歴、ディープリンク、パンくず、検索をナビに、コマンドパレット

### Takeaway
スマホの主ナビ（タブバー3〜5）・広い画面のサイドバー／レール・ドロワーの非推奨化は既存ノートで確認済み。新しく加える要点は、(a) **Fluent 2 の Nav は「いつでも出せるが畳める」縦ナビで、ハンバーガーを畳む／開くの切替として認めている**（Web の道具箱向き）、(b) **M3 Expressive の flexible navigation bar は 2〜5 / 3〜5 の扱いが資料で揺れている**、(c) **iOS のホーム画面 Web アプリは通常のリンクで開けない（リンクキャプチャ非対応）。外から入れる入口は事実上プッシュ通知だけ**、(d) **コマンドパレット（Cmd/Ctrl+K）は PC の道具箱の上級者向け近道**、(e) 戻ると状態の復元（HIG Launching）。

### Cited Findings

#### 3-1. 主ナビの各方式（既存ノートの補足のみ）
- タブバー（iOS 26 の Liquid Glass、浮くタブバー、最小化、検索タブ）、Material のナビゲーションバー（3〜5）、ナビゲーションレール、ドロワー非推奨、ハンバーガーの発見性 → 既存ノート §1-1、§1-4 参照。
  - HIG Tab bars の変更履歴（日付の確認）✅: 2025-07-28「Liquid Glass の指針を追加」、2025-12-16「Liquid Glass の指針を更新」、2026-06-08「用語と図版を更新」 — [HIG Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- **M3 Expressive（2025年5月）**: 従来のナビゲーションバーは非推奨になり、高さの低い flexible navigation bar に置き換え。SAP の M3 準拠ガイドでは、ナビゲーションバーは「2〜5個の主要な行き先」用で、1個や6個以上には向かない（その場合はレール） ❓ — [SAP Fiori for Android: M3 Navigation bar](https://www.sap.com/design-system/fiori-design-android/v26-4/components/m3-standard-components/navigation-bar/usage)（検索要約）。**食い違い**: Android 公式の解説は「3〜5個」 ✅（既存ノート §1-1、[Android: Layout and navigation patterns](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns)）。m3.material.io の本文で確認できていない。
- M3 Expressive では標準の NavigationRail に加え、畳み／展開の2状態を持つ WideNavigationRail と ModalWideNavigationRail が導入。レールは medium 以上の画面向けで、compact 画面ではナビゲーションバーかモーダルドロワーに置き換える ❓ — 同上、[SAP: Navigation rail](https://www.sap.com/design-system/fiori-design-android/v26-4/components/m3-standard-components/navigation-rail/usage)（検索要約）
- **Fluent 2 Nav**: アプリやサイトの主要セクション間を移動するリンクの一覧で、高いレベルの道案内（wayfinding）部品。**常に簡単に出せるが、場所を空けるために最小化できる**。編集操作は Nav の中ではなく別の面に置く（NavCategoryItem は副操作を持てない）。「ハンバーガーアイコンは、Nav を開閉するための持続的で予測可能なパターン」 ❓ — [Fluent 2 Nav usage](https://fluent2.microsoft.design/components/web/react/core/nav/usage)（検索要約。本文未取得）
- PatternFly: 主ナビが5項目以上なら縦ナビを推奨、ハンバーガーで畳んで画面を広く使える ❓ — [PatternFly Navigation](https://www.patternfly.org/components/navigation/design-guidelines/)（検索要約）
- Visa Design System: ナビゲーションドロワーは原則3階層まで ❓ — [Visa: Navigation drawer](https://design.visa.com/components/navigation-drawer/usage/)（検索要約）

#### 3-2. 深さと幅（Depth vs breadth）
- → 2-2（NN/g Flat vs Deep：極端はどちらも失敗、深いなら近道を）❓
- HIG Sidebars: 階層は原則2段まで（既存ノート §1-4 ✅）。NN/g の段階的開示も2段まで ❓（1-5）。

#### 3-3. 戻る・履歴・状態の保持
- HIG Launching: 再起動時に前の状態を復元し、たどり直させない（スクロール位置まで） ✅ — [HIG Launching](https://developer.apple.com/design/human-interface-guidelines/launching)
- HIG Motion: 上から引き下ろして出した画面は、横ではなく同じ方向（上）に戻して閉じるのが期待どおり（出し方と閉じ方の方向をそろえる） ✅ — [HIG Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
- HIG Accessibility: スワイプで閉じるなら、同じことができるボタンも置く（ジェスチャーの代替） ✅ — [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- タブバーは各セクション内の移動状態を保ったまま切り替える、standalone では戻るジェスチャーが当てにならない → 既存ノート §1-1、§1-3。

#### 3-4. ディープリンク（深い場所への直接リンク）と iOS ホーム画面 Web アプリ
- iOS では installed PWA のリンクキャプチャ（リンクを踏むとインストール済みアプリで開く）は非対応。**インストール済み PWA を外から開けるのはプッシュ通知だけ** ❓ — [firt.dev: iOS PWA Compatibility](https://firt.dev/notes/pwa-ios/)（検索要約）
- マニフェストの `scope` 外のリンクは Safari で開く（戻るボタン付き）。`scope` を省略すると iOS では期待どおり動かないので `"scope": "/"` を明示する、という開発者の報告 ❓ — [naildrivin5.com](https://naildrivin5.com/blog/2023/08/24/braindump-of-pwa-on-ios.html)（検索要約・2023年の旧情報）
- `webapp://` で起動した PWA が常にトップページを開き、意図したパスに行かないという報告（Discourse） ❓ — [Discourse Meta](https://meta.discourse.org/t/pwa-launched-via-webapp-always-loads-homepage-not-intended-path/375036?tl=en)（検索要約）
- iOS/iPadOS 26 以降、ホーム画面に追加したサイトは既定で Web アプリとして開く → 既存ノート §5-8 ✅。

#### 3-5. 検索をナビゲーションに（Search-as-navigation）とコマンドパレット
- iOS の検索の置き場所（検索タブ、ツールバー、画面内の絞り込み）と「入力と同時に検索・最近の検索・候補」→ 既存ノート §4-4 ✅。
- **Command palette（コマンドパレット）／Cmd+K バー**: Cmd/Ctrl+K で開く、同じキーでもう一度押すと閉じる、Esc で閉じる、矢印キーで移動。全コマンドを1か所に集め、Cmd+K と Cmd+P に命令を分散させない（Superhuman） ❓ — [Superhuman: How to build a remarkable command palette](https://blog.superhuman.com/how-to-build-a-remarkable-command-palette/)（検索要約）
- ホバーで開かない・勝手にフォーカスを奪わない。ダイアログ＋combobox＋listbox の ARIA 構成。Linear・Raycast・Radix の cmdk・GitHub Primer が Cmd/Ctrl+K に収束 ❓ — 検索要約（[ベンチマーク仕様](https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/components/command-palette.md)）。WAI-ARIA Authoring Practices 本体は未確認。
- 発見されにくいので、ツールチップや例で存在を知らせる。各コマンドの横にショートカットを表示すると覚えられる。テキストエディタでは Cmd+K が「リンク挿入」と衝突する ❓ — [Mobbin glossary](https://mobbin.com/glossary/command-palette)、[MacStories](https://www.macstories.net/linked/command-k-bars-as-a-modern-interface-pattern/)（検索要約）

#### 3-6. ヘルプの置き場所の一貫性（WCAG 2.2 の新基準）
- **3.2.6 Consistent Help（一貫したヘルプ）レベル A（2.2 で新規）** ✅: 連絡先・連絡手段・セルフヘルプ・自動の問い合わせ手段が複数ページにあるなら、他の内容に対して同じ順序で置く（利用者が自分で変えた場合を除く） — [WCAG 2.2 SC 3.2.6（w3c/wcag 原稿）](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/consistent-help.html)、[Understanding](https://github.com/w3c/wcag/blob/main/understanding/22/consistent-help.html)

### Inferences

#### ナビゲーション方式の選び方（推論、既存ノートの表に足す分）
| 方式 | 向く場面 | 向かない場面 |
|---|---|---|
| Hub-and-spoke（ハブ＆スポーク：ホームから各機能へ行き、終わったらホームに戻る） | 機能どうしの行き来が少なく、毎回1つの作業をして終わるもの（設定の各項目、たまに使うツール） | 機能を頻繁に行き来するもの（毎回ホームを経由する手間）|
| Tab bar（タブバー） | 3〜5の同格のセクションを頻繁に行き来 | 6個以上、または階層の深い道具群 |
| Sidebar／collapsible Nav（サイドバー／畳める縦ナビ） | PC で項目が多い道具箱、グループ分けが要る | スマホの主ナビ |
| Breadcrumbs（パンくず） | PC の3段以上の階層（例: 分析 › 通貨ペア › USD/JPY › 2026年11月） | 2段以下、スマホ |
| Command palette（コマンドパレット） | PC・キーボード中心・機能が多い | スマホ（キーボードが出ない）、初心者だけの画面の主入口 |
| Search tab（検索タブ） | 内容の量が多く「探す」が主目的 | タブ枠が足りないとき（既存ノート §4-4） |
- 「ハブ＆スポーク」の名前と定義は一般的な用語で、今回は一次資料を取得していない（→ Gaps）。

#### 3つのアプリへの応用
- **OUR MEMORY**
  - 主ナビはタブバー5（ご決定済み）のまま、増える機能は **ホームをハブ＋オブジェクト間リンク** で吸収（2章の推論）。ホームから入るリスト・Wiki・旅行は、使い終わったら左上の「‹」でホームへ戻るハブ＆スポーク型になる。
  - ディープリンク: LINE などで送った OUR MEMORY のリンクは、iPhone ではホーム画面アプリではなく Safari で開く可能性が高い（リンクキャプチャ非対応 ❓）。Safari で開いた場合もログイン済みで同じ画面が見られるか、または「アプリで開いてください」と案内する画面を用意する（推論・実機確認が必要）。
  - 通知からの遷移: プッシュ通知は唯一の外からの入口なので、通知を押したら該当のトーク・該当の写真・該当の予定へ直接開く（通知の URL 設計を最初から決めておく）（推論）。
  - 状態の保持: タブを切り替えて戻ってもスクロール位置とトークの下端位置を保持（HIG Launching ✅ の考え方）。
  - コマンドパレット: 不要（スマホ中心・2人用）。PC 版で検索欄を兼ねる程度なら可。
- **KR EDGE**
  - Web 道具箱: **畳めるサイドバー（Fluent 2 Nav 型）** ＋ **パンくず**（分析の深い画面）＋ **コマンドパレット（Ctrl+K）** の3点セットが候補。サイドバーのグループは3〜5個、各グループの項目は平らに（推論）。
  - コマンドパレットの中身: 「ツールを開く」「通貨ペアへ移動」「期間を変える」「最近の画面」。各行に対応するショートカットを表示して、自然にキー操作を覚えられるように（❓の要約に基づく推論）。プログラミング知識が少ない利用者でも、検索窓に日本語で「損益」と打てば出るように、別名（同義語）を登録する。
  - デスクトップ端末アプリ: Web と同じオブジェクト名・同じ並び順のナビにして、行き来しても迷わないようにする（一貫性）。ヘルプ（使い方メモ）を置くなら全画面で同じ位置に（WCAG 3.2.6 ✅ の考え方）。
  - 戻る: ブラウザの戻るで直前のフィルター・期間に戻れるよう、フィルター状態を URL に持たせる（推論。Next.js では検索パラメーター）。
- **タイスタ**
  - 主ナビ候補（推論）: タブ4〜5（ホーム／レッスン／復習／単語／記録など）。「復習」タブに期限の来たカード数をバッジで（アプリ内のタブバッジは重要情報だけ、既存ノート §1-1）。
  - レッスンの中は1本道（staged disclosure、1-5）にして、タブバーを隠してもよい全画面の流れに。途中で抜けても「続きから」に戻れる（Zeigarnik と状態復元）。
  - 単語の詳細へは、レッスン・復習・単語帳のどこからでも同じ画面に行く（オブジェクトの一元化）。
  - 通知（復習の時間）から押したら、ホームではなく復習セッションの開始画面へ直接（推論）。

### Gaps
- m3.material.io の Navigation bar／rail 本文、Fluent 2 Nav 本文は未取得（❓ のまま）。M3 の「2〜5」か「3〜5」かの食い違いは未解決。
- ハブ＆スポーク型ナビゲーションの一次資料（NN/g 等）は取得していない。
- iOS 26/27 のホーム画面 Web アプリで、通知タップ時に `notificationclick` から任意 URL を開けるか、`scope`・`start_url` がどう効くかの Apple 一次資料は見つからず。実機確認が必要。
- パンくず・コマンドパレットの NN/g 記事は未取得。WAI-ARIA の combobox パターン本文も未確認。

---

## 4. 主要な状態とフロー: オンボーディング、空の状態、エラーと回復、フォーム入力、マイクロコピー、取り消し vs 確認、通知と許可の求め方（iOS ホーム画面 PWA の Web Push）

### Takeaway
共通する原則は「**必要になった瞬間に、理由を添えて、最小限を求める**」。オンボーディングは体験しながら学ぶ形で任意・短く、許可（通知・マイク・位置）は機能を使う瞬間に1つずつ、エラーは問題の近くで責めずに直し方を言い、取り返せる操作は確認せず取り消しで守る。iOS のホーム画面 PWA の Web Push は iOS 16.4 から、**利用者の操作（タップ）に応じて許可を求める必要**があり、Safari のブラウザ内では使えない。iOS 18.4 からは Service Worker 不要の Declarative Web Push もある。

### Cited Findings

#### 4-1. Onboarding（オンボーディング）の追加知識（既存ノート §3-7 の補足）✅ — [HIG Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding)（2024-06-10 改訂）
- **Teach through interactivity（やりながら教える）**: 見るだけの説明より、実際に安全に試せる方が理解・定着しやすい。
- 単一の流れより、文脈に合ったヒントの集まりを検討（その場で学べる）。
- 前提として必要な流れなら、短く楽しく、覚えることを少なく。教えすぎると完了率が落ちる。
- オンボーディングは自分のアプリの体験に絞る（OS や端末の使い方を教えない）。
- **私的なデータ・資源への許可が「動く前に必要」な場合だけ、オンボーディング内で許可を求め、なぜ必要か・何の得があるかを示す**。
- 評価や購入のお願いは、使って関わってもらった後に。
- 起動（Launching）はオンボーディングに含めない。起動画面は最初の画面とほぼ同じに（1-4）。

#### 4-2. Empty state（空の状態）とプレースホルダー
- HIG Writing: 空の画面（完了した ToDo、空のブックマーク）は、歓迎とアプリの説明の機会。アプリの声を出してよいが、役立ち文脈に合う内容に。**空の画面には次の一歩をはっきり示す** ✅ — [HIG Writing](https://developer.apple.com/design/human-interface-guidelines/writing)
- HIG Loading: 何も出さずに待たせない。仮の内容を出して置き換える ✅ — [HIG Loading](https://developer.apple.com/design/human-interface-guidelines/loading)
- NN/g の空状態の指針（読み込み中に「データなし」を誤表示しない等）→ 既存ノート §3-6 ❓。

#### 4-3. エラーメッセージと回復
- HIG Writing ✅: エラーは避けるのが最善。必要なら**問題のすぐ近くに**出し、**責めず**、**何をすれば直るか**を明確に。例: 「パスワードが短すぎます」より「8文字以上のパスワードを選んでください」 — [HIG Writing](https://developer.apple.com/design/human-interface-guidelines/writing)
- HIG Notifications ✅: エラーメッセージは通知ではなくアラートで出す（取り違えると混乱） — [HIG Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)
- HIG Feedback ✅: 実行できない命令は、できない理由を伝える（1-4）。
- NN/g Error-Message Guidelines（12項目）は「見えること（visibility）・伝わること（communication）・効率（efficiency）」の3側面。問題の原因の近くに目立つ形で出し、礼儀正しく・正確に・建設的に（直し方を示す）。採点用ルーブリックもある ❓ — [NN/g: Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/)、[NN/g: Error messages scoring rubric](https://www.nngroup.com/articles/error-messages-scoring-rubric/)（検索要約）
- **Hostile error messages（敵対的なエラー）**: 利用者が妥当な所まで進む前にエラーを出す（早すぎる表示）のは敵対的。エラーはエラーが起きた後に出す ❓ — [NN/g: Hostile Error Messages](https://www.nngroup.com/articles/hostile-error-messages/)（検索要約）

#### 4-4. Forms and input（フォームと入力）
- HIG Entering data ✅ — [HIG Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data)
  - 自動で得られる情報（設定や許可で得られる位置・カレンダー等）を入力させない。
  - 必要なデータを明確に（プレースホルダー例「username@company.com」や「Email」というラベル）。妥当な既定値を入れて判断と入力を減らす。
  - パスワード欄を事前入力しない。
  - **可能なら文字入力より選択肢を**（ピッカー、メニュー）。ドラッグ＆ドロップや貼り付けでも入力できるように。
  - **値を動的に検証し、問題を見つけたらすぐ知らせる**（長いフォームの最後で直させない）。数値は number formatter。
  - 必須データを入れるまで「次へ／続ける」を押せないようにして、必須であることを分からせる。
- HIG Text fields ✅ — [HIG Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields)
  - プレースホルダーは入力すると消えるので、目的を思い出させる別のラベルも置くとよい。
  - 欄の大きさを想定される文字量に合わせる。複数欄は縦に並べ、幅をそろえる。
  - **検証のタイミングは文脈次第**: メールアドレスは別の欄へ移ったとき（離脱時）に検証。（新パスワード作成は欄を離れる前に、と続く文は抽出途中で切れて未確認）
  - iOS では欄の末尾にクリアボタン。先頭側で欄の目的を、末尾側で追加機能を示す。
- web.dev Sign-in form best practices ✅ — [web.dev](https://web.dev/articles/sign-in-form-best-practices)
  - `<form>` `<label>` `<button>` を正しく使う。ラベルを押すと入力欄にフォーカス、スクリーンリーダーがラベルを読む。
  - **プレースホルダーをラベル代わりにしない**（入力を始めると何の欄か忘れる）。
  - **ラベルは入力欄の上に**（走査が速く、幅の調整が不要）。
  - `type="email"` で適切なキーボードと基本検証。PIN には `inputmode="numeric"`。
  - `autocomplete="username"`、新規は `autocomplete="new-password"`、既存は `current-password`。パスワード表示ボタンを用意し、`aria-label` で「画面に表示される」警告を伝える。
  - モバイルキーボードがボタンや入力欄を隠さないように。
  - 入力欄とボタンは十分大きく（Android の指針 48×48px、W3C は少なくとも 44×44 CSS px）、モバイルでは文字を大きめに（16px でも小さいという指摘）。欄の間隔を十分に。
  - ブラウザの組み込み検証を使い、`:not(:placeholder-shown):invalid` で未入力の欄を誤ってエラー表示しない。
  - **入力中（リアルタイム）と送信前の両方で検証**。ただしクライアント側の検証は補助で、サーバー側で必ず検証・無害化する。
- web.dev Payment and address forms ✅ — [web.dev](https://web.dev/articles/payment-and-address-form-best-practices)
  - 増減させる数でない数値（カード番号など）に `type="number"` を使わず、`type="text"` ＋ `inputmode="numeric"`。
  - 適切な `autocomplete` 値を付け、`name`・`id` を安定した値に。
  - **送信ボタンは一度押したら無効化**（二重送信防止）。
  - 入力中に検証（送信時だけにしない）。
  - **名前は1つの欄で聞く**（特別な理由がない限り）。**名前やユーザー名をラテン文字だけに制限しない**。
  - 不要なデータを聞かない。手順は明確なステップで進捗を示す。
- Baymard: インライン検証は有効だが、**早すぎる検証（premature validation）を避ける**、直したらエラーを消す、**正しい入力に肯定的な表示（positive inline validation）** をする。検証は入力を始めた瞬間ではなく、欄を離れたときか想定の長さに達したときに（入力の種類による）（2024年の記事） ❓ — [Baymard: Inline Form Validation](https://baymard.com/blog/inline-form-validation)、[Baymard guideline 718](https://baymard.com/guidelines/718-real-time-validation-of-user-input)（検索要約）
- 反対意見: インライン検証は入力を遅くする、という UX Movement の主張（コメント欄で離脱時検証も早すぎるかで議論） ❓ — [UX Movement](https://uxmovement.com/?p=10881)（検索要約）
- WCAG 2.2 **3.3.7 Redundant Entry（重複入力）レベル A（新規）** ✅: 同じ手続きの中で以前に入力・提供された情報を再入力させるなら、自動入力するか選べるようにする（例外: 再入力が本質的・セキュリティのため・以前の情報が無効になった） — [SC 3.3.7](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/redundant-entry.html)
- WCAG 2.2 **3.3.8 Accessible Authentication (Minimum)（アクセシブルな認証・最低限）レベル AA（新規）** ✅: 認証のどの段階でも、認知機能テスト（パスワードの記憶、パズル）を必須にしない。例外: 別の方法がある／補助する仕組みがある（パスワードマネージャーの自動入力・貼り付けを許す等）／物体の認識／本人が提供した非テキストの内容の識別 — [SC 3.3.8](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/accessible-authentication-minimum.html)、[Understanding](https://github.com/w3c/wcag/blob/main/understanding/22/accessible-authentication-minimum.html)（Understanding の要約: 「ログインのために解かせる・覚えさせる・書き写させることをしない」）

#### 4-5. Microcopy／UX writing（マイクロコピー）
- → 2-4（HIG Writing ✅: 声と調子、動詞のボタン、言葉のパターン、所有代名詞を控える、設定ラベル、直接リンク、空の画面、エラー）。
- 入力欄のヒント: 例（「name@example.com」）か説明（「お名前」）をヒント文に。エラーはすぐ近くに ✅ — [HIG Writing](https://developer.apple.com/design/human-interface-guidelines/writing)
- 通知文: 完全な文、文の大文字規則、句読点。自分で切り詰めない（システムが切る）。アプリ名を入れない（アイコンで分かる） ✅ — [HIG Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)

#### 4-6. Undo（取り消し）vs Confirmation（確認ダイアログ）
- HIG Feedback ✅: 期待どおりの削除には警告しない。予期せぬ取り返しのつかない損失だけ警告（1-4）。
- HIG Undo and redo ✅ — [HIG Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)
  - 取り消しは安全に試し・学ぶ助けになる。人は何かが変わるまで何度も取り消そうとする。
  - **取り消しの結果を予測できるように**（「〜を取り消す」と対象を示す）。iPhone のシェイクで出る取り消しアラートは「Undo 」＋1〜2語で対象を書く。
  - **取り消しの結果を見せる**（画面外が変わったときは、そこを強調して示す。効果がないと思われて繰り返されるのを防ぐ）。
  - **何回でも取り消せる**ように不要な上限を設けない。関連する細かな変更をまとめて戻す選択肢も検討。
  - 専用の取り消しボタンは必要なときだけ。標準のジェスチャー（3本指スワイプ、シェイク）を再定義しない。
- HIG Accessibility（Assistive Access）✅: 取り返しの難しい操作（ファイル削除など）は2回確認する — [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- HIG Accessibility（Cognitive）✅: **時間で自動的に消える UI を最小限に**。情報の処理に時間がかかる人や支援技術の利用者に問題になる。明示的な操作で閉じる方を優先 — 同上（→ Undo 付きスナックバーの表示時間の議論、既存ノート §2-8 を補強）
- NN/g（確認ダイアログでも残る誤りのために Undo を）→ 既存ノート §2-7 ❓。

#### 4-7. 通知（Notifications）の設計 — Apple HIG ✅
- [HIG Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)
  - 簡潔で有益に。**同じことについて複数回送らない**（返事がなくても）。通知センターが埋まり、通知を全部切られる。
  - アプリ内で特定の作業をせよと指示する通知を送らない（後で覚えていられない）。簡単な操作は通知アクションで。
  - アプリ表示中は通知が出ないので、気付けるが邪魔にならない形（バッジを増やす等）で示す。
  - **機微・個人的・秘密の情報を通知に入れない**（受け取る状況を予測できない、他人に見られうる）。
  - プレビュー非表示の設定のときに出す、一般的な説明文を用意する。
  - 通知アクションは最大4つ。結果を表す短い言葉で。アプリを開くだけのアクションは置かない。破壊的でない操作を優先。
  - **バッジは未読の通知数だけに使う**（天気・日付・株価などに使わない）。バッジだけに頼らない（オフにできる）。開いたらすぐ更新。**バッジに似せた独自の表示を作らない**。
- [HIG Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)
  - 通知を送るには許可が必要。利用者は設定で変更・全消音できる。
  - 集中モード（Focus）と配信スケジュール（まとめて受け取る）。中断レベルは4つ: **Passive**（後で見ればよい）／**Active**（既定）／**Time Sensitive**（今すぐ注意が要る。集中モードとまとめ配信を突破）／**Critical**（健康・安全。消音スイッチも突破、要エンタイトルメント）。
  - 緊急度を正直に設定して信頼を築く。**Time Sensitive は「今起きている、または1時間以内に起きる」ことだけ**。マーケティングには絶対に使わない。
  - 宣伝の通知は明示的な同意がある場合だけ。アプリ内に通知設定画面を用意し、選択を変えられるように。

#### 4-8. 許可（Permission）の求め方
- HIG Privacy ✅ — [HIG Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy)
  - 本当に必要なデータだけ。**機能に関心を示す前に求めると信頼を失う**。要求はできるだけ具体的に。
  - **アプリが明らかに必要とする時だけ、理想は人がその機能を実際に使う時に** 求める。
  - 目的文（purpose string）は能動態の短い完全な文で用途を説明する。良い例: 「睡眠中のいびきを検出するため夜間に録音します」。悪い例: 「より良い体験のためにマイクへのアクセスが必要です」（受け身で曖昧）、「マイクへのアクセスをオンにしてください」（命令で理由なし）。
  - **システムの許可ダイアログの前に独自の説明画面（pre-alert）を出す場合**: ボタンは1つで、それがシステムのダイアログを開くことを明確に。独自画面のボタンに「許可」と書かない（操作的）。閉じる・キャンセルなど、システムのダイアログを見ずに抜ける手段を付けない。
  - トラッキング許可の前に、誘導的な独自画面（報酬の提示、ダイアログに似せた画面、ダイアログの画像、背後への注釈）を置くと審査で却下。
  - 位置ボタン（Location button）: 一度だけの位置共有を軽く行える（ネイティブ向け）。
- web.dev: Push の許可 ✅ — [web.dev: Push notifications permissions UX](https://web.dev/articles/push-notifications-permissions-ux)
  - **利点が明らかな瞬間に**購読を勧める（購入完了後に配送状況、品切れ商品の再入荷、入札で負けたとき等）。
  - **最悪なのはページを開いた直後に許可ダイアログを出すこと**（文脈がなく、本来の作業を邪魔し、ブロックされやすい）。
  - **一度ブロックされると Web アプリは再度求められない**。ブラウザの設定から戻すのは利用者にとって難しい。
  - **Double permission（二重許可）パターン**: まず自前の説明ダイアログで価値を示し、利用者が「有効にする」を選んだら本物のブラウザの許可を出す。
  - 設定パネルに通知のオン／オフを置く（Google I/O サイトの例）、サイト内の一定の場所にトグルを置く。
  - **購読の解除方法を説明・用意する**。ないと利用者は永久ブロックという「核の選択」をする。

#### 4-9. iOS ホーム画面 PWA の Web Push（2023〜2025年の変化）
- iOS/iPadOS 16.4（2023年、ベータ発表の記事）で、**ホーム画面に追加した Web アプリ**が Push API・Notifications API・Service Worker による Web Push に対応 ✅ — [WebKit: Web Push for Web Apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
  - 許可を求めるのは**直接の操作（「購読する」ボタンのタップなど）に応じた場合だけ**。その後 iOS が許可を尋ねる ✅ — 同上
  - 通知は集中モード（Focus）と統合 ✅ — 同上
  - **Badging API**（`setAppBadge` / `clearAppBadge`）に対応。通知を許可すると、ホーム画面アイコンにバッジがすぐ表示される ✅ — 同上
  - マニフェストの `id` に対応。同じ Web アプリを名前を変えて複数インストールでき、通知もそれぞれ区別される ✅ — 同上
- MDN BCD ✅: `Notification` は iOS Safari 16.4 で**部分対応**。「ホーム画面に保存した Web アプリでない限り `Notification` は未定義。マニフェストの `display` が既定以外であることが必要」「通知は Service Worker からのみ送れる」。`PushManager` は 16.4（ホーム画面の Web アプリで対応）。`navigator.setAppBadge` は iOS Safari 16.4 — [MDN BCD api/Notification.json](https://github.com/mdn/browser-compat-data/blob/main/api/Notification.json)、[api/PushManager.json](https://github.com/mdn/browser-compat-data/blob/main/api/PushManager.json)、[api/Navigator.json](https://github.com/mdn/browser-compat-data/blob/main/api/Navigator.json)
- **Declarative Web Push（宣言的 Web Push）**（iOS/iPadOS 18.4、macOS 15.5 で試験提供と発表、2025年）✅ — [WebKit: Meet Declarative Web Push](https://webkit.org/blog/16535/meet-declarative-web-push/)
  - Service Worker をインストールしなくても購読と、利用者に見える通知の表示ができる。Service Worker があれば内容を任意で書き換えられる。省電力でプライバシーに配慮、既存の Web Push と後方互換。
  - `window.pushManager` で Service Worker なしに購読を管理できる。
  - WebKit は**サイレントプッシュを認めない**（`userVisibleOnly: true` 必須＝届いたら必ず通知を表示）。
  - ITP（トラッキング防止）はしばらく訪れていないサイトのデータ（Service Worker の登録を含む）を消すため、従来の Web Push は購読が無効になる問題があった。Declarative では Service Worker の登録が消えても購読は影響を受けない。

### Inferences

#### フローごとの「提案に使える名前」一覧（推論）
- **Interactive onboarding（体験型オンボーディング）**／**Contextual tips（文脈ヒント）**／**Deferred setup（設定の後回し）**／**Sensible defaults（妥当な既定値）**
- **Just-in-time permission（必要な瞬間の許可要求）**／**Double permission / Pre-permission priming（二重許可・事前説明）**／**Soft ask → Hard ask**（同義の通称。出典未取得）
- **Empty state with next step（次の一歩つき空状態）**／**Skeleton / placeholder（スケルトン・仮表示）**
- **Inline validation on blur（離脱時のインライン検証）**／**Positive inline validation（正しい入力の肯定表示）**／**Reward early, punish late（早く褒めて遅く叱る＝通称、出典未取得）**
- **Optimistic UI（楽観的 UI：先に結果を見せて裏で送る）**（通称、出典未取得）
- **Undo over confirm（確認より取り消し）**／**Two-step confirmation for irreversible（取り返せない操作だけ2段確認）**
- **Interruption levels（通知の中断レベル）**／**Notification digest（まとめ通知）**

#### 3つのアプリへの応用
- **OUR MEMORY**
  - オンボーディング: 2人用で招待制なので、説明スライドより「相手を招待する → 最初の1枚を見る／送る」を実際にやってもらう体験型に（HIG ✅ の適用）。写真の許可は「写真を追加」を押した時に（Web では `<input type="file">` で写真選択画面が出るので OS の許可ダイアログ自体は出ない場合が多い＝推論・要実機確認）。
  - 通知の許可: 初回起動で求めない（web.dev ✅）。**最初にトークでメッセージを送った直後**か**相手から初めて返事が来た時**に「相手からのメッセージを通知で受け取りますか？」の自前説明 → タップで OS の許可（二重許可 ✅、iOS は操作に応じた要求が必須 ✅）。ブラウザの Safari で開いている時は通知が使えない（`Notification` 未定義 ✅）ので、「ホーム画面に追加すると通知を受け取れます」の案内に切り替える。
  - 通知の中身: **生理の記録、トークの本文、写真のコメントは機微情報になりうる**ので、プレビューには「新しいメッセージ」「予定のお知らせ」程度に留める選択肢を設定に用意（HIG「機微な情報を通知に入れない」✅）。同じメッセージ群で何度も通知しない（まとめる）。
  - バッジ: アプリアイコンのバッジは**未読のトーク数だけ**（HIG ✅）。「今日の質問に未回答」をバッジにしない（未読通知ではないため）。`setAppBadge` は iOS 16.4 以降のホーム画面アプリで可 ✅。
  - リマインダー・予定: 予定の直前（1時間以内）は Time Sensitive 相当の扱いが妥当だが、Web Push で中断レベルを指定できるかは未確認（→ Gaps）。
  - 取り消し vs 確認: 写真・メッセージ・リスト項目の削除は確認なし＋「元に戻す」、ゴミ箱からの完全削除と「相手側からも消える」操作だけ2段確認（HIG ✅ の適用）。「元に戻す」付きの表示は時間で消さないか長めに（HIG「時間で消える UI を最小限に」✅、既存ノート §2-8）。
  - マイクロコピー: 2人の間の言葉なので調子（tone）は柔らかく、ただしエラーは「何をすれば直るか」を必ず書く（HIG Writing ✅）。日本語・タイ語でボタンは動詞（「送る」「保存」/「ส่ง」「บันทึก」）に統一（推論）。
- **KR EDGE**
  - フォーム: 価格・ロット・pips などの数値は `type="text"` ＋ `inputmode="decimal"`（小数を含む＝推論）または `numeric`、`type="number"` は増減させる数量以外では避ける（web.dev ✅）。全角数字・カンマ・空白は受け付けて正規化（Postel の法則＝推論）。検証は欄を離れた時（Baymard ❓、HIG Text fields ✅）、範囲外は「0.01〜100 の範囲で入力してください」のように直し方を書く（HIG Writing ✅）。
  - 送信・保存ボタンは押したら無効化して二重登録を防ぐ（web.dev ✅）。取引記録の削除は取り消し付き、一括削除は2段確認。
  - 空の状態: 「まだ取引がありません。CSV を読み込むか、1件目を記録しましょう」のように次の一歩とボタンを（HIG Writing ✅ の適用）。
  - 通知（価格アラート等）: 同じ条件で何度も鳴らさない（HIG ✅）。重要度を正直に（「全部が緊急」にしない）。アラートの条件と止め方を設定画面にまとめる（web.dev の「解除方法を用意」✅）。
  - エラー: データ取得の失敗は、該当パネルの中に「取得できませんでした（○時○分）［再試行］」と出し、画面全体を止めない（HIG Feedback「状態は項目の近くに」✅ の適用）。
- **タイスタ**
  - オンボーディング: 最初のレッスン1つを「体験型オンボーディング」にする（いきなり1問解いてもらう）。目標設定などは後回し（HIG ✅）。
  - 復習の通知: 最初の復習セッションを終えた直後に「明日の復習時間をお知らせしますか？」（利点が明らかな瞬間 ✅、二重許可 ✅）。同じ日に何度も送らない（HIG ✅）。通知を押したら復習画面へ直接。
  - マイクの許可（発音チェック）: 発音チェックのボタンを押した時に初めて求める（HIG Privacy ✅）。事前説明は「録音した声は○○のためだけに使い、保存しません」のように能動態で具体的に（目的文の良い例の型 ✅）。
  - 正誤のフィードバック: 不正解は「エラー」ではなく学習の一部。赤×で責めるより、正解と違いを示す調子に（HIG Writing の tone ✅ の適用）。
  - 入力: タイ文字の入力を求める問題は、キーボード切替の負担が大きいので、選択式（再認）→ 入力（再生）の順に難度を上げる（HIG「文字入力より選択肢」✅ を学習段階に合わせた推論）。
  - 時間制限: 早押し・時間制限つきの問題は、オフにできる設定を（HIG「時間で消える UI を最小限に」✅）。

### Gaps
- Web Push で iOS の中断レベル（Time Sensitive 等）や通知のまとめ配信を Web アプリ側から指定できるかの一次資料は見つからず。
- iOS 26/27 での Web Push・Declarative Web Push の最新の変更点（正式版の対応状況）は今回未確認（WebKit 記事は iOS 18.4 時点）。
- Baymard の記事本文（数値、検証タイミングの具体表）、NN/g のエラーメッセージ12項目の全文は未取得。
- 日本の住所・氏名（ふりがな）入力のフォーム設計の資料は今回調べていない。
- HIG Text fields の「新しいパスワード作成時の検証タイミング」の文は抽出で途中が切れており未確認。

---

## 5. 設計に影響するアクセシビリティの基本（WCAG 2.2、Dynamic Type、スクリーンリーダー）と、日本語・タイ語 UI の多言語の注意点

### Takeaway
数値で押さえるべきは **文字のコントラスト 4.5:1（大きい文字・太字 3:1）**、**UI 部品・グラフの線 3:1**、**押す的 24×24 CSS px（AA、間隔による例外あり）／推奨 44×44（iOS 44×44pt）**、**文字 200% 拡大**、**幅 320 CSS px で横スクロールなし（表・地図・チャートは例外）**、**行間 1.5 倍等の文字間隔の上書きに耐える**。WCAG 2.2 の新基準は「フォーカスが隠れない」「ドラッグ以外の手段」「一貫したヘルプ」「重複入力なし」「覚えさせない認証」。タイ語は**単語の間に空白がなく（空白は句の区切り）**、母音・声調記号が上下に積み重なるので行間を広めに。日本語は禁則処理と語の途中での改行が課題で、`word-break: auto-phrase` は Safari 未対応。

### Cited Findings

#### 5-1. WCAG 2.2 の主要達成基準（原稿は W3C の GitHub `w3c/wcag` から取得）
| 番号・名前（和訳） | レベル | 要件の要点 | 確認 |
|---|---|---|---|
| 1.4.3 Contrast (Minimum)（コントラスト・最低限） | AA ❓（レベルは今回本文で未確認） | 文字 4.5:1、大きい文字 3:1。比は丸めない（4.499:1 は不合格） | ✅ [Understanding](https://github.com/w3c/wcag/blob/main/understanding/20/contrast-minimum.html) |
| 1.4.11 Non-text Contrast（非テキストのコントラスト） | AA ✅ | UI 部品の識別と状態に必要な見た目、理解に必要なグラフィックの部分は隣接色と 3:1 以上。無効状態の部品、ブラウザ既定のままの見た目は除く。表現が本質的なグラフィックは例外 | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/non-text-contrast.html) |
| 1.4.4 Resize Text（テキストのサイズ変更） | AA ❓ | 200% まで拡大できること（少なくとも1つの文字拡大の手段で。達成基準の本文は未取得、Understanding から） | ✅ [Understanding](https://github.com/w3c/wcag/blob/main/understanding/20/resize-text.html) |
| 1.4.10 Reflow（リフロー） | AA ✅ | 縦スクロールの内容は幅 320 CSS px 相当で、横スクロールの内容は高さ 256 CSS px 相当で、2方向スクロールなしに表示。**2次元の配置が必要な部分（地図・図・動画・ゲーム・データ表・操作中にツールバーを見せ続ける UI）は例外**。320px は 1280px 幅の 400% ズームに相当 | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/reflow.html) |
| 1.4.12 Text Spacing（テキストの間隔） | AA ✅ | 行の高さ 1.5 倍、段落後 2 倍、文字間隔 0.12 倍、単語間隔 0.16 倍に上書きしても内容・機能を失わない。**これらの性質を使わない言語・文字体系は、存在する性質だけで適合できる**。段落頭の字下げなど言語固有の間隔は地域の指針に従うよう推奨 | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/text-spacing.html) |
| 2.3.3 Animation from Interactions（操作によるアニメーション） | AAA ✅ | 操作で起きる動きのアニメーションを無効にできる（本質的な場合を除く） | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/21/animation-from-interactions.html) |
| 2.4.7 Focus Visible（フォーカスの可視化） | AA ❓ | フォーカスを受ける各項目に見える表示 | ✅ [Understanding](https://github.com/w3c/wcag/blob/main/understanding/20/focus-visible.html) |
| **2.4.11 Focus Not Obscured (Minimum)（フォーカスが隠れない・最低限）** 2.2新 | AA ✅ | キーボードフォーカスを受けた部品が、作者の作った内容（固定ヘッダー・固定フッター・浮いたバー等）で**完全には**隠れない。利用者が開いた内容は除外 | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/focus-not-obscured-minimum.html) |
| **2.4.13 Focus Appearance（フォーカスの見た目）** 2.2新 | AAA ✅ | フォーカス表示の面積が「部品の外周 2 CSS px の太さ」以上、かつフォーカス時と非フォーカス時で 3:1 以上の差 | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/focus-appearance.html) |
| **2.5.7 Dragging Movements（ドラッグ操作）** 2.2新 | AA ✅ | ドラッグで行う機能はすべて、ドラッグなしの1点操作（タップ等）でもできる（本質的な場合・ブラウザが決める場合を除く） | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/dragging-movements.html) |
| **2.5.8 Target Size (Minimum)（ターゲットサイズ・最低限）** 2.2新 | AA ✅ | 押す的は 24×24 CSS px 以上。例外5つ: **間隔**（24px 未満の的の中心に直径 24px の円を置き、他の的や円と重ならない）／**同等**（同じ機能の別の大きい部品がある）／**文中**（文章内のリンク等）／**ブラウザ既定**／**本質的** | ✅ [SC](https://github.com/w3c/wcag/blob/main/guidelines/sc/22/target-size-minimum.html) |
| 2.5.5 Target Size (Enhanced)（ターゲットサイズ・強化） | AAA ❓ | 独自の的を 44×44 px 以上に | ✅ [Understanding](https://github.com/w3c/wcag/blob/main/understanding/21/target-size-enhanced.html) |
| **3.2.6 Consistent Help（一貫したヘルプ）** 2.2新 | A ✅ | → 3-6 | ✅ |
| **3.3.7 Redundant Entry（重複入力）** 2.2新 | A ✅ | → 4-4 | ✅ |
| **3.3.8 Accessible Authentication (Minimum)** 2.2新 | AA ✅ | → 4-4 | ✅ |
- WCAG 2.2 では 4.1.1 Parsing が削除され、2023年10月に勧告になった ❓（www.w3.org の「What's New in WCAG 2.2」は取得できず、記憶と一般情報による。要確認）。

#### 5-2. Apple HIG のアクセシビリティ（2025-03-07 全面改訂、2025-06-09 追加）✅ — [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- 文字は**少なくとも 200% まで拡大**できるように（watchOS は 140%）。Dynamic Type かアプリ独自の UI で。
- 独自の文字スタイルの既定と最小: **iOS/iPadOS 既定 17pt、最小 11pt**（macOS 13/10pt、visionOS 17/12pt、watchOS 16/12pt、tvOS 29/23pt）。細いウェイトなら推奨より大きく。
- コントラストは WCAG と APCA が代表的な基準。Accessibility Inspector は WCAG AA を使う: **17pt まで 4.5:1、18pt 以上 3:1、太字はすべて 3:1**。既定で満たせないなら「コントラストを上げる」設定時に高コントラスト配色を。ライト・ダーク両方で確認。
- **色だけで情報を伝えない**（赤緑・青橙の区別が難しい人がいる）。形やアイコンを併用。チャートの色などを利用者がカスタマイズできるようにすることも検討。
- 操作部品の大きさ: **iOS/iPadOS 既定 44×44pt、最小 28×28pt**（macOS 28/20pt、visionOS 60/28pt、watchOS 44/28pt、tvOS 66/56pt）。**間隔も大きさと同じくらい重要**: 枠（ベゼル）のある要素は周囲に約 12pt、枠のない要素は見える端の周囲に約 24pt の余白。
- よく使う操作には最も簡単なジェスチャー。独自の複数指ジェスチャーを避ける。**ジェスチャーの代わりの画面上の手段**（スワイプで閉じるならボタンも）。
- 音だけで伝えない（字幕、キャプション、音声解説、書き起こし）。音の合図には触覚を併用、視覚の合図も添える。
- 自動再生の音・動画には開始・停止の操作を。点滅を抑える設定（Dim Flashing Lights）に対応。
- **視差効果を減らす（Reduce Motion）が有効なとき**: 自動・反復のアニメーション（拡大縮小・周辺の動き）を減らす。具体策: バネを固くして跳ねを減らす／指の動きに直接追従させる／奥行き方向の層の動きを避ける／x・y・z の移動をフェードに置き換える／ぼかしの出入りを動かさない。
- 時間で自動的に消える UI を最小限に（4-6）。
- Assistive Access（2-5）。
- 2025-03-07 に Dynamic Type の指針は Typography ページへ、VoiceOver は新設の VoiceOver ページへ移動 ✅（変更履歴）。

#### 5-3. Dynamic Type（文字サイズの設定）— Apple HIG Typography ✅ — [HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- iOS/iPadOS の Body（本文）のサイズ（pt／行送り）: xSmall 14/19、Small 15/20、Medium 16/21、**Large（既定）17/22**、xLarge 19/24、xxLarge 21/26、xxxLarge 23/29。アクセシビリティサイズ: **AX1 28/34、AX2 33/40、AX3 40/48、AX4 47/56、AX5 53/62**（Large Title は AX5 で 60pt） ✅
- 細いウェイト（Ultralight・Thin・Light）を避け、Regular・Medium・Semibold・Bold を。
- 文字サイズを変えても、文字要素の相対的な階層と見分けを保つ。
- **大きな文字サイズでも切り詰め（…）を最小限に**: 最大のアクセシビリティサイズでも、標準の最大サイズと同じくらい有用な文字を表示する。スクロール領域では、続きを読む別画面がない限り切り詰めない。
- **大きな文字では配置を変えることを検討**: 横に狭い所では、アイコンや時刻などの副要素を文字の上下に積む（stacked layout）。
- 意味のあるアイコンも文字に合わせて大きくする。
- 独自フォントでも Dynamic Type と「文字を太くする」等に対応させる。

#### 5-4. スクリーンリーダー（VoiceOver）
- HIG: 画面と内容を VoiceOver 向けに説明する。詳細は VoiceOver ページ（2025-03-07 新設） ✅（リンク先本文は今回未取得） — [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- 音声コントロール（Voice Control）のため、UI 要素に適切なラベルを付ける ✅ — 同上
- web.dev: `<label>` の正しい関連付けでスクリーンリーダーがラベルを読む。パスワード表示ボタンには `aria-label` で状態を伝える。パスワード規則は `aria-describedby` で結び付ける ✅ — [web.dev Sign-in form](https://web.dev/articles/sign-in-form-best-practices)

#### 5-5. 日本語 UI の文字組みと改行
- W3C「日本語組版処理の要件」（JLReq）: **行頭禁則（行頭に来てはいけない文字）**・**行末禁則（行末に来てはいけない文字）**・**分離禁止（分けてはいけない文字の並び）** を定義し、これらの処理を総称して「禁則処理（kinsokushori）」と呼ぶ。例: ダッシュ（—）の連続、三点リーダー（…）の連続は分けない ✅ — [W3C JLReq（GitHub 原稿）](https://github.com/w3c/jlreq)
- ブラウザ対応（MDN BCD、2026-12-10 時点の main）✅:
  - `line-break: strict`（厳格な禁則）: Chrome 25、**Safari 8**、Firefox 69 — [BCD line-break](https://github.com/mdn/browser-compat-data/blob/main/css/properties/line-break.json)
  - `word-break: keep-all`（CJK も単語途中で改行しない）: Safari 9 — [BCD word-break](https://github.com/mdn/browser-compat-data/blob/main/css/properties/word-break.json)
  - **`word-break: auto-phrase`（日本語を文節で改行）: Chrome 119、Safari はプレビュー版のみ、Firefox 未対応** — 同上
  - `text-wrap-style: balance`（見出しの行の長さをそろえる）: Chrome 130、**Safari 17.5**、Firefox 124。`pretty`（段落の最終行の孤立語を防ぐ）: Chrome 130、**Safari 26**、Firefox 未対応 — [BCD text-wrap-style](https://github.com/mdn/browser-compat-data/blob/main/css/properties/text-wrap-style.json)
  - `text-spacing-trim`（約物の詰め）: Chrome 123 のみ、Safari・Firefox 未対応 — [BCD text-spacing-trim](https://github.com/mdn/browser-compat-data/blob/main/css/properties/text-spacing-trim.json)
  - `text-autospace`（和文と欧文・数字の間の自動アキ）: **Safari 18.4**（`ideograph-alpha`・`ideograph-numeric`・`auto`）、`insert` は Safari 27、Firefox 145、Chrome 140 は `normal`/`no-autospace` のみ — [BCD text-autospace](https://github.com/mdn/browser-compat-data/blob/main/css/properties/text-autospace.json)
- 日本語は英語より文字数は少ないが、横幅は大きく取ることが多い ❓ — [W3C: Text size in translation](https://www.w3.org/International/articles/article-text-size/)（検索要約）
- 文字ベースの言語（日本語など）は空白で語を区切らないので、改行・折り返しは言語の専門家が確認すべき ❓ — [Shopify Polaris: Internationalization](https://polaris.shopify.com/foundations/internationalization)（検索要約）。Material のブログに「日本語の語が改行で半分に割れる」失敗例 ❓ — [Material blog 2021-08-30](https://material.io/blog/localization-principles-techniques)（検索要約）

#### 5-6. タイ語 UI
- W3C「Thai Script Resources / 文字の要点」（`w3c/sealreq` 原稿）✅ — [W3C sealreq: Thai（GitHub 原稿）](https://github.com/w3c/sealreq)
  - タイ文字はアブギダ（子音字が固有の母音を持ち、母音記号を付けて変える）。
  - **空白は単語ではなく句（フレーズ）を区切る**（＝単語の間に空白がない）。
  - 複合母音は最大4つのグリフ（＋声調記号）からなり、基になる子音の**最大3方向（上・下・前後）を囲む**。前置母音（子音の前に書く母音）もある。
  - 声調は子音の類（高・中・低）、音節の種類（生音節・死音節）、声調記号の組み合わせで決まる。
  - 行分割とハイフネーション、文字の選択・単語の区切り、行の高さ・ベースラインが独立した論点として整理されている（各節の詳細本文は今回未精読）。
- タイ語は文字が複雑で字の背が高く、行の高さを大きく取る必要があり、ラテン文字より行間を広くするのが普通 ❓ — [W3C: Text size in translation](https://www.w3.org/International/articles/article-text-size/)（検索要約）
- `Intl.Segmenter`（言語に応じた単語・文字の区切り）: Chrome 87、**Safari 14.1**、Firefox 125 ✅ — [BCD Intl.Segmenter](https://github.com/mdn/browser-compat-data/blob/main/javascript/builtins/Intl/Segmenter.json)。タイ語での区切り精度は未確認（→ Gaps）。
- 翻訳による文字数の増加: 英語比で平均35%を見込む、英語より最大50%長い、などの目安（いずれも英語基準）。疑似ローカライズ（各文字列に40%の水増し）で崩れを試す方法 ❓ — [Polaris](https://polaris.shopify.com/foundations/internationalization)、[SimpleLocalize](https://simplelocalize.io/blog/posts/text-expansion-ui-localization/)（検索要約）
- web.dev: 名前やユーザー名をラテン文字に限定しない ✅（4-4）。
- WCAG 1.4.12 は、その言語で使わない文字間隔の性質は適合判定から外せる ✅（5-1）。

### Inferences

#### アクセシビリティ → 画面の決まりの候補（推論）
- 本文 17px 相当以上（iOS の既定 17pt に合わせる）、最小 11px 相当。注記・タイムスタンプも 12px 未満にしない。
- 白い地（`#FDFBF8`）の上の灰色の補足文字は 4.5:1 を必ず計算する（薄いグレーはよく不合格になる）。浮いたタブバーの非選択アイコンと、カードの輪郭線は 3:1（1.4.11）。
- 押す的は見た目が小さくても当たり判定を 44×44px に広げる（`padding` か疑似要素）。最低でも 24px＋間隔（2.5.8）。
- 固定ヘッダー・浮いたタブバー・下からのシートが、キーボード操作のフォーカスを**完全に**隠さないように（2.4.11）。`scroll-padding-top/bottom` でタブバーとヘッダーの高さ分を空ける（推論）。
- ドラッグ（並べ替え、スライダー、地図の移動、チャートの範囲選択）には、タップでできる代替（上下ボタン、数値入力、＋−）を（2.5.7、HIG のジェスチャー代替 ✅）。
- `prefers-reduced-motion`（Safari 10.1+、既存ノート §5-3）で、移動のアニメーションをフェードに置き換える（HIG の具体策 ✅）。
- Web で iOS の Dynamic Type に追従させる方法（`-apple-system-body` フォント指定や `rem` 基準）は今回一次資料で未確認（→ Gaps）。少なくとも文字を `px` 固定にせず `rem` で組み、200% 拡大で崩れないか確認する（1.4.4 ✅ の推論的適用）。

#### 3つのアプリへの応用
- **OUR MEMORY**
  - 太い黒のゴシック見出しは 3:1 の基準で有利（太字は 3:1、HIG ✅）。ただしホーム上部の淡いピンク〜薄紫のグラデーションの上に白や薄い文字を載せると不足しやすいので、グラデーションの最も明るい点で計算する（推論）。
  - リアクション（絵文字）とトークの長押しメニュー: 長押し・スワイプ返信だけにせず、メッセージのタップで出るボタンでも同じ操作を（HIG ジェスチャー代替 ✅、2.5.7 ✅）。リアクションの各ボタンは 44pt 推奨・最低 24px＋間隔（推論）。
  - 写真のピンチでの密度変更・地図のドラッグ: 地図は 1.4.10 の例外（2次元）だが、ドラッグなしの操作（＋−ボタン、場所の一覧）を用意（2.5.7 ✅）。
  - **タイ語**: 声調記号・上下の母音が積み重なるので、タイ語表示時は `line-height` を日本語より大きく（例: 1.6〜1.8、推論・実機で確認）。カードの固定高さ・1行の `overflow: hidden` でタイ語の上下が切れないように。タブのラベルは1語に収め、収まらない時は省略せず2行かアイコン主体に（HIG「切り詰めを最小限に」✅ の推論的適用）。
  - **日本語の見出し**: 太いゴシックの大きな見出しは語の途中で改行すると目立つ。`word-break: auto-phrase` は Safari で使えないので、見出しは `text-wrap: balance`（Safari 17.5+ ✅）＋必要な所に `<wbr>` を手で入れる、または文節区切りをビルド時に挿入する方法を検討（推論。BudouX 等の道具は今回出典未取得）。`line-break: strict` で禁則を強める（Safari 8+ ✅）。
  - 和欧混植: 日付（「12月10日」）や英数字の混ざる文で、`text-autospace`（Safari 18.4+ ✅）を試す価値あり（Chrome は一部値のみ）。
  - 通知の機微情報（4章）と合わせ、ロック画面に2人の会話が出ないようにする設定は「アクセシビリティ」ではなく「プライバシー」の配慮として重要。
- **KR EDGE**
  - **損益の赤・緑だけで良し悪しを伝えない**（HIG「色だけに頼らない、赤緑は区別が難しい」✅）。＋／−の符号、▲▼、文字（「利益」「損失」）を併用。チャートの色を利用者が変えられる設定も検討（HIG ✅）。
  - チャートの線・ローソク足・軸の目盛りは背景と 3:1（1.4.11 ✅）。ただし表現が本質的なグラフィックは例外（✅）。
  - データ表とチャートは 1.4.10 の2次元の例外 ✅ なので横スクロールは許されるが、表の各セルの文字は折り返す。狭い画面ではカード型の表示に切り替える案も（推論）。
  - キーボード操作（デスクトップ端末・Web 道具箱）: フォーカスの見た目をはっきりと（2.4.7、推奨は 2.4.13 の「2px 外周・3:1」✅）。固定ヘッダーやサイドパネルでフォーカスが隠れない（2.4.11 ✅）。
  - チャートの範囲選択（ドラッグ）には、期間のボタン（1日・1週・1月）や日付入力の代替を（2.5.7 ✅）。
  - 数字の多い画面は文字を小さくしがちだが、iOS の最小 11pt 相当・既定 17pt 相当を目安に（HIG ✅）。等幅数字（`font-variant-numeric: tabular-nums`）で桁をそろえる（推論）。
- **タイスタ**
  - タイ語の学習内容は**大きな文字**が基本（声調記号と母音記号の細部を見分ける必要）。本文より一段大きいサイズと広い行間を、タイ語の部分だけに当てる（`:lang(th)` セレクター、推論）。`lang="th"` を正しく付けるとフォント選択・読み上げ・改行が言語に合う（推論・要確認）。
  - **タイ語の単語タップ（辞書引き）**: 単語の間に空白がない ✅ ので、タップした位置の単語を切り出すには `Intl.Segmenter('th', { granularity: 'word' })`（Safari 14.1+ ✅）が候補。精度は辞書依存なので、教材側で単語境界をデータとして持つ方が確実（推論）。
  - 音声: 発音の手本・正誤の音は、必ず文字（ローマ字・カタカナ・声調記号）と視覚の表示も併用（HIG「音だけに頼らない」✅）。消音中でも学べるように。
  - Dynamic Type 相当: 文字拡大 200% で問題カード・選択肢ボタンが崩れないか（1.4.4 ✅）。大きい文字では選択肢を横並びから縦積みに（HIG stacked layout ✅）。
  - 時間制限（早押し）はオフにできるように（HIG ✅、4章）。正解アニメーションは Reduce Motion 時にフェードへ（HIG ✅）。

### Gaps
- www.w3.org の「What's New in WCAG 2.2」、1.4.3 / 1.4.4 / 2.4.7 / 2.5.5 のレベル表記は今回本文で確認していない（表に ❓）。WCAG 2.2.1 Timing Adjustable も未確認。
- Web（Safari）で iOS の Dynamic Type・「テキストサイズ」設定に追従する方法（`-apple-system-body`、`font: -apple-system-*`、Safari の「ページの拡大／縮小」）の一次資料は未取得。
- タイ語の改行がブラウザ（WebKit）でどの辞書・アルゴリズムで行われるか、`Intl.Segmenter` のタイ語精度、タイ語の推奨行の高さの数値は一次資料で確認できず。W3C sealreq の「Line breaking & hyphenation」「Baselines, line height」の各節本文は未精読。
- 日本語 ↔ タイ語の間の文字列の長さの比（英語基準でない比率）のデータは見つからなかった。実際の翻訳文で測る必要がある。
- JLReq の禁則文字の完全な一覧はリポジトリにあるが今回は要点のみ。BudouX など日本語の文節改行ツールの出典は未取得。
- APCA（Accessible Perceptual Contrast Algorithm）は HIG で言及を確認したのみ（✅）で、数値基準は未調査。
