"""Figure kit: 3D distance-field models posed by limb targets, rendered straight to small shaded pixels. Units are world pixels, y up, soles at 0.
Body space: x forward (enemy side), y up, z toward the viewer when the figure faces screen right."""
import numpy as np, ctypes, math
from PIL import Image
from scipy import ndimage as nd
L_=ctypes.CDLL('scratch/w/h/libsdf2.so'); FP=np.ctypeslib.ndpointer('float32',flags='C'); IP=np.ctypeslib.ndpointer('int32',flags='C')
L_.render.argtypes=[FP,ctypes.c_int,FP,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*5+[FP,FP,IP]
A=lambda *a:np.array(a,'float64')
def nrm(a): a=np.asarray(a,'float64'); return a/(np.linalg.norm(a)+1e-9)
def ry(d): c,s=math.cos(math.radians(d)),math.sin(math.radians(d)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rx(d): c,s=math.cos(math.radians(d)),math.sin(math.radians(d)); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(d): c,s=math.cos(math.radians(d)),math.sin(math.radians(d)); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def frame(x,y):
    x=nrm(x); y=np.asarray(y,'float64'); y=nrm(y-x*np.dot(x,y)); return np.array([x,y,np.cross(x,y)]).T  # columns
class Mat:
    """ramp dark to light, optional pattern(level, loc, normal)->level offset or material switch"""
    def __init__(s,ramp,gloss=0,pat=None,bias=0,gain=1): s.r=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in ramp.split()],'float32'); s.gloss,s.pat,s.bias,s.gain=gloss,pat,bias,gain
class Scene:
    def __init__(s): s.p=[]; s.m=[]; s.poly=[]; s.pn=0; s.g=0; s.lay=[]; s.layer='body'; s.info=[]
    def grp(s): s.g+=1; return s.g
    def add(s,t,par,c,r,m,k=0,g=None,info=None):
        g=s.grp() if g is None else g; q=[t,g,k]+[float(x) for x in par]; q+= [0]*(19-len(q))+[*map(float,c),float(r)]+[0]; s.p.append(q[:24]); s.m.append(m); s.lay.append(s.layer); s.info.append(info); return g
    def cone(s,a,b,r1,r2,m,k=0,g=None,info=None):
        a,b=np.asarray(a,float),np.asarray(b,float); return s.add(0,[*a,*b,r1,r2],(a+b)/2,np.linalg.norm(a-b)/2+max(r1,r2),m,k,g,info)
    def chain(s,pts,rs,m,k=0,g=None,info=None):
        g=s.grp() if g is None else g
        for i in range(len(pts)-1): s.cone(pts[i],pts[i+1],rs[i],rs[i+1],m,k,g,info)
        return g
    def ell(s,c,R,r,m,k=0,g=None,info=None): return s.add(1,[*c,*R[:,0],*R[:,1],*r],c,max(r),m,k,g,info)
    def box(s,c,R,h,r,m,k=0,g=None,info=None): return s.add(2,[*c,*R[:,0],*R[:,1],*h,r],c,np.linalg.norm(h),m,k,g,info)
    def ring(s,c,R,rad,r,m,e=1,k=0,g=None,info=None): return s.add(5,[*c,*R[:,0],*R[:,1],rad,r,e],c,rad*max(1,e)+r,m,k,g,info)
    def tri(s,a,b,c,r,m,k=0,g=None,info=None):
        o=(a+b+c)/3; return s.add(3,[*a,*b,*c,r],o,max(np.linalg.norm(q-o) for q in(a,b,c))+r,m,k,g,info)
    def plate(s,c,R,poly,h,r,m,k=0,g=None,info=None):
        poly=np.asarray(poly,float); st=s.pn; s.poly.append(poly); s.pn+=len(poly); return s.add(4,[*c,*R[:,0],*R[:,1],st,len(poly),h,r],c,np.abs(np.linalg.norm(poly,axis=1)).max()+h+r,m,k,g,info)
    def cloth(s,P,r,m,k=.5,g=None,O=None):
        """grid of points [row][col] -> two triangles a cell; info carries the cell's uv"""
        g=s.grp() if g is None else g; n,c=P.shape[:2]
        du=np.gradient(P,axis=1) if c>2 else np.repeat((P[:,1:]-P[:,:1]),2,1); dv=np.gradient(P,axis=0); V=np.cross(dv,du); V/=np.linalg.norm(V,axis=2,keepdims=True)+1e-9
        for i in range(n-1):
            for j in range(c-1):
                a,b,d,e=P[i,j],P[i,j+1],P[i+1,j],P[i+1,j+1]; U=lambda u,w:(u/(c-1),w/(n-1))
                o=((0,0,0),) if O is None else (tuple(-(V[i,j]+V[i+1,j+1]+V[i+1,j]+V[i,j+1])),); s.tri(a,b,d,r,m,k,g,(U(j,i),U(j+1,i),U(j,i+1))+o+(V[i,j],V[i,j+1],V[i+1,j])); s.tri(b,e,d,r,m,k,g,(U(j+1,i),U(j+1,i+1),U(j,i+1))+o+(V[i,j+1],V[i+1,j+1],V[i+1,j]))
        return g
