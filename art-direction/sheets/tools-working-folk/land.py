"""Working folk, three: people of the land and the water. Miller, miner, farmer, shipwright, beekeeper, flower seller."""
from services import *
CAST={}
def smudged(skin,pat): return Mat(' '.join('%02x%02x%02x'%tuple(int(v) for v in c) for c in M(SKINS[skin],bias=.20,gain=.8).r),bias=.21,gain=.8,pat=pat)
def puffs(F,c,n,r,s,m,m2=None,seed=2): q=np.random.default_rng(seed); g=F.S.grp(); [F.S.ell(c+F.Rp@V(q.uniform(-1,1)*r,0,q.uniform(-1,1)*r*.8)+V(0,q.uniform(-1,1)*r*.7,0),F.Rp,V(1,1,1)*s*q.uniform(.7,1.3),m if i%3 or not m2 else m2,1.0,g) for i in range(n)]
# ================================================================ MILLER: a round man dusted white all over, floppy cap, powder-blue smock, a sack on his shoulder like a second head
POWD=M('8fa9c4'); POWDD=M('5f7896'); FLO=Mat('a89f92 cfc6b6 ebe3d2 fbf6ea fffffa',bias=.10); JUTE=M('c2a06a'); JUTED=M('8a6c40'); GRAIN=M('e3b64a')
def flopcap(m,band):
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); ring_h(F,4.4,7.5,7.4,1.5,band,tip=6,x=-1.0); S.ell(F.P(-1.6,7.4,0),F.Rh@rz(10),V(8.0,4.0,7.8)*h,m,1.8,g); S.ell(F.P(-5.6,8.0,3.0),F.Rh,V(5.0,4.2,5.0)*h,m,2,g); S.ell(F.P(-9.4,4.4,5.4),F.Rh,V(3.2,3.8,3.2)*h,m,2,g)
    return go
def jsack(F,c,R,k=1.0,tie=True,m=None):
    m=m or JUTE; S=F.S; g=S.grp(); S.ell(c,R,V(8.6,6.2,6.6)*k,m,3,g); S.ell(c+R@V(5,-.6,0)*k,R,V(6,5.8,6.2)*k,m,3,g); S.ell(c-R@V(5,.6,0)*k,R,V(6,5.6,6.2)*k,m,3,g)
    if tie: q=c+R@V(10.4,0,0)*k; S.cone(q,q+R@V(2.0,0,0)*k,2.2*k,1.5*k,m,1,g); S.cone(q+R@V(2.0,0,0)*k,q+R@V(5.0,.4,0)*k,1.7*k,3.2*k,m,.6,g); S.ring(q+R@V(1.9,0,0)*k,frame(R[:,1],R[:,2]),1.7*k,.7*k,RED)
def shsack(F): jsack(F,F.C(-8.5,F.b.tl+7.6,10.6),F.Rc@ry(24)@rz(14))
CAST['miller']=person('Miller','stout','fair',h_under(3.8,az=(-110,110)),'c9a877',title='white to the eyebrows since he was nine',trunk=T_(POWD,(front(1.6,8),FLO),(lambda x,y,z:(x>0)&(((z-3)/3.2)**2+((y-7)/3.0)**2<1),FLO)),seat=M('8d8172'),colour=(82,106,138),browm=FLO,bodyx=dict(bust=0),
  legs=dict(m=M('9a8d78'),shoe='clog',boot=M('a9793f')),arms=dict(kind='rolled',m=POWD,cuff=FLO),hat=flopcap(FLO,POWDD),face=dict(nose='bulb',fat=1.2,eye=(74,100,130),blush=1),beard=moustache(1.1,.5,FLO),
  extras=[lambda F:coat(C_(POWD,(lambda u,w:w>.90,POWDD),(lambda u,w:patch(u,w,.30,.60,.08,.22),FLO),(lambda u,w:patch(u,w,.66,.42,.07,.18,2),FLO)),L=.18 if F.p.get('sit') else .50,open_=4,flare=2.6,fold=7)(F),collar(FLO),belt(JUTED,4.4,1.3,knot=True)])
ML=CAST['miller']; ms=dict(hR=(-.14,.42,.60),eR=(-.3,-.6,1),gR='open',held=(shsack,)); ML['hold']=dict(ms); ML['stand']=dict(ms,hL=ONEHIP['hR'],eL=ONEHIP['eR']); ML['gait']=dict(step=.22,up=.10,bob=1.3,arm=.26,sway=5); ML['holdw']=lambda i,s:dict(hR=(-.14,.42+(0,.03,0,.03)[i],.60))
def hopper(F,x=31,H=35):
    S=F.S; c=G_(F,x,H,0); pl=lambda a,b,cc,d:S.cloth(np.array([[a,b],[d,cc]]),.8,WOODL,.1); X,Z=9,9; T=[c+F.Rp@V(X*a,0,Z*b) for a,b in((1,1),(1,-1),(-1,-1),(-1,1))]; B=[c+F.Rp@V(3*a,-11,3*b) for a,b in((1,1),(1,-1),(-1,-1),(-1,1))]; [pl(T[i],T[(i+1)%4],B[(i+1)%4],B[i]) for i in range(4)]; [S.cone(T[i],T[(i+1)%4],1.0,1.0,WOOD) for i in range(4)]; S.ell(c-V(0,1.2,0),F.Rp,(7.6,2.6,7.6),GRAIN)
    [S.cone(T[i],G_(F,x+F_[0]*9.6,1,F_[1]*9.6),1.2,1.2,WOOD) for i,F_ in enumerate(((1,1),(1,-1),(-1,-1),(-1,1)))]; S.cone(c-V(0,11,0),c-V(0,16,0),1.0,.8,GRAIN); S.box(G_(F,x,3,0),F.Rp,(5.6,3,5.6),.6,WOODL); S.ell(G_(F,x,6.2,0),F.Rp,(4.6,1.6,4.6),FLO)
def poursack(F,t=30,flow=1):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(2,3,0); R=F.Rp@rz(-t); jsack(F,c,R,.95,False); q=c+R@V(9.6,-.6,0); S=F.S; S.ell(q,R,(1.6,3.8,4.0),GRAIN)
    if flow: S.chain([q,q+F.Rp@V(2.6,-4,0),q+F.Rp@V(3.2,-12,0)],[1.8,1.5,1.3],GRAIN,.3); bits(F,q+V(0,-12,0)+F.Rp@V(3,0,0),6,5,GRAIN,3,.7)
def pinch(F,k=0):
    w=F.w[-1]; S=F.S; S.ell(w+V(0,2.4,0)+F.Rp@V(1,0,0),F.Rp,(3.2,1.8,3.0),FLO)
    if k: bits(F,F.w[1]-V(0,3.6,0),6,2.2,FLO,3,.7)
def sackseat(F):
    jsack(F,G_(F,-2,6.4,1),F.Rp@ry(80),1.15,True,JUTED); jsack(F,G_(F,-13,8,-3),F.Rp@ry(60)@rz(20),1.1)
