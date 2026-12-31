"""Curtain Ox: a snow ox whose winter hair hangs to the ground and freezes into a pleated curtain. Its horns are the curtain rail. In front it is all ice; behind the curtain it is shy."""
from snow import *
HT=[40.]
def phair(l,q,n):
    y=q[:,1]; r=l+(noise(q*[1.1,.16,1.1],1,3)-.5)*.26; e=HT[0]+(noise(q*[.5,.0,.5],1,7)-.5)*16; return r,[(y<e,ICEC),((y>=e)&(y<e+4.5),FROST)]
def picec(l,q,n): return l*.86+.02+(noise(q*[.9,.12,.9],1,5)-.5)*.30+.10*step(q[:,1],36,4)
WOOL_='150e1c 2a1c30 45304a 684c64 92768a c4acb4'; WOOL=fur(WOOL_,.13,f=(.7,.4,.7)); LOCK=Mat(WOOL_,pat=phair,bias=.02); FROST=Mat('46526e 7484a0 a4b4c8 d0dce4 f4fafa',bias=.05); ICEC=Mat('24486e 4478a0 78aacc aed6e6 dcf2f6 ffffff',gloss=.3,pat=picec)
HORN=Mat('3a2416 6c4522 a4733a d2a65c f2d694 fff4d0',gloss=.25,bias=.02,pat=lambda l,q,n:l-.10*(np.abs(((np.abs(q[:,2])/3.1)%1)-.5)>.38)*(np.abs(q[:,2])<22)); NOSE=Mat('5c1c24 943438 cc5c54 ee9480 ffd0b8',gloss=.45,bias=.06); MUZ=fur('4e3c40 7e686a b09a94 dac8ba f6ece0',.06,bias=.04); HOOF=Mat('14101a 2a2430 484050 706676'); EYEW=Mat('a86a20 e8a832 ffd65c fff0a8 fffce0',bias=.2); BARE=fur('3a2430 624250 927078 c09c9c e4ccc4',.10,bias=.03); DK_=Mat('0c0810 1a1220 2c2032')
P0=dict(x=0,y=0,pitch=0,roll=0,hd=0,hp=0,part=0,sw=0,swz=0,br=0,FN=(0,0),FF=(0,0),HN=(0,0),HF=(0,0),eye='open',lift=0,fan=0,snow=1,tw=0,jaw=0,kneel=0,ht=40.,tail=0)
def strand(n,a,b,r,m,mid=None,tip=.35,g=None):
    c=(a+b)/2+(mid if mid is not None else A(0,0,0)); n.chain(spline([a,c,b],6),[r*.75,r*.95,r,r*1.02,r*.98,r*.8,tip],m,.5,g)
