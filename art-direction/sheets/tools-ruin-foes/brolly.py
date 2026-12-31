"""Lost Property: an umbrella nobody came back for. It took to hanging from the rafters, and now it flies."""
from ruin import *
PLUM=Mat('1c0c28 341648 54286c 784294 a066b8 c892d0',gloss=.2,bias=.06); PLUM2=Mat('140a24 24123c 3c2058 58347c 7c50a0 a474bc',gloss=.2,bias=.06); PATCH=Mat('5a2410 94461c cc7428 f0a440 ffd078',bias=.05); HANDLE=Mat('3a1c0c 62341a 8c5428 b87c3c dca85c f8d488',gloss=.5,bias=.05)
def stripes(l,q,n): a=np.arctan2(q[:,2],q[:,0]); return l+np.where(np.abs(((a*3.2/math.pi+q[:,1]*.07)%1)-.5)<.13,-.22,0)
def brolly(p):
    """flap: how high the wings are held; fan: angle between ribs; reach: rib length; inv: blown inside out; tip: body pitch (90 = spear); turn toward the viewer"""
    q=dict(x=0,y=0,tip=-8,roll=0,turn=44,flap=38,fan=30,reach=31,inv=0,eye='open',bill=6,hd=0,hx=0,strap=0,fold=0,swirl=0,drop=0); q.update(p); n=N()
    B=n.at((q['x'],40+q['y'],0),ry(-q['turn'])).at((0,0,0),rz(q['tip'])@rx(q['roll']))
    # furled body, ferrule tail
    for i,(a,b,r0,r1) in enumerate(((-18,-7,2.2,6.0),(-7,6,6.0,7.6),(6,16,7.6,3.6))): B.cone((0,a,0),(0,b,0),r0,r1,PLUM.w(stripes),1.4,900)
    B.ring((0,-2,0),(0,1,0),7.0,1.3,HANDLE.w(None,bias=-.1)); B.ell((6.2,-2,3.4),(1.7,1.7,1.4),BRASS,.3)
    if q['strap']: [B.ring((0,y,0),(0,1,0),rr,1.0,BRASS) for y,rr in((5,7.4),(-10,4.8))]
    B.cone((0,-18,0),(0,-24,0),2.6,1.6,BRASS,.5); B.cone((0,-24,0),(0,-31,0),1.2,.3,STEEL,.4); B.ring((0,-19,0),(0,1,0),2.4,.8,IRON)
    # neck: the crooked handle, ending in a carved duck
    hx=q['hx']; g=B.grp(); B.curve([(0,15,0),(-1+hx*.3,23,0),(1+hx*.6,31,0),(6+hx,34,0)],2.6,3.0,HANDLE,10,.8,g); [B.ring((0,y,0),(0,1,0),3.0,.9,BRASS) for y in(16,18.6)]
    H=B.at((8+hx,34,0),ry(30*(q['turn']/44))@rz(q['hd'])); g=H.grp(); H.ell((0,0,0),(6.8,6.0,5.8),HANDLE,0,g)
    bk=q['bill']; u=H.at((4.6,-.4,0),rz(bk*.5)); u.cone((0,0,0),(10,-1.2,0),3.0,1.5,PATCH,.5); u.ell((10,-1.2,0),(2.6,1.3,2.6),PATCH,.5); low=H.at((4.4,-2.6,0),rz(-bk)); low.cone((0,0,0),(8,-.8,0),1.9,1.1,PATCH.w(None,bias=-.1),.4)
    if bk>14: H.cone((5,-1.6,0),(9,-2.4-bk*.06,0),1.2,.6,MOUTH,.3)
    H.ell((-4,5,0),(2.2,3.0,2.0),HANDLE,.8)
    for s in(1,-1):
        e=H.at((2.4,1.8,4.6*s),ry(-14*s))
        e.ell((0,0,0),(3.0,3.0,1.4),WHITE)
        if q['eye']=='shut': e.box((0,0,1.5),(2.3,.5,.3),.2,VOID)
        else:
            e.ell((.8,-.1,1.1),(1.4 if q['eye']!='wide' else 1.0,1.8 if q['eye']!='wide' else 1.2,.8),VOID); e.ell((.3,.8,1.9),(.6,.6,.3),WHITE)
            if q['eye']=='angry': e.at((0,2.9,1.2),rz(28)).box((0,0,0),(3.6,1.0,.8),.4,HANDLE.w(None,bias=-.3))
    # wings: canopy split in two, ribs for finger bones
    for s in(1,-1):
        root=A(-1,10,3.5*s); fl=q['flap']+(q['swirl']); tips=[]; mids=[]
        ribs=4
        for i in range(ribs):
            a=math.radians(fl-i*q['fan']); ln=q['reach']*(1.0,1.08,.98,.82)[i]
            d=A(-.22-.05*i,math.sin(a),math.cos(a)*s)
            if q['fold']: d=A(-.25+.02*i,-1,(.16+.07*i)*s)
            d=nrm(d); el=root+d*ln*.52+A(0,(4.5 if not q['inv'] else -5)*(1-q['fold']),0); tp=root+d*ln+A(0,(-2 if not q['inv'] else 6)*(1-q['fold']),0); tips.append((el,tp))
        for i,(el,tp) in enumerate(tips):
            B.chain([root,el,tp],[1.3,1.0,.6],STEEL,.3); B.ell(tp,(1.4,1.4,1.4),BRASS)
        for i in range(ribs-1):
            (e0,t0),(e1,t1)=tips[i],tips[i+1]; me=(e0+e1)*.5; mt=(t0+t1)*.5; mt=root+(mt-root)*(.80 if not q['inv'] else 1.05)
            m=(PLUM if i%2==0 else PLUM2) if not(i==1 and s>0) else PATCH
            g=B.grp()
            for tri in((root,e0,me),(root,me,e1),(e0,t0,mt),(e0,mt,me),(me,mt,e1),(e1,mt,t1)): B.tri(*tri,.45,m,.3,g)
    return n
