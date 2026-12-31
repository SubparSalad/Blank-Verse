"""Footpad: the plainest robber on the road. Patched coat, stocking cap, a blackthorn cudgel and a bag to put over your head."""
from folk2 import *
import sys
COAT=cloth('1c140c 33251a 4e3a28 6c543a 8e7452',.12,7); PNT=cloth('14161a 242830 383e4a 505866 6e7886',.08,5); CAP=cloth('2a0e0a 4a1a12 6e2a1c 96422c c06844',.08,2); PATCH=cloth('16281c 264430 3a6446 588a62',.1,9); SHIRT=cloth('6a6248 9a9070 c6bc98 e8e0c0',.05,3); SCARF=cloth('14283a 224260 346088 5084ac',.05,4); SACK=cloth('3a2a14 5e4624 82683a a88c54 d0b478',.1,6); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); WD=Mat('140a06 2a160c 462814 643c20 865a34',gloss=.35); HAIR=Mat('1a0e06 321c0a 4e3014 6a4620'); ROPE=Mat('4a3820 7a6238 b09660')
class Foot(Big):
    k=1.0; sk='fair'; coat=COAT; sleeve=COAT; cuff=PATCH; pant=PNT; boot=Mat('100b09 1f1510 33241a 4c3726 6a5038'); bootcuff=LTH; belt=ROPE; buckle=ROPE; chest=(6.8,8.2,9.2); waist=(5.8,7.4,7.4); hw=1.0; bw=1.0; ar=1.05; lr=1.0; hs=2.7; bs=1.05; glove=None; loose=1.04; brow=(70,40,20); eye=(70,70,60); lip=(160,80,70); tail=(COAT,13,45,315,3.0,6.8,8.0,5,15,.6,.4); bstrap=True; bare=False
    def __init__(s): super().__init__(); d=1.0; s.hipw=4.8; s.shw=9.2; s.shy=22.4*d; s.thigh=18.0*d; s.shin=17.0*d; s.ua=12.6*d; s.fa=12.4*d; s.neck=(2.0,33.8*d,0)
    def leggear(s,n,hip,kn,ank,toe,side,q):
        if side<0: n.ell(kn+toe*3.6,(2.2,3.0,3.0),PATCH,.5)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        H.ell((-3.0,.4,0),(5.6,5.6,6.4),HAIR,1.5); beard(H,HAIR,1,5,False)
        if not q.get('cap',1): H.ell((-1.0,3.6,0),(6.6,5.0,6.4),HAIR,1.4); return
        s.capn(H.at((-.4,4.4,0),rz(-6+q.get('ctip',0))),wd)
    def capn(s,f,wd=A(0,0,0)):
        g=f.grp(); f.ell((0,.6,0),(7.4,5.2,7.0),CAP,1.2,g); f.ring((.2,-.8,0),(0,1,0),6.9,1.3,CAP); f.chain([(-3,3.6,0),A(-9.6,3.0,0)+wd*.3,A(-13,-2,0)+wd*.7],[4.4,2.8,1.2],CAP,1.0,g); f.ell(A(-13.6,-3.6,0)+wd*.8,(1.9,1.9,1.9),SHIRT)
    def gear(s,B,W,q):
        k=s.k; B.ell((6.4,23*k,0),(1.4,5.0,4.0),SHIRT,.6); B.ring((1.2,28.6*k,0),(.14,1,0),4.0,1.9,SCARF,1.1,1.0); B.ell((-1,20*k,8.6),(3.4,3.2,1.2),PATCH,.3)
        o=q['belt']
        if q.get('bag',1): o.ell((-4.6,-6.0,9.4),(4.0,5.4,2.6),SACK,1.0); o.ring((-4.4,-1.2,9.4),(.1,1,0),1.8,.7,ROPE)
    def weapon(s,n,q,g,d,u):
        """blackthorn cudgel: g grip, d to the knob"""
        f=n.at(g,frame(d,u)); f.chain([(-5,0,0),(6,.3,0),(15,-.3,0),(21,0,0)],[1.3,1.4,1.8,2.4],WD,.6); f.ell((24,0,0),(4.0,3.6,3.6),WD,1.0); [f.cone((x,y,0),(x+.8,y*1.8,0),1.0,.3,WD,.3) for x,y in((9,1.6),(16,-2.0),(23,3.2))]
    def bag_(s,f):
        g=f.grp(); f.cone((0,0,0),(0,-13,0),2.4,7.0,SACK,1.6,g); f.ell((0,-12,0),(6.8,3.4,6.0),SACK,1.6,g); f.ring((0,-.6,0),(0,1,0),2.6,.8,ROPE)
    def extra(s,n,q):
        if q.get('sack') is not None:
            off,a=q['sack']; s.bag_(n.at(q['wL']+A(*off),rz(a)))
        if q.get('loose_cap'): c,a=q['loose_cap']; s.capn(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
        if q.get('coin'): p=q['wL']+A(1,4,1); n.disc(p,(.2,0,1),2.6,1.0,BRASS,.4)
M=Foot(); C=dict(size=(320,220),foot=(152,22)); D=shooter(M,C); FT=dict(fR=(-12,6,8),fL=(12,6,-8))
def rows():
    CU=dict(wpn=('R',(-.35,.93,.1),(.93,.35,0)),hR=(3,46,18),eR=(-.8,-.7,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,33.4-b*.7,0),yaw=42,**FT,lean=8+b,twist=0,hyaw=8,hL=(16,32+b,-11),eL=(-.5,-.8,-.7),wind=(-1-b*.4,0,0),face='grin'),**CU,**k})
    slap=dict(wpn=('R',(.75,.66,.05),(.66,-.75,0)),hR=(8,37,17),hL=(20,43,2),eR=(-1,-.3,.6),eL=(.2,-1,-.5),open='L')
    idle=[I(0),I(.6,**slap),I(1.0,**{**slap,'wpn':('R',(.6,.8,.05),(.8,-.6,0))}),I(.5,hyaw=40,face='shut')]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,33.2+dy*.8,0),lean=10,hyaw=8,wpn=CU['wpn'],hR=(3,46+dy,18),eR=CU['eR'],hL=(4+14*sw,32+abs(sw)*3,-13),eL=(-.8,-.6,-.5),wind=(-5,1+i%2,0),face='grin'); walk.append(D(**p))
    W=lambda hR,d,**k:I(0,**{**dict(hR=hR,wpn=('R',d,(d[1],-d[0],0)),hL=(20,44,-8),eL=(0,-1,-.6),open='L',face='angry'),**k})
    w1=[W((-4,52,19),(-.45,.89,0),lean=2,twist=14),W((-10,62,18),(-.85,.52,0),lean=-6,twist=30,hyaw=4),W((-12,66,16),(-.99,.12,0),lean=-10,twist=38,hyaw=2,face='shout',eR=(-.9,.3,.6))]
    S1=dict(yaw=42,fR=(-18,8,8),fL=(21,6,-8),pR=-26,hyaw=4,hL=(-6,44,-16),eL=(-.7,-.3,-.7),open='L',face='shout')
    a1=[W((10,70,13),(.35,.94,0),pel=(2,34,0),lean=8,twist=-4,face='shout',fL=(16,8,-8),pR=-16,eR=(0,-.3,1),wind=(-7,3,0)),D(**{**dict(pel=(8,28,0),**S1,lean=30,twist=-30,wpn=('R',(.93,-.36,0),(.36,.93,0)),hR=(31,41,11),eR=(-.3,0,1),wind=(-11,8,0))}),D(**{**dict(pel=(8,27.4,0),**S1,lean=32,twist=-34,wpn=('R',(.8,-.6,0),(.6,.8,0)),hR=(29,31,11),eR=(-.3,.1,1),wind=(-7,5,0))}),I(.5)]
    B_=dict(wpn=('R',(-.6,-.8,.1),(-.8,.6,0)),hR=(-7,32,19),eR=(-1,-.1,.6),face='grin')
    K=lambda pel,hL,off,a,**k:D(**{**B_,**FT,**dict(pel=pel,yaw=42,hyaw=6,hL=hL,eL=(-.2,-.8,-.7),sack=(off,a),bag=0,lean=12,wind=(-2,0,0)),**k})
    w2=[K((-2,33,0),(16,40,2),(1,0,1),0,lean=16,hpitch=6),K((-4,32,0),(10,50,-10),(1,0,1),-60,lean=4,twist=-6),K((-6,31,0),(-4,60,-14),(0,1,1),-110,lean=-4,twist=-18,face='angry',eL=(.2,-.4,-.9))]
    a2=[K((3,33,0),(12,70,-6),(1,0,1),140,fL=(16,8,-8),pR=-16,lean=14,twist=8,face='shout'),K((9,29,0),(34,58,-2),(1,0,1),96,fR=(-18,8,8),fL=(22,6,-8),pR=-26,lean=28,twist=22,face='shout',wind=(-11,5,0)),K((8,28,0),(31,48,-2),(2,0,1),24,fR=(-18,8,8),fL=(22,6,-8),pR=-24,lean=30,twist=22,face='grin',wind=(-6,3,0)),I(.5)]
    ht=[D(**{**hits()[0],'pel':(-6,33,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-4,50,23),'hL':(8,62,-14),'ctip':22}),D(**{**hits()[1],'pel':(-3,30,0),'lean':32,'wpn':('R',(.6,-.8,0),(.8,.6,0)),'hL':(14,34,-4)})]
    sg=[D(pel=(-2,29-b,0),yaw=40,**FT,lean=22+b*3,hyaw=8,hpitch=-10-b*3,hR=(17,38-b,18),eR=(-.6,-.3,.9),hL=(10,48-b,-2),eL=(.2,-.9,-.7),wpn=((18,24,19),(.05,-1,0),(1,.05,0)),face='hurt',ctip=-14,wind=(-1,0,0)) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-5,19,0),fR=(-21,6,9),fL=(13,6,-8),kR=(1,-.6,.3),pR=-60,wpn=None,bag=0)
    FL=((2,3,28),(1,0,.05),(0,1,0))
    de=[D(pel=(-5,30,0),yaw=44,fR=(-9,6,8),fL=(12,10,-8),pL=20,lean=-14,hR=(-6,60,20),hL=(18,58,-15),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((22,26,22),(.6,-.8,.2),(.8,.6,0)),cap=0,loose_cap=((-6,78,0),30),wind=(5,2,0)),D(**{**S,'wpn':FL},lean=14,hR=(10,42,12),hL=(12,42,-7),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),cap=0,loose_cap=((27,4,4),-8),face='sad',hpitch=-12),D(**{**S,'wpn':FL},lean=8,hR=(12,38,12),hL=(25,42,-4),eR=(-.5,-.7,.8),eL=(.1,-1,-.6),open='L',cap=0,loose_cap=((27,4,4),-8),coin=1,face='sad',hpitch=2),D(**{**S,'wpn':FL},lean=10,hR=(12,38,12),hL=(28,45,-3),eR=(-.5,-.7,.8),eL=(.1,-1,-.6),open='L',cap=0,loose_cap=((27,4,4),-8),coin=1,face='happy',hpitch=6)]
    return [('Idle','taps the cudgel in his palm',idle,'18 10 10 24'),('Walk','',walk,'10 10 10 10 10 10'),('Warning 1','draws the cudgel back',w1,'8 10 16'),('Attack 1','clubs',a1,'4 20 14 14'),('Warning 2','shakes out the bag',w2,'10 10 18'),('Attack 2','bags your head',a2,'4 10 18 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','leans on the cudgel',sg,'16 16'),('Defeated','hands back the last coin he took',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[0][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('footpad','Footpad','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the patches are only a few pixels.',move=-1.4,fx=480)
