"""Hired Duellist: a woman of forty-odd with grey in her hair who fights other people's quarrels for money, politely. One long feather, one short cape, one very thin sword."""
from folk2 import *
import sys
BLK=cloth('14121e 262234 3c364a 585066 7c7288',.06,2,bias=.03); SHIRT=cloth('6a6068 a0949a d0c6c4 f0e8de fffcf2',.04,3,bias=.04); WINE=cloth('260a1a 4c1430 7a2446 ae3e5c dc7480',.07,5); HAIRG=Mat('2a262e 4c464e 7a727a a8a0a6 dcd4d4',gloss=.3,bias=.03); FEA=Mat('7a7478 b4aeac e4ded2 fffaf0',bias=.12); GOLD=BRASS; BL=Mat('5a606c 98a0aa ccd2d2 f4f6ee ffffff',gloss=.5,bias=.12); BT=Mat('120e10 241c1c 3e3230 5e4e46 806c5e',gloss=.25)
class Duel(Folk2):
    sk='fair'; coat=BLK; sleeve=SHIRT; cuff=WINE; pant=BLK; boot=BT; belt=WINE; chest=(5.0,7.2,7.0); waist=(4.0,6.8,5.0); shw=7.4; ar=.92; lr=.88; hs=2.2; bs=.92; loose=.9; glove=GLV; bootcuff=WINE; bstrap=False; brow=(44,36,42); eye=(70,92,110); lip=(150,48,54); headk=.98; thigh=18.8; shin=17.8
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind']); g=H.grp(); H.ell((-1.8,2.2,0),(7.0,7.0,6.9),HAIRG,1.4,g); H.ell((-4.4,-2.6,0),(4.2,5.6,5.8),HAIRG,1.6,g)
        locksh(H,[((1.4,3.0,5.8),(-.25,-1,.10),8.0,1.7),((-1.4,2.6,6.0),(-.3,-1,.10),9.0,1.8)],HAIRG)
        t=[A(-7.6,-3,0),A(-10.6,-6.5,1)+wd*.15,A(-12,-12.5,2)+wd*.4,A(-12.6,-18,3)+wd*.7]; H.chain(t,[2.7,2.5,2.0,.5],HAIRG,.8); H.ring(t[0],(1,.6,0),2.3,.9,WINE)
        if q.get('hat',1): s.cap3(H.at((-.8,5.4,0),rz(-4)@rx(-7)),wd)
        H.stamp((6.0,-1.9,3.4),(.9,0,.5),['d'],{'d':'c08058'})
    def cap3(s,f,wd=A(0,0,0)):
        g=f.grp(); f.ell((0,1.4,0),(6.6,4.4,6.4),BLK,.8,g); P=[]
        for i in range(25): a=2*math.pi*i/24; r=8.4+3.0*abs(math.cos(1.5*a)); P.append(A(r*math.cos(a),1.0+3.4*(1-abs(math.cos(1.5*a))),r*math.sin(a)))
        f.sheet([[p*A(.62,0,.62)+A(0,.2,0) for p in P],P],.8,BLK,.6,g); f.chain(P,[.75]*25,GOLD,.2)
        q_=[A(1,2.6,6.4),A(-5,8.5,8.4)+wd*.1,A(-13,11.5,8.0)+wd*.4,A(-20.5,8.0,7.4)+wd*.8,A(-23,2.6,7.0)+wd*.9]; f.curve(q_,1.3,2.9,FEA,9,.7,None,.7); f.curve([A(*p)+A(0,-.4,1.9) for p in q_],.5,.4,WHITE,9); f.ell((1.4,2.4,6.6),1.4,GOLD)
    def gear(s,B,W,q):
        B.ell((4.4,20,0),(2.4,7.0,4.0),SHIRT,1); B.ell((5.6,25.4,0),(2.4,2.6,3.2),SHIRT,1); [B.ell((6.4,23.0-i*3,1.6*(-1)**i),(1.4,1.9,2.2),SHIRT,.8) for i in range(3)]
        # half cape from the far shoulder
        wd=B.R.T@A(*q['wind']); dn=B.R.T@A(0,-1,0); G=[]
        for i in range(5):
            t=i/4; G.append([A(4.6*math.cos(a)-1.2,26.5,8.4*math.sin(a))*A(1,1,1)+A(math.cos(a)*(2+6*t),0,math.sin(a)*(1.5+3.5*t))+dn*20*t+wd*.75*t**1.3 for a in np.radians(np.linspace(150,318,12))])
        B.sheet(G,.7,WINE,.5); B.chain([G[-1][j] for j in range(12)],[.8]*12,GOLD,.2); B.curve([(4.6,25,-6.4),(5.8,22,0),(3.2,24.6,6.6)],.7,.7,GOLD,6)
        o=q['belt']; o.cone((-3,-2,-8),(-19,-15,-10),1.25,.8,BT); o.ring((-3.4,-2.4,-8),(1,.8,0),1.6,.6,GOLD)
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(d,u)); f.cone((-4.2,0,0),(1.6,0,0),1.1,1.1,STRAP); f.ell((-5.0,0,0),1.4,GOLD); f.ell((2.6,0,0),(1.1,3.9,3.9),GOLD); f.curve([(2.4,-3.4,0),(-1,-4.8,0),(-4.4,-2.6,0)],.6,.6,GOLD,5); f.cone((1,-5.2,0),(1,5.2,0),.7,.7,GOLD); f.cone((3,0,0),(33,0,0),.95,.5,BL)
class DuelL(Duel): pass
M=Duel(); C=dict(size=(236,166),foot=(98,20)); D=lambda **k:M.shot(k,**C)
G=lambda b=0,**k:{**dict(yaw=36,pel=(-3,35-b,0),fR=(15,6,5),fL=(-15,6,-6),pL=0,tL=-58,hR=(23,50-b*.8,13),eR=(-.4,-1,.4),hL=(-17,62-b,-12),eL=(-.6,.5,-.5),wpn=('R',(1,.14,-.04),(0,1,0)),lean=3,twist=-16,hyaw=4,face='calm' if 0 else 'shut',wind=(-2-b,0,0)),**k}
def rows():
    idle=[D(**G(b)) for b in(0,.7,1.3,.6)]
    rn=[D(**p) for p in runs(lambda i,s:dict(hR=(8-6*s,40,17),wpn=('R',(.72,.68,.10),(-.6,.7,0)),hL=(2+11*s,43,-13),lean=16,wind=(-14,4+(i%3)*2,0)))]
    w1=[D(**G(0,pel=(-5,35,0),hR=(12,64,14),eR=(-.6,-.7,.6),wpn=('R',(.10,1,0),(-1,.1,0)),lean=-1)),D(**G(1,pel=(-8,33,0),fR=(12,6,5),hR=(4,60,16),eR=(-.9,.2,.5),wpn=('R',(1,-.05,-.02),(0,1,0)),lean=-8,twist=4,face='angry',wind=(3,1,0))),D(**G(1.6,pel=(-9,32.4,0),fR=(12,6,5),hR=(2,60,16),eR=(-.9,.2,.5),wpn=('R',(1,-.05,-.02),(0,1,0)),lean=-10,twist=6,face='angry',wind=(4,1,0)))]
    L=lambda **k:G(0,**{**dict(pel=(9,25,0),fR=(33,6,5),fL=(-20,7,-6),pL=-6,hR=(43,53,6),eR=(0,-1,.3),hL=(-16,38,-15),eL=(-.4,.6,-.6),wpn=('R',(1,.0,-.03),(0,1,0)),lean=20,twist=-34,face='shout',wind=(-20,9,0)),**k})
    a1=[D(**G(0,pel=(1,33,0),fR=(24,12,5),pR=16,hR=(30,54,9),wpn=('R',(1,0,-.03),(0,1,0)),lean=10,face='shout',wind=(-12,3,0))),D(**L()),D(**L(pel=(8.4,25.4,0),hR=(42,52.4,6),face='angry',wind=(-9,5,0))),D(**G(.5,pel=(0,33,0),fR=(20,6,5),lean=8,wind=(-3,1,0)))]
    P=lambda h,d,**k:G(0,**{**dict(pel=(3,32,0),fR=(21,6,5),fL=(-17,7,-6),hR=(35,h,8),wpn=('R',d,(0,1,0)),lean=12,twist=-24,face='angry',wind=(-9,4,0)),**k})
    B_=lambda h,**k:G(0,**{**dict(pel=(0,33,0),fR=(18,6,5),hR=(17,h,15),wpn=('R',(1,.1,-.02),(0,1,0)),lean=4,twist=-4,face='angry',wind=(2,1,0)),**k})
    a2=[D(**P(62,(.97,.24,0))),D(**B_(50)),D(**P(44,(.96,-.26,0),pel=(4,31,0))),D(**B_(56,hR=(12,58,16))),D(**L()),D(**L(pel=(8.4,25.4,0),face='angry',wind=(-9,5,0))),D(**G(.5,pel=(0,33,0),fR=(20,6,5),lean=8))]
    pr=[D(**G(1,pel=(-5,33,0),hR=(17,54,17),wpn=('R',(.34,.94,.05),(-1,.3,0)),lean=-4,twist=6,face='angry',wind=(3,1,0))),D(**G(1.6,pel=(-6,32,0),hR=(18,58,15),wpn=('R',(-.06,1,.05),(-1,0,0)),lean=-8,twist=10,face='angry',wind=(5,2,0))),D(**P(58,(.99,.1,0),pel=(6,29,0),fR=(27,6,5),face='grin')),D(**G(.6))]
    ht=[D(**{**p,'wpn':w,'wind':(14,6,0)}) for p,w in zip(hits(),(('R',(.2,1,.2),(-1,.2,0)),('R',(.7,-.6,.3),(.6,.7,0))))]
    sg=[D(yaw=40,hyaw=8,lean=30+b*2,pel=(-4,29-b,0),fR=(12,6,6),fL=(-17,6,-7),hR=(26,30,10),wpn=('R',(.28,-1,0),(1,.2,0)),hL=(2,36-b,-10),eR=(-.3,-.4,.8),eL=(.6,.5,-.6),hpitch=-12-b*3,face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    kn=dict(yaw=38,fR=(14,6,7),fL=(-20,6,-7),pL=-55,kL=(1,-.3,-.1),pel=(-4,21,0))
    de=[D(**G(0,pel=(-6,33,0),hR=(20,40,18),wpn=('R',(.8,-.6,.1),(.6,.8,0)),lean=8,face='shock',wind=(4,2,0))),D(**{**kn,**dict(lean=10,hR=(24,28,12),wpn=('R',(.16,-1,0),(1,.1,0)),hL=(14,46,-6),eR=(-.4,-.3,.8),eL=(.2,-.9,-.4),face='calm',hpitch=-10)}),D(hat=0,**{**kn,**dict(lean=26,hR=(25,27,12),wpn=('R',(.16,-1,0),(1,.1,0)),hL=(12,34,2),eR=(-.4,-.3,.8),eL=(.3,-.6,-.7),face='calm',hpitch=-26,held=1)})]
    return [('Idle','on guard',idle,'13 13 13 13'),('Run','',rn,'6 6 6 6 6 6'),('Warning 1','salutes, then draws the arm back',w1,'14 8 12'),('Attack 1','one very long lunge',a1,'3 18 8 8'),('Attack 2','high, low, then the lunge',a2,'7 9 7 11 16 8 8'),('Parry','turns the blade and answers',pr,'4 16 12 8'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','leans on the sword',sg,'16 16'),('Defeated','takes off her hat to you',de,'10 14 hold')]
def extra(s,n,q):
    if q.get('held'): f=n.at(q['wL']+A(3.5,-1.0,3),rz(-70)@ry(20)); s.cap3(f)
Duel.extra=extra
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][0],R[2][2][2],R[3][2][1],R[4][2][0],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][2]],z=3,cols=5)
    else: import sheet; sheet.go('hired-duellist','Hired Duellist','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the blade breaks up a little at steep angles.',move=-2.4,fx=480)
