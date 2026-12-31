"""The Late Hour: a longcase clock that is still waiting for someone to come home. It takes its own hands off the dial and fights with them."""
from ruin import *
CASE=Mat('1c0c0c 3a1a14 5c2c1e 80422a a86040 cc8c60',gloss=.25,pat=lambda l,q,n:l+(noise(q*np.array((1.3,.22,1.3)),.8,4)-.5)*.22); DIAL=Mat('6a6258 a09684 ccc4ac ece6cc fffdea',bias=.34,gain=.8); PANE=Mat('04060c 0a1220 162238 2c3c54',gloss=.7); SOCK=Mat('101018 1c1c2a 2c2c40 40405c'); SHOE=Mat('0c0a0e 181418 2a242c 4a404c',gloss=.6)
def dialface(q_):
    lit=q_['eye']
    def p(l,q,n):
        x,y=q[:,0],q[:,1]; a=np.arctan2(y,x); r=np.hypot(x,y)
        ticks=(r>8.9)&(r<11.2)&(np.abs(((a/(2*math.pi)*12+.5)%1)-.5)<.11)
        return np.where((r>7.8)&(r<8.5),l-.2,l),[(ticks,VOID)]
    return p
def hand(n,root,d,L,kind,z=0.):
    """a clock hand held like a blade: kind spade or arrow"""
    d=nrm(d); root=A(*root); f=n.at(root,frame(d,A(0,0,1))) ; f.cone((-6,0,0),(L*.78,0,0),1.7,1.1,IRON,.3); f.ring((-8.4,0,0),(0,0,1),2.8,1.0,BRASS); f.ell((0,0,0),(2.6,2.6,2.0),BRASS,.4)
    B=IRON.w(None,bias=.06)
    if kind=='spade': f.plate((L*.78,0,0),I3,[(-1,0),(1,4.6),(5,5.6),(8,3),(L*.26+6,0),(8,-3),(5,-5.6),(1,-4.6)],.8,.5,B); f.ring((L*.55,0,0),(0,0,1),3.0,.9,IRON)
    else: f.plate((L*.78,0,0),I3,[(-4,6.0),(L*.22+7,0),(-4,-6.0),(0,0)],.8,.5,B); [f.ell((L*.4+i*5,0,0),(1.6,2.6,1.3),IRON,.3) for i in(0,1)]
