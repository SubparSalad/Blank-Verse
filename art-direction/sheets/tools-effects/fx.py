"""Effects kit. Every drawing is built afresh on a fine grid, then settled onto game pixels with a short fixed colour ramp.
No see-through edges, no blur, no glow: a pixel is there or it is not. x right, y up, (0,0) is the anchor of the cell."""
import sys, os, math, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
for p in(HERE+'/../tools-foes',HERE+'/../ref'):
    if os.path.exists(p+'/kit.py'): sys.path.insert(1,p); break
import kit as K
from kit import A,nrm,rx,ry,rz,Mat,N,I3
from PIL import Image
from scipy import ndimage as nd
SS=4; TAU=2*math.pi
def hexs(r): return np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in r.split()],'uint8')
R_=dict(
 hit='c4541c f29a2c ffd35c fff3b4 fffffa', gold='8a5010 c88a1e f0c040 fdec98 fffff0', amber='8c3a08 cc6a10 f59e24 ffcb58 fff0b4',
 fire='6a1612 b82a14 ec5a1a fb9a2c ffd858 fff8cc', smoke='2c2530 463c46 675a60 8c7e7c b2a598', soot='1c1820 2e2832 453c46 62565c',
 dust='8b705a b2967a d4bf9e efe1c6 fffaea', sand='93714e be9a6c deC293 f5e3bc fff9e4', steam='7f93a4 aabcc6 d2dfe2 f0f7f4 ffffff',
 water='1e4a7c 3479ae 5fadd6 a6dff0 f4fffe', frost='34549c 5a8fd0 8ecbf0 cdf0fb ffffff', storm='17505c 26929a 62d6be c6fbdc ffffff',
 stone='2e2c38 4a4854 6e6c76 98969a c6c3bc efece0', paper='6e5c50 a8937c d8c8a4 f6eccd fffdf2', ink='1a1420 33283a 54465a 7c6c80',
 rust='6a2016 b43a1c e87436 ffc88a fffbe8', navy='1b2858 324c9c 6888d6 bcd0f6 fcfdff', must='74480e b67a18 e6b436 f9e288 fffef0',
 green='0e3a2c 1c6c48 48ac70 a6e4b0 f8fff2', sky='1d568e 368ecc 7ecbee d2f1fd ffffff', silver='34364a 626880 9aa2b4 d6dadc fffff8',
 petal='a05c08 e09a14 fcd034 fff08c fffde0', leaf='1c3a1e 35602a 5c8c38 94b850 d0e088', wood='2a1810 50301c 7c5230 a87a48 d2aa70', straw='6a4a18 a07a2c d0aa4c f0d684 fff4c4',
 goo='24604c 3c9478 70c8a0 b4eccc f4fff4', glass='3c5c84 6c9cc0 a4d4e4 d8f6f8 ffffff', heal='2c7050 4cae6a 90dc84 d8f8b0 fffff0', soup='8a3c14 c8702a eca84c fcdc90 fffbe0',
 bell='1c4a40 3c8a74 84ccaa d4f4d4 ffffff', lamp='2a645e 6cb6a0 d6ecbe fff8d6 ffffff', wine='24081a 4c1230 7e2044 b04a64 e8a4a8', glaze='141c5a 2440a8 3c78dc 84c0f4 e8fbff',
 night='18162c 2c2a4c 484878 7478b0 b0b8e4', red='5a1018 9c1c24 d83c34 f88870 ffe0d0', steel='3c4050 6c7484 a4acb4 dce0dc ffffff', snow='7c94bc a8c0dc d0e2f0 f0f8fc ffffff', mud='3a2a20 5c4430 846648 ac8c64 d0b48c')
RAMP={k:hexs(v) for k,v in R_.items()}
def rng(s): return np.random.default_rng(int(s)%(2**31))
def pol(r,a): a=math.radians(a); return np.array([r*math.cos(a),r*math.sin(a)])
def wob(n,seed,amp=1.,f=3):
    """smooth random curve of n values"""
    r=rng(seed); t=np.linspace(0,1,n); return sum(np.sin(TAU*(k*t+r.random()))*r.uniform(.5,1)/k for k in range(1,f+1))*amp/1.6
def bez(*P,n=24):
    P=[np.asarray(p,float) for p in P]; t=np.linspace(0,1,n)[:,None]
    while len(P)>1: P=[a*(1-t)+b*t if a.ndim==1 and i==0 and False else a*(1-t)+b*t for i,(a,b) in enumerate(zip(P[:-1],P[1:]))]
    return P[0]
