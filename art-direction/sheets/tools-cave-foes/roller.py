"""Geode Roller: a beetle that has found the roundest, shiniest thing in the cave and will not be parted from it. It rolls the geode at you, rides it like a circus performer and hides behind it."""
from cave import *
SHELL=Mat('06181c 0c3430 14584a 24866a 50bc88 d8ffd0',bias=.09,gain=.9,gloss=.6); BAND=Mat('10382e 24866a 50bc88 9ce4a0',bias=.0,gloss=.5); DARKS=Mat('100a12 221622 382838 544056 7a6280',gloss=.3,bias=.02)
FACE_=Mat('100a12 221622 382838 544056 7a6280',bias=.08,gloss=.4); CLUB=Mat('5a2408 a44a0c ee8418 ffbc3c ffe890',bias=.16); EYE=Mat('6a5a08 c8a814 ffe040 fff6b0 ffffff',bias=.3,gain=.6,gloss=.4)
def crust(l,q,n): return l+(fbm(q,.16,11)-.5)*.34-.14*(cracks(q,.09,5)<.09)
STONE=Mat('2a2226 4a3e3e 6e5c56 948272 bcaa92 e2d6bc',pat=crust,bias=.0); LIP=Mat('5a4c48 8c7a6c c0ac94 eee2ca fffaee',bias=.04)
GEM=Mat('1c0a3c 3a1870 6834ac 9c60e0 cca4fa f8ecff',bias=.08,gloss=.8,gain=.95); GEMD=Mat('1c0a3c 3a1870 6834ac 9c60e0',bias=.02,gloss=.5); GLINT=Mat('cca4fa f8ecff ffffff',bias=.3)
R=23.
def crystal(n,base,d,l,r,m=GEM):
    d=nrm(d); tip=base+d*l; mid=base+d*(l*.68); n.cone(base,mid,r,r*.82,m,.2); n.cone(mid,tip,r*.82,.3,m,.2)
def cluster(n,d,k=1.,seed=0):
    """crystals breaking out through the crust in direction d"""
    d=nrm(d); r=np.random.default_rng(seed); s=nrm(np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0))); t=np.cross(d,s)
    n.disc(d*(R-1.2),d,7.0*k,1.4,LIP,.6); n.disc(d*(R-.4),d,5.4*k,1.4,GEMD,.3)
    crystal(n,d*(R-2),d,11*k,3.4*k)
    for i in range(5):
        a=i*72+seed*31; o=s*cosd(a)+t*sind(a); crystal(n,d*(R-1.5)+o*3.6*k,d+o*.62,(6.0+r.uniform(0,3))*k,2.0*k,GEM if i%2 else GEMD)
def geode(n,c,w,split=0):
    if not split:
        B=n.at(c,rz(-w)); B.ell((0,0,0),R,STONE)
        for i,(d,k) in enumerate((((.15,.55,.82),1.25),((-.72,-.30,.62),.95),((.78,-.48,.40),.85),((-.45,.80,-.2),.9),((.5,.45,-.6),.9),((-.1,-.9,.3),.8))): cluster(B,d,k,i+1)
        return
    # broken in two: each half lies open with its crystals up
    for s,tilt in((-1,20),(1,-24)):
        h=n.at(A(c[0]+s*(8+split*17),3+0*c[1],s*2),rz(tilt*split)); g=h.grp()
        h.ell((0,3,0),(R*.96,11,R*.9),STONE,0,g); h.disc((0,11.6,0),(0,1,0),R*.86,1.6,LIP,.5); h.disc((0,13.0,0),(0,1,0),R*.66,1.2,GEMD,.3)
        r=np.random.default_rng(7+s)
        for i in range(11):
            a=i*33+r.uniform(0,20); u=(i%3)*5.2+1.5; base=A(cosd(a)*u,12.4,sind(a)*u*.9); crystal(h,base,A(cosd(a)*u*.05,1,sind(a)*u*.05),5+r.uniform(0,6),2.6,GEM if i%3 else GEMD)
