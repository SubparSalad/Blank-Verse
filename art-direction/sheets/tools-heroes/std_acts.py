"""The Standard's poses. A standard-bearer: upright, formal, every blow carries the colours with it, and they talk to the sword."""
from cast import *
import kit
B=K_.B
def shot(p,layers=False,**k): return shoot(standard,standard.face,p,layers,**k)
N=(.05,0,1)
def g2(c,d,flag=1,n=N,sp=4.0,**k):
    """both hands on the grip: c the grip's middle, d towards the tip"""
    c=A(*c); u=nrm(A(*d)); return {**dict(hR=tuple(c+u*1.0+A(0,0,1.5)),hL=tuple(c-u*(sp+2.0)-A(0,0,1.5)),aR=None,aL=None,wpn=(tuple(c),tuple(u),n,flag)),**k}
def one(c,d,flag=1,n=N,**k): return {**dict(hR=tuple(c),wpn=('R',tuple(nrm(A(*d))),n,flag)),**k}
def plant_(x,z,flag=1,y=74.5,**k): return {**dict(wpn=((x,y,z),(0,-1,0),N,flag),hR=(x-.5,y+1,z+3)),**k}
BASE=dict(standard.ready); BASE.update(g2((-10,65,17),(-.3,.95,.02),1))
def o(**k): return {**BASE,**k}
def ready(b=0,**k): return o(**{**dict(pel=(-2,45-b*.8,0),**g2((-10,65-b,17),(-.3,.95,.02),1),wind=(-9-b*2,1+b*.6,0),ph=1+b*1.3),**k})
WH=Mat('f4f7f2 ffffff',bias=.5); WC=Mat('b9a4f0 e6dcff ffffff',bias=.4); GW=Mat('f58a1c ffbe45 fff0b0 ffffff',bias=.5)
def cut(a,b,w=1.6,bend=0,z=12):
    def f(S,j):
        S.layer='fx'; p,q=A(*a,z),A(*b,z); m=nrm(q-p); s_=A(-m[1],m[0],0); n=9; P=[p+(q-p)*t+s_*bend*4*t*(1-t) for t in np.linspace(0,1,n)]; S.chain(P,[max(.25,w*math.sin(math.pi*t)**.7) for t in np.linspace(0,1,n)],WH if w>1.4 else WC,.1); S.layer='body'
    return f
def burst(x,y=2.0,r=14,n=7,z=10):
    """grit thrown up where the point strikes the ground"""
    def f(S,j):
        S.layer='fx'
        for k in range(n):
            a=math.radians(10+160*k/(n-1)); d=A(math.cos(a),math.sin(a),0); c=A(x,y,z); S.cone(c+d*r*.45,c+d*r*(1.0 if k%2 else .75),1.0,.25,WH if k%2 else WC)
        S.layer='body'
    return f
def spark(x,y,r=6,z=20):
    """the sword's eye answering"""
    def f(S,j):
        S.layer='fx'; c=A(x,y,z)
        for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0)): S.cone(c+A(*d)*3.4,c+A(*d)*r,.9,.2,GW)
        S.layer='body'
    return f
