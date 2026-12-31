"""Evariste's poses. World axes: x to the enemy, y up, z to the viewer. The hammer leads and he follows, and he poses whenever it lets him."""
from eva import *
def e(**k):
    q=dict(yaw=46,hyaw=8,pel=(-6,40.5,0),fR=(-13,6.2,6),fL=(6,6.2,-5),tR=20,lean=-1,twist=0,eR=(-1,-.3,.3),hL=(-9,47,-13),gL='fist',eL=(.3,.2,-1),wind=(-6,1,0),brow='angry',mouth='smile'); q.update(k); return q
def chips(pts,seed=2):
    def f(S,j):
        r=np.random.default_rng(seed); S.layer='fx'
        for x,y,z,s in pts: S.box(A(x,y,z),ry(r.uniform(0,90))@rz(r.uniform(0,90)),(s,s*.8,s*.9),.3,STONE)
        S.layer='body'
    return f
two=dict(eR=(-.5,-.8,.5),eL=(.3,-.9,-.3))
def ready(b=0,**k): return e(**dict(dict(pel=(-6,40.5-b,0),wind=(-6-b*.8,1+b*.5,0),ph=1+b*.9,**ham((19,6.6,9),(6-b*.2,53-b*.3,13))),**k))
def cane(x=17,px=7,z=9,**k): return ham((x,6.6,z),(px,53,z+3),**k)
WAIT=[ready(0,hL=(-1+x,60.5-x*.4,13),aL=(-.9,.1,.2),eL=(.6,-.7,.2),gL='flat',eyes='down',hpitch=-14,brow='flat',mouth='shut' if x else 'small',wind=(-3,0,0)) for x in(0,1.8)]+[ready(0,hL=(9,62,10),gL='open',aL=(.3,.9,.2),eL=(.9,-.5,0),eyes='happy',hpitch=2,brow='up',mouth='grin',wind=(-4,1,0))]
def run(fR,fL,pR,pL,pe,ph,w,tw): return e(yaw=36,hyaw=6,lean=5,twist=tw,pel=(0,pe,0),fR=fR,fL=fL,pR=pR,pL=pL,tR=8,**ham((-29,78+ph,-1),(14,57+ph*.5,12),1,11,face=(.4,.9,0)),eR=(.1,-1,.5),eL=(.3,-1,-.2),wind=(-14,4+w,0),mouth='grit',ph=1+pe*2.1+w)
RUN=[run(*a) for a in(((17,9,5),(-17,14,-4),18,-50,40.5,0,0,4),((6,6.2,5),(-16,21,-4),0,-75,38.5,-3,2,0),((-8,6.5,5),(8,21,-4),-14,-18,42,2,3,-4),((-17,14,5),(17,9,-4),-50,18,40.5,0,0,-6),((-16,21,5),(6,6.2,-4),-75,0,38.5,-3,2,-2),((8,21,5),(-8,6.5,-4),-18,-14,42,2,3,2))]
DASH=[e(yaw=30,lean=34,pel=(-12,34,0),fR=(-34,12,6),fL=(-24,8,-5),pR=-60,pL=-45,**ham((58,40,5),(11,49,8),1,10,face=(1,.1,0)),**two,wind=(-19,6,0),eyes='wide',brow='up',mouth='o'),
 e(yaw=30,lean=26,pel=(-14,33,0),fR=(-38,10,6),fL=(-9,7,-5),pR=-60,pL=8,**ham((54,33,5),(8,46,8),1,10,face=(1,.1,0)),**two,wind=(-20,9,0),eyes='shut',brow='up',mouth='grit')]
JUMP=[e(pel=(-8,25,0),lean=30,**ham((18,6.6,8),(0,51,12),2,14),**two,wind=(-3,3,0),mouth='grit',fL=(4,6.2,-5)),
 e(pel=(-2,53,0),fR=(-14,26,6),fL=(1,34,-5),pR=-70,pL=-30,lean=2,hpitch=8,**ham((16,130,4),(0,85,7),1,10,face=(1,-.3,0)),eR=(-.8,-.3,.5),eL=(.8,-.2,-.3),wind=(-3,-11,0),mouth='o',eyes='wide',brow='up'),
 e(pel=(-2,62,0),fR=(-11,42,6),fL=(9,43,-5),pR=-50,pL=-10,lean=12,**ham((49,86,5),(5,86,9),1,11,face=(.2,-1,0)),**two,wind=(-5,6,0),mouth='smile'),
 e(pel=(-4,56,0),fR=(-22,36,6),fL=(-14,42,-5),pR=-70,pL=-55,lean=14,**ham((16,26,6),(4,72,10),1,10,face=(1,0,0)),**two,wind=(-2,20,0),eyes='wide',brow='up',mouth='grit'),
 e(pel=(-10,25,0),fR=(-18,6.2,7),fL=(2,6.2,-6),lean=26,**ham((17,6.6,8),(-1,51,12),1,12),**two,wind=(-1,15,0),eyes='shut',mouth='grit',flare=1.2)]
