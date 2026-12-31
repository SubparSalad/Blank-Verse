from okit import *
_O=[_[:] for _ in ['22130f 40241a 633a24 875530 ab7541 c9975b']][0]
def loot(S,c,k=1.0):
    """what shows over the rim: wrapped things, never the exact item"""
    with S.at(c):
        S.ball((-5*k,0,0),(6*k,4.4*k,5*k),CREAM); S.ball((5.4*k,-.4,1),(5.4*k,3.9*k,4.6*k),RED); S.rod((-5*k,4.4*k,-4*k),(-5*k,3.6*k,4.6*k),.6,ROPE); S.ball((.2*k,1.8*k,3.4*k),(2.1*k,2.1*k,2.1*k),BRASS); S.ball((10*k,2.4*k,-1.4*k),(2.3*k,3.0*k,2.3*k),TEAL)
def lidplanks(H,n=7,q_=.72):
    def f(l,loc,N,info):
        a=np.degrees(np.arctan2(loc[:,1]/q_,loc[:,0]))/180*n; q=np.modf(np.abs(a+50))[0]; i=np.floor(a+50); return l-.28*(q<.14)+(nz(i,i)-.5)*.14+.05*np.sin(loc[:,2]*.5+i*2)
    return f
LCAP=Mat('1c1210 3d2514 6b4720 94692c b8893e',gloss=.1,bias=-.02)
def lampon(S,c,lamp,sway=0,k=1.3,m=BRASS):
    """the chest lamp hangs from a bracket like a ship's lamp, so it stays upright while the lid turns"""
    S.rod((c[0],c[1],c[2]-3),c,.8,m); S.ball(c,1.1,m)
    with S.up(c,rz(sway)): lantern(S,(0,-6.4*k,.4),lamp,k,m=LCAP)
def trunk(o=0,full=1,lamp=1,jolt=0,sway=0,w=21,d=13,h=15,lock=0,ramp=_O,band=IRON,brass=BRASS,extra=None,lk=1.25):
    """the traveller's trunk. o: lid 0 shut to 1 open"""
    S=Obj(); t=1.6; b=Mat(ramp,bias=.03,pat=planks(5.6,1)); lidm=Mat(ramp,bias=.05,pat=lidplanks(d+.4))
    with S.at((jolt,0,0),rz(-jolt*1.2)):
        y=2.0+h/2
        S.bx((0,y,d-t),(w,h/2,t),b); S.bx((0,y,-d+t),(w,h/2,t),b); S.bx((w-t,y,0),(t,h/2,d),b); S.bx((-w+t,y,0),(t,h/2,d),b); S.bx((0,3.5,0),(w-1,1.4,d-1),VOID); S.bx((0,h*.55,0),(w-t*1.6,.4,d-t*1.6),DARKIN)
        for x in(-w+3.2,w-3.2):
            for z in(-d+3,d-3): S.ball((x,1.6,z),(2.7,2.2,2.7),BRASSD)
        for x in(-w*.56,w*.56): S.bx((x,y,d+.1),(1.9,h/2+.2,.7),band); S.bx((x,2.2,0),(1.9,.7,d),band)
        S.bx((0,2+h-1.0,d+.2),(w+.5,1.2,.8),band); S.bx((w+.2,2+h-1.0,0),(.8,1.2,d+.5),band); S.bx((-w-.2,2+h-1.0,0),(.8,1.2,d+.5),band); S.bx((0,2+h-1.0,-d-.2),(w+.5,1.2,.8),band)
        for s in(-1,1): S.hoop((s*(w+1.6),h*.62,0),2.6,.7,BRASSD,R=ry(90)); S.bx((s*(w+.4),h*.62+2,0),(.8,1.4,2),band)
        if full: loot(S,(0,h+.4,0),1.15)
        with S.at((0,2+h,-d),rx(-o*108)):
            with S.at((0,0,d)):
                R=ry(90); H=d+.4
                S.cut((0,0,0),[(x,y_*.72) for x,y_ in halfring(H,2.2,0,180,14)],w+.3,lidm,R=R)
                for s in(-1,1): S.cut((s*(w-1.0),0,0),[(x,y_*.72) for x,y_ in arc(0,0,H-1,0,180,14)],1.0,OAK,R=R)
                for s in(-.56,.56): S.cut((s*w,0,0),[(x,y_*.74) for x,y_ in halfring(H+.9,1.6,0,180,14)],1.9,band,R=R)
                for s in(-1,1): S.cut((s*w,0,0),[(x,y_*.74) for x,y_ in halfring(H+.9,3.0,0,180,14)],1.1,band,R=R)
                S.bx((0,.6,d+.7),(w+.6,1.2,.7),band); S.cut((0,1.2,d+1.3),[(-4.6,2.4),(4.6,2.4),(4.6,-1.4),(-4.6,-1.4)],.7,brass)
                lampon(S,(0,1.6,d+4.4),lamp,sway,k=lk,m=brass)
        if lock:
            chain(S,(-w-1,10.4,d+2),(9,7.6,d+2.6),sag=.25,r=1.5,w=.65); chain(S,(9,7.6,d+2.6),(w+1,10.4,d+2),r=1.5,w=.65)
            S.hoop((10,8.6,d+3.8),2.3,.8,BRASSD); S.bx((10,4.6,d+4),(3.8,3.3,1.5),BRASS,1); S.ball((10,4.8,d+5.5),(1,1.5,.6),VOID)
        if extra: extra(S,w,d,h)
    return S
