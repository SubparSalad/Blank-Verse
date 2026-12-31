"""Upper Half and Lower Half: one marble hero, broken at the belt. The top still thinks he is a hero, the bottom only wants to run."""
from man import *
from ruin import *
MB=lambda s_=0:MARB.w(lambda l,q,n:np.where(cracks(q,.055,s_)<.28,l-.30,np.where((n[:,1]<-.35)&(fbm(q,.2,s_)>.5),l-.16,l+(fbm(q,.3,s_)-.5)*.10)),bias=-.05,gain=.94)
MA,MB2,MC=MB(1),MB(4),MB(7); BRK=Mat('4a4448 77706c a49a8c ccc0a8 e8dec4',pat=lambda l,q,n:l+(fbm(q,.55,2)-.5)*.6,bias=-.02); CLW=Mat('5c5a68 8c8890 bcb6b2 e0d8cc f8f2e4',bias=.06); PNT=Mat('4a1a22 80302e b4503e d67c5c f0b08c',bias=.05)
CLO=PNT.w(lambda l,q,n:(l+(noise(q,.7,3)-.5)*.12,[(fbm(q,.17,5)>.62,CLW)])); LICH=Mat('5a4a18 94802c c8b44c e8dc90',bias=.05); BRZ=Mat('241810 4c3018 86582a bc8840 e8c078',gloss=.35)
def stain(m): return m
TEALG=Mat('0c505a 167c80 38aca0 a4f0dc',gloss=.4,bias=.1)
class Lower(Man):
    shy=0; thigh=19; shin=18; hipw=5.2; faces=False; base=dict(yaw=40,pel=(0,41,0),fR=(-7,6,6),fL=(6,6,-6),lean=2)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); m=MA if side>0 else MB2; t,L=bone(n,hip,kn); t.cone((0,0,0),(L*.5,0,0),6.4,5.8,m,2,g); t.cone((L*.5,0,0),(L,0,0),5.8,4.3,m,2,g); n.ell(kn+nrm(toe)*1.2,(3.9,4.0,3.7),m,1.4,g); d=ank-kn; n.cone(kn,kn+d*.36-nrm(toe)*1.0,4.0,4.7,m,1.6,g); n.cone(kn+d*.36-nrm(toe)*1.0,ank,4.7,2.7,m,1.6,g)
        F=footframe(n,ank,toe,pitch); g=n.grp(); F.ell((-1.2,-1.6,0),(3.6,3.4,3.0),m,1.4,g); F.ell((4.0,-2.8,0),(6.4,2.5,3.6),m,1.6,g); [F.ell((9.6-abs(i)*.5,-3.5,i*1.35),(1.6,1.3,.95),m,.3,g) for i in(-2,-1,0,1,2)]
        F.box((2.6,-5.2,0),(8.4,.7,4.0),.5,BRZ); F.ring((3.6,-2.6,0),(1,.2,0),3.5,.75,BRZ,1); F.ring((-.4,-1.0,0),(.8,.7,0),3.5,.75,BRZ,1); [n.ring(ank+(kn-ank)*k,kn-ank,3.5+k*2.6,.7,BRZ) for k in(.18,.38)]
    def torso(s,B,W,q):
        w=A(*q['wind']); g=W.grp(); W.ell((0,1,0),(8.0,7.2,8.8),MC,3,g); W.cone((0,3,0),(0,8,0),7.2,7.0,MC,2,g)
        # the break: rough stone, a tilted face with a rim, weeds taking root
        T=W.at((0,11.2,0),rz(-9)@rx(8)); T.disc((0,0,0),(0,1,0),8.0,1.3,BRK,.8); rg=np.random.default_rng(5)
        for i in range(9): a=i*.7; T.ell((6.2*math.cos(a),1.2+rg.uniform(-.8,1.6),6.2*math.sin(a)),(2.5,rg.uniform(1.2,2.8),2.4),BRK,.9)
        for i,(x,z,hh) in enumerate(((-1,2,11),(2,-1.5,14),(-3,-2,9),(3,3.4,8))): e=A(x*1.8+w[0]*.5,hh+3,z*1.8); T.curve([(x,1,z),(x*1.2,hh*.55,z*1.2),e],.7,.5,IVY,5); [T.ell(e+A(1.9*math.cos(t),0,1.9*math.sin(t)),(1.2,.9,1.2),(FLR if i%2 else FLR2),.4) for t in np.linspace(0,5,5)]; T.ell(e+A(0,.6,0),(1.0,1.0,1.0),GOLDY)
        [leaf(T,(x*1.4,2+x%2,x-1),(math.cos(x),.5,math.sin(x)),4.4,IVY) for x in(-3,-1,1,3,4)]
        # rolled cloth at the hips, knotted, with a long carved fold in front and behind
        for k,(y,r) in enumerate(((5.4,8.4),(2.6,9.4))): W.ring((0,y,0),(.10,1,.16*(1 if k else -1)),r,2.0,CLO,1.0)
        N1=W.at((6.6,4.2,6.6)); N1.disc((0,0,0),nrm((.8,0,.7)),3.0,1.0,GILT); N1.disc((.6,0,.5),nrm((.8,0,.7)),1.6,1.0,TEALG)
        for o,u,L,wd in((A(8.2,2.4,3.2),A(1.0,-3,.4),25,6.0),(A(-8.6,2.4,-1.0),A(-1.2,-3,0),24,7.0)):
            o=W.P(o); u=nrm(W.D(u)+w*.16); sd=nrm(np.cross(u,W.D(A(1,0,.3)))); G=[]
            for i in range(6):
                t=i/5; c=o+u*L*t+w*t*t*.9+A(0,-3*t*t,0); G.append([c+sd*wd*(.45+.6*t)*v+W.D(A(1.3,0,0))*(1 if j%2 else -1)*(.4+t) for j,v in enumerate((-1,-.5,0,.5,1))])
            W.S and N(W.S).sheet(G,.9,CLO,.4)
        g=W.grp(); [W.cone((8.4*math.cos(a),3,9.0*math.sin(a)),(9.4*math.cos(a)+w[0]*.12,-8-1.5*math.sin(a*3),10.0*math.sin(a)),2.5,2.4,CLO,1.0,g) for a in np.linspace(.75,2.55,6)]; [W.cone((8.4*math.cos(a),3,9.0*math.sin(a)),(9.4*math.cos(a)+w[0]*.12,-7,10.0*math.sin(a)),2.5,2.4,CLO,1.0,g) for a in np.linspace(-.75,-2.55,6)]
