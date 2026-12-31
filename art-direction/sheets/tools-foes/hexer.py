"""Hedge Sorceress: a self-taught caster in a hat wider than her doorway, with a crystal staff and a book that will not stay shut or stay down."""
from folk2 import *
import sys
ROBE=cloth('180a2c 2c144e 46227a 6636a4 9060d0',.05,4); ROBD=cloth('100820 1e0e38 30185a 48287c 684098',.05,2); TRIM=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.5,bias=.06); HAT=cloth('12081e 22103c 381c60 522c86 7444b0',.06,8); SASH=cloth('06302a 0e564a 188470 34b498 7ce0c4',.05,3); HAIR=Mat('5a5c70 8a8ea4 b8bcd0 dce0ee fcfcff',gloss=.35); BOOT_=Mat('100b09 1f1510 33241a 4c3726 6a5038'); LTH=Mat('2a0c0a 4c1410 74221a a03a28 cc5c40'); PAGE=Mat('a8966a d8c89a f4e8c4 fffae4',bias=.1); WD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25); CRY=Mat('0a5a70 16a0b8 4ce0e8 b4fcf8 ffffff',glow=1,bias=.2)
class Hex(Big):
    k=1.02; sk='fair'; coat=ROBE; sleeve=ROBE; cuff=TRIM; pant=ROBD; boot=BOOT_; bootcuff=LTH; belt=SASH; buckle=TRIM; chest=(5.8,7.8,8.0); waist=(4.9,6.8,6.0); hw=.95; bw=.9; nk=.9; ar=.95; lr=.9; hs=2.3; bs=.9; glove=None; loose=.86; brow=(150,150,170); eye=(20,140,120); lip=(170,50,80); tail=(ROBE,28,8,352,7.2,6.8,7.8,6,19,.6,.7); bstrap=False; bare=False
    def __init__(s): super().__init__(); d=1.02; s.hipw=4.3; s.shw=7.9; s.shy=22.0*d; s.thigh=17.8*d; s.shin=17.0*d; s.ua=12.4*d; s.fa=12.4*d; s.neck=(1.5,33.8*d,0)
    def armgear(s,n,sh,el,w,side,B,q):
        a=nrm(w-el); n.cone(el*.7+w*.3,w-a*1.6,3.0,5.4,ROBE,.8); n.ring(w-a*1.4,a,5.0,.8,TRIM)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        g=H.grp(); H.ell((-2.6,1.6,0),(6.6,6.6,6.9),HAIR,1.4,g); H.chain([(-6,0,0),A(-11,-8,0)+wd*.4,A(-12,-19,0)+wd*.9],[4.6,3.8,1.0],HAIR,.8,g); [H.chain([(2.4,2.0,6.4*z),A(1.8,-7,7.6*z)+wd*.3,A(3.0,-15,6.6*z)+wd*.6],[2.0,1.5,.4],HAIR,.6,g) for z in(1,-1)]
        if not q.get('hat',1): return
        s.brim(H.at((-.4,6.0-q.get('drop',0),0),rz(-6+q.get('tip',0))),wd,q.get('flop',0))
    def brim(s,f,wd=A(0,0,0),flop=0):
        g=f.grp(); f.disc((0,0,0),(-.06,1,0),14.6,1.2,HAT,.9,1.0,g); f.ring((0,1.6,0),(0,1,0),6.8,1.0,SASH)
        t=[A(0,1.0,0),A(-1.0,8.0,0),A(-4.6-flop*3,13.0-flop*2,0)+wd*.2,A(-10.4-flop*2,13.6-flop*8,0)+wd*.5]; f.chain(t,[6.8,4.6,2.6,.6],HAT,1.2,g)
        f.ell((6.4,2.0,3.0),(1.5,2.0,1.5),CRY); [f.chain([(x,-.6,z),A(x,-6.4,z)+wd*.4],[.3,.3],TRIM,.2) for x,z in((8,11),(-10,9))]; [f.ell(A(x,-7.2,z)+wd*.4,(1.3,1.3,1.3),TRIM) for x,z in((8,11),(-10,9))]
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ring((.8,29*k,0),(.12,1,0),3.8,1.5,TRIM,1.1,1.0)
        for p in((4.6,27,5.4),(6.4,24,2.0),(6.4,24,-2.0),(4.6,27,-5.4)): B.ell((p[0],p[1]*k,p[2]),(1.0,1.4,1.0),SASH,.3)
        wd=B.R.T@A(*q['wind']); G=np.zeros((5,9,3))
        for i in range(5):
            t=i/4
            for j in range(9): z=(j-4)*2.5*(1+t*.5); G[i,j]=A(-6.6-t*3-math.cos((j-4)*.5)*.4+math.sin(j*2.4)*t*1.3,27*k-t*30,z)+wd*(t**1.4)*1.2
        B.sheet(G,.8,ROBD,.6)
    def weapon(s,n,q,g,d,u):
        """staff: g grip, d runs up to the crystal"""
        f=n.at(g,frame(d,u)); f.chain([(-22,0,0),(-6,.6,0),(8,-.4,0),(22,.2,0)],[1.0,1.3,1.4,1.6],WD,.6)
        f.curve([(21,0,0),(27,-5.4,0),(33,-3.0,0),(31.6,3.0,0)],1.7,.8,WD,12); f.ell((27.4,.4,0),(3.6,2.6,2.6),CRY)
        v=q.get('glow',.3); f.glow((27.4,.4,0),10+v*10,.25+v*.5,(110,240,240))
    def book(s,f,open_=1,q=None):
        a=math.radians(34*open_+3)
        for sd in(1,-1):
            d=A(sd*math.cos(a),math.sin(a),0); n_=A(-sd*math.sin(a),math.cos(a),0); P=lambda x,y,z: d*x+n_*y+A(0,0,z)
            G=np.zeros((2,2,3)); [G.__setitem__((i,j),P(x,0,z)) for i,x in enumerate((0,9.6)) for j,z in enumerate((-6.4,6.4))]; f.sheet(G,1.1,LTH,.4)
            G2=np.zeros((2,2,3)); [G2.__setitem__((i,j),P(x,1.4,z)) for i,x in enumerate((.4,8.6)) for j,z in enumerate((-5.6,5.6))]; f.sheet(G2,.9,PAGE,.4)
        f.ell((0,-.6,6.2),(1.4,1.4,1.0),TRIM)
    def extra(s,n,q):
        if q.get('book',1):
            b=q.get('bookat',(19,54,-8)); c=A(*b)*s.k+A(q['x'],0,0); s.book(n.at(c,ry(-26)@rz(q.get('bookrz',0))),q.get('open_book',1))
            if q.get('bglow'): n.glow(c+A(0,4,0),16,.55,(150,230,255))
        for p,a in q.get('pages',()):
            f=n.at(A(*p)*s.k+A(q['x'],0,0),rz(a)@rx(30)); G=np.zeros((2,2,3)); [G.__setitem__((i,j),A(x,0,z)) for i,x in enumerate((-3,3)) for j,z in enumerate((-3.8,3.8))]; f.sheet(G,.7,PAGE,.3)
        if q.get('loose_hat'): c,a=q['loose_hat']; s.brim(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)),flop=1.4)
