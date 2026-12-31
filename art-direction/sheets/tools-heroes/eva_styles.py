"""Evariste, style 2 (Trusting: he carries her like a herald's mace) and style 3 (Together: they dance). Shared rows stay in eva_acts.py."""
from eva_acts import *
SAND=Mat('4a3330 74544a a07d66 c7a684 e4cba4 f6e8c8',bias=.04); SAND.pat=pstone
def g1(hand,ang,t=17,tL=None,dz=0,h='R',face=None,**k):
    """hammer by the hand that leads: where it is, which way the head points (0 the enemy, 90 up), how far up the handle it grips. tL puts the other hand on too."""
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); d=nrm(A(c,s,dz)); H=A(*hand); o='L' if h=='R' else 'R'
    q={'h'+h:tuple(H),'g'+h:'fist','a'+h:None,'wpn':(h,tuple(d),face or (s,-c,0),t)}
    if tL is not None: q['h'+o]=tuple(H+d*(tL-t)); q['g'+o]='fist'; q['a'+o]=None
    q.update(k); return q
def stone(c,r,m=SAND,tilt=0,yaw=-16):
    """a dressed corner stone: worked edges, a raised face with her amber set in it"""
    def f(S,j):
        S.layer='fx'; R=ry(yaw)@rz(tilt); P=lambda *v:A(*c)+R@A(*v); S.box(A(*c),R,r,.8,m); S.box(P(0,0,r[2]),R,(r[0]-3.2,r[1]-3.2,.9),.5,m); S.box(P(-r[0],0,0),R,(.9,r[1]-3.2,r[2]-3.2),.5,m); S.ell(P(0,0,r[2]+1),R,(2.6,2.6,1.3),GILT); S.ell(P(0,0,r[2]+1.8),R,(1.6,1.6,1.0),AMBER); S.layer='body'
    return f
BACK=dict(hL=(-14,46,-9),eL=(-.6,0,-1),aL=None,gL='fist')
def out_(x,y,z=-4,a=(.9,.3,.2),g='open'): return dict(hL=(x,y,z),gL=g,aL=a,eL=(.1,-1,-.1))
# ---------------------------------------------------------------- style 2: the herald
def r2(b=0,**k): return e(**dict(dict(yaw=54,pel=(-4,42.2,0),fR=(-10,6.2,5),fL=(3,6.2,-4),lean=-4,hpitch=5,**g1((13,54,13),68,17),eR=(-.2,-1,.4),**BACK,wind=(-4-b*.8,b*.5,0),ph=1+b*.9),**k))
ENTER2=[e(yaw=42,pel=(-22,42.5,0),fR=(-7,18,6),pR=-12,fL=(-28,6.2,-5),lean=-4,hpitch=8,**g1((-4,57,13),75,17),eR=(-.2,-1,.4),hL=(-5,55,-12),eL=(.2,-1,-.2),eyes='shut',brow='up',wind=(-8,3,0)),
 e(yaw=42,pel=(-3,42.5,0),fR=(-9,6.2,5),fL=(11,19,-5),pL=-12,lean=-4,hpitch=8,**g1((15,56,13),72,17),eR=(-.2,-1,.4),hL=(-20,52,-13),eL=(-.6,-.3,-.6),eyes='shut',brow='up',wind=(-7,2,0)),
 e(yaw=36,pel=(-2,41.5,0),fR=(-9,6.2,5),fL=(5,6.2,-4),lean=3,hpitch=8,**g1((13,44,13),90,41.5),eR=(-.5,-.8,.4),hL=(12,82,-7),gL='point',aL=(.2,1,0),eL=(.8,-.5,-.2),brow='up',mouth='shout',wind=(-4,6,0)),r2(0)]
