"""Prizefighter: undefeated in eleven towns, all small ones. Huge forearms, red wraps, a champion's belt he made himself out of a tea tray."""
from folk2 import *
import sys
def stripe(l,q,n): return l,[((q[:,1]%5.2)<1.7,NAV)]
NAV=cloth('141a30 243258 3a5084 5c78ac 8ca4cc',.04,2); VST=Mat('6a6058 a89a88 dccfb8 f6ecd6 fffaf0',pat=stripe,bias=.03); GRN=cloth('10201a 1e3a2c 30583f 4c7c58 7aa47c',.07,4); WRAP=Mat('4c0c12 8a1c20 c43a30 ec6a4c ffae88',pat=lambda l,q,n:l-.22*groove(q[:,0]%2.6,(1.3,),.35),bias=.05); REDB=Mat('4c0c12 8a1c20 c43a30 ec6a4c ffae88',bias=.05); FLAT=Mat('2c1208 5a2810 8c4418 b8682c e09850',pat=lambda l,q,n:l+(noise(q*np.array((1,.3,1)),.9,4)-.5)*.4); TRAY=Mat('5a3410 966420 d09a38 f4d070 fff6c4',gloss=.5,bias=.05); TOW=cloth('8a8884 bcb8b0 e6e2d8 ffffff',.03,2)
class Boxer(Big):
    k=1.07; sk='pale'; coat=VST; sleeve=None; bare=True; capsl=False; pant=GRN; boot=Mat('1a100e 33201a 54362a 7c543e a47c5c'); bootcuff=TOW; belt=TRAY; buckle=TRAY; chest=(8.8,9.8,11.8); waist=(6.4,8.6,8.2); hw=1.02; bw=1.08; nk=1.55; ar=1.42; lr=.96; hs=3.4; bs=1.04; glove=None; cuff=None; brow=(80,38,14); eye=(56,70,80); lip=(140,50,50); headk=1.; tail=None; bstrap=False; loose=1.05
    def __init__(s): super().__init__(); d=1.07; s.hipw=5.0; s.shw=12.0; s.shy=23.0*d; s.thigh=17.6*d; s.shin=16.6*d; s.ua=13.0*d; s.fa=13.6*d; s.neck=(3.0,32.6*d,0)
    def hat(s,H,q):
        # square jaw, flat-topped hair, chinstrap whiskers, taped nose
        g=H.grp(); H.ell((3.0,-5.6,0),(4.6,3.4,5.6),s.facem,1.4,g); [H.ell((-.8,-1.4,6.6*z),(1.9,2.6,1.3),s.facem,.6) for z in(1,-1)]
        g=H.grp(); H.ell((-2.0,2.4,0),(6.6,6.4,6.7),FLAT,1.2,g); H.box((-.6,8.0,0),(6.2,2.6,5.6),1.6,FLAT,1.6,g); [H.cone((-5.2+i*2.6,9.6,z),(-4.8+i*2.8,12.0+.5*math.sin(i*2+z),z*1.05),1.5,.8,FLAT,.8,g) for i in range(5) for z in(-4,0,4)]
        [H.curve([(-.6,1.6,6.4*z),(.4,-4.0,6.4*z),(3.0,-7.6,4.6*z)],1.5,1.2,FLAT,6) for z in(1,-1)]
        H.box((7.2,-.7,0),(.7,.8,2.3),.4,TOW)
    def gear(s,B,W,q):
        for z in(1,-1): B.curve([(5.2,7,4.6*z),(8.2,18,5.4*z),(4.6,27.2,6.0*z),(-3.6,26.6,5.4*z),(-7.6,17,3.4*z),(-5,8,2.4*z)],1.0,1.0,STRAP,12)
        g=B.grp(); B.ell((4.4,25.6,0),(3.6,2.4,4.6),s.skin,1.2,g)
        o=q['belt']; o.disc((7.6,.4,0),(1,.12,0),5.0,.9,TRAY,.6); o.ring((8.4,.5,0),(1,.12,0),3.2,.5,BRASS); o.ell((8.8,.5,0),(.6,1.3,1.3),REDB); [o.disc((3.6,.2,7.2*z),(.5,.05,z),2.8,.7,TRAY,.4) for z in(1,-1)]
        # towel tucked in the back of the belt: the one trailing piece
        wd=o.R.T@A(*q['wind']); dn=o.R.T@A(0,-1,0)
        if not q.get('towel'): G=[[A(-6.6-1.4*t,0,z*(3.0+.7*t))+dn*17*t+wd*.7*t**1.3+A(-.5*math.sin(z*3+t*5),0,0) for z in np.linspace(-1,1,6)] for t in np.linspace(0,1,6)]; o.sheet(G,.7,TOW,.4); o.box((G[5][2]+G[5][3])/2+dn*-2.6,(.9,.5,3.6),.2,REDB)
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); a=nrm(w-el); f,L=bone(n,el,w); m=s.skin; r=s.ar
        n.ell(sh+A(0,.4,0),(5.6,5.4,5.6),m,2,g); n.cone(sh,el,4.6,3.7,m,2.2,g); n.ell(sh*.48+el*.52+A(0,.7,0),(5.2,5.0,5.2),m,2.4,g); f.ell((L*.32,0,0),(6.0,5.1,5.1),m,1.6,g)
        f.cone((L*.52,0,0),(L-1.8,0,0),4.6,3.8,WRAP,.8); h=n.grp(); f.ell((L+1.6,0,0),(4.4,4.5,4.0),WRAP,1,h); f.ell((L+3.9,.4,0),(2.4,3.5,3.7),s.skin,.6,h); f.cone((L+2.6,-3.0,1.6),(L+4.8,-2.4,-.6),1.3,1.3,s.skin,.4,h)
        if q.get('open') and ('R' if side>0 else 'L') in q['open']: hand(n,w+a*4,a,s.skin,3.0,open=True)
        if q.get('towel')==('R' if side>0 else 'L'):
            t=q['tw']; c=w+a*3; G=[[c+A(*t[0])*v+nrm(A(-t[0][1],t[0][0],3))*z*4.4*(.45+.55*v)+A(*t[1])*v*v+A(0,1.2*math.sin(v*6+z),1.5*math.sin(v*5+z*2)) for z in np.linspace(-1,1,6)] for v in np.linspace(0,1,8)]; n.sheet(G,.75,TOW,.4)
