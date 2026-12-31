"""The Tailor's poses. World axes: x to the enemy, y up, z to the viewer. Long lines, straight back, and every cut finished like the end of a seam."""
from cast import *
B=T_.B; Z=(0,0,1)
def shot(p,layers=False,**k): return shoot(tailor,tailor.face,p,layers,**k)
bl=lambda a,z=0:(math.cos(math.radians(a)),math.sin(math.radians(a)),z)
def w2(a,b,fa=1,fb=1,za=0,zb=0): return dict(wpn=(('R',bl(a,za),Z,fa),('L',bl(b,zb),Z,fb)),aR=bl(a,za),aL=bl(b,zb))
def snip(x,y,ang,op,z=7,**k):
    """the two halves joined at the stud and worked with both hands: pivot x,y; op is half the opening"""
    a,b=A(*bl(ang+op)),A(*bl(ang-op)); c=A(x,y,z); return {**dict(hR=tuple(c-a*13+A(0,0,1)),hL=tuple(c-b*13-A(0,0,1)),aR=tuple(a),aL=tuple(b),wpn=(('R',tuple(a),Z,1),('L',tuple(b),Z,-1))),**k}
BASE=dict(tailor.ready); BASE.update(w2(6,92))
def o(**k): return {**BASE,**k}
# ---- things he uses
def ribbon(pts,w=(0,1.7,.6),lay='weapon'):
    """the tape measure through a list of points"""
    def f(S,j):
        S.layer=lay; P=[np.asarray(p(j) if callable(p) else p,float) for p in pts]; T=np.linspace(0,1,len(P)); n=max(6,3*len(P)); Q=[np.array([np.interp(t,T,[p[i] for p in P]) for i in range(3)]) for t in np.linspace(0,1,n)]
        for _ in range(2): Q=[Q[0]]+[(Q[i-1]+2*Q[i]+Q[i+1])/4 for i in range(1,n-1)]+[Q[-1]]
        G=np.zeros((n,2,3))
        for i in range(n): d=nrm(Q[min(n-1,i+1)]-Q[max(0,i-1)]); u=A(*w); u=nrm(u-d*(u@d))*1.8 if np.linalg.norm(u-d*(u@d))>.1 else A(0,0,1.8); G[i,0],G[i,1]=Q[i]-u,Q[i]+u
        S.cloth(G,.45,T_.TAPE,.3); S.box(Q[-1],np.eye(3),(1.2,2.0,1.2),.4,GOLD); S.layer='body'
    return f
hR_,hL_=(lambda j:held(j,1,2)),(lambda j:held(j,-1,2))
def thimble(hand='R',tip=0):
    def f(S,j):
        c=held(j,1 if hand=='R' else -1,1.6)+A(0,2.0,0); u=nrm(A(0,1,0)*math.cos(math.radians(tip))-j.Rh[:,0]*math.sin(math.radians(tip))); S.layer='item'; S.cone(c-u*2.8,c+u*2.4,2.0,2.6,STEEL); S.cone(c+u*2.0,c+u*2.8,3.0,3.0,GOLD); S.layer='body'
    return f
def pins(P,d,L=8,lay='fx'):
    def f(S,j):
        S.layer=lay; u=nrm(A(*d))
        for p in P: p=A(*p); S.cone(p,p+u*L,.5,.35,STEEL); S.ell(p,np.eye(3),(1.25,1.25,1.25),T_.PIN)
        S.layer='body'
    return f
def between(hand='R',up=(0,1,0),n=3):
    """pins held between the fingers"""
    def f(S,j):
        s=1 if hand=='R' else -1; c=held(j,s,2.0); a=nrm(j.ad[s]); sd=nrm(np.cross(a,A(*up))); S.layer='item'
        for k in range(n): e=nrm(a+sd*(k-(n-1)/2)*.45); S.cone(c,c+e*8,.45,.4,STEEL); S.ell(c+e*8.4,np.eye(3),(1.2,1.2,1.2),T_.PIN)
        S.layer='body'
    return f
def needle(S,j):
    S.layer='item'; c=held(j,1,2.4); u=nrm(A(.3,1,.2)); S.cone(c-u*2,c+u*8,.6,.4,STEEL); e=held(j,-1,2.0); S.chain([c+u*7.4,c+u*3+A(2,-5,2),(c+e)/2+A(0,-9,2),e],[.42]*4,T_.LIN,.3); S.layer='body'
WH=Mat('f4f7f2 ffffff',bias=.5); WC=Mat('8fd6cc d9f6ee ffffff',bias=.4)
def cut(a,b,w=1.6,bend=0,z=12):
    """the line a cut leaves in the air"""
    def f(S,j):
        S.layer='fx'; p,q=A(*a,z),A(*b,z); m=nrm(q-p); s_=A(-m[1],m[0],0); n=9; P=[p+(q-p)*t+s_*bend*4*t*(1-t) for t in np.linspace(0,1,n)]; S.chain(P,[max(.25,w*math.sin(math.pi*t)**.7) for t in np.linspace(0,1,n)],WH if w>1.4 else WC,.1); S.layer='body'
    return f
# ---- battle
def ready(b=0,**k): return o(**{**dict(pel=(-4,47-b*.8,0),hR=(17,72-b*1.4,15),hL=(-19,92-b*1.0,-10),wind=(-7-b*1.4,1+b*.4,0),ph=b*1.2,**w2(6-b*3,92+b*3)),**k})
READY=[ready(0),ready(.6),ready(1),ready(.5)]
def spin(a,x=0,**k): return ready(0,hR=(14,78,15),eR=(-.4,-1,.4),gR='point',aR=(.2,1,.1),hyaw=4,eyes='down' if x else 'half',hpitch=-3,**{**dict(wpn=(('R',bl(a),Z),('L',bl(92),Z)),aL=bl(92)),**k})
WAIT=[spin(60),spin(-40,1),spin(-140,1),spin(150,1),spin(80),ready(0,hR=(8,83,13),eR=(-.5,-1,.4),hyaw=10,eyes='shut',brow='up',**w2(74,92))]
def run(fR,fL,pR,pL,pe,w,tw,bx): return dict(yaw=32,hyaw=6,lean=18,twist=tw,pel=(0,pe,0),fR=fR,fL=fL,pR=pR,pL=pL,hR=(-16+bx,66,18),eR=(-1,-.2,.4),hL=(-10-bx,72,-18),eL=(-1,-.1,-.6),wind=(-16,3+w,0),eyes='open',brow='up',mouth='shut',ph=1+pe*.7+w,**w2(188+bx,166-bx,-1,-1))
RUN=[run(*a) for a in(((25,9,5),(-23,16,-4),18,-52,47.5,0,8,-4),((10,6.2,5),(-20,27,-4),0,-78,45.5,2,3,-1),((-10,6.5,5),(10,27,-4),-14,-18,50.5,3,-5,4),((-23,16,5),(25,9,-4),-52,18,47.5,0,-10,5),((-20,27,5),(10,6.2,-4),-78,0,45.5,2,-4,1),((10,27,5),(-10,6.5,-4),-18,-14,50.5,3,5,-3))]
DASH=[o(yaw=24,twist=-24,lean=40,hyaw=12,pel=(-6,38,0),fR=(-40,14,5),fL=(18,8,-5),pR=-62,pL=8,hR=(33,61,10),hL=(30,56,-10),eR=(-.3,-1,.3),eL=(-.2,-1,-.4),wind=(-20,5,0),brow='angry',eyes='open',mouth='shut',**w2(4,-6)),
 o(yaw=24,twist=-24,lean=34,hyaw=12,pel=(-6,39,0),fR=(-38,10,5),fL=(20,6.2,-5),pR=-46,hR=(32,65,10),hL=(29,60,-10),eR=(-.3,-1,.3),eL=(-.2,-1,-.4),wind=(-20,8,0),brow='angry',eyes='open',mouth='shut',**w2(6,-2))]
