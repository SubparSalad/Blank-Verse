"""python3 begun.py : the foes begun so far, one ready drawing each, beside Caz. First drafts, no sheets yet."""
from snow import *; from PIL import ImageDraw
import ox,snail,bat,bather
O=sys.argv[1] if len(sys.argv)>1 else 'scratch/begun.png'
items=[('Curtain Ox','snow, huge',ox.D()),('Snowgather','snow, medium',snail.D()),('Eavesdrop','ice, flies',bat.D(up=44,up2=30)),('Steambather','hot springs',bather.D()),('Caz','for size',sheet.cz('02_ready_stance_1'))]
k=2; F1,F2,F3=sheet.F_('sc800',44),sheet.F_('sc800',26),sheet.F_('a500',20); I=[]
for n,s,a in items: i=Image.fromarray(a); I.append((n,s,i.crop(i.getbbox())))
cw=[max(i.width*k,190)+44 for _,_,i in I]; hh=max(i.height for _,_,i in I)*k; S=Image.new('RGB',(sum(cw)+30,hh+200),sheet.CREAM); d=ImageDraw.Draw(S); d.text((30,16),'Snow foes, first drafts',font=F1,fill=sheet.RED); x=15; y=hh+102; d.line((20,y,S.width-20,y),fill=sheet.LINE,width=2)
for (n,s,i),w in zip(I,cw): j=i.resize((i.width*k,i.height*k),0); S.paste(j,(x+(w-j.width)//2,y-j.height),j); d.text((x+w/2,y+12),n,font=F2,fill=sheet.INK,anchor='ma'); d.text((x+w/2,y+48),s,font=F3,fill=sheet.SOFT,anchor='ma'); x+=w
S.save(O,optimize=True); print(S.size)
