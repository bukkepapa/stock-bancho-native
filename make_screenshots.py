# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1920
BG    = "#F1F5F9"
GREEN = "#1B5E20"
GREEN2= "#2E7D32"
WHITE = "#FFFFFF"
BLACK = "#1A1A1A"
GRAY  = "#64748B"
LGRAY = "#E2E8F0"
ALERT = "#FFEBEE"
ALRT2 = "#C62828"
WARN  = "#FFF8E1"
WARN2 = "#F57F17"
OK    = "#E8F5E9"
OK2   = "#2E7D32"
BLUE  = "#2563EB"

ASSETS = r"C:\Users\PC_User\Documents\Claude\Projects\stock-bancho-native\assets"

# フォント読み込み
font_paths = [
    "C:/Windows/Fonts/meiryo.ttc",
    "C:/Windows/Fonts/msgothic.ttc",
    "C:/Windows/Fonts/YuGothM.ttc",
]
fonts = {}
def get_font(size):
    if size not in fonts:
        for fp in font_paths:
            if os.path.exists(fp):
                try:
                    fonts[size] = ImageFont.truetype(fp, size)
                    return fonts[size]
                except: pass
        fonts[size] = ImageFont.load_default()
    return fonts[size]

def shadow_rect(draw, xy, radius=16, fill=WHITE, shadow_color="#00000018"):
    x1,y1,x2,y2 = xy
    # 影
    draw.rounded_rectangle([x1+4, y1+4, x2+4, y2+4], radius=radius, fill="#00000015")
    draw.rounded_rectangle(xy, radius=radius, fill=fill)

