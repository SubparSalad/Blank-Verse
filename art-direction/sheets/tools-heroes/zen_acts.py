"""Zenobia's poses. World axes: x to the enemy, y up, z to the viewer. She fights the way she argues: jabs, raps on knuckles, conducts."""
from zen import *
def z(**k):
    q=dict(yaw=42,hyaw=8,pel=(-3,30,0),fR=(-12,6,6),fL=(12,6,-5),lean=10,twist=6,hR=(-2,34,17),hL=(16,59,-4),eR=(-1,.1,.3),eL=(.3,-1,-.2),gL='two',aL=(.35,.95,.1),wpn=('R',(.88,.47,.05),(-.2,.3,1),44),wind=(-5,1,0),brow='angry',mouth='shut'); q.update(k); return q
def two(g,d,gap=16,face=(-.2,.1,1),back=46,lead='R'):
    """both hands on the staff: g front hand, d toward the head of the staff"""
    g,d=A(*g),nrm(A(*d)); o=g-d*gap; return dict(hR=tuple(g if lead=='R' else o),hL=tuple(o if lead=='R' else g),gL='fist',gR='fist',aL=None,wpn=(tuple(g),tuple(d),face,back))
def ready(b=0,**k): return z(**dict(dict(pel=(-3,30-b,0),hR=(-2,34-b*.8,17),hL=(16+b*.8,59-b*2.2,-4),wind=(-5-b*.7,1+b*.5,0),ph=1+b*.8,aL=(.35+b*.25,.95-b*.1,.1)),**k))
S30=dict(eR=(-.8,-.5,.5),eL=(.2,-.9,.2))
def run(fR,fL,pR,pL,pe,ph,w,tw): return z(yaw=34,hyaw=6,lean=17,twist=tw,pel=(0,pe,0),fR=fR,fL=fL,pR=pR,pL=pL,hR=(1,37+ph,15),eR=(-1,-.2,.3),wpn=('R',(.93,.36,.05),(-.2,.2,1),48),hL=(-3,31+ph,-10),gL='fist',aL=None,eL=(-.9,.2,-.4),wind=(-13,5+w,0),mouth='grit',ph=1+pe*2.1+w)
RUN=[run(*a) for a in(((14,8,5),(-15,13,-4),18,-50,31,0,0,4),((5,6,5),(-14,18,-4),0,-70,29.5,-1,2,0),((-7,6.4,5),(5,15,-4),-14,-22,32,1,3,-4),((-15,13,5),(14,8,-4),-50,18,31,0,0,-6),((-14,18,5),(5,6,-4),-70,0,29.5,-1,2,-2),((5,15,5),(-7,6.4,-4),-22,-14,32,1,3,2))]
JAB=[z(**two((-12,42,15),(.98,.18,0),-14,back=34),pel=(-5,29,0),lean=2,twist=26,wind=(-3,1,0),**S30),
 z(**two((-17,43,14),(.99,.12,0),-15,back=34),pel=(-8,28,0),fL=(11,8,-5),pL=14,lean=-3,twist=34,wind=(-4,2,0),**S30),
 z(**two((22,45,8),(1,.02,0),16,back=40),pel=(6,28,0),fR=(-17,8,6),pR=-28,fL=(20,6,-5),lean=22,twist=-14,wind=(-15,9,0),mouth='shout',**S30),
 z(**two((24,45,8),(1,.0,0),16,back=40),pel=(8,27,0),fR=(-17,8,6),pR=-32,fL=(21,6,-5),lean=25,twist=-18,wind=(-13,12,0),mouth='shout',**S30),
 z(**two((12,43,11),(.96,.2,0),14,back=42),pel=(3,29,0),fL=(17,6,-5),lean=16,twist=-2,wind=(-8,4,0),**S30)]
BONK=[z(**two((-4,50,14),(-.1,1,0),12,back=34),pel=(-3,31,0),lean=2,twist=16,wind=(-3,1,0),**S30),
 z(**two((-5,68,8),(-.75,.62,0),12,back=34),pel=(-4,33,0),fL=(9,12,-5),pL=14,lean=-10,twist=20,hpitch=6,wind=(-5,0,0),mouth='grit',eR=(-.6,.4,.8),eL=(.6,.3,.7)),
 z(**two((17,59,7),(.72,.68,0),12,back=34),pel=(4,31,0),fR=(-14,8,6),fL=(17,6,-5),pR=-25,lean=18,twist=-10,wind=(-14,14,0),mouth='shout',**S30),
 z(**two((22,36,8),(.90,-.42,0),12,back=34),pel=(6,26,0),fR=(-16,9,6),fL=(18,6,-5),pR=-32,lean=36,twist=-16,wind=(-12,19,0),mouth='shout',**S30),
 z(**two((18,37,10),(.92,-.28,0),12,back=34),pel=(4,27.5,0),fR=(-15,8,6),fL=(17,6,-5),pR=-20,lean=28,twist=-8,wind=(-7,8,0),**S30)]
