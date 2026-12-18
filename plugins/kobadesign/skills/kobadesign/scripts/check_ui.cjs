#!/usr/bin/env node
/*
 * check_ui.cjs — 画面の見本（HTML）やアプリのページを、iPhone くらいの大きさで開いて点検する。
 *
 *   node scripts/check_ui.cjs <file.html か URL> [--out フォルダ] [--width 390 --height 844]
 *        [--frames ".phone"] [--locale ja-JP] [--reduced-motion] [--scale 2] [--min 44]
 *
 * すること: 写真（スクリーンショット）を撮る／コンソールのエラーとページのエラーを集める／
 * axe-core で使いやすさ（アクセシビリティ）を調べる／44×44 CSS px より小さい押す所を数える／
 * 文字の色の差（コントラスト）を axe の結果から拾う／--frames があれば、その枠（スマホの枠など）ごとに分けて報告。
 * 結果は JSON ファイルと、短い日本語のまとめ（標準出力）。トレース（記録）は取らない。
 * 必要なもの: playwright（Claude のクラウドのセッションには最初から入っている）。axe-core は無くても動く（その部分だけ飛ばす）。
 */
'use strict';

const fs = require('fs');
const os = require('os');
const path = require('path');
const { pathToFileURL } = require('url');

const SKILL_SCRIPTS = __dirname;

// ---------- 引数 ----------
function parseArgs(argv) {
  const o = { target: null, out: null, width: 390, height: 844, frames: null, locale: 'ja-JP', reducedMotion: false, scale: 2, min: 44 };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const next = () => {
      const v = argv[++i];
      if (v === undefined) fail(`${a} のあとに値がありません`);
      return v;
    };
    if (a === '--help' || a === '-h') o.help = true;
    else if (a === '--out') o.out = next();
    else if (a === '--width') o.width = num(next(), a);
    else if (a === '--height') o.height = num(next(), a);
    else if (a === '--frames') o.frames = next();
    else if (a === '--locale') o.locale = next();
    else if (a === '--reduced-motion') o.reducedMotion = true;
    else if (a === '--scale') o.scale = num(next(), a);
    else if (a === '--min') o.min = num(next(), a);
    else if (a.startsWith('--')) fail(`知らないオプションです: ${a}（--help で使い方）`);
    else if (!o.target) o.target = a;
    else fail(`調べる物は1つだけ指定してください: ${a}`);
  }
  return o;
}
function num(v, name) {
  const n = Number(v);
  if (!Number.isFinite(n) || n <= 0) fail(`${name} には正の数を書いてください: ${v}`);
  return n;
}
function fail(msg, code = 2) {
  console.error(`check_ui: ${msg}`);
  process.exit(code);
}
const HELP = `使い方:
  node scripts/check_ui.cjs <file.html か URL> [オプション]

オプション:
  --out <フォルダ>       結果の置き場所（既定: 一時フォルダの check_ui/<名前>-<時刻>）
  --width 390 --height 844  画面の大きさ（CSS px。既定は iPhone 16e/17e と同じ 390×844）
  --frames ".phone"      この CSS セレクタに合う枠ごとに分けて報告（見本のボードに何台も並ぶとき）
  --locale ja-JP         ブラウザの言語（th-TH なども可）。ja のときは axe の説明も日本語
  --reduced-motion       「視差効果を減らす」（prefers-reduced-motion: reduce）にして開く
  --scale 2              写真の細かさ（deviceScaleFactor）
  --min 44               押す所の最小の大きさ（CSS px）`;

// ---------- 道具を探す ----------
function loadPlaywright() {
  const tries = [
    () => require('playwright'),
    () => require(require.resolve('playwright', { paths: [process.cwd(), SKILL_SCRIPTS] })),
  ];
  for (const t of tries) {
    try {
      return t();
    } catch (_) {
      /* 次を試す */
    }
  }
  fail(
    'playwright が見つかりません。\n' +
      '  Claude のクラウドのセッションでは最初から入っています（require("playwright")）。\n' +
      '  自分のパソコンでは、アプリのフォルダで npm i -D playwright を入れ、npx playwright install chromium をしてください。',
    3,
  );
}

