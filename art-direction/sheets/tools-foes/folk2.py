"""More control over clothed people: limb thickness, hand and boot size, whole-body scale. New file, so folk.py keeps behaving as it did."""
from folk import *
class Folk2(Folk):
    ar=1.; lr=1.; hs=2.4; bs=1.; bodys=1.; vest=None; vestopen=2.6
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); m=s.pant; w=s.loose*s.lr; n.cone(hip,kn,5.7*w,4.9*w,m,2.2,g); n.cone(kn,ank+(kn-ank)*.70,5.0*w,5.6*w,m,2.2,g); n.cone(ank+(kn-ank)*.68,ank+(kn-ank)*.60,5.4*w,4.0*s.lr,m,1.2,g); s.leggear(n,hip,kn,ank,toe,side,q)
        boot(n,kn,ank,toe,pitch,s.boot,s.cap,s.sole,size=s.bs,strap=STRAP if s.bstrap else None,cuff=s.bootcuff)
    bstrap=True
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); a=nrm(w-el); r=s.ar; m=s.sleeve or s.coat
        if s.bare: m=s.skin
        n.ell(sh,4.0*r,s.sleeve or s.coat if not s.bare or s.capsl else m,2,g); n.cone(sh,el,3.6*r,3.0*r,m,2,g)
        if s.bare: n.ell(sh*.5+el*.5+A(0,.3,0),(3.7*r),m,2,g); n.ell(el*.72+w*.28,3.3*r,m,1.4,g)
        n.cone(el,w-a*2.6,3.1*r,2.6*r,m,1.4,g); n.cone(w-a*4.4,w-a*1.6,3.2*r,3.2*r,s.cuff or m,.4)
        hand(n,w,a,s.glove or s.skin,r=s.hs,open=('R' if side>0 else 'L') in q['open']); s.armgear(n,sh,el,w,side,B,q)
    bare=False; capsl=False
def sized(k,**o):
    """body lengths times k (poses scale through Man.k)"""
    d=dict(k=k,hipw=4.6*k,shw=8.6*k,shy=22.4*k,thigh=18.2*k,shin=17.2*k,ua=12.6*k,fa=12.4*k,neck=(1.6*k,34.2*k,0)); d.update(o); return d
def runs(f,n=6,**k):
    """six running poses; f(i,sw) gives the arms and weapon"""
    out=[]
    for i in range(n): p=march(i,(15,46,1),(.86,.5,.04)); sw=math.cos(i*math.pi/3); p.update(wpn=None,eR=(-.8,-.4,.5),eL=(-.7,-.6,-.4)); p.update(f(i,sw)); p.update(k); out.append(p)
    return out
def swing(sw,h=40,z=17,a=13): return dict(hR=(-2-a*sw,h+4*abs(sw),z),hL=(4+a*sw,h+2+4*abs(sw),-z+3))
class Big(Folk2):
    """same body, torso heights follow Man.k, so tall and short people keep their proportions"""
    def torso(s,B,W,q):
        k=s.k; g=B.grp(); c=A(*s.chest); W.ell((0,1,0),(5.8*s.hw,5.6*k,7.4*s.hw),s.pant,2,g); g=B.grp(); B.ell((0,18.4*k,0),s.chest,s.coat,3,g); B.ell((-.2+s.belly,9*k,0),s.waist,s.coat,3,g); B.cone((0,24*k,0),(.9*k,29.6*k,0),3.0*s.nk,2.9*s.nk,s.skin)
        o=W.at((0,4*k,0),rz(-q['lean']*.4)); o.ring((0,0,0),(0,1,0),6.9*s.hw*s.bw,1.3,s.belt,1.12,x=(0,0,1)); o.box((6.4*s.hw*s.bw,0,0),(.9,1.7,1.9),.4,s.buckle); q['belt']=o
        if s.tail: skirt(o,q,*s.tail)
        s.gear(B,W,q)
    hw=1.; bw=1.; nk=1.; belly=0.
def curls(H,m,pts,g=None,k=1.2):
    g=g or H.grp(); [H.ell(c,(r,r*.95,r),m,k,g) for c,r in pts]
def ears(H,m): pass
# quick looks only draw the drawings they show: D=shooter(M,C) hands back promises when the script is run with x
import sys, folk as _f
class Lz:
    def __init__(s,f): s.f=f
def shooter(M,C): return (lambda **k:Lz(lambda:M.shot(k,**C))) if 'x' in sys.argv else (lambda **k:M.shot(k,**C))
def held(i): return Lz(lambda:_f.held(i.f())) if isinstance(i,Lz) else _f.held(i)
def show(ims,**k): return _f.show([i.f() if isinstance(i,Lz) else i for i in ims],**k)
def peek(R,pick,z=3,cols=6):
    """pick: list of (row, drawing)"""
    show([R[a][2][b] for a,b in pick],z=z,cols=cols)
