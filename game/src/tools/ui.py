"""font, icons, Pottle, small effects"""
import re,math,os,foes
from PIL import Image,ImageDraw
OUT=os.path.expanduser('~/bv/game/art/')
F=re.search(r"F5='([^']*)'",open('game/browser-draft/11-font.js').read())[1].split()
def g(i):
    i+=i>=72; s=F[i] if i<len(F) else ''; s=s.ljust(10,'0')[:10]; return [int(s[j*2:j*2+2],16) for j in range(5)]
G=[g(i) for i in range(95)]
D={'g':[0x18,0xA4,0xA4,0xA4,0x7C],'j':[0x40,0x80,0x84,0x7D,0],'p':[0xFC,0x24,0x24,0x24,0x18],'q':[0x18,0x24,0x24,0x28,0xFC],'y':[0x1C,0xA0,0xA0,0xA0,0x7C]}
for k,v in D.items(): G[ord(k)-32]=v
X={'’':[0,4,3,0,0],'‘':[0,6,1,0,0],'“':[6,1,0,6,1],'”':[4,3,0,4,3],'…':[0x40,0,0x40,0,0x40],'—':[8]*5+[8,8],'é':[0x38,0x54,0x56,0x55,0x18],'•':[0,0x18,0x18,0,0]}
C=[chr(i+32) for i in range(95)]+list(X); G+=[X[k] for k in X]
im=Image.new('RGBA',(8*16,12*7)); W=[]
for i,c in enumerate(G):
    cols=c; a=0; b=len(c)
    while a<b and cols[a]==0: a+=1
    while b>a and cols[b-1]==0: b-=1
    c=c[a:b]; W.append(len(c) if c else 2)
    for x,v in enumerate(c):
        for y in range(8):
            if v>>y&1: im.putpixel((i%16*8+x,i//16*12+y+1),(255,255,255,255))
im.save(OUT+'font.png')
import json; json.dump({c:[i,W[i]] for i,c in enumerate(C)},open(os.path.expanduser('~/bv/game/data/font.json'),'w'))
# Pottle: 4 directions x 4 frames
from spr import Canvas
BR=(1.25,.88,.4)
def pot(yaw,t):
    c=Canvas(36,36,18,30,40,yaw,.3); a=t*math.pi/2; b=.02*abs(math.sin(a*2))
    for i in range(3):
        an=i*2.094+.5; s=math.sin(a+i*2.1)*.07 if t else 0; x,z=math.sin(an)*.2,math.cos(an)*.2; c.grp=i+1; c.limb((x*.7,.2+b,z*.7),(x*1.25,.16,z*1.25+s*.5),.035,.03,BR); c.limb((x*1.25,.16,z*1.25+s*.5),(x*1.15,max(0,s*.6),z*1.15+s),.03,.04,(.8,.5,.3))
    c.grp=6; c.ell((0,.3+b,0),(.21,.15,.21),BR); c.grp=7; c.ell((0,.42+b*2,0),(.19,.05,.19),(1.35,1.25,1.0)); c.ell((0,.48+b*2,0),.035,(.9,.4,.3)); c.grp=8; [c.ell((s*.075,.32+b,.2),(.035,.05,.02),(.15,.12,.2)) for s in(-1,1)]; c.limb((.2,.34+b,0),(.27,.38+b,0),.02,.02,(.8,.5,.3)); c.limb((-.2,.34+b,0),(-.27,.38+b,0),.02,.02,(.8,.5,.3))
    a=c.out(); return a if isinstance(a,Image.Image) else Image.fromarray(a)
S=Image.new('RGBA',(36*5,36*5))
for r in range(5):
    for t in range(5): S.paste(pot(r*math.pi/4,t),(t*36,r*36))
S.save(OUT+'f_pottle.png')
# effects: spark, ring, puff, slash arcs, star
E=Image.new('RGBA',(256,128)); d=ImageDraw.Draw(E)
for i in range(4): r=3+i*4; d.ellipse([16+i*32-r,16-r,16+i*32+r,16+r],outline=(255,255,255,255-40*i),width=max(1,3-i))      # ring
for i in range(4):                                                          # hit star
    x=144+i*32; R=[6,13,15,11][i]; q=[3,4,2,0][i]; P=[(x+math.cos(a*math.pi/8)*(R if a%2==0 else q),16+math.sin(a*math.pi/8)*(R if a%2==0 else q)) for a in range(16)]; d.polygon(P,fill=(255,255,255,255) if i<3 else None,outline=(255,255,255,255))
for i in range(4): x=16+i*32; r=[5,8,10,9][i]; [d.ellipse([x+math.cos(a)*r*.6-r*.55,48+math.sin(a)*r*.4-r*.5,x+math.cos(a)*r*.6+r*.55,48+math.sin(a)*r*.4+r*.5],fill=(255,255,255,230-60*i)) for a in(0,2.1,4.2)] # puff
for i in range(4): x=128+i*32; d.arc([x-14,34,x+30,78],100+i*30,200+i*30,fill=(255,255,255,255),width=5-i)
for i in range(4): # flame
    x=16+i*32; h=[10,14,12,8][i]; s=[-2,1,3,0][i]; d.polygon([(x-7,94),(x-6,86),(x+s,94-h*2),(x+6,85),(x+7,94)],fill=(255,170,60,255)); d.polygon([(x-3,94),(x+s*.5,94-h),(x+4,94)],fill=(255,240,170,255))
for i in range(4): # frost shard
    x=144+i*32; h=[6,14,20,20][i]; d.polygon([(x-6,94),(x-1,94-h),(x+4,94)],fill=(190,235,255,255)); d.polygon([(x+1,94),(x+6,94-h*.7),(x+9,94)],fill=(140,200,240,255))
for i in range(4): # bolt
    x=16+i*32; P=[(x+(4 if (j+i)%2 else -4)*(j%6>0),96+j*5) for j in range(7)]; d.line(P,fill=(255,250,170,255),width=3-(i>2))
for i in range(4): x=144+i*32; d.polygon([(x-10,127),(x-8,127-6*i-3),(x,127-8*i-4),(x+9,127-6*i-2),(x+11,127)],fill=(170,150,130,255),outline=(90,75,70,255))  # rock
E.save(OUT+'fx.png')
