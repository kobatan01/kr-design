# 05 Tailwind CSS v4（`tailwindcss`）— クラス名で見た目を書く。v4 は設定を CSS の中（`@theme`）に書く
> 出どころ: https://tailwindcss.com ／ npm `tailwindcss`（https://www.npmjs.com/package/tailwindcss）／ 入れたパッケージのファイル（tailwindcss 4.3.5 の `theme.css`・`dist/lib.js`）と、その `compile()` で実際にクラスを CSS にして確かめた結果 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- `class="rounded-card bg-white p-4"` のように、小さなクラスを並べて見た目を書く道具。v4 では色・角丸・書体などの決まり（トークン）を `globals.css` の `@theme` に書く。JS の設定ファイルは要らない。
- 3 つのアプリとも使っている。提案するのは「決まりの値をトークンにまとめたい」「iPhone の画面の端（セーフエリア）」「スマホと PC で形を変えたい」「部品の幅で中身を変えたい（コンテナクエリ）」「動きを減らす設定に合わせたい」とき。

## 2. できること（全部）
- **CSS の中の設定**（✅ `lib.js` にある命令）: `@import "tailwindcss"`、`@theme`（トークン）、`@theme inline`（ほかの変数を指すトークン。OM の書体がこれ）、`@utility`（自分のクラスを作る。`--value()`・`--modifier()` で `pb-safe-4` のような数つきも）、`@custom-variant`（自分の変化形）、`@variant`（CSS の中で `hover` などを使う）、`@source`（クラス名を探す場所を足す）、`@plugin`（JS のプラグイン）、`@config`（古い JS 設定を読む）、`@reference`（別の CSS から読むだけ）、`@apply`、`@slot`。関数 `--spacing()`・`--theme()`・`--alpha()`。
- **トークンの種類**（✅ `theme.css`）: `--color-*`・`--font-*`・`--text-*`（`--text-title--line-height`・`--font-weight` も付けられる）・`--spacing`（0.25rem。`p-4`＝1rem）・`--radius-*`（`3xl`＝24px）・`--shadow-*`・`--ease-*`・`--animate-*`・`--breakpoint-*`・`--container-*`・`--default-transition-duration`（150ms）。書いた名前がそのままクラスになる（`--color-ink` → `text-ink`・`bg-ink`）。
- **画面の幅（breakpoint）**（✅ `theme.css`）: `sm` 40rem・`md` 48rem・`lg` 64rem・`xl` 80rem・`2xl` 96rem。`md:`（以上）、`max-md:`（未満）、`md:max-xl:`（間）、`min-[900px]:`。自分で足せる（OM の `--breakpoint-pc: 75rem` → `pc:`）。
- **コンテナクエリ（入れ物の幅で変える）**（✅ compile）: 親に `@container`、子に `@md:flex-row`・`@max-xs:hidden`。名前つき `@container/card` と `@sm/card:`。大きさは `3xs` 16rem〜`7xl` 80rem。プラグインは要らない（v4 に入っている）。
- **ダーク**: `dark:` は初期は端末の設定（`prefers-color-scheme`）（✅ `lib.js`）。手で切り替えるなら `@custom-variant dark (&:where(.dark, .dark *));`（TS がこの形 ✅）。
- **変化形（variant）**（✅ `lib.js`）: `hover`（**マウスがある端末だけ**。`@media (hover: hover)` で包まれる ✅ compile）、`focus-visible`、`active`、`disabled`、`motion-safe`・`motion-reduce`（動きを減らす設定）、`pointer-coarse`・`pointer-fine`・`any-pointer-coarse`（指かマウスか）、`portrait`・`landscape`、`print`、`forced-colors`・`contrast-more`・`inverted-colors`、`starting`（`@starting-style`＝出てきた最初の見た目）、`open`、`inert`、`user-valid`・`user-invalid`、`details-content`、`noscript`、`has-[…]`・`group-*`・`peer-*`・`in-*`・`not-*`・`nth-*`、`aria-[current=page]`、`data-[state=open]`、`supports-[…]`。
- **好きな値（arbitrary value）**（✅ compile）: `w-[51px]`・`bg-[#fdfbf8]`・`grid-cols-[240px_1fr]`・`pb-[env(safe-area-inset-bottom)]`・`max-h-[85dvh]`、CSS 変数は `origin-(--radix-dropdown-menu-content-transform-origin)`。
- **主な道具**（✅ `lib.js`）: `h-dvh`・`min-h-dvh`・`svh`・`lvh`（iPhone のアドレスバーで変わらない高さ）、`bg-linear-to-b`・`bg-radial`・`bg-conic`（グラデーション）、`mask-*`、`text-shadow-*`、`inset-shadow`・`inset-ring`、`field-sizing-content`（文字に合わせて伸びる入力欄）、`transition-discrete`（`display` も動きに入れる）、`scheme-*`、`wrap-anywhere`、`perspective`・`transform-3d`・`backface-hidden`、`tabular-nums`（数字の幅をそろえる。KR 向き）。
- **セーフエリア（iPhone の切り欠き・下のバー）**: v4.3.5 には**専用のクラスがない**（`lib.js` に `env(` がない ✅）。`pb-[env(safe-area-inset-bottom)]` と書くか、`@utility` で作る（レシピ 6-2）。別のプラグイン `tailwindcss-safe-area` 2.0.0（MIT ✅ npm）もある（中身は ❓）。
- **プラグイン・周りの道具**（✅ npm）: `@tailwindcss/postcss`・`@tailwindcss/vite`・`@tailwindcss/cli`（各 4.3.5）、`@tailwindcss/typography` 0.5.20（長い文章の見た目）、`@tailwindcss/forms` 0.5.11、`tw-animate-css` 1.4.0（出る・消える動きのクラス）、`prettier-plugin-tailwindcss` 0.8.1（クラスの並びを整える）。