HEAVE=[e(pel=(-4,37,0),lean=14,twist=14,**ham((-16,6.6,13),(5,49,14),2,13,face=(-1,0,0)),eR=(-.6,.2,.8),eL=(.6,-.7,.4),wind=(-3,1,0),mouth='grit'),
 e(pel=(-10,36,0),fL=(10,8,-5),pL=16,lean=0,twist=36,**ham((-50,27,8),(-7,48,14),2,12,face=(-.4,-1,0)),eR=(-.7,-.2,.8),eL=(.5,-.8,.5),wind=(-4,2,0),mouth='grit'),
 e(pel=(2,37,0),fR=(-17,8,6),pR=-30,fL=(18,6.2,-5),lean=8,twist=-16,**ham((47,40,5),(3,48,11),1,12,face=(.3,1,0)),**two,wind=(-16,8,0),mouth='shout'),
 e(pel=(5,40,0),fR=(-12,9,6),pR=-38,fL=(17,7.5,-5),pL=14,lean=-13,twist=-14,hpitch=8,**ham((37,95,3),(14,54,9),1,11,face=(-.8,.6,0)),**two,wind=(-11,-6,0),mouth='shout'),
 e(pel=(1,38,0),fR=(-13,6.4,6),fL=(15,6.2,-5),lean=20,twist=-6,**ham((32,7,7),(12,49,11),1,10),**two,wind=(-5,9,0),mouth='grit',eyes='wide',brow='up')]
DROP=[e(pel=(-3,37,0),lean=6,twist=8,**ham((12,82,8),(-1,36,14),3,17,face=(1,-.2,0)),eR=(-.8,-.3,.6),eL=(.8,-.6,.2),wind=(-3,1,0),mouth='grit'),
 e(pel=(-3,42,0),fR=(-12,6.2,6),fL=(12,15,-5),pL=20,lean=-15,twist=14,hpitch=2,**ham((-45,97,4),(-6,76,9),1,10,face=(-.4,1,0)),eR=(-.4,.6,.9),eL=(.7,.5,.6),wind=(-6,-2,0),eyes='wide',brow='up',mouth='wobble'),
 e(pel=(1,35,0),fR=(-18,14,6),pR=-50,fL=(10,10,-5),pL=-18,lean=40,twist=-12,**ham((44,7,6),(9,38,10),1,12),**two,wind=(-12,20,0),mouth='shout'),
 e(pel=(2,33,0),fR=(-19,8,6),pR=-40,fL=(11,6.2,-5),lean=44,twist=-14,**ham((45,6.8,6),(10,36,10),1,12),**two,wind=(-8,17,0),mouth='shout',extra=(chips([(56,12,8,1.6),(60,20,2,1.1),(36,16,10,1.2),(64,8,6,1.0)]),)),
 e(pel=(-2,37,0),fR=(-16,6.2,6),fL=(12,6.2,-5),lean=16,twist=4,**ham((36,6.8,7),(-2,38,12),2,13),**two,wind=(-6,5,0),mouth='grit')]
SPIN=[e(pel=(-6,37,0),lean=10,twist=34,**ham((-47,33,16),(-1,46,17),2,12,face=(-.2,0,1)),eR=(-.7,-.2,.8),eL=(.5,-.8,.5),wind=(-4,1,0),mouth='grit'),
 e(yaw=-52,hyaw=24,pel=(-2,40,0),fR=(8,6.2,-4),fL=(-9,12,4),pL=-28,lean=-4,hR=(-3,54,-20),hL=(-11,52,-17),wpn=((3,54,-21),(-.96,-.02,-.28),(.3,0,-1),0),eR=(.8,-.6,0),eL=(-.8,-.6,0),wind=(6,2,1),flare=1.5),
 e(yaw=62,hyaw=-6,pel=(-4,39,0),fR=(-14,9,7),pR=-26,fL=(10,6.2,-4),lean=-6,twist=-30,**ham((55,47,13),(8,53,14),1,10,face=(.2,0,-1)),eR=(-.2,-.9,.5),eL=(.8,-.6,0),wind=(-17,10,3),flare=1.4,mouth='shout'),
 e(yaw=40,hyaw=0,pel=(-6,40,0),fR=(-7,16,8),pR=-30,fL=(6,6.2,-4),lean=-16,twist=-26,hpitch=6,**ham((53,57,-4),(7,54,8),1,10,face=(.2,0,-1)),eR=(-.2,-.9,.5),eL=(.8,-.6,0),wind=(-9,14,-2),flare=1.3,mouth='shout',brow='up',eyes='wide'),
 e(pel=(2,38,0),fR=(-10,6.2,6),fL=(17,6.2,-5),lean=20,twist=-18,tilt=6,**ham((40,6.8,-2),(14,47,8),1,10),**two,wind=(-7,9,0),mouth='wobble',eyes='shut',brow='up')]
