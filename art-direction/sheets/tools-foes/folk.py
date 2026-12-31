"""Clothed people for the foe kit: body, faces, cloth, and battle poses for pole, blade, axe, club and bow. All adults."""
from man import *
SKINS=dict(fair=('5c2a28 9a4f38 cc7e50 eaa56e f9cb97','7a3a30 b0623f d88c5a efae76 facd99'),tan=('43201c 7a4028 a8663c cc8a54 e6b07a','5a2c22 8c4e30 b87444 d69860 ecb880'),deep=('24120f 45241a 6c3c28 8f5638 b4774e','32190f 542d1e 7a4730 9c6340 bd845a'),pale=('5a3634 95665a c49680 e4bfa2 f8e0c8','7c5248 b08068 d4a88c ecc8a8 fae2ca'))
def skin(k): a,b=SKINS[k]; return Mat(a,bias=.05),Mat(b,bias=.24,gain=.8)
PANTG=Mat('1c1a21 2c2a31 403d43 57524f 6f675d',bias=.03); BOOTB=Mat('20140f 3c2618 5f3f25 825a34 a57a48'); SOLE=Mat('1a1210 2b1d17 41301f'); GLV=Mat('21150f 3b271b 58402c 775a3d'); STRAP=Mat('1f1410 38241a 553823 74512f')
def cloth(r,f=.10,s=0,**k): return Mat(r,pat=lambda l,q,n:l+(noise(q*[.5,.18,.5],1,s)-.5)*2*f,**k)
class Folk(Man):
    sk='fair'; pant=PANTG; boot=BOOTB; cap=None; sole=SOLE; coat=None; shirt=None; belt=STRAP; glove=GLV; sleeve=None; bootcuff=None; chest=(6.0,7.8,8.4); waist=(5.3,7.0,6.6); tail=None; hair=None; buckle=BRASS; loose=1.
    def __init__(s): s.skin,s.facem=skin(s.sk); s.facer=tuple(int(v) for v in s.facem.r[1])
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); m=s.pant; w=s.loose; n.cone(hip,kn,5.7*w,4.9*w,m,2.2,g); n.cone(kn,ank+(kn-ank)*.70,5.0*w,5.6*w,m,2.2,g); n.cone(ank+(kn-ank)*.68,ank+(kn-ank)*.60,5.4*w,4.0,m,1.2,g); s.leggear(n,hip,kn,ank,toe,side,q)
        boot(n,kn,ank,toe,pitch,s.boot,s.cap,s.sole,strap=STRAP,cuff=s.bootcuff)
    def leggear(s,*a): pass
    def torso(s,B,W,q):
        g=B.grp(); W.ell((0,1,0),(5.8,5.6,7.4),s.pant,2,g); g=B.grp(); B.ell((0,18.4,0),s.chest,s.coat,3,g); B.ell((-.2,9,0),s.waist,s.coat,3,g); B.cone((0,24,0),(.9,29.2,0),3.0,2.9,s.skin)
        o=W.at((0,4,0),rz(-q['lean']*.4)); o.ring((0,0,0),(0,1,0),6.9,1.3,s.belt,1.12,x=(0,0,1)); o.box((6.4,0,0),(.9,1.7,1.9),.4,s.buckle); q['belt']=o
        if s.tail: skirt(o,q,*s.tail)
        s.gear(B,W,q)
    def gear(s,B,W,q): pass
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); a=nrm(w-el); m=s.sleeve or s.coat; n.ell(sh,3.9,m,2,g); n.cone(sh,el,3.5,3.0,m,2,g); n.cone(el,w-a*2.6,3.1,2.8,m,1.4,g); n.cone(w-a*4.0,w-a*1.8,3.3,3.3,s.cuff or m,.4)
        hand(n,w,a,s.glove or s.skin,open=('R' if side>0 else 'L') in q['open']); s.armgear(n,sh,el,w,side,B,q)
    cuff=None
    def armgear(s,*a): pass
    def head(s,H,q):
        g=H.grp(); f=s.facem; H.ell((0,0,0),(6.9,7.3,6.2),f,2,g); H.ell((1.9,-4.2,0),(4.9,4.5,4.6),f,2.5,g); H.cone((6.6,-.9,0),(7.9,-2.2,0),.55,.85,f,.8,g); [H.ell((-.6,-1.4,6.3*z),(1.7,2.2,1.0),f) for z in(1,-1)]; s.hat(H,q)
    def hat(s,H,q): pass
