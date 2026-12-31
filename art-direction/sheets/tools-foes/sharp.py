"""Card Sharp: a lean travelling gambler in a striped waistcoat who fights with loaded dice, a cane and far too many cards."""
from folk2 import *
import sys
VEST=cloth('10261a 1c4630 2c6a48 448c62 70b488',.04,3); SHIRT=cloth('6e6a78 a09ca8 cfccd4 f4f2f6',.04,2); PNT=cloth('16141c 282630 3e3b48 57535f 767280',.05,7); HAT=cloth('140c0a 281814 42281e 60402e 866046',.06,8); BAND=Mat('5a0a0c 98141a d42c2a f4604a',bias=.05); GOLD=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.7,bias=.06); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); WD=Mat('140a06 2a160c 462814 643c20 865a34',gloss=.4); CARD=Mat('b8b0a0 e8e2d0 fffaec',bias=.15); HAIR=Mat('05050c 10101c 202032 34344c',gloss=.35); PIP=Mat('8a0e14 d0242c ff5a4c',bias=.1)
def card(f,s=1.):
    G=np.zeros((2,2,3)); [G.__setitem__((i,j),A(x*s,y*s,0)) for i,x in enumerate((-2.4,2.4)) for j,y in enumerate((-3.4,3.4))]; f.sheet(G,.6,CARD,.2); f.ell((0,0,.7),(1.0*s,1.3*s,.6),PIP,0)
def die(f,s=1.):
    f.box((0,0,0),(3.2*s,3.2*s,3.2*s),1.0,CARD); [f.ell((x*s,y*s,3.5*s),(.8*s,.8*s,.5),HAIR,0) for x,y in((-1.2,-1.2),(0,0),(1.2,1.2))]