function findAxe() {
  const dirs = [path.join(SKILL_SCRIPTS, 'node_modules', 'axe-core'), path.join(process.cwd(), 'node_modules', 'axe-core')];
  for (const d of dirs) {
    const file = path.join(d, 'axe.min.js');
    if (fs.existsSync(file)) {
      let version = null;
      try {
        version = JSON.parse(fs.readFileSync(path.join(d, 'package.json'), 'utf8')).version;
      } catch (_) {
        /* 版が読めなくても続ける */
      }
      return { file, dir: d, version };
    }
  }
  return null;
}

// ---------- ページの中で動かす関数 ----------
// 押す所を集めて大きさを測る（CSS px）。--frames があれば、どの枠の中かも付ける。
function measureTargets({ min, framesSel }) {
  const SEL = [
    'button', 'a[href]', '[role="button"]', '[role="link"]', '[role="tab"]', '[role="switch"]',
    '[role="checkbox"]', '[role="radio"]', '[role="menuitem"]', 'input:not([type="hidden"])', 'select', 'textarea', 'summary',
  ].join(',');
  const frames = framesSel ? [...document.querySelectorAll(framesSel)] : [];
  const frameOf = (el) => frames.findIndex((f) => f.contains(el));
  const describe = (el) => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    else if (typeof el.className === 'string' && el.className.trim()) s += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    const role = el.getAttribute('role');
    if (role) s += `[role=${role}]`;
    const name = (el.getAttribute('aria-label') || el.getAttribute('title') || el.textContent || el.getAttribute('value') || '').replace(/\s+/g, ' ').trim().slice(0, 24);
    return name ? `${s}「${name}」` : s;
  };
  const visible = (el) => {
    if (el.closest('[inert],[aria-hidden="true"]')) return false;
    if (typeof el.checkVisibility === 'function' && !el.checkVisibility({ checkVisibilityCSS: true })) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const all = [];
  let inlineSkipped = 0;
  for (const el of document.querySelectorAll(SEL)) {
    if (!visible(el)) continue;
    let r = el.getBoundingClientRect();
    // チェックボックスなどが <label> の中にあるときは、ラベル全体が押す所。
    if (el.tagName === 'INPUT' && /^(checkbox|radio)$/.test(el.type)) {
      const lab = el.closest('label') || (el.labels && el.labels[0]);
      if (lab) {
        const lr = lab.getBoundingClientRect();
        if (lr.width * lr.height > r.width * r.height) r = lr;
      }
    }
    // 文の中のリンクは WCAG 2.5.8 でも例外。数には入れず、別に数える。
    const cs = getComputedStyle(el);
    const besideText = (n) => n && n.nodeType === 3 && /\S/.test(n.textContent);
    if (el.tagName === 'A' && cs.display === 'inline' && (besideText(el.previousSibling) || besideText(el.nextSibling))) {
      inlineSkipped++;
      continue;
    }
    all.push({ el: describe(el), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, frame: frameOf(el) });
  }
  const small = all.filter((t) => t.w < min || t.h < min).sort((a, b) => Math.min(a.w, a.h) - Math.min(b.w, b.h));
  return { min, total: all.length, inlineLinksSkipped: inlineSkipped, tooSmall: small };
}

// axe を走らせ、結果を JSON にできる形にして返す。--frames があれば枠の番号も付ける。
async function runAxe({ framesSel, tags }) {
  const frames = framesSel ? [...document.querySelectorAll(framesSel)] : [];
  const frameOfTarget = (target) => {
    if (!frames.length || !Array.isArray(target) || target.length !== 1 || typeof target[0] !== 'string') return -1;
    let el = null;
    try {
      el = document.querySelector(target[0]);
    } catch (_) {
      return -1;
    }
    return el ? frames.findIndex((f) => f.contains(el)) : -1;
  };
  const res = await window.axe.run(document, {
    runOnly: { type: 'tag', values: tags },
    resultTypes: ['violations', 'incomplete'],
    preload: false, // スタイルシートを読み直さない（file:// でエラーが出るため）
  });
  const pick = (r) => ({
    id: r.id,
    impact: r.impact,
    help: r.help,
    helpUrl: r.helpUrl,
    tags: r.tags.filter((t) => /^wcag|^best-practice$/.test(t)),
    nodes: r.nodes.map((n) => {
      const d = (n.any && n.any[0] && n.any[0].data) || null;
      return {
        target: n.target,
        html: (n.html || '').slice(0, 160),
        impact: n.impact,
        frame: frameOfTarget(n.target),
        failureSummary: n.failureSummary,
        contrast: d && d.contrastRatio !== undefined ? { ratio: d.contrastRatio, expected: d.expectedContrastRatio, fg: d.fgColor, bg: d.bgColor, fontSize: d.fontSize, fontWeight: d.fontWeight } : undefined,
      };
    }),
  });
  return { version: window.axe.version, violations: res.violations.map(pick), incomplete: res.incomplete.map(pick) };
}