def centered_text(draw, text, y, font, color=BLACK, w=W):
    bb = draw.textbbox((0,0), text, font=font)
    tw = bb[2]-bb[0]
    draw.text(((w-tw)//2, y), text, font=font, fill=color)

def status_badge(draw, x, y, status):
    colors = {"OK": (OK2,"#D1FAE5"), "WARNING": (WARN2,"#FEF3C7"), "ALERT": (ALRT2,"#FEE2E2")}
    texts  = {"OK":"🟢 余裕あり", "WARNING":"🟡 要注意", "ALERT":"🔴 補充必要"}
    tc, bc = colors[status]
    t = texts[status]
    f = get_font(28)
    bb = draw.textbbox((0,0), t, font=f)
    tw = bb[2]-bb[0]
    draw.rounded_rectangle([x, y, x+tw+24, y+40], radius=20, fill=bc)
    draw.text((x+12, y+6), t, font=f, fill=tc)

# ════════════════════════════════════════════════════════
#  スクリーンショット①  ホーム画面
# ════════════════════════════════════════════════════════
def make_home():
    img = Image.new("RGB", (W,H), BG)
    d   = ImageDraw.Draw(img)

    # ステータスバー
    d.rectangle([0,0,W,80], fill=GREEN)
    d.text((48,24), "9:41", font=get_font(32), fill=WHITE)

    # ヘッダー
    d.rectangle([0,80,W,200], fill=GREEN)
    d.text((48,100), "🏪 ストック番長", font=get_font(48), fill=WHITE)
    # 次の買い物バッジ
    d.rounded_rectangle([48,156,460,192], radius=18, fill="#A5D6A7")
    d.text((64,160), "次：木曜（3日後）", font=get_font(28), fill=GREEN)

    # アラートバナー
    d.rounded_rectangle([32,212,W-32,272], radius=14, fill=ALERT)
    d.text((52,226), "⚠️ 切れそう：卵", font=get_font(30), fill=ALRT2)

    # 在庫カード①（卵 ALERT）
    y = 292
    shadow_rect(d, [32, y, W-32, y+180], fill=ALERT)
    d.rounded_rectangle([32, y, 44, y+180], radius=0, fill=ALRT2)  # 左ボーダー
    d.text((64, y+20), "🥚", font=get_font(52), fill=BLACK)
    d.text((136, y+28), "卵", font=get_font(38), fill=BLACK)
    status_badge(d, 600, y+28, "ALERT")
    d.text((64, y+100), "3 個", font=get_font(56), fill=BLACK)
    d.text((580, y+110), "あと 0.8 日分", font=get_font(30), fill=GRAY)

    # 在庫カード②（チーズ WARNING）
    y = 492
    shadow_rect(d, [32, y, W-32, y+180], fill=WARN)
    d.rounded_rectangle([32, y, 44, y+180], radius=0, fill=WARN2)
    d.text((64, y+20), "🧀", font=get_font(52), fill=BLACK)
    d.text((136, y+28), "プロセスチーズ", font=get_font(38), fill=BLACK)
    status_badge(d, 560, y+28, "WARNING")
    d.text((64, y+100), "6 個", font=get_font(56), fill=BLACK)
    d.text((560, y+110), "あと 2.0 日分", font=get_font(30), fill=GRAY)

    # 在庫カード③（コーヒー OK）
    y = 692
    shadow_rect(d, [32, y, W-32, y+180], fill=OK)
    d.rounded_rectangle([32, y, 44, y+180], radius=0, fill=OK2)
    d.text((64, y+20), "☕", font=get_font(52), fill=BLACK)
    d.text((136, y+28), "アイスコーヒー", font=get_font(38), fill=BLACK)
    status_badge(d, 560, y+28, "OK")
    d.text((64, y+100), "8 本", font=get_font(56), fill=BLACK)
    d.text((560, y+110), "あと 24.0 日分", font=get_font(30), fill=GRAY)

    # 最終更新
    centered_text(d, "最終更新：05/02 19:30", 892, get_font(28), GRAY)

    # 在庫を更新するボタン
    d.rounded_rectangle([80, 940, W-80, 1020], radius=20, fill=GREEN)
    centered_text(d, "📝 在庫を更新する", 956, get_font(36), WHITE)

    # キャッチコピー装飾
    shadow_rect(d, [60, 1080, W-60, 1340], radius=24, fill=WHITE)
    centered_text(d, "食材が切れる前に", 1110, get_font(44), GREEN)
    centered_text(d, "アプリが教えてくれる！", 1170, get_font(44), GREEN)
    lines = ["品目を自由に追加・編集",
             "次の買い物日まで在庫を自動計算",
             "毎日設定時刻に通知でリマインド",
             "購入履歴を記録して節約に活かす"]
    ty = 1240
    for l in lines:
        d.text((120, ty), "✓  " + l, font=get_font(30), fill=GRAY)
        ty += 48

    # 価格バッジ
    d.rounded_rectangle([W//2-80, 1380, W//2+80, 1440], radius=30, fill="#F9A825")
    centered_text(d, "¥250", 1392, get_font(40), WHITE)
    centered_text(d, "買い切り・広告なし", 1460, get_font(28), GRAY)

    # ボトムナビ
    d.rectangle([0, H-120, W, H], fill=WHITE)
    d.line([0, H-120, W, H-120], fill=LGRAY, width=1)
    nav_items = [("🏠","ホーム",GREEN), ("📝","更新",GRAY), ("📋","履歴",GRAY), ("⚙️","設定",GRAY)]
    nx = W//4
    for i,(icon,label,col) in enumerate(nav_items):
        cx2 = i*nx + nx//2
        d.text((cx2-24, H-108), icon, font=get_font(36), fill=col)
        bb = d.textbbox((0,0), label, font=get_font(22))
        d.text((cx2-(bb[2]-bb[0])//2, H-64), label, font=get_font(22), fill=col)

    img.save(os.path.join(ASSETS, "screenshot_01_home.png"), "PNG")
    print("screenshot_01_home.png done")

# ════════════════════════════════════════════════════════
#  スクリーンショット②  在庫更新画面
# ════════════════════════════════════════════════════════
def make_update():
    img = Image.new("RGB", (W,H), BG)
    d   = ImageDraw.Draw(img)

    # ステータスバー
    d.rectangle([0,0,W,80], fill=GREEN)
    d.text((48,24), "9:41", font=get_font(32), fill=WHITE)

    # ヘッダー
    d.rectangle([0,80,W,188], fill=GREEN)
    d.text((48,108), "在庫を更新", font=get_font(48), fill=WHITE)

    # 品目カード 卵
    def item_card(y, emoji, name, count, unit, days, col, step=1):
        shadow_rect(d, [32, y, W-32, y+300], fill=WHITE)
        d.text((64, y+24), f"{emoji} {name}", font=get_font(40), fill=BLACK)
        d.text((700, y+30), f"あと {days} 日分", font=get_font(30), fill=col)
        # 現在の在庫ラベル
        d.text((64, y+88), "現在の在庫", font=get_font(28), fill=GRAY)
        # カウンター
        d.rounded_rectangle([64, y+124, 140, y+196], radius=12, fill="#E8F5E9")
        centered_text(d, "−", y+136, get_font(44), GREEN, 204)
        d.text((64+76+16, y+128), str(count), font=get_font(56), fill=BLACK)
        d.text((64+76+16+80, y+148), unit, font=get_font(28), fill=GRAY)
        d.rounded_rectangle([W-32-76-32, y+124, W-32-32, y+196], radius=12, fill="#E8F5E9")
        d.text((W-32-76-32+16, y+136), "＋", font=get_font(44), fill=GREEN)
        # 購入した数
        d.text((64, y+216), "今日購入した数", font=get_font(28), fill=GRAY)
        d.rounded_rectangle([64, y+248, 140, y+296], radius=12, fill="#E8F5E9")
        centered_text(d, "−", y+256, get_font(40), GREEN, 204)
        d.text((64+76+16, y+252), "0", font=get_font(44), fill=BLACK)
        d.text((64+76+16+48, y+264), unit, font=get_font(26), fill=GRAY)
        d.rounded_rectangle([W-32-76-32, y+248, W-32-32, y+296], radius=12, fill="#E8F5E9")
        d.text((W-32-76-32+16, y+256), "＋", font=get_font(40), fill=GREEN)

    item_card(204, "🥚", "卵",           3,  "個", "0.8", ALRT2)
    item_card(524, "🧀", "プロセスチーズ",6,  "個", "2.0", WARN2)
    item_card(844, "☕", "アイスコーヒー",8,  "本", "24.0",OK2)

    # メモ欄
    shadow_rect(d, [32, 1164, W-32, 1320], fill=WHITE)
    d.text((64, 1180), "📝 メモ（任意）", font=get_font(32), fill=BLACK)
    d.rounded_rectangle([64, 1224, W-64, 1304], radius=10, fill="#F8FAFC")
    d.text((84, 1240), "今日の気づきや買い物メモなど", font=get_font(28), fill="#94A3B8")

    # 保存ボタン
    d.rounded_rectangle([80, 1348, W-80, 1440], radius=20, fill=GREEN)
    centered_text(d, "💾 在庫を保存する", 1364, get_font(40), WHITE)

    # ボトムナビ
    d.rectangle([0, H-120, W, H], fill=WHITE)
    d.line([0, H-120, W, H-120], fill=LGRAY, width=1)
    nav_items = [("🏠","ホーム",GRAY), ("📝","更新",GREEN), ("📋","履歴",GRAY), ("⚙️","設定",GRAY)]
    nx = W//4
    for i,(icon,label,col) in enumerate(nav_items):
        cx2 = i*nx + nx//2
        d.text((cx2-24, H-108), icon, font=get_font(36), fill=col)
        bb = d.textbbox((0,0), label, font=get_font(22))
        d.text((cx2-(bb[2]-bb[0])//2, H-64), label, font=get_font(22), fill=col)

    img.save(os.path.join(ASSETS, "screenshot_02_update.png"), "PNG")
    print("screenshot_02_update.png done")

# ════════════════════════════════════════════════════════
#  スクリーンショット③  設定画面
# ════════════════════════════════════════════════════════
def make_settings():
    img = Image.new("RGB", (W,H), BG)
    d   = ImageDraw.Draw(img)

    # ステータスバー
    d.rectangle([0,0,W,80], fill=GREEN)
    d.text((48,24), "9:41", font=get_font(32), fill=WHITE)

    # ヘッダー
    d.rectangle([0,80,W,188], fill=GREEN)
    d.text((48,108), "⚙️ 設定", font=get_font(48), fill=WHITE)

    # 管理品目セクション
    shadow_rect(d, [32, 208, W-32, 620], fill=WHITE)
    d.text((64, 228), "管理品目", font=get_font(36), fill=GREEN)
    d.line([64, 276, W-64, 276], fill=LGRAY, width=1)

    items = [
        ("🥚", "卵",            "4個/日・10個/ケース"),
        ("🧀", "プロセスチーズ","3個/日・4個/スリーブ"),
        ("☕", "アイスコーヒー","0.3本/日・1本/本"),
        ("🥦", "ブロッコリー",  "0.5株/日・1株/株"),
    ]
    iy = 288
    for emoji, name, sub in items:
        d.text((64, iy), emoji, font=get_font(40), fill=BLACK)
        d.text((124, iy+2),  name, font=get_font(32), fill=BLACK)
        d.text((124, iy+42), sub,  font=get_font(24), fill=GRAY)
        # 編集・削除ボタン
        d.rounded_rectangle([W-32-88, iy+8, W-32-40, iy+54], radius=8, fill="#E8F5E9")
        d.text((W-32-82, iy+16), "✏", font=get_font(28), fill=GREEN2)
        d.rounded_rectangle([W-32-32, iy+8, W-32, iy+54], radius=8, fill=ALERT)
        d.text((W-32-28, iy+16), "🗑", font=get_font(28), fill=ALRT2)
        d.line([64, iy+72, W-64, iy+72], fill=LGRAY, width=1)
        iy += 76

    # 品目を追加ボタン
    d.rounded_rectangle([64, 556, W-64, 604], radius=12, fill="#E8F5E9")
    centered_text(d, "＋ 品目を追加する", 563, get_font(30), GREEN)

    # 買い物曜日セクション
    shadow_rect(d, [32, 640, W-32, 780], fill=WHITE)
    d.text((64, 660), "買い物曜日", font=get_font(36), fill=GREEN)
    days = ["日","月","火","水","木","金","土"]
    active = [1, 4]  # 月・木
    dx = 64
    dw = (W - 128 - 6*12) // 7
    for i, day in enumerate(days):
        col  = GREEN  if i in active else "#F1F5F9"
        tcol = WHITE  if i in active else GRAY
        d.rounded_rectangle([dx, 710, dx+dw, 760], radius=10, fill=col)
        bb = d.textbbox((0,0), day, font=get_font(28))
        d.text((dx+(dw-(bb[2]-bb[0]))//2, 720), day, font=get_font(28), fill=tcol)
        dx += dw + 12

    # 通知時刻セクション
    shadow_rect(d, [32, 800, W-32, 980], fill=WHITE)
    d.text((64, 820), "通知時刻", font=get_font(36), fill=GREEN)
    # ◀ 20:00 ▶
    d.rounded_rectangle([80, 868, 200, 936], radius=14, fill="#E8F5E9")
    centered_text(d, "◀", 878, get_font(44), GREEN, 280)
    centered_text(d, "20:00", 868, get_font(72), BLACK)
    d.rounded_rectangle([W-200, 868, W-80, 936], radius=14, fill="#E8F5E9")
    d.text((W-180, 878), "▶", font=get_font(44), fill=GREEN)
    centered_text(d, "30分刻みで設定できます", 948, get_font(26), GRAY)

    # 保存ボタン
    d.rounded_rectangle([80, 1012, W-80, 1100], radius=20, fill=GREEN)
    centered_text(d, "設定を保存する", 1028, get_font(40), WHITE)

    # 説明テキスト
    shadow_rect(d, [60, 1140, W-60, 1420], radius=24, fill=WHITE)
    centered_text(d, "品目は何でも登録できる！", 1168, get_font(40), GREEN)
    tips = [
        "野菜・肉・お菓子・日用品なんでもOK",
        "絵文字で見やすく管理",
        "1日の消費量から残り日数を自動計算",
        "在庫が少なくなったら通知でお知らせ",
    ]
    ty = 1240
    for tip in tips:
        d.text((100, ty), "✓  " + tip, font=get_font(30), fill=GRAY)
        ty += 48

    # ボトムナビ
    d.rectangle([0, H-120, W, H], fill=WHITE)
    d.line([0, H-120, W, H-120], fill=LGRAY, width=1)
    nav_items = [("🏠","ホーム",GRAY), ("📝","更新",GRAY), ("📋","履歴",GRAY), ("⚙️","設定",GREEN)]
    nx = W//4
    for i,(icon,label,col) in enumerate(nav_items):
        cx2 = i*nx + nx//2
        d.text((cx2-24, H-108), icon, font=get_font(36), fill=col)
        bb = d.textbbox((0,0), label, font=get_font(22))
        d.text((cx2-(bb[2]-bb[0])//2, H-64), label, font=get_font(22), fill=col)

    img.save(os.path.join(ASSETS, "screenshot_03_settings.png"), "PNG")
    print("screenshot_03_settings.png done")

# 実行
make_home()
make_update()
make_settings()
print("All done!")