JUMP=[o(pel=(-4,33,0),lean=22,fR=(-13,6.2,5),fL=(10,6.2,-5),hR=(-20,46,16),hL=(-24,50,-12),eR=(-1,.1,.4),eL=(-1,.1,-.4),wind=(-3,3,0),brow='flat',**w2(200,184,-1,-1)),
 o(pel=(-2,64,0),lean=2,fR=(-9,20,5),fL=(8,34,-4),pR=-74,pL=-34,hR=(14,96,15),hL=(-22,88,-12),eR=(.3,-1,.4),eL=(-1,-.1,-.4),wind=(-3,-14,0),hpitch=8,brow='flat',**w2(44,150,1,-1)),
 o(pel=(0,72,0),lean=6,fR=(-18,48,5),fL=(12,50,-5),pR=-70,pL=-20,hR=(24,92,17),hL=(-27,92,-12),eR=(-.2,-1,.4),eL=(-1,-.4,-.4),wind=(-5,3,0),**w2(18,162,1,-1)),
 o(pel=(-1,64,0),lean=6,fR=(-12,25,5),fL=(9,20,-4),pR=-36,pL=-14,hR=(24,90,17),hL=(-26,94,-12),eR=(-.2,-1,.4),eL=(-1,-.6,-.4),wind=(-2,18,0),flare=1.3,**w2(24,140,1,-1)),
 o(pel=(-5,31,0),lean=16,fR=(-22,6.2,7),fL=(13,6.2,-6),kR=(-.2,1,.5),hR=(20,42,17),hL=(-27,60,-12),eR=(-.3,-1,.4),eL=(-1,.1,-.4),wind=(-2,14,0),flare=1.25,brow='angry',**w2(-8,150,1,-1))]
# one: running stitch, a lunge along a ruler
ONE=[o(yaw=46,twist=26,pel=(-9,45,0),lean=-6,hR=(-24,75,13),eR=(-1,.2,.4),hL=(12,76,-8),eL=(.2,-1,-.4),brow='angry',mouth='shut',wind=(-3,0,0),**w2(4,60)),
 o(yaw=26,twist=-44,pel=(8,36,0),lean=22,hyaw=26,fR=(-29,6.6,7),pR=-20,fL=(30,6.2,-5),hR=(48,69,6),eR=(-.2,-1,.3),hL=(-26,71,-8),eL=(-1,.2,-.3),brow='angry',mouth='shut',wind=(-20,3,0),**w2(1,172,1,-1)),
 o(yaw=26,twist=-48,pel=(10,35,0),lean=24,hyaw=30,fR=(-29,7.6,7),pR=-30,fL=(31,6.2,-5),hR=(51,67,6),eR=(-.2,-1,.3),hL=(-25,73,-8),eL=(-1,.2,-.3),brow='up',eyes='half',mouth='smile',wind=(-12,4,0),**w2(1,166,1,-1)),
 o(yaw=34,twist=-14,pel=(1,43,0),lean=8,fR=(-22,6.2,7),fL=(20,6.2,-5),hR=(32,72,12),hL=(-24,82,-9),wind=(-5,2,0),mouth='smile',**w2(14,130))]
# two: he turns his back to the foe and cuts down across the bias
TWO=[o(yaw=20,twist=-30,pel=(0,45,0),lean=4,fR=(-16,6.2,6),fL=(16,6.2,-5),hR=(28,66,8),eR=(-.2,-1,.3),hL=(-12,95,-10),eL=(-1,.3,-.3),brow='angry',mouth='shut',wind=(-7,1,0),**w2(-20,120)),
 o(yaw=-52,twist=-16,hyaw=60,pel=(4,45,0),lean=2,fR=(22,6.2,-1),tR=40,fL=(-14,6.8,4),pL=-16,tL=10,hR=(27,62,-10),eR=(.1,-1,-.3),hL=(2,88,-5),eL=(-.4,.3,.9),brow='angry',wind=(-10,4,4),**w2(-36,104,1,-1)),
 o(yaw=-38,twist=26,hyaw=36,pel=(9,41,0),lean=18,fR=(26,6.2,-2),tR=20,fL=(-20,7.4,5),pL=-24,hR=(-14,68,-16),eR=(-.6,-.2,-1),hL=(42,54,14),eL=(-.1,.2,1),brow='angry',mouth='open',wind=(-14,7,6),flare=1.2,extra=(cut((22,128),(82,24),2.0,16),),**w2(168,-38,-1,1)),
 o(yaw=-34,twist=34,hyaw=34,pel=(10,39,0),lean=22,fR=(26,6.2,-2),tR=20,fL=(-20,7.4,5),pL=-24,hR=(-15,70,-16),eR=(-.6,-.2,-1),hL=(39,44,14),eL=(-.1,.2,1),brow='angry',mouth='shut',wind=(-7,8,4),flare=1.15,**w2(160,-50,-1,1)),
 o(yaw=14,twist=8,pel=(4,43,0),lean=10,hyaw=10,fR=(-12,6.2,6),fL=(20,6.2,-5),hR=(-14,74,14),eR=(-1,-.2,.4),hL=(27,56,-6),eL=(.1,-1,-.4),wind=(-6,3,0),**w2(120,-10))]
