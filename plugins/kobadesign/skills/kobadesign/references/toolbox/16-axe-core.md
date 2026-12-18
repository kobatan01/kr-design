# 16 axe-core（`axe-core`・`@axe-core/playwright`）— 画面の使いやすさ（アクセシビリティ）の問題を、機械で見つける検査エンジン
> 出どころ: npm（axe-core 4.14.1・@axe-core/playwright 4.14.1・@axe-core/react 4.14.1）／入れたパッケージの README・`axe.d.ts`・`locales/`／この作業で Chromium に axe を入れて `axe.getRules()` を数えた結果と、AxeBuilder を実際に動かした結果／https://github.com/dequelabs/axe-core ・https://github.com/dequelabs/axe-core-npm 　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- ページを調べ、WCAG（使いやすさの国際的な決まり）に合わない所を「どこが・なぜ・どれくらい重いか」で返す。Storybook の a11y アドオン、Playwright の AxeBuilder、このスキルの `scripts/check_ui.cjs` の中身はこれ。
- 軽いので、**画面を作った／直したあと毎回**すすめてよい（3つのアプリ全部）。とくに: 薄い灰色の文字、名前のないアイコンだけのボタン（＋・×・lucide のボタン）、画像の代わりの文字（alt）、タイ語の部分の `lang="th"`。

## 2. できること（全部）
- **規則（rule）105 個**（✅ 4.14.1 の `getRules()`）。種類（`cat.*`）: keyboard・text-alternatives・aria・name-role-value・time-and-media・forms・structure・color・parsing・semantics・language・sensory-and-visual-cues・tables。
- **タグで選ぶ**（✅ 数えた）: `wcag2a` 62・`wcag2aa` 3（color-contrast・meta-viewport・valid-lang）・`wcag21a` 1（label-content-name-mismatch）・`wcag21aa` 3（autocomplete-valid・avoid-inline-spacing・css-orientation-lock）・`wcag22aa` 1（target-size）・`wcag2aaa` 3・`best-practice` 30・`section508` 22・`experimental` 6・`deprecated` 5。ほかに EN-301-549・RGAA・ACT などのタグも付いている。
- **ふだんは止まっている規則**（✅ `enabled: false`）: `target-size`（押す所 24px。WCAG 2.2 の AA）・`color-contrast-enhanced`（7:1、AAA）・`identical-links-same-purpose`・`meta-refresh-no-exceptions` と古い規則。`runOnly` のタグに `wcag22aa` を入れると target-size も走る（✅ 試した）。
- **よく出る規則**: color-contrast（文字 4.5:1・大きい文字 3:1）、button-name、link-name、image-alt、label、html-has-lang・valid-lang、document-title、heading-order、page-has-heading-one、landmark-one-main・region、meta-viewport（拡大を止めない）、scrollable-region-focusable、nested-interactive、aria-* の規則。日本語の説明つき（✅ ja.json）。
- **結果の形**（✅ 型）: `violations`（違反）・`incomplete`（決められない＝人が見る）・`passes`・`inapplicable`。1か所ごとに `target`（セレクタ）・`html`・`impact`（`minor` 軽・`moderate` 中・`serious` 深刻・`critical` 重大）・`failureSummary`、`any/all/none` の `data`（色の差なら `fgColor`・`bgColor`・`contrastRatio`・`expectedContrastRatio`・`fontSize`・`fontWeight` ✅ 実物）。
- **API**（✅ `axe.d.ts`）: `axe.run(context?, options?)`・`axe.configure(spec)`・`axe.getRules(tags?)`・`axe.reset()`・`axe.resetLocale()`・`axe.registerPlugin()`・`axe.setup()/teardown()`・`axe.runPartial()/finishRun()`（別の origin の iframe も）・`axe.frameMessenger()`・`axe.cleanup()`・`axe.version`。
  - run の options: `runOnly`（タグか規則）・`rules`（`{ id: { enabled } }`）・`resultTypes`・`reporter`・`selectors`・`ancestry`・`xpath`・`absolutePaths`・`iframes`・`elementRef`・`frameWaitTime`・`preload`・`performanceTimer`・`pingWaitTime`。
  - configure: `locale`・`rules`・`checks`（自分の規則も作れる）・`standards`・`reporter`・`branding`・`disableOtherRules`・`noHtml`・`allowedOrigins`。
  - 範囲: `{ include, exclude }`（✅ 型。AxeBuilder でも）。
