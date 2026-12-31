"""Foe kit. Same renderer and light as Caz (core.py), with nested part frames, painted-on patterns, glow and any cell size.
Models are built facing RIGHT: x toward the enemy, y up, z to the viewer. render(flip=True) mirrors the MODEL, not the picture, so the light stays at the upper left."""
import numpy as np, ctypes, math, os
from PIL import Image
from scipy import ndimage as nd
HERE=os.path.dirname(os.path.abspath(__file__))
L_=ctypes.CDLL(HERE+'/lib/libsdf.so'); FP=np.ctypeslib.ndpointer('float32',flags='C'); IP=np.ctypeslib.ndpointer('int32',flags='C')
L_.render.argtypes=[FP,ctypes.c_int,FP,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*5+[FP,FP,IP]
A=lambda *a:np.array(a,'float64')
def nrm(a): a=np.asarray(a,'float64'); return a/(np.linalg.norm(a)+1e-9)
def _cs(d): d=math.radians(d); return math.cos(d),math.sin(d)
def ry(d): c,s=_cs(d); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(d): c,s=_cs(d); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(d): c,s=_cs(d); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
I3=np.eye(3)
def frame(x,y):
    x=nrm(x); y=np.asarray(y,'float64')
    if abs(np.dot(x,nrm(y)))>.999: y=A(0,1,0) if abs(x[1])<.9 else A(0,0,1)
    y=nrm(y-x*np.dot(x,y)); return np.array([x,y,np.cross(x,y)]).T
def aim(y,x=(1,0,0)):
    """frame whose y axis points along y"""
    y=nrm(y); x=np.asarray(x,float)
    if abs(np.dot(nrm(x),y))>.98: x=A(0,0,1)
    x=nrm(x-y*np.dot(x,y)); return np.array([x,y,np.cross(x,y)]).T
class Mat:
    """ramp dark to light; pat(l,q,n) with q,n in the part's own frame returns level or (level,[(mask,Mat)...])"""
    def __init__(s,ramp,gloss=0,pat=None,bias=0,gain=1,glow=0): s.ramp=ramp; s.r=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in ramp.split()],'float32'); s.gloss,s.pat,s.bias,s.gain,s.glow=gloss,pat,bias,gain,glow
    def w(s,pat=None,**k): m=Mat(s.ramp,s.gloss,pat or s.pat,s.bias,s.gain,s.glow); [setattr(m,a,b) for a,b in k.items()]; return m
# ---------- painted detail
def _h(i,s): v=np.sin(i[...,0]*127.1+i[...,1]*311.7+i[...,2]*74.7+s*19.19)*43758.5453; return v-np.floor(v)
def noise(q,f=.3,seed=0):
    p=q*f+100; i=np.floor(p); u=p-i; u=u*u*(3-2*u); r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r=r+_h(i+[a,b,c],seed)*np.where(a,u[...,0],1-u[...,0])*np.where(b,u[...,1],1-u[...,1])*np.where(c,u[...,2],1-u[...,2])
    return r
def fbm(q,f=.3,seed=0): return noise(q,f,seed)*.6+noise(q,f*2.1,seed+1)*.4
def cracks(q,f=.12,seed=0):
    """distance to the edge between random cells, 0 on a crack"""
    p=q*f+50; i=np.floor(p); d1=np.full(len(q),9.); d2=np.full(len(q),9.)
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                j=i+[a,b,c]; o=np.stack([_h(j,seed),_h(j,seed+3),_h(j,seed+7)],-1); d=np.linalg.norm(j+o-p,axis=-1); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); d1=np.where(m,d,d1)
    return (d2-d1)/f
def groove(x,at,w=.55): return np.min([np.abs(x-a) for a in np.atleast_1d(at)],0)<w
# ---------- scene
class Scene:
    def __init__(s): s.p=[]; s.m=[]; s.poly=[]; s.pn=0; s.g=0; s.lay=[]; s.layer='body'; s.fr=[]; s.glow=[]; s.st=[]; s.fn=[]
    def grp(s): s.g+=1; return s.g
    def add(s,t,par,c,r,m,k,g,fr):
        g=s.grp() if g is None else g; q=[t,g,k]+[float(x) for x in par]; q+=[0]*(19-len(q))+[*map(float,c),float(r)]+[0]; s.p.append(q[:24]); s.m.append(m); s.lay.append(s.layer); s.fr.append(fr); return g