# three: the halves meet at the stud and shut
THREE=[o(yaw=40,twist=0,pel=(-8,43,0),lean=-4,**{k:v for k,v in snip(10,72,14,40).items()},eR=(-1,-.6,.5),eL=(-.4,-1,-.5),brow='angry',mouth='smile',wind=(-4,0,0)),
 o(yaw=30,twist=-6,pel=(4,40,0),lean=16,fR=(-24,6.6,7),pR=-14,fL=(24,6.2,-5),**snip(38,66,6,46),eR=(-.6,-1,.6),eL=(-.2,.4,-1),brow='angry',mouth='open',wind=(-15,2,0)),
 o(yaw=30,twist=-8,pel=(8,38,0),lean=20,fR=(-26,7.2,7),pR=-24,fL=(27,6.2,-5),**snip(46,64,3,12),eR=(-.4,-1,.5),eL=(-.2,-.6,-1),brow='angry',mouth='grit',wind=(-16,4,0),extra=(cut((60,92),(60,36),1.8,0),)),
 o(yaw=30,twist=-8,pel=(9,37.5,0),lean=21,fR=(-26,7.6,7),pR=-26,fL=(27,6.2,-5),**snip(47,63,3,10),eR=(-.4,-1,.5),eL=(-.2,-.6,-1),brow='up',eyes='half',mouth='smile',wind=(-8,5,0)),
 o(yaw=36,twist=-4,pel=(0,43,0),lean=6,fR=(-21,6.2,7),fL=(18,6.2,-5),hR=(24,68,13),hL=(-6,88,-10),eL=(-1,.1,-.5),wind=(-6,2,0),**w2(30,70))]
AP=dict(pel=(-2,74,0),lean=26,fR=(-24,60,5),fL=(2,54,-4),pR=-80,pL=-44)
AIR=[o(**{**AP,'lean':0},hR=(12,102,14),hL=(-13,103,-10),eR=(.6,-.2,.6),eL=(-.8,-.2,-.6),hpitch=-14,brow='angry',mouth='shut',wind=(-4,-6,0),**w2(52,128,1,-1)),
 o(**AP,hR=(29,78,12),hL=(24,72,-8),eR=(.1,-.6,.8),eL=(.2,-.4,-.8),hpitch=-12,brow='angry',mouth='open',wind=(-5,19,0),flare=1.2,extra=(cut((22,118),(66,22),1.8,14),),**w2(-42,-66)),
 o(**{**AP,'pel':(-2,73,0)},hR=(24,70,12),hL=(18,66,-8),eR=(-.3,-.6,.8),eL=(-.2,-.4,-.8),hpitch=-10,brow='angry',mouth='shut',wind=(-3,22,0),flare=1.25,**w2(-62,-84))]
# flourish: take the measure, then cut to it
MEAS=[o(yaw=52,twist=10,pel=(-6,46,0),lean=-4,hL=(6,86,-4),gL='flat',aL=(.4,.9,0),eL=(-.4,-1,-.4),hR=(-22,64,16),eR=(-1,.1,.4),wpn=(('R',bl(150),Z,-1),),aR=bl(150),extra=(ribbon([hL_,lambda j:held(j,-1,2)+A(4,8,2),lambda j:held(j,-1,2)+A(12,4,3),lambda j:held(j,-1,2)+A(15,-8,3)]),),eyes='half',brow='up',mouth='smile',wind=(-4,0,0)),
 o(yaw=30,twist=22,pel=(4,43,0),lean=12,fR=(-21,6.6,7),fL=(21,6.2,-5),hL=(33,77,-6),gL='flat',aL=(1,0,0),eL=(.1,-1,-.3),hR=(-24,66,16),eR=(-1,.1,.4),wpn=(('R',bl(160),Z,-1),),aR=bl(160),extra=(ribbon([hL_,(56,78,2),(80,76,2),(101,74,2)]),),brow='angry',mouth='open',wind=(-14,3,0)),
 o(yaw=30,twist=22,pel=(2,44,0),lean=8,fR=(-21,6.2,7),fL=(20,6.2,-5),hL=(30,79,-6),gL='fist',aL=(1,0,0),eL=(.1,-1,-.3),hR=(-20,72,16),eR=(-1,.1,.4),wpn=(('R',bl(140),Z,-1),),aR=bl(140),extra=(ribbon([hL_,(52,79,2),(78,77,2),(100,74,2)]),),eyes='half',brow='up',mouth='small',hpitch=-4,wind=(-6,1,0)),
 o(yaw=26,twist=10,pel=(3,43,0),lean=8,fR=(-22,6.2,7),fL=(20,6.2,-5),hL=(28,82,-7),gL='fist',aL=(1,0,0),eL=(.1,-1,-.3),hR=(8,96,15),eR=(-.7,.4,.6),wpn=(('R',bl(100),Z,-1),),aR=bl(100),extra=(ribbon([hL_,(52,82,2),(78,78,2),(100,74,2)]),),eyes='open',brow='angry',mouth='shut',wind=(-7,2,0)),
 o(yaw=22,twist=-36,hyaw=20,pel=(9,38,0),lean=20,fR=(-27,7.2,7),pR=-20,fL=(28,6.2,-5),hR=(47,58,9),eR=(-.1,-1,.4),hL=(12,78,-14),gL='fist',eL=(-.2,-.3,-1),aL=(1,.1,0),wpn=(('R',bl(-14),Z,1),),aR=bl(-14),extra=(ribbon([hL_,(30,84,2),(44,76,4)]),ribbon([(66,80,2),(82,70,4),(92,54,2),(97,40,2)],lay='fx'),cut((54,112),(76,24),2.0,10)),brow='angry',mouth='open',wind=(-16,6,0),flare=1.15),
 o(yaw=30,twist=-30,hyaw=20,pel=(6,41,0),lean=12,fR=(-25,6.6,7),fL=(25,6.2,-5),hR=(42,56,10),eR=(-.1,-1,.4),hL=(-2,76,-12),gL='fist',eL=(-.6,-.3,-1),aL=(.3,1,0),wpn=(('R',bl(-24),Z,1),),aR=bl(-24),extra=(ribbon([hL_,lambda j:held(j,-1,2)+A(4,-6,3),lambda j:held(j,-1,2)+A(6,-16,3),lambda j:held(j,-1,2)+A(3,-26,3)]),),eyes='half',brow='up',mouth='smile',wind=(-8,5,0))]
