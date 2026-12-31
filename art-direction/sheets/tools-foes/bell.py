"""Bell machines of Campanelle, green bronze. Handbell hops on its own clapper; the Low Bell is a church bell that walks on its fists."""
from pal import *
MINT=Mat('1f7a6a 2fae8e 58e0b0 9cffd4 e8fff4',bias=.40,gain=.45,glow=1); VERD=Mat('2a5a50 4a8c7a 78b8a0 a8dcc4 d8f8e4'); BZ=Mat('1a1a14 3a3018 66501f 9a7a30 ccaa50 f4e090',gloss=.45,gain=.9); GRN=Mat('0b1a1a 15302e 234a44 38695c 5c9079 a4caa0',gloss=.35,gain=.9,bias=-.04)
INS=Mat('070a0c 0f1718 1a2628 28383a'); TIMB=Mat('1c100e 3a2018 5e3826 86563a b07c54',pat=lambda l,q,n:l+(noise(q*[.12,1.2,1.2],1,2)-.5)*.3)
def bellmat(H,bands,face=None,crack=0,seed=1):
    """q is in the bell's own frame, y up"""
    def p(l,q,n):
        r=np.hypot(q[:,0],q[:,2]); a=np.degrees(np.arctan2(q[:,2],q[:,0])); inn=(n[:,0]*q[:,0]+n[:,2]*q[:,2])<-.25*np.maximum(r,1)*.4
        run=noise(np.stack([a*.09,q[:,1]*.03,a*0],1),1,seed); ver=run>.70+.25*(q[:,1]/H-.4); L=[(ver,VERD)]; gold=np.zeros(len(l),bool); d=l+(noise(q,.5,seed)-.5)*.08
        for y,w in bands: b=np.abs(q[:,1]-y); gold|=b<w; d=np.where((b>=w)&(b<w+1.0),d-.26,d)
        L=[(ver&~gold&~((np.abs(a)<62)&(q[:,1]<H*.75)),VERD),(gold,BZ)]
        if len(bands)>1:
            y0=(bands[0][0]+bands[1][0])/2; h=abs(bands[1][0]-bands[0][0])/2-2; t=(a%24)-12; gl=(np.abs(t)<1.6+2.6*(np.abs(q[:,1]-y0)<.8))&(np.abs(q[:,1]-y0)<h*.72); L.append((gl,BZ))
        if crack: c=(np.abs(a-62-9*np.sin(q[:,1]*.5)-5*noise(q,.4,3))<2.2)&(q[:,1]<crack); L.append((c,INS))
        L.append((inn,INS)); return d,L
    return GRN.w(p)
def bell(B,prof,m,t=1.5,st=1.5,k=1.6):
    g=B.grp()
    for (y0,r0),(y1,r1) in zip(prof,prof[1:]):
        L=math.hypot(y1-y0,r1-r0); c=max(1,int(L/st))
        for i in range(c+1): u=i/c; B.ring((0,y0+(y1-y0)*u,0),(0,1,0),r0+(r1-r0)*u,t,m,1,k,g)
    return g
def eyes(B,y,r,z,on,s=1,kind='open',m=MINT):
    """two lit holes; drawn as sunk slits in the metal"""
    for a in(-z,z):
        t=math.radians(a); d=A(math.cos(t),0,math.sin(t)); R=np.array([np.cross(A(0,1,0),d),A(0,1,0),d]).T; hs={'open':2.9,'angry':2.1,'wide':3.6,'shut':.6}[kind]*s; til=rz(-16*np.sign(a)) if kind=='angry' else I3
        c=A(0,y,0)+d*(r+.4); B.plate(c,R@til,[(-3.6*s,-hs-.6),(-1.8*s,-hs-1.7),(1.8*s,-hs-1.7),(3.6*s,-hs-.6),(3.6*s,hs+.2),(1.6*s,hs+1.5),(-1.6*s,hs+1.5),(-3.6*s,hs+.2)],.7,.6,INS)
        if on>.2:
            B.plate(c+d*.8,R@til,[(-2.2*s,-hs*.8),(0,-hs-.5),(2.2*s,-hs*.8),(2.2*s,hs*.7),(0,hs+.4),(-2.2*s,hs*.7)],.6,.4,m); B.glow(c+d*5,12*s,.5*on,(120,255,200))
            if kind!='shut': B.stamp(c+d*1.6,d,['k','k'],{'k':'0f3a34'})
