"""Sampul: frame galaksi + teks Inter Black (Anton tidak terpasang di lingkungan ini)."""
import sys; sys.argv=['x','none']
from sejak_lahir import *
im=galaxy(0.5).convert('RGBA');ov=Image.new('RGBA',(W,H),(0,0,0,0));dr=ImageDraw.Draw(ov)
for y0,y1,a in ((0,760,170),(1250,1920,170)):
    for y in range(y0,y1,4):
        f=(1-abs((y-(y0+y1)/2)/((y1-y0)/2)))**.4;dr.rectangle([0,y,W,y+4],fill=(0,0,8,int(a*f)))
sp=ring(sun_angle(.5))
for rr,al in ((70,50),(40,90),(20,170)):dr.ellipse([sp[0]-rr,sp[1]-rr,sp[0]+rr,sp[1]+rr],fill=(255,205,110,al))
dr.ellipse([sp[0]-11,sp[1]-11,sp[0]+11,sp[1]+11],fill=(255,244,210,255))
text(dr,'KAMU',(sp[0],sp[1]-80),F('Inter-Black.otf',44),GOLD,1)
B=F('Inter-Black.otf',150);M=F('Inter-Black.otf',118)
text(dr,'SEJAK LAHIR,',(540,420),M,WHT,1)
text(dr,'BERAPA KM?',(540,580),B,GOLD,1)
text(dr,'Rebahan pun ikut melaju',(540,1480),F('Inter-Bold.otf',62),WHT,1)
Image.alpha_composite(im,ov).convert('RGB').save('sampul.png')
