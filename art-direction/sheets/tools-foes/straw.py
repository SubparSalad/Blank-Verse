"""Somebody's Coat: a Skip made of clothes that people lost inside a Rest. Nobody is in them. Nobody's Uniform is the same thing, made of soldiers' coats."""
from folk import *
VOID=Mat('0a0608 160c10 26141a 3a1e20',pat=lambda l,q,n:(l*.6,[((cracks(q,.16,3)<.9),AMB_)])); STR=Mat('6a4a1c 9c7628 cca844 eed27a fff0b4',bias=.05)
def plaid(l,q,n):
    a=((q[:,0]*.6+q[:,2])%6.4)<1.3; b=(q[:,1]%6.4)<1.3; ho=(fbm(q,.16,21)>.655); return l-.12*a-.12*b,[(a&b,PLA),(ho,VOID0),(ho&(fbm(q,.16,21)<.672),AMB_)]
VOIDH=Mat('0a0608 140c12 20131c 2e1c26',bias=-.05); VOID0=Mat('1a0c0c 2a1410 401e14',glow=1,bias=.1); PLA=cloth('4a2c10 7c4e18 b27a26 dca544 f6cf7a',.06,3); COATM=Mat('261018 4a1e24 74342e 9c5440 c07c5c e0a884',pat=plaid,bias=.03); PNT=cloth('1c2026 323a42 505a62 747c7e 9a9c94',.10,5); SCF=cloth('123028 1f5040 357a5c 5aa67c 96d2a0',.08,4); HATM=cloth('1a1420 322638 50405a 74607c 9c88a0',.07,6); GLA=cloth('5c4c48 94827a c8b8a8 ece0cc',.06,2); GLB=GLV
class Straw(Folk):
    faces=False; coat=COATM; sleeve=COATM; cuff=PLA; pant=PNT; boot=Mat('17100d 2b1d17 45301f 5f452c 7c5d3e'); glove=GLA; belt=ROPE; buckle=ROPE; tail=(COATM,24,34,326,7,6.0,7.0,6); ua=14.5; fa=14.5; shw=8.6; chest=(5.2,7.4,8.2); waist=(4.4,7,5.8); loose=.84; b2=Mat('2a0f12 541c20 843028 b0503c d88860')
    def __init__(s): Folk.__init__(s); s.skin=VOID; s.facem=VOID
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); m=s.pant; w=s.loose; n.cone(hip,kn,5.2*w,4.2*w,m,2.2,g); n.cone(kn,ank+(kn-ank)*.34,4.2*w,5.0*w,m,2.2,g); n.cone(ank+(kn-ank)*.34,ank+(kn-ank)*.24,5.2*w,4.6*w,VOID0,.2)
        if side>0: boot(n,kn,ank,toe,pitch,s.boot,None,SOLE,top=.30)
        else: F=footframe(n,ank,toe,pitch); g=n.grp(); F.ell((2.6,-2.4,0),(6.6,3.4,3.8),s.b2,1,g); F.ell((-1.5,-1.0,0),(3.4,3.4,3.4),s.b2,1,g); F.box((3,-5.0,0),(8.4,.8,3.8),.5,SOLE); F.box((2.2,.6,0),(2.6,.7,2.6),.4,PLA)
    def arm(s,n,sh,el,w,side,B,q):
        a=nrm(w-el); m=s.sleeve if side>0 else getattr(s,'sleeve2',s.sleeve); g=n.grp(); n.ell(sh,3.8,m,2,g); n.cone(sh,el,3.6,3.2,m,2,g); n.cone(el,w-a*1.0,3.2,4.0,m,1.4,g); n.cone(w-a*2.0,w-a*.6,4.3,4.4,s.cuff,.4); n.cone(w-a*.8,w+a*.6,3.2,2.6,VOID0,.3); gl=s.glove if side>0 else GLB
        lag=A(*q['wind'])*.03; c=w+a*4.0; op=('R' if side>0 else 'L') in q['open']; n.cone(w+a*1.6,w+a*2.6,2.6,2.5,gl,.5); hand(n,c+a*.8,a+lag,gl,2.5,open=op or q.get('limp',0)); s.straw(n,w-a*.4,a,7 if side>0 else 9)
    def straw(s,n,c,d,k):
        r=np.random.default_rng(k)
        for i in range(5): v=nrm(nrm(d)+r.normal(0,.55,3)); n.cone(c+r.normal(0,1.2,3),c+v*r.uniform(4.6,7),.55,.25,STR)
    def gear(s,B,W,q):
        # collar, open front with nothing inside, buttons
        g=B.grp(); B.ell((3.6,17,0),(3.4,8.4,3.0),VOID,.4); B.chain([(5.0,8,3.4),(5.8,18,4.2),(3.6,26,5.0),(-3,28.4,3.6)],[1.5,2.2,2.6,2.4],s.coat,1); B.chain([(5.0,8,-3.4),(5.8,18,-4.2),(3.6,26,-5.0),(-3,28.4,-3.6)],[1.5,2.2,2.6,2.4],s.coat,1); [B.ell((6.6,y,4.6),.95,BRASS) for y in(10,14.5)]
        s.straw(B,A(2,27,2),A(.4,.8,.5),3); s.straw(B,A(3,27,-2),A(.6,.7,-.6),5); B.glow((9,18,2),17,.8*q['lamp'],AMBC); s.medal(B,q)
    def medal(s,B,q): pass
    def head(s,H,q):
        g=H.grp(); H.ell((0,-.6,0),(5.4,6.2,5.2),VOIDH,1,g); on=q['lamp']
        for z in(1,-1):
            if on>.2: H.stamp((4.9,.8,2.6*z),(.85,.1,.5*z),['oo','.o'] if q['face']!='shut' else ['..','oo'],{'o':'ffd45a'}); H.stamp((5.0,1.4,2.6*z),(.85,.1,.5*z),['w'],{'w':'fff8d0'})
        H.glow((7,0,0),12,.7*on,AMBC); wd=H.R.T@A(*q['wind'])
        H.ring((-.2,-7.4,0),(.2,1,0),5.6,2.5,s.scarf,1.05,1.4); a=A(-4,-8,4); H.chain([a,a+A(-3,-5,1.4)+wd*.3,a+A(-4,-12,2)+wd*.8,a+A(-3,-18,2)+wd*1.1],[2.5,2.3,2.3,1.4],s.scarf,.6); s.hat(H,q)
    scarf=SCF
    def hat(s,H,q):
        f=H.at((-.6,4.6,0),rz(-8+q.get('hatt',0))@rx(6)); g=f.grp(); [f.ring((0,.3*math.sin(i*1.2)-i*.05,0),(0,1,0),5.4+i*1.5,.8,HATM,1.06,1.6,g) for i in range(4)]; f.cone((0,1,0),(-1.0,8.6,0),5.4,4.7,HATM,1.4,g); f.ell((-3.4,12.0,1.2),(3.6,2.6,3.8),HATM,2,g); f.ring((0,2.0,0),(0,1,0),5.9,.95,SCF); s.straw(f,A(2,6,3.6),A(.5,1,.4),11)
