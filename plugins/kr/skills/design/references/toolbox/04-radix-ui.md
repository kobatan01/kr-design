# 04 Radix UI Primitives（`radix-ui`／`@radix-ui/react-*`）— 見た目なしで、操作と使いやすさだけを持つ部品
> 出どころ: https://www.radix-ui.com/primitives ／ npm `radix-ui`（https://www.npmjs.com/package/radix-ui）／ 入れたパッケージの型定義とソース（radix-ui 1.8.4）／ https://www.radix-ui.com/primitives/docs/overview/accessibility 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 色も形もない（unstyled）部品。**キーボード操作・フォーカスの動き・読み上げ（aria）**を任せ、見た目は Tailwind で自分で付ける。
- 提案するとき: ダイアログ・「⋯」メニュー・切り替え・スイッチを、使いやすさ込み・見た目は自分たちのままで作りたいとき。shadcn/ui（03）の Radix 版の土台。

## 2. できること（全部）
- **部品の一覧**（✅ radix-ui 1.8.4 の `dist/index.d.ts`、35 個）:
  - 重ねて出す: `Dialog`・`AlertDialog`（壊す操作の確認）・`Popover`（ふきだし）・`Tooltip`（説明）・`HoverCard`（重ねると出るカード）・`DropdownMenu`・`ContextMenu`（右クリック／長押し）・`Menubar`・`NavigationMenu`・`Select`・`Toast`（お知らせ）
  - 入力: `Checkbox`・`RadioGroup`・`Switch`・`Slider`・`Toggle`・`ToggleGroup`・`Form`（入力の確かめ）・`Label`・`unstable_OneTimePasswordField`（ワンタイムの数字）・`unstable_PasswordToggleField`（パスワードを見せる）
  - 並べる・入れ物: `Tabs`・`Accordion`・`Collapsible`（開け閉め）・`Toolbar`・`Separator`・`ScrollArea`・`AspectRatio`（縦横比）・`Avatar`・`Progress`
  - 道具: `Slot`（asChild の中身）・`Portal`（body の下に出す）・`VisuallyHidden`（目に見えず読み上げだけ）・`AccessibleIcon`（アイコンに読み上げ名）・`Direction`（右から左）
- **中で使っている部品**（✅ radix-ui の dependencies）: `react-popper`（位置合わせ。`@floating-ui/react-dom` ^2 を使う ✅）・`react-dismissable-layer`（外を押す・Esc で閉じる）・`react-focus-scope`（フォーカスを閉じ込める）・`react-roving-focus`（矢印キー）・`react-presence`（閉じる動きの間は残す）。
- **asChild**: 付けると Radix は自分のタグを出さず、子の要素に props・ref・イベントを渡す（✅ `react-primitive` の型）。自分のボタンや `Link` をそのまま使える。
- **制御／非制御**（✅ 型定義）: 開閉は `open`／`defaultOpen`／`onOpenChange`、値は `value`／`defaultValue`／`onValueChange`、オンオフは `checked`／`defaultChecked`／`onCheckedChange`。`default…` だけなら Radix が覚え、`open` を渡せば自分の state で動く。
- **見た目は data 属性で**（✅ ソース）: `data-state`（`open`/`closed`、`checked`/`unchecked`、`on`/`off`、`active`/`inactive`）、`data-disabled`、`data-side`・`data-align`（どちら側に出たか）、`data-orientation`、`data-highlighted`（メニューで選びかけ）、`data-placeholder`（Select）、`data-swipe`（Toast）。Tailwind では `data-[state=open]:opacity-100` のように書く。
- **CSS 変数**（✅ ソース）: `--radix-popper-available-height`（収まる高さ）・`--radix-*-content-transform-origin`（出てくる起点）・`--radix-accordion-content-height` など。
- **重ねて出す部品の位置**（✅ `react-popper` の型）: `side`・`sideOffset`・`align`・`alignOffset`・`arrowPadding`・`avoidCollisions`・`collisionBoundary`・`collisionPadding`（画面の端から離す）・`sticky`・`hideWhenDetached`・`updatePositionStrategy`。
- **Dialog**（✅ 型とソース）: `modal`（初期 true）、`onOpenAutoFocus`・`onCloseAutoFocus`（開いた／閉じたときのフォーカス先を変える）、`onEscapeKeyDown`・`onInteractOutside` など、`forceMount`。開くと中身以外を読み上げから隠し、後ろのスクロールを止め、閉じると Trigger にフォーカスを戻す。`Title` が名前になる。
- **Tabs**: `activationMode`（`automatic`＝矢印で即切替／`manual`）、`orientation`、`loop`。役割は tablist・tab・tabpanel（✅ ソース）。
- **ToggleGroup**: `type="single"|"multiple"`、`rovingFocus`、`loop`、`orientation`。single は radiogroup・radio として読み上げ（✅ ソース）。
- **Tooltip**: `delayDuration`・`skipDelayDuration`（✅ 型）。**指（タッチ）では開かない**（touch を無視 ✅ ソース）。HoverCard も同じ。
- **modal の初期値**（✅ ソース）: Dialog true、DropdownMenu true、Popover false。

