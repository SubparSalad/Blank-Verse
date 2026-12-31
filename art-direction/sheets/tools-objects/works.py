"""things you work: lever, winding wheel, pressure plate, lift, drawbridge, pushing block"""
from doors import chain
from okit import *
LITE=Mat('2c7a86 62c8d0 a4ecec ffffff',gain=.9,bias=.3)          # a stud that has answered
def stud(S,c,on,r=2.2):
    S.ball(c,(r+1,r+1,r*.6),BRASS); S.ball((c[0],c[1],c[2]+r*.45),(r,r,r*.7),LITE if on else GLASS0)
    if on: S.light((c[0],c[1],c[2]+4),'9fe8ee',18)
def lever(a=-1,lamp=1,jolt=0,bare=0):
    S=Obj(); ang=a*36+jolt*4
    S.bx((0,4,0),(21,4,13),STONEB,1.2); S.bx((0,9.4,0),(17,1.6,10),STONE,.8)
    rivets(S,[(x,4,13.4) for x in(-17,17)]); stud(S,(0,5,13.2),lamp and not bare)
    for z in(-4,4): S.path([(21*math.sin(math.radians(t))*.95,11+17*math.cos(math.radians(t)),z) for t in range(-55,56,11)],1.1,IRON)
    for t in(-55,55): x,y=21*.95*math.sin(math.radians(t)),11+17*math.cos(math.radians(t)); [S.rod((x,11,z),(x,y,z),1.1,IRON) for z in(-4,4)]; S.ball((x,y,4.4),2,BRASSD)
    S.turn((0,13,-6),[(0,0),(3.4,0),(3.4,12),(0,12)],IROND,R=rx(90))
    if bare:
        S.turn((0,11,0),[(0,0),(4.4,0),(3.8,7),(0,7)],IRON); S.ball((0,18,0),(2.6,.8,2.6),VOID)
        S.rod((-16,2.6,19),(12,2.6,22),2.1,IRON); S.ball((15,3.6,22.3),4.6,BRASS); S.turn((-17,2.6,18.9),[(0,0),(2.8,0),(2.8,4),(0,4)],IROND,R=rz(-90))
    else:
        with S.at((0,12,0),rz(-ang)):
            S.rod((0,0,0),(0,31,0),2.3,IRON); S.turn((0,27,0),[(0,0),(3.4,0),(3.4,3),(0,3)],BRASSD)
            S.turn((0,29,0),[(0,0),(2.6,0),(3.4,2),(3.4,9),(2.4,11),(0,11)],tone(LEATH,pat=planks(2.2,1,seam=.2))); S.ball((0,43,0),4.8,BRASS)
    return S
def wheel(turn=0,lamp=1,jolt=0):
    S=Obj(); R=17
    S.turn((0,0,0),[(0,0),(13,0),(13,3),(9,5),(0,5)],STONE); S.bx((0,19,-3),(8,15,7),STONEB,1.2); S.bx((0,35.6,-3),(10,2,9),STONE,.8)
    stud(S,(0,10,4.6),lamp)
    with S.at((jolt,37+12,0)):
        S.bx((0,-9,-5),(4,6,4),IRON,.8); S.turn((0,0,-8),[(0,0),(4,0),(4,12),(0,12)],IROND,R=rx(90))
        with S.at((0,0,5),rz(-turn)):
            S.hoop((0,0,0),R,2.2,BRASS)
            for i in range(4): t=math.radians(90*i+45); S.rod((0,0,0),(R*math.cos(t),R*math.sin(t),0),1.3,BRASSD)
            S.ball((0,0,1),(4.6,4.6,3),BRASS); S.rod((0,R,0),(0,R,7),1.6,IRON); S.ball((0,R,8),(3.4,3.4,3.8),BRASS)
    return S
