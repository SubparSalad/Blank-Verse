"""Housebreaker: long, springy, masked, with a crowbar, a grapnel and a sack of other people's candlesticks."""
from folk2 import *
import sys
MID=cloth('0c0e22 171a3c 262c5e 3e4a8a 6470b4',.05,4); MIDL=cloth('12142a 22264a 363e6c 525e94 7a88bc',.05,2); SASH=cloth('4a0610 820e1c be2430 ea4c44 ff8a70',.05,3); HOOD=cloth('0a0a14 141624 22263c 343a5a 505880',.06,8); SOFT=Mat('0c0b10 17151d 26232f 393545 55506a'); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); HAIR=Mat('5a2a06 8a460c be6a16 e8962c ffc460',gloss=.3); BLK=Mat('060608 0e0e14 191922'); SACK=cloth('3a2a14 5e4624 82683a a88c54 d0b478',.1,6); ROPE=Mat('6a5228 9c8044 d0b470'); IRON=Mat('141a20 2c363e 4e5c66 7c8c94 c4d0d4',gloss=.6); BRASS_=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.7,bias=.08)
def stick(f,s=1.):
    """a candlestick, standing up from its base"""
    f.ell((0,0,0),(2.6*s,1.0*s,2.6*s),BRASS_); f.cone((0,0,0),(0,8*s,0),.9*s,.9*s,BRASS_,.4); f.ell((0,3*s,0),(1.6*s,1.2*s,1.6*s),BRASS_); f.ell((0,8.6*s,0),(2.0*s,.9*s,2.0*s),BRASS_)
class Burg(Big):
    k=1.04; sk='fair'; coat=MID; sleeve=MIDL; cuff=LTH; pant=HOOD; boot=SOFT; bootcuff=LTH; belt=SASH; buckle=SASH; chest=(5.6,7.6,7.8); waist=(4.7,6.6,5.8); hw=.92; bw=.86; nk=.9; ar=.92; lr=.9; hs=2.3; bs=.92; glove=SOFT; loose=.86; brow=(150,80,20); eye=(40,130,90); lip=(190,80,80); tail=None; bstrap=False; bare=False; headk=1.
    def __init__(s): super().__init__(); d=1.05; s.hipw=4.4; s.shw=8.0; s.shy=22.2*d; s.thigh=19.4*d; s.shin=18.4*d; s.ua=12.8*d; s.fa=12.8*d; s.neck=(1.6,34.0*d,0)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        H.ring((0,.7,0),(.04,1,0),6.3,1.75,BLK,1.0); [H.stamp(A(8.0,.9,z),(1,0,.25*np.sign(z)),['w'],{'w':'f4f8ff'}) for z in(-2.3,2.3)]
        H.chain([(-6,.6,2),A(-10.6,-1,3.4)+wd*.3,A(-13.6,-3.6,4)+wd*.7],[1.2,1.0,.4],BLK,.4)
        if q.get('hood',1):
            g=H.grp(); H.ell((-2.4,2.8,0),(7.0,6.0,7.0),HOOD,1.4,g); H.ell((-4.6,-1.4,0),(4.6,6.2,6.4),HOOD,1.6,g); H.chain([(-6,3,0),A(-11,0,0)+wd*.25,A(-14.6,-5,.6)+wd*.6],[3.6,2.2,.6],HOOD,.8,g)
        else: H.ell((-2.0,3.0,0),(6.6,5.4,6.6),HAIR,1.4); H.chain([(-6,1,0),A(-12,-4,1)+wd*.4,A(-13,-13,1.4)+wd*.9],[3.4,2.8,.8],HAIR,.7)
    def gear(s,B,W,q):
        k=s.k
        if q.get('bag',1):
            g=B.grp(); B.ell((-11.6,15*k,1.5),(7.2,8.2,7.6),SACK,1.6,g); B.ell((-9.6,23.6*k,1.5),(3.4,3.0,3.2),SACK,1.4,g); B.ring((-9.4,25.2*k,1.5),(.3,1,0),2.6,.8,ROPE)
            stick(B.at((-9.6,25.4*k,2.6),rz(24)),1.05); stick(B.at((-12.4,23.4*k,-1.6),rz(52)),.95); B.curve([(-9,24*k,5),(2,27*k,9.0),(6.4,14*k,7.4),(0,6*k,7.6)],1.0,1.0,ROPE,10)
        t=A(*q['wind']); o=q['belt']; o.chain([(-6.4,0,3),A(-11,-3,4)+t*.6,A(-13.6,-8.6,4.6)+t*1.1],[1.8,1.5,.5],SASH,.5)
        if q.get('coil',1): [o.ring((1.5,-3.6-i*.5,7.6+i*.5),(.3,.2,1),3.7-i*.5,.8,ROPE) for i in range(3)]
    def weapon(s,n,q,g,d,u):
        """crowbar: g is the grip, d runs to the claw"""
        f=n.at(g,frame(d,u)); f.cone((-5,0,0),(22,0,0),1.25,1.25,IRON); f.curve([(21.6,0,0),(26.6,.2,0),(27.6,4.6,0),(25.4,7.4,0)],1.4,.7,IRON,10); f.curve([(-4.6,0,0),(-7.4,.4,0),(-8.6,2.6,0)],1.25,.5,IRON,6); f.cone((-3,0,0),(3,0,0),1.6,1.6,SASH,.3)
    def grap(s,f):
        f.cone((-4,0,0),(3,0,0),1.1,1.1,IRON); f.ring((-4.6,0,0),(0,0,1),1.6,.6,IRON)
        for v in((0,1,0),(0,-1,0),(0,.1,1)): v=A(*v); f.curve([(2.4,0,0),A(5.6,0,0)+v*3.4,A(2.6,0,0)+v*5.2,A(.4,0,0)+v*4.6],1.1,.45,IRON,9)
    def extra(s,n,q):
        if q.get('hook'):
            pts,ang=q['hook']; a=q['wR']; P=[a]+[A(*p)*s.k+A(q['x'],0,0) for p in pts]; n.chain(P,[.8]*len(P),ROPE,.3); n.S.layer='weapon'; s.grap(n.at(P[-1],rz(ang))); n.S.layer='body'
        if q.get('hold'): stick(n.at(q['wL']+A(.6,0,1),rz(q.get('tilt_',0))),1.3)
        for c,a in q.get('loot',()): stick(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)),1.25)
