"""Ashen Claw: a masked martial artist with long steel claws and a scarf that does half the work of looking fast."""
from folk2 import *
import sys
GI=cloth('100c10 201820 362a34 504050 746070',.05,4); VEST=cloth('36060c 660c16 9e1a20 d03c2c f47050',.05,6); SCARF=cloth('8a8070 bcb4a0 e4decc fbf8ee',.04,2); WRAP=cloth('3a2a14 5e4624 82683a a88c54 d0b478',.1,6); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); STL=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.9); MASK=Mat('8a8478 bcb6a8 e8e2d4 fffcf2',gloss=.4); RED=Mat('8a0e14 d0242c ff5a4c',bias=.1); DARK=Mat('05050a 0b0b12 14141e'); HAIR=Mat('05050c 10101c 202032 34344c 505070',gloss=.4); TRIM=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.6,bias=.06)
class Claw(Big):
    k=1.04; sk='tan'; coat=GI; sleeve=None; cuff=LTH; pant=GI; boot=Mat('0c0b10 17151d 26232f 393545 55506a'); bootcuff=WRAP; belt=SCARF; buckle=SCARF; chest=(6.4,8.0,8.8); waist=(5.0,6.8,6.0); hw=.95; bw=.9; nk=1.0; ar=1.04; lr=.95; hs=2.5; bs=.95; glove=LTH; loose=.98; brow=(20,20,30); eye=(150,40,30); lip=(150,80,70); tail=None; bstrap=False; bare=True; capsl=True
    def __init__(s): super().__init__(); d=1.05; s.hipw=4.6; s.shw=8.8; s.shy=22.4*d; s.thigh=19.0*d; s.shin=18.0*d; s.ua=12.8*d; s.fa=12.8*d; s.neck=(1.8,34.2*d,0)
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); n.ell(sh,3.8,VEST,2,g); n.cone(sh,el,3.5,2.9,s.skin,2,g); n.ell(sh*.45+el*.55,3.6,s.skin,2,g); n.cone(el,w,3.2,2.4,s.skin,1.4,g); n.cone(el*.7+w*.3,w-(w-el)*.04,3.5,2.9,WRAP,.5); hand(n,w,nrm(w-el),LTH,r=s.hs,open=False)
        if q.get('claws',1):
            a=nrm(A(*q.get('cl'+('R' if side>0 else 'L'),tuple(nrm(w-el))))); up=nrm(np.cross(a,A(0,0,1))); up=up if up[1]>0 else -up
            n.S.layer='weapon'; n.cone(w-a*1.0,w+a*2.0,3.0,2.8,STL,.5)
            for o_,z in((2.0,-1.0),(0,.6),(-2.0,2.0)):
                p=w+a*2+up*o_+A(0,0,z); n.curve([p,p+a*7+up*.9,p+a*13.6-up*1.2],.95,.2,STL,8)
            n.S.layer='body'
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        g=H.grp(); H.ell((-2.0,2.4,0),(6.8,5.6,6.8),HAIR,1.4,g); H.chain([(-4,6.4,0),A(-9.6,9.6,0)+wd*.3,A(-14.6,6.0,0)+wd*.7,A(-17.4,-1.0,0)+wd],[2.6,3.2,2.4,.5],HAIR,.9,g); H.ring((-4.6,6.4,0),(1,-.4,0),2.6,.9,RED)
        [H.chain([(3.0,5.2,3.4*z),A(7.0,3.2,5.0*z),A(6.6,-.6,6.2*z)+wd*.2],[1.4,1.0,.3],HAIR,.4) for z in(1,-1)]
        if q.get('mask',1): s.mask(H.at((5.2,-1.4,0),rz(q.get('mtip',0))))
    def mask(s,f):
        g=f.grp(); f.ell((1.6,0,0),(2.9,5.6,5.2),MASK,.6,g); [f.ell((3.6,1.6,z),(1.3,.9,1.6),DARK,0) for z in(-2.0,2.0)]; [f.chain([(3.4,3.4,z),(4.2,.0,z*1.3),(3.8,-3.2,z*.8)],[.6,.5,.3],RED,.2) for z in(-2.2,2.2)]; f.ell((4.4,-3.2,0),(.6,.5,1.8),DARK,0)
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((0,19*k,0),(7.0,8.2,9.0),VEST,1.4,g); B.curve([(4.0,28*k,-4.6),(7.6,21*k,0),(5.0,11*k,4)],.9,.9,TRIM,8); B.curve([(4.0,28*k,4.6),(7.6,21*k,0),(5.0,11*k,-4)],.9,.9,TRIM,8)
        t=A(*q['wind']); wd=B.R.T@t; g2=B.grp(); B.ring((1.4,29.6*k,0),(.18,1,0),4.6,2.2,SCARF,1.0,1.0,g2) if False else B.ring((1.4,29.4*k,0),(.18,1,0),4.4,2.1,SCARF,1.1,1.0)
        fl=q.get('fl',0)
        for z,ph,L in((2.6,0,1.0),(-3.4,2.2,.82)):
            p=[A(-3.0,29*k,z),A(-10*L,29*k+math.sin(ph+fl)*3,z*1.3)+wd*.5,A(-18*L,27*k+math.sin(ph+fl+1.6)*4.6,z*1.7)+wd*1.0,A(-26*L,28*k+math.sin(ph+fl+3.2)*5,z*2)+wd*1.6]; B.chain(p,[2.6,2.3,1.9,.9],SCARF,.8)
        o=q['belt']; w=o.R.T@t; o.chain([(6.0,0,2),A(8.4,-5,2.6)+w*.4,A(8.6,-11,3)+w*.9],[1.9,1.6,.9],SCARF,.5)
        for dx,sg in((-6.4,-1),):
            G=np.zeros((3,4,3))
            for i in range(3):
                for j in range(4): G[i,j]=A(dx+sg*i*1.4,-i*6.0,(j-1.5)*3.8*(1+.1*i))+w*.16*i
            o.sheet(G,.8,VEST,.5)
    def extra(s,n,q):
        if q.get('loose_mask'): c,a=q['loose_mask']; s.mask(n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)))
        if q.get('loose_claw'):
            for c,a in q['loose_claw']:
                f=n.at(A(*c)*s.k+A(q['x'],0,0),rz(a)); f.cone((-3,0,0),(1,0,0),3.0,2.8,STL,.5); [f.curve([(1,y,z),(8,y+.6,z),(14,y-1,z)],.95,.2,STL,8) for y,z in((1.6,-1),(0,.6),(-1.6,2))]