zz=lambda F,k:[F.S.chain([F.P(6+4*i,11+6*i,-3)+F.Rp@V(a,b,0)*(1+.3*i) for a,b in((-1.5,1.6),(1.5,1.6),(-1.5,-1.6),(1.5,-1.6))],[.55]*4,WHITE,.05) for i in range(k)]
ML['rows']=[('Fills the hopper',[P_(yaw=28,lean=2,hR=(.60,-.06,-.04),hL=(.60,-.06,-.04),eR=(-.3,-.9,1),eL=(-.3,-.9,1),mouth='flat',held=[(hopper,),(poursack,-6,0)]),P_(yaw=28,lean=8,hpitch=-6,hR=(.72,.02,-.04),hL=(.72,.02,-.04),eR=(-.3,-.9,1),eL=(-.3,-.9,1),mouth='flat',held=[(hopper,),(poursack,38)]),P_(yaw=28,lean=10,hpitch=-8,hR=(.72,.08,-.04),hL=(.72,.08,-.04),eR=(-.3,-.9,1),eL=(-.3,-.9,1),mouth='smile',held=[(hopper,),(poursack,52)])],'20 14 24'),
 ('Beats off the dust',[P_(yaw=60,hpitch=4,eye='shut',mouth='flat',hR=(.20,-.30,.60),hL=(.20,-.30,.60),eR=(-.3,-.2,1),eL=(-.3,-.2,1),gR='open',gL='open'),P_(yaw=60,hpitch=6,eye='wince',mouth='flat',hR=(.36,-.56,-.06),hL=(.36,-.56,-.06),eR=(-.3,-.4,1),eL=(-.3,-.4,1),gR='open',gL='open',held=[(lambda F:puffs(F,F.C(11,8,-4),6,8,2.6,FLO),),(lambda F:puffs(F,F.C(2,2,14),5,6,2.2,FLO,seed=5),)])],'10 14'),
 ('Sneezes',[P_(yaw=60,lean=-10,hpitch=16,eye='shut',mouth='oh',brow=2,hR=(.40,.02,.20),hL=(.40,.02,.20),eR=(-.2,-1,.7),eL=(-.2,-1,.7),gR='open',gL='open'),P_(yaw=60,lean=24,hpitch=-14,bob=-2,eye='wince',mouth='shout',hR=(.30,-.60,.24),hL=(.30,-.60,.24),eR=(-.6,-.1,1),eL=(-.6,-.1,1),held=[(lambda F:puffs(F,F.P(17,-4,0),8,7,2.4,FLO),),(lambda F:puffs(F,F.P(2,12,2),6,7,2.4,FLO,seed=7),)]),P_(yaw=60,hpitch=-4,eye='side',mouth='wobble',brow=1,blush=1,hR=(.36,.06,-.18),eR=(0,-1,.7),gR='finger')],'26 16 36'),
 ('Feels the flour',[P_(yaw=58,hpitch=-8,mouth='flat',hR=(.56,-.10,.06),eR=(-.2,-.8,1),gR='finger',hL=(.60,-.40,.0),eL=(-.4,-.7,.8),gL='palm',held=(pinch,1)),P_(yaw=58,hpitch=4,eye='happy',mouth='smile',hR=(.56,.02,.04),eR=(-.2,-.8,1),gR='finger',hL=(.60,-.40,.0),eL=(-.4,-.7,.8),gL='palm',held=(pinch,0))],'24 40'),
 ('Nap on the sacks',[P_(yaw=52,bob=-17,sit=1,lean=-6,hpitch=-22,eye='shut',mouth='oh',fR=(.62,0,.24),fL=(.56,0,.24),kR=(.6,1,.5),kL=(.6,1,.5),hR=(.30,-.62,-.24),hL=(.30,-.66,-.22),eR=(-.4,-.3,1),eL=(-.4,-.3,1),held=[(sackseat,),(zz,k)]) for k in(1,2)],'40 40')]+[('Laugh',laugh(),'8 8'),('Surprise',shock(),'40'),('Sad',sad(),'60')]
# ================================================================ MINER: square-built woman, brass helmet with a lit candle, one thick braid, coal on her cheeks, a pick over her shoulder
OCHR=M('c9892f'); OCHRD=M('8f5c1c'); DENIM=M('4a4a5e'); DENIMD=M('2f2e3e'); COAL=Mat('14131a 25242e 3b3a46 5b5a66 8a8894'); GEMC=Mat('0f5a63 1f97a0 53d0cf a9f4ec ffffff',gloss=.6,bias=.08); ORE=Mat('2f2a33 4c4650 6d6670 928a90 b9b2b4')
def coalface(l,loc,n,info):
    x,y,z=loc[:,0],loc[:,1],loc[:,2]
    if info=='skull': return (l,[((x>0)&(patch(z,y,-4.2,-1.6,2.0,1.1)|patch(z,y,3.4,3.9,1.8,.9,2)),SOOTP)])
    return l
def lamphat(F):
    S=F.S; h=F.b.hs; R=F.Rh@rz(-4); S.ell(F.P(-.6,4.4,0),R,V(8.4,6.6,8.2)*h,BRASS); disc(F,3.8,10.2,9.6,1.0,BRASS,tip=-6,x=.6); S.ell(F.P(-.6,7.4,0),R,V(8.2,4.4,1.1)*h,LEAD); q=F.P(7.8,6.6,0); S.box(q,R,V(1.0,1.6,2.0)*h,.4,IRON); S.cone(q+F.Rh@V(1.4,-.6,0),q+F.Rh@V(1.6,3.4,0),1.35,1.3,CREAM); S.ell(q+F.Rh@V(1.6,6.4,0),F.Rh,(1.5,2.6,1.5),FIREC)
def pick(F,h=1,d=(0,1,0),up=14,dn=12,side=None):
    w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; t=w+D*up; S.cone(w-D*dn,t+D*2,1.05,1.05,WOODL); X=nrm(np.cross(D,F.Rp@A(*(side or (0,0,1))))); S.chain([t-X*11-D*3.4,t-X*6-D*.6,t+D*.2,t+X*6-D*.6,t+X*11-D*3.4],[.5,1.3,1.8,1.3,.5],STEEL,.3); return t
def shpick(F): 
    w=F.w[1]; e=F.C(-10,F.b.tl+6,F.b.sw+1.5); D=nrm(e-w); t=e+D*2; S=F.S; S.cone(w-D*9,t+D*2,1.05,1.05,WOODL); X=nrm(V(0,1,0)-D*D[1]); S.chain([t-X*11-D*3.4,t-X*6-D*.6,t,t+X*6-D*.6,t+X*11-D*3.4],[.5,1.3,1.8,1.3,.5],STEEL,.3)
CAST['miner']=person('Miner','matron','rosy',h_braid('part',8,RED,-1),'a4481e',title='talks to the rock. The rock listens',trunk=T_(OCHR,*dungs(DENIM,6.6,15.0,5.2)),seat=DENIM,colour=(148,88,24),facem=smudged('rosy',coalface),bodyx=dict(bust=1.2,sw=9.4,limb=1.18),
  legs=dict(m=DENIM,shoe='boot',boot=LEA,cap=IRON,kneewrap=LEA),arms=dict(kind='rolled',m=OCHR,cuff=OCHRD,glove=LEAD),hat=lamphat,face=dict(nose='button',eye=(66,110,84),fat=.9),
  extras=[belt(LEAD,3.4,1.4,buckle=BRASS),pouch(LEA,-1,.8,.35,1.3),lambda F:ropecoil(F,F.W(-1.5,-2.0,max(F.b.pz,F.b.be[2])+2.4),F.Rp,4.6)])
MN=CAST['miner']; mp=dict(hR=(.36,-.30,.10),eR=(-.6,-.5,1),held=(shpick,)); MN['hold']=dict(mp); MN['stand']=dict(mp,hL=ONEHIP['hR'],eL=ONEHIP['eR']); MN['gait']=dict(step=.27,up=.13,bob=1.4,arm=.32,sway=3); MN['holdw']=lambda i,s:dict(hR=(.36,-.30+(0,.03,0,.03)[i],.10))
def rock(F,x=34,crack=0,gem=1):
    S=F.S; g=S.grp(); [S.box(G_(F,x+a,y,z),F.Rp@ry(t)@rz(q),(X,Y,Z),1.6,ORE,1.2,g) for a,y,z,t,q,X,Y,Z in((2,9,0,20,6,8,9,10),(6,22,-2,-25,-8,6,8,8),(-3,5,7,50,0,6,5,6),(3,15,6,10,14,6,6,5))]
    if gem: [S.cone(G_(F,x-5+a,y,z),G_(F,x-8+a,y+q,z+1),1.5,.4,GEMC) for a,y,z,q in((0,16,5,2.6),(1,12,8,-1.6),(1,20,1,3))]
    if crack: bits(F,G_(F,x-6,19,2),8,7,SPARK,5,.8); bits(F,G_(F,x-8,16,4),6,9,ORE,8,1.5)
def shovel(F,load=0,d=(1,-.55,0),L=12):
    a,b=F.w[1],F.w[-1]; D=nrm(b-a); S=F.S; S.cone(a-D*5,b+D*L,1.0,1.0,WOODL); S.cone(a-D*5-F.Rp@V(0,0,2.2),a-D*5+F.Rp@V(0,0,2.2),.9,.9,WOODL); e=b+D*(L+4); R=frame(D,V(0,1,0)); S.box(e,R,(5.2,.7,3.8),.5,STEEL)
    if load: S.ell(e+R@V(0,2.0,0),R,(4.4,2.4,3.6),COAL); [S.ell(e+R@V(x,3.6,z),R,(1.8,1.5,1.7),COAL) for x,z in((-1.6,1.2),(1.4,-1),(.2,.6))]