SPIN=[z(hR=(-14,38,14),wpn=('R',(-.80,.10,.5),(.1,1,.1),40),hL=(8,48,10),gL='open',aL=(.8,.4,.3),pel=(-3,28,0),lean=14,twist=32,wind=(-5,1,0),**S30),
 z(yaw=-50,hyaw=30,hR=(4,46,-19),wpn=('R',(.55,.12,-.83),(0,1,0),40),hL=(-14,44,-4),gL='open',aL=(-.9,.3,0),eR=(.6,-.3,-.6),eL=(-.9,-.3,0),pel=(1,32,0),fR=(9,6,-3),fL=(-6,10,4),pL=-28,lean=6,flare=1.5,wind=(9,9,-2)),
 z(yaw=60,hyaw=-4,hR=(19,54,14),wpn=('R',(.93,.30,.12),(-.1,.2,1),40),hL=(-9,45,-13),gL='open',aL=(-.8,.5,-.2),eL=(-.8,-.2,-.6),pel=(4,31,0),fR=(-11,9,7),pR=-30,fL=(14,6,-4),lean=6,twist=-34,flare=1.45,wind=(-14,12,3),mouth='shout',eR=(.2,-.9,.5)),
 z(yaw=60,hyaw=-6,hR=(17,64,12),wpn=('R',(.62,.78,.05),(-.1,.2,1),40),hL=(-10,46,-12),gL='open',aL=(-.8,.6,-.2),eL=(-.8,-.2,-.6),pel=(4,32,0),fR=(-11,8,7),pR=-24,fL=(14,6,-4),lean=2,twist=-38,flare=1.3,wind=(-9,13,2),mouth='grin',eR=(.2,-.9,.5)),
 z(hR=(6,48,15),wpn=('R',(.45,.89,0),(-.3,.1,1),44),hL=(6,42,-8),gL='open',aL=(.3,.9,0),lean=8,twist=-10,wind=(-5,6,0),**S30)]
AIR=[z(**two((-3,82,9),(-.2,.98,0),12,back=34),pel=(0,50,0),fR=(-7,30,6),fL=(9,33,-5),pR=-55,pL=-15,lean=-4,twist=12,wind=(-4,-9,0),eR=(-.7,.4,.8),eL=(.7,.3,.6)),
 z(**two((14,60,8),(.55,-.83,0),14,back=40,lead='L'),pel=(1,52,0),fR=(-14,38,6),fL=(4,33,-5),pR=-75,pL=-35,lean=26,twist=-6,wind=(-9,17,0),mouth='shout',**S30),
 z(**two((16,54,8),(.62,-.78,0),14,back=40,lead='L'),pel=(2,52,0),fR=(-15,41,6),fL=(1,34,-5),pR=-85,pL=-45,lean=34,twist=-10,wind=(-7,20,0),mouth='shout',**S30)]
JUMP=[z(pel=(-2,23,0),lean=26,hR=(-6,32,16),wpn=('R',(.35,.93,0),(-.3,.1,1),38),hL=(8,28,4),gL='fist',aL=None,wind=(-3,3,0)),
 z(pel=(0,42,0),fR=(-8,20,6),fL=(6,27,-5),pR=-65,pL=-35,lean=4,hR=(-7,56,15),wpn=('R',(.25,.97,0),(-.3,.1,1),40),hL=(12,60,-4),gL='open',aL=(.5,.9,0),wind=(-3,-9,0)),
 z(pel=(0,50,0),fR=(-7,35,6),fL=(9,36,-5),pR=-45,pL=-10,lean=10,hR=(-7,62,16),wpn=('R',(.3,.95,0),(-.3,.1,1),40),hL=(16,62,-3),gL='open',aL=(.9,.4,0),wind=(-4,7,0),flare=1.4),
 z(pel=(0,42,0),fR=(-7,20,6),fL=(8,17,-5),pR=-20,pL=5,lean=6,hR=(-8,56,16),wpn=('R',(.2,.98,0),(-.3,.1,1),40),hL=(14,62,-3),gL='open',aL=(.6,.8,0),wind=(-2,19,0),flare=1.5),
 z(pel=(0,21,0),fR=(-12,6,6),fL=(12,6,-5),lean=32,hR=(-4,30,16),wpn=('R',(.2,.98,0),(-.3,.1,1),36),hL=(14,26,0),gL='flat',aL=(.5,-.5,0),wind=(-2,13,0),flare=1.3)]
PL=lambda x=-13:dict(hR=(x,44,13),wpn=('R',(.05,1,.02),(-.2,0,1),39),eR=(-1,-.2,.2))   # staff planted beside her
VERSE=[z(**PL(),pel=(-2,31,0),lean=4,hL=(9,46,12),gL='flat',aL=(.7,.3,.4),eL=(.6,-.8,0),extra=(book('L'),),brow='flat',eyes='down',hpitch=-10,mouth='open',wind=(-2,2,0)),
 z(**PL(),pel=(-2,31.5,0),lean=0,hL=(14,62,6),gL='two',aL=(.3,.95,0),extra=(whirl(5,20,.4,24,(2,40,0)),),brow='flat',mouth='open',wind=(-1,5,0),flare=1.2),
 z(hR=(-9,72,10),wpn=('R',(-.25,.97,0),(.1,.2,1),40),eR=(-1,0,.3),hL=(13,60,8),gL='open',aL=(.4,.9,0),pel=(-2,32,0),lean=-5,hpitch=4,extra=(whirl(7,25,1.3,40,(1,46,0)),),mouth='shout',wind=(-4,9,0),flare=1.3),
 z(hR=(20,52,10),wpn=('R',(.96,.24,.05),(-.1,.2,1),46),eR=(.1,-.9,.5),hL=(-12,48,-12),gL='open',aL=(-.8,.5,-.2),eL=(-.8,-.3,-.5),pel=(4,29,0),fR=(-15,8,6),pR=-24,fL=(17,6,-5),lean=16,twist=-24,extra=(loose([(-26,58,0),(-30,40,8),(-20,74,-4),(-36,66,4)]),),mouth='shout',wind=(-17,14,0)),
 z(hR=(19,53,10),wpn=('R',(.95,.30,.05),(-.1,.2,1),46),eR=(.1,-.9,.5),hL=(-12,46,-12),gL='open',aL=(-.8,.4,-.2),eL=(-.8,-.3,-.5),pel=(3,29.5,0),fR=(-15,7.5,6),pR=-18,fL=(17,6,-5),lean=14,twist=-22,extra=(loose([(-34,52,0),(-40,34,8),(-27,68,-4)],2),),mouth='shout',wind=(-13,10,0))]
