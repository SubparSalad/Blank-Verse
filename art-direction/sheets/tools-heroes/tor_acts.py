"""Torquil's poses. World axes: x to the enemy, y up, z to the viewer. Feet still, back straight; the arms do the work and the coat does the moving."""
from tor import *
AIM=dict(yaw=84,hyaw=-50,pel=(0,46.6,0),fR=(-11,6.2,3),fL=(11,6.2,-1),tR=4,tL=-44,lean=0,eyes='open',brow='flat',mouth='shut',wind=(-3,0,0))
def o(**k): return {**AIM,**k}
def aim(ang=0,sh=(9,71.5,0),r=28,**k):
    """full draw along an angle: bow arm straight, string hand at the jaw"""
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); sh=A(*sh); g=sh+A(c,s,.02)*r; h=sh+A(-13*c-8.5*s,-13*s+8.5*c,8); f=nrm(g+A(-s,c,0)*2-h)
    return o(**{**dict(hL=tuple(g),eL=(.2,-1,-.2),hR=tuple(h),eR=(-1,.2,.1),wpn=('L',(-s,c,0),tuple(f),'R',1),brow='angry'),**k})
def loosed(ang=0,sh=(9,71.5,0),r=28,tip=9,fly=None,back=(-19,78,9),**k):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); g=A(*sh)+A(c,s,.02)*r; t=math.radians(tip); u=(-s*math.cos(t)+c*math.sin(t),c*math.cos(t)+s*math.sin(t),0); f=(c*math.cos(t)+s*math.sin(t),s*math.cos(t)-c*math.sin(t),0); ex=tuple(k.pop('extra',()))
    if fly is not None: ex+=(flying(tuple(g+A(c,s,0)*fly+A(-s,c,0)*2),(c,s,0),k.pop('letter',0)),)
    return o(**{**dict(hL=tuple(g),eL=(.2,-1,-.2),hR=back,gR='open',aR=(-.8,.5,.2),eR=(-.9,.1,.2),wpn=('L',u,f,0,0),brow='angry',extra=ex),**k})
def flying(tail,d,letter=0): return lambda S,j: arrow(S,A(*tail),A(*d),lay='fx',letter=bool(letter))
def ready(b=0,**k): return o(**{**dict(pel=(0,46.6-b*.5,0),hL=(31,57-b*.8,6),eL=(.4,-.9,.2),hR=(8,58-b*.8,13),eR=(-1,-.2,.3),wpn=('L',(-.02,1,.03),(1,.0,0),'R',1),wind=(-3-b*1.2,b*.4,0),ph=1+b),**k})
LOWBOW=dict(hL=(27,53,-2),eL=(.3,-.9,.1),wpn=('L',(.10,1,.02),(1,-.1,0),0,0))
WAIT=[o(**LOWBOW,hR=(9,70,14),gR='fist',aR=(.3,.9,.1),eR=(-.6,-.9,.3),hyaw=-36,hpitch=-8,eyes='down',extra=(inhand('R',(.22,-.97,.05),16+x),),wind=(-2,0,0)) for x in(0,3)]+[o(**LOWBOW,hR=(6,82,11),gR='fist',aR=(.3,.9,.1),eR=(-.8,-.7,.3),hyaw=-36,eyes='half',extra=(inhand('R',(.95,.1,.05),30),),wind=(-3,0,0)),ready(0)]
def run(fR,fL,pR,pL,pe,w,tw,bx): return dict(yaw=34,hyaw=4,lean=13,twist=tw,pel=(0,pe,0),fR=fR,fL=fL,pR=pR,pL=pL,hL=(12+bx,48,-8),eL=(-.7,-.7,-.3),hR=(-2-bx*1.2,50+abs(bx)*.4,13),eR=(-1,.1,.3),wpn=('L',(.97,.20+bx*.012,.05),(.2,-.97,0),0,0),wind=(-15,3+w,0),eyes='open',brow='flat',mouth='shut',ph=1+pe*.9+w)
RUN=[run(*a) for a in(((21,9,5),(-20,14,-4),18,-52,44.5,0,3,-4),((8,6.2,5),(-18,23,-4),0,-78,42.5,2,1,-1),((-9,6.5,5),(9,23,-4),-14,-18,46.5,3,-2,4),((-20,14,5),(21,9,-4),-52,18,44.5,0,-4,5),((-18,23,5),(8,6.2,-4),-78,0,42.5,2,-1,1),((9,23,5),(-9,6.5,-4),-18,-14,46.5,3,2,-3))]
DASH=[dict(yaw=28,hyaw=4,lean=34,pel=(-4,37,0),fR=(-34,13,5),fL=(18,7,-5),pR=-60,pL=8,hL=(20,46,-10),eL=(-.4,-.9,-.3),hR=(-13,52,14),eR=(-1,.4,.3),wpn=('L',(.98,-.12,0),(-.12,-.98,0),0,0),wind=(-20,4,0),brow='flat',eyes='open',mouth='shut'),
 dict(yaw=28,hyaw=4,lean=26,pel=(-6,38,0),fR=(-30,8,5),fL=(20,6.2,-5),pR=-44,pL=0,hL=(18,50,-10),eL=(-.4,-.9,-.3),hR=(-12,54,14),eR=(-1,.4,.3),wpn=('L',(.98,-.04,0),(-.04,-.98,0),0,0),wind=(-20,8,0),brow='flat',eyes='open',mouth='shut')]
