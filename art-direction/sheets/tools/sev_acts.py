from sev import *; from poses import *; from caz_acts import flask
def S2(pel,fR,fL,g,d,gap=34,back=13,side=None,**k):
    """spear in both hands: g is the rear (right) hand, the left hand holds the shaft gap further on"""
    g,d=A(*g),nrm(A(*d)); side=side or (-d[1],d[0],0); return dict(dict(yaw=42,hyaw=14,pel=pel,fR=fR,fL=fL,hR=tuple(g),hL=tuple(g+d*gap),wpn=(tuple(g),tuple(d),side,back),eR=(-.7,.3,.2),eL=(.3,-.8,.4),face='shut'),**k)
FB,FF=(-19,6,6),(18,6,-5); BK=(-20,7,6)
def ready(b=0,**k): return S2((-1,34-b*.8,0),FB,FF,(-19,40-b,13),(1,.06,-.11),**dict(dict(lean=2,twist=-4,wind=(-6-b,1+b*.5,0)),**k))
TR=dict(d=(.97,-.16,.18),gap=27,back=20,yaw=30,hyaw=8)
def run(f,g,ph,pe,k1,k2,w): return S2((0,pe+1,0),f,g,(-13,43+ph,14),TR['d'],gap=26,back=24,yaw=30,hyaw=8,lean=17,pR=k1,pL=k2,wind=(-17,7+w,0),eL=(.2,-.9,.3))
RUN=[run(*z) for z in (((22,9,5),(-22,14,-5),0,36,22,-55,0),((8,6,5),(-20,22,-5),-1,34,0,-75,2),((-9,6.5,5),(5,20,-5),1,37,-12,-25,3),((-22,14,5),(22,9,-5),0,36,-55,22,0),((-20,22,5),(8,6,-5),-1,34,-75,0,2),((5,20,5),(-9,6.5,-5),1,37,-25,-12,3))]
DASH=[S2((2,31,0),(-26,13,5),(24,8,-5),(-8,44,12),(1,-.02,.05),gap=28,back=20,yaw=28,hyaw=8,lean=34,pR=-55,pL=18,wind=(-28,10,0),face='angry'),S2((2,30,0),(24,8,5),(-26,13,-5),(-8,43,12),(1,-.02,.05),gap=28,back=20,yaw=28,hyaw=8,lean=36,pL=-55,pR=18,wind=(-30,14,0),face='angry')]
JUMP=[S2((-1,27,0),(-14,6,6),(13,6,-5),(-14,32,13),(.95,.25,0),lean=26,wind=(-4,3,0)),S2((0,50,0),(-9,22,6),(7,34,-5),(-14,60,13),(.93,.32,0),lean=4,pR=-65,pL=-35,wind=(-4,-10,0)),S2((0,58,0),(-10,40,6),(11,45,-5),(-15,66,13),(1,.05,0),lean=8,pR=-50,pL=-12,wind=(-5,6,0)),S2((0,50,0),(-9,25,6),(9,21,-5),(-14,62,13),(.96,-.2,0),lean=6,pR=-20,pL=5,wind=(-3,18,0)),S2((0,25,0),(-15,6,6),(15,6,-5),(-14,36,13),(.98,-.1,0),lean=30,wind=(-3,14,0))]
THRUST=[S2((-5,33,0),(-20,6,6),(12,6,-5),(-25,48,12),(1,.0,-.1),lean=-6,twist=14,gap=32,wind=(-3,1,0)),
 S2((-8,31,0),(-22,6,6),(12,9,-5),(-29,50,13),(1,.02,-.12),lean=-10,twist=24,gap=33,pL=14,face='angry',wind=(-4,2,0)),
 S2((8,28,0),(-29,8,6),(27,6,-4),(6,45,9),(1,.07,-.06),yaw=32,lean=22,twist=-14,gap=30,back=20,pR=-30,face='angry',wind=(-24,6,0)),
 S2((9,27,0),(-29,8,6),(28,6,-4),(8,45,9),(1,.07,-.06),yaw=32,lean=24,twist=-16,gap=30,back=20,pR=-32,face='angry',wind=(-15,12,0)),
 S2((3,31,0),(-24,7,6),(23,6,-5),(-8,45,11),(1,.05,-.08),lean=10,twist=-6,wind=(-7,6,0)),ready(.4)]