FLO=lambda y=0:(-20,42+y,-4)
def cond(hR,hL,aR,aL,ph,n=10,rad=31,**k): return z(**dict(dict(yaw=58,hyaw=0,pel=(0,32,0),fR=(-8,6,5),fL=(9,6,-4),lean=0,twist=0,hR=hR,hL=hL,aR=aR,aL=aL,gR='two',gL='two',eR=(-1,-.6,.1),eL=(1,-.6,-.1),wpn=(FLO(3+2*math.sin(ph*2)),(0.0,1,0),(0,0,1),38),extra=(whirl(n,rad,ph,58,(2,46,0),7),),mouth='open',brow='up',wind=(4*math.sin(ph*3),6.5,-2),flare=1.25),**k))
SONG=[z(**PL(-14),yaw=58,hyaw=0,pel=(0,32,0),fR=(-8,6,5),fL=(9,6,-4),lean=6,hL=(4,62,14),gL='two',aL=(-.3,.95,0),eL=(1,-.6,.2),brow='flat',eyes='shut',mouth='smile',wind=(0,3,0)),
 cond((-11,60,14),(13,60,8),(-.1,1,.1),(.1,1,.1),.2,4,27),cond((-22,64,8),(23,64,2),(-.6,.8,.1),(.6,.8,.1),.75,8),
 cond((-10,42,16),(15,40,10),(.6,-.6,.4),(.5,-.6,.4),1.3,10,33,lean=12,eyes='shut',mouth='shut'),cond((-19,73,6),(21,52,4),(-.4,.9,0),(.9,.2,.1),1.85,10,33,lean=-4,hpitch=6),cond((-12,50,14),(20,71,2),(.4,-.4,.4),(.4,.9,0),2.4,10,33,lean=-4,hpitch=6,mouth='shout'),
 cond((-14,74,6),(16,74,2),(-.2,1,0),(.2,1,0),2.95,10,28,lean=-9,hpitch=10,pel=(0,33,0),mouth='shout',wind=(0,11,0),flare=1.4),
 cond((-17,33,14),(20,34,6),(-.3,-.9,.2),(.5,-.8,.1),3.5,10,44,lean=26,pel=(1,27,0),mouth='shout',brow='angry',wind=(0,19,0),flare=1.5,hpitch=8),
 z(**PL(-14),pel=(-1,31,0),yaw=52,lean=2,hL=(12,44,8),gL='fist',aL=None,mouth='grin',brow='flat',extra=(loose([(-30,8,4),(24,14,8),(33,3,-4),(-38,24,-6)],5),),wind=(-2,5,0))]
HUSH=[z(**PL(-12),pel=(-3,30,0),lean=8,hL=(10.5,50.5,14),gL='point',aL=(-.02,1,.05),eL=(.8,-.9,.1),brow='flat',mouth='small',wind=(-3,1,0)),
 z(hR=(6,47,17),wpn=('R',(.42,.90,.1),(-.4,.2,.9),38),eR=(-.3,-1,.4),pel=(1,30,0),fL=(15,6,-5),lean=12,twist=-4,hL=(14,51,13),gL='point',aL=(-.02,1,.05),eL=(.8,-.9,.1),brow='flat',eyes='half',mouth='o',wind=(-7,4,0)),
 z(hR=(21,50,12),wpn=('R',(.90,.42,.1),(-.1,.2,1),42),eR=(.1,-.9,.5),pel=(4,29,0),fR=(-14,7,6),pR=-16,fL=(17,6,-5),lean=15,twist=-20,hL=(14.5,50,14),gL='point',aL=(.05,1,.0),eL=(.8,-.9,-.2),brow='flat',eyes='half',mouth='o',wind=(-10,8,0),flare=1.2)]
WEAVE=[dict(HUSH[2],wpn=('R',(.80,.58,.1),(-.1,.2,1),42),hR=(20,54,11),hL=(-10,42,-12),gL='open',aL=(-.8,.4,-.2),eL=(-.8,-.3,-.5),eyes='open',mouth='smile'),dict(HUSH[2],wpn=('R',(.93,.05,.36),(-.05,1,.1),42),hR=(20,49,13),hL=(-11,45,-11),gL='open',aL=(-.8,.6,-.2),eL=(-.8,-.3,-.5),eyes='open',mouth='smile'),dict(HUSH[2],wpn=('R',(.90,.28,-.33),(-.1,.2,1),42),hR=(20,52,9),hL=(-11,43,-12),gL='open',aL=(-.8,.5,-.2),eL=(-.8,-.3,-.5),eyes='open',mouth='grin')]
DASH=[dict(RUN[3],lean=34,pel=(0,27,0),wind=(-26,12,0),fR=(-20,14,5),fL=(15,9,-4),mouth='shout'),dict(RUN[0],lean=36,pel=(0,26.5,0),wind=(-28,16,0),fR=(15,9,5),fL=(-20,15,-4),mouth='shout')]
GUARD=[z(**two((9,56,11),(.10,1,0),18,back=44),pel=(-5,28.5,0),fR=(-14,6,6),fL=(9,6,-5),lean=0,twist=6,hyaw=-6,eyes='shut',wind=(-4,1,0),eR=(-.6,-.5,.8),eL=(.2,-.9,.3)),
 z(**two((4,54,12),(-.10,1,0),18,back=44),pel=(-8,27,0),fR=(-17,6,6),fL=(6,6,-5),lean=-9,twist=8,hyaw=-10,eyes='shut',mouth='grit',wind=(8,4,0),eR=(-.6,-.5,.8),eL=(.2,-.9,.3))]
