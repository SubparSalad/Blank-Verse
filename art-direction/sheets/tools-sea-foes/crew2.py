"""The rest of the pirate crew: the topman, who lives in the rigging and cannot keep still, and the galley cook, who brought the pot lid. Both adults."""
from crew import *
MUST=cloth('3a2408 6a4410 9c6c18 cc9a2c ecc454 fadc88',.07,2,bias=.04); RED=cloth('3c0c10 7a1a1c b02c28 da4c38 f88460',.08,5,bias=.06); DUSK=cloth('12101c 221e34 38304e 524872 766c96',.08,3); OLIVE=cloth('1c2010 343c1a 505a28 737e3c 9aa45c c2ca88',.07,4); COPPER=Mat('3a140a 6e2a10 a4481a d26c2c ee9a58 ffd0a0',bias=.05,gloss=.5); BRWN=cloth('1c100c 32201a 4c3326 6a4a36 8c6a4e',.08,6); GING=Mat('4a1c0c 80360e b45a18 dc8432 f4ae58',bias=.05); CROP=Mat('140c0c 281c1a 42302a 5e463a',bias=.03)
def dirn(v): return nrm(A(*v))
# ---------------------------------------------------------------- the topman: small, wiry, barefoot, a red kerchief with long tails, two belaying pins
def pin(n,g,d):
    """a belaying pin held at g, business end along d"""
    d=nrm(d); f=bone(n,g-d*5,g+d*10)[0]; f.ell((-.4,0,0),2.3,WOOD,.3); f.cone((0,0,0),(8,0,0),1.45,1.5,WOOD,.4); f.cone((7.5,0,0),(10,0,0),2.9,2.9,WOOD,.6); f.cone((10,0,0),(18,0,0),2.7,2.2,WOOD,.6); f.cone((8.6,0,0),(9.6,0,0),3.3,3.3,IRON)
class Top(Folk2):
    sk='tan'; coat=MUST; bare=True; capsl=True; pant=DUSK; glove=None; belt=TICK; buckle=BRASS; tail=None; brow=(30,16,14); eye=(56,36,24); loose=.94; hs=2.3; ar=.90; lr=.86; chest=(5.4,7.6,7.4); waist=(4.7,7.0,5.8); bstrap=False; cap=None; sole=None; bs=.86
    k=.88; locals().update({a:b for a,b in sized(.88,hipw=4.2,shw=7.4).items()})
    def __init__(s): super().__init__(); s.boot=s.skin
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); w=s.lr; n.cone(hip,kn,5.6*w,4.6*w,DUSK,2.2,g); n.cone(kn,kn*.72+ank*.28,4.8*w,4.4*w,DUSK,2.2,g); n.cone(kn*.72+ank*.28,ank,3.0*w,2.2*w,s.skin,1.4); n.cone(kn*.72+ank*.28,kn*.66+ank*.34,4.7*w,4.7*w,TICK,.4)
        F=footframe(n,ank,toe,pitch); b=n.grp(); F.ell((.2,-1.2,0),(2.8,3.0,2.6),s.skin,1.4,b); F.ell((3.4,-3.0,0),(5.0,2.0,2.8),s.skin,1.4,b); [F.ell((7.8-abs(t)*.5,-3.6,t*1.3),(1.1,1.0,.8),s.skin,.3,b) for t in(-1,0,1)]
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.2,1.0,0),(6.7,6.8,6.5),CROP,1.2,g); H.ell((-.8,3.4,0),(7.4,5.6,7.0),RED,1.0,g); H.cone((1.6,3.4,0),(1.2,2.6,0),7.2,7.2,RED,.4); H.ell((-7.4,3.0,0),2.9,RED,.6)
        wd=H.R.T@A(*q['wind'])
        for z,dn in((1.6,-2),(-1.6,3)): a=A(-8,3,z); b=a+A(-7,dn,z*.6)+wd*.6; c=a+A(-13,dn*2-3,z*1.4)+wd*1.5; H.sheet([[a+A(0,1.8,0),b+A(0,2.4,0),c+A(0,.6,0)],[a+A(0,-1.6,0),b+A(0,-2.0,0),c+A(0,-.8,0)]],.55,RED)
        H.ring((1.0,-3.0,6.4),(0,0,1),1.5,.45,BRASS)
    def gear(s,B,W,q):
        o=q['belt']; wd=o.R.T@A(*q['wind']); o.sheet([[A(-4,0,6.4),A(.4,0,7.4)],[A(-6,-6,8)+wd*.2,A(-1.4,-7,8.6)+wd*.2],[A(-9,-12,8.4)+wd*.6,A(-4,-14,9)+wd*.6]],.6,TICK)
        # a coil of line across the chest
        for k in(0,1): B.ring((.4,16.6+k*1.4,0),(.0,.72,.70),7.6,.85,ROPE,1.0,.35)
    def extra(s,n,q):
        for sd,key in(('R','pinR'),('L','pinL')):
            if q.get(key) is not None: pin(n,q['w'+sd],A(*q[key]))
        if q.get('drop'):
            for x,z,d in((14,24,(1,0,.35)),(26,4,(.8,0,-.6))): pin(n,A(x*s.k,2.6,z*s.k),dirn(d))
