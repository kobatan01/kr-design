# 07 Motion（パッケージ `motion`。旧 Framer Motion）— React で「指で動かす・つながって動く」を作る定番
> 出どころ: https://www.npmjs.com/package/motion ／ https://github.com/motiondivision/motion（README・CHANGELOG.md）／ 入れたパッケージの型とソース（motion・framer-motion・motion-dom 15.0.2）／ https://motion.dev/docs/react 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- `motion.div` に「最初・いま・消えるとき」の形を書くだけで動く。指で引く・払う、一覧の写真がそのまま大きくなる（共有要素）、消える物の動きが得意。
- 提案するとき: 写真を開く・閉じる、下に払って閉じる、下から出る板（シート）、タブの中身の入れ替え、指で払うカード。
- 提案しないとき: 押した反応やフェードだけなら CSS で足りる（判断）。1日に何百回も使う所は動かさない（knowledge §3 ✅）。

## 2. できること（全部）
- **宣言の動き**: `initial`・`animate`・`exit`・`transition`、`variants`（名前つきの形。親から子へ伝わり `staggerChildren` で時間差）、`whileHover`・`whileTap`・`whileFocus`・`whileDrag`・`whileInView`・`whilePinch`（✅ 型）。
- **出入り**: `AnimatePresence`（`mode` = `sync`／`wait`（前が消えてから次）／`popLayout`、`initial={false}`、`custom`、`onExitComplete`）。15.0 から消えていく要素に `inert`（押せない・読まれない）を自動で付ける（✅ CHANGELOG）。
- **レイアウトの動き**: `layout`（位置や大きさの変化をなめらかに）、`layoutId`（同じ名前の2つをつなぐ＝共有要素）、`LayoutGroup`、`layoutScroll`、`layoutRoot` など（✅ 型）。
- **指の操作**: `drag`（`"x"`／`"y"`／`true`）、`dragConstraints`（動ける範囲）、`dragElastic`（はみ出しの弾力）、`dragMomentum`、`dragSnapToOrigin`（元へ戻る）、`dragDirectionLock`、`useDragControls`（つまみだけで引く）、`onPan*`、`onTap*`、`press`（`count`・`hold`・`repeat`）、`pinch`（14.11 から。2本指の拡大・回転。`pinchFeatures` が要る）（✅ CHANGELOG・型）。
- **並べ替え**: `Reorder.Group`・`Item`・`Board`。`axis="xy"` で折り返す並び（✅ 型）。キーボード操作は見当たらない（❓）→ 13 dnd kit。
- **ばね・曲線**: `type: "spring"`（`visualDuration`＝見た目の長さ・`bounce`＝弾み、または `stiffness`・`damping`）、`duration`＋`ease`（`[0.32,0.72,0,1]` のような配列）、`inertia`、キーフレーム、`repeat`。
- **動く値（motion value）**: `useMotionValue`・`useTransform`（ある値から別の値を作る）・`useSpring`・`useVelocity`・`useMotionValueEvent` など。React の描き直しなしで動く。
- **スクロール・命令**: `useScroll`（`scrollYProgress`）、`useInView`、`animate()`（要素・値・順番の列）、`useAnimate`、`stagger()`、`motion/mini`（ブラウザの動きの機能だけ）。
- **動きを減らす**: `useReducedMotion()`、`<MotionConfig reducedMotion="user" | "always" | "never">`（既定は `"never"` ✅ ソース）、`transition.reduceMotion`。
- **軽くする**: `LazyMotion`＋`m`（`features` に `domMin`／`domAnimation`／`domDrag`／`domLayout`／`domMax`／`pinchFeatures`、後で読み込む関数も可、`strict`）、`preloadFeatures()`（15.0）。
- **View Transitions**: `motion/react-animate-view` の `AnimateView`。React の `<ViewTransition>` の上で、入る・出る・共有・更新を Motion の曲線で動かす。**React 19.3 以上**（✅ README・ソース）。
- **ほか**: `motion/react-client`（サーバー部品から使う形。先頭に `"use client"` ✅ ファイル）、Vue 版 `motion-v`。

