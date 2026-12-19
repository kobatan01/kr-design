# 参考サイト（本人の一覧 2026-12-10）

本人の言葉: 「これらのサイトは、開発方法を制限するためのものではありません。幅広いデザイン知識、UI パターン、操作方法、画面構成、アニメーションなどの選択肢を知るための参考資料です。」

- ✏️ 2026-12-18 から: まず SKILL.md の「索引」を検索する。ここのサイトは、索引で足りないときに、安い手伝い役（Haiku）に 1〜3 ページだけ読ませる。
- 説明のひとことは Claude の知識で書いたもの（❓）。開いたときに違っていたら直す。
- 「許可」の列: クラウドの環境「MEMORY APP」で読めるように許可したか（2026-12-10）。ほかの環境では、本人に「許可するドメイン」への追加を頼む。
- ログインが要るサイト・自動アクセスを断るサイトは、回り道をしない。読めなかったと書いて、ほかの資料で考える。

## UI/UX の専門知識

| サイト | どんなときに | 許可 |
|---|---|---|
| https://www.nngroup.com/ | 使いやすさの研究・原則、用語集（UI Elements Glossary） | ✅ |
| https://uxpatterns.dev/ | UI パターンごとの使いどころ・作り方 | ✅ |
| https://lawsofux.com/ | UX の法則（Hick・Fitts・Doherty など）を手早く引く | ✅ |
| https://www.interaction-design.org/ | UX の教材・用語の百科事典 | ✅ |
| https://www.uxdesigninstitute.com/ | UX/UI の解説記事、用語集（100 UI Design Terms） | ✅ |

## UI パターン・部品

| サイト | どんなときに | 許可 |
|---|---|---|
| https://ui-patterns.com/ | UI パターンの図鑑（問題 → 解決のかたち） | ✅ |
| https://uigarage.net/ | 実際のアプリの画面の例 | ✅ |
| https://www.nicelydone.club/ | 実際のアプリの画面・操作の流れの例 | ✅ |
| https://ui.shadcn.com/ | React と Tailwind の部品集（作り方の見本） | ✅ |
| https://www.radix-ui.com/primitives | 使いやすさ（キーボード・読み上げ）を備えた部品の土台 | ✅ |

## デザインシステム

| サイト | どんなときに | 許可 |
|---|---|---|
| https://m3.material.io/ | Google の Material Design 3（Android の考え方・動きの値） | ✅ |
| https://developer.apple.com/design/human-interface-guidelines/ | Apple の HIG（iPhone の考え方・大きさ・動き） | ✅ |
| https://fluent2.microsoft.design/ | Microsoft の Fluent 2（Windows・PC の画面） | ✅ |
| https://carbondesignsystem.com/ | IBM の Carbon（データの多い画面・表） | ✅ |
| https://atlassian.design/ | Atlassian（仕事の道具の画面） | ✅ |
| https://polaris.shopify.com/ | Shopify の Polaris（管理画面・文の書き方） | ✅（別のアドレスに移ると読めないことがある） |

## 実際のアプリ・デザインの事例

| サイト | どんなときに | 許可 |
|---|---|---|
| https://mobbin.com/ | 実際のアプリの画面・操作の流れの大きな見本帳（ログインが要るところが多い） | ✅ |
| https://pageflows.com/ | 実際のアプリの操作の流れ（動画・画面） | ✅ |
| https://dribbble.com/ | デザイナーの作品（見た目のアイデア。実際のアプリでないものも多い） | ✅ |
| https://www.behance.net/ | 作品集（ブランド・画面の提案） | ✅ |
| https://www.saasframe.io/ | 仕事の道具（SaaS）の画面の例 | ✅ |

## アニメーション・操作の反応

| サイト | どんなときに | 許可 |
|---|---|---|
| https://rive.app/ | 動くイラスト・UI の動きを作る道具 | ✅ |
| https://lottiefiles.com/ | Lottie の動く素材と道具（素材ごとにライセンスを確かめる） | ✅ |
| https://gsap.com/ | JavaScript で動きを作る道具 | ✅ |
| https://easings.net/ | 動きの速さの変わり方（イージング）の一覧 | ✅ |
| https://animista.net/ | CSS の動きの見本 | ✅ |

## アクセシビリティ（だれでも使えること）

| サイト | どんなときに | 許可 |
|---|---|---|
| https://www.w3.org/WAI/ | Web のアクセシビリティの公式（WCAG） | ✅ |
| https://www.w3.org/WAI/ARIA/apg/ | 部品ごとの、だれでも使える作り方（APG） | ✅ |
| https://www.a11yproject.com/ | アクセシビリティのチェックリスト | ✅ |