# the stronger flourish: the last cut
LAST=[o(yaw=60,twist=0,pel=(-4,47,0),lean=0,fR=(-12,6.2,6),fL=(10,6.2,-5),hR=(-20,58,18),hL=(24,60,-2),eR=(-1,-.2,.5),eL=(.7,-1,-.3),eyes='shut',brow='up',mouth='shut',wind=(-3,1,0),**w2(-120,-60)),
 o(yaw=60,twist=0,pel=(-4,47.5,0),lean=-3,fR=(-12,6.2,6),fL=(10,6.2,-5),**snip(9,103,90,30,8),eR=(-1,-.3,.5),eL=(.8,-.6,-.3),hpitch=12,eyes='up',brow='flat',mouth='small',wind=(-4,3,0)),
 o(yaw=60,twist=0,pel=(-4,47,0),lean=-3,fR=(-12,6.2,6),fL=(10,6.2,-5),**snip(9,102,90,12,8),eR=(-1,-.3,.5),eL=(.8,-.6,-.3),hpitch=8,eyes='open',brow='angry',mouth='smile',wind=(-10,9,0),flare=1.25),
 o(pel=(-6,33,0),lean=20,fR=(-16,6.2,6),fL=(8,6.2,-5),**snip(16,40,24,12,10),eR=(-1,.2,.5),eL=(.4,-.2,-1),brow='angry',mouth='shut',wind=(-4,4,0)),
 o(yaw=30,pel=(4,68,0),lean=12,fR=(-20,46,5),fL=(8,46,-4),pR=-74,pL=-40,**snip(30,96,20,58,8),eR=(-.6,-1,.6),eL=(-.6,.6,-.8),hpitch=-6,brow='angry',mouth='open',wind=(-12,-6,0)),
 o(yaw=26,twist=-10,pel=(10,46,0),lean=26,fR=(-22,20,6),fL=(24,14,-4),pR=-60,pL=-20,**snip(46,68,-8,62,8),eR=(-.4,-1,.6),eL=(-.2,.7,-.8),hpitch=-4,brow='angry',mouth='shout',wind=(-18,10,0)),
 o(yaw=26,twist=-12,pel=(12,35,0),lean=28,fR=(-26,7.2,7),pR=-26,fL=(30,6.2,-5),**snip(50,56,0,9,8),eR=(-.4,-1,.6),eL=(-.2,-.4,-1),brow='angry',mouth='grit',wind=(-20,8,0),flare=1.2,extra=(cut((70,132),(70,8),2.6,0),cut((30,57),(103,57),1.6,0))),
 o(yaw=26,twist=-12,pel=(12,34.5,0),lean=28,fR=(-26,7.6,7),pR=-28,fL=(30,6.2,-5),**snip(50,55,0,9,8),eR=(-.4,-1,.6),eL=(-.2,-.4,-1),eyes='shut',brow='flat',mouth='shut',wind=(-9,10,0),flare=1.15,extra=(cut((74,120),(74,20),1.2,0),)),
 o(yaw=-44,twist=0,hyaw=20,pel=(4,47,0),lean=0,fR=(12,6.2,0),tR=24,fL=(-10,6.2,2),tL=-10,hR=(24,60,-2),eR=(.8,-.7,-.2),hL=(-12,70,-8),eL=(-.8,-.5,.4),eyes='half',brow='up',mouth='smile',wind=(-9,4,2),**w2(-58,96,1,-1))]
def loop(cx,cy,rx_,ry_,n=9,a0=100,a1=430,z=8): return [(cx+rx_*math.cos(math.radians(t)),cy+ry_*math.sin(math.radians(t)),z*math.sin(math.radians(t))) for t in np.linspace(a0,a1,n)]
HOLD=[o(yaw=40,twist=20,pel=(-4,46,0),lean=0,hL=(16,90,-6),gL='flat',aL=(.7,.7,0),eL=(-.2,-1,-.4),hR=(-22,66,16),eR=(-1,.1,.4),wpn=(('R',bl(150),Z,-1),),aR=bl(150),extra=(ribbon([hL_]+loop(34,104,14,7)),),eyes='open',brow='up',mouth='smile',wind=(-5,2,0)),
 o(yaw=30,twist=24,pel=(2,44,0),lean=8,fR=(-20,6.2,7),fL=(20,6.2,-5),hL=(32,76,-6),gL='fist',aL=(1,0,0),eL=(.1,-1,-.3),hR=(-22,66,16),eR=(-1,.1,.4),wpn=(('R',bl(156),Z,-1),),aR=bl(156),extra=(ribbon([hL_,(56,78,2)]+[(x+86,y,z) for x,y,z in loop(0,66,14,16,13,120,760)],lay='weapon'),),brow='angry',mouth='shut',wind=(-12,3,0)),
 o(yaw=36,twist=14,pel=(-6,43,0),lean=-10,fR=(-22,6.2,7),fL=(16,6.2,-5),hL=(18,74,-4),gL='fist',aL=(1,-.1,0),eL=(-.2,-1,-.3),hR=(-24,64,16),eR=(-1,.1,.4),wpn=(('R',bl(156),Z,-1),),aR=bl(156),extra=(ribbon([hL_,(50,72,2)]+[(x+86,y,z) for x,y,z in loop(0,62,11,18,15,120,900)],lay='weapon'),),brow='angry',mouth='grit',wind=(-5,2,0))]
PINS=[o(yaw=50,twist=-6,pel=(-6,46,0),lean=-2,hR=(2,80,13),gR='fist',aR=(.2,1,0),eR=(-.7,-.8,.5),hL=(8,76,6),eL=(.3,-1,-.2),aL=(-.3,.9,.2),gL='fist',wpn=None,extra=(between('R'),),eyes='down',hpitch=-6,brow='flat',wind=(-4,0,0)),
 o(yaw=24,twist=-40,hyaw=24,pel=(6,42,0),lean=14,fR=(-24,6.6,7),fL=(24,6.2,-5),hR=(43,78,8),gR='open',aR=(1,-.05,0),eR=(-.1,-1,.4),hL=(-24,74,-8),eL=(-1,0,-.3),wpn=(('L',bl(160),Z,-1),),aL=bl(160),extra=(pins([(66,86,6),(70,77,8),(64,69,10)],(1,-.06,0)),),brow='angry',mouth='shut',wind=(-14,4,0)),
 o(yaw=26,twist=-36,hyaw=24,pel=(5,43,0),lean=11,fR=(-23,6.2,7),fL=(23,6.2,-5),hR=(41,75,8),gR='flat',aR=(1,-.2,0),eR=(-.1,-1,.4),hL=(-24,76,-8),eL=(-1,0,-.3),wpn=(('L',bl(150),Z,-1),),aL=bl(150),eyes='half',brow='up',mouth='smile',wind=(-7,4,0))]
