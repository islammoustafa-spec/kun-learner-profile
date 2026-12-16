import sys; sys.path.insert(0,'work/g6/mag')
import numpy as np, subprocess
from PIL import Image, ImageDraw
import lib
im=Image.open('work/raw/g6mag-we.png').convert('RGBA'); im=im.resize((1672,int(im.height*1672/im.width)),Image.LANCZOS)
fx0,fy0,fx1,fy1=FL=(225,125,1440,815)
cx=(fx0+fx1)/2
rows=5
topp=dict(pw=1010,ph=5*50+0.1*1010+0,rows=5,cols=7,dx=100,dy=58,cw=52,ch=52,shape=None,bz=0)
botp=dict(pw=8*36+0.1*400+0,ph=5*36+0.1*400,rows=5,cols=8,dx=36,dy=36,cw=30,ch=30,shape=None,bz=0)
botp['pw']=8*40+2*0.05*(8*40+60)+0; 
# make pw so margin 0.05pw each side: pw=gw/(0.9)
botp['pw']=8*36/0.9; botp['ph']=5*36/0.9+10
topp['pw']=7*100/0.9; topp['ph']=5*58/0.9+20
gap=44; tot=topp['ph']+botp['ph']+gap; y0=fy0+((fy1-fy0)-tot)/2
tr=lib.render(topp,pad=40); im.alpha_composite(tr,(int(cx-topp['pw']/2-40),int(y0-40)))
by=y0+topp['ph']+gap
br=lib.render(botp,pad=90)
br=lib.glow(br,rad=26,strength=1.0,grow=16)
im.alpha_composite(br,(int(cx-botp['pw']/2-90),int(by-90)))
d=ImageDraw.Draw(im)
x0=cx-botp['pw']/2; 
d.rounded_rectangle((x0-14,by-14,x0+botp['pw']+14,by+botp['ph']+14),34,outline=(255,190,30,255),width=9)
out='work/raw/g6mag-we-built.png'; im.convert('RGB').save(out)
subprocess.run(['python3','-I','work/tools.py','scene',out,'output/grade 6/WE/G6-MAG-WE.webp'],env={'GRADE':'6','PATH':'/usr/bin:/usr/local/bin'},check=True)