def ox(p):
    q=dict(P0); q.update(p); n=N(); HT[0]=q['ht']; W=n.at((q['x'],0,0)); B=n.at((q['x'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=n.grp()
    # trunk: a high hump in front, low behind
    B.ell((10,56,0),(25,23,20),WOOL,4,g); B.ell((-18,48,0),(23,18,18),WOOL,5,g); B.ell((8,68,0),(17,12,13),WOOL,4,g); B.ell((24,58,0),(13,14,14),WOOL,3,g)
    if q['snow']: k=q['snow']; g=n.grp(); B.ell((3,75.4,0),(15.5*k,5.4*k,11.5*k),SNOW,3,g); B.ell((-9,68,1),(13*k,4.6*k,11*k),SNOW,3,g); B.ell((-24,62.6,0),(11*k,3.6*k,9*k),SNOW,3,g)
    # legs
    for z,x,f in((11,14,q['FN']),(11,-24,q['HN']),(-11,14,q['FF']),(-11,-24,q['HF'])):
        ft=A(q['x']+x+f[0],f[1]+3.4,z*1.05); hp=B.P((x,40,z)); g=n.grp(); j,e=ik(hp,ft,19,20,(1 if x>0 else -1,.1,0)); n.cone(hp,j,8.4,6.4,BARE,2,g); n.cone(j,e,6.0,5.0,BARE,1.5,g); n.cone(e+A(0,1,0),e+A(1.4,-2.6,0),5.0,6.0,HOOF,.4)
    # head behind the curtain
    H=N(n.S,B.P((27+q['hd'],56,0)),rz(q['hp']+q['pitch']*.0)); q['H']=H; g=n.grp(); H.ell((2,0,0),(10.5,11.5,11),WOOL,2,g); H.cone((6,-4,0),(18,-13,0),8.2,6.6,WOOL,3,g); H.ell((20,-15,0),(6.2,6.2,8.0),MUZ,1.5); H.ell((25.0,-12.6,0),(3.6,3.4,5.4),NOSE); [H.stamp((28.2,-12.6,2.2*z),(1,0,.35*z),['kk'],{'k':'3a1018'}) for z in(1,-1)]
    if q['jaw']: H.ell((21,-20.5,0),(4.6,3.4,5.2),MOUTH); H.ell((19.5,-23.4-q['jaw'],0),(5,2.6,5.4),MUZ)
    q['eye']='none' if q['part']<.3 and q['br']<.5 else q['eye']
    if q['eye']!='none':
        for z in(1,-1):
            at=A(12.2,-.2,6.9*z); w=q['eye']=='wide'
            if q['eye']!='shut': H.ell(at,(3.0+.5*w,3.4+.8*w,2.8+.5*w),EYEW,.3)
            face=(.72,.1,.68*z); pupil={'open':['kk','kk'],'angry':['kk','kk'],'wide':['k'],'shy':['..','kk','kk'],'shut':['kkkk','.kk.']}[q['eye']]
            H.stamp(at+A(2.4,-.4 if q['eye']=='shy' else 0,1.6*z),face,pupil,{'k':'100a14'},tol=5)
            if q['eye']=='angry': H.cone((10.6,4.8,3.0*z),(13.6,1.8,8.6*z),2.4,2.0,WOOL,.5)
            if q['eye']=='shy': H.cone((11.6,3.0,3.6*z),(12.8,2.6,9.4*z),2.6,2.4,WOOL,.5)
    if q['br']>.4: # shorn fringe
        locks(H,[((9-abs(i)*.4,9.5,i*2.6),(.7,-.55,i*.06),7,2.4) for i in range(-3,4)],WOOL,5)
        for z in(1,-1): H.ell((-1,2.4,13.4*z),(3.0,2.4,5.4),BARE)
    # horns: a rail with curled finials
    for z in(1,-1): H.curve([(3,9,4*z),(6,12.5,15*z),(5,12.0,26*z),(4,16.5,32*z),(5.5,23.5,31*z),(7,26,27*z)],4.7,1.5,HORN,16,.6)
    # the curtain
    r_=np.random.default_rng(9); sw,sz,pt,fan=q['sw'],q['swz'],q['part'],q['fan']; hem=q['lift']
    def hang(a,out,j,scale=1.,mat=LOCK,sway=1.):
        k=r_.uniform(-1,1); d=nrm(out); b=A(a[0],2.6+hem+(j%2)*1.6+k*.8,a[2])+d*(3.2+fan*15)+A(sw*sway+k*.8,fan*9,sz*sway); m=d*(2.6+fan*3)+A(sw*.18*sway,0,sz*.2); strand(n,a,b,4.1*scale,mat,m)
    if q['br']<1:
        # flanks
        for z in(-1,1):
            for i in range(10):
                x=-37+i*7.2; tz=(15.5+4.4*math.sin((i+.6)/10*math.pi))*z; ty=52+6*math.sin((i+1)/11*math.pi)
                hang(B.P((x,ty,tz)),A(-.10+.02*i,0,z),i,1.08)
        for i,z in enumerate((-9,-3,4,10)): hang(B.P((-40+abs(z)*.25,50,z)),A(-1,0,z*.04),i,1.05)
        # front, on the rail
        if q['br']<.5:
            N_=12
            for i in range(N_):
                t=i/(N_-1)*2-1; s_=1 if t>0 else -1; z0=abs(t)*24; z0=24-(24-z0)*(1-.68*pt); z=z0*s_; u=z0/24; k=r_.uniform(-1,1)
                a=H.P((7-u*u*3,11,z)); y0=2.8+hem+(i%2)*1.7+k; bow=pt*math.sin(u*math.pi)*3
                f=A(a[0]+7.5-u*u*5,a[1]-24,z*.95+bow*s_+sz*.4); b=A(a[0]+10-u*u*6+sw*1.1+fan*17,y0+fan*12,z*(1.0+.05*pt)+sz+fan*8*t)
                Q_=spline([a,f,b],7); n.chain(Q_,[2.8,3.5,4.0,4.2,4.2,4.0,3.3,.4],LOCK,.5)
    else:
        rows=[]
        for z in(-1,1):
            for i in range(8): x=-36+i*7.4; a=B.P((x,46+5*math.sin((i+1)/9*math.pi),(15+3*math.sin((i+.6)/9*math.pi))*z)); b=a+A(r_.uniform(-1,1),-r_.uniform(11,17),1.6*z); strand(n,a,b,4.2,WOOL,A(0,0,1.0*z))
    T=B.P((-40,54,0)); t=math.radians(q['tail']); n.curve([T,T+A(-7,2,1),T+A(-11-5*math.sin(t),-9+7*math.sin(t),2)],2.6,2.0,WOOL,6); e=T+A(-11-5*math.sin(t),-9+7*math.sin(t),2); locks(n,[(e,(-.3+k*.2,-1,.2*k),11,3.0) for k in(-1,0,1)],LOCK if not q['br'] else WOOL,2)
    return n
C=dict(yaw=46,pitch=11,size=(256,168),foot=(120,22),zoom=1.0)
D=lambda yaw=46,**k:render(ox(k),**{**C,'yaw':yaw})
def rows():
    A_=dict(eye='angry')
    idle=[D(),D(y=-.8,sw=1.0,tail=14),D(y=-1.6,hp=-4,sw=1.6,tail=28,hd=1),D(y=-.8,sw=.6,tail=12)]
    wk=[D(FN=(8,0),HN=(-6,0),FF=(-6,0),HF=(7,0),y=-1,sw=-2.4,lift=7,tail=10),D(FN=(1,0),HN=(0,6),FF=(1,6),HF=(0,0),y=.8,sw=-.6,lift=7,tail=24),D(FN=(-6,0),HN=(7,0),FF=(8,0),HF=(-6,0),y=-1,sw=2.4,lift=7,tail=10),D(FN=(0,6),HN=(1,0),FF=(0,0),HF=(1,6),y=.8,sw=.6,lift=7,tail=-4)]
    w1=[D(part=.45,hp=-7,sw=-1.2,**A_),D(part=.8,hp=-13,pitch=-2,x=-3,FN=(8,9),lift=2,tail=30,**A_),D(part=1,hp=-19,pitch=-3,x=-6,FN=(-5,0),lift=2,sw=1.4,jaw=2,tail=55,**A_)]
    a1=[D(part=1,hp=-22,hd=4,x=3,pitch=-5,sw=-9,lift=6,FN=(12,7),FF=(6,0),HN=(-10,0),HF=(-4,7),tail=60,**A_),D(part=1,hp=-24,hd=5,x=14,pitch=-7,sw=-13,lift=9,FN=(-2,0),FF=(12,8),HN=(3,8),HF=(-12,0),tail=75,**A_),D(part=1,hp=-13,hd=3,x=20,pitch=3,sw=8,lift=4,y=-3,FN=(10,0),FF=(13,0),HN=(7,0),HF=(3,0),jaw=3,tail=20,**A_),D(part=.55,hp=-4,x=12,sw=3,lift=2)]
    w2=[D(y=-4,pitch=2,ht=53,hp=3,part=.35,jaw=1,**A_),D(y=-6,pitch=3,ht=68,fan=.14,hp=-5,part=.35,tail=55,snow=1.2,**A_)]
    a2=[D(yaw=30,ht=68,fan=.8,swz=-12,sw=-3,roll=-8,y=-1,part=.35,eye='shut'),D(yaw=62,ht=62,fan=1,swz=12,sw=3,roll=8,y=1,part=.35,eye='shut'),D(yaw=32,ht=52,fan=.85,swz=-10,roll=-7,snow=.45,part=.35,eye='shut'),D(ht=42,fan=.22,swz=4,snow=.3,part=.35)]
    hit=[D(x=-7,pitch=5,hp=14,sw=11,lift=8,part=.45,eye='shut',roll=4,FN=(5,7),jaw=3,tail=-30)]
    st=[D(part=.7,eye='shut',hp=-20,y=-7,roll=5,sw=3.5,swz=3,jaw=3,FN=(7,0),HF=(-7,0)),D(part=.7,eye='shut',hp=-25,y=-9,roll=-4,sw=-3.5,swz=-3,jaw=5,FF=(7,0),HN=(-7,0))]
    br=[D(br=.65,eye='wide',hp=6,x=-4,pitch=4,snow=.6,jaw=3),D(br=1,eye='wide',snow=.35,x=-5,hp=0,jaw=1)]
    shy=[D(br=1,eye='shy',hp=-32,snow=.3,pitch=-4,x=-6,y=-4,FN=(-7,0),tail=-40),D(br=1,eye='shy',hp=-28,snow=.3,pitch=-3,x=-8,y=-6,FN=(-4,0),FF=(-6,0),tail=-60)]
    de=[D(br=1,eye='wide',hp=-10,y=-9,snow=.3,tail=-20),D(br=1,eye='shy',hp=-30,y=-21,pitch=-5,snow=.2,FN=(12,0),FF=(10,0),HN=(-6,0),HF=(-8,0),tail=-60),D(br=1,eye='shut',y=-29,hp=-38,pitch=0,snow=.15,FN=(16,0),FF=(14,0),HN=(-9,0),HF=(-10,0),tail=-80)]
    return [('Idle','a wall of frozen hair, breathing',idle,'16 14 16 14'),('Walk','plods, the curtain swinging',wk,'12 10 12 10'),('Warning 1','draws its curtain open along its horns',w1,'14 12 26'),('Attack 1','charges and skids',a1,'6 6 16 18'),('Warning 2','sinks while the ice creeps up its hair',w2,'14 30'),('Attack 2','shakes like a wet dog, icicles flying',a2,'5 5 5 16'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','reels, curtain hanging open',st,'16 16'),('Curtain broken','the ice shatters off',br,'8 24'),('Bare and shy','ducks its head and backs away',shy,'18 18'),('Defeated','folds its legs and will not look up',de,'12 12 hold')]
NOTE="""## How it fights
- A slow wall of ice. Idle and walking it shows only horns, hump and curtain.
- **Charge (Attack 1):** the curtain slides open along the horns first. That is the tell, and the only time its face can be struck before the ice is broken.
- **Shake (Attack 2):** ice creeps up its hair as it crouches, then it shakes and throws icicles all round.
- **The opening:** break the curtain. It stands bare and shy, ducks away and takes more damage. Its hair can freeze again later.

## Effects it needs, on their own layer (for "Draw battle effects")
- Flying icicles from Attack 2 (out from the flanks, both ways).
- Ice shattering when the curtain breaks (long shards dropping to the ground).
- Snow puffs at the hooves during the charge and the skid, and snow shaken off the hump.
"""
SEQ=[('Idle',0,None),('Walk',-.5,None),('Walk',-.5,None),('Idle',0,None),('Warning 1',0,None),('Attack 1',-.9,'hit',8),('Idle',.7,None),('Warning 2',0,None),('Attack 2',0,'guard',0),('Idle',0,None),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Curtain broken',0,'chop'),('Bare and shy',.25,None),('Bare and shy',.25,None),('Defeated',0,None)]
if __name__=='__main__': main('curtain-ox','Curtain Ox','Snow foe. Its winter hair has frozen into a curtain it hides behind. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(.88,.96,1.12),.6),seq=SEQ,fx=450,sink=4)
