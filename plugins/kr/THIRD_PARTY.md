# 中に入れている、ほかの人のスキル

窓口のスキル `design`（/kr:design）が中から使うスキル。どれも写して配ってよいライセンスなので、原文の LICENSE（と NOTICE）を一緒に置いている。
どれも `disable-model-invocation: true` にしてあり、勝手には動かない（`/kr:<名前>` と頼まれたときと、design の中から読むときだけ）。

| スキル | 出どころ | ライセンス | 入れた版 |
|---|---|---|---|
| ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | MIT（Copyright (c) 2024 Next Level Builder） | 95b29e8302d486bb41278b3e0d3602637d7e059a（くわしくは `skills/ui-ux-pro-max/PROVENANCE.md`） |
| impeccable | https://github.com/pbakaus/impeccable （.claude/skills/impeccable） | Apache 2.0（`NOTICE.md` も同梱） | 2c8eadfe116fd49e53ac8bc7e0b90495758335e5 |
| design-review | https://github.com/jezweb/claude-skills （plugins/frontend/skills/design-review） | MIT（Copyright (c) 2025 Jeremy Dawes (Jezweb)） | 2026-12-18 に main と同じ中身なのを確かめた |
| financial-ui-patterns | https://github.com/rgourley/financial-ui-suite （skills/financial-ui-patterns） | MIT | f060c1aa081606ceb345eb2ced369fc7faf63d69 |
| financial-ui-styles | 同上（skills/financial-ui-styles） | MIT | 同上 |
| dashboard-design | https://github.com/abdiraimov-otabek/dashboard-design-skill （skills/dashboard-design） | MIT | 2bbb2b55fbee7e26cff74595b575af41e005b9f8 |

## わざと入れなかったもの・書き換えたところ（2026-12-06 に KR EDGE で決めたまま）

- impeccable の `scripts/`（ランチャー）: 最初に動かすとネットから実行ファイルを落として動かす・アカウントへのサインインや批評の送信の道があるため、入れていない。`npx impeccable ...` は動かさない。下請けの agents・フックも入れていない。
- financial-ui-suite の examples・scripts、dashboard-design の examples・docs の画像・宣伝用の画像・プラグインの設定ファイルは入れていない。
- dashboard-design `SKILL.md` の「Sign-off」（答えの最後に作者のほかの製品の宣伝を出す決まり）は消した。
- dashboard-design `references/qa.md` の「使い捨てのアカウントを作り、送り元を偽って回数制限をよける」手順は消した。
- 各 `SKILL.md` の頭に `disable-model-invocation: true` を足した（2026-12-18。窓口を 1 つにするため）。