## 3. 事実（✅/❓）
- 版 4.3.5（2026-11-06）、MIT（✅ npm）。4.0.0 は 2025-01-21、4.3.0 は 2026-05-08。更新は続いている。
- 使うのは作るとき（PostCSS）だけ。アプリに入るのは使ったクラスの CSS。React 19・Next.js 15/16 と関係なく動き、`"use client"` も要らない。
- iPhone の Safari: v4 は新しい CSS（`@layer`・`color-mix()` など）を使うので、古い iOS では崩れる（❓ 公式の対応表は未確認。「Safari 16.4 以上」と言われる）。`@starting-style`（`starting:`）が効かない古い Safari では動きなしで出るだけ（判断）。
- `hover:` が指の端末で残らない（✅ compile で `@media (hover: hover)`）。押したときの反応は `active:` で付ける。
- `env(safe-area-inset-*)` に値が入るのは `viewport-fit=cover` のとき（❓ MDN 未確認）。OM は `viewportFit: 'cover'` 済み（✅ `web/src/app/[locale]/layout.tsx`）。

## 4. 3つのアプリで
- **OM（入っている）**: `tailwindcss` 4.3.5・`@tailwindcss/postcss` 4.3.5。`web/src/app/globals.css` の `@theme` に色（`--color-ivory: #fdfbf8`〈名前は昔のまま、値は白〉・`mat`・`cream`・`beige`・`rule`・`ink #171513`・`charcoal`・`warm`・`ochre`・`terracotta` など）と `--breakpoint-pc: 75rem`。書体は `@theme inline` で `--font-sans: var(--f-sans)`（日本語は Zen Kaku Gothic New、タイ語は Anuphan。言語で切り替え）。`.safe-bottom`・`.safe-top`・`.anim-fade`・`.anim-sheet` は自分のクラス。「視差効果を減らす」の `@media` もある。
  - いまの `TabBar.tsx` は画面の下にくっつく形（`border-t`・`pc:hidden`）。ご決定の「浮いたカプセル」はこれから（レシピ 6-2）。
  - ご決定とぶつかる点はない。トークンは「役割の名前」（`bg`・`surface`・`primary` など）を足す案（レシピ 6-1）。