def chain(S,a,b,m=IRON,sag=0,r=1.15,w=.5):
    a,b=A(*a),A(*b); L=np.linalg.norm(b-a); n=max(2,int(L/2.5)); u=nrm(b-a)
    for i in range(n+1):
        t=i/n; c=a+(b-a)*t+A(0,-4*sag*t*(1-t),0); R=frame(u,A(0,1,0)) if i%2 else frame(u,A(0,.25,1)); S.hoop(c,r*.72,w,m,R=R,e=1.5)
def wreck(o=0,full=1,lamp=1,jolt=0,sway=0):
    """strongbox from a wreck: riveted iron, weed, barnacles, a rope that was never untied"""
    S=Obj(); w,d,h=19,12,16; t=1.6; m=RUST
    with S.at((jolt,0,0),rz(-jolt*1.2)):
        y=1+h/2
        S.bx((0,y,d-t),(w,h/2,t),m); S.bx((0,y,-d+t),(w,h/2,t),m); S.bx((w-t,y,0),(t,h/2,d),m); S.bx((-w+t,y,0),(t,h/2,d),m); S.bx((0,2.5,0),(w-1,1.4,d-1),VOID); S.bx((0,h*.5,0),(w-2.4,.4,d-2.4),VOID)
        for x in(-w+1.6,w-1.6): S.bx((x,y,d-.4),(1.9,h/2+.2,1.2),IROND)
        S.bx((0,1.9,d-.2),(w,1.6,1),IROND); S.bx((0,h-.4,d-.2),(w,1.3,1),IROND)
        rivets(S,[(x,yy,d+1.0) for x in(-w+1.6,w-1.6) for yy in(3,8,13)]+[(x,h-.4,d+1) for x in(-10,-4,4,10)],IRON,.95)
        if full: loot(S,(0,h-.6,0),1.05)
        for x,yy,z,r in((-15,4,d+1,2.4),(-12.4,2.6,d+1.4,1.8),(-15.6,8,d+.8,1.5),(14,3,d+1.4,2.2),(w+.4,6,4,2.2),(w+.4,9,7,1.6)): S.ball((x,yy,z),(r,r*.95,r*.8),WHITE); S.ball((x+.1,yy+r*.3,z+r*.7),(r*.4,r*.45,r*.3),VOID)
        with S.at((0,1+h,-d),rx(-o*112)):
            with S.at((0,0,d)):
                P=[(-d-.3,0),(-d-.3,3.2),(-d+4,6.4),(d-4,6.4),(d+.3,3.2),(d+.3,0),(d-1.6,0),(d-1.6,2.4),(d-4.6,4.6),(-d+4.6,4.6),(-d+1.6,2.4),(-d+1.6,0)]
                S.cut((0,0,0),P,w+.3,RUST,R=ry(-90)); [S.cut((s*(w-.8),0,0),P[:6],.9,RUST,R=ry(-90)) for s in(-1,1)]
                for s in(-.86,0,.86): S.cut((s*w,.3,0),[(x*1.03,y_*1.06) for x,y_ in P],1.6,IROND,R=ry(-90))
                rivets(S,[(s*w,6.9,z) for s in(-.86,.86) for z in(-6,0,6)],IRON,.95)
                S.cut((0,1.4,d+1.2),[(-3.6,2),(3.6,2),(3.6,-1.4),(-3.6,-1.4)],.7,BRASS); lampon(S,(0,1.6,d+4.2),lamp,sway,k=1.2)
                g=S.grp()
                for i,(x,L) in enumerate(((7,9),(9.4,12),(11.6,7))): S.rod((x,6.2,d-7),(x,3.6,d+1.2),1.2,GREEN,g=g,k=.8); S.rod((x,3.6,d+1.2),(x+.6,3.6-L*(1-o*.6),d+1.8),1.2,GREEN,.5,g=g,k=.8)
    return S