# ---------------------------------------------------------------- the galley cook: round, ginger bearded, a knotted pudding cloth on his head, a copper lid and a ladle
SOUP=Mat('6a2c08 a85410 dc8420 f8b840',bias=.12)
def ladle(n,g,d):
    d=nrm(d); f=bone(n,g-d*6,g+d*24,(0,1,0) if abs(d[1])<.8 else (-1,0,0))[0]; f.cone((0,0,0),(23,0,0),1.25,1.35,STEEL); f.ring((-2,0,0),(0,0,1),2.0,.6,STEEL); f.cone((22,0,0),(25,-3.0,0),1.3,1.5,STEEL)
    f.ell((27.6,-4.0,0),(5.2,3.6,5.2),STEEL,.4); f.ring((27.6,-2.2,0),(0,1,0),4.6,.9,STEEL); f.ell((27.6,-1.6,0),(4.0,1.0,4.0),SOUP,.2)
def lid(n,c,nx):
    nx=nrm(nx); up=A(0,1,0) if abs(nx[1])<.9 else A(1,0,0); R=frame(nx,up); F=n.at(c,R); F.disc((0,0,0),(1,0,0),13.0,1.3,COPPER); F.ring((1.2,0,0),(1,0,0),12.2,1.0,BRASS); F.ell((.6,0,0),(2.6,9.0,9.0),COPPER,.5); F.ring((3.0,0,0),(1,0,0),6.0,.6,BRASS); F.ell((4.4,0,0),2.6,WOOD,.3)
class Cook(Big):
    sk='fair'; coat=OLIVE; sleeve=OLIVE; cuff=TICK; pant=BRWN; boot=Mat('17100d 2b1d17 45301f 5f452c 7c5d3e'); glove=None; belt=LEATHER; buckle=BRASS; tail=None; brow=(150,70,28); eye=(60,44,32); loose=1.22; hs=2.8; ar=1.28; lr=1.12; bs=1.08; chest=(8.6,9.2,11.4); waist=(10.0,9.0,12.0); hw=1.45; bw=1.06; nk=1.5; belly=2.2
    k=1.02; locals().update({a:b for a,b in sized(1.02,hipw=6.2,shw=11.2,thigh=16.4,shin=15.8).items()})
    def hat(s,H,q):
        g=H.grp(); H.ell((-.6,1.0,0),(6.9,6.6,6.8),s.facem,1.0,g); H.ell((-1.2,5.2,0),(7.4,4.4,7.0),CANV,.8); H.ell((-2.4,9.0,0),(4.6,3.6,4.6),CANV,1.2); [H.chain([A(-2.6,11,z),A(-2.8,14.6,z*2.6),A(-3.4,16.0,z*4.2)],[2.6,1.8,.7],CANV,.5) for z in(1,-1)]; H.cone((-2.6,11.6,0),(-2.7,12.6,0),2.4,2.4,RED,.3)
        r=np.random.default_rng(9); b=H.grp(); H.ell((2.8,-5.4,0),(5.6,4.2,5.8),GING,1.2,b)
        for i in range(9): a=(i-4)/4; H.chain([(5.6-abs(a)*2.8,-5.8,a*5.2),(6.4-abs(a)*3.0,-9.0,a*5.0),(5.6-abs(a)*2.8,-11.4+abs(a)*2.4+r.uniform(-.5,.5),a*3.8)],[2.5,2.0,.5],GING,.6,b)
        [H.curve([(8.2,-3.0,0),(8.0,-3.2,2.4*z),(6.2,-4.8,5.6*z),(5.4,-3.6,6.8*z)],1.5,.4,GING,6) for z in(1,-1)]
    def gear(s,B,W,q):
        o=q['belt']; wd=o.R.T@A(*q['wind']); G=[]
        for i in range(5):
            t=i/4; row=[]
            for a in np.linspace(-78,78,9):
                r=math.radians(a); e=A(math.cos(r),0,math.sin(r)); row.append(A(e[0]*(11.0+t*2.2),-t*17,e[2]*(11.6+t*2.0))+wd*t**1.5*.5)
            G.append(row)
        o.sheet(G,.7,TICK,.5)
        # red neckerchief, knot and tails
        B.ring((1.0,27.6*s.k,0),(.14,1,0),4.8,1.8,RED,1.25,1,x=(0,0,1)); B.ell((6.6,25.6*s.k,0),2.2,RED); wd2=B.R.T@A(*q['wind'])
        for z in(1,-1): a=A(6.8,25.0*s.k,z); B.chain([a,a+A(3,-5,z*2.4)+wd2*.2,a+A(2,-10,z*3.6)+wd2*.5],[2.2,1.8,.4],RED,.4)
    def weapon(s,n,q,g,d,u): ladle(n,g,d)
    def extra(s,n,q):
        c=q.get('lid')
        if c is None: return
        if c=='hand': lid(n,q['wL']+dirn(q.get('ln',(1,0,.6)))*2.6,dirn(q.get('ln',(1,0,.6))))
        else: lid(n,A(*c)*s.k,dirn(q.get('ln',(0,1,0))))
