"""Scale Raider: a lizard-folk fighter, all neck, tail and temper, with a curved cleaver and a hide buckler."""
from folk2 import *
import sys
SC=cloth('0c2414 16402a 24643a 3c8c48 74bc58',.1,7); BELLY=Mat('8a6a20 b89434 dcbc50 f4dc80 fff4b8'); CREST=cloth('4a0e04 8a2208 c84010 f07020 ffb040',.05,3); WRAP=cloth('3a2a14 5e4624 82683a a88c54 d0b478',.08,6); LOIN=cloth('2a0a22 4a1238 701e52 983470 c05a90',.05,5); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); BONE=Mat('8a7a58 bcae84 e4d8b0 fff6dc'); STL=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.8); EYE=Mat('b88a10 ecc02c ffe47a fff8d8',glow=1,bias=.2); DARK=Mat('05050a 0b0b12 14141e'); CLAW=BONE; TONG=Mat('8a1830 d03858 f07888'); WD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25)
class Liz(Big):
    k=1.05; sk='tan'; coat=SC; sleeve=SC; cuff=WRAP; pant=SC; boot=SC; belt=LTH; buckle=BONE; chest=(7.2,8.4,9.2); waist=(5.4,7.0,6.6); hw=1.0; bw=.95; nk=1.0; ar=1.1; lr=1.08; hs=2.9; bs=1.0; glove=SC; loose=.95; tail=None; bstrap=False; bare=False
    def __init__(s): super().__init__(); d=1.05; s.hipw=5.0; s.shw=9.6; s.shy=22.4*d; s.thigh=18.6*d; s.shin=18.4*d; s.ua=13.2*d; s.fa=13.4*d; s.neck=(5.6,33.0*d,0)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        g=n.grp(); n.cone(hip,kn,6.2,4.2,SC,2.2,g); n.cone(kn,ank,4.4,2.6,SC,2.0,g); n.cone(kn*.4+ank*.6,ank,3.4,3.0,WRAP,.5)
        f=n.at(ank,frame(nrm(toe),A(0,1,0))) if True else n
        f.cone((-1,-1.4,0),(6.0,-3.0,0),3.0,2.2,SC,1.2); [f.cone((5.4,-3.0,z),(10.4,-4.4,z*1.5),1.5,.3,CLAW,.3) for z in(-2.0,0,2.0)]
    def armgear(s,n,sh,el,w,side,B,q):
        a=nrm(w-el); [n.cone(w+a*1.6+A(0,y,z),w+a*4.8+A(0,y*1.3-1.0,z*1.2),.9,.15,CLAW,.2) for y,z in((1.2,-1.2),(0,0),(-1.2,1.2))] if ('R' if side>0 else 'L') in q['open'] else None
        n.ring(el*.5+sh*.5,nrm(el-sh),4.6,.9,LTH) if side>0 else None
    def head(s,H,q):
        g=H.grp(); j=q.get('jaw',0); H.ell((-.6,.6,0),(6.6,5.4,5.6),SC,1.8,g); H.cone((2,-.4,0),(13.0,-2.2,0),4.6,2.6,SC,2.0,g); H.ell((-1.0,3.2,3.4),(2.8,2.4,2.4),SC,1.2,g); H.ell((-1.0,3.2,-3.4),(2.8,2.4,2.4),SC,1.2,g)
        jg=H.grp(); H.cone((0,-3.6,0),(11.4,-4.6-j*5,0),3.4,1.6,BELLY,1.4,jg)
        if j: H.cone((3,-3.2-j*1.2,0),(10.6,-3.6-j*3.6,0),1.4,1.0,TONG,.5); [H.cone((x,-2.6,z),(x+.4,-5.0,z),.8,.1,BONE,.2) for x in(7.5,11.0) for z in(-2.4,2.4)]
        for z in(1,-1):
            H.ell((1.6,2.4,4.9*z),(1.7,1.7,1.2),EYE,0); H.ell((2.0,2.4,6.0*z),(.5,1.4,.5),DARK,0); H.curve([(-1,4.4,4.6*z),(2.0,5.0,5.4*z),(4.8,3.4,4.4*z)],1.3,.7,SC,6); H.ell((12.6,-.4,1.6*z),(.7,.7,.7),DARK,0)
        wd=H.R.T@A(*q['wind']); cr=q.get('crest',.5)
        for i in range(5):
            b=A(2.0-i*2.4,5.6-i*.55,0); t=b+A(-3.4-(1-cr)*2.4,3.0+cr*4.6-i*.5,0)+wd*.2; H.cone(b,t,1.7,.25,CREST,.5)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((3.8,16*k,0),(4.6,11.0,6.2),BELLY,1.0,g); [B.ring((3.6,y*k,0),(.1,1,0),5.6,.45,SC) for y in(10,14,18)]
        B.cone((0,26*k,0),(5.6,33.4*k,0),5.2,4.2,SC,2.0,g); B.cone((2.4,25*k,0),(7.2,31.5*k,0),3.2,2.4,BELLY,1.0)
        B.curve([(3.4,29*k,-8),(9.0,19*k,0),(5,9*k,7)],1.4,1.4,LTH,10); [B.cone((x,y*k,z),(x+2.6,(y-3.6)*k,z),1.0,.2,BONE,.2) for x,y,z in((7.6,23,-3),(9.4,18.6,.4),(8.4,14,3.6))]
        for i in range(5): B.cone((-6.6+i*.5,(28-i*4.6)*k,0),(-11.6+i*.5,(29.6-i*4.6)*k,0),2.0,.2,CREST,.5)
        o=q['belt']; w=o.R.T@A(*q['wind'])
        for dx,sg in((7.6,1),(-7.0,-1)):
            G=np.zeros((3,4,3))
            for i in range(3):
                for j2 in range(4): G[i,j2]=A(dx+sg*i*.8,-i*5.6,(j2-1.5)*3.4*(1-.12*i))+w*.1*i
            o.sheet(G,.8,LOIN,.5)
        sw=q.get('tailsw',0); pts=[A(-4,-1,0),A(-13,-9,sw*3)+w*.3,A(-22,-15,sw*7)+w*.6,A(-31,-13+q.get('tailup',0)*.5,sw*9)+w*.9,A(-37,-6+q.get('tailup',0),sw*7)+w]
        tg=o.grp(); o.chain(pts,[5.6,4.6,3.4,2.2,.5],SC,2.0,tg); [o.cone(p+A(0,r*.7,0),p+A(-3.4,r+2.6,0),1.3,.2,CREST,.4) for p,r in((pts[1],4.4),(pts[2],3.2),(pts[3],2.0))]
    def weapon(s,n,q,g,d,u):
        """cleaver: g grip, d along the blade"""
        f=n.at(g,frame(d,u)); f.cone((-6,0,0),(5,0,0),1.4,1.4,WD); f.ring((-6.2,0,0),(0,0,1),1.9,.7,BONE)
        xs=(5,11,17,22,26,29); lo=(-1.6,-2.2,-2.6,-2.4,-.4,4.0); hi=(1.8,2.6,3.8,6.0,9.0,9.4); G=np.zeros((2,6,3))
        for j,x in enumerate(xs): G[0,j]=(x,lo[j],0); G[1,j]=(x,hi[j],0)
        f.sheet(G,.9,STL,.5); f.chain([(x,h,0) for x,h in zip(xs,hi)],[.9]*6,DARK,.2); f.chain([(x,l+.3,0) for x,l in zip(xs,lo)],[.55]*6,Mat('c8dce4 ffffff',gloss=.9),.2); f.ell((23,3.4,0),(1.5,1.5,1.6),DARK,0)
    def buck(s,f):
        g=f.grp(); f.disc((0,0,0),(1,0,0),9.0,1.6,WRAP,.9,1.0,g); f.ring((1.0,0,0),(1,0,0),8.8,1.0,LTH); f.ell((1.8,0,0),(2.4,3.0,3.0),BONE); [f.cone((1.6,y*4.6,z*4.6),(5.0,y*6.0,z*6.0),1.4,.2,BONE,.2) for y,z in((1,1),(1,-1),(-1,1),(-1,-1))]
    def extra(s,n,q):
        if q.get('buck',1): s.buck(n.at(q['wL']+A(*q.get('shoff',(1.4,0,2.0))),ry(q.get('face_',-32))@rz(q.get('shrz',0))))
        if q.get('loose_buck'): c,a,yw=q['loose_buck']; s.buck(n.at(A(*c)*s.k+A(q['x'],0,0),ry(yw)@rz(a)))