M=Claw(); C=dict(size=(360,240),foot=(172,22)); D=shooter(M,C); FT=dict(fR=(-16,6,10),fL=(16,6,-10))
def rows():
    I=lambda b=0,**k:D(**{**dict(pel=(-2,30-b*1.2,0),yaw=44,**FT,lean=16+b,twist=8,hyaw=2,hpitch=8,hR=(2,44+b,18),eR=(-1,-.5,.5),hL=(21,48+b*1.4,-8),eL=(-.1,-1,-.6),clR=(1,.12,0),clL=(.9,.44,0),wind=(-3-b,0,0),fl=b*2.4),**k})
    idle=[I(0),I(.8),I(1.3),I(.6)]
    run=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(wpn=None,pel=(2,29+dy*1.6,0),lean=40,hyaw=8,hpitch=30,hR=(-13-6*sw,38+abs(sw)*3,17),eR=(-.9,.2,.6),hL=(-9+6*sw,40+abs(sw)*3,-16),eL=(-.9,.2,-.6),clR=(-.97,-.2,0),clL=(-.97,-.1,0),wind=(-13,2+2*(i%2),0),fl=i*1.05); run.append(D(**p))
    w1=[I(0,hR=(-6,42,19),clR=(.98,.2,0),twist=22,pel=(-5,29,0)),I(0,hR=(-13,44,19),clR=(1,0,0),twist=36,lean=14,hyaw=0,hL=(23,50,-7),face='angry',pel=(-7,28,0)),I(0,hR=(-17,46,18),clR=(.99,-.1,0),twist=46,lean=10,hyaw=-2,hL=(24,54,-6),face='angry',pel=(-9,27,0),wind=(2,0,0))]
    S1=dict(yaw=42,fR=(-22,8,10),fL=(25,6,-10),pR=-24,hyaw=4)
    a1=[D(pel=(6,28,0),**S1,lean=24,twist=-22,hR=(30,48,10),eR=(-.3,-.3,1),clR=(1,.05,0),hL=(0,42,-16),eL=(-.8,-.3,-.6),clL=(.9,.3,0),face='shout',wind=(-13,6,0),fl=1),D(pel=(11,27,0),**S1,lean=30,twist=-44,hR=(34,48,9),eR=(-.3,-.1,1),clR=(1,0,0),hL=(-10,50,-12),eL=(-.6,.2,-.9),clL=(-.9,.3,0),face='shout',wind=(-15,7,0),fl=2.4),D(pel=(13,28,0),**S1,lean=28,twist=22,hR=(4,44,19),eR=(-1,-.2,.5),clR=(.4,-.9,0),hL=(36,54,-6),eL=(-.2,-1,-.6),clL=(1,.1,0),face='shout',wind=(-14,4,0),fl=4),I(.5)]
    w2=[I(0,pel=(-6,23,0),lean=28,hR=(-8,30,20),clR=(-.3,-.95,0),hL=(16,28,-10),clL=(.5,-.86,0),fl=1),I(0,pel=(-7,19,0),lean=34,hR=(-12,30,20),clR=(-.7,-.7,0),hL=(14,22,-10),clL=(.7,-.7,0),face='angry',fl=3,hpitch=20),I(0,pel=(-8,17,0),lean=38,hR=(-15,34,20),clR=(-.9,-.45,0),hL=(12,20,-10),clL=(.8,-.6,0),face='angry',fl=5,hpitch=26,wind=(-1,5,0))]
    a2=[D(pel=(4,44,0),yaw=42,fR=(-10,24,10),fL=(16,30,-10),pR=-40,lean=8,hyaw=4,hR=(20,60,14),eR=(-.4,-.8,.8),clR=(.6,.8,0),hL=(14,50,-10),eL=(-.3,-1,-.6),clL=(.8,.6,0),face='shout',wind=(-4,-10,0),fl=1),D(pel=(6,58,0),yaw=42,fR=(-8,40,10),fL=(14,44,-10),pR=-46,pL=-20,lean=-14,hyaw=4,hR=(16,88,13),eR=(.2,-.6,1),clR=(.15,1,0),hL=(-4,56,-14),eL=(-.8,-.4,-.6),clL=(-.8,-.5,0),face='shout',wind=(-2,-14,0),fl=3),D(pel=(10,50,0),yaw=42,fR=(-12,38,10),fL=(14,34,-10),pR=-44,pL=10,lean=30,twist=-20,hyaw=4,hpitch=20,hR=(34,46,11),eR=(-.3,.2,1),clR=(.8,-.6,0),hL=(26,48,-8),eL=(-.3,-.6,-.8),clL=(.8,-.6,0),face='shout',wind=(-8,9,0),fl=5),I(0,pel=(2,20,0),lean=34,hR=(22,18,16),clR=(.95,-.3,0),hL=(18,26,-10),clL=(.9,-.4,0),fl=2)]
    ht=[D(**{**hits()[0],'pel':(-6,32,0),'wpn':None,'hR':(-4,52,22),'hL':(10,64,-14),'clR':(-.3,.95,0),'clL':(.7,.7,0),'mtip':16,'fR':(-16,6,10),'fL':(10,10,-10),'fl':2}),D(**{**hits()[1],'pel':(-3,28,0),'wpn':None,'lean':34,'clR':(.5,-.86,0),'clL':(.5,-.86,0),'hR':(10,34,16),'hL':(14,36,-4)})]
    sg=[D(pel=(-3,25-b,0),yaw=42,**FT,lean=28+b*2,hyaw=8,hpitch=-6-b*3,hR=(15,22-b,19),eR=(-.6,-.3,.9),hL=(14,32-b,-6),eL=(.2,-.9,-.6),clR=(.75,-.66,0),clL=(.8,-.6,0),face='hurt',wind=(-1,0,0),fl=b) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-4,11,0),fR=(17,6,15),fL=(19,6,-9),kR=(.2,1,.6),kL=(.3,1,-.5),pR=14,pL=14,claws=0)
    LC=[((26,3,14),0),((34,3,-12),8)]
    de=[D(pel=(-5,29,0),yaw=44,fR=(-10,6,10),fL=(13,11,-10),pL=20,lean=-14,hR=(-8,60,20),hL=(18,58,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),face='shock',claws=0,mask=0,loose_mask=((20,82,4),40),loose_claw=[((-22,66,14),60),((28,56,-14),-20)],wind=(5,2,0),fl=2),D(**S,lean=10,hR=(12,24,14),hL=(14,26,-9),face='sad',hpitch=-16,mask=0,loose_mask=((30,5,8),-70),loose_claw=LC),D(**S,lean=4,hR=(10,38,4),hL=(10,38,-2),eR=(-.3,-.8,.9),eL=(.3,-.8,-.9),face='shut',mask=0,loose_mask=((30,5,8),-70),loose_claw=LC),D(**S,lean=38,hR=(10,40,4),hL=(10,40,-2),eR=(-.3,-.8,.9),eL=(.3,-.8,-.9),face='shut',hpitch=-6,mask=0,loose_mask=((30,5,8),-70),loose_claw=LC)]
    return [('Idle','',idle,'10 10 10 10'),('Run','claws trailing',run,'6 6 6 6 6 6'),('Warning 1','draws one claw far back',w1,'8 8 12'),('Attack 1','double slash',a1,'3 6 14 12'),('Warning 2','sinks low',w2,'8 8 16'),('Attack 2','rising leap and dive',a2,'4 10 8 20'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','takes off the mask and bows',de,'10 18 14 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('ashen-claw','Ashen Claw','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='slash trails are a separate effect still to draw.',move=-2.0,fx=480)