- **日本語の説明**（✅）: `locales/ja.json` がある。105 規則のうち 104 が訳されている（`aria-tab-name` だけ英語）。使い方は `axe.configure({ locale: ja })`。**タイ語（th）はない**（✅ locales の一覧）。
- **@axe-core/playwright**（✅ README・型・動かした）: `new AxeBuilder({ page, axeSource? })` に `.include()`・`.exclude()`・`.withTags()`・`.withRules()`・`.disableRules()`・`.options()`・`.setLegacyMode()`・`.analyze()`。全部の iframe に自動で入る。`withTags`・`withRules`・`options` は後のものが前を上書き。
- **@axe-core/react**: README に「React 18 以上には対応していない」（✅）→ 3つのアプリ（React 19）では使わない。
- 自動で見つかるのは WCAG の問題の**平均 57%**（✅ README）。残りは人が見る（7章）。

## 3. 事実（✅/❓）
- 版 4.14.1。新しい小さな版は 3〜5 か月ごと、安全の直しは 18 か月前の版まで（✅ README）。npm の更新は 2026-12-09（✅）。
- ライセンス **MPL-2.0**（✅ LICENSE、@axe-core/playwright も）。ファイル単位のコピーレフト（axe-core のファイルを書き換えて配るときだけ、その部分を公開）。テストの道具として使うだけなら問題になりにくい（判断）。
- 大きさ: 展開後 3.4MB、`axe.min.js` は約 640KB（✅）。開発・テスト用で、アプリには入れない（判断）。
- ブラウザ: Edge・Chrome・Firefox・Safari 7 以上（✅ README）。JSDOM は一部だけで、**color-contrast は JSDOM で動かない**（✅ README）→ Vitest の node／jsdom では色の差を調べられない。本物のブラウザ（Playwright）で。
- @axe-core/playwright は Node 22.12 以上（✅ engines）、peer は playwright-core（✅）。**`browser.newPage()` で作ったページでは失敗する**（「Please use browser.newContext()」✅ 動かした）。`browser.newContext()` から作る。@playwright/test の `page` はそのままで大丈夫（✅ 動かした）。
- React 19・Next.js 15/16: できあがった画面（DOM）を調べるので、作り方に関係しない（判断）。iPhone の Safari そのものでは動かせない。Playwright の webkit なら近い（17）。

## 4. 3つのアプリで
- **いまの状態**: 3つとも直接は入っていない。KR と TS には eslint-plugin-jsx-a11y の中に axe-core 4.13.0 が入っている（✅ lockfile・pnpm の中）が、テストには使っていない。TS は @playwright/test 1.56.1 があるので、@axe-core/playwright を足すだけ。
- **OM**: 地の色 `#FDFBF8` に対して、`--color-taupe #a08e79` は 3.06:1、`--color-sand #d3c6b4` は 1.63:1 で、小さい文字には足りない。`--color-warm #6b625a` は 5.78:1、`--color-ink` は 17.6:1（✅ 計算）。見本のボード（試作 v3.6）は `#aaaaaa` の補足文字が 2.25:1 で 53 か所出た（✅ check_ui）。
  - ご決定とぶつかる点: 補足の文字を 4.5:1 にすると、薄い灰色の上品さが少し減る → 色を決めるときに本人と相談。ホームの上の淡いピンクと薄紫のグラデーション、写真の上の文字は axe が決められない（incomplete）→ 写真で人が見る。
  - 右下の黒い ＋ や色つきのアイコンだけのボタンには `aria-label`（言語ファイルから）。
- **KR**: 暗い画面の数字・赤と緑の損益。色の差は axe、「色だけで伝えていないか（▲▼・符号）」は人が見る。
- **TS**: タイ語の文字に `lang="th"`（valid-lang）。正誤の色、lucide のアイコンボタンの名前。

## 5. 入れ方
```bash
npm i -D @axe-core/playwright          # axe-core も一緒に入る（~4.14.1）
pnpm add -D @axe-core/playwright axe-core   # TS は pnpm（日本語の説明を使うなら axe-core も）
npm i --prefix .claude/skills/kobadesign/scripts   # このスキルの check_ui.cjs 用
```

