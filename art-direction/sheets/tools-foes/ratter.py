"""Rat Catcher: wiry, grizzled, gone into robbery. A long-handled net, a belt of traps and one very calm ferret."""
from folk2 import *
import sys
COAT=cloth('14160c 262a16 3c4224 585e36 7a8050',.14,8); PNT=cloth('1c120c 30221a 4a362a 6a5240 8c7058',.1,5); HAT=cloth('100c0a 1f1814 33281f 4a3c30 685646',.07,2); SHIRT=cloth('6a5a40 9a8660 c4b088 e6d6b0',.05,3); SCARF=cloth('3a0a0c 66141a 9a2426 cc4438',.06,3); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); WD=Mat('28140a 4a2810 70421c 96622e bc8a4a',gloss=.3); IRON=Mat('141a20 2c363e 4e5c66 7c8c94 c4d0d4',gloss=.6); NET=Mat('8a7a50 b8a874 e0d4a0'); HAIR=Mat('4a4844 6e6c66 96948c c0beb4'); FUR=Mat('a89878 d8cca8 f4ecd0 fffbe8'); FURD=Mat('3a2a1a 5a4430 7a6248')
def ferret(f,q=None):
    """long, pale, dark mask; head toward +x"""
    g=f.grp(); f.chain([(-6,0,0),(-2,1.2,0),(2.5,1.0,0),(5.5,2.8,0)],[1.9,2.4,2.2,1.9],FUR,1.2,g); f.ell((6.8,3.6,0),(2.4,2.0,2.0),FUR,1.0,g); f.ell((8.8,3.0,0),(1.4,1.0,1.1),FUR,.6,g)
    f.ell((7.4,3.9,0),(1.0,.8,2.15),FURD,0); f.ell((10.1,3.2,0),(.5,.5,.5),FURD,0); [f.ell((6.0,5.4,1.2*z),(.8,1.0,.7),FURD,.2) for z in(1,-1)]
    f.chain([(-5.6,0,0),(-9.6,-.8,0),(-12,1.0,0)],[1.3,1.0,.5],FURD,.4)
    [f.cone((x,-.4,z),(x+.6,-3.0,z),.8,.7,FURD,.3) for x in(-3.4,3.0) for z in(1.4,-1.4)]
def trap(f):
    f.box((0,0,0),(3.6,2.6,2.2),.5,WD); [f.cone((x,-2.4,2.4),(x,2.4,2.4),.35,.35,IRON,.1) for x in(-2.2,0,2.2)]; f.ring((0,3.2,0),(0,0,1),1.2,.4,IRON)