M=Boxer(); C=dict(size=(236,170),foot=(100,20)); D=lambda **k:M.shot(k,**C); F=dict(fR=(-13,6,8),fL=(12,6,-6))
def G(b=0,**k): return D(**{**dict(pel=(-2,35-b,0),yaw=40,twist=-6,hyaw=8,lean=12,hpitch=-4,hR=(11,52-b*.6,15),hL=(23,55-b*.6,-6),eR=(-.4,-1,.7),eL=(-.1,-1,-.4),wind=(-2-b,b*.5,0)),**F,**k})
def rows():
    idle=[G(0),G(1.4,fR=(-13,6,8)),G(.2,pel=(-1,36.4,0),fR=(-12,8,8),fL=(12,8,-6),pR=-12,pL=8,face='grin'),G(1.4)]
    rn=[D(**p) for p in runs(lambda i,s:dict(hR=(8-8*s,49+3*abs(s),15),hL=(12+8*s,49+3*abs(s),-10),eR=(-.8,-.6,.4),eL=(-.7,-.7,-.4),lean=17,hyaw=8,wind=(-13,4+(i%3)*2,0)))]
    gd=[G(2,hR=(13,60,11),hL=(20,61,-2),lean=14,hpitch=-10,face='angry'),G(5,pel=(-5,30,0),hR=(13,57,10),hL=(19,58,0),lean=20,hpitch=-14,face='angry',twist=2)]
    w1=[G(1,twist=10,hR=(1,54,17),hL=(24,57,-7),face='angry'),G(3,pel=(-6,32.4,0),twist=34,hyaw=12,lean=4,fR=(-18,6,8),hR=(-15,53,15),eR=(-.9,.3,.2),hL=(22,57,-10),face='angry',wind=(3,1,0)),G(3.4,pel=(-7,32,0),twist=38,hyaw=12,lean=3,fR=(-18,6,8),hR=(-17,54,14),eR=(-.9,.4,.2),hL=(22,58,-10),face='angry',wind=(3,1,0))]
    a1=[G(2,pel=(2,33,0),fL=(17,6,-6),fR=(-15,8,8),pR=-16,twist=14,hL=(40,57,-7),eL=(0,-1,-.3),hR=(4,54,16),face='angry',wind=(-6,2,0)),G(2,pel=(4,33,0),fL=(18,6,-6),fR=(-14,9,8),pR=-24,twist=8,hL=(24,56,-10),hR=(8,54,16),face='angry',wind=(-4,1,0)),D(yaw=40,pel=(9,30,0),fL=(23,6,-6),fR=(-17,9,8),pR=-38,twist=-62,hyaw=-6,lean=24,hR=(62,58,2),eR=(0,-1,.4),hL=(10,50,-14),eL=(-.8,-.5,-.3),face='shout',wind=(-18,8,0)),D(yaw=40,pel=(8,30.4,0),fL=(23,6,-6),fR=(-17,8,8),pR=-32,twist=-56,hyaw=-4,lean=22,hR=(58,56.6,3),eR=(0,-1,.4),hL=(10,50,-14),eL=(-.8,-.5,-.3),face='angry',wind=(-9,4,0)),G(1,pel=(1,33,0),fL=(16,6,-6),lean=15)]
    w2=[G(5,pel=(-2,29,0),lean=24,twist=14,hR=(3,42,18),face='angry'),G(9,pel=(-4,24,0),fR=(-18,7,8),fL=(12,6,-6),pR=-20,lean=34,twist=34,hyaw=10,hR=(-9,27,17),eR=(-.9,.3,.3),hL=(24,46,-6),face='angry',wind=(2,4,0)),G(9.6,pel=(-5,23,0),fR=(-18,7,8),fL=(12,6,-6),pR=-22,lean=36,twist=38,hyaw=10,hR=(-12,26,16),eR=(-.9,.4,.3),hL=(23,45,-6),face='angry',wind=(2,4,0))]
    a2=[D(yaw=40,pel=(4,30,0),fL=(18,6,-6),fR=(-14,8,8),pR=-26,twist=-10,hyaw=4,lean=16,hR=(25,42,13),eR=(-.3,-.8,.6),hL=(10,48,-15),eL=(-.8,-.5,-.3),face='shout',wind=(-6,-8,0)),D(yaw=40,pel=(8,41,0),fL=(15,9,-6),pL=-18,fR=(-4,13,8),pR=-50,twist=-34,hyaw=4,lean=-6,hpitch=14,hR=(30,102,4),eR=(.6,-.6,.5),hL=(4,46,-17),eL=(-.8,-.4,-.4),face='shout',wind=(-4,-16,0)),D(yaw=40,pel=(8,40,0),fL=(15,8,-6),pL=-12,fR=(-5,11,8),pR=-42,twist=-32,hyaw=4,lean=-5,hpitch=12,hR=(28,100,4),eR=(.6,-.6,.5),hL=(4,46,-17),eL=(-.8,-.4,-.4),face='grin',wind=(-2,-6,0)),G(3,pel=(1,32,0),fL=(16,6,-6),lean=17)]
    fx=[D(yaw=52,pel=(-1,36,0),**F,twist=6,hyaw=6,lean=0,hR=(-12,66,14),eR=(-.8,-.5,.4),hL=(26,64,-4),eL=(.6,-.6,-.4),face='grin',wind=(-1,0,0)),D(yaw=52,pel=(-1,36.4,0),**F,twist=6,hyaw=-24,lean=-3,hR=(-9,72,11),eR=(-.9,-.1,.4),hL=(20,72,-4),eL=(.9,-.1,-.4),face='happy',wind=(-1,0,0))]
    ht=[D(**{**hits()[0],'wpn':None,'hR':(-2,46,22),'hL':(14,60,-12)}),D(**{**hits()[1],'wpn':None})]
    sg=[G(6,pel=(-4,29,0),fR=(-14,6,9),fL=(10,6,-7),lean=30+b*2,hpitch=-16-b*2,twist=4,hR=(6,28-b,17),hL=(18,29-b,-4),eR=(-.8,.2,.6),eL=(.6,.3,-.5),face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    S=dict(yaw=52,pel=(-6,9.4,0),fR=(17,6,14),fL=(23,6,-3),kR=(.1,1,.4),kL=(.2,1,-.2),pR=18,pL=18)
    de=[D(yaw=48,pel=(-6,30,0),fR=(-6,6,8),fL=(13,10,-6),pL=26,lean=-14,hyaw=6,hR=(-14,46,18),hL=(14,54,-14),eR=(-.9,.2,.3),eL=(.4,-.8,-.4),open='RL',face='shock',wind=(8,2,0)),D(**S,lean=10,hpitch=-8,hR=(-13,17,15),eR=(-1,.2,.3),hL=(19,27,-3),eL=(.4,.6,-.5),face='hurt',wind=(0,0,0)),D(**S,lean=6,hpitch=-2,hR=(-13,17,15),eR=(-1,.2,.3),hL=(16,56,-6),eL=(.8,-.5,-.4),towel='L',tw=((14,-6,3),(0,-9,0)),face='sad'),D(**S,lean=6,hpitch=-2,hR=(-13,17,15),eR=(-1,.2,.3),hL=(12,59,-6),eL=(.8,-.4,-.4),towel='L',tw=((14,2,3),(0,-9,0)),face='calm')]
    return [('Idle','up on his toes',idle,'9 9 9 9'),('Run','',rn,'6 6 6 6 6 6'),('Guard','',gd,'5 40'),('Warning 1','winds the right hand up',w1,'6 8 12'),('Attack 1','left, then everything behind the right',a1,'8 4 16 8 9'),('Warning 2','drops low',w2,'8 10 14'),('Attack 2','the uppercut that beat eleven towns',a2,'4 18 8 10'),('Shows off','after he lands one',fx,'12 30'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[2])],'hold'),('Staggered','hands on his knees',sg,'16 16'),('Defeated','sits down and waves his own towel',de,'10 14 12 12')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][1],R[3][2][2],R[4][2][0],R[4][2][2],R[5][2][2],R[6][2][1],R[7][2][1],R[8][2][0],R[10][2][0],R[11][2][3]],z=3,cols=6)
    else: import sheet; sheet.go('prizefighter','Prizefighter','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the vest stripes shimmer a little between drawings.',move=-2.2,fx=470)