def plate(d=0,lit=0,jolt=0):
    S=Obj(); w,z=27,22
    for s in(-1,1): S.bx((s*(w+3),1.6,0),(3,1.6,z+6),STONEB,.6); S.bx((0,1.6,s*(z+3)),(w,1.6,3),STONEB,.6)
    S.bx((0,.2,0),(w,.4,z),LITE if lit else VOID)
    y=11-d*8; q=tone(STONE,bias=.1,pat=rough(.05,.4))
    S.bx((jolt,y/2+.2,0),(w-4.4,y/2,z-4.4),q,.9)
    S.turn((jolt,y+.2,0),[(0,0),(14,0),(14,.9),(12.4,1.2),(0,1.2)],BRASSD); S.turn((jolt,y+1,0),[(0,0),(10,0),(9,1),(0,1)],BRASS)
    for x in(-4,4): S.ball((jolt+x,y+2.1,1),(2.7,.5,5.4),BRASSD); S.ball((jolt+x,y+2.1,-6),(2.2,.5,1.8),BRASSD)
    for x in(-1,1):
        for q_ in(-1,1): S.ball((jolt+x*(w-8),y+.6,q_*(z-8)),1.9,BRASS)
    if lit: S.light((0,6,z-1),'9fe8ee',40)
    return S
def lift(ph=0,dip=0,lamp=1,broke=0,a=0):
    """a platform on two chains. ph runs the chain links while it travels"""
    S=Obj(); w,d=34,21; y=4-dip
    tilt=rz(-7) if broke else I
    with S.at((0,y,0),tilt):
        S.bx((0,3,0),(w,3,d),tone(PINE,pat=planks(8,0,seam=.3)),.6)
        for s in(-1,1): S.bx((s*(w-1),3,0),(2,3.8,d+.8),IRON,.5); rivets(S,[(s*(w-1),3,d+1.4),(s*(w-10),3,d+.8)])
        S.bx((0,3,d),(w-3,3.3,.9),IROND,.4); rivets(S,[(x,3,d+1.3) for x in(-20,-7,7,20)])
        for s in(-1,1): S.rod((s*(w-2),6,-d+2),(s*(w-2),30,-d+2),1.8,IRON); S.ball((s*(w-2),31,-d+2),2.6,BRASS)
        S.rod((-w+2,27,-d+2),(w-2,27,-d+2),1.4,IRON)
        # the lever that starts it
        S.bx((16,9,-d+9),(4.4,3,4),IRON,.8)
        with S.at((16,11,-d+9),rz(-(a*56-28))): S.rod((0,0,0),(0,20,0),1.5,IRON); S.ball((0,22,0),3.4,BRASS)
    for s in(-1,1):
        x=s*(w+4); top=92
        S.rod((x,0,-d-3),(x,top,-d-3),2.4,OAK); S.turn((x,0,-d-3),[(0,0),(5,0),(4,3),(0,3)],STONE); S.hoop((x,top,-d+1),4.6,1.5,BRASSD); S.ball((x,top,-d+1),2,IRON)
        if broke and s>0: chain(S,(x,top,-d+2),(x+2,54,-d+3),r=1.9,w=.7); chain(S,(x-6,y+4,0),(x-24,y+9,8),r=1.9,w=.7)
        else:
            chain(S,(x,8+ph,-d+2),(x,top-4+ph,-d+2),r=1.9,w=.7); S.rod((s*(w-2),y+4,-d+1),(x,y+7,-d+2),1.1,IRON)
    lantern(S,(-w-4,56,-d+5),lamp and not broke,1.4,m=BRASSD)
    return S