JUMP=[o(yaw=50,hyaw=-10,pel=(-3,31,0),lean=24,fR=(-12,6.2,5),fL=(9,6.2,-4),hL=(20,42,-4),eL=(.3,-.9,-.3),hR=(-10,44,13),wpn=('L',(.75,.66,0),(.66,-.75,0),0,0),wind=(-3,2,0)),
 o(yaw=50,hyaw=-10,pel=(-1,60,0),lean=4,fR=(-9,22,5),fL=(4,33,-4),pR=-70,pL=-30,hL=(24,77,-5),eL=(.4,-.8,-.3),hR=(-13,64,12),wpn=('L',(.45,.89,0),(.89,-.45,0),0,0),wind=(-3,-12,0),hpitch=8),
 o(yaw=50,hyaw=-10,pel=(0,68,0),lean=6,fR=(-13,45,5),fL=(10,42,-4),pR=-60,pL=-14,hL=(27,86,-5),eL=(.4,-.8,-.3),hR=(-10,84,12),wpn=('L',(.2,.98,0),(.98,-.2,0),0,0),wind=(-6,4,0)),
 o(yaw=50,hyaw=-10,pel=(-1,60,0),lean=2,fR=(-7,25,5),fL=(7,20,-4),pR=-30,pL=-10,hL=(26,82,-5),eL=(.4,-.8,-.3),hR=(-16,84,10),gR='open',aR=(-.7,.6,.1),wpn=('L',(.12,.99,0),(.99,-.12,0),0,0),wind=(-2,18,0),flare=1.3),
 o(yaw=50,hyaw=-10,pel=(-4,29,0),lean=22,fR=(-16,6.2,6),fL=(9,6.2,-5),hL=(22,44,-6),eL=(.3,-.9,-.3),hR=(-14,40,14),gR='open',aR=(-.6,-.5,.2),wpn=('L',(.55,.83,0),(.83,-.55,0),0,0),wind=(-2,13,0),flare=1.3)]
KN=dict(pel=(-3,25,0),fR=(-23,7,4),kR=(.8,-1,.2),pR=-62,fL=(16,6.2,-2),kL=(.3,1,.2))
TAKE=dict(hR=(-16,60,14),gR='fist',eR=(-1,.3,-.2))
ONE=[o(hL=(35,68,3),eL=(.3,-1,-.1),hR=(14,72,12),eR=(-.8,-.5,.4),wpn=('L',(-.04,1,0),(1,.0,0),'R',1)),aim(0,wind=(-2,0,0)),loosed(0,fly=16,wind=(-13,4,0)),loosed(0,tip=16,back=(-22,74,9),wind=(-8,2,0)),
 o(hL=(33,62,3),eL=(.3,-1,-.1),**TAKE,wpn=('L',(.05,1,0),(1,-.05,0),0,0),wind=(-4,0,0))]
S2=(6,50,0)
KNEEL=[o(**KN,lean=6,hL=(29,48,3),eL=(.3,-1,-.1),hR=(9,51,12),eR=(-.8,-.5,.4),wpn=('L',(-.10,1,0),(1,.1,0),'R',1),wind=(-3,9,0)),aim(3,S2,**KN,wind=(-2,1,0)),loosed(3,S2,fly=16,back=(-22,57,9),**KN,wind=(-13,5,0)),loosed(3,S2,tip=16,back=(-25,53,9),**KN,wind=(-8,2,0)),
 o(pel=(-2,38,0),lean=10,hL=(30,58,3),eL=(.3,-1,-.1),**dict(TAKE,hR=(-14,52,14)),wpn=('L',(.05,1,0),(1,-.05,0),0,0),wind=(-4,3,0))]
