"""The Doorman: a housebreaker who took the door as well and found he liked being behind it. Pot on his head, somebody's front door on his arm."""
from folk2 import *
import sys
def pdoor(l,q,n):
    y,z=q[:,1],q[:,2]; r=l+(noise(q*np.array((1,.16,1)),1.1,3)-.5)*.20; pl=groove(z,(-7.2,0,7.2),.5); pan=((np.abs(np.abs(z)-6.6)<4.4)&((np.abs(y-14)<9)|(np.abs(y+15)<9))); ed=pan&~((np.abs(np.abs(z)-6.6)<3.6)&((np.abs(y-14)<8.2)|(np.abs(y+15)<8.2))); f=n[:,0]>.5; chip=noise(q,.35,6)>.80
    return np.where(f&ed,r-.30,np.where(f&pan,r+.06,np.where((~f)&pl,r-.25,r))),[((n[:,0]<-.5)|chip,PLANK)]
PLANK=Mat('2a1a12 4c3220 755032 9c7348 c49c68',pat=lambda l,q,n:l+(noise(q*np.array((1,.14,1)),1.2,3)-.5)*.3-.22*groove(q[:,2],(-7.2,0,7.2),.5)); DOOR=Mat('10241e 1c4034 2e6450 4a8a6c 7cb48e b8dcb4',pat=pdoor,bias=.03,gloss=.15)
OCHR=cloth('4a2a10 7a4a1a a8702a d09a48 eec47c',.07,3); BRN=cloth('1a1210 32221a 503828 745440 987258',.08,5); LINEN_=cloth('6a6058 9c9080 ccc2ac ece6d2 fffcee',.05,4); POT=Mat('1c1a20 38343a 5e5658 8a807a b8aea0 e4dcc8',gloss=.4,bias=.02); MO=Mat('1c1210 3c2820 66483a 8c6a54'); REDS=cloth('4a1014 86201e b83a2c dc6a4a f4a684',.06,2)
class Doorman(Folk2):
    sk='fair'; coat=OCHR; sleeve=OCHR; cuff=LINEN_; pant=BRN; belt=STRAP; chest=(7.4,8.6,9.2); waist=(8.0,8.4,8.6); shw=9.4; ar=1.12; lr=1.05; hs=2.8; glove=None; tail=(OCHR,8,40,320,4,8.0,9.0,4); brow=(52,34,26); bs=1.08; loose=1.05
    def hat(s,H,q):
        moustache(H,MO,6.4,3.4,1.9); locksh(H,[((-4,1,5),(-.8,-1,.2),6,2.4),((-6,0,1),(-1,-.9,0),6,2.6),((-4,1,-5),(-.8,-1,-.2),6,2.4),((2,1,6),(-.2,-1,.2),4,1.6)],MO)
        f=H.at((-.6,2.6,0),rz(-7+q.get('hatt',0))@rx(5)); g=f.grp(); f.cone((0,1,0),(0,8.4,0),7.9,7.5,POT,.4,g); f.disc((0,8.8,0),(0,1,0),7.2,1.2,POT,.8,.8,g); f.ring((0,.6,0),(0,1,0),8.0,.9,POT); f.cone((-7.4,2.0,0),(-17,3.6,0),1.0,1.0,IRON); f.ell((-17.6,3.7,0),1.5,LEATHER); f.ell((3.4,6.0,6.4),(2.0,1.4,1.0),DARK)
    def gear(s,B,W,q):
        B.ell((3.6,24.6,0),(3.6,3.0,4.6),REDS,1); B.tri((6.2,25.4,3.4),(6.6,25,-3),(8.4,18.6,.6),1.0,REDS,.8); [B.ell((7.6,y,1.6),(.8,1.1,1.1),BRASS) for y in(16,11)]
        o=q['belt']; o.ring((3.4,-4.6,8.8),(.4,0,1),2.7,.6,BRASS); [o.cone((3.4+math.sin(a)*1.4,-6.8,9.2),(3.4+math.sin(a)*3.4,-11.4,9.6),.55,.5,m) for a,m in((-.7,BRASS),(0,IRON),(.7,BRASS))]
    def extra(s,n,q):
        if not q.get('door'): return
        c,up,nn=q['door']; up=nrm(A(*up)); nn=A(*nn); nn=nrm(nn-up*np.dot(nn,up)); F=n.at(A(*c)+A(q['x'],0,0),np.array([nn,up,np.cross(nn,up)]).T); g=n.grp(); n.S.layer='weapon'
        F.box((0,0,0),(1.7,30,14.4),.8,DOOR,0,g); [F.box((-2.2,y,0),(.8,2.2,13.4),.5,PLANK) for y in(18,-18)]
        for y in(20,-20): F.cone((0,y-3,-14.6),(0,y+3,-14.6),1.5,1.5,BRASS); F.box((1.9,y,-10),(.5,1.5,4.6),.4,IRON)
        F.ell((2.6,5.6,0),(1.6,2.4,2.4),BRASS); F.ring((3.4,2.2+q.get('kn',0),0),(1,-.2,0),2.9,.8,BRASS); F.ell((3.2,-1.0,11.4),1.9,BRASS); F.box((1.9,-3.6,0),(.5,1.5,4.2),.4,BRASS); F.box((2.3,-3.6,0),(.3,.7,3.4),.2,DARK); F.stamp((2.2,22,0),(1,0,0),['kkk','..k','.k.','.k.'],{'k':'f0c860'})
        if q.get('sock'):
            k=q['sock']; F.cone((1.6,-3.6,0),(8,-2.6,0),2.3,2.4,s.cuff); hand(n,F.P((10.4,-2.2,0)),F.D((1,.1,0)),s.skin,2.6); F.chain([(10.6,1.0,0),(11.4,8,2*k),(9.0,14,5*k),(5.4,15.6,8*k)],[1.6,2.5,2.7,1.7],WHITE,.8); F.chain([(9.0,14,5*k),(11,10,8.4*k),(9.4,7,11*k)],[2.3,2.0,1.0],WHITE,.6)
        n.S.layer='body'
