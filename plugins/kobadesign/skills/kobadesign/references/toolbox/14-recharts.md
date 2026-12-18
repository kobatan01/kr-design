# 14 Recharts（`recharts`）— React の部品を組んで描く、ふつうのグラフ（棒・折れ線・円など）
> 出どころ: npm https://www.npmjs.com/package/recharts ／ 型・ソース・AGENTS.md（`npm pack recharts@3.11.3`、比べるため 3.0〜3.11 も）／ https://recharts.github.io ／ 3.0 への移り方 https://github.com/recharts/recharts/wiki/3.0-migration-guide ／ shadcn の chart https://ui.shadcn.com/r/styles/new-york-v4/chart.json　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- `<BarChart>` の中に `<XAxis>` `<Tooltip>` `<Bar>` を並べるだけで描ける SVG のグラフ。数字の集計（週の学習時間・勝率・月ごとの損益・容量の内訳）向き。
- 提案するとき: 「集計を 1 枚の絵で」「押す・なぞると数字が出る」。値動きのローソク足など**動く大量のデータ**は向かない（KR は lightweight-charts のまま）。
- 先に「上に 1 文の要約」「棒は 0 から」「色だけで区別しない」（idea-cards §7）。

## 2. できること（全部）
- **グラフの種類**（✅ 書き出し一覧）: `LineChart`・`AreaChart`・`BarChart`・`ComposedChart`（棒＋線など混ぜる）・`PieChart`・`RadarChart`・`RadialBarChart`・`ScatterChart`・`FunnelChart`・`Treemap`・`Sankey`（流れの図）・`SunburstChart`。
- **系列**: `Line`・`Area`・`Bar`・`BarStack`（積み上げの角丸。3.8 にはある ✅）・`Scatter`・`Pie`・`Radar`・`RadialBar`・`Funnel`。積み上げは同じ `stackId`。
- **部品**: `XAxis`・`YAxis`（`width="auto"`）・`ZAxis`・`CartesianGrid`・`PolarGrid`・`PolarAngleAxis`・`PolarRadiusAxis`・`Tooltip`（`content`・`formatter`・`labelFormatter`・`cursor`・`portal`）・`Legend`・`ReferenceLine`・`ReferenceArea`・`ReferenceDot`・`Brush`（範囲を選ぶつまみ）・`ErrorBar`・`Cell`（1 本ずつ色）・`Label`・`LabelList`・`Text`・形（`Rectangle`・`Sector`・`Curve`・`Dot` など）。`Customized` なしで自作の部品を中に置ける（3.0〜）。
- **大きさ**: `ResponsiveContainer`（`width`・`height`・`aspect`・`minHeight`・`debounce`・`initialDimension`）か、**グラフの `responsive` の印**（3.3 から ✅。CSS の大きさに従う）。`width`・`height` は数か "100%"。
- **動き**（✅ ソースの既定値）: `isAnimationActive`（既定 `'auto'`）、`animationDuration`（Line・Area・Pie・Radar・RadialBar・Funnel・Treemap は 1500ms、Bar・Scatter・Tooltip は 400ms）、`animationEasing`（多くは `ease`）、`animationBegin`、`onAnimationStart/End`、`animationInterpolateFn`（3.9〜）。
- **フック**（✅）: `useChartWidth`・`useXAxisScale`・`usePlotArea` など。自作の部品を描くとき。
- **テーマ**（3.10 から ✅）: `RechartsThemeProvider`・`lightTheme`・`darkTheme`・`autoTheme`。
- `syncId`（ツールチップを連動）、`layout="vertical"`（横向きの棒）、`margin`、`accessibilityLayer`、`desc`。