BREAK=[o(yaw=56,twist=0,pel=(-3,42,6),fR=(-17,6.2,15),fL=(11,9,-1),pL=-16,lean=4,tilt=9,hR=(10,66,20),hL=(-20,86,-6),wind=(-2,3,-12),**w2(10,120)),
 o(yaw=64,twist=0,pel=(-2,44,17),fR=(-14,6.2,21),fL=(10,10,13),pL=-32,lean=2,tilt=5,hR=(8,68,32),hL=(-18,90,6),wind=(-3,8,-16),flare=1.2,**w2(20,112)),ready(0,wind=(-5,6,-3))]
GUARD=[o(yaw=40,pel=(-7,43,0),lean=-2,hR=(16,66,14),hL=(12,68,-2),eR=(-.5,-1,.6),eL=(.2,-1,-.6),brow='angry',mouth='shut',wind=(-3,1,0),**w2(58,112,1,-1)),
 o(yaw=40,pel=(-14,41,0),fR=(-26,6.2,7),fL=(3,7.4,-4),pL=12,lean=-12,hR=(7,68,14),hL=(3,71,-2),eR=(-.7,-1,.6),eL=(.2,-1,-.6),eyes='shut',brow='sad',mouth='grit',wind=(10,4,0),**w2(74,124,1,-1))]
TUCK=dict(hL=(14,54,-3),eL=(.4,-.6,-.6),wpn=(('L',bl(-100),Z),),aL=bl(-100))
ITEM=[o(yaw=62,hyaw=-16,twist=0,pel=(-3,47,0),lean=0,**TUCK,hR=(2,76,15),gR='fist',aR=(.1,1,0),eR=(-.9,-.7,.3),extra=(thimble(),),eyes='down',hpitch=-8,brow='up',mouth='shut',wind=(-3,0,0)),
 o(yaw=62,hyaw=-16,twist=0,pel=(-3,47,0),lean=-3,**TUCK,hR=(4,86,13),gR='fist',aR=(.1,1,0),eR=(-.9,-.4,.4),extra=(thimble(tip=70),),eyes='shut',hpitch=8,brow='up',mouth='none',wind=(-3,0,0)),
 o(yaw=62,hyaw=-16,twist=0,pel=(-3,47,0),lean=0,**TUCK,hR=(7,85,14),gR='two',aR=(.4,.9,0),eR=(-.7,-.8,.4),eyes='happy',brow='up',mouth='smile',wind=(-4,1,0))]
HIT=[o(yaw=50,twist=0,pel=(-10,45,0),fR=(-20,6.2,5),fL=(5,11,-4),pL=26,lean=-24,hpitch=-14,hR=(-6,90,20),eR=(-.8,-.4,.6),hL=(-34,84,-10),eL=(-.6,-.8,-.4),eyes='shut',brow='sad',mouth='open',wind=(13,4,0),**w2(70,150,1,-1)),
 o(yaw=46,twist=0,pel=(-9,40,0),lean=40,hpitch=-8,fR=(-19,6.2,5),fL=(8,6.2,-4),hR=(4,46,14),gR='flat',aR=(-.6,.3,-.4),eR=(-1,0,.5),hL=(22,46,-8),eL=(.3,-.6,-.6),wpn=(('L',bl(-32),Z),),aL=bl(-32),eyes='shut',brow='sad',mouth='grit',wind=(10,8,0))]
FLO=(((-34,2.4,20),(1,.0,.16),(-.02,1,.0)),((20,2.4,24),(.94,.0,-.10),(-.02,1,.0)))
DOWN=[o(yaw=56,roll=46,lean=-10,twist=0,tR=None,tL=None,pel=(-10,45,0),fR=(15,46,8),fL=(20,58,-6),pR=20,pL=30,hR=(0,66,26),gR='open',hL=(-28,80,-14),gL='open',eR=(.2,-.6,.8),eL=(-.3,.6,-.6),eyes='wide',brow='up',mouth='open',wind=(12,9,0),wpn=(((22,96,10),bl(24),Z),((-26,108,-8),bl(140),Z,-1))),
 o(yaw=70,roll=80,lean=-6,twist=0,tR=None,tL=None,pel=(-6,9,0),fR=(28,24,8),fL=(34,15,-7),kR=(0,1,.1),kL=(0,1,-.1),pR=60,pL=50,hR=(-22,5,27),hL=(-30,16,-20),gR='open',gL='open',eR=(0,0,1),eL=(0,.5,-1),eyes='shut',brow='sad',mouth='grit',wind=(4,8,0),wpn=FLO),
 o(yaw=74,roll=86,lean=0,twist=0,tR=None,tL=None,pel=(-6,7,0),fR=(38,6,7),fL=(38,6,-7),kR=(0,1,.2),kL=(0,1,-.2),pR=70,pL=70,hR=(-26,4,22),hL=(-28,6,-16),gR='open',gL='open',aR=(.6,0,.8),aL=(.6,0,-.8),eR=(0,.2,1),eL=(0,.4,-1),eyes='shut',brow='none',mouth='shut',wind=(0,-2,0),wpn=FLO)]
UP=[o(yaw=46,twist=0,lean=36,pel=(-5,25,0),fR=(-25,7,6),kR=(.8,-1,.2),pR=-62,fL=(15,6.2,-5),kL=(.3,1,.2),hR=(6,8,20),gR='flat',aR=(.8,-.4,.2),eR=(-.6,.3,.6),hL=(17,34,-4),gL='flat',aL=(-.3,-.9,0),eyes='half',brow='sad',mouth='grit',wind=(-2,-1,0),wpn=(((24,2.4,22),(.96,0,-.1),(-.02,1,0)),((-40,2.4,18),(.9,.0,.3),(-.02,1,0)))),
 o(yaw=50,twist=0,pel=(-4,39,0),lean=18,hR=(13,49,14),eR=(-.6,-.4,.6),hL=(-12,60,-8),eL=(-1,0,-.4),eyes='half',brow='flat',mouth='shut',wind=(-3,0,0),**w2(-52,100)),
 ready(0,hR=(4,80,14),eR=(-.8,-.8,.4),gR='two',aR=(-.6,.7,.1),wpn=(('L',bl(92),Z),),aL=bl(92),eyes='shut',brow='up',mouth='shut')]
