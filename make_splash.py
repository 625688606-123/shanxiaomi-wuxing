# -*- coding: utf-8 -*-
"""iOS 启动画面：从无水印曼陀罗封面生成，铺满设备尺寸的米色底 + 居中标志"""
from PIL import Image, ImageEnhance
import os

CREAM=(251,247,240)
base=Image.open('share-cover-clean.png').convert('RGB')

def splash(w,h,out,logo_ratio=0.52):
    canvas=Image.new('RGB',(w,h),CREAM)
    s=int(min(w,h)*logo_ratio)
    art=base.resize((s,s), Image.LANCZOS)
    art=ImageEnhance.Color(art).enhance(1.05)
    canvas.paste(art,((w-s)//2,(h-s)//2))
    canvas.save(out,'PNG',optimize=True)
    return out

jobs=[
 (1290,2796,'splash-1290x2796.png'),
 (1179,2556,'splash-1179x2556.png'),
 (1125,2436,'splash-1125x2436.png'),
 (750,1334,'splash-750x1334.png'),
]
for w,h,f in jobs:
    splash(w,h,f)
    print(f"{f:26s} {w}x{h}  {os.path.getsize(f)//1024}KB")