AIR=[e(pel=(-3,62,0),fR=(-15,40,6),fL=(4,41,-5),pR=-70,pL=-40,lean=-8,twist=10,**ham((-34,120,4),(-4,83,9),1,10,face=(-.4,1,0)),eR=(-.4,.6,.9),eL=(.7,.5,.6),wind=(-4,-9,0),mouth='grit'),
 e(pel=(-5,68,0),fR=(-27,56,6),fL=(-20,64,-5),pR=-85,pL=-75,lean=34,twist=-6,**ham((26,30,6),(12,75,9),1,11),**two,wind=(-9,18,0),mouth='shout'),
 e(pel=(-4,68,0),fR=(-26,60,6),fL=(-22,69,-5),pR=-95,pL=-85,lean=44,twist=-8,**ham((25,27,6),(16,73,9),1,11),**two,wind=(-6,21,0),eyes='wide',brow='up',mouth='shout')]
BLOCK=lambda n,s:chips([(20+7*k+(s+k)%3,4+((k*5+s*3)%4)*(5+3*s),6-3*(k%3),2.6-.25*k) for k in range(n)],seed=s+3)
VERSE=[e(**cane(),hL=(4,60,11),gL='flat',aL=(-.8,.5,.2),eL=(.7,-.7,.2),eyes='shut',hpitch=9,brow='up',mouth='open',wind=(-4,2,0)),
 e(**cane(),hL=(20,72,-2),gL='open',aL=(.6,.7,.1),eL=(.3,-.9,0),lean=-6,eyes='open',hpitch=8,brow='up',mouth='shout',wind=(-6,4,0)),
 e(pel=(-3,42,0),fL=(8,6.2,-5),lean=-8,**ham((4,133,5),(-2,85,9),1,10,face=(1,0,0)),eR=(-.7,.2,.8),eL=(.8,.2,.4),wind=(-4,-9,0),mouth='grit',hpitch=6),
 e(pel=(-4,31,0),fR=(-17,6.4,6),fL=(9,6.2,-5),lean=34,**ham((25,6.8,8),(9,51,11),1,11),**two,wind=(-5,20,0),mouth='shout',flare=1.3,extra=(BLOCK(5,1),)),
 e(pel=(-4,31.5,0),fR=(-17,6.4,6),fL=(9,6.2,-5),lean=31,**ham((25,6.8,8),(9,51,11),1,11),**two,wind=(-7,14,0),mouth='grin',flare=1.2,extra=(BLOCK(5,3),))]
TOOLS=[e(pel=(-5,40,0),lean=6,**ham((17,24,8),(5,70,11),1,12),**two,wind=(-4,-2,0),mouth='grit'),
 e(pel=(-7,33,0),lean=20,**ham((18,6.8,8),(4,52,11),1,12),**two,wind=(-3,14,0),mouth='shout',flare=1.2),
 e(pel=(-4,38,0),fL=(10,6.2,-5),lean=4,**cane(16,5),hL=(24,64,-3),gL='open',aL=(.5,.85,.1),eL=(.2,-1,-.1),twist=8,wind=(-9,7,0),mouth='shout')]
TURN=[e(pel=(-4,39,0),**cane(16,5),hL=(20,70,0),gL='point',aL=(.5,.8,.2),eL=(.3,-1,-.1),lean=2,mouth='smile',brow='flat',wind=(-5,2,0)),
 e(pel=(-4,39,0),**cane(16,5),hL=(17,75,8),gL='point',aL=(-.4,.8,.4),eL=(.4,-1,-.1),lean=0,mouth='smile',brow='flat',wind=(-6,4,0)),
 e(pel=(-4,39,0),**cane(16,5),hL=(22,62,6),gL='flat',aL=(.8,.1,.5),eL=(.4,-1,-.1),lean=-3,hpitch=4,mouth='grin',eyes='happy',brow='up',wind=(-5,2,0))]