SWEEP=[S2((-2,30,0),FB,(16,6,-5),(-6,44,14),(-.62,.10,.78),gap=20,back=30,lean=14,twist=34,eL=(-.2,-.8,.5),wind=(-5,2,0)),
 S2((2,28,0),FB,(22,6,-6),(2,38,14),(.62,-.26,.74),gap=20,back=26,lean=22,twist=6,face='angry',wind=(-14,5,-6)),
 S2((4,28,0),(-21,8,6),(24,6,-6),(8,40,10),(.96,-.18,-.2),gap=26,back=22,lean=20,twist=-20,pR=-22,face='angry',wind=(-16,10,3)),
 S2((3,31,0),(-20,7,6),(22,6,-6),(4,48,2),(.42,.40,-.80),gap=24,back=20,lean=10,twist=-34,pR=-12,wind=(-10,7,5)),ready(.4)]
RISE=[S2((-2,28,0),(-17,6,6),(17,6,-5),(-14,48,12),(.86,-.55,.05),gap=30,back=16,lean=20,twist=10,wind=(-4,2,0)),
 S2((4,33,0),(-20,8,6),(20,6,-5),(8,40,10),(.90,.40,0),gap=28,back=22,lean=14,twist=-14,pR=-25,face='angry',wind=(-14,4,0)),
 S2((5,40,0),(-14,10,6),(17,6,-5),(10,58,8),(.60,.80,0),gap=24,back=24,lean=-2,twist=-14,pR=-45,face='angry',wind=(-12,-7,0)),
 S2((1,40,0),(-14,6,6),(14,8,-5),(-2,78,8),(-.45,.89,0),gap=-20,back=36,lean=-6,twist=6,hpitch=4,eR=(-.5,-.3,.8),eL=(.6,-.6,-.2),wind=(-4,10,0)),
 S2((8,27,0),(-26,8,6),(26,6,-5),(12,44,9),(.88,-.47,0),gap=28,back=24,lean=34,twist=-14,pR=-32,face='angry',wind=(-14,22,0)),ready(.5)]
AIR=[S2((0,58,0),(-12,38,6),(10,44,-5),(-14,78,12),(.80,-.60,0),gap=30,back=18,lean=6,twist=18,pR=-50,pL=-20,wind=(-5,-8,0)),
 S2((2,58,0),(-24,58,6),(4,42,-5),(6,64,9),(.74,-.67,0),gap=26,back=26,lean=44,twist=-14,pR=-80,pL=-40,face='angry',wind=(-14,18,0)),
 S2((2,55,0),(-24,58,6),(2,40,-5),(8,58,9),(.72,-.69,0),gap=26,back=26,lean=50,twist=-16,pR=-85,pL=-45,face='angry',wind=(-10,24,0))]
POST=[S2((0,41,0),(-7,6,6),(7,6,-5),(17,50,14),(.03,1,0),gap=-14,back=36,lean=-2,face='calm',side=(1,0,0),eR=(-.6,-.5,.5),eL=(.3,-1,.2),wind=(-3,2,0)),
 S2((-9,31,0),(-22,6,6),(12,8,-5),(-29,56,13),(1,-.02,-.12),lean=-8,twist=24,gap=33,pL=12,face='angry',wind=(-5,2,0)),
 S2((2,28,0),(-32,7,6),(24,8,-4),(-4,48,9),(1,.07,-.10),yaw=30,lean=16,twist=-8,gap=31,back=15,pR=-25,face='angry',wind=(-30,6,0)),
 S2((6,26,0),(-35,7,6),(28,6,-4),(9,46,9),(1,.08,-.04),yaw=30,hyaw=12,lean=20,twist=-16,gap=27,back=22,pR=-28,face='angry',wind=(-27,9,0)),
 S2((5,27,0),(-34,7,6),(27,6,-4),(6,45,9),(1,.08,-.04),yaw=30,hyaw=12,lean=17,twist=-13,gap=28,back=20,pR=-24,wind=(-12,8,0)),ready(.4)]
