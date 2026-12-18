#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kobadesign のデザインシステムを作る道具（Python 3 の標準ライブラリだけ）。

使い方:
  python3 scripts/design_system.py --app om|kr|ts|custom [--brief "…"] [--out フォルダ]

  --app om      OUR MEMORY（案3。2026-12-10 ご決定）
  --app kr      KR EDGE（ウェブの道具箱の明るい色＋Terminal の暗い色）
  --app ts      タイスタ（翡翠・暗い・あかるい の3つ）
  --app custom  新しいアプリ。--brief に JSON ファイルの道のり、または文（英語がよく当たる）。
                文のときは隣のスキル ui-ux-pro-max（あれば）で色と書体の案を出す。
  --brief       om/kr/ts では「この画面で何をしたいか」の文。UI UX Pro Max の UX ルールを
                参考として DESIGN_SYSTEM.md の最後に足す（決まった値は変えない）。
  --out         書き出すフォルダ（既定: いまの場所の kobadesign-<app>）。スキルのフォルダの中には書かない。

書き出すもの: tokens.css / theme.css（Tailwind v4 の @theme）/ DESIGN_SYSTEM.md / preview.html / contrast.md
決まった値は、各アプリの資料から写してこのファイルに入れてある（リポジトリが無くても動く）。
写した日: 2026-12-10。アプリの決まりが変わったら、下の PRESETS を直す。
"""

import argparse
import html
import json
import math
import os
import re
import sys

sys.dont_write_bytecode = True  # スキルのフォルダに __pycache__ を作らない

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
# UI UX Pro Max の置き場所: プラグインでは隣のスキル（../ui-ux-pro-max）、
# claude.ai に保存した kr-design.skill では subskills/ui-ux-pro-max
VENDOR_SCRIPTS = next(
    (p for p in (
        os.path.join(os.path.dirname(SKILL_DIR), "ui-ux-pro-max", "scripts"),
        os.path.join(SKILL_DIR, "subskills", "ui-ux-pro-max", "scripts"),
    ) if os.path.isdir(p)),
    os.path.join(os.path.dirname(SKILL_DIR), "ui-ux-pro-max", "scripts"),
)
MADE_ON = "2026-12-10"

# 出どころの印
SRC = {
    "決定": "ご決定（お客様が決めた値）",
    "いまの値": "いまのコードの値",
    "見本": "決まった見本の絵から測った値",
    "補った": "kobadesign が補った値（判断。実機で確かめる）",
    "案": "案（まだ決まっていない）",
}

# ---------------------------------------------------------------------------
# 動き（knowledge.md §3 の数字）
# ---------------------------------------------------------------------------
EASE = {
    "enter": ("cubic-bezier(0.23,1,0.32,1)", "入ってくる動き（すぐ動き出し、最後にゆっくり）", "STANDARDS.md ✅"),
    "move": ("cubic-bezier(0.77,0,0.175,1)", "画面の中で形・場所が変わる動き", "STANDARDS.md ✅"),
    "drawer": ("cubic-bezier(0.32,0.72,0,1)", "画面の切り替え・シート・ドロワー", "Ionic・Vaul ✅"),
    "exit": ("cubic-bezier(0.3,0,0.8,0.15)", "出ていく動き", "Material のフェード ✅"),
}

# name: (長さ, 曲線の名前, 使う場面, 元にした数値)
MOTION_BASE = [
    ("press", "120ms", "enter", "押した反応（scale 0.97）", "STANDARDS.md の 160ms・0.97 ✅"),
    ("fast", "160ms", "enter", "小さな切り替え・選んだ印", "STANDARDS.md ✅"),
    ("base", "220ms", "enter", "吹き出しの登場・月の切り替え", "STANDARDS.md の「300ms 未満」✅"),
    ("exit", "150ms", "exit", "出ていく動き", "Material の「出る 150ms」✅"),
    ("screen", "400ms", "drawer", "画面の切り替え・写真を開く", "Ionic 540ms ✅・Material 400〜500ms ✅"),
    ("sheet", "500ms", "drawer", "シート・ドロワー", "Ionic・Vaul の 500ms ✅"),
]
SPRINGS = [
    # name, Apple の duration, bounce, 使う場面
    ("calm", 0.4, 0.0, "指を離したあとの戻り・写真の左右送り"),
    ("lively", 0.35, 0.1, "タブの選んだ印・リアクション"),
]
MOTION_RULES = [
    "UI の動きはふつう 300ms 未満。ツールチップ 125〜200ms、ドロップダウン 150〜250ms、モーダル・ドロワー 200〜500ms（✅ STANDARDS.md）",
    "UI に ease-in（ゆっくり始まる曲線）は使わない（✅ STANDARDS.md）",
    "現れるときは scale(0) からではなく scale(0.9〜0.97)＋透明から（✅ STANDARDS.md）",
    "時間差で出す（スタッガー）なら 1 つごとに 30〜80ms。ぼかしは 20px 未満。指で払って閉じるのは速さ約 0.11 を超えたとき（✅ STANDARDS.md）",
    "1日に 100 回以上使う操作は動かさない。数十回の操作は減らす（✅ STANDARDS.md、✅ HIG Motion）",
    "出ていく動きは入る動きより速く（❓ Atlassian）",
    "動きを減らす設定（prefers-reduced-motion）では「ゼロ」ではなく「少なく、やさしく」。位置の動きを消してフェードを残す（✅ STANDARDS.md・Next.js の手引き）",
]


def spring_curve(duration, bounce, samples=24):
    """Apple の Spring(duration, bounce) を CSS の linear() にする。戻り値: (linear() の文字, 落ち着くまでの ms, stiffness, damping)。"""
    omega = 2 * math.pi / duration
    zeta = 1.0 - bounce

    def x(t):
        if abs(zeta - 1.0) < 1e-9:
            return 1 - (1 + omega * t) * math.exp(-omega * t)
        wd = omega * math.sqrt(1 - zeta * zeta)
        return 1 - math.exp(-zeta * omega * t) * (math.cos(wd * t) + (zeta * omega / wd) * math.sin(wd * t))

    step = 0.001
    settle = 0.0
    t = 0.0
    while t < 3.0:
        if abs(1 - x(t)) >= 0.001:
            settle = t
        t += step
    settle = round(settle + step, 3)
    pts = [x(settle * i / samples) for i in range(samples + 1)]
    pts[-1] = 1.0
    text = "linear(" + ", ".join(("%.3f" % p).rstrip("0").rstrip(".") if p not in (0, 1) else str(int(p)) for p in pts) + ")"
    return text, int(round(settle * 1000)), round(omega * omega, 1), round(2 * zeta * omega, 1)


# ---------------------------------------------------------------------------
# 色の計算（WCAG 2.x）
# ---------------------------------------------------------------------------
def parse_color(value):
    v = value.strip()
    m = re.match(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)", v)
    if m:
        a = float(m.group(4)) if m.group(4) else 1.0
        return (float(m.group(1)), float(m.group(2)), float(m.group(3)), a)
    h = v.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError("色が読めません: " + value)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)


def composite(top, under):
    r, g, b, a = parse_color(top)
    r2, g2, b2, _ = parse_color(under)
    mix = lambda c1, c2: round(c1 * a + c2 * (1 - a))
    return "#%02X%02X%02X" % (mix(r, r2), mix(g, g2), mix(b, b2))


def luminance(value):
    r, g, b, _ = parse_color(value)

    def lin(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(fg, bg):
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


NEED = {"body": 4.5, "large": 3.0, "ui": 3.0}
KIND_JA = {
    "body": "本文（4.5:1 以上）",
    "large": "大きな文字（3:1 以上）",
    "ui": "部品・図形（3:1 以上）",
    "decor": "飾り（文字ラベルあり・参考）",
    "disabled": "押せない状態（基準の対象外）",
}

# ---------------------------------------------------------------------------
# 3つのアプリの決まった値
# ---------------------------------------------------------------------------
# color: (名前, 値, 役割, 出どころ)
PRESETS = {}

PRESETS["om"] = {
    "id": "om",
    "name": "OUR MEMORY",
    "lang": "ja",
    "summary": "2人だけの思い出の写真・動画の PWA。見た目は案3（太い黒のゴシック・白い大きな角丸カード・浮いたカプセルの下タブ・黒いボタンと右下の黒い ＋・自分たちで描く色つきアイコン・ホームの上だけ淡いピンクと薄紫・派手な動きは使わない）。",
    "sources": [
        "memory-eve/CLAUDE.md「画面」（案3、2026-12-10 ご決定。地の色は白 #FDFBF8 に固定、アイボリーは使わない）",
        "memory-eve/docs/phase2/ONE_APP_PLAN.md §6-2（見た目）・§6-4（ホーム）・§6-6（動きはページのデザインのあとで決める）",
        "memory-eve/docs/phase2/images/one-app-ui2-look.png（案3 の見本。色はこの絵から測った）",
        "memory-eve/web/src/app/globals.css・fonts.ts（いまの試作。案3 の前の茶色の値が残っている）",
    ],
    "modes": [
        {
            "id": "light",
            "label": "明るい（いまはこれだけ）",
            "selector": ":root",
            "colors": [
                ("bg", "#FDFBF8", "画面の地。白に固定", "決定"),
                ("surface", "#FFFFFF", "白いカード・下タブ・切り替えのつまみ", "決定"),
                ("surface-glass", "rgba(255,255,255,0.86)", "ホームの上（グラデーションの上）のカード。少し透ける", "補った"),
                ("ink", "#111111", "見出し・大きな数字・黒いボタン・右下の ＋・自分の丸", "見本"),
                ("text", "#222222", "本文", "見本"),
                ("text-tab", "#444444", "下タブの選んでいない文字", "見本"),
                ("muted", "#6B6B6B", "小見出し・時刻・補足（見本の #777777 は白の上で 4.48:1 なので一段濃くした）", "補った"),
                ("fill", "#EDEDF0", "選んだタブの地・グレーの切り替えの溝", "見本"),
                ("line", "#ECEAE6", "区切りの線（飾り）", "補った"),
                ("on-ink", "#FFFFFF", "黒いボタン・＋・トーストの字", "見本"),
                ("grad-pink", "#F9E4EE", "ホームの上のグラデーション（上）", "見本"),
                ("grad-lilac", "#EBE3F6", "ホームの上のグラデーション（下。そのあと地の白へ）", "見本"),
                ("badge", "#E11D48", "新しいメッセージの赤い丸（見本の #FF4D6D は白い字で 3.2:1 なので濃くした）", "補った"),
                ("danger", "#C62828", "壊す操作の字（完全に削除 など）", "補った"),
                ("disabled-bg", "#EDEDF0", "押せないボタンの地", "補った"),
                ("disabled-fg", "#8E8E93", "押せないボタンの字", "補った"),
                ("icon-home", "#FFB25B", "自分たちで描いたアイコン: ホーム", "見本"),
                ("icon-memories", "#FF8FB1", "自分たちで描いたアイコン: 思い出", "見本"),
                ("icon-talk", "#4CC38A", "自分たちで描いたアイコン: トーク", "見本"),
                ("icon-calendar", "#5B9BF5", "自分たちで描いたアイコン: カレンダー", "見本"),
                ("icon-map", "#FF6B6B", "自分たちで描いたアイコン: マップ", "見本"),
            ],
        }
    ],
    "gradients": [
        ("home-top", "linear-gradient(180deg, #F9E4EE 0%, #EBE3F6 45%, #FDFBF8 100%)", "ホームの上だけ。動かさない（流れる・色が変わるグラデーションにしない）", "決定（色は見本）"),
    ],
    "fonts": [
        ("sans", '"Zen Kaku Gothic New", "Anuphan", "Hiragino Sans", "Hiragino Kaku Gothic ProN", system-ui, sans-serif',
         "見出し・本文・数字ぜんぶ。太い黒のゴシック（700・900）。タイ語は Anuphan（いまの試作の書体。案3 の太さで合うかは ❓）", "決定"),
    ],
    "type": [
        # name, px, line-height, weight, letter-spacing, 使う場所, 出どころ
        ("display", 40, 1.0, 900, "-0.01em", "「一緒に過ごして ○日」の数字", "見本"),
        ("title", 30, 1.2, 900, "0em", "画面の題（ホーム など）", "見本"),
        ("card-title", 19, 1.4, 700, "0em", "カードの題・今日の質問", "見本"),
        ("body", 16, 1.6, 500, "0.02em", "本文（日本語は字間 0.02em。タイ語は行間 1.8）", "補った"),
        ("button", 15, 1.0, 700, "0.02em", "ボタンの字", "見本"),
        ("label", 13, 1.4, 700, "0.02em", "小見出し（今日の質問・新しいできごと）", "見本"),
        ("meta", 12, 1.4, 500, "0em", "時刻・補足", "見本"),
        ("tab", 11, 1.2, 700, "0em", "下タブの文字", "見本"),
    ],
    "spacing": [
        ("1", "4px", "", "補った"), ("2", "8px", "", "補った"), ("3", "12px", "カードとカードの間", "見本"),
        ("4", "16px", "画面の左右の余白", "見本"), ("5", "20px", "カードの中の余白", "見本"), ("6", "24px", "", "補った"),
        ("8", "32px", "", "補った"), ("10", "40px", "", "補った"), ("12", "48px", "", "補った"),
        ("tap", "44px", "押せる所の最小（iPhone）", "補った"),
        ("tabbar-h", "64px", "下タブの高さ", "見本"), ("tabbar-gap", "12px", "下タブと画面の下の間（＋ safe-area）", "見本"),
        ("fab", "56px", "右下の ＋ の大きさ", "見本"),
    ],
    "radius": [
        ("card", "24px", "白いカード", "決定"),
        ("button", "9999px", "黒いボタン（丸薬形）", "見本"),
        ("fab", "9999px", "右下の ＋（丸）", "決定"),
        ("tabbar", "9999px", "浮いたカプセルの下タブ", "決定"),
        ("tab", "9999px", "選んだタブの地", "見本"),
        ("segment", "9999px", "グレーの切り替え", "補った"),
        ("input", "16px", "文字を入れる欄", "補った"),
        ("sheet", "28px", "下から出る板（上の角だけ）", "補った"),
        ("photo", "0px", "思い出の四角い写真（3列）。角は ❓", "補った"),
    ],
    "shadow": [
        ("card", "0 1px 2px rgba(17,17,17,0.04), 0 4px 16px rgba(17,17,17,0.05)", "白いカード（薄く）", "補った"),
        ("float", "0 8px 28px rgba(17,17,17,0.12)", "浮いた下タブ", "補った"),
        ("fab", "0 6px 16px rgba(17,17,17,0.22)", "右下の ＋", "補った"),
        ("sheet", "0 -8px 32px rgba(17,17,17,0.12)", "下から出る板", "補った"),
    ],
    "motion": {
        "status": "案。動きは「ページのデザインのあとで決める」（ONE_APP_PLAN §6-6）。数字は knowledge.md §3。派手な動きは使わない。",
        "drop": {"spring-lively": "弾む動きは出さない（派手な動きは使わない）"},
        "extra": [
            ("photo-flow", "800ms", "photo", "ホームの流れる写真の入れ替わり（フェード）", "いまの値（PROTOTYPE_PLAN §10）"),
        ],
        "extra_ease": {"photo": ("ease-in-out", "写真の入れ替わり（フェード）だけ", "いまの値")},
        "reduce": "位置・大きさの動きは消し、フェード 200ms だけ残す（いまの試作の .anim-sheet と同じ）",
        "reduce_css": {"press-scale": "1", "screen": "200ms", "sheet": "200ms"},
    },
    "components": [
        ("黒いボタン", "地 ink・字 on-ink・高さ 44〜48px・丸薬形・字 15px/700。主ボタンは1画面に1つ。押すと scale(0.97)・120ms（案）。押せないときも、できれば押せるままにして理由を言う（idea-cards）"),
        ("右下の黒い ＋", "56px の丸・地 ink・右 16px・下タブの上 12px。ホームと思い出は「写真を追加」、カレンダーは「予定を追加」。トークとマップには出さない（§6-4 の案）"),
        ("白いカード", "角丸 24px・地 白・影はごく薄く・中の余白 20px・カードの間 12px。ホームの上（グラデーションの上）だけ少し透ける白"),
        ("浮いたカプセルの下タブ", "ホーム・思い出・トーク・カレンダー・マップの5つ。白の丸薬形・高さ 64px・下から 12px＋safe-area。選んだタブは薄いグレー（fill）の丸薬形。アイコン＋文字（11px/700）。新しいメッセージはトークに赤い丸で数"),
        ("アイコン", "メインのアイコンは自分たちで描いた色つきの形（ホーム 橙・思い出 桃・トーク 緑・カレンダー 青・マップ 赤）。アイコン集は使わない"),
        ("グレーの切り替え（セグメント）", "溝 fill・選んだ所は白いつまみ＋黒い字 700・ほかは muted。押せる所の高さは 44px（溝の内側に 3px の余白）。思い出（写真・アルバム・Story・お気に入り）、カレンダー、旅行で同じ形"),
        ("トースト", "黒い丸薬形・白い字・下タブの上。「元に戻す」をつける。4000ms（Sonner の値 ✅）。失敗は消えない帯で"),
        ("ホームの上のグラデーション", "ホームだけ。淡いピンク→薄紫→地の白。動かさない"),
        ("写真", "思い出は正方形の3列。一覧はふつうの明るさ、写真の画面は HDR"),
        ("文言", "日本語・タイ語は言語ファイルから。英語の題をそのまま出さない"),
    ],
    "do": [
        "地は白 #FDFBF8 に固定する",
        "見出しと数字は太い黒のゴシック（Zen Kaku Gothic New 700・900）",
        "まとまりは白い大きな角丸カード（24px）",
        "主な操作は黒いボタンと右下の黒い ＋",
        "グラデーションはホームの上だけ（淡いピンク→薄紫、動かない）",
        "メインのアイコンは自分たちで描いた色つきの形",
        "動きは短く静かに。「視差効果を減らす」ではフェードだけ",
    ],
    "dont": [
        "アイボリー・クリーム・茶色の地にしない（v3.5 までのアイボリー #F7F2EA は、暗い画面の .keep-colors の中だけ）",
        "流れ続ける・形や色が変わるグラデーション、ずっと動く飾り（無限ループ）、弾む・跳ねる動き、パララックスを使わない",
        "アイコン集（Phosphor・Lucide・Heroicons など）をメインのアイコンにしない",
        "ほかのサービスの名前・ロゴ・キャラクター・絵のアイコン・文言・画像を使わない",
        "UI UX Pro Max の「カップルアプリ」のおすすめ（Aurora UI・ローズの配色・Baloo 2／Comic Neue・8〜12秒のループ・体験談）を使わない（notes/skills_frontend_design_ui_ux_pro_max.md §2）",
        "写真に飾りの枠や影を足さない（写真が主役）",
    ],
    "pairs": [
        ("ink", "bg", "body", "見出し・数字 on 地"),
        ("text", "surface", "body", "本文 on 白いカード"),
        ("text", "bg", "body", "本文 on 地"),
        ("ink", "grad-pink", "large", "画面の題 on グラデーション（上）"),
        ("ink", "grad-lilac", "large", "画面の題 on グラデーション（下）"),
        ("text", "surface-glass@grad-pink", "body", "本文 on 少し透けるカード（ピンクの上）"),
        ("muted", "surface", "body", "補足 on 白いカード"),
        ("muted", "bg", "body", "補足 on 地"),
        ("muted", "fill", "body", "切り替えの選んでいない字 on 溝"),
        ("ink", "fill", "body", "選んだタブの字 on 薄いグレー"),
        ("text-tab", "surface", "body", "選んでいないタブの字 on 白"),
        ("on-ink", "ink", "body", "黒いボタン・トーストの字"),
        ("on-ink", "badge", "body", "赤い丸の数字"),
        ("danger", "surface", "body", "壊す操作の字 on 白"),
        ("ink", "bg", "ui", "フォーカスの輪（黒）on 地"),
        ("ink", "surface", "ui", "右下の ＋ on 白いカード"),
        ("disabled-fg", "disabled-bg", "disabled", "押せないボタン"),
        ("icon-home", "surface", "decor", "アイコン ホーム on 下タブ"),
        ("icon-memories", "surface", "decor", "アイコン 思い出 on 下タブ"),
        ("icon-talk", "surface", "decor", "アイコン トーク on 下タブ"),
        ("icon-calendar", "surface", "decor", "アイコン カレンダー on 下タブ"),
        ("icon-map", "surface", "decor", "アイコン マップ on 下タブ"),
        ("line", "surface", "decor", "区切りの線"),
    ],
    "open": [
        "動き（押した反応・画面の移り変わり・切り替え）は §6-6 でこれから決める。ここの値は案",
        "ダークモードは決まっていない（❓）",
        "いまの試作の next/font は Zen Kaku Gothic New を 400・500 しか読み込んでいない。案3 の 700・900 を足す必要がある（作る段で確かめる）",
        "いまの globals.css は案3 の前の茶色の値（--color-ivory=#fdfbf8 など古い名前）。名前は地の白を ivory と呼んでいる。新しい名前（--color-bg など）に移すかは作る段で相談",
        "フォーカスの輪は、いまは ochre #85601E。案3 では黒にした（補った）",
        "少し透けるカードの透け具合（0.86）と、ぼかし（backdrop-filter）を使うかは ❓。ここでは、ぼかしは使わない",
    ],
    "preview": {
        "bg": "bg", "surface": "surface", "text": "text", "ink": "ink", "muted": "muted", "primary": "ink", "on_primary": "on-ink",
        "fill": "fill", "danger": "danger", "toast_bg": "ink", "toast_fg": "on-ink", "focus": "ink", "line": "line",
        "tab_bg": "surface", "tab_active_bg": "fill", "tab_active_fg": "ink", "tab_fg": "text-tab",
        "disabled_bg": "disabled-bg", "disabled_fg": "disabled-fg",
        "segment": ["写真", "アルバム", "Story", "お気に入り"],
        "tabs": ["ホーム", "思い出", "トーク", "カレンダー", "マップ"],
        "toast": "写真を 3 枚 追加しました", "toast_action": "元に戻す",
        "button": "答える", "button2": "あとで",
        "card_label": "今日の質問", "card_title": "ふたりで行ってみたい国は？",
        "card_meta": "Ken が 8 枚の写真を追加 ・ 3時間前",
        "nav_style": "float", "press_scale": True,
    },
}

PRESETS["kr"] = {
    "id": "kr",
    "name": "KR EDGE",
    "lang": "ja",
    "summary": "個人用の FX トレード管理・分析アプリ。ウェブ（道具箱）は白い紙と青、Terminal（exe）は暗い2色。方向は「TradingView 寄りの静けさ。足さずに引く」。速さ・落ち着き・祝わない。",
    "sources": [
        "kr-edge/kr-edge/src/app/globals.css（ウェブのトークン。2026-08-28 に明るい色へ。名前は据え置きで gold は青）",
        "kr-edge/docs/terminal-design-rules.md（Terminal の決まり。2026-09-26 本人と確定。禁止事項で書く。スキルの一般論よりこちらが先）",
    ],
    "modes": [
        {
            "id": "light",
            "label": "ウェブ（道具箱）",
            "selector": ":root",
            "colors": [
                ("bg", "#F6F8FC", "紙。アプリ全体の地", "いまの値"),
                ("surface", "#FFFFFF", "カード・面", "いまの値"),
                ("inset", "#F2F6FC", "へこんだ面・選ぶ所の溝・ホバー", "いまの値"),
                ("line", "#E4EAF3", "罫線（区切り）", "いまの値"),
                ("line-strong", "#D7E0EC", "強い罫線・入力欄の枠", "いまの値"),
                ("ink", "#16233A", "標準の文字", "いまの値"),
                ("ink-strong", "#0B1424", "大事な数値", "いまの値"),
                ("ink-dim", "#54657F", "補助の文字", "いまの値"),
                ("ink-faint", "#61728C", "ラベル・単位", "いまの値"),
                ("ink-faint-2", "#98A6BA", "もっと薄い字（使う所に注意）", "いまの値"),
                ("disabled", "#BCC7D6", "押せない字", "いまの値"),
                ("gold", "#0757D8", "主な強調・フォーカスの輪・主ボタン（名前は gold のまま、中身はブランドの青）", "いまの値"),
                ("gold-label", "#0146D7", "強調のラベル", "いまの値"),
                ("on-gold", "#FFFFFF", "主ボタンの字", "補った"),
                ("profit", "#087A43", "利益の数字だけ", "いまの値"),
                ("loss", "#CC1F38", "損失の数字だけ", "いまの値"),
                ("warn", "#C2410C", "警告", "いまの値"),
                ("warn-bg", "#FFF6F0", "警告の帯の地", "いまの値"),
            ],
        },
        {
            "id": "terminal",
            "label": "Terminal（exe・暗い）",
            "selector": ".kr-terminal",
            "colors": [
                ("bg", "#0B0F1A", "画面（--bg）", "決定"),
                ("surface", "#0F1420", "右の欄・下の欄（--pane）", "決定"),
                ("line", "#1C2333", "区切り（--line）", "決定"),
                ("line-strong", "#252D40", "入力欄の枠（--line2）", "決定"),
                ("ink", "#D6DAE3", "本文・主役の数字（--fg）", "決定"),
                ("ink-dim", "#9AA3B5", "1段暗い数字・補助（--fg2）", "決定"),
                ("ink-faint", "#5F687C", "小見出し・薄い数字・土日（--mut）", "決定"),
                ("weekend", "#3E4658", "土日の日付", "決定"),
                ("gold", "#D9A83A", "今いる場所・今日だけ（1画面 1〜2 か所）", "決定"),
                ("profit", "#2FBF7F", "利益の数字だけ（--up）", "決定"),
                ("loss", "#E5484D", "損失の数字だけ（--dn）", "決定"),
            ],
        },
    ],
    "gradients": [],
    "fonts": [
        ("sans", 'var(--font-edge-archivo), var(--font-edge-noto-jp), "Hiragino Kaku Gothic ProN", "Yu Gothic UI", Meiryo, system-ui, sans-serif',
         "ウェブ: Archivo（欧文・数字）＋ Noto Sans JP（日本語）", "いまの値"),
        ("mono", 'var(--font-edge-plex-mono), "Cascadia Mono", Consolas, "SF Mono", monospace', "ウェブ: IBM Plex Mono（コード・桁をそろえる所）", "いまの値"),
        ("terminal-num", '"Montserrat", system-ui, sans-serif', "Terminal: 数字は Montserrat 400/500/600・等幅数字・表は右揃え", "決定"),
        ("terminal-ja", '"M PLUS 1p", system-ui, sans-serif', "Terminal: 日本語は M PLUS 1p 400/500", "決定"),
    ],
    "type": [
        ("hero", 48, 1.0, 600, "-0.03em", "HOME の TOTAL EQUITY だけ（1画面に1つ）", "いまの値"),
        ("display", 32, 1.1, 600, "-0.02em", "各画面の主役の数値（1画面に1つ）", "いまの値"),
        ("metric", 24, 1.15, 600, "-0.01em", "主な統計の数値", "いまの値"),
        ("heading", 18, 1.35, 600, "0em", "節の見出し", "いまの値"),
        ("body", 14, 1.6, 400, "0em", "本文（text-sm と同じ）", "いまの値"),
        ("caption", 12, 1.5, 400, "0em", "補足（text-xs と同じ）", "いまの値"),
        ("label", 11, 1.0, 500, "0em", "ラベル。11px が下限。Terminal では英大文字＋字間を広げた小見出しを使わない", "いまの値"),
    ],
    "spacing": [
        ("1", "4px", "Tailwind の既定（4px 刻み）", "いまの値"), ("2", "8px", "", "いまの値"), ("3", "12px", "", "いまの値"),
        ("4", "16px", "", "いまの値"), ("6", "24px", "", "いまの値"), ("8", "32px", "", "いまの値"),
        ("tap", "44px", "指で押す所の最小（--tap-min）", "いまの値"), ("click", "32px", "マウスで押す所の最小（--click-min）", "いまの値"),
    ],
    "radius": [
        ("sm", "8px", "rounded-sm の中身（入力欄・ボタン・表の枠）", "いまの値"),
        ("pill", "6px", "HOME の小さな札", "いまの値"),
        ("selector", "8px", "選ぶ所", "いまの値"),
        ("nav", "10px", "サイドバーの項目", "いまの値"),
        ("chip", "11px", "HOME のチップ", "いまの値"),
        ("card", "14px", "HOME のカード", "いまの値"),
        ("terminal", "0px", "Terminal の既定（角ばった）。⚙ で 6px・12px も選べる。生の px を書かず var(--radius)", "決定"),
    ],
    "shadow": [
        ("none", "none", "影・光・ぼかしは使わない。面は平らに（Terminal 決まり §1-2。ウェブのトーストも shadow-none）", "決定"),
    ],
    "motion": {
        "status": "KR は「アニメーション・ホバーの光・スケールを足さない」（Terminal 決まり §1-12）。いまの値（150ms・220ms・ease-out-quint）を使い、knowledge.md §3 の数字は使ってよい所だけ。",
        "override": {
            "press": ("150ms", "standard", "押した反応は地の色の変化だけ（大きさは変えない）", "いまの値（--duration-fast）"),
            "fast": ("150ms", "standard", "小さな切り替え", "いまの値（--duration-fast）"),
            "base": ("220ms", "standard", "ふつうの切り替え", "いまの値（--duration-base）"),
        },
        "drop": {
            "screen": "画面の切り替えは動かさない",
            "sheet": "使うときは 220ms まで（1秒以内・意味のある瞬間だけ）",
            "spring-calm": "ばねの動きは使わない",
            "spring-lively": "弾む動きは使わない（祝わない）",
        },
        "extra_ease": {"out-quint": ("cubic-bezier(0.22,1,0.36,1)", "トースト・起動の画面だけ", "いまの値"),
                       "standard": ("cubic-bezier(0.4,0,0.2,1)", "ふだんの操作（ホバー など）", "いまの値")},
        "extra": [
            ("toast", "260ms", "out-quint", "トーストが下から 8px 出る", "いまの値（animate-toast-in）"),
        ],
        "press_scale": "1",
        "reduce": "全部止める（いまの値: 起動の画面は animation: none）",
        "reduce_css": {"press": "0ms", "fast": "0ms", "base": "0ms", "toast": "0ms", "exit": "0ms"},
    },
    "components": [
        ("主役は1つ", "各画面で主役の数字を1つだけ大きく（display 32px）。ほかは1段暗く・1段小さく、横一列"),
        ("数字", "等幅数字（tabular-nums）。表の数字は右揃え。太さは 600 まで"),
        ("色の数", "強調（gold）は1画面 1〜2 か所（今いる場所・今日）。緑・赤は損益の数字だけ。行やマスを緑に塗らない"),
        ("ボタン", "塗りのボタンは1画面に1つ（保存・注文など）。ほかは文字（下線）。注文の SELL・BUY・全決済などは枠あり・塗りあり・平ら"),
        ("まとまり", "Terminal ではカードの枠と角丸で囲まず、1px の区切り線と余白で分ける。枠は入力欄とモーダルの外周だけ"),
        ("選んだ所", "左端 2px の縦線＋地を 3.5% 明るく。枠で囲まない。ホバーも地を 3.5% だけ"),
        ("ラベル", "ただの日本語・10〜11px・薄い色。札（チップ・ピル）を作らない。BUY/SELL も B/S の文字"),
        ("トースト", "白い面・1px の枠・影なし。下から 8px・260ms（いまの値）"),
        ("アイコン", "記号のアイコンはよい（文字と同じ大きさ・薄い色）。絵文字は使わない。ウェブは lucide-react"),
        ("届かないとき", "数字を薄い色に落とし「◯分前の数字 · 届きません」。赤くしない"),
    ],
    "do": [
        "足さずに引く（TradingView 寄りの静けさ）",
        "主役は1画面に1つ。ほかは1段暗く小さく",
        "面は平らな2色、区切りは1px の線と余白",
        "数字は等幅・右揃え・600 まで",
        "動きは「意味のある瞬間」だけ（1日3回まで・1秒以内・金額には付けない）",
    ],
    "dont": [
        "グラデーション・放射状の光・影・ぼかし",
        "カードの枠と角丸で囲む（Terminal）・同じ大きさの箱を横に並べる",
        "札（チップ・ピル・角丸のタグ）・英大文字＋字間の小見出し",
        "金（強調）を 1画面 3 か所以上・緑赤を損益以外に",
        "アニメーション・ホバーの光・スケール・お祝い（紙吹雪など）",
        "全部の要素にツールチップ",
    ],
    "pairs": [
        ("ink", "bg", "body", "本文 on 紙"),
        ("ink", "surface", "body", "本文 on 面"),
        ("ink-strong", "surface", "body", "大事な数値 on 面"),
        ("ink-dim", "surface", "body", "補助 on 面"),
        ("ink-dim", "bg", "body", "補助 on 紙"),
        ("ink-faint", "surface", "body", "ラベル on 面"),
        ("ink-faint", "bg", "body", "ラベル on 紙"),
        ("ink-faint-2", "surface", "body", "もっと薄い字 on 面"),
        ("gold", "surface", "body", "強調の字・リンク on 面"),
        ("gold-label", "surface", "body", "強調のラベル on 面"),
        ("on-gold", "gold", "body", "主ボタンの字"),
        ("profit", "surface", "body", "利益の数字 on 面"),
        ("loss", "surface", "body", "損失の数字 on 面"),
        ("warn", "warn-bg", "body", "警告の字 on 警告の帯"),
        ("gold", "bg", "ui", "フォーカスの輪 on 紙"),
        ("line-strong", "surface", "ui", "入力欄の枠 on 面"),
        ("disabled", "surface", "disabled", "押せない字"),
        ("line", "surface", "decor", "区切りの線"),
        # Terminal（同じ名前で mode=terminal の値を使う）
        ("ink", "bg", "body", "[Terminal] 本文 on 画面"),
        ("ink", "surface", "body", "[Terminal] 本文 on 欄"),
        ("ink-dim", "bg", "body", "[Terminal] 補助 on 画面"),
        ("ink-faint", "bg", "body", "[Terminal] 小見出し・薄い数字 on 画面"),
        ("weekend", "bg", "body", "[Terminal] 土日の日付 on 画面"),
        ("gold", "bg", "body", "[Terminal] 今日・今いる場所 on 画面"),
        ("profit", "bg", "body", "[Terminal] 利益 on 画面"),
        ("loss", "bg", "body", "[Terminal] 損失 on 画面"),
        ("line-strong", "bg", "ui", "[Terminal] 入力欄の枠 on 画面"),
    ],
    "open": [
        "Terminal の決まりはウェブの道具箱にもどこまで当てるか（ウェブには HOME の角丸 14px・札がある）。ここではウェブの値はいまのまま書いた",
        "ウェブの主ボタンの字の色（白）は補った",
        "下タブはウェブに無い（サイドバーとスマホの上の帯）。見本の下タブは形の参考",
    ],
    "preview": {
        "bg": "bg", "surface": "surface", "text": "ink", "ink": "ink-strong", "muted": "ink-dim", "primary": "gold", "on_primary": "on-gold",
        "fill": "inset", "danger": "loss", "toast_bg": "surface", "toast_fg": "ink", "focus": "gold", "line": "line",
        "tab_bg": "surface", "tab_active_bg": "inset", "tab_active_fg": "gold", "tab_fg": "ink-dim",
        "disabled_bg": "inset", "disabled_fg": "disabled",
        "segment": ["日", "週", "月"],
        "tabs": ["ホーム", "記録", "目標", "取込", "設定"],
        "toast": "保存しました", "toast_action": "",
        "button": "保存", "button2": "既定に戻す",
        "card_label": "口座残高", "card_title": "$12,480.20",
        "card_meta": "今日 +$84.10 ・ 勝率 58% ・ PF 1.42",
        "nav_style": "flat", "press_scale": False, "toast_border": True,
    },
}

PRESETS["ts"] = {
    "id": "ts",
    "name": "タイスタ",
    "lang": "ja",
    "summary": "自分専用のタイ語学習アプリ。落ち着いた学習ツール（翡翠。色相1つ・強調色1つ・差し色1つ）。タイ文字が主役、1画面1主要アクション、色だけで意味を伝えない、影とグラデーションは使わない。",
    "sources": [
        "study-language/docs/DESIGN_SYSTEM.md（E110 の翡翠。§1 原則・§2 トークン・§3 部品・§4 点検表）",
        "study-language/app/globals.css（@theme の値。DESIGN_SYSTEM.md と同じことを確かめた）",
    ],
    "modes": [
        {
            "id": "light", "label": "明るい（翡翠）", "selector": ":root",
            "colors": [
                ("color-background", "#F1F6F5", "画面の地", "決定"),
                ("color-card", "#F9FCFB", "カード（popover も）", "決定"),
                ("color-muted", "#E5EFEC", "補助面・空の点・棒の溝（secondary も）", "決定"),
                ("color-border", "#CFE1DC", "枠線（input も）", "決定"),
                ("color-foreground", "#132F2A", "本文（card-foreground ほか）", "決定"),
                ("color-muted-foreground", "#47605A", "補足", "決定"),
                ("color-primary", "#0E6656", "強調色: 数字・リンク・主ボタン・光るタブ（ring も）", "決定"),
                ("color-primary-foreground", "#F3FAF8", "主ボタンの字", "決定"),
                ("color-accent", "#D9EEE8", "薄い塗り（次はここ・選択中・光るタブの丸薬）", "決定"),
                ("color-accent-foreground", "#0F3A32", "薄い塗りの字", "決定"),
                ("color-spot", "#D0661C", "差し色（図形だけ。字には使わない）", "決定"),
                ("color-success", "#12763A", "正解・完了", "決定"),
                ("color-warning", "#A84D08", "期限切れの復習", "決定"),
                ("color-destructive", "#B91C1C", "不正解・削除", "決定"),
                ("tone-mid", "#5B6170", "声調 平声（記号も併記）", "決定"),
                ("tone-low", "#1D4ED8", "声調 低声 à", "決定"),
                ("tone-falling", "#B91C1C", "声調 下声 â", "決定"),
                ("tone-high", "#A84D08", "声調 高声 á", "決定"),
                ("tone-rising", "#12763A", "声調 上声 ǎ", "決定"),
            ],
        },
        {
            "id": "dark", "label": "暗い", "selector": ".dark",
            "colors": [
                ("color-background", "#0E1816", "", "決定"), ("color-card", "#15221F", "", "決定"),
                ("color-muted", "#1C2C28", "", "決定"), ("color-border", "#2B3F3A", "", "決定"),
                ("color-foreground", "#E2EEEA", "", "決定"), ("color-muted-foreground", "#9DB6AF", "", "決定"),
                ("color-primary", "#5CCFB5", "", "決定"), ("color-primary-foreground", "#0B1A17", "", "決定"),
                ("color-accent", "#16352F", "", "決定"), ("color-accent-foreground", "#CDEEE5", "", "決定"),
                ("color-spot", "#F0904A", "", "決定"), ("color-success", "#4ADE80", "", "決定"),
                ("color-warning", "#FBBF24", "", "決定"), ("color-destructive", "#F87171", "", "決定"),
                ("tone-mid", "#9AA1B1", "", "決定"), ("tone-low", "#93C5FD", "", "決定"), ("tone-falling", "#FCA5A5", "", "決定"),
                ("tone-high", "#FCD34D", "", "決定"), ("tone-rising", "#86EFAC", "", "決定"),
            ],
        },
        {
            "id": "bright", "label": "あかるい", "selector": ".bright",
            "colors": [
                ("color-background", "#FFF8F0", "", "決定"), ("color-card", "#FFFCF8", "", "決定"),
                ("color-muted", "#FBEEE2", "", "決定"), ("color-border", "#F0DDCC", "", "決定"),
                ("color-foreground", "#33231C", "", "決定"), ("color-muted-foreground", "#6E5A50", "", "決定"),
                ("color-primary", "#B43A25", "", "決定"), ("color-primary-foreground", "#FFFAF6", "", "決定"),
                ("color-accent", "#FFE6DC", "", "決定"), ("color-accent-foreground", "#5A1F12", "", "決定"),
                ("color-spot", "#0E8A72", "", "決定"), ("color-success", "#256B43", "", "決定"),
                ("color-warning", "#945600", "", "決定"), ("color-destructive", "#B42318", "", "決定"),
            ],
        },
    ],
    "gradients": [],
    "fonts": [
        ("sans", '"Inter", "Noto Sans JP", system-ui, sans-serif', "英語・UI と日本語（欧文・声調記号・矢印は Inter、かな漢字は Noto Sans JP）。数字は tabular-nums", "決定"),
        ("thai", '"Noto Sans Thai Looped", "Noto Sans Thai", sans-serif', "タイ文字（既定。行間 1.6 以上。Mali にも切り替えられる）", "決定"),
    ],
    "type": [
        ("title", 28, 1.3, 700, "-0.01em", "画面の見出し（h1）", "決定"),
        ("section", 20, 1.5, 700, "-0.01em", "節の見出し（h2）", "決定"),
        ("section-sm", 15, 1.5, 700, "0em", "小さな節の見出し", "決定"),
        ("card-title", 17, 1.45, 700, "0em", "カードの題", "決定"),
        ("body", 16, 1.7, 400, "0em", "本文", "決定"),
        ("sm", 13, 1.6, 400, "0em", "補足", "決定"),
        ("xs", 12, 1.6, 400, "0em", "札・曜日", "決定"),
        ("stat", 30, 1.0, 700, "-0.02em", "大きな数字（復習の枚数・進み具合）", "決定"),
        ("stat-lg", 34, 1.0, 700, "-0.02em", "連続日数", "決定"),
        ("headword", 28, 1.35, 400, "0em", "タイ語の見出し語（font-thai）", "決定"),
        ("thai-card", 40, 1.6, 400, "0em", "カードのタイ文字（いちばん大きく）", "決定"),
        ("tab", 11.5, 1.2, 500, "0em", "下のタブ（光る所は 700）", "決定"),
    ],
    "spacing": [
        ("1", "4px", "4pt グリッド", "決定"), ("2", "8px", "", "決定"), ("3", "12px", "", "決定"), ("4", "16px", "", "決定"),
        ("6", "24px", "", "決定"), ("8", "32px", "", "決定"), ("12", "48px", "", "決定"),
        ("gutter", "20px", "スマホの画面の左右", "決定"),
        ("tap", "44px", "押す所の最小（間隔 8px 以上）", "決定"),
        ("bottomnav-h", "72px", "下のタブの高さ（押す所は 48px 以上）", "決定"),
    ],
    "radius": [
        ("sm", "10px", "小さなボタン・内側の小物", "決定"),
        ("md", "16px", "行・ボタン・入力・アイコンの箱", "決定"),
        ("lg", "24px", "カード", "決定"),
        ("next", "20px", "「次はここ」の中の箱", "決定"),
        ("xl", "28px", "シート", "決定"),
        ("2xl", "32px", "シート", "決定"),
        ("full", "9999px", "小さな札・下のタブの光る所・ヘッダーのボタン", "決定"),
    ],
    "shadow": [
        ("card", "none", "カードは影なし＋1px の枠、または accent の塗り", "決定"),
        ("sheet", "0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)", "浮くのはシート・ダイアログだけ（Tailwind の shadow-lg）", "決定"),
    ],
    "motion": {
        "status": "タイスタの決まり（状態の変化 150ms・画面の切り替え 200〜250ms・ease-out）が先。knowledge.md §3 の曲線を ease-out として使う。",
        "override": {
            "fast": ("150ms", "enter", "状態の変化", "決定（DESIGN_SYSTEM §2.4）"),
            "base": ("200ms", "enter", "カードめくり（表→裏）のクロスフェード・正誤の帯が下からフェード", "決定"),
            "screen": ("250ms", "enter", "画面の切り替え（200〜250ms）", "決定"),
            "sheet": ("250ms", "drawer", "シート（250ms までにそろえた）", "補った"),
            "press": ("120ms", "enter", "押した反応（scale 0.97）。案", "案"),
        },
        "drop": {"spring-lively": "弾む動きは使わない（静か）", "spring-calm": "ばねは使わない（ease-out だけ）"},
        "reduce": "全部 0ms（DESIGN_SYSTEM §2.4 の決まり。knowledge §3 の「少なく、やさしく」より、こちらが先）",
        "reduce_css": {"press": "0ms", "fast": "0ms", "base": "0ms", "exit": "0ms", "screen": "0ms", "sheet": "0ms", "press-scale": "1"},
    },
    "components": [
        ("TriLingualCard", "タイ文字 40px（太さ 400）→ 発音（声調記号を色分け＋記号）→ 再生ボタン 44px → 区切り → 英 → 日 → 例文（折りたたみ）"),
        ("主ボタン", "1画面に1つ、下端に固定（safe-area）。レッスン中は下のタブを隠し、フッターを親指の位置に"),
        ("正誤", "アイコン＋文字＋色の3つ。フッター全体を success / destructive の 10% で塗る。200ms で下からフェード。aria-live で読み上げ"),
        ("BottomNav", "5つ（ホーム・学ぶ・復習・場面・調べる）。アイコン＋文字が必ず。光るタブは primary＋太字＋アイコンの後ろに accent の丸薬（60×32）。高さ 72px・字 11.5px・アイコン 22px。1024px 以上はサイドバー"),
        ("進み具合", "上に太い進捗バー（12px・primary）。進み具合の棒はすべて強調色"),
        ("音声ボタン", "タイ語のすぐ横に1つ。lucide の Volume2。押す所 44px。差し色は使わない"),
        ("アイコン", "lucide-react。線の太さ 1.75（光るタブだけ 2.25）。絵文字は使わない"),
        ("差し色", "spot は連続日数の炎など「ここだけ」の図形だけ。字には使わない"),
    ],
    "do": [
        "タイ文字を主役に（いちばん大きく）",
        "1画面1つの主ボタンを下端に",
        "色相は1つ（青緑）、強調色1つ、差し色1つ",
        "正誤はアイコン＋文字＋色",
        "暗いモードは反転でなく、暗い所用に調整した対で",
    ],
    "dont": [
        "絵文字をアイコンにする（lucide を使う）",
        "影（シート・ダイアログ以外）・グラデーション・飾りのアニメーション・3D 回転",
        "真っ白・真っ黒・灰色の地",
        "差し色を字に使う・色だけで意味を伝える",
        "クレイモーフィズム（UI UX Pro Max の推奨 1 位。不採用）",
        "スワイプで評価する（誤操作を防ぐ）",
    ],
    "pairs": [
        ("color-foreground", "color-background", "body", "本文 on 地"),
        ("color-foreground", "color-card", "body", "本文 on カード"),
        ("color-foreground", "color-accent", "body", "本文 on 薄い塗り"),
        ("color-muted-foreground", "color-background", "body", "補足 on 地"),
        ("color-muted-foreground", "color-card", "body", "補足 on カード"),
        ("color-muted-foreground", "color-muted", "body", "補足 on muted"),
        ("color-muted-foreground", "color-accent", "body", "補足 on 薄い塗り"),
        ("color-primary", "color-background", "body", "強調の字 on 地"),
        ("color-primary", "color-card", "body", "強調の字 on カード"),
        ("color-primary", "color-accent", "body", "強調の字 on 薄い塗り"),
        ("color-primary-foreground", "color-primary", "body", "主ボタンの字"),
        ("color-accent-foreground", "color-accent", "body", "薄い塗りの字"),
        ("color-success", "color-accent", "body", "正解 on 薄い塗り"),
        ("color-warning", "color-accent", "body", "期限切れ on 薄い塗り"),
        ("color-destructive", "color-accent", "body", "不正解 on 薄い塗り"),
        ("color-spot", "color-card", "ui", "差し色（図形）on カード"),
        ("color-primary", "color-background", "ui", "フォーカスの輪 on 地"),
        ("tone-mid", "color-card", "body", "声調 平声 on カード"),
        ("tone-low", "color-card", "body", "声調 低声 on カード"),
        ("tone-falling", "color-card", "body", "声調 下声 on カード"),
        ("tone-high", "color-card", "body", "声調 高声 on カード"),
        ("tone-rising", "color-card", "body", "声調 上声 on カード"),
        ("color-border", "color-card", "decor", "カードの枠"),
    ],
    "open": [
        "押した反応（scale 0.97・120ms）はタイスタの資料に無い。案",
        "シートの長さ（250ms）は「画面の切り替え 200〜250ms」に合わせて補った",
    ],
    "preview": {
        "bg": "color-background", "surface": "color-card", "text": "color-foreground", "ink": "color-foreground",
        "muted": "color-muted-foreground", "primary": "color-primary", "on_primary": "color-primary-foreground",
        "fill": "color-muted", "danger": "color-destructive", "toast_bg": "color-card", "toast_fg": "color-foreground",
        "focus": "color-primary", "line": "color-border",
        "tab_bg": "color-card", "tab_active_bg": "color-accent", "tab_active_fg": "color-primary", "tab_fg": "color-muted-foreground",
        "disabled_bg": "color-muted", "disabled_fg": "color-muted-foreground",
        "segment": ["単語", "文", "文法"],
        "tabs": ["ホーム", "学ぶ", "復習", "場面", "調べる"],
        "toast": "保存しました", "toast_action": "",
        "button": "始める", "button2": "もう一度",
        "card_label": "今日のプラン ・ 1 / 3 済み", "card_title": "สวัสดี",
        "card_meta": "sà-wàt-dii ・ こんにちは",
        "nav_style": "fixed", "press_scale": True, "toast_border": True, "card_border": True, "thai_title": True,
    },
}

# custom の中身（足りない所を埋める既定）
CUSTOM_DEFAULT_COLORS = [
    ("bg", "#FAFAFA", "画面の地"), ("surface", "#FFFFFF", "カード"), ("text", "#18181B", "本文"),
    ("muted", "#52525B", "補足"), ("primary", "#18181B", "主ボタン・強調"), ("on-primary", "#FFFFFF", "主ボタンの字"),
    ("accent", "#2563EB", "リンク・選んだ印"), ("fill", "#F4F4F5", "切り替えの溝・へこんだ面"),
    ("border", "#E4E4E7", "枠線"), ("danger", "#B91C1C", "壊す操作・失敗"), ("focus", "#2563EB", "フォーカスの輪"),
]

# ---------------------------------------------------------------------------
# UI UX Pro Max（隣のスキル ../ui-ux-pro-max の中身）
# ---------------------------------------------------------------------------
BLOCKLIST = {
    "om": ["aurora", "gradient", "parallax", "confetti", "bounce", "neon", "glass", "phosphor", "heroicons", "lucide",
           "testimonial", "social proof", "morph", "infinite", "loop", "ivory", "cream", "gsap"],
    "kr": ["gradient", "glow", "shadow", "neon", "confetti", "celebrat", "bounce", "glass", "chip", "pill", "gsap", "parallax"],
    "ts": ["emoji", "gradient", "shadow", "claymorphism", "3d", "flip", "confetti", "parallax", "gsap"],
    "custom": [],
}


def load_vendor():
    if not os.path.isdir(VENDOR_SCRIPTS):
        return None, None
    if VENDOR_SCRIPTS not in sys.path:
        sys.path.insert(0, VENDOR_SCRIPTS)
    try:
        import core  # noqa
        import design_system as uupm_ds  # noqa  (vendor の同じ名前のファイル)
        return core, uupm_ds
    except Exception as exc:  # 写しが壊れていても、この道具は止めない
        print("（UI UX Pro Max の写しを読めませんでした: %s）" % exc, file=sys.stderr)
        return None, None


def vendor_refs(brief, app):
    core, _ = load_vendor()
    if core is None or not brief:
        return [], "ui-ux-pro-max が見つからないので、参考は付けませんでした。"
    block = BLOCKLIST.get(app, [])
    out = []
    try:
        ux = core.search(brief, "ux", 6).get("results", [])
        stack = core.search_stack(brief, "nextjs", 3).get("results", [])
    except Exception as exc:
        return [], "UI UX Pro Max の検索で失敗: %s" % exc
    for row in ux:
        text = " ".join(str(v) for v in row.values()).lower()
        if any(b in text for b in block):
            continue
        out.append(("UX", row.get("Issue", ""), row.get("Do", ""), row.get("Don't", ""), row.get("Severity", "")))
    for row in stack:
        text = " ".join(str(v) for v in row.values()).lower()
        if any(b in text for b in block):
            continue
        out.append(("Next.js", row.get("Guideline", ""), row.get("Do", ""), row.get("Don't", ""), row.get("Severity", "")))
    return out[:6], ""


def build_custom(brief):
    """custom: JSON ファイルか、文（UI UX Pro Max で案を出す）から、プリセットの形を作る。"""
    data = {}
    query = ""
    if brief and os.path.isfile(brief):
        with open(brief, encoding="utf-8") as f:
            data = json.load(f)
        query = data.get("query", "")
    else:
        query = brief or ""
    name = data.get("name") or "新しいアプリ"
    colors = {k: (v, role, "補った") for k, v, role in CUSTOM_DEFAULT_COLORS}
    fonts_heading = fonts_body = "system-ui, sans-serif"
    notes, style_name, anti = [], "", ""
    if query:
        _, uupm = load_vendor()
        if uupm is None:
            notes.append("ui-ux-pro-max が見つからないので、色と書体は既定のままです。")
        else:
            res = uupm.generate_design_system(query, name, output_format="markdown")["design_system"]
            c = res.get("colors", {})
            mapping = {"bg": "background", "surface": "card", "text": "foreground", "muted": "muted_foreground",
                       "primary": "primary", "on-primary": "on_primary", "accent": "accent", "fill": "muted",
                       "border": "border", "danger": "destructive", "focus": "ring"}
            for ours, theirs in mapping.items():
                if c.get(theirs):
                    colors[ours] = (c[theirs].upper(), colors[ours][1], "UI UX Pro Max の案")
            t = res.get("typography", {})
            if t.get("heading"):
                fonts_heading = '"%s", system-ui, sans-serif' % t["heading"]
            if t.get("body"):
                fonts_body = '"%s", system-ui, sans-serif' % t["body"]
            st = res.get("style", {})
            style_name = st.get("name", "")
            anti = res.get("anti_patterns", "")
            notes.append("UI UX Pro Max の案: 分野「%s」・スタイル「%s」・書体「%s / %s」。効果: %s" % (
                res.get("category", ""), style_name, t.get("heading", ""), t.get("body", ""), st.get("effects", "")))
            notes.append("UI UX Pro Max の書体は Google Fonts。preview.html は外から読まないので、手元にない書体はふつうの書体で表示される。")
    for k, v in (data.get("colors") or {}).items():
        role = colors[k][1] if k in colors else "（JSON で足した色）"
        colors[k] = (v, role, "JSON")
    fonts = data.get("fonts") or {}
    fonts_heading = fonts.get("heading", fonts_heading)
    fonts_body = fonts.get("body", fonts_body)
    radius = data.get("radius") or {}
    preset = {
        "id": "custom", "name": name, "lang": "ja",
        "summary": data.get("summary") or ("「%s」から作った案。" % query if query else "既定の値から作った案。"),
        "sources": (["JSON: " + os.path.basename(brief)] if data else []) + (["UI UX Pro Max（vendor の写し）: \"%s\"" % query] if query else []),
        "modes": [{"id": "light", "label": "明るい", "selector": ":root",
                   "colors": [(k, v[0], v[1], v[2]) for k, v in colors.items()]}],
        "gradients": [],
        "fonts": [("heading", fonts_heading, "見出し", "案"), ("body", fonts_body, "本文", "案")],
        "type": [
            ("display", 36, 1.1, 800, "-0.02em", "大きな数字・主役", "補った"),
            ("title", 28, 1.25, 700, "-0.01em", "画面の題", "補った"),
            ("card-title", 18, 1.4, 700, "0em", "カードの題", "補った"),
            ("body", 16, 1.6, 400, "0em", "本文", "補った"),
            ("label", 13, 1.4, 600, "0em", "小見出し", "補った"),
            ("meta", 12, 1.4, 400, "0em", "補足", "補った"),
        ],
        "spacing": [(n, v, "", "補った") for n, v in [("1", "4px"), ("2", "8px"), ("3", "12px"), ("4", "16px"), ("6", "24px"), ("8", "32px"), ("12", "48px")]]
                   + [("tap", "44px", "押す所の最小", "補った")],
        "radius": [("card", "%spx" % radius.get("card", 16), "カード", "補った"),
                   ("button", "%spx" % radius.get("button", 12), "ボタン", "補った"),
                   ("full", "9999px", "丸・丸薬形", "補った")],
        "shadow": [("card", "0 1px 2px rgba(0,0,0,0.05), 0 4px 12px rgba(0,0,0,0.06)", "カード", "補った")],
        "motion": {"status": "knowledge.md §3 の数字そのまま（案）。", "reduce": "位置の動きを消してフェードを残す",
                   "reduce_css": {"press-scale": "1", "screen": "200ms", "sheet": "200ms"}},
        "components": [("主ボタン", "1画面に1つ。押すと scale(0.97)・120ms"), ("トースト", "4000ms・「元に戻す」をつける")],
        "do": list(data.get("do") or []) + ["決まりはお客様と相談して決める（これは案）"],
        "dont": list(data.get("dont") or []) + ([("UI UX Pro Max の「避けること」: " + anti)] if anti else []),
        "pairs": [
            ("text", "bg", "body", "本文 on 地"), ("text", "surface", "body", "本文 on カード"),
            ("muted", "surface", "body", "補足 on カード"), ("muted", "bg", "body", "補足 on 地"),
            ("on-primary", "primary", "body", "主ボタンの字"), ("accent", "surface", "body", "リンク on カード"),
            ("danger", "surface", "body", "失敗の字 on カード"), ("muted", "fill", "body", "切り替えの字 on 溝"),
            ("focus", "bg", "ui", "フォーカスの輪 on 地"), ("border", "surface", "decor", "枠線"),
        ],
        "open": notes + ["custom は案。アプリの決まりができたら PRESETS に足す"],
        "preview": {
            "bg": "bg", "surface": "surface", "text": "text", "ink": "text", "muted": "muted", "primary": "primary",
            "on_primary": "on-primary", "fill": "fill", "danger": "danger", "toast_bg": "text", "toast_fg": "surface",
            "focus": "focus", "line": "border", "tab_bg": "surface", "tab_active_bg": "fill", "tab_active_fg": "text",
            "tab_fg": "muted", "disabled_bg": "fill", "disabled_fg": "muted",
            "segment": ["ひとつ", "ふたつ", "みっつ"], "tabs": ["ホーム", "さがす", "つくる", "おしらせ", "せってい"],
            "toast": "保存しました", "toast_action": "元に戻す", "button": "はじめる", "button2": "あとで",
            "card_label": "見本のカード", "card_title": name, "card_meta": "M ・ 3時間前",
            "nav_style": "float", "press_scale": True, "card_border": True,
        },
        "heading_font": fonts_heading,
    }
    return preset


# ---------------------------------------------------------------------------
# 組み立て
# ---------------------------------------------------------------------------
def color_var(name):
    """色の CSS 変数の名前。タイスタは --color-background のように、もとの名前のまま。"""
    if name.startswith("color-"):
        return "--" + name
    return "--color-" + name


def resolve_mode_colors(preset, mode_id):
    base = {c[0]: c[1] for c in preset["modes"][0]["colors"]}
    for m in preset["modes"]:
        if m["id"] == mode_id:
            for c in m["colors"]:
                base[c[0]] = c[1]
    return base


def motion_table(preset):
    """(名前, 長さ or 値, 曲線, 使う場面, 元, 使う?) の表と、使わないものの理由。"""
    mot = preset["motion"]
    over = mot.get("override", {})
    drop = mot.get("drop", {})
    rows = []
    for name, dur, ease, use, src in MOTION_BASE:
        if name in drop:
            rows.append((name, "—", "—", use, drop[name], False))
            continue
        if name in over:
            dur, ease, use, src = over[name]
        rows.append((name, dur, ease, use, src, True))
    for name, dur, ease, use, src in mot.get("extra", []):
        rows.append((name, dur, ease, use, src, True))
    springs = []
    for name, d, b, use in SPRINGS:
        key = "spring-" + name
        lin, settle, k, c = spring_curve(d, b)
        if key in drop:
            springs.append((name, d, b, use, lin, settle, k, c, False, drop[key]))
        else:
            springs.append((name, d, b, use, lin, settle, k, c, True, ""))
    return rows, springs


def ease_table(preset):
    eases = dict((k, v) for k, v in EASE.items())
    for k, v in preset["motion"].get("extra_ease", {}).items():
        eases[k] = v
    return eases


def build_tokens_css(preset):
    p = preset
    L = []
    L.append("/* %s — デザインのトークン（kobadesign scripts/design_system.py が作った。%s の決まりから） */" % (p["name"], MADE_ON))
    L.append("/* 出どころ: %s */" % " / ".join(SRC[k] + "=" + k for k in ("決定", "いまの値", "見本", "補った", "案")))
    for mi, m in enumerate(p["modes"]):
        L.append("")
        L.append("/* 色: %s */" % m["label"])
        L.append("%s {" % m["selector"])
        for name, value, role, src in m["colors"]:
            L.append("  %s: %s;%s" % (color_var(name), value, ("  /* %s（%s） */" % (role, src)) if role else ""))
        if mi == 0:
            for name, value, role, src in p.get("gradients", []):
                L.append("  --gradient-%s: %s;  /* %s（%s） */" % (name, value, role, src))
            L.append("")
            for name, value, role, src in p["fonts"]:
                L.append("  --font-%s: %s;" % (name, value))
            for name, px, lh, w, ls, use, src in p["type"]:
                L.append("  --text-%s: %s; --text-%s--line-height: %s; --text-%s--font-weight: %d; --text-%s--letter-spacing: %s;  /* %s */"
                         % (name, rem(px), name, fmt_num(lh), name, w, name, ls, use))
            L.append("")
            for name, value, use, src in p["spacing"]:
                L.append("  --space-%s: %s;%s" % (name, value, ("  /* %s */" % use) if use else ""))
            for name, value, use, src in p["radius"]:
                L.append("  --radius-%s: %s;  /* %s */" % (name, value, use))
            for name, value, use, src in p["shadow"]:
                L.append("  --shadow-%s: %s;  /* %s */" % (name, value, use))
            L.append("")
            L.append("  /* 動き（knowledge.md §3 の数字。%s） */" % p["motion"]["status"])
            for k, (val, use, src) in ease_table(p).items():
                L.append("  --ease-%s: %s;  /* %s */" % (k, val, use))
            rows, springs = motion_table(p)
            for name, dur, ease, use, src, on in rows:
                if on:
                    L.append("  --motion-%s: %s;  /* %s。曲線 --ease-%s */" % (name, dur, use, ease))
            L.append("  --motion-press-scale: %s;" % (p["motion"].get("press_scale", "0.97")))
            for name, d, b, use, lin, settle, k, c, on, why in springs:
                if on:
                    L.append("  --spring-%s: %s;  /* %s。Apple duration %s・bounce %s（stiffness %s・damping %s）。CSS では %dms で使う */"
                             % (name, lin, use, d, b, k, c, settle))
                    L.append("  --spring-%s-duration: %dms;" % (name, settle))
        L.append("}")
    reduce = p["motion"].get("reduce_css", {})
    if reduce:
        L.append("")
        L.append("/* 動きを減らす設定: %s */" % p["motion"]["reduce"])
        L.append("@media (prefers-reduced-motion: reduce) {")
        L.append("  :root {")
        for k, v in reduce.items():
            L.append("    --motion-%s: %s;" % (k, v))
        L.append("  }")
        L.append("}")
    return "\n".join(L) + "\n"


def rem(px):
    return ("%.4f" % (px / 16)).rstrip("0").rstrip(".") + "rem"


def fmt_num(n):
    return ("%.2f" % n).rstrip("0").rstrip(".")


def build_theme_css(preset):
    p = preset
    L = []
    L.append("/* %s — Tailwind CSS v4 の @theme（kobadesign scripts/design_system.py が作った。%s） */" % (p["name"], MADE_ON))
    L.append("/* 使い方: globals.css の @import \"tailwindcss\"; の下に、この @theme を貼る（すでにある名前は上書きになる）。 */")
    L.append("/* 例: bg-%s text-%s rounded-%s shadow-%s ease-enter duration-(--motion-fast) */" % (
        tw_color_name(p["preview"]["bg"]), tw_color_name(p["preview"]["text"]), p["radius"][0][0], p["shadow"][0][0]))
    L.append("@theme {")
    for name, value, role, src in p["modes"][0]["colors"]:
        L.append("  %s: %s;" % (color_var(name), value))
    for name, value, role, src in p["fonts"]:
        L.append("  --font-%s: %s;" % (name, value))
    for name, px, lh, w, ls, use, src in p["type"]:
        L.append("  --text-%s: %s;" % (name, rem(px)))
        L.append("  --text-%s--line-height: %s;" % (name, fmt_num(lh)))
        L.append("  --text-%s--font-weight: %d;" % (name, w))
        if ls not in ("0em", "0"):
            L.append("  --text-%s--letter-spacing: %s;" % (name, ls))
    for name, value, use, src in p["spacing"]:
        if not name.isdigit():
            L.append("  --spacing-%s: %s;" % (name, value))
    for name, value, use, src in p["radius"]:
        L.append("  --radius-%s: %s;" % (name, value))
    for name, value, use, src in p["shadow"]:
        L.append("  --shadow-%s: %s;" % (name, value))
    for k, (val, use, src) in ease_table(p).items():
        L.append("  --ease-%s: %s;" % (k, val))
    L.append("}")
    if len(p["modes"]) > 1:
        for m in p["modes"][1:]:
            L.append("")
            L.append("/* %s（クラスで切り替える） */" % m["label"])
            L.append("%s {" % m["selector"])
            for name, value, role, src in m["colors"]:
                L.append("  %s: %s;" % (color_var(name), value))
            L.append("}")
    L.append("")
    L.append("/* 長さ（ms）は Tailwind の名前の決まりが無いので、tokens.css の --motion-* を duration-(--motion-fast) のように使う。 */")
    return "\n".join(L) + "\n"


def tw_color_name(name):
    return name[len("color-"):] if name.startswith("color-") else name


def contrast_rows(preset):
    rows = []
    mode_ids = [m["id"] for m in preset["modes"]]
    for fg, bg, kind, label in preset["pairs"]:
        targets = mode_ids
        if preset["id"] == "kr":
            targets = ["terminal"] if label.startswith("[Terminal]") else ["light"]
        for mid in targets:
            cols = resolve_mode_colors(preset, mid)
            if fg not in cols:
                continue
            if "@" in bg:
                top, under = bg.split("@")
                if top not in cols or under not in cols:
                    continue
                bgv = composite(cols[top], cols[under])
            else:
                if bg not in cols:
                    continue
                bgv = cols[bg]
                if parse_color(bgv)[3] < 1:
                    bgv = composite(bgv, cols[preset["preview"]["bg"]])
            fgv = cols[fg]
            if parse_color(fgv)[3] < 1:
                fgv = composite(fgv, bgv)
            ratio = contrast(fgv, bgv)
            if kind in NEED:
                ok = ratio >= NEED[kind]
                judge = "OK" if ok else "NG"
            else:
                ok, judge = True, "—"
            mlabel = next(m["label"] for m in preset["modes"] if m["id"] == mid)
            rows.append({"mode": mlabel, "fg": fg, "bg": bg, "fgv": fgv, "bgv": bgv, "kind": kind,
                         "label": label.replace("[Terminal] ", ""), "ratio": ratio, "judge": judge})
    return rows


def contrast_md(preset, rows):
    L = ["| 見た目 | 組み合わせ | 字・図形 | 地 | 比 | 基準 | 判定 |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        mark = {"OK": "OK", "NG": "**NG**", "—": "—"}[r["judge"]]
        L.append("| %s | %s | `%s` %s | `%s` %s | %.2f:1 | %s | %s |" % (
            r["mode"], r["label"], r["fg"], r["fgv"], r["bg"], r["bgv"], r["ratio"], KIND_JA[r["kind"]], mark))
    ng = [r for r in rows if r["judge"] == "NG"]
    L.append("")
    L.append("- 基準: 本文は 4.5:1 以上、大きな文字（24px 以上か 19px 以上の太字）と部品・図形は 3:1 以上（WCAG 2.x）。")
    L.append("- 透ける色は、下の色と重ねた色で測った。押せない状態は基準の対象外。飾り（文字ラベルが横にあるアイコンなど）は参考。")
    L.append("- NG: %d 件%s" % (len(ng), ("（" + "、".join("%s %.2f:1" % (r["label"], r["ratio"]) for r in ng) + "）") if ng else ""))
    return "\n".join(L)


def build_md(preset, rows, refs, ref_note, brief):
    p = preset
    L = []
    L.append("# %s のデザインシステム" % p["name"])
    L.append("")
    L.append("> kobadesign の `scripts/design_system.py --app %s` が作った（%s の決まりから）。決めるのはお客様。値を変えるときは、先にプロジェクトの決まりを直す。" % (p["id"], MADE_ON))
    L.append("")
    L.append(p["summary"])
    L.append("")
    L.append("- もとにした資料:")
    for s in p["sources"]:
        L.append("  - " + s)
    L.append("- 出どころの印: " + "、".join("**%s** = %s" % (k, v) for k, v in SRC.items()))
    L.append("")
    L.append("## 0. ファイル")
    L.append("- `tokens.css` … CSS の変数（`:root`）。どの書き方でも使える")
    L.append("- `theme.css` … Tailwind CSS v4 の `@theme`。`globals.css` に貼ると `bg-…` `rounded-…` などで使える")
    L.append("- `preview.html` … 見本（色・文字・ボタン・カード・切り替え・下タブ・トースト・コントラスト）。外の書体やサイトは読まない")
    L.append("- `contrast.md` … 下の 9 章と同じ表")
    L.append("")
    L.append("## 1. 色（役割つき）")
    for m in p["modes"]:
        L.append("")
        L.append("### %s（`%s`）" % (m["label"], m["selector"]))
        L.append("| 名前 | 値 | 役割 | 出どころ |")
        L.append("|---|---|---|---|")
        for name, value, role, src in m["colors"]:
            L.append("| `%s` | `%s` | %s | %s |" % (color_var(name), value, role or "（上と同じ役割）", src))
    if p.get("gradients"):
        L.append("")
        L.append("### グラデーション")
        for name, value, role, src in p["gradients"]:
            L.append("- `--gradient-%s`: `%s` — %s（%s）" % (name, value, role, src))
    L.append("")
    L.append("## 2. 文字")
    L.append("")
    L.append("| 書体の変数 | 中身 | 使い方 | 出どころ |")
    L.append("|---|---|---|---|")
    for name, value, use, src in p["fonts"]:
        L.append("| `--font-%s` | `%s` | %s | %s |" % (name, value.replace("|", "/"), use, src))
    L.append("")
    L.append("| 名前 | 大きさ | 行間 | 太さ | 字間 | 使う所 | 出どころ |")
    L.append("|---|---|---|---|---|---|---|")
    for name, px, lh, w, ls, use, src in p["type"]:
        L.append("| `text-%s` | %spx（%s） | %s | %d | %s | %s | %s |" % (name, fmt_num(px), rem(px), fmt_num(lh), w, ls, use, src))
    L.append("")
    L.append("## 3. 余白")
    L.append("| 名前 | 値 | 使う所 | 出どころ |")
    L.append("|---|---|---|---|")
    for name, value, use, src in p["spacing"]:
        L.append("| `--space-%s` | %s | %s | %s |" % (name, value, use, src))
    L.append("")
    L.append("## 4. 角丸")
    L.append("| 名前 | 値 | 使う所 | 出どころ |")
    L.append("|---|---|---|---|")
    for name, value, use, src in p["radius"]:
        L.append("| `--radius-%s` | %s | %s | %s |" % (name, value, use, src))
    L.append("")
    L.append("## 5. 影")
    L.append("| 名前 | 値 | 使う所 | 出どころ |")
    L.append("|---|---|---|---|")
    for name, value, use, src in p["shadow"]:
        L.append("| `--shadow-%s` | `%s` | %s | %s |" % (name, value, use, src))
    L.append("")
    L.append("## 6. 動き（長さ・曲線）")
    L.append("")
    L.append(p["motion"]["status"])
    L.append("")
    L.append("| 名前 | 長さ | 曲線 | 使う場面 | 元にした数値 |")
    L.append("|---|---|---|---|---|")
    rows_m, springs = motion_table(p)
    eases = ease_table(p)
    for name, dur, ease, use, src, on in rows_m:
        if on:
            L.append("| `--motion-%s` | %s | `--ease-%s` `%s` | %s | %s |" % (name, dur, ease, eases[ease][0], use, src))
        else:
            L.append("| ~~`--motion-%s`~~ | 使わない | — | %s | %s |" % (name, use, src))
    for name, d, b, use, lin, settle, k, c, on, why in springs:
        if on:
            L.append("| `--spring-%s` | %dms（CSS の linear()） | Apple duration %s・bounce %s（Motion の visualDuration %s・stiffness %s・damping %s） | %s | knowledge §3 の値を計算 |"
                     % (name, settle, d, b, fmt_num(d / 1.2), k, c, use))
        else:
            L.append("| ~~`--spring-%s`~~ | 使わない | — | %s | %s |" % (name, use, why))
    L.append("")
    L.append("曲線:")
    for k, (val, use, src) in eases.items():
        L.append("- `--ease-%s` = `%s` — %s（%s）" % (k, val, use, src))
    L.append("- 押した反応の大きさ `--motion-press-scale` = %s" % p["motion"].get("press_scale", "0.97"))
    L.append("- 動きを減らす設定（prefers-reduced-motion）: " + p["motion"]["reduce"])
    L.append("")
    L.append("動きの決まり（knowledge.md §3）:")
    for r in MOTION_RULES:
        L.append("- " + r)
    L.append("")
    L.append("## 7. 部品の決まり")
    for name, rule in p["components"]:
        L.append("- **%s**: %s" % (name, rule))
    L.append("")
    L.append("## 8. する・しない（決まりから）")
    L.append("")
    L.append("する:")
    for d in p["do"]:
        L.append("- " + d)
    L.append("")
    L.append("しない:")
    for d in p["dont"]:
        L.append("- " + d)
    L.append("")
    L.append("## 9. コントラスト（WCAG）")
    L.append("")
    L.append(contrast_md(p, rows))
    L.append("")
    L.append("## 10. まだ決まっていない・確かめること（❓）")
    for o in p.get("open", []):
        L.append("- " + o)
    if brief and p["id"] != "custom":
        L.append("")
        L.append("## 11. 参考: UI UX Pro Max の UX ルール（「%s」で検索。❓ まだ当てはめていない）" % brief)
        L.append("")
        L.append("決まりとぶつかる言葉（%s）を含む結果は外した。" % "・".join(BLOCKLIST.get(p["id"], [])) if BLOCKLIST.get(p["id"]) else "")
        if ref_note:
            L.append(ref_note)
        if refs:
            L.append("")
            L.append("| 分野 | 項目 | する | しない | 大事さ |")
            L.append("|---|---|---|---|---|")
            for src, item, do, dont, sev in refs:
                L.append("| %s | %s | %s | %s | %s |" % (src, item, do.replace("|", "/"), dont.replace("|", "/"), sev))
        elif not ref_note:
            L.append("当てはまる結果はありませんでした。")
    L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------------------
# 見本の HTML
# ---------------------------------------------------------------------------
def icon_svg(i, preset, active):
    """下タブのアイコン。OM は自分たちで描いた色つきの形。KR・TS は線の形（このファイルで描いた）。"""
    if preset["id"] == "om":
        cols = resolve_mode_colors(preset, "light")
        c = [cols["icon-home"], cols["icon-memories"], cols["icon-talk"], cols["icon-calendar"], cols["icon-map"]][i]
        shapes = [
            '<path d="M4 11.5 12 4l8 7.5V20a1 1 0 0 1-1 1h-4.5v-5.5h-5V21H5a1 1 0 0 1-1-1z" fill="%s"/>' % c,
            '<rect x="3.5" y="5" width="17" height="14" rx="3.5" fill="%s"/><circle cx="9" cy="10" r="1.8" fill="#fff"/><path d="m6 17 4-4 3 3 2-2 3.5 3z" fill="#fff" opacity=".9"/>' % c,
            '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v8a2.5 2.5 0 0 1-2.5 2.5H11l-4.5 3.5V17h0A2.5 2.5 0 0 1 4 14.5z" fill="%s"/><circle cx="9" cy="10.5" r="1.1" fill="#fff"/><circle cx="12" cy="10.5" r="1.1" fill="#fff"/><circle cx="15" cy="10.5" r="1.1" fill="#fff"/>' % c,
            '<rect x="3.5" y="5" width="17" height="15.5" rx="3" fill="%s"/><rect x="3.5" y="5" width="17" height="4.5" rx="2" fill="#fff" opacity=".35"/><rect x="7" y="3" width="2" height="4" rx="1" fill="%s"/><rect x="15" y="3" width="2" height="4" rx="1" fill="%s"/>' % (c, c, c),
            '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z" fill="%s"/><circle cx="12" cy="10" r="2.4" fill="#fff"/>' % c,
        ]
        return '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">%s</svg>' % shapes[i]
    sw = "2.25" if (active and preset["id"] == "ts") else "1.75"
    shapes = [
        '<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4z"/>',
        '<path d="M5 4h10l4 4v12H5z"/><path d="M9 12h6M9 16h6"/>',
        '<path d="M4 12a8 8 0 1 0 2.3-5.6"/><path d="M4 4v4h4"/>',
        '<path d="M4 7h16M4 12h16M4 17h10"/>',
        '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>',
    ]
    return ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="%s" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, shapes[i]))


def css_safe(text):
    """<style> の中に入れる文字。HTML の実体参照は CSS では戻らないので、危ない文字だけ外す。"""
    return re.sub(r"[<>{};]", "", text)


def build_preview(preset, rows):
    p = preset
    pv = p["preview"]
    cols = resolve_mode_colors(p, p["modes"][0]["id"])
    C = lambda role: cols[pv[role]]
    esc = html.escape
    font = p["fonts"][0][1]
    if p["id"] == "custom":
        font = p["fonts"][1][1]
    head_font = p.get("heading_font", font)
    thai_font = next((f[1] for f in p["fonts"] if f[0] == "thai"), font)
    # var() を含む書体は見本では使えないので外す
    clean = lambda f: ", ".join(x.strip() for x in f.split(",") if "var(" not in x)
    font, head_font, thai_font = clean(font), clean(head_font), clean(thai_font)
    radius = {r[0]: r[1] for r in p["radius"]}
    shadow = {s[0]: s[1] for s in p["shadow"]}
    rcard = radius.get("card", radius.get("lg", "16px"))
    rbtn = radius.get("button", radius.get("md", radius.get("sm", "12px")))
    rseg = radius.get("segment", radius.get("selector", radius.get("full", "9999px")))
    shcard = shadow.get("card", "none")
    shfloat = shadow.get("float", shadow.get("sheet", "none"))
    shfab = shadow.get("fab", shfloat)
    press_scale = "0.97" if pv.get("press_scale") else "1"
    mrows, springs = motion_table(p)
    mdur = {r[0]: r[1] for r in mrows if r[5]}
    press_ms = mdur.get("press", "120ms")
    ease_enter = ease_table(p)["enter"][0]
    card_border = "1px solid %s" % C("line") if pv.get("card_border") or p["id"] == "kr" else "none"
    toast_border = "1px solid %s" % C("line") if pv.get("toast_border") else "none"
    toast_radius = "9999px" if p["id"] == "om" else rbtn

    # 色の見本
    sw = []
    for name, value, role, src in p["modes"][0]["colors"]:
        bgv = value if parse_color(value)[3] == 1 else composite(value, C("bg"))
        ratio = contrast(C("text"), bgv)
        sw.append('<div class="sw"><div class="chip" style="background:%s"></div><div class="swt"><b>%s</b><code>%s</code><span>%s</span><small>%s</small></div></div>'
                  % (esc(value), esc(color_var(name)), esc(value), esc(role), esc(src)))
    for m in p["modes"][1:]:
        sw.append('<div class="swhead">%s（%s）</div>' % (esc(m["label"]), esc(m["selector"])))
        for name, value, role, src in m["colors"]:
            sw.append('<div class="sw"><div class="chip" style="background:%s"></div><div class="swt"><b>%s</b><code>%s</code><small>%s</small></div></div>'
                      % (esc(value), esc(color_var(name)), esc(value), esc(src)))
    for name, value, role, src in p.get("gradients", []):
        sw.append('<div class="sw wide"><div class="chip" style="background:%s"></div><div class="swt"><b>--gradient-%s</b><span>%s</span><small>%s</small></div></div>'
                  % (esc(value), esc(name), esc(role), esc(src)))

    # 文字
    ty = []
    for name, px, lh, w, ls, use, src in p["type"]:
        sample = "สวัสดี ครับ" if name in ("headword", "thai-card") else ("1,395" if name in ("display", "hero", "metric", "stat", "stat-lg") else "ふたりの思い出 Aa 123" if p["id"] == "om" else "見本の文字 Aa 123")
        fam = thai_font if name in ("headword", "thai-card") else (head_font if px >= 17 else font)
        ty.append('<div class="ty"><div class="tyl"><b>text-%s</b><span>%spx / %s / %d</span><small>%s</small></div><div style="font-family:%s;font-size:%spx;line-height:%s;font-weight:%d;letter-spacing:%s;color:%s">%s</div></div>'
                  % (esc(name), fmt_num(px), fmt_num(lh), w, esc(use), esc(fam), fmt_num(px), fmt_num(lh), w, esc(ls), C("ink"), esc(sample)))

    # 下タブ
    tabs = []
    for i, label in enumerate(pv["tabs"]):
        active = i == 0
        badge = '<i class="badge">2</i>' if (p["id"] == "om" and i == 2) else ""
        tabs.append('<div class="tab%s">%s%s<span>%s</span></div>' % (" on" if active else "", icon_svg(i, p, active), badge, esc(label)))
    nav_style = pv.get("nav_style", "float")

    # 余白・角丸・影
    sp = "".join('<div class="spc"><div style="width:%s;height:%s;background:%s"></div><span>%s<br>%s</span></div>'
                 % (v, v, C("primary"), esc(n), esc(v)) for n, v, u, s in p["spacing"] if re.fullmatch(r"\d+px", v) and int(v[:-2]) <= 64)
    rd = "".join('<div class="rad"><div style="border-radius:%s;background:%s;border:1px solid %s"></div><span>%s<br>%s</span></div>'
                 % (v, C("surface"), C("line"), esc(n), esc(v)) for n, v, u, s in p["radius"])
    sh = "".join('<div class="shd"><div style="box-shadow:%s;background:%s;border-radius:%s;%s"></div><span>%s</span></div>'
                 % (v if v != "none" else "none", C("surface"), rcard, "border:1px solid %s" % C("line") if v == "none" else "", esc(n)) for n, v, u, s in p["shadow"])

    # 動き
    mv = []
    unused = []
    eases = ease_table(p)
    for name, dur, ease, use, src, on in mrows:
        if on:
            mv.append("<tr><td><code>--motion-%s</code></td><td>%s</td><td><code>%s</code></td><td>%s</td></tr>"
                      % (esc(name), esc(dur), esc(eases[ease][0]), esc(use)))
        else:
            unused.append("%s（%s）" % (use, src))
    for name, d, b, use, lin, settle, k, c, on, why in springs:
        if on:
            mv.append("<tr><td><code>--spring-%s</code></td><td>%dms</td><td>Apple duration %s・bounce %s</td><td>%s</td></tr>"
                      % (esc(name), settle, d, b, esc(use)))
        else:
            unused.append("%s（%s）" % (use, why))
    unused_html = ("<p class=\"note\">使わない動き: %s</p>" % esc("／".join(unused))) if unused else ""

    # コントラスト
    ct = []
    for r in rows:
        cls = {"OK": "ok", "NG": "ng", "—": "na"}[r["judge"]]
        ct.append('<tr><td>%s</td><td><span class="pair" style="color:%s;background:%s">あア Aa 12</span></td><td>%s</td><td><code>%s</code> / <code>%s</code></td><td class="num">%.2f</td><td>%s</td><td class="%s">%s</td></tr>'
                  % (esc(r["mode"]), r["fgv"], r["bgv"], esc(r["label"]), esc(r["fg"]), esc(r["bg"]), r["ratio"], esc(KIND_JA[r["kind"]]), cls, r["judge"]))
    ng_count = sum(1 for r in rows if r["judge"] == "NG")

    seg = "".join('<button class="seg-i%s" type="button">%s</button>' % (" on" if i == 0 else "", esc(s)) for i, s in enumerate(pv["segment"]))
    om_top = C("bg")
    if p.get("gradients"):
        om_top = p["gradients"][0][1]
    title_font_style = 'font-family:%s;' % esc(thai_font) if pv.get("thai_title") else ""
    card_title_size = "40px" if pv.get("thai_title") else ("30px" if p["id"] == "kr" else "19px")
    card_title_weight = "400" if pv.get("thai_title") else ("600" if p["id"] == "kr" else "700")
    toast_action = ('<b>%s</b>' % esc(pv["toast_action"])) if pv.get("toast_action") else ""
    glass = cols.get("surface-glass", C("surface"))
    fab = '<div class="fab" aria-label="追加">＋</div>' if p["id"] in ("om", "custom") else ""
    nav_note = {"float": "浮いたカプセルの下タブ", "fixed": "下に固定の BottomNav（72px）", "flat": "参考: KR のウェブは下タブを使わない（サイドバー）。平らな帯で形だけ"}[nav_style]
    kr_rows = ""
    if p["id"] == "kr":
        kr_rows = ('<div class="krrows"><div><span>今日</span><b style="color:%s">+$84.10</b></div><div><span>勝率</span><b>58.0%%</b></div>'
                   '<div><span>PF</span><b>1.42</b></div><div><span>最大 DD</span><b style="color:%s">−$312.00</b></div></div>' % (cols["profit"], cols["loss"]))

    page = TEMPLATE
    repl = {
        "@@TITLE@@": esc("%s — デザインシステムの見本" % p["name"]),
        "@@NAME@@": esc(p["name"]), "@@SUMMARY@@": esc(p["summary"]), "@@DATE@@": MADE_ON, "@@APP@@": p["id"],
        "@@FONT@@": css_safe(font), "@@HFONT@@": css_safe(head_font),
        "@@BG@@": C("bg"), "@@SURFACE@@": C("surface"), "@@TEXT@@": C("text"), "@@INK@@": C("ink"), "@@MUTED@@": C("muted"),
        "@@PRIMARY@@": C("primary"), "@@ONPRIMARY@@": C("on_primary"), "@@FILL@@": C("fill"), "@@DANGER@@": C("danger"),
        "@@TOASTBG@@": C("toast_bg"), "@@TOASTFG@@": C("toast_fg"), "@@FOCUS@@": C("focus"), "@@LINE@@": C("line"),
        "@@TABBG@@": C("tab_bg"), "@@TABONBG@@": C("tab_active_bg"), "@@TABONFG@@": C("tab_active_fg"), "@@TABFG@@": C("tab_fg"),
        "@@DISBG@@": C("disabled_bg"), "@@DISFG@@": C("disabled_fg"),
        "@@RCARD@@": rcard, "@@RBTN@@": rbtn, "@@RSEG@@": rseg, "@@SHCARD@@": shcard, "@@SHFLOAT@@": shfloat, "@@SHFAB@@": shfab,
        "@@CARDBORDER@@": card_border, "@@TOASTBORDER@@": toast_border, "@@TOASTRADIUS@@": toast_radius,
        "@@PRESSSCALE@@": press_scale, "@@PRESSMS@@": press_ms, "@@EASEENTER@@": ease_enter,
        "@@BADGE@@": cols.get("badge", C("danger")), "@@GLASS@@": glass, "@@TOP@@": om_top,
        "@@SWATCHES@@": "\n".join(sw), "@@TYPE@@": "\n".join(ty), "@@TABS@@": "".join(tabs), "@@NAVSTYLE@@": nav_style,
        "@@NAVNOTE@@": esc(nav_note), "@@SPACING@@": sp, "@@RADIUS@@": rd, "@@SHADOW@@": sh, "@@MOTION@@": "\n".join(mv),
        "@@MOTIONSTATUS@@": esc(p["motion"]["status"]), "@@UNUSED@@": unused_html, "@@REDUCE@@": esc(p["motion"]["reduce"]),
        "@@CONTRAST@@": "\n".join(ct), "@@NG@@": str(ng_count), "@@SEG@@": seg,
        "@@BTN@@": esc(pv["button"]), "@@BTN2@@": esc(pv["button2"]), "@@CARDLABEL@@": esc(pv["card_label"]),
        "@@CARDTITLE@@": esc(pv["card_title"]), "@@CARDMETA@@": esc(pv["card_meta"]), "@@TITLESTYLE@@": title_font_style,
        "@@CTSIZE@@": card_title_size, "@@CTWEIGHT@@": card_title_weight,
        "@@TOAST@@": esc(pv["toast"]), "@@TOASTACTION@@": toast_action, "@@FAB@@": fab, "@@KRROWS@@": kr_rows,
        "@@SCREENTITLE@@": esc({"om": "ホーム", "kr": "ホーム", "ts": "ホーム"}.get(p["id"], p["name"])),
        "@@PHOTO@@": '<div class="photo">写真（見本）</div>' if p["id"] in ("om", "custom") else "",
        "@@PRESSMIX@@": "92%" if p["id"] == "kr" else "86%",
        "@@AVATAR@@": '<span class="avatar">M</span>' if p["id"] == "om" else "",
        "@@DAYCARD@@": ('<div class="card glass"><span class="muted-s">一緒に過ごして</span> <b class="big">1,395</b> <span class="muted-s">日</span></div>' if p["id"] == "om" else ""),
    }
    for k, v in repl.items():
        page = page.replace(k, v)
    return page


TEMPLATE = r"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@</title>
<style>
:root{--bg:@@BG@@;--surface:@@SURFACE@@;--text:@@TEXT@@;--ink:@@INK@@;--muted:@@MUTED@@;--primary:@@PRIMARY@@;--on-primary:@@ONPRIMARY@@;--fill:@@FILL@@;--danger:@@DANGER@@;--line:@@LINE@@;--focus:@@FOCUS@@}
*{box-sizing:border-box}
body{margin:0;background:#F3F3F1;color:#222;font-family:@@FONT@@;font-size:14px;line-height:1.6}
.wrap{max-width:1160px;margin:0 auto;padding:32px 20px 64px}
h1{font-family:@@HFONT@@;font-size:28px;margin:0 0 4px;font-weight:800}
h2{font-size:18px;margin:40px 0 12px;font-weight:800;border-bottom:1px solid #DDD;padding-bottom:6px}
.lead{color:#555;margin:0 0 4px;max-width:900px}
small,.note{color:#666}
code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.sw{display:flex;gap:10px;background:#fff;border:1px solid #E3E3E3;border-radius:10px;padding:8px;align-items:flex-start}
.sw.wide{grid-column:span 2}
.swhead{grid-column:1/-1;font-weight:800;margin-top:10px}
.chip{width:48px;height:48px;border-radius:8px;border:1px solid rgba(0,0,0,.1);flex:none}
.swt{display:flex;flex-direction:column;min-width:0;font-size:12px;line-height:1.4}
.swt b{font-size:12px;word-break:break-all}.swt span{color:#444}.swt small{color:#888}
.ty{display:grid;grid-template-columns:230px 1fr;gap:16px;align-items:center;background:#fff;border:1px solid #E3E3E3;border-radius:10px;padding:10px 14px;margin-bottom:6px}
.tyl{display:flex;flex-direction:column;font-size:12px;line-height:1.4}.tyl span{color:#444}.tyl small{color:#888}
.row{display:grid;grid-template-columns:1fr 430px;gap:28px;align-items:start}
.panel{background:var(--bg);border:1px solid #E3E3E3;border-radius:14px;padding:20px;color:var(--text)}
.panel h3{font-size:13px;margin:18px 0 8px;color:#555}.panel h3:first-child{margin-top:0}
.btns{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.btn{font:inherit;font-weight:700;font-size:15px;min-height:46px;padding:0 22px;border-radius:@@RBTN@@;border:0;background:var(--primary);color:var(--on-primary);cursor:pointer;transition:transform @@PRESSMS@@ @@EASEENTER@@,background-color @@PRESSMS@@ @@EASEENTER@@}
.btn:active,.btn.pressed{transform:scale(@@PRESSSCALE@@);background:color-mix(in srgb,var(--primary) @@PRESSMIX@@,#fff)}
.btn:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.btn[disabled]{background:@@DISBG@@;color:@@DISFG@@;cursor:not-allowed;transform:none}
.btn.sec{background:var(--surface);color:var(--ink);box-shadow:inset 0 0 0 1px var(--line)}
.cap{display:block;font-size:11px;color:#777;margin-top:4px;text-align:center}
.card{background:var(--surface);border-radius:@@RCARD@@;box-shadow:@@SHCARD@@;border:@@CARDBORDER@@;padding:20px;margin-bottom:12px}
.card.glass{background:@@GLASS@@}
.lab{font-size:13px;font-weight:700;color:var(--muted);margin:0 0 6px}
.ctitle{font-size:@@CTSIZE@@;font-weight:@@CTWEIGHT@@;color:var(--ink);margin:0 0 6px;line-height:1.35;@@TITLESTYLE@@}
.meta{font-size:12px;color:var(--muted);margin:0 0 14px}
.seg{display:flex;background:var(--fill);border-radius:@@RSEG@@;padding:3px;gap:2px}
.seg-i{flex:1;font:inherit;font-size:14px;border:0;background:transparent;color:var(--muted);min-height:44px;border-radius:@@RSEG@@;cursor:pointer}
.seg-i.on{background:var(--surface);color:var(--ink);font-weight:700;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.toast{display:flex;align-items:center;justify-content:space-between;gap:16px;background:@@TOASTBG@@;color:@@TOASTFG@@;border:@@TOASTBORDER@@;border-radius:@@TOASTRADIUS@@;padding:12px 20px;font-size:14px;max-width:380px}
.toast b{font-weight:700;text-decoration:underline;text-underline-offset:3px}
.phone{width:390px;height:780px;border-radius:44px;border:10px solid #1D1D1F;background:var(--bg);position:relative;overflow:hidden;color:var(--text)}
.top{position:absolute;inset:0 0 auto 0;height:360px;background:@@TOP@@}
.scr{position:relative;padding:54px 16px 120px}
.hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px}
.hdr h4{font-family:@@HFONT@@;font-size:30px;font-weight:900;margin:0;color:var(--ink)}
.avatar{width:36px;height:36px;border-radius:50%;background:var(--ink);color:var(--on-primary);display:grid;place-items:center;font-weight:700;font-size:15px}
.muted-s{color:var(--muted);font-size:13px;font-weight:700}.big{font-size:40px;font-weight:900;color:var(--ink);letter-spacing:-.01em;line-height:1}
.photo{height:170px;border-radius:@@RCARD@@;background:linear-gradient(#DCE3E6,#E9E4DB);margin-bottom:12px;display:grid;place-items:center;color:#7A7A7A;font-size:12px}
.krrows{display:grid;grid-template-columns:1fr 1fr;gap:8px 16px;margin:0 0 14px}
.krrows div{display:flex;justify-content:space-between;border-bottom:1px solid var(--line);padding:4px 0;font-variant-numeric:tabular-nums}
.krrows span{color:var(--muted);font-size:12px}.krrows b{font-weight:600;color:var(--ink)}
.nav{position:absolute;display:flex;justify-content:space-around;align-items:center;background:@@TABBG@@}
.nav.float{left:12px;right:12px;bottom:20px;height:64px;border-radius:9999px;box-shadow:@@SHFLOAT@@;padding:0 6px}
.nav.fixed{left:0;right:0;bottom:0;height:72px;border-top:1px solid var(--line);padding-bottom:6px}
.nav.flat{left:0;right:0;bottom:0;height:60px;border-top:1px solid var(--line)}
.tab{position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;font-size:11px;font-weight:700;color:@@TABFG@@;padding:6px 10px;border-radius:9999px;min-width:60px}
.tab.on{background:@@TABONBG@@;color:@@TABONFG@@}
.nav.fixed .tab{font-weight:500;font-size:11.5px;background:none}
.nav.fixed .tab.on{font-weight:700}
.nav.fixed .tab.on svg{background:@@TABONBG@@;border-radius:9999px;width:60px;height:32px;padding:5px 19px}
.nav.flat .tab.on{background:none;box-shadow:inset 0 2px 0 @@TABONFG@@;border-radius:0}
.badge{position:absolute;top:2px;right:14px;background:@@BADGE@@;color:#fff;font-style:normal;font-size:10px;font-weight:700;min-width:16px;height:16px;border-radius:8px;display:grid;place-items:center;padding:0 4px}
.fab{position:absolute;right:16px;bottom:96px;width:56px;height:56px;border-radius:50%;background:var(--ink);color:var(--on-primary);display:grid;place-items:center;font-size:28px;font-weight:300;box-shadow:@@SHFAB@@}
.navnote{font-size:12px;color:#666;margin-top:8px}
.spc,.rad,.shd{display:inline-flex;flex-direction:column;align-items:center;gap:6px;margin:0 14px 12px 0;font-size:11px;color:#555;text-align:center;vertical-align:bottom}
.rad div{width:72px;height:56px}.shd div{width:120px;height:64px;margin:6px}
table{border-collapse:collapse;width:100%;background:#fff;font-size:12.5px}
th,td{border-bottom:1px solid #E6E6E6;padding:7px 8px;text-align:left;vertical-align:middle}
th{background:#FAFAFA;font-weight:700}
tr.off td{color:#999;text-decoration:line-through}
td.num{font-variant-numeric:tabular-nums;font-weight:700}
td.ok{color:#0A7A3E;font-weight:800}td.ng{color:#fff;background:#C62828;font-weight:800;text-align:center}td.na{color:#888}
.pair{display:inline-block;padding:4px 8px;border-radius:6px;border:1px solid rgba(0,0,0,.08);font-weight:700}
@media (prefers-reduced-motion: reduce){.btn{transition:none}.btn:active{transform:none}}
</style>
</head>
<body data-app="@@APP@@">
<div class="wrap">
<h1>@@NAME@@ — デザインシステムの見本</h1>
<p class="lead">@@SUMMARY@@</p>
<p class="note">kobadesign scripts/design_system.py が作った（@@DATE@@ の決まりから）。外の書体やサイトは読まないので、手元にない書体はふつうの書体で出る。</p>

<h2>1. 色</h2>
<div class="grid">
@@SWATCHES@@
</div>

<h2>2. 文字</h2>
@@TYPE@@

<h2>3. 部品</h2>
<div class="row">
<div class="panel">
<h3>ボタン（ふつう・押したとき・押せないとき・もう一つ）</h3>
<div class="btns">
<div><button class="btn" type="button">@@BTN@@</button><span class="cap">ふつう</span></div>
<div><button class="btn pressed" type="button">@@BTN@@</button><span class="cap">押したとき</span></div>
<div><button class="btn" type="button" disabled>@@BTN@@</button><span class="cap">押せないとき</span></div>
<div><button class="btn sec" type="button">@@BTN2@@</button><span class="cap">もう一つの操作</span></div>
</div>
<h3>カード</h3>
<div class="card">
<p class="lab">@@CARDLABEL@@</p>
<p class="ctitle">@@CARDTITLE@@</p>
<p class="meta">@@CARDMETA@@</p>
@@KRROWS@@
<button class="btn" type="button">@@BTN@@</button>
</div>
<h3>切り替え（セグメント）</h3>
<div class="seg" role="tablist">@@SEG@@</div>
<h3>トースト</h3>
<div class="toast" role="status"><span>@@TOAST@@</span>@@TOASTACTION@@</div>
</div>
<div>
<div class="phone">
<div class="top"></div>
<div class="scr">
<div class="hdr"><h4>@@SCREENTITLE@@</h4>@@AVATAR@@</div>
@@DAYCARD@@
@@PHOTO@@
<div class="card">
<p class="lab">@@CARDLABEL@@</p>
<p class="ctitle">@@CARDTITLE@@</p>
<p class="meta">@@CARDMETA@@</p>
@@KRROWS@@
<button class="btn" type="button">@@BTN@@</button>
</div>
</div>
@@FAB@@
<nav class="nav @@NAVSTYLE@@">@@TABS@@</nav>
</div>
<p class="navnote">@@NAVNOTE@@</p>
</div>
</div>

<h2>4. 余白・角丸・影</h2>
<div>@@SPACING@@</div>
<div>@@RADIUS@@</div>
<div>@@SHADOW@@</div>

<h2>5. 動き</h2>
<p class="note">@@MOTIONSTATUS@@ 動きを減らす設定: @@REDUCE@@</p>
<table><thead><tr><th>名前</th><th>長さ</th><th>曲線</th><th>使う場面</th></tr></thead><tbody>
@@MOTION@@
</tbody></table>
@@UNUSED@@

<h2>6. コントラスト（WCAG。NG @@NG@@ 件）</h2>
<table><thead><tr><th>見た目</th><th>見本</th><th>組み合わせ</th><th>字 / 地</th><th>比</th><th>基準</th><th>判定</th></tr></thead><tbody>
@@CONTRAST@@
</tbody></table>
</div>
</body>
</html>
"""