C=dict(yaw=26,pitch=8,size=(236,176),foot=(108,24),zoom=1.0)
def rows():
    D=drawer(brolly,C)
    idle=[D(flap=40,y=0),D(flap=54,fan=33,y=-2,hd=-4),D(flap=30,fan=30,y=3,hd=0,bill=10),D(flap=8,fan=24,y=4,hd=4)]
    mv=[D(flap=62,fan=34,y=-3,tip=-18),D(flap=28,fan=34,y=2,tip=-24),D(flap=-12,fan=24,y=6,tip=-20),D(flap=20,fan=12,reach=28,y=2,tip=-16)]
    w1=[D(eye='angry',flap=70,fan=34,y=6,tip=10),D(eye='angry',flap=80,fan=24,y=16,tip=40,turn=26,hd=-20,x=-4),D(eye='angry',fold=1,flap=0,tip=72,turn=10,x=-9,y=19,hd=-55,hx=-2,bill=18)]
    a1=[D(eye='angry',fold=1,turn=6,tip=96,x=8,y=10,hd=-80),D(eye='angry',fold=1,turn=2,tip=112,x=36,y=-6,hd=-96,bill=0),D(eye='angry',fold=1,turn=2,tip=114,x=38,y=-8,hd=-96,swirl=20),D(flap=50,turn=30,tip=20,x=20,y=0,hd=-10)]
    w2=[D(eye='angry',flap=80,fan=40,y=6,bill=16),D(eye='angry',flap=98,fan=56,reach=35,y=8,bill=24,hd=8,tip=-4),D(eye='angry',flap=106,fan=62,reach=37,y=10,bill=32,hd=12,tip=2)]
    a2=[D(eye='angry',flap=70,fan=62,reach=37,tip=-40,x=6,y=4,turn=80,hd=30),D(eye='angry',flap=115,fan=70,reach=38,tip=-70,x=18,y=-2,turn=82,hd=55),D(eye='angry',flap=145,fan=70,reach=38,tip=-70,x=28,y=-2,turn=82,hd=55),D(flap=30,fan=30,tip=-20,x=14,y=2)]
    hit=[D(x=-10,tip=22,eye='wide',bill=30,flap=60,fan=34,inv=1,y=4,hd=18)]
    sg=[D(eye='shut',flap=-24,fan=16,reach=29,y=-13,tip=14,hd=-34,hx=2,bill=12,inv=1),D(eye='shut',flap=-30,fan=18,reach=29,y=-15,tip=-4,hd=-42,hx=2,bill=14,inv=1)]
    de=[D(eye='wide',fold=1,tip=-22,turn=34,y=-12,hd=-20,bill=24),D(eye='shut',fold=1,tip=-56,turn=24,x=-4,y=-27,hd=10,bill=10),D(eye='shut',fold=1,tip=-90,x=-6,y=-32,hd=20,strap=1,turn=20,bill=2)]
    return [('Idle','hovers',idle,'10 10 10 10'),('Fly','',mv,'6 6 6 6'),('Warning 1','folds up and takes aim',w1,'8 9 16'),('Attack 1','dives point first',a1,'4 14 8 9'),('Warning 2','opens as wide as it can',w2,'8 10 14'),('Attack 2','tips over and spins through',a2,'4 10 10 9'),('Hit','blown inside out',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','droops',sg,'14 14'),('Defeated','folds, falls, and does up its own strap',de,'9 11 hold')]
if __name__=='__main__': run('lost-property','Lost Property','Haunted foe',rows,C,move=-1.8,fx=500,
    fight='It is out of reach while it hovers. It comes down on its own: first as a spear (Attack 1), which sticks in the ground if it misses, then as a spinning wheel (Attack 2). Hit it while it is stuck. Wind magic or a heavy blow turns it inside out, and then it cannot fly.',
    effects='- a spin blur ring around the open canopy (Attack 2)\n- a puff of dirt where the point sticks (Attack 1, drawing 2)\n- rain drops shaken off when it is hit')