BREAK=[z(yaw=62,pel=(-2,28,4),lean=16,hR=(-14,38,12),wpn=('R',(-.35,.93,0),(.2,.1,1),36),hL=(10,28,10),gL='fist',aL=None,eL=(1,.2,0),fR=(-10,6,2),fL=(10,8,8),pR=-18,wind=(-3,3,-9)),
 z(yaw=82,pel=(0,31,8),lean=18,hR=(-15,42,14),wpn=('R',(-.45,.89,0),(.2,.1,1),36),hL=(13,31,14),gL='fist',aL=None,eL=(1,.2,0),fR=(-6,12,-8),fL=(6,8,18),pR=-50,pL=15,wind=(-2,7,-14),mouth='grit'),
 z(yaw=52,pel=(-1,29,2),lean=14,wind=(-4,7,-3),mouth='shut')]
ITEM=[z(**PL(),pel=(-2,32,0),lean=6,hL=(8,38,13),gL='fist',aL=None,eL=(.8,-.6,0),eyes='down',hpitch=-12,brow='flat',extra=(cup('L'),),wind=(-1,0,0)),
 z(**PL(),pel=(-2,32,0),lean=0,hL=(8,57,12),gL='fist',aL=(-.3,.9,-.1),eL=(1,-.3,.1),eyes='shut',hpitch=8,brow='flat',mouth='none',extra=(cup('L',50),),wind=(-1,0,0)),
 z(**PL(),pel=(-2,33,0),lean=-2,hL=(14,44,11),gL='fist',aL=(.4,.6,.2),eL=(.8,-.6,0),eyes='happy',brow='up',mouth='smile',extra=(cup('L'),),wind=(-2,2,0))]
HIT=[z(pel=(-7,30,0),fR=(-12,6,6),fL=(8,9,-5),pL=20,lean=-20,twist=-4,hpitch=-10,hR=(-16,44,14),wpn=('R',(-.42,.9,0),(.3,.1,1),40),hL=(12,60,-4),gL='open',aL=(.6,.8,0),eL=(.4,-.9,0),eyes='shut',brow='up',mouth='shout',wind=(11,3,0),extra=(loose([(20,30,4),(26,48,0)],4),)),
 z(pel=(-5,27,0),lean=38,twist=6,hpitch=-14,hR=(-8,30,16),wpn=('R',(.2,.98,0),(-.2,.1,1),32),hL=(8,34,8),gL='fist',aL=None,eL=(1,.2,0),eyes='shut',brow='sad',mouth='grit',wind=(9,7,0))]
FLOORST=dict(wpn=((-22,3,22),(-1,.0,.12),(0,1,.1),40))
DOWN=[z(yaw=58,roll=46,lean=-12,pel=(-6,34,0),fR=(11,33,8),fL=(15,42,-6),pR=20,pL=30,hR=(3,46,20),hL=(-6,62,-12),gR='open',gL='open',eR=(.2,-.6,.8),eL=(-.3,.6,-.6),eyes='wide',brow='up',mouth='shout',wind=(10,8,0),wpn=((-26,60,-16),(-.6,.8,0),(.2,.1,1),44),extra=(loose([(4,66,4),(22,54,0),(-24,30,8),(14,72,-6)],6),)),
 z(yaw=70,roll=80,lean=-6,pel=(0,9,0),fR=(22,19,8),fL=(25,13,-7),kR=(0,1,.1),kL=(0,1,-.1),pR=60,pL=50,hR=(-13,6,22),hL=(-20,13,-17),gR='open',gL='open',eR=(0,0,1),eL=(0,.5,-1),eyes='shut',brow='up',mouth='grit',wind=(4,6,0),**FLOORST),
 z(yaw=74,roll=86,lean=0,pel=(0,7,0),fR=(27,6,7),fL=(21,6,-7),kR=(0,1,.2),kL=(0,1,-.2),pR=70,pL=0,hR=(-14,4,20),hL=(-8,14,4),gR='open',gL='fist',aL=None,eR=(0,0,1),eL=(0,1,-.3),eyes='shut',brow='none',mouth='shut',wind=(0,-2,0),extra=(loose([(26,1.6,16),(-34,1.6,6)],8),),**FLOORST)]
UP=[z(yaw=50,lean=24,pel=(-3,12,0),fR=(11,6,8),fL=(14,6,-6),kR=(.2,1,.4),kL=(.2,1,-.2),hR=(-15,4,14),gR='flat',aR=(-.4,-.5,.2),eR=(-.6,.5,.4),hL=(10,48,10),gL='flat',aL=(-.4,.9,0),eL=(.9,-.2,.2),eyes='shut',brow='sad',mouth='wobble',hpitch=-8,wind=(-2,-1,0),**FLOORST),
 z(lean=30,pel=(-4,19,0),fR=(-16,7,6),kR=(1,-.4,.4),pR=-45,fL=(9,6,-5),**two((13,42,9),(.05,1,0),12,back=42),eR=(-.5,-.4,.8),eL=(.6,-.2,-.3),eyes='half',brow='sad',mouth='grit',wind=(-2,0,0)),
 ready(2.4,mouth='grit')]