# ---------------------------------------------------------------------------
# OM の見張り: ご決定とぶつかる値を書き出さない
# ---------------------------------------------------------------------------
OM_FORBIDDEN = [
    (r"ivory", "アイボリー（地は白 #FDFBF8 に固定）"),
    (r"#f7f2ea", "アイボリーの値"),
    (r"#efe7da|#f5f1eb", "クリームの値"),
    (r"\binfinite\b", "ずっと動く飾り（派手な動き）"),
    (r"aurora", "Aurora UI（ご決定とぶつかる）"),
    (r"spring-lively", "弾む動き"),
    (r"fonts\.googleapis|fonts\.gstatic", "外の書体（見本は手元だけ）"),
    (r"lucide|phosphor|heroicons", "アイコン集（OM は自分たちで描く）"),
    (r"backdrop-filter", "ぼかし（使うかは未決定）"),
]


def om_guard(texts):
    problems = []
    for fname, text in texts.items():
        low = text.lower()
        for pat, why in OM_FORBIDDEN:
            if re.search(pat, low):
                problems.append("%s に「%s」: %s" % (fname, pat, why))
    return problems


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="kobadesign のデザインシステムを作る（tokens.css・theme.css・DESIGN_SYSTEM.md・preview.html・contrast.md）")
    ap.add_argument("--app", required=True, choices=["om", "kr", "ts", "custom"], help="om=OUR MEMORY / kr=KR EDGE / ts=タイスタ / custom=新しいアプリ")
    ap.add_argument("--brief", default="", help="custom: JSON ファイルの道のり、または文。om/kr/ts: この画面で何をしたいか（参考の UX ルールを足す）")
    ap.add_argument("--out", default="", help="書き出すフォルダ（既定: ./kobadesign-<app>）")
    args = ap.parse_args()

    out = os.path.abspath(args.out or os.path.join(os.getcwd(), "kobadesign-%s" % args.app))
    if os.path.commonpath([out, SKILL_DIR]) == SKILL_DIR:
        print("スキルのフォルダの中には書き出しません: %s\n--out でほかの場所を指定してください。" % out, file=sys.stderr)
        return 2

    if args.app == "custom":
        preset = build_custom(args.brief)
    else:
        preset = PRESETS[args.app]

    refs, ref_note = ([], "")
    if args.brief and args.app != "custom":
        refs, ref_note = vendor_refs(args.brief, args.app)

    rows = contrast_rows(preset)
    files = {
        "tokens.css": build_tokens_css(preset),
        "theme.css": build_theme_css(preset),
        "DESIGN_SYSTEM.md": build_md(preset, rows, refs, ref_note, args.brief),
        "preview.html": build_preview(preset, rows),
        "contrast.md": "# %s のコントラスト（WCAG）\n\n%s\n" % (preset["name"], contrast_md(preset, rows)),
    }
    if args.app == "om":
        problems = om_guard({k: v for k, v in files.items() if k in ("tokens.css", "theme.css", "preview.html")})
        if problems:
            print("OM のご決定とぶつかる値が出そうになったので、書き出しを止めました:", file=sys.stderr)
            for pr in problems:
                print("  - " + pr, file=sys.stderr)
            return 3

    os.makedirs(out, exist_ok=True)
    for name, text in files.items():
        tmp = os.path.join(out, "." + name + ".tmp")
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(tmp, os.path.join(out, name))

    ng = [r for r in rows if r["judge"] == "NG"]
    print("%s のデザインシステムを書き出しました: %s" % (preset["name"], out))
    for name in files:
        print("  - %s（%d バイト）" % (name, len(files[name].encode("utf-8"))))
    print("コントラスト: %d 組を測り、NG %d 組" % (len(rows), len(ng)))
    for r in ng:
        print("  NG %s %s: %.2f:1（%s）" % (r["mode"], r["label"], r["ratio"], KIND_JA[r["kind"]]))
    if args.brief and args.app != "custom":
        print("参考の UX ルール: %d 件%s" % (len(refs), ("（" + ref_note + "）") if ref_note else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
