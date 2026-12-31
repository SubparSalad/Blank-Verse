"""Torquil, style 2 (Trusting: an arrow in the glove like a foil, the bow held behind him) and style 3 (Together: the bow lies level, an arrow at his heart).
Shared rows stay in tor_acts.py. x to the enemy, y up, z to the viewer."""
from tor_acts import *
def sh(p,dx,**k):
    """the whole pose moved along the ground, then changed: lets a foot stay exactly where it was"""
    m=lambda v:(v[0]+dx,*v[1:]); q=dict(p)
    for n in('fR','fL'): q[n]=m(q.get(n,o()[n] if n in o() else (0,6.2,0)))
    for n in('pel','hR','hL'):
        if n in q: q[n]=m(q[n])
    if q.get('wpn') is not None: w=list(q['wpn']); w[0]=w[0] if isinstance(w[0],str) else m(tuple(w[0])); w[3]=w[3] if isinstance(w[3],(str,int,float)) else m(tuple(w[3])); q['wpn']=tuple(w)
    def ex(f):
        n=f.__qualname__.split('.')[0]
        if n not in('flying','fan'): return f
        c=dict(zip(f.__code__.co_freevars,(v.cell_contents for v in f.__closure__)))
        return flying(m(tuple(c['tail'])),c['d'],c['letter']) if n=='flying' else fan(m(tuple(c['tail'])),c['ang'])
    q['extra']=tuple(ex(f) for f in q.get('extra',())); return {**q,**k}
def up(p,dy,**k):
    """the same pose off the ground: a small hop, for turns that change both feet"""
    m=lambda v:(v[0],v[1]+dy,*v[2:]); q={**p}
    for n in('pel','hR','hL'): q[n]=m(q[n])
    if q.get('wpn') is not None and not isinstance(q['wpn'][0],str): w=list(q['wpn']); w[0]=m(tuple(w[0])); q['wpn']=tuple(w)
    return {**q,**k}
def w2(**k): return {**dict(yaw=36,hyaw=-2,lean=0,twist=0,tR=-6,tL=-30,eyes='open',brow='flat',mouth='shut',wind=(-3,0,0)),**k}
def foil(d=(1,.05,0),back=11,letter=False): return (inhand('R',d,back,letter),)
def halo(g=(-19,78,-13),up=(.42,.90,0),**k):
    """the bow behind him: wood to the back, string to his shoulder"""
    u=nrm(A(*up)); return dict(hL=g,eL=(-.5,-.8,-.4),wpn=('L',tuple(u),(-u[1],u[0],0),0,0),**k)
def r2(b=0,**k): return w2(**{**dict(pel=(-1,44.5-b*.6,0),fR=(-17,6.2,5),fL=(15,6.2,-5),hR=(22,66-b,13),eR=(-.3,-1,.3),extra=foil((1,.10,0)),wind=(-4-b*1.2,b*.5,0),ph=1+b),**halo((-19,79-b*.7,-13)),**k})
def run2(fR,fL,pR,pL,pe,w,tw,bx): return w2(yaw=30,hyaw=4,lean=22,twist=tw,pel=(0,pe-1.5,0),fR=fR,fL=fL,pR=pR,pL=pL,tR=8,tL=-8,hR=(21+bx,54,13),eR=(-.4,-.9,.4),extra=foil((1,.02,0)),**halo((-19-bx*.6,62+abs(bx)*.5,-13),(-.80,.60,0)),wind=(-17,4+w,0),ph=1+pe*.9+w)
RUN2=[run2(*a) for a in(((22,9,5),(-21,14,-4),18,-52,44,0,3,-3),((8,6.2,5),(-18,23,-4),0,-78,42,2,1,-1),((-9,6.5,5),(9,23,-4),-14,-18,46,3,-2,2),((-21,14,5),(22,9,-4),-52,18,44,0,-4,3),((-18,23,5),(8,6.2,-4),-78,0,42,2,-1,1),((9,23,5),(-9,6.5,-4),-18,-14,46,3,2,-2))]
A21=[w2(pel=(-6,42,0),fR=(-17,6.2,5),fL=(12,6.2,-5),twist=26,lean=-4,hR=(-14,68,16),eR=(-1,.1,.2),extra=foil((1,.02,0),13),**halo((-10,84,-14),(.60,.80,0)),brow='angry',wind=(-2,-1,0)),
 w2(yaw=22,pel=(7,34,0),fR=(28,6.2,5),fL=(-24,8,-5),pL=-34,tR=4,tL=-20,twist=-26,lean=18,hR=(41,59,8),eR=(-.1,-1,.3),extra=foil((1,.0,0),13),**halo((-19,66,-14),(-.10,.99,0)),brow='angry',mouth='grit',wind=(-20,6,0)),
 w2(yaw=22,pel=(8,33.4,0),fR=(28,6.2,5),fL=(-24,8,-5),pL=-34,tR=4,tL=-20,twist=-30,lean=21,hR=(43,57,8),eR=(-.1,-1,.3),extra=foil((1,-.03,0),13),**halo((-18,62,-14),(-.24,.97,0)),brow='angry',wind=(-12,9,0)),
 w2(pel=(4,41,0),fR=(17,6.2,5),fL=(-19,7,-5),pL=-16,tR=4,tL=-20,twist=-8,lean=8,hR=(27,60,12),eR=(-.3,-1,.3),extra=foil((.94,.34,0),11),**halo((-17,74,-13),(.20,.97,0)),wind=(-7,5,0)),r2(1)]
