# 09 Floating UI（`@floating-ui/react`・`@floating-ui/dom`）— ふきだし・メニューを、押した物のそばに、画面からはみ出さずに置く
> 出どころ: https://floating-ui.com（この作業の環境からは開けなかった）／ npm（https://www.npmjs.com/package/@floating-ui/react）／ 入れたパッケージの型定義とソース（@floating-ui/react 0.27.20・@floating-ui/dom 1.8.0・@floating-ui/core 1.8.0） 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 「この物のそばに、この板を出す」位置の計算と、開け閉めの操作（重ねる・押す・Esc・外を押す）の道具。見た目は持たない。
- Radix UI と Base UI の中でも位置合わせに使われている（✅ 下の §3）。だから、ふつうのメニューやふきだしは Radix（04）で足りる。
- 自分で使うのを提案するとき: Radix に無い形。**指で出す説明**（Radix の Tooltip は指で開かない）、**写真の押した点から出す板**、**選んだ文字のそば**、セーフエリアに合わせた細かい調整。

## 2. できること（全部）
- **パッケージ**（✅ npm）: `@floating-ui/core`（計算だけ）、`@floating-ui/dom` 1.8.0（ブラウザ用。`computePosition`・`autoUpdate`）、`@floating-ui/react-dom` 2.1.9（React で位置だけ）、`@floating-ui/react` 0.27.20（位置＋操作のフック＋部品）、`@floating-ui/utils`。
- **出す向き（placement）**: `top`・`bottom`・`left`・`right` と、それぞれ `-start`・`-end`（12 通り）。`strategy`: `absolute`・`fixed`。
- **位置の middleware（順に効く小さな計算）**（✅ `@floating-ui/dom` の型）: `offset`（すき間）、`flip`（はみ出すなら反対側へ。`fallbackPlacements`・`fallbackAxisSideDirection`）、`shift`（横にずらす。`limiter: limitShift()`）、`size`（収まる幅・高さを `apply({ availableWidth, availableHeight, elements })` で教える）、`arrow`（矢印）、`autoPlacement`（広い側を自動で。`flip` と一緒に使わない）、`hide`（物が隠れたら消す）、`inline`（折り返した文字のどの行のそばか）。共通の `padding`（上下左右べつべつに書ける）・`boundary`・`rootBoundary`。自作用に `detectOverflow`。
- **`autoUpdate`**（✅ 型）: スクロール・大きさの変化・レイアウトのずれで位置を直す（`ancestorScroll`・`elementResize`・`layoutShift`・`animationFrame` など）。
- **仮の物（virtual element）**（✅ 型）: `{ getBoundingClientRect(), contextElement? }` で、画面の「点」や選んだ文字のそばに出せる。React では `refs.setPositionReference`。
- **React のフック**（✅ `@floating-ui/react` の型）:
  - `useFloating`（`open`・`onOpenChange`・`placement`・`middleware`・`whileElementsMounted: autoUpdate`）→ `refs`・`floatingStyles`・`context`・`middlewareData`・`placement`（実際の向き）・`isPositioned`。`useInteractions` → `getReferenceProps`・`getFloatingProps`・`getItemProps`
  - `useHover`（`delay`・`restMs`・`mouseOnly`＝指を無視・`handleClose: safePolygon()`＝斜めに移っても閉じない）、`useFocus`（`visibleOnly`）、`useClick`（`toggle`・`ignoreMouse`＝マウスでは開かない）、`useDismiss`（`escapeKey`・`outsidePress`・`ancestorScroll`）
  - `useRole`（`tooltip`・`dialog`・`alertdialog`・`menu`・`listbox`・`grid`・`tree`・`select`・`label`・`combobox`。tooltip なら開いている間 `aria-describedby` ✅ ソース）
  - `useListNavigation`（矢印キーで項目へ）、`useTypeahead`（頭文字で項目へ）、`useClientPoint`（マウスについていく）、`useDelayGroup`（説明を続けて見るときの待ちを短く）、`useTransitionStyles`・`useTransitionStatus`（出る・消える動き）
- **部品**（✅ 型）: `FloatingPortal`、`FloatingFocusManager`（`modal` 初期 true・`initialFocus`・`returnFocus` 初期 true・`closeOnFocusOut`）、`FloatingOverlay`（`lockScroll`）、`FloatingArrow`、`FloatingTree`・`FloatingNode`（入れ子のメニュー）、`FloatingList`、`Composite`（矢印キーで動く格子）、`inner`（Select 用）。
- **閉じた理由**（✅ 型）: `onOpenChange(open, event, reason)` の `reason` に `outside-press`・`escape-key`・`click`・`hover`・`focus-out` など。

