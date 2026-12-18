# 15 Storybook（`storybook`・`@storybook/nextjs-vite`）— 部品を1つずつ取り出し、全部の状態を並べて見る・試す作業台
> 出どころ: npm（storybook・@storybook/nextjs-vite ほか 11.0.4）／入れたパッケージの型定義とひな形（`@storybook/nextjs-vite/template/cli/ts/`、create-storybook のコード）／https://github.com/storybookjs/storybook 。公式ドキュメント https://storybook.js.org/docs は開けなかった（❓ の多くはそのため）。　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- アプリから部品だけを取り出し、「ふつう」「押した」「押せない」「読み込み中」などの**状態ごとの見本（story）**を並べる作業台。見本はそのまま自動のテストにもなる。
- **重い道具**（本体だけで約 16MB、`.storybook/` などが増える）。提案するのは: **KR・TS** は部品が増えて状態を一覧したくなったとき。**OM** は作る前に部品の状態を並べて本人に見せたいとき（入れるかは相談。軽い代わりは見本の HTML ＋ `scripts/check_ui.cjs`）。

## 2. できること（全部）
- **story（CSF＝Component Story Format）**: `Button.stories.tsx` に状態を名前つきで1つずつ書く。v11 のひな形は **CSF Next**: `preview.meta()` と `meta.story()`、設定は `definePreview()` と `defineMain()`（✅ ひな形・型）。前の `Meta`・`StoryObj` の形も使えるはず（❓）。
- **args と controls**: args＝部品に渡す値。Controls の板で画面から変えられる。`argTypes: { backgroundColor: { control: 'color' } }`、色・日付の名前で自動で選ぶ `controls.matchers`（✅ ひな形）。
- **actions**: `fn()` を args に入れると、押したことが Actions の板に出る（✅ ひな形）。
- **play 関数（操作のテスト）**: 描いたあとに自動で押す・打つ・確かめる。`storybook/test` の `expect`・`userEvent`・`within`・`screen`・`waitFor`・`fn`・`spyOn`・`mocked`・`sb.mock`（モジュールの差し替え）など（✅ 型の exports）。一歩ずつ見直す画面（interaction debugger）（✅ README）。
- **a11y アドオン**（`@storybook/addon-a11y`。中身は axe-core ^4.2.0 ✅）: story ごとに axe の結果を板に出す。`parameters.a11y` は `test: 'off' | 'todo' | 'error'`（error ならテスト失敗）、`context`（調べる範囲）、`options`（axe の RunOptions）、`config`（axe の configure）、`disable`。`globals.a11y.manual: true` で自動で走らせない（✅ 型）。規則の中身は `16-axe-core.md`。
- **viewport（画面の大きさ）**: 本体に入っている（`storybook/viewport`）。`INITIAL_VIEWPORTS` に iphone5〜iphone14promax（`iphone14` は 390×844）、`MINIMAL_VIEWPORTS`。`parameters.viewport.options`、`globals.viewport: { value, isRotated }`（✅ 型）。
- **backgrounds（背景の色）**: 本体に入っている。`parameters.backgrounds.options: { key: { name, value } }`、`globals.backgrounds: { value, grid }`（方眼の表示も）（✅ 型）。
- **docs・autodocs**: `tags: ['autodocs']` で、部品の説明ページ（props の表と全部の story）を自動で作る（✅ ひな形）。MDX で自由な説明ページも（`@storybook/addon-docs`、✅ npm・ひな形 `Configure.mdx`）。
- **疑似の状態を固定**（`storybook-addon-pseudo-states` 11.0.4、公式リポジトリ ✅）: `parameters.pseudo: { hover, active, focusVisible, focus, … }` で `:active` などを固定して並べる（✅ 型）。Tailwind 4 の `active:` に効くかは ❓。
- **Next.js 用のまね（mock）**: `@storybook/nextjs-vite/navigation.mock`・`router.mock`・`link.mock`・`headers.mock`・`cache.mock`、`parameters.nextjs: { appDirectory, router }`（✅ exports・型）。next/font・next/image がそのまま動くか、Server Components 用の `features.experimentalRSC` の中身は ❓。
- **Vitest で走らせる**（`@storybook/addon-vitest`）: 全部の story を Vitest のテスト（本物のブラウザ）として走らせ、結果を Storybook の画面にも出す（✅ README・peer）。`storybookTest({ configDir, storybookScript, storybookUrl, tags })`（✅ 型）。
- **よそのテストで再利用**: `composeStories`・`setProjectAnnotations`（✅ 型）。
- **見た目の比較（visual tests）**: `@chromatic-com/storybook` 5.6.1（storybook ^11 対応 ✅）＋ `chromatic` 18.18.1。外のサービスで、無料枠と料金は ❓。0円でやるなら Playwright の `toHaveScreenshot` で story の画面を撮る（`17-playwright.md`）（判断）。
- **見た目の型（theming）**: `storybook/theming/create` の `create()` で Storybook 自体の色・書体を変える（✅ exports、項目名 ❓）。部品側の明暗は `@storybook/addon-themes`（使い方 ❓）。
- **そのほか**: `addon-links`（story どうしのリンク）、`addon-mcp`（「AI が story を書いてテストするのを助ける」✅ npm）、`@storybook/addon-designs` 13.0.0（デザインの絵を横に）。CLI は `storybook dev`・`build`（静的なサイト）・`init`・`upgrade`（✅ bin）。