class Rat(Big):
    k=1.0; sk='tan'; coat=COAT; sleeve=COAT; cuff=LTH; pant=PNT; boot=Mat('100b09 1f1510 33241a 4c3726 6a5038'); bootcuff=LTH; belt=LTH; buckle=BRASS; chest=(5.8,7.8,8.4); waist=(5.0,6.8,6.4); hw=.92; bw=.92; nk=.9; ar=.94; lr=.92; hs=2.5; bs=1.1; glove=LTH; loose=.96; brow=(110,110,105); eye=(70,80,50); lip=(150,80,70); tail=(COAT,17,50,310,3.4,6.6,7.8,6,15,.7,.6); bstrap=True; bare=False
    def __init__(s): super().__init__(); d=1.0; s.hipw=4.5; s.shw=8.6; s.shy=22.0*d; s.thigh=17.6*d; s.shin=17.0*d; s.ua=12.8*d; s.fa=12.8*d; s.neck=(2.6,33.0*d,0)
    def hat(s,H,q):
        H.ell((-3.2,0,0),(5.4,5.6,6.3),HAIR,1.5); beard(H,HAIR,2,7,True); H.ell((8.2,-1.2,0),(1.9,1.3,1.3),s.facem,1.0)
        if not q.get('hat',1): H.ell((-2.0,2.4,0),(5.6,4.4,6.2),HAIR,1.4); return
        s.cap_(H.at((-.6,4.6,0),rz(-8+q.get('tip',0))))
    def cap_(s,f):
        g=f.grp(); f.ell((-.4,1.0,0),(6.8,4.6,6.6),HAT,1.0,g); f.disc((2.0,-.8,0),(-.12,1,0),9.4,1.0,HAT,.7,.8,g); f.ring((.0,.6,0),(0,1,0),6.5,.9,LTH); [f.ring((x,1.4,6.4),(0,.1,1),1.3,.45,IRON) for x in(-2,2)]
    def gear(s,B,W,q):
        k=s.k; B.ell((5.6,23*k,0),(1.4,4.6,3.6),SHIRT,.6); B.ring((1.2,28.2*k,0),(.14,1,0),3.8,1.7,SCARF,1.1,1.0); B.curve([(3,28*k,8.6),(6.8,18*k,6),(3.2,9*k,8.0)],1.0,1.0,LTH,8)
        o=q['belt']
        if q.get('traps',1): trap(o.at((1.5,-6.4,9.4),rz(8))); trap(o.at((-7.2,-6.0,6.6),rz(-10)@ry(-40)))
        o.ring((8.4,-3.6,-3),(1,0,.3),2.4,.7,IRON)
    def weapon(s,n,q,g,d,u):
        """long net: g grip, d toward the hoop"""
        f=n.at(g,frame(d,u)); f.cone((-13,0,0),(23,0,0),1.15,1.15,WD); f.ring((-13.6,0,0),(1,0,0),1.2,.8,IRON); f.cone((-3,0,0),(3,0,0),1.5,1.5,LTH,.3)
        if q.get('net',1):
            R=8.2; c=A(23+R,0,0); f.ring(tuple(c),(0,0,1),R,1.0,IRON); b=q.get('bag',1.0); tip=c+A(-2.0,-13*b,0)
            for i in range(7):
                a=math.radians(i*60-90 if i<6 else 90); p=c+A(math.cos(a)*R,math.sin(a)*R,0); f.chain([tuple(p),tuple((p+tip)/2+A(0,-1.6,1.6)),tuple(tip)],[.4,.4,.4],NET,.2)
            f.ring(tuple(c+A(-1,-6.4*b,0)),(0,1,0),5.2,.4,NET)
    def extra(s,n,q):
        fr=q.get('ferret','sh')
        if fr=='sh': ferret(n.at(q['sL']+A(-1.5,6.4,1.0),ry(q.get('fyaw',-18))))
        elif fr=='hand': ferret(n.at(q['wL']+A(1,2.4,1.5),ry(-30)@rz(q.get('frz',12))))
        elif fr: c,a,yw=fr; ferret(n.at(A(*c)*s.k+A(q['x'],0,0),ry(yw)@rz(a)))
        if q.get('loose_hat'): c,a=q['loose_hat']; s.cap_(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
M=Rat(); C=dict(size=(380,250),foot=(182,24)); D=shooter(M,C); FT=dict(fR=(-13,6,8),fL=(12,6,-8))
def rows():
    PO=dict(wpn=('R',(-.42,.9,.02),(.9,.42,0)),hR=(2,30,18),eR=(-1,-.2,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-2,32-b*.7,0),yaw=42,**FT,lean=14+b,twist=0,hyaw=8,hpitch=8,hL=(14,34+b,-12),eL=(-.5,-.8,-.7),wind=(-1-b*.4,0,0),face='grin'),**PO,**k})
    idle=[I(0),I(.8,fyaw=10),I(1.2,hL=(14,52,-4),eL=(-.1,-1,-.7),hyaw=30,face='happy',fyaw=40),I(.4)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,31.6+dy*.8,0),lean=18,hyaw=8,hpitch=12,wpn=('R',(-.6,.8,.05),(.8,.6,0)),hR=(6,44+dy,18),eR=(-.8,-.8,.6),hL=(6+13*sw,32+abs(sw)*3,-13),eL=(-.8,-.6,-.5),wind=(-5,1+i%2,0),face='grin'); walk.append(D(**p))
    W=lambda hR,d,hL,**k:I(0,**{**dict(hR=hR,wpn=('R',d,(d[1],-d[0],0)),hL=hL,eL=(0,-1,-.6),open='L',face='angry'),**k})
    w1=[W((-2,50,19),(-.2,.98,0),(18,44,-8),lean=6,twist=14),W((-8,58,18),(-.78,.62,0),(20,48,-8),lean=-2,twist=28,hyaw=4,bag=.8),W((-10,60,16),(-.99,.1,0),(21,52,-8),lean=-8,twist=36,hyaw=2,face='shout',bag=.6)]
    S1=dict(yaw=42,fR=(-19,8,8),fL=(22,6,-8),pR=-26,hyaw=4,open='')
    a1=[W((10,66,12),(.3,.95,0),(12,50,-10),pel=(2,33,0),lean=12,twist=-4,face='shout',fL=(17,8,-8),pR=-16,wind=(-7,3,0),eR=(0,-.3,1)),D(**{**dict(pel=(8,28,0),**S1,lean=30,twist=-24,wpn=('R',(.97,-.24,0),(.24,.97,0)),hR=(26,40,12),eR=(-.3,0,1),hL=(8,38,-4),eL=(-.5,-.5,-.8),wind=(-11,7,0),bag=.7,face='shout')}),D(**{**dict(pel=(8,27,0),**S1,lean=34,twist=-26,wpn=('R',(.86,-.5,0),(.5,.86,0)),hR=(24,31,12),eR=(-.3,.1,1),hL=(8,32,-4),eL=(-.5,-.4,-.8),face='grin',wind=(-7,5,0),bag=1.2)}),I(.5)]
    F=dict(wpn=('R',(-.3,.95,0),(.95,.3,0)),hR=(-3,34,19),eR=(-1,-.1,.6),net=1)
    K=lambda pel,hL,**k:I(0,**{**F,**dict(pel=pel,hL=hL,eL=(-.2,-.8,-.8),open='',ferret='hand'),**k})
    w2=[K((-2,32,0),(14,50,-6),face='happy',lean=8,hyaw=30),K((-4,31,0),(2,54,-8),lean=2,twist=-14,face='grin'),K((-6,30,0),(-10,60,-12),lean=-6,twist=-30,hyaw=4,face='angry',eL=(.2,-.4,-.9),frz=30)]
    T=lambda pel,hL,fr,**k:I(0,**{**F,**dict(pel=pel,hL=hL,open='L',eL=(.1,-.7,-.8),ferret=fr,face='shout'),**k})
    a2=[T((3,33,0),(14,70,-6),((26,74,-6),10,-20),lean=14,twist=8,fL=(16,8,-8),pR=-16),T((9,29,0),(32,54,-4),((50,60,-2),-12,-20),fR=(-18,8,8),fL=(22,6,-8),pR=-26,lean=26,twist=22,wind=(-11,5,0)),T((8,29,0),(29,46,-4),((74,38,0),-42,-20),fR=(-18,8,8),fL=(22,6,-8),pR=-24,lean=26,twist=20,face='grin'),I(.5,ferret=((34,10,8),0,150))]
    ht=[D(**{**hits()[0],'pel':(-6,33,0),'wpn':('R',(.25,.97,0),(.97,-.25,0)),'hR':(-4,46,23),'hL':(8,60,-14),'tip':24,'ferret':((-24,66,4),30,160)}),D(**{**hits()[1],'pel':(-3,30,0),'lean':32,'wpn':('R',(.5,-.86,0),(.86,.5,0)),'hL':(14,34,-4),'bag':.5})]
    sg=[D(pel=(-2,29-b,0),yaw=40,**FT,lean=22+b*3,hyaw=8,hpitch=-8-b*3,hR=(17,40-b,19),eR=(-.6,-.3,.9),hL=(12,44-b,-2),eL=(.2,-.9,-.7),wpn=((18,28,20),(.03,1,0),(1,-.03,0)),face='hurt',tip=-16,wind=(-1,0,0),ferret=((24,3,10),0,150),bag=.8) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-5,19,0),fR=(-21,6,9),fL=(13,6,-8),kR=(1,-.6,.3),pR=-60,wpn=None,traps=0)
    FL=((-4,3,28),(1,0,.02),(0,1,0))
    de=[D(pel=(-5,30,0),yaw=44,fR=(-9,6,8),fL=(12,10,-8),pL=20,lean=-14,hR=(-6,60,20),hL=(18,58,-15),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((22,28,22),(.5,.86,.1),(.86,-.5,0)),hat=0,loose_hat=((-6,78,0),30),ferret=((28,56,-8),30,-20),wind=(5,2,0)),D(**{**S,'wpn':FL},net=0,lean=14,hR=(10,42,12),hL=(12,42,-7),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),face='sad',hpitch=-12,hat=0,loose_hat=((28,4,6),0),ferret=((26,8,8),6,160)),D(**{**S,'wpn':FL},net=0,lean=12,hR=(20,36,10),hL=(22,38,-4),eR=(-.5,-.7,.8),eL=(.1,-1,-.6),open='RL',hat=0,loose_hat=((28,4,6),0),face='sad',hpitch=0,ferret=((27,38,6),8,160)),D(**{**S,'wpn':FL},net=0,lean=14,hR=(24,40,10),hL=(26,42,-4),eR=(-.5,-.7,.8),eL=(.1,-1,-.6),open='RL',hat=0,loose_hat=((28,4,6),0),face='happy',hpitch=6,ferret=((31,42,6),8,160))]
    return [('Idle','his ferret looks about',idle,'18 14 24 14'),('Walk','net over his shoulder',walk,'10 10 10 10 10 10'),('Warning 1','draws the net back',w1,'8 10 16'),('Attack 1','nets you',a1,'4 8 20 14'),('Warning 2','takes the ferret in hand',w2,'12 10 18'),('Attack 2','throws the ferret',a2,'4 10 14 16'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','leans on the net pole',sg,'16 16'),('Defeated','offers you the ferret',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][2],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('rat-catcher','Rat Catcher','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the netting is only a few threads.',move=-1.3,fx=500)