## 3. 事実（✅/❓）
- 版 3.11.3（2026-11-29）、MIT（✅ npm）。3.11.0〜.3 が 2 週間で出た＝活発（✅）。
- React 16.8〜19、`react-is` も入れて React と版をそろえる（✅ README・peerDependencies）。Node 18 以上（✅）。
- **`"use client"` は付いていない**（✅ 配る JS）→ グラフのファイルに自分で `'use client'`。サーバーでは大きさが分からないので、外の箱に高さを決めておく（判断。`initialDimension` の既定は -1 ✅）。`'auto'` はサーバーでは動きを止める（✅ 型の説明）。
- **大きい**: 展開 8.95MB（✅ npm）。esbuild で縮めて、棒グラフ一式 431KB・**gzip 125KB**、全部 gzip 195KB（React を除く。自分で測った ✅）。中に Redux Toolkit・immer・d3 系（victory-vendor）。
- **動きを減らす設定**（✅ ソース）: 3.5 から既定 `'auto'` が `prefers-reduced-motion` を見て止める。3.0〜3.4 の既定は「サーバー以外は動く」。TS の 3.10.1 は `'auto'`（✅）。
- **使いやすさ**: `accessibilityLayer` は 3.0 から既定でオン（✅）。矢印で点を移れる ❓（細かくは未確認）。文言・数の書き方は自分で（「国ごとの書き方は扱わない」✅ AGENTS.md）。
- **2 → 3 で変わったこと**（✅ 3.0 への移り方）: 中の状態を作り直し `CategoricalChartState` はなし（フックへ）、`react-smooth` を外し動きは内蔵、`activeIndex` なし、自作ツールチップは `TooltipContentProps`、`accessibilityLayer` 既定オン、`CartesianGrid` は軸の id と合わせる、重なり順（zIndex）は 3.4 から。TS 5 以上。

## 4. 3つのアプリで
- **TS**（✅ 入っている 3.10.1）: `components/stats/stats-charts.tsx` に週の学習分数の棒と正答率の折れ線（統計の画面で 12 週分）。`ResponsiveContainer`、自作ツールチップ、色はトークン（`var(--color-primary)`）、データなしは「なし」、**動きは全部 `isAnimationActive={false}`**、外の箱に `role="img"`＋`aria-label`。DESIGN_SYSTEM §3.7「凡例とツールチップ必須」。
  - 気づき（判断）: `role="img"` の中身は読み上げで無視されるので、既定オンの `accessibilityLayer` と合わない。絵として扱うなら `accessibilityLayer={false}` に。
- **KR**（入っていない ✅）: 値動きは lightweight-charts（別スキル）。目標の推移は自作の SVG（`goal-progress-chart.tsx`。「勝率グラフにも使い回せる」とある ✅）。勝率は Terminal（Electron）のカレンダーにある（✅）。Recharts は月ごとの損益・勝率の推移など**集計**に（判断）。色は `--color-profit`・`--color-loss`（✅）。gzip 125KB に見合うかはグラフの数で（判断）。
- **OM**（入っていない ✅）: 容量はもう `Storage.tsx` の 6px の棒（`role="meter"`、200GB、80%・90% で色が変わる ✅）。**1 本の棒なら div で足りる**（判断）。内訳（写真・動画・表示用）を見せたいときだけ。「一緒に過ごして ○日」は数で十分、グラフは出すなら静かに（動かさない・色は 2〜3 色）（判断）。
- **ご決定とぶつかる点**: OM「派手な動きは使わない」→ 1500ms の伸びる動きは切る。OM は PWA で軽さが大事 → 1 画面のために 125KB は重い（判断）。

## 5. 入れ方
- KR・OM（npm）: `npm i recharts react-is`（`react-is` は React と同じ版に）。
- TS: 入っている。shadcn の `chart`（`ChartContainer`・`ChartTooltip`・`ChartLegend`）は recharts 3.8.0 を指定（✅ レジストリ）。足すなら `pnpm dlx shadcn@latest add chart`、版が下がらないか確かめる。

## 6. レシピ（recharts 3.11.3 の型で `tsc` を通した ✅）