# ---- what the shared rows ask: where the hands and the sword are
def arm(state,i,j):
    s=j.sh[1]; l=j.sh[-1]; p=j.pel
    if state=='run':
        sw=(8,3,-5,-8,-3,5)[i]; return dict(hR=tuple(s+A(8,-8+abs(sw)*.2,3)),hL=tuple(l+A(sw*1.5-1,-22+abs(sw)*.6,-2)),eR=(-.4,-1,.4),eL=(-1,-.2,-.6),wpn=('R',tuple(nrm(A(-.9,.43+(i%3)*.03,.02))),N,1))
    if state=='dash': return g2(p+A(14,15+i,14),(1,.04,0),1,brow='angry',wind=(-20,3,0))
    if state=='jump':
        c,d=[((-2,13,14),(-.86,.5,0)),((2,22,14),(-.75,.66,0)),((0,24,14),(-.98,.2,0)),((0,22,14),(-.9,.43,0)),((-2,15,14),(-.86,.5,0))][i]; return g2(p+A(*c),d,1,brow='angry' if i==4 else 'flat')
    if state=='guard': return g2(p+A(15-i*7,18,13),((-.08,1,0),(-.38,.92,0))[i],1)
    if state=='item': return dict(**plant_(-17,-2,1),gR='fist',hL=[tuple(l+A(12,-6,16)),tuple(l+A(14,6,18)),tuple(l+A(9,-18,8))][i],gL=('two','fist','open')[i],eL=(-.2,-1,-.6))
    if state=='hit':
        if i==0: return dict(**one(tuple(s+A(-9,3,7)),(-.62,.78,0),1),hL=tuple(l+A(-12,4,-4)),gL='open',eL=(-.4,.2,-1))
        return dict(**g2(p+A(17,9,13),(.93,-.36,0),1),eR=(-.4,-1,.5))
    if state=='down': return dict(wpn=((24,76,16),(.8,.6,0),N,1),hR=tuple(s+A(8,-4,8)),hL=tuple(l+A(-12,2,-4)),gR='open',gL='open',eR=(.2,-.6,.8),eL=(-.3,.6,-.6))
    if state=='floor': return dict(wpn=((-26,3.0,27),(1,.02,.04),(0,.8,.6),1),hR=((-22,5,24),(-26,4,20))[i],hL=((-30,16,-18),(-28,6,-16))[i],gR='open',gL='open',eR=(0,.2,1),eL=(0,.4,-1),aR=(.6,0,.8),aL=(.6,0,-.8))
    if state=='up':
        if i<2: return dict(**plant_(9,9,1),hL=tuple(p+A(9,(0,6)[i]+1,-14)),gL='flat' if i==0 else 'fist',eR=(-.3,-1,.6),eL=(-.4,-.2,-1))
        return {}
    if state in('low','dizzy'): return dict(**plant_(16+(i*2 if state=='dizzy' else 0),10,1),hL=tuple(l+A(2,-24,2)) if state=='low' else tuple(l+A(-5,-20,-6)),gL='open',eR=(-.3,-1,.6),eL=(-1,-.3,-.4))
    if state=='fallen': return dict(wpn=((3,70,2),(.18,-.98,0),N,1),hR=(2.5,71,6),hL=tuple(p+A(12,4-i,-6)),gL='flat',aL=(.3,-1,0),eR=(-.2,-1,.8),eL=(-.6,.2,-1))
    return {}
C=dict(B=B,ready=BASE,arm=arm); M=kit.common(C)
# ---- battle
ENT=[o(yaw=20,twist=0,lean=6,pel=(-7,45,0),fR=(-20,6.2,8),fL=(8,9,-6),pL=10,**one((2,64,14),(-.9,.43,0),2),hL=(-4,52,-12),eL=(-1,-.2,-.6),brow='flat',wind=(-6,0,0)),
 o(yaw=40,twist=6,pel=(-3,46,0),**g2((0,71,17),(-.25,.97,0),2),brow='flat',mouth='small',wind=(-5,0,0)),
 o(yaw=40,twist=0,pel=(-2,42,0),lean=12,fR=(-20,6.6,8),**plant_(19,8,1),hL=(16,69,3),eR=(-.3,-1,.6),eL=(-.2,-1,-.6),brow='angry',mouth='open',wind=(-16,8,0),ph=2.0,extra=(burst(19),)),
 o(yaw=50,twist=-4,pel=(-3,46,0),lean=-3,**plant_(19,8,1,y=75.5,hR=(18.5,77,11)),hL=(5,70,11),gL='fist',eL=(-1,-.5,-.5),eyes='shut',brow='flat',hpitch=-7,wind=(-12,3,0),ph=3.0),
 ready(0,wind=(-12,4,0))]
