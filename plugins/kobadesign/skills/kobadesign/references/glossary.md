> kobadesign の用語集。元のノート: MEMORY-EVE `docs/research_notes/UI UX デザイン知識の引き出し/ui_glossary_nng_uxdi.md`（NN/g「UI Elements Glossary」と UX Design Institute「100 UI Design Terms」を 2026-12-10 に読んでまとめたもの）。

# UI 用語集（UI用語の引き出し）— NN/g「UI Elements Glossary」＋ UX Design Institute「100 UI Design Terms」

> **出典と読んだ日**（どちらも 2026-12-10 に本文を全部読んだ ✅）
> - **N** ＝ Nielsen Norman Group「User-Interface Elements: Glossary」 https://www.nngroup.com/articles/ui-elements-glossary/ — 著者 Raluca Budiu・Kara Rivenbark、ページの日付 2025-02-28。61語。
> - **U** ＝ UX Design Institute「A complete UI glossary: 100 terms all designers should know」 https://www.uxdesigninstitute.com/blog/ui-glossary/ — 著者 Louise Bruton、ページの日付 2022-05-26（ページのメタ情報の更新日は 2026-09-30）。100語、1〜100の番号つき。
> - 読み方: 2ページの HTML を取得して文字に直し、全部を読んだ。リンク先の関連記事は読んでいない（用語の説明はこの2ページだけで足りたため）。ほかのサイトは使っていない。
>
> **記号**
> - 出典欄の **N** は NN/g のその用語へのリンク、**U12** は UXDI の12番へのリンク。出典欄にリンクがある説明は、そのページで自分で読んだこと ✅。説明は自分の言葉で書き直した（短い英語の引用だけそのまま）。
> - ❓ ＝ 確かめていないこと。（判断）＝ 出典の主張ではなく、この調査での考え。
> - **既存**欄: 「→」＝既存ノートに説明がある（**カタログ** ＝ `ui_patterns_catalog.md` の節番号、**レポート** ＝ `docs/reports/UIの配置と動きのパターン.md`）。「△」＝名前だけ出る、または別の意味でだけ出る。「🆕」＝2つのどちらにも説明が無い（grep で確認 ✅）。
> - **OM・KR・TS 欄は全部（判断）**。空欄＝当てはまらない。
>   - **OM** ＝ OUR MEMORY（2人だけの写真・会話の PWA。iPhone 優先。太い黒ゴシック、白い角丸カード、浮いたカプセル型のタブバー、右下の黒い＋）
>   - **KR** ＝ KR EDGE（個人の FX 取引ツール。Web とデスクトップ。数字が多い）
>   - **TS** ＝ タイスタ（タイ語学習アプリ）

---

## 1. 2つの出典は何をどう定義し、どう整理しているか（違い・片方にしか無いもの）

### Takeaway
NN/g は「画面の部品」だけを 61 語、親子関係（○○は△△の一種）と「See also（あわせて見る）」でつないだ辞書で、使う目安の数字（スピナーは3秒未満など）まで入っていて正確です。UXDI は部品に加えて、文字・色・レイアウトの決まり・考え方・作業の進め方・道具まで 100 語を A→Z に並べた入門用の一覧で、範囲は広い一方、定義は大まかで、NN/g と意味がずれる言葉（Tab bar、Progress bar、Modal、Container）があります。

### Cited Findings