### 1) KR: 月ごとの損益の棒（プラスは緑・マイナスは赤、円と pips のツールチップ）
```tsx
'use client';
import { Bar, BarChart, CartesianGrid, Cell, ReferenceLine, Tooltip, XAxis, YAxis, type TooltipContentProps } from 'recharts';
import type { NameType, ValueType } from 'recharts/types/component/DefaultTooltipContent';
type Month = { month: string; pnl: number; pips: number; trades: number };

const yen = new Intl.NumberFormat('ja-JP', { style: 'currency', currency: 'JPY', signDisplay: 'exceptZero' }); // +￥12,345
const yenShort = (v: number) => `${v > 0 ? '+' : v < 0 ? '−' : ''}${Math.abs(v / 10000).toLocaleString('ja-JP', { maximumFractionDigits: 1 })}万`;
const pips = (v: number) => `${v > 0 ? '+' : ''}${v.toFixed(1)} pips`;

function MonthTip({ active, payload }: TooltipContentProps<ValueType, NameType>) {
  const d = payload?.[0]?.payload as Month | undefined;
  if (!active || !d) return null;
  return (
    <div className="rounded border bg-white px-3 py-2 text-sm shadow">
      <p className="text-xs text-ink-dim">{d.month}（{d.trades} 件）</p>
      <p className={`font-semibold tabular-nums ${d.pnl >= 0 ? 'text-profit' : 'text-loss'}`}>{d.pnl >= 0 ? '▲' : '▼'} {yen.format(d.pnl)}</p>
      <p className="tabular-nums">{pips(d.pips)}</p>
    </div>
  );
}

export function MonthlyPnlChart({ data }: { data: Month[] }) {
  const total = data.reduce((s, d) => s + d.pnl, 0);
  return (
    <figure>
      <figcaption className="mb-2 text-sm">直近 {data.length} か月の損益: <b className="tabular-nums">{yen.format(total)}</b></figcaption>
      <div className="h-64 w-full">
        <BarChart responsive data={data} margin={{ top: 8, right: 8, bottom: 0, left: 0 }} style={{ width: '100%', height: '100%' }}>
          <CartesianGrid vertical={false} stroke="#e5e5e5" />
          <XAxis dataKey="month" tickLine={false} />
          <YAxis width="auto" tickFormatter={yenShort} tickLine={false} axisLine={false} />
          <ReferenceLine y={0} stroke="currentColor" strokeOpacity={0.4} />
          <Tooltip content={MonthTip} cursor={{ fill: 'rgba(0,0,0,0.04)' }} isAnimationActive={false} />
          <Bar dataKey="pnl" name="損益" maxBarSize={28} radius={[3, 3, 0, 0]} isAnimationActive={false}>
            {data.map((d) => <Cell key={d.month} fill={d.pnl >= 0 ? 'var(--color-profit)' : 'var(--color-loss)'} />)}
          </Bar>
        </BarChart>
      </div>
    </figure>
  );
}
```
- 色だけにせず ▲▼ と符号も（idea-cards §7）。KR は「ほぼ動かさない」ので動きは切る。

### 2) TS: 毎日の学習（ストリーク）の面グラフ。休んだ日は「なし」で線を切る
```tsx
'use client';
import { Area, AreaChart, CartesianGrid, Tooltip, XAxis, YAxis } from 'recharts';
type Day = { date: string; label: string; minutes: number | null };

export function StudyStreakChart({ data, ariaLabel }: { data: Day[]; ariaLabel: string }) {
  const tick = { fill: 'var(--color-muted-foreground)', fontSize: 12 };
  return (
    <div className="h-48 w-full" role="img" aria-label={ariaLabel}>
      <AreaChart responsive accessibilityLayer={false} data={data} margin={{ top: 8, right: 8, bottom: 0, left: 0 }} style={{ width: '100%', height: '100%' }}>
        <defs>
          <linearGradient id="streakFill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--color-primary)" stopOpacity={0.35} />
            <stop offset="100%" stopColor="var(--color-primary)" stopOpacity={0.02} />
          </linearGradient>
        </defs>
        <CartesianGrid vertical={false} stroke="var(--color-border)" />
        <XAxis dataKey="label" tickLine={false} interval="preserveStartEnd" minTickGap={12} tick={tick} />
        <YAxis width={36} allowDecimals={false} tickLine={false} axisLine={false} tick={tick} />
        <Tooltip formatter={(v) => (v == null ? 'なし' : `${v} 分`)} />
        <Area type="monotone" dataKey="minutes" name="学習" stroke="var(--color-primary)" strokeWidth={2} fill="url(#streakFill)"
          connectNulls={false} animationDuration={600} animationEasing="ease-out" />
      </AreaChart>
    </div>
  );
}
```
- 動きは既定の `'auto'` に任せる（設定で止まる）。TS のほかのグラフにそろえるなら `isAnimationActive={false}`。「休んでも罰なし」（idea-cards §8）なので空いた日を赤くしない。

