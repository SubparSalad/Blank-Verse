"""things that break: clay pot, tall jar, crate, barrel; and a basket that spills. brass=1 marks one with something inside"""
from okit import *
def fly(rnd_,n,p0,out,up,g=70,floor=1.0):
    """n pieces: where each one is at time t (0..1), falling and coming to rest"""
    R=np.random.default_rng(rnd_); P=[]
    for i in range(n):
        q=np.array(p0(i,R),float); a=math.atan2(q[2],q[0]) if abs(q[0])+abs(q[2])>1 else R.uniform(0,2*pi)
        v=np.array([math.cos(a)*out*R.uniform(.5,1.25),up*R.uniform(.2,1.2),math.sin(a)*out*R.uniform(.35,.8)]); w=R.uniform(-4,4,3)
        P.append((q,v,w,g,floor))
    return P
def at_(pc,t):
    q,v,w,g,fl=pc; tl=(v[1]+math.sqrt(v[1]**2+4*g*max(q[1]-fl,0)))/(2*g); u=min(t,tl)
    pos=q+v*u+np.array([0,-g*u*u,0])
    landed=t>=tl
    R=ry(w[1]*u*50)@(rx(-90) if landed else rx(w[0]*u*60)@rz(w[2]*u*60))
    return pos,R,landed
def crack(S,pts): S.path(pts,.55,VOID)
POTM=CLAY; POTD=CLAYD
def pot(t=0,jolt=0,brass=0):
    S=Obj()
    prof=[(0,0),(6.5,0),(10.5,4),(11.8,9),(10.6,15),(6.4,19),(6.6,21),(8.2,22.4),(8,24),(0,23.6)]
    if t<.12:
        with S.at((0,0,0),rz(jolt*7)):
            S.turn((0,0,0),prof,POTM); S.turn((0,23.4,0),[(0,0),(5.8,0),(5.8,.8),(0,.8)],VOID); S.hoop((0,6,0),11,.6,POTD,R=rx(90))
            if brass: S.hoop((0,13.5,0),11.3,1.3,BRASS,R=rx(90)); S.ball((0,13.5,12.2),2.2,BRASS)
            if t>0: crack(S,[(-2,21,7.6),(1.5,16,11),(-3,11,12),(0,6,11.6)]); crack(S,[(1.5,16,11),(7,13,9.6)])
        return S
    S.turn((0,0,0),[(0,0),(6.5,0),(10.5,4),(10.8,5.4),(9,5),(0,2.4)],POTM)
    sh=[(-5,-3),(1,-4.6),(5.4,-1),(2.6,4.6),(-4,2.8)]
    for i,pc in enumerate(fly(11,11,lambda i,R:(9*math.cos(i*2.4),7+i*1.5,9*math.sin(i*2.4)),34,34)):
        p,R,l=at_(pc,t); k=.75+(i%4)*.16
        S.cut(tuple(p),[(x*k,y*k) for x,y in sh],.9,POTM if i%3 else POTD,R=R)
    if brass:
        p,R,l=at_(fly(5,1,lambda i,R:(0,14,10),14,24)[0],t); S.hoop(tuple(p),7,1.1,BRASS,R=R)
    return S
def jar(t=0,jolt=0,brass=0):
    S=Obj(); G=Mat('10262a 1c4444 2f6a62 52958a 8fc7b4',gloss=.45,bias=.03)
    prof=[(0,0),(7,0),(8,2),(7.4,4),(11,12),(12.6,21),(11,30),(6,35),(5,39),(7,41.4),(7,43),(0,43)]
    if t<.12:
        with S.at((0,0,0),rz(jolt*6)):
            S.turn((0,0,0),prof,G); S.turn((0,42.6,0),[(0,0),(5.6,0),(5.2,2),(2,3),(2.4,5),(0,5.4)],CLAY)
            S.hoop((0,22,0),12.7,.8,CREAM,R=rx(90))
            if brass: S.hoop((0,31,0),10.8,1.2,BRASS,R=rx(90)); S.ball((0,31,11.6),2.3,BRASS); S.hoop((0,39,0),5.6,1,BRASS,R=rx(90))
            if t>0: crack(S,[(-1,36,6),(3,29,11),(-2,23,13),(2,14,12)]); crack(S,[(-2,23,13),(-9,19,9.6)])
        return S
    S.turn((0,0,0),[(0,0),(7,0),(8,2),(7.4,4),(9.4,9),(8,8.6),(0,3)],G)
    sh=[(-6,-4),(2,-5.4),(6,0),(2,6),(-4.4,3.4)]
    for i,pc in enumerate(fly(23,13,lambda i,R:(10*math.cos(i*2.4),10+i*2.4,10*math.sin(i*2.4)),42,36)):
        p,R,l=at_(pc,t); k=.7+(i%5)*.14
        S.cut(tuple(p),[(x*k,y*k) for x,y in sh],.9,G,R=R)
    p,R,l=at_(fly(2,1,lambda i,R:(3,44,4),26,30)[0],t); S.turn(tuple(p),[(0,0),(5.6,0),(5.2,2),(0,2.6)],CLAY,R=I if l else R)
    return S
