"""Wild animals: one bendy backbone, short legs that find the ground by themselves, a head, a tail. Fits rabbits, squirrels, otters, seals, fish.
Model units are free; `zoom` brings them down to game pixels. Models face RIGHT: x forward, y up, z to the viewer. Soles at y=0."""
from pal import *
from quad import locks
import wlay
DN,SD,TQ,UP=78,16,34,-102       # facing us, to the right, turned a little to us, away
TOE=Mat('1c1416 33282a 54464a 7c6c6c')
class SN(N):
    """a part frame with its own scale: bigger heads for the young ones, one head for two sizes"""
    def __init__(s,S,o,R,k): super().__init__(S,o,R); s.k=k
    def P(s,q): return s.o+s.R@(np.asarray(q,float)*s.k)
    def inv(s,q): return s.R.T@(np.asarray(q,float)-s.o)/s.k
    def at(s,o=(0,0,0),R=I3): return SN(s.S,s.P(o),s.R@R,s.k)
    def cone(s,a,b,r1,r2,m,k=0,g=None): return super().cone(a,b,r1*s.k,r2*s.k,m,k*s.k,g)
    def ell(s,c,r,m,k=0,g=None,R=I3): return super().ell(c,np.array([r]*3 if np.isscalar(r) else r)*s.k,m,k*s.k,g,R)
    def box(s,c,h,r,m,k=0,g=None,R=I3): return super().box(c,np.array(h)*s.k,r*s.k,m,k*s.k,g,R)
    def ring(s,c,ax,rad,r,m,e=1,k=0,g=None,x=(1,0,0)): return super().ring(c,ax,rad*s.k,r*s.k,m,e,k*s.k,g,x)
    def plate(s,c,R,poly,h,r,m,k=0,g=None): return super().plate(c,R,np.asarray(poly,float)*s.k,h*s.k,r*s.k,m,k*s.k,g)
    def tri(s,a,b,c,r,m,k=0,g=None): return super().tri(a,b,c,r*s.k,m,k*s.k,g)
class Spine:
    """smooth tube of rounded slices. Painted patterns get q = (distance from the rump, height over the backbone, side)"""
    def __init__(s,n,pts,rad,mat,m=11,k=2.2,g=None,up='back',roll=0,cap=1.):
        P=[A(*p) if len(p)==3 else A(p[0],p[1],0) for p in pts]; R=[(r,r) if np.isscalar(r) else r for r in rad]; s.g=n.grp() if g is None else g
        X=spline(P,m); Ra=spline([A(a,b,0) for a,b in R],m); s.X=X; s.Ra=Ra; T=[nrm(X[min(i+1,m)]-X[max(i-1,0)]) for i in range(m+1)]; d=[0]
        for i in range(m): d.append(d[-1]+np.linalg.norm(X[i+1]-X[i]))
        s.d=d; s.L=d[-1]; s.F=[]
        for i in range(m+1):
            t=T[i]
            if up=='back': u=np.cross(A(0,0,1),t); u=nrm(u) if np.linalg.norm(u)>.15 else A(0,1,0)
            else: u=A(0,1,0)
            u=nrm(u-t*np.dot(u,t)); z=np.cross(t,u); Q=np.array([t,u,z]).T@rx(roll); s.F.append(Q)
            seg=(s.L/m); f=n.at(X[i]-Q@A(d[i],0,0),Q); e=max(seg*1.35,min(Ra[i][0],Ra[i][1])*(.92 if 0<i<m else cap)); f.ell((d[i],0,0),(e,Ra[i][0],Ra[i][1]),mat,k,s.g)
        s.n=n; s.m=m
    def at(s,u,o=(0,0,0)):
        """frame at share u of the way from rump to head, moved by o in units of the body's own radius there"""
        i=int(round(np.clip(u,0,1)*s.m)); r=s.Ra[i]; return s.n.at(s.X[i]+s.F[i]@A(o[0],o[1]*r[0],o[2]*r[1]),s.F[i])
    def p(s,u,o=(0,0,0)): i=int(round(np.clip(u,0,1)*s.m)); r=s.Ra[i]; return s.X[i]+s.F[i]@A(o[0],o[1]*r[0],o[2]*r[1])