**NN/g の作り方 ✅**
- 目的は「主な GUI の部品と操作部品の定義をすぐ確かめる」こと。最初に 61 語の索引の表があり、その後に全部の定義が並ぶ — [N](https://www.nngroup.com/articles/ui-elements-glossary/)
- 1つの項目は「定義＋別名（かっこ内）＋See also＋Related article（詳しい NN/g の記事へのリンク）」の形。例: 「Snackbar (Toast)」「Spinner (Wait Animation, Loading Spinner, Activity Indicator)」「Side Sheet (Drawer, Flyout)」 — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Snackbar)
- 定義どうしが「○○は△△の一種」でつながっていて、木の形に整理できる（下の図は定義の文から組み立てたもの）— [N](https://www.nngroup.com/articles/ui-elements-glossary/#Control)
  ```
  Control（操作部品の総称：ボタン・入力欄・メニューなど）
  ├─ Button ─ Floating Button（FAB）／Back-to-Top Button（多くは浮くボタン）／Segmented Button／Split Button（ボタン＋メニュー）
  ├─ Input Control（入力部品）─ Textbox／Checkbox／Listbox／Combo Box／Input Stepper／Toggle／2D-Matrix
  │   ├─ Picker（1つ選ぶ）─ Dropdown List／Radio Button／Wheel Picker／Calendar Picker
  │   │   └─ Range Control（範囲の中の値）─ Slider／Knob
  │   └─ Date Picker ─ Calendar Picker／Wheel-Style Date Picker
  ├─ State-Switch Control（2つの状態の切り替え）─ Toggle
  └─ Menu ─ Menu Bar（ツールバー、Navigation Bar）／Expandable Menu（Dropdown Menu・Megamenu・Pie Menu・Drawer Menu）／Contextual Menu／Submenu／Navigation Menu
  Overlay（重ね表示）─ Popup（Popover）／Lightbox／Bottom Sheet／Side Sheet／Tooltip／Popup Tip　※Dialog は関連語、Snackbar は「時間で消えるノンモーダルの Dialog」
  Progress Indicator（進み具合）─ Progress Bar／Spinner／Skeleton Screen
  Container（囲み）─ Card
  単独: Accordion、Tab Bar、Ribbon、Carousel、Badge、Breadcrumbs、Icon、Link ─ Anchor Link、Scrollbar
  ```
- 使う目安がはっきり書いてある: 進み具合の棒（Progress Bar）は10秒以上かかる処理に、スピナーは3秒未満の短い処理だけに — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Spinner)、[N](https://www.nngroup.com/articles/ui-elements-glossary/#Progress-Bar)
- ほかの目安: 回すドラム式の日付選びはカレンダー型より使いにくい — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Wheel-Style-Date-Picker)／アイコンの多くは文字と一緒に — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Icon)／トグルは今の状態を色とはっきりしたラベルで示す — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Toggle)／全画面の重ね表示は普通のページと区別しにくく迷わせる — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Overlay)／パイメニューは昔からあるが広まっていない — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Pie-Menu)
- 呼び名のゆれを認めている: overlay・popup・lightbox は混ぜて使われる。drawer・flyout は side sheet の別名。Apple は popup を「popover」と呼ぶ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Popup)、[N](https://www.nngroup.com/articles/ui-elements-glossary/#Side-Sheet)
- 機種に結びつく言葉も書く: Wheel Picker は「iOS-specific」、Ribbon はオフィスソフトで広まった、右クリックで出るのが Contextual Menu — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Wheel-Picker)、[N](https://www.nngroup.com/articles/ui-elements-glossary/#Ribbon)、[N](https://www.nngroup.com/articles/ui-elements-glossary/#Contextual-Menu)

**UXDI の作り方 ✅**
- 「UI で働く（または UI デザイナーと働く）なら、その言葉を話せるように」という入門向け。「terms, phrases and resources（言葉・言い回し・道具）」100個を A→Z に番号つきで並べ、目次がある — [U](https://www.uxdesigninstitute.com/blog/ui-glossary/)
- 1項目は短い段落で、身近な例が多い（レストランの予約で日時を選ぶ、電話帳の＋、スマホの Wi-Fi のトグル）。一部は中に小さな一覧がある（入力欄の状態、ゲシュタルトの法則、色の方式、グリッドの列の数、視線の型、クリティークの型） — [U38](https://www.uxdesigninstitute.com/blog/ui-glossary/#38_Form_field_states)、[U40](https://www.uxdesigninstitute.com/blog/ui-glossary/#40_Gestalt_Principles)、[U41](https://www.uxdesigninstitute.com/blog/ui-glossary/#41_Grids)
- 範囲が広い: 部品のほかに、文字（タイポグラフィ）10語、色・ブランド、レイアウトの決まり（グリッド・ガター・マージン・パディング・ブレークポイント）、原則（整列・強弱・まとまり・ゲシュタルト）、作業の進め方（デザイン思考・クリティーク・ムードボード・ワイヤーフレーム・プロトタイプ）、役割（フルスタックデザイナー）、道具・サービスの名前 13個 — [U](https://www.uxdesigninstitute.com/blog/ui-glossary/)
- UI を4つに分ける: 入力部品（Input controls）・ナビゲーション部品・情報部品（Informational components）・入れ物（Containers） — [U91](https://www.uxdesigninstitute.com/blog/ui-glossary/#91_User_interface)
- 中の番号の参照がずれている所がある（例: 「ラジオボタンは73番」→実際は72番、「タイポグラフィは90番」→89番、「x-height は100番」→99番、「ミートボールは58番」→57番、「UX は95番」→94番）。途中で1項目抜いた跡に見える（判断） — [U6](https://www.uxdesigninstitute.com/blog/ui-glossary/#6_Ascenders)、[U30](https://www.uxdesigninstitute.com/blog/ui-glossary/#30_Dropdowndropdown_lists)、[U50](https://www.uxdesigninstitute.com/blog/ui-glossary/#50_Kebab_menu)、[U95](https://www.uxdesigninstitute.com/blog/ui-glossary/#95_UX_design)
- 大まかな所: 「ナビゲーション部品」の例にスライダーが2回出る、「入力部品」にボタンを含める、「モーダル＝メッセージボックス」とする、「アコーディオンはメニューの一種」かつ「入れ物の例」とする — [U61](https://www.uxdesigninstitute.com/blog/ui-glossary/#61_Navigational_components)、[U47](https://www.uxdesigninstitute.com/blog/ui-glossary/#47_Input_control)、[U59](https://www.uxdesigninstitute.com/blog/ui-glossary/#59_Modal)、[U2](https://www.uxdesigninstitute.com/blog/ui-glossary/#2_Accordion)、[U20](https://www.uxdesigninstitute.com/blog/ui-glossary/#20_Containers)
- 気になる記述（判断）: アセンダーの例に i・j を含める（j は下に伸びる字）、書体の例に「Sans Serif」（書体の種類の名前）を挙げる、親指の届きやすさで「左下が楽」とする（利き手で変わるはず ❓） — [U6](https://www.uxdesigninstitute.com/blog/ui-glossary/#6_Ascenders)、[U88](https://www.uxdesigninstitute.com/blog/ui-glossary/#88_Typeface)、[U84](https://www.uxdesigninstitute.com/blog/ui-glossary/#84_Thumb_reachability)

**同じ言葉で意味が違うもの ✅**（相談で取り違えやすい）
- **Tab Bar**: N は「見出し（タブ）を押して内容の面を1つずつ切り替える部品」。U は「スマホアプリの一番下にある、アイコンで主な場所を行き来する帯」 — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Tab-Bar)、[U82](https://www.uxdesigninstitute.com/blog/ui-glossary/#82_Tab_bar)
- **Progress Bar**: N は「処理が何％進んだかを左から埋まる棒で示す」。U は「何段階ある手続きの何段目かを示す」（買い物の手続きの例） — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Progress-Bar)、[U69](https://www.uxdesigninstitute.com/blog/ui-glossary/#69_Progress_Bar)
- **Modal**: U では部品の名前（＝メッセージボックス）。N では「後ろの画面を触れなくする」という性質で、ダイアログや重ね表示が modal か nonmodal かを言う — [U59](https://www.uxdesigninstitute.com/blog/ui-glossary/#59_Modal)、[N](https://www.nngroup.com/articles/ui-elements-glossary/#Dialog)
- **Container**: N は「関係する部品をまとめる囲み（線・影・余白で区切る）」。U は「画面の大きさに合わせて中身の横幅を収める入れ物」 — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Container)、[U20](https://www.uxdesigninstitute.com/blog/ui-glossary/#20_Containers)
- **Icon**: N は「多くは文字と組み合わせるべき」。U は「文字を使わずに内容を伝えたり操作を促したりする」 — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Icon)、[U45](https://www.uxdesigninstitute.com/blog/ui-glossary/#45_Icon)
- **Input Control**: N は情報を入れる部品だけ（ボタンは Control）。U はボタンまで含む操作部品全般 — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Input-Control)、[U47](https://www.uxdesigninstitute.com/blog/ui-glossary/#47_Input_control)

**片方にしか無いもの ✅**
- **NN/g だけ**: Overlay・Popup（Popover）・Lightbox・Dialog・Bottom Sheet・Side Sheet・Popup Tip（重ね表示の仲間）、Snackbar（Toast）・Spinner・Skeleton Screen・Badge・Progress Indicator（状態の表示）、Picker・Combo Box・Calendar Picker・Wheel Picker・Range Control・Knob・2D-Matrix・Segmented Button・State-Switch Control・Split Button（入力・操作）、Menu の分類（Menu Bar・Expandable・Dropdown Menu・Megamenu・Pie・Drawer・Contextual・Submenu・Navigation Menu）、Navigation Bar・Ribbon・Link・Anchor Link・Back-to-Top・FAB・Scrollbar・Control — [N](https://www.nngroup.com/articles/ui-elements-glossary/)
- **UXDI だけ**: 形の名前で呼ぶメニュー（Hamburger・Kebab・Meatball・Döner・Bento）、CTA・Primary／Secondary button・Plus button・Share button・Search field・Form・Form field states・Sidebar・Pagination・Tag・Feed・Comment boxes・Notification・Loader、文字10語、色・ブランド、グリッドと余白、原則（Alignment・Hierarchy・Chunking・Gestalt・Scanning patterns・Thumb reachability）、動き（Animation・Easing）、作業の進め方・役割・道具 — [U](https://www.uxdesigninstitute.com/blog/ui-glossary/)
- **どちらにも見出しが無い**: 指の操作（スワイプ・ピンチ・長押し・引っ張って更新）、空の状態（Empty state）、チップ、バナー、データの表、コマンドパレット、チャットの吹き出し、ダークモード、触覚の反応。操作は定義の中に少し出るだけ（乗せる＝hover はツールチップと入力欄の状態、右クリックは Contextual Menu、ドラッグはスライダー・スクロールバー・2D-Matrix、横スクロールはカルーセル、「i」「?」を押すのは Popup Tip） — [N](https://www.nngroup.com/articles/ui-elements-glossary/)、[U](https://www.uxdesigninstitute.com/blog/ui-glossary/)

### Inferences
- 部品の名前を「正しく」言いたいときは NN/g を先に、文字・色・余白など見た目の決まりの言葉は UXDI で補う、という使い分けがよい（判断）。
- UXDI の Tab bar と Progress bar の意味は、iPhone アプリを作る人の日常の言い方に近い。うちのノート（カタログ・レポート）の「タブバー」も UXDI の意味（画面下の帯）で使っているので、NN/g の記事を引くときだけ「NN/g の Tab Bar ＝内容を切り替えるタブ」と読み替える（判断）。
- 2つとも指の操作と「空の状態」を扱っていないので、その部分は既存の gestures 系ノートやカタログ 2-22 に任せる（判断）。

### Gaps
- NN/g の各項目の「Related article」（詳しい指針の記事。約40本）は読んでいない。必要になった用語だけ後で読むとよい。
- NN/g のページに更新日の表示は見つからなかった（2025-02-28 だけ）。
- UXDI の内容は 2022 年の文が中心（ワイヤーフレームの項に「2022年のおすすめ道具」とある）。メタ情報の更新日 2026-09-30 で何が変わったかは分からない。

---

## 2. 用語集本体（重複をまとめ、カテゴリ別に。英語名・やさしい説明・出典・既存ノート・3アプリの使いどころ）

### Takeaway
2つを合わせると重なりを除いて約 140 語。部品・入力、ナビゲーション、メニュー、重ねて出すもの、レイアウト、見た目の原則、フィードバック・状態、動き、文字、色、そのほか（進め方・道具）の 11 グループに分けた。両方にある言葉（Accordion、Card、Checkbox、Toggle、Tooltip など約20語）は1行にまとめ、意味がずれるものは行の中に「意味が2つある」と書いた。

### Cited Findings

#### 2-1. 部品・入力（ボタン・選ぶ・打つ）

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Control | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Control) | 押す・選ぶ・打つなど、人が操作できる部品すべての呼び名。ボタンも入力欄もメニューも入る。 | 🆕 | | | |
| Input Control | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Input-Control)・[U47](https://www.uxdesigninstitute.com/blog/ui-glossary/#47_Input_control) | 情報を入れる部品の総称（入力欄・チェックボックス・スライダー・トグル・ピッカーなど）。NN/g は「入れる」ものだけ、UXDI はボタンまで含めて広く使う。 | 🆕 | | 注文・設定の入力部品を選ぶときの総称 | |
| Button | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Button)・[U11](https://www.uxdesigninstitute.com/blog/ui-glossary/#11_Button) | 押すと何かが実行される部品。ラベルで「押すと何が起きるか」を伝える。本物のボタンに似せることが多い。 | 🆕（語は多く出るが定義なし） | 黒い太字で「送る」「保存」と動作を言い切る | 「決済」「取消」など動作の名前に | 「答え合わせ」「次へ」 |
| Call-to-action（CTA） | [U12](https://www.uxdesigninstitute.com/blog/ui-glossary/#12_Call-to-actionCTA) | 一番してほしい行動（登録・予約など）へ誘うボタン。申し込みや購入につなげる目的のもの。 | 🆕 | 空の状態の「最初の1枚を追加」 | | 「今日の復習を始める」 |
| Primary / Secondary button | [U67](https://www.uxdesigninstitute.com/blog/ui-glossary/#67_Primary_button_and_secondary_button) | ボタンが複数あるとき、一番大事なもの（主）を目立たせ、次に大事なもの（副）は控えめにして主とぶつけない。 | 🆕 | 確認画面は主1つ・副1つ | 「決済する」が主、「キャンセル」が副 | 「答え合わせ」が主、「スキップ」が副 |
| Floating Button（Floating Action Button, FAB） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Floating-Button) | 内容の上に浮かび、スクロールしても残るボタン。その画面で一番よく使う大事な操作を置く。スマホでよく使う。 | → カタログ 1-16、レポート（写真の上に常に浮くのは ✕ の判断） | 右下の黒い＋がこれ。写真を全画面で見る間は出さない | （Web はヘッダーの主ボタンで足りる：カタログの判断） | |
| Plus button | [U66](https://www.uxdesigninstitute.com/blog/ui-glossary/#66_Plus_button) | ＋の形のボタン。「新しく足せる」ことを示す。押すとモーダルで作る画面が開くこともある。 | → カタログ 1-16、レポート | 黒い＋＝思い出・予定などの追加 | 取引メモの追加 | 単語帳に追加 |
| Back-to-Top Button | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Back-to-Top) | 長いページの一番上へ一気に戻すボタン。多くは右下に浮かぶ形で、長いスマホのページで役立つ。 | 🆕 | 長い思い出の一覧。先に iPhone の「今いるタブをもう一度押すと先頭へ」を用意 | 長い取引履歴 | |
| Share button | [U76](https://www.uxdesigninstitute.com/blog/ui-glossary/#76_Share_button) | ページや物を外の SNS などへ送るボタン。iPhone では「四角から矢印が出る」形。 | △ レポート（SNS 共有・シート） | 写真を外へ共有 | チャート画像の書き出し | |
| Segmented Button（Segmented Control） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Segmented-Button) | 横一列につながったボタンの組。同じデータの見え方を切り替えたり絞り込んだりする。 | → カタログ 2-1、レポート | 「すべて／写真／動画」 | 期間「1日／1週／1月」 | 「タイ文字／発音記号」 |
| State-Switch Control | [N](https://www.nngroup.com/articles/ui-elements-glossary/#State-Switch-Control) | 2つの状態（オン／オフ、消音／音あり）を行き来させる部品の総称。トグルもその一つだが、ミュートボタンのようにボタンの形のものもある（関連記事の題は「悪名高いミュートボタン」）。 | 🆕 | 動画の消音ボタン | アラートの一時停止 | 音声の消音 |
| Toggle（Toggle Switch, Switch） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Toggle)・[U86](https://www.uxdesigninstitute.com/blog/ui-glossary/#86_Toggle) | 電気のスイッチのようにオンとオフを切り替える部品。今どちらかを色とラベルではっきり示す（NN/g）。 | △ カタログ 2-25（a11y の注意だけ） | 通知のオン／オフ | アラートのオン／オフ | ローマ字表記を出す／出さない |
| Checkbox | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Checkbox)・[U15](https://www.uxdesigninstitute.com/blog/ui-glossary/#15_Checkboxes) | □に✓を付け外しする部品。1つなら「はい／いいえ」、並んでいれば好きなだけ選べる（ほかの選択に影響しない）。 | 🆕 | やりたいことリストの「済み」 | 表で複数行を選んでまとめて操作 | 覚えた単語をまとめて選ぶ |
| Radio Button | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Radio-Button)・[U72](https://www.uxdesigninstitute.com/blog/ui-glossary/#72_Radio_buttons) | ○の並びから1つだけ選ぶ部品。1つ選ぶと前の選択は外れる。複数選べるチェックボックスと取り違えやすい。 | 🆕 | | 注文の種類（成行／指値） | 4択問題の答え |
| Picker | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Picker) | 選択肢から値を1つ選ぶ部品の総称。ドロップダウン、ラジオボタン、回すドラム、カレンダー、色選びなど種類が多い。 | → カタログ 2-18・1-14 | | | |
| Dropdown List | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Dropdown-List)・[U30](https://www.uxdesigninstitute.com/blog/ui-glossary/#30_Dropdowndropdown_lists) | ふだんは閉じていて、矢印を押すと選択肢が開き、1つ選ぶと閉じる。場所を取らない（UXDI は「ラジオボタンの省スペース版」と説明）。 | → カタログ 1-14（Select・プルダウン） | （iPhone ではメニューかシートで） | 口座・表示単位の選択 | 表記（ローマ字・カナ）の切り替え |
| Listbox | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Listbox)・[U52](https://www.uxdesigninstitute.com/blog/ui-glossary/#52_List_boxes) | 枠の中に選択肢を縦に並べ、スクロールして選ぶ部品。1つ選ぶ型と複数選ぶ型がある。 | 🆕 | | 表に出す列を選ぶ（複数） | |
| Combo Box | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Combo-Box) | 入力欄とドロップダウンを合わせたもの。一覧から選んでも、自分で打ち込んでもよい。 | → カタログ 1-14 | | 通貨ペアを打って絞り込む | 単語検索の候補 |
| Textbox（Text Field, Input Field） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Textbox)・[U48](https://www.uxdesigninstitute.com/blog/ui-glossary/#48_Input_field)・[U83](https://www.uxdesigninstitute.com/blog/ui-glossary/#83_Text_fields) | 文字を打ち込む四角い欄。フォームの基本部品で、1行用と複数行用がある（UXDI は「入力欄」と「テキスト欄」を別項目にしているが中身はほぼ同じ）。 | 🆕 | トークの入力欄、コメント欄 | 価格・ロット数の入力 | 書き取りの答え |
| Search field | [U75](https://www.uxdesigninstitute.com/blog/ui-glossary/#75_Search_field) | 言葉を打って探す1行の欄。虫めがねの絵と検索ボタンが付くことが多い。 | → カタログ 2-3 | 思い出・トークの検索 | 取引・メモの検索 | 単語の検索 |
| Form | [U37](https://www.uxdesigninstitute.com/blog/ui-glossary/#37_Form) | 情報を書いて送るための入力欄の集まり（送り先の住所など）。自動入力で手間が減っている。 | 🆕 | 予定・旅行の登録 | 取引の記録 | |
| Date Picker（Date or time picker） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Date-Picker)・[U23](https://www.uxdesigninstitute.com/blog/ui-glossary/#23_Date_or_time_picker) | 日付（と時刻）を選ぶ部品の総称。打ち込める型もある。カレンダー型と回すドラム型がその種類。 | → カタログ 2-18 | 予定・思い出の日付 | 分析する期間の指定 | |
| Calendar Picker | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Calendar-Picker) | 月のカレンダーを出して日を選ぶ日付入力。 | → カタログ 2-18 | 予定の日付（ドラム型より使いやすい：NN/g） | 期間の始まりと終わり | |
| Wheel Picker／Wheel-Style Date Picker | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Wheel-Picker)・[N](https://www.nngroup.com/articles/ui-elements-glossary/#Wheel-Style-Date-Picker) | iPhone 特有の、回るドラムを指で回して選ぶ形。日付版は日・月・年が別のドラム。遠い日付まで何度も回すので、カレンダー型より使いにくいと NN/g は書く。 | → カタログ 2-18（Wheels） | 時刻だけ選ぶとき | | |
| Range Control（Continuous Control） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Range-Control) | 決まった範囲の中の、ほぼどんな値でも選べる部品の総称。スライダーとつまみ（ノブ）がその例。 | 🆕 | | 価格帯・期間の範囲で絞り込む | |
| Slider（Slider controls） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Slider)・[U79](https://www.uxdesigninstitute.com/blog/ui-glossary/#79_Slider_controls) | 線の上のつまみを動かして値を変える部品。音量や明るさのように「正確な数字が分かりにくい」ものに向く（NN/g）。 | 🆕 | 動画の再生位置 | 正確な値が要る所は数字の入力を並べる | 音声の再生速度 |
| Knob（Virtual Knob） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Knob) | 円（の一部）に沿って回して値を選ぶ部品。オーディオ機器の音量つまみが元。 | 🆕 | | | |
| 2D-Matrix Input Control | [N](https://www.nngroup.com/articles/ui-elements-glossary/#2D-Matrix) | 互いに関係する2つの値を、曲線の上の点をドラッグして同時に変える専門的な部品（写真編集の明るさの曲線など）。 | 🆕 | | | |
| Input Stepper（Stepper） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Input-Stepper)・[U80](https://www.uxdesigninstitute.com/blog/ui-glossary/#80_Stepper) | ＋と−のボタンで、数を決まった刻みで増やしたり減らしたりする部品。数を直接打てる欄が付くものもある。 | → カタログ 2-8 | | ロット数を刻みで増減（直接入力も） | 1日に覚える新しい単語の数 |
| Icon | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Icon)・[U45](https://www.uxdesigninstitute.com/blog/ui-glossary/#45_Icon) | 物・操作・考えを表す小さな絵（ゴミ箱＝削除、ペン＝編集）。NN/g は「多くは文字と一緒に」、UXDI は「文字なしで伝える」と書き、ここが逆。 | 🆕（定義なし） | タブは絵＋文字のまま | ツールバーの絵にはツールチップ | 音声を流す絵 |

#### 2-2. ナビゲーション（移動・今いる場所）

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Navigation Menu | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Navigation-Menu) | 移動先を並べたメニュー。いつも見えている型（ナビゲーションバー）と、開いて使う型がある。 | 🆕 | | | |
| Navigation Bar | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Navigation-Bar) | 移動先の分類を横か縦に並べ、いつも見せておく帯。スマホでも PC でも一番よくあるナビ。※同じ名前を iOS は「画面上のタイトルと戻るの帯」、Material 3 は「画面下のタブの帯」に使う（カタログ 1-3・1-4 の記載による ❓） | △ カタログ 1-3・1-4（別の意味で） | 相談では「上の帯」「下のタブ」と場所で言う | | |
| Tab Bar（Tabs） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Tab-Bar)・[U82](https://www.uxdesigninstitute.com/blog/ui-glossary/#82_Tab_bar) | **意味が2つある**。NN/g: 見出し（タブ）を押して、内容の面を1つずつ切り替える部品（スマホでは内容がタブの上に出る）。UXDI: スマホアプリの一番下で、アイコンを押して主な場所を行き来する帯。 | → カタログ 1-4・レポート（UXDI の意味）。NN/g の意味はカタログ 1-3 の「上部タブ」（→ NC 1-8 の参照） | 浮いたカプセルのタブ＝UXDI の意味 | 画面の中の「ポジション／注文／履歴」＝NN/g の意味 | 画面下のタブ（UXDI の意味） |
| Ribbon | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Ribbon) | 道具をタブごとにまとめた帯（オフィスソフトの「ホーム」「挿入」など）。主にアプリ向けで、Web での相当品はタブバーと NN/g は書く。 | 🆕 | | デスクトップ版で機能が増えたときの候補 | |
| Breadcrumbs | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Breadcrumbs)・[U9](https://www.uxdesigninstitute.com/blog/ui-glossary/#9_Breadcrumb) | 「ホーム > 分類 > 今のページ」と、今いる場所までの道筋を並べたリンク。パソコンのフォルダの道筋に似ている。 | △ カタログ 1-3（→ NC 1-6 の参照だけ） | | Web ツールの「分析 > 月ごと > 11月」 | |
| Sidebar | [U77](https://www.uxdesigninstitute.com/blog/ui-glossary/#77_Sidebar) | 画面の横に出る（または隠せる）、移動先や内容のメニュー。 | → カタログ 1-2 | PC で見るときだけ | Web・デスクトップの主なナビ | |
| Pagination | [U65](https://www.uxdesigninstitute.com/blog/ui-glossary/#65_Pagination) | 内容をページに分けて「1 2 3 次へ」で行き来させる仕組み。今どこを見ているかも分かる。 | → カタログ 2-10 | （日付の流れは続けてスクロール） | 取引履歴の表 | |
| Link（Hyperlink） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Link) | 押すと同じページの別の場所・別のページ・別のサイトへ飛ぶもの。色と下線などで押せると分かるようにする。 | 🆕 | | 取引から詳しい画面へ | 解説から関係する単語へ |
| Anchor Link（In-Page Link, Jump Link） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Anchor) | 同じページの中の別の場所へ飛ぶリンク。ページの中の目次によく使う。 | 🆕 | | 長い分析レポートの目次 | 長い文法解説の目次 |
| Tag | [U81](https://www.uxdesigninstitute.com/blog/ui-glossary/#81_Tag) | 内容に付けるキーワードの札。同じ札のものをまとめて探せる。 | △ カタログ 2-2（チップ）、レポート（文字を打つ整理は避ける判断） | 付けるなら「選ぶだけ」の札に | 取引に戦略の札 | 単語のジャンル |
| Navigational components | [U61](https://www.uxdesigninstitute.com/blog/ui-glossary/#61_Navigational_components) | 今どこにいるかを知らせ、次の場所へ行かせる部品の分類名（パンくず・検索欄・ページ送り・タグ・アイコン。UXDI はスライダーも入れている）。 | 🆕 | | | |

#### 2-3. メニュー

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Menu | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Menu) | 操作や移動先の選択肢の集まり。いつも見えている型（メニューバー）と、開いて使う型がある。 | → カタログ 1-14 | | | |
| Menu Bar | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Menu-Bar) | 選択肢をいつも横か縦に並べて見せるメニュー。ツールバーやナビゲーションバーもこの仲間。 | △ カタログ（ツールバーの話だけ） | | デスクトップ版の上のメニュー | |
| Expandable Menu | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Expandable-Menu) | 取っ手（アイコンや文字）を押すと選択肢が開くメニューの総称。開き方でドロップダウン・メガ・パイ・ドロワーに分かれる。 | 🆕 | | | |
| Dropdown Menu（Pulldown Menu, Linear Menu） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Dropdown-Menu) | 取っ手のすぐ下に、選択肢が縦一列に出るメニュー。 | → カタログ 1-14 | | 表の行の操作 | |
| Dropdown button | [U31](https://www.uxdesigninstitute.com/blog/ui-glossary/#31_Dropdown_buttons) | 押すと一覧が開く、ドロップダウンの「押す所」。 | → カタログ 1-14（HIG のプルダウンボタン） | | | |
| Megamenu（Rectangular Menu, Square Menu） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Megamenu) | 取っ手の下に大きな四角い面で選択肢を広げるメニュー。主に大きなサイトのナビ用。 | △ カタログ 1-3（例と a11y だけ） | | | |
| Pie Menu（Radial Menu） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Pie-Menu) | 取っ手を中心に、選択肢を円く並べるメニュー。どれも同じ距離で届くが、1980年代の終わりからあるのに広まっていない。 | 🆕 | | | |
| Drawer Menu | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Drawer-Menu) | 画面の左右から引き出すシートに入ったメニュー。スマホアプリのナビで人気。 | → カタログ 1-11、レポート（✕ の判断） | 使わない（隠す理由がない：レポート） | スマホで見るときだけ | |
| Hamburger menu | [U43](https://www.uxdesigninstitute.com/blog/ui-glossary/#43_Hamburger_menu) | 同じ長さの三本線のボタン。押すと引き出しのように移動先の一覧が開く。たいてい画面の上の角。 | → カタログ 3-4、レポート | 使わない | スマホで見るときだけ | 使わない |
| Contextual Menu | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Contextual-Menu) | 必要なときだけ出る、その物に関係する少しの操作のメニュー。マウスなら右クリックで出すことが多い。 | → カタログ 2-13、レポート | 長押しは選択に使っているので重ねない（レポート） | 表の行を右クリック | 単語を長押しで「単語帳に追加」 |
| Submenu | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Submenu) | メニューの項目に乗せる・押すと出る、もう一段下のメニュー。選択肢が多くても最初のメニューを短くできる。 | △ カタログ 1-3（a11y だけ） | | デスクトップ版のメニュー | |
| Split Button | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Split-Button) | ボタンとメニューの合体。文字の側を押すといつもの動作、矢印の側を押すとほかの動作の一覧。 | 🆕 | | 「書き出す ▾（CSV／画像）」 | |
| Kebab menu（⋮） | [U50](https://www.uxdesigninstitute.com/blog/ui-glossary/#50_Kebab_menu) | 縦に3つ並んだ点。押すとまとめた選択肢が出る。 | 🆕（記号 ⋮ だけ出る） | | 表の行の右端 | |
| Meatball menu（⋯） | [U57](https://www.uxdesigninstitute.com/blog/ui-glossary/#57_Meatball_menu) | 横に3つ並んだ点。押すと選択肢が出る（ケバブの横向き）。 | 🆕（記号 ⋯ だけ出る） | カードの「⋯」で編集・削除 | 行の「⋯」 | 単語カードの「⋯」 |
| Döner menu icon | [U28](https://www.uxdesigninstitute.com/blog/ui-glossary/#28_Doner_menu_icon) | ハンバーガーに似た三本線だが、下へ行くほど線が短くなる形。 | 🆕 | | | |
| Bento menu | [U8](https://www.uxdesigninstitute.com/blog/ui-glossary/#8_Bento_menu) | 仕切りのある弁当箱にちなむ、項目を格子に並べたメニュー。たくさんの項目を一度に見渡せる。※カタログの「Bento Grid」は画面の並べ方で、別のもの | 🆕 | | Web ツールどうしの切り替え（判断） | |

#### 2-4. 重ねて出すもの（オーバーレイの仲間）

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Overlay | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Overlay) | 今のページの上に重ねて出す表示の総称。全面でも一部でもよく、一部なら背景を暗くすることが多い。全面だと普通のページと見分けにくく、迷わせることがある。 | 🆕 | 写真の上に重ねるものは最小限に | | |
| Popup（Popover） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Popup) | 画面全体を覆わない重ね表示。Apple は「popover」と呼ぶ。 | → カタログ 1-14、レポート | iPhone では使わない（レポート） | 数字の詳しい中身・絞り込み | |
| Lightbox | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Lightbox) | 画面全体を覆わない重ね表示。写真や動画を見せるものを指すことが多い。※レポートは「黒い全画面の写真表示」をライトボックスと呼んでいて、NN/g の定義（全面ではない）とずれる | △ レポート（意味が違う） | 全画面の写真表示は「フォトビューア」と呼ぶと誤解がない（判断） | | |
| Dialog | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Dialog) | 大事な知らせ・入力・決定のために、作業を止めて前に出る小さな窓（削除の確認、エラーなど）。後ろを触れなくする modal と、触れる nonmodal がある。 | → カタログ 1-10 | 完全に消すときの確認だけ | 決済・削除の確認 | レッスン途中でやめるときの確認 |
| Message box／Modal | [U58](https://www.uxdesigninstitute.com/blog/ui-glossary/#58_Message_box)・[U59](https://www.uxdesigninstitute.com/blog/ui-glossary/#59_Modal) | 小さな窓が出て情報を伝え、次へ進む前に操作を求めるもの（アプリを消すときの確認など）。UXDI は「モーダル＝メッセージボックス」とする（NN/g の Dialog とほぼ同じ）。 | → カタログ 1-10 | （Dialog と同じ） | （Dialog と同じ） | （Dialog と同じ） |
| Bottom Sheet | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Bottom-Sheet) | スマホの画面の下の端にくっついて出る重ね表示。詳しい情報や操作を出す。 | → カタログ 1-12 | 共有・絞り込み・＋で何を作るか選ぶ | スマホで見るときの注文入力 | 単語の詳しい説明 |
| Side Sheet（Drawer, Flyout） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Side-Sheet) | 左右の端から滑り出て、画面の大きな部分を覆う重ね表示。ナビ・操作・内容のどれでも入れられ、modal にもできる。 | → カタログ 1-11 | | 取引の詳しい中身を右から | |
| Tooltip | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Tooltip)・[U85](https://www.uxdesigninstitute.com/blog/ui-glossary/#85_Tooltip) | マウスを乗せる（またはキーボードで選ぶ）と出る、短い説明の小さな吹き出し。 | → カタログ 2-7 | （タッチでは出ないので使わない） | アイコン・指標の名前の説明 | |
| Popup Tip | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Popup-Tip) | タッチ画面で「i」や「?」を押すと出る短い説明。乗せる操作ができない画面での、ツールチップの代わり。 | 🆕 | 設定の項目の補足 | スマホで見るときの指標の説明 | 文法用語の「?」 |