FLR=Mat('7a2c4c b84c70 e888a0 ffc8d0',bias=.1); FLR2=Mat('5a4a8c 8c7cc0 c0b4e4 ece6fa',bias=.1); GOLDY=Mat('b07818 ecc040 fff0a0',bias=.2)
class Upper(Man):
    """stands on its own broken waist; hands walk"""
    k=1; shw=11.0; shy=20.5; ua=15; fa=14.5; neck=(2.2,33.5,0); faces=False; base=dict(yaw=40,pel=(0,7,0),lean=4,hR=(12,4,20),hL=(12,4,-20),eR=(-1,.1,.5),eL=(-1,.1,-.5),fR=(0,0,5),fL=(0,0,-5))
    def leg(s,*a): pass
    def torso(s,B,W,q):
        g=B.grp(); B.cone((0,1,0),(0,8,0),7.2,7.4,MC,2,g); B.ell((0,16,0),(8.4,9.6,11.4),MC,3,g); [B.ell((4.4,17.6,4.6*z),(5.0,4.4,5.0),MC,1.6,g) for z in(1,-1)]; [B.ell((6.0,y,2.5*z),(1.9,1.9,2.4),MC,.7,g) for y in(2.6,6.6,10.4) for z in(1,-1)]; B.cone((.8,24,0),(1.8,31,0),4.4,4.0,MC,2,g)
        rg=np.random.default_rng(3); g=B.grp(); [B.ell((5.6*math.cos(a),-2.2+rg.uniform(-1.6,1.2),6.0*math.sin(a)),(2.8,rg.uniform(1.8,3.2),2.8),BRK,1.0,g) for a in np.linspace(0,5.6,9)]; B.ell((0,-1.6,0),(6.4,2.8,6.6),BRK,1,g)
        # cloak over one shoulder, pinned with bronze
        w=A(*q['wind']); g=B.grp(); B.chain([(-2,25,-10.5),(5.4,23.6,-3),(8.6,17,5),(6,8,9.6),(-2,4,9.8)],[3.4,3.0,3.2,3.4,3.0],CLO,1,g); B.disc((7.0,22.6,-4.2),nrm((.9,.3,-.2)),2.5,1.0,BRZ)
        G=[]; 
        for i in range(6): t=i/5; G.append([A(-6.4-3.5*t,25-27*t,v*(8+4*t))+A(1.4*(1 if j%2 else -1)*(.4+t),0,0)+B.inv(B.o+w*t*t*1.3)*1.0 for j,v in enumerate((-1,-.6,-.2,.2,.6,1))])
        B.sheet(G,1.0,CLO,.4)
    def arm(s,n,sh,el,w,side,B,q):
        m=MA if side>0 else MB2; g=n.grp(); t,L=bone(n,sh,el); t.ell((0,0,0),5.4,m,2,g); t.cone((0,0,0),(L*.5,.3,0),4.8,4.7,m,1.6,g); t.cone((L*.5,.3,0),(L,0,0),4.7,3.4,m,1.6,g); t,L=bone(n,el,w); t.cone((0,0,0),(L*.35,0,0),3.6,4.0,m,1.4,g); t.cone((L*.35,0,0),(L,0,0),4.0,2.7,m,1.4,g); a=nrm(w-el); n.ring(w-a*1.4,a,3.2,1.0,BRZ)
        pl=q.get('palm',(0,0))[0 if side>0 else 1]
        if pl: h=n.at(w,ry(-q['yaw'])); g=n.grp(); h.ell((2.0,-1.0,0),(4.0,2.0,3.6),m,1,g); [h.cone((3.4,-1.0,i*1.7),(8.0-abs(i)*.6,-2.2,i*2.2),1.3,.95,m,.3,g) for i in(-1.5,-.5,.5,1.5)]
        else: hand(n,w+a*2.4,a,m,3.4)
    def head(s,H,q):
        g=H.grp(); H.ell((-.6,2.4,0),(7.0,7.2,6.4),MC,1.6,g); H.ell((2.0,-1.4,0),(5.0,5.4,4.9),MC,1.6,g); H.cone((7.0,1.2,0),(7.9,-1.0,0),1.0,1.5,MC,.7,g); H.box((5.6,3.2,0),(1.3,.8,4.2),.5,MC,.6,g)
        for z in(1,-1): H.stamp((6.2,1.2,2.6*z),(.85,.05,.45*z),{'blank':['kkk','wkw'],'angry':['kk.','wkk','.k.'],'shut':['...','kkk'],'wide':['kkk','wkw','www']}[q.get('ex','blank')],{'k':'2c2026','w':'fffef0'},tol=4); H.ell((.2,1.0,6.0*z),(1.6,2.1,.9),MC)
        g=H.grp()
        for i,(x,y,z,r) in enumerate(((5.6,-4.6,3.0,2.3),(5.6,-4.6,-3.0,2.3),(2.6,-4.4,5.0,2.5),(2.6,-4.4,-5.0,2.5),(6.4,-7.4,1.6,2.5),(6.4,-7.4,-1.8,2.5),(3.4,-7.6,4.0,2.6),(3.4,-7.6,-4.0,2.6),(6.2,-10.4,0,2.6),(4.0,-10.4,2.8,2.3),(4.0,-10.4,-2.8,2.3),(5.2,-13.2,.6,2.0))): H.ell((x,y,z),(r,r,r),CLB,.4)
        [H.ell((7.2,-1.9,1.7*z),(1.0,.9,2.0),CLB,.3) for z in(1,-1)]
        if q.get('open'): H.ell((7.6,-4.2,0),(1.2,1.6,1.9),VOID)
        else: H.stamp((7.6,-3.8,0),(1,-.1,0),['kkk'],{'k':'4a2a26'},tol=4)
        for i in range(34):
            a=i*2.399; u=1-i/34*1.25; r=math.sqrt(max(0,1-u*u)); v=A(math.cos(a)*r,u,math.sin(a)*r)
            if v[0]>.55 and v[1]<.62: continue
            H.ell(A(-1.0,3.2,0)+v*A(7.2,7.2,6.8),(2.3,2.2,2.3),CLB,.4)
        for sd in(1,-1):
            for i in range(6):
                t=i/5; an=math.radians(158-t*122); p=A(9.0*math.cos(an)-.6,6.6+t*1.6,8.4*math.sin(an)*sd); d=nrm(A(math.sin(an)*.8+.2,.75,-math.cos(an)*sd*.9)); g=H.grp(); H.ell(p+d*1.6,(2.7,1.15,.9),LAUR,0,g,frame(d,A(math.cos(an),.2,math.sin(an)*sd)))
        H.ring((-.6,7.2,0),(.16,1,0),8.6,.8,LAUR)
    def weapon(s,n,q,g,d,up):
        F=n.at(g,aim(d,up)); F.disc((0,0,0),(0,1,0),10.0,1.6,BRZ); F.disc((0,0,0),(0,1,0),7.0,2.1,LAUR); F.disc((0,0,0),(0,1,0),4.4,2.5,BRZ); F.disc((0,0,0),(0,1,0),2.0,3.0,LAUR)