M=Hex(); C=dict(size=(320,240),foot=(152,22)); D=shooter(M,C); FT=dict(fR=(-10,6,7),fL=(9,6,-7))
def rows():
    ST=dict(wpn=((3,28,19),(.08,1,0),(1,-.08,0)),hR=(3,34,19),eR=(-1,-.2,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,33-b*.7,0),yaw=40,**FT,lean=2+b,twist=0,hyaw=8,hL=(16,45+b*.7,-9),eL=(-.2,-1,-.6),open='L',wind=(-2-b*.6,0,0),bookat=(21,54+b*1.6,-8),bookrz=b*4),**ST,**k})
    idle=[I(0),I(.8,pages=[((24,64,-8),24)]),I(1.3,face='happy',pages=[((28,70,-8),-18)]),I(.6,face='shut')]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,32.8+dy*.6,0),lean=6,hyaw=8,wpn=((8+7*sw,28+abs(sw)*2,19),(-.16,.99,0),(.99,.16,0)),hR=(7+6*sw,35+abs(sw)*2,19),eR=ST['eR'],hL=(16,46+dy,-9),eL=(-.2,-1,-.6),open='L',wind=(-7,1+i%2,0),bookat=(20,56-dy*2,-9),bookrz=6*sw); walk.append(D(**p))
    W=lambda pel,g,d,**k:D(**{**dict(pel=pel,yaw=42,**FT,hyaw=4,wpn=(g,d,(d[1],-d[0],0)),hR=g,eR=(-.8,-.3,.8),eL=(-.1,-.9,-.7),hL=(14,48,-10),open='L',bookat=(19,58,-9),wind=(-2,0,0)),**k})
    w1=[W((-2,33,0),(4,44,18),(.2,.98,0),lean=0,twist=10,face='shut',glow=.35),W((-4,33,0),(-4,56,17),(-.25,.97,0),lean=-6,twist=22,hL=(19,58,-10),face='angry',glow=.7,wind=(-3,2,0)),W((-6,32,0),(-9,62,16),(-.6,.8,0),lean=-10,twist=30,hyaw=2,hL=(21,62,-10),face='shout',glow=1,wind=(-4,3,0))]
    a1=[W((2,33,0),(14,66,14),(.35,.94,0),lean=8,twist=0,face='shout',glow=1,fL=(15,8,-7),pR=-16,wind=(-7,3,0),eR=(0,-.6,.9)),W((8,29,0),(26,52,12),(.98,-.18,0),fR=(-17,8,7),fL=(20,6,-7),pR=-26,lean=18,twist=-26,face='shout',glow=1,hL=(-8,50,-14),eL=(-.7,-.3,-.7),wind=(-12,7,0)),W((8,29,0),(25,50,12),(.96,-.27,0),fR=(-17,8,7),fL=(20,6,-7),pR=-24,lean=16,twist=-24,face='grin',glow=.8,hL=(-7,48,-14),eL=(-.7,-.3,-.7),wind=(-7,4,0)),I(.5,glow=.2)]
    B_=dict(wpn=((-6,28,20),(-.1,.99,0),(.99,.1,0)),hR=(-6,34,20),eR=(-1,-.2,.6))
    P=lambda n_,t: [((6+22*math.cos(t+i*2.4),66+14*math.sin(t*1.3+i*2.0),-8+6*math.sin(i+t)),(i*47+t*60)%360) for i in range(n_)]
    V=lambda pel,h,**k:D(**{**dict(pel=pel,yaw=42,**FT,hyaw=6,hL=h,eL=(.1,-1,-.6),open='L',**B_),**k})
    w2=[V((-2,33,0),(16,48,-8),bookat=(22,56,-8),open_book=1,lean=4,face='shut',glow=.3,bglow=1),V((-3,33,0),(14,60,-8),bookat=(21,70,-8),lean=-4,face='sad',glow=.3,bglow=1,pages=P(2,.4),wind=(1,3,0)),V((-4,32,0),(10,70,-8),bookat=(20,82,-8),lean=-10,hpitch=12,face='shout',glow=.3,bglow=1,pages=P(4,1.2),wind=(1,5,0))]
    a2=[V((1,33,0),(16,66,-8),bookat=(28,74,-8),bookrz=-30,lean=10,face='shout',bglow=1,pages=P(4,2.0),wind=(-6,4,0)),V((6,30,0),(31,55,-8),bookat=(42,58,-8),bookrz=-70,fL=(17,6,-7),fR=(-15,8,7),pR=-22,lean=18,twist=-24,face='shout',bglow=1,pages=[((56,64,-6),20),((64,50,-10),-40),((52,40,-4),70)],wind=(-10,5,0)),V((6,30,0),(30,54,-8),bookat=(40,56,-8),bookrz=-64,fL=(17,6,-7),fR=(-15,8,7),pR=-22,lean=16,twist=-22,face='grin',bglow=1,pages=[((68,56,-6),80),((74,36,-10),-10),((60,28,-4),130)],wind=(-6,3,0)),I(.5)]
    ht=[D(**{**hits()[0],'pel':(-6,33,0),'wpn':((3,48,26),(.4,.92,0),(.92,-.4,0)),'hR':(3,48,26),'hL':(8,62,-14),'drop':-5,'tip':18,'bookat':(28,66,-10),'bookrz':40}),D(**{**hits()[1],'pel':(-3,30,0),'lean':30,'wpn':((14,28,22),(0,1,0),(1,0,0)),'hR':(14,38,22),'drop':3,'tip':-14,'bookat':(30,30,-10),'bookrz':-20})]
    sg=[D(pel=(-2,29-b,0),yaw=40,**FT,lean=16+b*3,hyaw=8,hpitch=-8-b*3,wpn=((16,28,20),(.05,1,0),(1,-.05,0)),hR=(16,40-b,20),eR=(-.6,-.3,.9),hL=(14,40-b,-2),eL=(.2,-.9,-.6),drop=4+b,tip=-12,face='hurt',bookat=(26,12+b,-8),bookrz=-16,flop=1,wind=(-1,0,0)) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-6,13,0),fR=(18,6,13),fL=(20,6,-8),kR=(.3,1,.5),kL=(.4,1,-.4),pR=14,pL=14,wpn=None)
    FL=((8,3,28),(1,0,.05),(0,1,0))
    de=[D(pel=(-5,29,0),yaw=44,fR=(-9,6,7),fL=(11,10,-7),pL=20,lean=-14,hR=(-6,60,20),hL=(18,58,-14),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,30,22),(.6,-.8,.2),(.8,.6,0)),hat=0,loose_hat=((-8,82,0),24),bookat=(30,70,-10),bookrz=50,pages=[((20,82,-8),30),((-22,62,4),-60)],wind=(5,2,0)),D(**{**S,'wpn':FL},lean=16,hR=(12,26,14),hL=(14,26,-9),face='sad',hpitch=-14,drop=6,tip=-8,flop=1.3,bookat=(30,4,-4),open_book=1),D(**{**S,'wpn':FL},lean=4,hR=(18,38,8),hL=(18,38,-6),eR=(-.5,-.8,.8),eL=(.1,-1,-.7),face='sad',drop=3,flop=1,bookat=(24,38,0),open_book=0),D(**{**S,'wpn':FL},lean=10,hR=(27,38,8),hL=(27,38,-6),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),face='sad',hpitch=6,drop=2,flop=1,bookat=(33,38,0),open_book=0)]
    return [('Idle','the book reads itself',idle,'16 14 20 14'),('Walk','',walk,'10 10 10 10 10 10'),('Warning 1','the crystal brightens',w1,'10 10 20'),('Attack 1','throws the light (the bolt is an effect)',a1,'4 18 12 14'),('Warning 2','the book rises and sheds pages',w2,'10 10 20'),('Attack 2','sends the pages (the storm of them is an effect)',a2,'4 10 16 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','hat over her eyes',sg,'18 18'),('Defeated','shuts the book and hands it over',de,'10 20 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('hedge-sorceress','Hedge Sorceress','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the pages are plain slips at this size.',move=-1.2,fx=480)
