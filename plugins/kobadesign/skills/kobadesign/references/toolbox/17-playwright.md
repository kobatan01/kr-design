# 17 Playwright（`playwright`・`@playwright/test`）— 本物のブラウザを自動で動かし、iPhone の大きさで写真・操作・確かめをする
> 出どころ: npm（playwright・@playwright/test 1.65.2）／入れたパッケージの型定義（`types/types.d.ts`・`types/test.d.ts`）・`browsers.json`・機器の一覧（`devices`）・CLI のコード／この作業の環境の playwright 1.63.0 で動かした結果／TS の `playwright.config.ts` と `e2e/`／https://github.com/microsoft/playwright 。https://playwright.dev はこの環境から開けなかった。　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- Chromium・Firefox・WebKit をプログラムで動かす。使い方は2つ: ライブラリの `playwright`（スクリプトで開いて写真を撮る。このスキルの `scripts/check_ui.cjs`）と、テストの道具 `@playwright/test`（`npx playwright test`。並列・報告・写真の比較）。
- 提案するとき: 画面を作った／直したら**毎回** iPhone の大きさで写真とエラーを見る（OM の作業のしかたと同じ）。見た目が変わっていないかの比較、「視差効果を減らす」、日本語とタイ語、WebKit で Safari に近い確認。

## 2. できること（全部）
- **ブラウザ**（✅ 1.65.2 の browsers.json）: Chromium（Chrome for Testing 159）・Chromium headless shell・Firefox 159・**WebKit 27.2**（Safari のエンジン。iPhone の Safari にいちばん近いが、同じではない（判断））。
- **機器の型（devices）207 個**（✅）: iPhone 15〜17・Air・16e・17e など。1つに userAgent・viewport・screen・deviceScaleFactor 3・`isMobile`・`hasTouch`・`defaultBrowserType: 'webkit'` が入る。iPhone 17e は screen 390×844・viewport 390×651（上下のバーの分だけ低い ✅）。
- **まね（emulation）**（✅ 型）: `viewport`・`screen`・`deviceScaleFactor`・`isMobile`（meta viewport を効かせる）・`hasTouch`・`userAgent`・`locale`（`ja-JP`・`th-TH`）・`timezoneId`・`geolocation`＋`permissions`・`colorScheme`・**`reducedMotion: 'reduce'`**・`forcedColors`・`contrast: 'more'`・`offline`・`serviceWorkers: 'allow' | 'block'`・`bypassCSP`。途中で変えるなら `page.emulateMedia({ reducedMotion, colorScheme, forcedColors, contrast })`。
- **写真**（✅ 型・動かした）: `page.screenshot({ fullPage, clip, animations: 'disabled', mask, scale, caret })`、`locator.screenshot()`（部品だけ）。
- **見た目の比較**: `await expect(page).toHaveScreenshot('home.png', { maxDiffPixelRatio, maxDiffPixels, threshold, mask, maskColor, animations, stylePath, fullPage })`（✅ 型）。初回は基準を書いて失敗、2回目から比べる。基準のファイル名にプロジェクト名と OS（`-linux`）が付く（✅ 動かした）。更新は `-u, --update-snapshots [mode]`（all・changed・missing・none）（✅）。
- **読み上げの形で比べる**: `locator.ariaSnapshot()`・`toMatchAriaSnapshot()`（✅ 型）。
- **探し方**: `getByRole`・`getByLabel`・`getByText`・`getByTestId`。押せるまで自動で待つ。`toBeVisible`・`toHaveURL` などの確かめ（✅ TS の e2e）。
- **指の操作**: `hasTouch: true` で `locator.tap()`（hasTouch が必要 ✅）、`page.touchscreen.tap(x, y)`（✅）。ピンチ・スワイプの専用の命令はない（❓）。
- **ネットワーク**: `page.route()`・`context.route()` で返事を差し替え・止める、`routeFromHAR()`、`routeWebSocket()`、`recordHar`、`context.setOffline(true)`（✅ 型）。**Service Worker が受けた要求は route で止められない** → `serviceWorkers: 'block'`（✅ 型の注意。TS の offline.spec.ts も同じ）。
- **時計**: `page.clock.install()`・`setFixedTime()`・`setSystemTime()`・`fastForward()`・`runFor()`・`pauseAt()`・`resume()`（✅ 型）。「午前4時より前は前の日」「◯年前の今日」を決まった日時で試せる。
- **トレース（記録）**: `trace: 'off' | 'on' | 'retain-on-failure' | 'on-first-retry' | …`（✅）。重く、画面の写真も入るので**ふだんは off**、調べるときだけ `npx playwright test --trace on` → `npx playwright show-trace`（✅ CLI）。動画 `video`、失敗時の写真 `screenshot: 'only-on-failure'`（✅）。
- **テストの道具**: `projects`（機器・言語ごと）・`fullyParallel`・`retries`・`webServer`（`next dev` を立ち上げる）・`reporter`（list・html・github）・`testInfo.attach()`・`test.use()`・`test.skip()`。CLI は `--project`・`--headed`・`--debug`・`--ui`・`--last-failed`・`--only-changed`・`--repeat-each`、`show-report`・`merge-reports`・`install`・`init-agents`（✅ CLI のコード）。
- **PWA**: Service Worker は Chromium だけ（✅ 型の注意）。`context.serviceWorkers()` と `'serviceworker'` のできごと。ホーム画面に追加・Web Push・バッジは試せない（判断）。
- **AI 向け**: 1.65 には `playwright-cli` などのスキルの文書と `mcp` のコマンドが入っている（✅ パッケージの中）。