def tidy(hr,g='fist',lean=0,**k): return e(**dict(dict(yaw=54,pel=(-5,42.2,0),fR=(-11,6.2,5),fL=(3,6.2,-4),lean=lean,**g1((14-abs(lean)*.1,44,-3),74,9,h='L'),eL=(.3,-1,-.4),hR=hr,gR=g,eR=(-.4,-1,.4),brow='flat',wind=(-4,1,0)),**k))
WAIT2=[tidy((0,65,12),'point',-6,aR=(.2,1,-.2),htilt=-9,hpitch=6,eyes='half',mouth='small'),tidy((19,70,4),'fist',13,twist=-26,hyaw=0,eyes='half',mouth='small',hpitch=2),tidy((14,63,11),'fist',11,twist=-20,eyes='down',mouth='grit',wind=(-5,2,0)),tidy((8,58,16),'open',-7,aR=(.8,.6,.2),uR=(-.3,.3,1),htilt=6,hpitch=8,eyes='happy',brow='up',mouth='grin')]
LEGS2=[((20,11,5),(-17,16,-4),16,-55,41),((7,6.2,5),(-10,25,-4),0,-70,39.5),((-8,6.6,5),(15,27,-4),-16,-8,43),((-17,16,5),(20,11,-4),-55,16,41),((-10,25,5),(7,6.2,-4),-70,0,39.5),((15,27,5),(-8,6.6,-4),-8,-16,43)]
ARM2=[(17,56,-11),(8,49,-14),(-10,47,-14),(-17,54,-12),(-12,48,-14),(6,48,-14)]
RUN2=[e(yaw=36,hyaw=8,lean=4,hpitch=4,twist=3-6*(i>2),pel=(1,pe+1,0),fR=f,fL=g,pR=a,pL=b,tR=8,**g1((19,56+(pe-41)*.8,13),70-2*(i%3),17),eR=(-.1,-1,.4),hL=ARM2[i],eL=(-.7,-.8,-.4),wind=(-13,4+2*(i%3),0),mouth='smile',ph=1+pe*2.1+i) for i,(f,g,a,b,pe) in enumerate(LEGS2)]
RAM=[e(pel=(-9,35,0),fR=(-21,6.2,6),fL=(6,8,-5),pL=12,lean=-4,twist=18,**g1((-17,46,14),3,5,27),eR=(-.9,-.1,.4),eL=(.3,-.9,.1),wind=(-4,1,0),mouth='grit'),
 e(pel=(4,33,0),fR=(-26,9,6),pR=-34,fL=(22,6.2,-5),lean=20,twist=-14,**g1((8,46,14),2,5,27),eR=(-.6,-.6,.5),eL=(.3,-.9,-.1),wind=(-19,5,0),mouth='shout'),
 e(yaw=34,hyaw=6,pel=(5,31,0),fR=(-27,9,6),pR=-38,fL=(23,6.2,-5),lean=27,twist=-58,**g1((42,52,6),2,3),eR=(.1,-1,.3),hL=(-8,50,-18),gL='open',aL=(-.8,.4,-.3),eL=(-.5,-.6,-.6),wind=(-20,9,0),mouth='shout'),
 e(pel=(-6,36,0),fR=(-18,6.2,6),fL=(16,6.2,-5),lean=8,twist=-10,**g1((8,52,13),28,12,26),eR=(-.5,-.7,.5),eL=(.4,-.9,-.1),wind=(-9,7,0)),r2(1)]
BOOT_=[e(yaw=38,pel=(-3,41.5,0),fL=(1,6.2,-4),fR=(-27,23,6),pR=-75,kR=(1,-.2,.2),lean=10,**g1((14,50,13),-78,2),eR=(-.3,-.9,.5),hL=(12,60,-13),eL=(.2,-1,-.2),wind=(-5,1,0),brow='up'),
 e(yaw=36,pel=(-5,40.5,0),fL=(-4,6.2,-4),fR=(28,18,8),pR=24,lean=-14,twist=-8,**g1((13,58,13),-34,3),eR=(-.3,-.9,.5),hL=(-18,58,-15),eL=(-.5,-.6,-.5),wind=(-12,2,0),mouth='grit'),
 e(yaw=36,pel=(-6,41,0),fL=(-6,6.2,-4),fR=(26,42,8),pR=48,kR=(.2,1,.1),lean=-22,twist=-12,hpitch=10,**g1((12,66,13),44,3),eR=(-.2,-.9,.6),hL=(-26,54,-15),gL='open',aL=(-.8,-.2,-.2),eL=(-.3,-.8,-.5),wind=(-11,-5,0),mouth='shout',brow='up'),
 e(yaw=42,pel=(-2,41,0),fL=(-4,6.2,-4),fR=(12,17,7),pR=6,lean=-8,**g1((13,60,13),64,12),eR=(-.2,-1,.4),hL=(-15,50,-12),eL=(-.6,-.2,-.8),wind=(-6,6,0),mouth='grin'),r2(1)]
