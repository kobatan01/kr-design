# 13 dnd kit（`@dnd-kit/core`・`@dnd-kit/sortable` ／ 新しい `@dnd-kit/react`）— 指・マウス・キーボードで持ち上げて並べ替える
> 出どころ: https://www.npmjs.com/package/@dnd-kit/core ・ https://www.npmjs.com/package/@dnd-kit/react ／ https://github.com/clauderic/dnd-kit（README）／ 入れたパッケージの型・ソース・CHANGELOG。公式ドキュメント dndkit.com は開けなかった（❓） 確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 持ち上げる → 動かす → 置く（ドラッグ＆ドロップ）の部品。中心は**並べ替え（sortable）**。キーボード操作と読み上げの知らせが最初から入っている。
- 提案するとき: アルバムの写真の順番、リスト・Wiki の項目、旅行の予定の順（OM）、語順の並べ替え問題（TS）、ダッシュボードのカードの順（KR）。
- 提案しないとき: 数個なら「上へ・下へ」のボタンで足りる（判断）。OM には自作がある（§4）。

## 2. できること（全部）
**2-1. 2つの系統**（✅ npm・型・ソース）

| | いままでの系統（classic） | 新しい系統（new） |
|---|---|---|
| パッケージ | `@dnd-kit/core` 6.3.1・`sortable` 10.0.0・`utilities` 3.2.2・`modifiers` 9.0.0 | `@dnd-kit/react` 0.5.3（中に `dom`・`abstract`・`state`・`collision`・`geometry`）＋`helpers` |
| 最後の版 | 2024-12-05（core） | 2026-10-31。2024-06 から 45 回、1.0 前 |
| 大きさ（gzip 実測） | 16.4KB（core＋sortable＋utilities） | 39.3KB（react＋sortable＋helpers） |
| 指の長押し | 自分で `TouchSensor` に `delay` を書く | 既定で、指は 250ms・ぶれ 5px の長押し、マウスは 200ms か 5px 動いたら（つまみの上なら即） |
| 動きを減らす設定 | 扱いなし（ソースを検索） | キーボードで動かすときの動きを止める |

**どちらを選ぶか（判断）**: いまは **classic を第一候補**（使い方が固まっている、2.4 分の 1 の大きさ、例が多い）。ただし 2 年新しい版がなく、リポジトリの README は new だけを説明している（✅）ので、いつか new へ移ることになる。new は 1.0 前で使い方が変わりうる。

**2-2. classic でできること**（✅ 型）
- `DndContext`: `sensors`、`collisionDetection`（重なりの判定。`closestCenter`・`closestCorners`・`rectIntersection`・`pointerWithin`）、`modifiers`、`autoScroll`（端で自動スクロール。既定で有効）、`accessibility`（`announcements`・`screenReaderInstructions`）、`cancelDrop`、`onDragStart`／`Over`／`End`／`Cancel`、`onDragPending`・`onDragAbort`（6.3.0。長押しの途中の見た目を出せる ✅ CHANGELOG）。
- センサー（入力の見張り役）: `PointerSensor`・`MouseSensor`・`TouchSensor`・`KeyboardSensor`。始める条件 `activationConstraint` は `{ distance, tolerance }`（何 px 動いたら）か `{ delay, tolerance }`（何 ms 押したら）。`KeyboardSensor` は 6.3.1 から Tab でも終わる（✅ CHANGELOG）。
- `DragOverlay`: 持ち上げた物の写しを一番上に出す（`position: fixed` ✅ ソース）。`dropAnimation`・`zIndex`。ほかに `useDraggable`・`useDroppable`・`useDndMonitor`。
- sortable: `SortableContext`、`useSortable`（`setActivatorNodeRef`＝つまみ、`transform`・`transition`・`isDragging`）、並べ方 `verticalListSortingStrategy`・`horizontalListSortingStrategy`・`rectSortingStrategy`（格子）・`rectSwappingStrategy`、`arrayMove`、`sortableKeyboardCoordinates`。並び替わる動きの既定は 200ms・`ease`（✅ ソース）。
- modifiers（動きの制限）: `restrictToVerticalAxis`・`restrictToHorizontalAxis`・`restrictToParentElement`・`restrictToWindowEdges`・`snapCenterToCursor`・`createSnapModifier` など。utilities は `CSS.Transform.toString`。