## 3. 事実（✅/❓）
- 版 1.8.4、MIT、2026-12-09 更新（✅ npm）。`@radix-ui/react-dialog` は 1.3.4。更新は続いている。
- React: peerDependencies `^16.8 || … || ^19.0`（✅ npm）。各部品のファイルの先頭に `"use client"`（✅ `react-dialog/dist/index.mjs`）。Next.js 15/16 の App Router のサーバー部品からも読み込めるが、`open` を state で動かすなら自分のファイルにも `'use client'`。
- 大きさ: `sideEffects: false`（✅ package.json）で、使った部品だけ入る（判断）。展開後 radix-ui 118KB・react-dialog 152KB（✅ npm）。
- 使いやすさ: 「WAI-ARIA の作法に従う」「基本のキーボード操作」「ふつうの操作に合わせてフォーカスを動かす（AlertDialog は開くと Cancel へ）」「名前（ラベル）は自分で付ける」（✅ 公式の accessibility のページ）。
- iPhone の Safari・ホーム画面アプリ: Tooltip と HoverCard は指では出ない → 指で見せたいものは Popover に（判断）。後ろのスクロール止めが iOS で効くかは端末で確かめる（❓）。

## 4. 3つのアプリで
- **TS（入っている）**: `radix-ui` ^1.6.7（入っているのは 1.6.7）。アプリのコードが使うのは `Slot`（button）・`Label`・`Popover`（tappable-sentence）・`Dialog`（item-sheet・voice-request-button）・`Tabs`（questions-tabs）。足すなら `Switch`・`ToggleGroup`・`AlertDialog`。
- **KR（入っていない）**: 設定の `Switch`、取引の `Dialog`、「⋯」の `DropdownMenu` の候補。MIT・0 円。
- **OM（入っていない）**: 自作の `Sheet.tsx` がフォーカスの移動・Esc・スクロール止めを手で書いている。Radix の Dialog に替えると、中身以外を読み上げから隠す・フォーカスを閉じ込める、が足される（判断）。見た目は持たないので、案3 とぶつからない。動きは自分の CSS（いまの `anim-sheet`）を `data-state` に付ける。入れるかは本人が決める。

## 5. 入れ方
```bash
npm i radix-ui                 # まとめて 1 つ（TS と同じ形。おすすめ）
npm i @radix-ui/react-dialog   # 1 つずつでも入る
```
```tsx
import { Dialog, DropdownMenu, Switch, Tabs, ToggleGroup } from 'radix-ui';
```

## 6. レシピ