def skirt(o,q,m,L=12,a0=20,a1=340,fl=4.5,rf=6.4,rs=7.6,n=5,cols=15,r=.55,wave=.8):
    """cloth hanging from the belt, angles from the front round the figure's right side"""
    wd=o.R.T@A(*q['wind']); G=np.zeros((n,cols,3)); down=o.R.T@A(0,-1,0)
    for j,an in enumerate(np.linspace(a0,a1,cols)):
        a=math.radians(an); out=A(math.cos(a),0,math.sin(a))
        for i in range(n): t=i/(n-1); G[i,j]=A(rf*math.cos(a),0,rs*math.sin(a))+out*(1+t**1.2*(fl*q['flare']+wave*math.sin(j*2.3)))+down*L*t+wd*(L/28)*t**1.4*(.35+.65*max(0,-math.cos(a)))
    o.sheet(G,r,m,.35)
def locksh(H,rows,m,k=.4):
    for b,d,L,w in rows: b=A(*b); d=nrm(d); H.chain([b,b+d*L*.5,b+d*L+A(-.02*L,-.06*L,0)],[w,w*.72,.25],m,k)
def moustache(H,m,w=5.5,drop=2.2,z=1.6): [H.curve([(7.6,-3.0,0),(7.4,-3.4,2.0*s),(5.9,-3.4-drop,w*.82*s)],z,.4,m,5) for s in(1,-1)]
def beard(H,m,L=4,seed=3,full=True):
    r=np.random.default_rng(seed); g=H.grp(); H.ell((2.6,-6.0,0),(4.9,3.2,4.7),m,1.2,g)
    for i in range(9): a=(i-4)/4; H.chain([(5.2-abs(a)*2.6,-6.0,a*4.4),(5.8-abs(a)*2.8,-8.0-L*.4,a*4.0),(5.0-abs(a)*2.6,-7.6-L*(1.1-.5*abs(a))+r.uniform(-.6,.6),a*2.8)],[2.0,1.6,.3],m,.6,g)
    if full: [H.ell((.6,-3.4,5.4*s),(2.2,4.2,1.4),m,1,g) for s in(1,-1)]
# ---------------- battle poses. g: point of the leading hand; d: direction to the business end
def hold(pel,fR,fL,g,d,side=None,lead='L',gap=20,**k):
    g,d=A(*g),nrm(A(*d)); o=g-d*gap; side=side or (-d[1],d[0],0); p=dict(pel=pel,fR=fR,fL=fL,wpn=(tuple(g),tuple(d),tuple(side)),hyaw=6); p['h'+lead]=tuple(g); p['hR' if lead=='L' else 'hL']=tuple(o); p.update(k); return p
E1=dict(eR=(-.8,.1,.7),eL=(.1,-1,-.1)); FB,FF=(-16,6,7),(14,6,-5)
def pole_ready(b=0,**k): return hold((-3,35-b,0),FB,FF,(17,42-b*.8,1),(.965,.25,.04),**{**dict(lean=10,twist=12,wind=(-3-b,b,0)),**E1,**k})
def march(i,g,d,gap=20,lead='L',**k):
    T=[((16,8,6),(-16,10,-5),18,-35,35.5),((7,6,6),(-16,17,-5),0,-60,34),((-6,6,6),(3,15,-5),-8,-20,37),((-16,10,6),(16,8,-5),-35,18,35.5),((-16,17,6),(7,6,-5),-60,0,34),((3,15,6),(-6,6,-5),-20,-8,37)][i]; dy=T[4]-36
    return hold((0,T[4],0),T[0],T[1],(g[0],g[1]+dy,g[2]),d,gap=gap,lead=lead,pR=T[2],pL=T[3],**{**dict(lean=14,twist=8*math.cos(i*1.05),wind=(-9,2+(i%3),0)),**E1,**k})