def LOW(b): return z(pel=(-3,27.5-b,0),lean=28+b*2,hpitch=-2-b*5,hR=(11,41-b,11),wpn=('R',(.06,1,0),(-.2,0,1),41),eR=(-.4,-.7,.7),hL=(6,41-b,9),gL='fist',aL=(-.5,.6,0),eL=(1,-.2,.2),eyes='shut' if b else 'half',brow='sad',mouth='grit' if b else 'open',wind=(-1,0,0))
DIZZY=[z(pel=(-3+x,31,0),lean=6,tilt=t_*.6,htilt=t_,hR=(-11+x,42,13),wpn=('R',(-.12*(1 if x>0 else -1),1,0),(-.2,0,1),39),hL=(9+x,62,9),gL='flat',aL=(-.7,.7,0),eL=(1,-.2,0),eyes='glint',brow='sad',mouth='wobble',wind=(-x,0,0)) for x,t_ in((-3,-14),(3,14))]
FALLEN=[z(pel=(-5,15-b,0),lean=36+b*2,hpitch=-24,fR=(-17,6,7),kR=(1,-.3,.5),pR=-45,fL=(-14,6,-6),kL=(1,-.3,-.3),pL=-45,**two((10,34-b,8),(-.12,1,0),12,back=34),eR=(-.4,-.6,.6),eL=(.7,-.5,0),eyes='shut',brow='sad',mouth='shut',wind=(-1,-1,0)) for b in(0,1)]
ENTER=[z(yaw=52,hyaw=0,lean=8,pel=(-1,33,0),fR=(-10,8,5),pR=-22,fL=(10,7,-4),pL=12,hR=(9,45,16),gR='fist',eR=(-.9,-.5,.3),hL=(12,43,9),gL='flat',aL=(.4,.4,.6),eL=(1,-.5,0),wpn=((-13,48,-7),(-.10,1,0),(.1,0,1),44),extra=(book('L'),pencil('R',(.1,-.9,.0))),eyes='down',hpitch=-14,brow='flat',mouth='smile',wind=(-3,0,0)),
 z(yaw=52,hyaw=-6,lean=2,pel=(-1,33.5,0),fR=(-7,6,5),fL=(8,6,-4),hR=(8,46,16),eR=(-.9,-.5,.3),hL=(12,43,9),gL='flat',aL=(.4,.4,.6),eL=(1,-.5,0),wpn=((-13,48,-7),(-.10,1,0),(.1,0,1),44),extra=(book('L'),pencil('R',(.1,-.9,.0))),eyes='wide',brow='up',mouth='o',wind=(1,0,0)),
 z(pel=(-2,31,0),lean=6,hR=(-8,60,14),wpn=('R',(-.70,.70,0),(.7,.7,.1),44),eR=(-1,0,.4),hL=(9,36,8),gL='fist',aL=None,eL=(.9,-.2,0),mouth='shout',wind=(-7,6,0)),ready(0)]
WIN=[z(**PL(),yaw=62,hyaw=0,pel=(0,33,0),fR=(-7,6,5),fL=(8,6,-3),lean=6,hL=(9,44,14),gL='flat',aL=(.3,.4,.6),eL=(1,-.5,0),extra=(book('L'),),eyes='down',hpitch=-10,brow='flat',mouth='shut',wind=(-2,1,0)),
 z(yaw=62,hyaw=0,pel=(0,33,0),fR=(-7,6,5),fL=(8,6,-3),lean=6,hR=(4,48,18),eR=(-1,-.4,.2),wpn=((-14,42,-6),(-.05,1,0),(.1,0,1),40),hL=(9,43,14),gL='flat',aL=(.3,.4,.6),eL=(1,-.5,0),extra=(book('L'),pencil('R',(.35,-.8,.0))),eyes='down',hpitch=-12,brow='flat',mouth='smile',wind=(-2,1,0)),
 z(yaw=62,hyaw=0,pel=(0,33,0),fR=(-7,6,5),fL=(8,6,-3),lean=6,hR=(6,46,18),eR=(-1,-.4,.2),wpn=((-14,42,-6),(-.05,1,0),(.1,0,1),40),hL=(9,43,14),gL='flat',aL=(.3,.4,.6),eL=(1,-.5,0),extra=(book('L'),pencil('R',(-.1,-.9,.0))),eyes='down',hpitch=-13,brow='flat',mouth='smile',wind=(-2,1,0)),
 z(**PL(),yaw=66,hyaw=0,pel=(0,33.5,0),fR=(-7,6,5),fL=(8,6,-3),lean=-3,hpitch=5,hL=(9,60,13),gL='two',aL=(-.55,.8,.1),eL=(1,-.3,0),eyes='glint',brow='flat',mouth='smile',wind=(-4,3,0)),
 z(**PL(),yaw=66,hyaw=0,pel=(0,33.5,0),fR=(-7,6,5),fL=(8,6,-3),lean=-4,hpitch=6,hL=(11,38,6),gL='fist',aL=None,eL=(1,.1,-.6),eyes='happy',brow='up',mouth='grin',wind=(-5,3,0))]
def t(**k): return dict(STAND,**k) if not any(x in STAND for x in k) else {**STAND,**k}
def planted(hand,tip,face=(0,0,1)):
    h,b=A(*hand),A(*tip); d=h-b; return dict(hR=tuple(hand),wpn=('R',tuple(nrm(d)),face,float(np.linalg.norm(d))))
