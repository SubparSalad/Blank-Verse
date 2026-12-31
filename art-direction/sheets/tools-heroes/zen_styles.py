"""Zenobia, styles 2 and 3. Style 2, The Lecture: she reads, he stands where he is put. Style 3, Duet: she lets go and he flies; she conducts with a pencil."""
from zen_acts import *
S=lambda g,d=(-.02,1,0),b=47,f=(-.2,0,1): dict(wpn=(g,d,f,b))
# ---------- style 2: the lecture ----------
def l(**k): return z(**{**dict(yaw=50,hyaw=4,pel=(-3,33,0),fR=(-10,6,5),fL=(9,6,-4),lean=2,twist=0,hR=(1,46,18),gR='flat',aR=(.7,.3,.4),eR=(-1,-.5,.2),hL=(21,48,0),gL='fist',aL=None,eL=(.3,-1,-.2),**S('L'),extra=(book('R'),),brow='flat',wind=(-3,0,0)),**k})
def rdy2(b=0,**k): return l(**{**dict(pel=(-3,33-b*.5,0),hR=(1,46-b*.7,18),wind=(-3-b*1.0,b*.6,0),ph=1+b,eyes='open'),**k})
NOB=dict(extra=()); IN=lambda x=17,y=0:dict(wpn=((x,47+y,-5),(-.02,1,0),(-.2,0,1),47))
ENTER2=[l(lean=5,hpitch=-15,eyes='down',fR=(-12,8,5),pR=-22,fL=(11,7,-4),pL=12,pel=(-2,33,0),mouth='open',wind=(-5,1,0)),
 l(lean=4,hpitch=-14,eyes='down',**IN(18),hL=(14,64,-2),gL='point',aL=(0,1,.05),eL=(.9,-.5,0),mouth='small',wind=(-2,1,0)),
 l(lean=0,hpitch=2,**IN(18),hR=(4,46,17),gR='flat',aR=(.2,.3,1),hL=(12,46,13),gL='flat',aL=(-.4,.2,-.8),eL=(1,-.2,.2),extra=(book('R',shut=True),),mouth='shut',brow='angry',wind=(1,2,0)),rdy2(0)]
WAIT2=[l(lean=4,hpitch=-14,eyes='down',**IN(),hL=(7,50,16),gL='two',aL=(-.5,.4,.4),eL=(1,-.5,0),mouth='small',wind=(-2,0,0)),
 l(lean=4,hpitch=-13,eyes='down',**IN(),hL=(5,46,18),gL='flat',aL=(-.8,.2,.3),eL=(1,-.5,0),mouth='shut',wind=(-2,1,0)),
 l(lean=8,hpitch=-9,**IN(),hL=(11,38,9),gL='fist',eL=(1,.1,-.3),eyes='glint',brow='up',mouth='shut',wind=(-3,1,0)),
 l(lean=8,hpitch=-9,**IN(),hL=(11,38,9),gL='fist',eL=(1,.1,-.3),eyes='open',brow='angry',mouth='wobble',wind=(-3,1,0))]
def run2(fR,fL,pR,pL,pe,ph,w,tw): return l(yaw=36,hyaw=4,lean=8,twist=tw,pel=(0,pe+1.5,0),fR=fR,fL=fL,pR=pR,pL=pL,hR=(4,46+ph,15),gR='fist',aR=None,eR=(-1,-.1,.3),extra=(book('R',shut=True),),hL=(17,48+ph,-7),wpn=('L',(-.16,.98,0),(-.2,.1,1),36),wind=(-13,4+w,0),mouth='shut',brow='flat',ph=1+pe*2.1+w)
RUN2=[run2(*a) for a in(((14,8,5),(-15,13,-4),18,-50,31,0,0,4),((5,6,5),(-14,18,-4),0,-70,29.5,-1,2,0),((-7,6.4,5),(5,15,-4),-14,-22,32,1,3,-4),((-15,13,5),(14,8,-4),-50,18,31,0,0,-6),((-14,18,5),(5,6,-4),-70,0,29.5,-1,2,-2),((5,15,5),(-7,6.4,-4),-22,-14,32,1,3,2))]
BK=dict(hR=(-9,48,16),gR='fist',aR=None,eR=(-1,.1,.2),extra=(book('R',shut=True),))
KICK=[l(**BK,pel=(-3,32,0),fR=(-19,14,6),pR=-50,fL=(7,6,-4),lean=6,hyaw=0,hpitch=-6,brow='angry',mouth='shut',wind=(-3,1,0)),
 l(**BK,pel=(-1,33,0),fR=(17,12,6),pR=10,fL=(5,6,-4),lean=-4,hL=(20,50,-1),wpn=('L',(-.40,.92,0),(-.2,0,1),48),brow='angry',mouth='grit',wind=(-9,4,0)),
 l(**BK,pel=(-1,34,0),fR=(22,27,6),pR=34,fL=(3,6,-4),lean=-12,hL=(20,54,-1),wpn=('L',(-.90,-.42,0),(.4,-.9,1),50),brow='angry',mouth='shout',wind=(-13,9,0),flare=1.15),
 l(**BK,pel=(-1,34,0),fR=(21,24,6),pR=30,fL=(3,6,-4),lean=-11,hL=(20,54,-1),wpn=('L',(-.86,-.50,0),(.4,-.9,1),50),brow='angry',mouth='shout',wind=(-9,11,0),flare=1.15),
 l(**BK,pel=(0,31,0),fR=(-9,7,6),fL=(9,6,-4),lean=6,hL=(21,50,-1),wpn=('L',(-.45,.89,0),(-.2,0,1),46),wind=(-5,5,0))]