RANKS=[S2((-4,32,0),FB,(14,6,-5),(-24,50,12),(1,.12,-.1),lean=-4,twist=18,gap=33,face='angry',wind=(-3,1,0)),
 S2((5,29,0),(-24,7,6),(24,6,-5),(0,56,9),(.95,.30,0),lean=14,twist=-10,gap=30,back=18,pR=-20,face='angry',wind=(-18,4,0)),
 S2((-1,31,0),(-22,6,6),(20,6,-5),(-20,44,12),(1,-.05,-.1),lean=4,twist=12,gap=33,face='angry',wind=(-6,6,0)),
 S2((7,28,0),(-25,7,6),(25,6,-5),(3,46,9),(1,-.02,0),lean=20,twist=-12,gap=30,back=18,pR=-24,face='angry',wind=(-20,6,0)),
 S2((1,30,0),(-22,6,6),(21,6,-5),(-17,40,12),(.97,-.18,-.1),lean=8,twist=10,gap=33,face='angry',wind=(-6,8,0)),
 S2((9,26,0),(-28,8,6),(27,6,-5),(5,38,9),(.95,-.30,0),lean=28,twist=-14,gap=30,back=18,pR=-28,face='angry',wind=(-22,10,0)),ready(.5)]
FAST=[S2((0,38,0),(-13,6,6),(13,6,-5),(2,70,13),(.05,-1,0),gap=20,back=40,side=(1,0,0),lean=4,eR=(-.6,.2,.8),eL=(.4,-.5,.2),wind=(-3,4,0)),
 dict(yaw=42,hyaw=12,pel=(-1,33,0),fR=(-18,6,6),fL=(18,6,-5),lean=6,twist=-14,hR=(6,46,18),eR=(-.4,-.8,.4),hL=(30,60,0),eL=(.3,-.8,0),open='L',wpn=((6,46,18),(.02,1,0),(1,0,0),40),face='angry',wind=(-12,14,0),flare=1.3)]
def one(p,hand,**k):
    """spear upright in the right hand, butt near the ground, left hand free"""
    q=dict(yaw=42,hyaw=12,pel=(-1,37,0),fR=(-14,6,6),fL=(13,6,-5),lean=2,hR=(-13,46,16),eR=(-.8,-.5,.3),wpn=((-13,46,16),(-.10,1,0),(1,.1,0),36),hL=hand,eL=(.4,-.8,-.2),wind=(-5,1,0),face='shut'); q.update(p); q.update(k); return q
HELP=[one({},(12,60,6),face='talk'),one(dict(pel=(1,36,0)),(24,70,2),open='L',face='talk',twist=-14,wind=(-10,6,0)),one(dict(pel=(1,36,0)),(25,72,2),open='L',face='happy',twist=-15,wind=(-7,8,0))]
def salute(b=0): return S2((0,41-b,0),(-6,6,5),(6,6,-5),(18,54-b,13),(.03,1,0),gap=-14,back=34,side=(1,0,0),lean=-2,face='calm',eR=(-.6,-.6,.4),eL=(.4,-1,.2),wind=(-3,2+b,0))
CHARGE=[salute(),S2((0,41,0),(-9,6,6),(9,6,-5),(-8,84,12),(.25,.97,0),gap=-22,back=36,lean=-6,hpitch=8,face='angry',eR=(-.8,-.2,.6),eL=(.4,-.6,.2),wind=(-6,20,0),flare=1.4),
 S2((-3,30,0),(-24,6,6),(14,6,-5),(-14,48,13),(1,.0,0),gap=28,back=22,yaw=32,lean=24,twist=8,face='angry',wind=(-8,4,0)),
 S2((3,32,0),(24,10,5),(-26,16,-5),(-3,44,13),(1,0,0),gap=26,back=24,yaw=28,lean=38,pR=20,pL=-60,face='angry',wind=(-34,14,0)),S2((3,31,0),(-26,16,5),(24,10,-5),(-3,43,13),(1,0,0),gap=26,back=24,yaw=28,lean=40,pL=20,pR=-60,face='angry',wind=(-36,18,0)),
 S2((9,25,0),(-36,8,6),(29,6,-4),(15,42,10),(1,.08,0),gap=24,back=26,yaw=28,lean=30,twist=-18,pR=-34,face='angry',wind=(-36,20,0)),
 S2((0,40,0),(-8,6,6),(8,6,-5),(-6,56,14),(-.35,.94,0),gap=-14,back=34,yaw=60,lean=-2,face='calm',eR=(-.8,-.5,.3),eL=(.5,-.8,.2),wind=(-6,3,0))]