READY=[ready(0),ready(.6),ready(1),ready(.5)]
TK=dict(pel=(-3,45,0),lean=2,twist=4,yaw=52,**g2((-5,62,18),(1,.14,0),1,n=(0,0,1),sp=5),eR=(-.2,-1,.8),eL=(-1,-.6,.3),wind=(-6,0,0),hyaw=4)
TALK=[o(**TK,eyes='down',hpitch=-14,mouth='open',brow='up'),o(**TK,eyes='down',hpitch=-10,mouth='shut',htilt=9,extra=(spark(12,66),)),o(**TK,eyes='down',hpitch=-14,mouth='small',brow='flat',htilt=4,extra=(spark(3,63.5,5,22),)),
 o(**TK,eyes='up',hpitch=4,mouth='small',brow='angry'),o(**TK,eyes='shut',hpitch=-16,mouth='shut',brow='flat'),o(**TK,eyes='happy',hpitch=-6,mouth='grin',brow='up')]
ONE=[o(yaw=46,twist=24,pel=(-9,44,0),lean=-6,**g2((-13,66,16),(1,.05,0),1),eR=(-1,.1,.6),eL=(-1,-.6,.2),brow='angry',wind=(-4,0,0)),
 o(yaw=30,twist=-36,pel=(8,36,0),lean=22,hyaw=26,fR=(-20,6.6,8),pR=-20,fL=(30,6.2,-5),**g2((27,62,11),(1,.01,0),1),eR=(-.4,-1,.6),eL=(-.1,-1,-.5),brow='angry',mouth='open',wind=(-22,3,0)),
 o(yaw=30,twist=-40,pel=(10,35,0),lean=24,hyaw=30,fR=(-20,7.6,8),pR=-30,fL=(30,6.2,-5),**g2((27,61,11),(1,0,0),1),eR=(-.4,-1,.6),eL=(-.1,-1,-.5),brow='angry',mouth='grit',wind=(-13,4,0),ph=2.4,extra=(cut((58,66),(103,61),1.8,2),cut((52,55),(92,56),1.0,0))),
 o(yaw=36,twist=-10,pel=(1,43,0),lean=8,fR=(-20,6.6,8),fL=(20,6.2,-5),**g2((10,66,15),(.55,.84,0),1),brow='flat',wind=(-7,2,0))]
TWO=[o(yaw=24,twist=-34,pel=(-1,44,0),lean=4,fR=(-16,6.2,6),fL=(16,6.2,-5),**g2((-7,61,17),(-.92,.14,.36),1),eR=(-1,-.4,.6),eL=(-.6,-1,.2),brow='angry',wind=(-7,1,0),hyaw=20),
 o(yaw=-50,twist=-14,hyaw=62,pel=(4,45,0),lean=2,fR=(22,12,-1),tR=40,fL=(-14,11,4),pL=-16,tL=10,**g2((10,59,16),(.3,-.06,.95),1,n=(0,1,0)),eR=(.6,-1,.2),eL=(-1,-.4,.4),brow='angry',mouth='shut',wind=(-12,4,5)),
 o(yaw=-36,twist=24,hyaw=40,pel=(9,40,0),lean=18,fR=(26,6.2,-2),tR=20,fL=(-20,7.4,5),pL=-24,**g2((24,56,6),(.97,.04,.22),1),eR=(.1,-1,.5),eL=(-.3,-1,-.5),brow='angry',mouth='shout',wind=(-18,7,6),flare=1.2,extra=(cut((-20,70),(104,60),2.2,-18,18),)),
 o(yaw=-32,twist=34,hyaw=34,pel=(10,38,0),lean=22,fR=(26,6.2,-2),tR=20,fL=(-20,7.4,5),pL=-24,**g2((14,57,-11),(.55,.08,-.83),1),eR=(.4,-.6,-.6),eL=(-.4,-.6,-1),brow='angry',wind=(-8,8,4),flare=1.15),
 o(yaw=22,twist=6,pel=(3,46,0),lean=8,hyaw=8,fR=(-14,11,6),fL=(19,10,-5),**g2((2,62,18),(-.3,.95,0),1),wind=(-6,3,0))]
