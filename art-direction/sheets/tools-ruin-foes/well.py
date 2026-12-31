"""Well-Wisher: an old wishing well that has had every coin and granted nothing. It got up. It swings its bucket, and it wants its wish."""
from ruin import *
SHIN=Mat('2a100e 4c1e18 782e22 a84830 d07048 ec9c6c',bias=.03); WATER=Mat('06202c 0c3c50 186878 2c9ca0 6cd8c8 d0fff0',gloss=.6,bias=.2,glow=1); COIN=Mat('5a3808 96660c cc9a14 f4cc3c fff6a8',gloss=.6,bias=.2)
def shingle(l,q,n):
    u=q[:,2]+np.where(np.floor(q[:,1]/4.2)%2>0,2.6,0); r=l+(noise(q,.5,2)-.5)*.12; edge=(np.abs((q[:,1]%4.2)-.3)<.55)|(np.abs((u%5.2)-.3)<.4); r=np.where(edge,r-.28,r); return r,[((n[:,1]*.5+fbm(q,.18,11))>.93,MOSS)]
def well(p):
    """legs: feet as (forward, lift); arm: where the bucket is; eye; tip of the roof; spill: water over the lip"""
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,H=16,FN=(0,0),FF=(0,0),HN=(0,0),HF=(0,0),eye='open',mouth=4,bk=(34,26,16),bt=0,roof=0,rl=0,lift=0,tongue=0,arm=1,posts=1,fall=0,spill=0,rope=1); q.update(p); n=N()
    B=n.at((q['x'],q['H']+q['y'],0),ry(-q['yaw'])@rz(q['lean'])@rx(q['roll'])); R=19
    # four stumpy stone legs
    for k,sx,sz in(('FN',1,1),('FF',1,-1),('HN',-1,1),('HF',-1,-1)):
        hip=B.P((sx*12,0,sz*12)); fx,fy=q[k]; ft=A(q['x'],0,0)+ry(-q['yaw'])@A(sx*17+fx,fy+4.5,sz*16); kn=(hip+ft)/2+A(sx*3,2,sz*3)
        g=n.grp(); n.cone(hip,kn,6.2,5.0,STONE2,1.5,g); n.cone(kn,ft,5.4,5.0,STONE2,1.5,g); n.ell(ft+A(2.6,-.6,0),(8.0,4.6,6.4),STONE,1)
    # the ring wall, stone by stone
    B.cone((0,6,0),(0,19,0),R-4,R-4,STONE2.w(None,bias=-.12),.5)
    for row,(y,h) in enumerate(((4,4.2),(12.6,4.2),(21,4.0))):
        m=11
        for i in range(m):
            a=(i+.5*(row%2))*2*math.pi/m
            if row==2 and i==3 and q['fall']>0: continue
            f=B.at((math.cos(a)*(R-2),y,math.sin(a)*(R-2)),ry(-math.degrees(a))); f.box((0,0,0),(3.8,h,R*math.pi/m-.1),1.7,block(STONE,(3.8,h,R*math.pi/m-.1),seed=row*13+i,moss=.55 if row==0 else .2))
    B.ring((0,26.2,0),(0,1,0),R-2,2.8,STONE.w(lambda l,qq,nn:l+(noise(qq,.35,6)-.5)*.3))
    B.ell((0,24.4,0),(R-4,1.6,R-4),DARK.w(None,bias=-.1))
    # its face: two lights in the gap between stones, a mouth cut in the wall
    F=B.at((0,0,0),ry(28))
    Fz=lambda x,y,out=0: (x,y,R+1.2+out-(x*x)/(2*R))
    for s in(1,-1):
        c=Fz(7.4*s,19)
        F.ell(c,(5.8,5.0,2.0),VOID)
        if q['eye']=='shut': F.box(Fz(7.4*s,19,2.0),(3.4,.6,.4),.3,STONE)
        else:
            F.ell(Fz(7.4*s,18.7,1.6),(3.3 if q['eye']!='wide' else 4.0,3.5 if q['eye']!='wide' else 4.3,1.0),WATER); F.ell(Fz(7.4*s+.7,18.5,2.6),(1.0,1.4,.6),VOID)
        br=F.at(Fz(7.4*s,24.4,1.2),rz((18 if q['eye']=='angry' else -6)*s)); br.box((0,0,0),(5.8,1.5,1.6),.9,MOSS)
    mo=q['mouth']; F.ell(Fz(0,9.4-mo*.15,0.6),(8.6,1.6+mo*.45,2.2),VOID)
    if mo>5: [F.box(Fz(x,10.4+mo*.28,2.0),(1.3,1.6,.6),.4,STONE) for x in(-5,0,5)]; [F.box(Fz(x,8.4-mo*.42,2.0),(1.3,1.6,.6),.4,STONE) for x in(-3,3)]
    if q['tongue']: t=q['tongue']; F.curve([Fz(0,9,0),Fz(.5,7,4),Fz(1,2-t*.2,5+t*.4),Fz(0,0-t*.4,7+t*.8)],3.4,1.6,WATER,9,1)
    # water and coins at the lip
    if q['spill']:
        sp=q['spill']; B.ell((0,26.6+sp*.2,0),(R-5,1.4+sp*.16,R-5),WATER)
        for i in range(int(sp)): a=i*2.2+1; B.curve([(math.cos(a)*(R-4),28,math.sin(a)*(R-4)),(math.cos(a)*(R+1),29,math.sin(a)*(R+1)),(math.cos(a)*(R+3+i%3),18-i*1.7,math.sin(a)*(R+3+i%3))],2.0,.5,WATER,8,.8)
    rg=np.random.default_rng(3)
    for i in range(5): a=rg.uniform(0,6.3); B.at((math.cos(a)*(R-2),29.3,math.sin(a)*(R-2)),rx(rg.uniform(-10,10))).disc((0,0,0),(0,1,0),2.3,.5,COIN,.3)
    # posts, beam, winch and the little roof
    U=B.at((0,27,0),rz(q['rl']))
    if q['posts']:
        for s in(1,-1): U.box((0,15,s*(R-2.5)),(2.2,17,2.2),.7,WOOD.w(lambda l,qq,nn:l+(noise(qq*np.array((2,.3,2)),.7,4)-.5)*.3))
        U.cone((0,22,-(R-2.5)),(0,22,R-2.5),2.4,2.4,WOOD,.3); U.cone((0,22,-6),(0,22,6),3.6,3.6,ROPE.w(lambda l,qq,nn:l+np.where((qq[:,2]%2.0)<.9,.16,-.14)),.3)
        U.chain([(0,22,R-2.5),(0,22,R+2.5),(0,17,R+3)],[1.0,1.0,1.0],IRON,.2)
    T=B.at((0,59+q['roof'],0),rz(q['rl']*1.6)); W,L=17,R+4
    for s in(1,-1):
        S=T.at((s*W*.5,0,0),rz(-s*37)); S.box((0,0,0),(W*.64,1.5,L),.7,SHIN.w(shingle))
    T.cone((0,6.6,-L-1),(0,6.6,L+1),1.6,1.6,WOOD,.3)
    for s in(1,-1): T.tri((-W+2,-5,s*(L-3)),(W-2,-5,s*(L-3)),(0,5,s*(L-3)),.8,WOOD.w(lambda l,qq,nn:l+np.where(np.abs((qq[:,0]%4.6)-2.3)<.45,-.22,0)),.3)
    # the bucket on its rope
    if q['rope']:
        bx_,by,bz=q['bk']; b=B.P((bx_,by,bz)); top=B.P((0,49,6)); mid=(b+top)/2+A(0,6 if q['arm']==2 else -2,2)
        n.curve([top,B.P((6,50,10)) if q['arm']!=2 else mid,mid,b+A(0,10,0)],1.0,1.0,ROPE,10,.2)
        K=n.at(b,rz(q['bt'])); g=K.grp(); K.cone((0,-4.5,0),(0,4.5,0),4.6,5.8,WOOD.w(lambda l,qq,nn:l+np.where(np.abs(((np.arctan2(qq[:,2],qq[:,0])*5/math.pi)%1)-.5)<.1,-.25,0)),0,g)
        K.ring((0,3.6,0),(0,1,0),6.2,1.0,IRON); K.ring((0,-4.2,0),(0,1,0),4.9,1.0,IRON); K.disc((0,9.0,0),(0,1,0),4.6,.4,DARK) if False else None; K.ell((0,8.6,0),(4.8,1.2,4.8),WATER)
        K.curve([(-6,4,0),(-4,10,0),(0,11.6,0),(4,10,0),(6,4,0)],.9,.9,IRON,8,.2)
    return n
