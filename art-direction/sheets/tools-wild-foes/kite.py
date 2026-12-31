"""Kitetail: a cliff lizard with skin stretched between its feet in the shape of a kite, and a long tail tied with bows of skin. Rides the updraught over the Battle Line, swoops, and lashes with the tail."""
from wild import *
T_=[(7.,52.),(7.,52.)]  # where the two hands are, for the painted panels
CRMK=Mat('6a5440 a88c66 dcc698 f6ead0 fffdf2',bias=.04); RUST=Mat('3e1410 742618 b4482a de7c46 f8b884',bias=.03); DOT=Mat('14101c 221c30 3a3450 5a5478',bias=.0); TURQ=Mat('0c2a34 14505a 1f8084 4cb4ac 9ce0cc d8f8e4',bias=.0); SLATE=Mat('14161e 2a303c 465262 6e7e8c a0aeb4 d0d8d4',pat=lambda l,q,n:(l+(noise(q*[1,.6,1],.34,4)-.5)*.30,[(noise(q,.22,9)>.74,LICHK)]),bias=.0); LICHK=Mat('3c3c24 64643a 928e54 bcb47c',bias=-.12)
SKIN=Mat('1a2028 32424e 526c78 7c9aa0 aec8c2 dceadc',pat=lambda l,q,n:(l+(noise(q,.5,2)-.5)*.22-.14*(np.abs(((q[:,0]*.13)%1)-.5)>.40),[]),bias=.02); BELLY=Mat('5c4a3c 9a8264 ccb48a eedcb4 fff6dc',bias=.03); CLAW=Mat('1a1418 40343a 7a6a64 b8a898'); FLAG=Mat('5a2408 a04c10 e08824 fcc458 ffeca8',bias=.06)
SLB=Mat('14161e 2a303c 465262 6e7e8c a0aeb4 d0d8d4',bias=-.20); SLD=SLB.w(bias=-.34)
def pmem(l,q,n):
    u,w=q[:,0],q[:,2]; T=np.where(w>0,1,0); tu=np.where(w>0,T_[0][0],T_[1][0]); tw=np.where(w>0,T_[0][1],T_[1][1]); a=np.abs(w); line=6+(tu-6)*a/np.maximum(tw,6); under=n[:,1]<0; fr=u>line
    ang=np.degrees(np.arctan2(a,-(u-8))); rib=np.abs(((ang/17)%1)-.5)>.42; seam=np.abs(u-line)<1.1; L=l-.13*rib
    r=np.hypot((u-(line-11.5))*1.0,a-tw*.42); eye_=(r<8.2)&(tw>30); pup=(r<4.6)&(tw>30); edge=a>tw*.80
    back=[(~under,SLB),(~under&((rib)|(noise(q,.34,6)>.70)|(a>tw*.86)),SLD),(~under&(noise(q,.20,9)>.70),LICHK)]; L=np.where(under,L*.75+.27,L); return L,[(under&fr,CRMK),(under&fr&(np.abs(((a*.10)%1)-.5)>.36),RUST),(under&~fr&edge,RUST),(under&eye_,CRMK),(under&pup,DOT),(under&seam,RUST)]+back
MEM=TURQ.w(pat=pmem)
P0=dict(x=0,y=78,pitch=62,roll=0,yw=0,TN=(7,3,52),TF=None,FN=(-34,0,11),FF=None,bil=5,tail=(236,226,212,202,204,214),tz=0,hp=-34,hy=0,jaw=0,eye='open',flag=.3,neck=0)
def bow(n,c,d,s,m,spr=1.):
    """two flaps of skin tied round the tail"""
    d=nrm(d)
    for k,z in enumerate((1,-1)):
        o=nrm(A(-d[1],d[0],0)*(.55*z)+A(0,0,.8*z)); F=n.at(c,basis(o,A(d[1]*.2,.2,1)*1.0 if k else A(.2,.3,1))); F.plate((0,0,0),I3,[(0,-.6),(s*.9,-s*.52*spr),(s*1.12,0),(s*.9,s*.52*spr),(0,.6)],.3,.4,m)
    n.ell(c,1.9,CRMK)
