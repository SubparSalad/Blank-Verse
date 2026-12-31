"""python3 lineup.py [out.png] : the eight snow and desert foes, one ready drawing each, beside Caz."""
from snow import *; from PIL import ImageDraw
import ox,snail,bat,bather,tortoise,wasp,twoleaf,springheel
O=sys.argv[1] if len(sys.argv)>1 else 'scratch/lineup.png'
caz=('Caz','for size',sheet.cz('02_ready_stance_1'))
rows=[('Snow, ice and hot springs',[('Curtain Ox','huge, hides behind its hair',ox.D()),('Snowgather','grows as it rolls',snail.D()),('Eavesdrop','flies with a stolen roof',bat.D(up=44,up2=30)),('Steambather','fights from its tub',bather.D()),caz]),
      ('Desert',[('Noon Tortoise','a sundial that counts to noon',tortoise.D(hour=.35)),('Hourglass Wasp','turns over to change attack',wasp.D()),('Old Twoleaf','a plant with two long leaves',twoleaf.D()),('Springheel','leaps on its coiled tail',springheel.D()),caz])]
LIFT={'Eavesdrop':22,'Hourglass Wasp':30}
k=2; F1,F2,F3=sheet.F_('sc800',40),sheet.F_('sc800',26),sheet.F_('a500',19); W=1800; blocks=[]
for title,items in rows:
    I=[]
    for n,s,a in items: i=Image.fromarray(a); i=i.crop(i.getbbox()); j=i.resize((i.width*k,i.height*k),0); c=Image.new('RGBA',(j.width,j.height+LIFT.get(n,0))); c.paste(j,(0,0)); I.append((n,s,c))
    cw=[max(j.width,int(sheet.F_('a500',19).getlength(s)),int(sheet.F_('sc800',26).getlength(n)))+28 for n,s,j in I]; pad=max(0,W-40-sum(cw))//len(cw); cw=[c+pad for c in cw]; hh=max(j.height for _,_,j in I); blocks.append((title,I,cw,hh))
W=max(W,max(sum(b[2])+40 for b in blocks)); H=30+sum(b[3]+150 for b in blocks); S=Image.new('RGB',(W,H),sheet.CREAM); d=ImageDraw.Draw(S); y=14
for title,I,cw,hh in blocks:
    d.text((24,y),title,font=F1,fill=sheet.RED); base=y+hh+66; d.line((20,base,W-20,base),fill=sheet.LINE,width=2); x=20
    for (n,s,j),w in zip(I,cw): S.paste(j,(x+(w-j.width)//2,base-j.height),j); d.text((x+w/2,base+10),n,font=F2,fill=sheet.INK,anchor='ma'); d.text((x+w/2,base+44),s,font=F3,fill=sheet.SOFT,anchor='ma'); x+=w
    y=base+84
S.save(O,optimize=True); print(S.size)