## 3. 事実（✅/❓）
- 版: 11.0.4（11.0.0 は 2026-12-01）。10 系は 2025-10〜2026-09 に 7 回の小さな版 → 更新は続いている（✅ npm の time）。ライセンス MIT（✅）。ESM だけ（`"type": "module"` ✅）。
- React 19・Next.js: `@storybook/nextjs-vite` の peer は next ^15 || ^16、react ^18 || ^19、vite ^6.3 || ^7 || ^8、typescript ^5.9 || ^6 || ^7（✅）。Webpack 版 `@storybook/nextjs` も next ^15 || ^16（✅）。
- **どちらを選ぶか**: create-storybook 11.0.4 のコードは「ふつうは nextjs-vite をすすめる（速く、新しいテストの機能に対応）」と書き、`next.config` に webpack の設定か Babel の設定があるときだけ Webpack 版も選ばせる（✅ ソース）。3つのアプリとも、どちらもない（✅）→ **nextjs-vite**。
- 大きさ（展開後）: storybook 16.2MB、nextjs-vite 1.4MB、addon-docs 1.3MB（✅ npm）。開発用で、アプリの本番には入らない（判断）。
- iPhone・PWA: 開発用の別のページなので、Service Worker・ホーム画面・Safari のくせは確かめられない。viewport は大きさだけ（判断）。
- 使いやすさ: a11y の板は axe-core の結果（自動で分かるのは一部 → `16-axe-core.md`）。

## 4. 3つのアプリで
- **いまの状態**: 3つとも入っていない（✅ package.json）。TS は vitest 5.0.2・@vitejs/plugin-react・@playwright/test 1.56.1、KR は vitest ^4.1.11（✅）→ addon-vitest の条件（vitest ^4 || ^5）に合う。OM は vitest なし、TypeScript 7.0.2（peer の範囲内 ✅）。
- **OM**: 黒いボタン（ふつう・押した・押せない・待ち・長い文言・タイ語）、白い角丸カード（24px）、浮いたカプセルの下タブ（5つ、選ばれた所）、グレーの切り替え、右下の黒い ＋ を story にして並べて見せる。文言は言語ファイルから、動きは控えめ、地の色 `#FDFBF8` を既定に（ご決定どおり）。気になる点: `web/` に設定と devDependencies が増える。書体は `next/font/google` で、同じに出るかは ❓。
- **KR**: 表・数字・取引の行の部品カタログに。`storybook build` した静的なページを「部品の見本帳」として見せる（判断）。月額 0 円なので Chromatic は使わない（判断）。
- **TS**: `components/ui`（shadcn/ui）と `docs/DESIGN_SYSTEM.md` のトークンを並べる。今の `vitest.config.mts` は `environment: "node"` なので、story はブラウザの別の project として足す（判断）。

## 5. 入れ方
```bash
# アプリのフォルダで（OM なら web/）。対話で nextjs-vite を選ぶ
npm create storybook@latest        # create-storybook 11.0.4（✅ npm）。コマンドの形は ❓
# 手で入れるなら
npm i -D storybook@^11 @storybook/nextjs-vite@^11 vite @storybook/addon-a11y@^11 @storybook/addon-docs@^11 storybook-addon-pseudo-states@^11
npm i -D @storybook/addon-vitest@^11 vitest @vitest/browser-playwright   # テストもするとき
npx storybook dev -p 6006          # 見る（6006 は慣例の番号 ❓）
npx storybook build                 # 静的なサイトに
```

## 6. レシピ
**① OM の設定（白い地・iPhone の大きさ・axe を厳しく・言語ファイル）** — 目的: どの story も OM と同じ条件で開く。
```tsx
// web/.storybook/main.ts
import { defineMain } from '@storybook/nextjs-vite/node';
export default defineMain({
  framework: '@storybook/nextjs-vite',
  stories: ['../src/**/*.stories.@(ts|tsx)'],
  addons: ['@storybook/addon-docs', '@storybook/addon-a11y', 'storybook-addon-pseudo-states'], // main と preview の両方に書くかは ❓
  staticDirs: ['../public'],
});

// web/.storybook/preview.tsx
import { definePreview } from '@storybook/nextjs-vite';
import addonA11y from '@storybook/addon-a11y';
import addonDocs from '@storybook/addon-docs';
import addonPseudo from 'storybook-addon-pseudo-states';
import { INITIAL_VIEWPORTS } from 'storybook/viewport';
import { NextIntlClientProvider } from 'next-intl';
import ja from '../messages/ja.json';
import '../src/app/globals.css';

export default definePreview({
  addons: [addonDocs(), addonA11y(), addonPseudo()],
  parameters: {
    layout: 'centered',
    nextjs: { appDirectory: true },
    viewport: { options: INITIAL_VIEWPORTS },
    backgrounds: { options: { om: { name: 'OM の白', value: '#FDFBF8' }, card: { name: 'カード', value: '#FFFFFF' } } },
    a11y: { test: 'error' },
  },
  initialGlobals: { viewport: { value: 'iphone14', isRotated: false }, backgrounds: { value: 'om' } },
  decorators: [(Story) => (<NextIntlClientProvider locale="ja" messages={ja}><Story /></NextIntlClientProvider>)],
});
```