CLOSE=[o(yaw=70,hyaw=-36,pel=(-2,45,0),lean=4,hL=(22,66,-6),eL=(.4,-.9,0),hR=(-14,63,15),gR='fist',eR=(-1,.2,-.2),extra=(inhand('R',(.5,.86,.1),34),),wpn=('L',(.3,.95,0),(.95,-.3,0),0,0),brow='angry'),
 o(yaw=-58,hyaw=26,pel=(6,42,0),lean=12,fR=(20,6.2,2),fL=(-14,7,-2),pL=-24,tR=30,tL=0,hR=(43,66,-2),eR=(.2,-.9,.4),hL=(-18,58,-12),eL=(-.8,-.6,0),extra=(inhand('R',(1,.02,0),14),),wpn=('L',(-.5,.86,0),(-.86,-.5,0),0,0),brow='angry',wind=(-13,5,3)),
 o(yaw=78,hyaw=-44,pel=(-4,43,0),lean=-6,hL=(26,66,3),eL=(.3,-1,-.1),hR=(4,70,13),eR=(-.8,-.4,.4),wpn=('L',(-.04,1,0),(1,0,0),'R',1),brow='angry',wind=(9,5,0)),
 aim(4,(4,69,0),pel=(-5,44,0),fL=(11,6.2,-1),lean=-4,wind=(3,2,0)),loosed(4,(4,69,0),fly=14,back=(-26,74,9),pel=(-6,44,0),lean=-6,wind=(-15,6,0)),
 o(hL=(32,60,3),eL=(.3,-1,-.1),**TAKE,wpn=('L',(.05,1,0),(1,-.05,0),0,0),wind=(-4,0,0))]
AP=dict(pel=(-3,70,0),lean=16,fR=(-23,58,5),fL=(3,50,-4),pR=-78,pL=-40,hpitch=-14); S3=(12,92,0)
AIR=[aim(-46,S3,**AP,wind=(-4,-3,0),r=27),loosed(-46,S3,fly=6,back=(-16,104,9),**AP,wind=(-5,17,0),r=27,tip=6),loosed(-46,S3,back=(-19,101,9),**{**AP,'fR':(-26,62,5),'pel':(-3,71,0)},wind=(-3,20,0),r=27,tip=12)]
VERSE=[o(**LOWBOW,yaw=70,hyaw=-30,hR=(8,86,13),gR='fist',aR=(0,1,0),eR=(-.8,-.7,.4),extra=(inhand('R',(.25,.97,0),18),),hpitch=-16,eyes='shut',brow='sad',wind=(-3,1,0)),
 aim(56,(7,72,0),lean=-4,hpitch=14,hR=(12,86,11),wind=(-3,2,0),brow='flat'),aim(56,(7,72,0),lean=-6,hpitch=16,wind=(-6,6,0),flare=1.15),loosed(56,(7,72,0),fly=8,back=(-22,70,10),lean=-6,hpitch=16,wind=(-10,12,0),flare=1.25),
 o(hL=(32,64,2),eL=(.3,-1,-.1),hR=(3,63,13),gR='flat',aR=(.8,.4,-.2),eR=(-1,-.4,.2),wpn=('L',(.08,1,0),(1,-.08,0),0,0),hpitch=-12,eyes='shut',brow='sad',wind=(-7,5,0))]
READL=dict(yaw=72,hyaw=-24,**LOWBOW)
LETTER=[o(**READL,hR=(5,66,12),gR='flat',aR=(.8,.3,-.4),eR=(-1,-.5,.3),eyes='down',hpitch=-12,wind=(-2,0,0)),
 o(**READL,hR=(9,71,15),gR='fist',aR=(.2,1,.1),eR=(-.8,-.8,.3),extra=(sheet_('R',ry(-20)),),eyes='down',hpitch=-10,mouth='smile',wind=(-3,1,0)),
 o(**READL,hR=(6,82,13),gR='fist',aR=(.2,1,.1),eR=(-.8,-.8,.3),extra=(sheet_('R',ry(-20),.45),),eyes='shut',hpitch=-8,wind=(-3,1,0)),
 o(**READL,hR=(9,70,14),gR='fist',aR=(.3,.9,.1),eR=(-.6,-.9,.3),extra=(inhand('R',(.22,.97,.05),17,True),),eyes='half',hpitch=-6,wind=(-4,2,0)),
 aim(38,(8,72,0),lean=-2,hpitch=8,hR=(13,80,11),wpn=('L',(-.62,.79,0),(.79,.62,0),'R',2),brow='flat',wind=(-5,3,0)),
 aim(38,(8,72,0),lean=-5,hpitch=12,brow='flat',wind=(-7,5,0),flare=1.1,wpn=('L',(-.62,.79,0),(.79,.62,0),'R',2)),
 loosed(38,(8,72,0),fly=8,letter=1,back=(-24,72,10),lean=-5,hpitch=12,brow='flat',wind=(-17,9,0),flare=1.25),
 loosed(38,(8,71,0),tip=22,back=(-25,64,10),lean=-3,hpitch=14,brow='up',eyes='open',wind=(-12,10,0),flare=1.2),
 o(**LOWBOW,hR=(3,67,12),gR='flat',aR=(.8,.4,-.3),eR=(-1,-.5,.2),hpitch=-10,eyes='shut',brow='sad',mouth='smile',wind=(-5,3,0))]
