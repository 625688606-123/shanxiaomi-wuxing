# -*- coding: utf-8 -*-
"""闪小米 PWA 图标生成。
   图形源：sxm-mark.png —— 从品牌 LOGO 原件（闪小米.ai 第1页）提取的左侧圆形图形标，透明底。
   底色：品牌深红 #8B1A1A，与品牌金 #B8952A 搭配，小尺寸辨识度最佳。"""
from PIL import Image, ImageDraw
import os

MARK='sxm-mark.png'
GOLD=(184,149,42); CREAM=(251,247,240); DEEP=(139,26,26)
mark=Image.open(MARK).convert('RGBA')

def icon(size, out, bg=DEEP, ratio=0.80, ring=False):
    canvas=Image.new('RGBA',(size,size),bg+(255,))
    s=int(size*ratio)
    art=mark.resize((s,s), Image.LANCZOS)
    canvas.paste(art,((size-s)//2,(size-s)//2), art)
    if ring:
        d=ImageDraw.Draw(canvas); w=max(2,int(size*0.010))
        d.ellipse([int(size*0.035),int(size*0.035),size-int(size*0.035)-1,size-int(size*0.035)-1], outline=GOLD+(255,), width=w)
    canvas.convert('RGB').save(out,'PNG',optimize=True)

icon(512,'app-icon-512.png')
icon(192,'app-icon-192.png')
icon(180,'app-icon-180.png')
icon(512,'app-icon-maskable-512.png', bg=DEEP, ratio=0.66, ring=True)
for f in ['app-icon-512.png','app-icon-192.png','app-icon-180.png','app-icon-maskable-512.png']:
    im=Image.open(f); print(f"{f:26s} {str(im.size):12s} {os.path.getsize(f)//1024}KB")