THREE=[o(yaw=44,twist=20,pel=(-7,36,0),lean=20,fR=(-20,6.2,7),fL=(17,6.2,-6),**g2((-6,45,16),(-.98,-.06,0),1),eR=(-1,-.1,.6),eL=(-.6,-.8,0),brow='angry',wind=(-4,0,0)),
 o(yaw=34,twist=-16,pel=(1,43,0),lean=4,fR=(-22,6.2,7),fL=(21,6.2,-5),**g2((19,66,14),(.74,.67,0),1),brow='angry',mouth='open',wind=(-14,-4,0),extra=(cut((66,30),(72,112),2.0,-18),)),
 o(yaw=40,twist=6,pel=(2,46,0),lean=-8,fR=(-22,6.2,7),fL=(21,6.2,-5),**g2((1,97,13),(-.8,.6,0),1),eR=(.4,-.3,1),eL=(-.2,.2,-1),brow='angry',mouth='shut',hpitch=6,wind=(-8,0,0),ph=2.2),
 o(yaw=30,twist=-20,pel=(9,37,0),lean=24,hyaw=20,fR=(-26,6.6,7),pR=-16,fL=(27,6.2,-5),**g2((26,52,12),(.9,-.43,0),1),eR=(-.2,-.6,1),eL=(-.2,-.8,-.8),brow='angry',mouth='shout',wind=(-10,16,0),flare=1.2,extra=(cut((36,132),(96,26),2.6,-20),)),
 o(yaw=30,twist=-22,pel=(10,35,0),lean=27,hyaw=20,fR=(-26,7.6,7),pR=-26,fL=(27,6.2,-5),**g2((28,48,12),(.93,-.36,0),1),eR=(-.2,-.6,1),eL=(-.2,-.8,-.8),brow='angry',mouth='grit',wind=(-6,9,0),extra=(burst(96,8,11),))]
AP=dict(pel=(-2,72,0),fR=(-22,60,5),fL=(3,53,-4),pR=-80,pL=-44)
AIR=[o(**AP,lean=-4,**g2((-3,99,13),(-.9,.43,0),1),eR=(.5,-.3,.8),eL=(-.3,.2,-1),brow='angry',mouth='shut',wind=(-4,-8,0),hpitch=-8),
 o(**AP,lean=24,**g2((19,83,13),(.62,-.78,0),1),eR=(-.1,-.8,.8),eL=(-.2,-.7,-.8),brow='angry',mouth='shout',wind=(-6,19,0),flare=1.2,extra=(cut((20,126),(70,24),2.4,-18),)),
 o(**AP,lean=28,**g2((16,79,13),(.46,-.89,0),1),eR=(-.3,-.6,.8),eL=(-.2,-.5,-.8),brow='angry',mouth='shut',wind=(-3,22,0),flare=1.25,hpitch=-10)]
