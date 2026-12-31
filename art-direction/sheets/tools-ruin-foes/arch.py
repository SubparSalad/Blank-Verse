"""Stray Arch: a piece of an old bridge that got tired of waiting for the road. The opening is its mouth, the iron gate its teeth."""
from ruin import *
EYEL=Mat('f08018 ffae32 ffd870',bias=.45,gain=.5,glow=1)
def arch(p):
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,sR=0,sL=0,gate=.22,eye='open',wind=0,heap=0); q.update(p); n=N(); h=q['heap']
    if h: return heap(n,q)
    R=ry(-q['yaw'])@rz(-q['lean'])@rx(q['roll']); Z=25.; PL=47.
    # the pillars are stiff: they swing at the top like a pair of compasses, and the lowest corner stands on the ground
    def base(sd,sw): L=R@A(0,-1,Z*sd); M=R@rz(sw); return min((L+M@A(x,-PL,z*8.4))[1] for x in(-8.6,8.6) for z in(1,-1)),L,M
    lo,_,_=min((base(1,q['sR']),base(-1,q['sL'])),key=lambda t:t[0]); T=n.at((q['x'],-lo+q['y'],0),R)
    for sd,sw in((1,q['sR']),(-1,q['sL'])):
        L=T.at((0,-1,Z*sd),rz(sw)); hs=[6.4,6.8,6.2,6.6]; y=-2.4
        for i,hh in enumerate(hs): bx(L,(0,y-hh*.78,0),(6.0+.25*(i%2),hh*.78,6.4+.3*((i+1)%2)),seed=3+i*3+sd,moss=(.1,0,.2,.5)[i],R=ry((1.5,-2,2,-1)[i]*sd)); y-=hh*1.56
        bx(L,(0,-PL+3.6,0),(8.6,3.6,8.4),seed=15+sd,moss=.8); bx(L,(0,-PL+8.2,0),(7.4,1.4,7.4),seed=18+sd,moss=.4)
        bx(T,(0,-1.4,Z*sd),(7.6,1.9,8.6),seed=21,moss=.3)
    N_=9; ri=17.6
    for i in range(N_):
        if i==4: continue
        a=math.radians(180*(i+.5)/N_); r=ri+6.4; Q=rx(-(90-math.degrees(a)))
        bx(T,(0,.4+r*math.sin(a),-r*math.cos(a)),(6.8,6.4,4.1),R=Q,seed=30+i,moss=.25 if i in(2,6) else 0)
    # walling over the haunches, and the broken roadway on top
    for z in(27.4,-27.4): bx(T,(0,15,z),(5.4,5.0,5.6),seed=40+int(z),moss=.1); bx(T,(0,24.6,z*.93),(5.4,4.6,7.4),seed=44+int(z),moss=.1)
    for i,(z,w,hh) in enumerate(((-28,7.0,2.7),(-14,7.0,2.7),(.2,7.2,2.7),(14.4,7.0,2.7),(27.4,6.0,2.5),(36.4,2.8,2.1))): bx(T,(-.6*(i==5),32.0-(i==5)*1.8,z),(9.0-(i==5)*2.4,hh,w),seed=50+i,moss=.62,R=rx((0,0,1,-1,-2,-13)[i]))
    for z,hh in((-30,4.4),(-19,2.8)): bx(T,(-5.6,34.4+hh,z),(2.6,hh,4.6),seed=60+int(z),moss=.5)
    # keystone with the face
    K=T.at((2.6,25.2,0),rz(-4)); kh=(8.0,9.6,7.4); bx(K,(0,0,0),kh,seed=70,chip=.2,ramp=STONE2)
    for z in(1,-1):
        K.box((8.6,1.6,4.6*z),(1.6,3.7,3.7),.6,VOID)
        br=K.at((9.6,6.0,4.6*z),rx({'open':8,'angry':-20,'wide':16,'shut':0}[q['eye']]*z)); br.box((0,0,0),(3.0,1.5,4.4),.6,STONE)
        if q['eye']!='shut':
            K.disc((10.3,1.0,4.6*z),(1,0,.0),{'open':1.9,'angry':1.7,'wide':2.6}[q['eye']],.6,EYEL); K.glow((14,1.4,4.3*z),12,.6,AMBC)
        else: K.box((10.0,1.2,4.3*z),(.6,.7,2.6),.3,STONE)
    K.cone((9.2,3.6,0),(11.6,-3.4,0),1.7,2.5,STONE2,.8); [K.ell((9.6,-6.6,3.4*z),(2.0,1.7,3.9),STONE,1.0,R=rx(-16*z)) for z in(1,-1)]
    # the gate hangs in the opening
    g=q['gate']; ln=52; y1=9-g*54; G=T.at((0,0,0))
    BZ=(-13.2,-4.4,4.4,13.2)
    for z in BZ:
        yt=min(math.sqrt(max(19.5**2-z*z,0)),y1+ln); G.cone((0,y1+4,z),(0,yt,z),1.15,1.15,IRON); G.cone((0,y1+4.2,z),(0,y1-1.6,z),1.9,.3,STEEL)
    for k in range(5):
        y=y1+7+k*12
        if y<9: G.cone((.6,y,-15.6),(.6,y,15.6),1.0,1.0,IRON); [G.ell((1.8,y,z),1.3,RUST) for z in BZ]
    # a sapling and ivy
    w=q['wind']; b=T.at((-2,34,14)); P=[(0,0,0),(-1,8,1),(1.5-w*.3,15,0),(-1-w,23,-1)]; b.curve(P,1.7,.7,WOOD,8); rg=np.random.default_rng(4)
    for i,(o,s) in enumerate((((-1-w,24,-1),5.0),((4-w,20,2),4.2),((-6-w,19,1),4.4),((1-w,28,0),3.8),((-3-w,22,5),3.8))): b.ell(o,(s,s*.78,s),LEAFM,1.2)
    b.curve([(.6,12,.4),(4-w*.6,16,2)],.8,.5,WOOD,3)
    sprig(T,[(8,31,-27),(9.5,22,-29-w*.2),(8.4,11,-26),(9.0-w*.3,-4,-28)],IVY,1,3.0,seed=2); sprig(T,[(8,31,24),(9.6,24,27),(8.4,15,26),(9.0-w*.3,9,28)],IVY,1,2.8,seed=5)
    return n