#### 2-5. レイアウト・入れ物・並べ方

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Container | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Container)・[U20](https://www.uxdesigninstitute.com/blog/ui-glossary/#20_Containers) | **意味が2つある**。NN/g: 関係する部品をまとめて入れる囲み（線・影・余白で区切る）。UXDI: 画面の大きさに合わせて中身の横幅を収める入れ物。 | 🆕（レポートの「container transform」は動きの名前で別物） | | | |
| Card | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Card)・[U13](https://www.uxdesigninstitute.com/blog/ui-glossary/#13_Card) | トランプくらいの大きさの、ひとまとまりの短い情報を入れる箱。画像・文字・ボタンを入れられる。 | → カタログ 1-5 | 白い角丸カード | 指標のまとめカード | 単語カード |
| Accordion | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Accordion)・[U2](https://www.uxdesigninstitute.com/blog/ui-glossary/#2_Accordion) | 見出しを押すとその場で開いて、隠れた内容が出る。長いページを短くでき、スマホで特に便利。見出しに矢印か＋が付く。 | → カタログ 1-13 | 旅行の日ごとの予定 | 設定の細かい項目 | 解説の「くわしく」 |
| Carousel（Image carousel） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Carousel)・[U14](https://www.uxdesigninstitute.com/blog/ui-glossary/#14_Carouselimage_carousel) | 項目（多くは画像）を横に送って見せる帯。矢印・ボタン・横スクロールで送るか、自動で回る。狭い場所に多くを入れられる。 | → カタログ 2-9、レポート | 思い出を流す帯（止められるように：レポート） | | 例文の切り替え |
| Feed | [U33](https://www.uxdesigninstitute.com/blog/ui-glossary/#33_Feed) | 投稿などの流れを、新しい順・人気順・仕組みが決める順に並べたもの。 | → カタログ 2-17 | ホームの新着。終わりの無い流れは避ける（レポート） | ニュース・経済指標の流れ | |
| Comment boxes | [U19](https://www.uxdesigninstitute.com/blog/ui-glossary/#19_Comment_boxes) | 利用者のコメントや感想を、新しい順や人気順に並べて見せる欄。 | △ カタログ 2-20（チャット） | 写真へのコメント | | |
| Scrollbar | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Scrollbar) | ページや箱のどこが見えているかを示し、動かすこともできる棒。つまみをドラッグ、溝を押して飛ぶ、端の矢印で少しずつ。最近は必要なときだけ出る。 | △ レポート（日付スクロールバーだけ） | 日付スクロールバー（つまみで年月へ） | 広い表の横スクロール | |
| Grids | [U41](https://www.uxdesigninstitute.com/blog/ui-glossary/#41_Grids) | 画面に縦の列の補助線を引き、部品をどこに置くか決めるもの。目安は PC 12列・タブレット 8列・スマホ 4列・腕時計 2列（UXDI）。 | △ カタログ 1-6 は「項目を並べるグリッド」で別の意味。列の決まりとしては 🆕 | スマホ4列を基準に | 12列で指標を並べる | |
| Gutters | [U42](https://www.uxdesigninstitute.com/blog/ui-glossary/#42_Gutters) | 列と列の間のすき間。部品どうしがぶつからないようにする。 | 🆕 | カードとカードの間 | 指標カードの間 | |
| Margin | [U55](https://www.uxdesigninstitute.com/blog/ui-glossary/#55_Margin) | グリッドの左右の外側、つまり画面の端のすき間（UXDI の説明）。 | 🆕（言葉として） | 画面の左右の余白 | | |
| Padding | [U64](https://www.uxdesigninstitute.com/blog/ui-glossary/#64_Padding) | 列や箱の内側のすき間。広いとゆったり高級に見えるが、入る量は減る。 | 🆕 | カードの内側の余白 | 表のマスの内側（詰める・広げるの切り替え） | |
| Breakpoints | [U10](https://www.uxdesigninstitute.com/blog/ui-glossary/#10_Breakpoints) | 画面の幅がどこを超えたら並べ方を変えるか、という区切りの幅。 | △ レポート（600〜1199px の幅の話） | 幅が広いとタブを横の帯に | 幅で列の数を変える | |
| Responsive design | [U73](https://www.uxdesigninstitute.com/blog/ui-glossary/#73_Responsive_design) | PC・タブレット・スマホのどの大きさでも正しく見えるように作ること。 | △（言及だけ） | | Web とデスクトップの両方 | |

#### 2-6. 見た目の原則・人の見方・操作のしやすさ

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Alignment | [U4](https://www.uxdesigninstitute.com/blog/ui-glossary/#4_Alignment) | 部品の端や中心をそろえて、整った読みやすい形にし、目の流れを作る原則。 | 🆕 | カードと文字の左端をそろえる | 数字は右そろえ（判断） | |
| Hierarchy | [U44](https://www.uxdesigninstitute.com/blog/ui-glossary/#44_Hierarchy) | 大事さに合わせて強弱をつけ、何から見ればよいかを導く原則。 | 🆕（カタログの「階層」は画面の深さの意味） | 太い黒ゴシックで見出しを強く | 損益など一番大事な数字を大きく | タイ文字を一番大きく |
| Chunking | [U16](https://www.uxdesigninstitute.com/blog/ui-glossary/#16_Chunking) | 大きな情報を小さなまとまりに分けて分かりやすくすること。同じ場所にまとめたものは関係があると受け取られる。 | 🆕 | 日ごとにまとめる | 指標をまとまりごとに | レッスンを小分けに |
| Gestalt Principles | [U40](https://www.uxdesigninstitute.com/blog/ui-glossary/#40_Gestalt_Principles) | 人の目がまとまりをどう見つけるかの法則。近い（Proximity）・似ている（Similarity）・線に並ぶ（Continuity）ものは仲間に見える、欠けた形も補って見る（Closure）など。 | 🆕 | 同じ日の写真を近づける | 関係する数字を近づける | |
| Scanning patterns（F pattern, Z pattern） | [U74](https://www.uxdesigninstitute.com/blog/ui-glossary/#74_Scanning_patterns) | 人は画面を読むより「ざっと見る」。目の動きには F の形と Z の形がある（UXDI は NN/g の視線の研究を引く）。 | 🆕 | | 大事な数字を左上に | |
| Thumb reachability | [U84](https://www.uxdesigninstitute.com/blog/ui-glossary/#84_Thumb_reachability) | スマホは親指で操作するので、届きやすい所に操作を置くという考え。UXDI は「左上は届きにくく左下は楽、右下と真ん中はまあまあ」と書く（利き手で変わるはずで、確かめていない ❓） | △ カタログ 1-16（親指の範囲の注意だけ） | 主な操作は画面の下（タブ・＋） | スマホで見るときの注文ボタン | 答えのボタンを下に |

#### 2-7. フィードバック・状態（待つ・知らせる）

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Informational components | [U46](https://www.uxdesigninstitute.com/blog/ui-glossary/#46_Informational_components) | 今何が起きているかを知らせる部品の分類名（ツールチップ・アイコン・進み具合・通知・メッセージボックス・モーダル）。 | 🆕 | | | |
| Progress Indicator | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Progress-Indicator) | 処理（ダウンロード・読み込みなど）がどこまで進んだかを見せる部品の総称。待ち時間と状態の不安を減らす。棒とスピナーが代表。 | → カタログ 2-27 | | | |
| Progress Bar | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Progress-Bar)・[U69](https://www.uxdesigninstitute.com/blog/ui-glossary/#69_Progress_Bar) | **意味が2つある**。NN/g: 横の棒が左から埋まり、何％進んだかを示す。10秒以上かかる処理に勧める。UXDI: 何段階ある手続きの何段目かを示すもの（＝カタログの「ステッパー（段階表示）」）。 | → カタログ 2-27（NN/g の意味）・2-8（UXDI の意味） | 写真の投稿（何枚中何枚） | 長い取り込み・計算 | レッスンの何問目か |
| Loader（Loading bar） | [U53](https://www.uxdesigninstitute.com/blog/ui-glossary/#53_Loader_or_loading_bar) | 待つ間に出すいろいろな表示。読み込みの棒は、あとどれくらいかかるかを知らせる。 | → カタログ 2-27 | | | |
| Spinner（Wait Animation, Loading Spinner, Activity Indicator） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Spinner) | 回る円などで「処理中」とだけ示す表示。あとどれくらいかは分からないので、3秒未満の短い処理だけに使う（NN/g）。 | → カタログ 2-27 | 3秒未満の待ちだけ | 短いデータ取得 | 音声の読み込み |
| Skeleton Screen | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Skeleton-Screen) | ページ全体の読み込み中に、骨組みだけの仮の形を見せる表示。NN/g は「ページ全体の読み込み専用」とする。 | → レポート（読み込み中の仮の表示）、カタログ（→ GL 5） | 一覧は単色の下地で（レポート） | 表とチャートの読み込み | |
| Snackbar（Toast） | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Snackbar) | 処理の結果を知らせ、何もしなくても少しで消える小さなお知らせ（後ろも触れる）。「元に戻す」ボタンを付けることもある。 | → カタログ 2-5、レポート | 「ゴミ箱に入れました［元に戻す］」 | 保存の完了（大事な知らせには使わない：カタログ） | 「今日の復習が終わりました」 |
| Notification | [U62](https://www.uxdesigninstitute.com/blog/ui-glossary/#62_Notification) | 新しいメッセージ・作業の完了・エラーなど、「見るべきものがある」と知らせるもの。点・旗・！など形はいろいろ。 | △ カタログ 2-26、レポート（思い出のプッシュ通知は ✕ の判断） | 控えめに（レポート） | 価格のアラート | 復習の時間のお知らせ |
| Badge | [N](https://www.nngroup.com/articles/ui-elements-glossary/#Badge) | アイコンの上に付く点（お知らせ）や数字（件数）。そこに目を向けさせる。 | → カタログ 2-26、レポート | 数字のバッジは使わない（レポート） | 見ていないアラートの数 | 復習の残り数（カタログ） |
| Form field states | [U38](https://www.uxdesigninstitute.com/blog/ui-glossary/#38_Form_field_states) | 入力欄の見た目を状態で変えること。触る前（Pristine）、乗せたとき（On hover。タッチ画面には無い）、選んで打っているとき（Selected/focused）、使えないとき（Disabled）、その場で正誤を出す（Inline validation：緑の✓・赤の×）。 | 🆕 | 送れないときは使えない見た目＋理由 | 範囲外の価格をその場で赤く | 書き取りの正誤を✓と×で |

#### 2-8. 動き

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Animation | [U5](https://www.uxdesigninstitute.com/blog/ui-glossary/#5_Animation) | 部品に動きを付けて、やり取りを分かりやすく、楽しくすること（進み具合の段階を見せる、ロゴを動かすなど）。 | → レポート（写真を開く動き） | 写真がそのまま大きくなる動き | 動きは最小限（判断） | 正解のときの小さな動き |
| Easing（ease-in, ease-out） | [U32](https://www.uxdesigninstitute.com/blog/ui-glossary/#32_Easing) | 動き始めと終わりをゆっくりにして、急に動き出したり急に止まったりしないようにすること。 | → レポート（イージングの曲線） | 写真を開く・閉じる | | |

- NN/g には動きの用語は無い。定義の中で「滑り出る（シート）」「回る（スピナー）」「自動で回る（カルーセル）」と動きに触れるだけ ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/)

#### 2-9. 文字（タイポグラフィ）— すべて UXDI だけ

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Type | [U87](https://www.uxdesigninstitute.com/blog/ui-glossary/#87_Type) | 画面の文字や文字組みの一番大まかな呼び名。 | 🆕 | | | |
| Typeface | [U88](https://www.uxdesigninstitute.com/blog/ui-glossary/#88_Typeface) | 文字のデザインの一揃い（書体）。大きさ・太さ・傾き・幅の違いを含む。 | 🆕 | 太い黒ゴシック | | タイ文字が読みやすい書体 |
| Font | [U36](https://www.uxdesigninstitute.com/blog/ui-glossary/#36_Font) | 書体の中の、決まった大きさ・太さ・形の1つ（「Helvetica」が書体、「Helvetica Bold」がフォント）。 | 🆕 | | 数字の幅がそろうフォント（判断） | |
| Typography | [U89](https://www.uxdesigninstitute.com/blog/ui-glossary/#89_Typography) | 文字の並べ方・見せ方の技術全体。読みやすく、見た目もよく。 | 🆕 | | | |
| Line height | [U51](https://www.uxdesigninstitute.com/blog/ui-glossary/#51_Line_height) | 行と行の間の高さ。広すぎるとばらばら、狭すぎると読みにくい。 | 🆕 | | 表は詰める、説明文は広め | タイ文字は上下に記号が付くので広め（判断） |
| Baseline | [U7](https://www.uxdesigninstitute.com/blog/ui-glossary/#7_Baseline) | 文字が乗っている見えない線。文字とほかの部品の位置を合わせる基準。 | 🆕 | アイコンと文字の高さ合わせ | | |
| X-height | [U99](https://www.uxdesigninstitute.com/blog/ui-glossary/#99_X-height) | 小文字の x の高さ。小文字全体の高さの目安で、これが小さい書体は文字を大きめにする。 | 🆕 | | | |
| Ascenders | [U6](https://www.uxdesigninstitute.com/blog/ui-glossary/#6_Ascenders) | x の高さより上に伸びる部分（b・d・h など）。 | 🆕 | | | タイ文字の上の記号が切れないか（判断） |
| Descenders | [U24](https://www.uxdesigninstitute.com/blog/ui-glossary/#24_Descenders) | 文字が乗る線より下に伸びる部分（g・p・y など）。 | 🆕 | | | タイ文字の下の記号が切れないか（判断） |
| Counters | [U21](https://www.uxdesigninstitute.com/blog/ui-glossary/#21_Counters) | 文字の中の、囲まれた（または半分囲まれた）すき間（o や b の中など）。※レポートの「カウンター」は日数を数える表示で別の意味 | 🆕 | | | |

#### 2-10. 色・ブランド — すべて UXDI だけ

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | OM | KR | TS |
|---|---|---|---|---|---|---|
| Colour palette | [U17](https://www.uxdesigninstitute.com/blog/ui-glossary/#17_Colour_palette) | そのデザインで使う少しの色の組み合わせ。ブランドを表し、意味も伝える（赤＝警告・エラー、緑＝成功など）。 | 🆕 | 黒と白が中心、色は少なく | 損益の色と警告の色がぶつからないように決める（判断） | 正解・不正解の色 |
| Colour models | [U18](https://www.uxdesigninstitute.com/blog/ui-glossary/#18_Colour_models) | 色を数字や文字で表す方式。RGB・HSL・HSV（HSB）と、RGB を6桁で書く HEX。 | 🆕 | | | |
| Logo | [U54](https://www.uxdesigninstitute.com/blog/ui-glossary/#54_Logo) | 会社や製品を見分ける印。色・文字・動き・画像と合わせてブランドの一部。 | 🆕 | アプリのアイコン | | |
| Visual design | [U97](https://www.uxdesigninstitute.com/blog/ui-glossary/#97_Visual_design) | 見た目の美しさを考えること。UI デザインと重なるが、1画面ずつよりブランド全体の見た目を考える点で区別されることが多い。 | 🆕 | | | |

#### 2-11. そのほか（考え方・作り方・役割・道具）— すべて UXDI だけ

| 用語（英語・別名） | 出典 | やさしい説明 | 既存 | 使いどころ（判断） |
|---|---|---|---|---|
| User interface（UI） | [U91](https://www.uxdesigninstitute.com/blog/ui-glossary/#91_User_interface) | 人とコンピューターが触れ合う所。入力部品・ナビ部品・情報部品・入れ物の4つでできている。 | 🆕 | 部品を4つの箱に分けて話すと整理しやすい |
| UI elements | [U93](https://www.uxdesigninstitute.com/blog/ui-glossary/#93_UI_elements) | アプリやサイトを作る部品（ボタン・フォーム・メニュー・ドロップダウン・カルーセルなど）の総称。 | 🆕 | |
| User interface design | [U92](https://www.uxdesigninstitute.com/blog/ui-glossary/#92_User_interface_design) | UI を作る仕事。見た目・さわり心地・ふるまいを決める。 | 🆕 | |
| UX | [U94](https://www.uxdesigninstitute.com/blog/ui-glossary/#94_UX) | 「user experience」。使った人がどう感じるか。簡単で楽しいのがよい体験。 | 🆕 | |
| UX design | [U95](https://www.uxdesigninstitute.com/blog/ui-glossary/#95_UX_design) | 利用者の困りごとを理解し、それを解く体験を設計すること。 | 🆕 | |
| Accessible design | [U1](https://www.uxdesigninstitute.com/blog/ui-glossary/#1_Accessible_design) | 色の見え方の違い、目や耳の障害、認知の障害のある人も含め、誰でも使えるように作ること。 | → カタログ（各パターンの「a11y の落とし穴」） | 3つとも。KR は色だけで損益を示さない（判断） |
| Design patterns | [U25](https://www.uxdesigninstitute.com/blog/ui-glossary/#25_Design_patterns) | よくある使いにくさを解く、繰り返し使える型（パンくずなど）。 | → カタログ全体 | |
| Design systems | [U26](https://www.uxdesigninstitute.com/blog/ui-glossary/#26_Design_systems) | デザインの「正解のよりどころ」になる、部品・決まり・指針の集まり。 | △ カタログ（言及） | 各アプリの色・余白・角丸の決まりを1か所に |
| Design thinking | [U27](https://www.uxdesigninstitute.com/blog/ui-glossary/#27_Design_thinking) | 共感 → 問題を決める → アイデア → 試作 → テスト の5段階で難しい問題を解く進め方。 | 🆕 | |
| Critique | [U22](https://www.uxdesigninstitute.com/blog/ui-glossary/#22_Critique) | チームでデザインに前向きな意見を出し合う場。付箋に質問の形で黙って書く型と、話し合う型がある。 | 🆕 | |
| Moodboard | [U60](https://www.uxdesigninstitute.com/blog/ui-glossary/#60_Moodboard) | 画像・文字・素材を集めた貼り合わせ。最初の段階で雰囲気を決めるのに使う。 | 🆕 | OM の見た目の方向を決め直すとき |
| Wireframes | [U98](https://www.uxdesigninstitute.com/blog/ui-glossary/#98_Wireframes) | 色や飾りを抜いた画面の骨組み。置き場所を先に確かめる。 | 🆕 | 新しい画面の相談の最初 |
| Prototype | [U70](https://www.uxdesigninstitute.com/blog/ui-glossary/#70_Prototype) | 完成品がどう見えて動くかの試作品。作り込む前に意見を集める。 | 🆕 | |
| Full-stack designer | [U39](https://www.uxdesigninstitute.com/blog/ui-glossary/#39_Full-stack_designer) | UX・UI・やり取りの設計・画面の実装まで一通りこなすデザイナー。 | 🆕 | |

**道具・サービスの名前（13個）** — UXDI の紹介文の要約。今も提供されているかはこのページでは確かめていない ❓（紹介文は 2022 年の内容）。既存ノートでは Figma の名前が出るだけで、ほかは 🆕。

| 名前 | 出典 | UXDI の説明（要約） |
|---|---|---|
| Adobe XD | [U3](https://www.uxdesigninstitute.com/blog/ui-glossary/#3_Adobe_XD) | Adobe の製品群の一つ。ワイヤーフレーム・試作・動き・UI を作るベクター型の道具 |
| Dribbble | [U29](https://www.uxdesigninstitute.com/blog/ui-glossary/#29_Dribbble) | デザイナーが作品を見せ合う SNS。ひらめき探しや意見をもらう場 |
| Figma | [U34](https://www.uxdesigninstitute.com/blog/ui-glossary/#34_Figma) | ブラウザで使う画面デザインの道具。速い作成・試作・共同作業 |
| Fluid UI | [U35](https://www.uxdesigninstitute.com/blog/ui-glossary/#35_Fluid_UI) | スマホのタッチ画面向けの試作・ワイヤーフレームの道具 |
| InVision Studio | [U49](https://www.uxdesigninstitute.com/blog/ui-glossary/#49_InVision_Studio) | 描く・骨組み・試作・動きまでできる道具 |
| Marvel | [U56](https://www.uxdesigninstitute.com/blog/ui-glossary/#56_Marvel) | 骨組み・試作・開発者への受け渡し。初心者向け |
| Origami Studio | [U63](https://www.uxdesigninstitute.com/blog/ui-glossary/#63_Origami_Studio) | 無料の試作の道具。初心者には勧めない、とある |
| Principle | [U68](https://www.uxdesigninstitute.com/blog/ui-glossary/#68_Principle) | Mac 用の、動きとやり取りを作る道具 |
| ProtoPie | [U71](https://www.uxdesigninstitute.com/blog/ui-glossary/#71_ProtoPie) | 覚えやすい試作の道具 |
| Sketch | [U78](https://www.uxdesigninstitute.com/blog/ui-glossary/#78_Sketch) | 描く・骨組み・試作・受け渡しのベクター型の道具。長く業界の定番 |
| Uizard | [U90](https://www.uxdesigninstitute.com/blog/ui-glossary/#90_Uizard) | デザインの経験が少ない人向けの UI 作成の場 |
| UXPin | [U96](https://www.uxdesigninstitute.com/blog/ui-glossary/#96_UXPin) | コードなしで動く試作まで作れる道具 |
| Zeplin | [U100](https://www.uxdesigninstitute.com/blog/ui-glossary/#100_Zeplin) | デザイナーから開発者へ、寸法・素材・コードの断片を渡すクラウドの道具 |

### Inferences
- この用語集を相談で使うときは「英語名＋どこにある何か」で言うと誤解が少ない。例:「画面下のタブバー（UXDI の意味）」「カードの右上の ⋯（ミートボール）」「下から出るシート（Bottom Sheet）」（判断）。
- OM の見た目の言葉は、この用語集ではこう言える: 太い黒ゴシック＝Typeface／Hierarchy、白い角丸カード＝Card（NN/g の Container の一種）、浮いたカプセルのタブ＝Tab Bar（UXDI の意味）、黒い＋＝Floating Button（FAB）でかつ Plus button（判断）。
- KR は数字が多いので、文字（Font・Line height・Alignment）とレイアウト（Grids・Gutters・Padding）の言葉が一番役に立つ。TS はタイ文字の上下の記号のため、Line height・Ascenders・Descenders を必ず確かめる（判断）。

### Gaps
- 3アプリの使いどころは、各アプリの今の画面を見ずに書いた（カタログとレポートの記述だけが手がかり）。実際の画面と合うかは未確認。
- Stepper について、Material や Web で「段階表示」を stepper と呼ぶという話はカタログの記載（〔一般知識・未確認〕）で、今回は確かめていない ❓。

---

## 3. 既存ノートにまだ無い用語（🆕）

### Takeaway
2つの既存ノート（カタログとレポート）は「画面の型」の名前はよく押さえているが、部品の基本の言葉（Button・Checkbox・Radio・Textbox・Slider・Link・Icon・Overlay など）の定義、文字・色・余白の言葉、作業の進め方の言葉は、ほぼ全部が 🆕 だった。新しく足す価値が高いのは「Overlay（重ね表示の総称）」「Popup Tip」「Form field states」「Split Button」「Range Control」「Hierarchy・Alignment・Chunking」と文字の言葉（判断）。

### Cited Findings
- 調べ方: 各用語の英語名と日本語の言い方（例: checkbox｜チェックボックス）で、`ui_patterns_catalog.md` と `docs/reports/UIの配置と動きのパターン.md` を grep し、出てきた行を見て「説明がある」「名前だけ・別の意味」「無い」を分けた ✅（この調査で実行）。
- **🆕（2つのノートに説明が無い）**:
  - 部品・入力: Control、Input Control、Button（定義）、CTA、Primary / Secondary button、Back-to-Top Button、State-Switch Control、Checkbox、Radio Button、Listbox、Textbox、Form、Range Control、Slider、Knob、2D-Matrix、Icon（定義）
  - ナビゲーション・メニュー: Navigation Menu、Ribbon、Link、Anchor Link、Navigational components、Expandable Menu、Pie Menu、Split Button、Kebab menu、Meatball menu、Döner menu、Bento menu
  - 重ね表示: Overlay、Popup Tip
  - レイアウト・原則: Container、Grids（列の決まり）、Gutters、Margin、Padding、Alignment、Hierarchy（見た目の強弱）、Chunking、Gestalt Principles、Scanning patterns
  - 状態: Informational components、Form field states
  - 文字: Type、Typeface、Font、Typography、Line height、Baseline、X-height、Ascenders、Descenders、Counters
  - 色: Colour palette、Colour models、Logo、Visual design
  - そのほか: UI、UI elements、UI design、UX、UX design、Design thinking、Critique、Moodboard、Wireframes、Prototype、Full-stack designer、道具13個（Figma は名前だけ出る）
- **△（名前だけ、または別の意味でだけ出る）**: Share button、Toggle、Navigation Bar、Breadcrumbs、Tag、Menu Bar、Megamenu、Submenu、Lightbox（意味が違う）、Comment boxes、Scrollbar（日付スクロールバーだけ）、Breakpoints、Responsive design、Thumb reachability、Notification、Design systems。
- **→（すでに説明がある）**: FAB・Plus button（カタログ 1-16）、Segmented（2-1）、Picker・Date／Calendar／Wheel Picker（2-18）、Dropdown List・Combo Box・Dropdown Menu・Dropdown button・Menu・Popup（1-14）、Stepper（2-8）、Search field（2-3）、Tab Bar（1-4）、Sidebar（1-2）、Pagination（2-10）、Drawer・Side Sheet（1-11）、Hamburger（3-4）、Contextual Menu（2-13）、Dialog・Modal（1-10）、Bottom Sheet（1-12）、Tooltip（2-7）、Card（1-5）、Accordion（1-13）、Carousel（2-9）、Feed（2-17）、Progress Indicator・Progress Bar・Spinner・Loader（2-27）、Skeleton（レポート）、Snackbar（2-5）、Badge（2-26）、Animation・Easing（レポート）、Accessible design・Design patterns（カタログ全体）。
- 範囲の外の参考: 同じフォルダのほかのノートを grep すると、🆕 の一部は名前が出る（中身は読んでいない ❓）— `design_systems_responsive.md` に typography・行間・breakpoint・配色・kebab／meatball、`motion_design.md` に easing、`ux_principles_ia_navigation.md` に Gestalt・chunk・CTA、`interaction_microinteractions.md` にインラインの検証（validation）が出る ✅（件数だけ確認）。

### Inferences
- OM にとって大事な 🆕: Overlay（写真の上に何を重ねるかを話す総称）、Form field states（送れないときの見せ方）、Hierarchy と Typeface（太い黒ゴシックの使い分け）、Meatball menu（カードの ⋯ の呼び名）、State-Switch Control（動画の消音）（判断）。
- KR にとって大事な 🆕: Split Button、Range Control、Listbox、Anchor Link、Ribbon／Menu Bar（デスクトップ版）、Alignment・Grids・Gutters・Padding、Scanning patterns、Font（数字の幅）、Colour palette（損益と警告の色）（判断）。
- TS にとって大事な 🆕: Popup Tip（文法用語の補足）、Radio Button（4択）、Form field states（答えの正誤）、Line height・Ascenders・Descenders（タイ文字）、Chunking、Primary／Secondary button（判断）。

### Gaps
- grep は言葉の一致で見たので、別の言い方で説明している所を見落とした可能性がある（例: ボタンの強弱を「主ボタン」以外の言葉で書いている所）。
- 同じフォルダのほかの5つのノートは中身を確かめていないので、そちらで説明済みの 🆕 があるかもしれない。

---

## 4. 3つのアプリでの使いどころ（まとめ）と、相談で取り違えやすい言葉

### Takeaway
3つのアプリで一番役に立つのは、NN/g の「使う目安」（スピナーは3秒未満、棒は10秒以上、ドラム型よりカレンダー型、アイコンは文字と一緒に、トグルは状態をはっきり）と、2つの出典で意味がずれる言葉の一覧です。相談では、ずれる言葉は「場所」や「形」を添えて言うのが安全です（判断）。

### Cited Findings
- 待ち時間の目安: スピナーは3秒未満、進み具合の棒は10秒以上の処理に ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Spinner)、[N](https://www.nngroup.com/articles/ui-elements-glossary/#Progress-Bar)
- 日付の入力: ドラム型はカレンダー型より使いにくい ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Wheel-Style-Date-Picker)
- アイコン: 多くは文字と一緒に ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Icon)
- トグル: 今の状態を色とラベルではっきり ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Toggle)
- タッチ画面ではツールチップの代わりに「i」「?」の Popup Tip ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Popup-Tip)
- スナックバーは「元に戻す」を付けられる ✅ — [N](https://www.nngroup.com/articles/ui-elements-glossary/#Snackbar)
- 入力欄の状態は5つ（触る前・乗せた・選んでいる・使えない・その場の正誤）✅ — [U38](https://www.uxdesigninstitute.com/blog/ui-glossary/#38_Form_field_states)
- グリッドの列の目安（PC 12・タブレット 8・スマホ 4・腕時計 2）✅ — [U41](https://www.uxdesigninstitute.com/blog/ui-glossary/#41_Grids)

**相談で取り違えやすい言葉（出典の事実は ✅、言い方の提案は判断）**

| 言葉 | ずれ | 相談での言い方（判断） |
|---|---|---|
| Tab Bar | NN/g＝内容を切り替えるタブ／UXDI・うちのノート＝画面下のタブの帯 ✅ | 「下のタブバー」「画面の中のタブ」 |
| Navigation Bar | NN/g＝移動先の帯（総称）✅／iOS＝上のタイトルの帯、Material 3＝下のタブの帯（カタログの記載 ❓） | 「上の帯」「下のタブ」と場所で |
| Lightbox | NN/g＝全面ではない重ね表示 ✅／レポート＝黒い全画面の写真表示 ✅ | 「全画面の写真表示（フォトビューア）」 |
| Progress Bar | NN/g＝何％の棒／UXDI＝何段目かの表示 ✅ | 「何％の棒」「段階表示」 |
| Modal | UXDI＝メッセージボックス／NN/g＝後ろを触れなくする性質 ✅ | 「確認の小窓（後ろは触れない）」 |
| Container | NN/g＝囲み／UXDI＝横幅を収める入れ物 ✅／レポートの container transform＝動き ✅ | 「囲み」「横幅の枠」と分ける |
| Stepper | NN/g・UXDI＝＋−で数を増減 ✅／段階表示を stepper と呼ぶ例もある（カタログの記載 ❓） | 「＋−の増減」「段階表示」 |
| Grid | UXDI＝列の補助線 ✅／カタログ＝項目を並べる形 ✅ | 「列のグリッド」「写真のグリッド」 |
| Bento | UXDI＝格子のメニュー ✅／カタログ＝ベントー・グリッド（並べ方）✅ | 「ベントーのメニュー」「ベントーの並べ方」 |
| Counter | UXDI＝文字の中のすき間 ✅／レポート＝日数カウンター ✅ | 「日数の表示」 |
| Drawer | NN/g＝Side Sheet の別名、Drawer Menu はそこに入ったメニュー ✅ | カタログどおり「左のナビドロワー」「右のサイドシート」と方向まで |
| Icon | NN/g＝多くは文字と一緒に／UXDI＝文字なしで伝える ✅ | うちは「絵＋文字」を基本に |

**アプリごとの一番の使いどころ（すべて判断）**
- **OM**: Tab Bar（UXDI の意味）・FAB／Plus button・Card・Bottom Sheet・Snackbar（元に戻す付き）・Dialog（完全に消すときだけ）・Calendar Picker（予定）・Meatball menu（カードの ⋯）・Overlay を少なく・Hierarchy（太い黒ゴシック）。避ける: Hamburger／Drawer Menu、Popover、数字の Badge、Pie Menu。
- **KR**: Sidebar・Menu Bar／Ribbon（デスクトップ）・Tab Bar（NN/g の意味）・Split Button・Combo Box・Listbox・Range Control・Input Stepper（数字入力と併用）・Tooltip・Side Sheet・Pagination・Breadcrumbs・Anchor Link・Grids／Gutters／Padding・Alignment（数字は右そろえ）・Scanning patterns。避ける: Slider だけで正確な値を入れさせること、Carousel、Spinner を長い処理に使うこと。
- **TS**: Tab Bar（UXDI の意味）・Primary／Secondary button・Radio Button（4択）・Form field states（正誤）・Popup Tip・Progress Bar（何問目か）・Snackbar・Accordion（解説）・Line height／Ascenders／Descenders（タイ文字）・Chunking。避ける: Hamburger、Tooltip だけに頼る説明。

### Inferences
- この用語集は「名前の引き出し」で、使い方の細かい指針は NN/g の関連記事にある。OM の Bottom Sheet・Snackbar・Toggle、KR の Tooltip・Slider、TS の Progress Indicator を詰めるときは、その用語の行のリンクから NN/g の関連記事を読むのが早い（判断）。
- 2つの出典はどちらも指の操作を扱っていないので、OM の写真の操作（スワイプ・ピンチ・長押し）は、これまでどおりレポートと gestures 系ノートを使う（判断）。

### Gaps
- 使いどころは、各アプリの今の実装を見て確かめていない。
- UXDI の親指の届きやすさの記述（左下が楽）は、ほかの出典と照らしていない ❓（今回はこの2つのサイトだけという約束のため）。
- 道具13個の今の提供状況は確かめていない ❓。
