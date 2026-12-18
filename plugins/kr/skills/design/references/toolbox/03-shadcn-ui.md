# 03 shadcn/ui（CLI `shadcn`）— 部品のコードを自分のフォルダに写し、自分の色に直して使う
> 出どころ: https://ui.shadcn.com ／ npm `shadcn`（https://www.npmjs.com/package/shadcn）／ レジストリ（https://ui.shadcn.com/r/styles/new-york-v4/dialog.json など）／ 設定の形 https://ui.shadcn.com/schema.json 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- ライブラリ（読み込んで使う部品集）ではなく、**部品のソースコードを配る仕組み**。`shadcn add dialog` で `components/ui/dialog.tsx` が自分のフォルダに入る。入ったあとは自分のコードなので、色・角丸・文言を自由に直せる。
- 提案するとき: ダイアログ・下から出るシート・メニュー・切り替え・入力欄をきちんと作りたいとき。とくに TS（使用中）。OM は「作り方の見本」、入れるなら本人と相談。

## 2. できること（全部）
- **CLI のコマンド**（✅ `shadcn --help`、4.24.1）: `init`（＝`create`。準備）、`add`（部品を足す。`--dry-run` 書かずに確かめる・`--diff` 差分・`--view` 中身・`--all`・`--overwrite`・`--path`）、`apply`（プリセットを後から。`--only theme,font`）、`search`（＝`list`。`--type`・`--json`）、`view`、`docs`（説明・例・API の場所）、`migrate`（`base-color`・`cn`・`icons`・`radix`・`rtl`）、`eject`（`shadcn/tailwind.css` を自分の CSS に写して依存を外す）、`info`、`build`（自分のレジストリ）、`mcp`（AI から部品を探す MCP サーバー）、`preset`、`registry`。
- **土台の部品集を選べる**（✅ CLI の選択肢）: 「Base UI（Recommended＝おすすめ）」「React Aria」「UI SDK」「Radix UI」の 4 つ。`init --defaults` は `--template=next --preset=base-nova`（✅ `init --help`）。つまり**いまの初期のおすすめは Base UI**。Radix 版もそのまま選べる。
- **見た目の型（プリセット）**（✅ CLI）: Vega・Nova（Lucide／Geist）・Maia（Hugeicons／Figtree）・Lyra（Phosphor／JetBrains Mono）・Mira（Hugeicons／Inter）・Luma（Lucide／Inter）・Sera（Lucide／Noto Sans＋Playfair Display）・Rhea（Lucide／Inter）。`components.json` の `style` は「土台-型」（例 `radix-nova`・`base-vega`）。古い `default`・`new-york` も有効（✅ schema）。
- **テンプレート**（✅）: next・start・vite・react-router・laravel・astro。`--monorepo`・`--rtl`（右から左の文字）・`--pointer`。
- **部品（registry:ui）61 個**（✅ `shadcn search`）: accordion, alert, alert-dialog, aspect-ratio, avatar, badge, breadcrumb, button, button-group, calendar, card, carousel, chart, checkbox, collapsible, combobox, command, context-menu, dialog, drawer, dropdown-menu, empty, field, form, hover-card, input, input-group, input-otp, item, label, menubar, navigation-menu, pagination, popover, progress, radio-group, resizable, scroll-area, select, separator, sheet, sidebar, skeleton, slider, sonner, spinner, switch, table, tabs, textarea, toggle, toggle-group, tooltip, kbd, native-select, direction, attachment, bubble, marker, message, message-scroller。
  - 最後の attachment・bubble・message・message-scroller は会話の画面向けの名前（❓ 中身は未確認。OM のトークの見本になりうる）。
- **ほかの品目**（✅ 同じ検索。合計 471）: blocks（ひとまとまりの画面）97（dashboard-01・sidebar-01〜16・login-01〜05・signup-01〜05・chart-area/bar/line/pie/radar の各種）、examples 239、fonts 52、themes 5、hook `use-mobile`。
- **色の決め方（theming）**: CSS 変数で決める。名前は `background`・`foreground`・`card`・`popover`・`primary`・`secondary`・`muted`・`accent`・`destructive`・`border`・`input`・`ring`・`chart-1〜5`・`radius`・`sidebar-*`（✅ https://ui.shadcn.com/r/colors/neutral.json）。部品は `bg-primary` のような**役割の名前**で書かれ、変数を変えれば全部変わる。
- **`shadcn/tailwind.css`**（✅ 入れたパッケージのファイル）: `data-open`・`data-closed`・`data-checked`・`data-unchecked`・`data-selected` という Tailwind の変化形を足す。Radix の `data-state="open"` にも Base UI の `data-open` にも効く。
- **`cn`**: クラス名をまとめる関数。新しく `cn` パッケージ（0.5.2、MIT、shadcn-ui/cn）が clsx＋tailwind-merge の代わりになる（✅ npm）。`migrate cn` で移せる。
- **自分や他人のレジストリ**: `components.json` の `registries` に `"@名前": "https://…/{name}.json"` と書くと `shadcn add @名前/部品` で入る。ヘッダー（鍵）も書ける（✅ schema）。
- **`components.json` の項目**（✅ schema）: `style`、`tailwind`（`config`・`css`・`baseColor`・`cssVariables`・`prefix`）、`rsc`、`tsx`、`iconLibrary`、`aliases`（`utils`・`components`・`ui`・`lib`・`hooks`）、`menuColor`、`menuAccent`、`rtl`、`registries`。

