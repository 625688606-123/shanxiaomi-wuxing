# -*- coding: utf-8 -*-
"""一人一码 · 专属二维码生成
   从 keys.json 读取每位学员的访问码，生成带标注的二维码与 A4 拼版。
   学员扫码 → 打开带 ?k=访问码 的专属链接 → 自动验证进入，无需手输。"""
import json, os, qrcode
from qrcode.constants import ERROR_CORRECT_M
from PIL import Image, ImageDraw, ImageFont

BASE = "https://shanxiaomi-wuxing.app.workbuddy.host/?sharecode=LB4WTSTLMX&"
OUT  = "专属二维码"
INK  = (19, 62, 52)      # 深绿
BG   = (251, 247, 240)   # 米白
GOLD = (155, 116, 46)
RED  = (139, 26, 26)

os.makedirs(OUT, exist_ok=True)
keys = json.load(open('keys.json', encoding='utf-8'))
users = [u for u in keys['users'] if u['id'] != 'owner']

def font(sz, bold=False):
    p = "/System/Library/Fonts/Supplemental/Songti.ttc" if bold else "/System/Library/Fonts/STHeiti Medium.ttc"
    try: return ImageFont.truetype(p, sz)
    except Exception: return ImageFont.truetype("/System/Library/Fonts/STHeiti Medium.ttc", sz)

def make(code, name, out):
    url = BASE + "?k=" + code
    q = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_M, box_size=12, border=2)
    q.add_data(url); q.make(fit=True)
    img = q.make_image(fill_color=INK, back_color=BG).convert('RGB')
    side = 620
    canvas = Image.new('RGB', (side, side + 120), BG)
    canvas.paste(img, ((side - img.size[0]) // 2, 0))
    d = ImageDraw.Draw(canvas)
    f1 = font(40, True); f2 = font(26)
    d.text((side // 2, side + 18), name if name else "专属访问码", font=f1, fill=RED, anchor="ma")
    d.text((side // 2, side + 76), code, font=f2, fill=GOLD, anchor="ma")
    canvas.save(out, 'PNG', optimize=True)
    return out

for u in users:
    make(u['pwd'], u['name'], f"{OUT}/{u['id']}_{u['pwd']}.png")
print("✅ 单码 PNG ×%d → %s/" % (len(users), OUT))

# A4 拼版（3 列 × 10 行），每格可剪开单独发
CELL_W, CELL_H = 640, 760
COLS, ROWS = 3, 10
page = Image.new('RGB', (CELL_W*COLS, CELL_H*ROWS), (255, 255, 255))
for idx, u in enumerate(users):
    sub = make(u['pwd'], u['name'], f"/tmp/_qr_{u['id']}.png")
    im = Image.open(sub)
    cx = (idx % COLS) * CELL_W + (CELL_W - im.size[0]) // 2
    cy = (idx // COLS) * CELL_H + (CELL_H - im.size[1]) // 2
    page.paste(im, (cx, cy))
page.save("专属二维码拼版A4.pdf", "PDF", resolution=150)
print("✅ A4 拼版 PDF（3×10，可打印剪裁）")

# zip 打包
import shutil
shutil.make_archive("专属二维码", "zip", OUT)
print("✅ zip 打包：专属二维码.zip")