BREATH=[ready(0,hR=(5,64,13),gR='flat',aR=(.8,.4,-.2),eR=(-1,-.5,.2),wpn=('L',(-.02,1,0),(1,0,0),0,0),eyes='shut',hpitch=5,mouth='o',wind=(-1,0,0)),aim(0,wpn=('L',(0,1,0),(1,.07,0),'R',0),eyes='half',brow='flat',mouth='small',wind=(0,0,0)),loosed(0,tip=4,back=(-15,84,12),aR=(-.2,.95,.2),brow='flat',eyes='open',wind=(-8,3,0))]
PIN=[aim(-24,(9,70,0),lean=6,hpitch=-8,wind=(-2,0,0)),loosed(-24,(9,70,0),fly=10,back=(-17,84,9),lean=6,hpitch=-8,wind=(-9,5,0)),loosed(-24,(9,70,0),tip=10,back=(-20,80,9),lean=6,hpitch=-8,wind=(-6,2,0))]
BREAK=[o(yaw=66,hyaw=-32,pel=(-2,42,5),fR=(-13,6.2,14),fL=(9,8,-2),pL=-14,lean=6,tilt=8,hL=(26,60,0),eL=(.3,-1,0),hR=(3,58,18),wpn=('L',(.1,1,.05),(1,-.1,0),0,0),wind=(-2,3,-11)),
 o(yaw=72,hyaw=-38,pel=(-1,43,16),fR=(-10,6.2,20),fL=(9,9,12),pL=-30,lean=4,tilt=4,hL=(26,62,12),eL=(.3,-1,0),hR=(3,58,28),wpn=('L',(.05,1,.05),(1,-.05,0),0,0),wind=(-3,8,-15),flare=1.2),
 ready(0,wind=(-5,6,-3))]
GUARD=[o(yaw=60,hyaw=-26,pel=(-5,42,0),lean=2,hL=(17,66,2),eL=(.3,-1,0),hR=(14,50,9),eR=(-.7,-.5,.5),wpn=('L',(-.10,1,.0),(1,.10,0),0,0),brow='angry',wind=(-3,1,0)),
 o(yaw=60,hyaw=-26,pel=(-11,41,0),fR=(-22,6.2,3),fL=(4,7,-1),pL=10,lean=-7,hL=(11,65,2),eL=(.3,-1,0),hR=(6,49,9),eR=(-.7,-.5,.5),wpn=('L',(-.20,1,.0),(1,.20,0),0,0),brow='sad',eyes='shut',mouth='grit',wind=(9,4,0))]
CANE=dict(hL=(24,56,-2),eL=(.3,-.9,0),wpn=('L',(-.02,1,0),(1,.02,0),0,0))
ITEM=[o(yaw=66,hyaw=-28,**CANE,hR=(8,66,14),gR='fist',aR=(.1,1,0),eR=(-.8,-.8,.2),extra=(cup('R'),),eyes='down',hpitch=-10,wind=(-2,0,0)),
 o(yaw=66,hyaw=-28,**CANE,hR=(9,78,13),gR='fist',aR=(.1,1,0),eR=(-.8,-.6,.3),extra=(cup('R',70),),eyes='shut',hpitch=6,mouth='none',wind=(-2,0,0)),
 o(yaw=66,hyaw=-28,**CANE,hR=(6,62,13),gR='fist',aR=(.2,.9,0),eR=(-1,-.5,.2),extra=(cup('R'),),eyes='half',mouth='smile',wind=(-3,1,0))]
HIT=[o(yaw=58,hyaw=-10,pel=(-8,43,0),fR=(-17,6.2,4),fL=(6,10,-4),pL=24,lean=-22,hpitch=-12,hL=(18,80,-10),eL=(.4,-.9,-.1),hR=(-22,62,16),gR='open',aR=(-.8,.2,.4),wpn=('L',(-.45,.89,0),(.89,.45,0),0,0),eyes='shut',brow='sad',mouth='grit',wind=(12,4,0)),
 o(yaw=52,hyaw=-4,pel=(-8,37,0),lean=36,hpitch=-10,fR=(-17,6.2,4),fL=(8,6.2,-4),hL=(20,49,-6),eL=(.3,-.9,-.2),hR=(-1,44,14),gR='flat',aR=(.8,-.2,-.3),eR=(-1,0,.3),wpn=('L',(.55,.83,0),(.83,-.55,0),0,0),eyes='shut',brow='sad',mouth='grit',wind=(9,7,0))]