HOLD=[one({},(8,46,8),lean=6,twist=10),one(dict(pel=(3,34,0),fL=(20,6,-5),fR=(-17,6,6)),(31,66,2),lean=10,twist=-22,open='L',face='angry',wind=(-13,7,0)),one(dict(pel=(3,33.4,0),fL=(20,6,-5),fR=(-17,6,6)),(31,65,2),lean=11,twist=-23,open='L',face='angry',wind=(-10,9,0))]
LETGO=[one({},(12,60,6),lean=2,face='angry'),one(dict(pel=(0,36,0),fL=(16,6,-5)),(10,54,-18),lean=-2,twist=14,eL=(.7,-.4,-.7),open='L',face='shut',wind=(-10,6,0)),ready(.5)]
BREAK=[S2((-2,31,4),(-14,6,2),(13,8,8),(-13,42,13),(.96,.2,.15),yaw=62,gap=27,back=20,lean=14,pR=-20,face='angry',wind=(-4,3,-10)),S2((0,34,8),(-8,14,-8),(9,8,20),(-12,46,14),(.95,.25,.12),yaw=78,gap=26,back=20,lean=18,pR=-55,pL=15,wind=(-3,8,-16)),S2((-1,31,2),(-16,6,8),(15,6,-3),(-14,41,13),(.98,.12,0),yaw=52,gap=29,lean=12,wind=(-5,6,-3))]
GUARD=[S2((-5,33,0),(-19,6,6),(11,6,-5),(8,40,14),(-.12,1,0),side=(1,.1,0),gap=26,back=22,lean=-2,twist=6,eR=(-.6,-.3,.8),eL=(.1,-.9,.4),wind=(-4,1,0)),S2((-9,31,0),(-23,6,6),(7,6,-5),(2,39,14),(-.24,.97,0),side=(.97,.24,0),gap=26,back=22,lean=-10,twist=8,eR=(-.6,-.3,.8),eL=(.1,-.9,.4),face='hurt',wind=(9,4,0))]
ITEM=[one({},(6,42,12),hpitch=-8,eL=(.8,-.4,0)),one(dict(pel=(-1,38,0)),(13,72,8),lean=-2,eL=(.7,-.6,0),extra=flask),one(dict(pel=(-1,38,0)),(9,71,10),lean=-7,hpitch=12,eL=(1,-.2,.2),face='calm',extra=flask)]
HIT=[dict(yaw=48,lean=-20,pel=(-8,36,0),fR=(-14,6,6),fL=(9,9,-5),pL=20,hR=(-8,56,22),hL=(12,68,-6),eR=(-.8,-.5,.6),eL=(.2,-.9,0),hpitch=-10,face='shock',wind=(12,3,0),wpn=((-8,56,22),(.45,.88,0),(-.88,.45,0),26)),
 dict(yaw=42,hyaw=8,lean=36,pel=(-5,32,0),fR=(-14,6,6),fL=(11,6,-5),hR=(-6,34,18),hL=(12,40,2),eR=(-.7,.4,.5),eL=(.8,.1,0),hpitch=-8,face='hurt',wind=(9,6,0),wpn=((-6,34,18),(.93,-.36,0),(.36,.93,0),20))]
