"""Welcome Lily: a pale plant that hangs its flower out like a lamp someone left on for you, and rolls out a red carpet from its mouth. The carpet is very sticky."""
from cave import *
BULB=Mat('2c4038 4c6650 7e9668 b6c68c e2e8b6 fcfce4',pat=lambda l,q,n:l+.07*np.sin(np.arctan2(q[:,2],q[:,0])*11)+(noise(q,.4,9)-.5)*.08,bias=.0,gloss=.2)
LEAF=Mat('0e2826 1a4a38 2c7042 50964a 82be58 c0e478',pat=lambda l,q,n:l+(noise(q,.25,2)-.5)*.10,bias=.02,gain=.9); VEIN=Mat('2c7042 50964a 82be58 c0e478 eaf8a8',bias=.06)
STALK=Mat('163028 2c5438 4c7c46 7ea858 bcd47c',bias=.02,gloss=.2)
def veins(l,q,n):
    a=np.arctan2(q[:,2],q[:,0]); r=np.hypot(q[:,0],q[:,2]); return np.clip(l,.12,.60)+np.clip(11-q[:,1],-3,16)*.016-.17*(np.abs(((a*3/math.pi-1/3+.5)%1)-.5)<.07+.0*r)
PET=Mat('6c2c20 a84c1e e07c22 fbb234 ffdc68 fff6bc',pat=veins,bias=-.04,gain=.66); PETHI=PET.w(bias=.14); DIM=Mat('2c2434 4a3c50 76606c a48c8c c8b4a8',pat=veins,bias=.02)
CORE=Mat('c86008 f09414 ffc430 ffe458 fff8a0 fffff0',bias=.34,gain=.6,gloss=.3,glow=1); OUT_=Mat('2a2030 453650 66526c 8c7488',bias=.0)
RED=Mat('38040e 6a0c1c a0182a d42c3e f05a5c ff9c90',pat=lambda l,q,n:l-.10*((q[:,0]*.5+np.abs(q[:,2]))%9<1.3),bias=.06,gain=.9); GOLD=Mat('6a3c06 b07410 e8ac24 ffdc60 fff4b8',bias=.14,gloss=.4); GUM=Mat('a0182a d42c3e f05a5c ff9c90 ffd0c0',bias=.2,gloss=.5)
MAW=Mat('1c0610 3c0c1c 661628',bias=0); ROOT=Mat('4a3a30 806a50 b49c74 e4d0a0',bias=.04)
P0=dict(x=0,sq=1.,lean=0,neck=((4,58),(14,88),(34,90)),bell=(48,74),face=1,open_=.72,glow=1.,drop=0,roll=0,out=0,curl=0,eye='smile',mouth=0,feet=0,leaf=0,lf=(0,0,0),petals=6,spin=0,lay=0)
def blade(n,base,mid,tip,w,m,fold=2.2):
    """one broad leaf: a curved strip with a raised middle rib"""
    path=spline([base,mid,tip],9); floor=1.8; path=[n.inv(np.maximum(n.P(p),A(-999,floor,-999))) for p in path]; G=[]   # leaves rest on the floor
    for i,p in enumerate(path):
        t=i/(len(path)-1); d=nrm(path[min(i+1,len(path)-1)]-path[max(i-1,0)]); s=nrm(np.cross(d,(0,1,0))); W=w*math.sin(math.pi*min(max(t*.93+.05,0),1))**.8
        G.append([p+s*W,p+A(0,-fold*(1 if W>1 else 0),0),p-s*W])
    n.sheet(G,.9,m,.5); n.chain(path[:-1],[1.6-1.1*i/len(path) for i in range(len(path)-1)],VEIN,.3)