P0=dict(ball=(17,23),w=0,split=0,body=(-28,32),a=38,nod=0,turn=14,front=((22,19),(10,20)),rear=(((-38,0),(-20,0))),mid=((-46,0),(-12,2)),eye='open',ant=(0,0),open_=0,jit=0,over=0,flip=0)
def beetle(p):
    q=dict(P0); q.update(p); n=N(); c=A(q['ball'][0],q['ball'][1],0); geode(n,c,q['w'],q['split'])
    B=n.at((q['body'][0],q['body'][1],0),rz(q['a'])@rx(q['flip'])); g=B.grp()
    # wing cases: a round metal dome with a seam
    B.ell((-9,1,0),(17,12.5,14),SHELL,2,g); B.ell((-3,0,0),(14,11.5,13.4),SHELL,3,g)
    for z in(1,-1):
        for o in(4.6,10.2): B.curve([(-24,1,o*z*.55),(-14,11.4-o*.28,o*z),(-3,10.6-o*.3,o*z),(8,6,o*z*.8)],.7,.7,BAND,10,.2)
    if q['open_']:
        for z in(1,-1): B.at((-6,9,7*z),rz(-q['open_']*14)@rx(-z*q['open_']*30)).ell((-10,6,0),(15,3,7),SHELL,0)
    B.ell((-4,-6,0),(15,8,11),DARKS,2)
    th=B.at((10,2,0),rz(8)); th.ell((0,0,0),(9.5,10.5,12),SHELL,2); th.ring((-5,0,0),(1,.1,0),10.6,.8,BAND,1,.3)
    h=BigN(B.at((20,5,0),rz(q['nod']-q['a']*.75)@ry(-q['turn'])),1.12); g=h.grp(); h.ell((0,0,0),(7.6,7.0,8.4),FACE_,1.5,g); h.ell((5,-2.6,0),(5.6,3.4,7.6),FACE_,2,g)
    for i,z in enumerate((-6,-2,2,6)): h.cone((8.6,-2.8,z*.9),(13.0,-4.4,z*1.25),1.7,.5,LIP,.3)   # the rake on its face
    for z in(1,-1):
        E=q['eye']; o=A(4.6,2.6,5.6*z); v=(.7,.15,.7*z)
        if E!='shut': h.ell(o,3.4 if E!='wide' else 4.0,EYE); h.stamp(o+A(2.3,.1,2.3*z),v,{'open':['kk','kk'],'cross':['kk','kk'],'wide':['k'],'happy':['kk','..'],'dizzy':['k.','.k']}[E],{'k':'1a0c10'},tol=4)
        else: h.stamp(o+A(1.1,0,1.5*z),v,['kkkk'],{'k':'ffe890'},tol=4)
        if E=='cross': h.cone(o+A(1.4,4.2,2.4*z),o+A(3.4,1.9,-2.8*z),1.4,1.1,DARKS)
        a,b=q['ant']; a=a+(5 if z>0 else -5); e=A(8+a*.5,13+b*.6,9*z); h.curve([(2,6,3*z),(5+a*.2,11+b*.3,6*z),e],.9,.7,DARKS,8,.2)
        for k in range(3): h.ell(e+A(1.0+k*.6,k*2.2-1.4,z*k*.4),(2.6,1.1,2.2),CLUB,.3,R=rz(20))
    # legs
    def leg(a,b,pole,r=(3.0,2.2,1.2),l=(12,13),foot=True):
        a=B.inv(a) if False else a; j,e=limb(n,a,b,l[0],l[1],pole,r,DARKS,.8)
        if foot: [n.cone(e,e+A(3.4,-.6+dy,dz),1.1,.35,DARKS,.3) for dy,dz in((0,2.4),(.6,-2.4),(1.8,0))]
    for i,z in enumerate((1,-1)):
        ang,zz=q['front'][i]; t=(c+A(cosd(180-ang)*R,sind(180-ang)*R,0))*A(1,1,0)+A(0,0,zz*.72*z) if q['front'][i][0]<900 else A(q['front'][i][1],max(q['front'][i][0]-1000,0),14*z)
        leg(B.P((12,-3,9*z)),t,(-.2,.9,1.0*z),(3.1,2.3,1.3),(13,14))
    for i,z in enumerate((1,-1)):
        x,y=q['mid'][i]; leg(B.P((2,-7,10*z)),A(x,y+1.4,(17 if z>0 else 14)*z),(-.6,.5,1.1*z),(2.9,2.0,1.2),(11,12))
        x,y=q['rear'][i]; leg(B.P((-12,-6,9*z)),A(x,y+1.4,(15 if z>0 else 12)*z),(-1,.4,.8*z),(3.4,2.4,1.2),(13,14))
    return n
