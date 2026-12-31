"""The Toll Keeper: a very large woman who took the barrier with her when the road closed. The barrier is the weapon; the tickets are real."""
from folk2 import *
import sys
PET=cloth('0c1e26 163844 265a68 3f8290 74b0b4',.06,3); CRM=cloth('5c4a3c 94806a c8b494 ead8b8 fff4dc',.05,4); BRNP=cloth('1c1412 38261e 5a4030 7e5e46 a68464',.08,2); AMBK=cloth('6a3c08 a86414 e09424 f8c04c ffe694',.05,3); HB=Mat('140c10 2a1a1c 462c2a 66443a 8a6450',pat=lambda l,q,n:l+(noise(q,.55,7)-.5)*.5); REDP='6c1418 a82824 d8483a f07a5c'; TIK=cloth('8a7458 c0aa84 ead8b0 fff2d0',.03,1)
CRP=Mat('6a6058 a89c90 dcd2c0 fffaea'); 
def pstripe(l,q,n): return l+(noise(q*np.array((.3,1,1)),.9,5)-.5)*.16,[(((q[:,0]+q[:,1]*.6)%15)<7.5,CRP)]
BAR=Mat(REDP,pat=pstripe,gloss=.2,bias=.05); BRED=Mat(REDP,bias=.05)
class Toll(Big):
    k=1.15; sk='deep'; coat=PET; sleeve=PET; cuff=CRM; pant=BRNP; boot=BOOTB; belt=STRAP; chest=(9.0,10.2,11.2); waist=(10.0,9.8,10.8); hw=1.35; bw=1.28; belly=1.0; nk=1.25; ar=1.28; lr=1.22; hs=3.1; bs=1.12; loose=1.; bare=True; capsl=True; glove=None; brow=(24,12,14); eye=(70,44,30); lip=(150,54,50); facer=None
    tail=(CRM,17,-62,62,3.0,8.6,9.6,5)
    def __init__(s): super().__init__(); d=1.15; s.hipw=6.0; s.shw=11.0; s.shy=22.6*d; s.thigh=18.2*d; s.shin=17.2*d; s.ua=12.8*d; s.fa=12.6*d; s.neck=(2.2,34.6*d,0)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind']); g=H.grp(); H.ell((-1.6,2.0,0),(6.9,7.0,6.9),HB,1.4,g)
        curls(H,HB,[((-6.8,3.5,0),5.0),((-7.6,-2.0,2.8),4.2),((-7.4,-2.4,-3),4.2),((-4.2,7.2,3),4.2),((-4.4,7.2,-3),4.2),((-9.6,1.4,3),3.8),((-9.4,1.2,-3),3.8),((-3.0,2.0,5.6),3.0),((-3.0,2.0,-5.6),3.0)],g)
        H.ring((.2,3.9,0),(.18,1,0),6.7,1.35,AMBK,1.02,1.5)
        f=H.at((1.6,7.4,1.4),rz(-14+q.get('hatt',0))@rx(12)); g=f.grp(); f.cone((0,0,0),(0,3.6,0),4.6,5.2,PET,.6,g); f.disc((0,4.4,0),(0,1,0),5.6,.8,PET,.6,.8,g); f.ring((0,.4,0),(0,1,0),4.8,.8,AMBK); f.ell((4.0,-.4,0),(3.6,.8,4.0),DARK); f.disc((4.9,2.6,0),(1,.1,0),1.5,.5,BRASS)
        for z in(1,-1): H.ring((-.6,-5.2,6.6*z),(.2,0,1),1.7,.5,BRASS)
    def gear(s,B,W,q):
        g=B.grp(); B.ell((6.2,17,0),(4.0,8.2,6.4),CRM,1.6,g); B.ell((7.4,9,0),(4.4,6.6,7.6),CRM,1.6,g); B.curve([(8.0,24,4.6),(5.4,27.8,6.4),(-1,29,6.0)],.95,.95,STRAP,5); B.curve([(8.0,24,-4.6),(5.4,27.8,-6.4),(-1,29,-6.0)],.95,.95,STRAP,5); B.box((10.0,19.5,1.6),(.5,1.8,2.6),.3,PET); [B.ell((9.6,24,z),1.1,BRASS) for z in(4.4,-4.4)]
        # ticket roll on the hip, one long strip coming off it; money tin beside it
        o=q['belt']; wd=o.R.T@A(*q['wind']); dn=o.R.T@A(0,-1,0); c=A(-1.5,-3.6,12.2); o.disc(c,(0,0,1),4.6,1.8,TIK,.5); o.disc(c+A(0,0,2.0),(0,0,1),1.5,.4,DARK); G=[]
        for i in range(9): t=i/8; p=c+A(-4.4,0,0)+dn*17*t+wd*(1.05*t**1.4)+A(-2.4*t+1.1*math.sin(i*1.4),1.7*t*math.sin(i*1.5),2.2*t*math.cos(i*1.5)); G.append([p+A(0,0,-1.8),p+A(0,0,1.8)])
        o.sheet(G,.55,TIK,.2); [o.box((G[i][0]+G[i][1])/2,(.9,.42,1.9),.1,BRED) for i in(2,4,6,8)]
        o.box((6.6,-5,9.0),(3.2,3.2,2.6),.8,IRON,R=ry(-52)); o.box((6.6,-1.6,9.0),(3.4,.6,2.8),.3,BRASS,R=ry(-52)); o.box((6.6,-1.1,9.0),(1.4,.35,.4),.1,DARK,R=ry(-52))
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(d,u)); f.cone((-30,0,0),(50,0,0),2.3,2.0,BAR); f.box((-32,0,0),(5.2,4.6,4.0),1.2,IRON); f.ring((-25.6,0,0),(1,0,0),2.6,1.0,BRASS); f.disc((52.5,0,0),(0,0,1),5.4,1.1,BRED,.5); f.disc((52.5,0,1.3),(0,0,1),3.6,.4,CRP,.2); f.disc((52.5,0,-1.3),(0,0,1),3.6,.4,CRP,.2); f.box((52.5,0,1.8),(2.6,.8,.3),.1,DARK); [f.ring((x,0,0),(1,0,0),2.3,.6,IRON) for x in(47,-20)]
M=Toll(); C=dict(size=(320,236),foot=(150,22)); D=lambda **k:M.shot(k,**C); E=dict(eR=(-.7,-.6,.7),eL=(.3,-.9,-.5))
FT=dict(fR=(-15,7,9),fL=(12,7,-7)); H_=lambda pel,g,d,fR=(-15,7,9),fL=(12,7,-7),gap=15,**k:D(**hold(pel,fR,fL,g,d,lead='L',gap=gap,**{**E,**k}))
def rows():
    I=lambda b=0,**k:H_((-3,35.5-b,0),(14,52-b*.7,5),(.20,1,0),**{**dict(lean=6,twist=10,hyaw=8,wind=(-2-b,0,0)),**k})
    idle=[I(),I(.8),I(1.5),I(.7)]
    rn=[D(**march(i,(12,52,3),(.42,.90,0),gap=15,**{**E,'wind':(-9,3+i%2,0)})) for i in range(6)]
    pay=[I(.4,hyaw=4,face='talk'),D(pel=(-2,35,0),**FT,lean=8,twist=-4,hyaw=2,hR=(-13,47,20),eR=(-.9,-.3,.5),wpn=('R',(-.10,1,0),(1,0,0)),hL=(27,54,-6),eL=(.2,-1,-.3),open='L',face='talk'),D(pel=(-2,35,0),**FT,lean=8,twist=-4,hyaw=2,hR=(-13,47,20),eR=(-.9,-.3,.5),wpn=('R',(-.10,1,0),(1,0,0)),hL=(28,57,-6),eL=(.2,-1,-.3),open='L',face='grin')]
    w1=[H_((-4,35,0),(2,58,4),(-.30,.95,0),lean=2,twist=-10,hyaw=8,wind=(1,1,0)),H_((-7,33,0),(-15,60,-3),(-.88,.46,-.1),lean=-4,twist=-78,hyaw=14,face='angry',wind=(3,1,0),eR=(.2,-.9,.4),eL=(-.6,-.7,-.3)),H_((-8,32.4,0),(-17,60,-3),(-.93,.36,-.1),lean=-6,twist=-84,hyaw=14,face='angry',wind=(4,1,0),eR=(.2,-.9,.4),eL=(-.6,-.7,-.3))]
    a1=[H_((-1,33,0),(8,50,-14),(.55,.12,-.83),fL=(16,8,-7),lean=10,twist=-50,hyaw=8,face='shout',wind=(-8,3,0)),H_((6,29,0),(27,44,2),(1,-.03,.05),fR=(-20,9,8),fL=(21,7,-7),pR=-26,lean=22,twist=-8,face='shout',wind=(-20,9,0)),H_((6,29,0),(22,42,12),(.80,-.06,.6),fR=(-20,8,8),fL=(21,7,-7),pR=-22,lean=20,twist=24,face='angry',wind=(-10,5,0)),H_((0,33,0),(17,48,8),(.62,.74,.2),fL=(15,7,-7),lean=12,twist=12)]
    w2=[H_((-3,33,0),(12,46,5),(.1,1,0),lean=12,twist=8,face='angry'),H_((-4,38,0),(5,72,6),(-.16,1,0),lean=-6,twist=12,hyaw=10,hpitch=8,face='angry',wind=(2,-2,0),eR=(-.7,-.2,.7),eL=(.6,-.3,-.7)),H_((-5,39,0),(3,75,6),(-.24,1,0),fL=(12,10,-7),pL=14,lean=-9,twist=14,hyaw=10,hpitch=8,face='angry',wind=(3,-2,0),eR=(-.7,-.2,.7),eL=(.6,-.3,-.7))]
    a2=[H_((3,34,0),(27,60,2),(.86,.5,0),fR=(-18,8,8),fL=(19,8,-7),lean=18,twist=-6,face='shout',wind=(-10,12,0)),H_((7,26,0),(27,31,2),(.93,-.37,0),fR=(-21,9,8),fL=(23,7,-7),pR=-30,lean=40,twist=-14,face='shout',wind=(-14,20,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((6,27,0),(26,31.6,2),(.93,-.36,0),fR=(-21,8,8),fL=(23,7,-7),pR=-26,lean=37,twist=-12,face='angry',wind=(-6,8,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((0,32,0),(18,44,5),(.8,.6,0),fL=(17,7,-7),lean=18,twist=4)]
    ht=[D(**{**hits()[0],'hatt':18,'wpn':('R',(.3,.95,.1),(-1,.3,0))}),D(**{**hits()[1],'wpn':('R',(.55,.83,.1),(-.8,.5,0))})]
    sg=[D(yaw=42,hyaw=8,lean=24+b*2,pel=(-4,30-b,0),fR=(-16,7,8),fL=(9,7,-6),hR=(19,46,12),hL=(18,58,-1),wpn=('R',(.02,1,0),(1,0,0)),eR=(-.4,-.6,.7),eL=(.5,-.6,-.4),hpitch=-12-b*3,face='hurt',hatt=-8,wind=(-1,0,0)) for b in(0,1.6)]
    K=dict(yaw=46,pel=(-4,21,0),fR=(-21,7,9),fL=(8,7,-7),kR=(1,-.2,.3),pR=-55)
    de=[H_((-6,33,0),(12,46,6),(.7,.7,0),lean=0,face='shock',hatt=12,wind=(3,2,0)),D(**K,lean=16,hR=(12,40,17),wpn=('R',(.8,.58,0),(-.6,.8,0)),hL=(20,45,-6),eL=(.3,-.9,-.4),face='hurt',hpitch=-12,hatt=-6),D(**K,lean=6,hR=(-15,41,19),eR=(-.9,-.2,.5),wpn=('R',(-.10,1,0),(1,0,0)),hL=(30,40,2),eL=(.2,-1,-.3),open='L',face='sad',hpitch=-8),D(**K,lean=12,hR=(-15,40,19),eR=(-.9,-.2,.5),wpn=('R',(-.12,1,0),(1,0,0)),hL=(33,36,6),eL=(.2,-1,-.3),open='L',face='calm',hpitch=-16)]
    return [('Idle','the gate is up',idle,'16 16 16 16'),('Run','',rn,'8 8 8 8 8 8'),('Asks for the fare','now and then, before a warning',pay,'10 14 20'),('Warning 1','swings the gate right round, back to us',w1,'8 10 16'),('Attack 1','the gate comes round level',a1,'4 18 8 10'),('Warning 2','the gate goes all the way up',w2,'8 12 16'),('Attack 2','and comes down',a2,'4 22 10 12'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','holds on to the gate',sg,'16 16'),('Defeated','lifts the gate and lets you through',de,'10 14 12 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][1],R[3][2][2],R[4][2][1],R[5][2][2],R[6][2][1],R[7][2][0],R[9][2][0],R[10][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('toll-keeper','The Toll Keeper','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the far sleeve and the apron merge a little in the sweep.',move=-1.6,fx=500)