def carpet(n,x0,y0,out,curl):
    """out = how far along the floor it reaches; whatever is not out stays rolled at its end. curl lifts the tip"""
    TOTAL=150.; pts=[A(x0,y0,0),A(x0+5,max(y0*.45,3),0),A(x0+11,1.6,0)]
    q=spline(pts,6)
    k=max(int(out/3),1); x1=x0+11
    for i in range(1,k+1):
        u=i/k; q.append(A(x1+out*u,1.6+curl*max(0,u-.6)**2*140+math.sin(u*9)*.7*(out>20),0))
    rest=max(10.,TOTAL-out*1.55); R=min(8.2,2.2+rest*.042); end=q[-1]; th=-90.; r=R; c=end+A(0,R,0); done=0
    while r>1.6 and done<rest:
        th+=24; r*=.945; q.append(c+A(cosd(th)*r,sind(th)*r,0)); done+=r*.42
    W=11.5; G=[[p+A(0,0,z) for z in(W,W*.72,0,-W*.72,-W)] for p in q]
    g=n.grp()
    for i in range(len(G)-1):
        for j in range(4):
            m=GOLD if j in(0,3) else RED
            n.tri(G[i][j],G[i][j+1],G[i+1][j],1.0,m,.4,g); n.tri(G[i][j+1],G[i+1][j+1],G[i+1][j],1.0,m,.4,g)
    if out>30:   # beads of gum
        for i in range(6,len(q)-20,4):
            for z in(5,-4): n.ell(q[i]+A(0,1.6,z+(i%3)),1.4,GUM,.3)
def lily(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],0,0),rz(-q['lean'])); sq=q['sq']
    # roots it walks on
    for i in range(5):
        a=i*72+28+q['feet']*20*(1 if i%2 else -1); up=max(0,q['feet']*(1 if i%2 else -1))*6
        e=A(q['x']+cosd(a)*19,1+up,sind(a)*16); b=A(q['x']+cosd(a)*8,10,sind(a)*8); n.curve([b,(b+e)/2+A(0,4,0),e,e+A(cosd(a)*4,-.4,sind(a)*4)],3.2,.7,ROOT,8,.8)
    # leaves
    lx,ly,lz=q['lf']; L=q['leaf']
    blade(B,A(-6,10,6),A(-28,30+ly+L*10,20),A(-50-lx,22+ly*1.6+L*26,28),11.5,LEAF)
    blade(B,A(-8,12,-4),A(-24,42+L*8,-14),A(-38,58+L*16,-24+lz),10,LEAF)
    blade(B,A(2,8,12),A(10,18+L*6,32),A(2-lx,7+L*24,48),8.5,LEAF)
    blade(B,A(-2,10,-12),A(14,30+L*8,-30),A(26,28+ly+L*20,-42),8,LEAF)
    # bulb and face
    h=26*sq; g=B.grp(); B.ell((0,h*.78,0),(17/sq**.5,19*sq,16/sq**.5),BULB,3,g); B.ell((-1,h*1.45,0),(10,11*sq,10),BULB,5,g); B.ell((0,h*.45,0),(19/sq**.5,11*sq,18/sq**.5),BULB,4,g)
    F=B.at((0,h*.94,0),ry(-27))
    for z in(1,-1):
        E=q['eye']; at=A(15.0,7.4*sq,6.4*z); v=(.86,.2,.45*z)
        ST={'smile':['.kkk.','kk.kk','k...k'],'angry':['kk...','.kkk.','..kk.'],'wide':['.kkk.','kwwkk','kwkkk','.kkk.'],'shut':['kkkkk','.k.k.'],'dizzy':['k...k','.k.k.','..k..','.k.k.','k...k'],'sly':['kkkkk','.kkk.','..k..']}[E]; ST=[r[::-1] for r in ST] if z<0 and E=='angry' else ST
        F.stamp(at,v,ST,{'k':'1c241c','w':'ffffff'},tol=5); F.stamp(at+A(.6,-5.2,1.2*z),v,['ppp'],{'p':'e8a090'},tol=5)
    m=q['mouth']
    if m: F.ell((14.6,-4.6*sq,0),(3.4+m,2.6+m*3.0,6.5+m*1.6),MAW,1)
    else: F.stamp((17.2,-2.0*sq,0),(1,0,0),['k..........k','.kk......kk.','...kkkkkk...'],{'k':'24301c'},tol=6)
    # carpet from the mouth
    mp_=F.P((16.5,-5.5*sq,0)); carpet(n,mp_[0]-1,mp_[1],q['out'],q['curl'])
    # stalk and lantern flower
    top=A(-2,h*1.75,0); ctrl=[top]+[A(x,y*(1 if i else sq),0) for i,(x,y) in enumerate(q['neck'])]; bx,by=q['bell']; end=A(bx,by+13.5,0)
    path=spline([B.P(c) for c in ctrl]+[B.P(end)],30); n.chain(path,[4.6-2.6*i/30 for i in range(31)],STALK,.8)
    for i,s in((8,1),(15,-1)): blade(n,path[i],path[i]+A(-7,5,6*s),path[i]+A(-15,3,11*s),4.0,LEAF,.8)
    hd=n.at(B.P((bx,by,0)),rz(q['spin']-q['lean'])@ry(-18)); o=q['open_']
    hd.ell((0,13,0),(5.2,4.6,5.2),STALK,1)
    for i in range(q['petals']):
        a=i*360/6+30; out=A(cosd(a),0,sind(a)); side=A(-sind(a),0,cosd(a))
        base=out*3.6+A(0,11.5,0); mid=out*(8.5+o*7.5)+A(0,2.5+o*3,0); tip=out*(7+o*19)+A(0,-9+o*o*13,0)
        path2=spline([base,mid,tip],8); G=[]
        for k,pt in enumerate(path2):
            t=k/(len(path2)-1); W=(2.6+5.4*math.sin(math.pi*min(t*.9+.06,1)))*(1 if k<len(path2)-1 else .12); G.append([pt+side*W,pt+out*1.6,pt-side*W])
        hd.sheet(G,.85,DIM if q['glow']<=.05 else PETHI if q['glow']>1.45 else PET,.4)
    if q['glow']>.05:
        big=1.32 if q['glow']>1.45 else 1.0; hd.ell((0,-1.5*big,0),(6.4*big,8.2*big,6.4*big),CORE,.6); [hd.cone((0,-4,0),(cosd(a)*4.0,-12-2*(a%240>0),sind(a)*4.0),.8,.7,STALK,.3) or hd.ell((cosd(a)*4.0,-13-2*(a%240>0),sind(a)*4.0),1.9,CORE,.2) for a in(20,140,260)]
        q['glow']>1.45 and hd.glow((0,-9,0),25*q['glow'],.5,(255,196,70))
    else: hd.ell((0,1.0,0),(4.6,5.6,4.6),OUT_,.6)
    for k,(px,pz,a) in enumerate(q['drop'] or ()):
        d=n.at((px,1.6,pz),ry(a)); G=[[A(t*13-6.5,.3+math.sin(t*3)*1.2,s*math.sin(math.pi*min(t*.9+.06,1))*5) for s in(1,0,-1)] for t in np.linspace(0,1,6)]; d.sheet(G,.8,PET,.4)
    return n
