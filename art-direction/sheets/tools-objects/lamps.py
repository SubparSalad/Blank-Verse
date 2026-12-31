"""lamps and torches, bells, a post box, and things lying on the ground"""
from okit import *
from doors import chain
def fire(S,c,t,k,big=0):
    flame(S,c,t,k)
    if big:
        c=np.array(c,float)
        for i,(dx,dz) in enumerate(((-4,1),(4,-1),(0,3))): flame(S,tuple(c+np.array([dx*k*.8,-.5,dz*k*.8])),(t+i+1)%4,k*.62)
    S.light((c[0],c[1]+4*k,c[2]),'ff9a3c',int(52*k))
def street(lit=1,t=0):
    S=Obj()
    S.turn((0,0,0),[(0,0),(9,0),(9,3),(5,5),(3.6,11),(0,11)],IRON)
    S.rod((0,10,0),(0,124,0),2.7,IRON,2.0)
    for y in(40,100): S.turn((0,y,0),[(0,0),(3.6,0),(3.6,2),(0,2)],BRASSD)
    S.path([(0,116,0),(6,124,0),(13,125,0)],1.2,IRON); S.path([(0,124,0),(0,129,0),(7,132,0),(13,129,0)],1.0,IRON)
    lantern(S,(14,116,0),lit,2.0,m=IRON,t=t)
    S.hoop((0,29,3),3.6,.9,BRASS,R=I)
    return S
def wall(lit=1,sway=0):
    """a lantern on a bracket; it stands on the floor line with its wall plate at head height"""
    S=Obj()
    S.bx((-8,62,0),(1.6,11,6),IRON,.6); rivets(S,[(-8,54,6.4),(-8,70,6.4)])
    S.path([(-7,68,0),(4,70,0),(9,66,0)],1.2,IRON); S.path([(-7,56,0),(2,62,0),(5,69,0)],.9,IRON)
    with S.at((9,65,0),rz(sway)): lantern(S,(0,-10,0),lit,1.7,m=IRON)
    return S
def hanging(lit=1,sway=0):
    S=Obj()
    S.turn((0,96,0),[(0,0),(5,0),(5,2),(0,2)],IRON)
    with S.at((0,96,0),rz(sway)):
        chain(S,(0,0,0),(0,-24,0),r=2.0,w=.7); lantern(S,(0,-36,0),lit,2.3,m=BRASSD)
    return S
def torch(lit=1,t=0,k=1.0):
    S=Obj()
    S.bx((0,44,-3),(4,7,1.2),IRON,.5); rivets(S,[(0,39,-1.6),(0,49,-1.6)])
    S.rod((0,34,1),(0,58,4),2.0,OAK,2.8); S.hoop((0,45,2.5),3.4,1.1,IRON,R=rx(80)); S.turn((0,57,3.8),[(0,0),(4,0),(5,7),(0,7)],IRON,R=rx(7))
    S.ball((0,64,4.6),(4.2,2,4.2),EMBER if lit else DARKIN)
    if lit==1: fire(S,(0,63,4.6),t,2.3)
    if lit==.5: fire(S,(0,63,4.6),t,1.0)
    return S
def brazier(lit=1,t=0):
    S=Obj()
    for a in(30,150,270): x,z=math.cos(math.radians(a))*10,math.sin(math.radians(a))*10; S.rod((x*1.35,0,z*1.35),(x*.6,20,z*.6),1.7,IRON); S.ball((x*1.35,1.2,z*1.35),2.2,IRON)
    S.turn((0,20,0),[(0,0),(8,0),(15,8),(16.4,12),(14.6,12),(13,9),(0,7)],IRON); S.hoop((0,31.4,0),15.8,1.3,BRASSD,R=rx(90))
    R=np.random.default_rng(4)
    for i in range(16):
        a=R.uniform(0,2*pi); r=R.uniform(0,11); S.ball((r*math.cos(a),29.5+R.uniform(0,2),r*math.sin(a)),3.0,EMBER if lit and i%2 else DARKIN)
    if lit==1: fire(S,(0,30,0),t,2.2,1)
    if lit==.5: fire(S,(0,30,0),t,1.0)
    return S
def candle(lit=1,t=0):
    S=Obj()
    S.turn((0,0,0),[(0,0),(8,0),(9,2),(7.4,2.4),(2.6,3),(2.6,5),(5,6.4),(0,6.4)],BRASS); S.hoop((9.6,3,0),3,1,BRASS)
    S.turn((0,6,0),[(0,0),(3.4,0),(3.2,15),(0,15.4)],CREAM); S.ball((2.6,17,1.4),(1,2.6,1),CREAM); S.rod((0,21,0),(0,23.6,0),.45,DARKIN)
    if lit: flame(S,(0,22.6,0),t,.9); S.light((0,27,0),'ffb450',34)
    return S