ST=dict(wpn=((-15,47,-7),(-.04,1,0),(-.2,0,1),47))
SNAP=[l(**ST,lean=4,twist=8,hR=(3,52,18),gR='flat',aR=(.3,.5,.6),hL=(13,52,8),gL='flat',aL=(.2,.5,-.4),eL=(1,-.4,0),brow='flat',mouth='small',wind=(-3,1,0)),
 l(**ST,pel=(2,31,0),lean=10,fR=(-16,8,6),pR=-24,fL=(16,8,-4),pL=12,hR=(8,60,20),gR='flat',aR=(.2,.7,.8),eR=(-.6,-.8,.4),hL=(18,62,-6),gL='flat',aL=(.2,.7,-.8),eL=(.4,-.8,-.5),brow='angry',mouth='open',wind=(-13,6,0)),
 l(**ST,pel=(5,29,0),lean=16,fR=(-17,8,6),pR=-28,fL=(19,6,-5),hR=(25,50,6),gR='flat',aR=(.9,.2,-.3),eR=(-.3,-1,.5),hL=(25,50,-1),gL='flat',aL=(.9,.2,.3),eL=(.3,-1,-.3),extra=(book('R',shut=True),loose([(40,64,2),(46,52,6),(44,38,-3),(36,72,-4),(54,60,0)],3)),brow='angry',mouth='shout',wind=(-15,11,0)),
 l(**ST,pel=(5,28.5,0),lean=17,fR=(-17,8,6),pR=-28,fL=(19,6,-5),hR=(25,49,6),gR='flat',aR=(.9,.2,-.3),eR=(-.3,-1,.5),hL=(25,49,-1),gL='flat',aL=(.9,.2,.3),eL=(.3,-1,-.3),extra=(book('R',shut=True),loose([(48,68,2),(58,53,6),(54,32,-3),(41,80,-4),(66,63,0)],3)),brow='angry',mouth='shut',wind=(-9,12,0)),
 l(**ST,pel=(0,32,0),lean=7,hR=(6,46,18),extra=(book('R',shut=True),),hL=(8,48,-9),gL='open',aL=(-.6,.6,-.1),eL=(.7,-.4,-.6),wind=(-5,5,0))]
HOOK=[l(**NOB,yaw=20,**two((-6,62,8),(-.72,.69,0),14,back=36),pel=(-4,33,0),fL=(9,10,-5),pL=12,lean=-6,brow='angry',mouth='grit',wind=(-5,1,0),eR=(-.6,.4,.8),eL=(.6,.3,.7)),
 l(**NOB,yaw=-46,hyaw=34,**two((10,36,-13),(.66,-.75,-.1),14,back=38,lead='L'),pel=(1,27,0),fR=(12,6,2),fL=(-12,7,-3),pL=-18,lean=22,brow='angry',mouth='grit',wind=(9,8,-2),flare=1.3,eR=(.4,.2,-1),eL=(.2,.2,-1)),
 l(**NOB,yaw=56,hyaw=-4,**two((21,31,10),(.94,-.33,.05),15,back=40),pel=(5,23,0),fR=(-19,8,6),pR=-34,fL=(17,6,-5),lean=30,brow='angry',mouth='shout',wind=(-15,13,0),flare=1.3,**S30),
 l(**NOB,yaw=46,hyaw=4,**two((-6,36,14),(.97,-.18,.05),15,back=40),pel=(-9,27,0),fR=(-19,6,6),fL=(9,9,-5),pL=20,lean=-14,brow='angry',mouth='grit',wind=(7,7,0),**S30),
 l(**NOB,hR=(4,46,15),gR='fist',aR=None,hL=(16,50,2),wpn=('L',(.25,.96,0),(-.2,0,1),44),lean=5,wind=(-4,3,0))]
