# 10 cmdk（`cmdk`）— キーボードで「探す・飛ぶ・実行する」小さな窓（コマンドメニュー）
> 出どころ: npm https://www.npmjs.com/package/cmdk ／ README・型・ソース（`npm pack cmdk@1.1.1`）／ https://github.com/pacocoursey/cmdk ／ 見本 https://cmdk.paco.me ／ shadcn の包み https://ui.shadcn.com/r/styles/new-york-v4/command.json　確かめた日: 2026-12-10

## 1. ひとことで・どんなときに提案するか
- 入力欄に打つと、下の候補が自動で絞られて並ぶ部品。矢印で選び Enter で実行。`Ctrl+K`（Mac は `⌘K`）で開く「コマンドメニュー（Command palette）」が代表。
- 提案するとき: PC で「どの画面からでも目当ての物へすぐ飛びたい」「よく使う操作をキーボードだけで」。
- **キーボードが主役の部品**。iPhone でも指で押せば動くが、良さ（矢印・Enter・近道キー）はほぼ消える。iPhone なら「検索の画面」のほうが自然（判断）。

## 2. できること（全部）
- **部品**（✅ 型）: `Command`、`.Input`、`.List`、`.Item`、`.Group`（`heading`）、`.Separator`（検索中は消える。`alwaysRender`）、`.Empty`（0 件で出る）、`.Loading`（`progress`・`label`）、`.Dialog`（Radix Dialog の窓。`open`・`onOpenChange`・`overlayClassName`・`contentClassName`・`container`）。
- **本体**（✅）: `label`（読み上げ用の名前）、`shouldFilter`（`false` で自動の絞り込み・並べ替えを止める）、`filter(value, search, keywords) => 0〜1`（自分の当たり方。0 で隠す）、`value`・`defaultValue`・`onValueChange`（選ばれている項目）、`loop`（端で先頭へ）、`disablePointerSelection`（マウスを乗せても選ばない）、`vimBindings`（`Ctrl+N/J/P/K` で上下。既定 true）。
- **項目**（✅）: `value`（一意の値。なければ文字から作る。前後の空白は削る）、`keywords`（別名）、`onSelect(value)`、`disabled`、`forceMount`（絞っても出す。Group にも）。
- **キー**（✅ ソース）: ↑↓、`Home`/`End`、`⌘`+↑↓で端へ、`Alt`+↑↓で前後のグループ、Enter。
- **入力**: `.Input` の `value`・`onValueChange` で検索語を持てる。ほかの属性は `<input>` へ（✅）。
- **見た目**: 色なし。`[cmdk-item]` `[data-selected]` などの印に CSS を当てる。`--cmdk-list-height` で高さを動かせる（✅）。
- **`useCommandState`**: 検索語・件数を読む（✅）。
- **よくある形**（✅ README）: 入れ子のページ、検索したときだけ出る子項目、あとから届く結果、Popover の中。
- **ないもの**（✅ README）: 仮想スクロール（2,000〜3,000 件までは速い）、`⌘K` を聞く仕組み（自分で書く）。

## 3. 事実（✅/❓）
- 版 1.1.1（2025-03-14）、MIT（✅ npm）。以後 21 か月新しい版なし＝更新は止まり気味（✅ npm の time）。
- React 18・19（✅ peerDependencies）。配る JS の頭に `"use client"`（✅）。サーバー部品ではない（✅ README）。Next.js 15/16 の App Router では使うファイルも `'use client'`。Dialog の `open` はサーバーでは `false`（✅ README）。
- 中身: Radix Dialog ^1.1.6 ほか小物 3 つ（✅）。展開 82KB（✅ npm）、esbuild で縮めて 55KB・gzip 19KB（React を除く。自分で測った ✅）。
- リポジトリ: npm の登録は `pacocoursey/cmdk`（✅）。`dip/cmdk` へ移ったという話は ❓（github.com を開けなかった）。
- **使いやすさ**（✅ ソース）: 入力欄 `role="combobox"`＋`aria-activedescendant`、一覧 `listbox`、項目 `option`＋`aria-selected`、読み込み `progressbar`。英語の既定値（"Suggestions"・"Loading..."）があるので `label` を日本語で渡す。`Command.Dialog` だけだと Radix の「題名がない」注意が出ることがある ❓。shadcn の `CommandDialog` は見えない題名を入れている（✅）。
- **日本語の変換中の Enter（IME）**（✅ ソース）: 1.0.0 から変換中の Enter を `isComposing`・`keyCode === 229` で止め、**1.1.1 は変換中の矢印・Enter・Ctrl+N/J/P/K を全部止める**。→ 確定の Enter で項目は実行されない。
  - **ただし自分で書く `onKeyDown` は守られない**（先に呼ばれる）。README の「Esc で前のページへ」を写すと、変換中の Esc（取り消し）でページが戻る。→ レシピ 4 の 1 行。`⌘K` を聞く関数も同じ。
  - 窓の Esc: Radix（`react-use-escape-keydown` 1.1.8）は変換中の Esc を無視する（✅）。
  - 絞り込みは変換の途中（ひらがな）でも動く。「かぶ」は「株」に当たらないので `keywords` に読みを足す（判断）。非同期は確定してから送る（レシピ 3）。
