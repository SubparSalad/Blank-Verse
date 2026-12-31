"""The Anchorman: a pirate the size of a boathouse. The ship sank; he kept the anchor and swings it on its chain."""
from folk2 import *
import sys
NAVY=cloth('10142a 1c2648 32406e 505f94 7e8cba',.07,3); SAIL=cloth('5a5042 8e8068 c4b492 e6d8b6 fbf2d8',.09,5); ORG=cloth('5a2008 94400e d06a1c f0963c ffc67c',.05,2); BRD=Mat('16140f 2c2a24 48453c 6c685a 98937e',pat=lambda l,q,n:l+(noise(q*np.array((1,.4,1)),.8,6)-.5)*.45); ANC=Mat('0c1014 1c242c 344048 566670 8a9ca2 d0dcda',gloss=.45,pat=lambda l,q,n:(l+(fbm(q,.2,4)-.5)*.35,[((fbm(q,.17,8)>.66),RUST)])); RUST=Mat('3a160a 6c2c12 a04a1e c8703a'); CHN=Mat('14181c 2c343a 525e64 8c9a9c c8d2ce',gloss=.4); TAT='2c4a66'
def strpant(l,q,n): return l,[(((np.arctan2(q[:,2],q[:,0])*3.2)%2)<.9,SAIL)]
class Anchor(Big):
    k=1.22; sk='tan'; coat=None; sleeve=None; bare=True; pant=SAIL; belt=ORG; buckle=ORG; chest=(10.4,11.6,13.4); waist=(12.4,11.4,12.4); hw=1.45; bw=1.36; belly=2.4; nk=1.8; ar=1.6; lr=1.28; hs=3.7; glove=None; cuff=ORG; brow=(26,24,20); eye=(60,44,30); lip=(140,54,44); bs=1.2; loose=1.1; tail=None
    def __init__(s): super().__init__(); s.coat=s.skin; d=1.22; s.hipw=6.4; s.shw=13.6; s.shy=23.2*d; s.thigh=17.0*d; s.shin=16.0*d; s.ua=13.0*d; s.fa=13.4*d; s.neck=(5.0,33.0*d,0)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        # wide sailcloth trousers cut off at the shin, bare feet, a rope anklet
        g=n.grp(); w=s.lr; n.cone(hip,kn,6.2*w,5.6*w,SAIL,2.2,g); n.cone(kn,ank+(kn-ank)*.46,5.6*w,6.6*w,SAIL,2.2,g); n.cone(ank+(kn-ank)*.50,ank+(kn-ank)*.40,6.9*w,6.7*w,NAVY,.4); g=n.grp(); n.cone(ank+(kn-ank)*.46,ank,3.9*w,3.2*w,s.skin,1,g); F=footframe(n,ank,toe,pitch); F.ell((2.4,-2.2,0),(8.0,3.8,4.8),s.skin,1.6,g); [F.ell((9.6-abs(i)*.7,-3.3,i*1.9),(2.0,1.6,1.25),s.skin,.3) for i in(-2,-1,0,1,2)]; n.cone(ank+(kn-ank)*.10,ank+(kn-ank)*.17,4.0*w,4.0*w,ROPE)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind']); g=H.grp(); H.ell((-1.0,1.6,0),(6.6,6.8,6.7),s.facem,1.2,g); H.ell((-3.0,-3.6,0),(5.6,4.0,6.8),s.skin,1.6,g)
        f=H.at((-.4,3.2,0),rz(-6)); g=f.grp(); f.ell((-.4,1.0,0),(7.2,5.6,7.2),ORG,1,g); f.ring((0,-.6,0),(.05,1,0),6.9,1.1,ORG,1,1.4,g); a=A(-7.0,-1.6,2.6); f.ell(a,1.9,ORG); f.chain([a,a+A(-4,-3.4,1)+wd*.35,a+A(-6,-8,1.4)+wd*.8],[1.6,2.0,.9],ORG,.6)
        beard(H,BRD,7.5,4); [H.chain([(6.4,-9.0,z),(7.4,-13.2,z*1.25),(6.6,-17.0,z*1.3)],[1.9,1.6,.9],BRD,.6) for z in(-2.8,2.8)]; [H.ell((7.2,-12.6,z*1.25),1.75,BRASS) for z in(-2.8,2.8)]; moustache(H,BRD,6.4,1.6,1.9); H.ring((-.2,-4.6,6.9),(.2,0,1),1.9,.55,BRASS); [H.box((6.2,2.0,2.8*z),(1.2,.8,2.2),.5,BRD) for z in(1,-1)]
    def gear(s,B,W,q):
        k=s.k; g=B.grp()
        # short open navy waistcoat over a bare belly
        for z in(1,-1): B.sheet([[(9.4*math.cos(a)*r+x0,y,z*(13.0*math.sin(a))*r) for a in np.radians(np.linspace(38,150,8))] for y,r,x0 in((30.0,.72,-.6),(26.0,1.00,0),(20.0,1.09,.2),(13.0,1.10,.9),(8,1.10,1.8))],.95,NAVY,.8,g); B.chain([(5.6,30,z*4.6),(8.6,24,z*7.8),(9.4,17,z*8.6),(10.2,9,z*9.6)],[1.1]*4,ORG,.4)
        B.sheet([[(-10.6*r,y,z) for z in(-7,-2.5,2.5,7)] for y,r in((29,.6),(22,1.02),(14,1.04),(8,1.0))],1.0,NAVY,.8,g)
        B.stamp((12.0,22,3),(1,.1,.3),['.c.','ccc','.c.','c.c'],{'c':TAT})
        o=q['belt']; wd=o.R.T@A(*q['wind']); dn=o.R.T@A(0,-1,0); o.ring((0,1.6,0),(0,1,0),9.3,1.9,ORG,1.1,.8,x=(0,0,1)); a=A(2.4,0,12.4); o.ell(a,2.6,ORG); [o.chain([a,a+dn*7+wd*.4+A(dx,0,1),a+dn*(15+dx)+wd*1.0+A(dx*2,0,1)],[1.7,2.5,1.6],ORG,.6) for dx in(-1.6,1.4)]
    def armgear(s,n,sh,el,w,side,B,q):
        a=nrm(w-el); 
        if side<0 or q.get('chainarm',1)==0: return
        [n.ring(el+(w-el)*t,a+A(.1*(-1)**i,0,0),4.7-.5*t,1.0,CHN) for i,t in enumerate((.36,.50,.64))]
        n.stamp(sh+A(.6,-2.2,6.2),(0,0,1),['.t.','ttt','.t.','t.t','.t.'],{'t':TAT})
    def weapon(s,n,q,g,d,u):
        """anchor: g is the ring, d runs down the shank to the crown"""
        f=n.at(g,frame(d,u)); L=36; f.ring((0,0,0),(0,0,1),4.2,1.35,ANC); f.cone((4,0,0),(L,0,0),2.7,3.5,ANC); g_=f.grp(); f.box((9.5,0,0),(1.9,12.4,1.9),.9,ANC); [f.ell((9.5,y,0),2.6,ANC) for y in(12.6,-12.6)]
        f.curve([(L-9,17.5,0),(L-1.5,14,0),(L+3,6.6,0),(L+4.2,0,0),(L+3,-6.6,0),(L-1.5,-14,0),(L-9,-17.5,0)],3.3,3.3,ANC,16,.8)
        for y in(1,-1): f.tri((L-15.5,20.5*y,0),(L-3.4,20.5*y,0),(L-8,10.6*y,0),2.0,ANC,.6)
        f.cone((L+3.4,0,0),(L+8.4,0,0),3.6,1.0,ANC)
    def extra(s,n,q):
        c=q.get('chain')
        if c is None: return
        P=[q['w'+p] if isinstance(p,str) else A(*p)*s.k+A(q['x'],0,0) for p in c]; P=np.array(spline(P,8) if len(P)>2 else np.linspace(P[0],P[1],14)); n.S.layer='weapon'
        seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; m=max(2,int(seg[-1]/3.7)); t=np.linspace(0,seg[-1],m+1); Q=np.stack([np.interp(t,seg,P[:,i]) for i in range(3)],1)
        for i in range(m): d=nrm(Q[i+1]-Q[i]); v=nrm(np.cross(d,A(0,0,1) if abs(d[2])<.9 else A(0,1,0))); ax=v if i%2 else np.cross(d,v); n.ring((Q[i]+Q[i+1])/2,ax,1.75,.72,CHN)
        n.S.layer='body'
