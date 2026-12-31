"""Severine, style 2 (Trusting: a high guard, cutting arcs and butt strikes) and style 3 (Together: one hand, the other behind her back). Shared rows stay in sev_acts.py."""
from sev_acts import *
SM=lambda x=6,y=52,span=115,sign=1,**k:dict(smear=dict(dict(piv=(84+x,136-y),span=span,sign=sign),**k))
FL=lambda y,span=150,x=0:dict(smear=dict(piv=(84+x,136-y),span=span,sign=-1,flat=.34,over=True,inner=.62))
def r2(b=0,**k): return S2((-5,36-b*.7,0),(-17,6,6),(13,6,-5),(-20,77-b,13),(.85,-.52,0),gap=31,back=17,**dict(dict(lean=-3,twist=4,eR=(-.8,-.2,.6),eL=(.5,-.7,.1),wind=(-6-b,2+b*.5,0)),**k))
def O(pel,fR,fL,g,d,hL,back=24,**k):
    """spear in the right hand alone, left hand free"""
    g,d=A(*g),nrm(A(*d)); return dict(dict(yaw=36,hyaw=12,pel=pel,fR=fR,fL=fL,hR=tuple(g),hL=hL,wpn=(tuple(g),tuple(d),(-d[1],d[0],0),back),eR=(-.3,-.9,.4),eL=(-.4,-.6,-.6),face='shut',wind=(-6,1,0)),**k)
def run2(f,g,ph,pe,k1,k2,a): return O((0,pe+1,0),f,g,(-12,60+ph,16),(.995,-.03,0),(8-a*16,46+abs(a)*5,-14),back=28,yaw=32,hyaw=8,lean=14,pR=k1,pL=k2,eR=(-.9,-.2,.4),eL=(-.7,-.5,-.3),wind=(-17,8,0))
RUN2=[run2(*z) for z in(((22,9,5),(-22,14,-5),0,36,22,-55,1),((8,6,5),(-20,22,-5),-1,34,0,-75,.4),((-9,6.5,5),(5,20,-5),1,37,-12,-25,-.4),((-22,14,5),(22,9,-5),0,36,-55,22,-1),((-20,22,5),(8,6,-5),-1,34,-75,0,-.4),((5,20,5),(-9,6.5,-5),1,37,-25,-12,.4))]
A21=[S2((-3,37,0),(-16,6,6),(13,7,-5),(-2,80,10),(-.62,.78,0),gap=-20,back=36,lean=-8,twist=10,pL=10,eR=(-.4,-.3,.9),eL=(.7,-.5,-.1),face='angry',wind=(-4,-4,0)),
 S2((6,33,0),(-22,8,6),(22,6,-5),(10,60,9),(.84,.54,0),gap=20,back=28,lean=20,twist=-14,pR=-30,eR=(-.2,-.7,.7),face='angry',wind=(-18,14,0),**SM(6,54,125)),
 S2((6,33,0),(-16,9,6),(19,6,-5),(22,60,11),(.42,-.91,0),gap=17,back=34,lean=20,twist=-14,pR=-36,hpitch=-8,eR=(.1,-.3,1),face='angry',wind=(-12,26,0),flare=1.3),
 S2((4,34,0),(-15,7,6),(17,6,-5),(16,60,11),(.62,-.78,0),gap=20,back=30,lean=10,twist=-8,pR=-16,wind=(-7,9,0)),r2(1)]
A22=[S2((-4,34,0),FB,(12,6,-5),(-4,54,12),(-.93,.36,0),gap=18,back=34,lean=-2,twist=24,eR=(-.4,-.6,.7),eL=(-.3,-.6,-.6),wind=(-3,1,0)),
 S2((7,30,0),(-26,8,6),(24,6,-5),(19,53,11),(-.97,.22,0),gap=24,back=42,lean=18,twist=-14,pR=-32,eR=(.1,-.8,.6),eL=(-.3,-.7,-.5),face='angry',wind=(-22,5,0)),
 S2((7,29.5,0),(-26,8,6),(24,6,-5),(20,52,11),(-.97,.20,0),gap=24,back=42,lean=20,twist=-16,pR=-32,eR=(.1,-.8,.6),eL=(-.3,-.7,-.5),face='angry',wind=(-13,10,0)),r2(1.4)]
