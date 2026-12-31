"""Travel kit: boats, carts and harness. Uses the foes kit (tools-foes/kit.py, pal.py) for parts and light, with its own copy of the renderer that knows boat hulls.
Units are pixels at zoom 1 (Caz is 90 tall). x forward, y up, z to the viewer when the thing faces right. For boats y=0 is the water, for carts the ground.
shot(S) gives a Buf (colours, depth, own coordinates) that can be mixed with people or cut into a back and a front layer; done(buf) adds the outline."""
import sys,os; HERE_=os.path.dirname(os.path.abspath(__file__))
for d_ in('../tools-foes','../tools-farm-animals'): sys.path.append(os.path.join(HERE_,d_))
from pal import *; import ctypes
L3=ctypes.CDLL(HERE_+'/lib/libsdf3.so'); L3.render.argtypes=[FP,ctypes.c_int,FP,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*5+[FP,FP,IP]
CAM=15
# ---------------------------------------------------------------- hulls
def smooth(xs,ys,x):
    """monotone cubic through key points"""
    xs,ys=np.asarray(xs,float),np.asarray(ys,float); h=np.diff(xs); d=np.diff(ys)/h; m=np.zeros(len(xs)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(xs)-1): m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    i=np.clip(np.searchsorted(xs,x)-1,0,len(xs)-2); t=np.clip((x-xs[i])/h[i],0,1); a,b=ys[i],ys[i+1]
    return a*(1+2*t)*(1-t)**2+m[i]*h[i]*t*(1-t)**2+b*t*t*(3-2*t)+m[i+1]*h[i]*t*t*(t-1)
class Hull:
    """stations: rows of (x, half breadth, keel, sheer, z power, y power)"""
    def __init__(s,rows,n=49): K=np.array(rows,float); s.x0,s.x1=K[0,0],K[-1,0]; s.xs=np.linspace(s.x0,s.x1,n); s.T=np.stack([smooth(K[:,0],K[:,i],s.xs) for i in range(1,6)],1); s.n=n
    def at(s,x): x=np.asarray(x,float); return [np.interp(x,s.xs,s.T[:,i]) for i in range(5)]
    def sheer(s,x): return s.at(x)[2]
    def keel(s,x): return s.at(x)[1]
    def half(s,x,y=None):
        hb,k,sy,m,q=s.at(x)
        if y is None: return hb
        t=np.clip(1-(np.asarray(y,float)-k)/(sy-k),0,1); return hb*np.clip(1-t**q,0,1)**(1/m)
    def put(s,n,m,mode='shell',th=2.,par=0.,g=None):
        t=np.zeros((s.n,6)); t[:,:5]=s.T; md=dict(shell=0,solid=1,deck=2,floor=3,rim=4)[mode]; S=n.S; st=S.pn; S.poly.append(t.reshape(-1,2)); S.pn+=s.n*3; c=n.P((0,0,0)); Q=n.R
        r=max(math.hypot(x,max(abs(k),abs(sy)),hb)+abs(par)*(md!=3)+th for x,(hb,k,sy,_,_) in zip(s.xs,s.T)); return S.add(6,[*c,*Q[:,0],*Q[:,1],st,s.n,s.x0,s.x1,th,md,par],c,r+2,m,0,g,n.fr)
def rnd(i,s=0): v=np.sin(np.asarray(i,float)*127.1+s*311.7)*43758.5453; return v-np.floor(v)
def grain(a,b,s=0): """long streaks along a"""; return noise(np.stack([a*.10,b*.9,b*0+s*7.3],-1),1.,s)-.5
def planked(H,out,inn=None,n=6,bands=(),seed=0,L=46,rib=11,joint=1,line=.20,y0=None):
    """lapstrake or carvel planking that follows the sheer. bands: (from share, to share, Mat) counted from the keel up"""
    inn=inn or out
    def p(l,q,nn):
        x,y,z=q[:,0],q[:,1],q[:,2]; hb,k,sy,_,_=H.at(np.clip(x,H.x0,H.x1)); h=np.maximum(sy-k,1); t=(y-k)/h; f=t*n; i=np.floor(f); u=f-i; px=h/n
        ins=nn[:,2]*z<-.02; stern=np.abs(nn[:,0])>.9
        r=l+(rnd(i,seed)-.5)*.13+grain(x,y,seed)*.17
        r=np.where(u*px<.95,r-line,r); r=np.where((1-u)*px<.8,r+.07,r)                       # each board throws a line of shade on the next one down
        if joint: xj=(x+rnd(i,seed+3)*L)%L; r=np.where((xj<.8)&~stern,r-line*.85,r); r=np.where((np.abs(xj-3)<.7)&(np.abs(u*px-px*.5)<.7)&~stern,r-line*.6,r)
        r=np.where(ins,r-.06,r); rb=np.abs((x%rib)-rib/2)<1.5; r=np.where(ins&rb,r+.16,r); r=np.where(ins&(np.abs((x%rib)-rib/2+2.0)<.7),r-.16,r)
        M=[(ins,inn)]; 
        for a,b,m in bands: M.append(((t>=a)&(t<b)&~ins,m))
        return _multi(r,l,M)
    return out.w(p)
def _multi(r,l,M):
    """like (level,[(mask,Mat)]) but the painted detail in r is kept on every material"""
    return (r,[(k,m,r-l) for k,m in M])
def boards(m,w=5,ax=0,ln=2,L=40,seed=0,line=.2,amt=.13,nails=True,off=0):
    """flat planking: boards of width w stacked along axis ax, running along axis ln"""
    def p(l,q,n):
        a,b=q[:,ax]+off+200,q[:,ln]; i=np.floor(a/w); u=(a/w-i)*w; r=l+(rnd(i,seed)-.5)*amt*2+grain(b,a,seed)*.18; r=np.where(u<.85,r-line,r); j=(b+rnd(i,seed+3)*L)%L
        if L<900: r=np.where(j<.75,r-line*.8,r)
        if nails: r=np.where((np.abs(j-2.6)<.6)&(np.abs(u-w/2)<.6),r-line*.7,r)
        return r
    return m.w(p)
def woodgrain(m,ax=0,amt=.16,seed=0): return m.w(lambda l,q,n:l+grain(q[:,ax],q[:,(ax+1)%3]+q[:,(ax+2)%3],seed)*amt*2)
def cloth(m,folds=0,amt=.06,seams=None,seed=0,ax=2): 
    def p(l,q,n):
        r=l+(fbm(q,.12,seed)-.5)*amt*2
        return r
    return m.w(p)
# ---------------------------------------------------------------- picture with depth
class Buf:
    def __init__(s,img,al,Z,q,foot): s.img,s.al,s.Z,s.q,s.foot=img,al,Z,q,foot
    def copy(s):
        b=Buf(s.img.copy(),s.al.copy(),s.Z.copy(),None if s.q is None else s.q.copy(),s.foot); b.own=getattr(s,'own',None); return b
def shot(S,yaw=10,pitch=CAM,size=(240,160),foot=(120,30),ss=4,line=(3.2,1.5),zoom=1.,water=None,cover=.42,own=None,specks=2):
    """own: (o,R) frame whose coordinates are kept per pixel, for the front and back layers. water: height of the water, everything under it is hidden"""
    if isinstance(S,N): S=S.S
    M=rx(pitch)@ry(-yaw); P=np.array(S.p,'float32').copy(); t=P[:,0].astype(int); Mf=M.astype('float32')
    for c in(19,3,6): P[:,c:c+3]=P[:,c:c+3]@Mf.T
    q=t!=0; P[q,9:12]=P[q,9:12]@Mf.T
    k6=t==6; P[k6,9:12]=np.array(S.p,'float32')[k6,9:12]@Mf.T
    poly=(np.concatenate(S.poly) if S.poly else np.zeros((1,2))).astype('float32').copy(order='C'); W,H=size; w,h=W*ss,H*ss; out=np.zeros((h*w,9),'float32'); oid=np.zeros(h*w,'int32'); x0,y0=(-foot[0]+.5/ss)/zoom,(H-foot[1]-.5/ss)/zoom; sp=1/(ss*zoom)
    L3.render(P.copy(order='C'),len(P),poly,w,h,x0,y0,sp,900,-900,LIGHT.astype('float32').copy(),out,oid)
    K=np.flatnonzero(oid>=0); o=out[K]; pc=np.stack([x0+(K%w)*sp,y0-(K//w)*sp,o[:,0]],-1); pb=pc@M
    if water is not None: k=pb[:,1]>=water; K,o,pc,pb=K[k],o[k],pc[k],pb[k]
    I=oid[K]; Nn=o[:,1:4].astype(float); hv=nrm(LIGHT+A(0,0,1)); dif=np.clip(Nn@LIGHT,0,1); spec=np.clip(Nn@hv,0,1); base=(.16+.84*dif*(.5+.5*o[:,4]))*(.45+.55*o[:,5])+.10*np.clip(Nn[:,1],-1,1); nb_=Nn@M
    mats=[]; names={}; lev=np.zeros(len(K)); mi=np.zeros(len(K),int)
    def reg(m):
        if id(m) not in names: names[id(m)]=len(mats); mats.append(m)
        return names[id(m)]
    order=np.argsort(I,kind='stable'); ids,starts=np.unique(I[order],return_index=True)
    for i,k in zip(ids,np.split(order,starts[1:])):
        m=S.m[i]; oo,R=S.fr[i]; l=base[k]*m.gain+m.bias+m.gloss*spec[k]**22; mi[k]=reg(m)
        if m.pat is not None:
            r=m.pat(l,(pb[k]-oo)@R,nb_[k]@R)
            if isinstance(r,tuple):
                l=np.array(r[0],float)
                for x in r[1]: mk,m2=x[0],x[1]; ex=x[2][mk] if len(x)>2 else 0; mi[k[mk]]=reg(m2); l[mk]=base[k][mk]*m2.gain+m2.bias+m2.gloss*spec[k][mk]**22+ex
            else: l=r
        lev[k]=l
    tint=np.zeros((len(K),4))
    for c,rad,st,col in S.glow:
        d=c@M.T-pc; D=np.linalg.norm(d,axis=1)+1e-6; f=st*np.clip(1-D/rad,0,1)**1.4*(.35+.65*np.clip((Nn*d).sum(1)/D,0,1)); lev+=f*.55; tint[:,:3]+=f[:,None]*col; tint[:,3]+=f
    G=P[I,1].astype(int); px=(K//w//ss)*W+(K%w)//ss; npx=W*H; n=max(len(mats),1)
    cnt=np.bincount(px*n+mi,minlength=npx*n).reshape(npx,n); tot=cnt.sum(1); al=(tot/(ss*ss)>=cover); win=cnt.argmax(1); sel=mi==win[px]; c=np.maximum(np.bincount(px[sel],minlength=npx),1)
    av=lambda v:np.bincount(px[sel],v[sel],npx)/c
    L_a=av(lev); Z=av(o[:,0]); Z[~al]=-9999; gm=np.full(npx,-1); np.maximum.at(gm,px[sel],G[sel]); R2=lambda a:a.reshape(H,W); al,win,L_a,Z,gm=map(R2,(al,win,L_a,Z,gm))
    qq=None
    if own is not None: ql=(pb-own[0])@own[1]; qq=np.stack([av(ql[:,i]).reshape(H,W) for i in range(3)],-1)
    top=np.array([len(m.r)-1 for m in mats] or [0]); lv=np.clip(L_a*(top[win]+1),0,top[win]).astype(int); D4=((1,0),(-1,0),(1,1),(-1,1))
    for _ in range(specks):
        nb=np.stack([np.roll(lv,d,a) for d,a in D4],-1); same=np.stack([np.roll(win,d,a) for d,a in D4],-1)==win[...,None]; hi=np.where(same,nb,-1).max(-1); lo=np.where(same,nb,99).min(-1); ok=same.sum(-1)>=3; lv=np.where(ok&(hi>=0),np.clip(lv,lo,hi),lv)
    ln=np.zeros((H,W),bool)
    for d,a in D4: z2,g2,w2=np.roll(Z,d,a),np.roll(gm,d,a),np.roll(win,d,a); ln|=al&(z2>-9000)&(z2-Z>np.where(w2==win,*line))&(g2!=gm)
    emis=np.array([m.glow for m in mats] or [0])[win]>0; lv2=np.where(ln&~emis,np.maximum(0,np.minimum(lv-2,0)),lv); img=np.zeros((H,W,4),'uint8')
    for i,m in enumerate(mats): k=al&(win==i); img[k,:3]=m.r[lv2[k]]
    img[al,3]=255
    if S.glow:
        T=(np.bincount(px,tint[:,3],npx)/(ss*ss)).reshape(H,W); C=np.stack([np.bincount(px,tint[:,i],npx) for i in range(3)],-1).reshape(H,W,3)/(ss*ss)/np.maximum(T,1e-4)[...,None]; f=np.clip(np.floor(T*5)/5,0,.8)*.55; f=np.where(emis,0,f)[...,None]; b=img[...,:3].astype(float); lum=b.max(-1,keepdims=True)/255; img[...,:3]=np.where(al[...,None],np.clip(b*(1-f)+C*(.25+.85*lum)*f,0,255),0)
    for c,nv,rows,pal,tol,an in S.st:
        cc=c@M.T
        if (nv@M.T)[2]<.25: continue
        ax,ay=an or (len(rows[0])/2,len(rows)/2); X,Y=int(round(cc[0]*zoom+foot[0]-ax)),int(round(H-foot[1]-cc[1]*zoom-ay))
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                x,y=X+i,Y+j
                if ch!='.' and 0<=x<W and 0<=y<H and al[y,x] and Z[y,x]<cc[2]+tol: v=pal[ch]; img[y,x,:3]=[int(v[z:z+2],16) for z in(0,2,4)]
    for f in S.fn: f(img,al,Z,lambda v:np.asarray(v,float)@M.T,zoom,foot)
    b=Buf(img,al,Z,qq,foot); b.own=own; b.M=M; b.zoom=zoom; b.px=lambda p:(lambda c:(c[0]*zoom+foot[0],H-foot[1]-c[1]*zoom,c[2]))(M@np.asarray(p,float)); return b
def done(b,ink=(26,16,22)):
    """the tinted outline round the outside"""
    img,al=b.img.copy(),b.al; o=nd.binary_dilation(al,nd.generate_binary_structure(2,1))&~al; col=np.zeros(al.shape+(3,)); w_=np.zeros(al.shape+(1,))
    for d,a in((1,0),(-1,0),(1,1),(-1,1)): m_=np.roll(al,d,a)[...,None]; col+=np.roll(img[...,:3].astype(float),d,a)*m_; w_+=m_
    img[o,:3]=(np.array(ink)*.8+(col/np.maximum(w_,1))[o]*.16).clip(0,255); img[o,3]=255; return img
def mix(a,b,dx=0,dy=0,dz=0,edge=2.2):
    """put b (a person) into a, whichever stands nearer wins, with a dark line where one passes in front of the other. dx,dy: pixels right and down"""
    r=a.copy(); H,W=a.al.shape; h,w=b.al.shape; X0,Y0=max(0,dx),max(0,dy); X1,Y1=min(W,dx+w),min(H,dy+h); s=(slice(Y0,Y1),slice(X0,X1)); t=(slice(Y0-dy,Y1-dy),slice(X0-dx,X1-dx))
    who=np.zeros((H,W),int); who[a.al]=1; k=b.al[t]&(b.Z[t]+dz>a.Z[s]); r.img[s][k]=b.img[t][k]; r.Z[s][k]=(b.Z[t]+dz)[k]; r.al[s]|=b.al[t]; who[s][k]=2; ln=np.zeros((H,W),bool)
    for d,x in((1,0),(-1,0),(1,1),(-1,1)): z2,w2=np.roll(r.Z,d,x),np.roll(who,d,x); ln|=r.al&(w2>0)&(w2!=who)&(z2-r.Z>edge)
    r.img[ln,:3]=(r.img[ln,:3]*.32+np.array((20,11,15))*.68).astype('uint8'); return r
def front(b,test):
    """only the part of the picture that stands in front of a person: test(x,y,z) in the thing's own coordinates"""
    k=b.al&test(b.q[...,0],b.q[...,1],b.q[...,2]); im=done(b).copy(); o=nd.binary_dilation(k,nd.generate_binary_structure(2,1))&~b.al; keep=k|o; im[~keep]=0; return im
def lap(b,t=0,col=('e9f3ee','9cc3c4'),seed=0,deep=2):
    """the broken line of light water round a hull, on its own layer. t is the drawing number"""
    H,W=b.al.shape; r=np.zeros((H,W,4),'uint8'); b.wy=None if b.q is None else (b.q@b.own[1].T+b.own[0])[...,1]; c=[np.array([int(x[i:i+2],16) for i in(0,2,4)]) for x in col]
    for x in range(W):
        ys=np.flatnonzero(b.al[:,x])
        if not len(ys): continue
        y=ys[-1]
        if b.wy is not None and b.wy[y,x]>3.2: continue          # only where something really meets the water, not under a lifted oar
        for d in range(1,deep+1):
            v=noise(np.array([[(x+t*5*(1 if d%2 else -1))*.16,d*2.1+t*.7,seed]]),1.,seed)[0]
            if v>.40+.10*d and y+d+1<H: r[y+d+(1 if d>1 else 0),x]=[*c[0 if d==1 else 1],255]
    return r