def bar(y,x=0,tl=0,z=9): c,s=math.cos(math.radians(tl)),math.sin(math.radians(tl)); return ham((x+27*c,y+27*s,z),(x-21*c,y-21*s,z),8,36,face=(0,1,0))
F75=dict(yaw=76,hyaw=-8,fR=(-12,6.2,3),fL=(12,6.2,0),tR=30,tL=-30)
KNEES=[e(yaw=60,hyaw=4,pel=(-5,40,0),lean=6,**cane(18,8),hL=(-9,45,10),eL=(1,.2,-.6),hpitch=-14,eyes='down',brow='up',mouth='wobble',wind=(-2,0,0)),
 e(**dict(F75,pel=(0,20,-5),lean=32,hpitch=14,**ham((25,12.6,17),(-23,12.6,17),10,33,face=(0,1,0)),eR=(-.9,.2,-.2),eL=(.9,.2,-.2),kR=(-.8,.3,.7),kL=(.8,.3,.7),wind=(0,1,0),mouth='grit')),
 e(**dict(F75,pel=(0,29,-2),lean=12,hpitch=4,**bar(47,0,-3,13),eR=(-.8,-.6,-.2),eL=(.8,-.6,-.2),kR=(-.6,.3,.7),kL=(.6,.3,.7),wind=(0,-3,0),eyes='shut',mouth='grit')),
 e(**dict(F75,pel=(0,41,0),lean=-3,hpitch=6,**bar(89,0,0,3),eR=(-1,-.1,.2),eL=(1,-.1,.2),wind=(-2,-7,0),mouth='shout')),
 e(**dict(F75,pel=(0,42,0),lean=-5,hpitch=8,**bar(90.5,0,2,3),eR=(-1,-.1,.2),eL=(1,-.1,.2),wind=(-4,3,0),eyes='happy',brow='up',mouth='grin')),
 e(**dict(F75,pel=(4,41,0),lean=-2,tilt=8,**bar(89,8,-14,3),eR=(-1,-.1,.2),eL=(1,-.1,.2),fR=(-13,13,3),pR=-20,wind=(-3,2,0),eyes='wide',brow='up',mouth='o')),
 e(pel=(6,44,0),fR=(-14,24,6),pR=-60,fL=(5,22,-5),pL=-45,lean=30,twist=-10,**ham((57,40,5),(19,69,9),1,11),**two,wind=(-16,14,0),mouth='shout'),
 e(pel=(6,31,0),fR=(-17,8,6),pR=-40,fL=(15,6.2,-5),lean=46,twist=-14,**ham((49,6.8,6),(14,38,10),1,12),**two,wind=(-6,21,0),mouth='shout',flare=1.3,extra=(chips([(30,20,10,2.2),(62,26,2,2.6),(70,12,8,1.9),(40,34,-4,1.7),(54,44,4,1.3),(22,10,14,1.5)],4),)),
 e(pel=(8,34,0),fR=(-10,6.2,6),fL=(18,6.2,-5),lean=26,hpitch=-8,**ham((40,6.8,6),(27,53,9),1,None),eR=(-.4,-.8,.4),hL=(20,49,-3),eL=(.8,.1,-.7),wind=(-3,3,0),eyes='shut',brow='up',mouth='o')]
BREAK=[e(yaw=70,pel=(-3,36,8),lean=14,fR=(-12,6.2,4),fL=(4,8,14),pL=10,**ham((12,6.6,-2),(9,54,2),1,9),eR=(-1,-.3,.4),eL=(1,-.4,.2),wind=(-2,3,-9),mouth='smile'),
 e(yaw=150,hyaw=-50,pel=(2,37,17),lean=16,fR=(12,17,24),fL=(4,13,30),pR=-40,pL=-20,**ham((12,6.6,-2),(9,54,3),1,9),eR=(-.2,-.9,.4),eL=(1,-.4,.4),wind=(-12,8,-3),mouth='grin',eyes='happy',brow='up'),
 e(yaw=52,pel=(-5,36,3),lean=10,**ham((16,6.6,5),(5,53,10),1),wind=(-7,9,0),mouth='smile')]
GUARD=[e(pel=(-13,28,0),fR=(-19,6.2,6),fL=(1,6.2,-5),lean=8,**ham((9,47,9),(12,3,9),36,26,face=(1,0,.2)),eR=(-.8,-.5,.5),eL=(.4,-.8,-.3),hpitch=2,mouth='grit',brow='angry',wind=(-3,1,0)),
 e(pel=(-18,27,0),fR=(-25,6.2,6),fL=(-3,8,-5),pL=14,lean=0,**ham((3,46,9),(10,3,9),36,26,face=(1,.1,.2)),eR=(-.8,-.5,.5),eL=(.4,-.8,-.3),eyes='shut',mouth='grit',brow='sad',wind=(10,4,0))]
ITEM=[e(**cane(),hL=(11,62,11),gL='fist',aL=(.2,.9,.2),eL=(.9,-.5,0),extra=(bottle('L'),),eyes='half',brow='up',mouth='small',hpitch=2,wind=(-2,0,0)),
 e(**cane(),hL=(6,69,13),gL='fist',aL=(-.4,.8,-.1),eL=(1,-.1,.2),extra=(bottle('L',95),),eyes='shut',brow='flat',mouth='none',hpitch=14,lean=-6,wind=(-2,0,0)),
 e(**cane(),hL=(14,54,9),gL='fist',aL=(.4,.6,.2),eL=(.9,-.5,0),extra=(bottle('L',20),),eyes='wide',brow='up',mouth='wobble',hpitch=0,wind=(-3,2,0))]
HIT=[e(pel=(-13,38,0),fR=(-20,6.2,6),fL=(1,11,-5),pL=26,lean=-26,twist=-6,hpitch=-12,**ham((18,6.6,9),(2,52,12),1),eR=(.2,-1,.4),hL=(1,74,-12),gL='open',aL=(.5,.9,0),eL=(.4,-.9,-.2),eyes='shut',brow='up',mouth='shout',wind=(8,6,0)),
 e(pel=(-10,33,0),lean=42,twist=4,hpitch=-14,**ham((18,6.6,9),(8,53,12),1),eR=(-.8,.2,.6),hL=(-2,41,8),gL='fist',aL=None,eL=(1,-.1,.2),eyes='shut',brow='sad',mouth='grit',wind=(11,9,0))]