FLOOR=dict(wpn=((-4,3.4,25),(1,.0,.10),(-.1,.25,1),0,0))
DOWN=[o(yaw=58,hyaw=8,roll=44,lean=-12,tR=None,tL=None,pel=(-10,42,0),fR=(14,42,8),fL=(18,53,-6),pR=20,pL=30,hR=(-4,58,24),gR='open',hL=(-24,76,-12),gL='open',eR=(.2,-.6,.8),eL=(-.3,.6,-.6),eyes='wide',brow='up',mouth='open',wind=(12,8,0),wpn=((20,82,-8),(.8,.6,0),(.6,-.8,0),0,0)),
 o(yaw=70,hyaw=8,roll=80,lean=-6,tR=None,tL=None,pel=(-4,9,0),fR=(27,22,8),fL=(32,14,-7),kR=(0,1,.1),kL=(0,1,-.1),pR=60,pL=50,hR=(-18,5,25),hL=(-27,15,-18),gR='open',gL='open',eR=(0,0,1),eL=(0,.5,-1),eyes='shut',brow='sad',mouth='grit',wind=(4,7,0),**FLOOR),
 o(yaw=74,hyaw=8,roll=86,lean=0,tR=None,tL=None,pel=(-4,7,0),fR=(35,6,7),fL=(35,6,-7),kR=(0,1,.2),kL=(0,1,-.2),pR=70,pL=70,hR=(-22,10,9),hL=(-23,12,4),gR='flat',gL='flat',aR=(0,.4,-1),aL=(0,.4,1),eR=(0,.4,1),eL=(0,.6,-1),eyes='shut',brow='none',mouth='shut',wind=(0,-2,0),**FLOOR)]
UP=[o(yaw=50,hyaw=0,lean=36,pel=(-4,24,0),fR=(-22,7,5),kR=(.8,-1,.2),pR=-62,fL=(13,6.2,-4),kL=(.3,1,.2),hR=(2,7,20),gR='flat',aR=(.8,-.4,.2),eR=(-.6,.3,.6),hL=(15,30,-4),gL='flat',aL=(-.3,-.9,0),eyes='half',brow='sad',mouth='grit',wind=(-2,-1,0),wpn=((8,3.4,26),(1,.0,.10),(-.1,.25,1),0,0)),
 o(yaw=60,hyaw=-16,pel=(-2,36,0),lean=16,**{**CANE,'hL':(22,54,0)},hR=(4,40,12),gR='flat',aR=(.6,-.6,0),eR=(-1,0,.3),eyes='half',brow='flat',wind=(-3,0,0)),
 ready(0,hR=(-2,72,12),gR='flat',aR=(.7,.6,-.2),eR=(-1,-.3,.2),wpn=('L',(-.02,1,0),(1,0,0),0,0),eyes='shut')]
def LOW(b): return o(yaw=54,hyaw=-8,pel=(-4,40-b,0),lean=26+b*2,hpitch=-4-b*5,fL=(9,6.2,-4),hL=(22,55-b*.4,0),eL=(.3,-.9,0),wpn=('L',(.04,1,0),(1,-.04,0),0,0),hR=(-3,50-b,12),gR='flat',aR=(.8,-.3,-.3),eR=(-1,-.1,.2),eyes='shut' if b else 'half',brow='sad',mouth='open' if b else 'shut',wind=(-1,0,0))
DIZZY=[o(yaw=62,hyaw=-18,pel=(x,45,0),lean=5,tilt=t_*.5,htilt=t_,hL=(22+x*.6,56,-2),eL=(.3,-.9,0),wpn=('L',(-.04*x,1,0),(1,0,0),0,0),hR=(5+x,87,13),gR='flat',aR=(-.2,.7,-.4),eR=(-1,-.5,.3),eyes='shut' if x<0 else 'half',brow='sad',mouth='wobble',wind=(-x,0,0)) for x,t_ in((-3,-12),(3,12))]
FALLEN=[o(yaw=56,hyaw=-4,pel=(-6,20-b,0),lean=22+b*2,hpitch=-24,fR=(-25,6,6),kR=(1,-.4,.4),pR=-62,fL=(-21,6,-6),kL=(1,-.4,-.2),pL=-62,hL=(18,55-b*.6,0),eL=(.4,-.8,-.2),wpn=('L',(-.03,1,0),(1,0,0),0,0),hR=(5,28-b,14),gR='open',aR=(.6,-.6,.2),eR=(-1,0,.2),eyes='shut',brow='sad',mouth='shut',wind=(-1,-1,0)) for b in(0,1)]
F66=dict(yaw=68,hyaw=-22)
ENTER=[o(yaw=-62,hyaw=-6,pel=(0,47.2,0),fR=(8,6.2,3),fL=(-6,6.2,-3),tR=14,tL=-14,hR=(13,46,2),hL=(-13,46,-4),gL='fist',slung=1,eR=(.6,-.3,-.4),eL=(-.8,-.3,-.5),wind=(-9,2,2)),
 o(yaw=58,hyaw=-14,pel=(0,47,0),fR=(-8,6.2,4),fL=(8,6.2,-3),tL=-20,hR=(9,68,13),gR='open',aR=(.1,1,.1),eR=(-.8,-.8,.3),hL=(11,62,13),gL='fist',eL=(1,-.6,0),slung=1,eyes='down',hpitch=-10,wind=(-7,2,0)),
 o(yaw=70,hyaw=-36,pel=(0,46.6,0),hL=(33,74,2),eL=(.3,-1,-.1),**TAKE,wpn=('L',(-.25,.97,0),(.97,.25,0),0,0),wind=(-9,5,0)),ready(0)]
