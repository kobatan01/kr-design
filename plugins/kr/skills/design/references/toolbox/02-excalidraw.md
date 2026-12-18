# 02 Excalidraw（@excalidraw/excalidraw）— 手描き風のホワイトボード
> 出どころ: npm（https://www.npmjs.com/package/@excalidraw/excalidraw）・入れたパッケージ 0.18.1 の README と型定義・公式リポジトリの docs（https://github.com/excalidraw/excalidraw/tree/master/dev-docs）　確かめた日: 2026-12-10

**✏️ 2026-12-10 お客様のご決定「ラフ無」: kobadesign は手描きのラフ（ワイヤーフレーム）を描かない。見本はいままで通り、画面の見本（HTML）で描く。**
このファイルは知識として残すだけ。お客様が「ホワイトボードの機能がほしい」などと言ったときに読む。

## 1. ひとことで・どんなときに提案するか
- 手描き風の線で図を描けるホワイトボードを、React の部品（コンポーネント）としてアプリに埋め込める。
- 提案してよいのは、お客様から頼まれたときだけ（例: OM の「ふたりのノート」に手描きのメモ、TS に書き取りの練習帳）。

## 2. できること（全部）
- 描く: 四角・丸・ひし形・矢印・線・手書きの線・文字・画像。手描き風（roughjs）と、なめらか。グリッド・吸い付き（snap）・ズーム・明暗のテーマ・見るだけの表示（`viewModeEnabled`）・集中表示（`zenModeEnabled`）・レーザーポインター
- ライブラリ: よく使う形を貯めて使い回す（`onLibraryChange`・`useHandleLibrary`・`loadLibraryFromBlob`・`serializeLibraryAsJSON`・`mergeLibraryItems`）
- 書き出し・読み込み: PNG（`exportToBlob`・`exportToCanvas`）・SVG（`exportToSvg`）・クリップボード（`exportToClipboard`）・JSON（`serializeAsJSON`・`.excalidraw` のファイル）、`loadFromBlob`・`restore`
- いっしょに描く: `isCollaborating`・`collaborators`・`onPointerUpdate`・`LiveCollaborationTrigger`・`reconcileElements`（変更を混ぜる）。同期のサーバーは自分で用意する（判断）
- 埋め込み: `<Excalidraw>` の props（`initialData`・`onChange`・`excalidrawAPI`・`UIOptions`・`langCode` など）、画面の部品 `MainMenu`・`WelcomeScreen`・`Footer`・`Sidebar`・`Stats`
- 文から図: `TTDDialog`（Text to diagram）と `@excalidraw/mermaid-to-excalidraw` の `parseMermaidToExcalidraw()` → `convertToExcalidrawElements()` で Mermaid の図を Excalidraw の形に
- 言葉: 日本語（ja-JP）・タイ語（th-TH）の翻訳ファイルが入っている

## 3. 事実（✅/❓）
- ✅ 版 0.18.1（2026-04-20）、MIT。mermaid-to-excalidraw は 3.6.0・MIT（npm）
- ✅ React 17・18・19 に対応（peerDependencies）
- ✅ サーバーで描けない（SSR なし）。Next.js の App Router では `"use client"` の包み（ラッパー）を作り、`next/dynamic` の `ssr: false` で読み込む。`@excalidraw/excalidraw/index.css` も読み込む（公式 docs `integration.mdx`）
- ✅ 大きい: パッケージ 46.8MB（展開後）、`dist/prod` だけで 18MB。書体は既定で CDN（esm.run）から取る。自分で置くなら `dist/prod/fonts` を `public/` に写し、`window.EXCALIDRAW_ASSET_PATH` を設定（README）
- ✅ 入れものの高さが 0 だと表示されない（幅・高さ 100%）
- ❓ iPhone のホーム画面アプリ（PWA）での指の操作・ペン・キーボードの使い勝手は確かめていない
- ❓ 使いやすさ（読み上げ）: キャンバスの図は読み上げにくい。文字の代わりの説明が要る（判断）

## 4. 3つのアプリで
- いまの状態: 3つとも入っていない。
- OM: 「ふたりのノート」に手描きのメモ、旅行の計画を絵で、など（頼まれたら）。月 200 THB と CDN の書体・重さに注意。見た目は案3 に合わせる。
- KR: チャートの上に描く道具は別（lightweight-charts）。Excalidraw は使わない（判断）。
- TS: タイ文字の書き取り練習の板（頼まれたら）。
- ご決定とぶつかる点: kobadesign が提案の見本として手描きのラフを描くこと（「ラフ無」）。

## 5. 入れ方
```bash
npm install @excalidraw/excalidraw
# Mermaid から図にするなら
npm install @excalidraw/mermaid-to-excalidraw
```

## 6. レシピ（頼まれたときだけ）

ホワイトボードを Next.js の画面に置く（サーバーでは描かない）:
```tsx
// app/notes/board/excalidraw-board.tsx
"use client";
import { Excalidraw } from "@excalidraw/excalidraw";
import "@excalidraw/excalidraw/index.css";

export default function ExcalidrawBoard() {
  return (
    <div className="h-[70dvh] w-full rounded-[24px] overflow-hidden">
      <Excalidraw langCode="ja-JP" UIOptions={{ canvasActions: { loadScene: false } }} />
    </div>
  );
}

// app/notes/board/board.tsx（ssr: false は "use client" の中でしか書けない）
"use client";
import dynamic from "next/dynamic";
const ExcalidrawBoard = dynamic(() => import("./excalidraw-board"), { ssr: false });
export default function Board() {
  return <ExcalidrawBoard />;
}
// page.tsx からは <Board /> を置くだけ
```
`langCode`・`UIOptions.canvasActions.loadScene` は 0.18.1 の型定義で確かめた（✅）。画面での動きは未確認（❓）。

## 7. 気をつけること・確かめ方
- 提案は頼まれたときだけ。kobadesign の見本は HTML の画面で描く。
- 重さ（読み込み）と CDN の書体（外につながる）を確かめる。オフラインで使うなら書体を自分で置く。
- 確かめ方: iPhone の大きさの Playwright で開き、描ける・書き出せる・エラーが出ないかを見る。