- **KR（入っている）**: `tailwindcss` ^4。数字の表に `tabular-nums`、指と PC で大きさを変える `pointer-coarse:`。
- **TS（入っている）**: 4.3.3。`@theme` に役割のトークン（`--color-primary: #0e6656`、`--text-title` など）、`@custom-variant dark`、`tw-animate-css`、ボタンに `pointer-coarse:h-11`。

## 5. 入れ方
```bash
npm i -D tailwindcss @tailwindcss/postcss   # 3 つのアプリには入っている
```
```js
// postcss.config.mjs（OM と同じ）
export default { plugins: { '@tailwindcss/postcss': {} } };
```
```css
/* globals.css の 1 行目 */
@import 'tailwindcss';
```

## 6. レシピ

### 6-1 目的: OM の決まり（案3）を「役割の名前」のトークンにする（いまの色はそのまま残す）
```css
@theme {
  --color-bg: #fdfbf8;          /* 地の色（白に固定） */
  --color-surface: #ffffff;     /* 白い大きなカード */
  --color-primary: #171513;     /* 黒いボタン・右下の ＋（= ink） */
  --color-on-primary: #ffffff;
  --color-seg: #efeeec;         /* グレーの切り替え・選んだタブ（値は見本で決める） */
  --color-blush: #fbe9ef;       /* ホームの上だけ: 淡いピンク（❓ 値は見本で） */
  --color-lilac: #ece8fb;       /* ホームの上だけ: 薄紫（❓ 値は見本で） */
  --radius-card: 24px;
  --shadow-card: 0 2px 12px rgb(23 21 19 / 0.06);
  --shadow-float: 0 8px 30px rgb(23 21 19 / 0.12);
  --text-title: 1.75rem;
  --text-title--line-height: 1.3;
  --text-title--font-weight: 700;  /* fonts.ts に 700 を足す（いまは 400・500 だけ） */
  --ease-calm: cubic-bezier(0.2, 0.7, 0.2, 1);  /* いまの anim-sheet と同じカーブ */
}
```
```tsx
// 使い方: ホームの上だけのグラデーションと、白い大きなカード
<header className="bg-linear-to-b from-blush via-lilac/60 to-bg px-4 pt-[calc(16px+env(safe-area-inset-top))] pb-6">
  <h1 className="text-title text-ink">{t('title')}</h1>
</header>
<section className="rounded-card bg-surface p-5 shadow-card">…</section>
```

### 6-2 目的: 浮いたカプセルの下タブ（iPhone の下のバーを避ける）と右下の黒い ＋
```css
/* globals.css: セーフエリアのクラス（v4.3.5 には無いので自分で） */
@utility pb-safe { padding-bottom: env(safe-area-inset-bottom); }
@utility pb-safe-* { padding-bottom: calc(env(safe-area-inset-bottom) + var(--spacing) * --value(integer)); }
```
```tsx
'use client';
// 中身のいちばん下がタブに隠れないよう、ページの下に余白: <main className="pb-safe-28 pc:pb-8">
export function FloatingTabBar({ tabs, active }: { tabs: { href: string; label: string; icon: React.ReactNode }[]; active: string }) {
  return (
    <>
      <nav
        aria-label="main"
        className="fixed inset-x-3 bottom-[calc(12px+env(safe-area-inset-bottom))] z-40 mx-auto max-w-[560px] rounded-full bg-white/90 p-1.5 shadow-float backdrop-blur-md pc:hidden"
      >
        <ul className="grid grid-cols-5">
          {tabs.map((tab) => (
            <li key={tab.href}>
              <a
                href={tab.href}
                aria-current={tab.href === active ? 'page' : undefined}
                className="flex min-h-12 flex-col items-center justify-center gap-0.5 rounded-full text-[11px] font-bold text-warm aria-[current=page]:bg-seg aria-[current=page]:text-ink active:scale-[0.97] motion-reduce:active:scale-100"
              >
                {tab.icon /* 自分たちで描いた色つきのアイコン */}
                {tab.label}
              </a>
            </li>
          ))}
        </ul>
      </nav>
      <button
        type="button"
        aria-label="add"
        className="fixed right-4 bottom-[calc(12px+64px+16px+env(safe-area-inset-bottom))] z-40 grid size-14 place-items-center rounded-full bg-primary text-on-primary shadow-float active:scale-[0.97] pc:bottom-8"
      >
        {/* ＋ の印 */}
      </button>
    </>
  );
}
```
- `aria-label` の文字は見本。実際は言語ファイルから（`t('main')`・`t('add')`）。リンクは next-intl の `Link` に替える。
- ＋ をタブの右上に浮かせるか、タブの中に入れるかは見本で決める（判断）。