WIN=[o(**F66,hL=(30,58,2),eL=(.3,-1,-.1),hR=(4,56,14),eR=(-1,-.4,.2),gR='fist',extra=(inhand('R',(.9,-.4,.1),20),),wpn=('L',(.06,1,0),(1,-.06,0),0,0),eyes='shut',mouth='small',hpitch=3,wind=(-4,1,0)),
 o(**F66,hL=(28,56,0),eL=(.3,-1,-.1),hR=(-14,70,15),eR=(-1,.3,-.1),gR='fist',extra=(inhand('R',(-.52,-.82,-.05),6) if 0 else inhand('R',(.35,-.93,-.1),10),),wpn=('L',(.06,1,0),(1,-.06,0),0,0),eyes='half',hpitch=-4,wind=(-3,1,0)),
 o(yaw=60,hyaw=-12,hL=(17,64,5),eL=(.6,-.8,0),hR=(15,54,11),eR=(-.8,-.6,.3),gR='fist',wpn=('L',(-.05,1,0),(1,.05,0),0,0),lean=10,hpitch=-18,eyes='shut',brow='flat',mouth='shut',wind=(-3,2,0)),
 o(yaw=72,hyaw=-30,hL=(26,56,-2),eL=(.3,-.9,0),wpn=('L',(-.02,1,0),(1,.02,0),0,0),hR=(-10,47,-9),gR='fist',eR=(-.9,.1,-.3),eyes='half',mouth='smile',wind=(-6,2,0))]
def t(**k): return {**STAND,**k}
def idle(y,sl=1): return [turn(p,y) for p in (t(slung=sl),t(slung=sl,pel=(0,46.7,0),hR=(-3,45.5,11),hL=(3,44.5,11)),t(slung=sl,pel=(0,46.7,0),hR=(-3,45.5,11),hL=(3,44.5,11),eyes='shut'))]
Z_=[12.5,7,0,-9,-8,2]; Y_=[7,6.2,6.2,8.4,14,12.5]; P_=[18,0,0,-26,-48,-14]
def walk(yaw,sl=1):
    F=[]
    for i in range(6):
        l=(i+3)%6; s=math.cos(math.pi*i/3); F.append(turn(t(slung=sl,lean=3,twist=-3*s,fR=(-4.4,Y_[i],Z_[i]),fL=(4.4,Y_[l],Z_[l]),tR=8,tL=-8,pR=P_[i],pL=P_[l],pel=(0,[46,45.2,47][i%3],0),hR=(-14.5,46+abs(s),1-5*s),eR=(-.5,-.1,-1),hL=(14.5,46+abs(s),1+5*s),gL='fist',aL=None,eL=(.5,-.1,-1),wind=(1.2*s,0,-4-1.2*abs(s)),ph=1+i*1.05),yaw))
    return F