def pile(F,x=30,n=1): S=F.S; g=S.grp(); q=np.random.default_rng(4); [S.ell(G_(F,x+q.uniform(-8,8),2+q.uniform(0,5)*(1 if abs(i-7)<4 else .3),q.uniform(-7,7)),F.Rp@ry(i*40),V(1,1,1)*q.uniform(2.6,3.8),COAL if i%5 else ORE,.4,g) for i in range(15)]
def minecart(F,t=0,x=34):
    S=F.S; c=G_(F,x,19,0); S.box(c,F.Rp,(12,9.6,8.6),1.0,WOOD); [S.box(c+V(0,y,0),F.Rp,(12.6,.9,9.2),.3,IRON) for y in(-8.2,8.6)]; q=np.random.default_rng(6); [S.ell(c+V(0,10+q.uniform(0,2.6),0)+F.Rp@V(q.uniform(-8,8),0,q.uniform(-5,5)),F.Rp,V(1,1,1)*q.uniform(2.4,3.6),COAL if i%4 else GEMC if i==4 else ORE) for i in range(13)]
    for a in(1,-1):
        for z in(9.0,-9.0): 
            o=G_(F,x+7.4*a,4.6,z); S.ell(o,F.Rp,(4.4,4.4,1.1),IRON); S.ell(o+F.Rp@V(0,0,np.sign(z)*.9),F.Rp,(1.3,1.3,.6),BRASS); w=t*math.pi/4; [S.cone(o+F.Rp@V(math.cos(w+j*1.571)*1.4,math.sin(w+j*1.571)*1.4,np.sign(z)*1.0),o+F.Rp@V(math.cos(w+j*1.571)*3.2,math.sin(w+j*1.571)*3.2,np.sign(z)*.9),.45,.45,STEEL) for j in range(4)]
    h=(F.w[1]+F.w[-1])/2+F.Rp@V(1,0,0); S.cone(h-F.Rp@V(0,0,7),h+F.Rp@V(0,0,7),1.0,1.0,IRON); [S.cone(h+F.Rp@V(0,0,7*k),c+F.Rp@V(-12,4,7*k),.9,.9,IRON) for k in(1,-1)]
def gem(F,k=1.0): w=F.w[-1]+V(0,4.2*k,0)+F.Rp@V(1,0,0); S=F.S; [S.cone(w+F.Rp@V(x,-1.5,z)*k,w+F.Rp@V(x*1.9,y,z*1.9)*k,1.9*k,.5*k,GEMC) for x,y,z in((0,6,0),(1.6,3.8,.6),(-1.6,4.2,-.6),(.2,3.2,1.8))]; S.ell(w-V(0,1.8*k,0),F.Rp,V(3.4,2.0,3.2)*k,ORE)
def spark4(F,q,r=3): S=F.S; [S.cone(q-d*r,q+d*r,.45,.45,WHITE) for d in(V(0,1,0),F.Rp@V(1,0,0))]
both=lambda x,y,z=-.06:dict(hR=(x,y,z),hL=(x+.10,y+.06,z))
MN['rows']=[('Swings the pick',[P_(yaw=26,lean=-8,hpitch=8,fR=(-.20,0,.18),fL=(.22,0,.18),hR=(.06,.56,.0),hL=(.20,.62,-.10),eR=(.2,-.2,1),eL=(.3,-.2,1),mouth='flat',brow=-1,held=[(rock,),(pick,1,(-.75,.66,0),13,4)]),P_(yaw=26,lean=4,fR=(-.20,0,.18),fL=(.22,0,.18),hR=(.56,.36,-.02),hL=(.62,.30,-.10),eR=(-.1,-.4,1),eL=(-.1,-.4,1),mouth='shout',brow=-1,held=[(rock,),(pick,1,(.62,.78,0),13,4)]),P_(yaw=26,lean=24,hpitch=-6,bob=-2.6,fR=(-.20,0,.18),fL=(.26,0,.18),hR=(.60,-.52,-.02),hL=(.70,-.54,-.10),eR=(-.3,-.4,1),eL=(-.3,-.4,1),eye='wince',mouth='grin',held=[(rock,34,1),(pick,1,(.98,.12,0),13,4)])],'16 4 16'),
 ('Shovels',[P_(yaw=34,lean=26,hpitch=-10,bob=-4,fR=(-.16,0,.18),fL=(.24,0,.18),hR=(.26,-.44,.10),hL=(.60,-.84,-.04),eR=(-.6,0,1),eL=(-.3,-.4,1),mouth='flat',held=[(pile,),(shovel,0)]),P_(yaw=34,lean=6,fR=(-.16,0,.18),fL=(.24,0,.18),hR=(.26,-.40,.10),hL=(.74,-.30,-.04),eR=(-.6,0,1),eL=(-.3,-.5,1),mouth='grin',held=[(pile,),(shovel,1)]),P_(yaw=34,lean=-4,twist=-14,fR=(-.16,0,.18),fL=(.24,0,.18),hR=(.34,-.30,.10),hL=(.74,-.02,-.04),eR=(-.6,0,1),eL=(-.3,-.5,1),mouth='grin',held=[(pile,),(shovel,1)])],'14 12 14'),
 ('Pushes the cart',[P_(p,lean=18,hR=(.72,-.56,.02),hL=(.72,-.56,.02),eR=(-.4,-.6,1),eL=(-.4,-.6,1),brow=-1,held=(minecart,i)) for i,p in enumerate(walk(20,MN))],'8 8 8 8'),
 ('Something shiny',[P_(yaw=56,lean=8,hpitch=-8,eye='wide',brow=2,mouth='oh',hL=(.70,-.30,.02),eL=(-.4,-.8,.7),gL='palm',hR=(.34,-.40,.10),eR=(-.6,-.4,1),held=(gem,.9)),P_(yaw=62,lean=-5,hpitch=10,bob=1,eye='happy',mouth='laugh',hL=(.34,.80,.26),eL=(.1,-.4,1),gL='palm',hR=(-.04,-.80,.44),eR=(-1,.1,.7),held=[(gem,1.1),(lambda F:[spark4(F,F.w[-1]+F.Rp@V(6,9,2)),spark4(F,F.w[-1]+F.Rp@V(-5,5,3),2)],)])],'30 50'),
 ('Lifts the lamp',[P_(yaw=56,lean=6,hpitch=2,eye='wide',mouth='flat',hL=(.62,.42,.14),eL=(.1,-1,.6),hR=(.30,-.40,.10),eR=(-.6,-.4,1),held=(lambda F:lantern(F,-1,3),))],'50')]+[('Laugh',[P_(p,mp) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],mp)],'40'),('Sad',[P_(sad()[0],mp)],'60')]
# ================================================================ FARMER: long and weathered, straw hat with a bite out of it, green waistcoat, trousers rolled over bare shins, a hoe taller than the fence
STRAWH=M('d9b050'); GRNW=M('4c7040'); GRNWD=M('304a2a'); KHAK=M('9a7a50'); SOIL=Mat('2a1a14 422a1e 5e3f2c 7e5a3f a07c5c')
def oldstraw(F):
    S=F.S; h=F.b.hs; R=F.Rh@rz(7); S.cone(F.P(-1.2,5.0,0),F.P(-2.4,10.2,0),7.6*h,5.6*h,STRAWH); n=26; G=np.zeros((3,n+1,3))
    for i in range(3):
        for j in range(n+1): a=2*math.pi*j/n; r=(6.4+4.8*i+(.9*math.sin(a*5+1) if i==2 else 0)-(3.6 if i==2 and 3<=j<=4 else 0))*h; G[i,j]=F.P(-1.0,0,0)+R@V(math.cos(a)*r,5.6*h-.7*i-(.9 if math.cos(a)<-.3 and i==2 else 0),math.sin(a)*r)
    S.cloth(G,.75,STRAWH,.3); ring_h(F,6.4,7.8,7.7,1.0,RED,tip=7,x=-1.6); S.chain([F.P(-6,6,5),F.P(-9,9.4,6.4),F.P(-13,11.4,7.2)],[.5,1.1,.3],GREENV,.2)