class N:
    """a part frame. All coordinates given to it are its own"""
    def __init__(s,S=None,o=(0,0,0),R=I3): s.S=S or Scene(); s.o=np.asarray(o,float); s.R=np.asarray(R,float)
    def P(s,q): return s.o+s.R@np.asarray(q,float)
    def D(s,q): return s.R@np.asarray(q,float)
    def inv(s,q): return s.R.T@(np.asarray(q,float)-s.o)
    def at(s,o=(0,0,0),R=I3): return N(s.S,s.P(o),s.R@R)
    def grp(s): return s.S.grp()
    @property
    def fr(s): return (s.o,s.R)
    def cone(s,a,b,r1,r2,m,k=0,g=None):
        a,b=s.P(a),s.P(b); return s.S.add(0,[*a,*b,r1,r2],(a+b)/2,np.linalg.norm(a-b)/2+max(r1,r2),m,k,g,s.fr)
    def chain(s,pts,rs,m,k=.6,g=None):
        g=s.grp() if g is None else g
        for i in range(len(pts)-1): s.cone(pts[i],pts[i+1],rs[i],rs[i+1],m,k,g)
        return g
    def curve(s,pts,r0,r1,m,n=8,k=.6,g=None,p=1):
        """smooth tube through control points, radius r0 to r1"""
        q=spline(pts,n); rs=[r0+(r1-r0)*(i/(len(q)-1))**p for i in range(len(q))]; return s.chain(q,rs,m,k,g)
    def ell(s,c,r,m,k=0,g=None,R=I3):
        r=(r,r,r) if np.isscalar(r) else r; c=s.P(c); Q=s.R@R; return s.S.add(1,[*c,*Q[:,0],*Q[:,1],*r],c,max(r),m,k,g,s.fr)
    def box(s,c,h,r,m,k=0,g=None,R=I3): c=s.P(c); Q=s.R@R; return s.S.add(2,[*c,*Q[:,0],*Q[:,1],*h,r],c,np.linalg.norm(h),m,k,g,s.fr)
    def ring(s,c,ax,rad,r,m,e=1,k=0,g=None,x=(1,0,0)):
        """torus round the axis ax; e stretches it along x"""
        c=s.P(c); ax=nrm(ax); x=np.asarray(x,float); 
        if abs(np.dot(nrm(x),ax))>.95: x=A(0,1,0) if abs(ax[1])<.9 else A(0,0,1)
        x=nrm(x-ax*np.dot(x,ax)); Q=s.R@np.array([x,np.cross(ax,x),ax]).T; return s.S.add(5,[*c,*Q[:,0],*Q[:,1],rad,r,e],c,rad*max(1,e)+r,m,k,g,s.fr)
    def disc(s,c,ax,rad,h,m,r=.3,k=0,g=None,n=14):
        """flat round plate"""
        ax=nrm(ax); x=A(0,1,0) if abs(ax[1])<.9 else A(1,0,0); x=nrm(x-ax*np.dot(x,ax)); R=np.array([x,np.cross(ax,x),ax]).T
        return s.plate(c,R,[(rad*math.cos(t),rad*math.sin(t)) for t in np.linspace(0,2*math.pi,n,False)],h,r,m,k,g)
    def plate(s,c,R,poly,h,r,m,k=0,g=None):
        poly=np.asarray(poly,float); st=s.S.pn; s.S.poly.append(poly); s.S.pn+=len(poly); c=s.P(c); Q=s.R@R
        return s.S.add(4,[*c,*Q[:,0],*Q[:,1],st,len(poly),h,r],c,np.linalg.norm(poly,axis=1).max()+h+r,m,k,g,s.fr)
    def tri(s,a,b,c,r,m,k=0,g=None):
        a,b,c=s.P(a),s.P(b),s.P(c); o=(a+b+c)/3; return s.S.add(3,[*a,*b,*c,r],o,max(np.linalg.norm(q-o) for q in(a,b,c))+r,m,k,g,s.fr)
    def sheet(s,G,r,m,k=.5,g=None):
        """grid of points [row][col] as thin cloth or skin"""
        g=s.grp() if g is None else g; G=np.asarray(G,float); n,c=G.shape[:2]
        for i in range(n-1):
            for j in range(c-1): s.tri(G[i,j],G[i,j+1],G[i+1,j],r,m,k,g); s.tri(G[i,j+1],G[i+1,j+1],G[i+1,j],r,m,k,g)
        return g
    def glow(s,c,rad,st=1.,col=(255,170,60)): s.S.glow.append((s.P(c),rad,st,np.array(col,float)))
    def stamp(s,c,n,rows,pal,tol=2.5,anchor=None):
        """small hand-set pixels at a surface point, shown when n faces the viewer"""
        s.S.st.append((s.P(c),s.D(nrm(n)),rows,pal,tol,anchor))
def spline(pts,n=8):
    P=[np.asarray(p,float) for p in pts]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]; seg=len(P)-3
    for i in range(n+1):
        u=i/n*seg; j=min(int(u),seg-1); t=u-j; a,b,c,d=P[j:j+4]; out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out
