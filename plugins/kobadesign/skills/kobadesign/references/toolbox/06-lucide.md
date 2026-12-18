# 06 Lucide（`lucide-react`）— 線でそろった、たくさんのアイコンを React の部品として使う
> 出どころ: https://lucide.dev ／ npm `lucide-react`（https://www.npmjs.com/package/lucide-react）／ 入れたパッケージのファイル（lucide-react 1.89.0 の `LICENSE`・`dist/lucide-types.d.ts`・`dist/esm/Icon.mjs`・`context.mjs`・`DynamicIcon.mjs`・`shared/src/build/*`） 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 24×24 の線のアイコン集。`<Search />` のように 1 つずつ読み込む。太さ・大きさ・色をそろえやすい。
- 提案するとき: KR・TS で「ボタンや一覧に印を足したい」「絵文字の代わり」のとき。
- **OM では「提案」だけ**: OM のメインのアイコンは自分たちで描いた色つき（ご決定 2026-12-10。アイコン集は使わない）。Lucide を出すなら、小さな UI の印（‹ 戻る、⋯、検索、閉じる）に限る案として出し、採るかは本人が決める。しかも OM には自前の線アイコン `web/src/components/icons.tsx` がすでにあるので、入れなくても足りる。

## 2. できること（全部）
- **アイコンの数**（✅ 入れたパッケージを数えた）: 2,181 種類。古い名前などの別名を含めると 2,506 の名前（別名だけのファイル 325）。各アイコンは `Heart`・`HeartIcon`・`LucideHeart`（`lucide-react.prefixed.d.ts`）の 3 つの名前で読み込める。
- **props**（✅ `lucide-types.d.ts`・`Icon.mjs`）:
  - `size`（初期 24）・`color`（初期 `currentColor`＝文字の色に合わせる）・`strokeWidth`（初期 2）
  - `nonScalingStroke`: 大きさを変えても線の太さが変わらない（`vector-effect="non-scaling-stroke"` を付ける ✅ ソース）
  - `absoluteStrokeWidth`: **古い（deprecated）。`nonScalingStroke` を使う**（✅ 型の注記）
  - `className`（`lucide lucide-heart` に足される ✅）、ほかの SVG の属性すべて、`ref`
- **初期の形**（✅ `defaultAttributes.mjs`）: `viewBox="0 0 24 24"`・`fill="none"`・`stroke="currentColor"`・線の端と角は丸（round）。
- **読み上げ（アクセシビリティ）**（✅ `hasA11yProp.mjs`・`buildLucideIconNode.mjs`）: `aria-*`・`role`・`title` のどれも渡さないと、自動で `aria-hidden="true"`（飾りとして読まない）。意味を持たせたいときは `aria-label` と `role="img"` を渡す。ふつうはボタンの側に名前を付ける。
- **まとめて初期値を決める `LucideProvider`**（✅ `context.mjs`）: `size`・`color`・`strokeWidth`・`absoluteStrokeWidth`・`nonScalingStroke`・`className` を、中のアイコン全部の初期値にする。
- **名前で出す `DynamicIcon`**（✅ `lucide-react/dynamic`）: `<DynamicIcon name="heart" fallback={…} />`。読み込みが終わるまでは `fallback`（なければ何も出ない ✅ ソース）。名前の一覧 `iconNames`、`dynamicIconImports` もある。
- **自分のアイコンを同じ形で**（✅ 型）: `createLucideIcon(name, iconNode)`、または `<Icon iconNode={…} />`。
- **全部をまとめた `icons`**（✅ 型の export）: `import { icons } from 'lucide-react'` で名前から引けるが、全部がアプリに入る（判断）。
- **読み込み方**（✅ package.json の exports）: `lucide-react`（ふつう）、`lucide-react/icons/heart`（1 つのファイルを直接）、`lucide-react/dynamic`、`lucide-react/dynamicIconImports`。

## 3. 事実（✅/❓）
- 版 1.89.0、2026-12-08 更新（✅ npm）。更新はとても速い（アイコンが毎週のように増える ❓）。
- ライセンス: **ISC**（✅ npm・LICENSE）。ただし Feather から来たアイコン（`x`・`search`・`chevron-left`・`more-horizontal`・`plus` など、LICENSE に一覧）は **MIT**（Cole Bemis）も付く（✅ LICENSE）。どちらも無料で商用可。著作権表示を残す（判断: パッケージの LICENSE がそのまま残るので、ふつうに入れれば足りる）。
- React: peerDependencies `^16.5.1 || … || ^19.0.0`（✅ npm）。`Icon.mjs` の先頭に `"use client"`（✅）。Next.js の App Router のサーバー部品からも `import` できる（判断）。
- 大きさ: `sideEffects: false`、アイコンごとの ESM ファイル（✅）。使ったアイコンだけ入る（判断）。展開後 37MB は入れる道具の大きさで、届く量ではない（✅ npm の unpackedSize）。Next.js がこのパッケージの読み込みを自動で軽くする設定を持つ（❓ `optimizePackageImports` の初期一覧、未確認）。
- `DynamicIcon` は読み込み後に出るので、ちらつく。決まったアイコンはふつうの import にする（判断）。
- iPhone の Safari・ホーム画面アプリ: ただの SVG なので問題はない（判断）。