A22=[w2(yaw=36,pel=(-4,42,0),twist=-34,lean=4,hR=(18,60,13),eR=(-.3,-1,.3),extra=foil((.8,.6,0)),**halo((-24,64,-10),(-.55,.83,0)),brow='angry',wind=(-3,1,0)),
 w2(yaw=-50,hyaw=30,pel=(3,40,0),fR=(16,6.2,3),fL=(-8,7,-3),tR=24,tL=0,twist=-20,lean=10,hR=(16,62,-10),eR=(.4,-.9,-.3),extra=foil((.6,-.8,0)),hL=(-10,62,18),eL=(-.7,-.5,.5),wpn=('L',(-.94,.33,.10),(.33,.94,0),0,0),brow='angry',wind=(8,8,5),flare=1.4),
 w2(yaw=66,hyaw=-30,pel=(7,37,0),fR=(-20,7,4),fL=(25,6.2,-3),pR=-22,tR=0,tL=-46,twist=14,lean=10,hR=(-16,60,12),eR=(-.9,-.3,.3),extra=foil((-.5,.86,0)),hL=(33,48,2),eL=(.2,-1,-.1),wpn=('L',(.93,-.36,.0),(-.36,-.93,0),0,0),brow='angry',mouth='open',wind=(-19,8,0)),
 w2(yaw=66,hyaw=-30,pel=(6,38,0),fR=(-20,7,4),fL=(24,6.2,-3),pR=-22,tR=0,tL=-46,twist=20,lean=6,hR=(-17,62,12),eR=(-.9,-.3,.3),extra=foil((-.4,.9,0)),hL=(33,53,0),eL=(.2,-1,-.1),wpn=('L',(.98,-.18,.0),(-.18,-.98,0),0,0),brow='angry',wind=(-10,10,0)),r2(1)]
A23=[w2(pel=(-2,46,0),fR=(6,27,7),fL=(3,6.2,-3),pR=-8,tR=0,tL=-20,lean=-6,hR=(12,68,14),eR=(-.6,-.8,.3),extra=foil((.5,.86,0)),**halo((-20,74,-13),(.30,.95,0)),wind=(-3,2,0)),
 w2(yaw=24,hyaw=4,pel=(-1,47,0),fR=(38,53,5),fL=(-3,6.2,-3),pR=66,kR=(0,1,.2),tR=0,tL=-26,lean=-24,hR=(-4,62,17),eR=(-.8,-.6,.2),extra=foil((.2,.98,0)),**halo((-28,64,-11),(-.12,.99,0)),brow='angry',mouth='grit',wind=(-14,-2,0)),
 o(pel=(-4,43,0),fL=(12,6.2,-1),fR=(-13,6.2,3),lean=-5,hL=(24,66,3),eL=(.3,-1,-.1),hR=(3,70,13),eR=(-.8,-.4,.4),wpn=('L',(-.04,1,0),(1,0,0),'R',1),brow='angry',wind=(6,4,0)),
 aim(2,(4,69,0),pel=(-7,41,0),fR=(-21,6.2,4),fL=(11,6.2,-1),lean=-6,wind=(-1,1,0)),
 loosed(2,(4,69,0),fly=14,back=(-27,72,9),pel=(-9,41,0),fR=(-23,6.2,4),fL=(10,8,-1),pL=14,lean=-9,wind=(-16,6,0)),r2(1)]
AIR2=[w2(pel=(0,64,0),fR=(-15,34,5),fL=(10,41,-5),pR=-60,pL=-24,lean=-8,hpitch=-10,twist=26,hR=(-9,118,8),eR=(-1,.1,.2),extra=foil((.965,-.26,0),17),**halo((-19,94,-13),(.66,.75,0)),brow='angry',wind=(-4,-12,0)),
 w2(yaw=24,pel=(1,58,0),fR=(-22,45,5),fL=(-2,42,-5),pR=-80,pL=-60,lean=38,hpitch=-6,hR=(32,60,9),eR=(.2,-.6,.8),extra=foil((.52,-.85,0),13),**halo((-10,97,-13),(-.90,.42,0)),brow='angry',mouth='open',wind=(-10,20,0)),
 w2(yaw=24,pel=(1,56,0),fR=(-24,46,5),fL=(-4,40,-5),pR=-85,pL=-66,lean=44,hpitch=-4,hR=(32,53,9),eR=(.2,-.6,.8),extra=foil((.46,-.89,0),13),**halo((-8,99,-13),(-.97,.24,0)),brow='angry',wind=(-6,24,0))]
WAIT2=[w2(yaw=62,fR=(-9,6.2,4),fL=(9,6.2,-3),tR=10,tL=-20,hR=(-24,76,-3),hL=(24,78,-8),eR=(-.3,-1,.2),eL=(.3,-1,.1),aR=(.1,-1,.4),aL=(.1,-1,.4),gR='flat',gL='flat',wpn=((-2,81,-9),(1,.03,-.2),(0,1,0),0,0),**{**dict(eyes='half',wind=(-3,0,0),hyaw=-22,pel=(0,46.8,0)),**k}) for k in(dict(),dict(pel=(1.5,46.6,0),tilt=3,hyaw=20,htilt=10,eyes='shut'),dict(pel=(-1.5,46.6,0),tilt=-4,hyaw=-46,hpitch=16,eyes='open',brow='up'),dict(hyaw=-6,lean=-5,hpitch=12,eyes='shut',mouth='open'))]
ENTER2=[w2(RUN2[2],) if 0 else {**RUN2[2],'lean':2,'pel':(-3,47,0),'hR':(-14,48,10),'hL':(17,68,-9),'eL':(.2,-1,-.2),'wpn':('L',(-.86,.50,.0),(-.50,-.86,0),0,0),'extra':(),'wind':(-7,2,0),'eyes':'half'},
 w2(yaw=44,pel=(0,46.6,0),fR=(-11,6.2,5),fL=(10,6.2,-4),hR=(-14,60,18),eR=(-1,-.1,-.2),extra=foil((-.52,.82,.1),30),**halo((-20,68,-13),(.10,.99,0)),eyes='down',hpitch=-6,wind=(-6,2,0)),
 w2(yaw=44,pel=(0,46.8,0),fR=(-9,6.2,5),fL=(9,6.2,-4),hR=(14,74,14),eR=(-.6,-.9,.3),gR='fist',aR=(.1,1,0),extra=foil((.03,1,0),8),**halo((-20,70,-13),(.24,.97,0)),eyes='shut',wind=(-4,2,0)),r2(0)]