FLAT=dict(wpn=((-18,2.6,24),(.98,.0,.12),(.1,.02,-.98),22))
DOWN=[dict(yaw=60,roll=50,lean=-14,pel=(-8,42,0),fR=(12,40,8),fL=(17,52,-6),pR=10,pL=30,hR=(4,58,20),hL=(-4,74,-14),eR=(.2,-.6,.8),eL=(-.3,.6,-.6),face='shock',wind=(10,8,0),wpn=((4,58,20),(.6,.8,0),(-.8,.6,0),30)),
 dict(yaw=70,roll=80,lean=-8,pel=(0,9,0),fR=(28,22,8),fL=(31,16,-8),kR=(0,1,.1),kL=(0,1,-.1),pR=60,pL=50,hR=(-14,6,22),hL=(-22,14,-20),eR=(0,0,1),eL=(0,.5,-1),face='shock',wind=(4,4,0),**FLAT),
 dict(yaw=74,roll=86,lean=0,pel=(0,6.5,0),fR=(33,6,7),fL=(26,6,-7),kR=(0,1,.2),kL=(0,1,-.2),pR=70,pL=0,hR=(-15,3.5,21),hL=(-10,14,2),eR=(0,0,1),eL=(0,1,-.3),face='calm',wind=(0,-2,0),**FLAT)]
def lean_on(pel,b=0,**k): return dict(dict(yaw=42,hyaw=8,lean=26+b*2,pel=pel,fR=(-17,6,6),fL=(9,6,-5),hR=(17,54-b,12),hL=(15,44-b,10),eR=(-.3,-.7,.6),eL=(.6,-.7,0),hpitch=-10-b*3,face='hurt',wpn=((17,54-b,12),(-.04,1,0),(1,0,0),46-b),wind=(-2,0,0)),**k)
UP=[dict(yaw=50,lean=26,pel=(-4,13,0),fR=(12,6,8),fL=(17,6,-6),kR=(.2,1,.4),kL=(.2,1,-.2),hR=(-20,3.5,15),hL=(12,24,-2),eR=(-.6,.5,.4),eL=(.4,.6,-.4),hpitch=-10,face='hurt',wind=(-2,-1,0),**FLAT),
 lean_on((-5,20,0),fR=(-20,7,6),kR=(1,-.4,.4),pR=-45,fL=(10,6,-5),hR=(16,50,12),hL=(15,38,9),wpn=((16,50,12),(0,1,0),(1,0,0),44)),ready(3,face='angry')]
LOW=[lean_on((-4,31,0),0),lean_on((-4,30,0),1.4)]
DIZZY=[lean_on((-2+x,36,0),0,lean=10,hpitch=-8,htilt=ti,tilt=ti*.5,face='calm',wind=(-x,0,0)) for x,ti in((-3,-13),(3,13))]
def KNEEL(b): return dict(yaw=42,hyaw=8,lean=30+b,pel=(-7,19,0),fR=(-22,6,7),kR=(1,-.3,.5),fL=(8,6,-5),hR=(15,46-b*.5,12),hL=(4,24,0),pR=-45,eR=(-.2,-.6,.7),eL=(.4,.6,-.3),hpitch=-26-b,face='sleep',wind=(-1,-1,0),wpn=((15,46-b*.5,12),(.02,1,0),(1,0,0),42))
ENTER=[turn(t(hR=(-16,44,8),eR=(-1,-.2,0),wpn=((-16,44,8),(.02,1,0),(1,0,0),36),hL=(13,40,3)),42),
 S2((0,41,0),(-8,6,6),(8,6,-5),(0,58,18),(-.75,.66,0),gap=-16,back=34,yaw=60,lean=0,eR=(-.6,-.5,.6),eL=(.5,-.6,.3),wind=(-4,6,0)),
 S2((0,40,0),(-9,6,6),(10,6,-5),(2,60,18),(.75,-.66,0),gap=16,back=32,yaw=56,lean=2,eR=(-.6,-.3,.6),eL=(.5,-.6,.3),wind=(-8,9,0)),ready(2,wind=(-14,6,0)),ready(0)]
