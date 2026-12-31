"""The Poacher: hides under a cloak of last autumn. Crossbow, a snare on a cord, and a great deal of patience. Stand still and he is a bush."""
from folk2 import *
import sys
JERK=cloth('2c1a0e 4a2e18 6e4a28 946a3c bc9058',.1,3); OLIV=cloth('141c10 242e1a 3a4628 56633a 788450',.08,5); LF=[Mat('0e2414 1a3c1e 2c5a28 4a7c34 74a24a',bias=.02),Mat('142a12 284618 46681e 6c8a28 98ac40'),Mat('3a2008 6a3a0c a45e12 d08a22 f0b848',bias=.04),Mat('0a1a10 122a18 1e3e22 2e562c 46723a')]; SCF=cloth('5a1e08 94360c d85c14 f48a30 ffbc68',.04,2); BOW=Mat('24120a 4a2a14 784a24 a46e38 ca985c',gloss=.3); STEEL=Mat('1a2026 3a444c 66727a 9aa6aa e0e8e4',gloss=.5,bias=.04); CORD=Mat('4a3a1c 786030 ac8e4c d8bc78 f4e0a8',bias=.06); BLK=Mat('0c0a08 18140e 28221a'); SHADE=Mat('0e0c08 181410 241e16 342c20',pat=None)
def leaves(n,c,rad,N_,seed,dn=0,low=-1.,face=None):
    """a shaggy shell of leaves over an ellipsoid; face=(axis, cos) leaves a hole"""
    r=np.random.default_rng(seed); g=n.grp(); c=A(*c); rad=A(*rad)
    for i in range(N_):
        v=nrm(r.normal(0,1,3))
        if v[1]<low: continue
        if face is not None and np.dot(v,nrm(A(*face[0])))>face[1]: continue
        p=c+v*rad*(1.0+.08*r.random()); tip=p+v*r.uniform(1.4,3.0)+A(0,-r.uniform(1.0,3.4),0)+A(*dn) if np.ndim(dn) else p+v*r.uniform(1.4,3.0)+A(0,-r.uniform(1.0,3.4),0); m=LF[int(r.choice(4,p=(.42,.28,.12,.18)))]; n.cone(p,tip,r.uniform(2.0,2.9),.35,m,0)
