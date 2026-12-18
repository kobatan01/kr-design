# 08 Magic UI（magicuidesign/magicui）— 光る・流れる・数え上がる「飾りの動き」の部品集。shadcn の仕組みで自分のフォルダに写す
> 出どころ: https://github.com/magicuidesign/magicui（`apps/www/registry.json`・`apps/www/registry/magicui/*.tsx`・`apps/www/content/docs`・LICENSE.md）／ https://www.npmjs.com/package/magicui-cli ／ canvas-confetti の README（npm 1.9.4）。公式サイト magicui.design はこの環境から開けなかった（❓） 確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 動きのついた飾りの部品が 79 個。公式の説明は「主に宣伝用のページ（landing page）向け」（✅ docs/index.mdx）。
- 中身は Motion（07）と Tailwind で書かれたソースコード。`shadcn add` で `components/ui/` に写し、自分のコードとして直して使う（03 shadcn/ui と同じ仕組み）。
- 提案するとき: KR の月のまとめの数字を一度だけ数え上げる、TS の連続日数の節目に紙吹雪。**OM では基本使わない**（§4）。

## 2. できること（全部。registry:ui 79 個 ✅ registry.json）
- **数字・一覧**: number-ticker（数え上がる数字）、animated-list（1つずつ時間差で出る一覧）、animated-circular-progress-bar（丸い進み具合）、avatar-circles、file-tree、terminal、code-comparison、scroll-progress（読んだ量の線）。
- **文字の動き**: text-animate、typing-animation、word-rotate、morphing-text、hyper-text（文字がばらけて揃う）、sparkles-text、spinning-text、comic-text、line-shadow-text、aurora-text、animated-gradient-text、animated-shiny-text、text-reveal（スクロールで現れる）、dia-text-reveal、text-3d-flip、kinetic-text、highlighter（手描きの蛍光ペン）、video-text。
- **現れ方**: blur-fade（ぼかしから少しずれて現れる）。
- **枠・光**: border-beam（枠を光が回る）、shine-border（枠が光る）、magic-card（指の位置が光る）、neon-gradient-card、glare-hover、backlight、light-rays、progressive-blur（端をだんだんぼかす）、lens（虫めがね）、pixel-image。
- **ボタン**: shimmer-button、shiny-button、rainbow-button、pulsating-button、ripple-button、interactive-hover-button、animated-theme-toggler（View Transitions で色の切り替え）、cool-mode（押すと粒が飛ぶ）。
- **背景**: particles、floating-3d-particles、meteors、retro-grid、ripple、grid-pattern、interactive-grid-pattern、animated-grid-pattern、flickering-grid、dot-pattern、hexagon-pattern、striped-pattern、noise-texture、warp-background、glyph-matrix、dither、orbiting-circles、animated-beam（線の上を光が走る）。
- **流れる**: marquee（ずっと横に流れる帯）、scroll-based-velocity。
- **お祝い**: confetti（`Confetti`・`ConfettiButton`。canvas-confetti を使う）。
- **見本の枠・その他**: iphone、android、safari（端末やブラウザの絵）、hero-video-dialog、tweet-card、client-tweet-card、bento-grid、dock、globe、icon-cloud、dotted-map、pointer、smooth-cursor。
- ほかに使い方の見本（registry:example）177 個、土台の style（`class-variance-authority`・`lucide-react`・`tw-animate-css`）と `utils`（✅ registry.json）。

## 3. 事実（✅/❓）
- ライセンス MIT（✅ LICENSE.md）。部品はコードを写すので、アプリに入るのは部品が使うパッケージだけ。
- 入れ方は `npx shadcn@latest add @magicui/<名前>`（✅ docs の各部品の mdx と installation.mdx「shadcn/ui と全く同じ手順」）。npm の `magicui-cli` は 0.1.6（2024-07-08）で止まっていて、いまの手順には出てこない（✅ npm・docs）。使わない。
- いまの版は Tailwind 4 向け。Tailwind 3 用は v3.magicui.design に残す、とある（✅ docs/legacy.mdx）。
- 79 個のうち 30 個が `motion` を使う（✅ registry.json）。ほかに使うのは `canvas-confetti`・`cobe`・`shiki`・`react-tweet`・`rough-notation`・`svg-dotted-map`・`lucide-react`・`@radix-ui/react-icons`。16 個は CSS の `@keyframes` と `@theme` の `--animate-*`（例 `animate-marquee`）を足す。`shadcn add` が書き込む（marquee・shine-border・meteors・ripple など ✅ registry.json）。
- 部品のファイルの先頭に `"use client"`（✅ number-ticker・blur-fade・confetti）。Next.js 15/16 の App Router で使える。
- 更新は続いている: 新しい部品の日付が 2026-03〜2026-11（dither 2026-11-01 ✅ docs の mdx）。
- **動きを減らす設定への配慮はほぼない**: 読んだ 8 個（number-ticker・blur-fade・marquee・border-beam・shine-border・animated-list・particles・confetti）のうち、配慮があるのは shine-border の `motion-safe:` だけ（✅ コード）。自分で足す。
- number-ticker は数の書き方が `"en-US"` 固定、色が `text-black dark:text-white` 固定（✅ コード）。日本語の書き方とアプリの色に直す。
- confetti の元の canvas-confetti（1.9.4、ISC ✅ npm）には `disableForReducedMotion`（既定 false）がある。true にすると、減らす設定の人には出さない（✅ README）。→ knowledge §5-2・idea-cards §8 の「明示が要る（❓）」はこれで ✅。
- iphone・android・safari・tweet-card などは、ほかの会社の端末やサービスの見た目を写す部品。アプリの画面には使わない（OM の CLAUDE.md の約束。判断）。