STILL=ham((27,6.6,-4),(27,54.6,-4),None)
DOWN=[e(yaw=58,roll=44,lean=-12,pel=(-14,40,0),fR=(8,41,8),fL=(12,51,-6),pR=20,pL=30,hR=(9,62,14),gR='open',eR=(.4,-.6,.8),hL=(-26,72,-10),gL='open',eL=(-.3,.6,-.6),eyes='wide',brow='up',mouth='shout',wind=(13,9,0),wpn=STILL['wpn']),
 e(yaw=70,roll=80,lean=-6,pel=(-9,9,0),fR=(20,22,8),fL=(25,15,-7),kR=(0,1,.1),kL=(0,1,-.1),pR=60,pL=50,hR=(-21,5,24),hL=(-31,15,-17),gR='open',gL='open',eR=(0,0,1),eL=(0,.5,-1),eyes='shut',brow='up',mouth='grit',wind=(4,7,0),wpn=STILL['wpn']),
 e(yaw=74,roll=86,lean=0,pel=(-9,7,0),fR=(24,6,8),fL=(18,6,-7),kR=(0,1,.2),kL=(0,1,-.2),pR=70,pL=0,hR=(-22,4,22),hL=(-24,17,4),gR='open',gL='flat',aL=(-.9,.3,.2),eR=(0,0,1),eL=(0,1,-.3),eyes='shut',brow='none',mouth='shut',wind=(0,-2,0),wpn=STILL['wpn'])]
UP=[e(yaw=48,lean=18,pel=(-6,14,0),fR=(9,6.2,9),fL=(11,6.2,-7),kR=(.2,1,.4),kL=(.2,1,-.2),hR=(-20,3,14),gR='flat',aR=(-.4,-.5,.2),eR=(-.6,.5,.4),hL=(4,46,10),gL='flat',aL=(-.4,.9,0),eL=(.9,-.2,.2),eyes='shut',brow='sad',mouth='wobble',hpitch=-8,wind=(-2,-1,0),wpn=STILL['wpn']),
 e(lean=30,pel=(-1,23,0),fR=(-16,7,6),kR=(1,-.4,.4),pR=-45,fL=(13,6.2,-5),**ham((24,6.6,3),(18,54,7),3,14),eR=(-.5,-.4,.8),eL=(.6,-.2,-.3),eyes='half',brow='sad',mouth='grit',wind=(-2,0,0)),
 ready(0,hL=(4,57,12),gL='flat',aL=(-.4,-.8,.2),eL=(.8,-.4,.2),eyes='down',hpitch=-14,brow='flat',mouth='frown')]
def LOW(b): return e(pel=(-3,35-b,0),fL=(9,6.2,-5),lean=30+b*2,hpitch=-4-b*5,**ham((22,6.6,8),(17,54,10),1,4),eR=(-.5,-.5,.8),eL=(.6,-.4,-.4),eyes='shut' if b else 'half',brow='sad',mouth='open' if b else 'grit',wind=(-1,0,0))
DIZZY=[e(pel=(-5+x,39,0),lean=6,tilt=t_*.6,htilt=t_,**ham((18,6.6,9),(8+x*1.4,53.5,12),1),hL=(9+x,72,9),gL='flat',aL=(-.7,.7,0),eL=(1,-.2,0),eyes='shut' if x<0 else 'half',brow='sad',mouth='wobble',wind=(-x,0,0)) for x,t_ in((-3,-14),(3,14))]
FALLEN=[e(pel=(-9,18-b,0),lean=40+b*2,hpitch=-22,fR=(-24,6,7),kR=(1,-.3,.5),pR=-60,fL=(-20,6,-6),kL=(1,-.3,-.3),pL=-60,**ham((21,6.6,6),(19,54.4,7),18,26),eR=(-.2,-.8,.6),eL=(.7,-.6,0),eyes='shut',brow='sad',mouth='shut',wind=(-1,-1,0)) for b in(0,1)]
ENTER=[e(yaw=50,pel=(-2,41.5,0),fR=(-14,9,6),pR=-28,fL=(12,7,-5),pL=14,lean=-3,hpitch=6,**ham((-30,80,-1),(13,59,13),1,face=(.4,.9,0)),eR=(.1,-1,.5),hL=(17,71,2),gL='open',aL=(.2,1,.2),eL=(.7,-.8,0),eyes='happy',brow='up',mouth='grin',wind=(-6,2,0)),
 e(pel=(-6,39,0),lean=10,**ham((20,7,8),(6,53,12),1,12),**two,eyes='shut',brow='up',mouth='grit',wind=(-3,14,0),flare=1.2),
 e(yaw=56,**cane(18,7),hL=(3,79,8),gL='flat',aL=(-.7,.6,0),eL=(1,.2,.1),lean=-5,hpitch=8,htilt=-6,eyes='shut',brow='up',mouth='smile',wind=(-8,3,0)),
 ready(0)]