class Poach(Big):
    k=.97; sk='tan'; coat=JERK; sleeve=OLIV; cuff=JERK; pant=OLIV; boot=Mat('140e08 2a1e12 463420 68502e 8c7044'); bootcuff=CORD; belt=STRAP; buckle=BRASS; chest=(5.8,7.8,8.0); waist=(5.0,7.0,6.2); ar=1.0; lr=.98; hs=2.8; bs=1.05; glove=Mat('21150f 3b271b 58402c 775a3d'); loose=1.05; brow=(34,18,10); eye=(60,44,28); lip=(120,60,40); tail=(JERK,13,28,332,3.0,6.4,7.4,5)
    def __init__(s): super().__init__(); d=.97; s.hipw=4.8; s.shw=8.8; s.shy=22.4*d; s.thigh=18.2*d; s.shin=17.2*d; s.ua=13.0*d; s.fa=12.8*d; s.neck=(2.4,33.4*d,0)
    def shot(s,p,**k): s.faces=not p.get('bush'); return super().shot(p,**k)
    def head(s,H,q):
        if not q.get('bush'): super().head(H,q)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        if not q.get('bush'): super().leg(n,hip,kn,ank,toe,pitch,side,q)
    def torso(s,B,W,q):
        if not q.get('bush'): super().torso(B,W,q)
    def arm(s,n,sh,el,w,side,B,q):
        if not q.get('bush'): super().arm(n,sh,el,w,side,B,q)
    def hat(s,H,q):
        if q.get('bush'): return
        wd=H.R.T@A(*q['wind']); g=H.grp(); H.ell((-1.6,1.8,0),(7.4,7.8,7.8),SHADE,1,g); H.ell((-4.4,4.4,0),(6.4,6.4,6.6),SHADE,1.4,g)
        leaves(H,(-2.0,2.4,0),(7.2,7.8,7.8),110,4,low=-.55,face=((1,-.1,.25),.62))
        H.chain([(-3,8,3),(-6,15,4),(-9,19,5)],[1.3,1.0,.3],BOW,.4); H.chain([(-6,15,4),(-4,19,6)],[.8,.3],BOW,.3); H.chain([(-1,9,-3),(2,15,-4),(1,20,-5)],[1.2,.9,.3],BOW,.4); H.cone((2,15,-4),(5.4,16.6,-4),2.0,.3,LF[2])
        moustache(H,Mat('1a0c06 32180c 502c16 704426'),4.6,1.8,1.5); beard(H,Mat('1a0c06 32180c 502c16 704426'),1.2,5,full=False)
    def gear(s,B,W,q):
        B.ring((.8,26.6,0),(.14,1,0),4.0,1.9,SCF,1.05,1.0); wd=B.R.T@A(*q['wind']); a=A(-3,25.5,4.4); B.chain([a,a+A(-4,-4,1.6)+wd*.35,a+A(-6,-10,2)+wd*.8,a+A(-5,-15,2)+wd*1.1],[1.9,2.1,1.6,.6],SCF,.5)
        B.curve([(4.6,25,5),(6.2,17,1),(3,9,-4.8)],.95,.95,STRAP,7)
        if not q.get('bush'):
            leaves(B,(-2.4,19,0),(8.4,10.0,10.8),150,7,dn=0,low=-.72,face=((1,-.05,0),.42))
            leaves(B,(-5.8,8,0),(5.6,9.0,8.6),80,9,low=-.9,face=((1,0,0),.3))
        o=q['belt']; o.ell((6.0,-3.4,6.8),(3.0,3.6,2.4),STRAP,.6); o.ring((-1,-4,9.2),(.3,0,1),3.2,.9,CORD); [o.cone((-6.4+i*1.6,-2,8.4),(-8+i*1.6,-11,8.6),.55,.4,BOW) for i in range(3)]
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(d,u)); gr=f.grp(); f.cone((-9,-2.0,0),(-2,0,0),2.6,1.9,BOW,.8,gr); f.cone((-2,0,0),(17,0,0),1.9,1.7,BOW,.8,gr); f.ell((-9.5,-2.4,0),(2.0,3.0,1.6),BOW,.6,gr); f.cone((1.6,-1.4,0),(1.0,-4.4,0),.55,.55,IRON)
        k=A(0,.80,.60)
        for sd in(1,-1): f.curve([(15.6,0,0),(15.6,0,0)+sd*k*7.5-A(.8,0,0),(10.8,0,0)+sd*k*13.6],1.55,.85,STEEL,7)
        a,b=A(10.8,0,0)+k*13.6,A(10.8,0,0)-k*13.6
        if q.get('loaded',1): f.cone(a,(2.4,1.6,0),.4,.4,CORD); f.cone(b,(2.4,1.6,0),.4,.4,CORD); f.cone((2.4,2.1,0),(20,2.1,0),.65,.65,CORD); f.cone((19.6,2.1,0),(23.4,2.1,0),1.5,.2,STEEL); f.box((4.2,2.4,0),(1.8,1.6,.35),.2,SCF)
        else: f.cone(a,b,.4,.4,CORD)
        f.ring((17.4,0,0),(1,0,0),1.9,.6,IRON)
    def extra(s,n,q):
        T=q.get('cord')
        if T is not None:
            P=[q['w'+p] if isinstance(p,str) else A(*p)*s.k+A(q['x'],0,0) for p in T]; P=np.array(spline(P,8) if len(P)>2 else np.linspace(P[0],P[1],12)); n.S.layer='weapon'; n.chain(list(P),[.85]*len(P),CORD,.3)
            if q.get('loop'): n.ring(P[-1]+A(q['loop'],0,0),q.get('lax',(.1,1,.6)),q['loop'],.9,CORD,1.2)
            n.S.layer='body'
        if q.get('bush'):
            lv=q['bush']; n.S.layer='body'; c=A(q['x']-1,0,0)
            h=34 if lv>1 else 46; rx_=17 if lv>1 else 15
            [boot(n,c+A(x,14,z),c+A(x,4,z),A(1,0,.25*(1 if z>0 else -1)),0,s.boot,None,SOLE,size=1.0,top=.5) for x,z in((8,9),(12,-6))]; n.ell(c+A(0,h*.42,0),(rx_-2.4,h*.46,13),SHADE,1); leaves(n,c+A(0,h*.42,0),(rx_,h*.54,15),560 if lv>1 else 420,13+lv,low=-.78,face=((.55,0,1),.90) if lv>1 else ((.7,.3,.8),.84))
            leaves(n,c+A(0,5,0),(rx_+2,7,17),120,21,low=-.4)
            if lv>1:
                e=c+A(rx_*.55,h*.52,rx_*1.0); n.ell(e-A(.6,0,2.4),(6.4,3.8,2.6),BLK,0); [n.ell(e+A(x,0,.4),(1.7,1.7,1.2),Mat('b88a10 ecc02c ffe47a fff8d8',glow=1,bias=.2),0) for x in(-2.8,2.8)]
                n.chain([c+A(3,h*.9,4),c+A(1,h*1.18,5),c+A(-2,h*1.3,6)],[1.1,.9,.3],BOW,.4); n.cone(c+A(1,h*1.18,5),c+A(5,h*1.22,5),1.9,.3,LF[2])