RAL=[o(yaw=50,twist=0,pel=(-3,46,0),lean=-3,**g2((13,68,14),(0,1,0),1),eR=(-.6,-1,.6),eL=(-.4,-1,-.6),eyes='shut',brow='flat',mouth='small',wind=(-8,4,0)),
 o(yaw=40,twist=0,pel=(-2,41,0),lean=14,fR=(-22,6.6,8),fL=(17,6.2,-6),**plant_(17,9,1),hL=(14,69,4),eR=(-.3,-1,.6),eL=(-.2,-1,-.6),brow='angry',mouth='grit',wind=(-6,10,0),extra=(burst(17,2,18,9),)),
 o(yaw=56,twist=-14,pel=(-3,46,0),lean=-6,**plant_(17,9,1,y=75.5),hL=(-22,90,-12),gL='open',aL=(-.3,1,0),eL=(-1,.2,-.4),brow='angry',mouth='shout',hpitch=8,wind=(-20,9,0),ph=2.6,flare=1.25,extra=(cut((-6,108),(-34,128),1.3,0,0),cut((8,112),(10,138),1.3,0,0),cut((22,104),(48,126),1.3,0,0))),
 o(yaw=56,twist=-14,pel=(-3,46,0),lean=-5,**plant_(17,9,1,y=75.5),hL=(-23,89,-12),gL='open',aL=(-.3,1,0),eL=(-1,.2,-.4),eyes='happy',brow='up',mouth='laugh',hpitch=6,wind=(-18,5,0),ph=4.1),
 o(yaw=44,twist=8,**one((2,66,16),(-.86,.5,0),1),hL=(-10,52,-10),brow='up',mouth='smile',wind=(-10,2,0))]
UPR=dict(yaw=50,twist=0,pel=(-4,45,0),lean=2,**g2((13,64,14),(0,1,0),1),eR=(-.6,-1,.6),eL=(-.4,-1,-.6))
LAST=[o(**UPR,eyes='shut',brow='flat',mouth='small',hpitch=-8,wind=(-5,0,0)),
 o(**UPR,eyes='wide',brow='angry',mouth='open',wind=(-7,12,0),flare=1.2,extra=(spark(13,73,11),)),
 o(yaw=56,twist=30,pel=(-8,39,0),lean=4,fR=(-20,6.2,7),fL=(16,6.2,-5),**g2((-13,68,16),(-.9,.43,0),1),eR=(-1,0,.6),eL=(-.8,-.6,.2),brow='angry',mouth='grit',wind=(10,4,0),hyaw=14),
 o(yaw=-58,twist=-10,hyaw=66,pel=(2,42,0),lean=8,fR=(20,12,-1),tR=40,fL=(-13,11,4),pL=-16,tL=10,**g2((12,62,17),(.3,.1,.95),1,n=(0,1,0)),eR=(.6,-1,.2),eL=(-1,-.4,.4),brow='angry',wind=(-6,6,10),flare=1.25,extra=(cut((-48,58),(34,50),2.0,14,24),)),
 o(yaw=30,twist=-4,pel=(6,66,0),lean=8,fR=(-18,46,5),fL=(10,45,-4),pR=-74,pL=-40,**g2((-1,98,13),(-.75,.66,0),1),eR=(.5,-.3,.8),eL=(-.3,.2,-1),brow='angry',mouth='open',wind=(-8,-12,0),hpitch=-6,flare=1.2),
 o(yaw=28,twist=-14,pel=(12,48,0),lean=26,fR=(-20,22,6),fL=(25,15,-4),pR=-60,pL=-20,**g2((32,72,11),(.93,.36,0),1),eR=(-.3,-.8,.8),eL=(-.2,-.6,-.8),brow='angry',mouth='shout',wind=(-20,10,0),extra=(cut((-40,128),(96,116),2.8,-26),)),
 o(yaw=30,twist=-18,pel=(12,33,0),lean=30,fR=(-26,7.2,7),pR=-26,fL=(30,6.2,-5),**g2((31,47,10),(.9,-.43,0),1),eR=(-.2,-.6,1),eL=(-.2,-.8,-.8),brow='angry',mouth='grit',wind=(-12,20,0),flare=1.3,extra=(cut((78,140),(94,16),3.0,-11),burst(92,5,14,9))),
 o(yaw=30,twist=-18,pel=(12,32.5,0),lean=30,fR=(-26,7.6,7),pR=-28,fL=(30,6.2,-5),**g2((31,46,10),(.9,-.43,0),1),eR=(-.2,-.6,1),eL=(-.2,-.8,-.8),eyes='shut',brow='flat',mouth='shut',wind=(-7,11,0),flare=1.15,extra=(burst(92,5,11,7),)),
 o(yaw=64,twist=0,hyaw=-6,pel=(-3,46,0),lean=-2,fR=(-16,12,7),fL=(12,6.2,-5),**one((-2,65,17),(-.88,.47,0),1),hL=(-14,52,-6),gL='flat',eyes='half',brow='up',mouth='smile',wind=(-11,3,2))]