def domed(o=0,full=1,lamp=1,jolt=0,sway=0):
    """Domed coffer: a copper dome keeps the thing safe and tips back on an arm to show it. o 0..1"""
    S=Obj(); 
    with S.at((jolt*.8,0,0),rz(-jolt)):
        S.turn((0,0,0),[(0,0),(17.5,0),(18,2),(16.6,4.4),(17,6),(15,7.4),(0,7.4)],Mat(_ST,pat=ringblocks(9,7,seam=.22),bias=.02)); S.hoop((0,7.2,0),14.4,.8,BRASS,R=rx(90))
        S.ball((0,7.6,0),(12.6,2.2,12.6),RED); 
        if full: loot(S,(0,11,0),1.0)
        # arm behind
        S.path([(0,5,-15.5),(0,24,-17.5)],1.5,BRASSD); S.ball((0,24,-17.5),2.2,BRASS)
        a=o*74
        with S.at((0,24,-17.5),rx(-a)):
            S.path([(0,0,0),(0,9,2.5),(0,12,9),(0,12,17.5)],1.4,BRASSD); 
            with S.up((0,11.4,17.5),rx(-a*.92)@rz(jolt*4)): 
                S.turn((0,0,0),[(0,.6),(4,.2),(8.4,-2.2),(12,-6.6),(14.2,-12.4),(14.9,-19),(14.9,-25),(13.4,-25),(13.4,-19),(12.6,-12.8),(10.6,-7.6),(7.4,-3.8),(3.6,-1.8),(0,-1.4)],VERD)
                S.hoop((0,-24.6,0),14.9,1.1,BRASSD,R=rx(90))
                for i in range(8):
                    c=math.radians(i*45+22.5); q=[(r*math.cos(c),yy,r*math.sin(c)) for r,yy in((3.6,.6),(8.4,-1.8),(12.1,-6.4),(14.4,-12.4),(15.1,-19),(15.1,-24))]; S.path(q,.75,BRASSD)
                S.turn((0,-3,0),[(0,-.4),(6,-.4),(5,.4),(0,.4)],VOID)
            S.rod((0,12,17.5),(0,15,17.5),1.2,BRASS)
            with S.up((0,18.6,17.5) if a<1 else tuple(A(0,12,17.5)+rx(a)@A(0,6.8,0))): lantern(S,(0,0,0),lamp,1.15)
    return S
