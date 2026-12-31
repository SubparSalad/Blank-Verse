"""Weathercock: the iron cockerel off a fallen tower, still standing on its pole. It hops, and its arrow swings round to say where it will strike."""
from ruin import *
TIN=Mat('12181e 243040 3c5066 5e7890 8ca8b8 c8dcdc',gloss=.4,bias=.03); VERD=Mat('10261e 1e483a 34705a 58987a 90c4a0',gloss=.2,bias=.05); REDM=Mat('4c100c 8c2414 c4421c e87438 ffb468',gloss=.3,bias=.05)
def plates(l,q,n):
    r=l+(noise(q,.55,2)-.5)*.16; s=np.abs(((q[:,0]*.55+q[:,1])%4.6)-2.3)<.42; r=np.where(s,r-.2,r); return r,[(fbm(q,.3,7)>.64,VERD)]
BODY=TIN.w(plates)
def cock(p):
    """hop height, body lean, head, wings (lift), tail fan, arrow yaw, spread of legs"""
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,hd=0,hx=0,neck=0,beak=0,wing=8,flap=0,tail=1.,ar=0,arz=0,eye='open',coil=1.,sq=0,pole=1,tilt=0,shed=0); q.update(p); n=N()
    base=n.at((q['x'],q['y'],0),rz(q['tilt']))
    # pole, spring foot and the direction arrow
    if q['pole']:
        L=base; L.cone((0,0,0),(0,2.6,0),3.2,2.2,IRON,.5); L.ring((0,3,0),(0,1,0),3.4,1.2,BRASS)
        H0=6; H1=H0+13*q['coil']; pts=[(3.2*math.cos(t*2.3*2*math.pi),H0+(H1-H0)*t,3.2*math.sin(t*2.3*2*math.pi)) for t in np.linspace(0,1,34)]; L.chain(pts,[1.15]*34,STEEL,.3)
        L.ell((0,H1+1.4,0),(3.6,2.0,3.6),BRASS); L.cone((0,H1+2,0),(0,H1+19,0),1.8,1.8,IRON,.4)
        a=L.at((0,H1+13,0),ry(-q['ar'])@rz(q['arz'])); a.cone((-15,0,0),(14,0,0),1.2,1.2,BRASS,.3); a.plate((18,0,0),I3,[(-5,-4),(4,0),(-5,4)],.9,.5,REDM); [a.plate((-15,0,0),I3,[(-5,s*4.4),(3,s*4.4),(6,0),(-2,0)],.6,.3,REDM) for s in(1,-1)]
        for i,(dx,dz) in enumerate(((7,0),(0,7),(-7,0),(0,-7))): L.cone((0,H1+5,0),(dx,H1+5,dz),.9,.9,IRON,.3); L.ell((dx,H1+5,dz),(1.6,1.6,1.6),BRASS)
        top=H1+19
    else: top=2
    B=base.at((0,top+5,0),ry(-q['yaw'])@rz(q['lean'])@rx(q['roll']))
    # legs
    for z in(1,-1):
        B.cone((1,1,3.5*z),(3,-6,3.6*z),2.3,1.4,REDM,.5); B.chain([(3,-6,3.6*z),(8,-6.4,3.8*z)],[1.2,.7],BRASS,.3); B.cone((3,-6,3.6*z),(-1,-7,4*z),1.0,.6,BRASS,.3)
    g=B.grp(); B.ell((0,8+q['sq'],0),(14,10-q['sq']*.6,8.5),BODY,0,g,rz(12)); B.ell((8,10,0),(8,9,7.4),BODY,3,g)
    B.ell((6,5.5,0),(8,5.5,7.6),COPPER.w(plates),1.5)
    # tail: sickle feathers
    cols=[TIN,VERD,COPPER,TIN,REDM]
    for i in range(5):
        t=(i-2)*q['tail']; a=math.radians(118+t*17+i*4); ln=20+i%2*5-abs(t)*1.5; root=A(-10,9+i*.8,(i-2)*.9)
        mid=root+A(math.cos(a)*ln*.62,math.sin(a)*ln*.62,(i-2)*1.3); tip=mid+A(math.cos(a+1.15)*ln*.55,math.sin(a+1.15)*ln*.55,(i-2)*.8)
        if q['shed'] and i in(1,3): continue
        B.curve([tuple(root),tuple(mid),tuple(tip)],2.9,.8,cols[i].w(plates) if cols[i] is TIN else cols[i],10,.6,p=1.6)
    # wings: a fan of riveted slats
    for s in(1,-1):
        W=B.at((-.5,11,7.8*s),rz(q['wing']*(1 if s>0 else .8))@rx(-s*q['flap']))
        for j in range(4): W.plate((-3-j*1.4,-j*2.7,s*(1.4-j*.25)),rz(-8+j*5),[(5,3),(2,-1.6),(-13,-2.4),(-15,-.6),(-6,2.6)],.7,.5,[TIN,VERD,TIN,COPPER][j])
        W.ell((2,0,s*1.2),(5.4,4.6,2.2),TIN.w(plates)); W.ell((3.4,.6,s*3.3),(1.3,1.3,.9),BRASS)
    # neck, head, comb, beak and wattle
    nk=B.at((9,13,0),rz(q['neck'])); nk.curve([(0,0,0),(3+q['hx']*.3,6,0),(4+q['hx'],12,0)],5.6,4.2,BODY,8,2)
    for i in range(7): a=-1.2+i*.4; nk.curve([(2.5+math.cos(a)*3,6-i*.3,math.sin(a)*5),(-.5+math.cos(a)*5,0-abs(i-3)*.4,math.sin(a)*7)],1.6,.4,BRASS,5,.3)
    h=nk.at((5+q['hx'],14,0),ry(-24)@rz(q['hd'])); g=h.grp(); h.ell((0,0,0),(6.2,5.6,5.2),TIN.w(plates),0,g)
    for dx,dy,r in((-4,5.6,2.6),(-.5,7.4,3.2),(3,6.2,2.6)): h.disc((dx,dy,0),(0,0,1),r,1.3,REDM,.5,0)
    bk=q['beak']; u=h.at((4.6,-.2,0),rz(bk*.45)); u.cone((0,0,0),(9,-.6,0),2.8,.4,BRASS,.3); lw=h.at((4.4,-1.8,0),rz(-bk)); lw.cone((0,0,0),(6.4,-.8,0),1.9,.3,BRASS.w(None,bias=-.06),.3)
    if bk>14: h.cone((5,-1.4,0),(8,-2.4-bk*.05,0),1.0,.5,MOUTH,.3)
    h.ell((3.4,-6.4,0),(1.9,3.4,1.8),REDM,.3); h.ell((1.4,-5.4,0),(1.6,2.6,1.5),REDM,.3)
    for s in(1,-1):
        e=h.at((2.2,1.4,4.6*s))
        e.ell((0,0,0),(2.5,2.5,1.2),BRASS)
        if q['eye']=='shut': e.box((.2,0,1.3),(2.0,.45,.3),.2,VOID)
        else:
            e.ell((.1,0,.6),(1.8,1.9 if q['eye']!='wide' else 2.2,1.0),AMB_); e.ell((.6,0,1.5),(.75,1.0 if q['eye']=='angry' else 1.3,.5),VOID)
            if q['eye']=='angry': e.at((0,2.3,1.5),rz(26)).box((0,0,0),(2.9,.8,.5),.3,IRON)
    return n