def hoe(F,h=1,d=(0,1,0),up=None,dn=None,foot=None):
    S=F.S; w=F.w[h]; 
    if foot is not None: b=G_(F,*foot); D=nrm(w-b); up=62-np.linalg.norm(w-b); dn=np.linalg.norm(w-b)
    else: D=nrm(F.Rp@A(*d))
    t=w+D*up; S.cone(w-D*dn,t,1.05,1.05,WOOD); X=nrm(np.cross(D,F.Rp@V(0,0,1))); S.chain([t,t+X*2.6+D*1.4,t+X*6.0+D*.4],[1.0,.9,.9],IRON,.2); S.box(t+X*6.8-D*.4,frame(X,D),(.7,2.6,4.0),.3,STEEL); return t
def hoework(F,L=64): 
    a,b=F.w[1],F.w[-1]; D=nrm(b-a); S=F.S; t=b+D*L; S.cone(a-D*9,t,1.05,1.05,WOOD); X=nrm(np.cross(D,F.Rp@V(0,0,1))); X=X if X[1]<0 else -X; S.chain([t,t+D*1.6+X*2,t+X*5.4],[1.0,.9,.9],IRON,.2); S.box(t+X*6.4,frame(X,D),(2.6,.7,3.8),.3,STEEL)
def furrow(F,x=30,n=0,k=1.0): S=F.S; g=S.grp(); [S.ell(G_(F,x+i*6-12,.2,0),F.Rp@ry(i*30),(5.4,2.4*k,8.6),SOIL,1.4,g) for i in range(4)]; (bits(F,G_(F,x-2,4,0),9,8,SOIL,3,1.5) if n else None)
CAST['farmer']=person('Farmer','lean','tan',h_under(3.6,az=(-104,104)),'9a9088',title='it will rain Thursday. My knee says so',trunk=T_(GRNW,(front(1.9),CREAM),(vneck(23,8,.6),CREAM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-2.3)<.5),GRNWD)),seat=KHAK,colour=(60,92,50),hairm=GREYW,browm=GREYW,bodyx=dict(hunch=9,hip=37),
  legs=dict(kind='shorts',m=KHAK,shoe='boot',boot=LEA,cuff=CREAM,sock=M('8a4a3a')),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),hat=oldstraw,beard=muttons(GREYW),face=dict(nose='long',eye=(80,104,120),age=1,jaw=1.0),
  extras=[scarf(RED,1,4),buttons(BRASS,3,1.9,.15,.6),lambda F:[F.S.chain([F.C(F.b.ch[0]*.4,F.b.tl+1,4.6*k),F.C(F.b.ch[0]*1.06,F.b.tl*.7,4.4*k),F.C(F.b.be[0]*1.10,F.b.tl*.1,4.0*k)],[.8]*3,LEAD,.1) for k in(1,-1)],belt(LEAD,2.6,1.1,buckle=BRASS)])
FM=CAST['farmer']; fh=dict(hR=(.30,-.26,.34),eR=(-.7,-.6,.8),held=(hoe,1,None,None,None,(5,0,12.5))); FM['hold']=dict(fh); FM['stand']=dict(fh,hL=POCKET['hL'] if 'hL' in POCKET else (.10,-.84,.10)); FM['gait']=dict(step=.24,up=.12,bob=1.1,arm=.28,lean=2)
FM['holdw']=lambda i,s:dict(hR=(.30,-.26+(0,.04,0,.04)[i],.34),held=(hoe,1,None,None,None,(5+(6,0,-6,0)[i],(0,3,0,3)[i],12.5)))
def seedbag(F): b,S=F.b,F.S; c=F.C(b.be[0]+3.6,2.0,-3.0); g=S.grp(); S.ell(c,F.Rc,(4.6,5.4,6.4),CREAM,2,g); S.ring(c+F.Rc@V(0,4.6,0),frame(F.Rc[:,0],F.Rc[:,2]),4.4,.9,CREAM); S.ell(c+F.Rc@V(0,4.4,0),F.Rc,(3.6,1.1,4.6),GRAIN); S.chain([c+F.Rc@V(0,4.6,5.6),F.C(b.ch[0]*1.1,b.tl*.6,5),F.C(0,b.tl+2.6,5.2),F.C(-b.ch[0],b.tl*.7,0)],[.9]*4,CREAM,.2); S.chain([c+F.Rc@V(-2,4.6,-5.0),F.C(0,b.tl*.3,-b.be[2]-1)],[.9]*2,CREAM,.2)
def seeds(F): q=np.random.default_rng(8); w=F.w[1]; [F.S.ell(w+F.Rp@V(3+i*1.9+q.uniform(-1,1),2.5-(i*.42)**2+q.uniform(-1.6,1.6),q.uniform(-4,4)),F.Rp,(.95,.8,.8),GRAIN) for i in range(13)]
def turnipg(F,c,k=1.0,wob=0,root=1):
    S=F.S; g=S.grp(); T2=Mat('6a2a52 a04a7c cf7fa6 f0b8cc ffe4ea'); S.ell(c,F.Rp,V(10,8.6,10)*k,WHITE,2,g); S.ell(c+V(0,3.6,0)*k,F.Rp,V(8.8,5.8,8.8)*k,T2,2,g); (S.cone(c-V(0,6,0)*k,c-V(0,14,0)*k+F.Rp@V(2,0,0),3.0*k,.4,WHITE,2,g) if root else None)
    for i in range(6): a=i*1.05; o=c+V(0,8*k,0); S.chain([o,o+F.Rp@V(math.cos(a)*3.6+wob,6,math.sin(a)*3.6)*k,o+F.Rp@V(math.cos(a)*8.4+wob*2,8.6,math.sin(a)*8.4)*k],[1.0*k,2.0*k,.6*k],GREENV,.2)
def pullt(F,h=0):
    S=F.S; c=G_(F,22,7+h,0); g=S.grp(); [S.ell(G_(F,22+11*math.cos(i*.9),1.2,11*math.sin(i*.9)),F.Rp,(5,2.6+(i%2),5),SOIL,1.4,g) for i in range(7)]; turnipg(F,c,.9,0,0); (bits(F,G_(F,22,6,4),8,14,SOIL,3,1.5) if h else None); m=(F.w[1]+F.w[-1])/2
    for k in(1,-1): S.chain([c+V(0,8,0),(c+V(0,8,0)+m)/2+F.Rp@V(2,0,2*k),m+F.Rp@V(0,0,1.6*k)],[1.2,1.8,1.2],GREENV,.2)
