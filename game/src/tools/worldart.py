#!/usr/bin/env python3
"""Paint the overworld ground, its trees and the paper map from game/data/world.json"""
import numpy as np, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import zoom, gaussian_filter as gf, distance_transform_edt as edt, map_coordinates as mc, label
A='game/art/'; d=json.load(open('game/data/world.json')); W,H=d['w'],d['h']
hg=np.array(d['hgt']).reshape(H,W); reg=np.array([list(r) for r in d['reg']]); road=np.array([[c=='1' for c in r] for r in d['road']]); walk=np.array([[c=='1' for c in r] for r in d['walk']])
def noise(w,h,s,seed):
    r=np.random.default_rng(seed); return np.clip(zoom(r.random((h//s+4,w//s+4)),s,order=3)[s:s+h,s:s+w],0,1)
def field(w,h,p):   # everything resampled to p dots a cell, with softly wandering edges
    y,x=np.mgrid[0:h,0:w]/p; dx=(noise(w,h,int(p*3),1)-.5)*2.2; dy=(noise(w,h,int(p*3),2)-.5)*2.2
    at=lambda a,o=1,wob=1.: mc(a.astype(float),[y+dy*wob,x+dx*wob],order=o,mode='nearest')
    R={k:at(gf((reg==k)*1.,1.1)) for k in 'hwksna'}; s=sum(R.values())+1e-6
    return x,y,at,{k:v/s for k,v in R.items()}
def smooth(e0,e1,v): t=np.clip((v-e0)/(e1-e0),0,1); return t*t*(3-2*t)
import sys
Q='paper' in sys.argv   # only the paper maps
P=2 if Q else 16; w,h=W*P,H*P; x,y,at,R=field(w,h,P)
C=dict(h=((104,136,66),(142,164,84)),w=((176,164,112),(150,154,92)),k=((146,136,124),(122,132,96)),s=((198,180,104),(170,172,92)),n=(( 98,104,112),(128,134,136)),a=((214,140,50),(238,176,76)))
n1=noise(w,h,40,3)*.6+noise(w,h,16,4)*.4; n2=noise(w,h,5,5); im=np.zeros((h,w,3))
t=smooth(.3,.7,n1*.75+n2*.25)[...,None]
for k,(a,b) in C.items(): im+=R[k][...,None]*(np.array(a)*(1-t)+np.array(b)*t)
H1=mc(hg,[y,x],order=3,mode='nearest'); H0=mc(hg,[y,x],order=1,mode='nearest')
rock=smooth(2.0,3.0,H1+(n2-.5)*1.2); snow=smooth(4.3,5.0,H1+(n1-.5)*1.4)
st=smooth(.9,1.5,np.hypot(*np.gradient(gf(H1,3)))*P+(n2-.5)*.7)*(1-R['a']*.4)
rk=np.maximum(rock,st*.8)[...,None]; strat=(np.sin((H1*7+n1*5))*.5+.5)[...,None]
im=im*(1-rk)+rk*(np.array((128,116,112))*(1-strat)+np.array((160,148,138))*strat); im=im*(1-snow[...,None])+np.array((236,238,246))*snow[...,None]
rd=mc(gf(edt(~road),.5),[y+(noise(w,h,24,8)-.5)*.5,x+(noise(w,h,24,9)-.5)*.5],order=1); q=smooth(1.05,.55,rd+(n2-.5)*.35)[...,None]
im=im*(1-q*.92)+q*.92*(np.array((226,206,160))-np.abs(np.sin(rd*9))[...,None]*10); im*=1-.16*(smooth(1.35,.95,rd)*(1-q[...,0]))[...,None]
gy,gx=np.gradient(gf(H1,2.5)*P); L=1+np.clip((-gx*.55-gy*.42),-1.1,1.1)*np.where(-gx*.55-gy*.42>0,.20,.34); warm=np.clip(L-1,0,1)[...,None]
im*=L[...,None]; im+=warm*np.array((40,28,0))
rng=np.random.default_rng(3); G=Image.fromarray(np.clip(im,0,255).astype(np.uint8)); D=ImageDraw.Draw(G)
Wl=H0<-.12; land=~Wl
for _ in range(0 if Q else 52000):   # tufts and stones, one small stroke each
    a,b=int(rng.integers(4,w-4)),int(rng.integers(6,h-4))
    if Wl[b,a] or q[b,a,0]>.25 or rk[b,a,0]>.5: continue
    c=np.array(G.getpixel((a,b))); f=rng.choice([.80,.86,1.14,1.2])
    if R['h'][b,a]>.5 and rng.random()<.03: D.rectangle([a,b,a+1,b+1],fill=[(250,240,190),(240,200,90),(226,120,100)][int(rng.integers(3))]); continue
    c=tuple(int(v) for v in np.clip(c*f,0,255)); D.line([a,b,a+int(rng.integers(-1,2)),b-int(rng.integers(2,5))],fill=c); D.point((a+1,b-1),fill=c)
im=np.array(G).astype(float); sd=np.where(Wl,edt(Wl),-edt(land))/P+(n2-.5)*.25   # sea: shallows, foam, deep
beach=smooth(-.8,-.15,sd)*(1-rk[...,0]); im=im*(1-beach[...,None]*.8)+np.array((232,214,164))*beach[...,None]*.8
dep=smooth(0,5,sd)[...,None]; sea=np.array((112,188,186))*(1-dep)+np.array((44,98,138))*dep; sea+=((noise(w,h,10,12)-.5)*22)[...,None]
foam=np.maximum(smooth(.24,.10,np.abs(sd-.12)),.6*smooth(.10,.03,np.abs(sd-.75-(n1-.5)*.6))); s=smooth(-.04,.06,sd)[...,None]
im=im*(1-s)+sea*s; im=im*(1-foam[...,None])+np.array((244,250,246))*foam[...,None]
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(A+'worldground.png' if not Q else 'scratch/wg.png')
if not Q:   # soft noise that repeats, for grain, waves and cloud shadows
    r=np.random.default_rng(8); a=np.fft.fftfreq(256)*256; k=np.hypot(*np.meshgrid(a,a)); z=np.fft.ifft2(np.fft.fft2(r.normal(size=(256,256)))*np.where((k>2)&(k<70),1/np.maximum(k,1)**1.35,0)).real; z=(z.argsort(axis=None).argsort().reshape(256,256)/65535*255).astype(np.uint8); Image.fromarray(np.stack([z]*3,2)).save(A+'worldnoise.png')
# ---- trees: a row of six kinds, two shapes each, 64x80
T=Image.new('RGBA',(64*12,80)); K=dict(h=(54,104,56),w=(116,122,66),k=(74,104,74),s=(96,128,58),n=(50,84,84),a=(216,132,34))
for i,k in enumerate('hwksna'):
    for v in (0,1):
        t=Image.new('RGBA',(256,320)); q=ImageDraw.Draw(t); r=np.random.default_rng(i*7+v); c=np.array(K[k]); col=lambda f,s=0: tuple(int(z) for z in np.clip(c*f+np.array((s*18,s*14,-s*4)),0,255))+(255,)
        q.rectangle([118,250,138,312],fill=(92,66,48,255)); q.rectangle([118,250,125,312],fill=(120,90,62,255))
        if (k in 'hn' and v==0) or k=='n':
            for j in range(6):
                yy=262-j*42; ww=104-j*15
                for f,o,sx in((.62,0,1),(.88,-8,.86),(1.16,-16,.5)):
                    pts=[(128-(26 if f>1 else 0),yy-86+o)]+[(128+ww*sx*(1-2*z/8)-(20 if f>1 else 6 if f>.7 else 0),yy+o+(10 if z%2 else -5)+r.integers(-4,5)) for z in range(9)]; q.polygon(pts,fill=col(f,1 if f>1 else 0))
        else:
            cl=[(128+r.normal(0,36),150+r.normal(0,38),r.integers(38,60)) for _ in range(9)]+[(128,150,72)]
            for f,o,z in((.60,0,1.),(.86,-10,.84),(1.10,-24,.52),(1.32,-34,.26)):
                for a,b,s in cl: s=s*z; q.ellipse([a-s+o,b-s+o,a+s+o,b+s+o],fill=col(f,1 if f>1 else 0))
                if f>.8:
                    for _ in range(26): a=128+r.normal(0,40)+o; b=150+r.normal(0,40)+o; q.ellipse([a-6,b-5,a+6,b+5],fill=col(f*(1.1 if r.random()<.5 else .86)))
        al=np.array(t.getchannel('A')); lb,nn=label(al>0); sz=np.bincount(lb.ravel()); sz[0]=0; al[lb!=sz.argmax()]=0; t.putalpha(Image.fromarray(al)); al=t.getchannel('A'); e=al.filter(ImageFilter.MaxFilter(7)); o=Image.new('RGBA',t.size,col(.34)); o.putalpha(e); o.alpha_composite(t); o=o.resize((64,80),Image.BOX); o.putalpha(o.getchannel('A').point(lambda z:255 if z>120 else 0)); T.paste(o,((i*2+v)*64,0))
T.save(A+'worldtrees.png')
# ---- the paper map, drawn the size it is shown, and a small one for the corner
def paper(w,h,name,big):
    p=w/W; Z=2; w2,h2=w*Z,h*Z; pp=p*Z; y,x=np.mgrid[0:h2,0:w2]/pp; wb=(noise(w2,h2,max(4,int(pp*2)),1)-.5)*1.2; g=mc(hg,[y+wb,x+wb],order=1,mode='nearest'); wl=g<-.12
    s=np.where(wl,edt(wl),-edt(~wl))/pp; R={k:mc(gf((reg==k)*1.,1.6),[y,x],order=1,mode='nearest') for k in 'hwksna'}; t=sum(R.values())
    tint=dict(h=(196,202,138),w=(224,208,160),k=(208,192,172),s=(234,212,142),n=(190,188,192),a=(240,184,92)); im=sum((R[k]/t)[...,None]*np.array(tint[k]) for k in tint)
    sea=np.array((190,206,200.)); rings=sum(smooth(.10+.04*i,.03,np.abs(s-.7-i*.9))*(.5-.14*i) for i in range(3)); im=np.where(wl[...,None],sea-rings[...,None]*np.array((90,80,60)),im)
    im*=1-.28*smooth(1.3,0,np.abs(np.minimum(s,0)))[...,None]*(~wl)[...,None]; ink=np.array((84,58,44)); c=smooth(.24 if big else .5,.06,np.abs(s))[...,None]; im=im*(1-c)+ink*c
    im+=((noise(w2,h2,3,5)-.5)*9+(noise(w2,h2,60,6)-.5)*22)[...,None]; I=Image.fromarray(np.clip(im,0,255).astype(np.uint8)); q=ImageDraw.Draw(I); r=np.random.default_rng(4); u=pp/10
    if big:
        done=[]
        for b in range(1,H-1):
            for a in range(1,W-1):
                m=hg[b,a]; ok=lambda dd: all((a-e)**2+((b-f)*1.5)**2>dd for e,f in done) and not any((a-z[2])**2+(b-z[3])**2<9 for z in d['places']) and not road[max(0,b-1):b+2,max(0,a-1):a+2].any()
                X,Y=a*pp,b*pp
                if m>2.4 and ok(7): S=(10+min(m,6)*3)*u; q.polygon([(X-S,Y+S*.6),(X-S*.1,Y-S),(X+S,Y+S*.6)],fill=(214,200,184)); q.polygon([(X-S*.1,Y-S),(X+S,Y+S*.6),(X+S*.1,Y+S*.6),(X+S*.2,Y-S*.1)],fill=(150,128,118)); q.line([(X-S,Y+S*.6),(X-S*.1,Y-S),(X+S,Y+S*.6)],fill=(84,58,44),width=max(2,int(1.6*u))); done.append((a,b))
        for a,b,k in d['trees'][::3]:
            if any((a-e)**2+(b-f)**2<5 for e,f in done) or any((a-z[2])**2+(b-z[3])**2<9 for z in d['places']): continue
            X,Y=a*pp,b*pp; S=6*u; c={'a':(206,120,40),'n':(110,124,124)}.get(k,(122,140,82)); q.line([(X,Y),(X,Y+S*1.3)],fill=(84,58,44),width=max(1,int(1.5*u))); q.ellipse([X-S,Y-S*1.4,X+S,Y+S*.7],fill=c,outline=(84,58,44),width=max(1,int(1.2*u))); done.append((a,b))
    ys,xs=np.where(road)
    rr=mc(gf(edt(~road),.8),[y,x],order=1,mode='nearest')-.25; I=np.array(I).astype(float); 
    e=smooth(.95,.7,rr)[...,None]; I=I*(1-e)+ink*e; e=smooth(.55,.3,rr)[...,None]; I=I*(1-e)+np.array((250,236,196))*e
    Image.fromarray(np.clip(I,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS).save(A+name)
paper(840,588,'worldmap.png',True); paper(240,168,'worldmini.png',False)