def ik(a,b,l1,l2,pole):
    a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; D=np.linalg.norm(d); D2=min(max(D,abs(l1-l2)+.01),l1+l2-.05); u=nrm(d); b=a+u*D2; x=(l1*l1-l2*l2+D2*D2)/(2*D2); h=math.sqrt(max(l1*l1-x*x,0)); p=np.asarray(pole,float); p=nrm(p-u*np.dot(p,u)); return a+u*x+p*h,b
LIGHT=nrm([-.48,.74,.62]); FLIP=np.diag([-1.,1.,1.])
def render(S,yaw=30,pitch=9,size=(160,152),foot=(70,16),ss=4,flip=True,ink=(26,16,22),only=None,line=(3.2,1.5),zoom=1.):
    """yaw turns the figure's front toward the viewer. foot: ground point from the left (as if facing right) and from the bottom"""
    if isinstance(S,N): S=S.S
    M=rx(pitch)@ry(-yaw); 
    if flip: M=rx(pitch)@FLIP@ry(-yaw); foot=(size[0]-foot[0],foot[1])
    P=np.array(S.p,'float32'); idx=np.arange(len(P)) if only is None else np.array([i for i,l in enumerate(S.lay) if l in only]); P=P[idx].copy(); t=P[:,0].astype(int); Mf=M.astype('float32')
    for c in(19,3,6): P[:,c:c+3]=P[:,c:c+3]@Mf.T
    q=t!=0; P[q,9:12]=P[q,9:12]@Mf.T
    poly=(np.concatenate(S.poly) if S.poly else np.zeros((1,2))).astype('float32').copy(order='C')
    W,H=size; w,h=W*ss,H*ss; out=np.zeros((h*w,9),'float32'); oid=np.zeros(h*w,'int32'); x0,y0=(-foot[0]+.5/ss)/zoom,(H-foot[1]-.5/ss)/zoom; sp=1/(ss*zoom)
    L_.render(P.copy(order='C'),len(P),poly,w,h,x0,y0,sp,400,-400,LIGHT.astype('float32').copy(),out,oid)
    hit=oid>=0; lev=np.zeros(h*w,'float32'); mats=[]; mi=np.full(h*w,-1); names={}
    def reg(m):
        if id(m) not in names: names[id(m)]=len(mats); mats.append(m)
        return names[id(m)]
    Nn=out[:,1:4]; dif=np.clip(Nn@LIGHT,0,1); hv=nrm(LIGHT+A(0,0,1)); spec=np.clip(Nn@hv,0,1)
    base=(.16+.84*dif*(.5+.5*out[:,4]))*(.45+.55*out[:,5])+.10*np.clip(Nn[:,1],-1,1)
    yy,xx=np.divmod(np.arange(h*w),w); pc=np.stack([x0+xx*sp,y0-yy*sp,out[:,0]],-1); pb=pc@M; nb_=Nn@M
    for i in np.unique(oid[hit]):
        k=np.flatnonzero(oid==i); m=S.m[idx[i]]; o,R=S.fr[idx[i]]; l=base[k]*m.gain+m.bias+m.gloss*spec[k]**22; mi[k]=reg(m)
        if m.pat is not None:
            r=m.pat(l,(pb[k]-o)@R,nb_[k]@R)
            if isinstance(r,tuple):
                l=np.array(r[0],float)
                for mask,m2 in r[1]: mi[k[mask]]=reg(m2); l[mask]=(base[k][mask]*m2.gain+m2.bias+m2.gloss*spec[k][mask]**22)
            else: l=r
        lev[k]=l
    tint=np.zeros((h*w,4),'float32')
    for c,rad,st,col in S.glow:
        d=c@M.T-pc; D=np.linalg.norm(d,axis=1)+1e-6; f=st*np.clip(1-D/rad,0,1)**1.4*(.35+.65*np.clip((Nn*d).sum(1)/D,0,1)); f=np.where(hit,f,0); lev+=f*.55; tint[:,:3]+=f[:,None]*col; tint[:,3]+=f
    G=P[:,1].astype(int); gid=np.where(hit,G[np.maximum(oid,0)],-1)
    blk=lambda a:a.reshape(H,ss,W,ss).transpose(0,2,1,3).reshape(H,W,ss*ss)
    bm,bl,bz,bg=blk(mi),blk(lev),blk(out[:,0]),blk(gid); cov=(bm>=0).mean(2); al=cov>=.42
    n=len(mats); cnt=np.stack([(bm==i).sum(2) for i in range(n)],-1); win=cnt.argmax(-1); sel=bm==win[...,None]; c=np.maximum(sel.sum(2),1)
    L=(bl*sel).sum(2)/c; Z=(bz*sel).sum(2)/c; Z[~al]=-999
    gmode=np.where(sel,bg,-1).max(2); img=np.zeros((H,W,4),'uint8'); top=np.array([len(m.r)-1 for m in mats]); lv=np.clip(L*(top[win]+1),0,top[win]).astype(int)
    for _ in range(2):
        nb=np.stack([np.roll(lv,d,a) for d,a in((1,0),(-1,0),(1,1),(-1,1))],-1); same=np.stack([np.roll(win,d,a) for d,a in((1,0),(-1,0),(1,1),(-1,1))],-1)==win[...,None]
        hi=np.where(same,nb,-1).max(-1); lo=np.where(same,nb,99).min(-1); ok=same.sum(-1)>=3; lv=np.where(ok&(hi>=0),np.clip(lv,lo,hi),lv)
    ln=np.zeros((H,W),bool)
    for d,a in((1,0),(-1,0),(1,1),(-1,1)):
        z2,g2,w2=np.roll(Z,d,a),np.roll(gmode,d,a),np.roll(win,d,a); ln|=al&(z2>-900)&(z2-Z>np.where(w2==win,*line))&(g2!=gmode)
    emis=np.array([m.glow for m in mats])[win]>0; lv2=np.where(ln&~emis,np.maximum(0,np.minimum(lv-2,0)),lv)
    for i,m in enumerate(mats):
        k=al&(win==i); img[k,:3]=m.r[lv2[k]]
    img[al,3]=255
    if S.glow:
        T=blk(tint[:,3]).mean(2); C=np.stack([blk(tint[:,i]).mean(2) for i in range(3)],-1)/np.maximum(T,1e-4)[...,None]; q=np.clip(np.floor(T*5)/5,0,.8)*.55; q=np.where(emis,0,q)[...,None]; b=img[...,:3].astype(float); lum=b.max(-1,keepdims=True)/255
        img[...,:3]=np.where(al[...,None],np.clip(b*(1-q)+C*(.25+.85*lum)*q,0,255),0)
    for c,nv,rows,pal,tol,an in S.st:
        cc=c@M.T; vz=(nv@M.T)[2]
        if vz<.25: continue
        rows_=[r[::-1] for r in rows] if flip else rows; ax,ay=an or (len(rows[0])/2,len(rows)/2); ax=len(rows[0])-ax if flip else ax; X,Y=int(round(cc[0]*zoom+foot[0]-ax)),int(round(H-foot[1]-cc[1]*zoom-ay))
        for j,r in enumerate(rows_):
            for i,ch in enumerate(r):
                x,y=X+i,Y+j
                if ch!='.' and 0<=x<W and 0<=y<H and al[y,x] and Z[y,x]<cc[2]+tol: v=pal[ch]; img[y,x,:3]=[int(v[z:z+2],16) for z in(0,2,4)]
    for f in S.fn: f(img,al,Z,lambda v:np.asarray(v,float)@M.T,zoom,foot)
    o=nd.binary_dilation(al,nd.generate_binary_structure(2,1))&~al; col=np.zeros((H,W,3)); w_=np.zeros((H,W,1))
    for d,a in((1,0),(-1,0),(1,1),(-1,1)): m_=np.roll(al,d,a)[...,None]; col+=np.roll(img[...,:3].astype(float),d,a)*m_; w_+=m_
    img[o,:3]=(np.array(ink)*.8+(col/np.maximum(w_,1))[o]*.16).clip(0,255); img[o,3]=255
    return img
AMB=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in '2e140a 5a2708 8f4309 c46a10 ec9724 ffc552 ffe693 fffbe0'.split()],float)
def held(img):
    """stopped in time: the same drawing turned to amber glass"""
    a=img.copy(); m=a[...,3]>0; l=(a[...,:3].astype(float)@[.33,.5,.17])/255; i=np.clip(l**.72*8.6,0,7).astype(int); a[m,:3]=(AMB[i][m]*.86+img[m,:3]*.14).astype('uint8'); return a
def skip(img,cuts,amb=True):
    """a Skip's step: slices of the drawing sit in the wrong moment. cuts: (y0,y1,dx) as shares of the figure's height, None hides a slice"""
    a=np.zeros_like(img); r=np.flatnonzero(img[...,3].any(1)); y0,h=r[0],r[-1]-r[0]+1
    for u,v,dx in cuts:
        s=slice(y0+int(u*h),y0+int(math.ceil(v*h)))
        if dx is None: continue
        row=np.roll(img[s],dx,1); a[s]=row
        if amb and dx and len(row)>1:
            for e in(s.start,s.stop-1): k=a[e,:,3]>0; a[e,k,:3]=(a[e,k,:3]*.35+np.array([255,180,70])*.65).astype('uint8')
    return a
