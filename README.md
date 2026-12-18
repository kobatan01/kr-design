# kr-design

小林さんの自作スキルの置き場（リポジトリ kr-design）。ここが正本で、ほかのリポジトリにはコピーを置かない。

## 中身

| 場所 | 何 |
|---|---|
| `plugins/kr/skills/design/` | /kr:design（旧名 kobadesign。画面・操作・動きの「こんなのどう？」を出す相棒）の本体 |
| `plugins/kr/skills/<ほか 6 つ>/` | design が中で使うデザイン系スキル（出どころは `plugins/kr/THIRD_PARTY.md`） |
| `catalog/build.mjs` | 世界の UI 部品の索引を作るスクリプト（Node 20 の標準の機能だけ） |
| `catalog/data/` | 索引（自動で作る。手で直さない） |
| `dist/kr-design.skill` | claude.ai に保存する用の 1 ファイル（自動で作る） |
| `.github/workflows/catalog.yml` | 毎週月曜に索引を作り直す。スキルを直して push したら `.skill` も作り直す |

## 使えるようにする

**PC の Claude Code（どのプロジェクトでも使える）**

```
/plugin marketplace add kobatan01/kr-design
/plugin install kr@kr-design
```

- GitHub の SSH の鍵が無い PC では、先に環境変数 `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` を入れておく。
- `/plugin` → Marketplaces → kr-design で、自動更新（auto-update）を入れておくと、直したものが自動で届く。

**claude.ai（チャット・クラウドの Claude Code）**

`dist/kr-design.skill` をダウンロードして、claude.ai の設定のスキルで保存（アップロード）する。スキルの中身を直したときだけ、保存し直す。

## 索引を手で作り直す

GitHub の Actions → 「部品の索引を作り直す」→ Run workflow。手元なら `node catalog/build.mjs`（`--limit 10` で試しに 10 件だけ）。

## スキルを足すとき

`plugins/kr/skills/<名前>/` に足すと `/kr:<名前>` で呼べる。