def back2(pull=0,fly=None,tip=0,**k):
    """shoots behind him: his back to us, the bow arm to the left"""
    g=A(-33,69,0); t=math.radians(tip); u=(-math.sin(t),math.cos(t),0); f=(-math.cos(t),-math.sin(t),0)
    p=dict(yaw=-88,hyaw=-46,pel=(2,43,0),fR=(13,6.2,-2),fL=(-14,6.2,2),tR=20,tL=-30,lean=0,hL=tuple(g),eL=(0,-1,.2),brow='angry',wpn=('L',u,f,'R' if pull else 0,1 if pull else 0),wind=(4,1,0))
    p.update(dict(hR=(5,77,-9),eR=(1,.2,-.2)) if pull else dict(hR=(24,75,-7),gR='open',aR=(.8,.5,-.1),eR=(.9,.1,-.2)))
    if fly is not None: p['extra']=(flying(tuple(g+A(-fly,2,0)),(-1,0,0)),)
    return w2(**{**p,**k})
GUARD2=[w2(yaw=50,hyaw=-16,pel=(-6,41,0),fR=(-19,6.2,5),fL=(11,6.2,-5),lean=-2,hR=(10,53,16),hL=(22,72,11),eR=(-.6,-.7,.4),eL=(.4,-.8,-.2),gR='fist',wpn=((16,63,15),(.55,.835,0),(.835,-.55,0),0,0),brow='angry',wind=(-3,1,0)),
 w2(yaw=50,hyaw=-16,pel=(-11,39,0),fR=(-24,6.2,5),fL=(5,7,-5),pL=12,lean=-12,hR=(2,54,16),hL=(14,73,11),eR=(-.6,-.7,.4),eL=(.4,-.8,-.2),wpn=((8,64,15),(.50,.866,0),(.866,-.5,0),0,0),brow='sad',eyes='shut',mouth='grit',wind=(9,4,0))]
POST=[w2(yaw=32,pel=(-6,34,0),fR=(-20,7,5),pR=-20,fL=(14,6.2,-5),lean=30,twist=14,hR=(-15,52,16),eR=(-1,.2,.1),extra=foil((1,.0,0),12,True),**halo((-14,72,-14),(-.5,.86,0)),eyes='half',wind=(-3,2,0)),
 w2(yaw=16,pel=(4,35,0),fR=(-32,16,5),pR=-60,fL=(25,9,-5),pL=14,lean=40,twist=-24,hR=(37,55,8),eR=(-.1,-1,.3),extra=foil((1,.0,0),13,True),**halo((-21,60,-14),(-.93,.36,0)),brow='angry',wind=(-26,4,0)),
 w2(yaw=-60,hyaw=30,pel=(-1,34,0),fR=(24,6.2,3),fL=(-20,7,-4),pL=-14,tR=30,tL=0,lean=6,twist=-14,hR=(6,58,-13),eR=(.8,-.6,-.2),extra=(),hL=(-26,58,2),eL=(-.4,-.9,.2),wpn=('L',(-.10,.99,0),(-.99,-.10,0),0,0),eyes='half',wind=(17,7,0),flare=1.2),
 back2(pull=1),back2(fly=4,wind=(15,5,0)),back2(tip=14,wind=(9,3,0)),
 w2(yaw=66,hyaw=-24,pel=(0,46.6,0),fR=(-9,6.2,4),fL=(9,6.2,-3),tR=10,tL=-24,hR=(-2,69,14),eR=(-1,-.4,.2),gR='flat',aR=(.75,.6,-.2),hL=(25,54,-2),eL=(.3,-.9,.1),wpn=('L',(.10,1,.02),(1,-.1,0),0,0),eyes='shut',hpitch=-4,wind=(6,3,0))]
REST=dict(yaw=62,hyaw=-18,pel=(0,46.8,0),fR=(-9,6.2,4),fL=(9,6.2,-3),tR=10,tL=-20)
WIN2=[w2(yaw=44,pel=(0,45.6,0),fR=(-12,6.2,5),fL=(11,6.2,-4),hR=(25,79,12),eR=(-.4,-.9,.3),gR='open',aR=(.3,1,.1),extra=(lambda S,j: arrow(S,j.wr[1]+A(-10,8,1),A(.62,.78,0)),),**halo((-20,72,-13),(.30,.95,0)),hpitch=8,mouth='small',wind=(-4,2,0)),
 w2(yaw=50,hyaw=-10,pel=(0,46.4,0),fR=(-10,6.2,5),fL=(10,6.2,-4),hR=(-13,66,16),eR=(-1,.2,-.1),extra=(inhand('R',(.46,-.88,.0),30),),**halo((-20,70,-13),(.16,.98,0)),eyes='shut',wind=(-3,1,0)),
 w2(**REST,hR=(12,75,10),eR=(-.7,-.8,.4),gR='flat',aR=(.5,.3,-.5),hL=(24,58,-2),eL=(.3,-1,-.1),wpn=('L',(.10,1,0),(1,-.1,0),0,0),eyes='down',hpitch=-6,wind=(-3,1,0)),
 w2(**REST,hR=(-15,48,4),eR=(-1,.1,-.3),gR='fist',hL=(17,68,-2),eL=(.5,-1,.1),wpn=('L',(-.80,.60,-.1),(-.60,-.80,0),0,0),eyes='half',mouth='smile',wind=(-5,2,0))]