C=dict(yaw=32,pitch=11,size=(232,176),foot=(108,20),zoom=1.12)
def P(**k): return k
def G(a,b): return (1000+a,b)   # a front leg that is off the ball: (height, x)
ROWS=[('Idle','polishes its treasure',[P(front=((30,30),(10,20))),P(front=((48,34),(10,20)),w=10,nod=-8,ant=(4,-3),eye='happy',body=(-27,31),turn=26),P(front=((14,38),(10,20)),w=20,nod=-12,ant=(7,-5),eye='happy',body=(-28,30),turn=30),P(front=((-8,34),(10,20)),w=8,nod=-4,ant=(-3,2),body=(-28,32),turn=20)],'14 12 12 14'),
 ('Move','rolls it along',[P(w=0,rear=((-44,0),(-18,4)),mid=((-48,4),(-8,0))),P(w=30,a=34,body=(-28,30),front=((30,19),(4,20)),rear=((-34,3),(-24,0)),mid=((-42,0),(-14,4))),P(w=60,rear=((-24,4),(-34,0)),mid=((-36,0),(-18,0))),P(w=90,a=34,body=(-28,30),front=((16,19),(18,20)),rear=((-30,0),(-30,3)),mid=((-44,0),(-12,2)))],'8 8 8 8'),
 ('Warning 1','braces itself behind it',[P(a=4,body=(-36,29),ball=(19,23),front=((10,19),(0,20)),nod=4,eye='cross',rear=((-52,0),(-34,0))),P(a=-12,body=(-41,31),ball=(19,23),w=-18,front=((4,19),(-6,20)),nod=12,eye='cross',ant=(-10,-6),rear=((-60,0),(-42,0))),P(a=-19,body=(-44,33),ball=(19,23),w=-28,front=((0,19),(-10,20)),nod=18,eye='cross',ant=(-14,-8),rear=((-64,0),(-46,0)),mid=((-54,0),(-24,0)))],'7 9 15'),
 ('Attack 1','shoves it at you',[P(a=10,body=(-14,25),ball=(34,23),w=80,front=((0,19),(-6,20)),eye='cross',rear=((-44,0),(-30,0)),ant=(-20,-8)),P(a=-6,body=(-8,17),ball=(56,23),w=200,front=(G(4,30),G(4,24)),eye='cross',rear=((-46,0),(-36,0)),mid=((-28,0),(0,0)),ant=(-24,-10)),P(a=8,body=(-10,18),ball=(62,23),w=240,front=(G(8,28),G(8,20)),eye='open',rear=((-40,0),(-30,0)),mid=((-28,0),(0,0))),P(a=30,body=(-19,27),ball=(32,23),w=130,front=((24,19),(10,20)),eye='happy')],'3 5 16 9'),
 ('Warning 2','hops up on top of it',[P(a=52,body=(-18,44),ball=(16,23),front=((74,14),(62,18)),rear=((-30,8),(-14,6)),mid=((-34,18),(-4,30)),eye='open',open_=1),P(ball=(10,23),a=12,body=(2,60),front=((96,12),(108,14)),rear=((-4,44),(6,46)),mid=((2,45),(16,46)),eye='cross',nod=-4)],'8 15'),
 ('Attack 2','rides it over you like a circus act',[P(ball=(30,23),w=90,a=2,body=(22,60),front=((84,12),(100,14)),rear=((18,45),(30,44)),mid=((24,46),(38,44)),eye='happy',ant=(-22,-6)),P(ball=(50,23),w=200,a=18,body=(38,62),front=(G(66,62),G(56,58)),rear=((46,46),(50,45)),mid=((32,45),(58,43)),eye='happy',ant=(-26,-8),open_=.7),P(ball=(30,23),w=80,a=4,body=(22,60),front=((84,12),(100,14)),rear=((22,45),(32,44)),mid=((20,45),(40,43)),eye='open')],'7 16 9'),
 ('Guard','ducks behind it',[P(a=8,body=(-33,19),front=((28,18),(16,20)),nod=-10,eye='wide',rear=((-46,0),(-30,0)),ant=(-8,-16)),P(a=0,body=(-34,16),front=((30,18),(18,20)),nod=-14,eye='shut',rear=((-48,0),(-32,0)),ant=(-10,-22))],'5 hold'),
 ('Hit','',[P(a=72,body=(-38,36),ball=(20,23),front=(G(62,-6),G(44,-14)),rear=((-44,2),(-22,10)),mid=((-58,28),(-20,30)),eye='wide',nod=20,ant=(-30,-6),open_=1.2)],'28'),
 ('Held in time','',[HELD(P(a=-6,body=(-8,17),ball=(56,23),w=200,front=(G(4,30),G(4,24)),eye='cross',rear=((-46,0),(-36,0)),mid=((-28,0),(0,0)),ant=(-24,-10)))],'hold'),
 ('Staggered','on its back, pedalling at nothing',[P(ball=(42,23),w=50,body=(-32,17),a=22,flip=180,front=(G(40,-6),G(30,0)),mid=((-44,34),(-18,26)),rear=((-52,26),(-36,36)),eye='dizzy',nod=8,ant=(-6,-30)),P(ball=(42,23),w=50,body=(-32,17),a=18,flip=180,front=(G(28,4),G(42,-10)),mid=((-40,26),(-24,36)),rear=((-56,36),(-30,26)),eye='dizzy',nod=2,ant=(2,-34))],'12 12'),
 ('Defeated','its treasure breaks in two',[P(split=.25,ball=(20,23),a=30,body=(-30,26),front=((26,20),(10,22)),eye='wide',ant=(8,6),nod=10),P(split=.8,ball=(14,23),a=58,body=(-34,28),front=(G(40,-8),G(26,-4)),eye='wide',ant=(-18,-20),nod=-4,mid=((-50,0),(-20,0))),P(split=1,ball=(12,23),a=10,body=(-28,15),front=(G(0,4),G(0,-2)),eye='shut',ant=(14,-22),nod=-6,mid=((-48,0),(-14,0)),rear=((-52,0),(-30,0)))],'10 12 hold')]
if __name__=='__main__': main('geode-roller','Geode Roller','Cave foe, insect. Rolls a crystal ball, rides it and hides behind it. # drawings.',beetle,C,ROWS,rough='the glints and dust are separate effects.',move=-1.4,fx=450,effects=[
    'Small glints on the crystals (Idle and Move).',
    'Dust and grit along the floor behind the rolling ball: Move, Attack 1, Attack 2.',
    'Heavy bump where the ball strikes: Attack 1, drawing 3.',
    'Spark and a few crystal chips when a blow lands on the ball: Guard.',
    'A burst of chips and violet light as it splits: Defeated, drawing 1.'])