def spl(pts,n=8):
    P=[np.asarray(p,float) for p in pts]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for j in range(len(P)-3):
        a,b,c,d=P[j:j+4]
        for i in range(n): t=i/n; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-2]])
def arcp(c,rx_,ry_,a0,a1,n=40,tilt=0):
    a=np.radians(np.linspace(a0,a1,n)); x,y=rx_*np.cos(a),ry_*np.sin(a); q=math.radians(tilt); return np.stack([c[0]+x*math.cos(q)-y*math.sin(q),c[1]+x*math.sin(q)+y*math.cos(q)],1)
class Fx:
    def __init__(s,w,h,ax=None,ay=None):
        s.W,s.H=w,h; s.ax=w//2 if ax is None else ax; s.ay=h//2 if ay is None else ay
        s.img=np.zeros((h,w,4),'uint8'); s.X=(np.arange(w*SS)+.5)/SS-s.ax; s.Y=s.H-s.ay-(np.arange(h*SS)+.5)/SS
    # ---- settling
    def _down(s,m,l,box):
        y0,y1,x0,x1=box; H,W=(y1-y0)//SS,(x1-x0)//SS; m=m.reshape(H,SS,W,SS).transpose(0,2,1,3).reshape(H,W,-1); l=l.reshape(H,SS,W,SS).transpose(0,2,1,3).reshape(H,W,-1)
        c=m.sum(2); return c/(SS*SS),(l*m).sum(2)/np.maximum(c,1)
    def put(s,m,l,ramp,box=None,th=.42,edge=None,clean=0,under=False,lo=0,hi=None):
        """m: mask, l: level 0..1, ramp name. edge: 'ink' dark tinted outline, or a colour"""
        r=RAMP[ramp] if isinstance(ramp,str) else ramp; box=box or (0,s.H*SS,0,s.W*SS); y0,y1,x0,x1=[b//SS for b in box]; cov,lv=s._down(m,l,box); al=cov>=th
        if clean:
            lb,n=nd.label(al,np.ones((3,3))); z=nd.sum(al,lb,range(1,n+1)) if n else []; al&=~np.isin(lb,[i+1 for i,q in enumerate(z) if q<=clean])
        hi=len(r)-1 if hi is None else hi; i=np.clip((lv*(hi-lo+1)).astype(int)+lo,lo,hi)
        t=s.img[y0:y1,x0:x1]; k=al&(t[...,3]==0) if under else al; t[k,:3]=r[i[k]]; t[k,3]=255
        if edge is not None: s.outline(al,(y0,y1,x0,x1),r,edge,under)
        return al
    def outline(s,al,b,r,edge,under=False):
        y0,y1,x0,x1=b; F=np.zeros((s.H,s.W),bool); F[y0:y1,x0:x1]=al; o=nd.binary_dilation(F,nd.generate_binary_structure(2,1))&~F
        if under: o&=s.img[...,3]==0
        col=(np.array([26,16,22])*.8+r[0]*.35).clip(0,255).astype('uint8') if isinstance(edge,str) and edge=='ink' else hexs(edge)[0]
        s.img[o,:3]=col; s.img[o,3]=255
    def box(s,x0,y0,x1,y1,pad=2):
        c=lambda v,h:int(np.clip(v,0,h)); X0=c(math.floor(x0+s.ax-pad),s.W); X1=c(math.ceil(x1+s.ax+pad),s.W); Y0=c(math.floor(s.H-s.ay-y1-pad),s.H); Y1=c(math.ceil(s.H-s.ay-y0+pad),s.H)
        return (Y0*SS,Y1*SS,X0*SS,X1*SS) if X1>X0 and Y1>Y0 else None
    def grid(s,b): return np.meshgrid(s.X[b[2]:b[3]],s.Y[b[0]:b[1]])
    # ---- strokes: the pencil line of the kit. v is 0 on the edge and 1 on the spine, t runs along the line
    def field(s,lines,b):
        X,Y=s.grid(b); V=np.full(X.shape,-9.); T=np.zeros(X.shape)
        for pts,ws in lines:
            pts=np.asarray(pts,float); n=len(pts); ws=np.broadcast_to(ws,(n,)) if np.ndim(ws)==0 else np.asarray(ws,float)
            for i in range(n-1):
                a,d=pts[i],pts[i+1]-pts[i]; L=d@d+1e-9; R=max(ws[i],ws[i+1])+1
                xa,xb=sorted((pts[i][0],pts[i+1][0])); ya,yb=sorted((pts[i][1],pts[i+1][1])); x=X[0]; y=Y[:,0]
                i0,i1=np.searchsorted(x,[xa-R,xb+R]); j0,j1=np.searchsorted(-y,[-(yb+R),-(ya-R)])
                if i1<=i0 or j1<=j0: continue
                sx,sy=X[j0:j1,i0:i1],Y[j0:j1,i0:i1]; u=np.clip(((sx-a[0])*d[0]+(sy-a[1])*d[1])/L,0,1); D=np.hypot(sx-a[0]-u*d[0],sy-a[1]-u*d[1]); w=np.maximum(ws[i]+(ws[i+1]-ws[i])*u,1e-3); v=1-D/w
                q=V[j0:j1,i0:i1]; k=v>q; q[k]=v[k]; T[j0:j1,i0:i1][k]=((i+u)/(n-1))[k]
        return V,T
    def lines(s,L,ramp,lev=None,edge=None,cut=None,**k):
        L=[(np.asarray(p,float),w) for p,w in L if len(p)>1]
        if not L: return
        a=np.concatenate([p for p,_ in L]); w=max(np.max(w) for _,w in L); b=s.box(a[:,0].min()-w,a[:,1].min()-w,a[:,0].max()+w,a[:,1].max()+w)
        if b is None: return
        V,T=s.field(L,b); m=V>0
        if cut is not None: X,Y=s.grid(b); m&=~cut(X,Y,V,T)
        l=np.clip(V,0,.999) if lev is None else np.clip(lev(V,T) if lev.__code__.co_argcount-len(lev.__defaults__ or ())==2 else lev(V,T,*s.grid(b)),0,.999); return s.put(m,np.broadcast_to(l,m.shape),ramp,b,edge=edge,**k)
    def spike(s,a,b,w,ramp,bend=0,peak=.0,**k):
        """a pointed stroke from a (thick) to b (thin). peak: where along it is thickest"""
        a,b=np.asarray(a,float),np.asarray(b,float); s.lines([spk(a,b,w,bend,peak)],ramp,**k)
    def star(s,c,sp,core,ramp,lev=None,seed=0,**k):
        """sp: (angle, length, half width). A drawn star, points of uneven length"""
        c=np.asarray(c,float); L=[spk(c,c+pol(l,a),w) for a,l,w in sp]
        if core: L.append(([c,c+[.01,0]],core))
        s.lines(L,ramp,lev=lev,**k)
    def poly(s,P,l,ramp,edge=None,**k):
        P=np.asarray(P,float); b=s.box(P[:,0].min(),P[:,1].min(),P[:,0].max(),P[:,1].max())
        if b is None: return
        X,Y=s.grid(b); m=inside(P,X,Y); l=np.full(X.shape,float(l)) if not callable(l) else l(X,Y); return s.put(m,np.clip(l,0,.999),ramp,b,edge=edge,**k)
    def dots(s,pts,ramp,edge=None):
        """hand-set pixels: (x,y,tone) or (x,y,tone,size). The small bits of paint around a burst"""
        r=RAMP[ramp] if isinstance(ramp,str) else ramp; F=np.zeros((s.H,s.W),bool)
        for q in pts:
            x,y,t=q[:3]; z=int(q[3]) if len(q)>3 else 1; i=int(round(s.H-s.ay-y)); j=int(round(x+s.ax))
            for a in range(z):
                for b in range(z):
                    if 0<=i+a<s.H and 0<=j+b<s.W: s.img[i+a,j+b,:3]=r[min(t,len(r)-1)]; s.img[i+a,j+b,3]=255; F[i+a,j+b]=1
        if edge: s.outline(F,(0,s.H,0,s.W),r,edge)
    # ---- puffs: drawn smoke, dust, steam and foam, lit from the upper left like the figures
    def puffs(s,balls,ramp,holes=(),amp=.10,seed=0,edge=None,bias=.02,gain=1.,flat=1.,floor=None,**k):
        """balls: (x,y,r) or (x,y,r,z). holes: (x,y,r) eaten out of the shape as it thins"""
        B=[tuple(b)+(0,)*(4-len(b)) for b in balls if b[2]>.3]
        if not B: return
        b=s.box(min(q[0]-q[2]*1.2 for q in B),min(q[1]-q[2]*1.2 for q in B),max(q[0]+q[2]*1.2 for q in B),max(q[1]+q[2]*1.2 for q in B))
        if b is None: return
        X,Y=s.grid(b); Z=np.full(X.shape,-999.); L=np.zeros(X.shape); r_=rng(seed+77); li=K.LIGHT
        for x,y,r,z in B:
            p=r_.random(3)*TAU; dx,dy=X-x,(Y-y)/flat; a=np.arctan2(dy,dx); R=r*(1+amp*(np.sin(3*a+p[0])*.55+np.sin(5*a+p[1])*.3+np.sin(8*a+p[2])*.15)); d2=(dx*dx+dy*dy)/(R*R); m=d2<1; h=np.sqrt(np.clip(1-d2,0,1)); zz=np.where(m,z+h*r,-999)
            n=np.stack([dx/R,dy/R,h],-1)@li; f=zz>Z; Z=np.where(f,zz,Z); L=np.where(f,(.42+.58*n)*(.80+.20*h),L)
        m=Z>-900
        for x,y,r in holes:
            p=r_.random(3)*TAU; dx,dy=X-x,Y-y; a=np.arctan2(dy,dx); m&=np.hypot(dx,dy)>r*(1+.16*np.sin(3*a+p[0])+.10*np.sin(5*a+p[1]))
        if floor is not None: m&=Y>floor(X)
        return s.put(m,np.clip(L*gain+bias,0,.999),ramp,b,edge=edge,**k)
    # ---- solid things come from the same 3D renderer as the figures, so stones, paper and arrows match them
    def solid(s,node,yaw=0,pitch=0,under=False,ink=(26,16,22)):
        im=K.render(node,yaw=yaw,pitch=pitch,size=(s.W,s.H),foot=(s.ax,s.ay),flip=False,ink=ink); a=im[...,3]>0
        if under: a&=s.img[...,3]==0
        s.img[a]=im[a]
    def over(s,o,dx=0,dy=0):
        im=np.roll(np.roll(o.img,-dy,0),dx,1); a=im[...,3]>0; s.img[a]=im[a]
def spk(a,b,w,bend=0,peak=0,n=14):
    a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; nr=np.array([-d[1],d[0]]); t=np.linspace(0,1,n); P=a+d*t[:,None]+nr*(bend*np.sin(t*math.pi))[:,None]
    W=w*np.where(t<peak,(t/max(peak,1e-6))**.7,((1-t)/(1-peak))**.85) if peak>0 else w*(1-t)**.85; return P,np.maximum(W,.02)
def inside(P,X,Y):
    m=np.zeros(X.shape,bool); j=len(P)-1
    for i in range(len(P)):
        (xi,yi),(xj,yj)=P[i],P[j]
        if yi!=yj: m^=((yi>Y)!=(yj>Y))&(X<(xj-xi)*(Y-yi)/(yj-yi)+xi)
        j=i
    return m
def cloud(x,y,r,n=8,seed=0,k=.5,z=0,a0=-20,a1=200,squash=1.):
    """one billow: a big round with smaller ones set round its upper rim"""
    q=rng(seed); o=[(x,y,r,z)]
    for i in range(n): a=a0+(a1-a0)*(i+q.uniform(.1,.9))/n; rr=r*k*q.uniform(.7,1.15); p=pol(r*q.uniform(.72,.95),a); o.append((x+p[0],y+p[1]*squash,rr,z+q.uniform(-.2,.9)*r))
    return o
def curl(x,y,r,a0=200,a1=-60,w=2.2,n=22,k=.35):
    """a last wisp: a hooked line, thick in the middle"""
    a=np.radians(np.linspace(a0,a1,n)); rr=r*np.linspace(1,k,n); t=np.linspace(0,1,n); return np.stack([x+rr*np.cos(a),y+rr*np.sin(a)],1),np.maximum(w*np.sin(t*math.pi)**.8,.05)
# ---- the arc: our own shape. A pale blade edge in front, and behind it the swing comes apart into four fine lines
def trail_arc(f,path,depth,ramp,k,side=1,seed=0,body=(.42,1.),lines=(.0,.8),n=4,core='hit',lw=.95,front=.12):
    """path: where the tip went, first to last. depth: how far the trail reaches in toward the hand. k: drawing 0..3"""
    P=np.asarray(path,float); m=len(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; nr=np.stack([d[:,1],-d[:,0]],1)*side; u=np.linspace(0,1,m); q=rng(seed*7+k)
    at=lambda uu,dd:np.stack([np.interp(uu,u,P[:,i]+nr[:,i]*0) for i in(0,1)],1)+np.stack([np.interp(uu,u,nr[:,i]) for i in(0,1)],1)*np.asarray(dd)[:,None]
    dep=lambda uu:depth*np.clip(.55+.45*uu,0,1)
    b0,b1=[(body[0],body[1]),(body[0]+.22*(body[1]-body[0]),body[1]),(9,9),(9,9)][k]
    l0,l1=[(lines[0]+.16,lines[1]),(lines[0]+.04,lines[1]+.06),(lines[0]+.10,.97),(lines[0]+.30,.99)][k]
    L=[]
    for j in range(n):   # the four lines, never quite equal
        o=(j+.45)/n; s0=l0+(l1-l0)*(q.uniform(0,.22)+.30*abs(j-1.6)/n); s1=l1-(.10*j/n if k>1 else 0)
        segs=[(s0,s1)] if k<2 else []
        if k==2: c=q.uniform(.36,.62); g=q.uniform(.05,.12); a=s0+(s1-s0)*(c-g); b=s0+(s1-s0)*(c+g); segs=[(s0,a),(b,s1)]
        if k==3:
            for h in range(2):
                a=l0+(l1-l0)*q.uniform(0,.8); segs.append((a,min(a+q.uniform(.07,.17),.99)))
        for a,b in segs:
            uu=np.linspace(a,b,max(6,int(30*(b-a)+4))); t=(uu-a)/(b-a+1e-9); w=lw*[1.15,1.05,.95,.75][k]*(.35+.65*np.sin(np.clip(t,0,1)*math.pi)**.6 if k>1 else .30+.70*t**.7); L.append((at(uu,dep(uu)*o),w))
    f.lines(L,ramp,lev=lambda v,t:v*.95+.30+(.16*t if k<2 else 0),th=.36)
    if k<2:
        M=90; uu=np.linspace(max(0,b0-.12),1,M); O=at(uu,np.zeros(M)); Nn=np.stack([np.interp(uu,u,nr[:,i]) for i in(0,1)],1); De=dep(uu); b=f.box(min(O[:,0].min(),(O+Nn*depth)[:,0].min()),min(O[:,1].min(),(O+Nn*depth)[:,1].min()),max(O[:,0].max(),(O+Nn*depth)[:,0].max()),max(O[:,1].max(),(O+Nn*depth)[:,1].max()))
        if b:
            X,Y=f.grid(b); best=np.full(X.shape,1e9); I=np.zeros(X.shape,int)
            for i in range(M): dd=(X-O[i,0])**2+(Y-O[i,1])**2; z=dd<best; best[z]=dd[z]; I[z]=i
            sg=(X-O[I,0])*Nn[I,0]+(Y-O[I,1])*Nn[I,1]; T=uu[I]; q=sg/De[I]; t=(T-b0)/(b1-b0)
            full=[1.0,.60][k]*(1-np.clip(t,0,1)**[3.2,2.4][k])**.8*np.clip(.62+1.1*np.clip(t,0,1),0,1); fing=np.abs((q*n)%1-.45)*1.15*[.70,.85][k]*(1+.35*np.sin(np.floor(q*n)*2.4+seed+k))
            Mk=(q>=-.02)&(q<=full)&(t>fing)&(best<(depth*1.15)**2)&(I<M-1); lv=np.clip(1.12-q/np.maximum(full,.05)*.62-(1-np.clip(t,0,1))*.34,0,.999); f.put(Mk,lv,ramp,b,lo=1)
    return f
def show(ims,out='scratch/s.png',z=3,cols=8,bg=(92,104,112)): return K_show(ims,out,z,cols,bg)
def K_show(ims,out,z,cols,bg):
    ims=[i.img if isinstance(i,Fx) else i for i in ims]; w=max(i.shape[1] for i in ims); h=max(i.shape[0] for i in ims); r=-(-len(ims)//cols); W=Image.new('RGB',((w*z+4)*min(cols,len(ims)),(h*z+4)*r),(60,68,76))
    for k,i in enumerate(ims): t=Image.new('RGB',(w*z,h*z),bg); q=Image.fromarray(i).resize((i.shape[1]*z,i.shape[0]*z),0); t.paste(q,(0,0),q); W.paste(t,(k%cols*(w*z+4),k//cols*(h*z+4)))
    W.save(out); return W.size