_ST='3a3440 5d5560 837a7e a89e98 c9bfb0 e6dcc6'
def lampcase(o=0,full=1,lamp=1,jolt=0,sway=0):
    """Lamp casket: the case itself is a big old lantern. Its glass leaves fold down like petals"""
    S=Obj(); n=6; g_=LIT if lamp==1 else LIT1 if lamp==.5 else GLASS0
    with S.at((jolt,0,0),rz(-jolt*1.3)):
        S.turn((0,0,0),[(0,0),(14,0),(14.4,1.6),(12.4,3),(12.8,5.4),(0,5.4)],BRASSD); S.hoop((0,5.0,0),12.8,.9,BRASS,R=rx(90))
        S.turn((0,5.4,0),[(0,0),(9,0),(8.4,1.6),(0,1.6)],PLUM)
        if full: loot(S,(0,10.2,0),.78)
        for i in range(n):
            a=i*60+30; front=math.sin(math.radians(a))>-.3   # leaves toward the viewer and to the sides open
            op=o*100 if front else o*16
            with S.at((0,5.6,0),ry(90-a)):
                with S.at((0,0,10.6),rx(op)):
                    S.cut((0,0,0),[(-5.6,0),(5.6,0),(5.6,16),(3.2,20),(-3.2,20),(-5.6,16)],.7,BRASS)
                    S.cut((0,0,.5),[(-4.2,1.6),(4.2,1.6),(4.2,15.4),(2.4,18.2),(-2.4,18.2),(-4.2,15.4)],.5,g_); S.cut((0,0,-.5),[(-4.2,1.6),(4.2,1.6),(4.2,15.4),(2.4,18.2),(-2.4,18.2),(-4.2,15.4)],.5,g_)
                    S.bx((0,9,.8),(.5,8,.6),BRASS); S.bx((0,9,.8),(4.6,.5,.6),BRASS)
        lift=o*7
        for i in(1,2,4,5): a=math.radians(i*60); S.rod((9.8*math.cos(a),5,9.8*math.sin(a)*.98-0),(8.6*math.cos(a),26+lift,8.6*math.sin(a)),.7,BRASSD) if math.sin(a)<0 else None
        with S.at((0,lift,-o*3),rx(-o*14)):
            S.turn((0,26,0),[(0,-1),(12.6,-1),(13,.6),(8.4,3.4),(5.2,7.4),(3.6,8),(0,8)],BRASSD); S.hoop((0,26,0),12.2,.8,BRASS,R=rx(90)); S.hoop((0,37.2,0),2.8,.8,BRASS); S.ball((0,34.2,0),2,BRASS)
        if lamp: S.light((0,15,0),'ffb450',int(76*lamp))
    return S
def grand(o=0,full=1,lamp=1,jolt=0,sway=0):
    """the best chests: a red lacquered coffer that opens in two leaves"""
    S=Obj(); w,d,h=25,14,17; L_=Mat('2e0a12 55141f 7f1d27 a62c2c c4473a e07a58',gloss=.3,bias=-.02)
    with S.at((jolt,0,0),rz(-jolt)):
        for x in(-w+3,w-3):
            for z in(-d+3,d-3): S.turn((x,0,z),[(0,0),(2.2,0),(3,2),(1.8,4),(2.4,5.4),(0,5.4)],BRASS)
        y=5+h/2; t=1.6
        S.bx((0,y,d-t),(w,h/2,t),L_,.8); S.bx((0,y,-d+t),(w,h/2,t),L_,.8); S.bx((w-t,y,0),(t,h/2,d),L_,.8); S.bx((-w+t,y,0),(t,h/2,d),L_,.8); S.bx((0,6.4,0),(w-1,1,d-1),VOID); S.bx((0,h*.62+4,0),(w-3,.4,d-3),PLUM)
        for x in(-w*.62,w*.62): S.bx((x,y,d+.1),(1.5,h/2,.7),BRASSD)
        for x in(-w*.31,w*.31): S.cut((x,13.2,d+.3),[(0,4.6),(4.4,0),(0,-4.6),(-4.4,0)],.6,BRASS); S.cut((x,13.2,d+1.0),[(0,2.3),(2.2,0),(0,-2.3),(-2.2,0)],.5,TEAL)
        for sx in(-1,1): S.cut((sx*(w-.2),5.4,d+.2),[(0,0),(-sx*6,0),(0,6)],.8,BRASS); S.cut((sx*(w-.2),5+h,d+.2),[(0,0),(-sx*5,0),(0,-5)],.8,BRASS)
        S.bx((0,5.6,d+.1),(w+.6,1.1,.9),BRASSD); S.bx((0,5+h-.6,d+.1),(w+.6,.9,.9),BRASSD)
        if full: loot(S,(0,h+4.0,1),1.25)
        for s in(-1,1):
            with S.at((s*w,5+h,0),rz(-s*o*116)):
                with S.at((-s*w,0,0)):
                    c=[(0,7.4),(s*8,7.0),(s*16,5.4),(s*(w-3),2.8),(s*(w+.6),0),(s*(w-1.4),0),(s*(w-4),1.4),(s*15,3.6),(s*8,5.2),(0,5.6)]
                    S.cut((0,0,0),c,d+.6,L_); [S.cut((0,0,z),[(0,7),(s*8,6.6),(s*16,5),(s*(w-3),2.4),(s*w,0),(0,0)],.8,L_) for z in(-d+.4,d-.4)]
                    for z in(-d-.2,d+.2): S.cut((0,.4,z),c,.8,BRASS)
                    S.bx((s*.9,3.8,0),(.9,3.9,d+.8),BRASS); S.bx((s*12,6.6,0),(1.2,.7,d+.7),BRASS,R=rz(-s*10))
                    if s==-1: lampon(S,(.0,4.6,d+4.6),lamp,sway,k=1.4)
    return S