## 6. レシピ
**① 主なページを全部調べる Playwright テスト（重大・深刻だけで失敗）** — 目的: いつもの `pnpm e2e` に足し、どのページも同じ基準で見る（✅ 同じ形を動かした）。
```ts
// e2e/a11y.spec.ts（TS の例。OM は ['/ja', '/ja/memories', '/ja/albums', '/ja/settings'] など）
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const pages = ['/login', '/setup']; // ログインが要るページは、いまの e2e のサインイン（signIn）のあとに同じ形で
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];

for (const path of pages) {
  test(`使いやすさ: ${path}`, async ({ page }, testInfo) => {
    await page.goto(path);
    await page.evaluate(() => document.fonts.ready);
    const results = await new AxeBuilder({ page }).withTags(TAGS).analyze();
    await testInfo.attach('axe.json', { body: JSON.stringify(results.violations, null, 2), contentType: 'application/json' });
    const heavy = results.violations.filter((v) => v.impact === 'serious' || v.impact === 'critical');
    expect(heavy.map((v) => `${v.impact} ${v.id}（${v.nodes.length} か所）${v.help}`)).toEqual([]);
  });
}
```

**② CI 用の小さな検査（テストの道具なしで、重大・深刻があれば終了コード 1）** — 目的: KR のように Playwright Test が無いアプリでも、公開前に1行で確かめる（✅ 動かした）。
```js
// scripts/a11y-ci.mjs — node scripts/a11y-ci.mjs http://localhost:3000/ http://localhost:3000/trades
import { chromium } from 'playwright';
import { AxeBuilder } from '@axe-core/playwright';

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 390, height: 844 }, locale: 'ja-JP' }); // newPage() ではなく context から
let bad = 0;
for (const url of process.argv.slice(2)) {
  const page = await context.newPage();
  await page.goto(url, { waitUntil: 'load' });
  const r = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
  const heavy = r.violations.filter((v) => ['serious', 'critical'].includes(v.impact));
  console.log(`${heavy.length ? 'NG' : 'OK'} ${url}`);
  for (const v of heavy) console.log(`  [${v.impact}] ${v.id} ${v.nodes.length}か所 ${v.nodes[0].target.join(' ')}`);
  bad += heavy.length;
  await page.close();
}
await browser.close();
process.exit(bad ? 1 : 0);
```

**③ 説明を日本語にする** — 目的: 本人に見せる報告を日本語で（✅ 動かした）。
```ts
// axe-core もアプリに直接入れておく（pnpm は入れないと node_modules/axe-core ができない）
import fs from 'node:fs';
const dir = 'node_modules/axe-core'; // テストはアプリのフォルダから走る
const ja = fs.readFileSync(`${dir}/locales/ja.json`, 'utf8');
const axeSource = fs.readFileSync(`${dir}/axe.min.js`, 'utf8') + `;axe.configure({ locale: ${ja} });`;
const results = await new AxeBuilder({ page, axeSource }).analyze(); // help が「画像には代替テキストがなければなりません」などに
```

**④ 調べる範囲をしぼる・一時的に外す** — 目的: 地図などよその部品を外し、自分の画面だけを見る。
```ts
const r = await new AxeBuilder({ page })
  .include('main')
  .exclude('.map-canvas')          // よそのライブラリの地図
  .disableRules(['region'])        // 理由をコメントに書き、あとで戻す
  .analyze();
```

## 7. 気をつけること・確かめ方
- **axe が分からないこと（人が見る）**（判断。「57%」と「incomplete は人が見る」は ✅ README）: alt の中身が正しいか／読み上げ（VoiceOver）の順番と言い方が自然か／色だけで伝えていないか／キーボードとフォーカスの順番・見え方／指で押しやすい位置（44pt）と押す所どうしの間／動きを減らす設定で困らないか／200% に拡大して崩れないか／ドラッグやスワイプの代わりがあるか（WCAG 2.5.7）／時間で消える表示／文言の分かりやすさ／写真やグラデーションの上の文字。
- 結果が 0 件でも「使いやすい」とは言わない。「機械で見つかる問題は 0」と書く。
- 読み込み中・開いたシート・エラーの表示など、**状態ごとに**調べる（開く操作をしてから `analyze()`）。
- target-size（24px）は WCAG の最低。iPhone の目安 44pt は `check_ui.cjs` で数える。
- 確かめ方: わざと悪い見本（薄い文字・alt なし・20px のボタン）で、ちゃんと失敗することを先に見る。
