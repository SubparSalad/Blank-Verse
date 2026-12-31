"""Iron Sellsword: a hired fighter in heavy plate with a tall shield, a broad sword and a plume bigger than they need."""
from folk2 import *
import sys
PL=Mat('141826 2a3450 48587c 7286ac b8cce8',gloss=.8); PLD=Mat('0e101a 1c2234 303a54 4a5878 6e80a4',gloss=.5); TRIM=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.6,bias=.06); CAPE=cloth('36060c 660c16 9e1a20 d03c2c f47050',.06,4); MAIL=cloth('1a1c22 2e323a 484e58 686f7a 8c949e',.3,11); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); STL=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.8); PLUME=cloth('4a0610 820e1c be2430 ea4c44 ff8a70',.2,6); DARK=Mat('05050a 0b0b12 14141e')
class Knight(Big):
    k=1.1; sk='fair'; coat=PL; sleeve=MAIL; cuff=PL; pant=MAIL; boot=PLD; bootcuff=PL; cap=PL; belt=LTH; buckle=TRIM; chest=(8.4,9.4,10.8); waist=(6.4,7.6,8.0); hw=1.08; bw=1.05; nk=1.2; ar=1.15; lr=1.12; hs=3.1; bs=1.2; glove=PLD; loose=1.0; brow=(60,40,30); eye=(60,80,120); lip=(150,80,70); tail=None; bstrap=True; bare=False
    def __init__(s): super().__init__(); d=1.1; s.hipw=5.2; s.shw=10.6; s.shy=23.0*d; s.thigh=18.4*d; s.shin=17.4*d; s.ua=13.2*d; s.fa=12.8*d; s.neck=(2.0,34.6*d,0)
    def leggear(s,n,hip,kn,ank,toe,side,q):
        n.ell(kn+toe*2.6,(3.6,4.2,4.0),PL,.8); n.cone(hip*.62+kn*.38+toe*.8,hip*.12+kn*.88+toe*.9,5.2,4.6,PL,.6); n.cone(kn*.82+ank*.18+toe*.6,kn*.22+ank*.78+toe*.6,4.9,4.1,PL,.6)
    def armgear(s,n,sh,el,w,side,B,q):
        g=n.grp(); n.ell(sh+A(0,1.6,0),(6.8,5.4,6.4),PL,1,g); n.ell(sh+A(0,-2.4,side*1.0),(5.6,2.6,5.4),PLD,.6,g); n.ell(sh+A(1.0,5.6,side*.6),(1.6,1.6,1.6),TRIM,.4,g); n.ell(el,3.8,PL,.6)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        if not q.get('helm',1):
            H.ell((-1.4,2.0,0),(6.8,5.6,6.6),Mat('2a1004 4a1e08 72340e 9a5018 c47a30'),2); moustache(H,Mat('2a1004 4a1e08 72340e 9a5018 c47a30'),5.6,1.2,1.3); return
        s.helm(H,q.get('visor',0),wd)
    def helm(s,f,up=0,wd=A(0,0,0)):
        g=f.grp(); f.ell((.4,1.2,0),(8.4,9.0,7.8),PL,1.2,g); f.ell((2.2,-4.6,0),(6.8,4.2,6.6),PL,1.6,g); f.chain([(8.4,4.4,0),(2,10.2,0),(-6,8.2,0)],[.8,1.0,.8],TRIM,.4,g)
        y=1.0+up*4.4; [f.box((8.6-abs(z)*.35,y,z),(.9,.75,1.5),.3,DARK) for z in(-3.2,0,3.2)]
        f.ring((.6,y+1.6,0),(.05,1,0),8.0,.55,TRIM); [f.ell((8.4,-4.6,z),(.6,1.6,.6),DARK) for z in(-2.0,.2,2.4)]
        t=[A(-.6,10.4,0),A(-4.6,15.6,0)+wd*.2,A(-11.6,15.0,0)+wd*.55,A(-16.4,8.6,0)+wd*.9]; f.chain(t,[2.2,3.6,3.4,1.0],PLUME,1.2)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((2.6,19*k,0),(6.6,8.0,9.0),PL,1.2,g); B.ring((.6,10.4*k,0),(0,1,0),8.2,1.0,LTH); B.ell((9.0,19.5*k,.5),(1.2,2.6,2.2),TRIM,.4)
        [B.ell((1.0,28.4*k,0),(5.6,2.4,6.8),PLD,.8,g)]
        wd=B.R.T@A(*q['wind']); G=np.zeros((5,9,3))
        for i in range(5):
            t=i/4
            for j in range(9): z=(j-4)*2.7*(1+t*.5); G[i,j]=A(-7.4-t*3-math.cos((j-4)*.5)*.4+math.sin(j*2.1)*t*1.4,27*k-t*34,z)+wd*(t**1.4)*1.1
        B.sheet(G,.8,CAPE,.6)
        o=q['belt']; skirt(o,q,PLD,9,30,330,3.0,7.4,8.8,4,13,.7,.4)
    def weapon(s,n,q,g,d,u):
        """broadsword: g grip, d along the blade"""
        f=n.at(g,frame(d,u)); f.cone((-5,0,0),(3,0,0),1.4,1.4,LTH); f.ell((-6.4,0,0),(2.2,2.2,2.0),TRIM); f.box((4,0,0),(1.1,6.4,1.7),.6,TRIM); f.cone((5.5,0,0),(34,0,0),3.3,2.7,STL,.6); f.cone((34,0,0),(41,0,0),2.7,.2,STL,1); f.chain([(6,0,1.6),(32,0,1.6)],[.6,.6],PLD,.2)
    def shield(s,f):
        g=f.grp(); f.box((0,0,0),(1.4,15.0,9.6),3.6,PL); f.box((1.2,0,0),(.6,12.4,7.2),2.6,CAPE); [f.chain([(2.1,y-4,-6.4),(2.1,y+2,0),(2.1,y-4,6.4)],[.9,.9,.9],TRIM,.2) for y in(-4,3)]; f.ell((2.8,9,0),(1.6,2.6,2.6),TRIM)
    def extra(s,n,q):
        if q.get('shield',1):
            c=q['wL']+A(*q.get('shoff',(1.6,-1,2.4))); s.shield(n.at(c,ry(q.get('face_',-34))@rz(q.get('shrz',0))))
        if q.get('loose_shield'): c,a,yw=q['loose_shield']; s.shield(n.at(A(*c)*s.k+A(q['x'],0,0),ry(yw)@rz(a)))
        if q.get('loose_helm'): c,a=q['loose_helm']; s.helm(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
M=Knight(); C=dict(size=(340,240),foot=(164,22)); D=shooter(M,C); FT=dict(fR=(-13,6,9),fL=(13,6,-9))
def rows():
    SW=dict(wpn=('R',(.35,.93,.05),(.93,-.35,0)),hR=(0,37,20),eR=(-1,-.2,.6))
    I=lambda b=0,**k:D(**{**dict(pel=(-1,33.6-b*.7,0),yaw=42,**FT,lean=3+b,twist=0,hyaw=6,hL=(19,38+b*.5,-9),eL=(-.2,-1,-.6),wind=(-2-b*.5,0,0)),**SW,**k})
    idle=[I(0),I(.8),I(1.3,visor=1,face='shut'),I(.6)]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,33.4+dy*.8,0),lean=8,hyaw=8,wpn=('R',(-.55,.83,.08),(.83,.55,0)),hR=(1,48+dy,19),eR=(-.8,-.5,.6),hL=(19,39+dy,-9),eL=(-.2,-1,-.6),wind=(-7,1+i%2,0)); walk.append(D(**p))
    w1=[I(0,hR=(-6,54,19),wpn=('R',(-.3,.95,0),(.95,.3,0)),twist=16,lean=-2,hL=(22,42,-8)),I(0,hR=(-10,66,18),wpn=('R',(-.82,.57,0),(.57,.82,0)),twist=32,hyaw=4,lean=-8,hL=(23,48,-8),wind=(2,0,0)),I(0,hR=(-12,70,16),wpn=('R',(-.98,.2,0),(.2,.98,0)),twist=40,hyaw=2,lean=-12,hL=(23,52,-8),eR=(-.9,.4,.6),wind=(4,1,0),pel=(-5,32,0))]
    S1=dict(yaw=42,fR=(-19,8,9),fL=(23,6,-9),pR=-26,hyaw=4)
    a1=[I(0,pel=(2,34,0),fL=(18,8,-9),pR=-16,hR=(12,78,12),wpn=('R',(.3,.95,0),(.95,-.3,0)),lean=8,twist=-4,eR=(0,-.3,1),hL=(8,44,-18),wind=(-7,3,0)),D(pel=(9,27,0),**S1,lean=30,twist=-30,hR=(33,42,11),eR=(-.3,0,1),wpn=('R',(.93,-.36,0),(.36,.93,0)),hL=(-6,46,-18),eL=(-.7,-.3,-.7),wind=(-13,10,0),face_=-55),D(pel=(9,26.4,0),**S1,lean=32,twist=-34,hR=(30,31,11),eR=(-.3,.1,1),wpn=('R',(.82,-.57,0),(.57,.82,0)),hL=(-6,44,-18),eL=(-.7,-.3,-.7),wind=(-8,7,0),face_=-55),I(.5)]
    B_=dict(yaw=42,hyaw=8,shoff=(3,0,3),face_=-10,hR=(-8,38,21),eR=(-1,-.2,.6),wpn=('R',(-.92,-.12,.1),(-.12,.99,0)))
    W=lambda pel,h,**k:D(**{**B_,**FT,**dict(pel=pel,hL=h,eL=(-.2,-1,-.6),lean=12),**k})
    w2=[W((-3,32,0),(22,44,-4)),W((-6,30,0),(19,46,-2),lean=18,fR=(-17,6,9)),W((-9,28,0),(16,47,-1),lean=22,twist=14,fR=(-19,9,9),pR=-20,wind=(3,0,0))]
    a2=[W((3,31,0),(27,46,-1),fR=(-17,12,9),fL=(18,8,-9),lean=22,pR=-24,wind=(-10,3,0)),W((11,31,0),(37,48,-1),fR=(-10,7,9),fL=(32,12,-9),lean=30,wind=(-16,5,0)),W((10,29,0),(35,45,-1),fR=(-14,6,9),fL=(28,6,-9),lean=24,wind=(-6,3,0)),I(.5,hL=(21,42,-8))]
    ht=[D(**{**hits()[0],'pel':(-6,34,0),'wpn':('R',(.3,.95,0),(.95,-.3,0)),'hR':(-4,52,24),'hL':(6,62,-16),'visor':1}),D(**{**hits()[1],'pel':(-3,31,0),'lean':28,'wpn':('R',(.7,-.7,0),(.7,.7,0)),'hL':(18,34,-6)})]
    sg=[D(pel=(-2,28-b,0),yaw=40,**FT,lean=20+b*2,hyaw=8,hpitch=-12-b*3,hR=(8,30-b,21),eR=(-.6,-.2,.9),hL=(20,30-b,-6),eL=(0,-1,-.7),wpn=('R',(.35,-.94,0),(.94,.35,0)),visor=1,face='hurt',wind=(-1,0,0),shoff=(2,-2,3),face_=-20) for b in(0,1.6)]
    S=dict(yaw=46,pel=(-4,14,0),fR=(18,6,16),fL=(8,6,-10),kR=(.3,1,.5),kL=(1,-.6,-.2),pL=-50,pR=12,wpn=None,shield=0)
    LS=((24,2,4),0,-20)
    de=[D(pel=(-5,30,0),yaw=44,fR=(-10,6,9),fL=(12,10,-9),pL=20,lean=-14,hR=(-8,60,22),hL=(18,58,-18),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((24,26,22),(.6,-.8,.2),(.8,.6,0)),shield=0,loose_shield=((26,48,-14),34,-30),wind=(5,2,0),visor=1),D(**S,lean=16,hR=(12,30,17),hL=(14,30,-11),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),hpitch=-16,visor=1),D(**S,lean=10,hR=(12,58,12),hL=(12,58,-10),eR=(.1,-.8,.9),eL=(.3,-.8,-.9),helm=0,loose_helm=((3,74,0),8),face='sad'),D(**S,lean=8,hR=(22,36,12),hL=(22,36,-6),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),helm=0,loose_helm=((29,34,3),0),face='sad',hpitch=2)]
    return [('Idle','raises the visor for some air',idle,'18 14 30 16'),('Walk','clanking',walk,'11 11 11 11 11 11'),('Warning 1','draws the sword back',w1,'10 12 18'),('Attack 1','cleaves',a1,'4 22 16 14'),('Warning 2','plants behind the shield',w2,'10 10 18'),('Attack 2','shield rush',a2,'6 10 16 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','guard down',sg,'18 18'),('Defeated','takes off the helmet and hands it over',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][2],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('iron-sellsword','Iron Sellsword','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the mail is a speckled surface, not rings.',move=-1.4,fx=480)
