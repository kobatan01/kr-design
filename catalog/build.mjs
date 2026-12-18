#!/usr/bin/env node
// 世界の部品の索引を作る（kobadesign 用）。
//
// 1. shadcn が公開している「部品屋さんの目録」(registries.json) を取ってくる
// 2. 部品屋さんごとに、部品の一覧 (registry.json) を取ってくる
// 3. 21st.dev の AI 向け目次 (llms.txt) を取ってくる
// 4. 1 部品 = 1 行の索引 (TSV) にして catalog/data/ に書く
//
// Claude は索引を grep して候補を数十行だけ読む。サイトを何十ページも開かずに済む。
// Node 20 以上の標準の機能だけで動く（npm install は要らない）。
//
// 使い方: node catalog/build.mjs [--limit 10]   （--limit は試し用。部品屋さんの数を絞る）

import { writeFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT = join(HERE, "data");
const REGISTRIES_URL = process.env.KOBA_REGISTRIES_URL || "https://ui.shadcn.com/r/registries.json";
const TWENTYFIRST_URL = process.env.KOBA_21ST_URL || "https://21st.dev/llms.txt";
const UA = "kr-design-catalog/1.0 (+https://github.com/kobatan01/kr-design)";
const TIMEOUT_MS = 20000;
const PARALLEL = 8;

const args = process.argv.slice(2);
const limitAt = args.indexOf("--limit");
const LIMIT = limitAt >= 0 ? Number(args[limitAt + 1]) : Infinity;

// TSV に入れるときに、タブと改行をつぶして長さをそろえる
const clean = (v, max = 200) => {
  const s = String(v ?? "").replace(/[\t\r\n]+/g, " ").replace(/\s{2,}/g, " ").trim();
  return s.length > max ? s.slice(0, max - 1) + "…" : s;
};

async function get(url, as = "json") {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
  try {
    const res = await fetch(url, { signal: ctrl.signal, headers: { "user-agent": UA, accept: "application/json,text/plain,*/*" } });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return as === "json" ? await res.json() : await res.text();
  } finally {
    clearTimeout(t);
  }
}

// registries.json は配列のことも、{ registries: [...] } のこともあるので両方受ける
function toList(data) {
  if (Array.isArray(data)) return data;
  for (const key of ["registries", "items", "data"]) if (Array.isArray(data?.[key])) return data[key];
  if (data && typeof data === "object") {
    // { "@name": { url, ... } } の形
    return Object.entries(data).map(([name, v]) => (typeof v === "string" ? { name, url: v } : { name, ...v }));
  }
  return [];
}

// 部品の一覧の置き場は部品屋さんごとにちがうので、よくある場所を順に試す
function indexCandidates(reg) {
  const out = [];
  const tpl = reg.url || "";
  if (tpl.includes("{name}")) {
    out.push(tpl.replace("{name}", "registry"));
    out.push(tpl.replace("{name}", "index"));
    out.push(tpl.replace(/\/[^/]*\{name\}.*$/, "/registry.json"));
  }
  const home = (reg.homepage || "").replace(/\/$/, "");
  if (home) out.push(`${home}/r/registry.json`, `${home}/registry.json`, `${home}/registry/registry.json`);
  return [...new Set(out)];
}

async function fetchItems(reg) {
  for (const url of indexCandidates(reg)) {
    try {
      const data = await get(url);
      const items = Array.isArray(data?.items) ? data.items : Array.isArray(data) ? data : null;
      if (items && items.length) return { url, items };
    } catch {
      /* 次の場所を試す */
    }
  }
  return { url: "", items: [] };
}

async function pool(list, n, fn) {
  const results = new Array(list.length);
  let i = 0;
  await Promise.all(
    Array.from({ length: n }, async () => {
      while (i < list.length) {
        const k = i++;
        results[k] = await fn(list[k], k);
      }
    }),
  );
  return results;
}

async function main() {
  await mkdir(OUT, { recursive: true });
  const started = new Date();

  // 1. 部品屋さんの目録
  const regs = toList(await get(REGISTRIES_URL))
    .filter((r) => r && r.name && !r.health?.hidden)
    .sort((a, b) => (b.ranking?.score ?? 0) - (a.ranking?.score ?? 0))
    .slice(0, LIMIT);
  console.log(`部品屋さん: ${regs.length} 件`);

  // 2. 部品の一覧
  const fetched = await pool(regs, PARALLEL, async (reg, k) => {
    const r = await fetchItems(reg);
    if ((k + 1) % 20 === 0) console.log(`  ${k + 1}/${regs.length}`);
    return r;
  });

  // 部品でないもの・数が多すぎて検索の邪魔になるものは、索引に 1 行ずつ入れない
  //  - 他の部品屋さんの写し（@registrydirectory）
  //  - 見本・ファイル・フォント・土台（example / file / font / base / style / theme / lib）
  //  - アイコン・ロゴ・旗の集まり（部品屋さんごとの件数だけを icons.tsv に残す）
  const MIRRORS = new Set(["@registrydirectory"]);
  const SKIP_TYPES = new Set(["example", "file", "font", "base", "style", "theme", "lib"]);
  const isIconPack = (reg, n) =>
    n > 300 &&
    /(icons|logos|emoji|flags)\b/i.test(reg.description ?? "") &&
    !/\bcomponents\b|blocks|sections|templates|charts|primitives/i.test(reg.description ?? "");
  const isIconItem = (it) =>
    /(^|[-_/ ])(icons?|logos?|flags?|emojis?)([-_/ ]|$)/i.test(it.name) ||
    /^\S+, the (stroke|two-tone|duotone|fill|solid|outline)/i.test(it.description ?? "");

  const regRows = [["ns", "status", "health", "rank", "items", "homepage", "description", "url"].join("\t")];
  const compRows = [["ns", "name", "type", "title", "description", "deps", "health", "rank"].join("\t")];
  const iconRows = [["ns", "icons", "description"].join("\t")];
  let okRegs = 0;
  regs.forEach((reg, k) => {
    const { items } = fetched[k];
    if (items.length) okRegs++;
    const health = reg.health?.score != null ? Math.round(reg.health.score) : "";
    const rank = reg.ranking?.score != null ? reg.ranking.score.toFixed(1) : "";
    regRows.push(
      [reg.name, reg.health?.status ?? "", health, rank, items.length || reg.ranking?.itemCount || "", reg.homepage ?? "", clean(reg.description, 200), reg.url ?? ""]
        .map((v) => clean(v, 300))
        .join("\t"),
    );
    if (MIRRORS.has(reg.name)) return;
    const pack = isIconPack(reg, items.length);
    let icons = 0;
    for (const it of items) {
      if (!it?.name) continue;
      const type = String(it.type ?? "").replace(/^registry:/, "");
      if (SKIP_TYPES.has(type)) continue;
      if (pack || isIconItem(it)) {
        icons++;
        continue;
      }
      const deps = [...(it.dependencies ?? []), ...(it.registryDependencies ?? [])].slice(0, 6).join(",");
      compRows.push([reg.name, it.name, type, clean(it.title, 60), clean(it.description, 140), clean(deps, 100), health, rank].join("\t"));
    }
    if (icons) iconRows.push([reg.name, icons, clean(reg.description, 160)].join("\t"));
  });

  // 3. 21st.dev の目次（Markdown のリンクを 1 行ずつ）
  const extraRows = [["source", "name", "url", "note"].join("\t")];
  try {
    const txt = await get(TWENTYFIRST_URL, "text");
    for (const m of txt.matchAll(/^\s*[-*]\s*\[([^\]]+)\]\((https?:[^)]+)\)\s*(?:[—:-]\s*(.*))?$/gm)) {
      extraRows.push(["21st.dev", clean(m[1], 100), m[2], clean(m[3], 160)].join("\t"));
    }
  } catch (e) {
    console.log(`21st.dev は読めませんでした: ${e.message}`);
  }

  await writeFile(join(OUT, "registries.tsv"), regRows.join("\n") + "\n");
  await writeFile(join(OUT, "components.tsv"), compRows.join("\n") + "\n");
  await writeFile(join(OUT, "21st.tsv"), extraRows.join("\n") + "\n");
  await writeFile(join(OUT, "icons.tsv"), iconRows.join("\n") + "\n");
  const meta = {
    built_at: started.toISOString(),
    registries: regs.length,
    registries_with_items: okRegs,
    components: compRows.length - 1,
    icon_items_skipped: iconRows.slice(1).reduce((s, r) => s + Number(r.split("\t")[1]), 0),
    twentyfirst_links: extraRows.length - 1,
    sources: [REGISTRIES_URL, TWENTYFIRST_URL],
  };
  await writeFile(join(OUT, "meta.json"), JSON.stringify(meta, null, 2) + "\n");
  console.log(meta);
  if (meta.components === 0) {
    console.error("部品が 1 件も取れませんでした。前の索引を残すため、失敗として終わります。");
    process.exit(1);
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
