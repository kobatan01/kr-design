# 「AI っぽい」を抜く・速報とランキングの借り先（2026-12-15 KR EDGE で調べた）

本人「AI ぽい」（仮想トレードアイランドの最初の見本: 濃い紺・ミント色の丸いボタン・頭文字の丸い顔・円のグラデーションのロゴ・光る線）。

## AI っぽく見える型
- 紫〜青のグラデ・どこにでも光・半透明・全部同じ角丸・同じ大きさのカード 3 つ・小さな丸いバッジ・中央寄せ ✅ https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list
- 頭文字の丸いアバター・決まりきったトースト・全部「下からふわっ」・きれいに丸めた数字 ✅ 同上
- 中身のない見出し・空 / 読み込み / エラーの画面がない・動きの長さが全部同じ ✅ https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c
- 本当の原因は部品の不ぞろい（角丸・アイコン・影・ボタンの高さ） ✅ https://dev.to/kiwibreaksme/why-ai-generated-uis-look-off-and-the-one-principle-that-fixes-it-4j20
- 同じ初期設定（Inter・shadcn・Lucide・Tailwind）から来る ✅ https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh
- 直し方: まず字を変える・強い色は 1 つで役割の名前・光は 1 か所・角丸は役割ごと・大きさの違う箱・数字は端数のまま ✅（上の 2 つ）

## 速報・ランキングの良い例（借りる考え方）
- Flashscore: 1 分 1 本の棒が時計どおりに伸びる（生きている感じは色でなく刻み）✅ https://www.flashscore.com/news/momentum/W82o7eCa/
- Strava: 1 位の種類を複数（速さの王冠と、回数の月桂冠）✅ https://dcrainmaker.com/2020/06/strava-legends-feature.html
- Duolingo: 似たペースの 30 人の組・昇格と降格・全員の順位は見せない ✅ https://blog.duolingo.com/duolingo-leagues-leaderboards/
- Clash Royale: 順位を表でなく道の上の場所で ✅ https://supercell.com/en/games/clashroyale/blog/release-notes/new-update-feature-enter-the-trophy-road
- eToro: 利益と並べてリスク点数とまねしている人数 ✅ https://www.which.co.uk/news/article/will-copying-someone-elses-investments-make-you-better-off-advNh8r7dYMT
- Robinhood: 桁が回って替わる数字（Ticker）✅ https://github.com/robinhood/ticker
- JRA-VAN: 急な変化だけ知らせる（全部は光らせない）✅ https://jra-van.jp/dlb/sft/lib/jv_odds_visualizer.html

## 形を借りられる現実の物
- 番付表: 上の位ほど字が大きい・600 人以上を紙 1 枚・東西 ✅ https://en.wikipedia.org/wiki/Banzuke
- 新聞の株価欄: 罫線の表・△▼・白抜き＝年初来の高値安値の更新 ✅ https://media.rakuten-sec.net/articles/-/5365
- 競馬新聞の馬柱: 1 頭を縦の柱にして最近の成績を積む ✅ https://allabout.co.jp/gm/gc/424531/
- パチンコの保留変化: 青→緑→紫→赤→金→虹と段で上がる・途中も楽しませる ✅ https://altema.jp/pachimo/egarupan3horyu

## 動き
- ふつう 100〜150ms・大事な変化 200〜300ms ✅（ban-list）。順位の入れ替えは FLIP（例 750ms で減速）✅ https://github.com/joshwcomeau/react-flip-move
- 振動: 成功は終わったとき、衝撃ははまったとき、長い振動は意味が薄れる ✅ Apple HIG playing-haptics。Web の振動は触った直後だけ ✅ MDN
- 注意: Robinhood は 2021 年に取引の紙吹雪を批判でやめた ✅ https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html

## そこから出した 4 方向（KR EDGE `docs/game/fort/proto-02-directions.html`）
1 本家の形を磨く（字・朱 1 色・点の顔・表彰台） 2 紙面（株価欄×番付） 3 電光掲示板 4 リーグの道