class Uni(Straw):
    """a Karstholm coat, a Solanterre sleeve, an Ignaran helmet: three sides, nobody left on any of them"""
    b2=Mat('14100f 281e1b 40312a 5e493b 806650')
    def __init__(s):
        Straw.__init__(s); from guards import GRNC,LINEN,CORAL,SEA,STL,PN; from late import QU,BR
        def worn(m,sd):
            def p(l,q,n):
                r=m.pat(l,q,n); ho=(fbm(q,.16,sd)>.655); e=ho&(fbm(q,.16,sd)<.672); return r if not isinstance(r,tuple) else r[0],(r[1] if isinstance(r,tuple) else [])+[(ho,VOID0),(e,AMB_)]
            return m.w(p)
        s.coat=worn(GRNC,21); s.sleeve=worn(LINEN,8); s.sleeve2=worn(QU,5); s.cuff=CORAL; s.pant=worn(PN,4); s.scarf=CORAL; s.tail=(s.coat,26,34,326,7,6.0,7.0,6); s.BR=BR; s.STL=STL; s.belt=STRAP; s.buckle=BRASS
    def hat(s,H,q):
        f=H.at((-.4,4.6,0),rz(-6+q.get('hatt',0))@rx(7)); g=f.grp(); f.ell((0,.8,0),(7.0,6.2,6.9),s.BR,1.4,g); [f.ring((.2,-.4-.35*i,0),(-.05,1,0),7.4+i*1.4,.9,s.BR,1.02,1.6,g) for i in range(3)]; f.cone((0,6.4,0),(0,8.6,0),1.5,1.1,s.BR); f.ring((0,.8,0),(0,1,0),7.2,.6,SCF)
        f.chain([(4.2,5.2,3.4),(5.6,2.6,4.6),(6.4,-.4,4.4)],[.7,.6,.5],VOID0,.3)
    def medal(s,B,q):
        for z in(1,-1): b=B.at((0,s.shy+1.0,s.shw*z),rx(16*z)); b.ell((0,.6,.4*z),(4.6,2.4,4.4),BRASS); [b.cone((3*math.cos(t),-.6,.4*z+3.4*math.sin(t)),(3.6*math.cos(t),-4.2,.4*z+4.4*math.sin(t)),.7,.5,BRASS) for t in np.arange(8)*math.pi/4]
        B.box((5.0,20.5,6.4),(.5,1.6,1.2),.2,SCF,R=ry(-40)); B.disc((5.3,17.4,6.7),nrm((.7,0,.7)),1.7,.4,BRASS); B.curve([(6.0,24,-5),(7.6,17,-.5),(5.6,9,5)],1.2,1.2,s.cuff,7)
