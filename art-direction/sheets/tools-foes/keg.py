"""Keg Smuggler: a broad, unbothered woman who moves untaxed cider at night. Swings the keg, rolls the keg, sells you the keg."""
from folk2 import *
import sys
JER=cloth('0c1c2c 183250 284c74 3e6a98 648ebc',.14,7); SKT=cloth('2a1c10 463020 644830 86663e aa8a5a',.08,5); SCF=cloth('3a0a0c 66141a 9a2426 cc4438 f27a5a',.06,3); APR=cloth('4a4634 6e6a52 969072 c0ba96',.07,9); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); WD=Mat('28140a 4a2810 70421c 96622e bc8a4a',gloss=.3); HOOP=Mat('10141a 242c34 424e58 667480',gloss=.5); HAIR=Mat('2a1a10 46301e 66482e 8c6a46'); END=Mat('5a3c1c 80582a a87c40 caa060')
def keg(f,s=1.):
    """axis along x"""
    g=f.grp(); f.cone((-8*s,0,0),(0,0,0),7.0*s,8.8*s,WD,.6,g); f.cone((0,0,0),(8*s,0,0),8.8*s,7.0*s,WD,.6,g)
    for x,r in((-7.4,7.3),(-3.6,8.5),(3.6,8.5),(7.4,7.3)): f.ring((x*s,0,0),(1,0,0),r*s,.8*s,HOOP)
    [f.disc((x*s,0,0),(1,0,0),5.8*s,1.6*s,END,.4) for x in(-13.4,13.4)]
    f.ell((0,8.8*s,0),(1.6*s,1.0*s,1.6*s),LTH)
class Smug(Big):
    k=.98; sk='tan'; coat=JER; sleeve=JER; cuff=None; pant=SKT; boot=Mat('100b09 1f1510 33241a 4c3726 6a5038'); bootcuff=LTH; belt=LTH; buckle=BRASS; chest=(7.8,8.6,10.2); waist=(7.2,8.4,9.2); hw=1.14; bw=1.1; belly=.8; nk=1.2; ar=1.2; lr=1.12; hs=3.0; bs=1.1; glove=None; loose=1.1; brow=(80,50,30); eye=(60,70,80); lip=(170,70,60); tail=(SKT,17,20,340,3.4,7.8,9.4,6,17,.8,.6); bstrap=True; bare=False
    def __init__(s): super().__init__(); d=.99; s.hipw=5.4; s.shw=10.4; s.shy=22.4*d; s.thigh=17.0*d; s.shin=16.0*d; s.ua=12.8*d; s.fa=12.4*d; s.neck=(2.2,33.6*d,0)
    def armgear(s,n,sh,el,w,side,B,q): n.ring(el*.75+w*.25,nrm(w-el),3.9,1.2,JER); n.cone(el*.7+w*.3,w-nrm(w-el)*1.6,3.2,2.8,s.skin,.5)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind']); g=H.grp(); H.ell((-2.4,1.0,0),(6.4,6.4,6.8),HAIR,1.4,g); H.ell((-7.4,-1.6,0),(3.6,3.4,4.0),HAIR,1.0)
        if not q.get('scarf',1): H.ell((-1,3.8,0),(6.6,5.0,6.4),HAIR,1.4); return
        g2=H.grp(); H.ell((-1.2,3.8,0),(7.2,4.8,7.0),SCF,1.2,g2); H.ring((.0,3.0,0),(-.3,1,0),6.8,.9,SCF); H.ell((-6.4,3.4,0),(2.2,2.2,2.6),SCF,.6)
        [H.chain([(-7,3,z*.4),A(-10.6,0,z*2.4)+wd*.35,A(-12,-5,z*3)+wd*.7],[2.0,1.6,.3],SCF,.6) for z in(1,-1)]
        [H.ring((-.6,-2.6,6.6*z),(0,0,1),1.4,.45,BRASS) for z in(1,-1)]
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((3.4,7*k,0),(7.2,8.6,8.4),APR,1.2,g); B.ring((1.2,28.4*k,0),(.14,1,0),4.4,1.7,SCF,1.1,1.0)
        o=q['belt']; o.ring((3.0,-4.4,10.0),(.1,0,1),2.6,.8,HOOP); o.cone((6.0,-4.4,10.2),(10.4,-5.6,10.2),.9,1.2,BRASS,.3)
    def extra(s,n,q):
        if q.get('keg'):
            off,a,yw=q['keg']; L=q.get('at','L'); c=(q['wL']+q['wR'])/2 if L=='B' else q['w'+L]; keg(n.at(c+A(*off),ry(yw)@rz(a)))
        if q.get('floor'):
            c,a,yw=q['floor']; keg(n.at(A(*c)*s.k+A(q['x'],0,0),ry(yw)@rz(a)))
        if q.get('coin'): n.disc(q['wL']+A(1,4,1),(.2,0,1),2.6,1.0,BRASS,.4)