# one foot stays down while the other steps; in a fast turn both leave the ground
def st(l,i,**k): l[i]={**l[i],**k}
RB,LB=(-17,6.2,5),(15,6.2,-5)
for i_,x in((1,6.5),): st(RUN2,1,fR=(x,6.2,5)); st(RUN2,4,fL=(x,6.2,-4))
st(ENTER2,1,fR=(-9,6.2,5),fL=LB,pel=(2,46.2,0)); st(ENTER2,2,fR=(-9,6.2,5),fL=LB,pel=(2,46.4,0))
WAIT2=[sh(p,6) for p in WAIT2]
st(A21,0,fR=RB,fL=LB)
for i_ in(1,2): st(A21,i_,fR=(-20,10,5),pR=-38,fL=(34,6.2,-5),pL=0,pel=(8.5,34.4-i_*.6,0))
st(A21,3,fR=RB,fL=(20,9,-5),pL=12,pel=(0,42,0),hR=(24,61,12))
st(A22,0,fR=RB,fL=(8,6.2,-5),pel=(-6,41.5,0))
A22[1]=up(A22[1],5,fR=(15,13,3),fL=(-8,15,-3),pR=-24,pL=-32)
for i_ in(2,3): st(A22,i_,fR=(-17,7,4),fL=(25,6.2,-3))
A23[0]=sh(A23[0],12); A23[1]=sh(A23[1],18)
st(A23,2,fR=(-17,6.2,3),fL=(15,6.2,-1),pel=(-2,43,0)); st(A23,3,fR=(-17,6.2,4),fL=(15,6.2,-1),pel=(-5,41.5,0)); st(A23,4,fR=(-17,6.2,4),fL=(15,8,-1),pel=(-7,41.5,0))
st(POST,0,fR=(-17,7,5),fL=LB); st(POST,2,fR=(27,6.2,3),fL=(-15,7,-4))
for i_ in(3,4,5): st(POST,i_,fR=(17,6.2,-2),fL=(-15,6.2,2))
POST[6]=w2(yaw=24,hyaw=2,pel=(1,45.4,0),fR=(17,6.2,4),fL=(-15,6.2,-4),tR=10,tL=-14,twist=10,hR=(9,68,14),eR=(-.8,-.6,.4),gR='flat',aR=(.6,.7,-.3),hL=(26,56,-6),eL=(.3,-.9,.1),wpn=('L',(.06,1,.0),(1,-.06,0),0,0),eyes='shut',hpitch=-4,wind=(6,3,0))
st(GUARD2,0,fR=RB,fL=LB); st(GUARD2,1,fR=RB,fL=(9,8.5,-5),pL=16,pel=(-10,39.4,0))
for i_ in(0,1): st(WIN2,i_,fR=RB,fL=LB,pel=(0,44.8,0))
for i_ in(2,3): WIN2[i_]=sh(WIN2[i_],6)
STYLE2=[('Entrance, salutes',ENTER2,'10 16 20 8'),('Ready, arrow out, bow behind',[r2(0),r2(.8),r2(1.4),r2(.8)],'14 14 14 14'),('Waiting, hangs his arms on the bow',WAIT2,'30 26 26 24'),('Run',RUN2,'5 5 5 5 5 5'),
 ('Attack 1, the arrow thrust',A21,'8 4 18 5* 6'),('Attack 2, turns and strikes with the bow',A22,'8 5 4 20* 6'),('Attack 3, boot, then one arrow',A23,'5 14 5 8 20 6*'),('Air attack, straight down',AIR2,'8 4 18*'),('Post Haste',POST,'14 6 8 10 4 24* 16'),('Guard, and struck',GUARD2,'held 10'),('Victory, brushes himself off',WIN2,'14 14 26 40')]

# ---------------------------------------------------------------- style 3
def w3(**k): return {**dict(yaw=74,hyaw=-36,lean=0,pel=(0,47,0),fR=(-7,6.2,3),fL=(8,6.2,-2),tR=8,tL=-34,eyes='half',brow='flat',mouth='shut',wind=(-3,0,0)),**k}
def level(g=(25,51,13),t=4,**k):
    """the bow lying level, wood below, string above"""
    a=math.radians(t); u=(math.cos(a),math.sin(a),0); return dict(hL=g,eL=(.6,-.6,-.2),wpn=('L',u,(u[1],-u[0],0),0,0),**k)
def r3(b=0,**k): return w3(**{**dict(pel=(0,47-b*.5,0),hR=(3,69-b*.6,14),eR=(-1,-.5,.2),extra=(inhand('R',(-.74,.67,.05),10),),wind=(-3-b*1.3,b*.6,0),ph=1+b),**level((25,51-b*.8,13),4+b),**k})
def run3(fR,fL,pR,pL,pe,w,tw,bx): return w3(yaw=36,hyaw=0,lean=8,twist=30+tw,pel=(0,pe+1,0),fR=fR,fL=fL,pR=pR,pL=pL,tR=8,tL=-8,hL=(32,69+bx*.4,2),eL=(.2,-1,-.1),hR=(5,68+bx*.4,13),eR=(-1,-.1,.3),wpn=('L',(-.10,.99,0),(.99,.10,0),'R',1),wind=(-15,3+w,0),ph=1+pe*.9+w)
RUN3=[run3(*a) for a in(((21,9,5),(-20,14,-4),18,-52,44.5,0,3,-1),((8,6.2,5),(-18,23,-4),0,-78,42.5,2,1,0),((-9,6.5,5),(9,23,-4),-14,-18,46.5,3,-2,2),((-20,14,5),(21,9,-4),-52,18,44.5,0,-4,-1),((-18,23,5),(8,6.2,-4),-78,0,42.5,2,-1,0),((9,23,5),(-9,6.5,-4),-18,-14,46.5,3,2,2))]
A31=[w3(yaw=80,hyaw=-46,pel=(0,45,0),fR=(-12,6.2,3),fL=(12,6.2,-1),hL=(27,58,8),eL=(.4,-.9,0),hR=(8,60,14),eR=(-1,-.3,.2),wpn=('L',(.42,.90,0),(.90,-.42,0),'R',1),wind=(-3,1,0)),
 w3(yaw=80,hyaw=-46,pel=(-1,44,0),fR=(-13,6.2,3),fL=(13,6.2,-1),lean=2,hL=(35,60,2),eL=(.2,-1,-.2),hR=(-5,58,12),eR=(-1,.1,.1),wpn=('L',(.10,.99,0),(.99,.02,0),'R',1),wind=(-1,-1,0)),
 w3(yaw=80,hyaw=-46,pel=(0,44,0),fR=(-13,6.2,3),fL=(13,6.2,-1),lean=2,hL=(36,60,2),eL=(.2,-1,-.2),hR=(-19,60,10),gR='open',aR=(-.9,.2,.2),eR=(-1,.1,.1),wpn=('L',(.36,.93,0),(.93,-.36,0),0,0),extra=(flying((53,61,0),(1,.03,0)),),wind=(-14,5,0)),
 w3(yaw=80,hyaw=-46,pel=(0,45,0),fR=(-13,6.2,3),fL=(13,6.2,-1),lean=1,hL=(34,57,4),eL=(.2,-1,-.2),hR=(-22,64,10),gR='flat',aR=(-.9,.5,.1),eR=(-1,.1,.1),wpn=('L',(.78,.62,0),(.62,-.78,0),0,0),wind=(-9,5,0)),r3(1)]