C=dict(yaw=30,pitch=11,size=(268,184),foot=(100,22),zoom=1.0)
def P(**k): return k
HI=dict(neck=((4,58),(14,90),(36,94)),bell=(50,76))
BACK=dict(neck=((-10,58),(-14,90),(4,104)),bell=(18,90))
ROWS=[('Idle','holds out its lamp and smiles',[P(**HI),P(neck=((4,58),(15,89),(37,92)),bell=(51,73),spin=4,glow=1.15,sq=.98),P(neck=((4,58),(16,88),(37,90)),bell=(51,71),spin=7,glow=1.3,sq=.96,lf=(2,1,1)),P(neck=((4,58),(15,89),(36,93)),bell=(49,75),spin=2,glow=1.1,sq=.99)],'16 14 16 14'),
 ('Move','shuffles closer on its roots',[P(feet=1,lean=5,neck=((4,58),(10,90),(30,95)),bell=(43,78),spin=-14,sq=1.02),P(feet=.1,lean=2,sq=.94,**HI),P(feet=-1,lean=5,neck=((4,58),(18,88),(40,90)),bell=(55,73),spin=14,sq=1.02),P(feet=-.1,lean=2,sq=.94,**HI)],'9 8 9 8'),
 ('Warning 1','draws back and licks its lips',[P(lean=-6,eye='sly',mouth=.5,glow=1.2,**BACK),P(lean=-11,eye='sly',mouth=1.4,sq=.9,glow=1.4,leaf=.3,**BACK),P(lean=-13,eye='angry',mouth=2,sq=.86,glow=1.6,leaf=.5,neck=((-12,56),(-18,88),(-2,104)),bell=(12,92))],'7 9 15'),
 ('Attack 1','rolls out the red carpet',[P(out=38,mouth=2,eye='angry',lean=8,sq=1.06,neck=((4,58),(8,90),(24,104)),bell=(36,90),leaf=.2,spin=-20),P(out=88,mouth=2.4,eye='smile',lean=10,sq=1.1,neck=((2,60),(2,92),(16,108)),bell=(28,95),leaf=.1,spin=-28),P(out=56,curl=1.0,mouth=1.6,eye='sly',lean=-4,sq=.92,leaf=.4,**HI),P(out=16,mouth=.8,eye='smile',**HI)],'4 20 9 9'),
 ('Warning 2','closes its flower and lets the light build',[P(open_=.18,glow=1.5,neck=((0,58),(8,94),(28,104)),bell=(40,90),eye='shut',leaf=.3),P(open_=.0,glow=1.9,sq=.92,neck=((-4,58),(2,98),(22,110)),bell=(34,97),eye='shut',leaf=.6)],'10 18'),
 ('Attack 2','flings it open in a blinding flash',[P(open_=1.25,glow=2.4,neck=((6,60),(20,86),(42,86)),bell=(58,70),spin=26,eye='shut',mouth=1.2,leaf=1,lean=6),P(open_=1.15,glow=2.0,neck=((6,60),(20,86),(42,86)),bell=(58,69),spin=22,eye='shut',mouth=1,leaf=.9,lean=5),P(open_=.75,glow=1.0,eye='sly',leaf=.2,**HI)],'4 18 10'),
 ('Hit','',[P(x=-6,lean=-20,sq=.82,neck=((-18,52),(-30,76),(-28,94)),bell=(-20,86),open_=1.05,glow=.5,eye='wide',mouth=2,leaf=.9,spin=-55,petals=5,feet=1)],'28'),
 ('Held in time','',[HELD(P(out=88,mouth=2.4,eye='smile',lean=10,sq=1.1,neck=((2,60),(2,92),(16,108)),bell=(28,95),leaf=.1,spin=-28))],'hold'),
 ('Staggered','the lamp hangs and flickers',[P(sq=.86,lean=4,neck=((8,56),(30,64),(46,44)),bell=(52,19),open_=.35,glow=.45,eye='dizzy',out=20,mouth=.6,lf=(0,-8,0),spin=16),P(sq=.84,lean=7,neck=((8,56),(30,62),(46,42)),bell=(51,17),open_=.3,glow=.0,eye='dizzy',out=24,mouth=.6,lf=(0,-9,0),spin=8)],'16 16'),
 ('Defeated','the light goes out',[P(sq=.82,neck=((6,54),(26,62),(44,48)),bell=(52,28),open_=.25,glow=.35,eye='shut',out=30,lf=(2,-10,0),petals=5,drop=((66,14,30),)),P(sq=.70,neck=((6,42),(24,46),(44,32)),bell=(58,13),open_=.1,glow=.0,eye='shut',out=34,lf=(6,-20,0),petals=3,spin=60,drop=((66,14,30),(38,30,-50))),P(sq=.62,neck=((4,34),(22,30),(40,16)),bell=(56,7),open_=.0,glow=.0,eye='shut',out=36,lf=(8,-24,0),petals=2,spin=85,drop=((66,14,30),(38,30,-50),(78,-6,80),(20,34,10)))],'10 12 hold')]
if __name__=='__main__': main('welcome-lily','Welcome Lily','Cave foe, plant. Rolls out a sticky red carpet and dazzles with its lamp. # drawings.',lily,C,ROWS,rough='the flash and the gum strings are separate effects.',move=-1.0,fx=470,effects=[
    'Soft halo and motes around the flower (all rows where it is lit), brighter in Warning 2.',
    'Gum strings pulling at the feet of a hero standing on the carpet: Attack 1, drawings 2 and 3.',
    'A round flash that fills the space before it: Attack 2, drawings 1 and 2.',
    'Dazzled marker on the hero caught in the flash.',
    'A wisp of smoke from the flower as the light dies: Defeated, drawings 2 and 3.'])