AIR2=[l(**NOB,**two((8,86,4),(.0,1,0),13,back=52),pel=(-3,58,0),fR=(-8,40,6),fL=(6,42,-5),pR=-45,pL=-20,lean=-2,hpitch=-4,brow='up',mouth='o',wind=(-3,-8,0),eR=(-.8,.2,.6),eL=(.8,.1,.4)),
 l(**NOB,**two((12,66,4),(.02,1,0),13,back=62),pel=(-2,47,0),fR=(-7,37,6),fL=(8,36,-5),pR=-50,pL=-30,kR=(.6,.9,.5),kL=(.7,.9,-.3),lean=14,hpitch=-10,brow='angry',mouth='shout',wind=(-3,11,0),flare=1.1,eR=(-.8,-.2,.6),eL=(.8,-.3,.2)),
 l(**NOB,**two((12,62,4),(.03,1,0),13,back=62),pel=(-2,42,0),fR=(-9,34,6),fL=(8,32,-5),pR=-60,pL=-30,kR=(.6,.9,.5),kL=(.7,.9,-.3),lean=16,hpitch=-12,brow='angry',mouth='shout',wind=(-3,13,0),flare=1.15,eR=(-.8,-.2,.6),eL=(.8,-.3,.2))]
GUARD2=[l(pel=(-6,30.5,0),fR=(-14,6,6),fL=(7,6,-4),lean=-2,hR=(12,57,13),gR='flat',aR=(-.2,1,.1),eR=(-.4,-1,.4),extra=(book('R',up=(.9,.3,.2)),),hL=(18,46,-3),eyes='shut',mouth='shut',wind=(-3,1,0)),
 l(pel=(-10,29,0),fR=(-20,6,6),fL=(4,7,-4),pL=12,lean=-12,hR=(7,57,13),gR='flat',aR=(-.3,1,.1),eR=(-.4,-1,.4),extra=(book('R',up=(.8,.5,.2)),loose([(18,72,3),(25,60,6)],4)),hL=(14,45,-3),wpn=('L',(-.2,.98,0),(-.2,0,1),45),eyes='shut',brow='up',mouth='grit',wind=(9,5,0))]
def wall(n,h,x=56,seed=2):
    def f(S_,j):
        r=np.random.default_rng(seed); S_.layer='fx'
        for k in range(n): t_=k/max(n-1,1); S_.plate(A(x+math.sin(k*2.4)*11,8+h*t_,math.cos(k*2.4)*8),ry(-20+35*math.sin(k*2.1))@rz(r.uniform(-22,22))@rx(r.uniform(-22,22)),[(-3.6,-4.8),(3.6,-4.8),(3.6,4.8),(-3.6,4.8)],.15,.2,PAPER)
        S_.layer='body'
    return f
NOTES=[l(hR=(-15,62,15),gR='flat',aR=(-.4,.8,.2),eR=(-1,-.6,.2),lean=-2,hpitch=8,mouth='open',brow='up',wind=(-3,2,0)),
 l(hR=(-15,62,15),gR='flat',aR=(-.4,.8,.2),eR=(-1,-.6,.2),lean=-3,hpitch=9,hL=(19,57,0),wpn=('L',(-.08,1,0),(-.2,0,1),46),extra=(book('R'),whirl(6,13,.4,34,(-24,84,8))),mouth='shout',brow='up',wind=(-3,7,0),flare=1.15),
 l(hR=(-8,58,16),gR='flat',aR=(-.4,.7,.3),eR=(-1,-.5,.1),pel=(1,30,0),lean=12,fL=(14,6,-4),fR=(-13,7,5),pR=-16,hL=(24,45,0),wpn=('L',(.06,1,0),(-.2,0,1),45),extra=(book('R'),wall(8,30,58)),mouth='shout',brow='angry',wind=(-9,10,0),flare=1.25),
 l(hR=(-8,58,16),gR='flat',aR=(-.4,.7,.3),eR=(-1,-.5,.1),pel=(1,30,0),lean=9,fL=(14,6,-4),fR=(-13,7,5),pR=-16,hL=(24,46,0),wpn=('L',(.04,1,0),(-.2,0,1),45),extra=(book('R'),wall(26,100,58)),mouth='shout',brow='angry',wind=(-5,14,0),flare=1.35),
 l(**IN(20),pel=(-1,31,0),lean=10,hR=(6,46,17),gR='flat',aR=(.2,.3,1),hL=(13,46,12),gL='flat',aL=(-.4,.2,-.8),eL=(1,-.2,.2),extra=(book('R',shut=True),loose([(46,30,6),(60,44,0),(68,22,4),(52,14,-4),(64,8,8),(44,8,2),(74,36,-2),(56,60,3)],9)),mouth='shut',brow='flat',eyes='shut',wind=(-13,7,0),flare=1.2),
 l(pel=(-2,32.5,0),lean=7,hpitch=-9,extra=(book('R',shut=True),),eyes='glint',brow='up',mouth='shut',wind=(-4,3,0))]