## 道具（部品・ライブラリ）の公式リポジトリ（本人の一覧 2026-12-10）

本人が「kobadesign にくみこんでほしい」と挙げた 17 個。中身は `toolbox/` にまとめた。ここを開くのも、上の「ふだんは開かない」と同じ。版や使い方を確かめるときは、まず `npm view <パッケージ名>` と、入れたパッケージの中のファイルで確かめる（サイトを開かずにすむ）。

| 番号 | 道具 | 公式 | 本人のひとこと |
|---|---|---|---|
| 01 | UI UX Pro Max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | デザインシステムを自動で作る |
| 02 | Excalidraw | https://github.com/excalidraw/excalidraw | 手描き風のワイヤーフレーム（✏️ ラフには使わない） |
| 03 | shadcn/ui | https://github.com/shadcn-ui/ui | 完成済みの部品を自分好みに直す |
| 04 | Radix UI | https://github.com/radix-ui/primitives | 誰でも操作しやすい部品 |
| 05 | Tailwind CSS | https://github.com/tailwindlabs/tailwindcss | 画面サイズに合わせたレイアウト |
| 06 | Lucide | https://github.com/lucide-icons/lucide | 線のそろったアイコン |
| 07 | Motion | https://github.com/motiondivision/motion | レイアウトと操作の動き |
| 08 | Magic UI | https://github.com/magicuidesign/magicui | 光る枠などの動く UI |
| 09 | Floating UI | https://github.com/floating-ui/floating-ui | ツールチップやポップアップの位置合わせ |
| 10 | cmdk | https://github.com/dip/cmdk | 検索できるコマンドメニュー |
| 11 | Sonner | https://github.com/emilkowalski/sonner | トースト通知 |
| 12 | Embla Carousel | https://github.com/davidjerleke/embla-carousel | スワイプできるギャラリー |
| 13 | dnd kit | https://github.com/clauderic/dnd-kit | カードをドラッグで並べ替え |
| 14 | Recharts | https://github.com/recharts/recharts | 動くグラフ |
| 15 | Storybook | https://github.com/storybookjs/storybook | 部品の状態を一覧で確認 |
| 16 | axe-core | https://github.com/dequelabs/axe-core | アクセシビリティの問題を見つける |
| 17 | Playwright | https://github.com/microsoft/playwright | 複数のブラウザでテスト |

- 本人の一覧の URL は途中で切れていた。上の URL は、npm の登録情報（repository 欄）と照らして Claude が補った（✅ 2026-12-10 `npm view`）。UI UX Pro Max は npm にないので、`toolbox/01-ui-ux-pro-max.md` で確かめた結果を見る。
- cmdk だけは、npm の登録情報がまだ前の場所（https://github.com/pacocoursey/cmdk ）を指している。本人の一覧は dip/cmdk。リポジトリが移ったと思われる（❓）。

## 部品・動き・エフェクトの見本（本人の一覧 2026-12-18。派手系も入れる）

- 「索引」の列: ✅ ＝ shadcn の目録に入っているのを見た（`registries.tsv` で探せる）。❓ ＝ 入っているか未確認（`grep -i 名前 registries.tsv` で確かめる）。× ＝ shadcn 形式でない（手伝い役に見に行かせる）。
- 「AI で読める入口」: サイトを開かずに中身を取れる所。ここがあるサイトは安く調べられる。
- 有料の部分があるものは「有料あり」。月 0 円のプロジェクトでは、無料の部分だけを使う。

