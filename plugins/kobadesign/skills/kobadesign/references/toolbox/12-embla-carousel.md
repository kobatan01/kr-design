# 12 Embla Carousel（`embla-carousel-react`＋プラグイン）— 指で左右に送る「仕組みだけ」の部品。見た目は自分で作る
> 出どころ: https://www.npmjs.com/package/embla-carousel-react ／ https://github.com/davidjerleke/embla-carousel ／ 入れたパッケージの型とソース（8.6.0。9.0.0-rc04 も `npm pack`）／ https://ui.shadcn.com/r/styles/new-york-v4/carousel.json 確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 横（または縦）に並べた物を、指に吸い付くように送る。止まる位置（スナップ）、ループ、勢いで流す動きが正確。見た目・ボタン・点・読み上げは**何も付いていない**（headless＝見た目なし）。
- 提案するとき: 写真の画面で次の写真へ、単語カードを1枚ずつ、横に流れるサムネイルの帯。
- 提案しないとき: 横に並べてスクロールさせるだけなら CSS の `scroll-snap` で足りる（追加 0KB。判断）。

## 2. できること（全部）
- **設定（options）と既定値**（✅ ソース）: `align`（`"center"`／`"start"`／`"end"`／関数）、`axis`（`"x"`／`"y"`）、`direction`（`"ltr"`／`"rtl"`）、`loop`（false）、`dragFree`（false。勢いで流れてスナップしない）、`dragThreshold`（10px）、`containScroll`（`"trimSnaps"`／`"keepSnaps"`／false。端の余白の扱い）、`slidesToScroll`（1／`"auto"`）、`skipSnaps`（false。強く払うと飛ばす）、`duration`（25。ms ではない。距離を割る数で、大きいほどゆっくり）、`startIndex`（0）、`inViewThreshold`（0）、`active`、`breakpoints`（メディアクエリごとに設定を変える）、`watchDrag`・`watchResize`・`watchSlides`・`watchFocus`（true。false か関数で止める・自分で決める）、`container`・`slides`。
- **API（命令）**（✅ 型）: `scrollTo(i, jump)`・`scrollNext`／`Prev`・`canScrollNext`／`Prev`・`selectedScrollSnap`・`previousScrollSnap`・`scrollSnapList`・`scrollProgress`・`slidesInView`・`slideNodes`・`reInit(options, plugins)`・`plugins()`・`destroy`・`on`／`off`／`emit`・`internalEngine`。
- **出来事**（✅ 型）: `init`・`reInit`・`select`（止まる先が変わった）・`scroll`・`settle`（止まった）・`resize`・`pointerDown`・`pointerUp`・`slidesChanged`・`slidesInView`・`slideFocus`・`destroy`。
- **プラグイン**（✅ 型・ソース。版は 8.6.0、wheel-gestures だけ 8.1.0）:
  - `embla-carousel-autoplay`: 1枚ずつ自動で送る。`delay` 4000ms、`playOnInit`、`stopOnInteraction`（true）、`stopOnFocusIn`（true）、`stopOnMouseEnter`、`stopOnLastSnap`。命令 `play`・`stop`・`reset`・`isPlaying`・`timeUntilNext`。出来事 `autoplay:play`／`stop` など。
  - `embla-carousel-auto-scroll`: 止まらずに流れ続ける。`speed` 2、`direction`、`startDelay` 1000ms、`stopOnInteraction`（true）、`stopOnFocusIn`、`stopOnMouseEnter`。命令 `play(delay)`・`stop`・`isPlaying`。出来事 `autoScroll:play`／`stop`。
  - `embla-carousel-fade`: 横に滑らず、ふわっと入れ替わる。
  - `embla-carousel-auto-height`: 高さを今の1枚に合わせる。
  - `embla-carousel-class-names`: 状態のクラスを付ける（`snapped`・`inView`・`draggable`・`dragging`・`loop`）。
  - `embla-carousel-wheel-gestures`: トラックパッドやホイールで送る（`forceWheelAxis`・`target`）。