def bridge(o=0,jolt=0,lamp=1,s=1):
    """drawbridge. o 0 raised .. 1 across. s=-1 hinges it on the right"""
    S=Obj(); L,d=92,17; th=math.radians((1-o)*68); hx,hy=-46,6
    X=lambda x:s*x
    for x,w_ in((-52,9),(50,7)):
        S.bx((X(x),2.6,0),(w_,3,d+6),STONEB,.9)
    u=(math.cos(th),math.sin(th)); v=(-u[1],u[0]); P=lambda t,off=0,z=0:(X(hx+u[0]*t+v[0]*off),hy+u[1]*t+v[1]*off+jolt*t/L,z)
    deck=tone(OAK,d=.03,pat=planks(9,0,seam=.34))
    ang=math.degrees(th)*(1 if s>0 else -1)
    S.bx(P(L/2),(L/2,2.6,d),deck,.6,R=rz(ang))
    S.bx(P(L/2,-1.6,d+.4),(L/2,4.2,1.4),tone(OAK,d=-.05,pat=planks(80,0)),.6,R=rz(ang))
    rivets(S,[P(t,-1.6,d+2) for t in range(10,L,12)],BRASSD,1.0)
    for t in(8,L-7): S.bx(P(t,0),(2.6,3.2,d+.8),IRON,.4,R=rz(ang))
    rivets(S,[P(t,0,d+1.2) for t in(8,L/2,L-7)])
    S.turn((X(hx),hy,-d-2),[(0,0),(2.6,0),(2.6,2*d+4),(0,2*d+4)],IRON,R=rx(90))
    end=P(L-7,3)
    def side(z):
        px=X(hx-8); S.rod((px,4,z),(px,82,z),3,OAK); S.turn((px,82,z),[(0,0),(4,0),(4,2),(0,6)],BRASSD); S.hoop((px,76,z+(1.6 if z>0 else 0)),4,1.4,IRON)
        chain(S,(px+s*3,76,z),(end[0],end[1],z*.94),r=1.9,w=.7,sag=5*o if o>.9 else 0); S.ball((end[0],end[1],z*.94),2.4,BRASS)
        S.path([(px-s*3,76,z),(px-s*5,24,z)],.8,ROPE); S.bx((px-s*5,19,z),(3.4,5,3.4),IRON,1)
    side(-d-4)
    with S.on('front'): side(d+4)
    S.rod((X(hx-8),72,d+4),(X(hx-19),72,d+6),1.1,IRON); lantern(S,(X(hx-19),57,d+6),lamp,1.3,m=BRASSD)
    S.hoop((X(hx-8),34,d+8),7,1.2,BRASS); S.rod((X(hx-8),34,d+3),(X(hx-8),34,d+8),1.6,IRON)
    for i in range(4): t=math.radians(90*i+o*300); S.rod((X(hx-8),34,d+8),(X(hx-8)+7*math.cos(t),34+7*math.sin(t),d+8),.8,BRASSD)
    return S
def block(tilt=0,jolt=0,sink=0,lit=0,frame_=0):
    """a heavy stone block: brass caps at the corners and a brass plate where your hands go"""
    S=Obj(); h=20
    if frame_:
        for q in(-1,1): S.bx((q*(h+3),1.2,0),(3,1.2,h+6),STONE,.5); S.bx((0,1.2,q*(h+3)),(h,1.2,3),STONE,.5)
        S.bx((0,.2,0),(h,.3,h),LITE if lit else DARKIN)
        for x in(-1,1): S.ball((x*(h+3),2.6,h+3),(2.6,1.4,2.6),LITE if lit else BRASSD)
        if lit: S.light((0,4,h+2),'9fe8ee',40)
    if frame_==2: return S
    with S.at((jolt,h-sink+(abs(tilt)*.3),0),rz(tilt)):
        S.bx((0,0,0),(h,h,h),tone(STONE,bias=.02,pat=rough(.07,.34)),2.2)
        S.bx((0,0,0),(h+.2,h+.2,h-4),tone(STONE,bias=-.08,pat=rough(.06,.4)),1.6)
        for x in(-1,1):
            for y in(-1,1):
                for z in(-1,1): S.bx((x*(h-3),y*(h-3),z*(h-3)),(3.5,3.5,3.5),BRASS,1)
        for ax,q in((2,1),(0,1),(0,-1)):
            c=[0,0,0]; c[ax]=q*(h+.3); o_=[0,0,0]; o_[2-ax]=1
            at=lambda u,v,n: tuple(c[i]+o_[i]*u+(v if i==1 else 0)+(q*n if i==ax else 0) for i in range(3))
            for u in(-11,11): S.ball(at(u,0,.2),2.8,BRASSD); S.rod(at(u,0,0),at(u,0,2.6),1.5,BRASSD)
            S.rod(at(-11,0,2.8),at(11,0,2.8),2.0,BRASS)
            if lit:
                p=list(c); p[ax]+=q*.6; p[1]+=10; S.ball(tuple(p),2.4,LITE)
    return S