A23=[S2((-2,38,0),(-14,6,6),(13,6,-5),(0,83,6),(-.92,.08,.38),gap=-12,back=34,yaw=56,lean=-2,eR=(-.9,-.3,.2),eL=(.9,-.3,.2),face='shut',wind=(-4,3,0)),
 S2((0,38,0),(-14,6,6),(14,6,-5),(0,83,6),(.92,.08,-.38),gap=12,back=34,yaw=56,lean=0,eR=(-.9,-.3,.2),eL=(.9,-.3,.2),face='angry',wind=(-8,6,0)),
 S2((4,24,0),(-19,7,7),(19,6,-5),(10,34,10),(.97,.05,.22),gap=24,back=22,lean=26,twist=-10,pR=-40,kR=(1,-.4,.4),face='angry',wind=(-18,16,0),**FL(28)),
 S2((5,18,0),(-20,7,7),(20,6,-5),(8,24,10),(.99,-.13,0),gap=26,back=22,kR=(1,-.4,.4),pR=-45,lean=30,twist=-14,hpitch=-6,face='angry',wind=(-14,24,0),flare=1.3),
 S2((2,26,0),(-19,6,6),(18,6,-5),(-2,46,12),(.95,-.3,0),gap=24,lean=14,wind=(-7,7,0)),r2(1.6)]
AIR2=[S2((0,58,0),(-10,42,6),(10,45,-5),(0,84,9),(-.48,.88,0),gap=-20,back=44,lean=-6,pR=-45,pL=-20,eR=(-.6,-.3,.8),eL=(.6,-.5,0),wind=(-5,-10,0)),
 S2((0,62,0),(-10,48,6),(6,50,-5),(12,74,12),(.24,-.97,0),gap=16,back=26,lean=16,pR=-60,pL=-50,eR=(-.4,-.3,.9),eL=(.6,-.4,.1),face='angry',wind=(-6,24,0)),
 S2((0,57,0),(-11,46,6),(5,48,-5),(12,67,12),(.20,-.98,0),gap=16,back=26,lean=24,pR=-65,pL=-55,eR=(-.4,-.2,.9),eL=(.6,-.4,.1),face='angry',wind=(-4,28,0))]
CHIN=[S2((-4,25,0),(-19,6,6),(14,6,-5),(-14,44,12),(.88,-.47,0),gap=27,back=18,lean=26,twist=12,face='shut',wind=(-4,2,0)),
 S2((0,27,0),(-24,12,6),(20,8,-5),(-10,38,13),(.93,-.36,0),gap=27,back=20,lean=34,pR=-50,pL=12,face='angry',wind=(-26,8,0)),
 S2((7,36,0),(-18,10,6),(20,6,-5),(16,58,9),(.80,.60,0),gap=20,back=30,lean=4,twist=-12,pR=-38,eR=(-.2,-.7,.7),face='angry',wind=(-16,-6,0),flare=1.3,**SM(8,50,96,-1)),
 S2((8,45,0),(-6,12,6),(15,18,-5),(12,84,8),(.12,.99,0),gap=-16,back=46,lean=-10,pR=-48,pL=-20,hpitch=12,eR=(-.4,-.4,.8),eL=(.6,-.5,.1),face='angry',wind=(-9,-14,0),flare=1.3),r2(2,wind=(-8,12,0)),r2(0)]
GUARD2=[S2((-7,31,0),(-19,6,6),(11,6,-5),(-10,77,13),(.99,-.12,0),gap=29,back=16,lean=0,eR=(-.8,-.3,.6),eL=(.7,-.6,0),face='shut',wind=(-5,1,0)),S2((-11,28,0),(-23,6,6),(7,6,-5),(-15,68,13),(.99,-.02,0),gap=29,back=16,lean=-8,eR=(-.8,-.3,.6),eL=(.7,-.6,0),face='hurt',wind=(9,4,0))]
def yoke(b=0,ti=0,**k):
    """spear across the back of the shoulders, wrists hung over it"""
    return dict(dict(yaw=68,hyaw=0,pel=(0,40.5-b*.5,0),fR=(-9,6,4),fL=(9,6,-3),lean=0,hR=(-21,63-b*.5-ti*.25,-1),hL=(21,63-b*.5+ti*.25,-5),eR=(-.6,-1,.1),eL=(.6,-1,.1),open='RL',wpn=((0,63-b*.5,-7),(1,ti*.012,-.06),(0,1,0),34),face='shut',tilt=ti*.3,wind=(-3,1+b,0)),**k)