- **自分で作るもの**: 前へ・次へのボタン、点（ドット）、サムネイルとの連動、遅れて読み込む画像、読み上げ（レシピ1・3）。
- **shadcn/ui の carousel** は Embla を包んだもの（依存 `embla-carousel-react` ✅ レジストリ）。`role="region"`・`aria-roledescription="carousel"`・左右キー・読み上げ用の英語「Previous slide」「Next slide」入り（✅ コード）。→ 03 shadcn/ui。

## 3. 事実（✅/❓）
- `embla-carousel-react` 8.6.0（2025-04-04）、MIT。中の `embla-carousel` は依存なし。peer は React `^16.8〜^19`（✅ npm）。安定版は 1 年半以上同じだが、次の版 9 の RC が 2026-01〜10 に 4 回出ている（`next` タグ 9.0.0-rc04、2026-10-08 ✅ npm）。
- **9 で名前が変わる**（✅ rc04 の型）: `startIndex`→`startSnap`、`watchDrag`→`draggable`、`watchSlides`→`slideChanges`、`scrollTo`→`goTo`、`scrollNext`→`goToNext`、`selectedScrollSnap`→`selectedSnap`、`canScrollNext`→`canGoToNext` など。新しいプラグイン `embla-carousel-accessibility`（`slideAriaLabel`・`dotButtonAriaLabel`・`liveRegionContent` など読み上げを作る）と `embla-carousel-ssr`。いまは 8.6.0 で書く（判断）。
- 大きさ（esbuild で束ねて gzip、React は別。✅ 実測）: 本体＋React 用 8.1KB、autoplay・auto-scroll・fade を足して 10.6KB。
- Next.js App Router: パッケージに `"use client"` はない（✅ ファイル）。`useEmblaCarousel` は `"use client"` のファイルで使う。
- 指: **2本目の指が触れたら送りをやめる**（✅ ソース `touches.length >= 2`）ので2本指の拡大と共存しやすい。拡大後の1本指の移動は送りと取り合うので `watchDrag` の関数で止める（関数が true のとき動く ✅ ソース。レシピ1）。
- 動きを減らす設定: 8.6.0 のコードに prefers-reduced-motion の扱いはない（✅ ソースを検索）。自動で送る・流すプラグインは自分で止める（レシピ2）。
- 使いやすさ: 読み上げ・キーボードは付いていない（✅ 型）。5 秒より長く自動で動く物には止める手段が要る（✅ WCAG 2.2.2、idea-cards §5）。`aria-roledescription` の作り方は WAI-ARIA の作法（❓ 未確認。shadcn も同じ形 ✅）。
- iPhone のホーム画面アプリ（PWA）: 左端からの「戻る」スワイプは止められない（❓ idea-cards §11）。写真の画面の左端を少し空ける（判断）。

## 4. 3つのアプリで
- **いまの状態**: 3つとも入っていない（✅ package.json）。
- **OM**:
  - **写真の画面の左右送り**: いまは `Viewer.tsx` の自作（払うと `/m/[id]` を置き換える）。Embla なら指に吸い付き、前後の写真が見えながら送れる。拡大（`ZoomOverlay.tsx`）中は送らない。`duration` 25〜35 で落ち着かせる（判断）。
  - **ホームの上の写真の流れ**: いまは `Flow.tsx` が 6 秒ごとに約 0.8 秒で入れ替え、**横に滑らせない**（`docs/phase0/DESIGN_DIRECTION.md` §6 と `Flow.tsx` の説明 ✅）。auto-scroll（流れ続ける帯）は**このご決定とぶつかる**ので、ホームの上には使わない。置き換えるなら fade＋autoplay（`delay: 6000`）（判断）。
  - **Memory Movie**: いまは `Movie.tsx` の自作（ゆっくり拡大＋クロスフェード）。Embla は要らない（判断）。
- **TS**: 単語カードを1枚ずつ見る（レシピ3）。`components.json` があるので `shadcn add carousel` で入れて、英語の読み上げを日本語に直すのが早い。覚えた／まだを指で払って決める操作は Embla ではなく 07 Motion の `drag`（判断）。
- **KR**: 使いどころは少ない。取引の記録の画像を左右に見る程度（判断）。