M=Smug(); C=dict(size=(340,230),foot=(162,22)); D=shooter(M,C); FT=dict(fR=(-13,6,9),fL=(13,6,-9))
def rows():
    SH=dict(hL=(-1,61,-13),eL=(.3,-.9,-.8),keg=((-7,8,-3),14,-25),at='L')
    I=lambda b=0,**k:D(**{**dict(pel=(-1,31.6-b*.7,0),yaw=42,**FT,lean=4+b,twist=0,hyaw=10,hR=(2,32+b*.5,17),eR=(-1,0,.6),wind=(-1-b*.4,0,0),face='grin',wpn=None),**SH,**k})
    idle=[I(0),I(.8),I(1.3,hyaw=40,face='shut'),I(.5,hR=(17,48,12),open='R',face='happy')]
    walk=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,31.4+dy*.8,0),lean=8,hyaw=10,wpn=None,hL=(-1,61+dy,-13),eL=SH['eL'],keg=((-7,8,-3),14+4*sw,-25),at='L',hR=(3+14*sw,32+abs(sw)*3,17),eR=(-.8,-.6,.5),wind=(-5,1+i%2,0),face='grin'); walk.append(D(**p))
    T=lambda h,hl,off,a,**k:I(0,**{**dict(hR=h,hL=hl,at='B',keg=(off,a,-15),eR=(-.5,-.7,.9),eL=(-.3,-.8,-.9),face='angry'),**k})
    w1=[T((8,46,13),(12,46,-11),(2,2,0),0,lean=2,twist=10),T((-8,50,17),(4,52,-6),(-5,2,1),20,lean=-4,twist=30,hyaw=4),T((-14,52,18),(0,54,-2),(-8,2,1),30,lean=-10,twist=42,hyaw=2,face='shout')]
    S1=dict(yaw=42,fR=(-19,8,9),fL=(23,6,-9),pR=-26,hyaw=4,face='shout')
    a1=[T((4,66,16),(16,66,-6),(-2,4,1),10,pel=(1,33,0),lean=6,twist=6,fL=(16,9,-9),pR=-16),T((26,44,11),(32,46,-8),(6,0,1),-20,pel=(8,27,0),lean=22,twist=-26,fR=S1['fR'],fL=S1['fL'],pR=-26),T((20,36,0),(24,48,-14),(4,0,2),-44,pel=(8,27,0),lean=28,twist=-40,fR=S1['fR'],fL=S1['fL'],pR=-24,face='grin'),I(.5)]
    R=dict(keg=None,open='',face='grin')
    G=lambda pel,hR,hL,c,a,**k:I(0,**{**dict(pel=pel,hR=hR,hL=hL,floor=(c,a,70),eR=(-.6,-.3,.9),eL=(-.5,-.4,-.9)),**R,**k})
    w2=[G((-4,24,0),(12,22,13),(16,22,-9),(20,9,2),0,lean=34,hpitch=14),G((-8,22,0),(2,22,13),(6,22,-9),(10,9,2),50,lean=38,hpitch=18),G((-12,22,0),(-7,22,13),(-3,22,-9),(1,9,2),100,lean=36,hpitch=18,face='angry')]
    a2=[G((0,23,0),(18,20,13),(22,20,-9),(27,9,2),-20,lean=40,fL=(18,6,-9),fR=(-17,8,9),pR=-24,face='shout'),G((8,25,0),(32,32,13),(34,32,-9),(52,9,2),-150,lean=34,fL=(22,6,-9),fR=(-15,8,9),pR=-28,face='shout',open='RL'),G((6,28,0),(16,52,17),(18,40,-12),(74,9,2),-290,lean=14,fL=(20,6,-9),fR=(-14,7,9),open='R'),G((0,31,0),(12,32,15),(14,34,-11),(88,9,2),-380,lean=4)]
    ht=[D(**{**hits()[0],'pel':(-6,31,0),'wpn':None,'hR':(-4,54,22),'hL':(8,62,-15),'floor':((-30,48,10),40,30)}),D(**{**hits()[1],'pel':(-3,28,0),'lean':32,'wpn':None,'hR':(12,34,16),'hL':(14,34,-4),'floor':((-26,9,6),0,70)})]
    sg=[D(pel=(-2,27-b,0),yaw=40,**FT,lean=24+b*3,hyaw=8,hpitch=-8-b*3,hR=(16,26-b,18),eR=(-.6,-.3,.9),hL=(19,26-b,-6),eL=(.1,-.9,-.7),wpn=None,face='hurt',floor=((27,9,6),0,70),wind=(-1,0,0)) for b in(0,1.4)]
    S=dict(yaw=44,pel=(-10,19,0),fR=(14,6,13),fL=(16,6,-9),kR=(.4,1,.4),kL=(.5,1,-.3),wpn=None,floor=((-10,8,0),0,70),lean=-4)
    de=[D(pel=(-5,28,0),yaw=44,fR=(-10,6,9),fL=(12,10,-9),pL=20,lean=-14,hR=(-6,58,21),hL=(18,56,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=None,scarf=0,floor=((24,52,-4),30,40),wind=(5,2,0)),D(**S,hR=(2,28,17),hL=(6,28,-11),eR=(-.6,-.5,.7),eL=(-.3,-.7,-.7),face='sad',hpitch=-10),D(**S,hR=(2,26,17),hL=(12,44,-6),eR=(-.6,-.5,.7),eL=(.1,-1,-.6),open='L',face='happy',hpitch=4),D(**S,hR=(2,26,17),hL=(17,46,-4),eR=(-.6,-.5,.7),eL=(.1,-1,-.6),open='L',face='grin',hpitch=6,coin=1)]
    return [('Idle','keg on her shoulder',idle,'18 14 26 16'),('Walk','',walk,'10 10 10 10 10 10'),('Warning 1','swings the keg back',w1,'9 10 16'),('Attack 1','swings it through',a1,'4 18 16 14'),('Warning 2','sets it down and draws it back',w2,'10 10 18'),('Attack 2','bowls it at you',a2,'4 10 14 16'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','out of puff',sg,'18 18'),('Defeated','sits on the keg and names a price',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('keg-smuggler','Keg Smuggler','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the keg is very simple wood.',move=-1.3,fx=480)