LIGHT=nrm([-.48,.74,.62])
def render(S,view,size=(192,168),foot=(84,20),ss=4,only=None,ink=(26,16,22),stamps=()):
    """view: 3x3 body->camera. Returns RGBA uint8 at one pixel per unit."""
    P=np.array(S.p,'float32'); idx=np.arange(len(P)) if only is None else np.array([i for i,l in enumerate(S.lay) if l in only])
    P=P[idx].copy(); M=view.astype('float32'); t=P[:,0].astype(int)
    rot=lambda a:a@M.T
    P[:,19:22]=rot(P[:,19:22]); P[:,3:6]=rot(P[:,3:6]); P[:,6:9]=rot(P[:,6:9])
    q=t!=0; P[q,9:12]=rot(P[q,9:12])
    poly=(np.concatenate(S.poly) if S.poly else np.zeros((1,2))).astype('float32').copy(order='C')
    W,H=size; w,h=W*ss,H*ss; out=np.zeros((h*w,9),'float32'); oid=np.zeros(h*w,'int32')
    L_.render(P.copy(order='C'),len(P),poly,w,h,-foot[0]+.5/ss,H-foot[1]-.5/ss,1/ss,200,-200,LIGHT.astype('float32').copy(),out,oid)
    hit=oid>=0; lev=np.zeros(h*w,'float32'); mats=[]; mi=np.full(h*w,-1); names={}
    def reg(m):
        if id(m) not in names: names[id(m)]=len(mats); mats.append(m)
        return names[id(m)]
    N=out[:,1:4]; G0=N.copy()
    for i in np.unique(oid[hit]):   # cloth is shaded with smooth normals, so folds read as folds and not as facets
        info=S.info[idx[i]]
        if int(P[i,0])==3 and info is not None and len(info)==7:
            k=np.flatnonzero(oid==i); u=out[k,6:7]; w=out[k,7:8]; n_=(1-u-w)*info[4]+u*info[5]+w*info[6]; n_=n_@M.T; n_/=np.linalg.norm(n_,axis=1,keepdims=True)+1e-9; sg=np.sign((n_*N[k]).sum(1,keepdims=True)); N[k]=n_*np.where(sg==0,1,sg)
    dif=np.clip(N@LIGHT,0,1); hv=nrm(LIGHT+A(0,0,1)); spec=np.clip(N@hv,0,1)
    base=(.16+.84*dif*(.5+.5*out[:,4]))*(.45+.55*out[:,5])+.10*np.clip(N[:,1],-1,1)
    for i in np.unique(oid[hit]):
        k=np.flatnonzero(oid==i); m=S.m[idx[i]]; info=S.info[idx[i]]; loc=out[k,6:9]
        side=None
        if info is not None and int(P[i,0])==3 and len(info)>=4: side=((G0[k]@(M@np.asarray(info[3],'float32')))<0) if any(info[3]) else None; info=info[:3]
        if info is not None and int(P[i,0])==3: uv=np.array(info); loc=np.c_[uv[0]+loc[:,:1]*(uv[1]-uv[0])+loc[:,1:2]*(uv[2]-uv[0]),np.zeros(len(k))]
        l=base[k]*m.gain+m.bias+(m.gloss*spec[k]**22)
        mi[k]=reg(m)
        if side is not None and getattr(m,'lin',None) is not None: mi[k[side]]=reg(m.lin); l[side]=base[k][side]*m.lin.gain+m.lin.bias
        if m.pat is not None:
            r=m.pat(l,loc,N[k],info)
            if side is not None and getattr(m,'lin',None) is not None: r=(r[0],[(q_&~side,m_) for q_,m_ in r[1]]) if isinstance(r,tuple) else np.where(side,l,r)
            if isinstance(r,tuple):
                l=r[0]
                for mask,m2 in r[1]: mi[k[mask]]=reg(m2); l[mask]=(base[k][mask]*m2.gain+m2.bias+m2.gloss*spec[k][mask]**22)
            else: l=r
        lev[k]=l
    G=P[:,1].astype(int); gid=np.where(hit,G[np.maximum(oid,0)],-1)
    blk=lambda a:a.reshape(H,ss,W,ss).transpose(0,2,1,3).reshape(H,W,ss*ss)
    bm,bl,bz,bg=blk(mi),blk(lev),blk(out[:,0]),blk(gid); cov=(bm>=0).mean(2); al=cov>=.45
    n=len(mats); cnt=np.stack([(bm==i).sum(2) for i in range(n)],-1); win=cnt.argmax(-1); sel=bm==win[...,None]; c=np.maximum(sel.sum(2),1)
    L=(bl*sel).sum(2)/c; Z=(bz*sel).sum(2)/c; Z[~al]=-999
    gmode=np.zeros((H,W),int); srt=np.where(sel,bg,-1); gmode=srt.max(2)
    img=np.zeros((H,W,4),'uint8'); lv=np.zeros((H,W),int); top=np.array([len(m.r)-1 for m in mats])
    lv=np.clip((L*(top[win]+1)),0,top[win]).astype(int)
    # remove lone specks of tone
    for _ in range(2):
        nb=np.stack([np.roll(lv,d,a) for d,a in((1,0),(-1,0),(1,1),(-1,1))],-1); same=np.stack([np.roll(win,d,a) for d,a in((1,0),(-1,0),(1,1),(-1,1))],-1)==win[...,None]
        hi=np.where(same,nb,-1).max(-1); lo=np.where(same,nb,99).min(-1); ok=same.sum(-1)>=3; lv=np.where(ok&(hi>=0),np.clip(lv,lo,hi),lv)
    # inner lines: where something of another part stands clearly in front
    ln=np.zeros((H,W),bool)
    for d,a in((1,0),(-1,0),(1,1),(-1,1)):
        z2,g2,w2=np.roll(Z,d,a),np.roll(gmode,d,a),np.roll(win,d,a); ln|=al&(z2>-900)&(z2-Z>np.where(w2==win,3.2,1.5))&(g2!=gmode)
    ln&=nd.convolve(ln.astype(int),np.ones((3,3),int),mode='constant')>=3
    lv2=np.where(ln,np.maximum(0,np.minimum(lv-2,0)),lv)
    for i,m in enumerate(mats):
        k=al&(win==i); img[k,:3]=m.r[lv2[k]]
    img[al,3]=255
    for f in stamps: f(img,al,Z,lambda p:(np.asarray(p)@M.T))
    # outline outside, tinted by what it touches
    o=nd.binary_dilation(al,nd.generate_binary_structure(2,1))&~al; col=np.zeros((H,W,3)); w_=np.zeros((H,W,1))
    for d,a in((1,0),(-1,0),(1,1),(-1,1)): m_=np.roll(al,d,a)[...,None]; col+=np.roll(img[...,:3].astype(float),d,a)*m_; w_+=m_
    img[o,:3]=(np.array(ink)*.8+(col/np.maximum(w_,1))[o]*.16).clip(0,255); img[o,3]=255
    return img
def ik(a,b,l1,l2,pole):
    """middle joint for a two-bone limb"""
    d=b-a; D=np.linalg.norm(d); D2=min(max(D,abs(l1-l2)+.01),l1+l2-.05); u=nrm(d); b=a+u*D2; x=(l1*l1-l2*l2+D2*D2)/(2*D2); h=math.sqrt(max(l1*l1-x*x,0)); p=np.asarray(pole,float); p=nrm(p-u*np.dot(p,u)); return a+u*x+p*h,b
def stampimg(rows,pal):
    return [(x,y,pal[c]) for y,r in enumerate(rows) for x,c in enumerate(r) if c!='.']