WAIT2=[yoke(0),yoke(1,5,htilt=6,face='calm'),yoke(.4,-5,htilt=-6,hyaw=-14),yoke(1,0,face='happy')]
ENTER2=[dict(yoke(0),yaw=40,hyaw=6,fR=(10,8,5),fL=(-12,8,-4),pL=-25,wind=(-8,2,0)),dict(yoke(0),yaw=40,hyaw=6,fR=(-12,8,5),fL=(10,8,-4),pR=-25,wind=(-8,3,0)),
 S2((0,40,0),(-10,6,6),(10,6,-5),(0,84,6),(-.92,.10,.36),gap=-12,back=34,yaw=56,eR=(-.9,-.3,.2),eL=(.9,-.3,.2),wind=(-6,6,0)),r2(0)]
_sp=lambda x=-17,y=46:dict(hR=(x,y,8),eR=(-1,-.2,0),wpn=((x,y,8),(.02,1,0),(1,0,0),38))
WIN2=[S2((0,40,0),(-10,6,6),(10,6,-5),(0,84,6),(.92,.10,-.36),gap=12,back=34,yaw=56,eR=(-.9,-.3,.2),eL=(.9,-.3,.2),wind=(-6,6,0)),
 turn(t(**_sp(),hL=(13,40,3),face='calm',wind=(0,8,0)),70),
 turn(t(**_sp(-20,44),hL=(1,47,11),eL=(1,-.3,.2),lean=34,hpitch=-10,face='calm',fR=(-10,6,-3),fL=(7,6,2),wind=(4,2,0)),58),
 turn(t(**_sp(),hL=(15,46,-2),eL=(1,-.2,-.4),face='happy',htilt=5),66)]
STYLE2=[('Entrance, spear across her shoulders',ENTER2,'10 10 12 8'),('Ready, high guard',[r2(0),r2(1),r2(1.6),r2(1)],'12 12 12 12'),('Waiting, stretches her back',WAIT2,'30 24 24 20'),('Run',RUN2,'6 6 6 6 6 6'),
 ('Attack 1, falling cut',A21,'7 4 20 5* 6'),('Attack 2, butt of the spear',A22,'6 4 16* 5'),('Attack 3, takes the legs',A23,'5 5 4 20 6* 6'),('Air attack, rides it down',AIR2,'8 4 18*'),('Chin Up',CHIN,'10 5 4 28 8* 6'),('Guard, and struck',GUARD2,'held 10'),('Victory, a proper bow',WIN2,'8 14 24 40')]
# ---------------------------------------------------------------- style 3
BH=dict(hL=(-11,45,-11),eL=(-.7,.1,-.8))
def F(pel,fR,fL,g,d,back=26,hL=None,**k):
    """fencing: spear in one long arm, the other hand behind her back"""
    h=hL or (pel[0]-9,pel[1]+7,-11); return O(pel,fR,fL,g,d,h,back,**dict(dict(yaw=24,hyaw=14,eR=(-.2,-1,.3),eL=(-.9,-.1,-.7) if not hL else (-.5,-.4,-.7)),**k))
def r3(b=0,**k): return F((-3,37.5-b*.6,0),(-14,6,5),(11,6,-4),(18,56-b,12),(.955,.28,.06),**dict(dict(lean=-4,twist=10,wind=(-7-b,3+b*.6,0),face='shut'),**k))
def run3(f,g,ph,pe,k1,k2,w): return F((0,pe+1,0),f,g,(-13,45+ph,14),(-.96,-.14,.12),back=30,hL=(4,50,10),lean=22,pR=k1,pL=k2,eR=(-.7,.4,.5),eL=(.4,-.8,.3),wind=(-19,9+w,0),face='shut')
RUN3=[run3(*z) for z in (((22,9,5),(-22,14,-5),0,35,22,-55,0),((8,6,5),(-20,22,-5),-1,33,0,-75,2),((-9,6.5,5),(5,20,-5),1,36,-12,-25,3),((-22,14,5),(22,9,-5),0,35,-55,22,0),((-20,22,5),(8,6,-5),-1,33,-75,0,2),((5,20,5),(-9,6.5,-5),1,36,-25,-12,3))]
A31=[F((-6,34,0),(-18,6,5),(9,6,-4),(-8,60,14),(1,.02,0),lean=-8,twist=20,pL=8,eR=(-.8,-.4,.4),wind=(-3,1,0)),
 F((12,27,0),(-31,8,6),(30,6,-4),(38,47,8),(1,.05,0),back=25,hL=(-18,58,-15),yaw=20,lean=22,twist=-24,pR=-36,eR=(.1,-1,.3),face='angry',wind=(-28,6,0),flare=1.3),
 F((13,26,0),(-31,8,6),(31,6,-4),(39,46,8),(1,.04,0),back=25,hL=(-19,62,-15),yaw=20,lean=24,twist=-26,pR=-38,eR=(.1,-1,.3),face='angry',wind=(-16,12,0)),
 F((4,33,0),(-23,7,6),(21,6,-4),(20,55,10),(.98,.18,0),lean=6,twist=0,pR=-18,wind=(-8,6,0)),r3(1)]