## 3. 事実（✅/❓）
- 版 1.65.2（2026-12-10 更新 ✅）、Apache-2.0（✅）、Node 20 以上（✅）。展開後 5.1MB ＋ブラウザは別に下ろす（大きさ ❓）。
- **Claude のクラウドのセッション**: playwright 1.63.0 と Chromium（`/opt/pw-browsers`、`PLAYWRIGHT_BROWSERS_PATH`）が最初から入っていて、`require('playwright')` が動く（✅）。`playwright install` はしない。**WebKit と Firefox は入っていない**（WebKit は起動できなかった ✅）→ WebKit の確認は自分のパソコンか CI で。
- 版ごとに決まったブラウザを使う（1.65.2 は chromium 1255、クラウドは 1243＝1.63 用 ✅）。アプリの版を上げると、クラウドでブラウザが合わないことがある（❓）。
- React 19・Next.js 15/16: できあがったページを動かすので、作り方に関係しない。`webServer` で `next dev`／`next start` を立てる（✅ TS）。
- iPhone の Safari との違い（判断・❓）: Linux の WebKit は iOS ではない。書体、safe-area（下の丸い所）、`100vh`／`dvh`、`:active`、ホーム画面のアプリは本物の iPhone で最後に確かめる。

## 4. 3つのアプリで
- **TS**（入っている ✅）: @playwright/test 1.56.1。`testDir: ./e2e`、プロジェクト `mobile`（Desktop Chrome を 375×812）と `desktop`（1280×800）、`trace: 'on-first-retry'`、`webServer` は CI で `pnpm start`・ふだん `pnpm dev`、`SETUP_ENABLED=1`（✅）。e2e は 19 ファイル（smoke・layout・offline・nav-tabs など）。横にはみ出さないか（scrollWidth − clientWidth）、`locale: 'th-TH'` の確かめも既にある（✅ smoke）。足すなら: iPhone の型のプロジェクト、axe（16）、動きを減らす、主な画面の写真比較。
- **OM**（入っていない ✅）: 画面の確認は「Playwright・iPhone の大きさ・写真とブラウザのエラー」（✅ CLAUDE.md）で、いまは `check_ui.cjs` のようなスクリプトで行う。e2e を足すのは PHASE 3 で本物のデータにつなぐころ（判断）。「派手な動きは使わない」を動きを減らすテストで守れる。ja と th の両方。
- **KR**（入っていない ✅、vitest だけ）: まず `check_ui.cjs` か 16 の `a11y-ci.mjs` で十分（判断）。Playwright 自体は無料（✅ ライセンス）。

## 5. 入れ方
```bash
npm i -D @playwright/test                 # TS は pnpm add -D @playwright/test
npx playwright install chromium webkit    # 自分のパソコン・CI だけ（クラウドではしない）
npx playwright test --project iphone-ja   # 1つのプロジェクトだけ
npx playwright test -u                    # 写真の基準を作り直す（見た目を変えたと決めたときだけ）
```

