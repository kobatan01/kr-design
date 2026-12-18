# 11 Sonner（`sonner`）— 画面の端に短く出る「お知らせ」（トースト）を 1 行で出す
> 出どころ: npm https://www.npmjs.com/package/sonner ／ 型・ソース・CSS（`npm pack sonner@2.0.8`）／ https://sonner.emilkowal.ski ／ https://github.com/emilkowalski/sonner ／ shadcn の包み https://ui.shadcn.com/r/styles/new-york-v4/sonner.json　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- `<Toaster />` を 1 つ置けば、どこからでも `toast('保存しました')` で出せる。重なり・自動で消える・指で払う・「元に戻す」ボタン・読み込み中→成功の切り替えまで入っている。
- 提案するとき: 「消したあとに『元に戻す』を出したい」「保存やアップロードの結果を知らせたい」「失敗したらその場で『もう一度』」。
- 3 つのアプリとも、自作のトーストがもう動いている（§4）。**入れかえる理由があるときだけ**提案する（判断）。

## 2. できること（全部）
- **出し方**（✅ 型）: `toast(文)`、`toast.success` / `.error` / `.warning` / `.info` / `.loading` / `.message`、`toast.custom((id) => <JSX/>)`（中身を全部自作）、`toast.promise(約束, { loading, success, error, description, finally })`、`toast.dismiss(id?)`（消す。id なしで全部）、`toast.getToasts()` / `getHistory()`、`useSonner()`（いま出ている一覧）。
- **1 つずつの設定**（✅ ExternalToast）: `id`（**同じ id で出すと中身を差しかえ**＝更新 ✅ ソース）、`description`、`duration`（`Infinity` で消えない）、`action` / `cancel`（`{ label, onClick }`。押すと閉じる。`onClick` で `event.preventDefault()` すると閉じない ✅）、`icon`、`closeButton`、`dismissible`（`false` で払えない）、`onDismiss` / `onAutoClose`、`richColors`、`invert`、`position`、`className` / `classNames` / `style` / `unstyled`、`actionButtonStyle` / `cancelButtonStyle`、`toasterId`（どの Toaster に出すか）、`testId`。
- **Toaster の設定**（✅ ToasterProps と既定値）: `position`（6 か所。既定 `bottom-right`）、`richColors`（成功は緑・失敗は赤の地）、`expand`（重ねずに広げる）、`visibleToasts`（既定 3）、`closeButton`、`duration`（既定 4000ms）、`gap`（既定 14px）、`offset`（既定 24px）・`mobileOffset`（幅 600px 以下で。既定 16px。数・文字・`{ top, right, bottom, left }`）、`swipeDirections`（払える向き）、`theme`（`light` 既定・`dark`・`system`）、`toastOptions`（全部の既定。`classNames` の口は toast・title・description・actionButton・cancelButton・closeButton・icon・content・loader・success・error・info・warning・loading・default）、`icons`、`dir`（`rtl` も）、`hotkey`（既定 `Alt+T` でお知らせへ移る）、`invert`、`id`（Toaster を複数）、`className` / `style`（`--width` 既定 356px も変えられる）、`containerAriaLabel`・`customAriaLabel`。
- **動き**（✅ CSS）: 下から 400ms で入る、後ろのは 5% ずつ小さく重なる、マウスを乗せると広がる、45px 払うと消える。
- **時間が止まる**（✅ ソース）: マウスを乗せている・触っている・タブが裏にあるあいだは、消えるまでの時間が進まない。読み込み中のトーストは自動では消えない。
- `toast.promise` は、`fetch` の答えが `ok` でないときも失敗として扱う（✅ ソース）。戻り値に `unwrap()`（元の約束の結果）。

