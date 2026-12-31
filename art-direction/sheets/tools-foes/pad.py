"""Orderly and Night Orderly: the Quiet House's helpers. Quilted, patched, very gentle, and they never stop. A brass lamp for a face, a pillow in both hands."""
from man import *
from kit import _h
import sys
def quilt(seed,step=7.0,amt=.24,limb=False,R=13.):
    """diamond stitching round the part, a few cells patched with other cloth. limb: the part's long axis is x, otherwise y"""
    def p(l,q,n):
        if limb: y=q[:,0]; a=np.arctan2(q[:,2],q[:,1])*R
        else: y=q[:,1]; a=np.arctan2(q[:,2],q[:,0])*R
        u=(y+a)/step/1.42; v=(y-a)/step/1.42; e=np.minimum(np.abs(u-np.round(u)),np.abs(v-np.round(v)))*step*1.42; d=np.maximum(np.abs(u%1-.5),np.abs(v%1-.5)); r=l+.12*(.5-d)*2-.02; r=np.where(e<.62,r-amt,r); h=_h(np.stack([np.floor(u),np.floor(v),np.zeros(len(u))],-1),seed); return r,[((h<.10)&(e>=.62),PATA),((h>.90)&(e>=.62),PATB)]
    return p
def Q(ramp,seed,limb=False,R=13.,step=7.0,**k): return Mat(ramp,pat=quilt(seed,step,limb=limb,R=R),**k)
PATA=Mat('4c3430 7c5a50 b08674 d8b49c f2dcc4',bias=.05); PATB=Mat('2e4048 4c6468 748c88 a0b4a8 ccd8c4',bias=.05)
CREAMQ='56484a 86766e b6a490 dccdae f4ead0 fffcec'; NIGHTQ='141428 23264a 38406c 566290 8290b4 b8c4d4'
PIP=Mat('5a2030 8c3444 bc5458 e08476',bias=.03); PIPN=Mat('5a3c14 94681f cc9c3a f0cc70',bias=.05); STAR=Mat('d8a83c ffe08a',bias=.4,glow=1); PILS=lambda l,q,n:(l,[((np.abs(q[:,1]%5.2-2.6)<.62),PSTR)]); PSTR=Mat('8c5058 c4888a e8b8b0 f8dcd0',bias=.08); PILW=Mat('7a7480 aaa4a8 d6d0c8 f2ecdc fffdf4',bias=.04); PILP=PILW.w(PILS); PILN=Mat('3c3c5c 5c6084 8a90ac b8bec8 e4e6e0',bias=.08); SOFTB=Mat('3a2418 5e3e28 8a6040 b48a60')
FACE=Mat('c86c20 f0a03c ffc860 ffe69c fff8d0',bias=.38,gain=.4,glow=1); FACE0=Mat('4a4038 6c6050 8c7e68 ac9e84'); FACEN=Mat('3c6ca0 6ca4c8 a8d8e4 e0f8f4 ffffff',bias=.55,gain=.35,glow=1)
class Pad(Man):
    hipw=6.6; hipy=0; shw=13.4; shy=30; thigh=11.5; shin=11; ua=13.5; fa=13; neck=(1.5,37,0); faces=False; base=dict(yaw=40,pel=(0,27,0),lean=3,fR=(-6,5,9),fL=(6,5,-8),hR=(18,40,13),hL=(20,40,-9),eR=(-.6,-.8,.6),eL=(-.5,-.8,-.5),pil=(0,0),lamp=1.)
    k1=CREAMQ; pip=PIP; pil=PILP; fm=FACE; glow_=(255,190,100); night=False
    def __init__(s): s.body=Q(s.k1,1,bias=.02); s.limb=Q(s.k1,4,True,7.0,6.2,bias=.0); s.limb2=Q(s.k1,9,True,7.0,6.2,bias=-.05); s.hd=Q(s.k1,6,R=10.,bias=.03)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); m=s.limb if side>0 else s.limb2; t,L=bone(n,hip,kn); t.ell((0,0,0),7.6,m,2,g); t.cone((0,0,0),(L,0,0),7.4,6.6,m,2.0,g); t,L=bone(n,kn,ank); t.cone((0,0,0),(L,0,0),6.6,6.4,m,2.0,g); F=footframe(n,ank,toe,pitch); n.ring(ank+(kn-ank)*.12,kn-ank,6.2,1.1,s.pip)
        g=n.grp(); F.ell((2.6,-1.6,0),(8.0,4.0,6.2),SOFTB,1.5,g); F.box((2.4,-4.3,0),(8.6,.9,6.0),.7,DARK)
    def torso(s,B,W,q):
        g=B.grp(); W.ell((0,1,0),(11.6,8.4,12.4),s.body,3,g); B.ell((.5,11,0),(13.4,12.5,14.2),s.body,3,g); B.ell((0,24,0),(11.4,11,14.4),s.body,3,g)
        B.ring((0,34.6,0),(.05,1,0),8.4,2.0,s.pip,1,.6); B.ring((.2,5.2,0),(0,1,0),13.2,1.0,s.pip,1.0)
        for i in range(4): B.ell((12.2-abs(i-1.2)*.8,11+i*5.2,1.0),(1.1,1.5,1.5),BRASS)
        # apron pocket with a rolled bandage and a spoon, watch pinned to the chest
        B.box((12.2,9.5,8.4),(1.0,4.2,4.6),.8,PATB,.5,R=ry(-38)); B.cone((12.4,13.6,7.0),(12.6,17.6,6.4),1.6,1.6,WHITE); B.cone((11.4,13.4,10.4),(11.2,19.2,11),.6,.6,STEEL); B.ell((11.2,20.4,11),(1.1,1.7,1.3),STEEL)
        B.disc((9.4,26.4,9.6),nrm((.75,.05,.75)),2.6,.6,BRASS); B.disc((9.9,26.4,10.1),nrm((.75,.05,.75)),1.8,.5,WHITE.w(None,bias=.3)); B.curve([(8.4,29.6,8.8),(8.8,28.4,9.4),(9.3,27.6,9.6)],.5,.5,BRASS,4)
        # big wind-up key in the back
        B.cone((-11,20,0),(-17,20.6,0),1.8,1.6,BRASS); K=B.at((-18.4,20.7,0),rx(q.get('key',0))); K.ring((0,3.8,0),(1,0,0),3.0,1.1,BRASS); K.ring((0,-3.8,0),(1,0,0),3.0,1.1,BRASS)
        if s.night: # a cape with stars
            g=B.grp(); wd=A(*q['wind'])*.3
            for i in range(9): a=math.radians(100+i*20); o=A(9.0*math.cos(a),32,12.6*math.sin(a)); e=A(15*math.cos(a)-2,2,18*math.sin(a))+wd; B.chain([o,(o*1.0+e)/2+A(1.6*math.cos(a),1,2*math.sin(a)),e],[2.6,3.2,3.6],CAPE,1.4,g)
    def head(s,H,q):
        g=H.grp(); H.ell((-1.0,3.6,0),(10.0,9.8,10.6),s.hd,2,g); on=q['lamp']
        e=H.at((7.2,3.2,0),rz(-3)); e.disc((-.6,0,0),(1,0,0),7.8,1.8,BRASS); e.ring((1.3,0,0),(1,0,0),7.2,1.2,s.pip); e.disc((1.0,0,0),(1,0,0),6.8,.7,s.fm if on>.25 else FACE0); K={'k':'5a2a14','p':'f0906c'} if not s.night else {'k':'1c3058','p':'8cb4e0'}
        f={'kind':['.kk....kk.','k..k..k..k','..........','p........p','...k..k...','....kk....'],'shut':['..........','kkkk..kkkk','..........','..........','....kk....'],'hush':['kkk....kkk','.k......k.','..........','p........p','....kk....','....kk....'],'oh':['.kk....kk.','.kk....kk.','..........','p...kk...p','...k..k...','....kk....'],'firm':['kk......kk','..kk..kk..','.kk....kk.','..........','...kkkk...']}[q.get('fc','kind')]
        e.stamp((2.4,0,0),(1,0,0),f,K,tol=5)
        if on>.25: e.glow((9,0,0),20,.6*on,s.glow_)
        if s.night: g=H.grp(); H.cone((-2,9,0),(-8,17,0),9.0,5.0,s.hatm,1.6,g); H.cone((-8,17,0),(-17,17.5,2),5.0,2.6,s.hatm,1.6,g); H.cone((-17,17.5,2),(-21,11,3),2.6,1.6,s.hatm,1.6,g); H.ell((-21.6,8.2,3.2),2.4,STAR); H.ring((-1.4,8.8,0),(-.25,1,0),9.4,1.5,s.pip)
        else: g=H.grp(); H.ell((-2,10.4,0),(8.6,5.4,9.4),PILW,2,g); H.ring((-1.2,8.0,0),(-.15,1,0),9.6,1.7,PILW,1,1,g); H.box((6.6,12.0,0),(.6,2.0,2.0),.3,s.pip) if 0 else H.ring((-1.2,10.2,0),(-.15,1,0),8.9,.8,s.pip)
        for z in(1,-1): H.ell((-1,2.6,10.4*z),(2.8,3.4,2.0),BRASS); H.ell((-1,2.6,12.0*z),(1.4,1.7,1.0),s.pip)
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); m=s.limb if side>0 else s.limb2; t,L=bone(n,sh,el); t.ell((0,0,0),7.0,m,2,g); t.cone((0,0,0),(L,0,0),6.4,5.8,m,2,g); t,L=bone(n,el,w); t.cone((0,0,0),(L,0,0),5.8,5.8,m,2,g); a=nrm(w-el); n.ring(w-a*.6,a,5.4,1.1,s.pip); h=n.at(w+a*3.4,frame(a,A(0,1,0))); g=n.grp(); h.ell((1.6,0,0),(5.4,4.6,5.0),PATA if side>0 else PATB,1.5,g); h.ell((1.0,3.0,2.6*side),(2.6,2.6,2.2),PATA if side>0 else PATB,1.0,g)
    def extra(s,n,q):
        if q['pil'] is None: return
        c=(q['wR'].o if hasattr(q.get('wR'),'o') else q['wR'])*.5+(q['wL'].o if hasattr(q.get('wL'),'o') else q['wL'])*.5; a,t=q['pil']; F=n.at(c+A(*q.get('po',(5,1,0))),ry(q.get('py',-26))@rz(a)); sq=q.get('psq',1.); g=n.grp(); F.ell((0,0,0),(7.4*sq,10.4/sq**.4,14/sq**.4),s.pil,3,g); F.box((0,0,0),(3.0*sq,10/sq**.4,13.6/sq**.4),2.8*min(sq,1),s.pil,3,g); [F.cone((0,y*7/sq**.4,z*10/sq**.4),(0,y*11.4/sq**.4,z*15.4/sq**.4),2.6,1.5,s.pil,2.5,g) for y in(1,-1) for z in(1,-1)]
        F.box((5.4*sq,0,0),(.7,4.4,6.6),.5,s.pip) if 0 else None