## 4. 3つのアプリで
- **いまの状態**: 3つとも入っていない（✅ ファイル）。TS は `components.json` があるのですぐ足せる。KR・OM は `shadcn init` から（ファイルが増える）。
- **OM — 基本使わない**: ご決定「派手な動きは使わない」と `docs/phase0/DESIGN_DIRECTION.md` §6（フェードとゆっくりした移動、パララックスなし）に合わない。光る枠・流れる帯・粒・文字の演出・光るボタンは**出さない**。お客様から頼まれたときだけ、静かなもの（blur-fade を弱めて一度だけ、number-ticker で「一緒に過ごした日数」）を相談する。それも CSS か 07 Motion で同じことができる（判断）。
- **KR**: number-ticker を月のまとめ・勝率などに、表示したとき一度だけ 0.6 秒以内で（レシピ1）。値動きや損益のように変わり続ける数には使わない（速さ優先、knowledge §7）。紙吹雪は使わない（「祝わない」idea-cards §8）。デザインの決まり `docs/terminal-design-rules.md` が先。
- **TS**: 連続日数の節目（7・30・100・365 日）だけ紙吹雪（レシピ2）。今日覚えた数に number-ticker、今日の進み具合に animated-circular-progress-bar。レッスンの結果を blur-fade で静かに出す。絵文字のアイコンは使わない決まり（lucide）。

## 5. 入れ方
```bash
# TS（pnpm・shadcn あり）。まず書かずに確かめる
pnpm dlx shadcn@latest add @magicui/number-ticker --dry-run
pnpm dlx shadcn@latest add @magicui/number-ticker @magicui/confetti
# KR（npm・shadcn なし）: 先に準備。components.json・lib/utils.ts などが増えるので、お客様に先に説明する
npx shadcn@latest init
npx shadcn@latest add @magicui/number-ticker
```
- 入ったファイルは `components/ui/<名前>.tsx`。ここから先は自分のコード。動きを減らす設定・色・文言・数の書き方を直す（レシピ1）。

## 6. レシピ（型は motion 15.0.2・canvas-confetti 1.9.4 で `tsc --strict` を通した）
**1. KR の月のまとめ: 数字が一度だけ静かに数え上がる。減らす設定では最初から最後の数字（number-ticker を直したもの）**
```tsx
"use client";
import { useEffect, useRef } from "react";
import { useInView, useMotionValue, useReducedMotion, useSpring } from "motion/react";

export function StatTicker({ value, decimals = 0, prefix = "", className }: { value: number; decimals?: number; prefix?: string; className?: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const reduce = useReducedMotion();
  const mv = useMotionValue(0);
  const spring = useSpring(mv, { visualDuration: 0.6, bounce: 0 });
  const inView = useInView(ref, { once: true });
  const fmt = (n: number) => prefix + new Intl.NumberFormat("ja-JP", { minimumFractionDigits: decimals, maximumFractionDigits: decimals }).format(n);
  useEffect(() => {
    if (!inView) return;
    if (reduce) { spring.jump(value); mv.jump(value); } else mv.set(value);
  }, [inView, reduce, value, mv, spring]);
  useEffect(() => spring.on("change", (v) => { if (ref.current) ref.current.textContent = fmt(v); }), [spring, decimals, prefix]);
  return (
    <span className={className}>
      <span ref={ref} aria-hidden className="tabular-nums">{fmt(0)}</span>
      <span className="sr-only">{fmt(value)}</span>
    </span>
  );
}
```
- 読み上げは途中の数を読まないように、見える数は `aria-hidden`、最後の数を `sr-only` で渡す（判断）。

**2. TS の連続日数の節目だけ紙吹雪。減らす設定では出さない**
```ts
import confetti from "canvas-confetti";
const MILESTONES = new Set([7, 30, 100, 365]);
export function celebrateStreak(days: number) {
  if (!MILESTONES.has(days)) return;
  void confetti({
    particleCount: 60, spread: 70, startVelocity: 30, ticks: 120, origin: { y: 0.7 },
    colors: ["#0E6656", "#D0661C", "#D9EEE8"], // TS の primary・spot・accent（docs/DESIGN_SYSTEM.md）
    disableForReducedMotion: true,
  });
}
// Magic UI の <Confetti> を使うなら globalOptions={{ resize: true, useWorker: true, disableForReducedMotion: true }}
```
- 紙吹雪だけに頼らず、「30 日続きました」の文も出す（色や動きだけで伝えない。判断）。

**3. （OM でお客様に頼まれたときだけ）blur-fade を弱めて一度だけ**
```tsx
<BlurFade inView duration={0.22} offset={4} blur="4px" direction="up">
  <MemoryCard />
</BlurFade>
// 既定は 0.4 秒・6px ずれる・ぼかし 6px（✅ コード）。knowledge §3 の「ぼかしは 20px 未満」「300ms 未満」に収める
// 07 の MotionConfig reducedMotion="user" の中なら、ずれは止まり、透明度とぼかしだけ動く（✅ motion のソース）
```

## 7. 気をつけること・確かめ方
- ずっと動き続ける部品（marquee・particles・meteors・border-beam など）は電池を使い、5 秒より長く動くなら止める手段が要る（✅ WCAG 2.2.2、idea-cards §5）。
- 写したあとは自分のコード。更新は `shadcn add --diff` で差を見てから（03 参照）。
- 確かめ方: iPhone で「視差効果を減らす」をオンにして、数字がすぐ最後の値になるか、紙吹雪が出ないか。VoiceOver で数字が1回だけ読まれるか。