# ---------------- Handbell
PH=[(0,15.6),(2.4,14.8),(6,12.4),(11,10.6),(17,9.8),(22,9.0),(25,6.8),(26.5,3.5)]; MH=bellmat(26,[(4.2,.9),(18.5,1.0)],crack=12,seed=4); WD=Mat('240c10 4a181a 742a26 a0463a c87058',gloss=.25)
P0=dict(x=0,y=11,tilt=0,yaw=0,roll=0,cl=0,cz=0,st=8,on=1.,eye='open',hd=0,sq=0,hum=0)
def hand(p):
    q=dict(P0); q.update(p); n=N(); foot=A(q['x'],4.2+q.get('fy',0),0); B=n.at((q['x']+q.get('bx',0),q['y']+q.get('fy',0),0),ry(-q['yaw'])@rz(q['tilt'])@rx(q['roll']))
    bell(B,PH,MH); eyes(B,15.6,11.5,25,q['on'],1.12,q['eye'])
    # clapper: also its foot
    top=B.P((0,20,0)); ft=foot if q.get('plant',1) else B.P((math.sin(math.radians(q['cl']))*22,20-math.cos(math.radians(q['cl']))*22,q['cz'])); n.cone(top,ft,1.5,1.8,IRON); n.ell(ft,(4.9,4.2,4.9),BZ,.5); n.ell(ft+nrm(ft-top)*3.2,2.2,BZ,.8); n.S
    if q['on']>.2: B.glow((0,4,0),18,.4*q['on']+q['hum']*.8,(140,255,210))
    # crown and turned handle, bends a little with the swing
    B.ring((0,27.5,0),(0,1,0),3.4,1.3,BZ); h=B.at((0,28,0),rz(q['hd'])); h.cone((0,0,0),(0,4,0),2.2,3.0,WD,.8); h.cone((0,4,0),(0,12,0),3.0,2.0,WD,.8); h.ring((0,12.6,0),(0,1,0),2.2,.9,BZ); h.ell((0,17,0),(3.4,4.2,3.4),WD); h.ell((0,21.4,0),1.4,BZ)
    # two cords as arms: they lag behind
    for z in(1,-1):
        w=q.get('arm',0); a=A(-1,24.5,8.0*z); B.ell(a,1.8,BZ); pts=[a,a+A(-3-w*2,-4+w*5,5*z),a+A(-4-w*6,-10+w*13,7*z)]; B.curve(pts,1.0,.9,ROPE,6); e=pts[-1]; B.cone(e,e+nrm(A(-w*.6,-1+w*1.6,.3*z))*3.0,1.4,2.3,WHITE.w(bias=.02),.4)
    return n
CH=dict(yaw=36,pitch=8,size=(140,124),foot=(66,18),zoom=1.12); DH=lambda **k:render(hand(k),**CH)
def rows_hand():
    idle=[DH(tilt=6,hd=-3,arm=.1),DH(tilt=2,y=10.4,hd=0,arm=0),DH(tilt=-6,hd=4,arm=.1),DH(tilt=-1,y=10.4,hd=0,arm=.05)]
    mv=[DH(y=8,tilt=-10,hd=6,arm=0),DH(y=14,fy=5,tilt=-16,hd=12,arm=.4),DH(y=14.5,fy=13,tilt=0,hd=4,arm=.9),DH(y=14,fy=6,tilt=12,hd=-8,arm=1.2,bx=2),DH(y=7.4,tilt=8,hd=-14,arm=.7,bx=1)]
    w1=[DH(y=9,tilt=16,hd=6,arm=.3,eye='angry'),DH(y=10,tilt=34,hd=14,arm=.2,eye='angry',hum=.3,bx=-3),DH(y=10,tilt=38,hd=16,arm=.25,eye='angry',hum=.6,bx=-4)]
    ri=[DH(y=12,tilt=-20,hd=-12,arm=.9,eye='angry',hum=1,bx=3),DH(y=12.5,tilt=-46,hd=-22,arm=1.3,eye='wide',hum=1.4,bx=5),DH(y=12,tilt=26,hd=16,arm=.5,eye='wide',hum=1.2,bx=-2),DH(y=11.5,tilt=-18,hd=-8,arm=.7,hum=.6,bx=2),DH(y=10.6,tilt=6,hd=4,arm=.2,hum=.2)]
    w2=[DH(y=7.6,tilt=0,arm=-.1,eye='shut'),DH(y=7.2,tilt=0,arm=.8,eye='angry',hum=.5),DH(y=15,fy=16,tilt=0,arm=1.6,eye='angry',hum=.9)]
    to=[DH(y=15,fy=26,tilt=-4,arm=1.7,eye='angry',hum=1.2),DH(y=6.0,tilt=0,arm=1.4,eye='wide',hum=1.8,hd=0),DH(y=6.6,tilt=5,arm=.9,eye='wide',hum=1.2,hd=-8),DH(y=9,tilt=-4,arm=.3,hum=.5,hd=4)]
    hit=[DH(x=-6,y=12,fy=3,tilt=30,roll=14,hd=20,arm=1.1,eye='shut',on=.6)]
    sg=[DH(y=8,tilt=-24,roll=10,hd=-10,eye='shut',on=.5,bx=2,arm=0),DH(y=8,tilt=18,roll=-10,hd=10,eye='open',on=.35,bx=-2,arm=0)]
    de=[DH(y=9,tilt=-34,roll=6,hd=-10,arm=.6,eye='wide',on=.6,bx=3),DH(x=0,y=15.5,bx=-6,tilt=-84,plant=0,cl=24,eye='shut',on=.3,arm=.2),DH(x=0,y=15.2,bx=-6,tilt=-90,plant=0,cl=30,eye='shut',on=0,arm=-.1,hd=-3)]
    return [('Idle','rocks on its clapper',idle,'14 12 14 12'),('Hop','rings each time it lands',mv,'5 5 6 5 7'),('Warning 1','swings back',w1,'8 12 14'),('Attack 1','ring',ri,'4 8 8 8 8'),('Warning 2','squats, then jumps',w2,'10 10 8'),('Attack 2','toll, a landing that shakes the floor',to,'4 16 8 8'),('Hit','',hit,'28'),('Held in time','',[held(ri[1])],'hold'),('Staggered','',sg,'14 14'),('Defeated','tips over, lights go out',de,'8 8 hold')]