A32=[F((1,37,0),(-7,6,3),(10,9,0),(-8,58,-15),(-.70,.10,-.70),back=14,hL=(10,50,10),yaw=-55,hyaw=52,lean=4,pL=-20,eR=(.4,-.7,-.4),eL=(.4,-.5,.8),wind=(9,8,6),flare=1.7),
 F((5,33,0),(-20,8,6),(21,6,-5),(28,54,12),(.95,.06,.30),back=16,hL=(-16,56,-14),lean=12,twist=-14,pR=-28,face='angry',wind=(-20,8,0),flare=1.4,**FL(54)),
 F((6,41,0),(-1,8,5),(12,7,-4),(30,55,4),(.90,-.42,-.1),back=18,hL=(-10,82,-12),lean=-5,twist=-20,pR=-25,pL=-25,hpitch=-6,face='shut',wind=(-16,14,3),flare=1.7),
 F((2,35,0),(-17,6,6),(16,6,-5),(20,54,10),(.95,.22,-.1),lean=4,twist=-4,wind=(-9,7,0)),r3(1)]
def G(pel,fR,fL,hR,g,d,back=26,**k):
    """spear in the LEFT hand"""
    g,d=A(*g),nrm(A(*d)); return dict(dict(yaw=36,hyaw=10,pel=pel,fR=fR,fL=fL,hR=hR,hL=tuple(g),wpn=(tuple(g),tuple(d),(-d[1],d[0],0),back),eR=(-.8,-.2,.4),eL=(.2,-.9,-.2),face='shut',wind=(-6,1,0)),**k)
A33=[F((-1,37,0),(-13,6,5),(12,6,-4),(-6,48,-13),(.96,.25,-.1),back=32,hL=(8,51,-13),yaw=44,twist=10,eR=(-.9,-.2,-.6),eL=(.9,-.4,-.5),face='calm',wind=(-4,1,0)),
 G((-3,37,0),(-15,6,6),(12,12,-5),(-12,46,14),(14,56,-13),(.92,.38,0),back=34,lean=-6,twist=-20,pL=10,face='angry',wind=(-5,-3,0)),
 G((9,33,0),(-27,8,6),(25,6,-5),(-22,52,16),(36,68,-3),(.88,.48,0),back=20,lean=12,twist=30,pR=-34,face='angry',wind=(-24,8,0),flare=1.3),
 G((9,32.5,0),(-27,8,6),(25,6,-5),(-23,56,16),(37,69,-3),(.87,.50,0),back=20,lean=12,twist=32,pR=-34,face='shut',wind=(-13,12,0)),
 G((1,37,0),(-15,6,6),(14,6,-5),(20,56,12),(24,58,8),(.96,.28,0),back=26,lean=0,twist=4,wind=(-7,6,0)),r3(1)]
AIR3=[F((0,58,0),(-8,42,4),(8,46,0),(-10,74,-13),(-.72,.2,-.66),back=14,hL=(10,68,10),yaw=-50,hyaw=50,lean=8,pR=-45,pL=-20,eR=(.4,-.7,-.4),eL=(.4,-.5,.8),wind=(8,4,4),flare=1.6),
 F((2,59,0),(-28,60,6),(-8,46,-5),(34,58,8),(.90,-.44,0),back=18,hL=(-12,74,-14),lean=50,twist=-20,pR=-85,pL=-50,face='angry',wind=(-20,14,0)),
 F((2,55,0),(-29,59,6),(-9,44,-5),(34,51,8),(.87,-.49,0),back=18,hL=(-14,72,-14),lean=54,twist=-22,pR=-88,pL=-55,face='angry',wind=(-14,22,0))]
