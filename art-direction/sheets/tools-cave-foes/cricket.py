"""Cart Cricket: a mole cricket that has moved into an old mine cart. It sits in it like an old man in a bath, rows it along with its shovel hands, rams with it and ducks inside when it does not like the look of you."""
from cave import *
BLUE=Mat('1c2a4c 2f4c80 4573ac 66a0cc 98cbe2 d8f0f4',bias=.14,gain=.95,gloss=.12)
def paint(l,q,n):
    """old blue paint, a pale band, rust where it has knocked against walls"""
    y=q[:,1]; v=fbm(q,.10,7)+.16*np.exp(-np.clip(y-13,0,40)/4)+.10*np.exp(-np.clip(41-y,0,40)/2.5); band=(y>27.5)&(y<33)&(noise(q,.35,2)>.22); return l+(noise(q,.7,3)-.5)*.07,[(band,PALE),(v>.66,RUST)]
PALE=Mat('4c566c 8a96a4 c8d0cc f0f0e0 ffffff',bias=.02,gain=.9); SIDE=BLUE.w(paint); INN=Mat('0c0c16 181a2a 262c42',bias=-.05); RIM=Mat('1c1a22 38343e 625a5e 958a84 cdc0ac f4ead2',gloss=.3)
VEL=fur('2a140e 4c2818 7e4a24 b07a38 dcae5c f8e2a4',.08,(1.2,.45,1.2),bias=.0); BEL=Mat('5a3018 965c2a d09a4c f2d08a fff2c4',bias=.05,pat=lambda l,q,n:l-.20*((q[:,1]%5.2)<1.2)); ARM=fur('2a140e 4c2818 7e4a24 b07a38 dcae5c',.06,(1,.5,1),bias=-.02)
CLAW=Mat('5a3a30 a07c60 dcc09a fff2d4 ffffff',bias=.10,gloss=.3); PALP=Mat('6a4428 b88850 f0d090 fff6d2',bias=.12); EYE=Mat('8a4a08 e09a14 ffd83c fff4a0 ffffff',bias=.22,gain=.6,gloss=.4); WING=Mat('5c3410 9c6420 d49c3c f6d47c',bias=.02,pat=lambda l,q,n:l-.16*(np.abs((q[:,1]*.9+q[:,2]*1.4)%4.4-2.2)>1.6)); ROCK=rock('3c3436 645a58 968a80 c8bca8 ece2cc')
P0=dict(x=0,y=0,tilt=0,piv=0,w=0,up=0,bx=0,lean=0,turn=14,nod=0,near=(25,43,17,-30),far=(26,43,-15,-30),grip=(1,1),eye='open',ant=(0,0),knees=1,heap=0,over=0,mouth=0)
def cart(K,w):
    # tub: longer at the top than at the bottom, open above
    top,bot=33,25; y0,y1=12,42; zt,zb=18,15
    for z in(1,-1):
        R=rx(-z*math.degrees(math.atan2(zt-zb,y1-y0))*-1); K.plate((0,0,z*zb),I3,[(-bot,y0),(bot,y0),(top,y1),(-top,y1)],1.0,.5,SIDE if z>0 else SIDE)
    for s in(1,-1):
        a=math.degrees(math.atan2(top-bot,y1-y0)); K.box((s*(top+bot)/2,(y0+y1)/2,0),(1.2,15.8,zb),.5,SIDE,R=rz(-s*a))
    K.box((0,y0,0),(bot,1.2,zb),.4,RUST); K.box((0,24,0),(27,2,zb-1.5),.4,INN)
    for z in(1,-1): K.cone((-top,y1,z*zb),(top,y1,z*zb),1.9,1.9,RIM)
    for s in(1,-1): K.cone((s*top,y1,-zb),(s*top,y1,zb),1.9,1.9,RIM); [K.cone((s*bot,y0,z*(zb+.8)),(s*top,y1,z*(zb+.8)),1.5,1.7,RIM) for z in(1,-1)]
    for x in(-10,10): K.cone((x*.92,y0,zb+1.1),(x*1.2,y1,zb+1.1),1.1,1.2,RIM); [K.ell((x*(.95+.25*(y-12)/30),y,zb+2.3),.95,STEEL) for y in(17,24,37)]
    K.box((0,9.4,0),(24,1.6,10),.5,IRON); K.cone((bot+3,11,0),(bot+9.5,10.4,0),2.0,2.3,RIM); K.cone((-bot-3,11,0),(-bot-9.5,10.4,0),2.0,2.3,RIM)
    for x in(-15.5,15.5):
        K.cone((x,8.4,-19),(x,8.4,19),1.5,1.5,IRON)
        for z in(1,-1):
            h=K.at((x,8.4,z*18.5),rz(-w)); h.disc((0,0,0),(0,0,1),7.4,1.2,IRON,.3); h.ring((0,0,z*.6),(0,0,1),7.2,1.35,RIM); h.ell((0,0,z*1.6),2.3,RIM); [h.cone((0,0,z*1.1),(cosd(a)*6.4,sind(a)*6.4,z*1.1),1.15,1.0,RIM) for a in(0,120,240)]