LEAFM=Mat('1a2410 324218 566a24 7e9434 aabc50 d2da7c',pat=lambda l,q,n:l+(noise(q,.8,2)-.5)*.42)
def heap(n,q):
    """come apart: every stone lies where it fell, the keystone on top"""
    h=q['heap']; rg=np.random.default_rng(11)
    L=[((-12,3.6,19),(9.4,3.8,9.2),(0,10,0)),((-10,3.6,-19),(9.4,3.8,9.2),(0,-14,0)),((12,5.8,24),(6.2,6.4,6.6),(12,30,0)),((14,5.8,-20),(6.2,6.2,6.6),(0,20,8)),((-2,6,30),(6,6.2,6.3),(0,-20,14)),((-24,5.6,2),(6.2,6.2,6.6),(4,40,0)),((2,5.6,-31),(6.3,5.6,6.6),(0,24,-10)),((16,4.8,3),(6.6,4.9,7.2),(0,14,0)),((-4,14.6,17),(6.6,4.9,7.2),(-16,30,10)),((-4,15.4,-16),(6.6,4.9,7.2),(14,-24,-8)),((3,14.6,4),(7.2,5.2,6.6),(6,60,0)),((-16,14,0),(9,2.9,7.2),(24,10,14)),((-18,20,-10),(9,2.9,6.6),(30,-24,8)),((24,2.9,-8),(9,2.9,6.6),(0,34,0)),((25,2.6,18),(5,2.6,3.6),(0,60,6))]
    for i,(c,hh,r) in enumerate(L): bx(n,c,hh,R=ry(r[1])@rz(r[0])@rx(r[2]),seed=80+i,moss=.5 if i in(0,1,11,12,13) else .15)
    for z in(-6,0,6): G=n.at((20,2+0,z*1.2+26),ry(24)@rz(4)); G.cone((-16,0,0),(18,0,0),1.1,1.1,IRON); G.cone((18,0,0),(22,0,0),1.9,.3,STEEL)
    K=n.at((4,28-h*1.2,-2),ry(-6)@rz(-8+h*3)@rx(9)); bx(K,(0,0,0),(8.2,11.4,8.6),seed=70,chip=.2,ramp=STONE2)
    for z in(1,-1):
        K.box((8.8,2.0,4.3*z),(1.6,3.4,3.2),.6,VOID); K.at((9.0,5.6,4.4*z),rx((16 if h<2 else -4)*z)).box((0,0,0),(2.8,1.5,4.0),.6,STONE2)
        if h<2: K.disc((10.3,1.4,4.3*z),(1,0,0),2.9,.6,GLOWE); K.glow((14,1.4,4.3*z),12,.6,AMBC)
        else: K.box((10.0,1.0,4.3*z),(.6,.7,2.6),.3,STONE)
    K.cone((9.2,3.6,0),(11.6,-3.4,0),1.7,2.5,STONE2,.8); [K.ell((9.6,-6.6,3.4*z),(2.0,1.7,3.9),STONE,1.0,R=rx(-16*z)) for z in(1,-1)]
    b=K.at((-2,11,2),rz(10)); b.curve([(0,0,0),(-1,7,1),(1.5,13,0)],1.5,.7,WOOD,6); [b.ell(o,(s,s*.78,s),LEAFM,1.2) for o,s in(((1,15,0),4.6),((5,12,2),3.6),((-4,12,1),4.0))]
    return n