def walk(yaw):
    """six drawings: contact, down, passing, twice. The staff goes with the far foot, like a walking stick"""
    F=[]; Z=[8.5,4.8,0,-6.5,-5.5,1.5]; Y=[6.4,6,6,7.2,10.5,10]; P_=[16,0,0,-24,-42,-12]; TZ=[-3,-6,3,12,8,3]; TY=[0,2.5,4,0,0,0]
    for i in range(6):
        l=(i+3)%6; s=math.cos(math.pi*i/3); hz=5+TZ[i]*.5
        p=t(pel=(0,[33.2,32.6,34.0][i%3],0),lean=8,twist=-5*s,fR=(-4.8,Y[i],Z[i]),fL=(4.8,Y[l],Z[l]),tR=8,tL=-8,pR=P_[i],pL=P_[l],**planted((-14,41.5+TY[i]*.7,hz+3),(-15.5,TY[i],TZ[i]+4)),hL=(13,33+abs(s)*1.5,-1+7*s),eL=(.6,.1,-1),wind=(1.2*s,0,-3.2-1.2*abs(s)),ph=1+i*1.05,mouth='shut')
        F.append(turn(mirror(p) if -10<yaw<60 else p,yaw))
    return F
SITB=dict(pel=(0,16,-5),lean=6,fR=(-6,6,12),fL=(6,6,12),tR=16,tL=-16,kR=(-.3,1,.4),kL=(.3,1,.4),wind=(0,0,-2),flare=1.1)
def idle(y): return [turn(mirror(p) if -10<y<60 else p,y) for p in (t(),t(pel=(0,33.4,0),hR=(-15,41.4,9),hL=(11,37.3,5)),t(pel=(0,33.4,0),hR=(-15,41.4,9),hL=(11,37.3,5),eyes='shut'))]
BACK=dict(wpn=None,hR=(-3.5,36,-9.5),hL=(3.5,37,-9.5),gR='fist',gL='fist',eR=(-1,.1,-.4),eL=(1,.1,-.4))
def bare(y,n=2): return [turn(t(**BACK,lean=6,pel=(0,34-i*.6,0),eyes='shut' if i==2 else 'open'),y) for i in((0,1,2)[:n])]
def bwalk(yaw):
    F=[]; Z=[8.5,4.8,0,-6.5,-5.5,1.5]; Y=[6.4,6,6,7.2,10.5,10]; P_=[16,0,0,-24,-42,-12]
    for i in range(6):
        l=(i+3)%6; s=math.cos(math.pi*i/3); F.append(turn(t(**BACK,pel=(0,[33.2,32.6,34.0][i%3],0),lean=11,hpitch=-4,twist=-3*s,fR=(-4.8,Y[i],Z[i]),fL=(4.8,Y[l],Z[l]),tR=8,tL=-8,pR=P_[i],pL=P_[l],wind=(1.2*s,0,-3.2-1.2*abs(s)),ph=1+i*1.05,mouth='shut'),yaw))
    return F