F66=dict(yaw=66,hyaw=0,pel=(-3,42,0),fR=(-10,6.2,5),fL=(4,6.2,-3))
WIN=[e(**dict(F66,**cane(18,7),lean=-6,hpitch=10,hL=(17,76,2),gL='open',aL=(.5,.9,0),eL=(.5,-.9,0),eyes='happy',brow='up',mouth='laugh',wind=(-6,4,0))),
 e(**dict(F66,pel=(-6,41,0),**cane(18,8),lean=42,hpitch=-20,twist=-10,hL=(-1,46,14),gL='flat',aL=(-.9,.1,.2),eL=(.9,-.3,.3),fL=(8,6.2,3),eyes='shut',brow='up',mouth='smile',wind=(-4,6,0))),
 e(**dict(F66,pel=(-1,41.5,0),fL=(-12,6.6,9),pL=-40,**ham((21,6.6,8),(12,53.6,9),None),hR=(12,57,8),gR='fist',eR=(.2,-.9,.7),hL=(-9,47,-10),eL=(.2,.1,-1),lean=10,tilt=-4,eyes='half',brow='up',mouth='grin',wind=(-5,2,0))),
 e(**dict(F66,pel=(3,37,0),fL=(-9,14,9),pL=-30,fR=(-11,6.2,4),**ham((31,6.6,8),(46,50,8),None),hR=(24,62,12),gR='open',eR=(-.2,-.9,.4),hL=(-8,64,-13),gL='open',eL=(-.4,-.6,-.8),lean=26,eyes='wide',brow='up',mouth='o',wind=(-9,9,0))),
 e(**dict(F66,wpn=((8,6.4,20),(1,.03,0),(0,0,1),0),hR=(-13,46,11),eR=(-1,.1,.1),hL=(6,66,13),gL='fist',aL=(-.4,.9,0),eL=(.9,-.5,0),lean=-2,hyaw=14,eyes='shut',brow='up',mouth='small',wind=(-3,1,0)))]
BATTLE=[('Entrance',ENTER,'20 10 26 8'),('Ready',[ready(0),ready(.8),ready(1.5),ready(.8)],'12 12 12 12'),('Waiting, polishes a button',WAIT,'9 9 24'),('Run',RUN,'5 5 5 5 5 5'),('Dash, pulled along',DASH,'5 7'),('Jump and land',JUMP,'5 6 6 6 9*'),('Attack 1, heave',HEAVE,'4 10 3 16 6*'),('Attack 2, let it fall',DROP,'5 12 3 18 6*'),('Attack 3, round and round',SPIN,'6 5 4 18 8*'),('Air attack, straight down',AIR,'9 4 16*'),
 ('Flourish, a wall',VERSE,'16 14 12 5 22*'),('Bend Your Knees',KNEES,'24 16 10 8 26 14 4 34 26'),('Down Tools, hold a foe',TOOLS,'14 8 24*'),('Turn',TURN,'8 8 14'),('Line Break, round the handle',BREAK,'5 8 5*'),('Guard, and struck',GUARD,'held 10'),('Use an item',ITEM,'12 20 20'),('Hit, high and low',HIT,'28 28'),('Knocked down',DOWN,'10 6 held'),('Getting up',UP,'14 12 16'),('Low health',[LOW(0),LOW(1.4)],'22 22'),('Dizzy',DIZZY,'16 16'),('Fallen',FALLEN,'30 30'),('Victory',WIN,'20 24 30 10 34')]
def t(**k): return {**STAND,**k}
def side(p,y): return turn(mirror(p) if -60<y<-10 else p,y)
def idle(y): return [turn(p,y) for p in (t(),t(pel=(1,41.7,0),hL=(13,42.4,3)),t(pel=(1,41.7,0),hL=(13,42.4,3),eyes='shut'))]
def carry(ph=0,x=0): return dict(ham((-15.5+x,84+ph,-24),(-9.5+x,60.5+ph*.6,19),1.5,face=(0,.9,.4)),eR=(-.7,-1,.1))
Z_=[11.5,6.5,0,-8.5,-7.5,2]; Y_=[7,6.2,6.2,8.6,14,13]; P_=[18,0,0,-26,-48,-14]
def step(i): l=(i+3)%6; return dict(fR=(-4.4,Y_[i],Z_[i]),fL=(4.4,Y_[l],Z_[l]),tR=8,tL=-8,pR=P_[i],pL=P_[l],pel=(0,[41.4,40.4,42.3][i%3],0),mouth='smile'),math.cos(math.pi*i/3)
def walk(yaw):
    F=[]
    for i in range(6):
        b,s=step(i); F.append(side(t(**{**b,**carry([0,-1.6,.6][i%3])},lean=-1,twist=-4*s,hpitch=4,hL=(13,43+abs(s)*1.5,-1+9*s),eL=(.7,.1,-1),wind=(1.4*s,0,-4.5-1.4*abs(s)),ph=1+i*1.05),yaw))
    return F
