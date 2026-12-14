# -*- coding: utf-8 -*-
"""iOS 启动画面：品牌米白底 + 图形标居中，与页面底色无缝衔接。"""
from PIL import Image
import os
CREAM=(251,247,240)
mark=Image.open('sxm-mark.png').convert('RGBA')
def splash(w,h,out,ratio=0.42):
    canvas=Image.new('RGB',(w,h),CREAM)
    s=int(min(w,h)*ratio)
    art=mark.resize((s,s), Image.LANCZOS)
    tmp=Image.new('RGBA',(w,h),(0,0,0,0)); tmp.paste(art,((w-s)//2,(h-s)//2),art)
    canvas.paste(tmp,(0,0),tmp)
    canvas.save(out,'PNG',optimize=True)
for w,h,f in [(1290,2796,'app-splash-1290x2796.png'),(1179,2556,'app-splash-1179x2556.png'),
               (1125,2436,'app-splash-1125x2436.png'),(750,1334,'app-splash-750x1334.png')]:
    splash(w,h,f); print(f"{f:26s} {w}x{h}  {os.path.getsize(f)//1024}KB")