BOW2=[e(yaw=50,pel=(-6,41,0),fR=(-14,6.2,6),fL=(9,8,-4),pL=20,lean=-8,twist=14,hpitch=8,**g1((-26,64,15),122,8),eR=(-.6,-.8,.3),hL=(3,60,9),gL='flat',aL=(-.9,.1,.2),eL=(.9,-.5,0),eyes='shut',brow='up',wind=(-4,1,0)),
 e(yaw=40,pel=(-3,42,0),fR=(-15,7.5,6),pR=-16,fL=(10,6.2,-4),lean=6,twist=-52,hpitch=4,**g1((-5,88,11),106,4),eR=(-.6,0,1),hL=(8,58,-14),gL='open',aL=(.6,-.2,-.4),eL=(.4,-.9,-.2),wind=(-7,-4,0),mouth='grit'),
 e(yaw=46,pel=(-6,38.5,0),fR=(-21,6.6,6),pR=-6,fL=(9,6.2,-4),lean=62,twist=-26,hpitch=-4,**g1((26,42,12),-45,2),eR=(-.2,-.6,.8),hL=(-14,66,-11),gL='open',aL=(-.7,.7,0),eL=(-.4,.6,-.6),eyes='shut',mouth='smile',brow='up',wind=(-8,14,0),flare=1.2,extra=(chips([(72,14,8,1.5),(76,24,2,1.1),(48,18,12,1.2),(82,9,6,1.0)],6),)),
 e(yaw=46,pel=(-6,39,0),fR=(-21,6.4,6),fL=(9,6.2,-4),lean=52,twist=-22,hpitch=18,**g1((24,44,12),-48,2),eR=(-.2,-.6,.8),hL=(-19,60,-12),gL='open',aL=(-.8,.4,0),eL=(-.4,.6,-.6),eyes='open',mouth='grin',brow='up',wind=(-4,5,0)),r2(1.5)]
def ride(y,hy,fy,**k): return e(**dict(dict(yaw=50,pel=(-1,hy,0),fR=(-6,fy,7),fL=(8,fy,3),tR=30,tL=-10,**ham((1,y,5),(1,y+48,5),2,9),eR=(-.8,-.5,.5),eL=(.7,-.6,.1)),**k))
AIR2=[ride(36,78,56,pel=(-3,80,0),fR=(-11,55,7),fL=(9,60,1),pR=-30,pL=10,lean=8,wind=(-3,-6,0),mouth='small',brow='up',eyes='down'),
 ride(27,73,41,lean=4,wind=(-2,18,0),mouth='grit'),ride(26,63,40,lean=16,hpitch=4,wind=(-2,23,0),flare=1.3,mouth='grin',brow='up',kR=(-.9,.2,.6),kL=(1,.2,.3))]
LAY=[e(yaw=56,pel=(-4,42.4,0),fR=(-9,6.2,5),fL=(3,6.2,-4),lean=-6,hpitch=10,**g1((-14,87,11),88,14),eR=(-1,-.2,.3),hL=(3,60,9),gL='flat',aL=(-.9,.2,.2),eL=(.9,-.5,0),eyes='shut',brow='up',mouth='open',wind=(-4,1,0)),
 e(yaw=44,pel=(-4,41.5,0),fR=(-11,6.2,5),fL=(9,6.2,-4),lean=2,hpitch=-4,**g1((13,64,13),12,3),eR=(-.1,-1,.4),hL=(14,60,-10),gL='open',aL=(.6,.5,0),eL=(.3,-1,-.2),eyes='half',brow='up',mouth='small',wind=(-3,1,0)),
 e(yaw=44,pel=(-3,40,0),fR=(-11,6.2,5),fL=(11,6.2,-4),lean=12,hpitch=-8,**g1((16,43,13),-49,2),eR=(-.4,-.8,.5),hL=(-10,56,-14),gL='open',aL=(-.6,.7,-.2),eL=(-.4,-.7,-.5),eyes='down',brow='up',mouth='small',wind=(-3,1,0),extra=(chips([(52,3,16,.9),(58,6,2,.8)],3),)),
 e(yaw=42,pel=(-8,39,0),fR=(-17,6.2,5),fL=(5,8,-4),pL=16,lean=-10,hpitch=2,**g1((8,58,13),36,6),eR=(-.3,-1,.4),hL=(4,66,-13),gL='open',aL=(.3,.9,0),eL=(.5,-.8,-.2),mouth='grin',brow='up',wind=(-7,6,0),extra=(stone((54,11,2),(12.5,12,11),tilt=-7),chips([(36,22,10,1.8),(74,26,2,2.1),(42,34,-4,1.4),(70,12,12,1.6),(58,34,8,1.2)],5))),
 e(yaw=50,pel=(1,42,0),fR=(-9,7.5,6),pR=-16,fL=(25,34,-1),pL=0,kL=(.7,1,-.1),lean=-6,hpitch=8,**g1((21,62,13),80,17),eR=(-.1,-1,.4),hL=(-3,50,-14),eL=(-.4,-.1,-1),eyes='open',mouth='grin',brow='up',wind=(-9,4,0),extra=(stone((33,13.5,-1),(13,13.5,11),tilt=0),chips([(58,5,10,1.6),(10,3,18,1.2)],8))),r2(1.5)]