**2-3. new でできること**（✅ 型）
- `DragDropProvider`（`sensors`・`plugins`・`modifiers`）、`useDraggable`・`useDroppable`・`useSortable`（`@dnd-kit/react/sortable`。`index`・`group`・`handle`）、`DragOverlay`、`useDragDropMonitor`。`@dnd-kit/helpers` の `move`・`swap`。プラグイン `Accessibility`（読み上げ）・`AutoScroller`・`Feedback`・`PreventSelection`。modifiers `RestrictToVerticalAxis`・`RestrictToElement` など。並び替わる動き 250ms・`cubic-bezier(0.25,1,0.5,1)`（✅ ソース）。

## 3. 事実（✅/❓）
- どれも MIT（✅ npm）。peer は classic が React `>=16.8`、new が `^18 || ^19`（✅ npm）。classic を React 19.1〜19.3 で動かしたときの不具合は今回は試していない（❓）。
- パッケージに `"use client"` はない（✅ ファイル）。使う部品のファイルに書く。
- iPhone の Safari: classic の `TouchSensor` は Safari で `preventDefault()` が効くための仕掛けを持つ（✅ ソースの説明）。`PointerSensor` を指で使うには要素に `touch-action: none` が要り、その上はスクロールできない（❓ ドキュメントを開けず）。だから写真の格子は `MouseSensor`＋`TouchSensor`（長押し）にする（判断）。
- 写真の長押しで iPhone の「画像を保存」などのメニューが出ることがある。`-webkit-touch-callout: none`・`select-none`・`<img draggable={false}>` を付ける（判断）。
- 読み上げの既定は英語（「Picked up draggable item …」 ✅ ソース）。日本語に差し替える（レシピ3）。
- iPhone のホーム画面アプリ（PWA）では振動で知らせられない（❓ idea-cards §11）。長押しが決まった瞬間は見た目で伝える（少し浮かせる・影）（判断）。

## 4. 3つのアプリで
- **いまの状態**: 3つとも入っていない（✅ package.json）。
- **OM**: 自作の `Reorder.tsx`（つまみ ≡ で入れ替え、矢印キーで1つずつ）を `Albums.tsx`・`AlbumDetail.tsx` で使っている（✅ ファイル）。dnd kit が役に立つのは**正方形3列の格子で、長押しで持ち上げ、置く先が見える**並べ替え（レシピ1）。リスト・Wiki・旅行の予定はつまみ式（レシピ2）。
  - ご決定「派手な動きは使わない」: 持ち上げは 1.03〜1.05 倍＋影だけ、置く動きは 220ms・弾まない（レシピ1）。並び替わる動き（200ms）はそのままでよい（判断）。
- **TS**: 語順の並べ替え問題。折り返すなら `rectSortingStrategy`。キーボードで解けることと日本語の読み上げが大事（判断）。new の例はレシピ4。
- **KR**: ダッシュボードのカードの順。誤って動かさないよう「並べ替える」ボタンで入るモードにする（判断）。順番は Supabase に保存（無料の範囲）。

## 5. 入れ方
```bash
cd web && npm i @dnd-kit/core @dnd-kit/sortable @dnd-kit/utilities   # classic（OM・KR は npm）
npm i @dnd-kit/modifiers                                               # 縦だけ・枠の中だけ にしたいとき
pnpm add @dnd-kit/react @dnd-kit/helpers                               # new（TS は pnpm）
```
- 並べる物には変わらない `id`（文字列）を付ける。配列の番号を `id` にしない。
- 順番の保存は置いたとき（`onDragEnd`）に1回だけ。

