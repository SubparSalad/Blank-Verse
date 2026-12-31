"""Lamp Sentry: a big Ignaran guard machine. Barrel chest with a burning grille, one round eye, and a street lamp for a club."""
from man import *
from walker import EYE,EYE0,TEAL,RED,peye
def pchest(l,q,n):
    a=np.degrees(np.arctan2(q[:,2],q[:,0])); y=q[:,1]; v=fbm(q,.15,11); chip=v>.62; band=(np.abs(y-14)<1.6)|(np.abs(y-37)<1.3); seam=groove((a%45)-22.5,0,1.3)&(y>16)&(y<36); riv=(np.abs((a%22.5)-11.25)<2.6)&(np.abs(np.abs(y-14)-3.1)<.9)
    return np.where(seam,l-.25,l)+(noise(q,.4,2)-.5)*.08,[(band,TEAL),(riv,BRASS),(chip&~band,RUST),(chip&(v<.635),DARK)]
def penam(seed=0,bands=()):
    def p(l,q,n):
        v=fbm(q,.17,seed); b=np.zeros(len(q),bool)
        for a,w in bands: b|=np.abs(q[:,0]-a)<w
        return l+(noise(q,.45,seed)-.5)*.08,[(b,TEAL),((v>.64)&~b,RUST)]
    return p
def pgrille(l,q,n):
    z=q[:,2]; y=q[:,1]; r=np.hypot(y,z); bar=(np.abs((z+20)%4.2-2.1)<.75); h=.95-r*.075; return h,[(bar,IRON)]