TALK=dict(eL=(1,-.7,-.2),brow='flat')
NOTE=dict(wpn=((-13.5,40,-4),(-.03,1,0),(0,0,1),38),lean=8)
TOWN=[('Stand down',idle(90),'34 34 6'),('Stand, half turned',idle(42),'34 34 6'),('Stand side',idle(4),'34 34 6'),('Stand, half away',idle(-45)[:2],'34 34'),('Stand up',idle(-90)[:2],'34 34'),
 ('Walk down',walk(90),'7 7 7 7 7 7'),('Walk, half turned',walk(42),'7 7 7 7 7 7'),('Walk side',walk(4),'7 7 7 7 7 7'),('Walk, half away',walk(-45),'7 7 7 7 7 7'),('Walk up',walk(-90),'7 7 7 7 7 7'),
 ('Talk',[t(hL=(15,55,10),gL='point',aL=(.1,1,.1),mouth='open',**TALK),t(hL=(18,52,11),gL='open',aL=(.8,.5,.4),mouth='shut',htilt=-4,**TALK),t(hL=(12,50,14),gL='flat',aL=(-.2,.3,.9),mouth='open',lean=9,**TALK),t(hL=(16,57,10),gL='point',aL=(.2,1,.1),mouth='grin',**dict(TALK,brow='up'))],'9 9 9 12'),
 ('Surprise',[t(pel=(0,34,-1),lean=-3,hL=(9,55,11),gL='open',aL=(-.3,1,.1),eL=(1,-.4,0),eyes='wide',brow='up',mouth='o',wind=(0,4,-2),flare=1.2,hR=(-15,46,9)),t(pel=(0,33.4,-1),lean=-1,hL=(9,54,11),gL='open',aL=(-.3,1,.1),eL=(1,-.4,0),eyes='wide',brow='up',mouth='o')],'8 40'),
 ('Laugh',[t(lean=-5,hpitch=14,hL=(6,40,12),gL='flat',aL=(-.9,.2,.2),eL=(1,-.2,-.2),eyes='happy',brow='up',mouth='laugh'),t(lean=-2,hpitch=9,pel=(0,33,0),hR=(-15,41,9),hL=(6,39,12),gL='flat',aL=(-.9,.2,.2),eL=(1,-.2,-.2),eyes='happy',brow='up',mouth='laugh'),t(lean=14,hpitch=-4,pel=(0,32,0),hR=(-14,40,12),hL=(9,25,11),gL='flat',aL=(-.2,-.8,.4),eL=(1,.2,-.2),eyes='happy',brow='up',mouth='grin')],'7 7 14'),
 ('Sad',[t(lean=12,hpitch=-16,**planted((-9,40,14),(-9,0,13)),hL=(-4,38,15),eL=(1,-.3,.2),eyes='down',brow='sad',mouth='frown'),t(lean=13,hpitch=-19,pel=(0,33.4,0),**planted((-9,39.5,14),(-9,0,13)),hL=(-4,37.5,15),eL=(1,-.3,.2),eyes='shut',brow='sad',mouth='frown')],'44 44'),
 ('Angry',[t(lean=12,hR=(-19,52,10),wpn=('R',(-.28,.95,.1),(0,0,1),38),hL=(12,34,2),eL=(1,.2,-.6),eyes='open',brow='angry',mouth='shout',fR=(-8,6.2,1),fL=(8,6.2,-1)),t(lean=15,pel=(0,33,1),hR=(-19,48,11),wpn=('R',(-.12,.98,.1),(0,0,1),38),hL=(12,33,2),eL=(1,.2,-.6),eyes='open',brow='angry',mouth='grit',fR=(-8,6.2,1),fL=(8,6.2,-1)),t(lean=17,pel=(0,32.6,1),**planted((-16,41,12),(-18,0,11)),hL=(16,47,12),gL='point',aL=(.1,.1,1),eL=(1,-.2,-.3),eyes='open',brow='angry',mouth='shout',fR=(-8,6.2,1),fL=(8,6.2,-1))],'6 6 16'),
 ('Think',[t(hyaw=-14,htilt=-6,hL=(6,48.5,13),gL='fist',aL=(-.4,.9,-.2),eL=(1,-.7,.1),eyes='up',brow='up',mouth='small',extra=(pencil('L',(-.3,.8,-.2)),)),t(hyaw=-14,htilt=-8,pel=(0,33.5,0),hL=(6,48,13),gL='fist',aL=(-.4,.9,-.2),eL=(1,-.7,.1),eyes='half',brow='flat',mouth='small',extra=(pencil('L',(-.3,.8,-.2)),))],'50 40'),
 ('Nod',[t(),t(hpitch=-17,lean=8,eyes='half'),t(hpitch=4,lean=4,eyes='happy',brow='up')],'6 10 12'),
 ('Sit',[t(**SITB,hR=(-13,40,7),wpn=('R',(-.02,1,0),(0,0,1),40),hL=(6,22,9)),t(**dict(SITB,pel=(0,15.6,-5)),hR=(-13,39.6,7),wpn=('R',(-.02,1,0),(0,0,1),40),hL=(6,21.5,9),eyes='shut')],'60 8'),
 ('Sleep',[t(**dict(SITB,lean=14+b*2),htilt=12,hpitch=-20-b*3,hR=(-5,24,9),hL=(5,23.5,9),wpn=((-12,40,-1),(.10,1,-.05),(0,0,1),40),eyes='sleep',brow='none',mouth='small') for b in(0,1)],'56 56'),
 ('Listen and note down',[t(lean=8,tilt=6,htilt=8,hyaw=10,hL=(11,57,6),gL='open',aL=(0,1,.35),eL=(1,-.2,-.3),eyes='shut',brow='up',mouth='small'),t(lean=9,tilt=8,htilt=11,hyaw=12,hL=(11,57,6),gL='open',aL=(0,1,.35),eL=(1,-.2,-.3),eyes='open',brow='up',mouth='smile'),
   t(**NOTE,hR=(-3,43,15),eR=(-1,-.3,-.2),hL=(5,40,13),gL='flat',aL=(-.4,.3,.8),eL=(1,-.3,-.2),extra=(book('L'),pencil('R',(.5,-.8,.1))),eyes='down',hpitch=-12,mouth='smile'),t(**NOTE,hR=(0,42,15),eR=(-1,-.3,-.2),hL=(5,40,13),gL='flat',aL=(-.4,.3,.8),eL=(1,-.3,-.2),extra=(book('L'),pencil('R',(.2,-.9,.1))),eyes='down',hpitch=-13,mouth='smile')],'26 26 8 8'),
 ('Cleans her glasses',[t(wpn=((-12.5,40,2),(.03,1,0),(0,0,1),40),nogl=1,lean=9,hR=(-3+x,42,14),hL=(4+x*.4,42.5,14),eR=(-1,-.2,-.2),eL=(1,-.2,-.2),eyes=e,hpitch=-10,brow='sad',mouth='shut',extra=(specs,)) for x,e in((0,'down'),(1.6,'down'),(0,'shut'),(1.6,'shut'))],'10 10 10 10'),
 ('No staff, stand down',bare(90,3),'34 34 6'),('No staff, stand side',bare(4),'34 34'),('No staff, stand up',bare(-90),'34 34'),('No staff, walk down',bwalk(90),'7 7 7 7 7 7'),('No staff, walk side',bwalk(4),'7 7 7 7 7 7'),('No staff, walk up',bwalk(-90),'7 7 7 7 7 7'),
 ('Cough',[t(lean=16,hpitch=-8,hL=(3,52,14),aL=(-.7,.5,0),eL=(1,-.5,.1),eyes='shut',brow='sad',mouth='none',**planted((-11,40,13),(-12,0,12))),t(lean=21,hpitch=-11,pel=(0,32.6,0),hL=(3,50,15),aL=(-.7,.5,0),eL=(1,-.5,.1),eyes='shut',brow='sad',mouth='none',wind=(0,2,-2),**planted((-11,39,14),(-12,0,12)))],'8 10')]