def dr(c,up=(0,1,0),nn=(1,0,.62),y=(6,6),z=(9,-7),**k):
    """door pose plus both hands behind it"""
    u=nrm(A(*up)); m=A(*nn); m=nrm(m-u*np.dot(m,u)); w=np.cross(m,u); f=lambda y,z:tuple(A(*c)-m*3.6+u*y+w*z); return {**dict(door=(c,up,nn),hR=f(y[0],z[0]),hL=f(y[1],z[1]),eR=(-.8,-.6,.5),eL=(-.4,-.8,-.4)),**k}
C=dict(size=(236,170),foot=(94,20)); M=Doorman(); D=lambda **k:M.shot(k,**C)
def rows():
    S=dict(fR=(-14,6,7),fL=(9,6,-6)); I=lambda b=0,**k:D(**{**dict(pel=(-5,35-b,0),lean=8,twist=6,hyaw=16,wind=(-2,0,0),**S),**dr((21,31.4,-3),z=(8,-6),y=(4+b*.3,9)),**k})
    idle=[I(),I(.8),I(1.5,hyaw=8),I(.7)]
    rn=[D(**p) for p in runs(lambda i,s:dr((20,38+(i%3==2)*1.6-(i%3==1),-3),up=(-.14,1,0)),lean=12,hyaw=10,wind=(-9,2,0))]
    gd=[I(3,pel=(-5,31,0),lean=16,hpitch=-8,twist=2,hyaw=-6,**dr((23,31.4,3),nn=(1,0,.8),z=(6,-6),y=(8,14))),I(7,pel=(-6,25,0),lean=24,hpitch=-10,twist=0,hyaw=-10,face='hurt',fR=(-15,6,7),fL=(5,6,-6),**dr((24,31.4,5),nn=(1,0,.9),z=(6,-6),y=(-2,6)))]
    w1=[I(1,lean=2,pel=(-7,34,0),face='angry',**dr((17,34,-3),up=(-.16,1,0))),I(2,lean=-6,twist=18,pel=(-10,32,0),fR=(-20,6,7),face='angry',**dr((12,36,-2),up=(-.30,1,0))),I(2.4,lean=-8,twist=20,pel=(-11,31.4,0),fR=(-20,6,7),face='angry',**dr((11,36.6,-2),up=(-.34,1,0)))]
    a1=[D(pel=(0,33,0),fR=(-19,8,7),pR=-24,fL=(17,12,-6),pL=14,lean=22,face='shout',wind=(-12,5,0),hyaw=8,**dr((27,38,-3),up=(.06,1,0))),D(pel=(9,29,0),fR=(-21,8,7),pR=-34,fL=(25,6,-6),lean=34,face='shout',wind=(-18,10,0),hyaw=8,kn=5,**dr((41,37,-3),up=(.24,1,0),y=(3,3))),D(pel=(9,29,0),fR=(-21,7,7),pR=-28,fL=(25,6,-6),lean=33,face='angry',wind=(-8,5,0),hyaw=8,**dr((40.4,36.6,-3),up=(.20,1,0),y=(3,3))),D(pel=(2,33,0),fR=(-17,6,7),fL=(17,6,-6),lean=16,hyaw=12,**dr((28,34,-3)))]
    ov=lambda c,t,**k:dr(c,up=(math.cos(math.radians(t)),math.sin(math.radians(t)),0),nn=(math.sin(math.radians(t)),-math.cos(math.radians(t)),0),y=(0,-1),z=(9,-9),**k)
    def flat(c,t,z=(8,-8),y=(-22,-22),**k):
        """door lifted overhead or slammed down. t: angle of its top edge above level"""
        a=math.radians(t); up=A(math.cos(a),math.sin(a),0); nn=A(-math.sin(a),math.cos(a),0); f=lambda yy,zz:tuple(A(*c)+up*yy-nn*2.4+A(0,0,1)*zz); return {**dict(door=(c,tuple(up),tuple(nn)),hR=f(y[0],z[0]),hL=f(y[1],z[1])),**k}
    w2=[D(pel=(-5,32,0),lean=14,face='angry',hyaw=14,**S,**dr((18,36,-3),y=(-14,-14))),D(pel=(-5,37,0),lean=-6,face='angry',hyaw=14,hpitch=6,wind=(2,1,0),**S,**flat((2,88,0),14,y=(2,2),z=(13,-13),eR=(-.6,-.2,.8),eL=(.5,-.2,-.8))),D(pel=(-6,37,0),lean=-9,face='angry',hyaw=14,hpitch=6,wind=(3,1,0),fR=(-15,6,7),fL=(9,9,-6),pL=12,**flat((-1,88.6,0),20,y=(2,2),z=(13,-13),eR=(-.6,-.2,.8),eL=(.5,-.2,-.8)))]
    a2=[D(pel=(3,34,0),fR=(-18,8,7),pR=-20,fL=(18,7,-6),lean=20,face='shout',wind=(-10,12,0),hyaw=10,**flat((30,62,0),6,y=(-14,-14),z=(11,-11),eR=(-.3,-.7,.6),eL=(.2,-.8,-.5))),D(pel=(5,24,0),fR=(-19,8,7),pR=-30,fL=(16,6,-9),lean=50,face='shout',hpitch=14,wind=(-8,22,0),hyaw=10,**flat((50,4.4,0),0,y=(-27,-27),z=(9,-9),eR=(-.6,.6,.5),eL=(.3,.4,-.8))),D(pel=(4,25,0),fR=(-19,7,7),pR=-26,fL=(16,6,-9),lean=48,face='angry',hpitch=14,wind=(-4,8,0),hyaw=10,**flat((50,3.6,0),0,y=(-27,-27),z=(9,-9),eR=(-.6,.6,.5),eL=(.3,.4,-.8))),D(pel=(0,30,0),fR=(-16,6,7),fL=(15,6,-7),lean=26,hyaw=12,**dr((30,29,-3),up=(.42,1,0),y=(12,12)))]
    hit=[D(yaw=48,lean=-24,pel=(-9,35,0),fR=(-15,6,6),fL=(9,11,-5),pL=20,hR=(-4,58,24),eR=(-.8,-.5,.6),hpitch=-10,hatt=22,face='shock',wind=(12,3,0),door=((16,40,-14),(.34,1,-.1),(1,0,.3)),hL=(8,48,-15),eL=(.2,-.9,0)),D(yaw=42,hyaw=12,lean=34,pel=(-6,31,0),fR=(-15,6,6),fL=(10,6,-5),hpitch=-8,face='hurt',wind=(8,6,0),**dr((18,30,-3),up=(-.2,1,0),y=(-4,4)))]
    sg=[I(5,pel=(-7,29,0),lean=26,hpitch=-14,face='hurt',hatt=-10,**dr((17,31,-3),up=(-.24,1,0),y=(12,14))),I(6,pel=(-7,28,0),lean=30,hpitch=-18,face='hurt',hatt=-14,**dr((16.6,30.8,-3),up=(-.27,1,0),y=(10,12)))]
    K=dict(pel=(-5,20,0),fR=(-20,6,8),fL=(-17,6,-7),kR=(1,-.2,.3),kL=(1,-.2,-.2),pR=-55,pL=-55)
    de=[D(pel=(-6,32,0),lean=4,face='shock',hatt=10,wind=(3,2,0),**S,**dr((17,31.4,-2),y=(16,16))),D(lean=22,hpitch=-14,face='hurt',**K,**dr((23,31.4,4),nn=(1,0,.8),y=(-8,-4))),D(lean=24,hpitch=-12,face='sad',sock=1,**K,**dr((23,31.4,4),nn=(1,0,.8),y=(-8,-4))),D(lean=24,hpitch=-12,face='sad',sock=-1,**K,**dr((23,31.4,4),nn=(1,0,.8),y=(-8,-4)))]
    return [('Idle','minds the door',idle,'14 14 14 14'),('Run','door first',rn,'7 7 7 7 7 7'),('Guard','nobody home',gd,'5 40'),('Warning 1','draws the door back',w1,'6 8 12'),('Attack 1','slams the door in your face',a1,'4 16 8 9'),('Warning 2','lifts it over his head',w2,'8 10 14'),('Attack 2','lays it down flat, with you under it',a2,'4 20 10 12'),('Hit','high and low',hit,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','props himself on the door',sg,'16 16'),('Defeated','surrenders through the letter slot',de,'10 12 14 14')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][1],R[3][2][2],R[4][2][1],R[5][2][2],R[6][2][1],R[7][2][0],R[9][2][0],R[10][2][2]],z=3,cols=5)
    else: import sheet; sheet.go('doorman','The Doorman','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the panels on the door are painted flat.',move=-1.8,fx=470)