## 3. 事実（✅/❓）
- 版: react 0.27.20（2026-07-11）、dom 1.8.0、MIT（✅ npm）。react はまだ 0.x なので、版を上げると書き方が変わることがある（判断）。
- React: peerDependencies `react >=17`（✅ npm）。`@floating-ui/react` のファイルの先頭に `"use client"` が**ない**（✅ ファイル）。使うファイルに自分で `'use client'` を書く。Next.js 15/16 の App Router ではそれで動く（判断）。
- 大きさ: `sideEffects: false`（✅）。展開後 react 934KB・dom 174KB（✅ npm。届く量はずっと小さい）。
- Radix との関係（✅ 入れたパッケージ）: Radix の `@radix-ui/react-popper` が `@floating-ui/react-dom` ^2 の `offset`・`shift`・`flip`・`size`・`arrow`・`hide`・`autoUpdate` で位置を決めている。Base UI（`@base-ui/react` 1.9.0）も `@floating-ui/react-dom` ^2.1.9 を使う（✅ npm）。
- iPhone: マウスの「重ねる」がないので、説明は「押す」か「長押し」で（判断）。長押しは iOS の文字選び・メニュー（callout）を止める必要がある（効き方は端末で ❓）。キーボードや拡大のときの位置は ❓。
- 公式サイトの説明は読めなかったので、型とソースにない話（おすすめの組み合わせなど）は ❓。

## 4. 3つのアプリで
- **TS**: 直接は入っていない。radix-ui を通して `@floating-ui/react-dom` 2.1.9・`dom` 1.8.0 が入っている（✅ `node_modules/.pnpm`）。ふつうは Radix の Popover で足りる。タイ語の文の中の 1 語のそばに出す説明（折り返した行）で `inline` が役立つ（判断）。
- **KR**: 入っていない。表やカードの数字（勝率・損益・pips など）の説明を、PC はマウスを重ねて、スマホは押して出す（レシピ 6-1）。MIT・0 円。
- **OM**: 入っていない。写真を長押ししてリアクションを選ぶ小さな板を、押した点から出す（レシピ 6-2）。リアクションの絵は自分たちで描いた色つき（ご決定）。動きは「派手にしない」ので 150ms・0.96→1 まで。長押しだけにせず「⋯」からも（idea-cards）。入れるかは本人が決める。

## 5. 入れ方
```bash
npm i @floating-ui/react      # React（@floating-ui/react-dom も一緒に入る）
npm i @floating-ui/dom        # React なしで使うとき
```

## 6. レシピ

### 6-1 目的: KR の数字の説明 — PC は重ねて、スマホは押して、キーボードはフォーカスで出す
```tsx
'use client';
import { useState, type ReactNode } from 'react';
import {
  useFloating, autoUpdate, offset, flip, shift, useHover, useFocus, useClick, useDismiss, useRole,
  useInteractions, FloatingPortal,
} from '@floating-ui/react';

export function NumberHint({ children, hint }: { children: ReactNode; hint: string }) {
  const [open, setOpen] = useState(false);
  const { refs, floatingStyles, context } = useFloating({
    open, onOpenChange: setOpen, placement: 'top',
    middleware: [offset(8), flip({ padding: 8 }), shift({ padding: 8 })],
    whileElementsMounted: autoUpdate,
  });
  const { getReferenceProps, getFloatingProps } = useInteractions([
    useHover(context, { mouseOnly: true, delay: { open: 300, close: 0 } }), // マウスだけ
    useFocus(context, { visibleOnly: true }),                              // キーボード
    useClick(context, { ignoreMouse: true }),                              // 指で押す・Enter
    useDismiss(context),                                                    // 外を押す・Esc
    useRole(context, { role: 'tooltip' }),                                  // aria-describedby
  ]);
  return (
    <>
      <button type="button" ref={refs.setReference} {...getReferenceProps()}
        className="tabular-nums underline decoration-dotted underline-offset-4">
        {children}
      </button>
      {open && (
        <FloatingPortal>
          <div ref={refs.setFloating} style={floatingStyles} {...getFloatingProps()}
            className="z-50 max-w-64 rounded-md bg-neutral-900 px-2.5 py-1.5 text-xs text-white">
            {hint}
          </div>
        </FloatingPortal>
      )}
    </>
  );
}
```
- 数字を `button` にするので、指でもキーボードでも届く。