C=dict(yaw=54,pitch=10,size=(208,176),foot=(92,24),zoom=1.0)
def rows():
    D=drawer(arch,C)
    idle=[D(),D(wind=1,gate=.25,roll=.8),D(wind=2.4,gate=.28,roll=1.4),D(wind=1,gate=.25,roll=.8)]
    mv=[D(roll=8,sR=-4,sL=10,lean=2,wind=2),D(roll=5,sR=-9,sL=19,lean=5,wind=3,yaw=-6),D(roll=-2,sR=-6,sL=13,lean=5,wind=1,yaw=-7),D(roll=-8,sR=10,sL=-4,lean=2,wind=2),D(roll=-5,sR=19,sL=-9,lean=5,wind=3,yaw=6),D(roll=2,sR=13,sL=-6,lean=5,wind=1,yaw=7)]
    w1=[D(lean=-5,gate=.1,eye='angry',sR=0,sL=5),D(lean=-15,x=-5,gate=0,eye='wide',sR=0,sL=16,wind=-3),D(lean=-18,x=-7,gate=-.03,eye='wide',sR=0,sL=20,wind=-4)]
    a1=[D(lean=8,x=6,gate=.35,eye='angry',sR=-6,sL=22,wind=4),D(lean=19,x=13,gate=.94,eye='angry',sR=-6,sL=41,wind=7),D(lean=18,x=13,gate=.90,eye='angry',sR=-6,sL=40,wind=3),D(lean=6,x=5,gate=.55,sR=-3,sL=15)]
    w2=[D(roll=-7,x=-2,eye='angry',sR=8,sL=-2),D(roll=-17,x=-4,lean=-9,eye='angry',sR=34,sL=4,wind=-3,yaw=-10),D(roll=-20,x=-5,lean=-12,eye='angry',sR=42,sL=6,wind=-4,yaw=-14)]
    a2=[D(roll=-6,x=4,lean=6,eye='angry',sR=32,sL=0,wind=4,yaw=-2),D(roll=8,x=9,lean=16,eye='angry',sR=38,sL=-8,wind=8,gate=.42,yaw=12),D(roll=6,x=9,lean=14,eye='angry',sR=36,sL=-8,wind=3,gate=.36,yaw=11),D(roll=1,x=3,lean=5,sR=14,sL=-2,yaw=5)]
    gd=[D(gate=.7,eye='angry',lean=2),D(gate=.86,eye='angry',lean=3)]
    hit=[D(lean=-24,roll=-9,x=-8,eye='wide',gate=.5,sR=18,sL=-14,wind=-7)]
    sg=[D(lean=10,roll=9,eye='shut',gate=.62,sR=-6,sL=26,wind=2,x=1),D(lean=12,roll=-7,eye='shut',gate=.68,sR=-7,sL=28,wind=5,x=1)]
    de=[D(lean=22,roll=15,eye='wide',gate=.7,sR=-12,sL=48,wind=4,x=3),D(heap=1),D(heap=2)]
    return [('Idle','the sapling sways',idle,'18 14 18 14'),('Move','heaves one pillar, then the other',mv,'10 8 8 10 8 8'),('Guard','lets its gate down',gd,'6 hold'),('Warning 1','leans back, gate drawn up',w1,'10 12 16'),('Attack 1','bites down with the gate',a1,'4 18 8 10'),('Warning 2','one pillar goes up',w2,'8 10 16'),('Attack 2','stamps',a2,'4 18 8 10'),('Hit','',hit,'28'),('Held in time','',[H(w2[2])],'hold'),('Staggered','joints come loose',sg,'16 16'),('Defeated','comes apart, sapling still up',de,'10 12 hold')]
if __name__=='__main__': run('stray-arch','Stray Arch','Ruin foe',rows,C,move=-.8,fx=470,
    fight='A wall that walks. With the gate down (Guard) blows from the front do nothing, so step round it with Line Break or wait for a warning, when the gate is up and the opening is bare. Slow, long warnings, very heavy hits. Bite reaches one step, stamp shakes the ground.',
    effects='- dust ring under the pillar (Attack 2, drawing 2) and under the gate (Attack 1, drawing 2)\n- a few falling pebbles for Hit and Defeated')