def LOW(b): return o(yaw=46,twist=0,pel=(-6,41-b,0),lean=24+b*2,hpitch=-6-b*4,fR=(-18,6.2,7),fL=(13,6.2,-5),hR=(20,48-b*.4,14),eR=(-.4,-1,.4),hL=(-2,50-b,-4),gL='flat',eL=(-1,-.1,-.4),wpn=(('R',bl(-60),Z),),aR=bl(-60),aL=(.8,-.2,.4),eyes='shut' if b else 'half',brow='sad',mouth='open' if b else 'shut',wind=(-1,0,0))
DIZZY=[o(yaw=60,twist=0,hyaw=-10,pel=(x-3,45,0),lean=5,tilt=t_*.5,htilt=t_,fR=(-15,6.2,6),fL=(11,6.2,-5),hR=(-16+x,56,18),eR=(-1,-.3,.4),hL=(12+x,97,2),gL='flat',eL=(.8,-.6,0),wpn=(('R',bl(-100+x*4),Z),),aR=bl(-100),aL=(-.8,.4,0),eyes='shut' if x<0 else 'half',brow='sad',mouth='wobble',wind=(-x,0,0)) for x,t_ in((-3,-12),(3,12))]
FALLEN=[o(yaw=52,twist=0,pel=(-8,21-b,0),lean=26+b*2,hpitch=-24,fR=(-29,6,6),kR=(1,-.4,.4),pR=-62,fL=(-24,6,-6),kL=(1,-.4,-.2),pL=-62,hR=(18,34-b*.6,12),eR=(-.4,-.3,.8),hL=(4,24-b,-4),gL='flat',eL=(-1,0,-.4),wpn=(('R',(.12,-.99,0),Z),((30,2.4,24),(.96,0,-.1),(-.02,1,0))),aR=(.1,-1,0),aL=(.7,-.6,.1),eyes='shut',brow='sad',mouth='shut',wind=(-1,-1,0)) for b in(0,1)]
for f_ in FALLEN: f_['hR']=(20,52,12); f_['eR']=(-.6,-1,.6)
ENTER=[o(yaw=-58,twist=0,hyaw=-10,pel=(0,50.6,0),fR=(8,6.2,3),fL=(-6,6.2,-3),tR=14,tL=-14,lean=0,hR=(17,56,4),eR=(.9,-.2,-.4),hL=(-13,68,8),gL='fist',eL=(-1,-.4,.3),wpn=None,slung=1,wind=(-9,2,2),eyes='half'),
 o(yaw=52,twist=0,hyaw=-6,pel=(-2,49,0),lean=-2,fR=(-9,6.2,5),fL=(9,6.2,-4),**snip(18,86,62,34,9),eR=(-1,-.5,.5),eL=(.6,-1,-.3),eyes='half',brow='up',mouth='smile',wind=(-6,2,0)),
 o(yaw=52,twist=0,hyaw=-6,pel=(-2,49,0),lean=-2,fR=(-9,6.2,5),fL=(9,6.2,-4),**snip(18,86,62,11,9),eR=(-1,-.5,.5),eL=(.6,-1,-.3),eyes='open',brow='angry',mouth='smile',wind=(-4,2,0)),
 o(yaw=46,twist=0,pel=(-4,47,0),lean=-3,hR=(24,82,17),hL=(-27,82,-8),eR=(-.2,-1,.4),eL=(-1,-.6,-.4),eyes='open',brow='up',mouth='smile',wind=(-10,5,0),**w2(22,158,1,-1)),ready(0)]
def thread(S,j):
    S.layer='item'; a=held(j,-1,2); b=held(j,1,2); S.chain([a,a*.6+b*.4+A(0,-1.5,1),b+A(-3,1,0)],[.42]*3,T_.LIN,.2); S.layer='body'
WIN=[o(yaw=62,twist=0,hyaw=-10,pel=(-2,49.6,0),lean=0,fR=(-8,6.2,5),fL=(7,6.2,-4),hL=(-14,90,8),gL='fist',aL=(0,1,0),eL=(.4,-1,-.4),hR=(14,76,17),eR=(-.8,-1,.4),wpn=(('R',bl(38),Z,1),),aR=bl(38),eyes='half',brow='up',mouth='small',extra=(),wind=(-4,1,0)),
 o(yaw=62,twist=0,pel=(-2,49.6,0),lean=-2,fR=(-8,6.2,5),fL=(7,6.2,-4),**snip(14,84,60,34,10),eR=(-1,-.5,.5),eL=(.8,-1,-.3),eyes='open',brow='up',mouth='smile',wind=(-5,1,0)),
 o(yaw=62,twist=0,pel=(-2,49.6,0),lean=-2,fR=(-8,6.2,5),fL=(7,6.2,-4),**snip(14,84,60,11,10),eR=(-1,-.5,.5),eL=(.8,-1,-.3),eyes='shut',brow='up',mouth='smile',wind=(-8,4,0),flare=1.1),
 o(yaw=58,twist=0,pel=(-2,50.6,0),lean=0,fR=(-7,6.2,5),fL=(6,6.2,-4),wpn=None,slung=1,hR=(-1,86,13),gR='two',aR=(.8,.5,0),eR=(-.9,-.7,.3),hL=(18,54,-2),gL='flat',eL=(.9,-.2,-.6),aL=(-.7,-.2,.3),eyes='half',brow='up',mouth='smile',wind=(-6,2,0)),
 o(yaw=54,twist=0,pel=(-6,45,0),lean=42,hpitch=2,fR=(-15,6.2,6),fL=(13,6.2,-4),wpn=None,slung=1,hR=(12,54,14),gR='flat',aR=(-.6,.6,-.3),eR=(-.8,-.6,.5),hL=(-34,64,-12),gL='open',aL=(-.8,.5,-.2),eL=(-.6,.6,-.6),eyes='shut',brow='up',mouth='smile',wind=(-5,5,0))]
