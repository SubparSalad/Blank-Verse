"""Runaway Wheel: the drive wheel of an old engine that shook itself loose. It kept the engine's lamp for an eye."""
from ruin import *
GRN=Mat('12241e 1e4034 34624a 5c8a64 94b688',gloss=.3,bias=.05); OAK2=Mat('2a160e 4c2c18 744826 9c6c3a c49a5e',bias=.05); GLASS=Mat('b4480c e8841c ffb83c ffe488 fffce4',bias=.30,gain=.7,gloss=.5,glow=1); TAR=Mat('100c10 1c161a 302830 4a4048',gloss=.5)
RAD=37
def wear(l,q,n):
    v=fbm(q,.22,4); r=l+(noise(q,.9,6)-.5)*.12; return r,[(v>.62,RUST)]
def grain(l,q,n): r=np.hypot(q[:,0],q[:,1]); return l+(noise(np.stack([r*3,q[:,2]*2,np.arctan2(q[:,1],q[:,0])*3],-1),.6,3)-.5)*.30
def wheel(p):
    """a turn of the wheel; tilt toward the viewer; lean forward; lid 0 open 1 shut; look (x,y) of the pupil; spin draws fast spokes"""
    q=dict(x=0,y=0,z=0,a=0,tilt=-7,turn=0,lid=.12,look=(2.6,.4),spin=0,puls=1.,squash=0,out=0,lamps=1,brow=0,cable=0,flat=0); q.update(p); n=N()
    R=ry(-q['turn'])@rx(q['tilt']); t=math.radians(abs(q['tilt'])); c=A(q['x'],q['y'],q['z'])+R@A(0,RAD,0); c[1]=max(c[1],7+q['y']); f=n.at(c,R); w=f.at((0,0,0),rz(-q['a']))
    m=14
    # iron tyre with teeth, one of them long gone
    w.ring((0,0,0),(0,0,1),RAD-4.4,2.6,IRON.w(wear),1)
    for s in(1,-1): w.ring((0,0,3.4*s),(0,0,1),RAD-5.0,1.8,GRN.w(wear),1)
    for i in range(m):
        b=i*2*math.pi/m
        if i==5: continue
        k=w.at((math.cos(b)*(RAD-1.6),math.sin(b)*(RAD-1.6),0),rz(math.degrees(b))); k.box((0,0,0),(2.6,2.7 if i!=9 else 1.7,4.4),.7,IRON.w(wear) if i!=9 else RUST); k.ell((-2.6,0,4.7),(1.0,1.0,.8),BRASS)
    w.ring((0,0,0),(0,0,1),RAD-9.4,3.0,OAK2.w(grain),1)
    # spokes, turned like chair legs. One is mended with rope
    if not q['spin']:
        for i in range(7):
            b=i*2*math.pi/7+.2; u=A(math.cos(b),math.sin(b),0); mt=OAK2.w(None) if i!=2 else OAK2.w(None,bias=.12); g=w.grp(); w.cone(u*9,u*16,2.0,3.0,mt,.8,g); w.cone(u*16,u*25,3.0,1.9,mt,.8,g); w.ring(u*13.5,u,2.5,.7,BRASS)
            if i==2: [w.ring(u*(18+j*1.7),u,2.9-.12*j,.75,ROPE) for j in range(4)]
            if q['lamps'] and i%2==0: b2=b+math.pi/7; v=A(math.cos(b2),math.sin(b2),0); w.ell(v*(RAD-11.2)+A(0,0,2.4),(2.1,2.1,1.6),GLASS if q['lamps']==1 else DARK)
    else:
        for i in range(7):
            b=i*2*math.pi/7+.2; w.chain([A(math.cos(b+j*.13),math.sin(b+j*.13),0)*(9+j*3.4) for j in range(6)],[2.2,2.1,1.9,1.6,1.2,.6],OAK2.w(None,bias=.10-.02*(i%2)),.6)
        if q['lamps']==1: [w.chain([A(math.cos(j0+j*.2),math.sin(j0+j*.2),0)*(RAD-11.6)+A(0,0,2.8) for j in range(7)],[.25,.6,.8,.9,.8,.6,.25],GLASS,.3) for j0 in(.3,2.4,4.5)]
    # snapped drive shaft on the far side
    f.cone((0,0,-4),(0,0,-15),5.0,4.6,IRON.w(wear)); [f.cone((2.6*math.cos(j),2.6*math.sin(j),-14),(3.2*math.cos(j),3.2*math.sin(j),-17-1.6*(j%2)),1.6,.4,IRON) for j in range(6)]; f.ring((0,0,-9),(0,0,1),5.2,1.1,BRASS)
    # the hub never turns: brass drum, glass eye, two shutters
    h=f.at((0,0,5+q['out'])); h.disc((0,0,-3),(0,0,1),11.4,3.6,BRASS.w(lambda l,qq,nn:l+(noise(qq,.6,5)-.5)*.2),1.2,n=20); h.ring((0,0,1.0),(0,0,1),11.4,1.8,BRASS); [h.ell((11.8*math.cos(j*math.pi/4+.4),11.8*math.sin(j*math.pi/4+.4),2.6),(1.1,1.1,.9),IRON) for j in range(8)]
    lx,ly=q['look']; e=q['lid']; br=math.radians(q['brow']); lit=q['puls']>0
    def eye(l,qq,nn):
        x,y=qq[:,0],qq[:,1]; u=x*math.cos(br)+y*math.sin(br); v=-x*math.sin(br)+y*math.cos(br)
        top=10.2-e*11.6; bot=-10.2+e*8.6; up=v>top; lo=v<bot; edge=(np.abs(v-top)<1.1)|(np.abs(v-bot)<1.1)
        ball=~(up|lo); pu=ball&lit&(((x-lx*1.2)/3.5)**2+((y-ly*1.2)/4.6)**2<1); hl=pu&((x-lx*1.2+1.4)**2+(y-ly*1.2-2.0)**2<1.7); iris=ball&lit&~pu&(((x-lx)/6.0)**2+((y-ly)/6.8)**2<1)
        r=np.where(iris,l-.22,l); r=np.where((up|lo)&edge,l-.3,r)
        return r,[(pu,VOID),(hl,WHITE),(up|lo,COPPER.w(None,bias=.04)),((up&(v<top+1.3))|(lo&(v>bot-1.3)),TAR)]
    h.ell((0,0,1.8),(10.0,10.0,4.6),(GLASS if lit else TAR).w(eye))
    h.ring((0,0,2.2),(0,0,1),10.6,1.3,IRON)
    # a frayed belt still caught round the shaft
    s=q['cable']; f.curve([(4,3,-10),(8,-4-s*.2,-12),(3-s,-18,-12),(-3-s*1.8,-27+abs(s)*.5,-11)],1.5,.8,LEATHER,9)
    return n