C=dict(yaw=32,pitch=12,size=(236,176),foot=(100,30),zoom=1.0)
def rows():
    D=drawer(well,C)
    idle=[D(),D(y=1,bk=(33,25,16),bt=5,mouth=5,roof=.8),D(y=1.6,bk=(32,24,16),bt=9,mouth=6,roof=1.4),D(y=.6,bk=(33,25,16),bt=4,mouth=5)]
    mv=[D(FN=(9,5),HF=(7,4),roll=-4,y=1,bk=(30,28,18),bt=-12),D(FN=(4,0),HF=(3,0),FF=(-2,0),HN=(-2,0),bk=(33,24,18),bt=4),D(FF=(9,5),HN=(7,4),roll=4,y=1,bk=(35,28,18),bt=14),D(FN=(-2,0),FF=(4,0),HN=(3,0),HF=(-2,0),bk=(33,24,18),bt=-2)]
    w1=[D(eye='angry',bk=(14,52,26),bt=40,arm=2,lean=4,mouth=8),D(eye='angry',bk=(-24,62,26),bt=110,arm=2,lean=11,x=-4,mouth=9,rl=3),D(eye='angry',bk=(-38,44,26),bt=150,arm=2,lean=14,x=-6,mouth=10,rl=4,FN=(3,6))]
    a1=[D(eye='angry',bk=(8,70,24),bt=250,arm=2,lean=-2,mouth=10),D(eye='angry',bk=(62,18,22),bt=290,arm=2,lean=-15,x=8,mouth=12,HN=(0,9),HF=(0,9),rl=-6),D(eye='angry',bk=(58,4,22),bt=320,arm=2,lean=-11,x=8,mouth=9,HN=(0,3),HF=(0,3),rl=-3),D(bk=(40,24,18),bt=350,lean=-3,x=3)]
    w2=[D(eye='angry',y=-5,mouth=3,spill=1,FN=(5,0),FF=(5,0),HN=(-5,0),HF=(-5,0),bk=(34,14,18)),D(eye='angry',y=-9,mouth=2,spill=4,FN=(8,0),FF=(8,0),HN=(-8,0),HF=(-8,0),roof=6,bk=(36,8,18),lean=4),D(eye='wide',y=-11,mouth=2,spill=7,FN=(9,0),FF=(9,0),HN=(-9,0),HF=(-9,0),roof=12,bk=(37,6,18),lean=6,rl=3)]
    a2=[D(eye='wide',y=7,mouth=15,spill=9,roof=22,tongue=4,FN=(0,3),FF=(0,3),bk=(36,34,22),bt=40),D(eye='angry',y=2,lean=-13,mouth=16,spill=8,tongue=14,roof=14,x=5,bk=(32,38,26),bt=60),D(eye='angry',lean=-12,mouth=14,spill=5,tongue=11,roof=5,x=5,bk=(34,26,22),bt=24),D(mouth=5,spill=2,y=-2,bk=(34,22,18))]
    hit=[D(x=-7,lean=16,eye='wide',mouth=12,roof=15,rl=9,bk=(44,50,20),bt=-60,arm=2,FN=(4,11),FF=(4,9),spill=3)]
    sg=[D(eye='shut',y=-7,roll=7,mouth=9,rl=8,bk=(36,0,18),bt=70,tongue=3,FN=(6,0),HN=(-6,0),FF=(5,0),HF=(-5,0)),D(eye='shut',y=-8,roll=-7,mouth=9,rl=-7,bk=(38,0,18),bt=82,tongue=5,FN=(6,0),HN=(-6,0),FF=(5,0),HF=(-5,0))]
    de=[D(eye='wide',y=-9,mouth=12,spill=6,roof=10,rl=16,bk=(40,0,20),bt=96,FN=(12,0),FF=(10,0),HN=(-12,0),HF=(-10,0)),D(eye='shut',y=-15,mouth=8,spill=4,roof=-6,rl=26,fall=1,bk=(42,0,22),bt=95,FN=(16,0),FF=(14,0),HN=(-16,0),HF=(-14,0),lean=-4),D(eye='shut',y=-16,mouth=3,roof=-24,rl=10,fall=1,posts=0,bk=(42,0,22),bt=90,FN=(17,0),FF=(15,0),HN=(-17,0),HF=(-15,0))]
    return [('Idle','the bucket swings, the water mutters',idle,'16 12 16 12'),('Move','four stone feet',mv,'8 8 8 8'),('Warning 1','whirls its bucket back',w1,'9 9 15'),('Attack 1','brings the bucket over',a1,'4 15 8 9'),('Warning 2','squats as the water rises',w2,'8 10 15'),('Attack 2','a gush from the mouth',a2,'5 12 9 9'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','the roof slips',sg,'16 16'),('Defeated','settles back into a well',de,'9 11 hold')]
if __name__=='__main__': run('well-wisher','Well-Wisher','Ruin foe',rows,C,move=-1.4,fx=495,
    fight='Slow and very solid; hitting the stone does little. The bucket is heavy but its path is plain: it lands at the far end of its rope, so stepping in close is safe from it. When it squats (Warning 2) the gush is coming: get out from in front. Throw a coin in (an item) and it stops to make a wish of its own, one free turn.',
    effects='- water splash where the bucket lands (Attack 1, drawing 2)\n- the gush from the mouth (Attack 2, drawings 2 and 3)\n- spraying coins and drips when hit')