**② OM の黒いボタン、全部の状態** — 目的: 作る前に本人へ「押した・押せない・待ち」を並べて見せる。
```tsx
// web/src/components/BlackButton.tsx
'use client';
import type { ButtonHTMLAttributes } from 'react';
type Props = ButtonHTMLAttributes<HTMLButtonElement> & { loading?: boolean };
export function BlackButton({ loading, disabled, children, ...rest }: Props) {
  return (
    <button type="button" {...rest} disabled={disabled || loading} aria-busy={loading || undefined}
      className="min-h-12 min-w-11 rounded-full bg-ink px-6 font-black text-ivory transition-transform duration-150
                 active:scale-[0.97] disabled:bg-ink/25 disabled:text-ivory/90 motion-reduce:transition-none">
      {children}
    </button>
  );
}

// web/src/components/BlackButton.stories.tsx
import preview from '../../.storybook/preview';
import { fn } from 'storybook/test';
import ja from '../../messages/ja.json';
import { BlackButton } from './BlackButton';

const label = ja.upload.save; // 「保存する」（✅ OM のキー）
const meta = preview.meta({ title: 'OM/BlackButton', component: BlackButton, tags: ['autodocs'], args: { children: label, onClick: fn() } });
export const Normal = meta.story();
export const Pressed = meta.story({ parameters: { pseudo: { active: true } } });
export const Disabled = meta.story({ args: { disabled: true } });
export const Loading = meta.story({ args: { loading: true } });
export const LongText = meta.story({ args: { children: `${label}${label}${label}` } });
// タイ語: messages/th.json の同じキーで story を1つ足す
```

**③ play 関数のテスト** — 目的: 押すと1回だけ呼ばれる・押せないときは呼ばれない、を自動で確かめる。
```tsx
// BlackButton.stories.tsx に足す
import { expect, userEvent, within } from 'storybook/test';
export const ClickOnce = meta.story({
  play: async ({ canvasElement, args }) => {
    const button = within(canvasElement).getByRole('button', { name: label });
    await userEvent.click(button);
    await expect(args.onClick).toHaveBeenCalledTimes(1);
  },
});
export const DisabledNoClick = meta.story({
  args: { disabled: true },
  play: async ({ canvasElement, args }) => {
    const button = within(canvasElement).getByRole('button');
    await expect(button).toBeDisabled();
    await userEvent.click(button, { pointerEventsCheck: 0 });
    await expect(args.onClick).not.toHaveBeenCalled();
  },
});
```

**④ a11y を Vitest で全部の story に** — 目的: `npx vitest` で、全部の story の描画・play・axe を一度に確かめる（TS・KR 向け）。
```ts
// vitest.config.mts（TS の今の設定に project を1つ足す例）
import { defineConfig } from 'vitest/config';
import { storybookTest } from '@storybook/addon-vitest/vitest-plugin';
import { playwright } from '@vitest/browser-playwright';
export default defineConfig({
  test: {
    projects: [
      { extends: true, test: { name: 'unit', environment: 'node', include: ['**/*.test.{ts,tsx}'] } },
      {
        extends: true,
        plugins: [storybookTest({ configDir: '.storybook' })],
        test: { name: 'storybook', browser: { enabled: true, headless: true, provider: playwright(), instances: [{ browser: 'chromium' }] } },
      },
    ],
  },
});
// 1つの story だけ違反を「あとで直す」にする: meta.story({ parameters: { a11y: { test: 'todo' } } })
```
（`projects`・`instances` の書き方は記憶 ❓。`storybookTest`・`playwright()` は ✅ 型）

## 7. 気をつけること・確かめ方
- 入れる前に本人と相談（OM は部品が少ないうちは見本の HTML のほうが軽い）。story の文言も言語ファイルから。
- `a11y: { test: 'error' }` は axe の結果だけ。読み上げの順番・指の届きやすさは人が見る（`16-axe-core.md`）。
- 押した見た目の固定と、実際に `:active` が付くか（iPhone の Safari は付かないことがある ❓）は別に確かめる。
- 確かめ方: `npx storybook dev` → viewport を iphone14 で全部の story を見る → a11y の板が 0 件か → `npx vitest --project storybook`。