HOLD=[o(yaw=44,twist=24,pel=(-6,44,0),lean=-4,**one((-12,72,17),(-.6,.8,0),1),hL=(14,66,-8),gL='open',aL=(1,.2,0),eL=(-.2,-1,-.4),brow='angry',wind=(-10,6,0)),
 o(yaw=30,twist=-24,pel=(5,41,0),lean=14,fR=(-22,6.6,7),fL=(22,6.2,-5),**g2((18,66,14),(.62,.78,0),1),brow='angry',mouth='shout',wind=(22,4,0),ph=2.0),
 o(yaw=34,twist=-6,pel=(-3,42,0),lean=-6,fR=(-22,6.2,7),fL=(20,6.2,-5),**g2((6,58,16),(.55,.84,0),1),eR=(-1,-.4,.5),eL=(-1,-.6,-.4),brow='angry',mouth='grit',wind=(20,-6,0),ph=3.5)]
FIRM=[o(yaw=42,twist=0,pel=(-6,41,0),lean=8,**plant_(14,8,2),hL=(12,68,3),eR=(-.3,-1,.7),eL=(-.2,-1,-.7),brow='angry',mouth='shut',wind=(-3,0,0)),
 o(yaw=42,twist=0,pel=(-8,37,0),lean=15,fR=(-24,6.6,8),pR=-12,**plant_(14,8,2,y=73),hL=(12,66.5,3),eR=(-.3,-1,.7),eL=(-.2,-1,-.7),brow='angry',mouth='grit',wind=(-6,1,0),hpitch=-6),
 o(yaw=42,twist=0,pel=(-8,37.5,0),lean=15,fR=(-24,6.6,8),pR=-12,**plant_(14,8,2,y=73),hL=(12,66.5,3),eR=(-.3,-1,.7),eL=(-.2,-1,-.7),eyes='shut',brow='angry',mouth='shut',wind=(-2,0,0),hpitch=-10)]
VIC=[o(yaw=46,twist=4,pel=(-3,46,0),**g2((12,69,15),(0,1,0),1),brow='up',mouth='smile',wind=(-9,5,0)),
 o(yaw=52,twist=0,pel=(-3,43,0),lean=8,**plant_(18,10,1),hL=(17,69,5),eR=(-.3,-1,.6),eL=(-.2,-1,-.6),brow='flat',mouth='shut',wind=(-13,7,0),extra=(burst(18,2,12),)),
 o(yaw=58,twist=-10,pel=(-3,46,0),lean=-2,**plant_(18,10,1,y=75.5),hL=(6,72,12),gL='fist',eL=(-1,-.5,-.3),eyes='shut',brow='flat',mouth='shut',hpitch=-12,wind=(-10,2,0),ph=2.2),
 o(yaw=52,twist=-4,pel=(-3,46,0),lean=2,**plant_(18,10,1,y=75.5),hL=(-15,52,-6),eL=(-1,.2,-.3),gL='fist',hyaw=20,eyes='down',hpitch=-8,mouth='open',brow='up',wind=(-9,1,0),ph=3.4,extra=(spark(18,67,5),)),
 o(yaw=60,twist=0,pel=(-3,46.5,0),lean=-3,**plant_(18,10,1,y=75.5),hL=(-15,52,-6),eL=(-1,.2,-.3),hyaw=-4,eyes='happy',mouth='grin',brow='up',htilt=8,wind=(-9,1,0),ph=4.6)]