def swap(**k): return w3(**{**dict(yaw=-80,hyaw=58,pel=(-1,44,0),fR=(13,6.2,2),fL=(-14,6.2,-2),tR=34,tL=-6,lean=0,hR=(37,70,-1),eR=(.2,-1,.1),brow='angry',eyes='open'),**k})
A32=[w3(yaw=30,hyaw=0,pel=(0,46,0),fR=(-6,6.2,6),fL=(10,6.2,-5),hL=(21,72,-10),gL='open',aL=(.5,.8,0),eL=(.3,-1,-.2),hR=(23,66,12),gR='open',aR=(.8,.5,0),eR=(-.2,-1,.3),wpn=((33,82,0),(-.34,.94,0),(.94,.34,0),0,0),wind=(-4,2,0)),
 swap(hL=(-3,78,-9),eL=(-1,.2,-.2),wpn=('R',(0,1,0),(1,0,0),'L',1),wind=(4,2,0),flare=1.15),
 swap(hL=(-22,76,-7),gL='open',aL=(-.8,.5,-.1),eL=(-.9,.1,-.2),wpn=('R',(.14,.99,0),(.99,-.14,0),0,0),extra=(flying((55,72,-1),(1,0,0)),),wind=(-14,5,0)),
 swap(hL=(-25,70,-7),gL='open',aL=(-.8,.2,-.1),eL=(-.9,.1,-.2),wpn=('R',(.30,.95,0),(.95,-.30,0),0,0),eyes='half',brow='flat',wind=(-8,3,0)),
 w3(yaw=20,hyaw=0,pel=(0,46,0),fR=(5,6.2,6),fL=(-6,6.2,-5),hR=(26,58,10),eR=(-.1,-1,.3),hL=(24,60,-4),eL=(.3,-1,-.2),wpn=('R',(.74,.67,0),(.67,-.74,0),0,0),wind=(-6,4,3),flare=1.2),r3(1)]
def fan(tail,ang=(11,0,-11)):
    def f(S,j):
        for a in ang: c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); arrow(S,A(*tail)+A(c,s*1.5,0)*9,A(c,s,0),lay='fx')
    return f
def three(d=(1,0,0),back=6,spread=8):
    def f(S,j):
        b=math.degrees(math.atan2(d[1],d[0]))
        for a in(spread,0,-spread): c,s=math.cos(math.radians(a+b)),math.sin(math.radians(a+b)); arrow(S,j.wr[1]-A(c,s,0)*back,A(c,s,0))
    return f
CANT=(0,.60,.80)
A33=[w3(yaw=60,hyaw=-20,twist=26,pel=(-2,41,0),fR=(-14,6.2,4),fL=(12,6.2,-3),lean=4,hR=(-22,60,10),eR=(-1,0,.1),extra=(three((-.75,.66,0),8,14),),**level((22,48,14),-8),wind=(-2,0,0)),
 w3(yaw=-66,hyaw=20,pel=(1,44,0),fR=(8,6.2,3),fL=(-6,9,-3),pL=-30,tR=20,tL=0,lean=4,hR=(18,62,-14),eR=(.8,-.6,-.2),extra=(three((.8,.6,0),8,14),),hL=(-22,60,12),eL=(-.7,-.7,.2),wpn=('L',(-.97,.10,.22),(.10,.97,0),0,0),wind=(9,10,8),flare=1.9),
 w3(yaw=82,hyaw=-46,pel=(1,38,0),fR=(-19,6.2,4),fL=(20,6.2,-2),lean=6,hL=(38,61,4),eL=(.2,-1,-.1),hR=(-2,63,12),eR=(-1,.1,.1),wpn=('L',CANT,(1,0,0),'R',0),extra=(three((1,.0,0),1,7),),brow='angry',eyes='open',wind=(-10,9,4),flare=1.5),
 w3(yaw=82,hyaw=-46,pel=(2,38,0),fR=(-19,6.2,4),fL=(20,6.2,-2),lean=6,hL=(38,61,4),eL=(.2,-1,-.1),hR=(-20,66,10),gR='open',aR=(-.9,.4,.1),eR=(-1,.1,.1),wpn=('L',CANT,(1,0,0),0,0),extra=(fan((50,62,3)),),brow='angry',eyes='open',wind=(-20,8,0),flare=1.3),
 w3(yaw=82,hyaw=-46,pel=(2,38.5,0),fR=(-19,6.2,4),fL=(20,6.2,-2),lean=4,hL=(37,60,6),eL=(.2,-1,-.1),hR=(-24,63,10),gR='flat',aR=(-.9,.2,.1),eR=(-1,.1,.1),wpn=('L',(.55,.40,.73),(.8,-.55,-.2),0,0),wind=(-11,8,0)),r3(1)]