M=Liz(); C=dict(size=(360,240),foot=(172,22)); D=shooter(M,C); FT=dict(fR=(-14,7,10),fL=(14,7,-10))
def rows():
    CL=dict(wpn=('R',(.55,.83,.08),(.83,-.55,0)),hR=(0,34,21),eR=(-1,-.1,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-4,31-b*.8,0),yaw=42,**FT,lean=22+b*1.6,twist=0,hyaw=6,hpitch=14,hL=(20,36+b,-10),eL=(-.3,-1,-.6),wind=(-2-b*.5,0,0),crest=.4+b*.25,tailsw=math.sin(b*2.4)),**CL,**k})
    idle=[I(0),I(.8),I(1.3,jaw=.7,crest=1,face='shout'),I(.6,tailsw=-1)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,30.6+dy,0),lean=30,hyaw=8,hpitch=22,wpn=('R',(-.3,.93,.1),(.93,.3,0)),hR=(2-7*sw,36+dy,21),eR=(-1,-.2,.6),hL=(18+7*sw,34+dy,-9),eL=(-.3,-1,-.6),wind=(-6,1+i%2,0),crest=.3,tailsw=sw); walk.append(D(**p))
    w1=[I(0,hR=(-6,50,20),wpn=('R',(-.3,.95,0),(.95,.3,0)),lean=8,twist=16,crest=.8),I(0,hR=(-10,62,19),wpn=('R',(-.8,.6,0),(.6,.8,0)),lean=0,twist=30,hyaw=4,crest=1,jaw=.5,face='angry',tailup=8),I(0,hR=(-12,66,17),wpn=('R',(-.98,.2,0),(.2,.98,0)),lean=-6,twist=38,hyaw=2,crest=1,jaw=1,face='shout',tailup=14,pel=(-7,30,0))]
    S1=dict(yaw=42,fR=(-20,9,10),fL=(24,7,-10),pR=-22,hyaw=4)
    a1=[I(0,pel=(2,33,0),fL=(19,9,-10),pR=-14,hR=(14,72,13),wpn=('R',(.35,.94,0),(.94,-.35,0)),lean=16,twist=-4,jaw=1,crest=1,eR=(0,-.3,1),hL=(8,42,-18),wind=(-7,3,0),face='shout',tailup=10),D(pel=(9,24,0),**S1,lean=40,twist=-30,hpitch=26,hR=(34,38,12),eR=(-.3,0,1),wpn=('R',(.93,-.36,0),(.36,.93,0)),hL=(-8,42,-18),eL=(-.7,-.3,-.7),wind=(-13,10,0),jaw=1,crest=1,face='shout',tailup=22),D(pel=(9,23.6,0),**S1,lean=42,twist=-34,hpitch=26,hR=(30,27,12),eR=(-.3,.1,1),wpn=('R',(.8,-.6,0),(.6,.8,0)),hL=(-8,40,-18),eL=(-.7,-.3,-.7),wind=(-8,7,0),jaw=.4,crest=.8,tailup=18),I(.5,tailup=6)]
    w2=[I(0,pel=(-7,27,0),lean=30,tailsw=1,crest=.8),I(0,pel=(-10,23,0),lean=36,hR=(-6,32,22),hpitch=26,tailsw=-1,crest=1,tailup=10,hL=(18,34,-9)),I(0,pel=(-12,20,0),lean=40,hR=(-8,28,22),hpitch=30,tailsw=1,crest=1,jaw=.6,face='angry',hL=(16,30,-9),tailup=16,fR=(-19,8,10),pR=-20)]
    a2=[D(pel=(4,40,0),yaw=42,fR=(-14,20,10),fL=(14,28,-10),pR=-46,pL=10,lean=18,hyaw=4,hpitch=10,hR=(4,66,20),eR=(-.6,-.2,.8),wpn=('R',(-.4,.92,0),(.92,.4,0)),hL=(28,54,-8),eL=(-.2,-.8,-.6),jaw=1,crest=1,face='shout',tailup=4,wind=(-10,2,0)),D(pel=(14,38,0),yaw=42,fR=(-6,24,10),fL=(34,22,-10),pR=-50,pL=30,lean=36,twist=-24,hyaw=4,hpitch=24,hR=(40,46,12),eR=(-.3,0,1),wpn=('R',(.9,-.44,0),(.44,.9,0)),hL=(4,58,-18),eL=(-.7,-.2,-.6),jaw=1,crest=1,face='shout',tailup=28,wind=(-14,4,0)),D(pel=(10,22,0),yaw=42,fR=(-18,7,10),fL=(28,7,-10),pR=-24,lean=40,twist=-28,hyaw=4,hpitch=24,hR=(30,24,12),eR=(-.3,.1,1),wpn=('R',(.75,-.66,0),(.66,.75,0)),hL=(-4,36,-18),eL=(-.7,-.3,-.7),jaw=.5,crest=.8,tailup=14),I(.5,jaw=.3)]
    ht=[D(**{**hits()[0],'pel':(-6,32,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-4,50,24),'hL':(8,62,-16),'jaw':1,'crest':1,'face':'shock','tailup':14,'fR':(-14,7,9),'fL':(10,10,-8)}),D(**{**hits()[1],'pel':(-3,28,0),'lean':36,'wpn':('R',(.7,-.7,0),(.7,.7,0)),'jaw':.6,'crest':0,'hL':(18,30,-6)})]
    sg=[D(pel=(-4,26-b,0),yaw=40,**FT,lean=34+b*2,hyaw=8,hpitch=2-b*4,hR=(14,22-b,22),eR=(-.6,-.2,.9),hL=(20,24-b,-6),eL=(0,-1,-.7),wpn=('R',(.6,-.8,0),(.8,.6,0)),jaw=.6+b*.3,crest=0,face='hurt',wind=(-1,0,0),shoff=(2,-2,3),tailsw=b) for b in(0,1)]
    S=dict(yaw=46,fR=(17,7,16),fL=(12,7,-11),kR=(.3,1,.5),kL=(.4,1,-.4),pR=10,pL=8,wpn=None,buck=0,crest=0)
    LC=((8,3,30),(1,0,.05),(0,1,0))
    de=[D(pel=(-5,30,0),yaw=44,fR=(-10,7,10),fL=(13,11,-10),pL=20,lean=-12,hR=(-8,60,22),hL=(18,58,-18),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',jaw=1,crest=1,wpn=((24,30,22),(.6,-.8,.2),(.8,.6,0)),buck=0,loose_buck=((26,52,-16),34,-30),wind=(5,2,0),tailup=16),D(pel=(-4,14,0),**{**S,'wpn':LC},lean=34,hR=(18,12,16),hL=(20,12,-9),hpitch=-10,face='sad',tailsw=1.4,loose_buck=((30,4,-12),84,-30)),D(pel=(-4,13,0),**{**S,'wpn':LC},lean=50,hR=(26,9,16),hL=(28,9,-9),eR=(-.3,.6,.8),eL=(-.3,.6,-.8),hpitch=16,face='sad',open='RL',tailsw=1.6,loose_buck=((-20,3,18),84,-60)),D(pel=(-4,13,0),**{**S,'wpn':LC},lean=18,hR=(18,42,14),hL=(20,40,-6),eR=(-.6,-.4,.8),eL=(.1,-1,-.7),open='RL',hpitch=6,face='happy',jaw=.4,tailsw=1.6,loose_buck=((-20,3,18),84,-60))]
    return [('Idle','tail never quite still',idle,'14 12 16 12'),('Prowl','',walk,'8 8 8 8 8 8'),('Warning 1','crest up, cleaver back',w1,'9 10 16'),('Attack 1','chops',a1,'4 20 14 14'),('Warning 2','coils to spring',w2,'10 10 18'),('Attack 2','pounces',a2,'4 10 16 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','panting',sg,'16 16'),('Defeated','rolls its crest flat and asks for a snack',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[0][2][2],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('scale-raider','Scale Raider','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the scales are a speckled surface.',move=-1.5,fx=480)