## 3. 事実（✅/❓）
- 版 2.0.8（2026-08-09）、MIT（✅ npm）。その前は 2.0.7（2025-08-02）＝ゆっくり続いている（✅）。
- React 18・19（✅ peerDependencies）。配る JS の頭に `'use client'`（✅）。`<Toaster />` はサーバー部品の layout に置いてよい（判断）、`toast()` はクライアントから。
- 大きさ: 展開 174KB（✅ npm）、esbuild で縮めて 34KB・gzip 9.6KB（CSS 込み、React を除く。自分で測った ✅）。CSS は読み込み時に `<head>` へ差しこまれる（✅ ソース）。`dist/styles.css` もある。
- **使いやすさ**（✅ ソース）: 入れ物は `<section aria-live="polite" aria-relevant="additions text">`。名前は既定で英語 "Notifications alt+T"、閉じるボタンは "Close toast" → `containerAriaLabel`・`toastOptions.closeButtonAriaLabel` を言語ファイルから。失敗も polite（読み上げは割りこまない）。KR の自作は失敗を `assertive` にしている（✅）→ 失敗の知らせ方は比べて決める。時間で消える物は大事な知らせに使わない（判断。消えない帯に）。
- **動きを減らす設定**（✅ CSS）: `prefers-reduced-motion` で動きと移り変わりを全部止める。
- **iPhone・PWA**: 安全な余白（`safe-area-inset`）は見ない（✅ ソースに無し）→ `mobileOffset` に `calc(… + env(safe-area-inset-bottom))` を自分で入れる（文字はそのまま CSS 変数になる ✅）。払う操作は `touch-action: none` で受ける（✅）。
- 書体: Toaster 自身に `font-family: ui-sans-serif, system-ui…` が付く（✅）→ アプリの書体は `font-sans` を当て直す。
- shadcn の `sonner.tsx`（✅ レジストリ）: lucide のアイコン 5 つと `--normal-bg` などをテーマの色につなぐ包み。**`next-themes` が要る**（3 アプリとも入っていない ✅）。

## 4. 3つのアプリで
- **いまの状態**: 3 つとも入っていない（✅ package.json）。それぞれ自作がある。
  - **OM**（✅ `web/src/components/Toast.tsx`・`lib/store.ts`）: 1 つだけ出す。下のタブの上 `bottom: calc(84px + env(safe-area-inset-bottom))`、PC は `bottom-20` でサイドバー分 `pl-[268px]`、写真を開いているときは `calc(20px + …)`。3 秒、「元に戻す」付きは 6 秒。`aria-live="polite"`。いまの見た目は `bg-charcoal`・角 2px・13px・240ms のフェード（案3 の前の形）。
  - **KR**（✅ `src/components/ui/toast-provider.tsx`）: 最大 3 つ、成功 5 秒、**失敗は自動で消さない**、元に戻すボタン、lucide のアイコン。コメントに「外部ライブラリを入れず自作（依存を増やさない）」とある → **Sonner はこの方針とぶつかる**。
  - **TS**（✅）: Claude に聞くボタンの 5 秒のお知らせ、タイ文字の書体ボタンの短い表示など、場所ごとの自作。
- **OM で使うなら**（判断）: 案3 の黒いカプセル（`bg-ink` #171513・白い文字・Zen Kaku Gothic New）、タブの上、1 つずつ、「元に戻す」は 6 秒（3 秒では短いという調べ ❓ `docs/reports/UIの配置と動きのパターン.md`）。下から 400ms の入り方は「派手な動きは使わない」に近いか本人と相談。いまの 240ms のフェードに合わせるなら CSS で上書き（レシピ 1 の注）。
- **KR**（判断）: いまの自作で足りている。複数の画面で読み込み中→成功の切り替えや `promise` が増えたら検討。
- **TS**（判断）: 散らばった自作を 1 つにまとめたいとき。shadcn で入れるなら `next-themes` を外した包みに直す。

## 5. 入れ方
- OM・KR: `npm i sonner`。layout に `<Toaster … />` を 1 つ。`toast` は `'use client'` のファイルから。
- TS: `pnpm dlx shadcn@latest add sonner`（`components/ui/sonner.tsx`）。`next-themes` を入れないなら `useTheme` の行を消して `theme="light"` に。

## 6. レシピ（sonner 2.0.8 の型で `tsc` を通した ✅）

### 1) OM: 黒いカプセル・下のタブの上・安全な余白つき（Toaster の置き方）
```tsx
'use client';
import type React from 'react';
import { Toaster } from 'sonner';
import { useTranslations } from 'next-intl';
const SAFE = 'env(safe-area-inset-bottom)';

export function OmToaster({ viewer = false }: { viewer?: boolean }) {
  const t = useTranslations('common');
  return (
    <Toaster
      position="bottom-center"
      visibleToasts={1}
      duration={3000}
      style={{ '--width': '560px' } as React.CSSProperties}
      offset={{ bottom: 80 }}
      mobileOffset={{ bottom: viewer ? `calc(20px + ${SAFE})` : `calc(84px + ${SAFE})`, left: 20, right: 20 }}
      swipeDirections={['bottom']}
      containerAriaLabel={t('notifications')}
      toastOptions={{
        unstyled: true,
        closeButtonAriaLabel: t('close'),
        classNames: {
          toast: 'font-sans inset-x-0 mx-auto flex w-fit! max-w-[560px] items-center gap-3 rounded-full bg-ink py-1 pl-5 pr-1 text-[14px] leading-[1.5] text-white shadow-lg',
          title: 'py-2',
          actionButton: 'min-h-11 rounded-full px-4 font-bold text-white underline underline-offset-4',
        },
      }}
    />
  );
}
```
```css
/* globals.css: PC ではサイドバー（268px）の分だけ右に。Sonner の CSS は後から入るので html を足して強くする */
@media (width >= 75rem) {
  html [data-sonner-toaster][data-x-position='center'] { left: calc(50% + 134px); }
}
/* （好みで）いまの OM と同じ 240ms に */
html [data-sonner-toast] { transition-duration: 240ms; }
```
- `w-fit!`: 幅 600px 以下では Sonner が横いっぱいの幅を付ける（✅ CSS）ので、Tailwind 4 の後ろの「!」（`!important`。4.3.5 で出力を確かめた ✅）で文字の幅に戻す。
- `viewer` は写真を開いているとき（タブが消える）。文言はすべて言語ファイルから。