def shovel(n,w,ang,s,grip,heap=0,z=1):
    """a digging hand: broad spade with four pale claws. ang = where it points in the side view"""
    d=A(cosd(ang),sind(ang),.12*z); h=BigN(n.at(w,frame(d,(-sind(ang),cosd(ang),.55*z))),s); g=h.grp(); h.ell((4.5,0,0),(7.6,3.4,7.2),ARM,1.2,g); h.ell((-.5,0,0),(4.4,4.0,4.6),ARM,1.6,g)
    for zz,l in((-6,8.5),(-2.1,11),(2.1,11),(6,8.5)): h.chain([(8.0,0,zz*.95),(11+l*.35,-.4,zz*1.18),(9.4+l,-1.2-3.4*grip,zz*1.22)],[2.5,2.0,.5],CLAW,.5)
    if heap: [h.ell(c,r,ROCK) for c,r in(((6,5.4,1),(7.6,5.8,7)),((11.5,5.4,-4.6),(5,4.4,4.8)),((2,8.4,-4),(4.8,4.2,4.8)),((9.5,10.4,2.8),(4.2,3.8,4.2)))]
def head(h,q):
    g=h.grp(); h.ell((0,0,0),(8.4,8.2,8.8),VEL,1.6,g); h.ell((5.0,-4.2,0),(4.8,4.4,6.0),VEL,1.8,g)
    for z in(1,-1):
        E=q['eye']; o=A(4.4,2.4,5.4*z); v=(.72,.12,.68*z)
        if E!='shut': h.ell(o,3.5 if E!='wide' else 4.2,EYE); h.stamp(o+A(2.4,.1,2.3*z),v,{'open':['kk','kk'],'cross':['kk','kk'],'wide':['k'],'dizzy':['k.','.k']}[E],{'k':'1a0c10'},tol=4)
        else: h.stamp(o+A(1.2,0,1.6*z),v,['k..k','.kk.'],{'k':'1a0c10'},tol=4)
        if E=='cross': h.cone(o+A(1.6,4.4,2.6*z),o+A(3.6,1.8,-3.0*z),1.5,1.2,VEL)
        # drooping feelers beside the mouth, like a moustache
        m=q['mouth']; h.curve([(8.6,-5.2,2.0*z),(11.4,-5.6-m,4.4*z),(11.0,-10.4-m*2,6.6*z),(9.4,-13.6-m*2,6.4*z)],1.9,1.0,PALP,8,.4); h.cone((8.8,-7.2,1.3*z),(9.8,-9.6-m,.4*z),1.5,.7,CLAW,.3)
        a,b=q['ant']; a=a+(6 if z>0 else -6); h.curve([(4.0,7.2,2.6*z),(9.0+a*.12,17+b*.2,5*z),(6+a*.5,31+b*.6,10*z),(-7+a,40+b,13*z),(-17+a*1.3,38+b*1.4,13*z)],1.15,.45,ARM,14,.3)