CAPE=Mat('0e1024 1a1e40 2a3260 424e86 6878a8',pat=lambda l,q,n:(l,[(noise(q,.62,3)>.80,STAR)]))
class Night(Pad):
    k1=NIGHTQ; pip=PIPN; pil=PILN; fm=FACEN; glow_=(150,210,255); night=True; hatm=CAPE
    base=dict(Pad.base,pel=(0,29,0)); thigh=12.5; shin=12
C=dict(size=(216,180),foot=(92,20),zoom=1.10)
def rows(M,nt):
    b0=2 if nt else 0; D=lambda **k:M.shot({**dict(pel=(0,27+b0,0)),**k},**C)
    I=lambda dy=0,**k:D(**{**dict(pel=(0,27+b0+dy,0),hR=(18,40+dy,13),hL=(20,40+dy,-9)),**k})
    idle=[I(),I(-.9,key=30),I(-1.6,key=60,htilt=4,fc='kind'),I(-.8,key=90,htilt=2)]
    wk=[]; F=[(10,5,4),(3,5,0),(-6,5,-6),(-9,8,-24),(-3,12,-10),(6,9,8)]
    for i in range(6): a,c=F[i],F[(i+3)%6]; wk.append(I((0,-1,.8)[i%3],fR=(a[0],a[1],9),pR=a[2],fL=(c[0],c[1],-8),pL=c[2],roll=(3,1,-2,-3,-1,2)[i],lean=5,key=i*30,wind=(-4,0,0)))
    w1=[I(-.5,hR=(12,52,16),hL=(16,54,-12),pil=(20,0),fc='hush',lean=-2),I(1,hR=(-2,70,15),hL=(4,72,-13),eR=(-.4,.2,.9),eL=(-.2,.2,-.9),pil=(66,0),po=(-1,14,0),fc='hush',lean=-9,pel=(-3,28+b0,0),lamp=1.3),I(1.4,hR=(-5,71,15),hL=(1,73,-13),eR=(-.4,.2,.9),eL=(-.2,.2,-.9),pil=(78,0),po=(-2,15,0),fc='hush',lean=-11,pel=(-4,28.4+b0,0),lamp=1.6)]
    a1=[I(0,hR=(24,62,13),hL=(27,62,-10),eR=(0,.2,.9),eL=(0,.3,-.9),pil=(20,0),po=(6,3,0),lean=8,pel=(4,27+b0,0),fR=(-8,6,9),fL=(12,5,-8),wind=(-8,3,0)),I(-4,hR=(30,24,12),hL=(33,25,-9),pil=(-38,0),psq=.62,po=(6,-2,0),lean=24,pel=(8,22+b0,0),fR=(-10,7,9),pR=-22,fL=(16,5,-8),fc='firm',wind=(-10,6,0)),I(-4,hR=(30,23,12),hL=(33,24,-9),pil=(-34,0),psq=.74,po=(6,-2,0),lean=25,pel=(8,21.6+b0,0),fR=(-10,7,9),pR=-22,fL=(16,5,-8),fc='kind',wind=(-4,2,0)),I(-1,hR=(23,34,13),hL=(25,34,-9),pil=(-8,0),lean=9,pel=(3,26+b0,0),fL=(11,5,-8))]
    out=[('Idle','breathes, key turning',idle,'16 14 16 14'),('Move','pads along',wk,'8 8 8 8 8 8'),('Warning 1','raises the pillow: hush now',w1,'8 10 14'),('Attack 1','plumps you with it',a1,'4 5 16 9')]
    if nt:
        w2=[I(0,hR=(12,36,18),hL=(14,36,-15),pil=(0,0),fL=(6,14,-8),pL=8,fc='firm',lean=-4),I(1,hR=(12,38,18),hL=(14,38,-15),pil=(0,0),fL=(10,26,-8),pL=22,kL=(1,.6,-.2),fc='firm',lean=-10,pel=(-3,29+b0,0),lamp=1.3),I(1,hR=(12,38,18),hL=(14,38,-15),pil=(0,0),fL=(10,28,-8),pL=24,kL=(1,.6,-.2),fc='firm',lean=-12,pel=(-3,29+b0,0),lamp=1.5)]
        a2=[I(-1,hR=(16,34,17),hL=(18,34,-14),fL=(14,12,-8),pL=8,fc='firm',lean=6,pel=(3,28+b0,0)),I(-5,hR=(14,24,20),hL=(18,24,-17),pil=(-10,0),fL=(15,5,-8),fc='firm',lean=16,pel=(5,22+b0,0),wind=(0,14,0)),I(-4,hR=(15,26,19),hL=(18,26,-16),pil=(-8,0),fL=(15,5,-8),fc='kind',lean=13,pel=(4,23+b0,0),wind=(0,5,0)),I(-1,fL=(10,5,-8),lean=6)]
        out+=[('Warning 2','lifts one big slipper',w2,'10 10 14'),('Attack 2','stamps for quiet',a2,'4 5 16 9')]
    hit=[I(1,hR=(4,58,24),hL=(12,62,-22),eR=(-.2,-.6,.8),eL=(0,-.6,-.8),pil=None,fc='oh',lean=-18,pel=(-6,26+b0,0),fL=(10,9,-8),pL=20,htilt=-8,wind=(8,4,0))]
    sg=[I(-5,fR=(-8,5,10),fL=(9,5,-9),pel=(0,21+b0,0),hR=(14,15,16),hL=(18,15,-10),pil=(-60,0),po=(3,-3,0),lean=22,fc='shut',lamp=.6,htilt=6),I(-5.6,fR=(-8,5,10),fL=(9,5,-9),pel=(0,20.4+b0,0),hR=(14,14.4,16),hL=(18,14.4,-10),pil=(-60,0),po=(3,-3,0),lean=25,fc='shut',lamp=.45,htilt=-4)]
    de=[I(-4,pel=(0,20+b0,0),hR=(14,26,14),hL=(16,26,-10),pil=(-30,0),lean=14,fc='oh',lamp=.7,key=20),D(pel=(-4,9,0),fR=(17,6,10),pR=60,fL=(20,6,-9),pL=60,kR=(.2,1,.3),kL=(.2,1,-.2),lean=4,hR=(13,21,13),hL=(15,21,-10),pil=(8,0),fc='shut',lamp=.5,key=10),D(pel=(-4,8.4,0),fR=(17,6,10),pR=60,fL=(20,6,-9),pL=60,kR=(.2,1,.3),kL=(.2,1,-.2),lean=12,hR=(13,19,13),hL=(15,19,-10),pil=(8,0),psq=1.1,fc='shut',lamp=.1,hpitch=-24,htilt=8,key=0)]
    return out+[('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','',sg,'18 18'),('Defeated','runs down and hugs its pillow to sleep',de,'10 14 hold')]
if __name__=='__main__':
    nt='night' in sys.argv; M=Night() if nt else Pad()
    if 'x' in sys.argv: R=rows(M,nt); show([R[0][2][0],R[1][2][0],R[2][2][2],R[3][2][1],R[-4][2][0],R[-2][2][0],R[-1][2][2]]+([R[4][2][2]] if nt else []),z=3,cols=4)
    else:
        import sheet
        if nt: sheet.go('night-orderly','Night Orderly','Chapter 4 foe. First pass, free method. # drawings.',rows(M,1),C,rough='quilt squares shift a little between drawings.',move=-1.0,fx=460)
        else: sheet.go('orderly','Orderly','Chapter 4 foe. First pass, free method. # drawings.',rows(M,0),C,rough='quilt squares shift a little between drawings.',move=-1.0,fx=460)
