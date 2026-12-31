"""Crest Lancer: a showy spear fighter in teal and gold with a winged circlet and a very long ponytail."""
from folk2 import *
import sys
TEAL=cloth('04262a 0a4448 106c70 1ea09c 56d8cc',.04,4); WHITE=cloth('7a7888 aeaab8 dcd8e0 fbf8fa',.04,2); GOLD=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.7,bias=.06); PNT=cloth('141624 222642 343a62 4c5488',.05,7); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); STL=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.9); HAIR=Mat('6a2c08 a44c10 dc7a20 ffac40 ffd880',gloss=.35); SH=cloth('4a0610 820e1c be2430 ea4c44 ff8a70',.05,3); WD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25); FEA=Mat('9a96a8 d0ccd8 f4f2f8 ffffff',gloss=.3)
class Lan(Big):
    k=1.08; sk='fair'; coat=TEAL; sleeve=WHITE; cuff=GOLD; pant=PNT; boot=Mat('1c100a 341e10 503020 72482e 9a6a44'); bootcuff=GOLD; belt=GOLD; buckle=GOLD; chest=(6.6,8.2,9.0); waist=(5.0,6.8,6.0); hw=.95; bw=.9; nk=.95; ar=.98; lr=.95; hs=2.5; bs=.98; glove=LTH; loose=.9; brow=(170,80,20); eye=(30,90,150); lip=(160,80,70); tail=(TEAL,17,40,320,3.0,6.6,8.0,5,15,.7,.4); bstrap=False; bare=False
    def __init__(s): super().__init__(); d=1.09; s.hipw=4.5; s.shw=9.0; s.shy=22.6*d; s.thigh=19.4*d; s.shin=18.6*d; s.ua=13.0*d; s.fa=12.8*d; s.neck=(1.8,34.4*d,0)
    def armgear(s,n,sh,el,w,side,B,q):
        g=n.grp()
        if side>0: n.ell(sh+A(0,1.0,0),(5.6,4.4,5.4),GOLD,.8,g); n.ell(sh+A(0,-1.8,1.2),(4.4,2.6,4.4),TEAL,.6,g)
        else: n.ell(sh+A(0,.8,0),(4.6,3.8,4.4),WHITE,.8,g)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        g=H.grp(); H.ell((-1.6,2.4,0),(7.0,5.8,6.8),HAIR,1.4,g); H.chain([(-5,4.6,0),A(-12,5.6,0)+wd*.35,A(-17,-3,1)+wd*.75,A(-18.4,-14,2)+wd*1.1,A(-21,-22,2)+wd*1.4],[3.4,4.2,3.6,2.4,.5],HAIR,1.0,g); H.ring((-6.6,4.8,0),(1,-.15,0),2.8,1.0,SH)
        [H.chain([(2.8,5.0,3.6*z),A(7.2,3.0,4.8*z),A(6.8,-1.0,6.0*z)+wd*.15],[1.4,1.0,.3],HAIR,.4) for z in(1,-1)]
        if q.get('circ',1): s.circ(H.at((0,0,0),rz(q.get('ctip',0))))
    def circ(s,f):
        f.ring((.4,3.4,0),(-.08,1,0),6.7,.8,GOLD); f.ell((7.1,3.6,0),(1.0,1.5,1.4),SH)
        for z in(1,-1):
            for i,(a,b) in enumerate(((-8.2,8.6),(-9.0,5.6),(-8.0,3.0))): f.cone((1.6-i*.6,4.0-i*.6,6.6*z),(1.6+a,4.0+b-i*1.2,8.2*z),1.6,.25,FEA,.5)
            f.ell((1.6,3.8,6.8*z),(1.6,1.6,1.0),GOLD)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((2.4,19.6*k,0),(5.6,7.4,8.4),GOLD,1.0,g); B.ell((8.0,20*k,0),(1.0,2.0,2.0),SH,.3); B.ring((1.2,28.6*k,0),(.14,1,0),4.0,1.5,WHITE,1.1,1.0)
        wd=B.R.T@A(*q['wind']); G=np.zeros((5,7,3))
        for i in range(5):
            t=i/4
            for j in range(7): z=(j-3)*2.5*(1+t*.6); G[i,j]=A(-6.4-t*4-math.cos((j-3)*.5)*.3+math.sin(j*2.4+q.get('fl',0))*t*1.6,27*k-t*38,z)+wd*(t**1.3)*1.6
        B.sheet(G,.7,SH,.6)
    def weapon(s,n,q,g,d,u):
        """lance: g is the leading grip, d toward the point"""
        f=n.at(g,frame(d,u)); f.cone((-30,0,0),(30,0,0),1.25,1.25,WD); f.ell((-31,0,0),(1.9,1.9,1.9),GOLD); f.ring((28,0,0),(1,0,0),1.6,1.0,GOLD)
        f.cone((30,0,0),(38,0,0),1.6,3.0,STL,.8); f.cone((38,0,0),(50,0,0),3.0,.2,STL,1.0); [f.curve([(31,0,0),(33,sd*4.6,0),(37.6,sd*6.2,0)],1.2,.4,GOLD,8) for sd in(1,-1)]
        if q.get('pen',1):
            wd=f.R.T@A(*q['wind']); G=np.zeros((2,4,3))
            for j in range(4):
                t=j/3; b=A(27-t*1,-1.4,0)+wd*t*1.1+A(0,0,math.sin(j*2.2+q.get('fl',0))*1.4*t); G[0,j]=b; G[1,j]=b+A(-7.6*(1-t),-6.4*(1-t),0)-A(.6,.8,0)
            f.sheet(G,.6,TEAL,.4)
    def extra(s,n,q):
        if q.get('loose_circ'): c,a=q['loose_circ']; f=n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)); s.circ(f)