def knocked(n,q):
    """all that shows under the upturned cart: its chin on the floor, one hand, limp feelers"""
    x=q['x']+q['bx']; n.ell((x-13,17,0),(12,10,13),VEL,3); head(BigN(n.at((x,26,0),rz(-10)@ry(-24)),1.30),q); n.cone((x-10,16,12),(x+1,17,14),4.6,3.6,ARM,1); shovel(n,A(x+1,17,14),-4,1.15,0)
def cricket(p):
    q=dict(P0); q.update(p); n=N(); R=rz(q['tilt']); K=n.at(A(q['x']+q['piv'],q['y'],0)-R@A(q['piv'],0,0),R); cart(K,q['w'])
    if q['over']: knocked(n,q); return n
    B=K.at((q['bx']+2,q['up'],0),rz(q['lean'])); H=K; g=B.grp()
    if q['up']>-8: lathe(B,[(16,9),(24,11.5),(34,12.5),(44,11.5)],BEL,2,g)   # ducked, the belly is inside the tub
    B.ell((-1.5,51,0),(13.6,13.6,14.2),VEL,3,g); B.ell((3.5,57,0),(12.0,9.8,13.2),VEL,3,g)   # belly, big velvet collar
    if q['up']>-8:
        for z in(1,-1): B.at((-10,45,5.5*z),rz(8)@rx(-8*z)).ell((0,0,0),(3.2,12.5,6.2),WING)
    head(BigN(B.at((15.0,64,0),rz(q['nod']-8)@ry(-q['turn'])),1.30),q)
    # knees up over the back rim, like somebody in a bath
    if q['knees']>0:
        for z in(1,-1): k=A(-20-2*z,42+15*q['knees'],8.5*z); a=A(-5,30,7*z); g=H.grp(); H.cone(a,k,6.4,3.2,ARM,1,g); H.ell(a*.55+k*.45,(6,6,5),ARM,2.2,g); H.cone(k,(-29,30,9*z),2.7,1.7,ARM,.6); H.ell(k,3.1,VEL)
    for i,(t,z,s) in enumerate(((q['near'],1,1.22),(q['far'],-1,1.0))):
        if t is None: continue
        w=A(*t[:3]); r=B.P((5,49,12.5*z)); r=H.inv(r); limb(H,r,w,15,14.5,(-.55,-.9,.75*z) if len(t)<5 else t[4],(5.6*s**.5,4.9*s**.5,4.2*s**.5),ARM,1.4); shovel(H,w,t[3],s,q['grip'][i],q['heap'] if z>0 else 0,z)
    return n
