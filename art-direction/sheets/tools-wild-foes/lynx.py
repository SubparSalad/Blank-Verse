"""Scree Lynx: a mountain cat the colour of broken rock. It lies flat among the stones, wiggles, and is suddenly on you."""
from wild import *
from quad import Q, quad, locks, eye
R_='1c1612 3a2e26 5c4a3a 846c52 ac926e d6bc92'
def pl(l,q,n):
    l=l+(noise(q*[.55,.8,.8],1,3)-.5)*.22; sp=noise(q,.52,8)
    return l,[((sp>.73)&(n[:,1]>-.2),DK),((n[:,1]<-.35),PALE),((noise(q,.2,21)>.74)&(q[:,1]>2),SLATE)]
DK=fur('100b09 211713 37281f 533e2c',.10); SLATE=fur('2a2622 48433c 6c665e 948c80 bab2a2',.10); PALE=fur('5a4a3c 8a7660 bca890 ded0b8 f6eede',.08)
COATM=Mat(R_,pat=pl); BLK=Mat('0a0708 17100f 2a1e1a 45342a'); NOSE=Mat('4a2024 7c3a40 b4626a e09898',bias=.05); IV=Mat('8a785c c0ac88 e8dcc0 fffbe8',gloss=.3,bias=.08); INEAR=Mat('4a2a24 7a4a40 b07a68 d8a890'); WHI=Mat('b0a494 dcd4c4 f8f4e8',bias=.1)
class Lynx(Q):
    COAT=COATM; LEGM=COATM; PAW=PALE; H=34; HH=36; LEN=15; rch=(10.6,11.4,8.4); rhip=(10,10.6,8.0); waist=6.8; neck=(11.5,7.0,6.0); fl=(12,12,5.5); hl=(13,12.5,10); rf=(4.4,3.0,2.5,2.5); rh=(6.8,3.6,2.4,2.5); sw=6.2; hw=5.8
    tail=[(0,0,0),(-4,.6,0),(-7,-.4,0),(-9,-2,0)]; tr=(3.0,2.6); eyew=(255,248,232)
    def foot(s,n,p,f,g,q,front):
        n.ell(p+A(1.6,2.2,0),(4.8,2.8,4.0),PALE,.9,g)
        for z in(-2.2,0,2.2):
            n.ell(p+A(5.0,1.4,z),(1.6,1.5,1.3),PALE,.3,g)
            if q.get('claw') and front: n.curve([p+A(5.6,1.8,z),p+A(8.4,2.0,z*1.2),p+A(9.2,-.6,z*1.3)],1.0,.25,IV,5,.2)
    def head(s,h,q):
        h=SN(h.S,h.o,h.R,1.24); g=h.grp(); h.ell((1.6,1.0,0),(7.4,6.8,7.4),COATM,2,g); h.ell((4.4,2.6,0),(5.0,3.6,5.6),COATM,1.6,g)
        for z in(1,-1): h.ell((7.6,-1.8,2.3*z),(3.4,2.8,3.0),PALE,.9)
        h.cone((5,1.4,0),(10.2,-.2,0),2.4,1.5,COATM,1.0,g); h.ell((11.0,-.2,0),(1.0,1.1,1.7),NOSE,.3)
        j=h.at((3.6,-3.8,0),rz(-q['jaw'])); j.cone((0,-.4,0),(6.0,-.8,0),2.8,1.8,PALE,.8); 
        if q['jaw']>8:
            j.cone((1,1.2,0),(5.4,.6,0),1.8,1.0,MOUTH,.4)
            for z in(1,-1): h.cone((8.4,-3.4,2.0*z),(9.0,-7.0,2.2*z),1.0,.2,IV,.2); j.cone((5.6,.2,1.6*z),(5.9,2.6,1.6*z),.7,.2,IV,.2)
        e=q['ear']
        for z in(1,-1):
            a=A(-1.2,5.6,4.6*z); d=nrm(A(-.20-e*1.0,1-e*.55,.55*z)); side=nrm(np.cross(d,A(1,0,0)))*z
            h.tri(a+A(3.0,0,0),a+A(-2.8,0,side[2]*1.0*z),a+d*7.0,1.0,COATM if z>0 else DK,.8)
            h.tri(a+A(1.9,1.0,.9*z),a+A(-.8,1.0,.9*z),a+d*4.8+A(.4,0,.9*z),.45,INEAR,.2)
            t=a+d*6.6; h.curve([t,t+d*2.8,t+d*4.2+A(-1.6,-.4,0)],1.2,.3,BLK,6,.3)
        eye(h,(7.2,2.0,4.8),(.62,.2,.76),q['eye'],iris='f4b018',white='fff6b0',lid='120a08',size=3)
        for z in(1,-1): h.curve([(8.6,1.4,4.2*z),(9.4,-.6,3.4*z),(9.6,-2.2,2.8*z)],.7,.45,BLK,5,.2)
        for z in(1,-1):
            h.curve([(9.4,-2.2,3.6*z),(10.6,-3.4,7.6*z),(8.8,-5.8,10.0*z)],.32,.18,WHI,6,.1)
            h.curve([(7.4,4.6,3.0*z),(5.6,5.6,5.2*z),(3.0,5.4,6.4*z)],.8,.5,DK,5,.2)
            # the ruff: two swept points under each cheek
            locks(h,[((1.5-i*1.6,-1.5-i*1.6,5.6*z),(-.55,-1+i*.12,.55*z),7.4-i*.6,2.2) for i in range(3)],PALE,4+z)
            locks(h,[((-1,-1.0,6.2*z),(-1,-.55,.45*z),7.0,2.0)],DK,9)
    def coat(s,B,q):
        up=q['ear']*.6
        for z in(1,-1): locks(B,[((13-i*4.0,-7.0+(i%2),z*(6.0-abs(i-1))),(-.7,-1,.2*z),5.6,2.0) for i in range(3)],PALE,6)
        if q['ear']>=.7: locks(B,[((11-i*5.0,9.0-i*.5,(-1)**i*1.0),(-.8,.9,.1*(-1)**i),5.4,1.3) for i in range(5)],DK,5,jit=.10)  # hackles up
    def tailf(s,n,q):
        T=q['T']; n.curve(T,3.2,2.8,COATM,8,.8); n.ell(T[-1],(3.4,3.2,3.2),BLK,.8)
