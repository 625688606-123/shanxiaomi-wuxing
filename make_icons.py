# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os

GOLD=(184,149,42); DEEP=(139,26,26); CREAM=(251,247,240)
ELE={'木':(49,115,93),'火':(173,81,67),'土':(154,116,48),'金':(160,165,168),'水':(62,104,136)}

def font(path,size,idx=0):
    try: return ImageFont.truetype(path,size,index=idx)
    except Exception: return ImageFont.truetype("/System/Library/Fonts/STHeiti Medium.ttc",size)

def build(size, out, maskable=False):
    S=size*4  # 超采样
    img=Image.new('RGB',(S,S),DEEP)
    d=ImageDraw.Draw(img)
    pad = S*0.14 if maskable else S*0.06
    # 双层金环
    d.ellipse([pad,pad,S-pad,S-pad], outline=GOLD, width=int(S*(0.030 if maskable else 0.042)))
    p2=pad+S*0.035
    d.ellipse([p2,p2,S-p2,S-p2], outline=(212,178,92), width=max(2,int(S*0.010)))
    # 中心「闪」
    fs=int(S*(0.42 if maskable else 0.45))
    f=font("/System/Library/Fonts/Supplemental/Songti.ttc", fs)
    while True:
        bb=d.textbbox((0,0),"闪",font=f)
        if bb[2]-bb[0] <= S*0.56: break
        fs=int(fs*0.92); f=font("/System/Library/Fonts/Supplemental/Songti.ttc", fs)
    bb=d.textbbox((0,0),"闪",font=f)
    d.text(((S-(bb[2]-bb[0]))/2-bb[0], S*0.255-bb[1]),"闪",font=f,fill=GOLD)
    # 五行五色圆点
    r=S*0.037; gap=S*0.122; y=S*0.795; cx=S/2
    order=['木','火','土','金','水']
    for i,k in enumerate(order):
        x=cx+(i-2)*gap
        d.ellipse([x-r,y-r,x+r,y+r], fill=ELE[k])
    img=img.resize((size,size), Image.LANCZOS)
    img.save(out, "PNG", optimize=True)
    return out

build(512,'icon-512.png')
build(192,'icon-192.png')
build(180,'apple-touch-icon.png')
build(512,'icon-maskable-512.png', maskable=True)
for f in ['icon-512.png','icon-192.png','apple-touch-icon.png','icon-maskable-512.png']:
    im=Image.open(f); print(f, im.size, f"{os.path.getsize(f)//1024}KB")