## 3. 事実（✅/❓）
- 版 4.24.1（2026-12-04）、MIT、4.0.0 は 2026-03-06（✅ npm）。更新はとても活発。
- `shadcn` は開発の道具で、アプリに入るのは部品が使うパッケージだけ。Radix 版の dialog は `radix-ui`、drawer は `vaul`。Base UI 版の drawer は `@base-ui/react/drawer`（✅ レジストリの `dependencies`）。
- `vaul` は 1.1.2 が最後（2024-12-14）で、中で `@radix-ui/react-dialog` を使う（✅ npm）。2 年近く新しい版が出ていない。続くかは ❓。
- 部品のファイルの先頭に `"use client"`（✅ レジストリの dialog・drawer）。Next.js 15/16 の App Router で使える。React 19 は土台が対応（radix-ui の peerDependencies に `^19.0` ✅）。
- Tailwind 4 用の型は `new-york-v4`（✅ レジストリの URL）。TS は Tailwind 4.3.3 で使えている（✅ TS のファイル）。
- 使いやすさ（アクセシビリティ）は土台しだい。Radix は WAI-ARIA の作法に従う（✅ https://www.radix-ui.com/primitives/docs/overview/accessibility）。
- 気になる初期値: Dialog の閉じるボタンの読み上げ名が英語 `Close`、Drawer の高さ `max-h-[80vh]`（✅ レジストリのコード）。iPhone では `dvh` に（判断）。

## 4. 3つのアプリで
- **TS（入っている）**: `components.json` は `style: new-york`・`rsc: true`・`tsx: true`・`css: app/globals.css`・`baseColor: neutral`・`cssVariables: true`・`iconLibrary: lucide`。`components/ui/` にあるのは **button.tsx・input.tsx・label.tsx** と自作の **ruby-text.tsx**（ルビ）＋テスト。button は 44px に直してある（DESIGN_SYSTEM §4）。アプリのコードが `radix-ui` から使っているのは Slot・Label・Popover（tappable-sentence）・Dialog（item-sheet・voice-request-button）・Tabs（questions-tabs）。radix-ui は 1.6.7（最新は 1.8.4）。色は `@theme` に直接（`--color-primary: #0e6656`・`--radius-lg: 24px` など）。`tw-animate-css` 1.4.0 あり。
  - 使いどころ: 単語の意味を下から出す **drawer**、設定の **switch**・**toggle-group**、成績の **chart**（recharts）。
- **KR（入っていない）**: lucide-react だけ。設定やフォームを増やすときの候補（MIT・0 円）。「写したファイルは自分のもの」を先に平易に説明する（判断）。
- **OM（入っていない）**: 自作の `Sheet.tsx`・`Toast.tsx`（「元に戻す」つき）・`icons.tsx` がある。初期の見た目（小さい角丸・枠線・影・lucide の ×）は案3 と違うので、**入れるなら必ず塗り直す**（レシピ 6-1）。メインのアイコンは自分たちで描くご決定なので、部品の中の lucide は `icons.tsx` に差し替えてよい。英語の文言は言語ファイルへ。入れるかは本人が決める。

## 5. 入れ方
```bash
# TS（pnpm）。まず書かずに確かめる
pnpm dlx shadcn@latest add drawer --dry-run
pnpm dlx shadcn@latest add drawer alert-dialog toggle-group
# 何が変わったか
git diff
# 新しいプロジェクト（OM で採用が決まったときだけ。globals.css に変数が書き足される）
npx shadcn@latest init -b radix
```

## 6. レシピ

### 6-1 目的: shadcn の部品を OM の色・角丸・書体に塗り直す（globals.css に足す）
```css
:root {
  --background: #fdfbf8;      /* 地の色（白に固定） */
  --foreground: #171513;      /* 文字（ink） */
  --card: #ffffff;            /* 白い大きなカード */
  --popover: #ffffff;
  --primary: #171513;         /* 黒いボタン・右下の ＋ */
  --primary-foreground: #ffffff;
  --secondary: #f1f0ee;       /* グレーの切り替えの地（値は見本で決める） */
  --muted: #f1f0ee;
  --muted-foreground: #6b625a;
  --accent: #ebe9e6;          /* 選んだタブの薄いグレー */
  --destructive: #a14a35;     /* 壊す操作（主ボタンにしない） */
  --border: #e6ded2;
  --ring: #85601e;            /* いまの :focus-visible と同じ色 */
  --radius: 24px;             /* カードの角丸 */
}
@theme inline {
  --color-background: var(--background);
  --color-card: var(--card);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-muted-foreground: var(--muted-foreground);
  /* …ほかの役割（*-foreground・secondary・accent・destructive・border・input・ring）も同じ形で */
  --radius-card: var(--radius);   /* rounded-card で 24px */
  /* 書体はいまの --font-sans（言語ごとに Zen Kaku Gothic New / Anuphan）のまま */
}
```
- 注意: いまの `fonts.ts` は Zen Kaku Gothic New を 400・500 だけ読み込んでいる（✅ OM のファイル）。「太い黒」の見出しには 700 を足す必要がある。
- card.tsx は `rounded-xl` などを `rounded-card` に、ボタンは `rounded-full`（カプセル）か見本の形に直す。