GUARD2=[e(yaw=36,hyaw=14,pel=(-10,39,0),fR=(-19,6.2,6),fL=(3,6.2,-5),lean=2,twist=-30,hpitch=6,**g1((13,44,9),80,9,31),eR=(-.4,-.9,.5),eL=(.4,-.9,-.3),eyes='shut',brow='up',mouth='shut',wind=(-3,1,0)),
 e(yaw=36,hyaw=14,pel=(-15,36,0),fR=(-26,6.2,6),fL=(-1,8,-5),pL=18,lean=-10,twist=-30,hpitch=0,**g1((5,45,9),92,9,31),eR=(-.4,-.9,.5),eL=(.4,-.9,-.3),eyes='wide',brow='up',mouth='grit',wind=(4,2,0))]
CL=dict(yaw=68,hyaw=2,pel=(-9,42,0),fR=(-15,6.2,4),fL=(-3,6.2,-2)); STANDS=ham((26,6.6,8),(26,54.6,8),None)['wpn']
WIN2=[e(**dict(F66,**g1((-14,88,10),92,12),eR=(-1,-.2,.3),hL=(-4,47,-11),lean=-5,hpitch=10,eyes='happy',brow='up',mouth='laugh',wind=(-5,-1,0))),
 e(**dict(CL,pel=(-7,41,0),lean=9,hpitch=-6,**ham((25,6.6,8),(20,54,6),None,1),eL=(.4,-.9,-.2),hR=(-24,47,7),eR=(-1,.1,-.3),eyes='down',brow='up',mouth='smile',wind=(-5,8,0))),
 e(**dict(CL,lean=-4,wpn=STANDS,hR=(8,50,17),gR='open',aR=(1,.1,.1),uR=(0,.3,1),eR=(-.5,-1,.3),hL=(12,66,-4),gL='open',aL=(1,.1,.1),uL=(0,.3,1),eL=(.3,-1,-.2),eyes='shut',brow='up',mouth='smile',wind=(-4,1,0))),
 e(**dict(CL,lean=-6,hpitch=8,htilt=5,wpn=STANDS,hR=(1,62,13),gR='flat',aR=(.5,.8,0),eR=(-.8,-.8,.2),hL=(6,62,10),gL='flat',aL=(-.1,.95,0),eL=(1,-.6,0),eyes='happy',brow='up',mouth='grin',wind=(-3,1,0)))]
STYLE2=[('Entrance, marches in',ENTER2,'9 9 24 8'),('Ready, carries her like a mace',[r2(0),r2(.8),r2(1.5),r2(.8)],'13 13 13 13'),('Waiting, straightens her ribbon',WAIT2,'14 14 26 26'),('Run, quick march',RUN2,'6 6 6 6 6 6'),
 ('Attack 1, knocks at the door',RAM,'9 4 22 5* 6'),('Attack 2, the boot',BOOT_,'8 4 20 6* 6'),('Attack 3, a deep bow',BOW2,'9 5 24 8* 6'),('Air attack, rides her down',AIR2,'8 5 18*'),
 ('First Stone',LAY,'18 14 20 6 28* 6'),('Guard, and struck',GUARD2,'held 10'),('Victory, she takes the applause',WIN2,'20 12 22 40')]