### 6-2 目的: OM の写真を長押し → 押した点の上にリアクションの板
```tsx
'use client';
import { useRef, useState, type ReactNode } from 'react';
import {
  useFloating, autoUpdate, offset, flip, shift, useDismiss, useRole, useInteractions,
  useTransitionStyles, FloatingPortal, FloatingFocusManager,
} from '@floating-ui/react';

export function PhotoReactions({ photo, picker, label }: { photo: ReactNode; picker: ReactNode; label: string }) {
  const [open, setOpen] = useState(false);
  const timer = useRef<number | null>(null);
  const start = useRef({ x: 0, y: 0 });
  const box = useRef<HTMLDivElement>(null);
  const reduce = typeof window !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;

  const { refs, floatingStyles, context } = useFloating({
    open, onOpenChange: setOpen, placement: 'top',
    middleware: [offset(12), flip({ padding: 12 }), shift({ padding: 12 })],
    whileElementsMounted: autoUpdate,
  });
  const { getFloatingProps } = useInteractions([useDismiss(context), useRole(context, { role: 'dialog' })]);
  const { isMounted, styles } = useTransitionStyles(context, {
    duration: reduce ? 0 : 150,
    initial: { opacity: 0, transform: 'scale(0.96)' },
  });

  const clear = () => { if (timer.current) window.clearTimeout(timer.current); timer.current = null; };
  return (
    <>
      <div
        ref={box}
        className="select-none [-webkit-touch-callout:none]"
        onContextMenu={(e) => e.preventDefault()}
        onPointerDown={(e) => {
          start.current = { x: e.clientX, y: e.clientY };
          const { x, y } = start.current;
          timer.current = window.setTimeout(() => {
            // 押した点を「仮の物」にする
            refs.setPositionReference({
              getBoundingClientRect: () => DOMRect.fromRect({ x, y, width: 0, height: 0 }),
              contextElement: box.current ?? undefined,
            });
            setOpen(true);
          }, 450);
        }}
        onPointerMove={(e) => { if (Math.hypot(e.clientX - start.current.x, e.clientY - start.current.y) > 10) clear(); }}
        onPointerUp={clear}
        onPointerCancel={clear}
      >
        {photo}
      </div>
      {isMounted && (
        <FloatingPortal>
          <FloatingFocusManager context={context} modal={false} initialFocus={-1}>
            <div ref={refs.setFloating} style={floatingStyles} {...getFloatingProps()} aria-label={label} className="z-50">
              <div style={styles} className="flex gap-1 rounded-full bg-white p-1.5 shadow-[0_8px_30px_rgb(0_0_0/0.12)]">
                {picker /* 自分たちで描いた色つきのリアクション。1 つ 44px 以上のボタン */}
              </div>
            </div>
          </FloatingFocusManager>
        </FloatingPortal>
      )}
    </>
  );
}
```
- 450ms は見本（❓ 端末で決める）。写真のダブルタップ拡大はそのまま。
- `initialFocus={-1}`: 指で開いたときはフォーカスを動かさない（負の数は「最初のフォーカスなし」✅ ソース）。「⋯」から開くときは `refs.setReference` をボタンにして、ふつうにフォーカスを中へ（判断）。

### 6-3 目的: 板を iPhone のセーフエリアと浮いた下タブの内側にとどめる
```tsx
'use client';
import { useEffect, useState } from 'react';
import { flip, offset, shift, size, type Padding } from '@floating-ui/react';

// env() は JS で直接読めないので、隠した要素の padding にして数字で読む
export function useSafePadding(extraBottom = 0): Padding {
  const [p, setP] = useState({ top: 8, right: 8, bottom: 8 + extraBottom, left: 8 });
  useEffect(() => {
    const el = document.createElement('div');
    el.style.cssText =
      'position:fixed;visibility:hidden;pointer-events:none;' +
      'padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)';
    document.body.appendChild(el);
    const read = () => {
      const s = getComputedStyle(el);
      setP({
        top: parseFloat(s.paddingTop) + 8, right: parseFloat(s.paddingRight) + 8,
        bottom: parseFloat(s.paddingBottom) + 8 + extraBottom, left: parseFloat(s.paddingLeft) + 8,
      });
    };
    read();
    window.addEventListener('resize', read);
    return () => { window.removeEventListener('resize', read); el.remove(); };
  }, [extraBottom]);
  return p;
}

// 使い方: 下タブ（高さ 64 + 浮かせた 12）の上で止める
// const pad = useSafePadding(76);
// middleware: [offset(8), flip({ padding: pad }), shift({ padding: pad }),
//   size({ padding: pad, apply({ availableHeight, elements }) {
//     elements.floating.style.maxHeight = `${Math.max(120, availableHeight)}px`; } })]
```
- `size` で収まる高さを上限にすると、長いメニューも画面から出ない。

## 7. 気をつけること・確かめ方
- Radix（04）で足りるときは Radix。同じ画面で両方の Popover を混ぜると Esc の順番がずれることがある（❓）。
- 説明（tooltip）の中にボタンを入れない。入れたいなら `useRole(context, { role: 'dialog' })` と `FloatingFocusManager` の Popover の形に。
- 確かめ方: iPhone のホーム画面アプリで、上下の端・横向き・下タブの近くで板が切れないか。VoiceOver で説明が読まれるか。Tab で開き Esc で閉じ、フォーカスが戻るか。
