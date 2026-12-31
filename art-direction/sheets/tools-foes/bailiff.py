"""The Bailiff: very tall, very thin, comes to take your things. A rubber stamp the size of a sledgehammer and a reel of real red tape."""
from folk2 import *
import sys
SLATE=cloth('121a26 22304a 384a6a 566a8c 8094b4',.06,3); CHALK=cloth('8a8880 b8b6aa e4e0d2 faf8ee',.03,2); INK=Mat('4a0a10 8a121c c8242c ee5040 ff9a78',bias=.05); TPE=Mat('6a0c14 a8151f dc2e30 f86a50',bias=.1); INKP=cloth('0e0e14 1c1c26 2e2e3c 46465a 68687c',.07,5); WOOD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25,pat=lambda l,q,n:l+(noise(q*np.array((1,.16,1)),1.1,3)-.5)*.22); HAIRA=Mat('180c10 30181c 52282a 783c38 a65c54',gloss=.3); PEN=Mat('7a5608 b88a10 ecc02c ffe47a',bias=.1); PAPER=Mat('8a8674 c4c0a8 f0ecd6 fffdf0',bias=.1); BLK=Mat('0c0a0e 1a161e 2c2632 423a48')
class Bail(Big):
    k=1.18; sk='fair'; coat=SLATE; sleeve=SLATE; cuff=CHALK; pant=INKP; boot=Mat('0c080a 1c1416 322428 4c3a3c 6c5656',gloss=.45); belt=BLK; buckle=BRASS; chest=(5.0,7.4,6.6); waist=(4.2,6.8,5.2); hw=.9; bw=.95; nk=.8; ar=.82; lr=.80; hs=2.5; bs=.92; glove=None; loose=.9; brow=(48,20,24); eye=(50,40,40); lip=(140,32,44); glasses=(56,48,44); tail=(SLATE,27,44,316,2.2,6.0,6.8,7); bstrap=False
    def __init__(s): super().__init__(); d=1.18; s.hipw=4.0; s.shw=7.6; s.shy=23.6*d; s.thigh=18.6*d; s.shin=18.0*d; s.ua=13.6*d; s.fa=13.4*d; s.neck=(1.8,36.4*d,0)
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.4,2.0,0),(6.7,6.6,6.4),HAIRA,1,g); [H.ell(c,r,HAIRA,1.6,g) for c,r in(((-3.4,8.4,0),(5.0,4.6,4.8)),((-4.4,12.6,0),(4.4,4.4,4.2)),((-4.8,16.6,0),(3.6,3.6,3.4)),((-4.6,19.6,0),(2.4,2.2,2.4)))]
        for z,a,b in((2.0,(-13,10.0),(5.6,19.4)),(-2.0,(-12,18.6),(4.0,9.6))): H.cone((a[0],a[1],z),(b[0],b[1],z),.95,.95,PEN); H.ell((b[0],b[1],z),1.3,INK); H.cone((a[0],a[1],z),(a[0]-1.8,a[1]-(.9 if z>0 else -.9),z),.9,.1,BLK)
        H.cone((6.2,-.4,0),(10.0,-2.4,0),1.05,.4,s.facem)
        if q.get('mark'): H.stamp((6.4,3.4,1.0),(.9,.1,.3),['rrrrr','r.r.r','rrrrr'],{'r':'c81c2c'})
    def gear(s,B,W,q):
        B.ring((.7,27.6,0),(.1,1,0),3.4,1.5,CHALK,1,.4); [B.tri((3.2,27,1.6*z),(5.8,24.6,2.8*z),(3.6,23,.6*z),1.0,CHALK,.5) for z in(1,-1)]
        B.ell((5.4,23.4,0),(1.4,2.0,2.0),TPE); [B.chain([(5.6,22.4,z*.6),(6.8,18,z*2.0),(6.6,13.6,z*2.6)],[1.0,.9,.7],TPE,.4) for z in(1,-1)]
        [B.ell((5.9-(.05*(y-12))**2,y,2.6),.85,BRASS) for y in(8,12,16,20)]
        o=q['belt']; o.box((-1.2,-6.6,7.8),(4.6,5.6,2.0),.7,INK,R=ry(-12)); o.box((-1.2,-6.6,9.7),(3.8,4.6,.4),.2,PAPER,R=ry(-12)); o.box((-1.2,-6.6,10.3),(4.9,1.0,.4),.2,BRASS,R=ry(-12))
        o.disc((-2,-4,-8.6),(0,0,1),3.8,1.6,TPE,.5); o.disc((-2,-4,-9.8),(0,0,1),1.4,.4,BRASS)
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(d,u)); f.cone((-13,0,0),(22,0,0),1.35,1.5,WOOD); f.ell((-14.4,0,0),(3.2,3.2,3.2),WOOD); f.ring((-10.6,0,0),(1,0,0),1.7,.7,BRASS)
        f.cone((20,0,0),(24,0,0),2.0,3.4,BRASS); f.box((27.4,0,0),(3.6,8.4,6.4),1.0,WOOD); [f.ring((x,0,0),(1,0,0),.1,.1,WOOD) for x in()]; f.box((32.0,0,0),(1.4,8.0,6.0),.3,INK); f.box((27.4,8.6,0),(1.4,.5,4.0),.2,BRASS); f.box((27.4,-8.6,0),(1.4,.5,4.0),.2,BRASS)
    def extra(s,n,q):
        T=q.get('tape')
        if T is not None:
            P=[q['w'+p] if isinstance(p,str) else A(*p)*s.k+A(q['x'],0,0) for p in T]; P=np.array(spline(P,8) if len(P)>2 else np.linspace(P[0],P[1],12)); n.S.layer='weapon'
            G=[[p+A(0,1.35,.2*math.sin(i*.9)),p+A(0,-1.35,-.2*math.sin(i*.9))] for i,p in enumerate(P)]; n.sheet(G,.75,TPE,.3)
            if q.get('loop'): p=P[-1]; n.ring(p+A(0,0,0),(.15,0,1),q['loop'],1.15,TPE,1.3)
            n.S.layer='body'
        if q.get('book'):
            f=n.at(q['wL']+A(2.4,1.0,2.0),rz(q.get('ba',24))); f.box((0,0,0),(5.4,1.0,4.6),.4,INK); f.box((0,1.3,0),(4.8,.4,4.0),.2,PAPER)
        if q.get('paper'):
            f=n.at(q['wR']+A(1.0,6.6,0),rz(q.get('pa',-8))@ry(-58)); f.box((0,0,0),(.6,6.4,4.8),.3,PAPER); [f.box((.8,y,0),(.3,.45,3.2),.1,BLK) for y in(3,0,-3)]; f.box((.9,-5,1.8),(.3,1.1,1.6),.1,INK)