FLOAT=dict(yaw=60,hyaw=-26,pel=(-6,58,0),lean=-40,fL=(26,46,-4),fR=(15,33,5),pL=4,pR=-30,kL=(.7,1,0),kR=(.9,.6,.1),hpitch=-20,eyes='open',brow='angry')
AIR3=[w3(**{**FLOAT},hL=(14,64,-2),eL=(-.2,-1,-.1),hR=(-26,84,11),eR=(-.8,.6,.1),wpn=('L',(.50,.86,0),(.86,-.50,0),'R',1),wind=(-13,4,0)),
 w3(**{**FLOAT,'pel':(-7,59,0)},hL=(14,65,-2),eL=(-.2,-1,-.1),hR=(-38,92,9),gR='open',aR=(-.8,.6,0),eR=(-.8,.6,.1),wpn=('L',(.62,.78,0),(.78,-.62,0),0,0),extra=(flying((28,57,-1),(.86,-.50,0)),),wind=(-10,14,0)),
 w3(**{**FLOAT,'pel':(-7,59,0),'lean':-40,'fL':(25,42,-3),'fR':(11,31,5),'hpitch':-18,'eyes':'half'},hL=(15,68,-2),eL=(-.2,-1,-.1),hR=(-39,86,9),gR='flat',aR=(-.9,.3,0),eR=(-.8,.6,.1),wpn=('L',(.86,.50,0),(.50,-.86,0),0,0),wind=(-14,7,0))]
ENTER3=[w3(yaw=-40,hyaw=0,pel=(0,47.2,0),fR=(6,6.2,4),fL=(-7,6.2,-3),tR=6,tL=-10,hR=(16,46,8),eR=(.2,-.6,.3),gR='open',aR=(.2,-1,0),hL=(-15,52,-6),eL=(-.6,-.6,-.3),wpn=('L',(-.98,.18,-.05),(-.18,-.98,0),0,0),eyes='shut',wind=(-8,2,0)),
 w3(yaw=62,hyaw=-10,hR=(14,76,16),eR=(-.4,-1,.3),gR='open',aR=(.5,.9,.1),extra=(lambda S,j: arrow(S,A(28,140,6),A(-.18,-.98,0),lay='weapon'),),**level((24,50,8),2),eyes='shut',wind=(-6,3,0)),
 w3(yaw=66,hyaw=-16,hR=(15,72,15),eR=(-.6,-1,.3),extra=(inhand('R',(.10,-.99,0),24),),**level((24,50,8),3),eyes='half',wind=(-3,3,0)),r3(0)]
def lute(pull=(9,64,16),b=0,**k):
    """the bow across him like an instrument, one finger on the string"""
    return w3(**{**dict(yaw=68,hyaw=-24,hR=pull,eR=(-1,-.4,.2),gR='two',aR=(.4,-.7,.2),hL=(25,51,13),eL=(.6,-.6,-.2),wpn=('L',(.995,.10,0),(.10,-.995,0),0,0),hpitch=-8,eyes='down',wind=(-3-b,b*.5,0)),**k})
WAIT3=[lute((7,68,17)),lute((9,71,17),1,gR='open',aR=(.5,.8,.1),htilt=9,hpitch=-4,eyes='shut'),lute((-1,68,17),1.5,htilt=4),lute((1,72,17),1,gR='open',aR=(.4,.9,.1),htilt=12,hpitch=-6,eyes='shut',mouth='smile')]
GUARD3=[w3(yaw=64,hyaw=-26,pel=(-3,42,0),fR=(-15,6.2,4),fL=(11,6.2,-3),lean=-2,hL=(11,95,-10),eL=(.7,-.4,-.1),gL='fist',wpn=('L',(.985,-.17,0),(.17,.985,0),0,0),hR=(-15,49,-4),eR=(-1,.1,-.2),eyes='open',brow='flat',wind=(-3,1,0)),
 w3(yaw=64,hyaw=-26,pel=(-7,37,0),fR=(-20,6.2,4),fL=(8,6.2,-3),lean=-8,hL=(6,86,-10),eL=(.8,-.4,-.1),gL='fist',wpn=('L',(.96,-.28,0),(.28,.96,0),0,0),hR=(-21,46,2),gR='open',aR=(-.6,-.7,.1),eR=(-1,.1,-.2),eyes='shut',brow='sad',mouth='grit',wind=(8,5,0))]
MORN=[w3(yaw=80,hyaw=-46,pel=(0,47,0),hpitch=14,hL=(18,95,6),eL=(.8,-.5,0),hR=(-3,99,11),eR=(-.9,-.3,.2),extra=(three((.95,.30,0),2,7),),wpn=('L',(-.36,.93,0),(.93,.36,0),0,0),eyes='shut',wind=(-3,1,0)),
 aim(40,(7,72,0),lean=-5,hpitch=12,hR=(12,82,11),brow='flat',eyes='open',wind=(-5,4,0)),
 loosed(40,(7,72,0),fly=10,back=(-23,70,10),lean=-5,hpitch=12,brow='flat',eyes='open',wind=(-14,8,0),flare=1.2),
 loosed(0,(9,69,0),pel=(1,43,0),fR=(-17,6.2,3),fL=(17,6.2,-1),fly=10,tip=16,back=(-22,74,10),brow='flat',eyes='open',wind=(-16,5,0),flare=1.2),
 aim(-8,(6,50,0),**KN,wind=(-4,8,0),brow='flat',eyes='open',flare=1.2),
 loosed(-8,(6,50,0),fly=14,tip=20,back=(-22,57,9),**KN,brow='flat',eyes='half',wind=(-16,8,0),flare=1.3),
 w3(yaw=72,hyaw=-24,hR=(3,68,13),eR=(-1,-.4,.2),gR='flat',aR=(.8,.4,-.2),**level((24,52,10),6),hpitch=-16,lean=6,eyes='shut',mouth='smile',wind=(-6,6,0))]