# ---------------------------------------------------------------- style 3: the dance
def r3(b=0,**k): return e(**dict(dict(yaw=16,hyaw=22,pel=(-6,40,0),fR=(-15,6.2,3),fL=(10,6.6,-2),pL=6,lean=-5,hpitch=2,**g1((-6,48,14),185,6),eR=(-.6,-.4,.6),hL=(17,62,-4),gL='open',aL=(.9,.3,.2),uL=(0,.2,1),eL=(.1,-1,-.1),mouth='smile',brow='flat',wind=(-5-b*.9,2+b*.5,0),ph=1+b*.9),**k))
ENTER3=[e(yaw=-58,hyaw=30,pel=(-2,40,0),fR=(9,6.2,-3),fL=(-10,13,3),pL=-34,lean=-3,**g1((4,54,-20),172,4,14,dz=-.35,face=(0,1,0)),eR=(.8,-.6,0),eL=(-.8,-.6,0),wind=(8,4,1),flare=1.5),
 e(yaw=96,hyaw=-6,pel=(0,45,0),fR=(-3,9.5,3),fL=(3,9.5,-1),pR=-34,pL=-34,lean=-4,hpitch=8,**g1((-8,90,6),80,6),eR=(-1,-.2,.2),hL=(24,62,4),gL='open',aL=(.9,.1,.1),eL=(.3,-1,-.2),eyes='shut',brow='up',mouth='smile',wind=(7,6,-2),flare=1.7),
 e(yaw=34,hyaw=4,pel=(-9,30,0),fR=(-21,6.6,5),pR=-8,fL=(11,6.2,-3),lean=26,hpitch=-6,**g1((-22,44,14),168,6),eR=(-.7,.2,.6),hL=(27,42,0),gL='open',aL=(.9,-.2,.2),uL=(0,.4,1),eL=(.2,-.8,-.4),eyes='shut',brow='up',mouth='smile',wind=(-7,8,0)),r3(0)]
def spun(a,**k): return e(**dict(dict(yaw=54,hyaw=4,pel=(-6,42,0),fR=(-12,6.2,5),fL=(2,6.2,-4),lean=2,wpn=ham((17,6.6,10),(17,54.6,10),None,face=(math.cos(math.radians(a)),0,math.sin(math.radians(a))))['wpn'],hR=(12,58.5,11),gR='flat',aR=(.8,-.5,0),eR=(-.7,-.2,.6),hL=(-15,47,-9),eL=(-.6,0,-1),brow='up',mouth='smile',eyes='down',wind=(-4,1,0)),**k))
WAIT3=[spun(0),spun(48,hR=(13,58.5,13)),spun(96,hR=(14,58.5,10),eyes='half'),spun(180,eyes='happy',mouth='grin',hR=(13,57,11),gR='fist',aR=(.7,-.7,0),hpitch=6,htilt=-5)]
LEGS3=[((23,9,5),(-23,13,-4),20,-55,37),((8,6.2,5),(-21,18,-4),0,-78,35),((-10,6.5,5),(3,17,-4),-14,-28,37.5),((-23,13,5),(23,9,-4),-55,20,37),((-21,18,5),(8,6.2,-4),-78,0,35),((3,17,5),(-10,6.5,-4),-28,-14,37.5)]
RUN3=[e(yaw=22,hyaw=10,lean=22,hpitch=6,twist=0,pel=(0,pe,0),fR=f,fL=g,pR=a,pL=b,tR=8,**g1((-13,47+(pe-37)*.8,14),176+2*(i%3),6),eR=(-.7,.3,.6),hL=(27-3*(i%3),54+(pe-37),-7),gL='flat',aL=(.9,.1,0),eL=(.1,-.9,-.3),wind=(-18,6+2*(i%3),0),mouth='smile',ph=1+pe*2.1+i) for i,(f,g,a,b,pe) in enumerate(LEGS3)]
ONE=[e(yaw=30,pel=(-9,35,0),fR=(-20,6.2,6),fL=(9,6.2,-4),lean=2,twist=30,**g1((-24,46,12),178,4,dz=-.12),eR=(-.7,-.2,.6),hL=(14,58,4),gL='open',aL=(.9,.3,0),eL=(.3,-1,0),wind=(-4,1,0),mouth='shut'),
 e(yaw=48,pel=(-6,26,0),fR=(-17,6.2,7),kR=(.4,.8,.6),fL=(17,6.2,-5),lean=16,twist=10,**g1((3,31,24),-20,3,dz=.75,face=(.5,0,-1)),eR=(-.7,-.7,.2),hL=(4,46,-15),eL=(.1,-.8,-.6),wind=(-13,7,-3),mouth='grit'),
 e(yaw=24,hyaw=14,pel=(-9,18.5,0),fR=(-14,6.2,7),kR=(.6,.9,.5),fL=(24,7.4,-5),pL=26,lean=16,twist=-46,hpitch=6,**g1((20,26,9),-13,3,dz=-.08),eR=(0,-.8,.6),hL=(-27,34,-13),gL='open',aL=(-.8,.4,-.1),eL=(-.5,.2,-.8),wind=(-17,9,0),mouth='shout'),
 e(yaw=30,pel=(0,38,0),fR=(-17,6.2,5),fL=(14,6.2,-4),lean=0,twist=-14,**g1((-17,76,13),124,6),eR=(-.8,-.5,.4),hL=(14,60,-10),gL='open',aL=(.8,0,0),eL=(.2,-1,-.2),wind=(-10,6,0),mouth='smile'),r3(1)]
