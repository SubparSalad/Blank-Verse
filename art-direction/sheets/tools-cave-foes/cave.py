"""Shared helpers for the cave foes. Everything else comes from tools-foes, which is only read, never changed.
A script gives C (camera and cell), model(pose) and ROWS: (name, detail, [poses], times). A pose is a dict; HELD(pose) is the same drawing stopped in time.
python3 <foe>.py x        quick look at every drawing, written to scratch/<key>.png
python3 <foe>.py x 0 3 7  only those rows
python3 <foe>.py          full sheet, grid, frames, timing file and clip in out/<key>"""
import sys, os
os.environ.setdefault('OMP_NUM_THREADS','1')
H_=os.path.dirname(os.path.abspath(__file__))
for d in(os.path.expanduser('~/foes'),H_+'/../tools-foes'):
    if os.path.exists(d+'/kit.py'): sys.path.append(d); break
from pal import *
import sheet, multiprocessing as mp
sheet.OUT=os.environ.get('FOE_OUT',H_+'/out/')
sind=lambda d:math.sin(math.radians(d)); cosd=lambda d:math.cos(math.radians(d))
def pol(a,l,z=0): return A(cosd(a)*l,sind(a)*l,z)
def basis(x,z):
    """frame with x along x and z as near z as it can be"""
    x=nrm(x); z=np.asarray(z,float); z=nrm(z-x*np.dot(x,z)); return np.array([x,np.cross(z,x),z]).T
def limb(n,a,b,l1,l2,pole,r,m,k=1.2,g=None,m2=None):
    """two bones from a to b; r=(root, joint, end)"""
    j,b=ik(a,b,l1,l2,pole); g=n.grp() if g is None else g; n.cone(a,j,r[0],r[1],m,k,g); n.cone(j,b,r[1],r[2],m2 or m,k,g); return j,b
def lathe(n,prof,m,k=1.5,g=None,steps=10,axis=1):
    """turned shape: prof = [(height, radius)...] along y"""
    y=[p[0] for p in prof]; q=spline([(p[0],p[1],0) for p in prof],steps); return n.chain([(0,a[0],0) for a in q],[max(a[1],.25) for a in q],m,k,g)
class BigN(N):
    """the same frame with every part drawn k times larger"""
    def __init__(s,n,k): N.__init__(s,n.S,n.o,n.R); s.k=k
    def P(s,q): return s.o+s.R@(np.asarray(q,float)*s.k)
    def cone(s,a,b,r1,r2,m,k=0,g=None): return N.cone(s,a,b,r1*s.k,r2*s.k,m,k,g)
    def ell(s,c,r,m,k=0,g=None,R=I3): r=(r,r,r) if np.isscalar(r) else r; return N.ell(s,c,tuple(x*s.k for x in r),m,k,g,R)
def HELD(p): return dict(p,_held=1)
_J={}
def _r(i): p=dict(_J['L'][i]); h=p.pop('_held',0); c=dict(_J['C']); [c.__setitem__(k,p.pop('_'+k)) for k in('yaw','pitch') if '_'+k in p]; im=render(_J['f'](p),**c); return held(im) if h else im
def draw(f,C,P):
    """many drawings side by side on four cores"""
    _J.update(L=P,f=f,C=C)
    with mp.get_context('fork').Pool(4) as p: return p.map(_r,range(len(P)),1)
def rows(f,C,R):
    L=draw(f,C,[p for r in R for p in r[2]]); o=[]; i=0
    for r in R: o.append((r[0],r[1],L[i:i+len(r[2])],r[3])); i+=len(r[2]); assert len(r[2])==len(r[3].split()),r[0]
    return o
def note(key,effects):
    """the effects a foe needs, added to its NOTE.md for whoever draws the battle effects"""
    open(sheet.OUT+key+'/NOTE.md','a').write('\n## Effects still to draw (never drawn into the body)\n'+''.join(f'- {e}\n' for e in effects))
def main(key,title,sub,f,C,R,effects=(),**kw):
    a=sys.argv[1:]
    if a[:1]==['x']:
        pick=[int(v) for v in a[1:]]; Q=[R[i] for i in pick] if pick else R; ims=[m for r in rows(f,C,Q) for m in r[2]]; n=max(len(r[2]) for r in Q) if pick else 6; print(show(ims,f'scratch/{key}.png',2 if len(ims)>8 else 3,n if pick and len(Q)>1 else min(6,len(ims))))
    else: sheet.go(key,title,sub,rows(f,C,R),C,**kw); note(key,effects)