P0=dict(dx=0,dy=0,dz=0,rot=0,roll=0,hp=0,hy=0,hr=0,ear=0,eye='open',jaw=0,tail=0,tk=0,puff=0,hold=None,broll=0,up='back',face=0)
class Crit:
    rad=(9,8.5,7,5); mat=None; leg=None; paw=None
    shn=(9,8); shr=(2.6,2.0,1.6); thn=(9,8); thr=(5,2.6,1.7); thigh=(7.5,6.5,3.6); fw,hw=3.6,5.0; hfoot=(8,1.7,1.4); ffoot=(3.2,1.6,1.5); uf,uh=.72,.10; of,oh=(0,-.35,.55),(1,-.15,.62); kk=2.2; spm=11
    fp=(-1,.25,0); hpole=(1,.45,.12); hold=None
    cell=(80,72); gp=(38,12); zoom=.6; ln=(2.6,1.4); pitch=12; cap=1.
    stand={}; hk=1.
    def head(s,h,q): pass
    def tailf(s,sp,q): pass
    def extra(s,n,sp,h,q): pass
    def build(s,p):
        q=dict(P0); q.update(s.stand); q.update(p); n=N().at((q['dx'],q['dy'],q['dz']),q['R'] if q.get('R') is not None else rz(q['rot'])@rx(q['roll'])); q['n']=n; hd=A(*q['hd']) if len(q['hd'])==3 else A(*q['hd'],0)
        sp=Spine(n,list(q['sp'])+[hd],q.get('rad',s.rad),s.mat,m=s.spm,k=s.kk,up=q['up'],roll=q['broll'],cap=s.cap); q['spine']=sp
        for k,z,fr in(('FN',1,1),('HN',1,0),('FF',-1,1),('HF',-1,0)):
            f=q.get(k)
            if f is None: continue
            f=list(f)+[0]*(3-len(f)); w=(s.fw if fr else s.hw)*z; P=A(f[0],f[1],f[3] if len(f)>3 else w); m=s.leg or s.mat; pm=s.paw or m; g=n.grp()
            if fr:
                o=s.of; rt=sp.p(s.uf,(o[0],o[1],o[2]*z)); a=math.radians(f[2]); toe=A(math.cos(a),math.sin(a),0); an=P-toe*s.ffoot[0]*.35+A(0,s.ffoot[1],0); el,an=ik(rt,an,*s.shn,s.fp); r=s.shr
                n.cone(rt,el,r[0]*1.25,r[1]*1.1,m,2,g); n.cone(el,an,r[1],r[2],m,1.2,g); n.cone(an,an+toe*s.ffoot[0],s.ffoot[1],s.ffoot[2],pm,.8,g)
            else:
                o=s.oh; rt=sp.p(s.uh,(o[0],o[1],o[2]*z)); a=math.radians(f[2]); toe=A(math.cos(a),math.sin(a),0); an=P+A(0,s.hfoot[1],0); kn,an=ik(rt,an,*s.thn,s.hpole); r=s.thr; T=s.thigh; d=nrm(kn-rt); c=rt+(kn-rt)*.46
                n.ell(c,(max(T[0],np.linalg.norm(kn-rt)*.62),T[1],T[2]),m,1.6,g,aim(np.cross(A(0,0,1),d),d)); n.cone(kn,an,r[1],r[2],m,1.6,g); n.cone(an,an+toe*s.hfoot[0],s.hfoot[1],s.hfoot[2],pm,.8,g)
        H=n.at(hd,ry(-q['hy']-q['face'])@rz(q['hp'])@rx(q['hr'])); h=SN(H.S,H.o,H.R,q.get('hk',s.hk)); h.front=q['face']>0; q['h']=h; s.head(h,q); s.tailf(sp,q); s.extra(n,sp,h,q); return n
    def D(s,yaw=SD,cam=None,post=None,**k):   # `cam` is the camera's tilt; `pitch` in k is the animal's own
        if 60<yaw<90: k=dict(dict(face=min(16,90-yaw)),**k)
        def f():
            im=render(s.build(k),yaw=yaw,pitch=s.pitch if cam is None else cam,size=s.cell,foot=s.gp,zoom=s.zoom,flip=False,line=s.ln); return post(im) if post else im
        return f
CLIMB=np.array([[0,0,1.],[1,0,0],[0,1,0]]); DOWN=np.array([[0,0,-1.],[-1,0,0],[0,1,0]])   # on a trunk, back to us: head up, head down
def sea(y=0):
    """hide everything under the water line, `y` pixels above the ground point. The splash itself is an effect layer"""
    def f(im,gp=None):
        a=im.copy(); H=a.shape[0]; a[H-f.gp-y:]=0; return a
    f.gp=12; return f
