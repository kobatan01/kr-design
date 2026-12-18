# 写真・動画ギャラリーと写真ビューアの「名前のある配置パターン」カタログ

> 調査日: 2026-12-10 / 対象: OUR MEMORY（2人だけの思い出の写真・動画を「見る」ための PWA。iPhone の Safari・ホーム画面 PWA が中心、Android・Windows のブラウザも使う。日本語・タイ語。落ち着いた・温かい・懐かしい雰囲気）
>
> **記号の意味**
> - ✅ = ページ本文を取得して確認した内容
> - ❓ = 検索結果の抜粋（要約）だけで確認した内容。本文は未確認
> - 〔推論〕 = 出典の内容から私が考えたこと
> - 〔一般知識・出典未取得〕 = Web 制作でよく知られている事柄だが、今回は出典ページを取得できていないもの
> - 「OUR MEMORY 適合」は、すべて〔判断〕です（good / maybe / poor）
>
> **取得できなかったサイト**: medium.com（Google Photos の技術記事）、m2.material.io（Material の Image lists）、www.mux.com（画像の仮表示の記事）、www.w3.org（WCAG）は、この環境のネットワーク設定で名前解決できず、本文を読めませんでした。これらに関する記述はすべて検索抜粋だけです（❓）。
>
> **既存の決定との関係**: 画面仕様（`docs/phase1/SCREEN_SPECIFICATION.md`）では、一覧は「ジャスティファイド・グリッド（行の高さ スマホ 120px / PC 200px 目安、隙間 3px、切り抜きなし）」「年→月→日の区切り、日の見出しを上部に固定」「3段階の密度」「右端の日付スクロールバー（ドラッグ中に『2025年 3月』の吹き出し）」「50件ずつ読み込み・仮想スクロール」「読み込み中は Sand 色の下地をフェード、回転アイコンなし」、最上部は「流れる写真（6秒ごとに入れ替わる）」、写真の画面は C「日付の手帖」（明るい紙の上に写真を置く）と決まっています。下の「適合」はこれを前提にしています。

---

## 1. グリッド配置（Grid layouts）: 均等グリッド・ジャスティファイド・メーソンリー・キルト・ベントー・コラージュの名前と違い

### Takeaway
写真の縦横比を**保つ**のは「ジャスティファイド（行ごとに高さをそろえる）」と「メーソンリー（列ごとに幅をそろえる）」の2つで、「均等グリッド」「キルト／モザイク」「ウーブン」「ベントー」は枠に合わせて**切り抜く**のが基本です。ネイティブの CSS メーソンリー（`display: grid-lanes`）は 2026年12月時点で Safari / iOS Safari 26.4 以降だけが標準で有効で、Chrome・Edge・Firefox はフラグの裏なので、Android・Windows も使う OUR MEMORY では代わりの実装が必須です。

### Cited Findings