## 6. レシピ
**① iPhone の大きさで、日本語とタイ語の写真を比べる** — 目的: 文言の長さ（タイ語は長くなりやすい）で崩れていないか、見た目が意図せず変わっていないかを毎回見る（✅ 同じ形を動かした）。
```ts
// playwright.config.ts（projects に足す）
import { defineConfig, devices } from '@playwright/test';
export default defineConfig({
  expect: { toHaveScreenshot: { maxDiffPixelRatio: 0.01, animations: 'disabled' } },
  use: { trace: 'off' },
  projects: [
    { name: 'iphone-ja', use: { ...devices['iPhone 15'], browserName: 'chromium', locale: 'ja-JP', timezoneId: 'Etc/GMT-9' } }, // UTC+9
    { name: 'iphone-th', use: { ...devices['iPhone 15'], browserName: 'chromium', locale: 'th-TH', timezoneId: 'Etc/GMT-7' } }, // UTC+7
  ],
});

// e2e/look.spec.ts
import { test, expect } from '@playwright/test';
for (const path of ['/login', '/setup']) { // TS の例。ログイン後の画面は e2e の signIn のあとで
  test(`iPhone で崩れない: ${path}`, async ({ page }) => {
    await page.goto(path);
    await page.evaluate(() => document.fonts.ready);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow).toBe(0);                                  // 横にはみ出さない
    await expect(page).toHaveScreenshot(`${path.replace(/\W+/g, '_') || 'home'}.png`, {
      fullPage: true,
      mask: [page.locator('time')],                            // 日時など毎回変わる所は隠す
    });
  });
}
```
- `browserName: 'chromium'` はクラウドに WebKit がないため。ことばはアプリの決め方に合わせる（OM は `/ja`・`/th` の URL、TS は `taisuta-locale` の cookie）。基準の写真は同じ OS で作る。

**② 「視差効果を減らす」で困らないテスト** — 目的: 動きを減らす設定では、位置の動きを消してフェードだけになることを確かめる（✅ 動かした）。
```ts
import { test, expect } from '@playwright/test';
test('動きを減らす設定: ボタンは縮まず、カードは動かずに出る', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });     // または test.use({ reducedMotion: 'reduce' })
  await page.goto('/');
  const save = page.getByRole('button', { name: '保存する' });
  expect(await save.evaluate((el) => getComputedStyle(el).transitionProperty)).toBe('none');
  expect(await page.locator('.card').first().evaluate((el) => getComputedStyle(el).animationName)).not.toMatch(/rise|slide/);
  await save.tap();                                         // iPhone の型なら hasTouch が入っている
});
```
- Tailwind 4 なら `motion-reduce:transition-none` を付けた部品で通る（判断）。

**③ WebKit（Safari に近い）で走らせる** — 目的: iPhone の Safari のくせを、本物の iPhone の前に見つける（❓ この環境に WebKit がなく、動かしていない）。
```ts
// playwright.config.ts の projects に足す（自分のパソコンか CI で）
{ name: 'iphone-webkit', use: { ...devices['iPhone 15'] } },  // defaultBrowserType が webkit
// 走らせ方: npx playwright install webkit && npx playwright test --project iphone-webkit
```
- CI でだけ動かすなら `projects` を `process.env.CI` で足し分ける（判断）。

**④ スクリプトで1枚撮る（テストの道具なし）** — 目的: 見本の HTML やページをすぐ点検する。
```bash
node .claude/skills/kobadesign/scripts/check_ui.cjs mock.html --frames ".phone" --locale th-TH --reduced-motion
```
- 写真・エラー・axe・44px 未満の押す所をまとめて日本語で出す（`scripts/README.md`）。

## 7. 気をつけること・確かめ方
- トレースは off が基本（重い・画面の中身が残る）。失敗を調べるときだけ `--trace on`。
- 写真の比較は、書体の読み込み（`document.fonts.ready`）・アニメーション（`animations: 'disabled'`）・日時（`mask` や `page.clock`）をそろえないと毎回ずれる。
- 位置情報（geolocation）はテストでも入れない（OM の約束）。地図は `mask` で隠す。
- Service Worker があると route と offline が効かない所がある → `serviceWorkers: 'block'`。
- 本物の iPhone での最後の確認（ホーム画面のアプリ、safe-area、押した見た目）は残す。
- 確かめ方: わざと崩した画面（はみ出し・動き）で、テストがちゃんと失敗するかを一度見る。
