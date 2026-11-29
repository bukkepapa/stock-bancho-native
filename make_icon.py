# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

SIZE = 512

# ── キャンバス作成 ──────────────────────────────────────
img = Image.new("RGB", (SIZE, SIZE), "#1B5E20")
draw = ImageDraw.Draw(img)

# ── 背景グラデーション（上＝深緑 / 下＝やや明るい緑）──
for y in range(SIZE):
    t = y / SIZE
    r = int(0x1B + (0x2E - 0x1B) * t)
    g = int(0x5E + (0x7D - 0x5E) * t)
    b = int(0x20 + (0x32 - 0x20) * t)
    draw.line([(0, y), (SIZE, y)], fill=(r, g, b))

# ── 中央に白いカード ────────────────────────────────────
pad = 72
card = (pad, pad, SIZE - pad, SIZE - pad)
draw.rounded_rectangle(card, radius=52, fill="white")

# ── 棚の支柱（左右の縦棒）──────────────────────────────
sx1, sx2 = 116, SIZE - 116
draw.rounded_rectangle([sx1,      148, sx1 + 12, 368], radius=4, fill="#388E3C")
draw.rounded_rectangle([sx2 - 12, 148, sx2,      368], radius=4, fill="#388E3C")

# ── 棚板（横線 3 段）────────────────────────────────────
shelf_ys = [192, 268, 344]
for sy in shelf_ys:
    draw.rounded_rectangle([sx1, sy, sx2, sy + 11], radius=4, fill="#2E7D32")

# ── 各棚に商品ボックス ──────────────────────────────────
# (x1, y1, x2, y2, color)
boxes = [
    # 一番上の棚
    (122, 153, 186, 189, "#FF8F00"),
    (196, 153, 260, 189, "#F57F17"),
    (270, 153, 334, 189, "#FF8F00"),
    (344, 153, 384, 189, "#FFA000"),
    # 真ん中の棚
    (122, 229, 210, 265, "#1565C0"),
    (220, 229, 340, 265, "#0D47A1"),
    (350, 229, 384, 265, "#1976D2"),
    # 一番下の棚
    (122, 305, 194, 341, "#C62828"),
    (204, 305, 276, 341, "#B71C1C"),
    (286, 305, 384, 341, "#C62828"),
]
for bx1, by1, bx2, by2, col in boxes:
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=5, fill=col)
    # 明るいハイライト（左端の細いバー）
    hl = col
    draw.rounded_rectangle([bx1 + 3, by1 + 3, bx1 + 9, by2 - 3],
                            radius=2, fill=(255, 255, 255, 0))

# ── 「番長」テキスト ────────────────────────────────────
font_paths = [
    "C:/Windows/Fonts/meiryo.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
    "C:/Windows/Fonts/YuGothM.ttc",
    "C:/Windows/Fonts/yugothm.ttc",
]
font = None
for fp in font_paths:
    if os.path.exists(fp):
        try:
            font = ImageFont.truetype(fp, 46)
            break
        except Exception:
            pass
if font is None:
    font = ImageFont.load_default()

text = "ストック番長"
bbox = draw.textbbox((0, 0), text, font=font)
tw = bbox[2] - bbox[0]
tx = (SIZE - tw) // 2
draw.text((tx, 362), text, font=font, fill="#1B5E20")

# ── 保存 ────────────────────────────────────────────────
out = r"C:\Users\PC_User\Documents\Claude\Projects\stock-bancho-native\assets\icon_512.png"
img.save(out, "PNG", optimize=True)
size_kb = os.path.getsize(out) // 1024
print(f"Saved: {out}  ({size_kb} KB)")