def bare(y,n=2): return [turn(t(wpn=None,hR=(-13,43-i*.4,3),eR=(-1,.1,-.8),hL=(5,40-i*.6,9),gL='flat',aL=(-.8,-.5,.3),eL=(1,-.2,-.3),pel=(1,42.4-i*.6,0),eyes='shut' if i==2 else 'open'),y) for i in((0,1,2)[:n])]
def bwalk(yaw):
    F=[]
    for i in range(6):
        b,s=step(i); F.append(turn(t(**b,wpn=None,lean=-1,twist=-6*s,hpitch=4,hR=(-12,42.5+abs(s)*1.5,-1-10*s),eR=(-.6,.1,-1),hL=(12,42.5+abs(s)*1.5,-1+10*s),eL=(.6,.1,-1),wind=(1.4*s,0,-4.5-1.4*abs(s)),ph=1+i*1.05),yaw))
    return F
def b_(**k): return e(**dict(dict(yaw=52,hyaw=0,wpn=ham((-24,6.6,-9),(-24,54.6,-9),None)['wpn'],fR=(-9,6.2,5),fL=(5,6.2,-5)),**k))
SITB=dict(pel=(0,19,-5),lean=4,fR=(-7,6.2,14),tR=14,fL=(-1,18,19),tL=16,pL=-14,kR=(-.4,1,.4),kL=(.7,1,.3),wind=(0,0,-1))
TOWN=[('Stand down',idle(90),'36 36 6'),('Stand, half turned',idle(42),'36 36 6'),('Stand side',idle(4),'36 36 6'),('Stand, half away',idle(-45)[:2],'36 36'),('Stand up',idle(-90)[:2],'36 36'),
 ('Walk down',walk(90),'7 7 7 7 7 7'),('Walk, half turned',walk(42),'7 7 7 7 7 7'),('Walk side',walk(4),'7 7 7 7 7 7'),('Walk, half away',walk(-45),'7 7 7 7 7 7'),('Walk up',walk(-90),'7 7 7 7 7 7'),
 ('Talk',[t(hL=(2,59,13),gL='flat',aL=(-.9,.4,.1),eL=(1,-.5,.1),eyes='shut',brow='up',mouth='open'),t(hL=(21,60,10),gL='open',aL=(.8,.5,.3),eL=(.6,-1,-.1),mouth='smile',htilt=-5),t(hL=(16,70,9),gL='point',aL=(.1,1,.1),eL=(.7,-.8,0),brow='up',mouth='open',hpitch=6),t(hL=(17,57,14),gL='flat',aL=(.4,.1,.9),eL=(.7,-.7,-.1),mouth='grin',htilt=4)],'10 9 10 12'),
 ('Surprise',[t(pel=(-1,41,-2),lean=-7,hL=(12,68,11),gL='open',aL=(.2,1,.2),eL=(1,-.5,0),hR=(-14,70,10),gR='open',aR=(-.2,1,.2),eR=(-1,-.5,0),eyes='wide',brow='up',mouth='o',wind=(0,7,-3)),t(pel=(0,42,-1),lean=-4,hL=(4,71,11),gL='flat',aL=(-.8,.5,.1),eL=(1,-.5,0),eyes='wide',brow='up',mouth='none')],'8 40'),
 ('Laugh',[t(lean=-9,hpitch=16,hL=(13,43,3),eyes='happy',brow='up',mouth='laugh'),t(lean=-5,hpitch=9,pel=(1,41,0),hL=(13,42,3),eyes='happy',brow='up',mouth='laugh'),t(lean=4,hpitch=-3,htilt=6,hL=(5,71,11),gL='flat',aL=(-.8,.4,.1),eL=(1,-.5,0),eyes='happy',brow='up',mouth='none')],'7 7 14'),
 ('Sad',[t(lean=8,hpitch=-18,hyaw=12,hL=(-8,56,10),gL='flat',aL=(-.9,.2,0),eL=(1,-.4,.2),eyes='down',brow='sad',mouth='frown'),t(lean=10,hpitch=-21,hyaw=12,pel=(1,41.6,0),hL=(-8,55,10),gL='flat',aL=(-.9,.2,0),eL=(1,-.4,.2),eyes='shut',brow='sad',mouth='frown')],'44 44'),
 ('Angry',[t(lean=8,hL=(16,58,17),gL='point',aL=(.1,.1,1),eL=(1,-.4,-.3),brow='angry',mouth='shout',fR=(-8,6.2,2),fL=(8,6.2,0)),t(lean=5,pel=(1,41,0),hL=(12,73,8),gL='fist',aL=(0,1,0),eL=(1,-.4,-.3),brow='angry',mouth='grit',fR=(-8,6.2,2),fL=(8,14,3),pL=6),t(lean=10,pel=(1,40,1),hL=(14,45,8),eL=(1,.1,-.5),brow='angry',mouth='shout',fR=(-8,6.2,2),fL=(8,6.2,3),wind=(0,5,-2))],'16 6 16'),
 ('Think',[t(hyaw=-14,htilt=-6,hL=(4,64,12),gL='point',aL=(-.4,.8,-.1),eL=(1,-.7,.1),eyes='up',brow='up',mouth='small'),t(hyaw=-10,htilt=-8,pel=(1,41.8,0),hL=(4,63.4,12),gL='point',aL=(-.4,.8,-.1),eL=(1,-.7,.1),eyes='half',brow='flat',mouth='small')],'50 40'),
 ('Nod',[t(),t(hpitch=-15,lean=2,eyes='shut'),t(hpitch=6,lean=-2,eyes='happy',brow='up',mouth='grin')],'6 10 12'),
 ('Sit',[t(**{**SITB,**ham((-21,6.6,6),(-15,54,3),4)},hL=(9,31,13),gL='flat',aL=(-.5,-.4,.6),eL=(1,.1,-.4)),t(**{**SITB,**ham((-21,6.6,6),(-15,54,3),4),'pel':(0,18.6,-5)},hL=(9,30.5,13),gL='flat',aL=(-.5,-.4,.6),eL=(1,.1,-.4),eyes='shut')],'60 8'),
 ('Sleep',[t(**{**SITB,**ham((-20,6.6,6),(-9,53.6,2),6,1),'fL':(7,6.2,15),'tL':-14,'pL':0,'kL':(.4,1,.4),'lean':10+b*2,'tilt':-9},htilt=-16,hpitch=-12-b*3,eR=(-1,-.4,.3),eL=(.4,-.8,.6),eyes='sleep',brow='none',mouth='open' if b else 'small') for b in(0,1)],'56 56'),
 ('A grand bow',[b_(pel=(-4,42,0),lean=-6,hpitch=6,hR=(12,78,12),gR='open',aR=(.5,.9,.1),eR=(.2,-1,.4),hL=(-7,45,-12),eyes='shut',brow='up',mouth='smile',wind=(-4,1,0)),b_(pel=(-9,38,0),lean=52,hpitch=-16,fR=(-14,6.2,5),fL=(12,6.6,-3),pL=12,hR=(-24,70,14),gR='open',aR=(-.7,.7,.1),eR=(-.6,-.3,.8),hL=(4,45,4),gL='flat',aL=(-.9,.1,.4),eL=(.8,-.6,0),eyes='shut',brow='up',mouth='smile',wind=(-6,3,0)),b_(pel=(-9,38.4,0),lean=46,hpitch=18,fR=(-14,6.2,5),fL=(12,6.6,-3),pL=12,hR=(-25,67,14),gR='open',aR=(-.8,.6,.1),eR=(-.6,-.3,.8),hL=(4,45.5,4),gL='flat',aL=(-.9,.1,.4),eL=(.8,-.6,0),eyes='open',brow='up',mouth='grin',wind=(-4,0,0))],'14 26 20'),
 ('Admires himself',[t(hyaw=14,htilt=6,hL=(17,58,17),gL='fist',aL=(.05,1,0),eL=(1,-.7,0),extra=(mirror_('L'),),eyes='half',brow='up',mouth='smile'),t(wpn=ham((-19,6.6,9),(-13,54,9))['wpn'],hyaw=14,htilt=-6,hL=(17,58,17),gL='fist',aL=(.05,1,0),eL=(1,-.7,0),extra=(mirror_('L'),),hR=(-7,82,9),gR='flat',aR=(.5,.8,0),eR=(-1,-.1,.1),eyes='happy',brow='up',mouth='grin')],'40 30'),
 ('No hammer, stand down',bare(90,3),'36 36 6'),('No hammer, stand side',bare(4),'36 36'),('No hammer, stand up',bare(-90),'36 36'),('No hammer, walk down',bwalk(90),'7 7 7 7 7 7'),('No hammer, walk side',bwalk(4),'7 7 7 7 7 7'),('No hammer, walk up',bwalk(-90),'7 7 7 7 7 7')]
if __name__=='__main__':
    import sys,figs,out
    if sys.argv[1]=='make':
        n=len(BATTLE); out.make(shot,BATTLE+TOWN,'scratch/w/s3/out/evariste',[('Evariste, in battle',range(n)),('Evariste, in town',range(n,n+len(TOWN)))],(36,99,154)); sys.exit()
    out.preview(shot,(BATTLE+TOWN)[int(sys.argv[1]):int(sys.argv[2])],int(sys.argv[3]),int(sys.argv[4]),tuple(int(v) for v in sys.argv[5].split(',')) if len(sys.argv)>5 else (16,10,176,164))