POLE_WARN=[hold((-5,34,0),FB,(12,6,-5),(8,46,2),(.985,.17,.04),lean=2,twist=22,wind=(2,1,0),**E1),hold((-9,32,0),(-19,6,7),(12,6,-5),(3,47,4),(.995,.06,.04),lean=-3,twist=30,wind=(3,1,0),face='angry',**E1),hold((-10,31.4,0),(-20,6,7),(12,6,-5),(1.5,47,4),(.995,.05,.04),lean=-4,twist=32,wind=(2,1,0),face='angry',**E1)]
POLE_THRUST=[hold((1,33,0),(-18,7,7),(18,11,-5),(22,48,0),(1,.02,0),pL=14,pR=-14,lean=16,twist=6,face='shout',wind=(-10,4,0),**E1),hold((9,28,0),(-21,8,7),(25,6,-5),(39,45,-2),(1,-.03,0),pR=-32,lean=32,twist=-14,gap=17,face='shout',wind=(-18,10,0),**E1),hold((8,28.6,0),(-21,8,7),(25,6,-5),(37,45,-2),(1,-.04,0),pR=-28,lean=30,twist=-12,gap=17,face='angry',wind=(-9,5,0),**E1),hold((2,33,0),(-17,6,7),(18,6,-5),(20,44,0),(.98,.18,.03),lean=16,twist=6,wind=(-4,1,0),**E1)]
POLE_THREE=[hold((3,32,0),(-19,7,7),(20,6,-5),(31,40,-1),(1,-.12,0),pR=-18,lean=22,twist=-4,face='angry',wind=(-10,5,0),**E1),hold((0,33,0),(-18,6,7),(20,6,-5),(16,46,2),(1,.05,0),lean=10,twist=14,face='angry',wind=(3,2,0),**E1),hold((4,32,0),(-19,8,7),(20,6,-5),(32,56,-1),(.97,.22,0),pR=-20,lean=18,twist=-6,face='angry',wind=(-10,6,0),**E1),hold((-3,32,0),(-19,6,7),(19,12,-5),(9,47,3),(1,.04,.02),pL=16,lean=0,twist=26,face='angry',wind=(4,3,0),**E1),POLE_THRUST[1],POLE_THRUST[2],POLE_THRUST[3]]
def hits(w=None,w2=None): return [dict(yaw=48,lean=-22,pel=(-8,36,0),fR=(-14,6,6),fL=(9,10,-5),pL=20,hR=(-2,56,24),hL=(15,66,-10),eR=(-.8,-.5,.6),eL=(.2,-.9,0),hpitch=-10,face='shock',wind=(12,3,0),wpn=w or ('R',(.55,.83,.1),(-.8,.5,0))),dict(yaw=42,hyaw=8,lean=36,pel=(-5,32,0),fR=(-14,6,6),fL=(11,6,-5),hR=(6,38,16),hL=(12,40,2),eR=(-.6,.4,.6),eL=(.8,.1,0),hpitch=-8,face='hurt',wind=(8,6,0),wpn=w2 or ('R',(.75,.62,.1),(-.6,.75,0)))]
def lean_on(b,gp=(22,46,8)): return dict(yaw=42,hyaw=8,lean=30+b*2,pel=(-4,29-b,0),fR=(-17,6,7),fL=(9,6,-5),hR=gp,hL=(13,34-b,4),eR=(-.4,-.6,.7),eL=(.8,.4,0),hpitch=-10-b*3,face='hurt',wpn=('R',(.04,1,0),(1,0,0)),wind=(-1,0,0))
def yields(fl):
    """gives up: drops the weapon, goes down on both knees, hands where you can see them"""
    kn=dict(yaw=44,pel=(-3,21,0),fR=(-20,6,8),fL=(-17,6,-7),kR=(1,-.2,.3),kL=(1,-.2,-.2),pR=-55,pL=-55)
    return [dict(yaw=44,lean=4,pel=(-4,33,0),fR=(-14,6,7),fL=(10,6,-5),hR=(6,50,24),hL=(16,56,-14),eR=(-.6,-.7,.6),eL=(.3,-.8,-.5),open='RL',face='shock',wind=(3,2,0),wpn=((20,24,20),(.8,.6,.1),(-.6,.8,0))),dict(lean=6,hR=(-10,61,19),hL=(18,60,-14),eR=(-1,-.4,.3),eL=(.3,-.8,-.6),open='RL',face='hurt',hpitch=-6,wpn=fl,**kn),dict(lean=12,hR=(-8,57,19),hL=(19,56,-13),eR=(-1,-.4,.3),eL=(.3,-.8,-.6),open='RL',face='sad',hpitch=-12,wpn=fl,**{**kn,'pel':(-3,20.4,0)})]