F62=dict(yaw=62,hyaw=-2,pel=(0,33.5,0),fR=(-7,6,5),fL=(8,6,-3))
WIN2=[l(**F62,**IN(),lean=5,hL=(7,49,16),gL='two',aL=(-.5,.2,.4),eL=(1,-.5,0),eyes='down',hpitch=-12,mouth='smile',wind=(-2,1,0)),
 l(**F62,**IN(),lean=2,hR=(4,46,18),gR='flat',aR=(.2,.3,1),hL=(11,46,14),gL='flat',aL=(-.4,.2,-.8),eL=(1,-.2,.2),extra=(book('R',shut=True),),eyes='shut',mouth='smile',wind=(-2,1,0)),
 l(**{**F62,'hyaw':-16},lean=4,wpn=((18,46,-4),(.03,1,0),(-.2,0,1),46),hR=(-11,40,13),gR='fist',aR=None,eR=(-1,.1,.2),extra=(book('R',shut=True),),hL=(17,70,-1),gL='flat',aL=(.5,.8,0),eL=(.6,-.8,0),hpitch=8,eyes='happy',brow='up',mouth='grin',wind=(-3,2,0)),
 l(**F62,lean=15,hpitch=-8,wpn=((22,44,-4),(.26,.96,0),(-.2,0,1),44),hR=(-13,42,13),gR='fist',aR=None,eR=(-1,.1,.2),extra=(book('R',shut=True),),hL=(3,45,14),gL='flat',aL=(-.8,.4,0),eL=(1,-.4,0),eyes='shut',brow='up',mouth='smile',wind=(-4,3,0))]
STYLE2=[('Entrance, still reading',ENTER2,'24 20 12 8'),('Ready, the lecture',[rdy2(0),rdy2(.7),rdy2(1.4),rdy2(.7)],'16 16 16 16'),('Waiting, marks your fighting',WAIT2,'12 14 40 26'),('Run',RUN2,'5 5 5 5 5 5'),('Attack 1, kicks the staff up',KICK,'5 5 3 18 6*'),('Attack 2, claps the book',SNAP,'6 9 3 18 6*'),('Attack 3, hooks the ankles',HOOK,'9 4 6 20 7*'),('Air attack, straight down',AIR2,'9 4 18*'),('Guard, and struck',GUARD2,'held 10'),('Flourish, a wall of footnotes',NOTES,'16 14 8 26 14 26*'),('Victory, class dismissed',WIN2,'22 18 26 40')]
# ---------- style 3: duet ----------
BATON=lambda d=(.8,.6,0):pencil('R',d)
def baton(hand,d):
    def f(S_,j):
        c=j.wr[1 if hand=='R' else -1]; a=nrm(A(*d)); S_.layer='item'; S_.cone(c-a*3.0,c+a*9.5,.95,.8,PENC); S_.cone(c+a*9.5,c+a*13,.8,.3,LEAD); S_.layer='body'
    return f
def u(**k):
    q={**dict(yaw=64,hyaw=-24,pel=(-1,34,0),fR=(-8,6,5),fL=(8,6,-3),lean=-1,twist=0,hL=(23,62,0),gL='fist',aL=(.7,.7,0),eL=(.3,-1,-.1),hR=(-16,47,14),gR='open',aR=(-.8,.2,.4),eR=(-.9,-.2,.3),wpn=((-28,52,-8),(-.30,.95,0),(-.2,0,1),44),brow='flat',mouth='smile',wind=(-4,2,0),pen=(.75,.65,0)),**k}; pen,ph_=q.pop('pen'),q.pop('penh','L'); q['extra']=tuple(q.get('extra',()))+((baton(ph_,pen),) if pen else ()); return q