## 6. レシピ（型は classic 6.3.1・new 0.5.3 で `tsc --strict` を通した）
**1. アルバムの写真の並べ替え（正方形3列）: 指は 250ms の長押しで持ち上がり、ふつうのスクロールはそのまま**
```tsx
"use client";
import { useState } from "react";
import { DndContext, DragOverlay, KeyboardSensor, MouseSensor, TouchSensor, closestCenter, useSensor, useSensors,
  type DragEndEvent, type UniqueIdentifier } from "@dnd-kit/core";
import { SortableContext, arrayMove, rectSortingStrategy, sortableKeyboardCoordinates, useSortable } from "@dnd-kit/sortable";
import { CSS } from "@dnd-kit/utilities";
import { announcementsJa, instructionsJa } from "./dnd-ja"; // レシピ3
type Photo = { id: string; thumb: string; alt: string };

function Tile({ photo, index }: { photo: Photo; index: number }) {
  const { setNodeRef, attributes, listeners, transform, transition, isDragging } = useSortable({ id: photo.id });
  return (
    <li ref={setNodeRef} {...attributes} {...listeners} aria-label={`${index + 1} 番目の写真`}
      style={{ transform: CSS.Translate.toString(transform), transition }}
      className={`aspect-square select-none [-webkit-touch-callout:none] ${isDragging ? "opacity-30" : ""}`}>
      <img src={photo.thumb} alt={photo.alt} draggable={false} className="size-full object-cover" />
    </li>
  );
}

export function SortablePhotoGrid({ initial, onSave }: { initial: Photo[]; onSave: (ids: string[]) => void }) {
  const [items, setItems] = useState(initial);
  const [active, setActive] = useState<UniqueIdentifier | null>(null);
  const sensors = useSensors(
    useSensor(MouseSensor, { activationConstraint: { distance: 5 } }),
    useSensor(TouchSensor, { activationConstraint: { delay: 250, tolerance: 5 } }),
    useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates }),
  );
  const onDragEnd = ({ active: a, over }: DragEndEvent) => {
    setActive(null);
    if (!over || a.id === over.id) return;
    const next = arrayMove(items, items.findIndex((p) => p.id === a.id), items.findIndex((p) => p.id === over.id));
    setItems(next);
    onSave(next.map((p) => p.id));
  };
  const lifted = items.find((p) => p.id === active);
  return (
    <DndContext sensors={sensors} collisionDetection={closestCenter} onDragStart={(e) => setActive(e.active.id)}
      onDragEnd={onDragEnd} onDragCancel={() => setActive(null)}
      accessibility={{ announcements: announcementsJa(items.map((p) => p.id)), screenReaderInstructions: instructionsJa }}>
      <SortableContext items={items.map((p) => p.id)} strategy={rectSortingStrategy}>
        <ul className="grid grid-cols-3 gap-0.5">{items.map((p, i) => <Tile key={p.id} photo={p} index={i} />)}</ul>
      </SortableContext>
      <DragOverlay dropAnimation={{ duration: 220, easing: "cubic-bezier(0.23,1,0.32,1)" }}>
        {lifted ? <img src={lifted.thumb} alt="" className="aspect-square size-full scale-105 rounded-xl object-cover shadow-lg" /> : null}
      </DragOverlay>
    </DndContext>
  );
}
```
**2. チェックリストの並べ替え: 右のつまみ（≡）だけで動かす。文字の所を押してもチェックだけ**
```tsx
// DndContext に modifiers={[restrictToVerticalAxis, restrictToParentElement]}、
// sensors は PointerSensor（{ distance: 4 }）＋KeyboardSensor、strategy は verticalListSortingStrategy
function Row({ item, onToggle }: { item: Item; onToggle: () => void }) {
  const { setNodeRef, setActivatorNodeRef, attributes, listeners, transform, transition, isDragging } = useSortable({ id: item.id });
  return (
    <li ref={setNodeRef} style={{ transform: CSS.Transform.toString(transform), transition }}
      className={`flex min-h-14 items-center gap-3 rounded-2xl bg-white px-4 ${isDragging ? "relative z-10 shadow-md" : ""}`}>
      <label className="flex flex-1 items-center gap-3">
        <input type="checkbox" checked={item.done} onChange={onToggle} className="size-5" />
        <span className={item.done ? "text-black/40 line-through" : ""}>{item.text}</span>
      </label>
      <button type="button" ref={setActivatorNodeRef} {...attributes} {...listeners}
        aria-label={`「${item.text}」の順番を変える`} className="grid size-11 touch-none place-items-center text-black/40">≡</button>
    </li>
  );
}
```
- つまみだけ `touch-none` なので、行のほかの所ではスクロールできる。OM ではつまみの絵を `icons.tsx` に（判断）。