LX=Lynx(); C=dict(yaw=34,pitch=10,size=(264,200),foot=(122,24),zoom=1.3)
def D(yaw=34,**k): return render(quad(LX,k),**{**C,'yaw':yaw})
def rows():
    S=dict(neck=34,hp=-8)
    idle=[D(**S),D(neck=33,hp=-9,dy=-.6,tail=12),D(neck=31,hp=-12,dy=-1.0,ear=.2,tail=18),D(neck=34,hp=-7,dy=-.5,hy=22,tail=6,eye='shut')]
    walk=[D(neck=24,hp=-10,dy=-1.2,FN=(10,0),FF=(-8,0,12),HN=(-8,0,12),HF=(10,0)),D(neck=28,hp=-8,dy=.4,FN=(2,0),FF=(1,8,55),HN=(-1,7,45),HF=(2,0),tail=10),D(neck=24,hp=-10,dy=-1.2,FN=(-8,0,12),FF=(10,0),HN=(10,0),HF=(-8,0,12)),D(neck=28,hp=-8,dy=.4,FN=(1,8,55),FF=(2,0),HN=(2,0),HF=(-1,7,45),tail=-10)]
    stalk=[D(neck=2,hp=-6,dy=-9,pitch=-3,FN=(10,0,-18),FF=(2,0),HN=(-2,0,26),HF=(5,0,22),ear=.3,wide=.3),D(neck=-2,hp=-2,dy=-11,pitch=-3,FN=(14,4,20),FF=(3,0),HN=(-3,0,30),HF=(5,0,26),ear=.35,wide=.3,tail=16),D(neck=0,hp=-4,dy=-11,pitch=-2,FN=(16,0,-16),FF=(3,0),HN=(-4,0,30),HF=(4,0,26),ear=.3,wide=.3,tail=-14,eye='wide')]
    W1=dict(neck=-4,hp=0,dy=-10,pitch=-8,FN=(12,0,-20),FF=(8,0,-14),HN=(-1,0,34),HF=(5,0,30),eye='angry',ear=.5,wide=.35)
    w1=[D(**W1,roll=7,hip=1.5,tail=26),D(**W1,roll=-8,hip=-1.5,tail=-22),D(**{**W1,'dy':-12,'pitch':-10,'ear':.8},jaw=10,tail=34)]
    a1=[D(dx=4,dy=2,pitch=24,neck=12,hp=-6,FN=(10,16,20),FF=(14,20,10),HN=(-12,0,46),HF=(-8,0,40),ear=.7,eye='angry',jaw=14,claw=1),D(dx=17,dy=17,pitch=6,neck=6,hp=-6,FN=(18,20,-20),FF=(21,24,-26),HN=(-22,14,66),HF=(-19,17,66),ear=1,eye='angry',jaw=26,claw=1,tail=20),D(dx=22,dy=-5,pitch=-14,neck=18,hp=-2,FN=(14,0,-12),FF=(18,0,-18),HN=(-10,8,52),HF=(-7,10,56),ear=.8,eye='angry',jaw=18,claw=1,tail=30),D(dx=10,dy=-3,pitch=-5,neck=20,hp=-14,FN=(6,0),FF=(2,0),HN=(-5,0,16),HF=(-1,0),ear=.4)]
    W2=dict(neck=30,hp=-18,eye='angry',claw=1,HN=(3,0,22),HF=(10,0,14))
    w2=[D(dy=-3,pitch=14,FN=(6,12,45),FF=(1,0),ear=.6,jaw=8,**W2),D(dy=2,pitch=34,FN=(6,32,55),FF=(8,20,60),ear=.9,jaw=18,dx=-2,**W2),D(dy=3,pitch=42,FN=(4,46,35),FF=(10,28,60),ear=1,jaw=28,dx=-3,**{**W2,'neck':26,'hp':-24})]
    a2=[D(dx=6,dy=1,pitch=26,neck=22,hp=-22,FN=(20,22,-25),FF=(2,40,45),HN=(-4,0,30),HF=(5,0,20),ear=1,eye='angry',jaw=22,claw=1),D(dx=8,dy=-2,pitch=10,neck=18,hp=-20,hy=14,FN=(8,4,10),FF=(18,32,-25),HN=(-6,0,30),HF=(3,0,20),ear=1,eye='angry',jaw=16,claw=1),D(dx=10,dy=-5,pitch=-10,neck=12,hp=-16,FN=(10,0,-10),FF=(16,0,-20),HN=(-8,0,22),HF=(-1,0,10),ear=.8,eye='angry',jaw=10,claw=1),D(dx=4,dy=-2,pitch=-2,neck=24,hp=-12,FN=(5,0),FF=(1,0),HN=(-4,0,10),HF=(1,0),ear=.4)]
    hit=[D(dx=-8,dy=3,pitch=18,roll=8,neck=52,hp=16,hy=18,jaw=28,ear=.9,eye='shut',FN=(9,14,40),FF=(14,19,30),HN=(3,0,14),HF=(8,0),tail=44)]
    K=dict(dy=-14,pitch=-2,wide=.9,eye='shut',FN=(22,0,-72),FF=(14,0,-66),HN=(-18,0,28),HF=(-10,0,20))
    st=[D(**K,roll=12,neck=-30,hp=8,hy=24,jaw=12,ear=1,tail=-20),D(**{**K,'dy':-15},roll=-9,neck=-34,hp=12,hy=-18,jaw=16,ear=.9,tail=-30)]
    SIT=dict(dy=-11,pitch=36,HN=(12,0,-64),HF=(16,0,-64))
    de=[D(yaw=52,dy=-7,pitch=22,neck=40,hp=-10,FN=(3,0),FF=(0,0),HN=(8,0,-40),HF=(12,0,-40),ear=.5,eye='shut'),D(yaw=58,**SIT,neck=26,hp=-24,FN=(2,0),FF=(-1,0),ear=.2,eye='open',hy=30,tail=-30),D(yaw=40,**SIT,neck=10,hp=-46,FN=(-2,21,62),FF=(-1,0),ear=.1,eye='shut',jaw=12,tail=-30)]
    return [('Idle','watches, tufts twitching',idle,'18 14 18 10'),('Walk','soft, long paces',walk,'9 9 9 9'),('Stalk','flat to the ground, one paw at a time',stalk,'20 14 22'),('Warning 1','wiggles its haunches',w1,'8 8 16'),('Attack 1','pounces',a1,'5 8 10 12'),('Warning 2','rears with claws out',w2,'8 8 14'),('Attack 2','two quick swipes',a2,'6 7 10 12'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','',st,'14 14'),('Defeated','sits and washes, as if nothing happened',de,'12 18 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=5)
    else: sheet.go('scree-lynx','Scree Lynx','Mountain foe. The colour of broken rock until it wiggles, and then it is on you. # drawings.',rows(),C,rough='',move=-1.6,fx=470,bg=('bgstrand',(.82,.86,.92),.7))