- **タイ語**: 既定の当たり方（command-score）は「文字が順に含まれれば当たる」あいまい検索で、空白・ハイフンのあとを単語の頭として高く数える（✅ ソース）。タイ語は単語の間に空白がなく、離れた文字に当たりやすい（判断）。→ NFKC でそろえて「含むか」の `filter` に（レシピ 2。OM の `Search.tsx` と同じ考え ✅）。
- iPhone・PWA: 指で押すと `onSelect`（✅ クリック）。入力欄の文字が 16px 未満だと拡大される ❓。

## 4. 3つのアプリで
- **いまの状態**: 3 つとも入っていない（✅ package.json）。
- **KR**（判断）: PC で `Ctrl+K` →「取引を追加」「レポートを取り込む」、最近の取引へ飛ぶ。ウェブは道具箱（記録・GOALS・SETTINGS ✅）、毎日の分析は KR EDGE Terminal（Electron＋React 19.2 ✅）で、そこにも置ける。ブラウザの `Ctrl+K` は `preventDefault` で取れることが多い ❓。
- **TS**（判断）: 単語・レッスンを探す。shadcn で入れる（`components/ui` はまだ button・input・label など ✅）。
- **OM**（判断）: PC の画面（`pc` は 75rem 以上 ✅）で `⌘K`/`Ctrl+K` → 検索の窓（アルバム・出来事・日付）。iPhone はいまどおり右上の虫めがねから検索の画面（✅ ONE_APP_PLAN）。いまの `Search.tsx`（自作）は動いているので、置きかえは急がない。
- **ご決定とぶつかる点**: OM は「アイコン集は使わない」→ shadcn の `CommandInput` の lucide の虫めがねを OM の `icons.tsx` の `Search` に。「派手な動きは使わない」→ 高さの伸び縮みは付けないか 100ms まで（判断）。

## 5. 入れ方
- OM・KR（npm）: `npm i cmdk`。使うファイルに `'use client'`。
- TS（pnpm）: `pnpm dlx shadcn@latest add command`（`command.tsx` と `dialog.tsx`、cmdk が入る ✅ レジストリ）。既定の題名 "Command Palette" を日本語に。

## 6. レシピ（cmdk 1.1.1 の型で `tsc` を通した ✅）

### 1) KR: `Ctrl+K` で取引へ飛ぶ・追加・取り込み（PC）
```tsx
'use client';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { Command } from 'cmdk';

export function KrCommandMenu({ trades }: { trades: { id: string; symbol: string; date: string }[] }) {
  const router = useRouter();
  const [open, setOpen] = useState(false);
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.isComposing || e.keyCode === 229) return; // 変換中は何もしない
      if ((e.key === 'k' || e.key === 'K') && (e.ctrlKey || e.metaKey)) { e.preventDefault(); setOpen((v) => !v); }
    };
    document.addEventListener('keydown', onKey);
    return () => document.removeEventListener('keydown', onKey);
  }, []);
  const go = (href: string) => { setOpen(false); router.push(href); };
  const item = 'rounded px-3 py-2 data-[selected=true]:bg-neutral-100';
  return (
    <Command.Dialog open={open} onOpenChange={setOpen} label="コマンドメニュー" loop vimBindings={false}
      overlayClassName="fixed inset-0 bg-black/40" contentClassName="fixed left-1/2 top-[15vh] w-[min(640px,92vw)] -translate-x-1/2 rounded-lg bg-white">
      <Command.Input placeholder="取引・操作を探す（例: USDJPY）" className="h-12 w-full border-b px-4 outline-none" />
      <Command.List className="max-h-[360px] overflow-y-auto p-2">
        <Command.Empty className="py-6 text-center">見つかりません</Command.Empty>
        <Command.Group heading="操作">
          <Command.Item value="new" keywords={['追加', 'ついか']} onSelect={() => go('/trades/new')} className={item}>取引を追加</Command.Item>
          <Command.Item value="import" keywords={['レポート', 'mt5']} onSelect={() => go('/trades/import')} className={item}>レポートを取り込む</Command.Item>
        </Command.Group>
        <Command.Group heading="取引へ移動">
          {trades.slice(0, 200).map((t) => (
            <Command.Item key={t.id} value={`trade-${t.id}`} keywords={[t.symbol, t.date]} onSelect={() => go(`/trades/${t.id}`)} className={item}>{t.date} {t.symbol}</Command.Item>
          ))}
        </Command.Group>
      </Command.List>
    </Command.Dialog>
  );
}
```
- `vimBindings={false}`: 窓の中の `Ctrl+K` を「上へ」にしない。件数は 200 まで（判断）。