def clock(p):
    """feet (x, lift); hands: shoulder to grip (HN,HF) and blade direction (dN,dF); swing: pendulum angle; door: open angle; mm hh: hands left on the dial"""
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,FN=(0,0),FF=(0,0),HN=(14,32,17),HF=(12,36,-15),dN=(1,.55,0),dF=(.8,1,0),swing=0,door=0,eye='open',mm=62,hh=128,H=28,fly=0,glass=1); q.update(p); n=N()
    B=n.at((q['x'],q['H']+q['y'],0),ry(-q['yaw'])@rz(q['lean'])@rx(q['roll']))
    # long legs in black stockings and buckled shoes
    for k,z in(('FN',1),('FF',-1)):
        hip=B.P((0,1,z*6)); fx,fy=q[k]; ft=A(q['x'],0,0)+ry(-q['yaw'])@A(fx+z*3,0,z*8)+A(0,fy+3.4,0); kn,ft=ik(hip,ft,15,16,A(1,.1,z*.15))
        g=n.grp(); n.cone(hip,kn,3.4,2.4,SOCK,.8,g); n.cone(kn,ft+A(0,1.6,0),2.4,1.8,SOCK,.8,g); n.ell(ft+A(3,-.6,0),(6.4,2.9,3.2),SHOE,.6); n.ell(ft+A(8.6,.8,0),(1.6,2.0,1.6),SHOE,.8); n.box(ft+A(2.2,2.0,0),(1.7,1.0,3.3),.4,BRASS)
    # plinth, waist and hood
    B.box((0,4,0),(12.6,5.0,8.6),1.0,CASE); B.box((0,9.6,0),(13.6,1.3,9.6),.5,CASE); B.box((0,-.6,0),(13.6,1.2,9.6),.5,CASE)
    B.box((0,24,0),(9.6,14,6.8),1.2,CASE)
    B.box((0,38.6,0),(12.0,1.3,9.0),.5,CASE)
    B.box((0,53,0),(12.8,13.2,8.4),1.2,CASE); [B.cone((s*11,42,9),(s*11,64,9),1.5,1.5,BRASS,.3) for s in(1,-1)]
    B.box((0,67,0),(14.6,1.6,10.0),.6,CASE); B.disc((0,68,0),(0,0,1),10.4,7.0,CASE,1.0,n=18)
    B.ring((0,68,7.4),(0,0,1),7.6,1.0,BRASS)
    for x,y in((-13,71),(13,71),(0,80.6)): B.ell((x,y,0),(2.6,2.6,2.6),BRASS,.3); B.cone((x,y+2,0),(x,y+5,0),1.2,.3,BRASS,.3)
    # the long window with its pendulum
    B.box((0,23.6,6.6),(6.4,12.2,.8),1.4,PANE); B.ring((0,23.6,7.0),(0,0,1),7.4,1.0,BRASS,.86) if False else None
    for s in(1,-1): B.box((s*7.1,23.6,7.3),(.8,12.6,.7),.3,BRASS)
    for y in(10.9,36.3): B.box((0,y,7.3),(7.9,.8,.7),.3,BRASS)
    pv=B.at((0,34.5,8.4),rz(q['swing'])); 
    if not q['fly']:
        pv.cone((0,0,0),(0,-18,0),.8,.8,BRASS.w(None,bias=.1),.2); pv.disc((0,-20,0.2),(0,0,1),5.0,1.0,BRASS.w(None,bias=.12),.6); pv.ell((-1.4,-18.6,1.3),(1.2,1.2,.6),WHITE)
    if q['door']:
        d=B.at((-7.4,23.6,8.0),ry(-q['door'])); d.box((7.2,0,0),(7.4,13,.7),.5,CASE); d.box((7.2,0,.8),(5.2,10.4,.3),.5,PANE); [d.box((7.2,y,1.0),(5.8,.6,.4),.2,BRASS) for y in(-10.8,10.8)]
    # the dial: its face
    F=B.at((.4,53,8.6),ry(-6)); F.disc((0,0,0),(0,0,1),12.2,.8,DIAL.w(dialface(q)),.3,n=22); F.ring((0,0,.8),(0,0,1),12.4,1.3,BRASS)
    for s in(1,-1):
        e=F.at((4.4*s,2.8,1.2))
        if q['eye']=='shut': e.box((0,0,.2),(2.8,.55,.3),.2,VOID)
        else:
            e.ell((0,0,0),(2.5 if q['eye']!='wide' else 3.0,3.0 if q['eye']!='wide' else 3.5,.7),VOID); e.ell((.7,.9,.8),(.9,.9,.4),WHITE)
            if q['eye']=='angry': e.at((0,3.4,.9),rz(26*s)).box((0,0,0),(3.8,.95,.4),.3,VOID)
    # the two hands left on the dial make its moustache
    for ang,ln,w in((q['hh'],7.6,1.5),(q['mm'],9.6,1.0)):
        a=math.radians(90-ang); F.cone((0,-2.2,1.4),(math.cos(a)*ln,-2.2+math.sin(a)*ln,1.4),w,.5,IRON,.2)
    F.ell((0,-2.2,1.8),(1.7,1.7,1.1),BRASS)
    # arms: black sleeves, white gloves, a clock hand in each
    for H_,d,kind,z in((q['HF'],q['dF'],'arrow',-1),(q['HN'],q['dN'],'spade',1)):
        sh=B.P((0,37,z*9)); hd=B.P((H_[0],H_[1],H_[2])); el,hd=ik(sh,hd,13,13,A(-1,-.3,z*.8)); g=n.grp(); n.cone(sh,el,3.0,2.3,SOCK,.7,g); n.cone(el,hd,2.3,1.9,SOCK,.7,g); n.ell(sh,(3.8,3.8,3.8),BRASS,.6); n.ell(el+A(0,0,0),(2.6,2.6,2.6),SOCK,.8,g); n.ell(hd,(3.6,3.4,3.4),WHITE,.5)
        hand(n,hd,B.D(d),25 if kind=='arrow' else 28,kind)
    # the pendulum thrown on its chain
    if q['fly']:
        fx,fy=q['fly']; a=B.P((0,28,9)); b=B.P((fx,fy,12)); mid=(a+b)/2+A(0,-7,3); n.curve([a,mid,b],.9,.9,BRASS,10,.2); n.disc(b,(0,0,1),8.0,1.6,BRASS.w(None,bias=.1),.8); n.ring(b+A(0,0,1.8),(0,0,1),5.0,.8,IRON); n.ell(b+A(-2.4,2.4,2.4),(1.8,1.8,.8),WHITE)
    return n