C=dict(yaw=34,pitch=13,size=(236,172),foot=(108,20),zoom=1.0)
def P(**k): return k
RI=(27,44,16,-35); RF=(29,44,-13,-35)
ROWS=[('Idle','sits in it as if it were a bath',[P(near=RI,far=RF),P(near=RI,far=RF,up=-1,nod=-3,ant=(3,-2)),P(near=RI,far=RF,up=-1.6,nod=-5,ant=(6,-3),eye='shut'),P(near=RI,far=RF,up=-.6,nod=-2,ant=(-3,0))],'16 13 14 13'),
 ('Move','rows itself along the floor',[P(near=(38,26,24,-42),far=RF,lean=-10,w=0,ant=(-6,-2)),P(near=(24,25,27,-88),far=RF,lean=-14,w=40,tilt=-2,piv=16,ant=(-10,-4)),P(near=(4,27,28,-140),far=RF,lean=2,w=80,tilt=2,piv=-16,ant=(-14,-6),nod=6),P(near=(18,44,26,-10),far=RF,lean=4,w=110,ant=(4,2))],'8 8 9 7'),
 ('Warning 1','pulls itself back',[P(near=(33,30,26,-60),far=RF,x=-8,lean=4,w=-30,eye='cross'),P(near=(36,27,27,-50),far=RF,x=-20,lean=9,w=-70,tilt=5,piv=-15,eye='cross',ant=(-8,-6)),P(near=(33,28,27,-58),far=RF,x=-24,lean=12,w=-86,tilt=8,piv=-15,eye='cross',ant=(-14,-10),up=-4)],'7 9 15'),
 ('Attack 1','rams, cart and all',[P(near=(-2,25,28,-165),far=RF,x=0,lean=-16,w=60,tilt=-3,piv=15,eye='cross',ant=(-18,-8)),P(near=RI,far=RF,x=26,lean=-24,up=-6,w=150,tilt=-5,piv=15,eye='cross',ant=(-26,-14),knees=.8),P(near=(31,47,16,-20),far=(33,47,-13,-20),x=34,lean=-30,up=-5,w=190,tilt=-17,piv=15,eye='shut',ant=(14,-16),knees=1.2),P(near=RI,far=RF,x=26,w=170,eye='open',lean=-4)],'3 5 17 9'),
 ('Warning 2','digs up a handful of the floor',[P(near=(34,31,27,-66),far=RF,lean=-18,eye='cross',tilt=-3,piv=15,ant=(4,-4)),P(near=(-4,72,30,140),far=RF,lean=12,eye='cross',heap=1,tilt=3,piv=-15,ant=(-8,-4)),P(near=(-9,77,29,150),far=RF,lean=17,eye='cross',heap=1,tilt=5,piv=-15,ant=(-12,-6),nod=-8)],'8 7 15'),
 ('Attack 2','throws it (the stones in the air are a separate effect)',[P(near=(26,72,24,40),far=RF,lean=-12,eye='cross',tilt=-3,piv=15,ant=(-20,-8),mouth=1,heap=0),P(near=(37,40,20,-28),far=RF,lean=-20,eye='cross',tilt=-6,piv=15,ant=(-10,-10),mouth=1.5),P(near=(33,38,20,-40),far=RF,lean=-10,ant=(4,-4))],'4 18 9'),
 ('Guard','ducks inside and holds on to the edge',[P(near=(28,43,22,-50),far=(27,43,-14,-50),up=-20,lean=4,ant=(8,-8),eye='wide',knees=-.6),P(near=(28,43,22,-50),far=(27,43,-14,-50),up=-27,lean=4,ant=(12,-14),eye='cross',knees=-.6)],'5 hold'),
 ('Hit','',[P(near=(22,72,29,70),far=(6,80,-26,110),x=-8,lean=20,tilt=13,piv=-15,w=-50,eye='wide',ant=(-30,-16),mouth=3,nod=12,grip=(0,0),knees=1.5)],'28'),
 ('Held in time','',[HELD(P(near=RI,far=RF,x=26,lean=-24,up=-6,w=150,tilt=-5,piv=15,eye='cross',ant=(-26,-14),knees=.8))],'hold'),
 ('Staggered','hangs over the side',[P(near=(38,34,20,-86),far=(38,34,-14,-86),lean=-44,up=2,bx=-4,eye='dizzy',ant=(22,-34),nod=-14,grip=(.3,.3),tilt=-3,piv=15),P(near=(37,33,20,-94),far=(38,32,-14,-94),lean=-47,up=1,bx=-4,eye='dizzy',ant=(14,-40),nod=-20,grip=(.3,.3),tilt=-1.5,piv=15)],'15 15'),
 ('Defeated','the cart tips over on top of it',[P(near=(40,60,24,20),far=(38,64,-20,30),x=4,lean=-20,tilt=-52,piv=30,w=20,eye='wide',ant=(-20,-6),mouth=3,grip=(0,0),knees=1.4),P(over=1,x=4,y=52,tilt=-164,bx=74,w=80,eye='wide',ant=(30,-18),mouth=2,nod=0),P(over=1,x=8,y=43.6,tilt=-176,bx=66,w=130,eye='shut',ant=(36,-30),mouth=1,nod=0)],'9 10 hold')]
if __name__=='__main__': main('cart-cricket','Cart Cricket','Cave foe, insect. Rows, rams and ducks inside its mine cart. # drawings.',cricket,C,ROWS,rough='the stones it throws are a separate effect.',move=-1.4,fx=450,effects=[
    'Sparks and dust under the wheels while it rams: Attack 1, drawings 1 and 2.',
    'Heavy bump with dust in front of the cart: Attack 1, drawing 3.',
    'A fan of thrown stones and earth: leaves the near hand in Attack 2, drawing 1, lands during drawing 2.',
    'Small spark when a blow lands on the cart: Guard.',
    'Dust all round when the cart comes down: Defeated, drawing 2.'])