def kite(p):
    q=dict(P0); q.update(p); n=N(); K=n.at((q['x'],q['y'],0),rz(q['pitch'])@rx(q['roll'])@ry(q['yw'])); TN=q['TN']; TF=q['TF'] or TN; FN=q['FN']; FF=q['FF'] or FN; T_[0]=(TN[0],TN[2]); T_[1]=(TF[0],TF[2])
    # body: flat and long
    g=K.grp(); K.ell((8,0,0),(12,4.6,7.0),SKIN,2,g); K.ell((-9,0,0),(14,4.2,6.2),SKIN,3,g); K.cone((-18,0,0),(-32,0,0),4.2,2.2,SKIN,2,g); K.ell((5,-1.6,0),(13,4.0,5.4),BELLY,1); K.ell((-9,-1.4,0),(12,3.6,4.8),BELLY,1)
    for i in range(7): K.cone((14-i*6,4.0-(i>4)*.8,0),(11-i*6,6.6-(i>4)*.9,0),1.3,.3,CLAW)
    for z,T,F in((1,TN,FN),(-1,TF,FF)):
        t=A(T[0],T[1],T[2]*z); f=A(F[0],F[1],F[2]*z); sh=A(13,0,5*z); hp=A(-15,0,4.6*z); L=max(np.linalg.norm(t-sh)/2+1.5,17); j,e=ik(sh,t,L,L,(.7,.5,0)); g=K.grp(); K.cone(sh,j,3.2,2.0,SKIN,1,g); K.cone(j,e,2.0,1.3,SKIN,1,g)
        L2=max(np.linalg.norm(f-hp)/2+1.5,11); k_,e2=ik(hp,f,L2,L2,(.6,.6,.2*z)); g=K.grp(); K.cone(hp,k_,3.4,2.0,SKIN,1,g); K.cone(k_,e2,2.0,1.3,SKIN,1,g)
        o=nrm(e-j); 
        for a in(-34,0,34): d=rot2(A(1,0,0),0); v=nrm(o*math.cos(math.radians(a))+nrm(np.cross(o,A(0,1,0)))*math.sin(math.radians(a))); K.cone(e,e+v*6.5,1.0,.5,SKIN,.3); K.cone(e+v*6.5,e+v*8.6-A(0,1.2,0),.6,.2,CLAW)
        o=nrm(e2-k_)
        for a in(-30,0,30): v=nrm(o*math.cos(math.radians(a))+nrm(np.cross(o,A(0,1,0)))*math.sin(math.radians(a))); K.cone(e2,e2+v*5,.9,.35,CLAW)
        # the kite skin
        B=[A(21,1,2.4*z)]; n1=4
        for i in range(1,n1): s=i/n1; B.append(sh*(1-s)*A(1,1,1)+t*s+A(6*(1-s)*(1)+1.0*math.sin(math.pi*s),0,0))
        B.append(t)
        for i in range(1,5): s=i/5; c_=t*(1-s)+f*s; B.append(c_+(A(-4,c_[1],0)-c_)*.13*(1.1 if i%2 else .55))
        B.append(f); r=A(-33,0,1.6*z); B+=[f*.5+r*.5+A(3.5,0,0),r]; I=[A(19-(52)*i/(len(B)-1),1.0,2.0*z) for i in range(len(B))]; G=[]
        for t_ in(0,.28,.55,.8,1.): G.append([a*(1-t_)+b*t_+A(0,q['bil']*math.sin(math.pi*min(t_*1.05,1))*(.4+.6*math.sin(math.pi*(i+.5)/len(B))),0) for i,(a,b) in enumerate(zip(I,B))])
        K.sheet(G,.42,MEM,.3)
    # tail with bows
    P=[K.P((-29,0,0))]; tz=q['tz']; m=len(q['tail'])
    for i,a in enumerate(q['tail']): P.append(P[-1]+pol(a,15,tz*(i+1)/m*3))
    S=spline(P,20); g=n.grp(); n.chain(S,list(np.linspace(2.5,.8,21)),SKIN,.6,g)
    for i,s,m_ in((5,8.6,FLAG),(9,8.0,RUST),(13,7.2,FLAG),(17,6.2,RUST)): bow(n,S[i],S[i+1]-S[i-1],s,m_,1.25)
    d=nrm(S[-1]-S[-2]); F=n.at(S[-1],basis(d,A(.15,.2,1))); F.plate((0,0,0),I3,[(-2,0),(6,-7.5),(19,0),(6,7.5)],.3,.4,TURQ); F.plate((1.5,0,.35),I3,[(1,0),(5.4,-4),(12,0),(5.4,4)],.3,.3,CRMK)
    # head
    nb=A(20,0,0); hd=nb+rot2(A(9,0,0),q['neck']); K.cone(nb-A(4,0,0),hd,4.2,3.4,SKIN,1.2); h=N(n.S,K.P(hd),K.R@ry(-q['hy'])@rz(q['hp'])); g=h.grp(); h.ell((2,1.0,0),(6.6,4.2,5.0),SKIN,1.2,g); h.cone((4,.8,0),(12,-.6,0),3.6,2.0,SKIN,1.4,g); d=h.at((1.5,-1.6,0),rz(-q['jaw'])); d.cone((0,-.6,0),(10,-.6,0),2.9,1.5,BELLY,.6)
    if q['jaw']>8: d.ell((6,.6,0),(4.6,1.0,1.6),RUST,.4)
    for z in(1,-1):
        h.ell((3.2,3.4,3.4*z),(2.7,2.5,2.0),FLAG if q['eye']!='shut' else SKIN,.3); h.stamp((3.8,3.8,5.0*z),(.35,.25,.9*z),{'open':['.k','kk'],'shut':['kkk'],'angry':['kk.','.kk'],'wide':['yky','yky']}[q['eye']],{'k':'140e14','y':'fff0b0'},tol=3); h.cone((-2,3.0,3.0*z),(-9,5.6,4.4*z),1.7,.3,RUST,.4)
    fl=q['flag']; f=h.at((1.5,-3.0,0),rz(-30-55*fl)); f.plate((0,0,0),I3,[(0,-2.4),(5+6*fl,-3.0),(8+7*fl,0),(4+5*fl,2.6),(0,2.0)],.3,.4,FLAG)
    return n