C=dict(yaw=32,pitch=9,size=(214,124),foot=(96,20),zoom=1.0)
def rows():
    D=drawer(wheel,C); an=dict(lid=.44,brow=-22)
    idle=[D(a=0),D(a=4,x=1,tilt=-5,look=(2.2,-.4)),D(a=6,x=2,tilt=-3,cable=-1,lid=.2),D(a=2,x=.5,tilt=-6,cable=1,look=(3,.6))]
    mv=[D(a=i*13,tilt=(-7,-4,-2,-5)[i],y=(0,1,0,2)[i],cable=5+i%2*2,look=(3.4,0),turn=(0,2,4,1)[i]) for i in range(4)]
    w1=[D(a=-14,x=-3,cable=-3,**an),D(a=-60,x=-9,spin=1,tilt=-3,cable=9,turn=-4,**an),D(a=-75,x=-10,spin=1,tilt=-9,cable=11,turn=4,puls=1.6,**an)]
    a1=[D(a=20,x=6,spin=1,cable=12,tilt=-2,puls=1.4,**an),D(a=70,x=34,y=3,spin=1,cable=14,tilt=-6,puls=1.6,look=(4,0),**an),D(a=130,x=36,y=0,spin=1,cable=13,tilt=-8,**an),D(a=150,x=18,cable=-6,tilt=-12,lid=.1,look=(1,2))]
    w2=[D(a=8,tilt=-14,cable=2,**an),D(a=14,tilt=-30,cable=3,look=(3.4,1),y=1,**an),D(a=16,tilt=-36,cable=4,look=(3.6,1.4),y=2,**an)]
    a2=[D(a=50,tilt=-60,turn=-24,x=6,y=2,spin=1,z=-14,**an),D(a=90,tilt=-82,turn=20,x=30,y=9,spin=1,z=-30,puls=1.5,**an),D(a=140,tilt=-82,turn=70,x=26,y=8,spin=1,z=-30,puls=1.5,**an),D(a=200,tilt=-44,turn=14,x=14,y=0,lid=.1,cable=5,z=-8)]
    hit=[D(a=-26,x=-9,y=4,tilt=12,turn=-12,lid=0,look=(-2,2.6),cable=-9,out=2)]
    sg=[D(a=30,tilt=-18,lid=.55,look=(-2.6,-2),brow=10,cable=1,puls=.4),D(a=36,tilt=7,lid=.62,look=(2.4,-2.6),brow=-6,cable=-2,puls=.4,x=2)]
    de=[D(a=60,tilt=-52,turn=-18,z=-10,lid=0,look=(0,3),out=1),D(a=100,tilt=-74,turn=24,z=-22,lid=.5,look=(2,-1),puls=.4),D(a=110,tilt=-88,turn=10,z=-30,lid=1.,puls=0,lamps=2)]
    return [('Idle','balances, watches',idle,'14 11 14 11'),('Move','rolls',mv,'5 5 5 5'),('Warning 1','spins on the spot',w1,'8 9 13'),('Attack 1','rolls right through the line',a1,'4 14 6 9'),('Warning 2','leans over',w2,'8 10 14'),('Attack 2','drops flat and whirls round like a coin',a2,'4 8 8 10'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','wobbles, dizzy',sg,'14 14'),('Defeated','rings down like a dropped coin, eye shut',de,'8 10 hold')]
if __name__=='__main__': run('runaway-wheel','Runaway Wheel','Old-machine foe',rows,C,move=-2.0,fx=470,
    fight='It attacks by going past you. Its spin on the spot (Warning 1) is the time to Line Break; it then overshoots and has to turn round, with its back open. Flat on the ground (Attack 2) it is too low for high swings, so jump or guard. Hit it while it leans and it falls the wrong way.',
    effects='- dirt thrown up behind while it spins on the spot (Warning 1)\n- sparks at the rim in Attack 1 and Attack 2\n- a round low sweep of dust in Attack 2, drawings 2 and 3\n- lamp light from the hub')