M=Lan(); C=dict(size=(380,270),foot=(182,24)); D=shooter(M,C); FT=dict(fR=(-15,6,9),fL=(15,6,-9))
def rows():
    H_=lambda pel,g,d,b=0,gap=17,**k:D(**hold(pel,k.pop('fR',FT['fR']),k.pop('fL',FT['fL']),g,d,gap=gap,**{**dict(yaw=42,eR=(-.8,.1,.7),eL=(.1,-1,-.3),wind=(-3-b,0,0),fl=b*2.4),**k}))
    I=lambda b=0,**k:H_((-3,34-b*.8,0),(16,42-b,4),(.92,.39,.06),b,lean=8+b,twist=10,**k)
    idle=[I(0),I(.8),I(1.3,face='happy'),I(.6)]
    run=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(hold((2,33+dy*1.4,0),p['fR'],p['fL'],(16,42+dy,8),(.99,.12,.05),gap=17)); p.update(lean=24,hyaw=8,hpitch=14,eR=(-.8,.1,.7),eL=(.1,-1,-.3),wind=(-12,1+2*(i%2),0),fl=i*1.05); run.append(D(**p))
    w1=[H_((-5,32,0),(10,42,8),(.98,.2,.05),1,twist=22,lean=6),H_((-8,29,0),(2,42,12),(1,.08,0),2,twist=36,lean=14,face='angry'),H_((-10,28,0),(-3,44,13),(1,.04,0),3,twist=44,lean=18,hyaw=2,face='angry')]
    S1=dict(fR=(-23,8,9),fL=(25,6,-9),pR=-24)
    a1=[H_((7,27,0),(30,42,8),(1,.02,0),0,lean=30,twist=-20,face='shout',**S1),H_((11,26,0),(38,42,6),(1,0,0),2,lean=34,twist=-32,face='shout',**S1),H_((10,26,0),(36,42,6),(1,-.02,0),4,lean=32,twist=-30,face='grin',**S1),I(.5)]
    R=lambda ang,pel=(-2,34,0),**k:D(**{**dict(pel=pel,yaw=40,**FT,hyaw=6,hR=(8,60,13),hL=(14,56,-7),eR=(-.6,-.4,.8),eL=(.2,-.8,-.6),wpn=((10,59,10),(math.cos(math.radians(ang)),math.sin(math.radians(ang)),.15),(-math.sin(math.radians(ang)),math.cos(math.radians(ang)),0)),wind=(-3,1,0),open='L',lean=2),**k})
    w2=[R(25,pel=(-3,33,0),lean=8),R(100,face='angry',fl=2),R(175,face='angry',lean=-6,fl=4)]
    a2=[R(260,pel=(2,33,0),face='shout',wpn=((16,64,12),(-.17,-.98,.1),(.98,-.17,0)),hR=(14,62,13),lean=8,fl=1,wind=(-6,4,0)),R(0,pel=(7,29,0),fL=(20,6,-9),fR=(-18,8,9),pR=-22,wpn=((24,46,14),(.99,-.1,.05),(.1,.99,0)),hR=(22,46,15),hL=(4,62,-10),lean=20,twist=-24,face='shout',wind=(-10,5,0),fl=3),R(0,pel=(6,30,0),fL=(20,6,-9),fR=(-18,8,9),wpn=((22,54,14),(.34,.94,.05),(-.94,.34,0)),hR=(20,52,15),hL=(2,58,-12),lean=12,twist=-18,face='grin',wind=(-5,2,0),fl=5),I(.5)]
    ht=[D(**{**hits()[0],'pel':(-6,34,0),'wpn':((0,50,26),(.35,.94,0),(.94,-.35,0)),'hR':(0,50,26),'hL':(10,66,-14),'ctip':14}),D(**{**hits()[1],'pel':(-3,31,0),'lean':30,'wpn':((16,36,22),(.1,1,0),(1,-.1,0)),'hR':(16,40,22)})]
    sg=[D(pel=(-2,28-b,0),yaw=40,**FT,lean=20+b*2,hyaw=8,hpitch=-10-b*3,wpn=((18,32,18),(.03,1,0),(1,-.03,0)),hR=(18,46-b,18),hL=(18,36-b,12),eR=(-.6,-.3,.9),eL=(.2,-.9,-.6),face='hurt',wind=(-1,0,0),pen=0) for b in(0,1.6)]
    S=dict(yaw=46,pel=(-6,19,0),fR=(-24,6,11),fL=(14,6,-9),kR=(1,-.6,.3),pR=-60)
    FL=((2,3,30),(1,0,.05),(0,1,0))
    de=[D(pel=(-5,30,0),yaw=44,fR=(-10,6,9),fL=(13,11,-9),pL=20,lean=-14,hR=(-8,62,20),hL=(18,60,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((20,24,24),(.55,-.83,.2),(.83,.55,0)),circ=0,loose_circ=((-8,86,4),28),wind=(5,2,0)),D(**S,lean=18,hR=(14,30,16),hL=(16,30,-9),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),face='sad',hpitch=-14,wpn=FL,pen=0,circ=0,loose_circ=((30,0,10),-10)),D(**S,lean=8,hR=(22,38,6),hL=(8,50,-8),eR=(-.5,-.6,.8),eL=(.2,-1,-.6),open='R',face='shut',hpitch=-8,wpn=FL,pen=0,circ=0,loose_circ=((30,0,10),-10)),D(**S,lean=26,hR=(2,42,18),hL=(12,46,-4),eR=(-.9,-.3,.6),eL=(.2,-1,-.6),face='shut',hpitch=-18,wpn=FL,pen=0,circ=0,loose_circ=((30,0,10),-10))]
    return [('Idle','',idle,'14 12 16 12'),('Run','lance level',run,'6 6 6 6 6 6'),('Warning 1','draws the lance back',w1,'8 8 14'),('Attack 1','long lunge',a1,'3 8 14 14'),('Warning 2','starts the lance spinning',w2,'8 8 12'),('Attack 2','wheel strike (the spin trail is an effect)',a2,'5 8 14 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','leans on the lance',sg,'16 16'),('Defeated','kneels and yields with good grace',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('crest-lancer','Crest Lancer','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='spin and thrust trails are effects still to draw.',move=-2.0,fx=500)
