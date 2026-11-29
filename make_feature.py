# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 500

img = Image.new("RGB", (W, H), "#1B5E20")
draw = ImageDraw.Draw(img)

# ── 背景グラデーション ──────────────────────────────────
for y in range(H):
    t = y / H
    r = int(0x1B + (0x33 - 0x1B) * t)
    g = int(0x5E + (0x80 - 0x5E) * t)
    b = int(0x20 + (0x35 - 0x20) * t)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

# ── 右側に白いカード（棚のアイコン） ───────────────────
cx, cy = 680, 250          # カード中心
cw, ch = 340, 360          # カードサイズ
card = (cx - cw//2, cy - ch//2, cx + cw//2, cy + ch//2)
draw.rounded_rectangle(card, radius=36, fill="white")

# 棚の支柱
sx1 = cx - cw//2 + 28
sx2 = cx + cw//2 - 28
draw.rounded_rectangle([sx1,      cy - 140, sx1 + 14, cy + 148], radius=5, fill="#2E7D32")
draw.rounded_rectangle([sx2 - 14, cy - 140, sx2,      cy + 148], radius=5, fill="#2E7D32")

# 棚板 3 段
shelf_ys = [cy - 60, cy + 30, cy + 120]
for sy in shelf_ys:
    draw.rounded_rectangle([sx1, sy, sx2, sy + 13], radius=5, fill="#2E7D32")

# 各棚の商品ボックス
shelf_boxes = [
    # 上段
    [(sx1+4,  cy-95,  sx1+58, cy-65,  "#FF8F00"),
     (sx1+68, cy-95,  sx1+122,cy-65,  "#F57F17"),
     (sx1+132,cy-95,  sx2-4,  cy-65,  "#FF8F00")],
    # 中段
    [(sx1+4,  cy-5,   sx1+88, cy+25,  "#1565C0"),
     (sx1+98, cy-5,   sx2-4,  cy+25,  "#0D47A1")],
    # 下段
    [(sx1+4,  cy+85,  sx1+72, cy+115, "#C62828"),
     (sx1+82, cy+85,  sx1+154,cy+115, "#B71C1C"),
     (sx1+164,cy+85,  sx2-4,  cy+115, "#C62828")],
]
for row in shelf_boxes:
    for bx1, by1, bx2, by2, col in row:
        draw.rounded_rectangle([bx1, by1, bx2, by2], radius=5, fill=col)

# ── 左側テキストエリア ──────────────────────────────────
font_paths = [
    "C:/Windows/Fonts/meiryo.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
    "C:/Windows/Fonts/YuGothM.ttc",
]
font_xl = font_lg = font_md = font_sm = None
for fp in font_paths:
    if os.path.exists(fp):
        try:
            font_xl = ImageFont.truetype(fp, 78)
            font_lg = ImageFont.truetype(fp, 34)
            font_md = ImageFont.truetype(fp, 26)
            font_sm = ImageFont.truetype(fp, 20)
            break
        except Exception:
            pass
if font_xl is None:
    font_xl = font_lg = font_md = font_sm = ImageFont.load_default()

# アプリ名
title = "ストック番長"
draw.text((60, 100), title, font=font_xl, fill="white")

# キャッチコピー
catch = "食材在庫をスマートに管理"
draw.text((64, 205), catch, font=font_lg, fill="#A5D6A7")

# 特徴リスト
features = [
    "品目を自由に追加・カスタマイズ",
    "次の買い物日まで在庫チェック",
    "切れそうな食材を毎日通知",
]
ty = 265
for f in features:
    draw.text((68, ty), "・" + f, font=font_md, fill="#C8E6C9")
    ty += 36

# 価格バッジ
badge_x, badge_y = 64, 400
draw.rounded_rectangle([badge_x, badge_y, badge_x + 120, badge_y + 44], radius=22, fill="#F9A825")
draw.text((badge_x + 16, badge_y + 8), "¥250", font=font_lg, fill="white")

# ── 保存 ────────────────────────────────────────────────
out = r"C:\Users\PC_User\Documents\Claude\Projects\stock-bancho-native\assets\feature_graphic.png"
img.save(out, "PNG", optimize=True)
print(f"Saved: {out}  ({os.path.getsize(out)//1024} KB)")
