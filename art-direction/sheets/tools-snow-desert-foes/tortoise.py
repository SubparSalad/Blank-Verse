"""Noon Tortoise: a desert tortoise as old as the road, with a sundial for a shell. The hours light up one after another. At noon it opens."""
from snow import *
SKB='1a2030 303c50 50627a 7c90a0 b0c0c0 e2e8dc'
def psk(l,q,n): return l+(noise(q,.9,3)-.5)*.16-.16*(cracks(q,.24,2)<.55),[]
SKIN=Mat(SKB,pat=psk,bias=.02); SMO=fur(SKB,.05,bias=.04); NAIL=Mat('5a4430 9a7a50 d2b684 f6e6bc',bias=.06); LITC=Mat('ff9a14 ffc830 ffe860 fffbb0 ffffff',bias=.14,gain=.5,glow=1)
HR=[0.,0.]
def pdome(l,q,n):
    a=(np.degrees(np.arctan2(q[:,2],q[:,0]))+360)%360; r=np.hypot(q[:,0]/33,q[:,2]/27); w=np.floor(((a+15)%360)/30).astype(int); da=np.abs(((a+15)%30)-15)/15; c=(noise(q,.22,5)-.5)*.16+(noise(q,1.2,7)-.5)*.10
    gr=(da>.93)|(np.abs(r-.36)<.022)|(np.abs(r-.72)<.022); L=l+c-.24*gr; o=(6-w)%12; k=np.where(w<=6,6-w,w-6); lit=(k<HR[0]*6.999)&(HR[0]>0)&(r>.40)&(r<.70)&(da<.78)&(q[:,1]>2)
    return L,[(((w%2)==1)&~gr,TER),(lit,LITC),((r>.72)&(np.abs(da)<.12)&(r<.84)&~gr,DOT)]