### 6-3 目的: スマホは下タブ、PC（75rem 以上）は左のサイドバー
```tsx
export function Shell({ sidebar, tabbar, children }: { sidebar: React.ReactNode; tabbar: React.ReactNode; children: React.ReactNode }) {
  return (
    <div className="min-h-dvh bg-bg pc:grid pc:grid-cols-[240px_1fr]">
      <aside className="hidden pc:sticky pc:top-0 pc:flex pc:h-dvh pc:flex-col pc:border-r pc:border-beige">{sidebar}</aside>
      <main className="mx-auto w-full max-w-[640px] px-4 pb-safe-28 pc:max-w-[1040px] pc:px-8 pc:pb-8">{children}</main>
      {tabbar /* 中で pc:hidden */}
    </div>
  );
}
```
- 写真の正方形 3 列はスマホの決まり。PC では次のレシピのコンテナクエリで列を増やす（判断）。

### 6-4 目的: 置き場所の幅で形が変わるカード（コンテナクエリ）と、静かに出てくる動き
```tsx
// 狭いとき: 写真が上・文字が下。広いとき（入れ物が 28rem 以上）: 写真が左
export function AlbumCard({ cover, title, meta }: { cover: string; title: string; meta: string }) {
  return (
    <article className="@container">
      <div className="flex flex-col overflow-hidden rounded-card bg-surface shadow-card transition-opacity duration-200 starting:opacity-0 motion-reduce:transition-none @md:flex-row">
        <img src={cover} alt="" className="aspect-square w-full object-cover @md:w-44" />
        <div className="p-4">
          <h3 className="text-[17px] font-bold text-ink">{title}</h3>
          <p className="text-[13px] text-warm @max-3xs:hidden">{meta}</p>
        </div>
      </div>
    </article>
  );
}
// 写真の格子: 入れ物の幅で 3 → 4 → 5 列
<div className="@container"><ul className="grid grid-cols-3 gap-0.5 @2xl:grid-cols-4 @4xl:grid-cols-5">…</ul></div>
```
- `starting:opacity-0` は「出てきた最初は透明 → 200ms で見える」。CSS だけで、JS の動きの道具は要らない。

## 7. 気をつけること・確かめ方
- クラス名は文字のまま書く。`bg-${color}` のように組み立てると CSS が作られない（判断。`@source` の探し方による）。
- OM の古い色の名前（`ivory`＝今は白）は消さない。新しい画面だけ役割の名前に（判断）。
- 動き: `transition-*` には `motion-reduce:transition-none` を、`animate-*` には `motion-safe:` を付ける。
- セーフエリア: iPhone のホーム画面アプリで、下タブと ＋ が下のバーに重ならないか、横向きで左右（`safe-area-inset-left/right`）が切れないか。
- 確かめ方: Playwright の iPhone の大きさで画面写真。PC の幅（1280px）でサイドバーに替わるか。`npm run build` で CSS が作られるか。