HANDS=[e(yaw=58,hyaw=-4,pel=(-5,39,0),fR=(-14,6.2,6),fL=(6,6.2,-4),lean=6,twist=10,wpn=((-2,43,-15),(-1,.10,-.1),(0,1,0),6),hR=(-16,46,-6),eR=(-1,-.2,-.1),hL=(-4,43,-14),eL=(.6,.1,-1),eyes='half',wind=(-6,3,0),mouth='smile',brow='up'),
 e(yaw=52,pel=(1,36,0),fR=(-18,7,6),pR=-16,fL=(15,6.2,-5),lean=14,twist=22,**g1((17,43,-4),-52,3,h='L'),eL=(.4,-.6,-.7),hR=(-19,50,14),eR=(-.8,-.4,.3),wind=(-11,8,0),mouth='grit'),
 e(yaw=60,hyaw=-6,pel=(4,43,0),fR=(-10,10,6),pR=-42,fL=(12,7.5,-4),pL=-18,lean=-10,twist=26,hpitch=10,**g1((17,85,-3),64,3,h='L'),eL=(.9,-.4,-.2),hR=(-24,50,14),gR='open',aR=(-.7,-.6,.1),eR=(-.8,-.4,.3),wind=(-9,-7,0),mouth='shout',brow='up'),
 e(yaw=46,pel=(-2,41,0),fR=(-13,6.2,5),fL=(9,6.2,-4),lean=-5,hpitch=8,wpn=((-14,92,4),(.86,.50,0),(.5,-.86,0),0),hR=(-19,80,13),gR='open',aR=(-.1,1,.1),eR=(-.4,-.6,.8),hL=(17,68,-6),gL='open',aL=(.7,.6,0),eL=(.5,-.8,-.2),eyes='up',brow='up',mouth='smile',wind=(-7,3,0)),r3(1)]
FULL=[e(yaw=40,pel=(-4,38,0),fR=(-3,6.2,8),fL=(4,9,-5),pL=-14,lean=0,twist=30,**g1((-14,50,16),168,4,14),eR=(-.7,-.4,.6),eL=(.4,-.9,.5),wind=(-5,1,0),mouth='shut'),
 e(yaw=-62,hyaw=20,pel=(0,40,0),fR=(8,6.2,-3),fL=(-9,12,4),pL=-28,lean=-4,**g1((17,54,-15),4,4,14,dz=-.35,face=(0,1,0)),eR=(.7,-.7,-.3),eL=(-.2,-.9,-.4),wind=(9,5,2),flare=1.6),
 e(yaw=112,hyaw=-14,pel=(0,43,0),fR=(-6,8,1),pR=-26,fL=(5,8,-2),pL=-26,lean=-3,hpitch=4,**g1((-22,70,6),146,4),eR=(-.8,-.6,.2),hL=(25,60,2),gL='open',aL=(.9,.1,.1),eL=(.3,-1,-.2),eyes='shut',mouth='smile',brow='up',wind=(9,10,-3),flare=1.6),
 e(yaw=40,hyaw=6,pel=(-4,23,0),fR=(-25,8,6),pR=-55,kR=(1,-1,.3),fL=(14,6.2,-5),lean=14,twist=-30,hpitch=8,**ham((37,6.6,8),(20,51.5,10),2,face=(1,0,0)),eR=(-.2,-.8,.6),hL=(-24,60,-14),gL='open',aL=(-.6,.8,0),eL=(-.6,-.3,-.7),wind=(-10,17,0),flare=1.3,mouth='grin',brow='up',extra=(chips([(58,10,10,1.6),(64,22,2,1.2),(18,12,16,1.2),(54,30,-2,1.0)],9),)),
 e(yaw=30,hyaw=8,pel=(0,35,0),fR=(-22,6.4,6),fL=(15,6.2,-5),lean=12,twist=-18,**g1((20,46,13),-2,5),eR=(-.1,-.7,.7),hL=(-10,58,-14),gL='open',aL=(-.7,.6,0),eL=(-.5,-.6,-.6),wind=(-8,8,0)),r3(1)]