WIN[0]['extra']=(thread,)
# ---- town
STAND=dict(yaw=90,lean=0,pel=(0,50.8,0),fR=(-4.6,6.2,1),fL=(4.6,6.2,-1),tR=20,tL=-10,hR=(-15,51,3),hL=(-7,55,-11),eR=(-1,-.1,-.5),eL=(1,-.2,-.6),gL='fist',wind=(0,0,0),slung=1,mouth='shut',eyes='half',brow='up')
def t(**k): return {**STAND,**k}
ARMS=dict(hR=(-14.5,49,2),eR=(-1,-.1,-.6),hL=(14.5,49,2),eL=(1,-.1,-.6))
def idle(y,sl=1): return [turn(p,y) for p in(t(slung=sl,**ARMS),t(slung=sl,pel=(0,50.2,0),**{**ARMS,'hR':(-14.5,48.4,2),'hL':(14.5,48.4,2)}),t(slung=sl,pel=(0,50.2,0),**{**ARMS,'hR':(-14.5,48.4,2),'hL':(14.5,48.4,2)},eyes='shut'))]
Z_=[14,8,0,-10,-9,2]; Y_=[7,6.2,6.2,8.6,15.5,13.5]; P_=[18,0,0,-26,-50,-14]
def walk(yaw,sl=1):
    F=[]
    for i in range(6):
        l=(i+3)%6; s=math.cos(math.pi*i/3); F.append(turn(t(slung=sl,lean=2,twist=-4*s,fR=(-3.4,Y_[i],Z_[i]),fL=(3.4,Y_[l],Z_[l]),tR=6,tL=-6,pR=P_[i],pL=P_[l],pel=(0,[49.2,48.6,50.6][i%3],0),hR=(-14.5,50+abs(s),1-8*s),eR=(-.6,-.1,-1),hL=(14.5,50+abs(s),1+8*s),eL=(.6,-.1,-1),wind=(1.4*s,0,-6-1.5*abs(s)),ph=1+i*1.05),yaw))
    return F
LH=dict(hL=(15,52,-1),eL=(1,-.1,-.6),gL='fist')
SITB=dict(pel=(0,23,-7),lean=0,fR=(-5,6.2,17),fL=(8,24,17),tR=14,tL=-20,kR=(-.35,1,.4),kL=(.6,1,.5),pL=10,wind=(0,0,-1),slung=0)
HANDS=dict(hR=(-9,58,16),hL=(9,58,16),eR=(-1,-.6,-.1),eL=(1,-.6,-.1),gR='fist',gL='fist')
def cloth_(S,j):
    """a folded length of cloth over the left arm"""
    S.layer='item'; a,b=j.el[-1],j.wr[-1]; G=np.zeros((5,5,3))
    for i in range(5):
        c=a+(b-a)*(.1+.8*i/4)
        for k in range(5): h=(k-2)/2; G[k,i]=c+A(0,3.2-abs(h)*14,0)+A(0,0,1)*h*3.6+A(1,0,0)*math.sin(i*2+k)*.4
    S.cloth(G,1.0,T_.PIN,.5); S.layer='body'