BATTLE=[('Entrance: the colours are planted',ENT,'10 10 20 22 12'),('Ready',READY,'16 14 16 14'),('Waiting habit: asks the sword',TALK,'22 26 22 16 20 30'),
 ('Run',M['RUN'],'7 7 7 7 7 7'),('Dash',M['DASH'],'6 10'),('Jump and land',M['JUMP'],'5 6 10 6 8'),
 ('Attack 1: Colours forward',ONE,'10 4 18* 10'),('Attack 2: Sweeping bar',TWO,'10 5 16* 8 10'),('Attack 3: Raise and fall',THREE,'10 5 12 5 22'),('Air attack',AIR,'8 4 16'),
 ('Flourish: Rally the line',RAL,'16 8 24 24 12'),('Stronger flourish: Last colours',LAST,'18 20 10 5 10 5 8 22 30'),('Hold a foe: wound in the banner',HOLD,'10 8 26'),('Standing firm',FIRM,'10 14 26'),
 ('Line Break',M['BREAK'],'6 8 8'),('Guard and struck',M['GUARD'],'20 10'),('Use an item',M['ITEM'],'12 16 20'),('Hit, high and low',M['HIT'],'12 14'),('Knocked down',M['DOWN'],'6 8 30'),('Getting up',M['UP'],'14 10 8'),
 ('Low health',M['LOW'],'30 26'),('Dizzy',M['DIZZY'],'16 16'),('Fallen',M['FALLEN'],'40 40'),('Victory: the colours stand',VIC,'10 12 26 26 40')]
# ---- town: the sword rides on the back with the colours wound round it
def back(S,j):
    bsword(S,j.C(-10.5,29,8),j.Rc@A(0,-.92,-.39),j.Rc@A(1,0,0),A(*j.q['wind']),1,2)
def own(t,H,HD,I):
    TS=dict(extra=()); across=lambda dy=0,**k:t(**{**TS,**g2((-8,62+dy,15),(1,.06,0),1,n=(0,0,1),sp=3),'eR':(-1,-.8,.2),'eL':(1,-.8,.2),**k})
    rub=lambda x,y,**k:t(**{**TS,'wpn':('L',(1,.12,0),(0,0,1),1),'hL':(-10,60,13),'eL':(1,-1,0),'hR':(x,y,19),'gR':'flat','aR':(.7,.1,.3),'eR':(-1,-.7,.2),**k})
    up=lambda **k:t(**{**TS,**plant_(-17,4,1),'eR':(-1,-.6,-.1),**k})
    return [('Talks with the sword',[across(eyes='down',hpitch=-15,mouth='open',brow='up'),across(eyes='down',hpitch=-12,htilt=9,mouth='shut',extra=(spark(0,63),)),across(eyes='happy',hpitch=-8,mouth='grin',brow='up')],'26 30 40'),
     ('Polishes the eye',[rub(2,64,eyes='down',hpitch=-15,mouth='small'),rub(-1,61,eyes='down',hpitch=-15,mouth='small'),rub(1,70,eyes='open',hpitch=-4,mouth='smile',brow='up')],'14 14 30'),
     ('Salute',[up(hL=(-2,70,12),gL='fist',eL=(1,-.6,.2),eyes='open',brow='flat',mouth='shut'),up(hL=(4,93,10),gL='flat',aL=(-1,.25,0),eL=(1,0,.3),eyes='open',brow='flat',mouth='shut')],'12 40'),
     ('Winds up the colours',[up(hL=(-13,58,12),gL='fist',eyes='down',hpitch=-12,mouth='shut',wind=(9,0,0)),up(hL=(-7,54,12),gL='fist',eyes='down',hpitch=-18,mouth='small',wind=(3,0,0),wpn=((-17,74.5,4),(0,-1,0),N,2))],'24 40')]
C['carry']=(back,)
TOWN=kit.town(C,own)
if __name__=='__main__': kit.run('the-standard','The Standard',shot,BATTLE,TOWN,(86,50,148),sys.argv,B)