M=Anchor(); C=dict(size=(344,230),foot=(172,22)); D=lambda **k:M.shot(k,**C); FT=dict(fR=(-14,6,9),fL=(13,6,-8)); E=dict(eR=(-.8,-.4,.6),eL=(.2,-1,-.4))
def rows():
    # carries the anchor over the near shoulder, crown behind
    def I(b=0,**k): return D(**{**dict(pel=(-2,33.5-b,0),yaw=44,**FT,lean=4,twist=4,hyaw=8,hR=(15,38-b*.5,20),eR=(-.7,-.5,.5),hL=(20,60-b,-13),eL=(.2,-1,-.3),wpn=('L',(-.82,.57,-.12),(.57,.82,0)),chain=[(21,60-b,-12),(26,44-b,-4),(23,33,10),'R'],wind=(-2-b,0,0)),**k})
    idle=[I(),I(.8),I(1.5),I(.7)]
    rn=[]
    for i in range(6): p=march(i,(15,46,1),(1,0,0)); dy=p['pel'][1]-36; sw=math.cos(i*math.pi/3); p.update(pel=(0,34+dy*.8,0),lean=10,wpn=('L',(-.82,.57+.04*sw,-.12),(.57,.82,0)),hL=(20,60+dy,-13),eL=(.2,-1,-.3),hR=(6-12*sw,40+2*abs(sw),20),eR=(-.8,-.6,.4),chain=[(21,60+dy,-12),(24-3*sw,42+dy,0),(14-6*sw,32,14),'R'],wind=(-9,2+i%2,0)); rn.append(D(**p))
    w1=[I(2,face='angry',lean=0),D(pel=(-5,35,0),yaw=44,**FT,lean=-8,twist=-74,hyaw=10,hR=(-1,71,4),hL=(-14,74,-6),eR=(.5,-.6,.6),eL=(-.7,-.3,-.4),wpn=((-6,73,-1),(-.82,-.56,-.1),(-.56,.82,0)),face='angry',wind=(3,1,0),chain=['L',(-10,62,8),(-4,54,12),'R']),D(pel=(-6,35.4,0),yaw=44,**{**FT,'fL':(13,10,-8)},pL=14,lean=-11,twist=-80,hyaw=10,hR=(-2,72,4),hL=(-15,74,-6),eR=(.5,-.6,.6),eL=(-.7,-.3,-.4),wpn=((-7,74,-1),(-.74,-.66,-.1),(-.66,.74,0)),face='angry',wind=(4,1,0),chain=['L',(-10,62,8),(-4,54,12),'R'])]
    a1=[D(pel=(1,35,0),yaw=44,fR=(-17,8,9),fL=(19,8,-8),pR=-18,lean=12,twist=-34,hyaw=6,hR=(10,78,6),hL=(8,82,-8),eR=(.4,-.5,.7),eL=(.3,-.6,-.7),wpn=((13,83,0),(.55,.83,0),(-.83,.55,0)),face='shout',wind=(-8,10,0),chain=['R',(3,66,10),(3,54,2),'L']),D(pel=(7,27,0),yaw=44,fR=(-20,8,9),fL=(23,6,-8),pR=-28,lean=38,twist=-10,hyaw=6,hR=(27,36,10),hL=(32,39,-6),eR=(-.3,-.2,.9),eL=(.5,-.7,-.5),wpn=((34,37,2),(.88,-.46,0),(.46,.88,0)),face='shout',wind=(-12,20,0),chain=['R',(20,26,18),(12,24,16),(6,34,16)]),D(pel=(6,27.6,0),yaw=44,fR=(-20,7,9),fL=(23,6,-8),pR=-24,lean=36,twist=-8,hyaw=6,hR=(26,36,10),hL=(31,39,-6),eR=(-.3,-.2,.9),eL=(.5,-.7,-.5),wpn=((33,37,2),(.88,-.47,0),(.47,.88,0)),face='angry',wind=(-6,8,0),chain=['R',(20,24,18),(12,21,16),(6,32,16)]),D(pel=(0,31,0),yaw=44,fR=(-17,6,9),fL=(17,6,-8),lean=20,twist=0,hyaw=6,hR=(17,45,14),hL=(24,48,-6),eR=(-.6,-.4,.7),eL=(.5,-.7,-.5),wpn=((24,47,6),(.86,.1,0),(-.1,.86,0)),chain=['R',(14,34,20),'L'])]
    # throw: whirls it overhead on the chain, lets it out, hauls it back
    def T(a,**k): x,y,z=math.cos(math.radians(a)),0,math.sin(math.radians(a)); r=26; return D(**{**dict(pel=(-3,34,0),yaw=48,**FT,lean=-2,twist=6,hyaw=0,hR=(4,88,10),eR=(-.6,-.3,.7),hL=(20,46,-14),eL=(-.2,-1,-.4),wpn=((4+x*r,95+3*z,6+z*r*.7),(x,.02,z*.7),(0,1,0)),chain=['R',(4+x*r*.5,93,8+z*r*.35),(4+x*r,95+3*z,6+z*r*.7)],face='angry',wind=(-2,1,0)),**k})
    w2=[T(200),T(290),T(20),T(110)]
    a2=[D(pel=(5,31,0),yaw=44,fR=(-18,7,9),fL=(20,6,-8),pR=-20,lean=22,twist=-30,hyaw=4,hR=(33,56,6),eR=(0,-1,.4),hL=(0,46,-18),eL=(-.7,-.5,-.4),wpn=((52,54,4),(1,-.06,0),(.06,1,0)),chain=['R',(43,53,5),(52,54,4)],face='shout',wind=(-14,6,0)),D(pel=(8,29,0),yaw=44,fR=(-19,7,9),fL=(22,6,-8),pR=-26,lean=27,twist=-34,hyaw=4,hR=(38,53,5),eR=(0,-1,.4),hL=(0,44,-18),eL=(-.7,-.5,-.4),wpn=((80,42,4),(.96,-.28,0),(.28,.96,0)),chain=['R',(58,51,5),(80,42,4)],face='shout',wind=(-10,8,0)),D(pel=(-1,31,0),yaw=44,fR=(-17,6,9),fL=(18,6,-8),lean=2,twist=16,hyaw=4,hR=(12,46,18),hL=(24,46,-4),eR=(-.8,.1,.5),eL=(.3,-1,-.4),wpn=((52,15,4),(.90,-.10,.3),(.1,1,0)),chain=['R','L',(40,28,2),(52,15,4)],face='angry',wind=(3,2,0)),I(1)]
    ht=[D(**{**hits()[0],'pel':(-6,33,0),'hR':(0,46,24),'hL':(12,66,-14),'wpn':('L',(-.60,.78,-.2),(.78,.6,0)),'chain':['L',(20,48,0),(12,34,16),'R']}),D(**{**hits()[1],'pel':(-3,31,0),'lean':28,'wpn':((13,33,18),(.35,-.93,.1),(1,.3,0)),'hR':(12,36,17),'chain':['R',(12,24,20),'L']})]
    sg=[D(yaw=44,hyaw=6,lean=26+b*2,pel=(-3,29-b,0),**FT,hR=(25,38,14),hL=(29,41,-2),eR=(-.5,-.3,.8),eL=(.5,-.6,-.4),wpn=((28,39.5,6),(.10,-1,0),(1,.1,0)),chain=['R',(18,20,22),(10,8,24),(-2,5,24)],hpitch=-14-b*3,face='hurt',wind=(-1,0,0)) for b in(0,1.6)]
    S=dict(yaw=50,pel=(-8,12,0),fR=(17,6,16),fL=(22,6,-6),kR=(.1,1,.5),kL=(.2,1,-.3)); FA=((36,5.2,10),(-.2,.02,1),(1,0,.2))
    de=[D(pel=(-6,32,0),yaw=46,fR=(-12,6,9),fL=(12,10,-8),pL=16,lean=-10,hR=(-8,56,24),hL=(18,58,-18),eR=(-.8,-.5,.4),eL=(.4,-.8,-.4),open='RL',face='shock',wpn=((32,30,12),(.7,-.7,.2),(.7,.7,0)),wind=(4,2,0)),D(**S,lean=16,hR=(8,24,22),hL=(21,28,-8),eR=(-.8,.4,.5),eL=(.4,.6,-.6),face='hurt',hpitch=-8,wpn=((34,31,6),(.16,-1,0),(1,.1,0))),D(**S,lean=10,hR=(11,45,10),hL=(13,45,-3),eR=(-.4,-1,.6),eL=(.5,-1,-.5),face='sad',hpitch=-14,wpn=((34,31,6),(.16,-1,0),(1,.1,0))),D(**S,lean=13,hR=(12,43.5,10),hL=(14,43.5,-3),eR=(-.4,-1,.6),eL=(.5,-1,-.5),face='hurt',hpitch=-20,wpn=((34,31,6),(.16,-1,0),(1,.1,0)))]
    return [('Idle','the anchor rides on his shoulder',idle,'16 16 16 16'),('Run','slow',rn,'9 9 9 9 9 9'),('Warning 1','swings it back, his back to us',w1,'8 12 18'),('Attack 1','drops anchor',a1,'5 24 12 14'),('Warning 2','whirls it overhead (loops)',w2,'6 6 6 6'),('Attack 2','throws it, then hauls it in',a2,'4 14 12 10'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','props himself on it',sg,'16 16'),('Defeated','sits down and has a good cry',de,'10 14 18 18')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][2],R[3][2][0],R[3][2][1],R[4][2][0],R[4][2][2],R[5][2][1],R[5][2][2],R[6][2][0],R[8][2][0],R[9][2][2]],z=3,cols=4)
    else: import sheet; sheet.go('anchorman','The Anchorman','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the chain is drawn slack by eye, not hung true.',move=-1.3,fx=500)