WAIT=[z(**PL(),yaw=50,hyaw=0,pel=(-1,33,0),fR=(-8,6,5),fL=(9,6,-3),lean=7,hL=(11,48,14),gL='fist',aL=(.1,.9,.3),eL=(1,-.5,0),extra=(sheet_('L',ry(-35)),),eyes='down',hpitch=-7,brow='flat',mouth='shut',wind=(-2,0,0)),
 z(**PL(),yaw=50,hyaw=0,pel=(-1,33,0),fR=(-8,6,5),fL=(9,6,-3),lean=10,hL=(9,52,15),gL='fist',aL=(.1,.9,.3),eL=(1,-.5,0),extra=(sheet_('L',ry(-35)),),eyes='half',hpitch=-3,brow='angry',mouth='wobble',wind=(1,0,0)),
 z(**PL(),yaw=50,hyaw=0,pel=(-1,33,0),fR=(-8,6,5),fL=(9,6,-3),lean=1,hL=(3,64,8),gL='open',aL=(-.8,.6,0),eL=(.8,.5,0),extra=(loose([(-16,74,4),(-27,67,8)]),),eyes='shut',hpitch=2,brow='flat',mouth='shut',wind=(-3,2,0))]
BATTLE=[('Entrance',ENTER,'22 24 8 8'),('Ready',[ready(0),ready(.8),ready(1.5),ready(.8)],'12 12 12 12'),('Waiting, throws a verse away',WAIT,'30 26 22'),('Run',RUN,'5 5 5 5 5 5'),('Dash',DASH,'5 5'),('Jump and land',JUMP,'4 6 6 6 8*'),('Attack 1, jab',JAB,'4 9 3 16 5*'),('Attack 2, bonk',BONK,'4 10 3 18 6*'),('Attack 3, turn and rap',SPIN,'6 4 5 18 6*'),('Air attack, parasol',AIR,'8 4 16*'),
 ('Flourish, a verse',VERSE,'16 14 14 6 22*'),('Sixty-Four Versions',SONG,'24 10 12 12 12 12 14 34 30'),('Hush Now, hold a foe',HUSH,'16 10 22*'),('Weave',WEAVE,'8 8 8'),('Line Break',BREAK,'5 8 5*'),('Guard, and struck',GUARD,'held 10'),('Use an item',ITEM,'10 22 20'),('Hit, high and low',HIT,'28 28'),('Knocked down',DOWN,'10 6 held'),('Getting up',UP,'14 12 6'),('Low health',[LOW(0),LOW(1.4)],'26 26'),('Dizzy',DIZZY,'16 16'),('Fallen',FALLEN,'30 30'),('Victory',WIN,'16 8 8 30 24')]
def make():
    import out; n=len(BATTLE); R=out.make(shot,BATTLE+TOWN,'scratch/w/s3/out/zenobia',[('Zenobia, in battle',range(n)),('Zenobia, in town',range(n,n+len(TOWN)))],(150,92,20)); return R
CLIP=[('Entrance',420,0),('Ready',None,0),('Run',None,22),('Run',None,22),('Attack 1, jab',None,[0,0,20,4,0],{2:('hit',74,46)}),('Attack 2, bonk',None,[0,0,14,2,0],{3:('hit',66,24)}),('Attack 3, turn and rap',None,[0,8,8,0,0],{2:('hit',70,58)}),('Ready',None,0),('Hush Now, hold a foe',None,0),('Flourish, a verse',None,0,{3:('hit',150,64)}),('Sixty-Four Versions',None,0,{7:('hit',170,70)}),('Hit, high and low',None,-10,None,0,1),('Ready',None,0),('Use an item',None,0),('Victory',None,0)]
TCLIP=[('Walk side',300,16),('Walk side',None,16),('Walk side',None,16),('Walk, half turned',None,12),('Walk, half turned',None,12),('Stand down',None,0),('Talk',None,0),('Talk',None,0),('Listen and note down',None,0),('Listen and note down',None,0,None,2),('Listen and note down',None,0,None,2),('Laugh',None,0),('Laugh',None,0),('Surprise',None,0),('Think',None,0),('Nod',None,0),('Cleans her glasses',None,0),('Cleans her glasses',None,0)]
if __name__=='__main__':
    import sys,figs
    if sys.argv[1]=='make':
        import out; make(); sys.exit()
    if sys.argv[1]=='clip':
        import out,pickle; R=pickle.load(open('scratch/w/h/zenobia.pkl','rb')); s=out.clip(R,'scratch/w/s3/out/zenobia/zenobia_moving.mp4',CLIP,TCLIP,np.asarray(Image.open('scratch/w/h/caz_ready.png')),shots=(60,150,195,250,330,560,700,900,1100,1400,1600,1800)); np.save('scratch/w/h/stills.npy',np.array(s)); sys.exit()
    a,b=int(sys.argv[1]),int(sys.argv[2]); k=int(sys.argv[3]) if len(sys.argv)>3 else 3; ims=[]; n=0; figs.WARN.append('')
    for nm,P,t_ in (BATTLE+TOWN)[a:b]:
        for i,p in enumerate(P): 
            figs.WARN[:]=['']; ims.append(shot(p)); 
            if len(figs.WARN)>1: print(nm,i+1,figs.WARN[1:])
    print(len(ims),view(ims,int(sys.argv[4]) if len(sys.argv)>4 else 6,k,crop=(20,14,172,164)))