def rdy3(b=0,**k): return u(**{**dict(pel=(-1,34-b*.3,0),wpn=((-28,52+b*2.2,-8),(-.30+b*.05,.95,0),(-.2,0,1),44),wind=(-4-b,2+b*.6,0),ph=1+b),**k})
HP=dict(hL=(9,36,-1),gL='fist',aL=None,eL=(.9,.1,-.6))
ENTER3=[u(penh='R',hR=(6,46,17),gR='fist',aR=(.5,.2,.6),eR=(-.9,-.5,.2),pen=(.5,-.7,.2),hL=(8,42,13),gL='flat',aL=(-.4,.3,.8),eL=(1,-.4,0),extra=(book('L'),),wpn=None,eyes='down',hpitch=-13,mouth='small',wind=(-2,0,0)),
 u(hL=(16,70,2),pen=(.3,.95,0),wpn=((-30,108,-12),(.94,-.34,0),(.4,.9,.6),44),hyaw=-10,eyes='open',brow='up',mouth='smile',wind=(3,2,0)),
 u(hL=(8,72,3),pen=(-.5,.85,0),wpn=((-26,60,-10),(-.92,.38,0),(.4,.9,.6),44),hyaw=20,eyes='happy',brow='up',mouth='grin',wind=(-6,7,0),flare=1.15),rdy3(0)]
WAIT3=[u(wpn=((-16,55,-9),(.16,.98,0),(-.2,0,1),42),hyaw=-24,eyes='open',mouth='shut',wind=(-3,1,0)),
 u(wpn=((-15,58,-9),(.36,.93,0),(-.2,0,1),42),hyaw=36,hpitch=10,hL=(17,54,5),pen=(.6,.7,0),eyes='open',brow='up',mouth='small',hR=(-13,40,11),gR='fist',aR=None,eR=(-1,.1,.2),wind=(-2,1,0)),
 u(wpn=((-18,54,-9),(.02,1,0),(-.2,0,1),42),hyaw=30,hpitch=8,hL=(13,62,6),pen=(.1,1,0),eyes='half',brow='flat',mouth='small',hR=(-13,40,11),gR='fist',aR=None,eR=(-1,.1,.2),wind=(-2,1,0)),
 u(wpn=((-27,46,-8),(-.52,.85,0),(-.2,0,1),44),hyaw=20,hpitch=4,hL=(18,53,4),pen=(.7,.6,0),eyes='happy',brow='up',mouth='grin',wind=(-3,2,0))]
def run3(fR,fL,pR,pL,pe,ph,w,tw): return u(yaw=34,hyaw=4,lean=13,twist=tw,pel=(-4,pe+1.5,0),fR=(fR[0]-4,fR[1],fR[2]),fL=(fL[0]-4,fL[1],fL[2]),pR=pR,pL=pL,hR=(-15,43+ph,13),aR=(-.8,.3,.1),gR='fist',eR=(-1,.3,.2),penh='R',pen=(-.8,.5,0),hL=(14,52+ph,-9),gL='flat',aL=(.9,.1,0),eL=(.2,-1,-.2),wpn=((22,52+ph*1.6,-13),(.99,.10+ph*.02,0),(-.1,.5,1),50),wind=(-15,6+w,0),mouth='grin',brow='flat',ph=1+pe*2.1+w)
RUN3=[run3(*a) for a in(((14,8,5),(-15,13,-4),18,-50,31,0,0,4),((5,6,5),(-14,18,-4),0,-70,29.5,-1,2,0),((-7,6.4,5),(5,15,-4),-14,-22,32,1,3,-4),((-15,13,5),(14,8,-4),-50,18,31,0,0,-6),((-14,18,5),(5,6,-4),-70,0,29.5,-1,2,-2),((5,15,5),(-7,6.4,-4),-22,-14,32,1,3,2))]
CUE=[u(hL=(11,66,6),pen=(-.5,.85,0),eL=(1,-.2,0),wpn=((-32,68,-12),(.68,.73,0),(-.3,.3,1),46),lean=-5,twist=8,brow='flat',mouth='shut',wind=(-2,1,0)),
 u(pel=(3,32,0),hL=(32,58,-3),pen=(1,.05,0),aL=(1,.1,0),eL=(.2,-1,0),hR=(-19,53,14),fR=(-13,8,5),pR=-22,fL=(14,6,-4),wpn=((44,60,-10),(1,.0,0),(-.1,.5,1),48),lean=8,brow='angry',mouth='open',wind=(-15,7,0)),
 u(pel=(3,32,0),hL=(32,57,-3),pen=(1,.0,0),aL=(1,.0,0),eL=(.2,-1,0),hR=(-20,55,14),fR=(-13,8,5),pR=-22,fL=(14,6,-4),wpn=((46,59,-10),(1,-.02,0),(-.1,.5,1),48),lean=7,brow='flat',mouth='smile',wind=(-9,9,0)),
 u(hL=(17,66,1),pen=(.1,1,0),wpn=((2,66,-12),(.50,.86,0),(-.2,.2,1),44),wind=(-5,4,0))]
