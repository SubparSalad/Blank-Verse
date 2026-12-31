"""Robber Captain: an old, big, bald bandit with a beard to the belt and a bear-fur mantle. Chops with a butcher's falchion, then swings his sack of takings."""
from folk2 import *
import sys
FUR=cloth('160c06 2a180c 43281a 603e26 866040',.2,9); FURL=cloth('342214 543a22 785634 9a784c c4a478',.18,4); COAT=cloth('1c0a0a 3a1012 5e1a1c 842c28 b04a3c',.06,2); PNT=cloth('121014 221e24 36303a 4e4650 6c6470',.07,5); BRD=Mat('5a5c60 85888c aeb2b4 d4d8d8 f6f8f4',gloss=.2,bias=.05); BOOTS=Mat('100b09 1f1510 33241a 4c3726 6a5038'); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); SACK=cloth('3a2a14 5e4624 82683a a88c54 d0b478',.1,6); ROPE=Mat('4a3820 7a6238 b09660'); STL=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.8); GOLD=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.6,bias=.08); WD=Mat('2c180c 533016 7c4c26 a87040 d49c64',gloss=.25)
def tufts(o,c,r,m,n=26,seed=5,l=3.2,g=None):
    g=g or o.grp(); c=A(*c); r=A(*r); rng=np.random.default_rng(seed); o.ell(c,tuple(r*.86),m,1.2,g)
    for i in range(n):
        v=nrm(rng.normal(size=3)); p=c+v*r*.84; t=nrm(v+A(0,-.9,0)); o.cone(p,p+t*l,l*.55,.3,m,.7,g)
def sack(f,s=1.,open_=0):
    g=f.grp(); f.ell((0,-7*s,0),(6.6*s,6.2*s,6.4*s),SACK,1.6,g); f.ell((0,-2.4*s,0),(3.2*s,3.4*s,3.2*s),SACK,1.6,g); f.cone((0,0,0),(1.2*s,3.2*s,0),2.0*s,3.2*s,SACK,.6,g); f.ring((.1,.3,0),(.2,1,0),2.3*s,.8*s,ROPE)
    if open_: [f.ell((x*s,3.8*s,z*s),(1.3*s,1.0*s,1.3*s),GOLD) for x,z in((-.6,1),(1.6,.2),(.6,-1.4),(2.2,1.4))]
    f.stamp(A(1,-7.5*s,6.6*s),(.3,0,1),['.yy.','yooy','yooy','.yy.'],{'y':'f0c850','o':'a87818'})
