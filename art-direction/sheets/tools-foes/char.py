"""Charcoal Burner: big, slow, sooty, and tired of being underpaid. A long peel shovel and a sack of hot charcoal."""
from folk2 import *
import sys
SMOCK=cloth('1a1a1c 2e2e32 45464a 606268 808288',.16,7); APR=cloth('1c100a 341e10 503020 72482e',.1,3); PNT=cloth('16110c 281f16 3e3022 564432',.1,5); SCARF=cloth('3a1408 66260c 9a3c12 d0601c',.06,3); SACK=cloth('2a2014 463620 66502e 8a7042 b09458',.14,6); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); WD=Mat('28140a 4a2810 70421c 96622e bc8a4a',gloss=.3); IRON=Mat('101418 222a32 3c4650 62707a a0aeb6',gloss=.6); COAL=Mat('08080a 121216 202028 34343c',gloss=.5); EMBER=Mat('a02a04 e8600c ffb030 fff090',glow=1,bias=.2); HAIR=Mat('0c0806 1a120c 2c2018 443428'); HAT=cloth('201812 382a1e 544030 745a44',.12,2); ROPE=Mat('4a3820 7a6238 b09660')
def sack(f,s=1.,hot=0):
    g=f.grp(); f.ell((0,0,0),(7.8*s,8.6*s,7.6*s),SACK,1.6,g); f.ell((1*s,8.4*s,0),(3.4*s,3.0*s,3.4*s),SACK,1.4,g); f.ring((1.2*s,9.8*s,0),(.2,1,0),2.6*s,.8*s,ROPE); [f.ell((x*s,12*s,z*s),(1.8*s,1.6*s,1.8*s),COAL) for x,z in((0,0),(2.4,1.2),(.6,-1.8))]
    if hot: f.ell((1.6*s,12.8*s,1*s),(1.0*s,.9*s,1.0*s),EMBER,0); f.glow((1.4,12.5*s,0),9*s,.45,(255,140,40))
def coals(n,pts,k,x):
    for p,r in pts:
        c=A(*p)*k+A(x,0,0); n.ell(c,(r,r*.85,r),COAL)
        if r>1.7: n.ell(c+A(.3,.3,r*.8),(.7,.7,.5),EMBER,0)