DWN=dict(hL=(12,46,4),gL='fist',aL=None,eL=(.6,-.1,-1))
SITB=dict(pel=(0,21,-6),lean=2,fR=(-7,6.2,15),fL=(7,6.2,15),tR=16,tL=-16,kR=(-.35,1,.4),kL=(.35,1,.4),wind=(0,0,-1))
G2=dict(yaw=54,hyaw=-6,pel=(-4,47,0),fR=(-9,6.2,4),fL=(4,6.2,-3),tR=14,tL=-14,slung=0)
TOWN=[('Stand down',idle(90),'40 40 6'),('Stand, half turned',idle(42),'40 40 6'),('Stand side',idle(4),'40 40 6'),('Stand, half away',idle(-45)[:2],'40 40'),('Stand up',idle(-90)[:2],'40 40'),
 ('Walk down',walk(90),'8 8 8 8 8 8'),('Walk, half turned',walk(42),'8 8 8 8 8 8'),('Walk side',walk(4),'8 8 8 8 8 8'),('Walk, half away',walk(-45),'8 8 8 8 8 8'),('Walk up',walk(-90),'8 8 8 8 8 8'),
 ('Talk',[t(**DWN,hR=(-13,58,16),gR='flat',aR=(-.2,.1,1),eR=(-1,-.5,-.3),mouth='open',eyes='open'),t(**DWN,hR=(-12,60,15),gR='two',aR=(.1,1,.2),eR=(-1,-.6,-.2),mouth='small',eyes='half'),t(**DWN,hR=(-2,62,12),gR='flat',aR=(.9,.3,-.1),eR=(-1,-.4,-.1),mouth='open',eyes='shut',hpitch=-4),t(mouth='shut',eyes='open',htilt=4)],'12 12 14 20'),
 ('Surprise',[t(**DWN,hR=(0,62,13),gR='open',aR=(.7,.6,.1),eR=(-1,-.4,-.1),lean=-3,pel=(0,47.2,-1),eyes='wide',brow='up',mouth='o',wind=(0,2,-2)),t(**DWN,hR=(0,61,13),gR='flat',aR=(.8,.5,.0),eR=(-1,-.4,-.1),eyes='wide',brow='up',mouth='small')],'10 44'),
 ('Laugh',[t(**DWN,hR=(1,80,12),gR='fist',aR=(.5,.8,0),eR=(-1,-.5,0),hyaw=12,hpitch=-6,eyes='happy',brow='up',mouth='none'),t(**DWN,hR=(1,79,12.5),gR='fist',aR=(.5,.8,0),eR=(-1,-.5,0),hyaw=14,hpitch=-9,lean=5,pel=(0,46.6,0),eyes='happy',brow='up',mouth='none'),t(eyes='half',brow='up',mouth='smile',hyaw=6)],'9 9 24'),
 ('Sad',[t(**DWN,hR=(-3,62,15),gR='flat',aR=(.6,.2,.8),eR=(-1,-.5,-.2),hpitch=-18,eyes='down',brow='sad',mouth='frown'),t(**DWN,hR=(-3,61,15),gR='fist',eR=(-1,-.5,-.2),hpitch=-20,lean=3,eyes='shut',brow='sad',mouth='frown')],'50 44'),
 ('Angry',[t(**DWN,hR=(-15,46,5),gR='fist',eR=(-.8,-.1,-1),eyes='open',brow='angry',mouth='frown',hpitch=-4),t(**DWN,hR=(-13,56,14),gR='fist',aR=(.2,.9,.3),eR=(-1,-.3,-.4),eyes='open',brow='angry',mouth='grit',hpitch=-5,lean=4),t(**DWN,hR=(-9,64,22),gR='point',aR=(.1,.1,1),eR=(-1,-.4,-.3),eyes='open',brow='angry',mouth='open',hpitch=-3,lean=5)],'30 8 20'),
 ('Think',[t(hR=(1,77,13),gR='fist',aR=(.3,.9,-.1),eR=(-.9,-.8,.1),hL=(-7,57,12),gL='fist',aL=None,eL=(1,-.5,.1),hyaw=8,htilt=4,eyes='down',mouth='shut'),t(hR=(1,76.4,13),gR='fist',aR=(.3,.9,-.1),eR=(-.9,-.8,.1),hL=(-7,56.4,12),gL='fist',aL=None,eL=(1,-.5,.1),hyaw=4,htilt=4,eyes='up',mouth='small')],'60 40'),
 ('Nod',[t(),t(hpitch=-13,lean=3,eyes='shut'),t(eyes='open')],'8 14 16'),
 ('Sit',[t(**SITB,hR=(-9,31,12),gR='flat',aR=(.3,-.4,.8),eR=(-1,.1,-.4),hL=(9,31,12),gL='flat',aL=(-.3,-.4,.8),eL=(1,.1,-.4)),t(**{**SITB,'pel':(0,20.6,-6)},hR=(-9,30.6,12),gR='flat',aR=(.3,-.4,.8),eR=(-1,.1,-.4),hL=(9,30.6,12),gL='flat',aL=(-.3,-.4,.8),eL=(1,.1,-.4),eyes='shut')],'70 8'),
 ('Sleep',[t(**{**SITB,'lean':6+b},hR=(6,39-b*.5,10),gR='fist',eR=(-1,-.4,.2),hL=(-6,40-b*.5,12),gL='fist',aL=None,eL=(1,-.4,.2),hpitch=-22-b*3,eyes='sleep',brow='none') for b in(0,1)],'60 60'),
 ('Reads a letter',[t(**DWN,hR=(1,65,12),gR='flat',aR=(.8,.2,-.4),eR=(-1,-.5,0),eyes='down',hpitch=-10),t(hR=(-6,62,18),gR='fist',aR=(.4,.8,.3),eR=(-1,-.5,-.2),hL=(6,62,18),gL='fist',aL=(-.4,.8,.3),eL=(1,-.5,-.2),extra=(sheet_('R',ry(0),1,(5,3.4,-2)),),eyes='down',hpitch=-12,mouth='smile'),t(hR=(-6,61,18),gR='fist',aR=(.4,.8,.3),eR=(-1,-.5,-.2),hL=(6,61,18),gL='fist',aL=(-.4,.8,.3),eL=(1,-.5,-.2),extra=(sheet_('R',ry(0),1,(5,3.4,-2)),),eyes='shut',hpitch=-14,brow='sad'),t(**DWN,hR=(1,66,12),gR='flat',aR=(.8,.4,-.2),eR=(-1,-.5,0),eyes='shut',hpitch=-6,mouth='smile')],'16 70 30 40'),
 ('Says good morning to the bow',[t(**G2,hL=(18,63,4),gL='fist',aL=None,eL=(.6,-.8,0),hR=(16,52,11),gR='fist',eR=(-.8,-.6,.3),wpn=('L',(-.02,1,0),(1,.02,0),0,0),eyes='half',mouth='smile'),t(**G2,hL=(18,62,4),gL='fist',aL=None,eL=(.6,-.8,0),hR=(16,51,11),gR='fist',eR=(-.8,-.6,.3),wpn=('L',(-.05,1,0),(1,.05,0),0,0),lean=12,hpitch=-14,eyes='shut',mouth='small'),t(**G2,hL=(18,63,4),gL='fist',aL=None,eL=(.6,-.8,0),hR=(16,52,11),gR='fist',eR=(-.8,-.6,.3),wpn=('L',(-.02,1,0),(1,.02,0),0,0),htilt=5,eyes='open',brow='up',mouth='small')],'20 26 40'),
 ('No bow, stand down',idle(90,0),'40 40 6'),('No bow, stand side',idle(4,0)[:2],'40 40'),('No bow, stand up',idle(-90,0)[:2],'40 40'),('No bow, walk down',walk(90,0),'8 8 8 8 8 8'),('No bow, walk side',walk(4,0),'8 8 8 8 8 8'),('No bow, walk up',walk(-90,0),'8 8 8 8 8 8')]