DOME=Mat('221614 3e2a24 5c4236 7c5e48 9e7e60 c4a482',pat=pdome,bias=.0); TER=Mat('1e0e12 381820 562630 783a3c 9c5448 c07860',bias=.0); DOT=Mat('30181a 5a3026 8a5236'); RIM=Mat('301a16 5c3626 8e5e3c c0905c e8c48c fbe8c0',bias=.02,pat=lambda l,q,n:l+(noise(q,.5,3)-.5)*.18); GNO=Mat('10302e 1e544c 34806e 60ac90 a4d8b4 e4f8dc',gloss=.35,bias=.04,pat=lambda l,q,n:l+(noise(q,.6,3)-.5)*.12)
P0=dict(x=0,y=0,pitch=0,roll=0,hour=.35,nk=[(34,22),(44,28),(51,36)],hp=-6,hy=0,jaw=0,eye='open',FN=(0,0),FF=(0,0),HN=(0,0),HF=(0,0),head=1,legs=1,gt=0,glow=0,tail=0,op=0,flip=0)
def tort(p):
    q=dict(P0); q.update(p); n=N(); HR[0]=q['hour']; B=n.at((q['x'],30+q['y'],0),rz(q['pitch'])@rx(q['roll']))
    # shell: rim, dome and the gnomon standing on it
    g=n.grp(); r_=np.random.default_rng(5)
    for i in range(20):
        a=2*math.pi*i/20; c=A(35.5*math.cos(a),1.0+2.4*math.cos(2*a),29.5*math.sin(a)); B.ell(c,(6.2,3.6,5.6),RIM,1.4,g)
    B.ell((0,2,0),(34,8,28),RIM,1,g); D_=B.at((0,3,0)); D_.ell((0,0,0),(34,24.5,28),DOME)
    B.ell((0,-3.6,0),(32,7,26),SMO)
    G_=B.at((0,26.0,0),rz(q['gt'])); G_.plate((0,0,0),I3,[(-15,-3),(13,-3),(11,1),(-9,24),(-12.4,24.6),(-13.4,20)],1.5,.8,GNO); G_.ell((-10.4,16,0),(1.9,1.9,2.6),BRASS.w(None,bias=.05)) if 0 else None; G_.ring((0,-1.2,0),(0,1,0),9.6,1.6,GNO,1.25)
    if q['glow']: B.glow((6,30,10),46*q['glow'],.9*q['glow'],(255,196,90))
    # legs, stout pillars
    if q['legs']:
        for z,x,f in((1,21,q['FN']),(1,-21,q['HN']),(-1,21,q['FF']),(-1,-21,q['HF'])):
            rt=B.P((x,-2,17*z)); zz=-z if q['flip'] else z; ft=A(q['x']+x*1.10+f[0],f[1]+3.4,24*zz); j,e=ik(rt,ft,15,14,(.3 if x>0 else -.5,.2,1.0*zz)); g=n.grp(); n.cone(rt,j,9.6,8.4,SKIN,2,g); n.cone(j,e,8.2,7.0,SKIN,2,g); F=n.at(e,rz(-(f[2] if len(f)>2 else 0))); F.ell((1.6,-.6,0),(8.6,4.0,7.6),SKIN,2,g); [F.ell((8.6,-2.0,k*3.6),(2.6,2.0,1.9),NAIL) for k in(-1,0,1)]
            for i in range(5): F.ell((math.cos(i*1.0+(.5 if z>0 else 2.6))*6.4,7+i%3*3.4,math.sin(i*1.0+(.5 if z>0 else 2.6))*6.6*1.0),(2.2,1.8,2.2),NAIL.w(None,bias=-.05)) if i<4 and z>0 else None
    else:
        for z in(1,-1):
            for x in(24,-24): B.ell((x,-3,21*z),(8,5.4,6.4),SKIN); [B.ell((x+(5+abs(k)*-.8)*(1 if x>0 else -.2)+k*2.2,-5.4,26.4*z),(1.6,2.2,1.6),NAIL) for k in(-1,0,1)]
    T=B.P((-34,-2,0)); n.curve([T,T+A(-8,-3+q['tail'],0),T+A(-13,-8+q['tail']*2,2)],4.2,1.2,SKIN,6)
    if q['head']:
        N_=[B.P((24,0,0))]+[A(q['x']+a,b+q['y'],0) for a,b in q['nk']]; g=n.grp(); P=spline(N_,10); n.chain(P,list(np.linspace(9.6,6.6,len(P))),SKIN,2,g)
        for i in range(2,9): T_=nrm(P[min(i+1,10)]-P[i-1]); n.ring(P[i],T_,lerp(8.6,6.4,i/10),.9,SMO,1.0,.6,g,x=(0,0,1))
        h=N(n.S,P[-1],ry(-q['hy'])@rz(q['hp'])); g=n.grp(); h.ell((3,1.0,0),(9.6,8.2,8.2),SMO,2,g); h.cone((7,-1,0),(13.5,-2.2,0),6.0,4.2,SMO,2,g); u=n.grp(); h.cone((12.0,.2,0),(16.0,-1.0,0),4.0,2.4,NAIL,1.6,u); h.cone((16.0,-1.0,0),(17.6,-4.4,0),2.0,.7,NAIL,1.2,u)
        j=h.at((5,-4.6,0),rz(-q['jaw'])); j.cone((0,0,0),(9.0,-.2,0),3.8,2.4,NAIL,1); 
        if q['jaw']>8: j.cone((1,2.0,0),(8,1.4,0),2.8,1.4,MOUTH)
        E={'open':['kkkk','.kyk'],'shut':['....','kkkk'],'angry':['kk..','kkkk','.yyk'],'wide':['wwww','wykw','wkkw'],'glow':['kkkk','oyyo','.oo.']}[q['eye']]
        for z in(1,-1): h.cone((3.4,4.6,5.6*z),(9.8,3.0,5.4*z),2.5,1.8,SMO,1); h.stamp((7.0,1.0,7.4*z),(.5,.05,.85*z),E,{'k':'0e1220','y':'ffc83e','o':'ff8a20','w':'fff4d4'},tol=4)
        for k in range(3): h.cone((2-k*3,-7.2-k*.3,(k%2)*2-1),(1-k*3.4,-12-k*.6,(k%2)*2-1),2.4,.9,SMO,1.5,g)
    return n