### 2) OM: ゴミ箱へ・重複をまとめた あとに「元に戻す」
```tsx
'use client';
import { toast } from 'sonner';
import { useTranslations } from 'next-intl';
type Id = string;
declare const actions: { trash(ids: Id[]): void; restore(ids: Id[]): void; merge(keep: Id, drop: Id[]): () => void };

export function useUndoToasts() {
  const t = useTranslations('toast');
  return {
    trash(ids: Id[]) {
      actions.trash(ids);
      toast(t('trashed', { count: ids.length }), {
        id: 'om-undo', // 次の操作で差しかわる（いまの OM と同じく 1 つだけ）
        duration: 6000,
        action: { label: t('undo'), onClick: () => actions.restore(ids) },
      });
    },
    merge(keep: Id, drop: Id[]) {
      const undo = actions.merge(keep, drop);
      toast(t('merged'), { id: 'om-undo', duration: 6000, action: { label: t('undo'), onClick: undo } });
    },
  };
}
```
- 確認の小窓は出さず、すぐ実行して「元に戻す」（idea-cards「確認より元に戻す」）。完全に消す操作だけは確認を残す。

### 3) OM: アップロード・バックアップを `toast.promise` で（失敗は消さずに「再試行」）
```tsx
'use client';
import { toast } from 'sonner';
declare function uploadAll(files: File[]): Promise<{ count: number }>;

export function startUpload(files: File[], t: (k: string, v?: Record<string, string | number>) => string) {
  const run = () =>
    toast.promise(() => uploadAll(files), {
      loading: t('uploading', { count: files.length }),
      success: (r) => t('saved', { count: r.count }),
      error: () => ({ message: t('uploadFailed'), duration: Infinity, action: { label: t('retry'), onClick: () => run() } }),
    });
  return run();
}
```
- 長く続く状態（容量の警告・オフライン）はトーストでなく消えない帯に（いまの OM の分け方 ✅）。

### 4) KR: 保存中 → 保存しました／保存できませんでした（もう一度）
```tsx
'use client';
import { Toaster, toast } from 'sonner';

export function KrToaster() {
  return <Toaster position="bottom-right" richColors closeButton visibleToasts={3} duration={5000} theme="light" />;
}

export async function saveTradeWithToast(save: () => Promise<void>) {
  const id = toast.loading('保存しています…');
  try {
    await save();
    toast.success('保存しました', { id, duration: 5000 }); // 同じ id で差しかえ
  } catch {
    toast.error('保存できませんでした', {
      id,
      duration: Infinity, // 失敗は自動で消さない（KR の自作と同じ考え）
      description: 'ネットワークを確かめて、もう一度お試しください',
      action: { label: 'もう一度', onClick: () => void saveTradeWithToast(save) },
    });
  }
}
```

## 7. 気をつけること・確かめ方
- `<Toaster />` は 1 つ（複数なら `id` と `toasterId` で分ける ✅）。2 つ置くと同じ知らせが 2 回出る（判断）。
- iPhone の大きさ（Playwright）で、タブの上に重ならないか・ホームバーの上に出るか・写真を開いたとき下に下がるかを画面写真で見る。PC はサイドバーを除いた真ん中か。
- 「元に戻す」は 44px 以上の押せる大きさ（`min-h-11`）。VoiceOver で文と「元に戻す」が読まれるか ❓。
- 「視差効果を減らす」を入れて、動かずに出て消えるか（✅ CSS はそうなっている）。
- `unstyled` のとき、成功・失敗の色やアイコンは自分で付ける（`classNames.error` など）。