hw=lambda **k:P_(dict(yaw=32,fR=(-.16,0,.18),fL=(.22,0,.18)),k)
FM['rows']=[('Hoes the row',[hw(lean=0,hpitch=0,hR=(.22,-.06,.10),hL=(.56,.26,-.04),eR=(-.3,-.5,1),eL=(-.2,-.6,1),mouth='flat',held=[(furrow,42),(hoework,32)]),hw(lean=16,hpitch=-8,bob=-1,hR=(.28,-.26,.10),hL=(.60,-.74,-.04),eR=(-.6,-.2,1),eL=(-.3,-.4,1),mouth='flat',held=[(furrow,42,1),(hoework,)]),hw(lean=8,hpitch=-6,hR=(.04,-.30,.16),hL=(.38,-.76,-.02),eR=(-.8,0,1),eL=(-.4,-.3,1),mouth='flat',held=[(furrow,42),(hoework,)])],'14 12 14'),
 ('Sows the field',[P_(p,hR=((.46,-.50,-.10),(.46,-.50,-.10),(.62,-.10,.34),(.50,-.20,.70))[i],eR=(-.5,-.3,1),gR='fist' if i<2 else 'open',hL=(.40,-.54,-.04),eL=(-.5,-.3,1),held=[(seedbag,)]+([(seeds,)] if i==2 else [])) for i,p in enumerate(walk(24,FM))],'9 9 9 9'),
 ('Leans on the hoe',[P_(yaw=60,lean=12,hpitch=-2,eye='shut' if i else 'open',mouth='smile',fL=(.10,0,.10),fR=(.02,0,.2),hR=(.66,-.18,-.10),hL=(.66,-.12,-.16),eR=(-.2,-.6,1),eL=(-.2,-.6,1),held=(hoe,1,None,None,None,(20,0,0))) for i in(0,1)],'50 50'),
 ('Reads the weather',[P_(fh,yaw=60,lean=-6,hpitch=18,eye='squint' if 0 else 'side',brow=2,mouth='flat',hL=(.30,.66,.20),eL=(.1,-.6,1),gL='finger'),P_(fh,yaw=60,hpitch=0,eye='shut',mouth='smirk',brow=1,hL=(.24,-.86,.04),eL=(-.5,-.2,.8),tL=None)],'40 40'),
 ('Prize turnip',[P_(yaw=36,lean=24,hpitch=-10,bob=-4,fR=(-.10,0,.24),fL=(.16,0,.24),hR=(.62,-.62,-.06),hL=(.62,-.62,-.06),eR=(-.3,-.2,1),eL=(-.3,-.2,1),brow=-1,mouth='flat',held=(pullt,0)),P_(yaw=36,lean=-14,hpitch=6,bob=-3,fR=(.02,0,.24),fL=(.30,0,.24),hR=(.80,-.42,-.06),hL=(.80,-.42,-.06),eR=(-.3,-.2,1),eL=(-.3,-.2,1),eye='wince',brow=-1,mouth='grin',held=(pullt,5)),P_(yaw=62,lean=-4,hpitch=8,eye='happy',mouth='laugh',hR=(.16,.86,.12),hL=(.16,.86,.12),eR=(.1,-.3,1),eL=(.1,-.3,1),gR='palm',gL='palm',held=(lambda F:turnipg(F,(F.w[1]+F.w[-1])/2+V(0,8.4,0),1.0,1),))],'16 16 50')]+[('Laugh',[P_(p,fh) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],fh)],'40'),('Sad',[P_(sad()[0],fh)],'60')]
# ================================================================ SHIPWRIGHT: a mountain of a man, bald, gold earring, bare tarred arms, rust sash, a curved ship's rib on one shoulder
TARB=M('3f5a78'); TARBD=M('26384e'); SASH=M('b5502c'); OAK=Mat('55341c 83562f ad7a44 d0a066 edc994',pat=grain); TARM=Mat('0f0d12 1f1b22 36303a 5a525c 9a929a',gloss=.4); SAILC=M('cfc0a0')
def rib(F,c,R,k=1.0):
    n=7; P=[c+R@V(-27+9*i,9-((i-3)/3)**2*11,0)*k for i in range(n)]; [F.S.box((P[i]+P[i+1])/2,frame(P[i+1]-P[i],R[:,1]),(5.6*k,2.3*k,1.9*k),.5,OAK) for i in range(n-1)]; [F.S.ell(P[i]+R@V(0,0,2.0)*k,R,(.8,.8,.5),IRON) for i in(1,3,5)]
def shrib(F): rib(F,F.C(-2,F.b.tl-4.6,F.b.sw*1.12),F.Rc@ry(6)@rz(2),.92)
def sashf(F):
    b,S=F.b,F.S; belt(SASH,3.6,2.4,grow=.9)(F); q=F.W(b.be[0]*.7,3.2,-b.be[2]*.8); S.chain([q,q+F.Rp@V(2.0,-6,-.6),q+F.Rp@V(1.6,-13,-1.4)+A(*F.p.wind)],[1.7,1.9,2.3],SASH,.4); S.chain([q,q+F.Rp@V(1.0,-4,-2.0),q+F.Rp@V(.4,-9,-3.0)],[1.6,1.7,2.0],SASH,.4)
CAST['shipwright']=person('Shipwright','big','deep',lambda F:None,'1a1214',title='wood remembers being a tree',trunk=T_(TARB,(front(2.4,9),M(SKINS['deep'])),(vneck(25,9,.8),M(SKINS['deep'])),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-3.2)<.7)&(y>8),TARBD)),seat=SAILC,colour=(46,68,94),bodyx=dict(hunch=3),
  legs=dict(m=SAILC,shoe='boot',boot=LEAD),arms=dict(kind='none',m=TARB,wrap=LEA),beard=beard(3.4,1.0,True),face=dict(nose='broad',eye=(66,44,30),earring=GOLD,jaw=1.05),
  extras=[sashf,lambda F:(lambda q:[F.S.cone(q+V(0,3,0),q-V(0,8,0),1.0,1.0,WOODL),F.S.box(q+V(0,4,0),F.Rp,(3.2,1.7,1.7),.4,WOOD)])(F.W(-1,1.0,F.b.pz+2.6))])
SW=CAST['shipwright']; sr=dict(hR=(.50,.02,.16),eR=(-.3,-1,.8),gR='open',held=(shrib,)); SW['hold']=dict(sr); SW['stand']=dict(sr,hL=ONEHIP['hR'],eL=ONEHIP['eR']); SW['gait']=dict(step=.27,up=.12,bob=1.3,arm=.30,sway=4); SW['sidex']=dict(); SW['holdw']=lambda i,s:dict(hR=(.50,.02+(0,.03,0,.03)[i],.16))
def beamw(F,x=30,H=25):
    S=F.S; S.box(G_(F,x+3,H,0),F.Rp,(17,3.8,3.8),.6,OAK); S.box(G_(F,x+3,H+3.8,0),F.Rp,(16.4,.5,3.4),.3,PALEW)
    for a in(-9,14): [S.cone(G_(F,x+a-3*k,1,5*k),G_(F,x+a+3*k,H-3,-3*k),1.3,1.2,WOOD) for k in(1,-1)]
def adze(F,d,hit=0):
    a=F.w[1]; D=nrm(F.Rp@A(*d)); S=F.S; t=a+D*17; S.cone(a-D*4,t,1.05,1.1,WOODL); X=nrm(np.cross(D,F.Rp@V(0,0,1))); S.box(t+X*1.0,frame(X,D),(2.4,1.7,1.7),.4,IRON); S.box(t+X*5.4-D*1.2,frame(X-D*.35,D),(3.2,.6,3.2),.3,STEEL)
    if hit: bits(F,t+X*8,8,7,PALEW,4,1.5,2)
def hull(F,x=30,H=34):
    S=F.S
    for i in range(8): y=4+i*6.4; q=G_(F,x+1.8*math.sin(i*.75)*1.6,y,0); S.box(q,F.Rp@rz(-10+4*i),(1.6,2.9,16),.4,OAK if i%2 else PLK); [S.ell(q+F.Rp@V(-1.7,0,z),F.Rp,(.6,.8,.8),IRON) for z in(-11,0,11)]
    [S.box(G_(F,x+5,27,z),F.Rp,(1.8,27,1.8),.4,WOOD) for z in(-12,12)]; S.box(G_(F,x-.2,39.2,-3),F.Rp,(1.4,.8,12),.2,TARM)
def caulk(F,d,hit=0):
    S=F.S; w=F.w[-1]; S.cone(w-F.Rp@V(3,0,0),w+F.Rp@V(5.4,-.4,0),.9,.7,STEEL); S.ell(w-F.Rp@V(3.4,0,0),F.Rp,(.8,1.6,1.6),STEEL); a=F.w[1]; D=nrm(F.Rp@A(*d)); S.cone(a-D*2,a+D*8,.95,.95,WOODL); t=a+D*9.4; S.box(t,frame(np.cross(D,F.Rp@V(0,0,1)),D),(5.4,1.9,1.9),.6,WOOD); [S.ring(t+nrm(np.cross(D,F.Rp@V(0,0,1)))*4.6*k,frame(D,F.Rp@V(0,0,1)),2.0,.5,IRON) for k in(1,-1)]
    if hit: bits(F,w+F.Rp@V(-3,2,0),5,4,SPARK,4,.7)
def longplank(F,y=0):
    a=F.w[-1]+V(0,1.4,0); S=F.S; D=nrm(F.Rp@V(1,.02,0)); c=a+D*4; S.box(c,frame(D,V(0,1,0)),(26,.95,2.8),.3,PLK)