CH=ENAM.w(pchest); BR=weather(BRASS,.35,.10,3); GR=EYE.w(pgrille); GR0=EYE0.w(pgrille); IR=weather(IRON,.4,.12,2)
GLASS=Mat('d2540f f58a1c ffbe45 ffe08a fffbe0',bias=.5,gain=.5,glow=1); GLASS0=Mat('2c2a34 48485a 6d7080 a0a6ac')
class Sentry(Man):
    hipw=9; hipy=-1; shw=19.5; shy=33; thigh=17.5; shin=17; ua=17; fa=17; neck=(1.5,45,0); faces=False; base=dict(yaw=40,pel=(0,37,0),lean=3,fR=(-9,7,11),fL=(8,7,-10),hR=(23,47,25),hL=(10,28,-30),eR=(-.8,-.8,.6),eL=(-.7,-.4,-.7),gp=34)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        n.ell(hip,5.2,BR); t,L=bone(n,hip,kn); t.cone((2,0,0),(L-1,0,0),4.2,3.6,BR); g=n.grp(); t.cone((4,0,0),(L-4,0,0),5.6,5.0,ENAM.w(penam(3,[(12,1.0)])),.5,g)
        n.ell(kn,4.6,BR); f=bone(n,kn,kn+nrm(toe),(0,1,0))[0]; f.disc((4.2,0,0),(1,0,0),3.6,.8,TEAL)
        c,L=bone(n,kn,ank); g=n.grp(); c.cone((4,0,0),(L-3,0,0),4.6,7.2,ENAM.w(penam(5,[(12.6,1.1)])),.6,g); c.cone((1,0,0),(5,0,0),3.4,3.4,IR)
        F=footframe(n,ank,toe,pitch); g=n.grp(); F.box((2.5,-3.6,0),(9.5,3.2,7),2.4,BR,.8,g); F.box((10.6,-3.8,0),(4.0,3.0,7.4),2.6,ENAM.w(penam(7)),.5); F.box((2.5,-6.2,0),(11,.9,7.6),.7,IR); [F.ell((10,-.6,z),.9,BRASS) for z in(-4.5,0,4.5)]
    def torso(s,B,W,q):
        W.box((0,-1.5,0),(8,4.5,11),3,IR); [W.box((9,-3.5,z),(1.5,6,3.4),1.2,ENAM.w(penam(9)),R=rz(8)) for z in(-7.6,0,7.6)]
        g=B.grp(); B.cone((0,3,0),(0,8,0),10,12,IR,1,g); [B.ring((0,y,0),(0,1,0),11.4,1.3,COPPER,1.05,x=(0,0,1)) for y in(4,7)]
        g=B.grp(); B.ell((0,22,0),(14.5,17,17.5),CH,2,g); B.ell((-1,32,0),(13,11.5,18),CH,2,g); B.ring((0,11.2,0),(0,1,0),12.6,1.5,BR,1.12,x=(0,0,1)); B.ring((0,43.2,0),(0,1,0),8.6,1.6,BR)
        on=q['lamp']; e=B.at((13.0,24.5,0),rz(3)); e.disc((-1,0,0),(1,0,0),9.6,2.4,BR); e.ring((1.4,0,0),(1,0,0),9.0,1.35,BRASS); e.disc((1.0,0,0),(1,0,0),8.6,.6,GR if on>.25 else GR0); [e.ell((1.8,9.2*math.sin(t),9.2*math.cos(t)),1.1,BRASS) for t in np.linspace(.4,.4+2*math.pi,8,False)]
        if on>.25: e.glow((9,0,0),24,.75*on,(255,185,85))
        # back boiler and chimney
        g=B.grp(); B.cone((-14,14,0),(-14,34,0),8,8,COPPER,1,g); [B.ring((-14,y,0),(0,1,0),8.1,.9,BR) for y in(16,24,32)]; B.cone((-16,38,-6),(-17,52,-6),2.6,2.3,IR); B.cone((-17,52,-6),(-17,54,-6),3.8,3.8,BR); B.curve([(-10,38,9),(-15,43,10),(-20,38,8),(-20,28,6)],1.4,1.4,COPPER,8)
        # number plate on the hip side
        B.box((6.2,38.2,10.6),(1.0,2.8,4.6),.5,BRASS,R=ry(-52)@rz(-24)); B.stamp((7.6,38.6,11.6),(.6,.35,.7),['kkk.kkk','..k.k.k','.k..k.k','k...k.k','kkk.kkk'],{'k':'3a2414'})
    def head(s,H,q):
        g=H.grp(); H.ell((0,2,0),(8.2,8.6,8.2),ENAM.w(penam(15)),.8,g); H.cone((0,-4,0),(0,0,0),8,8.4,ENAM.w(penam(15)),.8,g); H.ring((0,-2.2,0),(0,1,0),8.7,1.2,BR); H.box((0,6.2,0),(8.8,5.2,1.0),.8,TEAL,R=rz(0)); H.cone((-1,10,0),(-1,14.5,0),1.5,1.2,BR); H.ell((-1,16,0),1.9,RED if q['lamp']>.25 else DARK)
        on=q['lamp']; e=H.at((7.4,1.6,1.2),ry(-14)); e.disc((-.6,0,0),(1,0,0),5.0,1.6,BR); e.ring((1.0,0,0),(1,0,0),4.7,.95,BRASS); e.disc((.7,0,0),(1,0,0),4.4,.5,EYE.w(peye2) if on>.25 else EYE0.w(peye2)); lid=q.get('lid',.5); e.box((1.6,4.8-lid*2.2,0),(1.8,1.2,5.0),.7,TEAL)
        if on>.25: e.glow((6,0,0),13,.7*on,(255,190,90)); e.stamp((2.2,.2,0),(1,0,0),['w'],{'w':'fffff4'})
        H.box((5.2,-6.4,0),(4.4,2.0,6.4),1.2,ENAM.w(penam(17))); [H.box((9.4,-6.4,z),(.6,1.3,.7),.2,DARK) for z in(-3.4,0,3.4)]
    def arm(s,n,sh,el,w,side,B,q):
        t,L=bone(n,sh,el); t.cone((0,0,0),(L,0,0),4.0,3.4,IR); t.cone((3,2.6,0),(L-1,2.4,0),1.3,1.2,STEEL); n.ell(el,4.4,BR); c,L2=bone(n,el,w); d=c
        g=n.grp(); d.cone((3,0,0),(L2-2,0,0),4.6,6.6,ENAM.w(penam(21+side,[(5,1.0)])),.6,g); d.cone((L2-2.5,0,0),(L2-1.5,0,0),7.0,7.0,BR)
        b=B.at((0,s.shy+1.5,s.shw*side*1.0),rx(14*side)); g=n.grp(); b.ell((0,0,0),(10.5,10.5,8.8),CHS,.5,g); b.ring((0,-3.6,1.0*side),(0,1,0),9.6,1.3,BR); b.ell((0,2,8.6*side),1.8,BRASS)
        # hand: three thick fingers
        h=c.at((L2+2.6,0,0)); g=n.grp(); h.ell((0,0,0),(4.0,4.6,4.4),BR,.8,g)
        if side>0 or q.get('two'):
            for z in(-3,0,3): h.cone((1.5,3.2,z),(4.2,.6,z),1.6,1.4,BR); h.cone((4.2,.6,z),(2.4,-3.0,z),1.4,1.3,BR)
        else:
            cu=q.get('grab',.5)
            for z in(-3.2,0,3.2): h.cone((2,1.5,z),(6.6,2.0-cu,z*1.25),1.6,1.4,BR); h.cone((6.6,2.0-cu,z*1.25),(8.6-3*cu,-1.6-2*cu,z*1.3),1.4,1.1,BR)
    def weapon(s,n,q,g,d,u):
        f,_=bone(n,g-d*q['gp'],g+d,u); on=q['lamp']; hot=q.get('hot',0); f.cone((0,0,0),(58,0,0),2.5,2.1,IR); [f.cone((x,0,0),(x+1.6,0,0),3.5,3.5,TEAL if i%2 else BR) for i,x in enumerate((5,24,43,55))]
        g=n.grp(); f.cone((-6,0,0),(0,0,0),5.6,4.2,rock('2e2a2c 4e484a 746c6a 9a928a bcb4a8'),1,g); f.ell((-7,2,1),(3.6,4.0,4.4),rock('2e2a2c 4e484a 746c6a 9a928a bcb4a8'),1,g)
        G=GLASS if on>.25 else GLASS0; f.cone((60,0,0),(74,0,0),4.4,6.8,G,.6); f.cone((57.5,0,0),(60,0,0),3.4,5.2,IR); 
        for k in range(6): t=k*math.pi/3; f.cone((60,4.9*math.cos(t),4.9*math.sin(t)),(75,7.4*math.cos(t),7.4*math.sin(t)),.75,.75,IR)
        f.ring((75.5,0,0),(1,0,0),7.4,1.3,BR,x=(0,1,0)); f.cone((76.4,0,0),(81,0,0),7.6,2.4,TEAL); f.ell((83.4,0,0),2.0,BRASS)
        if on>.25: f.glow((68,0,0),30+hot*14,.5*on+.5*hot,(255,180,80))