C=dict(size=(210,170),foot=(94,20))
def heap(M,lamp=1.,rise=0,fold=0):
    """the clothes with nobody pretending: a loose heap, or neatly folded"""
    n=N(); B=n.at((0,0,0),ry(-38)); r=np.random.default_rng(2)
    if fold:
        for i,(m,h,w,d) in enumerate(((M.pant,3.0,15,11),(M.coat,4.0,14.4,10.4),(M.sleeve if M.sleeve is not M.coat else PLA,2.4,13,9.4),(M.scarf,1.8,11,8))):
            y=[3.0,9.6,15.4,19.2][i]; g=B.grp(); B.box((0,y,0),(d*.9,h*.86,w*.9),1.5,m,.6,g,R=ry(3-2*i)); B.box((d*.2,y+h*.4,0),(d*.7,h*.4,w*.88),.8,m,.2,R=ry(3-2*i))
        H=B.at((0,27.0,0),rz(4)); q=dict(D0); M.hat(H.at((0,-5.6,0)),q); boot(n,A(19,22,20),A(19,6,20),A(1,0,.5),0,M.boot,None,SOLE,top=.5); F=footframe(n,A(30,6,10),A(1,0,.3),0); g=n.grp(); F.ell((2.6,-2.4,0),(6.6,3.4,3.8),M.b2,1,g); F.ell((-1.5,-1.0,0),(3.4,3.4,3.4),M.b2,1,g); F.box((3,-5.0,0),(8.4,.8,3.8),.5,SOLE)
        if lamp: B.glow((0,26,14),20,.3*lamp,AMBC)
        return n
    g=B.grp(); B.ell((-2,4+rise*.3,0),(17,6.6+rise,16),M.coat,3,g); B.ell((-10,3.4,6),(12,4.2,9),M.pant,1.4); B.curve([(6,6+rise,10),(16,4.6,13),(24,3.6,9)],4.0,3.6,M.sleeve,7,1.2); hand(n,B.P((27,3.2,7)),B.D((1,-.1,-.5)),M.glove,2.5,open=True); B.curve([(4,7+rise,-8),(13,5,-14),(20,3.4,-18)],4.0,3.6,getattr(M,'sleeve2',M.sleeve),7,1.2); B.ring((3,8.6+rise*1.2,2),(.2,1,.1),7,2.4,M.scarf,1.1,1.2); B.curve([(-2,9+rise,8),(-8,6,15),(-15,2.6,17)],2.4,1.8,M.scarf,7)
    B.ell((3,7.6+rise,2),(5,2.6,4.6),VOID0,.6); B.glow((4,14+rise,3),18,.6*lamp,AMBC); q=dict(D0); M.hat(B.at((4,6.6+rise*1.4,2),rz(-14)@rx(10)),q); M.straw(B,A(10,6,6),A(.6,.8,.5),3); M.straw(B,A(-6,8,10),A(-.3,.9,.6),4); M.straw(B,A(-14,5,2),A(-.8,.7,.2),6); boot(n,B.P((-14,18,-8)),B.P((-20,5,-10)),A(-.6,0,.7),10,M.boot,None,SOLE,top=.5)
    return n