def tarpot(F,x=22):
    S=F.S; pot(F,(x,0),0,8.5,10,IRON,TARM); w=F.w[1]; S.cone(w+V(0,8,0)-F.Rp@V(2,0,0),G_(F,x,11,0),1.0,1.0,WOODL)
sw=lambda **k:P_(dict(yaw=26,fR=(-.18,0,.2),fL=(.22,0,.2)),k)
SW['rows']=[('Adzes the beam',[sw(lean=-2,hpitch=0,hR=(.24,.46,.10),hL=(.40,.36,-.10),eR=(.1,-.3,1),eL=(.0,-.5,1),mouth='flat',held=[(beamw,),(adze,(-.2,1,0))]),sw(lean=10,hpitch=-6,hR=(.60,.06,.06),hL=(.62,-.10,-.06),eR=(-.2,-.4,1),eL=(-.3,-.4,1),mouth='flat',brow=-1,held=[(beamw,),(adze,(.8,.62,0))]),sw(lean=22,hpitch=-12,bob=-1,hR=(.62,-.44,.06),hL=(.62,-.56,-.06),eR=(-.4,-.2,1),eL=(-.4,-.2,1),mouth='grin',brow=-1,held=[(beamw,),(adze,(1,-.42,0),1)])],'14 4 16'),
 ('Caulks a seam',[sw(lean=4,hpitch=-6,hL=(.62,-.62,-.04),eL=(-.3,-.6,1),hR=(.10,.10,.40),eR=(-.4,-.2,1),mouth='flat',held=[(hull,),(caulk,(.1,1,0))]),sw(lean=8,hpitch=-6,hL=(.62,-.62,-.04),eL=(-.3,-.6,1),hR=(.36,-.46,.16),eR=(-.5,-.2,1),eye='wince',mouth='flat',held=[(hull,),(caulk,(.35,.94,0),1)])],'14 12'),
 ('Sights the plank',[P_(yaw=30,lean=4,hpitch=2,htilt=4,eye='wince',mouth='flat',brow=-1,hL=(.70,.22,-.16),eL=(-.1,-1,.6),gL='palm',hR=(.34,.20,-.10),eR=(-.2,-1,.8),gR='palm',held=(longplank,)),P_(yaw=30,lean=0,hpitch=0,eye='happy',mouth='smile',hL=(.66,.10,-.16),eL=(-.1,-1,.6),gL='palm',hR=(.32,.08,-.10),eR=(-.2,-1,.8),gR='palm',held=(longplank,))],'50 30'),
 ('Stirs the tar',[P_(yaw=44,lean=6,hpitch=-8,hR=(.60+.06*math.cos(a),-.26,.0+.10*math.sin(a)),hL=(.62+.06*math.cos(a),-.12,-.06+.08*math.sin(a)),eR=(-.4,-.4,1),eL=(-.4,-.4,1),mouth='flat',eye='wince' if i==2 else 'open',held=(tarpot,)) for i,a in enumerate((0,2.1,4.2))],'12 12 12'),
 ('Listens to the hull',[P_(yaw=30,lean=24,bob=-9,hpitch=2,htilt=-10,eye='shut',mouth='flat',fR=(-.20,0,.2),fL=(.18,0,.2),hL=(.62,-.24,-.06),eL=(-.2,-.8,1),gL='open',hR=(.30,-.50,.20),eR=(-.6,-.2,1),held=(hull,30)),P_(yaw=30,lean=4,hpitch=2,eye='happy',mouth='smile',hL=(.66,-.46,-.06),eL=(-.2,-.8,1),gL='open',fR=(-.20,0,.2),fL=(.18,0,.2),hR=ONEHIP['hR'],eR=ONEHIP['eR'],held=(hull,30))],'60 40')]+FEEL()
# ================================================================ BEEKEEPER: long cream coat, wide hat with the veil thrown back, big gloves, smoker on the belt and never fewer than three bees
COATC=M('e2d3ae'); COATCD=M('a8956a'); GAUZE=Mat('4a4640 6e695e 928c7c b5ae9a d6d0ba',bias=.05); HONEY=Mat('8a4a0c c97a14 f2aa2a ffd45e fff0a8',gloss=.5,bias=.12); HATK=M('b98a48'); SKEPD=M('7a5426'); SKEP=Mat('4a2f14 74501f a07830 c49c4c e0c078',pat=lambda l,loc,n,info:l+.16*np.sin(loc[:,1]*2.6)); GLOV=M('8a5a34')
def bee(F,q,k=1.0,d=1): S=F.S; X=F.Rp@V(d,0,0); S.ell(q,F.Rp,V(1.9,1.35,1.35)*k,GOLD); S.ell(q-X*.2*k,F.Rp,V(.55,1.5,1.5)*k,LEAD); S.ell(q+X*1.8*k,F.Rp,V(.8,.9,.9)*k,LEAD); [S.ell(q+V(0,1.9,0)*k+F.Rp@V(-.4*d,0,1.0*j)*k,F.Rp@rz(30*d),V(.7,1.4,.5)*k,WHITE) for j in(1,-1)]
def swarm(F,c,n,r,seed=1,k=.85): q=np.random.default_rng(seed); [bee(F,c+F.Rp@V(q.uniform(-1,1)*r,0,q.uniform(-1,1)*r*.6)+V(0,q.uniform(-1,1)*r*.7,0),k,1 if i%2 else -1) for i in range(n)]
def beehat(F):
    S=F.S; h=F.b.hs; R=F.Rh@rz(-3); g=S.grp(); S.cone(F.P(-.8,4.6,0),F.P(-.9,9.0,0),7.6*h,6.6*h,HATK,.6,g); disc(F,4.4,13,12.4,.95,HATK,tip=-3,x=-.4); down=F.p.get('veil'); ring_h(F,5.8,8.0,7.9,1.2,GAUZE,tip=3,x=-.8)
    if down:
        L=17; G=np.zeros((6,25,3))
        for i in range(6):
            for j in range(25): a=2*math.pi*j/24; t=i/5; r=(11.0-3.4*t**1.6+.5*math.sin(j*2.1)*t)*h; G[i,j]=F.P(-.4,4.0,0)+F.Rh@V(math.cos(a)*r,0,math.sin(a)*r*.96)-V(0,L*t*h,0)
        S.cloth(G,.6,NET,.3); ring_h(F,-12.0,7.4,7.4,.9,LEA,x=-.6)
    else:
        g=S.grp(); [S.ell(F.P(-.4,5.9,0)+F.Rh@V(math.cos(a)*9.8,.2+.5*math.sin(a*3),math.sin(a)*9.4)*h,F.Rh,V(2.6,1.7,2.6)*h,GAUZE,1.6,g) for a in np.linspace(math.radians(70),math.radians(290),9)]; S.chain([F.P(-9.6,5,2),F.P(-12.4,1,3),F.P(-12.4,-4,4)],[2.0,2.3,1.6],GAUZE,1.0,g)
NET=Mat('4c4844 6f6a62 938c80 b4ac9c d2cab6',pat=lambda l,loc,n,info:l)
def netpat(l,loc,n,info):
    u,w=loc[:,0],loc[:,1]; q=np.where(u>.5,u-1,u)*24; fa=(q/3.5)**2+((w-.40)/.40)**2<1; ey=np.abs(np.abs(q)-1.5)<.62; m=(u*72+w*26).astype(int)%4==0; return (l,[(fa,NFACE),(fa&ey&(w>.22)&(w<.40),WHITE),(fa&(np.abs(np.abs(q)-1.3)<.34)&(w>.22)&(w<.40),LEAD),(m&~ey,NLINE),(fa&(np.abs(q)<1.1)&(w>.50)&(w<.58),RED)])