### 6-1 目的: OM の「グレーの切り替え（セグメント）」— 中身を切り替えるなら Tabs、値を選ぶなら ToggleGroup
```tsx
'use client';
import { Tabs, ToggleGroup } from 'radix-ui';
import { useTranslations } from 'next-intl';
import { useState } from 'react';

const seg = 'flex rounded-full bg-[#efeeec] p-1';
const item =
  'min-h-11 flex-1 rounded-full px-3 text-[15px] font-bold text-[#6b625a] transition-colors duration-150 ' +
  'data-[state=active]:bg-white data-[state=active]:text-ink data-[state=on]:bg-white data-[state=on]:text-ink ' +
  'focus-visible:outline-2 focus-visible:outline-ochre motion-reduce:transition-none';

// 思い出のページ: 写真・アルバム・Story を切り替える（tablist として読み上げ）
export function MemoriesSegment({ panels }: { panels: Record<'photos' | 'albums' | 'story', React.ReactNode> }) {
  const t = useTranslations('memories');
  return (
    <Tabs.Root defaultValue="photos">
      <Tabs.List aria-label={t('switch')} className={seg}>
        {(['photos', 'albums', 'story'] as const).map((k) => (
          <Tabs.Trigger key={k} value={k} className={item}>{t(k)}</Tabs.Trigger>
        ))}
      </Tabs.List>
      {(['photos', 'albums', 'story'] as const).map((k) => (
        <Tabs.Content key={k} value={k} className="pt-4 outline-none">{panels[k]}</Tabs.Content>
      ))}
    </Tabs.Root>
  );
}

// Memory Movie の長さ: 値を 1 つ選ぶ（radiogroup として読み上げ）
export function LengthSegment() {
  const t = useTranslations('movie');
  const [v, setV] = useState('60');
  return (
    <ToggleGroup.Root type="single" value={v} onValueChange={(nv) => nv && setV(nv)} aria-label={t('length')} className={seg}>
      {['30', '60', '180', 'all'].map((k) => (
        <ToggleGroup.Item key={k} value={k} className={item}>{t(`len_${k}`)}</ToggleGroup.Item>
      ))}
    </ToggleGroup.Root>
  );
}
```
- `nv && setV(nv)`: 選んだものをもう一度押すと値が `""` になる（✅ ソース）。セグメントは「何も選ばない」がないので止める。

### 6-2 目的: アルバムの「⋯」メニュー（白い丸のボタンから、画面の端に寄りすぎない）
```tsx
'use client';
import { DropdownMenu } from 'radix-ui';
import { useTranslations } from 'next-intl';
import { More } from '@/components/icons';

export function AlbumMore({ onEdit, onDelete }: { onEdit: () => void; onDelete: () => void }) {
  const t = useTranslations('album');
  const row = 'flex min-h-11 items-center rounded-xl px-3 text-[15px] outline-none data-[highlighted]:bg-[#f1f0ee]';
  return (
    <DropdownMenu.Root>
      <DropdownMenu.Trigger asChild>
        <button type="button" aria-label={t('more')} className="grid size-11 place-items-center rounded-full bg-white/90 text-ink">
          <More size={22} />
        </button>
      </DropdownMenu.Trigger>
      <DropdownMenu.Portal>
        <DropdownMenu.Content
          side="bottom" align="end" sideOffset={8} collisionPadding={12}
          className="z-50 min-w-48 rounded-[20px] bg-white p-1.5 shadow-[0_8px_30px_rgb(0_0_0/0.12)] origin-(--radix-dropdown-menu-content-transform-origin) data-[state=open]:animate-[fade-in_160ms_ease-out]"
        >
          <DropdownMenu.Item className={row} onSelect={onEdit}>{t('edit')}</DropdownMenu.Item>
          <DropdownMenu.Separator className="my-1 h-px bg-[#ece8e2]" />
          <DropdownMenu.Item className={`${row} text-terracotta`} onSelect={onDelete}>{t('delete')}</DropdownMenu.Item>
        </DropdownMenu.Content>
      </DropdownMenu.Portal>
    </DropdownMenu.Root>
  );
}
```
- 項目が「操作」だけなら DropdownMenu（menu として読み上げ・矢印キー）。入力欄や説明を置くなら Popover。
- 削除は確認を出さず、Toast の「元に戻す」で（idea-cards「確認より元に戻す」）。