def alone(up=(.0,1,0),x=36,y=53): u=nrm(A(*up)); return dict(wpn=((x,y,2),tuple(u),(u[1],-u[0],0),0,0))
WIN3=[w3(yaw=64,hyaw=-24,hL=(29,60,2),eL=(.3,-1,-.1),hR=(-3,66,14),eR=(-1,-.4,.2),gR='flat',aR=(.8,.4,-.2),wpn=('L',(.0,1,0),(1,0,0),0,0),wind=(-3,1,0)),
 w3(yaw=60,hyaw=-20,pel=(-7,47,0),fR=(-15,6.2,4),fL=(0,6.2,-3),hL=(14,66,2),eL=(.3,-1,-.1),gL='open',aL=(.9,.4,0),hR=(-10,66,14),eR=(-1,-.4,.2),gR='flat',aR=(.8,.4,-.2),mouth='small',eyes='open',brow='up',wind=(-4,2,0),**alone((.03,1,0))),
 w3(yaw=48,hyaw=-6,pel=(-14,45,0),fR=(-20,6.2,5),fL=(-3,6.2,-4),lean=44,hpitch=-16,hR=(5,57,10),eR=(-.8,-.4,.6),gR='flat',aR=(.3,.9,-.2),hL=(-22,54,-10),eL=(-.5,.6,-.4),gL='flat',aL=(-.9,-.1,0),eyes='shut',mouth='smile',wind=(-3,3,0),**alone((-.32,.95,0),37,51)),
 w3(yaw=66,hyaw=-20,pel=(-7,47,0),fR=(-14,6.2,4),fL=(1,6.2,-3),hL=(21,60,3),eL=(.4,-1,0),gL='flat',aL=(.9,.2,.2),hR=(-22,48,-3),eR=(-1,.1,-.3),eyes='happy',mouth='smile',wind=(-5,2,0),**alone((-.16,.99,0),27,53))]
RC,LC=(-7,6.2,3),(8,6.2,-2)
st(RUN3,1,fR=(6,6.2,5)); st(RUN3,4,fL=(6,6.2,-4))
ENTER3[0]=sh(ENTER3[0],15)
for i_ in range(4): A31[i_]=sh(A31[i_],-2,fR=(-15,6.2,3),fL=LC)
A32[0]=up(A32[0],5,fR=(-5,12.5,6),fL=(9,15,-5),pR=-24,pL=-30); A32[4]=up(A32[4],5,fR=(4,14,6),fL=(-5,12,-5),pR=-26,pL=-24)
st(A33,0,fR=(-14,6.2,4),fL=LC,pel=(-4,41,0)); A33[1]=up(sh(A33[1],-5),4,fR=(3,13,3),fL=(-11,15,-3),pR=-24)
for i_ in(2,3,4): A33[i_]=sh(A33[i_],-12)
for i_ in(1,2): MORN[i_]=sh(MORN[i_],-3,fR=(-14,6.2,3),fL=(8,6.2,-1))
MORN[3]=sh(MORN[3],-9)
for i_ in(4,5): MORN[i_]=sh(MORN[i_],-8)
st(GUARD3,0,fL=LC); st(GUARD3,1,fR=(-15,6.2,4),fL=LC,pel=(-6,37,0))
st(WIN3,1,fR=(-18,6.2,4),fL=LC,pel=(-6,46.4,0)); st(WIN3,2,fR=(-18,6.2,5)); st(WIN3,3,fR=(-18,6.2,4),fL=(-3,6.2,-3),pel=(-10,46.6,0))
STYLE3=[('Entrance, the arrow comes home',ENTER3,'20 10 14 8'),('Ready, the bow lies level',[r3(0),r3(1),r3(1.8),r3(1)],'18 18 18 18'),('Waiting, plays her string',WAIT3,'14 34 14 40'),('Run, aiming as he goes',RUN3,'5 5 5 5 5 5'),
 ('Attack 1, from the hip',A31,'4 7 3 16* 5'),('Attack 2, changes hands',A32,'6 9 3 16 4* 5'),('Attack 3, turns right round, three arrows',A33,'5 5 10 3 20* 5'),('Air attack, sitting on the air',AIR3,'8 3 16*'),('Three Good Mornings',MORN,'24 10 12 14 8 24* 24'),('Guard, and struck',GUARD3,'held 10'),('Victory, they bow to each other',WIN3,'14 20 34 40')]

# ---------------------------------------------------------------- style 1 and town: his first poses from tor_acts.py with the feet put right
def style1():
    R={n:(list(P),t) for n,P,t in BATTLE}; f=lambda k:[v[0] for n,v in R.items() if n.startswith(k)][0]; a,b=(-11,6.2,3),(11,6.2,-1)
    e=f('Entrance'); e[0]=sh(e[0],17); st(e,1,fR=a,fL=(11,6.2,-3))
    r=f('Run'); st(r,1,fR=(6,6.2,5)); st(r,4,fL=(6,6.2,-4))
    q=f('Attack 2'); q[:4]=[sh(p,-5) for p in q[:4]]
    st(f('Guard'),1,fL=(11,7,-1)); st(f('Getting'),0,fL=(11,6.2,-4)); l=f('Low'); st(l,0,fL=(11,6.2,-4)); st(l,1,fL=(11,6.2,-4))
    return [(n,*R[n]) for n,_,_ in BATTLE]
def town1():
    Z_[:]=[12,5,-2,-9,-8,2]; Y={'down':90,'half turned':42,'side':4,'half away':-45,'up':-90}
    return [(n,walk(Y[n.split('alk')[1].strip(', ')],0 if n.startswith('No bow') else 1) if 'alk ' in n or 'alk,' in n else P,t) for n,P,t in TOWN]