NET.pat=netpat; NFACE=M('a86c4e'); NLINE=M('8a8274')
def smoker(F,q=None,R=None,smoke=0):
    S=F.S; at=q is None
    if at: q=F.W(.5,-1.5,-(max(F.b.pz,F.b.be[2])+3.6)); R=F.Rp
    S.cone(q-R@V(0,3.0,0),q+R@V(0,2.6,0),2.7,2.7,STEEL); S.cone(q+R@V(0,2.6,0),q+R@V(2.6,6.6,0),2.4,.9,STEEL); S.box(q-R@V(4.2,.4,0),R@rz(8),(1.0,3.6,2.6),.5,LEA); S.ring(q,frame(R[:,0],R[:,2]),2.9,.5,BRASS)
    for i in range(smoke): S.ell(q+R@V(4.6+4.4*i,8.4+1.6*i+1.4*math.sin(i*2),1.5*math.sin(i*1.7)),F.Rp,V(1,1,1)*(1.8+.8*i),SMOKW)
SMOKW=Mat('9a98a0 bcbac0 d8d6d8 efeeec ffffff',bias=.12)
CAST['beekeeper']=person('Beekeeper','woman','brown',h_bun('part',3.6,(-8.6,-2.0)),'2a1a18',title='knows every bee by name',trunk=T_(COATC,(front(.55),COATCD),(vneck(20,3,.8),M('b0603a'))),seat=COATC,colour=(150,104,30),bodyx=dict(hip=37,tl=20.5,sw=7.6,limb=.95),
  legs=dict(m=COATCD,shoe='boot',boot=M('6a5a4a')),arms=dict(kind='long',m=COATC,wide=.7,glove=GLOV),hat=beehat,face=dict(nose='small',eye=(84,58,30),lash=1),
  extras=[coat(C_(COATC,(lambda u,w:w>.95,COATCD),(lambda u,w:(np.abs(u-.24)<.06)&(w>.18)&(w<.46)&~((np.abs(u-.24)<.045)&(w>.24)&(w<.42)),COATCD)),L=.70,open_=3,flare=4.2,fold=7),collar(COATC),belt(LEA,3.4,1.2,buckle=BRASS),smoker,lambda F:F.p.get('nobee') or [bee(F,F.P(4,17,-9),.9),bee(F,F.P(-13,13,6),.8,-1),bee(F,F.C(12,6,12),.8)]])
BK=CAST['beekeeper']; BK['stand']=dict(FOLDED,htilt=3); BK['gait']=dict(step=.22,up=.09,bob=.9,arm=.24); BK['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
def skep(F,x=30,lid=0):
    S=F.S; stool(F,13,x,9.6); g=S.grp(); r=[9.4,10,9.6,8.4,6.4,3.8]; [S.ell(G_(F,x,16+3.4*i,0),F.Rp,(r[i],2.5,r[i]),SKEP,.7,g) for i in range(6)]; [S.ring(G_(F,x,14.6+3.4*i,0),frame(F.Rp[:,0],F.Rp[:,2]),max(r[i],r[i-1] if i else 0)+.15,.62,SKEPD) for i in range(6)]; S.ell(G_(F,x-9.0,17.4,3.6),F.Rp,(1.8,2.0,2.4),LEAD)
def comb(F,k=0):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.2,1.0,0); S=F.S; R=F.Rp@rz(6); S.box(c+V(0,5.2,0),R,(1.4,.9,9.6),.3,WOODL); S.box(c-V(0,.6,0),R,(1.0,5.4,8.0),.5,HONEY); [S.cone(c+R@V(1.0,y,z),c+R@V(1.5,y,z),1.0,.9,GOLD) for y in(-4,-1.4,1.2,3.6) for z in((-6,-3,0,3,6) if y in(-4,1.2) else(-4.5,-1.5,1.5,4.5))]
    (S.chain([c-V(0,6,0)+F.Rp@V(0,0,3),c-V(0,9.4+k*3,0)+F.Rp@V(0,0,3)],[1.0,1.3],HONEY,.2)); swarm(F,c+V(0,7,0),4,11,3)
def jar_(F,h=-1): S=F.S; c=F.w[h]+V(0,4.0,0)+F.Rp@V(1,0,0); S.cone(c-V(0,1.6,0),c+V(0,1.2,0),3.3,3.3,HONEY); S.cone(c+V(0,3.6,0),c+V(0,4.2,0),2.6,2.6,CREAM); S.ring(c+V(0,3.6,0),frame(F.Rp[:,0],F.Rp[:,2]),2.7,.5,RED)
def smoking(F,n): w=F.w[1]; smoker(F,w+F.Rp@V(2.4,1.0,0),F.Rp@rz(-30),n)
hideb=dict(nobee=1)
BK['rows']=[('Smokes the hive',[P_(yaw=30,veil=1,lean=6,hpitch=-8,hR=(.66,-.24,.06),eR=(-.3,-.7,1),hL=(.50,-.40,-.04),eL=(-.4,-.6,1),nobee=1,held=[(skep,32),(smoking,n),(lambda F:swarm(F,G_(F,30,44,0),4,12,2),)]) for n in(1,3,5)],'10 10 16'),
 ('Lifts the comb',[P_(yaw=44,veil=1,lean=4,hpitch=-6,hR=(.70,-.16,.02),hL=(.70,-.16,.02),eR=(-.3,-.6,1),eL=(-.3,-.6,1),nobee=1,held=(comb,0)),P_(yaw=44,veil=1,lean=-3,hpitch=6,hR=(.66,.06,.02),hL=(.66,.06,.02),eR=(-.3,-.6,1),eL=(-.3,-.6,1),nobee=1,held=(comb,1))],'24 40'),
 ('Not calm today',[P_(p,veil=1,nobee=1,hR=(-.1,.62,.5) if i%2 else (.3,.6,.4),hL=(.4,.6,.4) if i%2 else (0,.62,.5),eR=(0,-.4,1),eL=(0,-.4,1),gR='open',gL='open',held=(lambda F,i=i:swarm(F,F.P(-24,4,0),9,13,4+i),)) for i,p in enumerate(RUN(14))],'6 6 6 6'),
 ('A taste',[P_(yaw=60,hpitch=-4,mouth='flat',hL=(.60,-.36,.0),eL=(-.4,-.7,.8),gL='palm',hR=(.48,-.16,-.12),eR=(-.3,-.8,1),gR='finger',held=(jar_,)),P_(yaw=60,hpitch=4,eye='happy',mouth='flat',blush=1,hL=(.60,-.36,.0),eL=(-.4,-.7,.8),gL='palm',hR=(.36,.06,-.24),eR=(0,-1,.7),gR='finger',held=(jar_,))],'20 50'),
 ('Hold very still',[P_(REST,yaw=66,hpitch=6,eye='wide',mouth='flat',nobee=1,held=(lambda F:bee(F,F.P(11.6,.6,0),1.0,-1),)),P_(REST,yaw=66,hpitch=6,eye='happy',mouth='smile',nobee=1,held=(lambda F:bee(F,F.P(11.6,.6,0),1.0,-1),))],'50 40')]+FEEL()
# ================================================================ FLOWER SELLER: a slim young man under a cartwheel of flowers, magenta waistcoat, rolled cream trousers, sandals
MAGE=M('b0407c'); MAGED=M('74264f'); LILAC=M('b094d0'); FL5=[M('e0555a'),M('f2c14a'),WHITE,M('e58ab8'),M('7f86d8'),M('f08a3c')]
def flower(S,q,R,r,m,c=None): g=S.grp(); [S.ell(q+R@V(math.cos(a)*r,0,math.sin(a)*r),R,(r*.72,r*.5,r*.72),m,.4,g) for a in np.linspace(0,6.283,6)[:-1]]; S.ell(q+R@V(0,r*.4,0),R,(r*.55,r*.5,r*.55),c or GOLD)
def flowerbed(F,c,R,X,seed=3,n=17):
    S=F.S; q=np.random.default_rng(seed); S.ell(c,R,(X*.94,2.2,X*.94),GREENV)
    for i in range(n): a=i*2.4; r=X*.92*math.sqrt((i+.5)/n); flower(S,c+R@V(math.cos(a)*r,2.4+2.2*(1-(r/X)**2)+q.uniform(-.5,.9),math.sin(a)*r),R@rx(-20*math.sin(a))@rz(20*math.cos(a)),q.uniform(2.0,2.8),FL5[i%6],M('8a4a24') if i%6==1 else None)
    for i in range(9): a=i*.7+.2; o=c+R@V(math.cos(a)*X*.92,1,math.sin(a)*X*.92); S.chain([o,o+R@V(math.cos(a)*3,-.6,math.sin(a)*3),o+R@V(math.cos(a)*4.2,-3.4-(i%3),math.sin(a)*4.2)],[.7,1.1,.4],GREENV,.2)