C=dict(yaw=34,pitch=19,size=(248,160),foot=(108,30),zoom=1.0)
D=lambda yaw=34,**k:render(tort(k),**{**C,'yaw':yaw})
def rows():
    N0=[(34,22),(44,28),(51,36)]; h=.15
    idle=[D(hour=h),D(hour=h,nk=[(34,21),(44,26.4),(51,33.6)],y=-.6,hp=-8),D(hour=h,nk=[(34,20.4),(44,25.6),(51,32.4)],y=-1,hp=-9,tail=1.4),D(hour=h,nk=[(34,21),(44,27),(51,34.6)],y=-.4,eye='shut')]
    wk=[D(hour=h,FN=(8,0),HN=(-6,0),FF=(-6,0),HF=(8,0),y=-1),D(hour=h,FN=(2,0),HN=(0,7),FF=(0,7),HF=(2,0),y=1,nk=[(34,23),(44,30),(52,38)]),D(hour=h,FN=(-6,0),HN=(8,0),FF=(8,0),HF=(-6,0),y=-1),D(hour=h,FN=(0,7),HN=(2,0),FF=(2,0),HF=(0,7),y=1,nk=[(34,21),(44,26),(52,33)])]
    hours=[D(hour=.3,nk=N0),D(hour=.55,nk=N0,eye='wide'),D(hour=.82,nk=[(34,24),(44,32),(52,42)],eye='wide',gt=2)]
    w1=[D(hour=h,nk=[(32,24),(38,30),(42,36)],eye='angry',x=-2),D(hour=h,nk=[(28,26),(30,33),(31,39)],eye='angry',x=-4,pitch=4,hp=2,FN=(-3,0))]
    a1=[D(hour=h,nk=[(40,20),(56,20),(68,23)],eye='angry',jaw=22,x=4,pitch=-4),D(hour=h,nk=[(42,16),(60,13),(76,15)],eye='angry',jaw=28,x=9,pitch=-7,FN=(9,0),FF=(6,0),hp=-2),D(hour=h,nk=[(42,16),(58,14),(72,17)],eye='angry',jaw=2,x=8,pitch=-6,FN=(9,0),FF=(6,0)),D(hour=h,nk=[(36,22),(46,27),(54,33)],x=2)]
    w2=[D(hour=1,nk=[(34,28),(42,40),(46,52)],eye='wide',y=-2),D(hour=1,glow=.55,nk=[(34,30),(40,46),(42,60)],eye='glow',pitch=8,y=1,jaw=6,gt=3),D(hour=1,glow=1,eye='glow',pitch=24,y=11,FN=(8,26,-20),FF=(6,24,-20),nk=[(36,40),(42,54),(46,66)],jaw=10)]
    a2=[D(hour=1,glow=1,y=-5,pitch=-7,FN=(11,0),FF=(9,0),HN=(-6,0),HF=(-6,0),nk=[(38,16),(50,14),(62,12)],jaw=26,eye='glow'),D(hour=1,glow=.8,y=-3,pitch=-4,FN=(11,0),FF=(9,0),HN=(-6,0),HF=(-6,0),nk=[(38,18),(50,18),(60,20)],jaw=16,eye='angry'),D(hour=0,y=-4,FN=(6,0),FF=(4,0),nk=[(34,15),(44,11),(53,9)],eye='shut',jaw=4,hp=-2)]
    hit=[D(hour=h,nk=[(30,26),(34,36),(32,45)],eye='wide',hp=10,jaw=12,x=-7,pitch=8,roll=6,FN=(6,9),FF=(2,0))]
    sh=[D(hour=.3,nk=[(30,20),(34,18),(36,16)],y=-9,eye='angry'),D(hour=.45,head=0,legs=0,y=-22)]
    back=dict(flip=1,hour=0,y=14)
    st=[D(**back,roll=160,eye='wide',FN=(8,52),FF=(-4,56),HN=(-6,54),HF=(8,58),nk=[(36,16),(46,10),(56,8)]),D(**back,roll=195,eye='wide',FN=(-6,58),FF=(8,50),HN=(8,56),HF=(-8,52),nk=[(38,10),(47,4),(57,3)],jaw=10)]
    de=[D(hour=.15,nk=[(34,20),(43,19),(51,18)],y=-8,eye='shut',hp=-4),D(hour=0,nk=[(31,17),(36,16),(42,15)],y=-15,eye='shut'),D(hour=0,head=0,legs=0,y=-22)]
    return [('Idle','dozes, one hour lit',idle,'18 16 18 14'),('Walk','plods',wk,'12 10 12 10'),('Hours climb','each turn lights more of the dial',hours,'hold hold hold'),('Warning 1','draws its neck back',w1,'12 24'),('Attack 1','snaps the long way',a1,'4 8 14 12'),('Warning 2','noon: the whole dial lights and it rears',w2,'14 14 26'),('Attack 2','slams down and flashes',a2,'6 16 30'),
        ('Shell','pulls in and waits',sh,'10 hold'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','tipped onto its back',st,'14 14'),('Defeated','goes to sleep inside',de,'16 16 hold')]
NOTE="""## How it fights
- A desert tortoise whose shell is a sundial. The lit hours are a clock the player can read: more light every turn (`Hours climb`).
- **Snap (Attack 1):** draws the neck back, then shoots it a long way forward.
- **Noon (Attack 2):** when the whole dial is lit it rears up, slams down and flashes, a heavy hit on the whole side. Afterwards the dial is dark and it is slow.
- Holding it in time also holds the dial, so noon can be put off.
- **The opening:** knock it onto its back (`Staggered`) to set the dial back to nothing.

## Effects it needs, on their own layer (for "Draw battle effects")
- A white-gold flash with rays for noon, with a warm wash over the screen.
- A dust ring where it slams down.
- A small spark as each hour lights.
"""
SEQ=[('Idle',0,None),('Walk',-.4,None),('Walk',-.4,None),('Hours climb',0,None),('Warning 1',0,None),('Attack 1',-.3,'hit',4),('Idle',.3,None),('Warning 2',0,None),('Attack 2',-.5,'guard',0),('Idle',.5,None),('Shell',0,'chop'),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('noon-tortoise','Noon Tortoise','Desert foe. Its shell counts the hours, and noon is bad news. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(1.10,1.0,.84),.85),seq=SEQ,fx=440,sink=9)