AIR3=[e(yaw=30,hyaw=0,roll=-165,pel=(-2,82,0),fR=(10,92,6),fL=(-10,98,-5),pR=-10,pL=-40,kR=(1,.2,.2),kL=(-.6,.9,0),lean=16,**g1((-12,66,13),150,3,12),eR=(.4,.8,.5),eL=(.5,.6,-.3),wind=(-6,-6,0),mouth='grit'),
 e(yaw=34,pel=(-2,68,0),fR=(-9,42,6),fL=(9,46,-5),pR=-60,pL=-30,lean=-12,twist=10,**g1((-6,94,10),128,3,11),eR=(-.4,.5,.9),eL=(.7,.4,.5),wind=(-6,-10,0),mouth='shout'),
 e(yaw=30,hyaw=8,pel=(-2,66,0),fR=(-30,56,6),fL=(9,40,-5),pR=-80,pL=-10,lean=36,twist=-36,**g1((30,64,9),-32,2),eR=(0,-.5,.9),hL=(-10,92,-13),gL='open',aL=(-.5,.8,0),eL=(-.6,.1,-.7),wind=(-10,17,0),mouth='shout',flare=1.2)]
def arch(cx,r,n=7,rise=1.0,key=True):
    def f(S,j):
        S.layer='fx'
        for i in range(n):
            a=math.pi*(i+.5)/n; u=A(math.cos(a),math.sin(a),0); k=i==n//2; c=A(cx,3,-3)+u*(r+(3 if k else 0))*rise; S.box(c,frame(A(0,0,1),u)@np.array([[0,0,1],[0,1,0],[-1,0,0]],float),(r*math.pi/n/2*.86,6.8 if k else 5.6,6.5),.7,GILT if k and key else SAND)
            if k: S.ell(c+A(0,0,6.6),np.eye(3),(2.4,2.4,1.4),AMBER)
        S.layer='body'
    return f
def free(c,ang,face=None):
    d=A(math.cos(math.radians(ang)),math.sin(math.radians(ang)),0); return (tuple(A(*c)-d*28),tuple(d),face or (d[1],-d[0],0),0)
KEY=[e(yaw=46,hyaw=2,pel=(-8,37,0),fR=(-21,6.4,5),fL=(3,6.2,-4),lean=26,hpitch=-6,wpn=ham((32,6.6,6),(32,54.6,6),None)['wpn'],hR=(-24,56,13),gR='open',aR=(-.8,.4,.1),eR=(-.6,.4,.6),hL=(20,48,0),gL='open',aL=(1,.1,.1),uL=(0,.3,1),eL=(.3,-.9,-.3),eyes='shut',brow='up',mouth='smile',wind=(-4,2,0)),
 e(yaw=-60,hyaw=22,pel=(0,38,0),fR=(9,6.2,-4),fL=(-9,10,4),pL=-24,lean=-2,**g1((18,50,-14),-12,3,13,dz=-.3,face=(0,1,0)),eR=(.7,-.7,-.3),eL=(-.2,-.9,-.4),wind=(8,3,2),flare=1.5),
 e(yaw=70,hyaw=-4,pel=(-3,43,0),fR=(-9,8,5),pR=-24,fL=(5,8,-3),pL=-24,lean=-8,hpitch=14,wpn=free((10,117,2),32),hR=(-19,87,11),gR='open',aR=(.2,1,.1),eR=(-.8,-.2,.3),hL=(14,86,-2),gL='open',aL=(.3,1,0),eL=(.9,-.3,0),eyes='up',brow='up',mouth='open',wind=(-3,-9,0)),
 e(yaw=100,hyaw=-4,pel=(0,42.4,0),fR=(-6,6.2,4),fL=(5,8,-2),pL=-20,lean=-3,hpitch=6,wpn=free((4,129,0),196),hR=(-26,64,6),gR='open',aR=(-.9,.1,.2),eR=(-.3,-1,0),hL=(26,64,4),gL='open',aL=(.9,.1,.2),eL=(.3,-1,0),eyes='shut',brow='up',mouth='smile',wind=(6,5,-2),flare=1.5),
 e(yaw=54,hyaw=-2,pel=(-2,43,0),fR=(-10,7.5,5),pR=-16,fL=(7,6.2,-4),lean=-6,hpitch=6,**g1((11,90,-4),102,3,h='L'),eL=(.9,-.3,-.2),hR=(-24,52,13),gR='open',aR=(-.8,-.3,.1),eR=(-.7,-.6,.2),mouth='shout',wind=(-4,-8,0)),
 e(yaw=40,hyaw=8,pel=(2,41.5,0),fR=(-17,15,6),pR=-58,fL=(0,6.2,-4),lean=10,twist=24,hpitch=4,**g1((26,56.5,-3),-2,3,h='L'),eL=(.2,-1,-.3),hR=(-26,58,14),gR='open',aR=(-.8,.5,.1),eR=(-.5,-.7,.4),eyes='shut',mouth='smile',brow='up',wind=(-10,3,0),extra=(arch(69,28),)),r3(2)]