#### 1-1. 均等グリッド（Uniform grid / Square grid / Standard image list / Thumbnail grid）
- **日本語**: 「グリッド」「サムネイル一覧」「タイル表示」〔一般知識・出典未取得。デザイナー向けの定まった訳語は確認できず〕
- **説明**: 同じ大きさの枠（多くは正方形）を等間隔に並べ、写真は枠いっぱいに切り抜いて表示する。
- **定義・資料**:
  - Apple HIG「Collections」: コレクションは画像中心のコンテンツの表示に最適で、「できるだけ標準の行またはグリッドのレイアウトを使う」「人を混乱させたり、過度に目を引く独自レイアウトは避ける」と書かれている ✅ — [Apple HIG: Collections](https://developer.apple.com/design/human-interface-guidelines/collections)
  - 同ページ: 「フォーカスやホバーの効果が見えるよう、画像のまわりに十分な余白を取る」✅ — [Apple HIG: Collections](https://developer.apple.com/design/human-interface-guidelines/collections)
  - UIKit の文書では、最も単純なコレクションビューのレイアウトはグリッドで、写真アプリのグリッドが典型例とされる ❓ — [Apple Developer: Layouts](https://developer.apple.com/documentation/uikit/layouts)
  - Material 系の Image list の実装には「Standard」型がある ❓ — [MUI: Image List](https://mui.com/material-ui/react-image-list/) / [docs.rs: egui-material3（Standard・Masonry・Woven）](https://docs.rs/crate/egui-material3/latest/source/src/imagelist.rs)
- **向き**: 一定の速さで流し見る・選択する・密度を最大にする（月・年の縮小表示）。**不向き**: 縦長・横長・パノラマの写真が多いと構図が大きく欠ける。〔推論〕
- **アクセシビリティ**: すべての枠が同じ大きさで、指で押す的（タップ領域）が予測しやすい。読み上げ順と見た目の順が一致する（行ごとに左→右）。〔推論〕
- **Web 実装**: CSS Grid（`grid-template-columns: repeat(auto-fill, minmax(…))`）〔一般知識・出典未取得〕。切り抜きは `aspect-ratio` と `object-fit: cover`（WebKit も、Grid Lanes 非対応ブラウザ向けの代わりとして「`aspect-ratio` と `object-fit: cover` で画像を切り抜く」方法を挙げている ✅ — [WebKit: When will CSS Grid Lanes arrive?](https://webkit.org/blog/17758/when-will-css-grid-lanes-arrive-how-long-until-we-can-use-it/)）。各行の高さが一定なので、仮想スクロールとの相性が最もよい〔推論〕。iOS Safari での対応は長く安定〔一般知識・出典未取得〕。
- **OUR MEMORY 適合**: **maybe** — 「切り抜きなし」の決定と合わないため通常表示には不向き。ただし密度「小（月ごとに詰めて）」や、選択モード・ゴミ箱・重複候補（S15）の比較画面のように「探す・選ぶ」ための画面には向く。〔判断〕

#### 1-2. ジャスティファイド・レイアウト（Justified layout / Justified rows / Row-based layout / "Flickr-style" layout）
- **別名**: justified grid、justified gallery、photo rows。Google Photos の Web 版の一覧もこの型 ❓
- **日本語**: 「ジャスティファイド・レイアウト」「ジャスティファイド・グリッド」（この案件の画面仕様でも「ジャスティファイド・グリッド」と表記）。日本語の解説記事での定まった呼び名は**見つからなかった**（→ Gaps）
- **説明**: 写真を横に並べ、1行の高さをそろえつつ、各写真の縦横比を保ったまま行の左右の端がぴったり画面幅に合うよう、行ごとに高さを少し伸び縮みさせる。切り抜かない。
- **定義・資料**:
  - Flickr は 2011年の終わりに Flickr.com でジャスティファイド・レイアウトを導入し、のちにアルゴリズムを npm モジュールとして公開（サーバーでもブラウザでも使える）❓ — [code.flickr.net: Our Justified Layout Goes Open Source](https://code.flickr.net/author/jimwhimpey/)
  - リポジトリ: 箱の大きさ（縦横比）を渡すと、きれいなジャスティファイド配置の座標と大きさを返す ❓ — [GitHub: flickr/justified-layout](https://www.github.com/flickr/justified-layout) / [デモ](https://flickr.github.io/justified-layout/)
  - npm 上の最新版は 4.1.0。README には MIT、npm の license 欄は ISC と食い違う ❓ — [npm: justified-layout](https://npmjs.com/package/justified-layout)
  - Flickr は 2013年に「ジャスティファイド表示を事前に生成する」記事も出している（古い情報）❓ — [Flickr Code: Pre-generating Justified Views（アーカイブ）](https://webarchive.library.unt.edu/web/20131218203619mp_/http://code.flickr.net/2013/06/14/pre-generating-justified-views)
  - Google Photos の Web 版（2015年公開）の一覧を作った元エンジニアの記事: 目標は「画面幅いっぱいのジャスティファイド配置」「縦横比を保つ（正方形に切り抜かない）」「どこへでもスクラブ（早送り）できる」「数十万枚を扱う」「60fps でスクロール」❓（Medium 本文は取得不可。2018年の記事＝古い情報）— [Google Design: Building the Google Photos Web UI](https://medium.com/google-design/45b714dfbed1)
  - 二次情報: 単純なジャスティファイドではパノラマなどで行の高さが不ぞろいになりやすく、Google は「FlexLayout」と呼ぶ方法で行の高さを目標に近づけている ❓（二次要約。原文未確認）— [besthub.dev の要約](https://besthub.dev/articles/how-google-photos-delivers-smooth-60fps-scrolling-with-advanced-layout-tricks-b52519dd920a) / [DEV: How to Implement Google Photos Grid](https://dev.to/shaileshpandit/how-to-implement-google-photos-grid-in-javascript-575i)
  - オープンソースの写真管理ソフト Immich は、Rust で書いて WebAssembly にした `@immich/justified-layout-wasm` を公開（ライセンス表示は AGPL-3）❓ — [jsDelivr: @immich/justified-layout-wasm](https://www.jsdelivr.com/package/npm/%40immich/justified-layout-wasm)
  - フォーク: `better-justified-layout`（改良版）、PHP 版（サーバー側で計算）❓ — [GitHub: nk-o/better-justified-layout](https://github.com/nk-o/better-justified-layout) / [Packagist: php-flickr-justified-layout](https://packagist.org/packages/lychee-org/php-flickr-justified-layout)
- **向き**: 縦横比がばらばらな私的写真を、構図を欠かさず、時系列の順（左→右、上→下）のまま密に並べる。**不向き**: パノラマ1枚で行全体が極端に低くなる、最後の行が中途半端になる（「widow／孤立行」）。〔推論。パノラマの問題は上の二次要約にもある ❓〕
- **アクセシビリティ**: 並び順と読み上げ順が一致する（行方向）。行の高さが変わるため、最小のタップ領域（目安 44pt 程度）を下回らないよう行の最低高さを決める必要がある〔推論〕。
- **Web 実装**: JS で各写真の縦横比から行を計算し、`position: absolute` か各行を flex で置く。縦横比は**サーバー側に保存しておく**（画像を読み込む前に配置を確定でき、レイアウトのずれ＝CLS を防げる）〔推論。Flickr が事前生成やサーバー計算を用意していることとも一致 ❓〕。CSS だけの近似として、`display: flex; flex-wrap: wrap` で各要素の `flex-grow` を縦横比にする方法がある〔一般知識・出典未取得〕が、最終行の扱いと仮想スクロールとの組み合わせが難しい。各行の高さが計算で分かるので、行単位の仮想スクロールにしやすい〔推論〕。
- **OUR MEMORY 適合**: **good** — 決定済みの方式。「切り抜きなし」「時系列順」「数万枚」の3条件をすべて満たす。パノラマ用の上限（1行の最低高さ・パノラマは単独行にする等）は試作で決める。〔判断〕

#### 1-3. メーソンリー／ウォーターフォール（Masonry / Waterfall / Pinterest-style / CSS Grid Lanes）
- **日本語**: 「メーソンリー」「メイソンリー」。Chrome の日本語記事は「メーソンリー」と表記し、機械翻訳と思われる「CSS 組積造」という題も見られる ❓ — [Chrome for Developers（日本語）: CSS メーソンリーの代替案](https://developer.chrome.com/blog/masonry?hl=ja) / [同: CSS 組積造をどのように定義すればよいでしょうか?](https://developer.chrome.com/blog/masonry-syntax?hl=ja)。中国語圏の「瀑布流」に由来する「ウォーターフォール」も使われる〔一般知識・出典未取得〕
- **説明**: 列の幅をそろえ、写真の高さは縦横比どおりにして、空いている（いちばん短い）列に次の写真を積む。切り抜かない。
- **定義・資料**:
  - Chrome の記事: アイテムは1方向だけ制約され、もう1方向には近くのアイテムに関係なく自由に置かれる。高さの違う箱を並べると生じる無駄な空間を減らす ❓ — [Chrome for Developers（日本語）](https://developer.chrome.com/blog/masonry?hl=ja)
  - Material の Image lists: メーソンリー型は切り抜かないコンテンツに向き、枠の高さは各画像の大きさで決まる ❓ — [Material: Image lists](https://material.io/components/image-lists)。MDC（Material Components for the Web）のメーソンリー型は CSS の段組（CSS Columns）で縦に並べていた ❓ — [npm: @material/image-list](https://npmjs.com/package/@material/image-list)
  - **CSS Grid Lanes（ネイティブのメーソンリー）**: WebKit は `display: grid-lanes` を正式な構文として採用 ❓ — [WebKit: Introducing CSS Grid Lanes](https://webkit.org/blog/17660/introducing-css-grid-lanes/) / [MDN: Grid lanes layout](https://developer.mozilla.org/docs/Web/CSS/Guides/Grid_layout/Grid_lanes) / [WebKit: Grid Lanes の解説サイト](https://gridlanes.webkit.org/)
  - **ブラウザ対応（2026年12月 caniuse 取得時点）**: Safari 26.4〜27.3(TP) と iOS Safari 26.4〜27.2 は対応、Safari / iOS Safari 16.4〜26.3 はフラグで無効、Chrome 140〜161・Edge 140〜158・Firefox 77〜164 は**フラグで無効（標準では使えない）**、Samsung Internet は非対応、全体の利用率は 11.03% ✅ — [Can I use: CSS Grid Lanes](https://caniuse.com/css-grid-lanes)
  - WebKit の記事（2026-01-22、Jen Simmons）: 段階的な強化（progressive enhancement）を推奨。①対応時だけ Grid Lanes を使い、`CSS.supports('display', 'grid-lanes')` が false なら Masonry.js を読み込む、②段組・Grid・Flexbox で代用、③`display: grid` の後に `display: grid-lanes` を書き、`@supports not (display: grid-lanes)` で `aspect-ratio`＋`object-fit: cover` による切り抜きに切り替える。Chrome・Edge 140 は 2025年7月に別案をフラグ付きで入れた ✅ — [WebKit: When will CSS Grid Lanes arrive?](https://webkit.org/blog/17758/when-will-css-grid-lanes-arrive-how-long-until-we-can-use-it/)
  - WWDC26 にも Grid Lanes のセッションがある ❓ — [Apple Developer: WWDC26 セッション 314](https://developer.apple.com/videos/play/wwdc2026/314/)
- **向き**: 縦長写真が多い、順番にあまり意味がない「眺める壁」（ムードボード、作品集）。**不向き**: 時系列の厳密な順番が大切な一覧。見た目の「次」が左右なのか上下なのか分かりにくい。〔推論〕
- **アクセシビリティ**: WebKit は「段組（Multicolumn）と Grid Lanes は見た目は似ているが流れ方が違い、Tab キーのフォーカス順、読みやすさ、見渡しやすさに影響する」と注意している ✅ — [WebKit](https://webkit.org/blog/17758/when-will-css-grid-lanes-arrive-how-long-until-we-can-use-it/)。CSS 段組で作ると、読み上げ順は「1列目を上から下 → 2列目」になり、見た目の時系列と大きくずれる〔推論〕。
- **Web 実装**: iOS Safari 26.4+ は `display: grid-lanes`、それ以外は JS（Masonry.js など）か段組で代用 ✅（上記 WebKit）。仮想スクロールでは TanStack Virtual の `lanes` オプションがメーソンリー／グリッド向けに用意されている ❓ — [TanStack Virtual](https://tanstack.com/virtual/docs)。列ごとに高さが違うため「どの写真が何px の位置か」の計算が行単位より複雑〔推論〕。
- **OUR MEMORY 適合**: **poor（メインの時系列）/ maybe（お気に入り・アルバム詳細）** — 日付の見出しで区切る時系列とは順番の感覚が合わない。Android・Windows では JS が必要で、ネイティブの利点が iPhone だけになる。〔判断〕

#### 1-4. キルト／モザイク（Quilted grid / Mosaic grid / Featured tiles）
- **日本語**: 「モザイク」「タイル」〔一般知識・出典未取得〕。「キルト」の日本語での使用例は見つからず（→ Gaps）
- **説明**: 基本は均等グリッドだが、一部の枠を 2×2 や 2×1 に大きくして強弱をつける。枠に合わせて切り抜く。
- **定義・資料**:
  - MUI（Material の React 実装）: Quilted は「注目のタイルを強調し、枠の大きさと比率を変えて階層を作る」❓ — [MUI: Image List](https://mui.com/material-ui/react-image-list/)
  - Material の Image lists: Quilted では、枠の下に文字を置くと配置が崩れるので避ける ❓ — [Material: Image lists](https://material.io/components/image-lists)
  - Material 3 を名乗る Rust 実装（egui-material3）には Standard・Masonry・Woven はあるが Quilted はない ❓（M3 で Quilted が残っているかは未確認 → Gaps）— [docs.rs: egui-material3](https://docs.rs/crate/egui-material3/latest/source/src/imagelist.rs)
- **向き**: 1日・1つの出来事の中で「代表の1枚」を大きく見せる、アルバムの表紙まわり。**不向き**: 数万枚の流し見（どれを大きくするかの選び方が必要で、切り抜きも起きる）。〔推論〕
- **アクセシビリティ**: 大きい枠を先に読ませたい場合も、DOM の順番＝時系列にしておく〔推論〕。
- **Web 実装**: CSS Grid の `grid-column: span 2; grid-row: span 2` と `grid-auto-flow: dense`〔一般知識・出典未取得〕。`dense` は見た目の順番を入れ替えるので、時系列には使わない方がよい〔推論〕。
- **OUR MEMORY 適合**: **maybe** — アルバム詳細（S05）のセクション先頭や Our Story の出来事の写真に限って使えるが、切り抜きが起きるので「大きい枠は横長写真のときだけ」などの規則が要る。〔判断〕

#### 1-5. ウーブン（Woven image list）
- **説明**: 枠の比率を交互に変え、リズムのある並びにする。
- **定義・資料**: Material の Image lists: 「比率を交互に変えた枠でリズムを作り、同格のコンテンツを見て回るのに向く」❓ — [Material: Image lists](https://material.io/components/image-lists) / [MUI: Image List](https://mui.com/material-ui/react-image-list/)
- **向き／不向き**: 少数の作品の見せ方には良いが、比率が写真ではなく配置の都合で決まるので切り抜きが起きる〔推論〕。
- **OUR MEMORY 適合**: **poor** — 写真の中身と関係のない「リズム」が、静かな時系列の邪魔になる。〔判断〕

#### 1-6. ベントー・グリッド（Bento grid / Bento box / Bento UI）
- **日本語**: 「ベントー（弁当）グリッド」「ベントー UI」と書かれることがある〔日本語での使用例は今回確認できず → Gaps〕
- **説明**: 大きさの違う四角い区画を組み合わせ、文字・数字・画像などを「お弁当箱」のように詰める。
- **定義・資料**: 大きさの違うセルで階層を作る、モジュール式の CSS Grid の配置。起源は Apple の発表会のまとめスライドとされることが多いが、Windows Phone / Windows 8 の Metro のタイルを起源とする意見もあり、定説ではない ❓ — [SaaSFrame: The Bento Layout Trend](https://www.saasframe.io/blog/the-bento-layout-trend) / [freeCodeCamp: Bento Grids in Web Design](https://www.freecodecamp.org/news/bento-grids-in-web-design/) / [WebDesignerDepot: What is the Bento UI Trend](https://webdesignerdepot.com/what-is-the-bento-ui-trend-and-how-can-you-get-started)
- **向き**: 機能紹介ページ、ダッシュボード（容量・件数などの要約）。**不向き**: 大量の写真の一覧。〔推論〕
- **OUR MEMORY 適合**: **poor（一覧）/ maybe（Storage 画面 S09 の要約）** — 区画＝カードの集まりになりやすく、CLAUDE.md の「カードだらけの画面は使わない」と合わない。〔判断〕

#### 1-7. コラージュ（Collage / Photo collage / Freeform layout）
- **説明**: 写真を重ねたり傾けたりして1枚の作品として配置する。
- **定義・資料**: 設計システムでの定義は見つからなかった（→ Gaps）。
- **向き／不向き**: 記念日のカード、Memory Movie の表紙など「1回だけ見る作品」には向くが、一覧には向かない（重なりで写真が隠れ、タップの対象もあいまいになる）〔推論〕。
- **OUR MEMORY 適合**: **maybe** — Our Story の記念日や Memory Movie（S12）の扉に限れば、懐かしさを出せる。一覧には使わない。〔判断〕

#### 1-8. 比較表（縦横比・順番・作り方）
| パターン | 縦横比 | 切り抜き | 並びの方向 | Web の作り方 | 数千枚での軽さ |
|---|---|---|---|---|---|
| 均等グリッド | 枠で固定 | あり | 行（左→右） | CSS Grid | 最も軽い（行の高さが一定）〔推論〕 |
| ジャスティファイド | 保つ | なし | 行（左→右） | JS で行を計算 ❓ | 軽い（行単位で仮想化）〔推論〕 |
| メーソンリー | 保つ | なし | 列（短い列へ） | iOS Safari 26.4+ は grid-lanes ✅、他は JS | やや重い（列ごとの位置計算）〔推論〕 |
| キルト／モザイク | 枠で固定 | あり | 行 | CSS Grid の span | 中 |
| ウーブン | 交互 | あり | 行 | CSS Grid | 中 |
| ベントー | 区画で固定 | あり | 区画 | CSS Grid | 少数向け |
| コラージュ | 自由 | 場合による | なし | 絶対配置 | 少数向け |

### Inferences
- 「切り抜きなし」かつ「時系列の順番」を守れるのはジャスティファイドだけで、現在の決定は妥当。メーソンリーは縦横比を保てるが、並びが列方向になり日付の流れが読みにくくなる。
- Grid Lanes は iPhone では使えるが、Android・Windows ではフラグの裏なので、OUR MEMORY が自前で JS 計算を持つ以上、ネイティブの利点は小さい。
- 縦横比（幅・高さ）を DB に持ち、画像を読み込む前に配置を確定するのが、ジャスティファイドでもメーソンリーでも、レイアウトのずれを防ぐ前提条件。
- 均等グリッドは「探す・選ぶ」画面（重複候補 S15、ゴミ箱 S13、複数選択）や密度「小」では、切り抜きでも十分機能する。

### Gaps
- 日本語の UI 記事で「ジャスティファイド」「キルト」「ベントー」がどう書かれているか、信頼できる日本語の出典を見つけられなかった。
- Material Design 3 の現行仕様で Image lists（Standard / Quilted / Woven / Masonry）がどう位置づけられているか（M2 の頃の部品かどうか）は、m2.material.io・m3.material.io の本文を取得できず未確認。
- Google Photos の Web 版の記事（Medium）は本文を取得できず、FlexLayout の詳細は二次要約だけ。
- メーソンリーが Pinterest と強く結びついているという一般的な認識について、出典は取得していない。
- `flickr/justified-layout` のオプション名（目標の行の高さ、許容幅など）は README 本文を取得していないため未確認。

---

## 2. 時間軸の配置（Time-based layouts）: 日付の見出し・密度の段階・日付スクロールバー・ハイライトと全件・カレンダー

### Takeaway
写真アプリの時系列表示は「日付で区切ったグリッド＋見出しの固定」「ピンチで変える密度（年・月・日の段階）」「日付の吹き出し付きの早送りつまみ（スクラバー）」の3つの組み合わせが基本で、OUR MEMORY の仕様はすでにこの形です。Apple の写真アプリは「年・月・日」を**厳選表示**、「すべての写真」を**全件表示**として分けています。

### Cited Findings

#### 2-1. 日付で区切るタイムライン＋固定見出し（Date-grouped timeline / Sectioned grid with sticky section headers）
- **日本語**: 「タイムライン」「日付ごとの見出し」「見出しの固定（スティッキーヘッダー）」〔一般知識・出典未取得〕
- **説明**: グリッドを年・月・日の見出しで区切り、スクロール中はいま見ている区切りの見出しを画面上部に貼り付けておく。
- **定義・資料**:
  - Apple の写真アプリ（iPhone・iPad）のライブラリには「年」「月」「日」「すべての写真」がある ❓ — [Apple: iPhone ユーザガイド（写真を表示）](https://support.apple.com/en-ge/guide/iphone/iph3d267610/16.0/ios)
  - Mac の写真アプリ: 日・月・年の表示で写真を時間と場所で整理し、ツールバーで切り替え、トラックパッドのピンチでも切り替えられる ❓ — [Apple: 写真（Mac）ユーザガイド](https://support.apple.com/en-us/guide/photos/pht56eafa987/6.0/mac/11.0)。古い Mac 版では「モーメント」「コレクション」という呼び名だった（古い情報）❓ — [同 3.0](https://support.apple.com/en-la/guide/photos/pht56eafa987/3.0/mac/10.13)
  - Google Photos Web 版は、区切り（セクション）ごとに高さを見積もり、実際の高さが違ったら後続の区切りをずらしてスクロールバーを正確に保つ ❓（二次要約）— [besthub.dev の要約](https://besthub.dev/articles/how-google-photos-delivers-smooth-60fps-scrolling-with-advanced-layout-tricks-b52519dd920a)
- **向き**: 思い出を「いつ」で思い出す用途。**不向き**: 日付のない写真（スキャンした古い写真など）が多い場合。〔推論〕
- **アクセシビリティ**: 年・月・日を見出し要素（h2/h3/h4）にすると、スクリーンリーダーの見出しジャンプで日付へ移動できる〔推論〕。日本語・タイ語で日付の書式（タイ語の月名など）を言語ファイルから出すこと（暦は西暦に固定、CLAUDE.md）。
- **Web 実装**: 見出しの固定は CSS の `position: sticky`〔一般知識・出典未取得〕。仮想スクロールと組み合わせる場合、固定中の見出しが DOM から消えないよう、見出しを別に重ねて描く工夫が必要〔推論〕。
- **OUR MEMORY 適合**: **good** — 決定済み。「午前4時より前は前の日」の区切りもこの見出しで表現できる。〔判断〕

#### 2-2. 密度の段階／ズームの段階（Density levels / Zoom levels / Years–Months–Days / Pinch-to-zoom grid / Semantic zoom）
- **日本語**: 「表示の大きさ」「密度」「ズーム」〔一般知識・出典未取得〕。「セマンティック・ズーム」は Windows 8 の用語として知られるが、今回は出典未取得（→ Gaps）
- **説明**: ピンチなどでサムネイルの大きさを変える。大きさが変わるだけ（光学的ズーム）の型と、段階によって区切り方や見せ方も変わる（意味のズーム＝セマンティック・ズーム）の型がある。
- **定義・資料**:
  - iPhone の写真: 「年・月・日」は**ベストショットを見せるよう厳選**され、似た写真・スクリーンショット・ホワイトボード・レシートなどは表示しない。すべてを見るには「すべての写真」を使い、そこではピンチで拡大・縮小する ❓ — [Apple: iPhone ユーザガイド](https://support.apple.com/en-ge/guide/iphone/iph3d267610/16.0/ios)
  - 2026年の Apple コミュニティ投稿: iOS 26.2.1 で、ライブラリで最小サムネイルまでピンチで縮められない・「年」の段階がない、という利用者の報告（公式の説明ではない）❓ — [Apple Community: Pinch to zoom out, iPhone Photos app](https://discussions.apple.com/thread/256234546)
  - Apple HIG（iOS・iPadOS）: 「レイアウトを動的に変えるときは注意。変化は意味があり追いやすいものにし、できれば明示的な操作への応答以外では、見ている最中にレイアウトを変えない」✅ — [Apple HIG: Collections](https://developer.apple.com/design/human-interface-guidelines/collections)
- **向き**: 大量の写真の中で「どのあたりの時期か」を素早く絞る。**不向き**: 段階ごとに見た目が大きく変わり、いまどこを見ていたか分からなくなる場合。〔推論〕
- **アクセシビリティ**: ピンチだけに頼らず、ボタン（＋/−）やキーボード（Ctrl＋ホイール、Ctrl＋＋/−）も用意する（仕様にあり）。切り替え時に「いま見ていた写真」を画面の同じ位置に残すと迷わない〔推論〕。動きを減らす設定（`prefers-reduced-motion`）では拡大縮小の動きを省く〔一般知識・出典未取得〕。
- **Web 実装**: ピンチは Pointer Events / `gesturechange`（Safari 独自）で検出〔一般知識・出典未取得〕。iOS Safari の画面全体のピンチ拡大と取り合いになるため、一覧の領域だけで `touch-action` を調整する必要がある〔推論〕。段階を変えるたびに行の計算をやり直し、仮想スクロールの位置を「同じ写真」基準で戻す〔推論〕。
- **OUR MEMORY 適合**: **good** — 決定済みの3段階（大＝日ごとにゆったり／標準／小＝月ごとに詰めて）は、HIG の「明示的な操作でだけレイアウトを変える」に合う。〔判断〕

#### 2-3. 日付スクロールバー（Date scrubber / Fast scroller / Scroll thumb with date label / Timeline scrubber）
- **日本語**: 「日付スクロールバー」（この案件の表記）「早送りつまみ」「ファストスクロール」〔一般知識・出典未取得〕
- **説明**: 画面の端に、ドラッグで一気に移動できるつまみを置き、動かしている間は「2025年3月」のような吹き出しで行き先を見せる。
- **定義・資料**:
  - Google Photos Web 版の目標の1つが「ライブラリのどこへでもスクラブできる」こと ❓ — [Google Design（Medium、取得不可）](https://medium.com/google-design/45b714dfbed1)
  - Android には Google 公式の部品はなく、第三者のライブラリが多い。`AndroidFastScroll` は位置ごとに吹き出しの文字（例: 日付）を返す `getPopupText` を用意 ❓ — [GitHub: zhanghai/AndroidFastScroll](https://github.com/zhanghai/AndroidFastScroll)。`MaterialScrollBar` には日付モードがあり、日付を渡すと吹き出しの大きさ・区切り文字・地域化を自動で行う ❓ — [GitHub: turing-tech/MaterialScrollBar](https://github.com/turing-tech/MaterialScrollBar)
  - 全体の長さを安定させるには、区切りごとの高さを先に見積もる必要がある（Google Photos の方式）❓（二次要約）— [besthub.dev の要約](https://besthub.dev/articles/how-google-photos-delivers-smooth-60fps-scrolling-with-advanced-layout-tricks-b52519dd920a)
- **向き**: 数年分以上の写真。**不向き**: 写真が少ないうち（通常のスクロールで足りる）。〔推論〕
- **アクセシビリティ**: 独自のつまみはスクリーンリーダーやキーボードで操作できないことが多い。`role="slider"` と日付を読む `aria-valuetext`、矢印キーで月単位に移動、または「年月を選ぶ」一覧を代わりに用意する〔一般知識・出典未取得／推論〕。
- **Web 実装**: 月ごとの件数（DB で集計）×行の高さの見積もりで全体の長さを先に決める（仕様と同じ）。ドラッグ中は画像の読み込みを止め、指を離したら読み込む〔推論〕。iOS Safari の標準スクロールバーは細く隠れるので、独自つまみが必要〔推論〕。
- **OUR MEMORY 適合**: **good** — 決定済み。吹き出しの日付は「思い出の日付（午前4時区切り）」で表示する。〔判断〕

#### 2-4. ハイライト（厳選）表示と全件表示（Highlights / Curated view vs. All photos / Complete view）
- **説明**: 似た写真やメモ的な画像を省いた「良い写真だけ」の表示と、すべてを出す表示を分ける。
- **定義・資料**: iPhone の写真の「年・月・日」は厳選表示、「すべての写真」は全件 ❓ — [Apple: iPhone ユーザガイド](https://support.apple.com/en-ge/guide/iphone/iph3d267610/16.0/ios)
- **向き**: 枚数が多く、似た写真が多いライブラリ。**不向き**: 「どれを省いたか」が分からず、大切な1枚が見えなくなる不安がある場合。〔推論〕
- **OUR MEMORY 適合**: **maybe** — 2人の私的な記録で「勝手に省かれる」のは不安につながりうる。省くなら、重複候補（S15）で本人が重ねた写真だけを1枚にまとめる程度が静か。〔判断〕

#### 2-5. カレンダー表示／ヒートマップ（Calendar view / Photo calendar / Heatmap calendar）
- **説明**: 月のカレンダーの各日に代表の1枚を置く、または年のカレンダーを写真の枚数で濃淡づけする。
- **定義・資料**（設計システムの定義は見つからず、製品の例のみ）:
  - オープンソースの Photo Diary: 年の表示は日を枚数のヒートマップで色分け、月の表示は日付ごとのサムネイル ❓ — [GitHub: vlumi/photo-diary](https://github.com/vlumi/photo-diary)
  - Mylio の LifeCalendar: 10年・年・月・日で見て、複数日の出来事を帯で表す ❓ — [Mylio: Photo Calendar](https://mylio.com/features/photo-calendar/)
  - 「1日1枚」を並べる年のグリッドのアプリもある ❓ — [App Store: Your Year: 365 Photo Grid](https://apps.apple.com/us/app/id6757956926)
  - 連続日数（ストリーク）や達成率を出すアプリもある ❓ — [App Store: Palendar](https://apps.apple.com/app/id6752664081)
- **向き**: 「あの日、何をしていた？」と日付から引く、記念日を探す。**不向き**: ヒートマップや連続記録は「記録の量」を競う雰囲気になる。〔推論〕
- **アクセシビリティ**: 色の濃淡だけで情報を伝えない（数を文字でも出す）〔一般知識・出典未取得〕。
- **OUR MEMORY 適合**: **maybe（1日1枚のカレンダー）/ poor（ヒートマップ・連続記録）** — 検索（S11）の日付指定や Our Story の補助としてなら懐かしさに合う。〔判断〕

### Inferences
- OUR MEMORY の S01 は「日付の区切り＋固定見出し＋3段階の密度＋日付スクロールバー」で、写真アプリの定番の組み合わせをそのまま押さえている。名前で言えば「Sectioned justified grid with sticky date headers, density levels, and a date scrubber」。
- Apple の「厳選」と「全件」の分け方は、OUR MEMORY では「流れる写真（上部）」＝厳選、「タイムライン」＝全件、という役割分担で近いことができる。
- 密度の切り替えは、HIG が言うとおり「操作したときだけ」変え、見ている途中で勝手に並びが変わらないようにする（新着の追加時も、上に挿入して画面がずれないようにする）。

### Gaps
- 「セマンティック・ズーム」の定義元（Microsoft の文書）は今回取得していない。
- カレンダー表示・ヒートマップについて、Apple HIG や Material の正式な指針は見つからなかった。
- 仮想スクロールと `position: sticky` の見出しを iOS Safari で組み合わせたときの具体的な不具合の報告は調べられていない。

---

## 3. 目立たせる配置（Featured / hero layouts）: ヒーロー・カルーセル・横の棚・スタック・アルバムの表紙

### Takeaway
Material 3 のカルーセルは「Multi-browse」「Uncontained」「Hero」「Full-screen」の4型に名前が付いています。自動で入れ替わる表示は WCAG の「一時停止・停止・非表示」の対象になりうるため、OUR MEMORY の「6秒ごとに入れ替わる流れる写真」には止める手段が必要です。連写を1枚にまとめる「スタック（バースト）」は、S15 の「1枚に重ねる」と同じ考え方です。

### Cited Findings

#### 3-1. ヒーロー画像（Hero image / Hero banner / Featured image）
- **日本語**: 「ヒーロー画像」「ヒーローエリア」「メインビジュアル」〔一般知識・出典未取得〕
- **説明**: 画面の最上部に1枚を大きく置き、その下に一覧を続ける。
- **定義・資料**: Material 3 のカルーセルの「Hero」型は「1枚の大きな画像に焦点を当て、小さな項目で次をのぞかせる」✅ — [Android Developers: Carousel](https://developer.android.com/develop/ui/compose/components/carousel)。KivyMD の実装説明では「先頭にそろえた大きなヒーロー項目を1つ強調する」❓ — [KivyMD: Carousel](https://kivymd.readthedocs.io/en/latest/components/carousel/)
- **向き**: 「今日の1枚」「1年前の今日」など、毎日少しだけ見せたいもの。**不向き**: 毎回同じ写真が出る、画面の半分以上を占めて一覧が見えない。〔推論〕
- **Web 実装**: 最初に見える大きな画像は遅延読み込みにせず、`fetchpriority="high"` で優先して読み込む（LCP 対策）❓ — [web.dev: Browser-level image lazy loading](https://web.dev/articles/lazy-loading-images)
- **OUR MEMORY 適合**: **good** — 「On This Day」／「流れる写真」の土台。横幅いっぱい・4:3 の決定とも合う。〔判断〕

#### 3-2. カルーセル（Carousel）と Material 3 の4型
- **日本語**: 「カルーセル」。1つの区画で複数のコンテンツを順に切り替え、矢印やスワイプで操作し、ドットなどのページ表示をつけることが多い ❓ — [UXPin（日本語）: カルーセル UI](https://www.uxpin.com/studio/jp/blog-jp/carousel-ui-ja/)
- **Material 3 の4型**（Android 公式）✅ — [Android Developers: Carousel](https://developer.android.com/develop/ui/compose/components/carousel)
  - **Multi-browse**: 大きさの違う項目を並べる。「写真のように、多くの項目を一度に見て回る」のに推奨。Compose では `HorizontalMultiBrowseCarousel`（`preferredItemWidth` で望ましい幅）
  - **Uncontained**: 同じ大きさの項目が画面の端からはみ出して流れる。項目の上下に文字を足せる。`HorizontalUncontainedCarousel`（`itemWidth` で固定幅）
  - **Hero**: 大きな1枚＋次をのぞかせる小さな項目。強調したいコンテンツ向け
  - **Full-screen**: 端から端までの大きな項目を1つずつ表示し、**縦に**スクロール。縦長のコンテンツ向け
  - Flutter の実装では hero・contained・uncontained・uncontained multi-aspect・full-screen を用意 ❓ — [pub.dev: m3_carousel](https://pub.dev/documentation/m3_carousel/2.1.5/)
- **自動で進むカルーセルとアクセシビリティ**: WCAG 2.2 の達成基準 2.2.2「一時停止、停止、非表示」（レベル A）は、自動で始まり、5秒より長く続き、他のコンテンツと並んで表示される動きに対し、利用者が一時停止・停止・非表示にできる手段を求める ❓（W3C のページは取得できず、内容は私の知識。原文で要確認）— [W3C: Understanding SC 2.2.2 Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- **向き**: 少数（数枚〜十数枚）の候補を、場所を取らずに見せる。**不向き**: 大切な情報を2枚目以降に隠す、自動で進んで読み終わる前に消える。〔推論〕
- **Web 実装**: CSS の `scroll-snap-type` と `scroll-snap-align` による横スクロールが基本で、JS は最小限〔一般知識・出典未取得〕。自動切り替えは `prefers-reduced-motion: reduce` のとき止める・フェードを省く〔一般知識・出典未取得〕。画面外のスライドは遅延読み込み ❓ — [web.dev](https://web.dev/articles/lazy-loading-images)
- **OUR MEMORY 適合**: **good（手で送る Hero 型・Multi-browse 型）/ maybe（自動で進む型）** — 「流れる写真」（6秒ごと）は WCAG 2.2.2 の条件に当てはまる可能性が高く、タップで止まる・設定でオフ（仕様にあり）・動きを減らす設定で止まる、の3つをそろえると安全。〔判断〕

#### 3-3. 横の棚／フィルムストリップ行（Horizontal shelf / Horizontal scroller / Rail / Filmstrip row / Peek）
- **日本語**: 「横スクロール」「棚」〔一般知識・出典未取得〕
- **説明**: 縦にスクロールする画面の中に、横にスクロールする1行を置く。端で次の項目を少しだけ見せて「横にもある」ことを伝える（ピーク）。
- **定義・資料**: Apple HIG は、1画面に収まらない大きなコレクションでは「画面外の項目の一部を見せて、続きがあることをほのめかせる」としている ❓ — [Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout)。Material 3 の Uncontained 型も「画面の端からはみ出して流れる」✅ — [Android Developers: Carousel](https://developer.android.com/develop/ui/compose/components/carousel)
- **向き**: アルバム一覧・最近の出来事など、種類の違う少数のまとまりを並べる。**不向き**: 縦のスクロールと横のスワイプが混ざり、写真のタイムラインの途中にあると誤操作が増える。〔推論〕
- **OUR MEMORY 適合**: **maybe** — 「1年前・2年前…」の横スワイプや、アルバムの一覧に限るとよい。タイムラインの途中には入れない。〔判断〕

#### 3-4. スタック／バースト（Stack / Burst / Photo stack / Grouped similar shots）
- **日本語**: 「バースト（連写）」「スタック」「重ねる」（S15 の表記は「1枚に重ねる」）
- **説明**: ほぼ同じ写真の組を1つのサムネイルにまとめ、開くと中の写真を選べる。
- **定義・資料**:
  - iPhone: 連写（バースト）は1つのサムネイルにまとめて保存され、開いて「選択」で各フレームを見て、残したいものを個別に保存できる。灰色の点は残すのにおすすめのフレームを示す。「バーストと選んだ写真を残す」か「選んだ写真だけ残す」を選べる ❓ — [Apple: iPhone ユーザガイド（バースト）](https://support.apple.com/en-asia/guide/iphone/ipha42c55cd0/16.0/ios)
  - Mac の写真: 「選択を作成」「すべてを残す」❓ — [Apple: 写真（Mac）](https://support.apple.com/guide/photos/pht8745d2677/mac)
  - 第三者の記事では、バーストの代表サムネイルを選び直せないとされる（Apple の出典なし）❓ — [Gadget Hacks](https://ios.gadgethacks.com/how-to/apple-photos-101-view-save-edit-burst-shots-your-iphone-0183089)
- **向き**: 連写・似た写真が多いとき、一覧を静かに保つ。**不向き**: まとめた中身があることに気づかない。〔推論〕
- **アクセシビリティ**: サムネイルに「5枚のまとまり」と枚数を文字で示す（色や重なりの影だけに頼らない）〔推論〕。
- **OUR MEMORY 適合**: **good** — S15 の「1枚に重ねる」とそのまま対応。一覧では小さな枚数表示だけにして静けさを保つ。〔判断〕

#### 3-5. アルバムの表紙グリッド（Album cover grid / Collection cover grid）
- **説明**: アルバムごとに代表の1枚（カバー）と名前・枚数を並べる。
- **定義・資料**: Apple HIG は、コレクションは画像中心の表示に最適で、標準のグリッドを使い、文字が中心なら表（リスト）を検討せよとしている ✅ — [Apple HIG: Collections](https://developer.apple.com/design/human-interface-guidelines/collections)
- **向き**: アルバム数が数十まで。**不向き**: 名前（タイ語の長い名前など）が表紙の下で切れる。〔推論〕
- **OUR MEMORY 適合**: **good** — S04 Albums。表紙は切り抜き（正方形か 4:3）にして整えてよい場面。〔判断〕

### Inferences
- OUR MEMORY の最上部の「流れる写真」は、名前で言えば「自動で進むフル幅の Hero カルーセル（auto-advancing hero carousel / slideshow banner）」で、WCAG 2.2.2 の対象になりうる。停止の手段（タップで止める・設定でオフ・動きを減らす設定で静止）を仕様に明記するのがよい。
- 「1年前・2年前…」の左右スワイプは、ドット表示などで「横にもある」ことを示すか、端をのぞかせる（ピーク）と気づきやすい。
- スタックは一覧の静けさと「消さずに残す」方針の両方に合う。

### Gaps
- Material 3 のカルーセルの指針本文（m3.material.io）は取得していない。自動で進むカルーセルについて M3 がどう書いているかは未確認。
- WCAG 2.2.2 の原文は W3C に接続できず未確認（内容は私の知識による）。
- 「ヒーロー画像」「フィルムストリップ」の日本語 UI 用語としての出典は見つからなかった。

---

## 4. 1枚を見る画面（Single-item viewer layouts）

### Takeaway
1枚を見る画面の総称は「ライトボックス（Lightbox）」で、その中に「スワイプで前後へ」「ピンチで拡大」「下にスワイプで閉じる」「上にスワイプで情報」「一覧から拡大して開く動き（共有要素の遷移）」「動画の操作バー」「Live Photo の再生」などの名前付きの部品があります。Web では PhotoSwipe などがこれらを一式で持ち、フォーカスの閉じ込めと戻しも標準で行います。

### Cited Findings

#### 4-1. ライトボックス／没入型の全画面ビューア（Lightbox / Immersive full-screen viewer / Media viewer / Auto-hiding chrome）
- **日本語**: 「ライトボックス」。ページを移動せず、その場で拡大画像を表示する仕組み。アルバムなどではサムネイルだけを並べ、クリック時に拡大するのが一般的 ❓ — [All About: 画像の表示・活用](https://allabout.co.jp/gm/gc/23975/) / [Webflow University: Lightbox](https://university.webflow.com/glossary/lightbox)
- **説明**: 写真を画面いっぱいに出し、ボタン類（クローム）はタップで出し入れする（自動で隠れる）。背景は黒が多い。
- **アクセシビリティ**:
  - PhotoSwipe の設定: `trapFocus`（開いている間フォーカスを閉じ込める）と `returnFocus`（閉じたら元の要素にフォーカスを戻す）がどちらも既定で有効。`arrowKeys`、`pinchToClose`、`closeOnVerticalDrag` もある ❓ — [PhotoSwipe: Options](https://photoswipe.com/options)
  - ライトボックスはキーボードで操作でき、開くときにフォーカスを中へ移し、開いている間は閉じ込める（WCAG 2.1.1, 2.1.2, 2.4.3, 2.4.7 が関係）❓ — [DEV: Product image zoom and lightbox galleries](https://dev.to/agentkit/product-image-zoom-and-lightbox-galleries-the-accessibility-trap-in-almost-every-online-store-4imn)
  - モーダルは一時的にフォーカスを閉じ込めてよいが、はっきりした出口が必要 ❓ — [Stanford UIT: Keyboard trap](https://uit.stanford.edu/accessibility/techniques/websites/website-navigation/website-keyboard-trap)
  - 自動で隠れるボタンは、スクリーンリーダー利用者からは常に到達できるようにする〔推論〕
- **Web 実装**: 既製品として PhotoSwipe など ❓（上記）。Next.js では `/ja/m/[id]` のように URL を持たせ、一覧の上に重ねて表示する（戻るボタンで閉じる）と、共有・再読み込みにも強い〔推論〕。
- **OUR MEMORY 適合**: **maybe** — 黒背景の「Cinema」型は、決定済みの C「日付の手帖」（明るい紙の上）とは違う。ただし「ピンチで拡大した状態」や動画の全画面再生では、一時的にこの没入型に切り替えるのが自然。〔判断〕

#### 4-2. スワイプで前後へ（Swipe paging / Pager / Paged scrolling / Carousel viewer）
- **説明**: 左右のスワイプで前後の写真へ移る。端では少し抵抗をつける。
- **Web 実装**: CSS の `scroll-snap`（`scroll-snap-type: x mandatory`）か、PhotoSwipe のような JS のジェスチャー処理〔一般知識・出典未取得〕。前後1〜2枚だけを先に読み込み、DOM は3枚程度に保つ〔推論〕。
- **アクセシビリティ**: 左右の矢印キーと、画面上の「前へ／次へ」ボタン（PhotoSwipe の `arrowKeys`）❓ — [PhotoSwipe: Options](https://photoswipe.com/options)
- **OUR MEMORY 適合**: **good** — 日付の手帖でも、写真部分の左右スワイプで前後の日・写真へ移れると自然。前後の順番は一覧（絞り込み中なら絞り込み結果）と同じにする。〔判断〕

#### 4-3. ピンチ・ダブルタップで拡大（Pinch-to-zoom / Double-tap to zoom / Pan）
- **説明**: 2本指で拡大、ダブルタップで切り替え、拡大中は1本指で移動。
- **定義・資料**: PhotoSwipe の `pinchToClose`（縮めると閉じる）❓ — [PhotoSwipe: Options](https://photoswipe.com/options)。キーボードでの拡大の手段について PhotoSwipe の資料は見つからなかった（→ Gaps）
- **Web 実装**: iOS Safari のページ全体の拡大と取り合いになるため、ビューアの中だけ `touch-action: none` などで制御する〔推論〕。拡大時には表示用の画像より高解像度のものを読み込む（原本ではなく大きい表示用画像）〔推論〕。
- **OUR MEMORY 適合**: **good** — 明るい紙の上でも、拡大した瞬間だけ全画面にするとよい。〔判断〕

#### 4-4. 下にスワイプで閉じる（Swipe down to dismiss / Drag to dismiss / Pull to close）
- **定義・資料**: PhotoSwipe の `closeOnVerticalDrag` ❓ — [PhotoSwipe: Options](https://photoswipe.com/options)
- **OUR MEMORY 適合**: **maybe** — C の画面は縦スクロールで日付・メモを読む作りなので、「下にスワイプで閉じる」と「下へスクロール」がぶつかる。写真部分だけで有効にするか、戻るボタンに任せる。〔判断〕

#### 4-5. 情報パネル（Info panel / Details panel / Swipe up for info / Bottom sheet / Side panel / Inspector）
- **説明**: 写真の日時・説明・人物などを、上にスワイプして下から出す（スマホ）、または右側に出す（PC）。
- **定義・資料**: iPhone の写真では、写真を開いて上にスワイプ（またはタップ）すると保存された情報を見られ、人物や説明（キャプション）欄などが出る。iOS 14 では Live Photo の効果や共有アルバムのコメントも出た ❓ — [Apple: iPhone ユーザガイド（写真の情報）](https://support.apple.com/en-asia/guide/iphone/iph3d267610/14.0/ios)
- **アクセシビリティ**: スワイプだけでなく「情報」ボタンを置く〔推論〕。
- **OUR MEMORY 適合**: **good（考え方）** — C「日付の手帖」は、情報パネルを最初から開いた状態で縦に並べた形と言える。PC ではサイドパネル型にすると写真を大きく保てる。位置情報は「あり・なし」以上を一覧に出さない方針と合わせる。〔判断〕

#### 4-6. サムネイルの帯（Thumbnail strip / Filmstrip / Thumbnail rail）
- **説明**: 大きな写真の下（または横）に、前後の写真の小さなサムネイルを1列に並べ、タップで移動する。
- **定義・資料**: 設計システムでの定義は見つからなかった（→ Gaps）。
- **向き**: PC で多くの写真を順に見る。**不向き**: スマホの縦画面（写真が小さくなる）。〔推論〕
- **OUR MEMORY 適合**: **maybe** — PC の写真の画面や、アルバム詳細の再生時に限る。スマホでは置かない。〔判断〕

#### 4-7. 一覧から拡大して開く動き（Shared element transition / Hero transition / Zoom transition / Container transform）
- **説明**: タップしたサムネイルがそのまま大きくなってビューアになり、閉じると元の位置に戻る。どの写真を開いたか見失わない。
- **定義・資料**:
  - View Transitions API: 文書をまたぐ遷移（cross-document）は Safari 18.2、Chrome 126、Edge 126 から ❓ — [Chrome for Developers: Cross-document view transitions](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)。caniuse では Safari 18.2 以降対応、新しい時点の表では Firefox 144 以降が部分対応 ❓ — [Can I use: View Transitions (cross-document)](https://caniuse.com/cross-document-view-transitions)
  - 同じ文書内の遷移（same-document）の Safari の開始版は、資料によって 18 と 18.2 で食い違う ❓ — [Chrome for Developers: Same-document view transitions](https://developer.chrome.com/docs/web-platform/view-transitions/same-document)
  - 文書をまたぐ遷移は両方のページで `@view-transition { navigation: auto; }` を指定し、同じオリジンに限られる ❓ — [Chrome for Developers](https://developer.chrome.com/docs/web-platform/view-transitions/cross-document)
- **Web 実装**: Next.js のクライアント遷移では same-document の `document.startViewTransition()` か、要素の位置を測って動かす FLIP 手法〔一般知識・出典未取得〕。対応しないブラウザでは単にフェードにする〔推論〕。
- **OUR MEMORY 適合**: **good（控えめに）** — 「派手な動きは使わない」方針の範囲で、短く柔らかい拡大だけにする。動きを減らす設定ではフェードのみ。〔判断〕

#### 4-8. 動画の再生と操作の重ね表示（Video player overlay / Inline playback / Scrubber bar）
- **説明**: 写真と同じ画面で動画を再生し、再生・一時停止・シークのバーを重ねる。一覧では右下に長さ（「0:42」）を出す。
- **定義・資料**: 設計システムでの定義は今回取得できなかった（→ Gaps）。
- **Web 実装**: iOS Safari では `<video playsinline>` で全画面にならずに再生〔一般知識・出典未取得〕。音つきの自動再生は制限されるため、再生は利用者のタップから始める〔一般知識・出典未取得〕。
- **OUR MEMORY 適合**: **good** — 一覧では長さの表示だけ、画面では標準の操作バーを使うと静か。〔判断〕

#### 4-9. Live Photo／動く写真（Live Photo / Motion photo / Motion still）
- **説明**: 写真の前後数秒の動画を一緒に持ち、長押しなどで動かす。
- **定義・資料**:
  - Apple の LivePhotosKit JS: Web ページで Live Photo を再生する JavaScript ライブラリ。`playbackStyle` で短い「ヒント」の動きと完全な再生を切り替え、play / pause / toggle / stop がある ❓ — [Apple Developer: LivePhotosKit JS](https://developer.apple.com/documentation/livephotoskitjs)
  - 対応: macOS の Safari・Chrome・Firefox、iOS の Safari・Chrome ❓ — [npm: livephotoskit](https://www.npmjs.com/package/livephotoskit)
  - 公開は 2017年4月（古い情報）❓ — [TechCrunch](https://techcrunch.com/2017/04/20/apple-releases-a-bit-of-code-to-let-you-put-live-photos-on-your-sites)
  - 開発者フォーラムでは、480p を超える動画で FULL 再生がカクつき、LOOP はすべての形式で動くという報告 ❓ — [Apple Developer Forums](https://developer.apple.com/forums/thread/689591)
- **OUR MEMORY 適合**: **maybe** — 動画部分を別に保存・表示用に変換する必要があり、保存設計とあわせて判断が要る。見せ方は「長押しで動く」程度が静か。〔判断〕

#### 4-10. スライドショー（Slideshow / Ken Burns effect / Auto-play）
- **説明**: 写真を自動で順に切り替える。ゆっくり拡大・移動する「ケン・バーンズ効果」を加えることが多い〔一般知識・出典未取得〕。
- **アクセシビリティ**: 一時停止の手段（WCAG 2.2.2）❓ — [W3C: Understanding SC 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- **OUR MEMORY 適合**: **good** — Memory Movie（S12）がこれに当たる。利用者が自分で始めるので、自動で進んでも問題になりにくい。〔判断〕

### Inferences
- C「日付の手帖」は名前で言えば「明るい背景の詳細ページ（detail page with inline info panel）」で、黒背景のライトボックスとは別の型。拡大時と動画の全画面時だけ没入型（ライトボックス）に切り替える二段構えにすると、静けさと見やすさを両立できる。
- 一覧からの開閉に View Transitions を使う場合、iOS Safari 18.2 以降なら使えるが、Next.js のクライアント遷移では same-document 側の対応版を実機で確認する必要がある。
- PhotoSwipe の `trapFocus` / `returnFocus` は、自作するときの必須項目の一覧としても使える（開いたらフォーカスを中へ、閉じたら元のサムネイルへ）。

### Gaps
- Apple HIG・Material 3 に「写真ビューア」専用の章があるかは確認できなかった（Material の Bottom sheet、Apple の Image views の本文は未取得）。
- サムネイルの帯（フィルムストリップ）、動画の操作の重ね表示について、設計システムの定義を見つけられなかった。
- PhotoSwipe の拡大・縮小にキーボードの手段があるかは未確認。
- iOS のホーム画面 PWA（standalone 表示）での View Transitions の動作は調べられていない。

---

## 5. 読み込み中・仮の表示（Loading / placeholder patterns）

### Takeaway
名前の付いた仮表示は「スケルトンスクリーン」「単色（代表色）の下地」「LQIP（低画質の仮画像）／ブラーアップ」「BlurHash」「ThumbHash」の順に情報量が増えます。ThumbHash は BlurHash より詳しく、色が正確で、縦横比も持ち、透過にも対応すると作者が書いています。OUR MEMORY の「Sand 色の下地をフェード」は「単色の下地」型です。

### Cited Findings

#### 5-1. スケルトンスクリーン（Skeleton screen / Skeleton loader / Content placeholder / Shimmer）
- **日本語**: 「スケルトンスクリーン」。別名スケルトンローダー、コンテンツローダー。読み込み中に、次に出る UI の形を模した空の枠を出す ❓ — [Zenn: Progress Indicator UI](https://zenn.dev/kii/articles/progress-indicator-ui) / [kii-memo: Skeleton screen](https://scrapbox.io/kii-memo/Skeleton%20screen%20%E3%82%B9%E3%82%B1%E3%83%AB%E3%83%88%E3%83%B3%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%20UI)。同じ資料に「もともとレイアウトのずれ（CLS）対策として生まれた」とあるが、CLS という指標より前からスケルトンは使われており、この由来の説明は疑わしい（〔推論〕、→ Gaps）
- **向き**: 文字やカードの多い画面。**不向き**: 写真グリッド（枠の形がそのまま写真になるので、灰色の点滅は「待たされている」感じを強める）。〔推論〕
- **OUR MEMORY 適合**: **poor（点滅する灰色の型）** — 落ち着いた雰囲気に合わない。写真以外（Storage の数字など）でごく薄く使う程度。〔判断〕

#### 5-2. 単色／代表色の下地（Solid color placeholder / Dominant color placeholder / Average color）
- **説明**: 画像の平均色や代表色（あるいはブランドの決まった色）で枠を塗っておき、読み込めたらフェードで差し替える。
- **定義・資料**: Google Photos の Web 版も読み込み前に色の付いた枠を出していると広く言われるが、原文（Medium）を取得できず未確認（→ Gaps）。
- **Web 実装**: 代表色は取り込み時にサーバーで計算して DB に保存（数バイト）〔推論〕。表示は `background-color` だけなので最も軽い〔推論〕。
- **OUR MEMORY 適合**: **good** — 決定済みの「Sand 色の下地をフェード」。写真ごとの代表色に変えると、一覧の色が少しずつ現れて温かい印象になるが、派手になりすぎないかは試作で見る。〔判断〕

#### 5-3. LQIP／ブラーアップ（LQIP = Low-Quality Image Placeholder / Blur-up / Progressive blur）
- **説明**: 数十〜数百バイトの小さな縮小画像をぼかして先に出し、本物が届いたら入れ替える。
- **定義・資料**: Next.js の Image コンポーネントは `placeholder="blur"` と `blurDataURL`（data URL の文字列）でぼかしの仮表示ができ、静的に読み込んだ画像では自動、外部の画像では自分で渡す。`width`・`height` から縦横比を求め、読み込み中のレイアウトのずれ（CLS）を防ぐ ❓ — [Next.js: Image Component](https://nextjs.org/docs/app/api-reference/components/image)
- **Web 実装**: `blurDataURL` を写真ごとに DB に持つ〔推論〕。数千枚の一覧では data URL の合計が大きくなるので、一覧は単色、ビューアは LQIP のように使い分ける〔推論〕。
- **OUR MEMORY 適合**: **maybe** — ビューア（写真の画面）で大きな写真を待つ間には良い。一覧すべてに付けると通信量が増える。〔判断〕

#### 5-4. BlurHash
- **説明**: 画像のぼかし版を短い文字列（ハッシュ）に縮め、ブラウザで復元して仮表示にする。
- **定義・資料**: 縦横比は持たない（固定）、透過（アルファ）非対応、大きさは約28文字という比較表 ❓ — [Placeholder Strategies（比較表）](https://camoa.github.io/dev-guides/media/image-media-craft/placeholder-strategies) / [DatoCMS: Introducing ThumbHash](https://datocms.com/blog/introducing-thumbhash-the-compact-placeholder-with-alpha-support)
- **Web 実装**: 復元は JS で canvas に描くため、数百枚を一度に復元すると重い〔推論〕。
- **OUR MEMORY 適合**: **maybe** — 下の ThumbHash の方が条件が良い。〔判断〕

#### 5-5. ThumbHash
- **説明**: BlurHash と同じ考え方の、さらに小さく詳しい仮表示の符号。
- **定義・資料**:
  - 作者の説明（BlurHash との違い）: 「同じ大きさでより多くの細部を持つ」「縦横比も符号化する」「色がより正確」「透過のある画像に対応」。BlurHash と比べた欠点として、設定項目がなく自動で決まる点を挙げる ✅ — [GitHub: evanw/thumbhash](https://github.com/evanw/thumbhash)
  - 作者は Evan Wallace（Figma の共同創業者、esbuild の作者）❓ — [DatoCMS](https://datocms.com/blog/introducing-thumbhash-the-compact-placeholder-with-alpha-support)
  - 大きさは約25バイト ❓ — [Placeholder Strategies](https://camoa.github.io/dev-guides/media/image-media-craft/placeholder-strategies)。縦横比はおおよそ（正確ではない）❓ — [docs.rs: fast-thumbhash](https://docs.rs/crate/fast-thumbhash/0.2.0)
- **Web 実装**: 取り込み時にサーバーで計算し、DB に Base64 で持つ〔推論〕。縦横比はおおよそなので、配置計算には別に保存した正確な幅・高さを使う〔推論〕。
- **OUR MEMORY 適合**: **maybe〜good** — ビューアや「流れる写真」の仮表示に向く。一覧は単色の下地で十分。〔判断〕

#### 5-6. 段階的な読み込み（Progressive loading / Progressive JPEG / Thumbnail-first loading）
- **説明**: 小さなサムネイル → 中くらい → 大きい画像の順に差し替える（あるいはプログレッシブ JPEG で粗い画像から細かくする）。
- **定義・資料**: 今回、出典を取得できなかった（→ Gaps）。
- **OUR MEMORY 適合**: **good（サムネイル→表示用の2段階）** — 一覧のサムネイルをビューアの最初の表示に流用し、その上に大きな表示用画像を重ねると、開いた瞬間に写真が見える。〔判断〕

### Inferences
- 名前の対応: OUR MEMORY の「Sand 色の下地をフェード」＝ Solid color placeholder＋Fade-in。回転アイコンを使わない方針は、スケルトンよりも静かな選択。
- 一覧（数千枚）は「単色」、ビューアと最上部は「ThumbHash か LQIP」、という使い分けが、通信量と温かさのバランスがよい。
- どの方式でも、幅・高さを先に持っていること（配置の確定）が、ずれない一覧の前提。

### Gaps
- mux の記事（2024年3月、画像の仮表示の比較）は本文を取得できなかった。
- ThumbHash・BlurHash の復元速度を、多数の画像で比べた資料は見つからなかった。
- 「スケルトンは CLS 対策として生まれた」という日本語資料の説明の真偽は確認できていない。
- Google Photos が代表色の枠を使っているかは、原文が読めず未確認。
- プログレッシブ JPEG・AVIF の段階表示について、iOS Safari での現状の資料は取得していない。

---

## 6. 大量の写真を軽く見せる技術（Performance techniques for very large galleries）

### Takeaway
数万枚を扱う名前付きの技術は「仮想スクロール（virtualization / windowing）」「区切りごとの高さの見積もり」「`content-visibility: auto`」「遅延読み込み（`loading="lazy"`）」「レスポンシブ画像（`srcset` / `sizes`）」です。iOS Safari では `loading="lazy"` が 15.4 から、`content-visibility` が 18 から使えますが、`content-visibility` には Safari 固有の不具合の報告があります。

### Cited Findings

#### 6-1. 仮想スクロール（Virtualization / Windowing / Virtual scrolling / Virtual list）
- **日本語**: 「仮想スクロール」（この案件の表記）「仮想化」「ウィンドウイング」〔日本語の出典は未取得〕
- **説明**: 画面に見えている部分（とその前後少し）だけを DOM に置き、残りは高さだけを確保する。
- **定義・資料**:
  - TanStack Virtual: 縦・横・グリッドのレイアウトを1つのフック（`useVirtualizer`）で仮想化。表示範囲の項目だけを計算して絶対配置し、データ量にかかわらず DOM の数を少なく保つ。見積もりの大きさで全体のスクロール量を決め、実測の仕組みで大きさの変化に対応。メーソンリー・グリッド向けの `lanes` オプションがある ❓ — [TanStack Virtual: Docs](https://tanstack.com/virtual/docs) / [GitHub: TanStack/virtual](https://github.com/TanStack/virtual)
  - 公式の例は、縦横比つきのレスポンシブなグリッドをそのままは扱っていない、という記事 ❓ — [DEV: Building a responsive virtualized grid with TanStack Virtual](https://dev.to/dango0812/building-a-responsive-virtualized-grid-with-tanstack-virtual-37nn)
  - Google Photos Web 版: 数十万枚で 60fps を目標にした ❓ — [Google Design（Medium、取得不可）](https://medium.com/google-design/45b714dfbed1)
- **アクセシビリティ**: DOM にない写真はスクリーンリーダーやページ内検索から見えない。日付の見出しへのジャンプや検索（S11）で補う〔推論〕。
- **Web 実装**: ジャスティファイドの「行」を仮想化の単位にする（行の高さは計算済み）〔推論〕。React 19 では行ごとに `memo` 化し、画像の `key` を安定させる〔推論〕。
- **OUR MEMORY 適合**: **good** — 決定済み。〔判断〕

#### 6-2. 区切りごとの高さの見積もり（Section-level estimated heights / Lazy section layout）
- **説明**: まだ配置していない月・日の区切りは、件数から高さを見積もっておき、近づいたら正確に計算する。スクロールバーの長さを最初から安定させる。
- **定義・資料**: Google Photos の Web 版の方式として、見積もりと実際が違ったら後続の区切りをずらし、スクロールバーを正確に保つと要約されている ❓（二次要約）— [besthub.dev の要約](https://besthub.dev/articles/how-google-photos-delivers-smooth-60fps-scrolling-with-advanced-layout-tricks-b52519dd920a)
- **OUR MEMORY 適合**: **good** — 仕様の「月ごとの件数から長さを先に計算」と同じ考え方。〔判断〕

#### 6-3. `content-visibility: auto` と `contain-intrinsic-size`
- **説明**: 画面外の要素の描画を CSS だけで省く。仮の大きさを `contain-intrinsic-size` で与える。
- **定義・資料**:
  - `contain-intrinsic-size` はまだ描画していない内容の仮の大きさで、`auto` を付けると最後に描画した大きさを覚えて使う ❓ — [web.dev: content-visibility](https://web.dev/articles/content-visibility)
  - `content-visibility` は Baseline（主要ブラウザで新しく使える）になった ❓ — [web.dev: content-visibility is now Baseline Newly available](https://web.dev/blog/css-content-visibility-baseline)。Safari は 18 から対応 ❓ — [web.dev](https://web.dev/articles/content-visibility) / [Can I use](https://caniuse.com/mdn-css_properties_content-visibility_auto)
  - Safari 18 で、`content-visibility: auto` の要素の中の SVG の `<text>` が描画されないという個人の報告 ❓ — [content-visibility in Safari（ブログ）](https://www.goodreads.com/author_blog_posts/25181600-content-visibility-in-safari)
  - Safari ではスキップ中の内容がページ内検索で見つからないという WebKit の不具合報告がある ❓（検索抜粋のみ。該当する不具合番号は特定できず、候補として [239450](https://bugs.webkit.org/show_bug.cgi?id=239450) と [283846](https://bugs.webkit.org/show_bug.cgi?id=283846) が検索結果に出たが、どちらが該当するかは未確認）
- **OUR MEMORY 適合**: **maybe** — 仮想スクロールを使うなら必須ではない。日付の区切りごとに付ける補助としては有効だが、iOS Safari の実機で描画の抜けがないか確認が要る。〔判断〕

#### 6-4. 遅延読み込み（Lazy loading / `loading="lazy"` / Intersection Observer）
- **日本語**: 「遅延読み込み」「レイジーロード」〔一般知識・出典未取得〕
- **定義・資料**: `loading="lazy"` は Chrome 77、Edge 79、Firefox 75、Safari 15.4 から。最初に見える画像（特に LCP の画像）は既定の `eager` のままにし、重要な画像は `fetchpriority="high"` を使う。非対応のブラウザは属性を無視するだけで害はない ❓ — [web.dev: Browser-level image lazy loading](https://web.dev/articles/lazy-loading-images)
- **Web 実装**: Next.js の Image は既定で遅延読み込み ❓ — [Next.js: Image Component](https://nextjs.org/docs/app/api-reference/components/image)。仮想スクロールでは「画面に入る少し前」に自分で読み込み始める方が細かく制御できる（Intersection Observer の `rootMargin`）〔一般知識・出典未取得〕。
- **OUR MEMORY 適合**: **good** — 仕様の「画面に入る直前に読み込み」と同じ。〔判断〕

#### 6-5. レスポンシブ画像（Responsive images / `srcset` / `sizes`）
- **定義・資料**: Next.js の `sizes` は、生成した `srcset` からどのファイルを選ぶかをブラウザに伝え、`srcset` の作り方も変える。`sizes` がない固定サイズの画像は小さな `srcset`、ある場合は大きな `srcset` になり、`fill` の画像で `sizes` がないとブラウザは画面幅いっぱいと仮定する ❓ — [Next.js: Image Component](https://nextjs.org/docs/app/api-reference/components/image)
- **Web 実装**: ジャスティファイドでは各写真の表示幅が計算で分かるので、`sizes` に実際の幅を入れると、iPhone の高密度画面でも必要以上に大きい画像を読まずに済む〔推論〕。写真・動画のデータは Vercel を通さない方針（CLAUDE.md）なので、Next.js の画像最適化を使わず、R2 に用意した複数サイズを自前の `srcset` で指定する形になる〔推論〕。
- **OUR MEMORY 適合**: **good** — 一覧用（小）・ビューア用（大）・HDR 用の表示用画像の段階を、そのまま `srcset` の候補にする。〔判断〕

#### 6-6. 画像のデコード（`decoding="async"` / `img.decode()`）
- **定義・資料**: 今回、出典を見つけられなかった（→ Gaps）。
- **Web 実装**: `img.decode()` で、デコードが終わってからフェードを始めると、表示の途中でカクつきにくい〔一般知識・出典未取得〕。
- **OUR MEMORY 適合**: **maybe** — 「流れる写真」の入れ替えでは、次の写真を先にデコードしておくと滑らか。〔判断〕

### Inferences
- OUR MEMORY の仕様（50件ずつ・仮想スクロール・月ごとの件数から長さを先に計算）は、Google Photos の Web 版で知られている方式（二次情報）と同じ方向。
- iOS Safari 向けの最小構成は「行単位の仮想スクロール＋遅延読み込み＋正しい `sizes`＋単色の下地」。`content-visibility` や Grid Lanes は必須ではない。
- Next.js の画像最適化は Vercel を経由するため使えない前提で、`srcset` を自前で組むことになる（設計の確認が必要）。

### Gaps
- `decoding="async"` と `img.decode()` の iOS Safari での効果を示す出典は見つからなかった。
- `content-visibility` のページ内検索の不具合の正確な WebKit 不具合番号と、2026年12月時点で直っているかは未確認。
- 数万枚の仮想スクロールを iOS Safari（ホーム画面 PWA）で計測した公開データは見つからなかった。
- Google Photos の Web 版の原文（Medium）は取得できず、技術の詳細は二次要約に頼っている。