CLB=Mat('3c2a26 6a4a38 9c7450 c8a070 ecd0a0',bias=.03,pat=lambda l,q,n:(l+(noise(q,.8,3)-.5)*.2,[(fbm(q,.22,8)>.64,CLW)])); LAUR=Mat('4a3410 8a681c c8a030 f0d060 fff2b0',gloss=.4,bias=.05)
CL=dict(size=(176,140),foot=(80,18),zoom=1.08); CU=dict(size=(196,140),foot=(88,18),zoom=1.12)
LM,UM=Lower(),Upper()
def rows_low():
    D=drawer(LM.build,dict(yaw=0,pitch=9,**CL)); S=lambda **k:D(**k)
    idle=[S(),S(pel=(0,40,0),wind=(-3,0,0)),S(pel=(0,39.6,0),wind=(-4,1,0),fL=(6,8,-6),pL=16),S(pel=(0,40.4,0),wind=(-3,0,0))]
    F=[(15,8,14),(5,6,0),(-9,7,-16),(-18,16,-60),(-7,22,-40),(9,18,10)]; mv=[]
    for i in range(6): a,c=F[i],F[(i+3)%6]; mv.append(S(pel=(2,(40,38,41,40,38,41)[i],0),lean=14,fR=(a[0],a[1],5),pR=a[2],fL=(c[0],c[1],-5),pL=c[2],wind=(-14,3,0)))
    w1=[S(pel=(-2,40,0),lean=-4,fR=(-8,6,6),fL=(4,12,-6),pL=-10,wind=(-2,0,0)),S(pel=(-5,40,0),lean=-12,fR=(-7,6,6),fL=(4,30,-6),pL=-30,wind=(4,0,0),pyaw=-12),S(pel=(-6,40,0),lean=-15,fR=(-7,6,6),fL=(3,33,-6),pL=-34,wind=(5,0,0),pyaw=-16)]
    a1=[S(pel=(0,41,0),lean=-8,fR=(-6,6,6),fL=(20,30,-4),pL=10,wind=(-8,4,0),pyaw=4),S(pel=(5,42,0),lean=-22,fR=(-4,6,6),fL=(37,52,-2),pL=46,wind=(-16,6,0),pyaw=20),S(pel=(5,41.4,0),lean=-20,fR=(-4,6,6),fL=(37,48,-2),pL=40,wind=(-6,-2,0),pyaw=18),S(pel=(3,39,0),lean=2,fR=(-7,6,6),fL=(15,7,-6),pL=10,wind=(-4,0,0))]
    w2=[S(pel=(0,33,0),lean=12,fR=(-7,6,6),fL=(7,6,-6),wind=(0,2,0)),S(pel=(-3,27,0),lean=20,fR=(-9,6,7),fL=(7,6,-7),wind=(2,6,0)),S(pel=(-3,26,0),lean=21,fR=(-9,6,7),fL=(7,6,-7),wind=(2,7,0))]
    a2=[S(pel=(6,62,0),lean=6,fR=(-2,34,6),fL=(12,38,-6),pR=-40,pL=-20,wind=(-6,-12,0)),S(pel=(14,58,0),lean=-30,fR=(42,48,6),fL=(42,42,-6),pR=60,pL=56,wind=(-20,-4,0)),S(pel=(14,54,0),lean=-28,fR=(42,43,6),fL=(42,37,-6),pR=60,pL=56,wind=(-20,6,0)),S(pel=(4,30,0),lean=16,fR=(-6,6,8),fL=(12,6,-8),wind=(0,14,0))]
    hit=[S(pel=(-7,43,0),lean=-26,fR=(6,20,8),fL=(12,30,-9),pR=30,pL=40,wind=(12,4,0),pyaw=-20)]
    sg=[S(pel=(0,35,0),lean=10,tilt=9,fR=(-5,6,-1),fL=(7,6,2),wind=(2,0,0),pyaw=10),S(pel=(1,34.6,0),lean=8,tilt=-9,fR=(-3,6,2),fL=(6,6,-2),wind=(-3,0,0),pyaw=-8)]
    de=[S(pel=(0,24,0),lean=20,fR=(-14,9,7),pR=-50,fL=(12,6,-7),wind=(0,6,0)),S(pel=(-6,12,0),lean=-6,fR=(24,7,9),pR=66,fL=(27,7,-10),pL=70,kR=(.3,1,.2),kL=(.3,1,-.2),wind=(4,3,0)),S(pel=(-6,11,0),lean=-10,fR=(25,7,10),pR=78,fL=(28,7,-11),pL=80,kR=(.3,1,.2),kL=(.3,1,-.2),wind=(3,0,0))]
    return [('Idle','taps one foot',idle,'14 10 12 10'),('Run','',mv,'5 5 5 5 5 5'),('Warning 1','lifts a foot',w1,'6 8 12'),('Attack 1','high kick',a1,'4 14 6 8'),('Warning 2','crouches',w2,'7 9 12'),('Attack 2','leaps, both feet first',a2,'5 12 6 10'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','cannot find its feet',sg,'14 14'),('Defeated','sits down hard',de,'8 10 hold')]
def rows_up():
    D=drawer(UM.build,dict(yaw=0,pitch=9,**CU)); disc=lambda d=(.2,1,.3),g='R':(g,d,(1,0,0)); P1=(0,1)
    I=lambda **k:D(**{**dict(hR=(14,24,21),eR=(-.6,-.6,.8),wpn=disc((-.9,.35,.2)),palm=P1),**k})
    idle=[I(),I(lean=5,hyaw=6),I(lean=6,hyaw=12,hpitch=-3),I(lean=5,hyaw=4)]
    mv=[D(pel=(-2,9,0),hR=(20,4,18),hL=(19,4,-20),lean=20,palm=(1,1),wpn=((-8,22,-6),(-.9,.2,-.3),(0,0,1)),wind=(-2,0,0)),D(pel=(4,19,0),hR=(16,4,18),hL=(15,4,-20),lean=26,palm=(1,1),wpn=((-4,34,-6),(-.9,.3,-.3),(0,0,1)),wind=(-6,2,0)),D(pel=(12,15,0),hR=(12,4,18),hL=(11,4,-20),lean=14,palm=(1,1),wpn=((3,30,-6),(-.9,.2,-.3),(0,0,1)),wind=(-8,4,0)),D(pel=(8,8,0),hR=(20,12,18),hL=(19,12,-20),lean=2,palm=(1,1),wpn=((-1,24,-6),(-.9,.1,-.3),(0,0,1)),wind=(2,2,0))]
    w1=[I(lean=0,twist=-14,hR=(2,26,26),wpn=disc((-.5,.8,.4)),ex='angry'),D(lean=8,twist=-52,hR=(-20,42,24),eR=(-.4,-.6,.6),hL=(16,16,-14),palm=(0,0),wpn=disc((-.5,.75,.4)),hyaw=-10,ex='angry',wind=(2,0,0)),D(lean=12,twist=-66,hR=(-25,46,18),eR=(-.4,-.6,.6),hL=(15,13,-12),palm=(0,0),wpn=disc((-.45,.8,.4)),hyaw=-12,ex='angry',wind=(4,0,0))]
    a1=[D(lean=14,twist=-8,hR=(10,34,30),eR=(-.2,-.6,.8),hL=(4,16,-24),palm=(0,0),wpn=disc((.1,1,.2)),ex='angry',open=1,wind=(-6,2,0)),D(lean=24,twist=44,pel=(4,7,0),hR=(34,25,12),eR=(0,-.9,.5),hL=(-10,24,-24),palm=(0,0),ex='angry',open=1,wind=(-14,3,0)),D(lean=22,twist=40,pel=(4,7,0),hR=(33,22,13),eR=(0,-.9,.5),hL=(-9,20,-24),palm=(0,0),ex='angry',open=1,wind=(-5,0,0)),D(lean=6,hR=(12,20,22),hL=(12,4,-20),palm=(0,1),ex='blank')]
    w2=[D(lean=2,hR=(10,26,22),hL=(12,26,-20),wpn=None,ex='angry'),D(lean=-12,hR=(0,56,20),hL=(2,58,-20),eR=(-.7,0,.7),eL=(-.7,0,-.7),wpn=None,ex='angry',open=1,wind=(3,0,0)),D(lean=-15,hR=(-4,57,19),hL=(-2,59,-19),eR=(-.7,0,.7),eL=(-.7,0,-.7),wpn=None,ex='angry',open=1,wind=(4,0,0))]
    a2=[D(lean=18,pel=(5,12,0),hR=(25,50,17),hL=(24,52,-17),ex='angry',open=1,wind=(-8,4,0)),D(lean=40,pel=(9,9,0),hR=(33,5,12),hL=(35,5,-12),ex='angry',wind=(-8,14,0),hpitch=16),D(lean=37,pel=(9,8.6,0),hR=(33,5,12),hL=(35,5,-12),ex='angry',wind=(-4,4,0),hpitch=14),D(lean=12,pel=(3,7,0),hR=(20,4,18),hL=(22,4,-18),palm=(1,1))]
    hit=[D(lean=-26,twist=-14,pel=(-4,9,0),hR=(6,46,28),hL=(16,50,-24),eR=(-.4,-.5,.8),eL=(-.2,-.5,-.8),ex='wide',open=1,hpitch=18,wind=(10,4,0))]
    sg=[D(lean=22,hR=(17,4,16),hL=(19,4,-14),palm=(1,1),ex='shut',hpitch=-20,htilt=8),D(lean=25,hR=(17,4,16),hL=(19,4,-14),palm=(1,1),ex='shut',hpitch=-24,htilt=-6)]
    de=[D(lean=36,hR=(24,6,18),hL=(26,8,-16),palm=(1,1),ex='wide',open=1,wind=(0,4,0)),D(lean=74,pel=(-6,8,0),hR=(24,6,18),hL=(28,6,-12),palm=(1,1),ex='shut',hpitch=16,wind=(0,-1,0),wpn=((34,3,20),(.1,1,.1),(1,0,0))),D(lean=80,pel=(-6,8,0),hR=(22,5,18),hL=(28,5,-12),palm=(1,1),ex='shut',hpitch=22,htilt=14,wind=(0,-3,0),wpn=((36,2.4,20),(0,1,0),(1,0,0)))]
    return [('Idle','weighs his discus',idle,'16 12 16 12'),('Move','swings along on his hands',mv,'8 7 7 9'),('Warning 1','turns his back and coils',w1,'8 10 14'),('Attack 1','throws the discus (in flight it is a separate piece)',a1,'4 12 8 10'),('Warning 2','both fists up',w2,'8 10 12'),('Attack 2','falls on you, fists first',a2,'4 16 8 10'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','',sg,'14 14'),('Defeated','falls on his face with dignity',de,'8 10 hold')]
if __name__=='__main__':
    if 'low' in sys.argv: run('lower-half','Lower Half','Ruin foe',rows_low,CL,move=-2.8,fx=460,fight='Fast and close. It cannot see, so it runs at the last place it heard you: step off the Battle Line with Line Break and it kicks the air, then has to find its feet. Works in a pair with Upper Half: while both stand, each covers the other, and the one left alone fights worse.',effects='- dust at the heel for the landing (Attack 2, drawing 4)\n- petals shaken loose for Hit')
    else: run('upper-half','Upper Half','Ruin foe',rows_up,CU,move=-1.6,fx=470,fight='Slow, but reaches the whole line. The discus goes out high and comes back low, and he has nothing in his hands until it does: that is the time to close in. Works in a pair with Lower Half.',effects='- the discus in flight, 4 drawings turning (its own small sheet is the next step)\n- a shock ring when the fists land (Attack 2, drawing 2)')