def string(lit=1,t=0):
    """little lamps on a sagging line between two posts, for festivals and market nights"""
    S=Obj()
    for x in(-62,62): S.rod((x,0,0),(x,80,0),2.2,OAK); S.turn((x,0,0),[(0,0),(5,0),(4,3),(0,3)],STONE); S.ball((x,81,0),2.8,BRASS)
    P=[(x,78-15*(1-(x/62)**2),0) for x in np.linspace(-62,62,15)]; S.path(P,.6,ROPE)
    for i,x in enumerate(np.linspace(-46,46,7)):
        y=78-15*(1-(x/62)**2); dx=(0,1.2,0,-1.2)[(t+i)%4]; col=(RED,TEAL,GOLDC,GREEN,PLUM,GOLDC,RED)[i]
        S.rod((x,y,0),(x+dx*.5,y-4,0),.4,DARKIN); S.turn((x+dx,y-13,0),[(0,0),(3,0),(5,3.4),(4.6,6.6),(2.4,9),(0,9)],LIT if lit else col); S.turn((x+dx,y-4.6,0),[(0,0),(3,0),(2,1.6),(0,1.6)],col); S.turn((x+dx,y-14.4,0),[(0,0),(2,0),(2.6,1.4),(0,1.4)],col)
        if lit: S.light((x+dx,y-9,0),'ffc064',26)
    return S
def desk_bell(press=0,ring=0):
    S=Obj(); S.turn((0,0,0),[(0,0),(10,0),(10,2),(8.6,3),(0,3)],OAK)
    with S.at((ring,0,0)):
        S.turn((0,3,0),[(0,0),(8.4,0),(8,4),(5.4,7.4),(0,8.6)],BRASS); S.rod((0,11,0),(0,16-press*3,0),1.3,IRON); S.ball((0,17.4-press*3,0),(3.6,2,3.6),BRASS)
    return S
def great_bell(swing=0,cracked=0,lamp=1):
    """a bell in an oak frame with a rope to pull"""
    S=Obj()
    for s in(-1,1):
        S.rod((s*27,0,0),(s*20,66,0),3.2,OAK); S.bx((s*27,1.6,0),(6,1.6,8),STONE,.8); S.rod((s*25,20,0),(s*18,40,0),1.6,OAK)
    S.bx((0,68,0),(26,3.6,4.4),tone(OAK,pat=planks(80,0)),.8); S.bx((0,73.4,0),(30,2,6.4),tone(OAK,d=-.05),.8)
    for x in(-18,18): S.bx((x,68,4.8),(1.6,4.2,.6),IRON,.3)
    m=VERD if cracked else BRASS
    with S.at((0,64,0),rz(swing)):
        bell(S,(0,-1,0),3.0,m=m,clap=-swing*1.7,rim=BRASSD)
        if cracked: S.path([(-3,-8,12),(2,-14,12.6),(-1,-18,13.6),(4,-24,14.6),(3,-30,17)],.8,VOID)
    if not cracked:
        x=math.sin(math.radians(swing))*14
        S.path([(8,66,5),(14+x*.3,42,7),(15+x,22-swing*.4,8)],.8,ROPE); S.ball((15+x,20-swing*.4,8),(2.4,4,2.4),RED)
    return S
def post_box(o=0,flag=0,jolt=0,full=0):
    """a post box: brass mouth to drop a letter in, a little flag that stands up when there is post for you"""
    S=Obj(); W_=tone(TEAL,d=.02,pat=planks(6,1,seam=.2))
    S.rod((0,0,0),(0,30,0),3.4,OAK); S.turn((0,0,0),[(0,0),(8,0),(7,3),(0,3)],STONE)
    with S.at((jolt,0,0)):
        S.bx((0,43,0),(15,13,9),W_,1.2)
        for s in(-1,1): S.bx((s*8.6,58,0),(10,1.8,11),OAK,.6,R=rz(-s*21))
        S.bx((0,49,9.4),(9,3,.9),BRASS,.6); S.bx((0,49,10.2),(6.6,.9,.4),VOID,.2)
        with S.at((0,31,9.4),rx(o*100)): S.bx((0,6,0),(11,6,.7),tone(W_,d=.04),.5); S.ball((0,9.6,1.4),1.8,BRASS)
        if o>.3: S.bx((0,37,7.6),(10,5.4,.6),VOID)
        if o>.3 and full: S.bx((0,35,9.4),(7,3.6,.7),PAPER,.3,R=rz(-7)); S.ball((0,35,10.4),1.4,RED)
        with S.at((16,44,2),rz(-90*(1-flag))):
            S.rod((0,0,0),(0,15,0),.9,IRON); S.bx((3.4,13,0),(3.4,2.6,.7),RED,.4)
        S.ball((16,44,2),2,BRASSD)
    return S