def crate(t=0,jolt=0,brass=0):
    S=Obj(); h=14; F=tone(PINE,pat=planks(7,1,seam=.28))
    if t<.12:
        with S.at((jolt*.8,h,0),rz(jolt*4)):
            S.bx((0,0,0),(h-1.2,h-1.2,h-1.2),F,.5)
            for x in(-1,1):
                for z in(-1,1): S.bx((x*(h-1.4),0,z*(h-1.4)),(1.8,h,1.8),OAK,.4)
                for y in(-1,1): S.bx((0,y*(h-1.4),x*(h-1.4)),(h,1.8,1.8),OAK,.4); S.bx((x*(h-1.4),y*(h-1.4),0),(1.8,1.8,h),OAK,.4)
            S.rod((-h+3,-h+3,h-.4),(h-3,h-3,h-.4),1.6,OAK)
            if brass:
                for x in(-1,1):
                    for y in(-1,1): S.bx((x*(h-2.6),y*(h-2.6),h+.5),(3,3,.7),BRASS,.6)
                S.ball((0,0,h+1),3,BRASS)
            if t>0: crack(S,[(-4,h-1,h+.8),(1,4,h+.8),(-5,-2,h+.8),(-1,-h+3,h+.8)])
        return S
    S.bx((0,1.4,0),(h-1,1.4,h-1),F,.4); S.bx((-h+1.6,6,-h+1.6),(1.8,6,1.8),OAK,.4,R=rz(9))
    for i,pc in enumerate(fly(31,11,lambda i,R:((i%4-1.5)*8,5+(i%3)*9,10*math.sin(i*2.1)),38,34)):
        p,R,l=at_(pc,t); L=(12,8,13,6)[i%4]
        S.bx(tuple(p),(L,2.6 if i%3 else 1.7,.9),F if i%3 else OAK,.3,R=R)
    if brass:
        for i,pc in enumerate(fly(8,4,lambda i,R:((i%2*2-1)*11,6+i*5,13),20,26)): p,R,l=at_(pc,t); S.bx(tuple(p),(2.8,2.8,.6),BRASS,.5,R=R)
    return S
def barrel(t=0,jolt=0,brass=0):
    S=Obj(); W_=tone(OAK,d=.02,pat=staves(14))
    prof=[(0,0),(11,0),(13.4,8),(14.4,18),(13.4,28),(11,36),(0,35)]
    if t<.12:
        with S.at((jolt*.8,0,0),rz(jolt*5)):
            S.turn((0,0,0),prof,W_); S.turn((0,35,0),[(0,0),(9.6,0),(9.6,.8),(0,.8)],tone(PINE,pat=planks(5,0)))
            for y,r in((4,12.4),(12,14.1),(25,14.1),(32,12.4)): S.hoop((0,y,0),r,1,IRON,R=rx(90))
            if brass: S.hoop((0,18.5,0),14.6,1.6,BRASS,R=rx(90)); S.rod((0,10,13),(0,10,18),1.3,BRASSD); S.ball((0,10,18.6),2.3,BRASS)
            if t>0: crack(S,[(-2,33,11.8),(2,26,14.6),(-3,19,15),(1,11,14.4)])
        return S
    S.turn((0,0,0),[(0,0),(11,0),(12.6,5),(11,4.6),(0,2)],W_); S.hoop((0,3,0),12.2,1,IRON,R=rx(90))
    for i,pc in enumerate(fly(47,12,lambda i,R:(13*math.cos(i*.52),18,13*math.sin(i*.52)),34,30)):
        p,R,l=at_(pc,t); S.bx(tuple(p),(2.8,13 if not l else 12,1),W_,.6,R=R@rz(0))
    for k,(y,dx) in enumerate(((25,-20),(12,22))):
        u=min(t,.6)/.6; S.hoop((dx*u,y*(1-u)**2+1.2,6+k*4*u),13.6,1,IRON,R=rx(90*u+0)@rz(0))
    if brass: p,R,l=at_(fly(3,1,lambda i,R:(0,12,16),18,24)[0],t); S.ball(tuple(p),2.6,BRASS); S.rod(tuple(p),tuple(p+np.array([5,0,0])),1.3,BRASSD)
    return S
APPLE=Mat('4a0f14 8a1d1c c23a26 e8692f ffb45c',gloss=.4,bias=.08)
def basket(t=0,jolt=0,full=1,brass=0):
    """t: 0 upright .. 1 tipped over with the apples rolled out"""
    S=Obj(); W_=tone(ROPE,d=-.04,pat=both(staves(16,.35),)) if False else tone(ROPE,d=-.04,pat=staves(18,.4))
    tip=min(t/.45,1)*86
    with S.at((-t*4+jolt*.6,0,0)):
        with S.at((9,0,0),rz(-tip-jolt*5)):
            S.turn((-9,0,0),[(0,0),(8,0),(10.6,6),(12,13),(10.8,13),(9.4,6),(7,2),(0,2)],W_)
            for y,r in((3,9.6),(8,11.3),(13,12.3)): S.hoop((-9,y,0),r,1.0 if y<13 else 1.5,ROPE,R=rx(90))
            S.path([(-9+12*math.cos(a),13+12*math.sin(a),0) for a in np.linspace(0,pi,12)],1.2,BRASS if brass else ROPE)
    pos=[(-5,14,2),(4,14,4),(0,14.6,-4),(-1,17.6,1),(5,13.6,-3),(-6,13.2,-4)]
    end=[(22,4,9),(33,4,0),(16,4,-7),(40,4,11),(27,4,-9),(12,4,8)]
    if full:
        for i,(a,b) in enumerate(zip(pos,end)):
            u=max(0,min((t-.15-i*.03)/.7,1)); a=np.array(a,float); b=np.array(b,float); p=a+(b-a)*u; p[1]=a[1]+(b[1]-a[1])*u**2+(6*math.sin(pi*min(u*2.2,1)) if u<.45 else 2.5*abs(math.sin(u*9))*(1-u))
            S.ball(tuple(p),4,APPLE); S.rod((p[0],p[1]+3.6,p[2]),(p[0]+1.2*math.cos(u*9),p[1]+5.6,p[2]),.5,OAK)
    return S