def peye2(l,q,n): r=np.hypot(q[:,1],q[:,2]); return np.where(r<1.2,.02,np.where(r<2.4,.95,np.where(r<3.5,.62,.3)))
def pbell(l,q,n):
    v=fbm(q,.16,31); y=q[:,1]; return l+(noise(q,.4,3)-.5)*.08,[(np.abs(y-3.2)<1.0,TEAL),((v>.63),RUST)]
CHS=ENAM.w(pbell); M=Sentry()
C=dict(size=(268,214),foot=(112,20),zoom=1.14)
def D(**k):
    if 'wpn' not in k: k['wpn']=('R',(.10,1,.02),(1,0,0))
    return M.shot(k,**C)
ST=dict(hR=(30,49,22))
def rows():
    def I(dy=0,**k): d=dict(pel=(0,37+dy,0),hR=(30,49+dy*.3,22),hL=(8,27+dy*.8,-30)); d.update(k); return D(**d)
    idle=[I(),I(-.8,lamp=.92),I(-1.6,hyaw=6),I(-.8,hyaw=4,lamp=.95)]
    def S(x,lift,dy,**k): return I(dy,**k)
    mv=[I(-1,fR=(12,7,11),pR=14,fL=(-11,7,-10),lean=6,twist=-6),I(-2.4,fR=(9,7,11),fL=(-13,9,-10),pL=-20,lean=8,twist=-3),I(.6,fR=(0,7,11),fL=(-2,15,-10),pL=-10,lean=5,roll=-2),I(-1,fR=(-10,7,11),fL=(12,7,-10),pL=14,lean=6,twist=7,hL=(-2,27,-32)),I(-2.4,fR=(-13,9,11),pR=-20,fL=(9,7,-10),lean=8,twist=4,hL=(0,26,-32)),I(.6,fR=(-2,15,11),pR=-10,fL=(0,7,-10),lean=5,roll=2)]
    w=lambda h,lid=1.4,l=1.2,**k:D(**{**dict(lean=-13,twist=-32,pel=(-5,37,0),hR=(-14,75,20),wpn=('R',(-.75,.7,.1),(1,0,0)),gp=15,hL=(26,52,-22),lid=lid,hot=h,lamp=l,fL=(12,7,-10),fR=(-13,7,11)),**k})
    w1=[D(lean=-4,twist=-14,pel=(-2,37,0),hR=(12,62,26),wpn=('R',(-.25,.95,.1),(1,0,0)),gp=24,hL=(20,44,-26),lid=1),w(.2),w(.6,1.8,1.5,pel=(-6,36.4,0),lean=-15)]
    at=[D(lean=6,twist=4,pel=(2,37,0),hR=(18,86,12),wpn=('R',(.25,1,0),(1,0,0)),gp=15,hL=(14,82,-6),two=1,hot=.8,lid=1.4,fL=(16,9,-11),pL=12,fR=(-15,7,11)),
        D(lean=30,twist=22,pel=(7,31,0),fL=(20,7,-12),fR=(-17,8,11),pR=-14,hR=(38,42,10),wpn=('R',(1,-.35,0),(0,1,0)),gp=14,hL=(34,44,-6),two=1,hot=1,lid=1.4),
        D(lean=36,twist=24,pel=(8,28,0),fL=(20,7,-12),fR=(-18,8,11),pR=-16,hR=(37,25,12),wpn=('R',(1,-.22,.05),(0,1,0)),gp=14,hL=(33,28,-6),two=1,hot=1.4,lid=.6),
        D(lean=33,twist=22,pel=(8,29,0),fL=(20,7,-12),fR=(-18,8,11),pR=-14,hR=(37,26,12),wpn=('R',(1,-.2,.05),(0,1,0)),gp=14,hL=(33,29,-6),two=1,hot=.4,lid=.6),
        D(lean=16,twist=6,pel=(3,34,0),fL=(13,7,-11),fR=(-13,7,11),hR=(34,42,18),wpn=('R',(.7,.7,.05),(0,1,0)),gp=22,hL=(12,30,-28))]
    hit=[D(lean=-20,twist=16,pel=(-9,36,0),fL=(6,12,-10),pL=18,fR=(-14,7,11),hR=(16,62,30),wpn=('R',(-.1,1,.3),(1,0,0)),gp=30,hL=(12,66,-34),hpitch=14,hyaw=-14,lid=-.6,lamp=.7)]
    dn=dict(pel=(-2,24,0),fL=(17,7,-11),fR=(-16,5,12),pR=-30)
    sg=[D(lean=26,hpitch=-18,lamp=.5,hR=(27,40,20),wpn=('R',(.12,1,.0),(1,0,0)),gp=36,hL=(20,20,-22),lid=-.6,**dn),D(lean=29,hpitch=-22,lamp=.1,hR=(27,38,20),wpn=('R',(.12,1,.0),(1,0,0)),gp=34,hL=(20,18,-22),lid=-1.2,**dn)]
    fl=((22,5,32),(1,0,.22),(0,1,0))
    de=[D(lean=8,pel=(-3,30,0),roll=6,hR=(14,30,30),hL=(10,24,-32),wpn=((24,24,32),(.9,.5,.2),(0,1,0)),lamp=.6,lid=-.6,fR=(-12,7,11),fL=(12,7,-11)),D(lean=30,hpitch=-20,lamp=.2,hR=(15,14,26),hL=(18,10,-26),wpn=fl,lid=-1.4,**{**dn,'pel':(-2,20,0)}),D(lean=34,hpitch=-26,lamp=0,hR=(16,12,24),hL=(18,8,-24),wpn=fl,lid=-1.9,**{**dn,'pel':(-2,18.5,0)})]
    en=[I(-2,lamp=0,lid=-1.9,lean=14,hpitch=-18),I(-1.4,lamp=.3,lid=-.8,lean=11,hpitch=-12),I(-.4,lamp=1.,lid=.6,lean=5),I(0,lamp=1.5,lid=1.6,lean=-3,hot=.5,hL=(16,40,-32))]
    return [('Idle','lamp post grounded',idle,'16 16 16 16'),('Walk','heavy',mv,'9 9 9 9 9 9'),('Warning 1','the lamp post goes back and flares',w1,'10 16 22'),('Attack 1','slams the lamp post down',at,'5 4 20 8 10'),('Hit','',hit,'28'),('Held in time','',[held(at[0])],'hold'),('Staggered','down on one knee, lamp fading',sg,'14 14'),('Defeated','kneels and goes dark, never broken up',de,'8 10 hold'),('Entrance','wakes from its post',en,'30 12 12 24')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        R=rows(); pick=[R[0][2][0],R[1][2][0],R[3][2][2],R[4][2][0],R[6][2][0],R[7][2][2]]; show(pick,z=4,cols=3)
    else: import sheet; sheet.go('lamp-sentry','Lamp Sentry','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='the ground flash where the lamp lands is a separate effect still to draw.',move=-.6,fx=430)