M=Bail(); C=dict(size=(316,232),foot=(134,22)); D=shooter(M,C); FT=dict(fR=(-9,6,6),fL=(9,6,-6)); K=12
def rows():
    # leaning on the stamp like a walking stick
    def I(b=0,**k): return D(**{**dict(pel=(0,35.4-b*.6,0),yaw=42,**FT,lean=3+b*1.4,twist=4,hyaw=8,hpitch=-2-b,hR=(16,40.6-b*.3,11),eR=(-.6,-.5,.8),hL=(15,37.6-b*.3,7),eL=(-.6,-.6,-.5),wpn=((16,28.3,10),(0,-1,0),(1,0,0)),wind=(-1-b*.5,0,0),face='shut'),**k})
    idle=[I(),I(.8),I(1.3,hyaw=2),I(.6)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,34.6+dy*.7,0),lean=9,hyaw=6,wpn=((0,55+dy,13),(-.93,.34,-.1),(.34,.93,0)),hR=(0,55+dy,13),eR=(-.9,-.2,.6),hL=(9+13*sw,42+abs(sw)*2,-13),eL=(-.7,-.7,-.4),wind=(-7,2+i%2,0),face='shut'); walk.append(D(**p))
    H_=lambda pel,g,d,gap=K,**k:D(**hold(pel,k.pop('fR',FT['fR']),k.pop('fL',FT['fL']),g,d,lead='L',gap=gap,**{**dict(eR=(-.8,-.3,.7),eL=(.2,-1,-.4),hyaw=6),**k}))
    w1=[I(1,face='angry',hpitch=-8),H_((-3,35,0),(4,62,4),(-.45,.89,0),lean=-2,twist=-30,hyaw=12,face='angry',wind=(1,0,0)),H_((-6,35,0),(-1,70,4),(-.88,.47,0),fL=(9,9,-6),pL=14,lean=-13,twist=-68,hyaw=20,face='shout',wind=(3,1,0),eR=(.3,-.6,.7),eL=(-.6,-.4,-.6))]
    a1=[H_((2,35,0),(14,72,3),(.35,.94,0),fR=(-13,8,6),fL=(17,8,-6),lean=6,twist=-20,face='shout',wind=(-6,6,0),eR=(.1,-.6,.8),eL=(.2,-.6,-.8)),H_((8,24,0),(29,28,2),(.52,-.85,0),fR=(-17,7,7),fL=(22,6,-6),pR=-30,lean=42,twist=-6,face='shout',wind=(-13,16,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((8,23,0),(28,27,2),(.50,-.87,0),fR=(-17,7,7),fL=(22,6,-6),pR=-26,lean=44,twist=-4,face='grin',wind=(-5,6,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((1,31,0),(20,44,6),(.72,.70,0),fR=(-12,6,6),fL=(14,6,-6),lean=18,twist=2,wind=(-3,2,0))]
    S1=dict(wpn=((-3,56,14),(-.90,.43,-.05),(.43,.9,0)),hR=(-3,56,14),eR=(-.8,-.6,.6))
    w2=[D(pel=(-1,35,0),yaw=44,**FT,lean=2,twist=6,hyaw=6,hL=(-3,38,-13),eL=(-.7,-.4,-.6),face='shut',**S1),D(pel=(-3,35,0),yaw=46,**FT,lean=-4,twist=24,hyaw=4,hL=(-10,64,-8),eL=(-.4,-.3,-.9),face='grin',wind=(2,1,0),tape=['L',(-22,66,-6),(-24,54,2),(-12,52,8)],**S1),D(pel=(-4,34,0),yaw=46,**FT,lean=-6,twist=30,hyaw=2,hL=(-6,72,-8),eL=(-.4,-.3,-.9),face='angry',wind=(3,1,0),tape=['L',(-22,80,-8),(-34,70,-4),(-30,60,4)],**S1)]
    a2=[D(pel=(3,33,0),yaw=44,fR=(-12,8,6),fL=(16,6,-6),lean=14,twist=-14,hyaw=2,hL=(16,66,-10),eL=(.2,-.9,-.5),face='shout',wind=(-8,3,0),tape=['L',(10,76,-6),(28,74,0),(40,60,2)],**S1),D(pel=(6,31,0),yaw=42,fR=(-15,7,6),fL=(20,6,-6),pR=-24,lean=24,twist=-30,hyaw=4,hL=(36,54,-4),eL=(.2,-.9,.4),open='',face='shout',wind=(-12,8,0),tape=['L',(52,56,-2),(68,49,2)],loop=8.0,**S1),D(pel=(4,31.4,0),yaw=42,fR=(-15,7,6),fL=(20,6,-6),pR=-20,lean=14,twist=-20,hyaw=4,hL=(30,52,-4),eL=(.2,-.9,.4),face='angry',wind=(-6,3,0),tape=['L',(46,49,0),(66,47,2)],loop=5.0,**S1),D(pel=(-4,33,0),yaw=44,**FT,lean=-10,twist=6,hyaw=6,hL=(5,48,-8),eL=(-.8,-.2,-.6),face='grin',wind=(3,2,0),tape=['L',(26,42,-2),(50,45,2)],loop=4.2,**S1),I(1)]
    ht=[D(**{**hits()[0],'pel':(-6,35,0),'wpn':((3,30,22),(.12,-1,0),(1,.1,0)),'hR':(4,44,22),'hL':(12,66,-12)}),D(**{**hits()[1],'pel':(-3,31,0),'lean':30,'wpn':((10,29,16),(0,-1,0),(1,0,0)),'hR':(10,42,16)})]
    sg=[D(pel=(-2,30-b,0),yaw=42,**FT,lean=28+b*2,hyaw=6,hpitch=-18-b*3,hR=(17,41,11),eR=(-.4,-.3,.9),hL=(16,38,6),eL=(-.4,-.4,-.8),wpn=((16,28.3,10),(0,-1,0),(1,0,0)),face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    KN=dict(yaw=44,pel=(-6,20,0),fR=(-21,6,7),fL=(8,6,-7),kR=(1,-.2,.3),pR=-55)
    FA=((12,7.2,21),(1,0,.02),(0,1,0))
    de=[D(pel=(-4,33,0),yaw=46,fR=(-11,6,7),fL=(9,9,-6),pL=16,lean=-8,hR=(-4,62,20),hL=(18,62,-14),eR=(-.8,-.5,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,26,18),(.6,-.8,.2),(.8,.6,0)),wind=(4,2,0),mark=1),D(**KN,lean=18,hR=(16,32,8),hL=(18,31,-7),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),book=1,ba=14,face='sad',hpitch=-20,wpn=FA,mark=1),D(**KN,lean=14,hR=(18,34,6),hL=(18,31,-7),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),book=1,ba=14,face='sad',hpitch=-24,wpn=FA,mark=1),D(**KN,lean=3,hR=(22,54,6),hL=(16,32,-7),eR=(-.3,-1,.6),eL=(-.3,-.7,-.7),book=1,ba=14,paper=1,face='sad',hpitch=2,wpn=FA,mark=1)]
    return [('Idle','leans on the stamp',idle,'18 14 18 14'),('Walk','long, unhurried steps',walk,'10 10 10 10 10 10'),('Warning 1','heaves the stamp back',w1,'8 10 14'),('Attack 1','SEIZED: the stamp comes down',a1,'4 22 14 12'),('Warning 2','unreels the red tape',w2,'8 10 14'),('Attack 2','casts the loop and drags you in',a2,'4 6 14 12 12'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','doubled over the stamp',sg,'18 18'),('Defeated','writes you a receipt',de,'10 14 14 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[5][2][3],R[6][2][0],R[8][2][0],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('bailiff','The Bailiff','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the red tape is drawn by eye, not hung true.',move=-1.4,fx=500)