CHANGE=[u(pen=None,yaw=30,hyaw=10,hL=(-8,58,-13),gL='fist',aL=None,eL=(-.8,.2,-.6),hR=(16,56,13),gR='open',aR=(.8,.4,.3),wpn=('L',(-.90,.42,-.1),(.2,.6,1),42),lean=2,brow='flat',mouth='shut',wind=(-4,1,0)),
 u(pen=None,yaw=-64,hyaw=34,pel=(1,35,0),hL=(-19,55,-4),gL='fist',aL=None,eL=(-.8,-.6,0),hR=(19,54,-6),gR='open',aR=(.9,.3,0),eR=(.7,-.6,0),fR=(6,6,-3),fL=(-6,12,4),pL=-34,wpn=('L',(-.93,.12,-.34),(0,1,.2),42),flare=1.5,mouth='open',wind=(11,10,0)),
 u(pen=None,yaw=20,hyaw=16,pel=(1,34,0),hL=(-2,50,-20),gL='open',aL=(-.4,.4,-.8),eL=(-.4,-.6,-.7),hR=(-13,56,15),gR='fist',aR=None,eR=(-1,0,.3),fR=(-6,10,6),pR=-24,fL=(8,6,-4),wpn=('R',(-.62,.58,.52),(0,.4,1),42),flare=1.45,brow='angry',mouth='open',wind=(-9,10,3)),
 u(pen=None,yaw=62,hyaw=-12,pel=(5,31,0),fR=(-14,9,7),pR=-30,fL=(16,6,-4),lean=8,twist=-24,hR=(24,56,11),gR='fist',aR=None,eR=(.1,-.9,.5),wpn=('R',(.98,.16,.08),(-.1,.2,1),44),hL=(-13,54,-12),gL='open',aL=(-.8,.6,-.2),brow='angry',mouth='shout',flare=1.4,wind=(-15,13,2)),
 u(pen=None,yaw=62,hyaw=-12,pel=(5,31,0),fR=(-14,8.5,7),pR=-27,fL=(16,6,-4),lean=6,twist=-26,hR=(24,58,11),gR='fist',aR=None,eR=(.1,-.9,.5),wpn=('R',(.95,.30,.05),(-.1,.2,1),44),hL=(-14,55,-12),gL='open',aL=(-.8,.7,-.2),brow='flat',mouth='grin',flare=1.3,wind=(-9,14,2)),
 u(pen=None,hR=(12,60,14),gR='open',aR=(.4,.9,0),wpn=((0,64,-6),(-.05,1,0),(-.2,.1,1),42),wind=(-6,7,0),flare=1.15)]
DOWNB=[u(hR=(-12,76,9),gR='two',aR=(-.2,1,0),eR=(-1,.1,.3),hL=(14,78,0),pen=(.1,1,0),aL=(.1,1,0),eL=(.9,0,-.3),wpn=((22,92,-8),(.30,-.95,0),(-.2,0,1),44),lean=-8,hpitch=12,mouth='open',brow='up',wind=(-3,-2,0)),
 u(hR=(-12,77,9),gR='two',aR=(-.1,1,0),eR=(-1,.1,.3),hL=(15,79,0),pen=(.2,1,0),aL=(.1,1,0),eL=(.9,0,-.3),wpn=((52,92,-6),(.05,-1,0),(-.2,0,1),42),lean=-9,hpitch=14,mouth='open',brow='up',wind=(-2,3,0)),
 u(pel=(1,28,0),fR=(-14,7,5),pR=-16,fL=(14,6,-4),hR=(4,33,18),gR='flat',aR=(.5,-.7,.2),eR=(-.6,.3,.8),hL=(26,36,-2),pen=(.7,-.7,0),aL=(.7,-.6,0),eL=(.3,.2,-1),wpn=((58,58,-6),(.03,-1,0),(-.2,0,1),42),lean=26,hpitch=6,mouth='shout',brow='angry',wind=(-9,19,0),flare=1.4),
 u(pel=(1,28.5,0),fR=(-14,7,5),pR=-16,fL=(14,6,-4),hR=(4,34,18),gR='flat',aR=(.5,-.7,.2),eR=(-.6,.3,.8),hL=(26,37,-2),pen=(.7,-.7,0),aL=(.7,-.6,0),eL=(.3,.2,-1),wpn=((58,56,-6),(-.02,-1,0),(-.2,0,1),42),lean=24,hpitch=6,mouth='shut',brow='angry',wind=(-6,14,0),flare=1.3),
 u(wpn=((20,66,-10),(.75,.66,0),(-.2,.4,1),44),lean=4,wind=(-4,6,0))]