C=dict(yaw=64,pitch=6,size=(262,200),foot=(128,22),zoom=1.0)
D=lambda yaw=64,**k:render(kite(k),**{**C,'yaw':yaw})
def rows():
    idle=[D(),D(y=80,bil=8,tail=(240,232,216,200,194,202)),D(y=81,pitch=64,bil=9,tail=(234,238,226,206,190,190),roll=5),D(y=80,bil=7,tail=(230,232,232,216,198,190),hy=14)]
    G=dict(yaw=30,y=9.5,pitch=6,TN=(22,-7,20),FN=(-22,-7,15),bil=2,tail=(178,174,180,186,182,174),hp=4,flag=0)
    per=[D(**G),D(**{**G,'hp':10,'hy':24,'tail':(178,170,172,184,190,182)}),D(**{**G,'y':21,'pitch':30,'TN':(20,8,34),'FN':(-24,-9,12),'bil':6,'hp':-4,'tail':(196,184,178,182,190,196)})]
    F=dict(yaw=50,pitch=27,y=74,hp=2,FN=(-32,0,14))
    fly=[D(**F,TN=(8,30,38),tail=(196,192,184,178,182,190),bil=3),D(**{**F,'y':78},TN=(10,8,52),tail=(192,196,192,182,176,180),bil=8),D(**{**F,'y':81},TN=(8,-20,44),tail=(186,192,198,194,184,176),bil=11),D(**{**F,'y':77},TN=(6,4,44),tail=(190,188,192,196,190,180),bil=6)]
    w1=[D(y=82,pitch=74,TN=(12,-6,50),bil=11,eye='angry',flag=.7,hp=-44),D(y=88,pitch=84,TN=(17,-14,44),bil=13,eye='angry',flag=1,hp=-56,jaw=8,tail=(246,226,206,190,186,196)),D(y=89,pitch=87,TN=(18,-17,42),bil=14,eye='angry',flag=1,hp=-60,jaw=14,tail=(250,230,206,188,180,190))]
    a1=[D(yaw=28,x=6,y=60,pitch=-40,TN=(-16,4,34),FN=(-34,2,8),bil=3,eye='angry',flag=0,hp=16,tail=(140,146,156,164,166,160)),D(yaw=46,x=30,y=40,pitch=36,TN=(8,16,50),FN=(-4,-25,9),bil=11,eye='angry',jaw=30,flag=1,hp=-26,tail=(190,178,168,164,170,180)),D(yaw=46,x=31,y=42,pitch=40,TN=(6,24,45),FN=(-4,-24,9),bil=11,eye='angry',jaw=20,flag=.8,hp=-28,tail=(196,186,174,166,168,176)),D(yaw=-122,x=0,y=80,pitch=44,TN=(4,10,52),bil=7,hp=-20,tail=(230,224,216,206,200,200)),D(y=82,pitch=60,bil=9,tail=(224,232,230,214,198,192),hp=-30)]
    w2=[D(yaw=72,y=80,pitch=64,tail=(250,262,240,204,176,160),eye='angry',flag=.8,bil=8),D(yaw=84,y=80,pitch=60,tail=(214,180,146,118,104,110),eye='angry',flag=1,bil=9,hy=-10),D(yaw=88,y=81,pitch=58,tail=(206,166,130,104,96,106),eye='angry',flag=1,bil=9,hy=-12)]
    a2=[D(yaw=-112,y=72,pitch=48,tail=(180,140,116,112,128,150),TN=(6,6,50),bil=8),D(yaw=-146,x=-10,y=50,pitch=34,tail=(196,196,190,184,180,176),TN=(8,12,48),bil=8,hp=-10),D(yaw=-146,x=-10,y=51,pitch=36,tail=(200,206,204,196,186,176),TN=(8,14,47),bil=8,hp=-10),D(yaw=-80,y=88,pitch=54,tail=(232,240,232,214,200,190),bil=8)]
    hit=[D(yaw=56,x=-6,y=74,pitch=104,roll=-24,TN=(20,-8,42),TF=(-12,-22,42),FN=(-24,-20,10),FF=(-34,-4,18),bil=10,hp=6,neck=16,jaw=40,eye='shut',flag=1,tail=(300,330,352,4,0,348))]
    S_=dict(yaw=48,y=25,pitch=46,TN=(-13,-20,40),FN=(-31,0,14),bil=9,tail=(196,184,178,176,182,190),flag=0)
    st=[D(**S_,hp=-66,neck=-24,eye='shut',jaw=12),D(**{**S_,'y':23.6,'TN':(-12,-19,42)},hp=-62,neck=-30,eye='shut',jaw=16,hy=22)]
    de=[D(yaw=50,y=40,pitch=20,roll=26,TN=(6,18,40),TF=(6,22,38),bil=9,eye='shut',hp=-10,tail=(150,130,120,124,132,140)),D(yaw=36,y=10,pitch=8,TN=(20,-7,26),FN=(-22,-7,16),bil=6,eye='shut',hp=-14,neck=-6,tail=(176,182,176,168,160,158)),D(yaw=36,y=10,pitch=6,TN=(17,-7,13),FN=(-16,-7,12),bil=9,eye='open',hp=-8,neck=-8,hy=20,flag=0,tail=(178,140,60,10,-10,-20))]
    return [('Idle','hangs on the wind like a kite',idle,'12 10 12 10'),('Perched','grey as rock, then springs up',per,'30 30 8'),('Fly','long, lazy wingbeats',fly,'8 8 10 8'),('Warning 1','tips back and cups the wind',w1,'8 8 14'),('Attack 1','swoops low, and comes up behind',a1,'4 6 12 12 10'),('Warning 2','winds up its tail',w2,'8 8 14'),('Attack 2','turns away and lashes with the tail',a2,'4 14 8 8'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','sits under its own slack skin',st,'14 14'),('Defeated','folds up and hides in its own skin',de,'8 10 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=6)
    else: sheet.go('kitetail','Kitetail','Mountain foe. Hangs out of reach, swoops low, and lashes behind it. # drawings.',rows(),C,rough='',move=-1.6,fx=470,bg=('bgstrand',(.80,.88,1.0),.7))