### 6-2 目的: OM の「下から出るシート」を shadcn の Drawer（vaul）で作る
```tsx
'use client';
import { useTranslations } from 'next-intl';
import {
  Drawer, DrawerContent, DrawerHeader, DrawerTitle, DrawerDescription, DrawerFooter, DrawerClose,
} from '@/components/ui/drawer';

export function ReactionSheet({ open, onOpenChange }: { open: boolean; onOpenChange: (v: boolean) => void }) {
  const t = useTranslations('reaction');
  return (
    <Drawer open={open} onOpenChange={onOpenChange}>
      <DrawerContent className="max-h-[85dvh] rounded-t-[24px] border-0 bg-white pb-[max(16px,env(safe-area-inset-bottom))]">
        <DrawerHeader className="text-left">
          <DrawerTitle className="text-[20px] font-bold text-foreground">{t('title')}</DrawerTitle>
          <DrawerDescription className="text-muted-foreground">{t('hint')}</DrawerDescription>
        </DrawerHeader>
        <div className="overflow-y-auto px-4">{/* 中身 */}</div>
        <DrawerFooter>
          <DrawerClose className="h-12 rounded-full bg-primary font-bold text-primary-foreground active:scale-[0.97]">
            {t('done')}
          </DrawerClose>
        </DrawerFooter>
      </DrawerContent>
    </Drawer>
  );
}
```
- 取っ手は drawer.tsx の `bg-muted` の div。後ろの暗さ `bg-black/50` は `bg-ink/35`（いまの Sheet と同じ）に直す。
- 引っぱって閉じる動きは vaul の JS。「視差効果を減らす」で減るかは ❓（iPhone で確かめる）。

### 6-3 目的: 「確認より元に戻す」— ふつうの削除はダイアログを出さず、完全削除だけ AlertDialog
```tsx
'use client';
import { useTranslations } from 'next-intl';
import {
  AlertDialog, AlertDialogTrigger, AlertDialogContent, AlertDialogHeader, AlertDialogTitle,
  AlertDialogDescription, AlertDialogFooter, AlertDialogCancel, AlertDialogAction,
} from '@/components/ui/alert-dialog';

// ふつうの削除はダイアログなし: すぐゴミ箱へ移し、いまの Toast に「元に戻す」を出す
// ゴミ箱の「完全に削除」だけ: 元に戻せないので 2 段にする
export function DeleteForever({ onConfirm }: { onConfirm: () => void }) {
  const t = useTranslations('trash');
  return (
    <AlertDialog>
      <AlertDialogTrigger className="text-destructive">{t('deleteForever')}</AlertDialogTrigger>
      <AlertDialogContent className="rounded-[24px] bg-white">
        <AlertDialogHeader>
          <AlertDialogTitle className="font-bold">{t('confirmTitle')}</AlertDialogTitle>
          <AlertDialogDescription>{t('confirmBody')}</AlertDialogDescription>
        </AlertDialogHeader>
        <AlertDialogFooter>
          {/* 開いたとき最初に Cancel にフォーカス（Radix の AlertDialog の決まり） */}
          <AlertDialogCancel className="rounded-full">{t('cancel')}</AlertDialogCancel>
          <AlertDialogAction variant="outline" className="rounded-full border-destructive text-destructive" onClick={onConfirm}>
            {t('deleteForever')}
          </AlertDialogAction>
        </AlertDialogFooter>
      </AlertDialogContent>
    </AlertDialog>
  );
}
```
- `AlertDialogAction` は button の `variant` を受け取る（✅ レジストリの alert-dialog.tsx）。赤は文字と枠だけにし、黒い主ボタンにしない（idea-cards「壊す操作は赤、主ボタンにしない」）。

## 7. 気をつけること・確かめ方
- 写した部品は**自分のコード**。shadcn が新しくなっても変わらない。`add --diff` で差を見て必要な所だけ取り込む。`--overwrite` は直した所を消すので使わない（判断）。
- TS の `radix-ui` は 1.6.7。部品を足したら `pnpm typecheck` と `pnpm e2e`。
- 土台を混ぜない: 1 つのアプリは Radix か Base UI のどちらかにそろえる（判断）。TS は Radix。
- 英語の文言を探して言語ファイルへ: `grep -rn "sr-only" components/ui`。
- iPhone のホーム画面アプリで: シートの下が `env(safe-area-inset-bottom)` で切れないか、キーボードで入力欄が隠れないか（vaul の `repositionInputs` ✅ 型定義）。