STYLE1,TOWN1=style1(),town1()
def sheetpic(R,path,title,colour=(140,34,42)):
    """labelled sheet: every drawing takes only the room it needs, so long rows are never cut off"""
    from out import T,B_,NOTE; from PIL import ImageDraw
    k,W_,gap=2,1960,14; X=[]; L=Image.new('RGB',(W_,9000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),title,font=T(52),fill=colour); d.text((42,86),NOTE,font=B_(22),fill=(90,62,48)); x,y=40,132; line=[]; far=900
    def flush():
        nonlocal x,y,line
        if not line: return
        h=max(e[3] for e in line); base=y+h
        for x0,n,F,_,w,t in line:
            d.line((x0,base-8*k,x0+w,base-8*k),fill=(222,208,176),width=2); xx=x0
            for a,b in F: c=a.crop((b[0],b[1],b[2],CH_-6)); c=c.resize((c.width*k,c.height*k),0); L.paste(c,(xx,base-c.height),c); xx+=c.width+gap*k
            d.text((x0,base+6),n,font=T(28),fill=(67,38,31)); d.text((x0,base+40),'  ·  '.join(t.replace('hold','held').split()),font=B_(20),fill=(110,80,62))
        y=base+92; x=40; line=[]
    CH_=SIZE[1]
    for n,F,t in R:
        F=[Image.fromarray(a) for a in F]; F=[(a,a.getbbox()) for a in F]; w=sum((b[2]-b[0])*k for _,b in F)+gap*k*(len(F)-1); w2=max(w,d.textlength(n,font=T(28)),d.textlength('  ·  '.join(t.split()),font=B_(20)))+56
        if x+w2>W_+20 and line: flush()
        line.append((x,n,F,max((CH_-6-b[1])*k for _,b in F),w,t)); x+=int(w2); far=max(far,x-56)
        assert w<W_-60,(n,w)
    flush(); L.crop((0,0,min(W_,far+40),y)).save(path); print(path,y)
def makeall(shot_,rows,folder,pics,colour=(140,34,42)):
    """engine files through the shared maker, then our own labelled sheets. pics: (file, title, row numbers)"""
    import out; RR=out.make(shot_,rows,folder,[],colour)
    for f,t,ids in pics: sheetpic([(rows[i][0],RR[rows[i][0]][0],rows[i][2]) for i in ids],f'{folder}/{f}.png',t,colour)
def three(path):
    """his three stances side by side, in colour and in black, with the best drawing of each blow"""
    import tor_acts as K,tor
    from out import T,B_; from PIL import ImageDraw
    g=lambda R,k,i:[r[1] for r in R if r[0].startswith(k)][0][i]
    rows=[('1  Careful','The bow in front of him, an arrow on the string',[g(STYLE1,'Ready',0),g(STYLE1,'Attack 1',2),g(STYLE1,'Attack 2',2),g(STYLE1,'Attack 3',1),g(STYLE1,'Run',0),g(STYLE1,'Victory',3)]),
          ('2  Trusting','The bow behind him, the arrow out like a sword',[g(STYLE2,'Ready',0),g(STYLE2,'Attack 1',2),g(STYLE2,'Attack 2',2),g(STYLE2,'Attack 3',1),g(STYLE2,'Run',0),g(STYLE2,'Victory',2)]),
          ('3  Together','The bow level, the arrow at his heart',[g(STYLE3,'Ready',0),g(STYLE3,'Attack 1',2),g(STYLE3,'Attack 2',2),g(STYLE3,'Attack 3',2),g(STYLE3,'Run',0),g(STYLE3,'Victory',2)])]
    k=2; D=Image.new('RGB',(3200,2400),(240,230,206)); d=ImageDraw.Draw(D); d.text((40,22),'Torquil, three fighting styles',font=T(52),fill=(140,34,42)); y=112; W_=0
    for n,note,L in rows:
        F=[Image.fromarray(shot(p)) for p in L]; bot=SIZE[1]-8; H_=max(((bot-a.getbbox()[1])*(3 if i==0 else k)) for i,a in enumerate(F)); x=40
        for i,a in enumerate(F):
            b=a.getbbox(); c=a.crop((b[0],b[1],b[2],bot)); z=3 if i==0 else k; e=c.resize((c.width*z,c.height*z),0)
            D.paste(e,(x,y+H_-e.height),e); x+=e.width+26
            if i==0: m=c.resize((int(c.width*2),int(c.height*2)),0).getchannel('A'); q=Image.new('RGBA',m.size,(24,20,24,255)); q.putalpha(m); D.paste(q,(x,y+H_-q.height),q); x+=q.width+44
        W_=max(W_,x); y+=H_; d.line((40,y,x-26,y),fill=(222,208,176),width=2); d.text((40,y+8),n,font=T(36),fill=(67,38,31)); d.text((300,y+18),note,font=B_(24),fill=(110,80,62)); y+=80
    D.crop((0,0,W_+14,y)).save(path); print(path,W_,y)
if __name__=='__main__':
    import sys; O_='scratch/w/s3/out/'
    if sys.argv[1]=='1': n=len(STYLE1); makeall(shot,STYLE1+TOWN1,O_+'torquil',[('sheet_torquil_in_battle','Torquil, in battle',range(n)),('sheet_torquil_in_town','Torquil, in town',range(n,n+len(TOWN1)))])
    if sys.argv[1]=='2': makeall(shot,STYLE2,O_+'torquil/style-2',[('sheet_torquil_style_2_trusting','Torquil, style 2: trusting',range(len(STYLE2)))])
    if sys.argv[1]=='3': makeall(shot,STYLE3,O_+'torquil/style-3',[('sheet_torquil_style_3_together','Torquil, style 3: together',range(len(STYLE3)))])
    if sys.argv[1]=='three': three(O_+'torquil/torquil_three_styles.png')