### 3) OM: 容量の内訳を 1 本の積み上げ棒で（静かに）
```tsx
'use client';
import { Bar, BarChart, XAxis, YAxis } from 'recharts';
type Part = { key: string; label: string; gb: number; color: string };

export function StorageStack({ parts, budgetGb, label }: { parts: Part[]; budgetGb: number; label: string }) {
  const row = Object.fromEntries(parts.map((p) => [p.key, p.gb]));
  const used = parts.reduce((s, p) => s + p.gb, 0);
  return (
    <section>
      <p className="flex justify-between text-[14px]"><span>{label}</span><span className="tabular-nums">{used.toFixed(0)} / {budgetGb} GB · {Math.round((used / budgetGb) * 100)}%</span></p>
      <BarChart layout="vertical" data={[row]} responsive style={{ width: '100%', height: 14 }} margin={{ top: 0, right: 0, bottom: 0, left: 0 }}
        barCategoryGap={0} accessibilityLayer={false} aria-hidden>
        <XAxis type="number" domain={[0, budgetGb]} hide />
        <YAxis type="category" hide />
        {parts.map((p, i) => (
          <Bar key={p.key} dataKey={p.key} stackId="s" fill={p.color} isAnimationActive={false}
            radius={i === 0 ? [7, 0, 0, 7] : i === parts.length - 1 ? [0, 7, 7, 0] : 0} />
        ))}
      </BarChart>
      <ul className="mt-2 flex flex-wrap gap-x-4 text-[13px]">
        {parts.map((p) => <li key={p.key} className="flex items-center gap-1.5"><span aria-hidden className="size-2.5 rounded-full" style={{ background: p.color }} />{p.label} {p.gb.toFixed(1)} GB</li>)}
      </ul>
    </section>
  );
}
```
- 読み上げは上の文字と一覧で足りるので棒は `aria-hidden`。**軽くするなら**同じ形を `div` の横並び（幅を％で）で作れる（いまの `Storage.tsx` と同じ作り。おすすめはこちら・判断）。

### 4) 動きを減らす設定に合わせる（3.4 以前や、全部そろえたいとき）
```tsx
'use client';
import { useSyncExternalStore } from 'react';
const query = '(prefers-reduced-motion: reduce)';
const subscribe = (cb: () => void) => {
  const m = window.matchMedia(query);
  m.addEventListener('change', cb);
  return () => m.removeEventListener('change', cb);
};
export const useReducedMotion = () => useSyncExternalStore(subscribe, () => window.matchMedia(query).matches, () => true);
// 使い方: const reduce = useReducedMotion();  <Line isAnimationActive={!reduce} animationDuration={500} />
```
- サーバーでは `true`（動かさない）。3.5 以降は既定の `'auto'` が同じことをする（✅ ソース）。

## 7. 気をつけること・確かめ方
- 外の箱に高さを（`h-64` など）。高さ 0 だと何も出ない（判断）。
- 色はトークンの CSS 変数で。暗い画面でも見えるか。
- データなしを 0 にしない（TS の決まり ✅）。`null` と `connectNulls={false}`。
- 確かめ方: Playwright（iPhone の大きさ）で画面写真、指で押してツールチップが出るか、`page.emulateMedia({ reducedMotion: 'reduce' })` で動かないか。axe でコントラスト。
- 入れる前後で `next build` の JS の大きさを比べる。