# ---------------------------------------------------------------- rows
def tumble(p,a,py,px=0):
    """the whole pose turned head over heels in the picture plane about the hips"""
    q=dict(p); c=A(0,p['pel'][1],0); c2=A(px,py,0); M=rz(a); rot=lambda v:tuple(M@(A(*v)-c)+c2)
    for k in('fR','fL','hR','hL'): q[k]=rot(q[k])
    for k in('eR','eL','pinR','pinL','kR','kL'):
        if q.get(k) is not None: q[k]=tuple(M@A(*q[k]))
    q['pel']=(px,py,0); q['roll']=a; return q
CT=dict(size=(196,168),foot=(92,18)); CC=dict(size=(236,176),foot=(108,20))
def T_(pel,fR,fL,hR,hL,pa,pb,lean=14,twist=6,face='shut',wind=(-3,0,0),**k):
    d=dict(pel=pel,fR=fR,fL=fL,hR=hR,hL=hL,pinR=pa,pinL=pb,lean=lean,twist=twist,face=face,wind=wind,eR=(-.8,-.3,.7),eL=(-.5,-.6,-.7)); d.update(k); return d
def top_rows():
    D=lambda p:Top().shot(p,**CT)
    idle=[T_((-1,35-b,0),(-11,6,9),(9,6,-7),(-3,53-b*1.5,13),(15,42-b,-9),(-.75,.66,.1),(.92,.38,0),lean=16+b*2,hyaw=8,wind=(-3-b*1.5,b*.5,0)) for b in(0,1.2,2.4,1.0)]
    tk=T_((0,40,0),(-2,4,6),(3,6,-6),(5,80,11),(5,80,-11),(.3,1,0),(.3,1,0),lean=4,twist=0,yaw=24,kR=(1,0,.2),kL=(1,0,-.2),wind=(-5,0,0),face='shout')
    mv=[T_((0,29,0),(-11,6,8),(8,6,-6),(18,42,12),(18,42,-10),(1,.2,0),(1,.2,0),lean=46,twist=0,yaw=28),
        T_((1,31,0),(-18,8,7),(-4,15,-6),(21,5,11),(23,5,-9),(1,0,.3),(1,0,-.3),lean=88,twist=0,yaw=26,hpitch=34,pR=-40,pL=-40),
        tumble({**tk,'hR':(7,81,12),'hL':(7,81,-12)},-180,41,1),
        tumble({**tk,'fR':(-8,10,6),'fL':(6,7,-6),'hR':(10,70,12),'hL':(10,70,-12)},-285,37,2),
        T_((2,24,0),(-9,6,8),(13,6,-6),(14,30,14),(16,32,-12),(.9,.2,.3),(.9,.2,-.3),lean=36,yaw=30,face='angry',wind=(-4,8,0)),
        T_((0,39,0),(-9,7,8),(9,12,-6),(8,58,15),(4,54,-14),(.5,.85,0),(-.6,.8,0),lean=4,yaw=30,wind=(-2,-6,0))]
    w1=[T_((-4,28,0),(-13,6,9),(9,6,-7),(2,38,15),(10,42,-9),(.9,-.3,.2),(.9,.4,-.2),lean=30,face='angry'),T_((-6,23,0),(-15,6,9),(9,6,-7),(-12,34,15),(-6,36,-12),(-1,-.2,.1),(-1,-.2,-.1),lean=38,face='angry'),T_((-7,22,0),(-16,6,9),(9,6,-7),(-14,33,15),(-8,36,-12),(-1,-.1,.1),(-1,-.1,-.1),lean=42,face='angry',wind=(3,0,0))]
    a1=[T_((0,50,0),(10,40,7),(-2,30,-6),(-10,72,15),(-4,70,-13),(-.4,.9,0),(-.4,.9,0),lean=-10,kR=(1,.8,0),kL=(1,.4,0),face='shout',wind=(-8,-9,0),yaw=30),
        T_((2,45,0),(33,44,8),(17,32,-6),(-14,62,16),(-10,66,-14),(-1,.3,0),(-1,.3,0),lean=-34,kR=(0,1,0),kL=(.3,.6,0),face='shout',wind=(-17,3,0),yaw=30),
        T_((0,28,0),(-13,6,9),(12,6,-6),(-6,40,17),(16,36,-10),(-.9,.2,0),(1,0,0),lean=28,face='angry',wind=(-6,9,0)),
        T_((-1,35,0),(-11,6,9),(9,6,-7),(-3,53,13),(15,42,-9),(-.75,.66,.1),(.92,.38,0),lean=16)]
    w2=[T_((-2,34,0),(-12,6,9),(10,6,-7),(8,62,8),(10,62,-6),(-.6,.8,0),(.6,.8,0),lean=6,face='angry'),T_((-3,34,0),(-12,6,9),(10,6,-7),(-2,50,26),(12,54,-24),(0,-1,.2),(0,1,-.2),lean=8,face='angry'),T_((-4,31,0),(-14,6,9),(11,6,-7),(-8,66,12),(16,52,-10),(-.9,.45,0),(.9,.45,0),lean=12,face='angry',wind=(2,0,0))]
    a2=[T_((4,30,0),(-13,6,9),(14,6,-6),(24,48,6),(-6,48,-15),(1,-.25,0),(-.8,.6,0),lean=30,twist=-18,face='shout',wind=(-13,4,0)),
        T_((5,31,0),(-13,6,9),(15,6,-6),(-4,62,16),(27,44,-8),(-.9,.45,0),(1,-.1,0),lean=26,twist=20,face='angry',wind=(-12,6,0)),
        T_((6,29,0),(-14,6,9),(16,6,-6),(26,58,7),(4,38,-16),(1,.1,0),(-.6,-.5,0),lean=34,twist=-20,face='shout',wind=(-14,5,0)),
        T_((5,24,0),(-15,6,9),(17,6,-6),(27,20,9),(27,22,-7),(.8,-.6,0),(.8,-.6,0),lean=46,twist=0,face='angry',wind=(-9,10,0))]
    ht=[D(T_((-7,35,0),(-13,6,8),(7,11,-6),(-6,58,22),(14,68,-12),(-.5,.86,0),(.4,.9,0),lean=-24,yaw=48,face='shock',wind=(12,3,0),hpitch=-10)),D(T_((-4,29,0),(-13,6,8),(9,6,-6),(8,34,16),(12,36,2),(.8,-.5,0),(.8,-.5,0),lean=40,face='hurt',wind=(8,6,0)))]
    sit=lambda b:dict(pel=(-6,9,0),fR=(15,4,12),fL=(16,4,-10),hR=(-13,6,17),hL=(10,13,-10),pinR=(1,0,.3),pinL=(.9,.3,-.2),kR=(.2,1,0),kL=(.2,1,0),eR=(-.8,-.2,.7),eL=(-.4,-.6,-.7),lean=-8+b*16,htilt=14-b*28,hpitch=-6+b*8,face='hurt',twist=4,wind=(-1,0,0))
    Y=yields(None); de=[{**Y[0],'wpn':None,'pinR':(.8,.6,.1),'pinL':None},{**Y[1],'wpn':None,'drop':1},{**Y[2],'wpn':None,'drop':1}]
    A1=[D(p) for p in a1]
    return [('Idle','on the balls of his feet',[D(p) for p in idle],'10 9 10 9'),('Move','handsprings',[D(p) for p in mv],'5 5 5 5 5 5'),('Warning 1','winds up low',[D(p) for p in w1],'6 8 14'),('Attack 1','flying kick',A1,'7 12 9 8'),('Warning 2','twirls his pins',[D(p) for p in w2],'6 6 14'),('Attack 2','rain of pins',[D(p) for p in a2],'4 4 4 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(A1[1])],'hold'),('Staggered','sits down hard',[D(sit(b)) for b in(0,1)],'18 18'),('Defeated','gives up, hands where you can see them',[D(p) for p in de],'10 12 hold')]
def C_(pel,fR,fL,hR,hL,ld,lean=4,twist=8,face='shut',wind=(-2,0,0),ln=(.8,.1,.7),lidat='hand',**k):
    d=dict(pel=pel,fR=fR,fL=fL,hR=hR,hL=hL,wpn=('R',ld,(0,0,1)) if ld else None,lid=lidat,ln=ln,lean=lean,twist=twist,face=face,wind=wind,eR=(-.6,-.6,.8),eL=(-.2,-.8,-.8)); d.update(k); return d
def cook_rows():
    D=lambda p:Cook().shot(p,**CC)
    ready=lambda b:C_((-2,36-b*.8,0),(-12,6,11),(10,6,-9),(8,40-b,20),(17,40-b,-9),(.75,.65,.1),lean=4+b,wind=(-2-b,0,0))
    taste=lambda py,hr,ld,hp,ln:C_((-1,py,0),(-11,6,11),(9,6,-9),hr,(11,31,-19),ld,ln=(.3,0,1),lean=ln,hpitch=hp)
    idle=[D(taste(38,(19,42,16),(.6,.8,0),0,3)),D(taste(37.7,(14,44,12),(.3,.95,0),-6,7)),D(taste(37.6,(10,46,9),(.1,.99,0),8,8)),D(taste(38.4,(16,43,14),(.55,.83,0),-2,4))]
    mv=[]
    for i in range(6):
        p=march(i,(15,44,1),(.86,.5,.04),lean=8,wind=(-7,1+(i%3),0)); p.update(hR=(-4+4*math.cos(i*1.05),48,21),hL=(19,42+2*(i%2),-7),eR=(-.6,-.6,.8),eL=(-.2,-.8,-.8),wpn=('R',(-.62,.78,.08),(0,0,1)),lid='hand',ln=(1,.05,.55)); mv.append(D(p))
    w1=[D(C_((-3,36,0),(-13,6,11),(11,6,-9),(2,62,20),(19,42,-8),(.1,1,0),twist=18,face='angry',lean=0)),D(C_((-6,36,0),(-14,6,11),(11,6,-9),(-9,68,19),(21,46,-6),(-.55,.83,0),twist=28,face='angry',lean=-8)),D(C_((-7,35,0),(-15,6,11),(11,6,-9),(-11,66,19),(22,46,-6),(-.75,.66,0),twist=32,face='angry',lean=-10,wind=(2,1,0)))]
    a1=[D(C_((4,32,0),(-18,7,11),(19,9,-8),(18,66,13),(4,40,-20),(.75,.66,0),lean=14,twist=-6,face='shout',wind=(-11,6,0),ln=(.2,0,1))),D(C_((9,27,0),(-21,8,11),(24,6,-8),(33,30,10),(-2,38,-21),(.93,-.36,0),lean=34,twist=-14,face='shout',wind=(-12,9,0),ln=(.2,0,1))),D(C_((8,28,0),(-21,8,11),(24,6,-8),(31,30,10),(-1,39,-21),(.95,-.3,0),lean=30,twist=-12,face='angry',wind=(-7,5,0),ln=(.2,0,1))),D(ready(0))]
    w2=[D(C_((-2,35,0),(-13,6,11),(11,6,-9),(14,42,20),(2,46,-4),(.8,.6,.1),twist=-16,lean=10,face='angry',ln=(.9,.2,.4))),D(C_((-4,31,0),(-15,6,11),(11,6,-9),(17,40,20),(-13,40,8),(.8,.6,.1),twist=-34,lean=16,face='angry',ln=(.2,.3,1),yaw=20)),D(C_((-5,30,0),(-16,6,11),(11,6,-9),(18,40,20),(-18,42,10),(.8,.6,.1),twist=-42,lean=18,face='angry',ln=(0,.45,1),yaw=14,wind=(3,0,0)))]
    a2=[D(C_((3,33,0),(-17,6,11),(17,6,-9),(2,44,22),(28,54,-2),(.3,.95,.1),twist=20,lean=14,face='shout',wind=(-13,5,0),ln=(.15,.95,.3))),D(C_((5,32,0),(-18,7,11),(19,6,-9),(-8,40,22),(24,56,-18),(-.4,.9,.1),twist=34,lean=18,face='shout',wind=(-12,5,0),lidat=None,open='L')),D(C_((3,34,0),(-16,6,11),(17,6,-9),(-4,40,22),(22,58,-18),(-.2,.98,.1),twist=24,lean=8,face='angry',wind=(-5,2,0),lidat=None,open='L')),D(C_((-2,35,0),(-13,6,11),(11,6,-9),(8,40,20),(17,52,-10),(.75,.65,.1),lean=0,face='shut',ln=(1,.2,.4)))]
    peek=lambda b:C_((-6,26-b,0),(-16,6,11),(8,6,-9),(-6,30-b,20),(19,40-b,0),(-.8,.6,0),lean=26+b,twist=2,ln=(1,.06,.30),hpitch=-10+b*4,face='shut' if b<1 else 'angry',yaw=34)
    gd=[D(peek(0)),D(peek(1.6))]
    ht=[D(C_((-8,35,0),(-14,6,11),(9,11,-8),(-4,62,26),(12,58,-24),(-.5,.86,.1),lean=-20,yaw=48,face='shock',wind=(11,3,0),hpitch=-10,ln=(.3,.5,.8))),D(C_((-4,29,0),(-14,6,11),(11,6,-8),(10,30,22),(22,34,-4),(.9,.35,0),lean=34,face='hurt',wind=(8,5,0),ln=(.8,.5,.4)))]
    sit=lambda b:dict(pel=(-6,12,0),fR=(18,5,15),fL=(19,5,-12),hR=(-12,8,23),hL=(10,20,-20),wpn=('R',(.95,0,.3),(0,0,1)),lid=(2,30+b*.0,0),ln=(.1+b*.2-.1,1,0),kR=(.2,1,.3),kL=(.2,1,-.3),eR=(-.8,-.2,.7),eL=(-.4,-.6,-.7),lean=-10+b*14,htilt=14-b*28,hpitch=-6+b*8,face='hurt',twist=4,wind=(-1,0,0))
    def stag(b):
        p=C_((-5,28,0),(-16,6,12),(12,6,-10),(14,22+b,22),(16,24+b,-20),(.9,-.42,.1),lean=22+b*10,twist=4,face='hurt',ln=(.2,.2,1),hpitch=-12+b*10); p['htilt']=12-b*24; return p
    Y=yields(None); de=[{**Y[0],'wpn':((24,20,26),(.8,.5,.1),(0,0,1)),'lid':(26,40,-22),'ln':(.4,.6,.7)},{**Y[1],'wpn':((8,3,28),(1,0,.1),(0,0,1)),'lid':(24,3,-18),'ln':(0,1,0)},{**Y[2],'wpn':((8,3,28),(1,0,.1),(0,0,1)),'lid':(24,3,-18),'ln':(0,1,0)}]
    return [('Idle','tastes the soup',idle,'18 14 16 14'),('Move','behind his lid',mv,'7 7 7 7 7 7'),('Warning 1','raises the ladle',w1,'6 8 14'),('Attack 1','ladle clout',a1,'4 16 8 8'),('Warning 2','winds up the lid',w2,'8 9 14'),('Attack 2','throws the lid and catches it',a2,'5 14 10 10'),('Guard','hides behind the lid',gd,'18 18'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','',[D(stag(b)) for b in(0,1)],'16 16'),('Defeated','gives up, hands where you can see them',[D(p) for p in de],'10 12 hold')]
PIR='New foe, a pirate, fits any story. Free method. # drawings.'
if __name__=='__main__':
    who=[a for a in sys.argv[1:] if a!='x'] or ['top','cook']
    if 'top' in who: run('topman','Topman',PIR,top_rows,CT,how='the crew\'s lookout: small, quick and never still. He gets about in handsprings. A flying kick from a low wind-up, and a quick run of blows with two belaying pins. Beaten, he drops them and puts his hands up.',effects='dust where he lands, a streak behind the kick, small impact stars for the pins.',move=-1.2,fx=480)
    if 'cook' in who: run('galley-cook','Galley Cook',PIR,cook_rows,CC,how='slow, round and hard to hurt from the front. He clouts with a ladle, and throws his pot lid and catches it again. His Guard row hides him behind the lid: go round or wait him out.',effects='the lid in flight out and back, soup drops off the ladle, a ring where the ladle lands.',move=-.8,fx=465)