| サイト | どんなもの | 索引 | AI で読める入口 | 有料 |
|---|---|---|---|---|
| https://ui.shadcn.com/ | React 部品の土台。部品屋さんの目録（registries.json）もここ | ✅ | `/r/registries.json`、各部品の JSON | 無料 |
| https://21st.dev/ | 世界中の作者の React 部品の大きな置き場 | 別の索引（`21st.tsv`） | `/llms.txt`、各ページの `.md` | 一部 |
| https://ui.aceternity.com/ | 目を引く動きの React 部品 | ✅（@aceternity） | `/registry/{name}.json` | 有料あり（Pro） |
| https://magicui.design/ | そのまま差し込める動く部品（光る枠など） | ❓ | shadcn レジストリ | 有料あり（Pro） |
| https://motion-primitives.com/ | 高度な操作と動きの部品（Motion 製） | ❓ | shadcn レジストリ | ❓ |
| https://www.beui.dev/ | 動く部品（Dynamic Island・Morphing Modal など）。React Native 版もある | ✅（@beui） | shadcn レジストリ、21st.dev | 一部 |
| https://uiarc.dev/ | 落ち着いた動きの部品とブロック（Arc UI） | ❓（@arc かも） | shadcn レジストリ、MCP | 一部 |
| https://evilcharts.com/ | shadcn＋Recharts の動くグラフ | ✅（@evilcharts） | `/r/{name}.json` | 無料（MIT） |
| https://affectui.com/ | AI の画面向けの部品・動き | ✅（@affectui） | shadcn レジストリ | 有料あり（Pro） |
| https://boardui.com/ | ダッシュボード・AI の画面向けの部品 | ❓ | Claude 用のスキルあり（BoardUI/boardui） | ❓ |
| https://kobra.systems/ | shadcn に似たモダンな部品 | ❓ | 独自の CLI（npx kobra add） | ❓ |
| https://bencho.dev/ | 操作の反応のブロックと、操作音（合成した音） | × | GitHub（cabralorenzo/bencho）、MCP（Pro） | 有料あり（Pro） |
| https://transitions.dev/ | コピーできる CSS の動き（カードの伸び縮み・数字のめくり・成功のチェック・エラーの揺れ） | × | GitHub（オープンソース） | 無料 |
| https://jiro.build/ | アニメーション部品 1200 以上、AI 向けの頼み方つき（本人の一覧の説明。未確認） | ❓ | ❓ | ❓ |
| https://uiverse.io/ | だれでも投稿できる HTML/CSS の部品、数千点 | × | ❓ | 無料 |
| https://component.gallery/ | 同じ部品を、いろいろな会社のデザインシステムで比べられる | × | ❓ | 無料 |
| https://spline.design/ | 3D を作ってサイトに埋め込む道具 | × | 書き出したコード・埋め込み | 有料あり |
| https://unicorn.studio/ | 動くエフェクト・没入感のある背景を作る道具 | × | 埋め込み | 有料あり |

## 作品集・テンプレート・素材・道具（本人の一覧 2026-12-19。Haiku の手伝い役が各トップページ 1 枚だけ見て確かめた）

- どれも shadcn の索引には入っていない（× ＝ 手伝い役に見に行かせる）。✅ は手伝い役が確かめたこと、❓ は確かめられなかったこと。

| サイト | どんなもの | 種類 | AI で読める入口 | 有料 |
|---|---|---|---|---|
| https://designbookmark.com/m | 動きのついた UI 部品の集まり。見本と一部のコードは無料 | 部品 | AI 向けの頼み方のコピーだけ | 一部 |
| https://slidshift.com/ | 発表用スライド約 1,180 枚を 45 の分類で集め、Figma や AI に写せる | テンプレート | MCP（試験版） | 一部 |
| https://shotreel.app/ | 画像や短い動画を、ブラウザでくり返し再生の動画にする道具 | 道具 | なし | 一部 |
| https://neaticons.com/ | 6 つの描き方・約 8,800 点のアイコン | 素材 | MCP、npm（@neaticons/react） | 一部 |
| https://modulify.ai/templates | AI でサイトを作る Modulify の、作り済みのサイトの見本 | テンプレート | ❓ | 無料 |
| https://modulify.ai/ | 文章で頼むと、サイトやウェブアプリを AI で作って公開する | 道具 | ❓ | ❓ |
| https://wedoflow.com/ | Webflow 用のデザインテンプレートの販売 | テンプレート | なし | 有料 |
| https://landdding.com/ | ウェブデザインの作品を毎日紹介し、投票で評価し合う | 作品集 | ❓ | 一部（PRO） |
| https://motionin.design/ | 物理の動き（落ちる・はねる など）のついたウェブの区画。AI に貼る頼み方つき | 部品 | ❓ | 一部 |
| https://wonderlist.design/ | Figma で作ったサイトのテンプレート約 130 種の買い切り販売 | テンプレート | なし | 有料 |
| https://theinternetdesigns.com/ | X と Pinterest から集めた UI デザインの参考例 | 作品集 | GitHub へのリンクだけ | ❓ |
| https://godly.website/ | ランディングページの作品集として有名。2026-12-19 に見たときは recent.design へ転送された（転送先は ❓） | 作品集 | ❓ | ❓ |
| https://scrolltide.co/ | スクロールで動くウェブのテンプレートと、AI に貼る頼み方 | テンプレート | MCP のページあり（中身は ❓） | 一部（買い切り） |

- 使い分け: **見た目の方向を探す**ときは作品集（landdding・theinternetdesigns・godly）、**動きを探す**ときは designbookmark・motionin・scrolltide、**アイコン**は neaticons、**発表資料**は slidshift。テンプレートの販売サイトは、形を見るだけにして中身を写さない。