# ---- things on the ground: drawn a little bigger than life so they read ----
def glint(S,c,k):
    if k>0:
        S.cut(c,star(4,4.6*k,.9*k),.3,tone(LIT,d=.1),R=I,r=.1)
def purse(g=0):
    S=Obj(); S.ball((0,5,0),(7,5.6,5.6),LEATH); S.turn((0,9,0),[(0,0),(3.4,0),(2,2.4),(4,5),(2.4,5.4),(0,3)],LEATH); S.hoop((0,10.4,0),2.8,.8,BRASS,R=rx(90))
    for x,z in((8,4),(10.4,1),(-8,5)): S.turn((x,0,z),[(0,0),(2.6,0),(2.6,1),(0,1)],BRASS)
    glint(S,(-3,11,7),g); return S
def bottle(g=0,col=0):
    S=Obj(); m=(RED,TEAL,PLUM)[col]; S.turn((0,0,0),[(0,0),(5.6,0),(6.6,3),(5.8,8),(2.4,11),(2.2,14),(0,14)],tone(m,d=.06,gloss=.6)); S.turn((0,13.6,0),[(0,0),(3,0),(3,1.6),(0,1.6)],BRASSD); S.turn((0,15,0),[(0,0),(2,0),(2.4,3),(0,3.2)],OAK); S.hoop((0,5,0),6.6,1,CREAM,R=rx(90))
    glint(S,(-4,9,6.6),g); return S
def herb(g=0):
    S=Obj()
    for i,(dx,h,a) in enumerate(((-6,11,30),(-2,16,10),(3,15,-14),(7,10,-34),(0,9,2))):
        S.rod((0,.6,0),(dx,h,0),.7,GREEN); S.ball((dx,h,0),(3.6,2,1.6),tone(GREEN,d=.08),R=rz(a)); S.ball((dx*.6-1,h*.6,1),(2.8,1.4,1.2),GREEN,R=rz(a+40))
    for x,y in((-2,18),(4,17),(1,12)): S.ball((x,y,1.4),1.7,CREAM); S.ball((x,y,2.8),.8,GOLDC)
    glint(S,(-5,15,4),g); return S
def letter(g=0):
    S=Obj()
    with S.at((0,.9,0),ry(14)):
        S.bx((0,0,0),(10,.8,7),PAPER,.4); S.rod((-10,1,-7),(0,1,1),.4,CREAM); S.rod((10,1,-7),(0,1,1),.4,CREAM); S.turn((0,.8,1),[(0,0),(2.8,0),(2.4,1.2),(0,1.4)],RED)
    glint(S,(-8,8,4),g); return S
def parcel(g=0):
    S=Obj()
    with S.at((0,0,0),ry(-18)):
        S.bx((0,6,0),(9,6,7),tone(PINE,d=-.06,pat=rough(.05,.5)),1.4); S.bx((0,6,0),(9.4,6.4,.7),ROPE,.2); S.bx((0,6,0),(.7,6.4,7.4),ROPE,.2); S.hoop((-1.8,13,0),2,.6,ROPE); S.hoop((1.8,13,0),2,.6,ROPE); S.bx((4.6,8.6,7.3),(2.6,1.8,.3),PAPER,.2)
    glint(S,(-6,13,9),g); return S
def key(g=0,kind=0):
    S=Obj(); m=(BRASS,IRON)[kind]
    with S.at((0,3,0),rz(20)):
        S.hoop((-6,4,0),4.6,1.4,m); S.rod((-2,3,0),(12,-.6,0),1.3,m); S.rod((8,.4,0),(8.8,-4,0),1.1,m); S.rod((11.4,-.5,0),(12,-4.4,0),1.1,m)
    glint(S,(-8,13,3),g); return S
def bread(g=0):
    S=Obj(); S.ball((0,4.6,0),(10,5,6.4),GOLDC)
    for x in(-4,0,4): S.rod((x-1.4,9,3),(x+1.4,9,-3),.8,CREAM)
    glint(S,(-6,9,6),g); return S
def ring(g=0):
    S=Obj(); S.ball((0,1.4,0),(9,1.6,7),PLUM); S.hoop((0,7,0),4.6,1.2,BRASS); S.shard((0,11.2,0),2.2,2.6,1.4,tone(TEAL,d=.3,gloss=.8))
    glint(S,(3.6,13,3),g); return S
def bundle(g=0):
    S=Obj(); S.ball((0,6,0),(10,6.6,8),tone(RED,d=.02,pat=rough(.06,.5))); S.ball((-1,12,0),(3,2,3),RED); S.ball((-4,14.6,1),(3.6,1.6,1.4),RED,R=rz(36)); S.ball((2.6,14.6,0),(3.6,1.6,1.4),RED,R=rz(-36))
    for x,y in((-5,6),(3,9),(5,4),(-1,3)): S.ball((x,y,7.6),.9,CREAM)
    glint(S,(-7,12,9),g); return S