## 5. 入れ方
```bash
cd web && npm i embla-carousel-react                    # OM（KR も npm）
npm i embla-carousel-autoplay embla-carousel-fade        # 使うプラグインだけ。版を本体とそろえる
pnpm dlx shadcn@latest add carousel                      # TS（shadcn の部品として入る）
```
- 形は「外枠（`ref`・`overflow-hidden`）＞中の列（`flex`）＞1枚（`flex-[0_0_100%] min-w-0`）」。1枚の幅は CSS で決める。

## 6. レシピ（型は 8.6.0 で `tsc --strict` を通した）
**1. 写真の画面: 左右に払って次の写真へ。下のサムネイルと連動し、拡大中は送らない。画像は前後1枚だけ読む**
```tsx
"use client";
import { useCallback, useEffect, useRef, useState } from "react";
import useEmblaCarousel from "embla-carousel-react";
type Photo = { id: string; src: string; thumb: string; alt: string };

export function PhotoSwiper({ photos, startIndex, zoomed }: { photos: Photo[]; startIndex: number; zoomed: boolean }) {
  const zoomedRef = useRef(zoomed);
  useEffect(() => { zoomedRef.current = zoomed; }, [zoomed]);
  const [mainRef, main] = useEmblaCarousel({ startIndex, duration: 30, watchDrag: () => !zoomedRef.current });
  const [thumbRef, thumbs] = useEmblaCarousel({ containScroll: "keepSnaps", dragFree: true });
  const [index, setIndex] = useState(startIndex);
  const onSelect = useCallback(() => {
    if (!main) return;
    const i = main.selectedScrollSnap();
    setIndex(i);
    thumbs?.scrollTo(i);
  }, [main, thumbs]);
  useEffect(() => {
    if (!main) return;
    onSelect();
    main.on("select", onSelect).on("reInit", onSelect);
    return () => { main.off("select", onSelect).off("reInit", onSelect); };
  }, [main, onSelect]);
  return (
    <div className="flex h-dvh flex-col bg-[#FDFBF8]">
      <div ref={mainRef} className="min-h-0 flex-1 overflow-hidden" role="region" aria-roledescription="carousel" aria-label="写真">
        <div className="flex h-full touch-pan-y">
          {photos.map((p, i) => (
            <div key={p.id} role="group" aria-roledescription="slide" aria-label={`${i + 1} / ${photos.length}`}
              className="flex min-w-0 flex-[0_0_100%] items-center justify-center">
              <img src={Math.abs(i - index) <= 1 ? p.src : undefined} alt={p.alt} draggable={false}
                className="max-h-full max-w-full object-contain" />
            </div>
          ))}
        </div>
      </div>
      <div ref={thumbRef} className="overflow-hidden px-2 py-3">
        <div className="flex gap-1">
          {photos.map((p, i) => (
            <button key={p.id} type="button" onClick={() => main?.scrollTo(i)} aria-label={`${i + 1} 枚目を見る`}
              aria-current={i === index} className={`size-14 flex-[0_0_auto] overflow-hidden rounded-lg ${i === index ? "ring-2 ring-black" : "opacity-60"}`}>
              <img src={p.thumb} alt="" draggable={false} className="size-full object-cover" />
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
```
**2. ゆっくり流れる写真の帯: 触れたら止まる。止める／流すボタンつき。「視差効果を減らす」では流さない**
```tsx
"use client";
import { useEffect, useState, useSyncExternalStore } from "react";
import useEmblaCarousel from "embla-carousel-react";
import AutoScroll from "embla-carousel-auto-scroll";
const Q = "(prefers-reduced-motion: reduce)";
const useReduce = () => useSyncExternalStore(
  (cb) => { const m = matchMedia(Q); m.addEventListener("change", cb); return () => m.removeEventListener("change", cb); },
  () => matchMedia(Q).matches, () => true);

export function CalmStrip({ photos }: { photos: { id: string; thumb: string; alt: string }[] }) {
  const reduce = useReduce();
  const [ref, api] = useEmblaCarousel({ loop: true, dragFree: true },
    [AutoScroll({ speed: 0.4, startDelay: 1500, playOnInit: false, stopOnInteraction: true })]);
  const [playing, setPlaying] = useState(false);
  useEffect(() => {
    const auto = api?.plugins().autoScroll;
    if (!api || !auto) return;
    if (!reduce) auto.play();
    const sync = () => setPlaying(auto.isPlaying());
    sync();
    api.on("autoScroll:play", sync).on("autoScroll:stop", sync);
    return () => { api.off("autoScroll:play", sync).off("autoScroll:stop", sync); };
  }, [api, reduce]);
  const toggle = () => { const a = api?.plugins().autoScroll; if (!a) return; if (a.isPlaying()) a.stop(); else a.play(0); };
  return (
    <section aria-label="最近の写真" className="relative">
      <div ref={ref} className="overflow-hidden">
        <div className="flex gap-2 touch-pan-y">
          {photos.map((p) => <img key={p.id} src={p.thumb} alt={p.alt} draggable={false} className="aspect-square w-28 flex-[0_0_auto] rounded-2xl object-cover" />)}
        </div>
      </div>
      <button type="button" onClick={toggle} className="absolute right-2 bottom-2 min-h-11 rounded-full bg-white/90 px-3 text-sm font-bold">
        {playing ? "止める" : "流す"}
      </button>
    </section>
  );
}
```
**3. 単語カード（TS）: 前へ・次へ・点に日本語の読み上げ名。いま何枚目かを静かに知らせる**
```tsx
// 上の 2 つと同じ形で api を受け取り、select で i（いまの番号）と can（前後に送れるか）を更新しておく
<section role="region" aria-roledescription="carousel" aria-label="単語カード"
  onKeyDown={(e) => { if (e.key === "ArrowLeft") api?.scrollPrev(); if (e.key === "ArrowRight") api?.scrollNext(); }}>
  {/* 1 枚ごとに role="group" aria-roledescription="slide" aria-label={`${n + 1} / ${cards.length}`} aria-hidden={n !== i} */}
  <button type="button" onClick={() => api?.scrollPrev()} disabled={!can.prev} aria-label="前のカード" className="size-11"><ChevronLeft aria-hidden /></button>
  {cards.map((c, n) => (
    <button key={c.id} type="button" onClick={() => api?.scrollTo(n)} aria-label={`${n + 1} 枚目へ`}
      aria-current={n === i ? "true" : undefined} className="grid size-11 place-items-center">
      <span className={`size-2 rounded-full ${n === i ? "bg-foreground" : "bg-foreground/25"}`} />
    </button>
  ))}
  <button type="button" onClick={() => api?.scrollNext()} disabled={!can.next} aria-label="次のカード" className="size-11"><ChevronRight aria-hidden /></button>
  <p aria-live="polite" className="sr-only">{`${i + 1} 枚目、全 ${cards.length} 枚`}</p>
</section>
```
- 点は見た目 8px でも、押せる所は 44px（`size-11`）にする（knowledge §5-3 ✅）。アイコンは lucide の `ChevronLeft`・`ChevronRight`（TS の決まり）。

## 7. 気をつけること・確かめ方
- `useEmblaCarousel` の `api` は最初 `undefined`。出来事の登録は `useEffect` で、外すのも忘れない（レシピ1・2）。
- 自動で送る・流すときは、止めるボタン、触れたら止まる、減らす設定では止める、の3つをそろえる（レシピ2）。
- 9 に上げるときは §3 の名前の変更を全部直す。accessibility プラグインで自作の読み上げを置き換えられるか試す（判断）。
- 確かめ方: iPhone の実機で、払う・2本指で拡大・左端からの戻る、を順に試す。VoiceOver で「何枚目」が読まれるか。Playwright で「次のカード」ボタンを押して読み上げ用の文が変わるか。