def flatbasket(F,c,R,X=13): S=F.S; S.ell(c-R@V(0,1.2,0),R,(X,2.2,X),WOODL); S.ring(c,frame(R[:,0],R[:,2]),X,1.2,WOODL); S.ring(c-R@V(0,1.6,0),frame(R[:,0],R[:,2]),X*.88,.9,WOOD); flowerbed(F,c+R@V(0,.8,0),R,X*.92)
def headbasket(F): S=F.S; h=F.b.hs; ring_h(F,7.0,4.8,4.8,1.8,LILAC,x=-1.0); R=ry(-F.p.yaw)@rz(F.p.hpitch*.25)@rx(F.p.htilt*.4); flatbasket(F,F.P(-1.0,10.6,0),R,14)
CAST['flower_seller']=person('Flower seller','man','olive',h_curly(1.8,seed=4,vol=.62),'2c1c18',title='for her? For him? For your horse?',trunk=T_(MAGE,(front(2.2,9),WHITE),(vneck(21,8,.7),WHITE),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-2.6)<.5),GOLD)),seat=CREAM,colour=(150,48,104),bodyx=dict(sw=7.2,limb=.84,hip=37,tl=20.5,ch=(5,7.4,7),be=(4.6,6.6,5.6),pz=6),
  legs=dict(kind='shorts',m=CREAM,shoe='shoe',boot=LEA,cuff=CREAM),arms=dict(kind='rolled',m=WHITE,cuff=WHITE),hat=headbasket,face=dict(nose='small',eye=(70,52,34),lash=.6),
  extras=[belt(LILAC,3.0,1.5,knot=True),lambda F:(flower(F.S,F.P(1.2,1.6,-7.4),F.Rh@rx(-80),1.7,FL5[0]) if F.p.get('bare') else None),lambda F:flower(F.S,F.C(F.b.ch[0]*1.02,F.b.tl*.78,-3.8),F.Rc@rz(-90),1.3,FL5[1])])
FS=CAST['flower_seller']; FS['stand']=dict(BEHIND); FS['gait']=dict(step=.24,up=.10,bob=.8,arm=.26,lean=-1); FS['near']=dict(hR=(.20,.72,.40),eR=(.0,-.4,1),gR='open')
def posy(F,h=-1,k=1.0,off=(1,3,0),n=6):
    c=F.w[h]+F.Rp@V(*off); S=F.S; o=F.w[h]; S.cone(o-V(0,3.4,0),c,1.2*k,2.2*k,GREENV); S.cone(o-V(0,.4,0),o+V(0,1.2,0),2.0*k,2.2*k,LILAC)
    for i in range(n): a=i*2.4; r=3.9*k*math.sqrt((i+.3)/n); flower(S,c+F.Rp@V(math.cos(a)*r,3.0*k+1.3*(1-i/n),math.sin(a)*r),F.Rp@rz(-14),1.75*k,FL5[(i*5+h)%6],M('8a4a24') if (i*5+h)%6==1 else None)
onfloor=lambda x=-22,z=5:(lambda F:flatbasket(F,G_(F,x,3.4,z),F.Rp,12.5))
def petals(F,c,n=9,r=13): q=np.random.default_rng(5); [F.S.ell(c+F.Rp@V(q.uniform(-.4,1)*r,q.uniform(-.8,.7)*r,q.uniform(-1,1)*r*.6),F.Rp@rz(q.uniform(0,180)),(1.5,.6,1.0),FL5[(0,3,1,2)[i%4]]) for i in range(n)]
def wcan(F,x=27,fl=1):
    S=F.S; w=F.w[1]; R=F.Rp@rz(-24); c=w-R@V(-1.0,5.0,0); S.cone(c-R@V(0,2.2,0),c+R@V(0,2.0,0),3.9,3.6,TINB); S.chain([c+R@V(-3.4,-1.0,0),c+R@V(-6.4,3,0),c+R@V(-1,6.4,0)],[.8]*3,TINB,.1); S.cone(c+R@V(3.0,-1.4,0),c+R@V(11,3.4,0),1.2,.9,TINB); e=c+R@V(12,4.0,0); S.ell(e,R@rz(30),(1.0,2.3,2.3),TINB)
    if fl:
        for z in(-2,0,2): p=G_(F,x+2,16,z); S.chain([e+F.Rp@V(.8,0,z*.6),e+F.Rp@V(4,-2.4,z),e+F.Rp@V(5.6+z*.3,-11,z*1.4)],[.55,.5,.4],WATER,.1)
def pots(F,x=29):
    S=F.S
    for a,z,m in((-5,-5,3),(5,3,1),(-3,6,0)): c=G_(F,x+a,0,z); S.cone(c+V(0,2.4,0),c+V(0,5.0,0),2.6,3.5,TERRA); [S.chain([c+V(0,7,0),c+V(0,11,0)+F.Rp@V(t,0,t*.5)],[.7,.7],GREENV,.1) for t in(-2,0,2)]; [flower(S,c+V(0,12.4+(j%2)*1.6,0)+F.Rp@V(t,0,t*.5),F.Rp@rz(-10),1.7,FL5[m]) for j,t in enumerate((-2.4,0,2.4))]
TINB=M('6f93a8',gloss=.3)
def binding(F,t=0): posy(F,-1,1.15,n=7); a=F.w[1]; b=F.w[-1]; S=F.S; S.chain([b+V(0,.4,0),(a+b)/2-V(0,1.6-t,0),a],[.7,.6,.6],LILAC,.1)
fb=dict(bare=1)
FS['rows']=[('A posy for you',[P_(yaw=58,lean=5,mouth='smile',brow=2,hL=(.86,.02,.10),eL=(-.2,-1,.5),hR=(.10,.62,.34),eR=(.0,-.4,1),gR='open',held=(posy,)),P_(yaw=58,lean=9,eye='happy',mouth='grin',hL=(.92,.10,.08),eL=(-.2,-1,.5),hR=(.10,.60,.34),eR=(.0,-.4,1),gR='open',held=(posy,))],'30 40'),
 ('Calls his wares',[P_(yaw=60,lean=-3,hpitch=8,mouth='shout',brow=2,hL=(.46,.10,-.18),eL=(-.1,-1,.6),gL='open',hR=(.20,.66,.36),eR=(.0,-.4,1),gR='open'),P_(yaw=60,lean=-3,hpitch=4,mouth='talk',eye='shut',brow=2,hL=(.50,.04,-.12),eL=(-.1,-1,.6),gL='open',hR=(.20,.64,.36),eR=(.0,-.4,1),gR='open')],'16 12'),
 ('Ties a bunch',[P_(fb,yaw=56,hpitch=-8,mouth='flat',hL=(.58,-.34,-.04),eL=(-.4,-.7,.8),hR=h,eR=(-.3,-.7,1),held=[(binding,t),(onfloor(),)]) for h,t in(((.54,-.24,.14),0),((.44,-.02,.34),1),((.60,-.22,.10),0))],'12 12 16'),
 ('Sweet, then sneeze',[P_(fb,yaw=60,hpitch=-8,eye='shut',mouth='smile',blush=1,hL=(.48,-.20,-.16),eL=(-.2,-1,.8),hR=(.20,-.78,.20),held=[(posy,),(onfloor(),)]),P_(fb,yaw=60,lean=18,hpitch=-10,eye='wince',mouth='shout',hL=(.76,-.44,.10),eL=(-.2,-1,.8),hR=(-.10,-.74,.34),gR='open',held=[(posy,-1,.8,(1,3,0),3),(lambda F:petals(F,F.P(18,-2,0)),),(onfloor(),)])],'36 24'),
 ('Waters the pots',[P_(fb,yaw=32,lean=10,hpitch=-10,mouth='smile',hR=(.70,-.16+.05*i,.02),eR=(-.3,-.6,1),hL=(.16,-.72,-.10),held=[(pots,),(wcan,)]) for i in(0,1)],'16 16')]+[('Laugh',laugh(),'8 8'),('Surprise',shock(),'40'),('Sad',sad(),'60')]
