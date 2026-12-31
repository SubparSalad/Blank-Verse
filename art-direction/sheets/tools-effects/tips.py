"""contact sheet of a hero's attack drawings with a ruler, to read where the weapon goes"""
import sys; from PIL import Image,ImageDraw; import numpy as np, glob
b='art-direction/sheets/'
def go(h,pref,out,foot,z=3):
    F=[f for p in pref for f in sorted(glob.glob(f'{b}{h}/frames/{p}*.png'))]; ims=[Image.open(f).convert('RGBA') for f in F]; w,hh=ims[0].size; c=6; r=-(-len(F)//c); W=Image.new('RGB',(c*(w*z+6),r*(hh*z+20)),(92,104,112)); d=ImageDraw.Draw(W)
    for k,(f,i) in enumerate(zip(F,ims)):
        x,y=k%c*(w*z+6),k//c*(hh*z+20); t=i.resize((w*z,hh*z),0); 
        for g in range(-foot[0]//20*20,w-foot[0],20):
            X=x+(g+foot[0])*z; d.line((X,y,X,y+hh*z),fill=(72,84,92) if g else (150,90,80))
            if g%40==0: d.text((X+1,y),str(g),fill=(230,230,200))
        for g in range(-20,hh-foot[1],20):
            Y=y+(hh-foot[1]-g)*z; d.line((x,Y,x+w*z,Y),fill=(72,84,92) if g else (150,90,80)); d.text((x+1,Y-10),str(g),fill=(230,230,200))
        W.paste(t,(x,y),t); d.text((x+4,y+hh*z+4),f.split('/')[-1][:-4],fill=(255,255,230))
    W.save(out); print(W.size,len(F))
