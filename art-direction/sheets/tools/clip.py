"""Caz moving in the approved battle: 60 frames a second, drawings held as on the sheet, no in-betweens."""
import sys; sys.path[:0]=['scratch/w/src','scratch/w/s3']; from scene import *; import caz_acts as ca, caz, subprocess
from human import shot
C=caz.Caz(); blank=np.zeros((152,160,4),'uint8'); blank[135,70]=(0,0,0,1)
plate=np.asarray(battle_with(blank,imp=False,ui=False)).astype(float)/255
c_={}
def dr(p):
    if id(p) not in c_: c_[id(p)]=lit(big(shot(C,p)))
    return c_[id(p)]
TL=[]  # (pose, ticks, x start, x end, effect)
def add(P,T,x0,dx=None,fx={}):
    x=x0
    for i,(p,t) in enumerate(zip(P,T)): e=x+(dx[i] if dx else 0); TL.append((p,t,x,e,fx.get(i))); x=e
    return x
x=add([ca.ready(b) for b in(0,1,1.6,1)],[10]*4,430); 
for _ in range(2): x=add(ca.RUN,[6]*6,x,[25]*6)
x=add(ca.CHOP[:5],[4,10,4,20,4],x,[6,0,26,4,0],{2:('arc',-150,20,20,62),3:('hit',62,34)})
x=add(ca.SWEEP[:4],[5,3,16,5],x,[0,6,10,0],{1:('arc',-10,70,14,50),2:('hit',66,58)})
x=add(ca.SPIN,[6,4,4,18,6,8],x,[0,6,8,0,0,0],{2:('arc',30,-90,16,70),3:('hit',60,86)})
x=add([ca.ready(b) for b in(0,1,1.6,1)],[10]*4,x)
x=add(ca.WIN,[8,40,24,24],x)
N=sum(t[1] for t in TL); print(N/60,'s')
pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','scratch/w/s3/out/caz_moving.mp4'],stdin=subprocess.PIPE)
gy=592; last=None; snaps=[]
for n,(p,T,x0,x1,fx) in enumerate(TL):
    s=dr(p); frz=7 if fx and fx[0]=='hit' else 0
    for k in range(T+frz):
        kk=max(0,k-frz); x=int(x0+(x1-x0)*min(1,(kk+1)/min(T,6)))//2*2 if x1!=x0 else int(x0)//2*2; key=(id(p),x,k if fx and k<14 else -1)
        if key!=last:
            a=plate.copy(); a_=a[300:640]; 
            cx=x+20; shadow(a,s[:-32+4],cx,gy,dx=.6,sq=.22,k=.7)
            if fx and fx[0]=='arc' and k<4: slash(a,x+10,gy-2*46,34+fx[3],40+fx[4]*1.45,min(fx[1],fx[2]),max(fx[1],fx[2]),(1.0,.78,.40),(1.0,.45,.14),(0,0))
            over(a,layer(s,cx,gy+32))
            if fx and fx[0]=='hit' and k<9: burst(a,x+2*fx[1],gy-2*fx[2],78 if k<5 else 44)
            if frz and k<frz: a=np.roll(a,(2 if k%2 else -2),1)
            f=(np.clip(a,0,1)*255).astype('uint8').tobytes(); last=key
        pr.stdin.write(f)
        if k==T//2 and n in(6,16,18,22,27,32): snaps.append(np.frombuffer(f,'uint8').reshape(720,1280,3))
pr.stdin.close(); pr.wait()
Image.fromarray(np.vstack([np.hstack(snaps[:3]),np.hstack(snaps[3:6])])).resize((1920,720)).save('scratch/w/s3/out/clip_look.png')