WORD=[F((-4,36,0),(-16,6,5),(10,6,-4),(2,58,14),(.99,.1,0),lean=-6,twist=16,wind=(-4,1,0)),
 F((5,34,0),(-20,7,6),(18,6,-4),(34,68,8),(.97,.22,0),back=20,lean=6,twist=-14,pR=-25,face='angry',wind=(-14,3,0)),
 F((5,33,0),(-20,7,6),(18,6,-4),(34,47,8),(.98,-.2,0),back=20,lean=14,twist=-14,pR=-25,face='angry',wind=(-12,6,0)),
 F((12,28,0),(-30,8,6),(28,6,-4),(38,48,8),(1,.05,0),back=26,hL=(-18,60,-15),lean=20,twist=-26,pR=-36,face='angry',wind=(-28,6,0),flare=1.3),
 F((3,40,0),(-6,6,5),(12,6,-3),(-3,56,13),(-.62,.78,.1),back=24,hL=(12,47,-10),yaw=132,hyaw=0,lean=-2,eR=(-.4,-.8,.6),eL=(.9,-.1,-.6),face='calm',hpitch=6,wind=(-10,10,0),flare=1.4),
 F((3,40,0),(-6,6,5),(12,6,-3),(-3,56,13),(-.62,.78,.1),back=24,hL=(12,47,-10),yaw=132,hyaw=-60,lean=-2,eR=(-.4,-.8,.6),eL=(.9,-.1,-.6),face='happy',hpitch=2,wind=(-3,3,0)),r3(0)]
GUARD3=[F((-7,35,0),(-18,6,5),(8,6,-4),(16,46,13),(.06,1,0),back=30,lean=-6,twist=8,eR=(-.4,-.8,.6),face='shut',wind=(-5,1,0)),F((-12,33,0),(-23,6,5),(4,6,-4),(8,46,13),(-.10,1,0),back=30,lean=-12,twist=10,eR=(-.4,-.8,.6),face='hurt',wind=(9,4,0))]
def twirl(a,b=0,**k): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return F((0,40.5-b*.4,0),(-8,6,4),(8,6,-3),(17,54-b*.4,13),(c,s,.05),back=36,yaw=54,hyaw=4,lean=0,twist=0,eR=(-.4,-.9,.4),face='shut',**k)
WAIT3=[twirl(82),twirl(20),twirl(-38),twirl(-86,1),twirl(-145),twirl(-200)]
ENTER3=[F((0,40,0),(-9,6,3),(9,8,0),(-14,46,-12),(-.2,.97,-.1),back=36,hL=(10,52,8),yaw=-70,hyaw=30,pL=-15,wind=(-6,14,4),flare=1.8),
 F((0,40,0),(-10,6,5),(9,6,-3),(-2,50,15),(-.55,-.83,.1),back=24,hL=(17,60,-6),yaw=48,lean=-2,eR=(-.8,-.2,.6),wind=(-16,14,0),flare=1.7),
 F((0,41,0),(-7,6,5),(7,6,-3),(13,58,14),(.0,1,0),back=36,yaw=40,lean=-2,eR=(-.3,-.9,.5),face='calm',wind=(-5,5,0)),r3(0)]
WIN3=[r3(0,face='happy'),turn(t(**_sp(),hL=(4,46,10),eL=(1,-.3,.3),lean=14,hpitch=-6,face='happy',wind=(-3,2,0)),66),
 turn(t(**_sp(),hL=(4,45,10),eL=(1,-.3,.3),lean=22,hpitch=-14,face='happy',wind=(-1,4,0)),66),
 turn(t(**_sp(),hL=(14,49,-3),eL=(1,.1,-.4),lean=-3,htilt=-8,hyaw=-16,face='happy',wind=(-3,3,0)),66)]
STYLE3=[('Entrance, a turn of the cape',ENTER3,'8 8 18 8'),('Ready, one hand',[r3(0),r3(1),r3(1.6),r3(1)],'13 13 13 13'),('Waiting, twirls the spear',WAIT3,'26 5 5 14 5 5'),('Run',RUN3,'6 6 6 6 6 6'),
 ('Attack 1, the long lunge',A31,'6 4 18 4* 6'),('Attack 2, turns with the cape',A32,'6 4 16 4* 5'),('Attack 3, behind her back',A33,'7 5 4 20 5* 6'),('Air attack, the dive',AIR3,'7 4 16*'),('The Last Word',WORD,'8 7 7 12 18 24* 6'),('Guard, and struck',GUARD3,'held 10'),('Victory, laughs out loud',WIN3,'8 10 10 40')]
if __name__=='__main__':
    import sys,sheet; sp=Severine()
    for k,R,t_ in((2,STYLE2,'Severine, style 2: trusting'),(3,STYLE3,'Severine, style 3: together')):
        if len(sys.argv)<2 or sys.argv[1]==str(k): sheet.make(sp,R,f'scratch/w/s3/out/sev_{k}',f'Severine style {k}',groups=[(t_,range(len(R)))])