// ---------- まとめ ----------
const IMPACT_JA = { critical: '重大', serious: '深刻', moderate: '中', minor: '軽' };
const IMPACT_ORDER = ['critical', 'serious', 'moderate', 'minor'];

function countByImpact(violations, frameIndex) {
  const c = { critical: 0, serious: 0, moderate: 0, minor: 0 };
  for (const v of violations) {
    for (const n of v.nodes) {
      if (frameIndex !== undefined && n.frame !== frameIndex) continue;
      const k = n.impact || v.impact || 'minor';
      c[k] = (c[k] || 0) + 1;
    }
  }
  return c;
}
const impactLine = (c) => IMPACT_ORDER.filter((k) => c[k]).map((k) => `${IMPACT_JA[k]} ${c[k]}`).join('・') || 'なし';
const sum = (c) => IMPACT_ORDER.reduce((s, k) => s + (c[k] || 0), 0);

function contrastSummary(axe) {
  if (!axe) return null;
  const v = axe.violations.find((x) => x.id === 'color-contrast');
  const inc = axe.incomplete.find((x) => x.id === 'color-contrast');
  const examples = (v ? v.nodes : [])
    .filter((n) => n.contrast)
    .sort((a, b) => a.contrast.ratio - b.contrast.ratio)
    .slice(0, 5)
    .map((n) => ({ ratio: n.contrast.ratio, expected: n.contrast.expected, fg: n.contrast.fg, bg: n.contrast.bg, fontSize: n.contrast.fontSize, html: n.html, frame: n.frame }));
  return { failing: v ? v.nodes.length : 0, needsReview: inc ? inc.nodes.length : 0, examples };
}

function textOf(html) {
  return html.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 20);
}