# ---------------- Low Bell: two great timber-and-iron arms, a yoke for shoulders, a church bell for a body and mouth
PL=[(0,24.5),(3.2,23.2),(8,19.4),(15,16.6),(24,15.2),(33,14.2),(38,11.6),(41,7.5),(42,3)]; ML=bellmat(42,[(5.4,1.2),(28.5,1.3),(33,.8)],crack=22,seed=9)
PB=dict(x=0,y=20,tilt=0,yaw=0,roll=0,cl=0,on=1.,eye='open',hR=(22,5,33),hL=(24,5,-30),bR=(-17,4,15),bL=(-15,4,-14),hum=0,open=1.,wh=0)
def fist(n,w,dirx,s,m,open_=False,flat=True):
    f=n.at(w,frame(nrm(dirx),A(0,1,0))); g=n.grp(); f.box((1,.6,0),(5.0*s,4.4*s,6.2*s),2.4,m,1,g)
    for k in(-4.2,0,4.2):
        g2=n.grp(); f.cone((4.6*s,2.6*s,k*s),(8.2*s,-.4*s,k*s),2.2*s,2.0*s,m,.4,g2); f.cone((8.2*s,-.4*s,k*s),(5.8*s,-3.4*s,k*s),2.0*s,1.7*s,m,.4,g2)
    f.cone((0,-1,6.4*s),(5*s,-3*s,5.2*s),2.0*s,1.7*s,m)