C=dict(yaw=28,pitch=8,size=(236,176),foot=(96,20),zoom=1.0)
def rows():
    D=drawer(clock,C)
    idle=[D(swing=-22,mm=62),D(swing=0,y=-.8,mm=68,HN=(14,31,17),HF=(12,35,-15)),D(swing=22,y=-1.2,mm=74,eye='open'),D(swing=0,y=-.6,mm=68)]
    mv=[D(FN=(14,0),FF=(-12,3),swing=16,lean=-5,H=28),D(FN=(2,0),FF=(1,10),swing=0,y=1.5,lean=-3),D(FN=(-12,3),FF=(14,0),swing=-16,lean=-5),D(FN=(1,10),FF=(2,0),swing=0,y=1.5,lean=-3)]
    w1=[D(eye='angry',HN=(16,38,19),HF=(12,44,-16),dN=(.6,1,0),dF=(.1,1,0),mm=0,hh=0,swing=-10),D(eye='angry',HN=(-12,56,17),HF=(-12,58,-15),dN=(-.5,1,0),dF=(-.9,.8,0),lean=8,x=-3,swing=-20,mm=0,hh=0,FN=(8,0),FF=(-6,0)),D(eye='angry',HN=(-18,55,15),HF=(-18,58,-14),dN=(-.9,.7,0),dF=(-1,.2,0),lean=13,x=-5,swing=-28,mm=0,hh=0,FN=(10,0),FF=(-7,0))]
    a1=[D(eye='angry',HN=(16,50,18),HF=(14,54,-16),dN=(.5,1,0),dF=(.7,.8,0),lean=-6,x=8,FN=(14,6),FF=(-8,0),mm=90,hh=270),D(eye='angry',HN=(24,24,14),HF=(22,44,-12),dN=(1,-.35,0),dF=(1,-.65,0),lean=-18,x=18,y=-4,FN=(17,0),FF=(-14,0),mm=110,hh=250,swing=-30),D(eye='angry',HN=(20,18,13),HF=(20,40,-12),dN=(.7,-.8,0),dF=(.8,-.6,0),lean=-22,x=18,y=-5,FN=(17,0),FF=(-14,0),swing=-24),D(HN=(14,30,17),HF=(12,36,-15),lean=-5,x=6,FN=(6,0),FF=(-3,0))]
    w2=[D(eye='wide',door=40,swing=-35,mm=0,hh=330,HN=(10,30,20),HF=(8,32,-18),dN=(.6,.4,0),dF=(.4,.7,0)),D(eye='angry',door=95,swing=-56,mm=0,hh=0,lean=9,x=-4,HN=(-6,36,22),HF=(-4,40,-20),dN=(-.6,.5,0),dF=(-.3,.8,0),FN=(9,0),FF=(-5,0)),D(eye='angry',door=110,swing=0,fly=(-24,42),mm=0,hh=0,lean=14,x=-6,HN=(-8,34,22),HF=(-6,40,-20),dN=(-.8,.3,0),dF=(-.6,.7,0),FN=(10,0),FF=(-6,0))]
    a2=[D(eye='angry',door=110,fly=(2,66),lean=4,HN=(-8,34,22),HF=(-6,40,-20),dN=(-.8,.3,0),dF=(-.6,.6,0),FN=(8,0),FF=(-4,0)),D(eye='angry',door=110,fly=(46,22),lean=-12,x=8,HN=(-10,30,22),HF=(-10,36,-20),dN=(-1,.1,0),dF=(-1,.4,0),FN=(14,0),FF=(-9,0)),D(eye='angry',door=110,fly=(42,8),lean=-14,x=9,y=-3,HN=(-10,28,22),HF=(-10,34,-20),dN=(-1,.1,0),dF=(-1,.4,0),FN=(14,0),FF=(-9,0)),D(door=60,swing=30,lean=-4,x=3,FN=(4,0),FF=(-2,0))]
    hit=[D(x=-9,lean=19,eye='wide',swing=44,door=55,HN=(-14,54,19),HF=(-16,56,-18),dN=(-.3,1,0),dF=(-.9,.5,0),FN=(12,12),FF=(-2,0),mm=300,hh=40)]
    sg=[D(eye='shut',lean=-9,roll=5,H=23,swing=8,door=30,HN=(10,16,17),HF=(8,18,-15),dN=(.5,-1,0),dF=(.2,-1,0),mm=170,hh=190,FN=(10,0),FF=(-8,0)),D(eye='shut',lean=-11,roll=-5,H=22,swing=-8,door=36,HN=(9,15,17),HF=(7,17,-15),dN=(.35,-1,0),dF=(0,-1,0),mm=175,hh=186,FN=(10,0),FF=(-8,0))]
    de=[D(eye='wide',lean=10,H=18,door=80,swing=30,HN=(12,26,21),HF=(8,30,-19),dN=(.9,.1,0),dF=(.6,.6,0),FN=(18,0),FF=(10,0),mm=150,hh=210),D(eye='shut',lean=16,H=6.5,door=100,swing=8,HN=(14,10,19),HF=(10,8,-17),dN=(1,-.1,0),dF=(.8,-.15,0),FN=(30,0),FF=(24,0),mm=178,hh=182),D(eye='shut',lean=6,H=5,door=104,swing=0,HN=(12,6,19),HF=(8,6,-17),dN=(1,0,0),dF=(1,0,0),FN=(31,0),FF=(26,0),mm=180,hh=180)]
    return [('Idle','keeps time',idle,'18 12 18 12'),('Move','long, stiff strides',mv,'8 8 8 8'),('Warning 1','raises both hands to twelve',w1,'8 9 16'),('Attack 1','strikes the hour downward',a1,'4 14 7 9'),('Warning 2','opens its door and draws the pendulum back',w2,'8 10 14'),('Attack 2','throws the pendulum',a2,'4 14 7 9'),('Hit','',hit,'28'),('Held in time','',[H(a2[1])],'hold'),('Staggered','runs down',sg,'16 16'),('Defeated','sits down and stops',de,'9 11 hold')]
if __name__=='__main__': run('late-hour','The Late Hour','Haunted foe',rows,C,move=-1.7,fx=500,
    fight='A tall duellist. Its moustache is its two hands: when both point to twelve (Warning 1) the blades come down, so stand close or far, not middle. When the door opens (Warning 2) the pendulum flies the length of its chain. Caught mid-swing and Held, it cannot strike the hour, and the whole party gets a free round.',
    effects='- two crossing white arcs for the blades (Attack 1, drawing 2)\n- a ring of sound when the pendulum lands (Attack 2, drawing 2)\n- loose cogs when it is Staggered')