class Char(Big):
    k=1.08; sk='fair'; coat=SMOCK; sleeve=SMOCK; cuff=LTH; pant=PNT; boot=Mat('08080a 121214 202024 323238'); bootcuff=LTH; belt=ROPE; buckle=ROPE; chest=(8.4,9.0,11.0); waist=(7.2,8.4,9.2); hw=1.14; bw=1.1; belly=.6; nk=1.3; ar=1.3; lr=1.18; hs=3.3; bs=1.2; glove=Mat('100a08 201610 342418 4c3826'); loose=1.1; brow=(30,20,14); eye=(230,230,220); lip=(150,80,70); tail=(SMOCK,13,50,310,3.0,7.8,9.6,5,15,.7,.5); bstrap=True; bare=False
    def __init__(s): super().__init__(); d=1.08; s.hipw=5.6; s.shw=11.0; s.shy=22.4*d; s.thigh=17.2*d; s.shin=16.6*d; s.ua=13.2*d; s.fa=12.8*d; s.neck=(2.4,33.6*d,0)
    def hat(s,H,q):
        H.ell((-2.6,.4,0),(5.8,5.6,6.5),HAIR,1.5); beard(H,HAIR,6,9,True); H.ell((5.6,2.8,0),(2.2,1.2,5.6),COAL,.6)
        if not q.get('hat',1): H.ell((-1,3.4,0),(6.4,4.8,6.3),HAIR,1.4); return
        s.hood(H.at((-.4,4.2,0),rz(-6+q.get('tip',0))))
    def hood(s,f):
        g=f.grp(); f.ell((-.4,1.0,0),(7.2,4.8,7.0),HAT,1.0,g); f.disc((0,-.6,0),(-.06,1,0),10.6,1.1,HAT,.8,1.0,g); f.ell((-7,-4,0),(2.4,5.4,6.0),HAT,1.0)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((3.6,8*k,0),(7.4,10.4,8.6),APR,1.2,g); B.ell((4.4,17*k,0),(6.4,6.0,7.4),APR,1.6,g); B.ring((1.2,28.4*k,0),(.14,1,0),4.6,1.9,SCARF,1.1,1.0)
        if q.get('sack',1): sack(B.at((-13.0,20*k,0),rz(14)),1.0,q.get('hot',0))
        if q.get('sack',1): B.curve([(-9,26*k,6),(0,30*k,8.6),(7.4,22*k,7.4),(4,13*k,9)],1.0,1.0,ROPE,10)
    def weapon(s,n,q,g,d,u):
        """peel shovel: g grip, d toward the blade"""
        f=n.at(g,frame(d,u)); f.cone((-9,0,0),(25,0,0),1.35,1.35,WD); f.ring((-10.4,0,0),(0,0,1),2.2,.7,WD)
        f.box((30.8,0,0),(6.0,5.0,1.6),1.2,IRON); f.box((24.8,.4,0),(1.0,1.4,2.2),.5,IRON)
        if q.get('load'): [f.ell((x,y,2.0),(2.0,1.8,2.0),COAL) for x,y in((28,2.0),(31.6,3.4),(34.6,1.4),(30,-.6))]; f.ell((31,2.6,3.8),(1.2,1.0,.8),EMBER,0); f.glow((31,3.4,0),10,.45,(255,140,40))
    def extra(s,n,q):
        if q.get('coals'): coals(n,q['coals'],s.k,q['x'])
        if q.get('lump'): p=q['wL']+A(1.2,3.6,1); n.ell(p,(2.6,2.2,2.4),COAL); n.ell(p+A(.4,.4,2.0),(.8,.7,.5),EMBER,0)
        if q.get('floor'): c,a=q['floor']; sack(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
        if q.get('loose_hat'): c,a=q['loose_hat']; s.hood(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
M=Char(); C=dict(size=(380,260),foot=(182,26)); D=shooter(M,C); FT=dict(fR=(-13,6,10),fL=(13,6,-10))
def rows():
    SP=dict(wpn=('R',(.12,-.99,.02),(.99,.12,0)),hR=(10,34,19),eR=(-1,-.1,.7))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,32.6-b*.7,0),yaw=42,**FT,lean=8+b,twist=0,hyaw=8,hL=(8,36+b,-14),eL=(-.9,-.3,-.7),wind=(-1-b*.4,0,0),face=''),**SP,**k})
    idle=[I(0),I(.8),I(1.3,hL=(9,60,-6),eL=(-.1,-1,-.8),face='shut',hpitch=8),I(.5)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,32.4+dy*.8,0),lean=12,hyaw=8,wpn=('R',(-.72,.69,.05),(.69,.72,0)),hR=(5,48+dy,19),eR=(-.8,-.8,.6),hL=(6+13*sw,32+abs(sw)*3,-15),eL=(-.8,-.6,-.5),wind=(-4,1+i%2,0),face=''); walk.append(D(**p))
    W=lambda hR,d,hL,**k:I(0,**{**dict(hR=hR,wpn=('R',d,(d[1],-d[0],0)),hL=hL,eL=(0,-1,-.6),face='angry'),**k})
    w1=[W((-2,52,20),(-.1,.99,0),(12,52,0),lean=4,twist=14),W((-8,62,19),(-.7,.71,0),(6,62,-4),lean=-6,twist=28,hyaw=4),W((-10,66,17),(-.99,.1,0),(6,66,-4),lean=-12,twist=36,hyaw=2,face='shout',eR=(-.9,.3,.6))]
    S1=dict(yaw=42,fR=(-19,8,10),fL=(22,6,-10),pR=-26,hyaw=4)
    a1=[W((10,72,13),(.35,.94,0),(16,62,2),pel=(2,33,0),lean=10,twist=-4,face='shout',fL=(17,8,-9),pR=-16,wind=(-7,3,0),eR=(0,-.3,1)),D(**{**dict(pel=(8,27,0),**S1,lean=30,twist=-26,wpn=('R',(.93,-.36,0),(.36,.93,0)),hR=(28,38,12),eR=(-.3,0,1),hL=(20,44,-8),eL=(-.4,-.4,-.9),face='shout',wind=(-11,7,0))}),D(**{**dict(pel=(8,26.4,0),**S1,lean=34,twist=-28,wpn=('R',(.82,-.57,0),(.57,.82,0)),hR=(26,30,12),eR=(-.3,.1,1),hL=(18,37,-8),eL=(-.4,-.4,-.9),face='shut',wind=(-7,5,0))}),I(.5)]
    L=dict(load=1,hot=1)
    w2=[W((0,36,19),(.6,-.8,0),(14,36,-4),lean=24,twist=6,hpitch=8,**L),W((-6,36,20),(-.15,-.99,0),(6,38,-4),lean=22,twist=24,**L),W((-10,40,20),(-.8,-.6,0),(0,42,-4),lean=14,twist=38,face='angry',**L)]
    E=dict(wpn=None)
    T=lambda hR,d,hL,**k:W(hR,d,hL,**{'face':'shout','lean':12,**k})
    a2=[T((10,34,19),(.9,-.44,0),(18,40,-6),pel=(2,30,0),lean=24,twist=0,load=1,fL=(16,8,-9),pR=-16),T((27,50,13),(.86,.5,0),(20,48,-4),pel=(8,29,0),lean=14,twist=-24,fR=(-18,8,10),fL=(21,6,-10),pR=-26,coals=[((44,66,2),2.6),((50,58,-6),1.6),((40,72,6),2.0),((53,70,-2),1.4)]),T((24,64,12),(.4,.92,0),(18,60,-6),pel=(7,30,0),lean=4,twist=-18,fR=(-18,8,10),fL=(21,6,-10),pR=-22,coals=[((66,64,2),2.6),((74,50,-6),1.6),((60,78,6),2.0),((80,66,-2),1.4),((56,54,8),1.2)],face='grin'),I(.5,coals=[((68,2,8),2.6),((80,2,-4),1.6),((60,3,6),2.0),((88,2,2),1.4)])]
    ht=[D(**{**hits()[0],'pel':(-6,33,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-4,52,24),'hL':(8,62,-15),'tip':22}),D(**{**hits()[1],'pel':(-3,30,0),'lean':30,'wpn':('R',(.45,-.89,0),(.89,.45,0)),'hL':(14,34,-4)})]
    sg=[D(pel=(-2,29-b,0),yaw=40,**FT,lean=22+b*3,hyaw=8,hpitch=-10-b*3,hR=(17,42-b,19),eR=(-.6,-.3,.9),hL=(14,44-b,-2),eL=(.2,-.9,-.7),wpn=((18,30,20),(.05,-1,0),(1,.05,0)),face='hurt',tip=-12,wind=(-1,0,0)) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-5,20,0),fR=(-22,6,11),fL=(14,6,-10),kR=(1,-.6,.3),pR=-60,wpn=None,sack=0,floor=((-26,9,-4),10))
    FL=((2,3,32),(1,0,.02),(0,1,0))
    de=[D(pel=(-5,29,0),yaw=44,fR=(-10,6,9),fL=(13,11,-9),pL=20,lean=-14,hR=(-6,62,22),hL=(18,58,-17),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,28,22),(.55,-.83,.1),(.83,.55,0)),hat=0,loose_hat=((-6,80,0),30),sack=0,floor=((-28,46,-6),40),wind=(5,2,0)),D(**{**S,'wpn':FL},lean=12,hR=(12,44,14),hL=(14,44,-8),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),face='sad',hpitch=-12,hat=0,loose_hat=((30,4,6),0)),D(**{**S,'wpn':FL},lean=8,hR=(12,32,15),hL=(24,44,-4),eR=(-.5,-.6,.8),eL=(.1,-1,-.6),open='L',lump=1,face='sad',hat=0,loose_hat=((30,4,6),0)),D(**{**S,'wpn':FL},lean=10,hR=(12,32,15),hL=(27,47,-3),eR=(-.5,-.6,.8),eL=(.1,-1,-.6),open='L',lump=1,face='happy',hpitch=6,hat=0,loose_hat=((30,4,6),0))]
    return [('Idle','wipes his brow',idle,'18 14 26 16'),('Walk','',walk,'11 11 11 11 11 11'),('Warning 1','heaves the shovel up',w1,'9 12 18'),('Attack 1','flattens you',a1,'4 22 16 16'),('Warning 2','scoops hot coals',w2,'12 10 18'),('Attack 2','flings them',a2,'4 10 14 16'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','out of breath',sg,'18 18'),('Defeated','offers a lump as payment',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('charcoal-burner','Charcoal Burner','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the flung coals are simple lumps; sparks would be an effect.',move=-1.2,fx=500)
