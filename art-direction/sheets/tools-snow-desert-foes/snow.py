"""Shared helpers for the snow and desert foes. Everything else comes from tools-foes and tools-wild-foes, which are only read, never changed."""
import sys, os
S_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S_+'/../tools-wild-foes')
from wild import *
sheet.OUT=os.environ.get('FOE_OUT',S_+'/out/')
ICE=Mat('1c3a5c 3a6a92 6ea2c0 a4cfdc d6eef0 ffffff',gloss=.35,bias=.04); SNOW=Mat('5c7096 8ea4c4 bccfe0 e2ecf2 fbfdfc ffffff',bias=.10,pat=lambda l,q,n:l+(noise(q,.7,4)-.5)*.10)
def lerp(a,b,t): return a+(b-a)*t
def step(x,a,b): return np.clip((x-a)/(b-a),0,1)
def ribbon(n,pts,w,m,up=(0,0,1),k=14,taper=.5,curl=.18,th=.5,tw=None,fray=0,g=None,seed=1):
    """a long flat leaf or cloth band. pts control its middle line, up is the direction of its width, tw twists it along the way (degrees),
    fray splits the last part into that many strips"""
    P=spline(pts,k); W=[]
    for i,p in enumerate(P):
        t=i/k; T=nrm(P[min(i+1,k)]-P[max(i-1,0)]); u=np.asarray(up(t) if callable(up) else up,float); u=nrm(u-T*np.dot(T,u)); N_=np.cross(T,u); a=math.radians(np.interp(t,np.linspace(0,1,len(tw)),tw) if tw else 0); u2=u*math.cos(a)+N_*math.sin(a); N2=np.cross(T,u2); ww=w*(1-(1-taper)*t**1.5); W.append((p,u2,N2,ww))
    e=k if not fray else int(k*.62); G=[[p-u*x+N_*x*curl,p-N_*x*curl*.35,p+u*x+N_*x*curl] for p,u,N_,x in W[:e+1]]; g=n.sheet(G,th,m,.3,g)
    if fray:
        r=np.random.default_rng(seed)
        for j in range(fray):
            c=(j+.5)/fray*2-1; hw=1/fray*.92; L=[]; end=int(k-r.integers(0,3)); off=r.uniform(-1,1)*w*.35; o2=r.uniform(-1,1)*w*.30
            for i in range(e,end+1): p,u,N_,x=W[i]; t=(i-e)/max(1,k-e); q=p+u*(c*x*(1+t*.35)+off*t*t)+N_*(o2*t*t+abs(c)*x*curl); h=hw*x*(1-.75*t); L.append([q-u*h,q+u*h])
            if len(L)>1: n.sheet(L,th*.9,m,.2)
    return P
def quick(F,z=3,cols=4,out='scratch/s.png'):
    a=[f for f in F]; return show(a,out,z,cols)
def check(key):
    """no drawing may touch its cell's edge, sink far under the ground line or be empty; times must match the drawings"""
    import json; d=sheet.OUT+key; m=json.load(open(d+f'/{key}.json')); W,H=m['cell']; g=m['ground_point'][1]; bad=[]; n=0
    for r in m['rows']:
        for f in r['frames']:
            a=np.asarray(Image.open(d+'/frames/'+f).convert('RGBA')); al=a[...,3]>0; n+=1
            if not al.any(): bad.append((f,'empty')); continue
            y=np.flatnonzero(al.any(1)); x=np.flatnonzero(al.any(0))
            if x[0]<1 or x[-1]>W-2 or y[0]<1 or y[-1]>H-2: bad.append((f,'edge'))
            if H-1-y[-1]<g-11: bad.append((f,'under ground by %d'%(g-(H-1-y[-1]))))
        if len(r['frames'])!=len(r['times'].split()): bad.append((r['name'],'times do not match'))
    print(key,n,'drawings','OK' if not bad else bad)
def main(key,title,sub,rows,C,note='',bg=('bgstrand',(1,1,1),.92),seq=None,move=-2.0,fx=430,cx=230,sink=0,**kw):
    """python3 foe.py x : every drawing. python3 foe.py x 0 3 5 : only those rows. python3 foe.py : full sheet, clip and check, in out/"""
    if 'x' in sys.argv:
        R=rows(); w=[int(a) for a in sys.argv[sys.argv.index('x')+1:]]; R=[R[i] for i in w] if w else R; n=max(len(r[2]) for r in R); F=[f for r in R for f in r[2]]
        x0=min(np.flatnonzero((f[...,3]>0).any(0))[0] for f in F); x1=max(np.flatnonzero((f[...,3]>0).any(0))[-1] for f in F); y0=min(np.flatnonzero((f[...,3]>0).any(1))[0] for f in F); y1=max(np.flatnonzero((f[...,3]>0).any(1))[-1] for f in F)
        blank=np.zeros_like(F[0]); G=[f for r in R for f in r[2]+[blank]*(n-len(r[2]))]; G=[f[max(0,y0-2):y1+3,max(0,x0-2):x1+3] for f in G]; print(len(F),G[0].shape,show(G,'scratch/'+key+'.png',2,n,(196,186,170)))
    else:
        R=rows(); C2=dict(C,foot=(C['foot'][0],C['foot'][1]-sink)) # sink: a big figure's near feet stand this far in front of the line
        r=sheet.go(key,title,sub,R,C2,rough='',bg=bg,do=seq is None,**({'move':move,'fx':fx,'cx':cx} if seq is None else {}))
        if seq is not None: sheet.clip(key,R,(C2['size'][0]-C2['foot'][0],C2['foot'][1]),seq,bg=bg,fx=fx,cx=cx)
        if note: open(sheet.OUT+key+'/NOTE.md','a').write('\n'+note.strip()+'\n')
        check(key)