AIR3=[u(pen=None,yaw=48,hyaw=-4,pel=(-3,62,0),fR=(-8,41,8),fL=(9,40,-4),pR=-10,pL=6,kR=(.8,.6,.5),kL=(.8,.6,-.3),lean=8,hR=(-18,72,14),gR='open',aR=(-.7,.7,0),hL=(18,74,-8),gL='open',aL=(.7,.7,0),wpn=((0,34,2),(.97,-.24,0),(0,1,0),44),brow='up',mouth='o',wind=(-4,-4,0)),
 u(pen=None,yaw=44,hyaw=0,pel=(-8,60,0),fR=(-16,42,7),fL=(9,29,-2),pR=-34,pL=-34,kR=(.7,.7,.6),kL=(.7,.7,-.4),lean=16,hR=(-26,66,13),gR='open',aR=(-.8,.5,0),hL=(14,66,-10),gL='flat',aL=(.9,.1,0),wpn=((0,29,2),(.82,-.57,0),(.5,.8,.2),44),brow='angry',mouth='shout',wind=(-11,17,0),flare=1.3),
 u(pen=None,yaw=44,hyaw=0,pel=(-8,59,0),fR=(-16,41,7),fL=(9,28,-2),pR=-36,pL=-36,kR=(.7,.7,.6),kL=(.7,.7,-.4),lean=20,hR=(-27,69,13),gR='open',aR=(-.8,.7,0),hL=(14,64,-10),gL='flat',aL=(.9,.0,0),wpn=((0,28,2),(.80,-.60,0),(.5,.8,.2),44),brow='angry',mouth='grin',wind=(-9,20,0),flare=1.4)]
GUARD3=[u(pen=None,pel=(-3,33,0),lean=-3,hL=(21,57,2),gL='open',aL=(.7,.7,.1),hR=(-13,46,13),wpn=((30,48,2),(.10,1,0),(-.9,0,.4),44),eyes='shut',mouth='shut',wind=(-3,1,0)),
 u(pen=None,pel=(-8,31,0),fR=(-17,6,5),fL=(3,7,-3),pL=10,lean=-10,hR=(12,54,10),gR='fist',aR=None,eR=(-.4,-1,.4),hL=(13,44,4),gL='fist',aL=None,eL=(.5,-.8,-.3),wpn=((14,49,7),(-.10,1,0),(-.9,0,.4),44),eyes='shut',brow='up',mouth='grit',wind=(10,5,0))]
