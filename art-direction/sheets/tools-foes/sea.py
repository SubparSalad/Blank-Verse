"""Sea foes. pike: Wave Pike. eel: Rope Eel. jelly: Slow Jelly. glass: Glass Jelly."""
from pal import *
import sys
# ================= Wave Pike: a spear-nosed fish that skims on two great fins
def pband(l,q,n):
    r=l+(noise(q,.8,3)-.5)*.10; sc=((np.floor(q[:,0]/1.7)+np.floor(q[:,1]/1.5))%2)<1; r=np.where(sc,r+.05,r-.03); w=np.sin(q[:,0]*.55+np.sin(q[:,1]*.5)*1.1); return r,[((w>.55)&(q[:,1]>-1.6),PDK),((q[:,1]<-2.6),PBEL)]
PDK=Mat('0a1826 12304a 1c4c68 2c6c84 4c90a0'); PBEL=Mat('6a6a70 a4a09a d4ccb8 f4ecd8 fffdf4',bias=.18); PBOD=Mat('0c2434 144458 1e6c7c 34969c 6cc0b4 b8e6cc',pat=pband,gloss=.35,bias=.08)
PFIN=Mat('5a2010 943c18 d0682a f0a050 ffd898',bias=.12); PRAY=Mat('4a1a10 7c2e16 ae4c20 d47838'); PFW=Mat(PFIN.ramp,bias=.14,pat=lambda l,q,n:(l,[((np.hypot(q[:,0]-1,q[:,1]*1.0)+np.abs(q[:,2])*.25>18.5)&(np.hypot(q[:,0]-1,q[:,1]*1.0)+np.abs(q[:,2])*.25<21.5),PDK)])); PNOSE=Mat('123040 205a68 388a90 74bcb0 c0ecd4',gloss=.4,bias=.05)
def finfan(n,root,dirs,L,m,ray,r=.45):
    pts=[A(*root)+nrm(d)*l for d,l in zip(dirs,L)]; g=n.grp()
    for a,b in zip(pts[:-1],pts[1:]):
        mid=(a+b)/2*.93+A(*root)*.07; n.tri(root,a,mid,r,m,.2,g); n.tri(root,mid,b,r,m,.2,g)
    for p in pts: n.cone(root,p,.8,.4,ray)
