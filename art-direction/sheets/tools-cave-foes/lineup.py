"""python3 lineup.py : first idle drawing of every cave foe side by side at one scale, with Caz. Three to a row. Writes out/cave-foes-lineup.png"""
import os
from cave import *; from PIL import ImageDraw
FOES=[('plumb-spider','Plumb Spider','swings and drops'),('weeping-inkcap','Weeping Inkcap','drenches, snuffs'),('cart-cricket','Cart Cricket','rams, throws, ducks'),('stonewake','Stonewake','bursts up, spits'),('welcome-lily','Welcome Lily','carpet, flash'),('geode-roller','Geode Roller','shoves, rides its ball'),('bat-garland','Bat Garland','whips, wheels'),('lacemould','Lacemould','nets you, pops pods')]
ims=[]
for key,name,sub in FOES:
    d=sheet.OUT+key+'/frames/'; im=Image.open(d+sorted(os.listdir(d))[0]).convert('RGBA'); ims.append((name,sub,im.crop(im.getbbox())))
c=Image.fromarray(sheet.cz('02_ready_stance_1')); ims.append(('Caz','for size',c.crop(c.getbbox())))
F1,F2,F3=sheet.F_('sc800',44),sheet.F_('sc800',26),sheet.F_('a500',20); k=2; pad=22; m=ImageDraw.Draw(Image.new('L',(4,4)))
cw=max(max(i.width*k,int(m.textlength(n,font=F2)),int(m.textlength(s,font=F3))) for n,s,i in ims)+pad*2
rows=[ims[a:a+3] for a in range(0,len(ims),3)]; hs=[max(i.height for _,_,i in r)*k+100 for r in rows]
S=Image.new('RGB',(cw*3+20,90+sum(hs)+20),sheet.CREAM); D=ImageDraw.Draw(S); D.text((30,16),'Cave and underground foes',font=F1,fill=sheet.RED); top=90
for r,h in zip(rows,hs):
    y=top+h-84; D.line((20,y,S.width-20,y),fill=sheet.LINE,width=2); x=10
    for n,s_,i in r:
        j=i.resize((i.width*k,i.height*k),0); S.paste(j,(x+(cw-j.width)//2,y-j.height),j); D.text((x+cw/2,y+12),n,font=F2,fill=sheet.INK,anchor='ma'); D.text((x+cw/2,y+48),s_,font=F3,fill=sheet.SOFT,anchor='ma'); x+=cw
    top+=h
S.save(sheet.OUT+'cave-foes-lineup.png',optimize=True); print(S.size)