M=Burg(); C=dict(size=(320,230),foot=(152,22)); D=shooter(M,C); FT=dict(fR=(-13,6,7),fL=(12,6,-7))
def rows():
    CB=dict(wpn=('R',(.86,-.50,.05),(.5,.86,0)),hR=(9,41,15),eR=(-1,-.2,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-2,32-b*.8,0),yaw=40,**FT,lean=22+b*1.4,twist=0,hyaw=6,hpitch=14,hL=(18,40+b,-9),eL=(-.4,-1,-.6),open='L',wind=(-3-b*.5,0,0),face='grin'),**CB,**k})
    idle=[I(0),I(.9),I(1.3,hyaw=44,face='shut'),I(.6,hyaw=-6,face='grin')]
    walk=[]
    for i,(fr,fl,y,aa) in enumerate((((10,6,7),(-9,7,-7),31,0),((5,7,7),(-4,19,-7),34,1),((-1,6,7),(9,23,-7),35,2),((-9,7,7),(10,6,-7),31,0),((-4,19,7),(5,7,-7),34,1),((9,23,7),(-1,6,-7),35,2))):
        walk.append(D(pel=(0,y,0),yaw=42,fR=fr,fL=fl,pR=(-30 if fr[1]>10 else 0),pL=(-30 if fl[1]>10 else 0),lean=16,hyaw=14,hpitch=10,wpn=('R',(-.95,.3,0),(.3,.95,0)),hR=(-6,40+aa*2,18),eR=(-1,-.2,.6),hL=(19,56-aa*2,-8),eL=(-.2,-1,-.6),open='L',wind=(-6,1+aa,0),face='grin'))
    w1=[D(pel=(-3,32,0),yaw=44,**FT,lean=16,twist=14,hyaw=4,hR=(0,52,19),eR=(-.9,-.2,.6),wpn=('R',(-.35,.94,0),(.94,.35,0)),hL=(18,48,-8),eL=(0,-1,-.6),open='L',face='angry',wind=(-2,0,0)),D(pel=(-6,31,0),yaw=44,**FT,lean=4,twist=30,hyaw=0,hR=(-12,58,18),eR=(-.8,-.1,.8),wpn=('R',(-.88,.47,0),(.47,.88,0)),hL=(20,56,-8),eL=(.2,-.9,-.6),open='L',face='angry',wind=(2,0,0)),D(pel=(-8,29,0),yaw=46,**FT,lean=-2,twist=42,hyaw=-2,hR=(-17,52,17),eR=(-.7,.3,.8),wpn=('R',(-.99,.1,0),(.1,.99,0)),hL=(20,60,-8),eL=(.3,-.9,-.6),open='L',face='shout',wind=(4,1,0))]
    S1=dict(yaw=42,fR=(-19,8,7),fL=(22,6,-7),pR=-28,hyaw=4)
    a1=[D(pel=(1,33,0),**{**S1,'fL':(16,9,-7)},lean=16,twist=4,hR=(10,66,18),eR=(-.3,-.6,.9),wpn=('R',(.4,.92,0),(.92,-.4,0)),hL=(0,50,-14),eL=(-.8,-.3,-.6),open='L',face='shout',wind=(-7,3,0)),D(pel=(9,27,0),**S1,lean=34,twist=-34,hR=(30,42,13),eR=(-.4,-.1,.9),wpn=('R',(.96,-.27,0),(.27,.96,0)),hL=(-12,52,-12),eL=(-.6,.2,-.9),open='L',face='shout',wind=(-13,10,0)),D(pel=(9,26.4,0),**S1,lean=36,twist=-42,hR=(23,30,6),eR=(-.3,.2,.9),wpn=('R',(.55,-.83,0),(.83,.55,0)),hL=(-13,54,-12),eL=(-.6,.2,-.9),open='L',face='grin',wind=(-8,8,0)),I(.5)]
    G=dict(yaw=42,hyaw=6,wpn=None,coil=0,eR=(-.7,-.5,.7),eL=(.1,-1,-.5),hL=(14,44,-6))
    W=lambda pel,h,pts,ang,**k:D(**{**G,**FT,**dict(pel=pel,hR=h,hook=(pts,ang),face='grin',lean=8),**k})
    w2=[W((-2,33,0),(8,38,17),[(10,26,18),(10,19,18)],-90,twist=0,open='L'),W((-3,33,0),(2,72,17),[(-16,76,15),(-22,66,15)],-110,twist=14,wind=(2,1,0),eR=(-.6,.3,.8)),W((-5,32,0),(4,76,16),[(16,92,13),(30,88,13)],-20,twist=26,hyaw=2,lean=0,wind=(3,1,0),eR=(-.6,.3,.8),face='shout')]
    a2=[W((3,32,0),(14,70,15),[(34,76,11),(46,66,11)],-25,fL=(17,7,-7),twist=-8,lean=14,face='shout',eR=(-.2,-.6,.9),wind=(-8,3,0)),W((8,28,0),(28,54,12),[(48,52,10),(64,44,10)],-10,fL=(21,6,-7),fR=(-18,8,7),pR=-24,lean=26,twist=-28,face='shout',wind=(-12,5,0),eR=(-.3,-.2,.9)),W((-6,30,0),(-4,45,17),[(20,44,12),(48,40,10)],0,fR=(-20,6,7),fL=(10,6,-7),lean=-18,twist=14,face='angry',hL=(14,46,-4),wind=(5,2,0),eR=(-.9,-.1,.6)),W((0,32,0),(10,40,17),[(18,22,16),(22,8,14)],-60,twist=0,lean=12)]
    ht=[D(**{**hits()[0],'pel':(-6,34,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-4,50,24),'loot':[((-24,62,6),50)]}),D(**{**hits()[1],'pel':(-3,31,0),'lean':32,'wpn':('R',(.6,-.8,0),(.8,.6,0))})]
    sg=[D(pel=(-3,28-b,0),yaw=42,**FT,lean=28+b*2,hyaw=8,hpitch=-8-b*3,hR=(14,30-b,18),eR=(-.5,-.3,.9),hL=(10,44,4),eL=(.2,-.8,-.7),wpn=('R',(.3,-.95,0),(.95,.3,0)),face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    S=dict(yaw=46,pel=(-6,19,0),fR=(-22,6,9),fL=(14,6,-8),kR=(1,-.6,.3),pR=-60,wpn=None,hood=0,bag=0)
    FL=[((-24,2,16),0)]
    de=[D(pel=(-5,30,0),yaw=44,fR=(-10,6,7),fL=(12,10,-7),pL=20,lean=-14,hR=(-6,62,20),hL=(19,60,-14),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((20,30,20),(.6,-.8,.2),(.8,.6,0)),wind=(5,2,0),loot=[((-20,64,4),70),((-6,82,0),-30)]),D(**S,lean=8,hR=(5,44,13),hL=(14,44,-6),open='RL',face='sad',hpitch=-12,eL=(.1,-1,-.6),loot=[((24,2,6),0),((-22,2,12),86)]),D(**S,lean=14,hR=(6,26,14),hL=(26,42,-3),hold=1,face='sad',hpitch=2,eL=(.1,-1,-.6),loot=[((28,2,9),0),((-22,2,12),86)]),D(**S,lean=16,hR=(6,26,14),hL=(27,46,-2),hold=1,face='happy',hpitch=6,eL=(.1,-1,-.6),loot=[((28,2,9),0),((21,2,13),0)])]
    return [('Idle','crouches, checks behind her',idle,'12 12 24 14'),('Tiptoe','',walk,'9 9 11 9 9 11'),('Warning 1','draws the crowbar right back',w1,'8 9 12'),('Attack 1','pries you apart',a1,'3 8 16 14'),('Warning 2','whirls the grapnel',w2,'10 8 12'),('Attack 2','hooks you and hauls',a2,'4 8 18 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','gives the candlesticks back, one at a time',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][2],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][0],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('housebreaker','Housebreaker','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the mask and eyes are only a few pixels.',move=-1.6,fx=480)
