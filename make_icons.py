# -*- coding: utf-8 -*-
"""由无水印原图生成 PWA 图标。
   source : share-cover-clean.png —— share-cover.png 的水印修复版（右下角用左下角同尺寸纹理镜像填充 + 羽化）
   小尺寸用更紧的裁切，让五颗宝石的颜色在 48px 下仍可分辨。"""
from PIL import Image, ImageEnhance, ImageDraw
import os

SRC='share-cover-clean.png'
GOLD=(184,149,42); CREAM=(251,247,240)
base=Image.open(SRC).convert('RGB')
B=base.size[0]

def art(crop_ratio, size, small=False):
    c=int(B*crop_ratio); o=(B-c)//2
    im=base.crop((o,o,o+c,o+c)).resize((size,size), Image.LANCZOS)
    if small:
        im=ImageEnhance.Contrast(im).enhance(1.08)
        im=ImageEnhance.Color(im).enhance(1.14)
        im=ImageEnhance.Sharpness(im).enhance(1.30)
    return im

def plain(crop_ratio, size, out, small=None):
    small = (size<=256) if small is None else small
    im=art(crop_ratio,size,small)
    im.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG).save(out,'PNG',optimize=True)

def maskable(size, out, crop=0.74, ratio=0.76):
    canvas=Image.new('RGB',(size,size),CREAM)
    inner=int(size*ratio)
    a=art(crop, inner, True)
    a=a.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
    canvas.paste(a,((size-inner)//2,(size-inner)//2))
    d=ImageDraw.Draw(canvas); w=max(2,int(size*0.010))
    d.ellipse([int(size*0.035),int(size*0.035),size-int(size*0.035)-1,size-int(size*0.035)-1],outline=GOLD,width=w)
    canvas.save(out,'PNG',optimize=True)

plain(0.80, 512,'icon-512.png')
plain(0.76, 192,'icon-192.png')
plain(0.76, 180,'apple-touch-icon.png')
maskable(512,'icon-maskable-512.png')
for f in ['icon-512.png','icon-192.png','apple-touch-icon.png','icon-maskable-512.png']:
    im=Image.open(f); print(f"{f:26s} {str(im.size):12s} {os.path.getsize(f)//1024}KB")