P0=dict(y=48,pitch=0,dx=0,roll=0,wave=0,amp=1.6,jaw=4,fin=30,sweep=30,eye='angry',bend=0,tail=0)
def pike(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['dx'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); ph=q['wave']*2*math.pi
    # spine from the head back, bending sideways and up
    f=lambda x:A(x,q['bend']*((x/22.)**2)*(1 if x<0 else .4)+math.sin(ph+x*.13)*q['amp']*.5*max(0,-x/16),math.sin(ph+x*.13)*q['amp']*max(0,(6-x)/10))
    xs=[14,8,1,-7,-15,-22]; rs=[4.8,6.6,7.3,6.3,4.1,2.1]; g=B.grp()
    for a,b,r1,r2 in zip(xs[:-1],xs[1:],rs[:-1],rs[1:]): B.cone(f(a),f(b),r1,r2,PBOD,1.6,g)
    # head and long jaws
    H=B.at(f(14),rz(0)); g=H.grp(); H.ell((1.5,.4,0),(6.4,4.6,4.3),PNOSE,1.6,g); up=H.at((4.5,.4,0),rz(q['jaw']*.35)); dn=H.at((4.5,-1.6,0),rz(-q['jaw']*.65)); g=up.grp(); up.cone((0,0,0),(9,.2,0),3.2,1.7,PNOSE,1,g); up.cone((9,.2,0),(17.5,.3,0),1.7,.6,PNOSE,1,g)
    g=dn.grp(); dn.cone((0,0,0),(8,.5,0),2.3,1.3,PBEL,1,g); dn.cone((8,.5,0),(13.5,1.0,0),1.3,.5,PBEL,1,g)
    if q['jaw']>9: dn.cone((0,1.5,0),(8,1.6,0),1.5,.7,MOUTH); [up.cone((3+i*2.6,-1.5+i*.12,z),(3.4+i*2.6,-3.4+i*.2,z),.55,.2,BONE) for i in range(5) for z in(1.4-i*.2,-1.4+i*.2)]
    H.curve([(-1.6,4.4,3.0),(-3.6,.4,4.6),(-1.8,-3.6,3.4)],.75,.6,PDK,6)
    E={'angry':['kkk.','.okk','.oo.'],'wide':['.oo.','okko','.oo.'],'shut':['....','kkkk','....']}[q['eye']]; [H.stamp((3.4,2.4,3.6*z),(.35,.35,.85*z),E,{'k':'0c1420','o':'ffd24a'}) for z in(1,-1)]
    # sail, tail and the two gliding fins
    s=q['sweep']; r0=f(-3)+A(0,4.6,0); finfan(B,r0,[A(-.2,1,0),A(-.7,1,0),A(-1.2,.8,0),A(-1.6,.45,0)],[8,11,12,12],PFIN,PRAY,.4); r1=f(-13)+A(0,-2.6,0); finfan(B,r1,[A(-.1,-1,0),A(-.8,-.9,0),A(-1.5,-.5,0)],[5,7,7],PFIN,PRAY,.4)
    T=B.at(f(-22),ry(math.cos(ph-2.8)*q['amp']*12)@rz(q['tail'])); finfan(T,(0,0,0),[A(-.55,1,0),A(-.9,.75,0),A(-1,.25,0),A(-1,-.25,0),A(-.9,-.75,0),A(-.55,-1,0)],[14,12.5,8.5,8.5,12,13],PFIN,PRAY,.45)
    for z in(1,-1):
        a=math.radians(q['fin']); ro=f(8)+A(0,-.6,4.8*z); D=lambda sw,up_:A(-math.sin(math.radians(sw)),math.sin(a+up_),math.cos(math.radians(sw))*math.cos(a+up_)*z); finfan(B,ro,[D(s-26,.12),D(s-4,.05),D(s+16,0),D(s+36,-.06),D(s+54,-.1)],[24,30,28,22,14],PFW,PRAY,.4)
    return n
CP=dict(yaw=30,pitch=11,size=(184,136),foot=(84,14),zoom=1.12)
def rows_pike():
    D=lambda **k:render(pike(k),**CP); fl=[(58,0),(26,.25),(-30,.5),(16,.75)]
    idle=[D(fin=f,wave=w,y=47+(i%2)*1.5,pitch=6,sweep=14) for i,(f,w) in enumerate(((62,0),(44,.25),(20,.5),(42,.75)))]
    mv=[D(fin=f,wave=w,amp=3,y=47-f*.05,sweep=26,pitch=-2) for f,w in fl]
    w1=[D(fin=46,wave=.1,pitch=22,y=55,jaw=10,bend=2),D(fin=62,wave=.3,pitch=38,y=63,dx=-5,jaw=20,bend=5,eye='wide'),D(fin=66,wave=.45,pitch=36,y=64,dx=-6,jaw=22,bend=6,eye='wide')]
    d1=[D(fin=20,sweep=66,pitch=-24,y=50,wave=.6,amp=1),D(fin=6,sweep=78,pitch=-34,y=34,dx=8,wave=.7,amp=.6,jaw=2),D(fin=2,sweep=80,pitch=-14,y=22,dx=16,wave=.9,amp=.8,jaw=2),D(fin=50,sweep=30,pitch=18,y=32,dx=12,wave=.2,amp=2),D(fin=30,sweep=30,pitch=10,y=43,dx=4,wave=.4)]
    w2=[D(fin=20,sweep=50,pitch=4,y=44,dx=-6,jaw=14,bend=8,wave=.2),D(fin=30,sweep=56,pitch=8,y=44,dx=-12,jaw=34,bend=14,wave=.4)]
    b=[D(fin=6,sweep=70,pitch=-4,y=43,dx=6,jaw=42,bend=-4,wave=.6),D(fin=6,sweep=74,pitch=-6,y=42,dx=15,jaw=2,bend=-7,wave=.75),D(fin=16,sweep=60,pitch=0,y=43,dx=13,jaw=2,bend=5,wave=.95,roll=24),D(fin=24,pitch=5,y=46,dx=4,wave=.15)]
    hit=[D(fin=70,sweep=0,pitch=30,y=50,dx=-10,jaw=40,bend=-14,eye='wide',roll=-18,wave=.3)]
    sg=[D(fin=-26,sweep=50,pitch=-10,y=24,jaw=16,eye='shut',roll=14,wave=.1),D(fin=-34,sweep=52,pitch=-8,y=22,jaw=24,eye='shut',roll=22,wave=.5)]
    de=[D(fin=50,sweep=30,pitch=16,y=26,jaw=30,eye='wide',bend=-10,roll=-26),D(fin=0,sweep=62,pitch=0,y=9.5,jaw=14,eye='shut',roll=-30,bend=5,amp=1),D(fin=4,sweep=66,pitch=0,y=9,jaw=6,eye='shut',roll=-34,amp=1)]
    return [('Idle','treads air on its fins',idle,'9 9 9 9'),('Move','glides',mv,'6 6 6 6'),('Warning 1','climbs and points its nose',w1,'7 9 12'),('Attack 1','skims through low',d1,'4 6 12 7 7'),('Warning 2','coils back',w2,'8 14'),('Attack 2','bites and shakes',b,'4 12 8 7'),('Hit','',hit,'28'),('Held in time','',[held(d1[1])],'hold'),('Staggered','',sg,'14 14'),('Defeated','flops on its side',de,'7 9 hold')]
# ================= Rope Eel: an eel that has lived so long in a ship's locker it has gone the way of the rope
def lay_(l,q,n):
    a=np.arctan2(q[:,2],q[:,1]); t=(q[:,0]*.095+a/(2*math.pi)*3)%1; r=l+(noise(q*np.array((.5,2.,2.)),1.,2)-.5)*.14; return np.where(t<.15,r-.42,np.where(t<.32,r-.12,np.where(t>.82,r-.14,np.where((t>.5)&(t<.62),r+.10,r))))
EROPE=Mat('2c1a14 5c3c20 93662c c4954a e6c67e fff0b8',pat=lay_,bias=-.02,gain=.92); EHEAD=Mat('101e1c 1e3a36 2e5a50 4a8070 7cab8c b8d8a4',gloss=.35,bias=.05); EBEL=Mat('6a5a40 a89462 dcc890 fff0c0',bias=.1); SPK=Mat('3a7ab0 6cc0e0 b8f0f8 ffffff',bias=.4,glow=1); EFIN=Mat('1c2c34 2c4c50 44706c 6c9c88',bias=.05); TAR=Mat('16100e 2a1c16 45301f 62482e')
def eel(p):
    """pts: centre line from tail to neck, H: head angle"""
    q=dict(pts=None,hd=(0,0),jaw=4,eye='angry',spark=0,fr=0,whisk=0); q.update(p); n=N(); P=spline(q['pts'],22); m=len(P); g=n.grp(); R=lambda i:3.0+2.6*min(1,i/9)-.4*(i>m-4)
    acc=np.concatenate([[0],np.cumsum([np.linalg.norm(P[i+1]-P[i]) for i in range(m-1)])])
    for i in range(m-1): d=P[i+1]-P[i]; F=n.at(P[i],frame(d,A(0,1,0))); F.S; L=np.linalg.norm(d); F.cone((0,0,0),(L,0,0),R(i),R(i+1),EROPE.w(lambda l,qq,nn,o=acc[i]:lay_(l,qq+np.array((o,0,0)),nn)),.25,g)
    # whipping at both ends of the rope, a hook for a tail
    d0=nrm(P[1]-P[0]); T=n.at(P[0],frame(-d0,A(0,1,0))); [T.ring((-1.5-i*1.5,0,0),(1,0,0),R(0)-.2,.95,TAR) for i in range(3)]; T.ring((2.4,0,0),(0,0,1),2.6,.9,IRON); T.curve([(4.6,0,0),(9.5,1.2,0),(13.2,-2.8,0),(10.0,-7.4,0),(5.8,-5.4,0)],1.5,.5,IRON,10)
    # head
    d1=nrm(P[-1]-P[-2]); H=n.at(P[-1],frame(A(1,0,0),A(0,1,0))@ry(-q['hd'][1])@rz(q['hd'][0])); [H.ring((-1.8+i*1.5,0,0),(1,0,0),5.0,1.05,TAR) for i in range(3)]
    g=H.grp(); H.ell((5.0,.8,0),(7.2,5.8,5.4),EHEAD,2,g); up=H.at((8,1.0,0),rz(q['jaw']*.35)); dn=H.at((8,-1.8,0),rz(-q['jaw']*.65)); g=up.grp(); up.cone((0,0,0),(6.6,-.4,0),4.2,2.5,EHEAD,1.4,g); g=dn.grp(); dn.cone((0,0,0),(6.0,.6,0),3.3,2.1,EBEL,1.2,g)
    if q['jaw']>9: dn.cone((0,2.0,0),(5,1.8,0),2.3,1.3,MOUTH); [up.cone((2.4+i*2,-2.6+i*.3,z),(2.8+i*2,-5.2+i*.3,z),.75,.22,BONE) for i in range(3) for z in(2.4-i*.35,-2.4+i*.35)]
    w=q['whisk']
    for z in(1,-1): up.curve([(6,-1.0,1.6*z),(9.5,-3.5+w,4.2*z),(7.5,-9+w*1.6,6.0*z)],.7,.3,EFIN,6)
    E={'angry':['kkk.','.ykk','.yy.'],'wide':['.yy.','ykky','.yy.'],'shut':['....','kkkk','....']}[q['eye']]; [H.stamp((8.6,3.6,3.9*z),(.4,.4,.8*z),E,{'k':'0c1216','y':'e8ff9a'}) for z in(1,-1)]
    # frill of frayed strands behind the head
    for i in range(7): a=math.radians(-75+i*25); f=1+q['fr']; H.curve([(-1,5.0*math.cos(a),5.0*math.sin(a)),(-4.5-2*f,(7+2.4*f)*math.cos(a),(7+2.4*f)*math.sin(a)),(-10-2*f,(6.5+4*f)*math.cos(a),(6.5+4*f)*math.sin(a))],1.15,.45,EROPE.w(None,bias=.16),6)
    if q['spark']:
        for i in range(3,m-2,4): n.glow(P[i],13,.9*q['spark'],(120,220,255)); [n.ell(P[i]+A(0,0,R(i)*.9),(.9,.9,.9),SPK)]
        H.glow((8,2,7),14,.6*q['spark'],(120,220,255))
    return n
CE=dict(yaw=22,pitch=12,size=(192,150),foot=(92,16),zoom=1.12)
def rows_eel():
    D=lambda **k:render(eel(k),**CE); s=math.sin; tau=2*math.pi
    def hov(ph,h=0,a=1.): return [(-34+3*s(ph),20+5*s(ph+1)+h,-6),(-22,16+4*s(ph+2)+h,8),(-8,24+3*s(ph+3)+h,9),(-2,36+2*s(ph+3.6)+h,-4),(-10,45+1.5*s(ph+4)+h,-5),(3,53+1.2*s(ph+4.4)+h,3),(14,49+1.2*s(ph+4.8)+h,4)]
    idle=[D(pts=hov(i*tau/4),hd=(-6+2*s(i*tau/4),14),whisk=s(i*tau/4+1)*2,fr=.1*(i%2)) for i in range(4)]
    def sw(ph): return [(-46+i*9.5,34+s(ph+i*1.05)*(9-.8*i),s(ph+i*1.05+1)*5) for i in range(7)]
    mv=[D(pts=sw(-i*tau/4),hd=(-4+5*s(-i*tau/4+6.6),8),whisk=2) for i in range(4)]
    w1=[D(pts=[(-34,14,-6),(-24,12,8),(-12,20,9),(-12,36,-4),(-20,48,-5),(-10,60,3),(1,60,4)],hd=(6,12),jaw=14,fr=.4),D(pts=[(-34,10,-6),(-22,9,8),(-12,16,8),(-18,32,0),(-30,46,-5),(-24,62,1),(-12,67,4)],hd=(-12,12),jaw=36,fr=.9,eye='wide'),D(pts=[(-34,10,-6),(-22,9,8),(-13,16,8),(-20,32,0),(-32,46,-5),(-26,63,1),(-14,68,4)],hd=(-14,12),jaw=40,fr=1,eye='wide')]
    a1=[D(pts=[(-36,24,-4),(-28,30,4),(-20,40,5),(-12,48,0),(-2,50,-2),(8,46,1),(18,38,3)],hd=(-34,8),jaw=30,fr=.2),D(pts=[(-34,44,-3),(-24,44,2),(-12,40,3),(0,33,1),(10,26,-1),(20,20,0),(30,16,2)],hd=(-22,6),jaw=6,whisk=4),D(pts=[(-26,38,-3),(-16,36,2),(-6,29,3),(4,21,1),(14,16,-1),(24,15,0),(34,18,2)],hd=(10,6),jaw=2,whisk=-2),D(pts=[(-30,22,-6),(-18,18,6),(-4,20,8),(6,28,0),(8,38,-4),(14,46,0),(22,46,3)],hd=(0,10),jaw=4)]
    ring_=lambda r,h,sq,n0,tw:[(r*math.cos(a)*1.15,h+sq*a,r*math.sin(a)) for a in np.linspace(math.radians(tw),math.radians(tw+n0),7)]
    coil=lambda h,sp,t0:[(19*math.cos(math.radians(t0+a))-4,h+sp*a/360,15*math.sin(math.radians(t0+a))) for a in range(0,560,56)]
    w2=[D(pts=coil(8,17,-110)+[(6,44,4)],hd=(4,14),jaw=6,fr=.5,spark=.4),D(pts=coil(7,14,-110)+[(4,40,4)],hd=(16,14),jaw=22,fr=.9,spark=.9,eye='wide'),D(pts=coil(6.5,13.4,-110)+[(4,39,4)],hd=(18,14),jaw=26,fr=1.1,spark=1.3,eye='wide')]
    a2=[D(pts=coil(12,24,-110)+[(6,64,4)],hd=(30,14),jaw=44,fr=1.6,spark=2,eye='wide'),D(pts=coil(12.6,25,-104)+[(6,65,4)],hd=(32,14),jaw=46,fr=1.8,spark=1.4,eye='wide'),D(pts=coil(9,18,-110)+[(5,48,4)],hd=(6,14),jaw=12,fr=.6,spark=.4)]
    hit=[D(pts=[(-20,20,-6),(-10,14,8),(4,20,9),(8,34,2),(-2,46,-5),(-16,54,-2),(-24,62,3)],hd=(36,10),jaw=46,fr=1.2,eye='wide',whisk=5)]
    knot=[(-34,16,12),(-22,9,12),(-6,8,10),(10,12,2),(14,25,-9),(2,33,-9),(-10,26,-3),(-8,15,-4),(4,15,12),(12,27,14),(10,40,8),(16,45,6)]
    sg=[D(pts=knot,hd=(-16,10),jaw=10,eye='shut',whisk=-1),D(pts=[(x+1.2*(i%2),y-1.2*(i>8),z) for i,(x,y,z) in enumerate(knot)],hd=(-28,10),jaw=14,eye='shut',whisk=-2)]
    flat=lambda k:[((19-a/900*13)*math.cos(math.radians(a+150))*1.1,6+a/900*k,(19-a/900*13)*math.sin(math.radians(a+150))) for a in range(0,900,60)]
    de=[D(pts=[(-26,16,-6),(-16,10,8),(-2,12,9),(6,22,0),(4,34,-4),(10,42,0),(18,40,3)],hd=(-30,10),jaw=20,eye='shut'),D(pts=[(-24,7,-8),(-10,6,12),(10,6,10),(14,7,-8),(-2,10,-10),(-10,14,2),(2,18,8)],hd=(-14,14),jaw=6,eye='shut'),D(pts=flat(9)[:-1]+[(3,18,6)],hd=(-12,20),jaw=2,eye='shut')]
    return [('Idle','',idle,'10 10 10 10'),('Move','swims through the air',mv,'6 6 6 6'),('Warning 1','rears back',w1,'7 9 12'),('Attack 1','dives through',a1,'4 6 14 8'),('Warning 2','coils up and hums',w2,'8 8 10'),('Attack 2','lets go a shock',a2,'5 12 10'),('Hit','',hit,'28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','ties itself in a knot',sg,'16 16'),('Defeated','coils down like clean rope',de,'8 10 hold')]
# ================= the two jellies
JR=Mat('4a1a34 802c4a b84a5c e2806e ffc49c',bias=.04); JT=Mat('3a1c48 623468 965288 cc80a4 f4b8c0',bias=.05); JI=Mat('2c1430 481e40 68304c')
GT=Mat('1e4454 3c7484 6caab0 aad8d4 ecfcf4',gloss=.6,bias=.05); GI=Mat('16303c 24485a 38687a'); GR=Mat('2c5868 548c98 8cc0c0 c4e8de f8fff4',gloss=.6,bias=.04)
MV=rx(12)@FLIP@ry(-42); VR,VU,VW=MV[0],MV[1],MV[2]
WFACE=Mat('d8842c f0a83c ffc860',bias=.4,gain=.4,glow=1); WRIM=Mat('5a2c10 a8641c e8a83a ffe08a',bias=.35,gain=.6,glow=1); INKY=Mat('1a0c18 2a1424',glow=1); FSH=Mat('5a2440 8a3c50 c0645c',bias=.3,gain=.4,glow=1); PALE=Mat('ffd8c0 fff4e0',bias=.5,glow=1); HOT=Mat('ffb43c ffe89a fffbe6',bias=.5,gain=.5,glow=1); WARM=Mat('8a4a24 c8782c f0ae4c',bias=.4,gain=.4,glow=1)
def see(l,q,n):
    """a see-through dome: dark in the middle, bright at the edge, one hard light spot"""
    f=1-np.clip(n@VW,0,1); u,v=q@VR,q@VU; r=.20+.62*f**1.6+.18*(l-.4)+.12*np.clip(v/16,-1,1); sp=(np.hypot((u+7.0)*1.0+(v-11.5)*.5,(v-11.5)*1.35)<2.3)&(n@VW>.2); return r,u,v,sp
def jspots(l,q,n):
    r,u,v,sp=see(l,q,n); a=np.arctan2(q[:,2],q[:,0]); rib=np.abs(((a/(2*math.pi)*12)%1)-.5)<.09; r=np.where(rib&(v<9),r+.10,r); C=u-6.0; D=v-8.6
    w=np.hypot(C,D); fr=(np.abs(v-3.2)<1.9*np.clip(1-((u+3.5)/4.6)**2,0,1))|((u>-.2)&(u<2.6)&(np.abs(v-3.2)<(u+.4)*.8)); fr&=False
    hands=((np.abs(C)<.55)&(D>-.4)&(D<3.0))|((np.abs(D)<.55)&(C>-.4)&(C<2.6))|((np.maximum(np.abs(C),np.abs(D))>3.3)&(np.minimum(np.abs(C),np.abs(D))<.5)); sl=(np.abs(u*.55+v*.84-12.2)<.55)&(u<1)&(u>-6)|(np.hypot(u+7.0-.6,(v-18.4))<0)
    return r,[(w<8.2,JB2),(w<5.2,WRIM),(w<3.9,WFACE),(w<3.9)&hands if False else ((w<3.9)&hands,INKY),(sp,PALE)]
def gfac(l,q,n):
    r,u,v,sp=see(l,q,n); a=np.arctan2(q[:,2],q[:,0]); k=(a/(2*math.pi)*10)%1; r=r+np.where(k<.5,.05,-.05); r=np.where((k<.08),r+.22,r); d=np.hypot((u-1.5)*1.25,(v-8.4)*(np.where(v>8.4,.62,1.1))); return r,[(d<6.4,WARM),(d<4.0,LAMP),(d<2.2,HOT),(sp,PALE)]
JB2=Mat('6a2c48 9c4850 cc6c58',bias=.35,gain=.4,glow=1); JB=Mat('2c1238 4c2052 78356a aa5480 dc8494 fcc4b4',gloss=.35); GB=Mat('1a3a4c 2e5a6a 4c868e 80b4b0 bce0d2 f4fff2',gloss=.5)
EYEW=Mat('b09aa8 e8d8d4 fff6e8 fffff8',bias=.35,gain=.6)
def jelly(p,glass=False):
    q=dict(y=50,sq=1.,dx=0,tilt=0,roll=0,ph=0,sp=1.,up=0,reach=None,spark=0,eye='sleepy',drop=0,flat=0); q.update(p); n=N(); B=n.at((q['dx'],q['y'],0),rz(q['tilt'])@rx(q['roll'])); sq=q['sq']; W=17*(2-sq) if sq<1 else 17/sq**.7; HH=15*sq
    bm=(GB.w(gfac) if glass else JB.w(jspots)); rm=GR if glass else JR; tm=GT if glass else JT; g=B.grp()
    # bell: a dome, skirt and scalloped hem
    B.ell((0,2,0),(W,HH,W*.96),bm,2,g); B.cone((0,-1,0),(0,3,0),W*.94,W*.98,bm,1,g) if 0 else None; g2=B.grp(); B.ring((0,-1.2-2*(1-sq),0),(0,1,0),W*.94,2.4,rm,1,.6,g2)
    B.ell((0,-3.4,0),(W*.88,3.0,W*.86),GI if glass else JI,.5)
    N_=10
    for i in range(N_): a=2*math.pi*(i+.5)/N_; B.ell((W*.97*math.cos(a),-2.8-2*(1-sq),W*.95*math.sin(a)),(2.9,2.9,2.9),rm,.8,g2)
    if glass: B.ring((0,12.2*sq,0),(0,1,0),W*.76,1.1,BRASS); B.ring((0,.2*sq,0),(0,1,0),W*1.0,1.2,BRASS); f=B.at((0,HH+1.4,0)); f.cone((0,-1.4,0),(0,1.6,0),4.0,2.6,BRASS,.6); f.ring((0,4.4,0),(0,0,1),2.4,.8,BRASS); B.glow((3,-4,12),16,.5,AMBC)
    else: [B.ell((W*.55*math.cos(a)*r_,HH*(.80+.12*(1-r_)),W*.55*math.sin(a)*r_),(2.2,1.0,2.0),JR,.6) for a,r_ in((.9,1),(2.1,.8),(3.2,1),(0.1,.75),(1.5,.3))]
    # frilled arms in the middle, long threads outside
    ph=q['ph']*2*math.pi; wd=q['up']; ht=q['y']
    for i in range(4):
        a=math.radians(20+i*90); o=A(6*math.cos(a),-4,6*math.sin(a)); pts=[]
        for k in range(6):
            t=k/5; pts.append(o+A(math.sin(ph+k*1.1+i)*2.6*t*q['sp']-6*t*wd+(8*t*t if q['reach'] else 0),-(20)*t*(1-.7*q['flat']),math.cos(ph+k*.9+i)*2.0*t))
        if glass: B.chain(pts,[1.6]*6,GT,.2); [B.ell(p_,2.3-.2*k,GT if k%2 else LAMP) for k,p_ in enumerate(pts[1:])]
        else: B.chain(pts,[3.4,3.6,3.2,2.8,2.2,1.0],tm,.8); [B.ell(pts[k]+A(1.8*(-1)**k,.5,1.6),(2.2,1.9,2.0),rm,.6) for k in range(1,5)]
    L=[26,31,28,33,27,32,29,30]
    for i in range(8):
        a=2*math.pi*(i+.4)/8; o=A(W*.86*math.cos(a),-3.5,W*.84*math.sin(a)); pts=[]
        for k in range(8):
            t=k/7; s_=math.sin(ph+k*.95+i*1.7); v=o+A(s_*3.0*t*q['sp']-10*t*wd,-L[i]*t*(1-.75*q['flat']),math.cos(ph+k*.8+i)*2.4*t)
            if q['reach'] is not None:
                r,h=q['reach']; u=A(math.cos(a),0,math.sin(a)*.8); v=o*(1-t)+(o+u*r+A(r*.25,h*math.sin(t*math.pi)-4*t,0))*t+A(0,h*math.sin(t*math.pi)*.8+s_*1.2,0)
            pts.append(v)
        lo=B.inv(A(0,1.2,0))
        pts=[p_ if B.P(p_)[1]>1 else B.inv(A(B.P(p_)[0],1.0+.3*(i%3),B.P(p_)[2])) for p_ in pts]
        if glass: B.chain(pts,[1.0]*8,GT,.2); B.ell(pts[-1],1.9,LAMP); B.ell(pts[4],1.5,GT)
        else: B.chain(pts,[1.35,1.3,1.2,1.1,1.05,1.0,1.0,1.0],tm,.4); B.ell(pts[-1],1.75,AMB_ if q['spark'] else JR)
        if q['spark']: B.glow(pts[-1],10,.9*q['spark'],(150,225,255)); B.glow(pts[4],9,.7*q['spark'],(150,225,255))
    # things caught in the slow part, still falling
    E={'sleepy':['kkkk','okko'],'wide':['.oo.','okko','okko','.oo.'],'shut':['....','kkkk'],'angry':['kk..','okkk','.ok.']}[q['eye']]; ez=W*.94
    for z in(-.10,.74):
        c=A(W*.95*math.cos(z),4.6*sq,W*.93*math.sin(z)); d=nrm(A(math.cos(z),.12,math.sin(z)))
        if glass: B.disc(c-d*.3,d,4.0,.9,BRASS); B.disc(c+d*.6,d,2.9,.7,LAMP if q['eye']!='shut' else GI); B.stamp(c+d*1.8,d,E,{'k':'2a1408','o':'fffbe0'},tol=4)
        else: B.disc(c-d*.4,d,3.7,.9,EYEW); B.stamp(c+d*1.7,d,E,{'k':'1c1024','o':'fff8e8'},tol=4)
    if q['drop']: d=q['drop']; B.ell((W+3+d*4,1.5,0),(2.4+d*2.4,2.2+d*2.2,2.2+d*2.2),SPK,0); B.glow((W+6,2,6),16,.8,(150,225,255))
    return n
CJ=dict(yaw=42,pitch=12,size=(176,164),foot=(84,16),zoom=1.08)
def rows_jelly(gl=False):
    D=lambda **k:render(jelly(k,gl),**CJ); T=(1.0,1.1,1.0,.86) if not gl else (1.0,1.03,1.0,.96)
    idle=[D(ph=i/4,sq=T[i],y=48+(0,1.5,3,1.2)[i]) for i in range(4)]
    mv=[D(ph=i/4,sq=(.84,1.0,1.18,1.06)[i] if not gl else (.94,1,1.06,1.02)[i],y=47+(0,3,5,2)[i],tilt=-16,up=.5,sp=.7) for i in range(4)]
    w1=[D(ph=.1,sq=.9,y=52,eye='angry',spark=.3),D(ph=.3,sq=.8 if not gl else .94,y=60,eye='wide',spark=.8,sp=.4),D(ph=.35,sq=.78 if not gl else .93,y=61,eye='wide',spark=1.2,sp=.4)]
    a1=[D(ph=.4,sq=1.05,y=52,reach=(14,8),spark=1.4,eye='angry'),D(ph=.5,sq=1.2 if not gl else 1.05,y=44,reach=(26,9),spark=1.8,eye='angry'),D(ph=.55,sq=1.16 if not gl else 1.04,y=43,reach=(28,6),spark=1.2,eye='angry'),D(ph=.7,sq=1.0,y=46,sp=1.3)]
    hit=[D(ph=.3,sq=.74 if not gl else .92,y=52,dx=-9,tilt=26,roll=-14,eye='wide',up=-.7,sp=1.5)]
    sg=[D(ph=.2,sq=.80 if not gl else .97,y=27,tilt=-8,roll=8,eye='shut',flat=.4,sp=1.4),D(ph=.6,sq=.74 if not gl else .97,y=25,tilt=8,roll=-6,eye='shut',flat=.5,sp=1.4)]
    de=[D(ph=.2,sq=.9,y=30,tilt=-12,eye='wide',flat=.4,sp=1.6),D(ph=.5,sq=.62 if not gl else .97,y=11,eye='shut',flat=1,sp=2.4),D(ph=.6,sq=.42 if not gl else .97,y=8,tilt=0 if not gl else 14,eye='shut',flat=1,sp=2.6)]
    R=[('Idle','',idle,'14 12 14 16'),('Move','drifts',mv,'10 8 10 10'),('Warning'+(' 1' if gl else ''),'draws up and hums',w1,'10 10 10'),('Attack'+(' 1' if gl else ''),'stings all round',a1,'4 8 10 10')]
    if gl: R+=[('Warning 2','a cold drop gathers',[D(ph=.1,y=50,tilt=8,drop=.35,eye='angry'),D(ph=.2,y=51,dx=-3,tilt=12,drop=.8,eye='wide'),D(ph=.25,y=51,dx=-4,tilt=13,drop=1.05,eye='wide')],'10 12 12'),('Attack 2','spits it (the drop is a separate effect)',[D(ph=.35,y=49,dx=4,tilt=-14,sq=1.05,up=.6,eye='angry'),D(ph=.45,y=48,dx=-5,tilt=8,up=-.3,eye='angry'),D(ph=.6,y=48)],'6 12 10')]
    return R+[('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','settles like a dropped hat' if not gl else 'sets itself down without a chip',de,'8 10 hold')]
if __name__=='__main__':
    w=sys.argv[1]; x='x' in sys.argv
    if x:
        if w=='pike': D=lambda **k:render(pike(k),**CP); show([D(pitch=6),D(fin=66,wave=.45,pitch=36,y=64,dx=-6,jaw=22,bend=6,eye='wide'),D(fin=6,sweep=78,pitch=-34,y=34,dx=8,wave=.7,amp=.6,jaw=2),D(fin=6,sweep=70,pitch=-4,y=43,dx=6,jaw=42,bend=-4,wave=.6),D(fin=4,sweep=66,pitch=0,y=9,jaw=6,eye='shut',roll=-34,amp=1)],z=4,cols=3)
        if w=='eel': R=rows_eel(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[5][2][0],R[8][2][0],R[9][2][2]],z=3,cols=4)
        if w in('jelly','glass'): R=rows_jelly(w=='glass'); show([R[0][2][0],R[1][2][2],R[2][2][2],R[3][2][1],R[-4][2][0],R[-1][2][2]],z=4,cols=3)
    else:
        import sheet
        if w=='pike': sheet.go('wave-pike','Wave Pike','Chapter 3 foe. First pass, free method. # drawings.',rows_pike(),CP,rough='the far fin is hard to read when both are folded.',move=-2.6,fx=460)
        if w=='eel': sheet.go('rope-eel','Rope Eel','Chapter 3 foe. First pass, free method. # drawings.',rows_eel(),CE,rough='shock lines are a separate effect, still to draw.',move=-2.4,fx=460)
        if w=='jelly': sheet.go('slow-jelly','Slow Jelly','Chapter 3 foe. First pass, free method. # drawings.',rows_jelly(),CJ,rough='it is drawn solid, not see-through.',move=-1.0,fx=460)
        if w=='glass': sheet.go('glass-jelly','Glass Jelly','Chapter 5 foe. First pass, free method. # drawings.',rows_jelly(True),CJ,spoiler='SPOILER: chapter 5',rough='it is drawn solid, not see-through. The flying drop is a separate effect, still to draw.',move=-1.0,fx=460)