def low(p):
    q=dict(PB); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),ry(-q['yaw'])@rz(q['tilt'])@rx(q['roll'])); bell(B,PL,ML,1.9,1.9,2.2); eyes(B,20.5,17.6,25,q['on'],1.65,q['eye'])
    t=math.radians(q['cl']); top=B.P((0,34,0)); ft=B.P((math.sin(t)*34,34-math.cos(t)*34,0)); n.cone(top,ft,2.2,2.6,IRON); n.ell(ft,(6.6,6.2,6.6),BZ,.8); n.ell(ft+nrm(ft-top)*5.4,3.0,BZ,1)
    if q['on']>.2: B.glow((2,2,0),34,.45*q['on']+q['hum']*.8,(120,255,200))
    # yoke, straps, wheel and a stump of bell rope
    y=B.at((0,45,0)); y.box((0,2.5,0),(5,4.8,23),1.6,TIMB); [y.box((0,2.5,z),(5.8,5.6,1.7),.6,IRON) for z in(-19,-9,9,19)]; [y.cone((0,-5,z),(0,0,z),1.7,1.7,IRON) for z in(-4.5,0,4.5)]; [y.ell((5.8,2.6,z+k),1.0,BRASS) for z in(-9,9) for k in(-.9,.9)]
    w=y.at((0,4,-26.5),rz(q['wh'])); w.ring((0,0,0),(0,0,1),14.5,1.3,TIMB); w.ring((0,0,0),(0,0,1),12.8,.8,IRON); [w.cone((0,0,0),(13*math.cos(a),13*math.sin(a),0),1.1,1.0,TIMB) for a in np.arange(6)*math.pi/3]; w.ell((0,0,1),2.6,IRON)
    # arms from the yoke ends, legs from under the rim
    for z,h,b in((1,q['hR'],q['bR']),(-1,q['hL'],q['bL'])):
        sh=y.P((1,1.5,24.5*z)); hw=A(*h)+A(q['x'],0,0); el,wr=ik(sh,hw+A(-3,2.6,0),27,27,B.D(A(-.8,.55,.9*z))); n.ell(sh,6.2,IRON,.5); n.ell(sh+A(0,0,3.6*z),3.2,BZ)
        c=n.grp(); u=nrm(el-sh); n.cone(sh,el,4.2,3.8,TIMB,.6,c); [n.cone(sh+u*k,sh+u*(k+2),4.9,4.8,IRON) for k in(8,18)]; n.ell(el,5.4,BZ,.5); v=nrm(wr-el); n.cone(el,wr,4.4,5.8,GRN.w(lambda l,q_,n_:(l+(noise(q_,.3,5)-.5)*.2,[(noise(q_,.22,8)>.68,VERD)])),.6); n.cone(wr-v*4,wr-v*2,6.6,6.6,BZ); n.cone(el+v*7,el+v*9,5.4,5.5,BZ)
        fist(n,wr+v*1.5,nrm(A(1,0,0)+v*.25-A(0,.12,0)),1.08,BRONZE)
        hip=B.P((-4,3,11*z)); fo=A(*b)+A(q['x'],0,0); kn,an=ik(hip,fo+A(0,2,0),13,13,A(.6,.5,.7*z)); n.cone(hip,kn,3.4,3.0,IRON); n.ell(kn,3.6,BZ); n.cone(kn,an,3.0,3.4,IRON); F=n.at(an,ry(-8*z)); F.box((2,-2.2,0),(6.4,2.6,4.6),1.6,BRONZE)
    return n