def tin(o=0,full=1,lamp=1,jolt=0,sway=0):
    """biscuit tin: the small one, for kitchens and shelves. Its knob is the lamp"""
    S=Obj(); T_=Mat('0c2a30 164c52 247478 409f9a 7cc8b6',bias=.05,gloss=.35,pat=lambda l,loc,n,info:(l,[(np.abs(loc[:,1]-7)<2.1,CREAM),((np.abs(loc[:,1]-7)<1.1)&(np.modf((np.arctan2(loc[:,2],loc[:,0])/(2*pi)+1)*13)[0]<.42),RED)]))
    with S.at((jolt*.8,0,0),rz(-jolt*2)):
        S.turn((0,0,0),[(0,0),(10.4,0),(10.6,.8),(10.6,13),(9.4,13),(9.4,3),(0,3)],T_); S.turn((0,8,0),[(0,0),(9.6,0),(9.6,.6),(0,.6)],VOID); S.hoop((0,.8,0),10.5,.6,BRASSD,R=rx(90))
        if full:
            for x,z,m in((-4,1,CREAM),(3.4,2.6,GOLDC),(2.4,-3.4,RED),(-3.4,-4.4,GOLDC)): S.ball((x,12.6,z),(4.4,2.2,4.2),m,R=rz(x*4))
        with S.at((0,13,0)):
            with S.at((-o*14,o*(9-22*max(0,o-.55)),o*9),rz(o*62)@rx(o*14)):
                S.turn((0,0,0),[(0,3.2),(6,2.8),(10.4,1.2),(11.2,-1.4),(10.6,-1.8),(9.8,.2),(5.4,1.6),(0,2)],TEAL); S.hoop((0,-1.2,0),11,.65,BRASS,R=rx(90)); S.rod((0,3,0),(0,4.4,0),1.5,BRASS); S.ball((0,5.8,0),2.7,LIT if lamp==1 else LIT1 if lamp==.5 else GLASS0)
                if lamp: S.light((0,5.8,0),'ffb450',int(24*lamp))
    return S
def locker(o=0,full=1,lamp=1,jolt=0,sway=0,turn=0):
    """old machine locker: a ship's round door in a riveted casing. The brass wheel turns, then the door swings"""
    S=Obj(); w,d,H=17,11,36; C_=Mat(_VERDR,bias=.0,pat=rough(.09,.3),gloss=.15)
    with S.at((jolt,0,0),rz(-jolt)):
        S.bx((0,2,0),(w+1.4,2,d+1.4),IROND,.6); c=(0,20,0); hole=disc(12,24)
        fr=[(-w,4),(w,4),(w,H-4),(w-5,H),(-w+5,H),(-w,H-4)]
        # casing: a front plate with a round hole made of four corner pieces
        for sx in(-1,1):
            for sy in(-1,1):
                q=[(sx*w,20),(sx*w,20+sy*16*(1 if sy<0 else .75))]+([(sx*(w-5),36)] if sy>0 else [])+[(0,20+sy*16)]+[(12*math.cos(b)*sx,20+12*math.sin(b)*sy) for b in np.linspace(pi/2,0,9)]
                S.cut((0,0,d-1.4),q,1.4,C_,g=9000)
        S.cut((0,0,-d+1),fr,1,C_); S.bx((w-1,19,0),(1,15,d),C_); S.bx((-w+1,19,0),(1,15,d),C_); S.bx((0,H-1,0),(w-5,1,d),C_); [S.bx((s*(w-2.6),H-2.2,0),(3.4,1,d),C_,R=rz(-s*39)) for s in(-1,1)]
        S.cut((0,20,-d+2.6),disc(13),.6,VOID); S.bx((0,9.4,0),(12,.6,d-1),DARKIN)
        S.hoop((0,20,d+.4),13,1.3,BRASSD); rivets(S,[(13*math.cos(a),20+13*math.sin(a),d+1.6) for a in np.linspace(0,2*pi,13)[:-1]],BRASSD,1)
        if full: loot(S,(0,13.4,2),.86)
        # lamp in a cage on top
        S.turn((0,H,2),[(0,0),(5,0),(5,1.6),(0,1.6)],BRASSD); S.ball((0,H+4,2),(3.2,3.8,3.2),LIT if lamp==1 else LIT1 if lamp==.5 else GLASS0); [S.hoop((0,H+3.6,2),4.2,.45,BRASS,R=ry(a)) for a in(45,-45)]
        if lamp: S.light((0,H+4,2),'ffb450',int(44*lamp))
        with S.at((-13.4,20,d+1),ry(-o*128)):
            with S.at((13.4,0,0)):
                S.cut((0,0,1),disc(12.2,26),1.4,C_); S.hoop((0,0,2.2),11.2,1.0,BRASS); S.cut((0,0,-.6),disc(10,20),.5,IROND)
                with S.at((0,0,4.4),rz(turn)):
                    S.hoop((0,0,0),6.4,1.1,BRASS); [S.rod((0,0,0),(6.4*math.cos(a),6.4*math.sin(a),0),.8,BRASS) for a in np.linspace(0,2*pi,5)[:-1]]; S.ball((0,0,.4),2.1,BRASS); S.rod((0,0,-3),(0,0,0),1.2,BRASSD); S.ball((0,6.4,.8),1.7,RED)
        for yy in(-6,6): S.bx((-14.4,20+yy,d+1.4),(1.6,2,1.4),BRASSD)
    return S
