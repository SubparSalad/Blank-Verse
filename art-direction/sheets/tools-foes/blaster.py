"""Quarry Blaster: short, very broad, a lamp on her hat and more charges than anyone likes. Lobs them, then finishes the job with a pick."""
from folk2 import *
import sys
STONE=cloth('1e1c1e 34302e 524a44 746a5e 98907e',.12,3); SHIRT=cloth('4a1008 80200e bc3a18 e4642c ff9a58',.05,2); PNT=cloth('16181e 262a34 3c424e 565e6a 767e86',.07,5); HELM=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.5,bias=.04); LEATHR=Mat('1c100a 341e10 503020 72482e 9a6a44'); CHG=Mat('5a0a0c 98141a d42c2a f4604a ffa080',bias=.05); BAND=Mat('b0986a d8c08c f4e4b4'); PIPE=Mat('141a20 2c363e 4e5c66 7c8c94 c4d0d4',gloss=.5); LENS=Mat('103040 2a7088 6ec8d8 d8ffff',gloss=.7,bias=.1); LAMP=Mat('c87808 ffb018 ffe068 fffbd0',glow=1,bias=.2); BRD=Mat('2a0e04 521c08 803014 a84a24 d06c38',gloss=.2); FUSE=Mat('4a3a2a 8a7458 c0a880'); SPARK=Mat('ffb018 ffe890 ffffff',glow=1,bias=.3); WD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25)
def charge(f,s=1.,lit=0):
    f.cone((-4.6*s,0,0),(4.6*s,0,0),2.3*s,2.3*s,CHG,.4); [f.ring((x*s,0,0),(1,0,0),2.35*s,.55*s,BAND) for x in(-2.2,2.2)]; f.chain([(4.8*s,0,0),(6.6*s,1.4*s,0),(7.6*s,3.6*s,0)],[.5*s,.5*s,.45*s],FUSE,.2)
    if lit: p=(7.8*s,4.4*s,0); f.ell(p,(1.5*s,1.5*s,1.5*s),SPARK); f.stamp(p,(0,0,1),['.y.','ywy','.y.'],{'y':'ffd040','w':'ffffff'}); f.glow(p,8*s,.5,(255,170,40))
class Blast(Big):
    k=.9; sk='tan'; coat=STONE; sleeve=SHIRT; cuff=LEATHR; pant=PNT; boot=Mat('17100d 2b1d17 45301f 5f452c 7c5d3e'); bootcuff=LEATHR; belt=LEATHR; buckle=BRASS; chest=(9.0,9.0,11.4); waist=(8.4,8.8,9.6); hw=1.22; bw=1.18; belly=.6; nk=1.3; ar=1.32; lr=1.3; hs=3.5; bs=1.2; glove=Mat('120a08 24140c 3a2416 56382a'); loose=1.18; brow=(70,30,14); eye=(60,44,30); lip=(150,60,50); tail=None; bstrap=True; bare=False; headk=1.06
    def __init__(s): super().__init__(); d=.9; s.hipw=5.8; s.shw=11.0; s.shy=22.0*d; s.thigh=16.4*d; s.shin=15.4*d; s.ua=13.0*d; s.fa=12.8*d; s.neck=(2.6,33.4*d,0)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind']); H.ell((2.4,-4.4,0),(5.6,4.4,6.0),s.facem,1.4); [H.ell((6.0,-2.6,3.2*z),(1.8,1.6,1.8),s.facem,.8) for z in(1,-1)]
        g=H.grp(); H.ell((-2.4,.6,0),(6.6,6.4,7.0),BRD,1.2,g)
        t=[A(-3.6,-1.6,5.8),A(-2.4,-6.5,9.2)+wd*.2,A(-1.6,-12,10.6)+wd*.45,A(-1.4,-17.5,11.2)+wd*.7]; H.chain(t,[3.1,2.7,2.2,1.4],BRD,.5); [H.ring(t[i],(.3,1,0),2.2-i*.25,.6,LEATHR) for i in(1,2)]
        if q.get('hat',1): s.helm(H.at((-.6,4.4,0),rz(-7)),q)
    def helm(s,f,q):
        g=f.grp(); f.ell((0,2.2,0),(8.6,7.4,8.8),HELM,.8,g); f.disc((.5,.4,0),(0,1,0),10.4,.75,HELM,.6,.6,g); f.chain([(-8,6,0),(0,10.4,0),(8,6,0)],[.9,.9,.9],HELM,.5,g)
        for z in(1,-1): f.ring((8.6,2.4,3.3*z),(1,.15,.25*z),2.3,.95,BRASS); f.ell((8.5,2.4,3.3*z),(1.0,1.9,1.9),LENS)
        f.cone((7.4,6.2,0),(11.2,6.8,0),2.4,2.7,BRASS); f.ell((11.4,6.9,0),(.9,2.3,2.3),LAMP); f.glow((13,6.9,0),9,.5*q.get('lamp',1),(255,200,80))
    def gear(s,B,W,q):
        B.ell((8.0,22,0),(2.6,5.0,4.6),SHIRT,.8); B.ring((1.2,27,0),(.14,1,0),4.2,1.9,STONE,1.1,1.0)
        d=nrm(A(0,-.8,.62)); B.curve([(2.8,27,-8.4),(10.6,18,-1),(9.4,7,7.6)],1.3,1.3,LEATHR,10)
        for i,p in enumerate(((7.8,23.8,-5.6),(11.6,19.2,-1.6),(11.8,14.2,2.4),(10.8,9.6,5.8))): f=B.at(p,rx(34)); charge(f.at((0,0,0),rz(84)),.68)
        g=B.grp(); B.ell((-10.4,15,0),(6.4,9.0,9.4),LEATHR,1.4,g); B.ell((-11.0,22.4,0),(5.6,3.2,9.2),STONE,.8,g); [charge(B.at((-10.6+i*1.2,26,-4.6+i*4.6),rz(78+i*9)),.9) for i in range(3)]
        o=q['belt']; o.ring((-.5,-3.0,11.6),(.15,0,1),3.6,1.0,FUSE); o.ring((-.3,-3.2,12.6),(.15,0,1),2.6,.9,FUSE)
    def weapon(s,n,q,g,d,u):
        """pick: g is the grip, d runs up the haft to the head"""
        f=n.at(g,frame(d,u)); f.cone((-8,0,0),(32,0,0),1.45,1.75,WD); f.cone((-8.6,0,0),(-6,0,0),2.0,2.0,LEATHR); f.cone((28,0,0),(35,0,0),2.6,2.6,PIPE)
        for sd in(1,-1): f.curve([(31.6,0,0),(32.6,sd*8,0),(30,sd*15,0),(25.4,sd*20,0)],2.5,.35,PIPE,10)
    def extra(s,n,q):
        for w in q.get('held',()):
            L,a=w[0],w[1]; f=n.at(q['w'+L]+nrm(A(math.cos(math.radians(a)),math.sin(math.radians(a)),0))*2.2,rz(a)); n.S.layer='weapon'; charge(f,1.15,w[2] if len(w)>2 else 0); n.S.layer='body'
        for c,a,lit in q.get('loose',()):
            f=n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)); charge(f,1.15,lit)
        if q.get('hatat'): s.helm(n.at(A(*q['hatat'])*s.k+A(q['x'],0,0),rz(q.get('ha',0))),{**q,'lamp':0})