### 2) OM: グループつきの検索（アルバム・出来事・日付）。タイ語でも「含むか」で当てる
```tsx
'use client';
import { Command } from 'cmdk';
type Hit = { id: string; title: string; yomi?: string; href: string };
const norm = (s: string) => s.normalize('NFKC').toLowerCase();
const includesFilter = (value: string, search: string, keywords?: string[]) => {
  const q = norm(search.trim());
  if (!q) return 1;
  return norm((keywords?.length ? keywords : [value]).join(' ')).includes(q) ? 1 : 0; // value は id なので見ない
};
export function OmSearchList({ groups, onOpen, t }: {
  groups: { key: 'albums' | 'events' | 'days'; hits: Hit[] }[]; onOpen: (href: string) => void; t: (k: string) => string;
}) {
  return (
    <Command label={t('label')} filter={includesFilter} className="font-sans">
      <Command.Input placeholder={t('placeholder')} enterKeyHint="search" className="h-11 w-full rounded-full bg-neutral-100 px-4 text-[16px] outline-none" />
      <Command.List label={t('suggestions')}>
        <Command.Empty className="py-8 text-center text-[14px]">{t('empty')}</Command.Empty>
        {groups.map((g) => (
          <Command.Group key={g.key} heading={t(g.key)}>
            {g.hits.map((h) => (
              <Command.Item key={h.id} value={`${g.key}-${h.id}`} keywords={[h.title, h.yomi ?? '']} onSelect={() => onOpen(h.href)}
                className="flex min-h-11 items-center rounded-2xl px-3 text-[15px] data-[selected=true]:bg-neutral-100">{h.title}</Command.Item>
            ))}
          </Command.Group>
        ))}
      </Command.List>
    </Command>
  );
}
```
- 文言は言語ファイルから。PC は `Command.Dialog` に入れ、iPhone は検索の画面にそのまま（判断）。

### 3) TS: あとから届く結果（非同期）。変換が終わってから探しに行く
```tsx
'use client';
import { useEffect, useRef, useState } from 'react';
import { Command } from 'cmdk';
type Word = { id: string; thai: string; ja: string };

export function WordSearch({ onPick }: { onPick: (w: Word) => void }) {
  const [q, setQ] = useState('');       // 欄の文字
  const [term, setTerm] = useState(''); // 探す言葉（確定後）
  const [items, setItems] = useState<Word[]>([]);
  const [loading, setLoading] = useState(false);
  const composing = useRef(false);
  useEffect(() => {
    if (!term.trim()) return;
    const ac = new AbortController();
    const timer = setTimeout(() => {
      setLoading(true);
      fetch(`/api/words?q=${encodeURIComponent(term.trim())}`, { signal: ac.signal })
        .then((r) => (r.ok ? r.json() : []))
        .then((w: Word[]) => { setItems(w); setLoading(false); })
        .catch(() => { /* 打ち直しで止めた */ });
    }, 200);
    return () => { clearTimeout(timer); ac.abort(); };
  }, [term]);
  return (
    <Command shouldFilter={false} label="単語を探す">
      <Command.Input value={q} placeholder="タイ語・日本語で探す" className="h-11 w-full rounded-md border px-3 text-base"
        onValueChange={(v) => { setQ(v); if (!composing.current) setTerm(v); }}
        onCompositionStart={() => { composing.current = true; }}
        onCompositionEnd={(e) => { composing.current = false; setTerm(e.currentTarget.value); }} />
      <Command.List className="mt-2 max-h-80 overflow-y-auto">
        {loading ? <Command.Loading label="読み込み中">探しています…</Command.Loading> : q && <Command.Empty>見つかりません</Command.Empty>}
        {items.map((w) => (
          <Command.Item key={w.id} value={w.id} onSelect={() => onPick(w)} className="flex gap-3 px-3 py-2 data-[selected=true]:bg-accent">
            <span lang="th">{w.thai}</span><span className="text-muted-foreground">{w.ja}</span>
          </Command.Item>
        ))}
      </Command.List>
    </Command>
  );
}
```
- `onValueChange` は変換の途中も呼ばれる。探しに行くのは `compositionend` のあと。

### 4) 入れ子のページ: Esc・空の Backspace で戻る（変換中は IME に任せる）
```tsx
const onKeyDown = (e: React.KeyboardEvent<HTMLDivElement>) => {
  if (e.nativeEvent.isComposing || e.keyCode === 229) return; // ← この 1 行が日本語の直し
  if (pages.length > 0 && (e.key === 'Escape' || (e.key === 'Backspace' && !search))) {
    e.preventDefault();
    setPages((p) => p.slice(0, -1));
  }
};
// <Command onKeyDown={onKeyDown}>。ページを進めるときは setSearch('') も
```

## 7. 気をつけること・確かめ方
- 各 `Command.Item` に `key` と一意の `value`（✅ README）。文字が変わる項目は必ず `value` を。`shouldFilter={false}` なら自分で絞った物だけ描く。
- 確かめ方: 日本語入力で「かぶ」→変換→Enter で確定しても項目が実行されない、変換中の Esc で窓もページも閉じない（macOS の Safari・Chrome、Windows の Chrome）。VoiceOver の読まれ方 ❓。3,000 件を超えるなら件数を切る。