C=dict(yaw=30,pitch=9,size=(216,160),foot=(96,18),zoom=1.0)
def rows():
    D=drawer(cock,C)
    idle=[D(ar=0),D(ar=24,hd=8,hx=1,coil=.92,neck=-5),D(ar=44,coil=1.0,hd=-4,eye='open'),D(ar=16,hd=14,hx=-1,neck=4,coil=.95)]
    mv=[D(coil=.55,lean=-8,sq=1.4,wing=2),D(y=12,coil=1.2,lean=4,wing=44,flap=30,ar=10),D(y=20,coil=1.1,lean=10,wing=60,flap=52,ar=20,tail=1.2),D(y=6,coil=1.0,lean=-2,wing=28,flap=18,ar=8)]
    w1=[D(ar=40,eye='angry',coil=.8,neck=10),D(ar=190,eye='angry',coil=.6,neck=22,hd=6,lean=8,wing=20,tail=1.2),D(ar=360,eye='angry',coil=.45,neck=30,hd=10,lean=12,wing=26,tail=1.35,beak=10)]
    a1=[D(x=4,neck=10,lean=4,eye='angry',coil=.7,wing=30,flap=20),D(x=24,tilt=-22,neck=-58,hx=6,hd=14,lean=-20,eye='angry',beak=20,coil=1.3,wing=50,flap=36,tail=1.3),D(x=26,tilt=-24,neck=-64,hx=5,hd=4,lean=-24,eye='angry',beak=4,coil=.9,wing=30,flap=14),D(x=10,tilt=-8,neck=-10,eye='open',coil=1.0,wing=16)]
    w2=[D(eye='angry',wing=30,flap=14,tail=1.15,coil=.85),D(eye='wide',wing=62,flap=44,tail=1.4,neck=16,lean=10,beak=26,coil=1.05,hd=14),D(eye='wide',wing=74,flap=58,tail=1.55,neck=20,lean=14,beak=36,coil=1.15,hd=20,y=3)]
    a2=[D(y=34,wing=80,flap=66,tail=1.5,lean=8,eye='angry',beak=10,coil=.5,ar=90),D(y=30,x=16,tilt=-6,wing=18,flap=8,tail=.8,lean=-28,neck=-26,eye='angry',coil=1.35,arz=-64),D(x=24,y=0,wing=2,tail=.8,lean=-14,neck=-14,eye='angry',coil=.35,sq=2.4),D(x=16,y=8,wing=44,flap=30,lean=6,coil=1.15)]
    a2=a2
    hit=[D(x=-10,tilt=20,neck=26,hd=30,eye='wide',beak=34,wing=58,flap=50,tail=1.6,coil=.8,ar=130)]
    sg=[D(tilt=13,neck=-42,hd=-16,eye='shut',wing=-10,tail=.7,coil=.7,ar=60,arz=-18,roll=6),D(tilt=-11,neck=-48,hd=-22,eye='shut',wing=-14,tail=.65,coil=.65,ar=110,arz=-26,roll=-6)]
    de=[D(tilt=40,x=4,neck=10,hd=20,eye='wide',beak=30,wing=50,flap=40,coil=1.3,ar=150,arz=-20,shed=1),D(tilt=74,x=14,y=15,neck=-10,eye='shut',wing=10,coil=1.1,arz=-40,ar=170,shed=1),D(tilt=90,x=20,y=21,neck=-30,hd=-20,eye='shut',wing=-6,coil=.8,arz=-74,ar=180,shed=1,roll=20)]
    return [('Idle','turns in a breeze nobody else feels',idle,'18 14 18 14'),('Hop','bounces on its spring',mv,'5 6 8 5'),('Warning 1','the arrow spins and stops on you',w1,'8 9 16'),('Attack 1','pecks, pole and all',a1,'4 14 6 9'),('Warning 2','crows',w2,'8 10 14'),('Attack 2','springs up and comes down arrow first',a2,'7 5 14 8'),('Hit','',hit,'28'),('Held in time','',[H(a2[0])],'hold'),('Staggered','the arrow droops',sg,'14 14'),('Defeated','topples like the tower did',de,'8 10 hold')]
if __name__=='__main__': run('weathercock','Weathercock','Old-machine foe',rows,C,move=-1.6,fx=480,
    fight='The arrow tells you the target: while it spins, watch who it stops on (Warning 1). Its drop (Attack 2) leaves the spring squashed, and that is when it can be hit hard. It cannot walk, only hop, so anything that stops its spring pins it.',
    effects='- a ring of dust where the spring lands (Hop, Attack 2 drawing 3)\n- a sound burst from the beak in Warning 2\n- a few iron tail feathers falling in Defeated')