## 3. 事実（✅/❓）
- 版 15.0.2（2026-12-08）、MIT。React・React DOM `^18 || ^19`（✅ npm）。中身は同じ版の `framer-motion`（✅）。
- 15.0.0（2026-11-18）: `layout` と `drag` は必要になってから読み込む（最初の大きさ約 30% 減）。SVG の値を style に書く変更あり（✅ CHANGELOG）。**最初のタップで layout がまだ無いことがある**ので `preloadFeatures()` を先に呼ぶ（✅ 型の説明）。
- Next.js 15/16 の App Router: `"use client"` のファイルで使う（✅ ファイルの作り）。
- 大きさ（gzip。パッケージ内の計測用の束 `size-rollup-*.js` を実測）: `m` だけ 5.6KB、`m`＋`domAnimation` 32.9KB、`m`＋`domMax` 49.1KB、`motion` 48.9KB、`motion/mini` 3.3KB（✅ 実測）。knowledge §3 の数は前の版・別の測り方。
- `reducedMotion="user"` では、位置・大きさ・layout の動きは一瞬で終わり、opacity と色は動く（✅ ソース）。OM の「減らす設定では単純なフェード」と合う。
- `drag="y"` の要素は `touch-action: pan-x` になり、その上で縦スクロールしない（✅ ソース）。
- `info.velocity` は **px/秒**（型の説明は px/ms だがソースは秒で割る ✅）。Vaul の速さ 0.4 を px/ms とみて 400 にした（判断）。
- pinch は2本指・トラックパッド・Safari の `gesture*` イベントを見る（✅ 型）。iPhone のホーム画面アプリ（PWA）で端からの「戻る」スワイプは止められない（❓ idea-cards §11）。
- 有料の追加「Motion+」がある（✅ README に名前だけ）。本体は MIT で無料。更新はとても活発（✅ npm の time）。

## 4. 3つのアプリで
- **いまの状態**: 3つとも入っていない（✅ package.json）。OM は CSS と自作（`Viewer.tsx`・`Sheet.tsx`・`Flow.tsx`・`Movie.tsx`・`Reorder.tsx`）で動いている。
- **OM**（ご決定「派手な動きは使わない」、`docs/phase0/DESIGN_DIRECTION.md` §6: 基本はフェードとゆっくりした移動、180〜320ms、弾まない、写真を開くのは約 280ms、パララックスなし、減らす設定では単純なフェード）。Motion で書くときの値:

| 場面 | 値（`transition`） |
|---|---|
| 写真を開く・閉じる | `{ duration: 0.28, ease: [0.32,0.72,0,1] }`、背景のフェードは出る 0.15 |
| 下に払って閉じる | 距離 25% か速さ 400px/秒で閉じる。戻りは `{ type: "spring", visualDuration: 0.33, bounce: 0 }` |
| シート | 入る `{ duration: 0.5, ease: [0.32,0.72,0,1] }`、出る 0.3 |
| タブの中身 | 出る 0.09、入る 0.16・`ease: [0.23,1,0.32,1]`・0.98→1 |
| 押した反応 | `whileTap={{ scale: 0.97 }}`、0.12（CSS でも可） |

  - 使わない: `bounce` を付けたばね、`whileInView` で次々出す演出、スクロール連動の視差、スタッガー（knowledge §5-2 の「OM: 使わない案」）。
  - **写真の画面はいま別ページ（`/m/[id]`）**で、移ると一覧が消えるので `layoutId` は効かない。選び方（判断）: ① 一覧の上に重ねる形（intercepting route `@modal/(.)m/[id]` か状態で開く）で `layoutId`、② ページのままなら React の `<ViewTransition>` か `AnimateView`（OM は React 19.3.1 で使える）。Safari 27 前は途中で HDR の色が崩れるおそれ（knowledge §3）。