GUARD3=[e(yaw=14,hyaw=22,pel=(-9,38,0),fR=(-19,6.2,4),fL=(6,6.2,-3),lean=-8,twist=-30,hpitch=4,**g1((14,61,8),84,35),eR=(-.1,-1,.4),hL=(-20,47,-9),eL=(-.8,-.1,-.6),eyes='half',brow='flat',mouth='smile',wind=(-4,1,0)),
 e(yaw=14,hyaw=22,pel=(-15,36,0),fR=(-27,6.2,4),fL=(1,7.4,-3),pL=12,lean=-16,twist=-30,hpitch=2,**g1((5,59,8),96,35),eR=(-.1,-1,.4),hL=(-27,49,-9),eL=(-.8,-.1,-.6),eyes='shut',brow='angry',mouth='grit',wind=(4,2,0))]
WIN3=[e(yaw=58,hyaw=4,pel=(-13,39,0),fR=(-14,6.2,5),fL=(-1,6.2,-3),lean=42,hpitch=-18,wpn=ham((9,10,8),(41,46,8),None)['wpn'],hR=(-26,56,12),gR='flat',aR=(-.8,.3,.1),eR=(-.6,.2,.8),hL=(22,38,5),gL='flat',aL=(.7,-.4,.4),eL=(.3,-.8,-.3),eyes='shut',brow='up',mouth='smile',wind=(-4,3,0)),
 e(yaw=66,pel=(-8,42.4,0),fR=(-14,6.2,5),fL=(-1,6.2,-3),lean=4,tilt=6,**ham((17,6.6,9),(14,54.4,10),None),hR=(12,59,11),gR='fist',eR=(.2,-.7,.7),hL=(8,47,-9),eL=(1,.1,-.4),eyes='happy',brow='up',mouth='laugh',wind=(-4,2,0)),
 e(yaw=58,pel=(-4,39,0),fR=(-13,6.2,5),fL=(7,6.2,-3),lean=4,twist=10,**g1((-24,74,13),124,9),eR=(-1,-.2,.2),hL=(15,59,-9),gL='open',aL=(.8,.3,0),eL=(.3,-1,-.2),wind=(-5,-4,0),mouth='grin'),
 e(yaw=62,hyaw=0,pel=(-4,42,0),fR=(-12,6.2,4),fL=(6,6.6,-3),pL=6,lean=-4,hpitch=4,htilt=5,wpn=((25,68.5,-7),(-1,.03,0),(0,1,0),0),hR=(-20,68,-1),aR=(-.4,-1,0),gR='flat',eR=(-1,-.4,.2),hL=(14,68,-8),aL=(.5,-1,0),gL='flat',eL=(1,-.4,-.2),eyes='happy',brow='up',mouth='grin',wind=(-5,2,0))]
STYLE3=[('Entrance, waltzes in',ENTER3,'8 12 18 8'),('Ready, may I have this dance',[r3(0),r3(.8),r3(1.5),r3(.8)],'11 11 11 11'),('Waiting, twirls her',WAIT3,'9 9 9 28'),('Run, gliding',RUN3,'5 5 5 5 5 5'),
 ('Attack 1, a low sweep',ONE,'5 4 18 4* 6'),('Attack 2, changes hands',HANDS,'5 4 18 6* 6'),('Attack 3, the full turn',FULL,'5 4 5 24 5* 6'),('Air attack, head over heels',AIR3,'7 4 16*'),
 ('Keystone',KEY,'18 6 9 10 5 30* 6'),('Guard, and struck',GUARD3,'held 10'),('Victory, they both bow',WIN3,'26 20 6 40')]
if __name__=='__main__':
    import sys,out
    R={2:STYLE2,3:STYLE3}; k=int(sys.argv[1])
    if sys.argv[2]=='make': sys.exit('use eva_steps.py %d make: it pins the feet first'%k)
    out.preview(shot,R[k][int(sys.argv[2]):int(sys.argv[3])],int(sys.argv[4]),int(sys.argv[5]),tuple(int(v) for v in sys.argv[6].split(',')) if len(sys.argv)>6 else (0,0,192,168))
