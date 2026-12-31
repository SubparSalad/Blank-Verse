"""Shared helpers for the wilderness foes. Everything else comes from tools-foes, which is only read, never changed."""
import sys, os
H_=os.path.dirname(os.path.abspath(__file__))
for d in(H_+'/../foes',H_+'/../tools-foes'):
    if os.path.exists(d+'/kit.py'): sys.path.insert(0,d); break
from pal import *
from quad import locks, eye
import sheet
sheet.OUT=os.environ.get('FOE_OUT',H_+'/out/')
def rot2(v,d): c,s=math.cos(math.radians(d)),math.sin(math.radians(d)); return A(v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2])
def pol(a,l,z=0): return A(math.cos(math.radians(a))*l,math.sin(math.radians(a))*l,z)
def walk(p,segs):
    """points of a jointed line: segs = (angle, length)"""
    out=[A(*p)]
    for a,l in segs: out.append(out[-1]+pol(a,l))
    return out
def basis(x,z):
    """frame with x along x and z as near z as it can be"""
    x=nrm(x); z=np.asarray(z,float); z=nrm(z-x*np.dot(x,z)); return np.array([x,np.cross(z,x),z]).T
def scale(n,c,T,U,l,w,lift,m,poly=None,h=.5,r=.45,g=None):
    """one plate growing along T and lifted off the skin (U is the skin's outward side)"""
    T,U=nrm(T),nrm(U); a=math.radians(lift); x=T*math.cos(a)+U*math.sin(a); F=n.at(c,basis(x,U*math.cos(a)-T*math.sin(a)))
    poly=poly or [(-1.5,-w*.45),(l*.35,-w*.62),(l*.78,-w*.46),(l,0),(l*.78,w*.46),(l*.35,w*.62),(-1.5,w*.45)]; F.plate((0,0,0),I3,poly,h,r,m,0,g); return F
def limb(n,a,b,l1,l2,pole,r,m,k=1.2,g=None,m2=None):
    """two bones from a to b; r=(root, joint, end)"""
    j,b=ik(a,b,l1,l2,pole); g=n.grp() if g is None else g; n.cone(a,j,r[0],r[1],m,k,g); n.cone(j,b,r[1],r[2],m2 or m,k,g); return j,b
def look(R,pick,z=3,cols=4,out='scratch/s.png'): show([R[i][2][j] for i,j in pick],out,z,cols)
def small(R,pick,out='scratch/s1.png'):
    """game size beside Caz on the stage"""
    pass
class SN(N):
    """a frame whose contents are all drawn k times as large"""
    def __init__(s,S=None,o=(0,0,0),R=I3,k=1.): N.__init__(s,S,o,R); s.k=k
    def P(s,q): return s.o+s.R@(np.asarray(q,float)*s.k)
    def inv(s,q): return s.R.T@(np.asarray(q,float)-s.o)/s.k
    def at(s,o=(0,0,0),R=I3): return SN(s.S,s.P(o),s.R@R,s.k)
    def cone(s,a,b,r1,r2,m,k=0,g=None): return N.cone(s,a,b,r1*s.k,r2*s.k,m,k*s.k,g)
    def ell(s,c,r,m,k=0,g=None,R=I3): r=(r,r,r) if np.isscalar(r) else r; return N.ell(s,c,tuple(x*s.k for x in r),m,k*s.k,g,R)
    def plate(s,c,R,poly,h,r,m,k=0,g=None): return N.plate(s,c,R,[(a*s.k,b*s.k) for a,b in poly],h*s.k,r*s.k,m,k*s.k,g)
    def tri(s,a,b,c,r,m,k=0,g=None): return N.tri(s,a,b,c,r*s.k,m,k*s.k,g)