- **KR**: ほぼ動かさない方針（knowledge §3・§7）。数字の色の点滅（Value flash）は CSS で足りるので、Motion は入れない案（判断）。
- **TS**: 単語カードを払う（`drag="x"`＋速さ）、めくる、正誤の揺れ、選択肢の時間差 30〜80ms。`tw-animate-css` で足りない「指で動かす所」だけ（判断）。

## 5. 入れ方
```bash
cd web && npm i motion            # OM（package-lock.json）。KR も npm
pnpm add motion                   # TS（pnpm-lock.yaml）
```
1. 動かす部品のファイルの先頭に `"use client";`、`import { motion, AnimatePresence } from "motion/react"`。
2. アプリ全体を `MotionConfig reducedMotion="user"` で包む（レシピ5）。
3. 軽くするなら `LazyMotion`＋`m`（`motion/react-m`）。`strict` で `motion.*` の混ざりを知らせる。

## 6. レシピ（型は motion 15.0.2 で `tsc --strict` を通した）
**1. 一覧の写真がその場所から写真の画面へ大きくなる（同じページで重ねる形）**
```tsx
"use client";
import { useEffect, useState } from "react";
import { AnimatePresence, motion, MotionConfig, preloadFeatures } from "motion/react";
type Photo = { id: string; thumb: string; full: string; w: number; h: number; alt: string };
const OPEN = { duration: 0.28, ease: [0.32, 0.72, 0, 1] } as const;

export function GridToViewer({ photos }: { photos: Photo[] }) {
  const [openId, setOpenId] = useState<string | null>(null);
  const cur = photos.find((p) => p.id === openId) ?? null;
  useEffect(() => { void preloadFeatures(); }, []); // 最初のタップから動くように
  return (
    <MotionConfig reducedMotion="user" transition={OPEN}>
      <ul className="grid grid-cols-3 gap-0.5">
        {photos.map((p) => (
          <li key={p.id} className="aspect-square">
            <button type="button" aria-label={p.alt} onClick={() => setOpenId(p.id)} className="block size-full">
              {openId !== p.id && <motion.img layoutId={`photo-${p.id}`} src={p.thumb} alt="" className="size-full object-cover" />}
            </button>
          </li>
        ))}
      </ul>
      <AnimatePresence>
        {cur && (
          <motion.div key="viewer" role="dialog" aria-modal="true" aria-label={cur.alt} onClick={() => setOpenId(null)}
            className="fixed inset-0 z-50 flex items-center justify-center bg-[#FDFBF8] p-4"
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0, transition: { duration: 0.15 } }}>
            <motion.img layoutId={`photo-${cur.id}`} src={cur.full} alt={cur.alt}
              style={{ aspectRatio: `${cur.w} / ${cur.h}`, borderRadius: 24 }} className="max-h-full max-w-full object-cover" />
          </motion.div>
        )}
      </AnimatePresence>
    </MotionConfig>
  );
}
```
**2. 写真の画面を下へ払うと閉じる（少しなら戻る。拡大中は払えない）**
```tsx
"use client";
import { motion, useMotionValue, useTransform, type PanInfo } from "motion/react";
export function SwipeDownToClose({ zoomed, onClose, children }: { zoomed: boolean; onClose: () => void; children: React.ReactNode }) {
  const y = useMotionValue(0);
  const bg = useTransform(y, [0, 300], [1, 0.4]); // 引くほど台紙が薄くなる
  const onDragEnd = (_: Event, info: PanInfo) => {
    if (info.offset.y > window.innerHeight * 0.25 || info.velocity.y > 400) onClose();
  };
  return (
    <motion.div className="fixed inset-0 bg-[#FDFBF8]" style={{ opacity: bg }}>
      <motion.div className="size-full" style={{ y }} drag={zoomed ? false : "y"}
        dragConstraints={{ top: 0, bottom: 0 }} dragElastic={{ top: 0, bottom: 0.7 }} dragMomentum={false}
        onDragEnd={onDragEnd}>{children}</motion.div>
    </motion.div>
  );
}
```
**3. 下から出る板（つまみだけで引ける。中はスクロールできる。暗い幕は省略）**
```tsx
"use client";
import { AnimatePresence, motion, useDragControls, type PanInfo } from "motion/react";
const EASE = [0.32, 0.72, 0, 1] as const;
export function BottomSheet({ open, onClose, title, children }: { open: boolean; onClose: () => void; title: string; children: React.ReactNode }) {
  const controls = useDragControls();
  const onDragEnd = (e: Event, info: PanInfo) => {
    const h = (e.target as HTMLElement | null)?.closest<HTMLElement>("[data-sheet]")?.offsetHeight ?? innerHeight;
    if (info.offset.y > h * 0.25 || info.velocity.y > 400) onClose();
  };
  return (
    <AnimatePresence>
      {open && (
        <motion.section data-sheet role="dialog" aria-modal="true" aria-label={title}
          className="fixed inset-x-0 bottom-0 z-50 rounded-t-3xl bg-white pb-[env(safe-area-inset-bottom)]"
          initial={{ y: "100%" }} animate={{ y: 0 }} exit={{ y: "100%", transition: { duration: 0.3, ease: EASE } }}
          transition={{ duration: 0.5, ease: EASE }} drag="y" dragListener={false} dragControls={controls}
          dragConstraints={{ top: 0, bottom: 0 }} dragElastic={{ top: 0, bottom: 1 }} onDragEnd={onDragEnd}>
          <div className="flex h-8 touch-none items-center justify-center" onPointerDown={(e) => controls.start(e)}>
            <span aria-hidden className="h-1.5 w-10 rounded-full bg-black/20" />
          </div>
          <div className="max-h-[80dvh] overflow-y-auto overscroll-contain px-5 pb-6">{children}</div>
        </motion.section>
      )}
    </AnimatePresence>
  );
}
```
**4. グレーの切り替え（セグメント）で、中身を静かに入れ替える**
```tsx
<AnimatePresence mode="wait" initial={false}>
  <motion.div key={tab} role="tabpanel"
    initial={{ opacity: 0, scale: 0.98 }}
    animate={{ opacity: 1, scale: 1, transition: { duration: 0.16, ease: [0.23, 1, 0.32, 1] } }}
    exit={{ opacity: 0, transition: { duration: 0.09 } }}>
    {panels[tab]}
  </motion.div>
</AnimatePresence>
// 白い印の移動は <motion.span layoutId="seg-pill" transition={{ type: "spring", visualDuration: 0.25, bounce: 0 }} />
```
**5. アプリ全体で「視差効果を減らす」を守り、軽く読み込む**
```tsx
"use client"; // components/MotionProvider.tsx。layout.tsx から包む
import { LazyMotion, MotionConfig } from "motion/react";
const load = () => import("./motion-features").then((r) => r.default); // 中身: export default domMax
export function MotionProvider({ children }: { children: React.ReactNode }) {
  return <LazyMotion features={load} strict><MotionConfig reducedMotion="user">{children}</MotionConfig></LazyMotion>;
}
// 自分で動かす所は useReducedMotion() で分ける。例: Memory Movie の 5 秒で 1.04 倍（DESIGN_DIRECTION §6）
// const reduce = useReducedMotion();  animate={reduce ? { opacity: 1 } : { opacity: 1, scale: 1.04 }}
```

## 7. 気をつけること・確かめ方
- 正方形のマスから縦長の写真へ形が変わると、途中で少しゆがんで見えることがある（❓）。実機で見て決める。
- `layoutId` の写真を開いている間、一覧の同じマスは消す（レシピ1）。消さないと2枚に見える。
- 払う操作と2本指の拡大がぶつかる: 拡大中は `drag={false}`（レシピ2）。左右送りを Embla にするなら 12 も見る。
- 確かめ方: iPhone の Safari とホーム画面アプリの両方で「視差効果を減らす」のオン／オフを触る。Playwright なら `page.emulateMedia({ reducedMotion: "reduce" })`（❓ 記憶）。