BATTLE=[('Entrance',ENTER,'30 26 8 8'),('Ready',[ready(0),ready(.5),ready(1),ready(.5)],'16 16 16 16'),('Waiting, smooths an arrow',WAIT,'16 16 30 8'),('Run',RUN,'5 5 5 5 5 5'),('Dash',DASH,'5 5'),('Jump and land',JUMP,'4 6 6 6 8*'),('Attack 1, one arrow',ONE,'4 12 3 16 5*'),('Attack 2, on one knee',KNEEL,'5 12 3 18 6*'),('Attack 3, close quarters',CLOSE,'6 12 5 8 18 6*'),('Air attack, from above',AIR,'10 3 16*'),
 ('Flourish, forgive the arrow',VERSE,'26 8 16 4 24*'),('Letters to Elodie',LETTER,'20 34 12 16 8 24 4 36 30'),('One Breath, hold a foe',BREATH,'20 18 24*'),('Pin',PIN,'10 3 18'),('Line Break, one step aside',BREAK,'5 8 5*'),('Guard, and struck',GUARD,'held 10'),('Use an item',ITEM,'12 22 20'),('Hit, high and low',HIT,'28 28'),('Knocked down',DOWN,'10 6 held'),('Getting up',UP,'16 12 16'),('Low health',[LOW(0),LOW(1.4)],'28 28'),('Dizzy',DIZZY,'18 18'),('Fallen',FALLEN,'30 30'),('Victory',WIN,'24 20 34 40')]
if __name__=='__main__':
    import sys,out
    if sys.argv[1]=='make':
        n=len(BATTLE); out.make(shot,BATTLE+TOWN,'scratch/w/s3/out/torquil',[('Torquil, in battle',range(n)),('Torquil, in town',range(n,n+len(TOWN)))],(140,34,42)); sys.exit()
    out.preview(shot,(BATTLE+TOWN)[int(sys.argv[1]):int(sys.argv[2])],int(sys.argv[3]),int(sys.argv[4]),tuple(int(v) for v in sys.argv[5].split(',')) if len(sys.argv)>5 else (16,10,186,164))
