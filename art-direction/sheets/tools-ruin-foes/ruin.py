"""Shared parts for the ruin, haunted, old-machine and sea foes. Uses kit.py, pal.py and sheet.py from tools-foes, unchanged."""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
from pal import *
import sys, time, multiprocessing as mp
STONE=Mat('2c2a30 4a474a 716c66 979084 bcb4a0 e0d8c2',bias=.0); STONE2=Mat('282832 41434c 626669 868a86 aeb0a4 d6d6c6'); MARB=Mat('54505e 827c84 b2aaa6 d8d0c4 f2ecdc fffef4',gloss=.2,bias=.05)
MOSS=Mat('16200f 2c3c1a 4a5e26 6e8434 9aac4c',bias=.04); IVY=Mat('10200f 1e3a1a 34582a 52803a 80aa54',bias=.03); GILT=Mat('3a1e0c 6a3f14 a06c20 cc9a34 ecc65c fff0a8',gloss=.35,gain=.9); GLOWE=Mat('ff9c28 ffca58 fff0b0',bias=.5,gain=.5,glow=1); VOID=Mat('08070c 100e16 1a1722'); WAX=Mat('8a7258 bca27c e2d0a8 f8eed0 fffdf0',bias=.1)
def edges(q,h,w=.75):
    """distance-to-edge mask for a box with half sizes h, q in the box's own frame"""
    d=np.stack([np.abs(h[i]-np.abs(q[:,i])) for i in range(3)],-1); d.sort(-1); return d[:,1]<w
def block(ramp=STONE,h=(5,5,5),seed=0,w=.8,moss=0.,chip=.5,extra=None):
    """a cut stone: dark joint at the edges, tooled face, a few cracks, moss on the upward side"""
    def p(l,q,n):
        r=l+(fbm(q,.30,seed)-.5)*.22; r=np.where(noise(q,.9,seed+4)>.86,r-.16,r); e=edges(q,h,w); e2=edges(q,h,w+1.1)&~e; r=np.where(e2,r+.10,r); r=np.where(e,r-.30,r)
        if chip: r=np.where(cracks(q,.075,seed+2)<.30*chip,r-.24,r)
        L=[]
        if moss: L.append((((n[:,1]*.55+fbm(q,.22,seed+9))>1.12-moss*.5),MOSS))
        r2=(r,L)
        if extra: a,b=extra(r,q,n); r2=(a,L+b)
        return r2
    return ramp.w(p)
def bx(n,c,h,m=None,R=I3,r=.9,seed=0,**k):
    """a stone in its own frame, so its joints follow it"""
    f=n.at(c,R); f.box((0,0,0),h,r,m or block(h=h,seed=seed,**k)); return f
def leaf(n,c,d,s,m,seed=0):
    d=nrm(d); g=n.grp(); n.ell(A(*c)+d*s*.5,(s*.62,s*.42,s*.34),m,0,g,frame(d,A(0,1,.4)))
def sprig(n,pts,m,every=2,s=2.6,seed=0,stem=None,r0=.8,r1=.4):
    """a trailing stem with leaves"""
    rg=np.random.default_rng(seed); P=spline(pts,10); n.chain(P,[r0+(r1-r0)*i/10 for i in range(11)],stem or WOOD,.3)
    for i in range(1,11,every):
        for z in(1,-1): v=rg.normal(0,.35,3)+A(0,.25,.8*z); leaf(n,P[i],nrm(v+(P[min(i+1,10)]-P[i])*.2),s*rg.uniform(.8,1.15),m)
def lerp(a,b,t): return A(*a)*(1-t)+A(*b)*t
J=[]
class Ref:
    def __init__(s,i,f=None): s.i,s.f=i,f
def drawer(model,C):
    """D(**pose) only notes the drawing down; run() renders them all side by side"""
    def D(**k): J.append((model,k,C)); return Ref(len(J)-1)
    return D
def H(ref): return Ref(ref.i,held)
def work(i): m,k,C=J[i]; return render(m(k),**C)
def settle(R):
    ids=sorted({x.i for r in R for x in r[2]})
    with mp.get_context('fork').Pool(4) as P: out=dict(zip(ids,P.map(work,ids,chunksize=1)))
    return [(a,b,[x.f(out[x.i]) if x.f else out[x.i] for x in f],t) for a,b,f,t in R]
def run(key,title,kind,rows,C,fight='',effects='',rough='',cx=230,fx=440,move=-1.6,x=None,**kw):
    """python3 foe.py x : one look at every row.  a : every drawing.  nothing: full sheet, clip and notes"""
    t=time.time(); a=sys.argv[1:]
    if 'z' in a:
        w=a[a.index('z')+1:] or ['0.0']; R=rows(); R=settle([(str(k),'',[R[int(v.split('.')[0])][2][int(v.split('.')[1])]],'') for k,v in enumerate(w)]); w=[str(k)+'.0' for k in range(len(w))]; ims=[]
        for v in w: i,j=map(int,v.split('.')); m=R[i][2][j]; b=Image.fromarray(m).getbbox(); ims.append(Image.fromarray(m).crop(b))
        W=max(i.width for i in ims)+6; H=max(i.height for i in ims)+6; ims=[(lambda c,i:(c.paste(i,(3,H-3-i.height)),c)[1])(Image.new('RGBA',(W,H)),i) for i in ims]; show(ims,'scratch/z.png',z=max(3,min(8,1500//(W*min(3,len(ims))))),cols=3); return
    if 'x' in a or 'a' in a:
        R=rows(); ims=[]
        if 'x' in a: R=[(r[0],r[1],[r[2][min(len(r[2])-1,1 if r[0].startswith(('Attack','Move')) else (2 if r[0].startswith(('Warning','Defeated')) else 0))]],r[3]) for r in R]
        for r in settle(R): ims+=r[2]
        print(tight(ims,'scratch/%s.png'%key,2 if 'a' in a else 3),len(ims),'drawings',round(time.time()-t,1),'s'); return
    import sheet; R=settle(rows()); sheet.go(key,title,kind+'. First pass, free method. # drawings.',R,C,rough=rough,move=move,fx=fx,cx=cx,**kw)
    f=sheet.OUT+key+'/NOTE.md'; s=open(f).read().rstrip()+'\n'
    if fight: s+='\n## How it fights\n'+fight.strip()+'\n'
    if effects: s+='\n## Effects it needs, on their own layer (for "Draw battle effects")\n'+effects.strip()+'\n'
    open(f,'w').write(s)
    if 'ship' in a: sheet.ship(key); print('shipped',key)
    print(round(time.time()-t,1),'s')

def tight(ims,out,z,W=1500):
    """drawings packed in rows on one common ground line"""
    ims=[Image.fromarray(i) for i in ims]; bs=[i.getbbox() for i in ims]; bot=max(b[3] for b in bs); top=min(b[1] for b in bs); h=(bot-top+4)*z; x=y=0; pos=[]
    for i,b in zip(ims,bs):
        w=(b[2]-b[0]+8)*z
        if x+w>W: x=0; y+=h
        pos.append((x,y)); x+=w
    S=Image.new('RGB',(W,y+h),(150,160,150))
    for i,b,(u,v) in zip(ims,bs,pos): c=i.crop((b[0],top,b[2],bot)); c=c.resize((c.width*z,c.height*z),0); S.paste(c,(u,v),c)
    S.save(out); return S.size
