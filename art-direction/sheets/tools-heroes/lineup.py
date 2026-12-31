"""the line-up picture: six designs in their ready pose, numbered, with black shapes beside the six heroes"""
from cast import *
from PIL import ImageDraw,ImageFont
import glob
B_=lambda s:ImageFont.truetype('scratch/w/sk/B.ttf',s) if glob.glob('scratch/w/sk/B.ttf') else ImageFont.truetype(sorted(glob.glob('scratch/w/sk/*old*.ttf')+glob.glob('scratch/w/sk/*.ttf'))[0],s)
R_=lambda s:ImageFont.truetype(REG,s)
fs=sorted(glob.glob('scratch/w/sk/*.ttf')); REG=next((f for f in fs if 'eg' in f.lower()),fs[0]); BOLD=next((f for f in fs if 'old' in f.lower()),fs[-1]); B_=lambda s:ImageFont.truetype('scratch/w/sk/alegreya800.ttf',s); REG='scratch/w/sk/alegreya500.ttf'
TXT=[('Great shears that split into two blades','Tall, vain, fences like he is cutting cloth'),('A ship\'s anchor on its own chain','Slow to start, impossible to stop'),('A hawk, and a feathered lure on a cord','Hardly moves; the bird does the hitting'),('Two war fans','Fights on one leg, never faces you straight'),('A greatsword that carries her banner','Upright, exact; the flag hides the next cut'),('A long scythe','Unhurried; mows low, one step at a time')]
INK=(44,34,40); SUB=(98,82,80); BG=(236,226,204); PAN=(122,150,124); FL=(98,122,102)
K=4; cw,ch=600,780; W=cw*3+80; H=96+ch*2+20+330
T=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(T); d.text((40,24),'New fighters: ally, rival or villain, not decided',font=B_(38),fill=INK)
ims=[Image.fromarray(shoot(f,f.face,f.ready)) for _,f in SIX]
for i,((n,f),(a,b)) in enumerate(zip(SIX,TXT)):
    x=40+i%3*cw; y=90+i//3*ch; d.rectangle((x,y,x+cw-16,y+ch-16),fill=PAN); d.rectangle((x,y+ch-140,x+cw-16,y+ch-16),fill=(248,241,224)); d.rectangle((x,y+ch-172,x+cw-16,y+ch-140),fill=FL)
    m=ims[i]; bb=m.getbbox(); k=K if bb[3]-bb[1]<112 else 3.25
    k=4
    c=m.crop(bb); c=c.resize((c.width*k,c.height*k),0); foot=bb[3]; T.paste(c,(x+(cw-16-c.width)//2,y+ch-150-c.height),c)
    d.ellipse((x+14,y+14,x+66,y+66),fill=(248,241,224)); d.text((x+40,y+40),str(i+1),font=B_(34),fill=INK,anchor='mm'); d.text((x+18,y+ch-130),n,font=B_(32),fill=INK); d.text((x+18,y+ch-88),a,font=R_(27),fill=INK); d.text((x+18,y+ch-54),b,font=R_(25),fill=SUB)
y=90+2*ch+6; d.text((40,y),'Outlines beside the six heroes (all at one scale)',font=B_(26),fill=INK); base=H-24; k=2
hs=[Image.open(sorted(glob.glob(f'art-direction/sheets/{n}/frames/*eady*'))[0]).convert('RGBA') for n in 'caz severine zenobia briska evariste torquil'.split()]
hs=[m.crop(m.getbbox()) for m in hs]; ns=[m.crop(m.getbbox()) for m in ims]; tot=sum(m.width for m in hs+ns)*k; gap=(W-80-tot-20)/(len(hs+ns)-1); print('gap',gap); x=40
if gap<6: k=1.6; tot=sum(int(m.width*k) for m in hs+ns); gap=(W-100-tot)/(len(hs+ns)-1)
for i,m in enumerate(hs+ns):
    w,h=int(m.width*k),int(m.height*k); a=np.array(m)[...,3]>0; o=np.zeros(a.shape+(4,),'uint8'); o[a]=((150,132,122) if i<6 else (30,24,34))+(255,); s=Image.fromarray(o).resize((w,h),0); T.paste(s,(int(x),base-h),s); x+=w+gap+(20 if i==5 else 0)
T.save('scratch/w/h/lineup.png'); print(T.size)
