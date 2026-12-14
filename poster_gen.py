from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

OUT = "/Users/mimi/WorkBuddy/2026-10-10-18-50-47/outputs"
FONT = "/System/Library/Fonts/STHeiti Medium.ttc"

W, H = 1080, 1920
BG   = (251, 247, 240)   # FBF7F0
GOLD = (184, 149, 42)    # B8952A
RED  = (139, 26, 26)     # 8B1A1A
WHITE= (255, 255, 255)
DARK = (90, 70, 30)

def font(sz, idx=0):
    return ImageFont.truetype(FONT, sz, index=idx)

canvas = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(canvas)

# 边框（双线金色）
draw.rectangle([10, 10, W-10, H-10], outline=GOLD, width=8)
draw.rectangle([42, 42, W-42, H-42], outline=GOLD, width=3)

# 顶部：五行底盘图（圆形裁切 + 金环）
cover = Image.open(os.path.join(OUT, "share-cover.png")).convert("RGBA")
cs = 380
cover = cover.resize((cs, cs))
mask = Image.new("L", (cs, cs), 0)
ImageDraw.Draw(mask).ellipse([0, 0, cs, cs], fill=255)
cover_c = Image.new("RGBA", (cs, cs), (0, 0, 0, 0))
cover_c.paste(cover, (0, 0), mask)
ImageDraw.Draw(cover_c).ellipse([0, 0, cs, cs], outline=GOLD, width=12)
canvas.paste(cover_c, ((W-cs)//2, 120), cover_c)

# 主标题
title = "闪小米五行珠宝设计助手"
ft = font(66)
tb = draw.textbbox((0, 0), title, font=ft)
draw.text(((W-(tb[2]-tb[0]))//2, 560), title, font=ft, fill=GOLD)

# 副标题
sub = "手机五行底盘 · 配色美学工具"
fs = font(40)
sb = draw.textbbox((0, 0), sub, font=fs)
draw.text(((W-(sb[2]-sb[0]))//2, 648), sub, font=fs, fill=RED)

# 白色卡片 + 二维码
qr = Image.open(os.path.join(OUT, "qr-shanxiaomi.png")).convert("RGB").resize((540, 540))
qx, qy = (W-540)//2, 760
pad = 32
draw.rectangle([qx-pad, qy-pad, qx+540+pad, qy+540+pad], fill=WHITE, outline=GOLD, width=5)
canvas.paste(qr, (qx, qy))

# 二维码提示
hint = "微信扫一扫 · 开启专属五行设计"
fh = font(40)
hb = draw.textbbox((0, 0), hint, font=fh)
draw.text(((W-(hb[2]-hb[0]))//2, qy+540+pad+44), hint, font=fh, fill=DARK)

# 底部分割线 + 品牌
draw.line([(W//2-220, H-210), (W//2+220, H-210)], fill=GOLD, width=4)
brand = "闪小米 · SHANXIAOMI"
fb = font(46)
bb = draw.textbbox((0, 0), brand, font=fb)
draw.text(((W-(bb[2]-bb[0]))//2, H-180), brand, font=fb, fill=GOLD)

canvas.save(os.path.join(OUT, "poster-shanxiaomi-qr.png"))
print("saved poster-shanxiaomi-qr.png", canvas.size)