**3. 読み上げを日本語に（何番目から何番目へ）**
```ts
// dnd-ja.ts
import type { Announcements, ScreenReaderInstructions, UniqueIdentifier } from "@dnd-kit/core";
export const instructionsJa: ScreenReaderInstructions = {
  draggable: "持ち上げるにはスペースキーを押します。矢印キーで動かし、もう一度スペースキーで置きます。やめるときは Escape キーです。",
};
export function announcementsJa(ids: UniqueIdentifier[], names: Record<string, string> = {}): Announcements {
  const pos = (id: UniqueIdentifier) => ids.indexOf(id) + 1;
  const name = (id: UniqueIdentifier) => names[String(id)] ?? `${pos(id)} 番目の項目`;
  return {
    onDragStart: ({ active }) => `${name(active.id)}を持ち上げました。いま ${pos(active.id)} 番目、全 ${ids.length} 件です。`,
    onDragOver: ({ active, over }) => (over ? `${name(active.id)}は ${pos(over.id)} 番目の位置です。` : undefined),
    onDragEnd: ({ active, over }) => (over ? `${name(active.id)}を ${pos(over.id)} 番目に置きました。` : `${name(active.id)}を元の位置に戻しました。`),
    onDragCancel: ({ active }) => `並べ替えをやめました。${name(active.id)}は ${pos(active.id)} 番目のままです。`,
  };
}
```
- OM・TS は文言を言語ファイル（next-intl）から出す（タイ語も）。ここは形の見本。

**4. new（`@dnd-kit/react`）での語順問題（TS）: 指は既定で長押し 250ms**
```tsx
"use client";
import { useState } from "react";
import { DragDropProvider } from "@dnd-kit/react";
import { useSortable } from "@dnd-kit/react/sortable";
import { move } from "@dnd-kit/helpers";
function Word({ id, index }: { id: string; index: number }) {
  const { ref, isDragging } = useSortable({ id, index });
  return <li ref={ref} className={`rounded-full bg-white px-4 py-2 ${isDragging ? "opacity-60" : ""}`}>{id}</li>;
}
export function WordOrder({ words }: { words: string[] }) {
  const [items, setItems] = useState(words);
  return (
    <DragDropProvider onDragEnd={(e) => { if (!e.canceled) setItems((prev) => move(prev, e)); }}>
      <ul className="flex flex-wrap gap-2">{items.map((w, i) => <Word key={w} id={w} index={i} />)}</ul>
    </DragDropProvider>
  );
}
```
- 同じ単語が2回出るなら `id` を単語にしない。読み上げの日本語化は `Accessibility` プラグインの `announcements`（❓ 未試行）。

## 7. 気をつけること・確かめ方
- 長押しが短いとスクロールのつもりで持ち上がり、長いと気づかれない。実機で 200〜350ms を試す。持ち上がる前に `onDragPending` で少し縮めると分かりやすい（判断）。
- 確かめ方: iPhone の実機で、スクロール・長押し・端に運んで自動スクロール。キーボードで Tab→Space→矢印→Space。VoiceOver で日本語の知らせが読まれるか。