_VERDR='1c2429 33404a 50606a 74868a 9caca6 c6cfbf'
def held(o=0,full=1,lamp=1,jolt=0,crack=0,sway=0):
    """a trunk that stopped with the rest of the room. crack 0 whole .. 3 falling away; then it is an ordinary trunk"""
    def ex(S,w,d,h):
        r=np.random.default_rng(4); g=None
        for i,(x,y,z,rr,L,tx,tz) in enumerate(((-15,0,11,6,18,24,14),(-4,0,14,5.4,11,4,24),(7,0,13,6.6,21,-10,14),(18,0,10,6,14,-30,10),(-20,4,0,5.6,20,30,0),(20,4,0,6,18,-28,0),(-8,8,5,5.6,18,12,4),(6,9,2,6.4,22,-6,2),(15,8,0,5,14,-20,0))):
            if crack>=2 and i%2==0: continue
            k=(1,.98,.86,.6)[crack]; off=(0,0,2.5,7)[crack]; q=nrm(A(x,0,z+4)); S.shard((x+q[0]*off,y-(0 if crack<2 else y*.6),z+q[2]*off),rr*k,L*k,rr*1.3*k,AMBERC if crack<1 else AMBERK,R=rz(tx+(0 if crack<2 else -np.sign(x)*18))@rx(tz+(0 if crack<2 else 20)))
        if crack>=2:
            for i in range(9): S.shard((r.uniform(-26,26),0 if crack==3 else r.uniform(0,16),r.uniform(14,22)),r.uniform(1.4,2.6),r.uniform(1,3),2.4,AMBERC,R=rz(r.uniform(-80,80)))
    return trunk(o,full,lamp,jolt,extra=ex if crack<4 else None)
AMBERC=Mat('8f2a0c c8480e ee7a16 ffa82e ffd676 fff4c0',bias=.14,gloss=.5,gain=.85); AMBERK=Mat('8f2a0c c8480e ee7a16 ffa82e ffd676 fff4c0',bias=.12,gloss=.5,gain=.85,pat=lambda l,loc,n,info: l+.5*(np.abs(np.modf(np.abs(loc[:,1]*.16+loc[:,0]*.23+np.sin(loc[:,1]*.9)*.12+9))[0]-.5)<.06))
if __name__=='__main__':
    import sys
    out='scratch/w/out/chests.png'; I_=[]
    for f in(trunk,wreck,domed,lampcase,grand,tin,locker): I_+=[(f,{},0),(f,dict(o=.4,lamp=.5),0),(f,dict(o=1,lamp=0),0),(f,dict(o=1,lamp=0,full=0),30),(f,{},-30)]
    I_+=[(held,{},0),(held,dict(crack=1),0),(held,dict(crack=2),0),(held,dict(crack=3),0),(held,{},30),(trunk,dict(lock=1),0)]
    look(I_,out,cols=10,k=3)