def hang(b=0,**k): return {**dict(pel=(0,41+b,0),fR=(-5,9+b,6),fL=(5,8+b,-5),pR=-34,pL=-30,hR=(-6,34+b,20),hL=(12,33+b,-16),eR=(-.9,.6,.5),eL=(.4,.7,-.8),lean=6,hpitch=-10,htilt=6,limp=1,wind=(-2,0,0),face='open'),**k}
def rows(M):
    D=lambda **k:M.shot(k,**C); R=lambda n:render(n,yaw=0,pitch=9,**C)
    idle=[D(**hang(0,tilt=-3)),D(**hang(1.4,tilt=0,htilt=2)),D(**hang(2,tilt=3,htilt=-4,wind=(1,0,0))),D(**hang(1,tilt=0,htilt=0))]
    mv=[D(**hang(1+(i%2)*2,lean=20,pel=(0,40+(i%2)*2,0),fR=(-12+3*math.sin(i*1.6),8+(i%2)*3,6),fL=(-7-3*math.sin(i*1.6),8+(i%2)*2,-5),pR=-60,pL=-56,hR=(20+2*math.sin(i*1.6),46+4*math.cos(i*1.6),20),hL=(24,48-4*math.cos(i*1.6),-12),eR=(-.3,.9,.4),eL=(0,.9,-.5),wind=(-12,3+(i%2)*3,0),hpitch=-16)) for i in range(4)]
    sk=[skip(mv[0],[(0,.3,0),(.3,.6,-13),(.6,1,7)]),skip(mv[1],[(0,.36,-9),(.36,.62,None),(.62,1,-3)]),skip(mv[2],[(0,.5,-16),(.5,1,-3)])]
    w1=[D(**hang(0,lean=-4,twist=20,hR=(-14,52,24),hL=(6,54,-22),eR=(-.6,-.4,.7),eL=(.3,-.6,-.7),lamp=1.3,wind=(3,1,0))),D(**hang(1,lean=-14,twist=40,pel=(-4,42,0),hR=(-26,72,16),hL=(-6,70,-24),eR=(-.6,.3,.8),eL=(.6,.4,-.6),lamp=1.7,wind=(5,2,0),hpitch=6)),D(**hang(1.6,lean=-16,twist=44,pel=(-5,42,0),hR=(-28,74,14),hL=(-8,72,-24),eR=(-.6,.3,.8),eL=(.6,.4,-.6),lamp=2,wind=(5,1,0),hpitch=8))]
    f1=[D(**hang(0,lean=16,twist=-6,pel=(4,39,0),hR=(28,68,18),hL=(20,76,-10),eR=(0,-.8,.5),eL=(.3,-.7,-.5),wind=(-12,8,0),lamp=1.6)),D(**hang(0,lean=32,twist=-40,pel=(8,36,0),hR=(36,38,-2),hL=(4,58,-28),eR=(.3,-.7,.6),eL=(-.4,.3,-.8),wind=(-16,12,0),lamp=1.6)),D(**hang(0,lean=20,twist=38,pel=(8,38,0),hR=(-8,62,26),hL=(36,52,4),eR=(-.7,.2,.7),eL=(.2,-.8,-.3),wind=(-10,6,6),lamp=1.4)),D(**hang(0,lean=36,twist=-34,pel=(10,34,0),hR=(38,28,2),hL=(10,54,-28),eR=(.3,-.4,.8),eL=(-.4,.3,-.8),wind=(-14,14,0),lamp=1.4)),D(**hang(0,lean=18,pel=(4,38,0),hR=(12,30,18),hL=(18,32,-12),wind=(-4,2,0)))]
    ly=[D(**hang(-8,lean=26,pel=(0,28,0),fR=(-10,6,8),fL=(4,6,-6),pR=0,pL=0,hpitch=-30,hR=(6,16,22),hL=(18,16,-14),wind=(0,10,0))),R(heap(M,.8,3)),R(heap(M,.3)),R(heap(M,1.4,5)),D(**hang(6,lean=4,twist=-6,pel=(10,46,0),fR=(-2,14,6),fL=(6,16,-5),hR=(26,84,18),hL=(34,80,-10),eR=(-.3,-.8,.6),eL=(.4,-.7,-.5),open='RL',limp=0,wind=(-4,-14,0),lamp=2,hatt=10)),D(**hang(0,lean=34,twist=-6,pel=(10,34,0),hR=(38,30,14),hL=(38,34,-8),eR=(0,.4,.9),eL=(.2,.5,-.7),wind=(-8,18,0),lamp=1.6)),D(**hang(0,lean=16,pel=(4,38,0),hR=(12,30,18),hL=(18,32,-12)))]
    hit=[D(**hang(0,lean=-26,pel=(-8,38,0),twist=-10,hR=(12,60,26),hL=(22,64,-14),eR=(.2,-.8,.5),eL=(.4,-.7,-.4),hpitch=14,hatt=18,wind=(12,6,0),lamp=.6))]
    sg=[D(**hang(-6,lean=28,pel=(-2,31,0),fR=(-10,6,8),fL=(8,6,-6),pR=0,pL=0,hpitch=-26,hR=(6,22,20),hL=(16,20,-14),lamp=.5,face='shut',tilt=6)),D(**hang(-7,lean=30,pel=(-2,30,0),fR=(-10,6,8),fL=(8,6,-6),pR=0,pL=0,hpitch=-26,hR=(8,20,20),hL=(18,20,-14),lamp=.3,face='shut',tilt=-6))]
    de=[D(**hang(-8,lean=30,pel=(0,27,0),fR=(-10,6,8),fL=(4,6,-6),pR=0,pL=0,hpitch=-34,hR=(8,14,22),hL=(18,14,-14),wind=(0,12,0),lamp=.4,face='shut')),R(heap(M,.2)),R(heap(M,.5,0,1))]
    return [('Idle','hangs as if from a peg',idle,'14 12 14 12'),('Move','toes drag',mv,'7 7 7 7'),('Skip step','the missing moments',sk,'4 4 4'),('Warning 1','sleeves wind back',w1,'8 10 14'),('Attack 1','flails',f1,'4 6 6 12 8'),('Attack 2','lies down like lost washing, then jumps',ly,'6 6 40 6 5 14 8'),('Hit','',hit,'28'),('Held in time','',[held(f1[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','just clothes again, folded',de,'8 16 hold')]
if __name__=='__main__':
    import sys, sheet
    b='b' in sys.argv[1:]; M=Uni() if b else Straw()
    if 'x' in sys.argv: D=lambda **k:M.shot(k,**C); R=lambda n:render(n,yaw=0,pitch=9,**C); show([D(**hang(0,tilt=-3)),D(**hang(0,lean=32,twist=-40,pel=(8,36,0),hR=(36,38,-2),hL=(4,58,-28),eR=(.3,-.7,.6),eL=(-.4,.3,-.8),wind=(-16,12,0),lamp=1.6)),R(heap(M,.3)),R(heap(M,.5,0,1))],z=4,cols=4)
    elif b: sheet.go('nobodys-uniform',"Nobody's Uniform",'Chapter 5 foe. First pass, free method. # drawings.',rows(M),C,spoiler='SPOILER: chapter 5',rough='the amber holes shift a little between drawings.',move=-1.6,fx=460)
    else: sheet.go('somebodys-coat',"Somebody's Coat",'Chapter 2 foe. First pass, free method. # drawings.',rows(M),C,rough='the amber holes shift a little between drawings.',move=-1.6,fx=460)
