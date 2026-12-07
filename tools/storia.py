#!/usr/bin/env python3
"""Crea la versione STORIA 1080x1920 (9:16) di una grafica 1080x1350.
Uso: python3 tools/storia.py immagini/<nome>-v4.jpg   ->  immagini/<nome>-story.jpg
Estende sopra e sotto i colori dei bordi, senza tagliare nulla."""
import sys
from PIL import Image,ImageFilter
src=sys.argv[1];im=Image.open(src).convert('RGB');w,h=im.size
H=1920;top=(H-h)//2;bot=H-h-top
out=Image.new('RGB',(w,H))
for box,row,y in (((0,0,w,1),0,0),((0,h-1,w,h),h-1,top+h)):
    n=top if y==0 else bot
    strip=im.crop(box).resize((w,n),Image.BILINEAR).filter(ImageFilter.GaussianBlur(6))
    out.paste(strip,(0,y))
out.paste(im,(0,top))
dst=src.replace('-v4.jpg','-story.jpg');out.save(dst,quality=92);print(dst)
