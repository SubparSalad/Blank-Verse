"""Pot Helmet: a round, cheerful bandit armoured from somebody's kitchen. Cauldron for a helmet, lid for a shield, a ladle for a mace."""
from folk2 import *
import sys
POT=Mat('150f10 2a2023 463a3c 6a5c5a 988a82',gloss=.45); COPP=Mat('3c1206 6e2a0c a84c1c d87c36 ffb870',gloss=.6,bias=.05); SHIRT=cloth('5a4a2a 8a7444 b89e62 dcc486 f6e6b4',.05,3); APRON=cloth('16301c 224a2a 346c3a 509450 7cc078',.05,6); PNT=cloth('22140c 3a2416 583822 7a5434 a07a52',.07,5); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); WD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25); TIN=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.8); HAIR=Mat('2a1004 4a1e08 72340e 9a5018 c47a30'); SOUP=Mat('8a4a08 c87a18 f0b030',bias=.1)
class Pot(Big):
    k=.93; sk='fair'; coat=SHIRT; sleeve=SHIRT; cuff=LTH; pant=PNT; boot=Mat('100b09 1f1510 33241a 4c3726 6a5038'); bootcuff=LTH; belt=LTH; buckle=BRASS; chest=(8.4,8.8,10.2); waist=(9.4,9.8,10.6); hw=1.18; bw=1.3; belly=2.0; nk=1.25; ar=1.12; lr=1.1; hs=3.0; bs=1.1; glove=None; loose=1.08; brow=(120,60,20); eye=(60,80,140); lip=(180,80,70); tail=None; bstrap=True; bare=False; headk=1.08
    def __init__(s): super().__init__(); d=.94; s.hipw=5.6; s.shw=10.2; s.shy=22.0*d; s.thigh=16.0*d; s.shin=15.4*d; s.ua=12.4*d; s.fa=12.2*d; s.neck=(2.4,33.4*d,0)
    def hat(s,H,q):
        H.ell((3.4,-4.6,0),(5.0,4.0,5.4),s.facem,1.6); [H.ell((6.0,-2.4,3.0*z),(2.2,1.9,1.9),s.facem,.8) for z in(1,-1)]; moustache(H,HAIR,6.0,1.4,1.5)
        H.ell((-4.2,-1.4,0),(4.2,4.6,6.2),HAIR,1.5)
        if q.get('pot',1): s.helm(H.at((-.4,5.0-q.get('drop',0),0),rz(-9+q.get('tip',0))))
    def helm(s,f):
        g=f.grp(); f.disc((0,1.0,0),(0,1,0),9.5,6.2,COPP,.7,1.2,g); f.ring((.0,-2.2,0),(0,1,0),9.8,1.0,COPP); f.ring((0,3.2,0),(0,1,0),9.6,.45,TIN)
        f.chain([(-9.2,1.0,0),(-16,2.6,0),(-23.6,4.2,0)],[1.7,1.5,1.9],POT,.4); f.ring((-25.4,4.6,0),(0,0,1),2.3,.9,POT)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((3.6,9*k,0),(8.4,10.2,9.6),APRON,1.2,g); B.ell((4.8,19*k,0),(5.6,6.0,7.4),APRON,1.6,g); B.curve([(5.6,23*k,6.8),(2,28.6*k,5.4),(-2,29*k,0)],1.0,1.0,APRON,8)
        o=q['belt']; o.ring((9.2,-3,4),(1,0,.3),2.2,.6,TIN); f=o.at((10.4,-4.5,3.4),rz(-84)); f.cone((0,0,0),(8,0,0),.7,.7,WD); [f.ring((9.6,0,0),(0,v,1-v),2.0,.45,TIN) for v in(0,1)]
    def weapon(s,n,q,g,d,u):
        """ladle: g is the grip, d runs to the bowl"""
        f=n.at(g,frame(d,u)); f.cone((-6,0,0),(20,0,0),1.2,1.2,TIN); f.curve([(-5.6,0,0),(-8.6,.4,0),(-9.2,2.6,0),(-7.4,3.4,0)],1.0,.8,TIN,8); f.ell((24.4,0,0),(5.6,4.4,5.4),TIN); f.disc((24.4,3.2,0),(0,1,0),5.2,.8,TIN,.4); f.ell((24.4,3.6,0),(4.0,.9,4.0),POT)
        if q.get('soup'): f.ell((24.4,3.8,0),(3.9,1.1,3.9),SOUP)
    def lid(s,f):
        g=f.grp(); f.disc((0,0,0),(1,0,0),11.2,1.2,TIN,1.0,1.0,g); f.ell((.6,0,0),(2.8,8.2,8.2),TIN,1.0,g); f.ring((1.6,0,0),(1,0,0),9.6,.7,POT); f.ell((4.0,0,0),(2.2,2.6,2.6),WD)
    def extra(s,n,q):
        if q.get('lid',1):
            c=q['wL']+A(*q.get('lidoff',(1.2,0,1.6))); s.lid(n.at(c,ry(q.get('face_',-28))@rz(q.get('lidrz',0))))
        if q.get('loose_lid'): c,a=q['loose_lid']; s.lid(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
        if q.get('loose_pot'): c,a=q['loose_pot']; s.helm(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
M=Pot(); C=dict(size=(300,220),foot=(142,22)); D=shooter(M,C); FT=dict(fR=(-12,6,9),fL=(12,6,-9))
def rows():
    LD=dict(wpn=('R',(.55,.82,.1),(.82,-.55,0)),hR=(3,40,19),eR=(-.9,-.3,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,31.6-b*.7,0),yaw=42,**FT,lean=2+b,twist=0,hyaw=8,hL=(20,38+b*.6,-10),eL=(-.1,-1,-.6),wind=(-1,0,0),face='happy'),**LD,**k})
    idle=[I(0),I(.8),I(1.2,hR=(20,48,9),wpn=('R',(.2,.98,.0),(.98,-.2,0)),soup=1,face='shut',hpitch=-6,eR=(-.4,-1,.8)),I(.5,face='grin')]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,31.4+dy*.9,0),lean=8,hyaw=8,wpn=('R',(-.6,.8,.1),(.8,.6,0)),hR=(2,45+dy,19),eR=LD['eR'],hL=(20,38+dy,-9),eL=(-.1,-1,-.6),wind=(-4,1,0),face='grin',drop=1.4*(i%3==1),tip=5*sw); walk.append(D(**p))
    w1=[I(0,hR=(-2,54,19),wpn=('R',(-.2,.98,0),(.98,.2,0)),lean=-4,twist=14,face='grin'),I(0,hR=(-8,64,18),wpn=('R',(-.75,.66,0),(.66,.75,0)),lean=-10,twist=30,hyaw=4,face='angry'),I(0,hR=(-12,66,16),wpn=('R',(-.96,.28,0),(.28,.96,0)),lean=-14,twist=38,hyaw=2,face='shout',eR=(-.9,.3,.6))]
    S1=dict(fR=(-18,8,9),fL=(22,6,-9),pR=-26,yaw=42,hyaw=4)
    a1=[I(0,pel=(2,32,0),fL=(17,8,-9),pR=-16,hR=(12,70,12),wpn=('R',(.4,.92,0),(.92,-.4,0)),lean=8,twist=-4,face='shout',eR=(0,-.3,1),hL=(8,42,-14)),D(**{**dict(pel=(8,27,0),**S1,lean=28,twist=-30,hR=(30,42,11),eR=(-.3,0,1),wpn=('R',(.94,-.34,0),(.34,.94,0)),hL=(-6,44,-16),eL=(-.7,-.3,-.7),face='shout',wind=(-9,5,0),drop=2.6,tip=-10)}),D(**{**dict(pel=(8,26.6,0),**S1,lean=30,twist=-32,hR=(29,34,11),eR=(-.3,.1,1),wpn=('R',(.8,-.6,0),(.6,.8,0)),hL=(-6,42,-16),eL=(-.7,-.3,-.7),face='grin',drop=4,tip=-14)}),I(.5,drop=1,face='shut')]
    BL=dict(yaw=42,hyaw=2,lidoff=(3,0,3),face_=-12,hR=(-6,36,19),eR=(-1,-.2,.6),wpn=('R',(-.9,-.2,.1),(-.2,.98,0)))
    W=lambda pel,h,**k:D(**{**BL,**FT,**dict(pel=pel,hL=h,eL=(-.2,-1,-.6),lean=14,face='angry'),**k})
    w2=[W((-3,30,0),(22,42,-6)),W((-6,28,0),(20,42,-4),lean=22,face='angry',fR=(-16,6,9),drop=2),W((-8,27,0),(19,42,-3),lean=26,drop=4,face='grin',fR=(-18,9,9),pR=-20)]
    a2=[W((2,30,0),(28,42,-2),fR=(-17,12,9),fL=(17,8,-9),lean=24,pR=-24,drop=3,face='shout',wind=(-9,2,0)),W((10,31,0),(34,44,-2),fR=(-10,8,9),fL=(30,12,-9),lean=30,drop=4.6,face='shout',wind=(-14,4,0)),W((9,30,0),(33,42,-2),fR=(-13,6,9),fL=(27,6,-9),lean=26,drop=6.4,face='grin',wind=(-6,2,0)),I(.5,drop=2,face='shut',hL=(19,42,-10))]
    ht=[D(**{**hits()[0],'pel':(-6,32,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-2,50,24),'hL':(10,66,-14),'tip':24,'drop':-2}),D(**{**hits()[1],'pel':(-3,29,0),'lean':30,'wpn':('R',(.7,-.7,0),(.7,.7,0)),'hL':(18,32,-4),'drop':6,'tip':-8})]
    sg=[D(pel=(-2,28-b,0),yaw=40,**FT,lean=16+b*3,hyaw=8,hpitch=-10-b*3,hR=(12,28-b,21),eR=(-.6,-.2,.9),hL=(16,28,-10),eL=(0,-1,-.7),wpn=('R',(.5,-.86,0),(.86,.5,0)),drop=8+b,tip=12-b*14,face='hurt',wind=(-1,0,0),lidrz=30) for b in(0,1)]
    S=dict(yaw=46,pel=(-4,12,0),fR=(18,6,17),fL=(22,6,-9),kR=(.2,1,.5),kL=(.3,1,-.4),pR=16,pL=16,wpn=None,lid=0)
    LP=((12,3,30),(.2,1,0)); 
    de=[D(pel=(-5,28,0),yaw=44,fR=(-9,6,9),fL=(12,10,-9),pL=20,lean=-14,hR=(-6,58,22),hL=(20,56,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,22,22),(.6,-.8,.2),(.8,.6,0)),wind=(5,2,0),lid=0,loose_lid=((24,62,-8),40),tip=30,drop=-6),D(**S,lean=10,hR=(12,26,16),hL=(16,28,-9),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),face='sad',drop=9.5,tip=4),D(**S,lean=4,hR=(14,44,15),hL=(16,44,-10),eR=(-.3,-.9,.7),eL=(.2,-1,-.7),open='RL',pot=0,face='sad',loose_pot=((22,8,6),0),hpitch=-6),D(**S,lean=8,hR=(24,36,10),hL=(24,34,-6),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),pot=0,face='happy',loose_pot=((31,28,3),0),hpitch=4)]
    return [('Idle','tastes from the ladle',idle,'18 14 30 16'),('Walk','the pot bounces',walk,'10 10 10 10 10 10'),('Warning 1','winds up the ladle',w1,'8 10 16'),('Attack 1','bonk',a1,'4 20 16 14'),('Warning 2','gets behind the lid and lowers the pot over his eyes',w2,'10 10 16'),('Attack 2','charges blind',a2,'6 10 16 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','pot over his nose',sg,'18 18'),('Defeated','takes the pot off and offers it back',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[0][2][2],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][0],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('pot-helmet','Pot Helmet','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the soup is only a dab of colour.',move=-1.3,fx=480)