M=Blast(); C=dict(size=(276,200),foot=(126,22)); D=shooter(M,C); FT=dict(fR=(-11,6,9),fL=(11,6,-9))
def rows():
    PL=dict(wpn=((17,9,15),(.02,1,0),(1,-.02,0)),hR=(17,41,15),eR=(-.8,-.3,.8))
    I=lambda b=0,h=54,a=64,**k:D(**{**dict(pel=(-1,31.6-b*.7,0),yaw=40,**FT,lean=6+b,twist=0,hyaw=8,hL=(20,h,-11),eL=(-.1,-1,-.6),held=[('L',a,0)],wind=(-1-b*.4,0,0),face='shut'),**PL,**k})
    idle=[I(0,49,30),I(.8,58,95,face='grin'),I(1.2,66,170,face='grin',hpitch=6),I(.4,56,250)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,31.2+dy*.7,0),lean=12,hyaw=6,hR=(10,48+dy,15),eR=(-.7,-.8,.5),wpn=('R',(-.55,.82,.1),(.82,.55,0)),hL=(8+14*sw,38+abs(sw)*2,-16),eL=(-.8,-.6,-.5),wind=(-7,2+i%2,0),face='shut'); walk.append(D(**p))
    S2=dict(wpn=((21,9,17),(.02,1,0),(1,-.02,0)))
    w1=[D(pel=(-2,31,0),yaw=42,**FT,lean=4,twist=10,hyaw=6,hR=(-2,36,19),eR=(-.9,-.4,.4),hL=(14,48,-6),eL=(.1,-1,-.6),face='shut',held=[('L',20,0)],**S2),D(pel=(-3,31,0),yaw=42,**FT,lean=4,twist=8,hyaw=4,hpitch=-4,hR=(8,48,14),eR=(-.9,-.3,.6),hL=(16,52,-8),eL=(.1,-1,-.6),held=[('L',0,1)],face='grin',**S2),D(pel=(-6,30,0),yaw=44,**{**FT,'fL':(13,11,-9)},pL=16,lean=-12,twist=44,hyaw=0,hR=(20,46,12),eR=(-.6,-.6,.7),hL=(-16,66,-10),eL=(-.4,.2,-.9),held=[('L',150,1)],face='angry',wind=(3,1,0),**S2)]
    a1=[D(pel=(2,32,0),yaw=42,**{**FT,'fL':(16,7,-9)},pR=-18,lean=8,twist=0,hyaw=4,hR=(0,40,20),eR=(-.9,-.2,.5),hL=(0,82,-8),eL=(.8,-.3,-.7),held=[('L',120,1)],face='shout',wind=(-7,3,0),**S2),D(pel=(8,27,0),yaw=42,fR=(-17,8,9),fL=(21,6,-9),pR=-30,lean=30,twist=-36,hyaw=2,hR=(-8,38,20),eR=(-.9,.1,.5),hL=(40,56,-6),eL=(.2,-.9,-.5),open='L',face='shout',wind=(-14,8,0),**S2),D(pel=(7,27.6,0),yaw=42,fR=(-17,7,9),fL=(21,6,-9),pR=-26,lean=26,twist=-32,hyaw=2,hR=(-7,38,20),eR=(-.9,.1,.5),hL=(39,50,-6),eL=(.2,-.9,-.5),open='L',face='grin',wind=(-6,3,0),**S2),D(pel=(-4,26,0),yaw=40,**FT,lean=16,twist=10,hyaw=-4,hR=(3,66,17),eR=(-.8,-.5,.6),hL=(15,64,-6),eL=(.1,-.9,-.7),face='hurt',wind=(3,2,0),**S2),I(1)]
    H_=lambda pel,g,d,**k:D(**hold(pel,k.pop('fR',FT['fR']),k.pop('fL',FT['fL']),g,d,lead='R',gap=-11,**{**dict(eR=(-.8,-.3,.8),eL=(.2,-1,-.3),hyaw=6),**k}))
    w2=[H_((-2,31,0),(4,40,17),(.65,.76,0),lean=8,twist=14,face='angry'),H_((-4,31,0),(-10,56,13),(-.55,.83,0),lean=-4,twist=34,hyaw=2,face='angry',wind=(2,1,0),eR=(-.9,.1,.5)),H_((-6,30,0),(-12,64,12),(-.95,.3,0),lean=-12,twist=44,hyaw=0,face='shout',wind=(4,1,0),eR=(-.8,.5,.4),eL=(.4,-.5,-.8))]
    a2=[H_((2,31,0),(10,72,10),(.20,.98,0),fL=(16,7,-9),pR=-16,lean=6,twist=2,face='shout',wind=(-6,4,0),eR=(.1,-.5,.9)),H_((8,21,0),(25,28,8),(.80,-.60,0),fR=(-18,7,9),fL=(22,6,-9),pR=-28,lean=44,twist=-22,face='shout',wind=(-13,16,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((8,21.6,0),(25,29,8),(.82,-.57,0),fR=(-18,7,9),fL=(22,6,-9),pR=-24,lean=42,twist=-20,face='grin',wind=(-5,6,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((2,29,0),(16,38,14),(.90,.20,0),fL=(16,6,-9),lean=18,twist=0,wind=(-3,2,0))]
    ht=[D(**{**hits()[0],'pel':(-6,32,0),'wpn':((8,10,24),(.05,1,0),(1,-.05,0)),'hR':(3,42,23),'hL':(10,62,-13),'hatt':1}),D(**{**hits()[1],'pel':(-3,29,0),'lean':30,'wpn':((15,9,17),(0,1,0),(1,0,0)),'hR':(14,40,16)})]
    sg=[D(pel=(-2,28-b,0),yaw=40,**FT,lean=20+b*2,hyaw=4,hpitch=-14-b*3,hR=(8,60,16),eR=(-.3,-.9,.7),hL=(12,59,-8),eL=(.2,-.9,-.7),wpn=((16,9,20),(.02,1,0),(1,-.02,0)),face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    S=dict(yaw=46,pel=(-4,11,0),fR=(18,6,15),fL=(22,6,-7),kR=(.1,1,.5),kL=(.2,1,-.3),pR=18,pL=18)
    FA=((10,3,27),(1,0,.05),(0,1,0))
    de=[D(pel=(-5,27,0),yaw=44,fR=(-8,6,9),fL=(11,10,-9),pL=20,lean=-12,hR=(-6,56,22),hL=(20,54,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((22,24,22),(.6,-.8,.2),(.8,.6,0)),wind=(5,2,0),loose=[((24,66,-4),30,1)]),D(**S,lean=18,hR=(16,30,14),hL=(20,30,-8),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),face='shock',wpn=FA,held=[('L',-10,1)],hpitch=-10),D(**S,lean=26,hR=(7,50,14),eR=(-.3,-.9,.8),hL=(10,49,-9),eL=(.2,-.9,-.8),face='hurt',hpitch=-20,wpn=FA,loose=[((26,4,-2),12,1)]),D(**S,lean=14,hR=(16,32,16),hL=(20,30,-8),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),face='sad',hpitch=-12,wpn=FA,loose=[((28,4,-2),12,0)])]
    return [('Idle','tosses a charge in one hand (only unlit)',idle,'14 10 12 10'),('Walk','pick on her shoulder',walk,'9 9 9 9 9 9'),('Warning 1','strikes the fuse and leans back',w1,'10 12 18'),('Attack 1','lobs it, then covers up (flight and blast are effects)',a1,'4 8 10 18 12'),('Warning 2','winds the pick right back',w2,'8 10 14'),('Attack 2','breaks the rock, or you',a2,'4 22 14 12'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','ears ringing',sg,'16 16'),('Defeated','catches her own, pulls the fuse, gives up',de,'10 16 20 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('quarry-blaster','Quarry Blaster','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the fuse spark is a small stand-in; the blast is a separate effect still to draw.',move=-1.4,fx=480)