class Cap(Big):
    k=1.08; sk='fair'; coat=COAT; sleeve=COAT; cuff=LTH; pant=PNT; boot=BOOTS; bootcuff=FURL; belt=LTH; buckle=GOLD; chest=(8.6,9.4,11.2); waist=(7.8,8.6,9.4); hw=1.16; bw=1.14; belly=1.4; nk=1.35; ar=1.22; lr=1.2; hs=3.3; bs=1.18; glove=None; loose=1.08; brow=(190,190,196); eye=(70,90,110); lip=(150,70,60); tail=None; bstrap=True; bare=False; headk=1.04
    def __init__(s): super().__init__(); d=1.08; s.hipw=5.4; s.shw=11.0; s.shy=22.6*d; s.thigh=17.6*d; s.shin=16.6*d; s.ua=13.4*d; s.fa=13.0*d; s.neck=(2.8,33.6*d,0)
    def hat(s,H,q):
        g=H.grp(); H.ell((-.6,2.0,0),(6.8,6.2,6.4),s.facem,2.2,g); H.ell((5.6,-2.4,0),(2.2,1.9,2.2),s.facem,.8)
        moustache(H,BRD,7.6,4.2,2.0); [H.curve([(6.0,2.4,2.0*z),(6.6,3.2,3.6*z),(4.6,3.6,5.6*z)],1.2,.5,BRD,5) for z in(1,-1)]
        bg=H.grp(); wd=H.R.T@A(*q['wind']); H.ell((2.8,-7.4,0),(5.2,4.4,6.2),BRD,1.4,bg)
        for i in range(7): a=(i-3)/3; H.chain([A(5.2-abs(a)*2.4,-6.6,a*5.4),A(7.4-abs(a)*2.6,-12,a*5.0)+wd*.25,A(7.6-abs(a)*2.8,-18+abs(a)*4,a*3.8)+wd*.55],[3.0,2.4,.5],BRD,.9,bg)
        [H.ell((.4,-3.8,5.6*z),(2.4,4.6,1.6),BRD,1,bg) for z in(1,-1)]; [H.ell((-4.6,-1.0,3.8*z),(2.6,3.2,2.4),BRD,1) for z in(1,-1)]
        H.ring((6.2,.2,-2.6),(1,0,-.3),1.9,.6,LTH)
    def gear(s,B,W,q):
        k=s.k; wd=B.R.T@A(*q['wind']); g=B.grp()
        for i,(x,y,z,r) in enumerate(((-4.6,28,9.6,(6.2,5.4,5.4)),(-4.6,28,-9.6,(6.2,5.4,5.4)),(-7.6,29,0,(5.6,5.6,8.0)),(-9.6,21,4,(4.0,7.4,6.4)),(-9.6,21,-5,(4.0,7.4,6.4)))): tufts(B,(x,y*k,z),r,FUR,22,11+i,3.4,g)
        [tufts(B,(x,y*k,z),(2.6,2.6,2.8),FURL,10,31+j,2.2,g) for j,(x,y,z) in enumerate(((3.0,28.6,9.2),(5.6,25.4,6.6),(3.0,28.6,-9.2),(5.6,25.4,-6.6)))]
        t=nrm(A(.6,-1,.0)); B.curve([(2.6,30*k,-9),(9.6,19*k,-1),(8.6,8*k,8)],1.5,1.5,LTH,10); B.disc((9.9,19*k,-.6),(1,.05,.1),2.4,.8,GOLD,.6)
        o=q['belt']
        if q.get('sack',1): sack(o.at((-2.5,-1.6,11.4),rz(q.get('sa',0))),.82,q.get('jingle',0))
    def weapon(s,n,q,g,d,u):
        """falchion: g is the grip, d runs along the blade"""
        f=n.at(g,frame(d,u)); f.cone((-6,0,0),(3,0,0),1.5,1.5,WD); f.ell((-6.8,0,0),(2.0,2.0,2.0),GOLD); f.box((3.8,0,0),(1.0,4.6,1.6),.7,GOLD)
        f.cone((5,0,0),(22,.6,0),2.9,3.6,STL,.6); f.cone((21,.6,0),(31,2.6,0),3.6,4.6,STL,1.6); f.cone((30,3.4,0),(36,5.6,0),3.4,.4,STL,1.2); f.chain([(5,1.9,0),(22,2.6,0),(34,6.4,0)],[.6,.6,.4],Mat('9aaeb8 c8dce4 ffffff',gloss=.8),.2)
    def extra(s,n,q):
        if q.get('rope'):
            pts,ang=q['rope']; a=q['wL']; P=[a]+[A(*p)*s.k+A(q['x'],0,0) for p in pts]; n.chain(P,[.9]*len(P),ROPE,.3); sack(n.at(P[-1],rz(ang)),1.15,q.get('jingle',0))
        if q.get('coin'): p=q['wL']+A(1.5,4.4,1); n.disc(p,(.2,0,1),3.0,1.1,GOLD,.4); n.glow(p,7,.35,(255,210,90))
        if q.get('sat'): sack(n.at(A(*q['sat'])*s.k+A(q['x'],0,0),rz(q.get('ha',0))),1.25,q.get('jingle',0))
