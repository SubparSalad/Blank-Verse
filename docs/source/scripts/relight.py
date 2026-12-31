"""Relighting: take the approved painting as the surface colour and light it again for another hour of the day.
Everything here is worked out in linear light. No picture from any other game is used."""
import sys; sys.path.insert(0,'scratch/w/src')
from hd import *
yy,xx=np.mgrid[0:H,0:W].astype(float)
lin=lambda a:np.clip(a,0,None)**2.2
def tone(a,wp=1.6):
    a=np.clip(a,0,None); m=a*(1+a/wp**2)/(1+a); return np.clip(m,0,1)**(1/2.2)
def grid(a): return np.repeat(np.repeat(np.asarray(img(a).resize((640,360),Image.LANCZOS)).astype(float)/255,2,0),2,1)
def view(name,cx=0,cy=0,Z=1.,sat=1.):
    full=Image.open(P+f'gen/{name}.png').convert('RGB'); a=np.asarray(full.resize((640,360),Image.LANCZOS,box=(cx,cy,cx+W/Z,cy+H/Z))).astype(float)/255
    l=a.mean(-1,keepdims=True); return np.repeat(np.repeat(np.clip(l+(a-l)*sat,0,1),2,0),2,1)
def field(L,at=None):
    """light arriving at every pixel. L: x,y,radius,colour,strength[,squash on the ground]"""
    E=np.zeros((H,W,3)) if at is None else np.zeros(3)
    X,Y=(xx,yy) if at is None else at
    for l in L:
        x,y,R,c,k=l[:5]; q=l[5] if len(l)>5 else 1.; d2=((X-x)/R)**2+((Y-y)/(R*q))**2; f=k/(1+d2*2.2)**1.7
        E=E+(f[...,None] if at is None else f)*np.array(c)
    return E
def glow(a,L):
    for x,y,R,c,k in L: screen(a,(np.exp(-((xx-x)**2+(yy-y)**2)/R**2)*k)[...,None]*np.array(c))
def relit(s,x,y,amb,L,rimk=.8,flat=.75):
    """a figure under the same lamps: light by where it stands, and a coloured edge on the side each lamp is on"""
    o=s.copy(); m=s[...,3]>0; h,w=m.shape; ly,lx=np.mgrid[0:h,0:w]; X=x-w/2+lx; Y=y-h+ly
    nx=np.clip((lx-w/2)/(w*.5),-1,1); A=lin(s[...,:3]); E=np.zeros((h,w,3))+np.array(amb); R=np.zeros((h,w,3))
    inn=nd.binary_erosion(m,iterations=2,border_value=0)
    for l in L:
        lxp,lyp,Rr,c,k=l[:5]; q=l[5] if len(l)>5 else 1.; d2=((X-lxp)/Rr)**2+((np.minimum(Y,y)*.35+y*.65-lyp)/(Rr*q))**2 if len(l)>5 else ((X-lxp)/Rr)**2+((Y-lyp)/Rr)**2
        f=k/(1+d2*2.2)**1.7; side=np.sign(lxp-x) if abs(lxp-x)>6 else 0; wr=np.clip(flat+(1-flat)*1.6*nx*side,0.12,1.6)
        E+=(f*wr)[...,None]*np.array(c)
        dx=-3*int(side) if side else 0; dy=3 if lyp<y-h*.5 else 0; sh=np.roll(np.roll(m,dy,0),dx,1); e=m&~sh; R+=(f*e)[...,None]*np.array(c)
    o[...,:3]=A*E+R*rimk*(.10+A*.6); return o
def put(a,s,x,y):
    """figure already in linear light"""
    L=layer(s,x,y); k=L[...,3:]; a[:]=a*(1-k)+L[...,:3]*k
def groundshadow(a,s,x,y,L,k=.75):
    """a long soft shadow away from the strongest lamp near the feet"""
    best=max(L,key=lambda l:l[4]/(1+(((x-l[0])/l[2])**2+((y-l[1])/l[2])**2)*2.2)**1.7); dx=np.clip((x-best[0])/240,-1.6,1.6)
    v=np.zeros((H,W)); h=s.shape[0]; m=s[...,3]; x0,y0=place(s.shape,x,y); sq=.24; t=((y-3)-yy)/-sq if best[1]<y-10 else ((y-3)-yy)/sq
    sy=h-1-t; sx=xx-x0-t*dx; v=nd.map_coordinates(m,[sy,sx],order=1,cval=0); v=np.where((t>=-6)&(t<h),v,0); v=nd.gaussian_filter(v,2.4)*np.clip(1.1-t/h*.8,0,1)
    r=s.shape[1]*.32; v=np.maximum(v,np.exp(-(((xx-x)/r)**2+((yy-y+1)/(r*.2+3))**2)*1.2)*.8); a*=1-(v*k)[...,None]
def motes(a,n,box,c,seed=1,k=.6,sz=2):
    r=np.random.default_rng(seed)
    for _ in range(n):
        x,y=int(r.uniform(box[0],box[2]))//2*2,int(r.uniform(box[1],box[3]))//2*2; a[y:y+sz,x:x+sz]=a[y:y+sz,x:x+sz]*(1-k)+np.array(c)*k