DUET=[u(pen=None,pel=(-6,33,0),yaw=40,hyaw=0,lean=20,hpitch=-6,hR=(-14,46,14),gR='fist',aR=None,eR=(-1,.2,.2),hL=(16,46,2),gL='flat',aL=(.8,.4,.3),eL=(.4,-1,0),wpn=((30,48,-4),(.14,.99,0),(-.4,0,1),45),eyes='half',brow='up',mouth='smile',wind=(-3,1,0)),
 u(pen=None,pel=(-4,35,0),yaw=-70,hyaw=-30,lean=0,hR=(14,58,-9),gR='fist',aR=None,eR=(.4,-.9,-.2),hL=(8,43,-9),gL='fist',aL=None,eL=(-.3,-1,-.4),fR=(3,6,-3),fL=(-9,11,4),pL=-34,wpn=((14,50,-8),(.10,1,0),(-.4,0,1),46),eyes='happy',mouth='smile',wind=(10,8,0),flare=1.5),
 u(pen=None,pel=(-2,34.5,0),yaw=70,hyaw=-20,lean=-3,hR=(-20,58,12),gR='open',aR=(-.9,.4,0),eR=(-.8,-.5,.2),hL=(16,56,4),gL='fist',aL=None,eL=(.5,-.9,0),fR=(-8,9,5),pR=-24,fL=(7,6,-3),wpn=('L',(.36,.93,.05),(-.2,0,1),47),eyes='happy',brow='up',mouth='grin',wind=(-11,9,0),flare=1.55),
 u(pen=(.2,1,0),hR=(-13,75,9),aR=(-.2,1,0),eR=(-1,0,.3),hL=(14,78,0),aL=(.3,1,0),eL=(.8,0,-.3),lean=-8,hpitch=14,wpn=((6,104,-10),(.99,.05,0),(0,.3,1),44),extra=(whirl(8,28,.5,46,(2,52,0),4),),mouth='shout',brow='up',wind=(-2,11,0),flare=1.35),
 u(pen=(.0,1,0),hR=(-15,75,9),aR=(-.3,1,0),eR=(-1,0,.3),hL=(17,77,0),aL=(.4,1,0),eL=(.8,0,-.3),lean=-9,hpitch=15,wpn=((8,104,-10),(-.70,.70,0),(0,.3,1),40),extra=(whirl(10,34,1.4,54,(2,56,0),4),),mouth='shout',brow='up',wind=(-2,13,0),flare=1.45),
 u(pel=(3,31,0),pen=(.95,-.25,0),hL=(32,52,-3),aL=(1,-.2,0),eL=(.2,-1,0),hR=(-19,56,13),fR=(-14,8,5),pR=-22,fL=(15,6,-4),lean=10,wpn=((58,58,-6),(.80,-.60,0),(-.1,.5,1),50),extra=(loose([(34,78,0),(48,84,4),(62,74,-3),(28,64,-6),(74,70,2),(40,40,6),(56,34,-4),(76,48,5)],5),),mouth='shout',brow='angry',wind=(-17,12,0),flare=1.3),
 u(pen=(.4,.9,0),hL=(16,56,5),aL=(.3,.9,0),hR=(-18,48,9),gR='fist',aR=None,wpn=('R',(-.24,.97,-.1),(-.2,0,1),44),lean=0,eyes='glint',mouth='grin',extra=(loose([(30,14,4),(44,24,-2),(56,8,3),(-34,10,6)],6),),wind=(-5,4,0))]
WIN3=[u(**{**F62,'yaw':64,'hyaw':-18},pen=(.9,.2,0),hL=(16,46,8),aL=(.8,.2,0),eL=(1,-.5,.1),hR=(-13,40,11),gR='fist',aR=None,wpn=((-22,50,-7),(-.10,1,0),(-.2,0,1),46),eyes='shut',mouth='smile',wind=(-3,1,0)),
 u(**{**F62,'yaw':58,'hyaw':-14},lean=26,hpitch=-6,pen=None,hR=(8,40,14),gR='flat',aR=(.6,.2,-.2),eR=(-1,-.2,.3),hL=(26,54,-6),gL='open',aL=(.8,.3,0),wpn=((-20,46,-8),(.46,.89,0),(-.2,0,1),45),eyes='shut',brow='up',mouth='smile',wind=(-3,2,0)),
 u(**{**F62,'yaw':66,'hyaw':16},lean=-3,hpitch=6,pen=None,hR=(-11,60,10),gR='fist',aR=None,eR=(-1,-.4,.3),hL=(10,38,6),gL='fist',aL=None,eL=(1,.1,-.5),wpn=((-15,47,-2),(.05,1,0),(-.2,0,1),46),eyes='happy',brow='up',mouth='laugh',wind=(-3,2,0)),
 u(**{**F62,'yaw':66,'hyaw':8},lean=-3,hpitch=3,htilt=-9,pen=None,hR=(-13,57,9),gR='fist',aR=None,eR=(-1,-.4,.3),hL=(10,38,6),gL='fist',aL=None,eL=(1,.1,-.5),wpn=((-15,46,-2),(.10,1,0),(-.2,0,1),46),eyes='shut',brow='up',mouth='smile',wind=(-5,2,0))]
STYLE3=[('Entrance, he comes when called',ENTER3,'24 10 14 8'),('Ready, the duet',[rdy3(0),rdy3(.8),rdy3(1.6),rdy3(.8)],'14 14 14 14'),('Waiting, he taps on her head',WAIT3,'14 14 26 22'),('Run',RUN3,'5 5 5 5 5 5'),('Attack 1, her cue',CUE,'5 3 18 4*'),('Attack 2, from hand to hand',CHANGE,'4 4 4 3 16 4*'),('Attack 3, the downbeat',DOWNB,'5 8 3 18 4*'),('Air attack, rides him down',AIR3,'8 4 16*'),('Guard, and struck',GUARD3,'held 10'),('Flourish, one dance',DUET,'20 9 9 10 14 20 24*'),('Victory, both take a bow',WIN3,'16 24 24 40')]
if __name__=='__main__':
    import styles; styles.main('zenobia','Zenobia',shot,{2:('The Lecture',STYLE2),3:('Duet',STYLE3)},(150,92,20),__import__('zen_acts').BATTLE)