WIN=[S2((0,41,0),(-8,6,6),(8,6,-5),(0,60,18),(-.70,-.71,0),gap=-14,back=34,yaw=62,eR=(-.6,-.5,.6),eL=(.5,-.6,.3),wind=(-5,6,0)),
 turn(t(hR=(-17,46,8),eR=(-1,-.2,0),wpn=((-17,46,8),(.02,1,0),(1,0,0),38),hL=(13,40,3),wind=(0,8,0)),70),
 turn(t(hR=(-17,46,8),eR=(-1,-.2,0),wpn=((-17,46,8),(.02,1,0),(1,0,0),38),hL=(6,74,8),eL=(1,-.2,.2),face='calm'),70),
 turn(t(hR=(-17,46,8),eR=(-1,-.2,0),wpn=((-17,46,8),(.02,1,0),(1,0,0),38),hL=(-7,50,10),eL=(1,-.4,.2),face='happy',htilt=5),70)]
GLOVES=[t(hR=(-3,56,11),hL=(6,50,11),eR=(-1,-.4,.2),eL=(1,-.5,.2),face='calm',hpitch=-12),t(hR=(1,53,12),hL=(6,50,11),eR=(-1,-.4,.2),eL=(1,-.5,.2),face='calm',hpitch=-12),t(hR=(-3,56,11),hL=(6,50,11),eR=(-1,-.4,.2),eL=(1,-.5,.2),face='shut')]
_w=dict(hR=(-17,46,8),eR=(-1,-.2,0),wpn=((-17,46,8),(.02,1,0),(1,0,0),38),back=False)
WAIT=[turn(t(**_w,hL=(13,40,3)),60),turn(t(**_w,hL=(9,60,-7),eL=(1,-.1,-.2),htilt=-7,hyaw=-10,face='shut'),60),turn(t(**dict(_w,wind=(-12,8,-10)),hL=(17,66,-5),eL=(1,-.2,-.2),htilt=6,hpitch=4,face='calm'),60),turn(t(**dict(_w,wind=(-4,1,-3)),hL=(13,40,3)),60)]
BATTLE=[('Entrance',ENTER,'20 6 6 12 8'),('Ready',[ready(0),ready(1),ready(1.6),ready(1)],'12 12 12 12'),('Waiting, flicks her braid back',WAIT,'30 8 14 30'),('Run',RUN,'6 6 6 6 6 6'),('Dash',DASH,'5 5'),('Jump and land',JUMP,'4 6 6 6 8*'),
 ('Attack 1, thrust',THRUST,'4 8 4 18 4* 6'),('Attack 2, sweep',SWEEP,'5 3 14 5* 6'),('Attack 3, lift and strike',RISE,'5 3 8 6 20* 6'),('Air attack',AIR,'8 4 16*'),('Good Posture',POST,'16 10 4 28 6* 6'),('Close Ranks',RANKS,'6 10 4 10 4 22* 6'),('Stand Fast',FAST,'8 held'),('Get Up, My Dear',HELP,'8 10 24'),('The Charge Nobody Ordered',CHARGE,'34 24 12 5 5 36 40'),
 ('Hold a foe',HOLD,'6 6 10'),('Let Go',LETGO,'5 18* 6'),('Line Break',BREAK,'5 8 5*'),('Guard, and struck',GUARD,'held 10'),('Use an item',ITEM,'8 10 20'),('Hit, high and low',HIT,'28 28'),('Knocked down',DOWN,'10 6 held'),('Getting up',UP,'12 10 6'),('Low health',LOW,'22 22'),('Dizzy',DIZZY,'16 16'),('Fallen',[KNEEL(0),KNEEL(2)],'30 30'),('Victory',WIN,'8 20 24 30')]
TOWN=town([('Straightens her gloves',GLOVES,'10 10 20'),('Without her spear',[dict(turn(t(),y),back=False) for y in(90,12,-90)],'held')]); ROWS=BATTLE+TOWN
if __name__=='__main__':
    import sheet; nb=len(BATTLE); sheet.make(Severine(),ROWS,'scratch/w/s3/out/sev','Severine',groups=[('Severine, in battle',range(nb)),('Severine, in town',range(nb,len(ROWS)))])