M=Cap(); C=dict(size=(320,230),foot=(152,22)); D=shooter(M,C); FT=dict(fR=(-13,6,9),fL=(12,6,-9))
def rows():
    OS=dict(wpn=((-7,56,17),(-.72,.70,.02),(.70,.72,0)),hR=(-4,53,17),eR=(-.3,-1,.7))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,34.6-b*.7,0),yaw=40,**FT,lean=-2+b,twist=0,hyaw=8,hL=(17,32+b,-13),eL=(-.6,-.5,-.8),wind=(-1-b*.4,0,0)),**OS,**k})
    idle=[I(0),I(.8,open='L',hL=(12,58,-5),eL=(.1,-1,-.5),face='happy'),I(1.3,open='L',hL=(11,53,-5),eL=(.1,-1,-.5),face='happy'),I(.6)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,34.4+dy*.8,0),lean=6,hyaw=8,wpn=OS['wpn'],hR=(-4,53+dy,17),eR=OS['eR'],hL=(6+17*sw,34+abs(sw)*3,-15),eL=(-.8,-.6,-.5),wind=(-6,2+i%2,0),jingle=0,sa=8*sw); walk.append(D(**p))
    H_=lambda pel,g,d,**k:D(**hold(pel,k.pop('fR',FT['fR']),k.pop('fL',FT['fL']),g,d,lead='R',gap=-6,**{**dict(eR=(-.8,-.3,.8),eL=(.2,-1,-.3),hyaw=6),**k}))
    w1=[H_((-2,34,0),(5,47,17),(.45,.89,0),lean=2,twist=12,face='angry'),H_((-4,34,0),(-4,70,15),(-.35,.94,0),lean=-8,twist=30,hyaw=2,face='angry',wind=(2,1,0),eR=(-.8,.2,.6)),H_((-6,33,0),(-8,76,13),(-.90,.44,0),lean=-14,twist=38,hyaw=0,face='shout',wind=(4,1,0),eR=(-.8,.5,.4),eL=(.5,-.3,-.9))]
    a1=[H_((2,33,0),(12,78,11),(.34,.94,0),fL=(17,8,-9),pR=-16,lean=8,twist=2,face='shout',wind=(-7,4,0),eR=(.1,-.3,1)),H_((9,25,0),(30,37,8),(.82,-.57,0),fR=(-19,8,9),fL=(24,6,-9),pR=-28,lean=36,twist=-24,face='shout',wind=(-13,14,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((9,25.6,0),(30,37,8),(.84,-.54,0),fR=(-19,8,9),fL=(24,6,-9),pR=-24,lean=34,twist=-22,face='grin',wind=(-5,6,0),eR=(-.3,.1,.9),eL=(.5,-.7,-.5)),H_((2,32,0),(18,46,14),(.84,.54,0),fL=(17,6,-9),lean=14,twist=0,wind=(-3,2,0))]
    PT=dict(wpn=((21,32,23),(.05,-1,0),(1,.05,0)),hR=(21,35,23),eR=(-.8,-.3,.9))
    W=lambda pel,h,pts,ang,**k:D(**{**dict(pel=pel,yaw=42,**FT,hyaw=6,hL=h,sack=0,rope=(pts,ang),face='angry'),**PT,**k})
    w2=[W((-2,34,0),(10,40,-6),[(12,30,-6),(13,22,-6)],0,lean=8,twist=0,eL=(-.3,-1,-.5),jingle=1,face='grin'),W((-3,34,0),(0,70,-8),[(-14,72,-6),(-24,64,-4)],-60,lean=-4,twist=18,eL=(.4,-.4,-.9),wind=(2,1,0)),W((-5,33,0),(2,76,-6),[(14,88,-2),(28,86,2)],70,lean=-10,twist=28,hyaw=2,eL=(.5,0,-.9),wind=(3,1,0))]
    a2=[W((1,33,0),(-6,66,-10),[(-22,58,-8),(-32,44,-6)],-100,lean=-6,twist=30,face='shout'),W((7,29,0),(30,52,2),[(44,50,4),(57,46,6)],90,fL=(20,6,-9),fR=(-18,8,9),pR=-22,lean=22,twist=-28,face='shout',wind=(-12,6,0),eL=(-.2,-.8,-.6),jingle=1),W((8,27,0),(32,44,4),[(44,34,6),(52,20,8)],30,fL=(21,6,-9),fR=(-18,8,9),pR=-22,lean=30,twist=-30,face='grin',wind=(-5,4,0),eL=(-.2,-.8,-.6),jingle=1),W((2,32,0),(16,38,-4),[(22,26,-2),(27,12,0)],10,lean=14,twist=-6,face='grin')]
    ht=[D(**{**hits()[0],'pel':(-6,34,0),'wpn':((6,48,26),(.3,.95,0),(.95,-.3,0)),'hR':(5,48,26),'hL':(10,66,-14)}),D(**{**hits()[1],'pel':(-3,31,0),'lean':30,'wpn':((15,32,22),(0,-1,0),(1,0,0)),'hR':(15,35,22),'hL':(9,40,6)})]
    sg=[D(pel=(-2,30-b,0),yaw=40,**FT,lean=24+b*2,hyaw=6,hpitch=-8-b*3,hR=(18,35-b,20),eR=(-.4,-.4,.9),hL=(10,48,-4),eL=(.2,-.9,-.7),wpn=((18,32-b,20),(.03,-1,0),(1,.03,0)),face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    S=dict(yaw=46,pel=(-5,14,0),fR=(18,6,16),fL=(20,6,-10),kR=(.3,1,.5),kL=(.4,1,-.4),pR=14,pL=14)
    FA=((8,3,28),(1,0,.05),(0,1,0))
    de=[D(pel=(-5,30,0),yaw=44,fR=(-10,6,9),fL=(12,10,-9),pL=20,lean=-12,hR=(-8,60,22),hL=(20,58,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,26,22),(.6,-.8,.2),(.8,.6,0)),wind=(5,2,0)),D(**S,lean=18,hR=(12,26,16),hL=(16,28,-9),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),face='sad',hpitch=-14,wpn=FA,sack=0,sat=(-17,13,6),jingle=1),D(**S,lean=8,hR=(10,24,16),hL=(20,48,-4),eR=(-.6,-.5,.7),eL=(.1,-1,-.6),face='sad',hpitch=2,wpn=FA,sack=0,sat=(-17,13,6),coin=1),D(**S,lean=4,hR=(10,24,16),hL=(23,50,-3),eR=(-.6,-.5,.7),eL=(.1,-1,-.6),face='happy',hpitch=4,wpn=FA,sack=0,sat=(-17,13,6),coin=1)]
    return [('Idle','strokes his beard',idle,'18 14 14 18'),('Walk','falchion on his shoulder, takings jingling',walk,'10 10 10 10 10 10'),('Warning 1','heaves the falchion over his head',w1,'10 12 18'),('Attack 1','chops',a1,'4 22 14 12'),('Warning 2','unhooks his takings and whirls them',w2,'10 9 14'),('Attack 2','swings the sack (the spray of coins is an effect)',a2,'4 8 16 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','out of breath',sg,'18 18'),('Defeated','only a poor old man; here, have a coin',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('robber-captain','Robber Captain','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the fur is modelled as short tufts and reads softer than painted fur would.',move=-1.4,fx=480)