class Sharp(Big):
    k=1.03; sk='fair'; coat=SHIRT; sleeve=SHIRT; cuff=BAND; pant=PNT; boot=Mat('0c0b10 17151d 26232f 393545 55506a'); bootcuff=CARD; belt=LTH; buckle=GOLD; chest=(5.8,7.8,8.2); waist=(4.8,6.8,6.0); hw=.92; bw=.86; nk=.9; ar=.92; lr=.9; hs=2.4; bs=.95; glove=None; loose=.92; brow=(30,20,20); eye=(60,60,90); lip=(160,80,70); tail=(VEST,13,110,250,3.0,6.6,7.8,5,9,.7,.3); bstrap=False; bare=False
    def __init__(s): super().__init__(); d=1.05; s.hipw=4.4; s.shw=8.4; s.shy=22.4*d; s.thigh=19.0*d; s.shin=18.0*d; s.ua=12.8*d; s.fa=12.6*d; s.neck=(1.6,34.2*d,0)
    def armgear(s,n,sh,el,w,side,B,q): n.ring(sh*.45+el*.55,nrm(el-sh),3.5,1.0,BAND)
    def hat(s,H,q):
        H.ell((-2.0,1.6,0),(6.4,5.6,6.5),HAIR,1.4); moustache(H,HAIR,5.0,.4,1.0); H.ell((5.4,-6.2,0),(1.4,1.8,1.4),HAIR,.5)
        if q.get('hat',1): s.brim(H.at((-.4,5.4,0),rz(-12+q.get('tip',0))))
    def brim(s,f):
        g=f.grp(); f.disc((0,0,0),(-.05,1,0),11.0,1.2,HAT,.8,1.0,g); f.disc((0,3.4,0),(0,1,0),6.6,6.0,HAT,.6,1.2,g); f.ring((0,1.8,0),(0,1,0),6.9,1.1,BAND); card(f.at((3.0,4.6,6.6),rz(-18)),.8)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((0,17*k,0),(6.3,9.2,8.6),VEST,1.4,g); B.ell((5.2,23*k,0),(1.6,5.0,3.4),SHIRT,.6); B.ring((1.2,28.4*k,0),(.14,1,0),3.4,1.0,BAND,1.1,1.0); [B.ell((6.4,y*k,0),(.9,.9,.9),GOLD,.2) for y in(18,14.4,10.8)]
        B.curve([(6.4,13*k,.6),(7.6,9*k,4.4),(5.0,12*k,7.4)],.5,.5,GOLD,8)
    def weapon(s,n,q,g,d,u):
        """cane: g grip, d to the ferrule"""
        f=n.at(g,frame(d,u)); f.cone((-3,0,0),(27,0,0),1.1,1.0,WD); f.ell((-4.6,0,0),(2.4,2.4,2.4),GOLD); f.cone((26,0,0),(29,0,0),1.2,1.0,GOLD,.3)
    def extra(s,n,q):
        if q.get('fan'):
            L,cnt=q['fan']; p=q['w'+L]+A(.6,2.0,2.6)
            for i in range(cnt):
                a=(i-(cnt-1)/2)*24; card(n.at(p+A(math.sin(math.radians(a))*4.6,math.cos(math.radians(a))*4.6,i*.5),rz(-a)))
        for p,a in q.get('cards',()): card(n.at(A(*p)*s.k+A(q['x'],0,0),rz(a)@ry(a*.6)))
        for p,a in q.get('dice',()): die(n.at(A(*p)*s.k+A(q['x'],0,0),rz(a)),.9)
        if q.get('die'): die(n.at(q['wL']+A(1,3.6,2),rz(20)),.8)
        if q.get('loose_hat'): c,a=q['loose_hat']; s.brim(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
M=Sharp(); C=dict(size=(340,230),foot=(162,22)); D=shooter(M,C); FT=dict(fR=(-11,6,8),fL=(12,6,-8))
def rows():
    CN=dict(wpn=('R',(.22,-.97,.05),(.97,.22,0)),hR=(5,31,17),eR=(-1,-.2,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,33.6-b*.6,0),yaw=40,**FT,lean=b,twist=0,hyaw=10,hL=(17,46+b*.6,-8),eL=(-.1,-1,-.6),open='',fan=('L',4),wind=(-1-b*.4,0,0),face='happy'),**CN,**k})
    idle=[I(0),I(.8,fan=('L',5)),I(1.2,fan=None,die=1,hL=(17,50,-7),face='grin'),I(.5,fan=None,dice=[((22,70,-6),40)],hL=(17,46,-8))]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,33.4+dy*.8,0),lean=2,hyaw=10,wpn=('R',(.3+.3*sw,-.93,.05),(.93,.3,0)),hR=(5+7*sw,33+dy,17),eR=CN['eR'],hL=(14,40+dy,-10),eL=(-.4,-1,-.6),open='',fan=('L',3),wind=(-5,1+i%2,0),face='happy'); walk.append(D(**p))
    X=lambda hL,n_,**k:I(0,**{**dict(hL=hL,fan=('L',n_) if n_ else None,face='grin'),**k})
    w1=[X((8,46,6),3,lean=4,twist=-6),X((-2,50,2),3,lean=2,twist=-20,eL=(-.2,-1,-.7)),X((-8,56,-4),3,lean=-4,twist=-32,hyaw=2,eL=(-.3,-.6,-.9),face='angry')]
    S1=dict(fR=(-16,8,8),fL=(20,6,-8),pR=-24,yaw=42,hyaw=6,fan=None,open='L',face='shout')
    a1=[X((18,56,-8),0,pel=(3,33,0),**{**S1,'lean':10,'twist':6,'cards':[((28,58,-4),30)]}),X((32,50,-6),0,pel=(8,30,0),**{**S1,'lean':18,'twist':30,'cards':[((48,54,-4),70),((44,44,6),20),((52,62,-10),-30)]}),X((30,46,-8),0,pel=(8,30,0),**{**S1,'lean':18,'twist':28,'face':'grin','cards':[((72,52,-4),140),((66,34,6),80),((76,66,-10),40)]}),I(.5)]
    B_=dict(wpn=('R',(-.5,.86,.05),(.86,.5,0)),fan=None,open='')
    w2=[I(0,**{**B_,'hR':(-2,48,18),'hL':(16,44,-6),'die':1,'twist':10,'face':'grin','wpn':CN['wpn']}),I(0,**{**B_,'hR':(-8,58,18),'hL':(18,50,-6),'die':1,'twist':28,'lean':-4,'face':'grin'}),I(0,**{**B_,'hR':(-12,64,16),'hL':(20,54,-6),'die':1,'twist':40,'lean':-8,'hyaw':2,'face':'angry','wpn':('R',(-.96,.28,0),(.28,.96,0))})]
    a2=[D(pel=(3,33,0),yaw=42,fR=(-14,8,8),fL=(17,8,-8),pR=-18,lean=10,twist=-4,hyaw=4,hR=(14,68,12),eR=(0,-.3,1),wpn=('R',(.4,.92,0),(.92,-.4,0)),hL=(2,44,-16),eL=(-.8,-.3,-.6),open='L',face='shout',wind=(-7,3,0)),D(pel=(9,28,0),**{**S1,'lean':28,'twist':-30,'wpn':('R',(.93,-.36,0),(.36,.93,0)),'hR':(31,42,11),'eR':(-.3,0,1),'hL':(-8,46,-15),'eL':(-.7,-.3,-.7),'wind':(-11,7,0)}),D(pel=(9,27.4,0),**{**S1,'lean':30,'twist':-32,'wpn':('R',(.8,-.6,0),(.6,.8,0)),'hR':(29,33,11),'eR':(-.3,.1,1),'hL':(-8,44,-15),'eL':(-.7,-.3,-.7),'face':'grin','wind':(-7,4,0)}),I(.5)]
    ht=[D(**{**hits()[0],'pel':(-6,34,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-4,50,23),'hL':(8,62,-14),'tip':26,'cards':[((-18,74,8),50),((14,80,-6),-20),((28,62,10),100)]}),D(**{**hits()[1],'pel':(-3,31,0),'lean':32,'wpn':('R',(.6,-.8,0),(.8,.6,0)),'hL':(14,34,-4),'cards':[((26,22,8),70),((18,10,12),-40)]})]
    sg=[D(pel=(-2,30-b,0),yaw=40,**FT,lean=20+b*3,hyaw=8,hpitch=-10-b*3,hR=(18,34-b,17),eR=(-.6,-.3,.9),hL=(10,48-b,-2),eL=(.2,-.9,-.7),wpn=('R',(.04,-1,0),(1,.04,0)),face='hurt',tip=-18,cards=[((22,4,10),80),((6,3,16),100)],wind=(-1,0,0)) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-5,19,0),fR=(-21,6,9),fL=(13,6,-8),kR=(1,-.6,.3),pR=-60,wpn=None)
    FL=[((24,2,14),80),((31,2,4),104),((17,2,20),70),((35,2,16),92),((27,2,-12),96),((-20,2,16),110)]
    de=[D(pel=(-5,30,0),yaw=44,fR=(-9,6,8),fL=(12,10,-8),pL=20,lean=-14,hR=(-6,60,20),hL=(18,58,-15),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((22,26,22),(.6,-.8,.2),(.8,.6,0)),hat=0,loose_hat=((-6,80,0),30),cards=[((-24,60,8),30),((-30,44,-6),-60),((20,76,6),80),((30,56,10),10),((26,40,-8),120)],wind=(5,2,0)),D(**S,lean=14,hR=(10,42,12),hL=(12,42,-7),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),face='sad',hpitch=-12,cards=FL),D(**S,lean=10,hR=(20,36,12),hL=(20,38,-7),eR=(-.5,-.7,.8),eL=(.1,-1,-.6),open='RL',hat=0,loose_hat=((33,33,3),180),face='sad',hpitch=0,cards=FL),D(**S,lean=12,hR=(23,38,12),hL=(23,40,-7),eR=(-.5,-.7,.8),eL=(.1,-1,-.6),open='RL',hat=0,loose_hat=((36,35,3),180),face='happy',hpitch=6,cards=FL,dice=[((37,42,6),25)])]
    return [('Idle','fans the cards, tosses a die',idle,'16 14 14 20'),('Stroll','twirling the cane',walk,'10 10 10 10 10 10'),('Warning 1','draws the cards back',w1,'8 9 14'),('Attack 1','flings them (cards in flight are an effect)',a1,'3 8 12 14'),('Warning 2','raises the cane, die in hand',w2,'10 10 16'),('Attack 2','canes you',a2,'4 20 14 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','offers double or nothing from his hat',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[0][2][2],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('card-sharp','Card Sharp','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the card faces are one red dot.',move=-1.3,fx=480)