def cut(gp,y=0):
    def f(im): a=im.copy(); a[a.shape[0]-gp[1]-y:]=0; return a
    return f
def chain2(*fs):
    def f(im):
        for g in fs: im=g(im)
        return im
    return f
def ear(h,a,d,L,w,m,inner=None,bend=(0,0,0),side=1):
    a,d=A(*a),nrm(A(*d)); b=A(*bend); p=[a,a+d*L*.35,a+d*L*.7+b*.5,a+d*L+b]; h.chain(p,[w*.8,w,w*.8,w*.25],m,.5)
    if inner: f=nrm(A(.85,.1,.6*side)); f=nrm(f-d*np.dot(f,d)); h.chain([p[0]+f*w*.62+d*L*.08,p[1]+f*w*.62,p[2]+f*w*.5],[w*.42,w*.5,w*.2],inner,.3)
def dot(h,pos,out,rows,pal,tol=3,both=True):
    for z in((1,-1) if both else (1,)): h.stamp(A(pos[0],pos[1],pos[2]*z),A(out[0],out[1],out[2]*z),rows,pal,tol)
EK='17100f'
def eye2(h,pos,out,kind,w='fff8e8',k=EK,lid=None,tol=3):
    """dark animal eye, two pixels wide with one pixel of light. Shut is a lid line"""
    R={'open':['wk','kk'],'shut':['..','kk'],'wide':['wkk','kkk','kkk'],'half':['ll','kk'],'happy':['kk','..'],'big':['wk.','kkk','kkk']}[kind]
    if getattr(h,'front',0): pos=(pos[0]+pos[2]*.22,pos[1],pos[2]*.80); out=(1,.1,.35)
    dot(h,pos,out,R,{'w':w,'k':k,'l':lid or k},tol)
def go(key,title,crit,rows,colour,note='',groups=None,look=None):
    """`python3 x.py key x` first drawing of every row enlarged; `x all` all of them; without x, the finished sheet in out/"""
    import sys
    a=sys.argv[1:]
    ks=[k for k in a if k not in('x','all') and not k.isdigit()]
    if ks and key not in ks: return
    R=rows(crit)
    if 'x' in a:
        only=[int(i) for i in a if i.isdigit()]; R=[r for i,r in enumerate(R) if not only or i in only]
        fs=[f for n,P,_ in R for f in (P if ('all' in a or only) else P[:1])]; im=wlay.pool(fs); it=iter(im); rows_=[[next(it) for _ in (P if ('all' in a or only) else P[:1])] for n,P,_ in R]; print(key,len(fs),view(rows_ if ('all' in a or only) else [im],f'scratch/{key}.png',int(os.environ.get('Z','5')),crit.gp))
    else: wlay.make(R,key,title,colour,crit.cell,crit.gp,note=note,groups=groups)

def view(rows_,out,z,gp,W=1560):
    """quick look: each row cropped to its own figures, flowing left to right, a line at the ground"""
    B=[]
    for F in rows_:
        bb=[Image.fromarray(a).getbbox() or (0,0,1,1) for a in F]; H=F[0].shape[0]; y0=min(b[1] for b in bb)-1; y1=max(max(b[3] for b in bb),H-gp[1])+1
        for i,(a,b) in enumerate(zip(F,bb)): B.append((Image.fromarray(a).crop((b[0]-1,y0,b[2]+1,y1)),(H-gp[1]-y0),i==0))
    x=y=0; L=[[]]
    for b,g,first in B:
        w=b.width*z+(10 if first else 2)
        if x+w>W: L.append([]); x=0
        L[-1].append((x+(8 if first else 0),b,g)); x+=w
    hs=[(max(g for _,_,g in l),max(b.height-g for _,b,g in l)) for l in L]; I=Image.new('RGB',(W,sum((a+c)*z+8 for a,c in hs)),(150,160,150)); d=wlay.ImageDraw.Draw(I); y=0
    for l,(a,c) in zip(L,hs):
        for x,b,g in l: j=b.resize((b.width*z,b.height*z),0); d.line((x,y+a*z,x+b.width*z,y+a*z),fill=(120,130,118)); I.paste(j,(x,y+(a-g)*z),j)
        y+=(a+c)*z+8
    I.save(out); return I.size