M=Poach(); C=dict(size=(272,190),foot=(128,20)); D=shooter(M,C); FT=dict(fR=(-13,6,7),fL=(12,6,-7)); G_=10
def rows():
    A_=lambda pel,g,d,**k:D(**hold(pel,k.pop('fR',FT['fR']),k.pop('fL',FT['fL']),g,d,lead='R',gap=-G_,**{**dict(eR=(-.8,-.6,.7),eL=(.2,-1,-.3),hyaw=4),**k}))
    I=lambda b=0,**k:A_((-3,28.6-b*.7,0),(8,39-b,13),(.90,-.34,.05),**{**dict(lean=20+b,twist=14,hpitch=8-b,face='shut',wind=(-1-b*.4,0,0)),**k})
    idle=[I(),I(.9),I(1.5,hyaw=20,face='calm'),I(.7,hyaw=-8)]
    creep=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; p.update(pel=(0,27+dy*.6,0),lean=24,twist=14,hpitch=10,hyaw=4,wpn=('R',(.90,-.34,.05),(.34,.94,0)),hR=(7,38+dy,13),hL=(16,35+dy,4),eR=(-.8,-.4,.7),eL=(.2,-1,-.3),wind=(-6,1,0),face='shut'); creep.append(D(**p))
    G0=dict(wpn=((2,20,15),(.96,-.26,0),(.26,.96,0)),hR=(2,22,15),hL=(9,22,-8),eR=(-.8,-.3,.6),eL=(.3,-1,-.4),fR=(-9,6,9),fL=(9,6,-9))
    gnd=[D(pel=(-3,22,0),lean=26,twist=8,hpitch=-4,face='shut',**G0),D(pel=(-2,14,0),lean=34,twist=0,hpitch=-20,bush=1,**{**G0,'wpn':None}),D(pel=(-2,12,0),lean=36,hpitch=-24,bush=2,**{**G0,'wpn':None}),D(pel=(-2,12.8,0),lean=36,hpitch=-24,bush=3,**{**G0,'wpn':None})]
    w1=[A_((-4,31,0),(7,50,13),(.97,-.18,0),lean=12,twist=6,face='angry'),A_((-5,31.4,0),(5,59,10),(1,.02,-.05),lean=6,twist=-6,hyaw=2,hpitch=-2,face='angry',eL=(.1,-1,-.4),wind=(0,0,0)),A_((-6,30,0),(4,58,10),(1,.02,-.05),lean=8,twist=-8,hyaw=2,hpitch=-4,face='angry',fR=(-16,6,7),wind=(0,0,0))]
    a1=[A_((-10,31,0),(-2,60,10),(.98,.16,-.05),lean=-6,twist=-10,hyaw=2,face='shout',fR=(-17,6,7),loaded=0,wind=(6,2,0)),A_((-9,31,0),(0,58,10),(.99,.12,-.05),lean=-2,twist=-8,hyaw=2,face='grin',fR=(-17,6,7),loaded=0,wind=(3,1,0)),A_((-5,27,0),(5,40,13),(.80,-.60,0),lean=30,twist=12,hpitch=-6,face='shut',loaded=0),I(1)]
    S1=dict(wpn=((-7,30,15),(.3,-.95,0),(1,.3,0)),hR=(-7,32,15),eR=(-.9,-.1,.5))
    w2=[D(pel=(-4,32,0),**FT,lean=6,twist=14,hL=(10,52,-12),eL=(.2,-.9,-.5),face='shut',cord=['L',(13,42,-9),(8,36,-6)],loop=5,**S1),D(pel=(-4,33,0),**FT,lean=-2,twist=2,hyaw=2,hL=(2,82,-8),eL=(.6,-.5,-.6),face='grin',wind=(1,0,0),cord=['L',(-8,88,-8),(-18,86,-2)],loop=7,**S1),D(pel=(-5,33,0),**FT,lean=-4,twist=-8,hyaw=2,hL=(0,84,-8),eL=(.6,-.5,-.6),face='angry',wind=(2,1,0),cord=['L',(12,93,-10),(22,85,-14)],loop=7,**S1)]
    a2=[D(pel=(3,30,0),fR=(-16,7,7),fL=(17,6,-6),lean=20,twist=20,hyaw=-4,hL=(30,58,-4),eL=(.2,-.9,.3),face='shout',wind=(-8,3,0),cord=['L',(42,58,0),(52,40,2)],loop=7,**S1),D(pel=(6,27,0),fR=(-17,7,7),fL=(20,6,-6),pR=-22,lean=32,twist=24,hyaw=-6,hL=(36,40,-2),eL=(.2,-.7,.5),face='shout',wind=(-10,6,0),cord=['L',(52,22,3),(58,7,5)],loop=8,lax=(0,1,0),**S1),D(pel=(-8,29,0),fR=(-17,6,7),fL=(13,9,-6),pL=14,lean=-14,twist=-4,hyaw=2,hL=(8,42,8),eL=(-.6,-.5,.7),face='angry',wind=(8,2,0),cord=['L',(30,30,6),(48,8,6)],loop=5.4,lax=(.1,1,0),**S1),D(pel=(-9,28.4,0),fR=(-17,6,7),fL=(12,8,-6),pL=10,lean=-16,twist=-8,hyaw=2,hL=(2,40,11),eL=(-.8,-.4,.6),face='grin',wind=(6,1,0),cord=['L',(24,30,8),(40,8,7)],loop=4.0,lax=(.1,1,0),**S1),I(1)]
    ht=[D(**{**hits()[0],'pel':(-6,32,0),'wpn':('R',(.5,.85,.1),(-.9,.5,0))}),D(**{**hits()[1],'pel':(-3,28,0),'lean':30,'wpn':('R',(.6,-.8,.1),(.8,.6,0))})]
    sg=[D(pel=(-2,26-b,0),**FT,lean=30+b*2,twist=4,hyaw=6,hpitch=-20-b*3,hR=(14,30,14),hL=(8,20-b,-9),eR=(-.6,-.3,.8),eL=(-.3,-.8,-.5),wpn=('R',(.35,-.94,0),(.94,.35,0)),face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    K=dict(yaw=44,pel=(-5,17,0),fR=(-19,6,8),fL=(8,6,-8),kR=(1,-.2,.3),pR=-55)
    de=[D(pel=(-5,31,0),yaw=46,fR=(-11,6,7),fL=(10,9,-6),pL=16,lean=-8,hR=(-6,58,20),hL=(18,58,-14),eR=(-.8,-.5,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,24,18),(.6,-.8,.2),(.8,.6,0)),wind=(4,2,0)),D(**K,lean=12,hR=(12,36,14),hL=(20,36,-4),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),wpn=((16,36,10),(.9,.1,-.4),(0,1,0)),loaded=0,face='sad',hpitch=-12),D(**K,lean=18,hR=(22,44,8),hL=(31,44,-2),eR=(-.2,-.8,.6),eL=(.1,-.9,-.3),wpn=((31,45,3),(-.90,.06,.42),(0,1,0)),loaded=0,face='sad',hpitch=-20),D(**K,lean=20,hR=(21,43,8),hL=(30,43,-2),eR=(-.2,-.8,.6),eL=(.1,-.9,-.3),wpn=((30,44,3),(-.90,.06,.42),(0,1,0)),loaded=0,face='calm',hpitch=-24)]
    return [('Idle','watches, very low',idle,'16 14 20 14'),('Creep','',creep,'9 9 9 9 9 9'),('Goes to ground','last two drawings loop while he waits',gnd,'8 8 30 30'),('Warning 1','brings the crossbow to his shoulder',w1,'8 10 16'),('Attack 1','looses (the bolt in flight is an effect)',a1,'4 8 14 10'),('Warning 2','whirls the snare',w2,'8 8 10'),('Attack 2','throws it at your feet and pulls',a2,'4 10 6 16 10'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','hands over the crossbow, butt first',de,'10 14 14 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[2][2][1],R[2][2][2],R[2][2][3],R[4][2][0],R[0][2][0]],z=3,cols=5)
    else: import sheet; sheet.go('poacher','The Poacher','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the leaves flicker a little between drawings.',move=-1.2,fx=480)