### 6-3 目的: メニューから開いた Dialog を閉じたら、フォーカスを「⋯」に戻す
```tsx
'use client';
import { Dialog } from 'radix-ui';
import type { RefObject, ReactNode } from 'react';

// 親: ⋯ のボタンに ref、メニューの Item の onSelect で setOpen(true)
export function RenameDialog({ open, onOpenChange, returnTo, title, children }: {
  open: boolean; onOpenChange: (v: boolean) => void; returnTo: RefObject<HTMLButtonElement | null>; title: string; children: ReactNode;
}) {
  return (
    <Dialog.Root open={open} onOpenChange={onOpenChange}>
      <Dialog.Portal>
        <Dialog.Overlay className="fixed inset-0 z-50 bg-ink/35 data-[state=open]:animate-[fade-in_200ms_ease-out]" />
        <Dialog.Content
          onCloseAutoFocus={(e) => { e.preventDefault(); returnTo.current?.focus(); }}
          className="fixed inset-x-4 top-1/2 z-50 mx-auto max-w-md -translate-y-1/2 rounded-[24px] bg-white p-6"
        >
          <Dialog.Title className="text-[20px] font-bold">{title}</Dialog.Title>
          {children}
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
```
- Trigger を使わずに開いた Dialog は、閉じても戻る先がない（戻すのは Trigger だけ ✅ ソース）。`onCloseAutoFocus` で自分で戻す。
- `Dialog.Title` は必ず置く（読み上げの名前）。見せたくなければ `VisuallyHidden` で包む。

### 6-4 目的: iPhone の設定に近い形のスイッチ（44px の押せる行つき）
```tsx
'use client';
import { Switch } from 'radix-ui';

export function SettingSwitch({ id, label, checked, onChange }: { id: string; label: string; checked: boolean; onChange: (v: boolean) => void }) {
  return (
    <div className="flex min-h-11 items-center justify-between gap-3">
      <label htmlFor={id} className="text-[16px]">{label}</label>
      <Switch.Root
        id={id} checked={checked} onCheckedChange={onChange}
        className="relative h-[31px] w-[51px] shrink-0 rounded-full bg-[#e9e9eb] transition-colors duration-200 data-[state=checked]:bg-ink motion-reduce:transition-none"
      >
        <Switch.Thumb className="block size-[27px] translate-x-[2px] rounded-full bg-white shadow-[0_3px_8px_rgb(0_0_0/0.15)] transition-transform duration-200 data-[state=checked]:translate-x-[22px] motion-reduce:transition-none" />
      </Switch.Root>
    </div>
  );
}
```
- 51×31・つまみ 27 は iPhone のスイッチに近い大きさ（❓ 公式の数字は未確認）。オンの色は OM は黒、KR・TS は主色。
- 読み上げは role="switch"・aria-checked（Radix が付ける）。名前は `label` の `htmlFor` で。

## 7. 気をつけること・確かめ方
- `radix-ui`（まとめ）と `@radix-ui/react-*`（ばら）を同じアプリで混ぜない。版がずれると同じ部品が 2 つ入る（判断）。
- `Portal` の中身は body の下に出る。OM の下タブ（`z-40`）より上の `z-50` に。
- `data-[state=closed]` に動きを付けると、終わるまで消さない（`react-presence`）。動きは控えめに、視差効果を減らすでは止める。
- 指で出す説明（KR の数字など）は Tooltip でなく Popover か Floating UI（09）。
- 確かめ方: Tab・矢印・Esc・Enter で全部動くか。Playwright で `getByRole('dialog')`・`getByRole('menuitem')`・`getByRole('tab', { selected: true })`。VoiceOver で名前が日本語・タイ語で読まれるか。