## 4. 3つのアプリで
- **KR（入っている）**: `lucide-react` ^1.31.0（入っているのは 1.31.0）。`.tsx` 20 ファイルで使用（✅ grep）。最新は 1.89.0。1.x の中では名前の変更や `absoluteStrokeWidth` の古い扱いに注意（上げるときは `npm run build` で確かめる）。
- **TS（入っている）**: `lucide-react` 1.48.0。`.tsx` 226 ファイルで使用（✅ grep）。`components.json` も `iconLibrary: lucide`。「絵文字をアイコンに使わない」決まりの受け皿。
- **OM（入っていない）**: メインのアイコンは自分たちで描いた色つき（ご決定）。いまは `icons.tsx` に自前の線アイコン 18 個（ChevronDown・ChevronLeft・ChevronRight・Search・Cloud・Heart・More・Plus・Check・Arrow・Hdd・Close・Expand・PlayTri・Play・Pause・Upload・Stack）。線の太さは 1.5〜1.6、`aria-hidden`・`focusable=false` 付き（✅ ファイル）。
  - **提案（未決定）**: 足りない小さな印が増えたときだけ、Lucide を `strokeWidth={1.5}` で使う。下タブ・カテゴリー・リアクションなどのメインのアイコンには使わない。

## 5. 入れ方
```bash
npm i lucide-react        # KR・TS は入っている。OM は本人の OK が出たときだけ
```
```tsx
import { ChevronLeft, Ellipsis, Search, X } from 'lucide-react';
```
- 「⋯」は `Ellipsis`（別名 `MoreHorizontal`）。「‹」は `ChevronLeft`、閉じるは `X`（✅ `icons/ellipsis.mjs` などのファイル）。

## 6. レシピ

### 6-1 目的: アプリ中のアイコンの大きさと線の太さをそろえる（入れ物を 1 つにする）
```tsx
'use client';
import { LucideProvider, type LucideIcon } from 'lucide-react';
import type { ReactNode } from 'react';

// 1) 根っこで初期値を決める（layout の中の client 部品で包む）
export function IconDefaults({ children }: { children: ReactNode }) {
  return <LucideProvider size={20} strokeWidth={1.75}>{children}</LucideProvider>;
}

// 2) 大きさは 3 段だけ。数字を画面ごとにばらばらに書かない
const SIZES = { sm: 16, md: 20, lg: 24 } as const;

export function AppIcon({ icon: I, size = 'md', className }: { icon: LucideIcon; size?: keyof typeof SIZES; className?: string }) {
  // 文字の色に合わせる（currentColor）。読み上げでは読まない（aria-hidden は自動）
  return <I size={SIZES[size]} nonScalingStroke className={className} />;
}
```
- KR は 1.75 前後、TS は 2、OM（使うなら）は 1.5 で `icons.tsx` の線と合わせる（判断）。

### 6-2 目的: アイコンだけのボタンに、読み上げの名前と 44px の押せる広さを付ける
```tsx
'use client';
import { ChevronLeft, Ellipsis, X } from 'lucide-react';
import type { LucideIcon } from 'lucide-react';

export function IconButton({ icon: I, label, onClick, tone = 'plain' }: {
  icon: LucideIcon; label: string; onClick: () => void; tone?: 'plain' | 'onPhoto';
}) {
  return (
    <button
      type="button"
      aria-label={label}           // 名前はボタンに。言語ファイルから渡す
      onClick={onClick}
      className={
        'relative grid size-11 place-items-center rounded-full ' +   // 44×44 の押せる広さ
        'active:scale-[0.97] motion-reduce:active:scale-100 focus-visible:outline-2 ' +
        (tone === 'onPhoto' ? 'bg-white/90 text-ink shadow-sm' : 'text-current')
      }
    >
      <I size={20} strokeWidth={1.75} />
    </button>
  );
}

// 使い方（KR・TS）
// <IconButton icon={ChevronLeft} label={t('back')} onClick={back} />
// <IconButton icon={Ellipsis} label={t('more')} onClick={openMenu} tone="onPhoto" />
// <IconButton icon={X} label={t('close')} onClick={close} />
```
- 見た目を 32px の丸にしたいときも、押せる広さは 44px のまま（外側の `size-11` は透明にして、中に `size-8` の丸を置く）。
- `title` を付けると自動の `aria-hidden` が外れる（✅ ソース）。ボタンに名前があるなら、アイコンには何も付けない。

### 6-3 目的: KR の損益を「色だけで伝えない」（印＋文字＋色）
```tsx
import { TrendingDown, TrendingUp } from 'lucide-react';

export function Pnl({ value, fmt }: { value: number; fmt: (n: number) => string }) {
  const up = value >= 0;
  const I = up ? TrendingUp : TrendingDown;
  return (
    <span className={`inline-flex items-center gap-1 tabular-nums ${up ? 'text-emerald-600' : 'text-red-600'}`}>
      <I size={16} strokeWidth={2} />
      <span>{up ? '+' : '−'}{fmt(Math.abs(value))}</span>
    </span>
  );
}
```
- 色の見分けがつきにくい人にも、矢印の向きと「＋／−」で伝わる（判断。WCAG の「色だけに頼らない」）。KR は「祝わない」ので、大きくしたり動かしたりしない。

## 7. 気をつけること・確かめ方
- OM では、メインのアイコン（下タブ・カテゴリー・リアクション）に Lucide を使わない（ご決定）。小さな印に使う案も、本人の OK の前に入れない。
- ほかのサービスのロゴは OM の画面に使わない。いまの版に github・instagram などのロゴのファイルは見当たらない（✅ 入れたパッケージ）。
- `import * as Icons` や `icons` を使うと全部入る。1 つずつ名前で import する。
- 上げるとき: 名前が変わったアイコンは別名で残ることが多い（別名ファイル 325 ✅）が、なくなる名前もありうる（❓）。`tsc` で確かめる。
- 確かめ方: VoiceOver でボタンが「戻る、ボタン」のように名前で読まれるか。Playwright なら `getByRole('button', { name: … })` で見つかるか。iPhone の大きさで 44px あるか。