FLOOR=((4,2.6,28),(1,0,.12),(0,1,0))
# two-handed chopping weapon, held like Caz's axe but plainer
LO=dict(eR=(-.6,.3,.9),eL=(.6,-.7,.3))
def axe_ready(b=0,**k): return hold((-3,34-b,0),(-16,6,6),(14,6,-5),(4,44-b,16),(.55,.82,.05),(.82,-.55,0),lead='R',gap=-13,**{**dict(lean=10,twist=10,wind=(-3-b,b,0),eR=(-.7,-.4,.7),eL=(.6,-.7,.1)),**k})
CHOPW=[hold((-4,34,0),(-16,6,6),(12,6,-5),(-7,60,10),(-.70,.71,.1),(-.7,-.7,0),lead='R',gap=13,lean=2,twist=26,eR=(-.6,.2,.9),eL=(.2,.4,.9),wind=(3,1,0)),hold((-5,36,0),(-15,6,6),(11,9,-5),(-6,76,8),(-.80,-.55,0),(-.55,.8,0),lead='R',gap=13,lean=-12,twist=22,hpitch=6,pL=12,eR=(-.7,.6,.6),eL=(.4,.7,.7),face='angry',wind=(2,2,0)),hold((-6,36,0),(-16,6,6),(11,11,-5),(-7,77,8),(-.74,-.63,0),(-.63,.74,0),lead='R',gap=13,lean=-14,twist=24,hpitch=6,pL=16,eR=(-.7,.6,.6),eL=(.4,.7,.7),face='angry',wind=(3,1,0))]
CHOPA=[hold((6,33,0),(-18,8,6),(22,6,-5),(28,56,6),(.93,.36,0),(.36,-.93,0),lead='R',gap=13,lean=24,twist=-14,pR=-25,eR=(.2,-.8,.6),eL=(.2,-.8,-.2),face='shout',wind=(-14,14,0)),hold((8,28,0),(-20,8,6),(24,6,-5),(28,29,9),(.80,-.60,0),(-.60,-.80,0),lead='R',gap=13,lean=42,twist=-20,pR=-30,eR=(.1,.3,.9),eL=(.4,-.6,.2),face='shout',wind=(-14,18,0)),hold((6,29,0),(-19,7,6),(22,6,-5),(23,28,11),(.76,-.65,0),(-.65,-.76,0),lead='R',gap=13,lean=36,twist=-14,pR=-18,eR=(-.1,.2,.9),eL=(.4,-.6,.3),face='angry',wind=(-6,7,0)),hold((1,32,0),(-17,6,6),(17,6,-5),(12,36,16),(.75,.35,.05),(.35,-.75,0),lead='R',gap=13,lean=18,twist=6,eR=(-.6,-.2,.8),eL=(.5,-.6,.2),wind=(-3,2,0))]
def carry(i,g,d,**k):
    """run with a weapon held in the near hand, other arm swinging"""
    p=march(i,(15,46,1),(.86,.5,.04)); sw=math.cos(i*math.pi/3); p.update(hR=g,wpn=(tuple(g),tuple(nrm(d)),(-d[1],d[0],0)),hL=(6+15*sw,44+3*abs(sw),-13),eR=(-.8,-.5,.5),eL=(-.7,-.7,-.2),hyaw=4); p.update(k); return p
def stock_rows(D,ready,mv,w,a,hw=None,stag=None,floor=FLOOR,names=('','lunge')):
    ht=[D(**p) for p in hits(*(hw or (None,None)))]
    at=[D(**p) for p in a]
    return [('Idle','',[D(**ready(b)) for b in(0,.8,1.4,.8)],'13 13 13 13'),('Run','',[D(**p) for p in mv],'6 6 6 6 6 6'),('Warning 1',names[0],[D(**p) for p in w],'6 8 14'),('Attack 1',names[1],at,'4 16 8 8'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(at[0])],'hold'),('Staggered','',[D(**(stag or lean_on)(b)) for b in(0,1.6)],'16 16'),('Defeated','gives up, hands where you can see them',[D(**p) for p in yields(floor)],'10 12 hold')]