TOWN=[('Stand down',idle(90),'40 40 6'),('Stand, half turned',idle(42),'40 40 6'),('Stand side',idle(4),'40 40 6'),('Stand, half away',idle(-45)[:2],'40 40'),('Stand up',idle(-90)[:2],'40 40'),
 ('Walk down',walk(90),'8 8 8 8 8 8'),('Walk, half turned',walk(42),'8 8 8 8 8 8'),('Walk side',walk(4),'8 8 8 8 8 8'),('Walk, half away',walk(-45),'8 8 8 8 8 8'),('Walk up',walk(-90),'8 8 8 8 8 8'),
 ('Talk',[t(**LH,hR=(-17,70,17),gR='flat',aR=(-.5,.5,.6),eR=(-1,-.6,-.2),mouth='open',eyes='open'),t(**LH,hR=(-13,76,17),gR='two',aR=(.1,1,.3),eR=(-1,-.6,-.1),mouth='small',eyes='half'),t(**LH,hR=(-5,72,16),gR='flat',aR=(.9,.3,.3),eR=(-1,-.6,-.1),mouth='open',eyes='shut',hpitch=3),t(**ARMS,mouth='smile',eyes='half',htilt=6)],'12 12 14 20'),
 ('Surprise',[t(hR=(-13,78,15),gR='open',aR=(-.3,1,.2),eR=(-1,-.6,-.1),hL=(13,78,15),gL='open',aL=(.3,1,.2),eL=(1,-.6,-.1),lean=-5,eyes='wide',mouth='o',wind=(0,3,-2)),t(**LH,hR=(-2,82,14),gR='flat',aR=(.6,.8,0),eR=(-1,-.5,0),eyes='wide',mouth='small')],'10 44'),
 ('Laugh',[t(**LH,hR=(-3,82,14),gR='flat',aR=(.8,.6,0),eR=(-1,-.4,0),hpitch=8,lean=-4,eyes='happy',mouth='laugh'),t(**LH,hR=(-3,81,14),gR='flat',aR=(.8,.6,0),eR=(-1,-.4,0),hpitch=12,lean=-7,pel=(0,50.2,0),eyes='happy',mouth='laugh'),t(**ARMS,eyes='happy',mouth='smile',htilt=5)],'9 9 24'),
 ('Sad',[t(**{**HANDS,'hR':(-4,56,14),'hL':(4,56,14)},hpitch=-16,eyes='down',brow='sad',mouth='frown'),t(**{**HANDS,'hR':(-4,55,14),'hL':(4,55,14)},hpitch=-20,lean=4,eyes='shut',brow='sad',mouth='frown')],'50 44'),
 ('Angry',[t(hR=(-15,56,4),gR='fist',hL=(15,56,4),gL='fist',eR=(-1,.1,-.4),eL=(1,.1,-.4),eyes='open',brow='angry',mouth='frown',hpitch=-4),t(**LH,hR=(-15,88,8),gR='point',aR=(0,1,0),eR=(-1,-.3,0),eyes='open',brow='angry',mouth='shout',lean=3),t(**LH,hR=(-9,72,24),gR='point',aR=(.1,-.1,1),eR=(-1,-.5,-.2),eyes='open',brow='angry',mouth='open',hpitch=-3,lean=6)],'30 8 20'),
 ('Think, twists his moustache',[t(hR=(-3.4,86,11.5),gR='fist',aR=(.7,.7,0),eR=(-1,-.7,.1),hL=(-7,64,12),eL=(1,-.5,.2),gL='fist',eyes='down',htilt=5,hpitch=-2),t(hR=(-4.4,86.6,11.5),gR='two',aR=(.6,.8,0),eR=(-1,-.7,.1),hL=(-7,63.6,12),eL=(1,-.5,.2),gL='fist',eyes='up',htilt=5,mouth='small')],'60 40'),
 ('Nod',[t(**ARMS),t(**ARMS,hpitch=-13,lean=3,eyes='shut'),t(**ARMS,eyes='open',mouth='smile')],'8 14 16'),
 ('Sit, legs crossed',[t(**SITB,hR=(-6,40,13),gR='flat',aR=(.8,-.2,.4),eR=(-1,.1,-.2),hL=(7,38,14),gL='flat',aL=(-.8,-.2,.4),eL=(1,.1,-.2)),t(**{**SITB,'pel':(0,22.6,-7)},hR=(-6,39.6,13),gR='flat',aR=(.8,-.2,.4),eR=(-1,.1,-.2),hL=(7,37.6,14),gL='flat',aL=(-.8,-.2,.4),eL=(1,.1,-.2),eyes='shut')],'70 8'),
 ('Sleep, upright and tidy',[t(**{**SITB,'fL':(5,6.2,17),'lean':4+b,'tL':-14,'kL':(.35,1,.4),'pL':0},hR=(5,46-b*.5,12),gR='flat',aR=(1,.2,0),eR=(-1,-.4,.2),hL=(-5,44-b*.5,13),gL='flat',aL=(-1,.2,0),eL=(1,-.4,.2),hpitch=-16-b*4,eyes='sleep',brow='none',mouth='shut' if b else 'small') for b in(0,1)],'60 60'),
 ('Takes your measure',[t(hR=(-6,66,17),hL=(6,66,17),gR='fist',gL='fist',eR=(-1,-.6,0),eL=(1,-.6,0),extra=(ribbon([hL_,(0,60,20),hR_],(0,1,.3),'item'),),eyes='open',mouth='small'),t(hR=(-20,72,18),hL=(20,72,18),gR='fist',gL='fist',eR=(-1,-.6,0),eL=(1,-.6,0),extra=(ribbon([hL_,(0,71.6,21),hR_],(0,1,.3),'item'),),eyes='half',brow='flat',mouth='shut',hpitch=-3),t(hR=(-6,86,20),hL=(5,50,20),gR='fist',gL='fist',eR=(-1,-.3,0),eL=(1,.2,0),extra=(ribbon([hR_,(0,66,23),hL_],(1,0,.3),'item'),),eyes='half',brow='flat',mouth='shut',htilt=7),t(**LH,hR=(-13,74,16),gR='two',aR=(-.2,1,.1),eR=(-1,-.6,0),eyes='shut',mouth='smile')],'16 30 30 30'),
 ('Sews',[t(**{**SITB,'fL':(5,6.2,17),'tL':-14,'kL':(.35,1,.4),'pL':0},hR=(-1,48,20),hL=(6,42,20),gR='fist',gL='fist',eR=(-1,-.2,0),eL=(1,-.2,0),extra=(needle,),eyes='down',hpitch=-14),t(**{**SITB,'fL':(5,6.2,17),'tL':-14,'kL':(.35,1,.4),'pL':0},hR=(-13,62,18),hL=(6,42,20),gR='fist',gL='fist',eR=(-1,-.2,0),eL=(1,-.2,0),extra=(needle,),eyes='down',hpitch=-10),t(**{**SITB,'fL':(5,6.2,17),'tL':-14,'kL':(.35,1,.4),'pL':0},hR=(-7,52,20),hL=(6,42,20),gR='fist',gL='fist',eR=(-1,-.2,0),eL=(1,-.2,0),extra=(needle,),eyes='half',hpitch=-14,mouth='small')],'16 20 16'),
 ('Carries cloth',[t(hL=(12,68,17),gL='fist',eL=(1,-.5,-.3),aL=(-.6,.1,.6),hR=(-14.5,49,2),eR=(-1,-.1,-.6),extra=(cloth_,)),t(hL=(12,68,17),gL='fist',eL=(1,-.5,-.3),aL=(-.6,.1,.6),hR=(2,74,18),gR='flat',aR=(.9,-.2,.2),eR=(-1,-.4,0),extra=(cloth_,),eyes='down',hpitch=-8)],'40 26'),
 ('Bow',[t(**ARMS,mouth='smile'),t(hR=(3,62,16),gR='flat',aR=(.9,.3,-.2),eR=(-1,-.3,.1),hL=(21,66,-14),gL='open',aL=(.8,.4,-.3),eL=(.6,.6,-.6),lean=30,pel=(0,48,-3),hpitch=-8,eyes='shut',mouth='smile'),t(**ARMS,eyes='half',mouth='smile')],'8 34 12'),
 ('No shears, stand down',idle(90,0),'40 40 6'),('No shears, stand side',idle(4,0)[:2],'40 40'),('No shears, stand up',idle(-90,0)[:2],'40 40'),('No shears, walk down',walk(90,0),'8 8 8 8 8 8'),('No shears, walk side',walk(4,0),'8 8 8 8 8 8'),('No shears, walk up',walk(-90,0),'8 8 8 8 8 8')]
BATTLE=[('Entrance',ENTER,'30 14 14 12 8'),('Ready',READY,'14 14 14 14'),('Waiting, spins a blade on one finger',WAIT,'5 5 5 5 8 34'),('Run',RUN,'5 5 5 5 5 5'),('Dash',DASH,'5 5'),('Jump and land',JUMP,'4 6 6 6 8*'),('Attack 1, running stitch',ONE,'8 3 18 6*'),('Attack 2, cut on the bias',TWO,'6 6 3 18 6*'),('Attack 3, snip',THREE,'8 4 3 20 6*'),('Air attack, two darts',AIR,'8 3 16*'),
 ('Flourish, take the measure',MEAS,'16 4 14 8 3 22*'),('Flourish, the last cut',LAST,'22 14 12 8 8 5 4 26 36*'),('Tape, hold a foe',HOLD,'12 5 24*'),('A row of pins',PINS,'14 3 18'),('Line Break, one step aside',BREAK,'5 8 5*'),('Guard, and struck',GUARD,'held 10'),('Use an item, from a thimble',ITEM,'12 22 20'),('Hit, high and low',HIT,'28 28'),('Knocked down',DOWN,'10 6 held'),('Getting up',UP,'16 12 16'),('Low health',[LOW(0),LOW(1.4)],'28 28'),('Dizzy',DIZZY,'18 18'),('Fallen',FALLEN,'30 30'),('Victory',WIN,'24 12 10 26 60')]
if __name__=='__main__':
    import out
    if sys.argv[1]=='make':
        import kit; B_=kit.steady(BATTLE,READY[0],B); n=len(B_); G=[('The Tailor, in battle',range(n)),('The Tailor, in town',range(n,n+len(TOWN)))]; D_='scratch/w/s3/out/the-tailor'; out.make(shot,B_+TOWN,D_,G,(21,104,106)); kit.relabel(D_,G,(21,104,106)); sys.exit()
    out.preview(shot,(BATTLE+TOWN)[int(sys.argv[1]):int(sys.argv[2])],int(sys.argv[3]),int(sys.argv[4]),tuple(int(v) for v in sys.argv[5].split(',')) if len(sys.argv)>5 else (6,4,190,166))