// ---------- 本体 ----------
(async () => {
  const opt = parseArgs(process.argv.slice(2));
  if (opt.help || !opt.target) {
    console.log(HELP);
    process.exit(opt.help ? 0 : 2);
  }

  let url;
  let name;
  if (/^(https?|file):/i.test(opt.target)) {
    url = opt.target;
    name = (new URL(url).pathname.split('/').filter(Boolean).pop() || new URL(url).hostname || 'page').replace(/\.[a-z]+$/i, '');
  } else {
    const file = path.resolve(opt.target);
    if (!fs.existsSync(file)) fail(`ファイルがありません: ${file}`);
    url = pathToFileURL(file).href;
    name = path.basename(file).replace(/\.[a-z]+$/i, '');
  }
  const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\..*/, '').replace('T', '-');
  const outDir = path.resolve(opt.out || path.join(os.tmpdir(), 'check_ui', `${name}-${stamp}`));
  fs.mkdirSync(outDir, { recursive: true });

  const { chromium } = loadPlaywright();
  const axeInfo = findAxe();

  const browser = await chromium.launch();
  const report = {
    target: opt.target,
    url,
    checkedAt: new Date().toISOString(),
    options: { width: opt.width, height: opt.height, scale: opt.scale, locale: opt.locale, reducedMotion: opt.reducedMotion, frames: opt.frames, minTarget: opt.min },
    screenshot: null,
    frameScreenshots: [],
    fonts: [],
    consoleErrors: [],
    pageErrors: [],
    failedRequests: [],
    axe: null,
    axeMissing: null,
    contrast: null,
    tapTargets: null,
    frames: [],
  };

  try {
    const context = await browser.newContext({
      viewport: { width: opt.width, height: opt.height },
      deviceScaleFactor: opt.scale,
      locale: opt.locale,
      reducedMotion: opt.reducedMotion ? 'reduce' : 'no-preference',
      serviceWorkers: 'block', // 古い控え（キャッシュ）でなく、いまの中身を調べる
      bypassCSP: true, // axe を差し込めるように
    });
    const page = await context.newPage();
    let listening = true; // axe を入れる前まで（このスクリプト自身が出すものを数えない）
    page.on('console', (m) => {
      if (listening && m.type() === 'error') report.consoleErrors.push(m.text().slice(0, 500));
    });
    page.on('pageerror', (e) => listening && report.pageErrors.push(String((e && e.stack) || e).slice(0, 800)));
    page.on('requestfailed', (r) => listening && report.failedRequests.push(`${r.url().slice(0, 200)} (${(r.failure() && r.failure().errorText) || '?'})`));

    try {
      await page.goto(url, { waitUntil: 'load', timeout: 45000 });
    } catch (e) {
      fail(`ページを開けませんでした: ${url}\n  ${String(e.message || e).split('\n')[0]}`, 1);
    }
    await page.waitForLoadState('networkidle', { timeout: 5000 }).catch(() => {});
    // 書体（フォント）が読み終わるのを待つ（最大 10 秒）
    await page.evaluate(() => Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 10000))])).catch(() => {});
    await page.waitForTimeout(opt.reducedMotion ? 150 : 500);
    report.fonts = await page
      .evaluate(() => [...new Set([...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family.replace(/["']/g, '')} ${f.weight}`))])
      .catch(() => []);

    // 写真
    const shot = path.join(outDir, 'screenshot.png');
    await page.screenshot({ path: shot, fullPage: true, animations: 'disabled' });
    report.screenshot = shot;

    // 枠
    let frameLabels = [];
    if (opt.frames) {
      frameLabels = await page.evaluate((sel) => {
        return [...document.querySelectorAll(sel)].map((f, i) => {
          const h = f.querySelector('h1,h2,h3,[aria-label]');
          const t = f.id || f.getAttribute('aria-label') || f.getAttribute('data-title') || (h && (h.getAttribute('aria-label') || h.textContent)) || '';
          return `#${i + 1}${t ? ' ' + t.replace(/\s+/g, ' ').trim().slice(0, 20) : ''}`;
        });
      }, opt.frames);
      if (!frameLabels.length) console.error(`check_ui: --frames "${opt.frames}" に合う枠がありません。ページ全体で報告します。`);
      const loc = page.locator(opt.frames);
      for (let i = 0; i < frameLabels.length; i++) {
        const p = path.join(outDir, `frame-${i + 1}.png`);
        try {
          await loc.nth(i).screenshot({ path: p, animations: 'disabled' });
          report.frameScreenshots.push(p);
        } catch (_) {
          /* 見えない枠は飛ばす */
        }
      }
    }

    // 押す所の大きさ
    report.tapTargets = await page.evaluate(measureTargets, { min: opt.min, framesSel: frameLabels.length ? opt.frames : null });

    // axe
    listening = false;
    if (axeInfo) {
      const src = fs.readFileSync(axeInfo.file, 'utf8');
      for (const fr of page.frames()) await fr.addScriptTag({ content: src }).catch(() => {});
      const lang = opt.locale.toLowerCase().split(/[-_]/)[0];
      const localeFile = path.join(axeInfo.dir, 'locales', `${lang}.json`);
      if (lang !== 'en' && fs.existsSync(localeFile)) {
        const loc = JSON.parse(fs.readFileSync(localeFile, 'utf8'));
        await page.evaluate((l) => window.axe.configure({ locale: l }), loc).catch(() => {});
      }
      const tags = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'];
      try {
        report.axe = await page.evaluate(runAxe, { framesSel: frameLabels.length ? opt.frames : null, tags });
        report.axe.tags = tags;
      } catch (e) {
        report.axeMissing = `axe を動かせませんでした: ${String(e.message || e).split('\n')[0]}`;
      }
    } else {
      report.axeMissing = `axe-core が見つかりません。入れるには: npm i --prefix "${SKILL_SCRIPTS}"`;
    }
    report.contrast = contrastSummary(report.axe);

    // 枠ごと
    report.frames = frameLabels.map((label, i) => ({
      index: i,
      label,
      violationsByImpact: report.axe ? countByImpact(report.axe.violations, i) : null,
      tapTooSmall: report.tapTargets.tooSmall.filter((t) => t.frame === i).length,
      contrastFailing: report.axe ? (report.axe.violations.find((v) => v.id === 'color-contrast') || { nodes: [] }).nodes.filter((n) => n.frame === i).length : null,
    }));

    await context.close();
  } finally {
    await browser.close();
  }

  const jsonPath = path.join(outDir, 'check_ui.json');
  fs.writeFileSync(jsonPath, JSON.stringify(report, null, 2));

  // ---------- 日本語のまとめ ----------
  const L = [];
  L.push(`UI チェック: ${opt.target}`);
  L.push(`  大きさ ${opt.width}×${opt.height}・言語 ${opt.locale}・動きを減らす ${opt.reducedMotion ? 'あり' : 'なし'}`);
  L.push(`写真: ${report.screenshot}${report.frameScreenshots.length ? `（ほか枠ごと ${report.frameScreenshots.length} 枚）` : ''}`);
  if (report.fonts.length) L.push(`読めた書体: ${report.fonts.slice(0, 6).join('、')}${report.fonts.length > 6 ? ' ほか' : ''}`);
  L.push(`エラー: コンソール ${report.consoleErrors.length} 件・ページ ${report.pageErrors.length} 件・読み込み失敗 ${report.failedRequests.length} 件`);
  for (const e of [...report.pageErrors, ...report.consoleErrors, ...report.failedRequests].slice(0, 3)) L.push(`  - ${e.split('\n')[0].slice(0, 120)}`);

  if (report.axe) {
    const c = countByImpact(report.axe.violations);
    L.push(`使いやすさ（axe ${report.axe.version}）: 問題 ${report.axe.violations.length} 種類・${sum(c)} か所（${impactLine(c)}）`);
    const top = [...report.axe.violations].sort((a, b) => IMPACT_ORDER.indexOf(a.impact) - IMPACT_ORDER.indexOf(b.impact) || b.nodes.length - a.nodes.length).slice(0, 5);
    for (const v of top) L.push(`  [${IMPACT_JA[v.impact] || v.impact}] ${v.id}: ${v.help}（${v.nodes.length} か所）`);
    const reviewN = report.axe.incomplete.reduce((s, r) => s + r.nodes.length, 0);
    if (reviewN) L.push(`  目で確かめが要る（axe が決められなかった）: ${report.axe.incomplete.length} 種類・${reviewN} か所`);
  } else {
    L.push(`使いやすさ: 調べていません。${report.axeMissing}`);
  }

  if (report.contrast) {
    const k = report.contrast;
    let s = `文字の色の差（コントラスト）: 足りない ${k.failing} か所`;
    if (k.examples.length) {
      const e = k.examples[0];
      s += `（いちばん低い所 ${e.ratio}:1、必要 ${e.expected}、文字 ${e.fg} / 地 ${e.bg}「${textOf(e.html)}」）`;
    }
    if (k.needsReview) s += `・目で確かめ ${k.needsReview} か所`;
    L.push(s);
  }

  const t = report.tapTargets;
  L.push(`小さすぎる押す所（${t.min}×${t.min} 未満）: ${t.tooSmall.length} 個 / 全 ${t.total} 個${t.inlineLinksSkipped ? `（文の中のリンク ${t.inlineLinksSkipped} 個は数えない）` : ''}`);
  if (!t.total) L.push('  （押す所として読める要素がありません。見本が div だけなら、button や role="button" を付けると調べられます）');
  for (const x of t.tooSmall.slice(0, 5)) L.push(`  - ${x.w}×${x.h} ${x.el}${x.frame >= 0 && report.frames[x.frame] ? `（${report.frames[x.frame].label}）` : ''}`);

  if (report.frames.length) {
    L.push(`枠ごと（${opt.frames}・${report.frames.length} 個）:`);
    for (const f of report.frames) {
      const parts = [];
      if (f.violationsByImpact) parts.push(`問題 ${sum(f.violationsByImpact)} か所（${impactLine(f.violationsByImpact)}）`);
      if (f.contrastFailing) parts.push(`色の差 ${f.contrastFailing}`);
      parts.push(`小さい押す所 ${f.tapTooSmall}`);
      L.push(`  ${f.label}: ${parts.join('・')}`);
    }
  }
  L.push(`結果のファイル: ${jsonPath}`);
  console.log(L.join('\n'));
})().catch((e) => fail(`止まりました: ${String((e && e.stack) || e)}`, 1));