CL=dict(yaw=36,pitch=9,size=(236,190),foot=(104,20),zoom=1.0); DL=lambda **k:render(low(k),**CL)
def rows_low():
    idle=[DL(cl=6),DL(y=19,cl=1),DL(y=18.4,cl=-6),DL(y=19,cl=-1)]
    mv=[DL(hR=(34,9,33),hL=(12,5,-30),bR=(-22,4,15),bL=(-8,5,-14),tilt=-5,cl=10,roll=-3,wh=10),DL(hR=(33,5,33),hL=(8,5,-30),bR=(-18,6,15),bL=(-10,4,-14),tilt=-8,y=18,cl=2,wh=20),DL(hR=(20,5,33),hL=(22,14,-30),bR=(-10,6,15),bL=(-16,4,-14),tilt=-3,y=21,cl=-8,roll=3,wh=30),DL(hR=(12,5,33),hL=(36,8,-30),bR=(-9,4,15),bL=(-21,4,-14),tilt=-5,cl=-10,roll=3,wh=40),DL(hR=(10,5,33),hL=(34,5,-30),bR=(-12,4,15),bL=(-18,6,-14),tilt=-8,y=18,cl=-2,wh=50),DL(hR=(22,14,33),hL=(20,5,-30),bR=(-18,4,15),bL=(-10,6,-14),tilt=-3,y=21,cl=8,roll=-3,wh=60)]
    w1=[DL(tilt=10,cl=-14,eye='angry',hR=(20,5,36),hL=(22,5,-33)),DL(tilt=26,x=-5,cl=-26,eye='angry',y=22,hR=(24,5,38),hL=(26,5,-35),bR=(-12,4,15),bL=(-10,4,-14),hum=.4,wh=-30),DL(tilt=30,x=-6,cl=-28,eye='angry',y=22.4,hR=(25,5,38),hL=(27,5,-35),bR=(-11,4,15),bL=(-9,4,-14),hum=.8,wh=-36)]
    ri=[DL(tilt=-12,x=4,cl=24,eye='wide',y=21,hR=(16,5,38),hL=(18,5,-35),hum=1.4,wh=30),DL(tilt=22,x=0,cl=-26,eye='wide',y=22,hR=(20,5,38),hL=(22,5,-35),hum=1.7,wh=-20),DL(tilt=-10,x=3,cl=22,eye='wide',y=20,hR=(17,5,38),hL=(19,5,-35),hum=1.2,wh=24),DL(tilt=8,cl=-14,y=20,hum=.6),DL(tilt=-3,cl=6,hum=.2)]
    up=dict(hR=(10,84,34),hL=(14,82,-32),bR=(-13,4,15),bL=(-3,4,-14))
    w2=[DL(tilt=-6,y=17,cl=6,eye='angry',hR=(26,16,38),hL=(28,16,-36)),DL(tilt=20,y=27,x=-6,cl=-18,eye='angry',hum=.6,**up),DL(tilt=23,y=28,x=-7,cl=-20,eye='angry',hum=1.,**up)]
    to=[DL(tilt=0,y=29,x=4,cl=10,eye='wide',hR=(40,56,30),hL=(42,54,-28),bR=(-20,6,15),bL=(-4,4,-14),hum=1),DL(tilt=-24,y=17,x=8,cl=20,eye='wide',hR=(38,5,30),hL=(40,5,-28),bR=(-26,5,15),bL=(-10,4,-14),hum=2,wh=40),DL(tilt=-20,y=16,x=8,cl=-12,eye='wide',hR=(38,5,30),hL=(40,5,-28),bR=(-26,4,15),bL=(-10,4,-14),hum=1.4,wh=30),DL(tilt=-10,y=18,x=4,cl=8,hR=(32,5,32),hL=(34,5,-30),bR=(-21,4,15),bL=(-10,4,-14),hum=.5)]
    hit=[DL(tilt=20,roll=8,x=-8,y=23,cl=-28,eye='shut',on=.6,hR=(26,34,44),hL=(30,22,-38),bR=(-10,4,15),bL=(-2,9,-14))]
    sg=[DL(tilt=-14,y=11,cl=10,roll=6,eye='shut',on=.5,hR=(28,5,40),hL=(26,5,-36),bR=(-20,4,18),bL=(-16,4,-18)),DL(tilt=-12,y=10,cl=-6,roll=-5,eye='open',on=.3,hR=(28,5,40),hL=(26,5,-36),bR=(-20,4,18),bL=(-16,4,-18))]
    de=[DL(tilt=8,y=14,cl=-10,roll=6,eye='wide',on=.6,hR=(30,20,42),hL=(28,14,-38)),DL(tilt=-6,y=1.6,cl=4,eye='shut',on=.3,hR=(30,5,42),hL=(28,5,-38),bR=(-30,4,20),bL=(-28,4,-20)),DL(tilt=-9,y=1.6,cl=8,roll=-3,eye='shut',on=0,hR=(31,5,43),hL=(29,5,-39),bR=(-30,4,20),bL=(-28,4,-20),wh=12)]
    return [('Idle','the clapper swings',idle,'16 14 16 14'),('Walk','on its fists',mv,'9 9 9 9 9 9'),('Warning 1','leans back, clapper drawn',w1,'10 14 18'),('Attack 1','ring',ri,'5 8 8 8 8'),('Warning 2','both fists go up',w2,'10 16 18'),('Attack 2','toll, both fists into the ground',to,'4 18 10 10'),('Hit','',hit,'28'),('Held in time','',[held(to[0])],'hold'),('Staggered','',sg,'14 14'),('Defeated','sits down on its rim and goes quiet',de,'8 12 hold')]
if __name__=='__main__':
    import sys
    if sys.argv[1:]==['l']: show([DL(cl=6),DL(tilt=23,y=28,x=-7,cl=-20,eye='angry',hum=1.,hR=(10,84,34),hL=(14,82,-32),bR=(-13,4,15),bL=(-3,4,-14)),DL(tilt=-24,y=17,x=8,cl=20,eye='wide',hR=(38,5,30),hL=(40,5,-28),bR=(-26,5,15),bL=(-10,4,-14),hum=2,wh=40),DL(tilt=-9,y=1.6,cl=8,roll=-3,eye='shut',on=0,hR=(31,5,43),hL=(29,5,-39),bR=(-30,4,20),bL=(-28,4,-20),wh=12)],z=3,cols=4)
    elif sys.argv[1:]==['low']:
        import sheet; sheet.go('low-bell','Low Bell','Chapter 2 foe. First pass, free method. # drawings.',rows_low(),CL,rough='the sound rings and floor crack are separate effects still to draw.',move=-.9,fx=430)
    elif len(sys.argv)>1: show([DH(tilt=6,hd=-3,arm=.1),DH(y=14.5,fy=13,tilt=0,hd=4,arm=.9),DH(y=12.5,tilt=-46,hd=-22,arm=1.3,eye='wide',hum=1.4,bx=5),DH(x=0,y=15.2,bx=-6,tilt=-90,plant=0,cl=30,eye='shut',on=0,arm=-.1,hd=-3)],z=5,cols=4)
    else: import sheet; sheet.go('handbell','Handbell','Chapter 2 foe. First pass, free method. # drawings.',rows_hand(),CH,rough='the sound rings are a separate effect still to draw.',move=-1.8,fx=450)
