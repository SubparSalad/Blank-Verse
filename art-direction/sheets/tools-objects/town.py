"""signs, flags, weather vane, washing line, notice board, water wheel, well bucket, pump, market stall"""
from okit import *
from doors import chain
def cloth(S,x0,y0,w,h,ph,m,amp=4,droop=0,z=0,nx=9,ny=4,fn=None):
    """a flag flying to the right from (x0,y0 = top of the hoist). ph 0..1 runs the ripple; droop 0 flying .. 1 hanging"""
    P=[]
    for j in range(ny):
        v=j/(ny-1); row=[]
        for i in range(nx):
            u=i/(nx-1); a=2*pi*(u*1.25-ph)
            x=x0+w*u*(1-.62*droop); y=y0-h*v-droop*w*.72*u**1.2-math.sin(a+.8)*u*1.6*(1-droop); zz=z+math.sin(a)*amp*u**.7
            row.append((x,y,zz))
        P.append(row)
    S.sheet(P,.8,m)
SHAPES=('loaf','bottle','axe','bed','fish')
def emblem(S,k,z):
    if k=='loaf': S.ball((0,0,z),(7,4.4,1.2),GOLDC); [S.rod((x-1,2.6,z+1),(x+1,-1,z+1),.7,CREAM) for x in(-3,0,3)]
    if k=='bottle': S.ball((0,-2,z),(4.6,4.6,1.2),TEAL); S.bx((0,3.6,z),(1.6,3,.9),TEAL); S.bx((0,7,z),(1.9,1,1),BRASS)
    if k=='axe': S.rod((-3,-6,z),(3,6,z),1.1,OAK); S.cut((3.4,3.4,z+.3),[(-1,4),(4,5),(5.6,-.6),(2,-3.4),(-1,0)],.8,IRON)
    if k=='bed': S.bx((0,-2.4,z),(7,1.8,1),RED); S.bx((-4.4,.6,z),(2.4,1.4,1),CREAM); [S.bx((x,-2,z+.3),(1,4.6 if x<0 else 3.4,.9),OAK) for x in(-7.6,7.6)]
    if k=='fish': S.ball((-1,0,z),(5.4,3.4,1.1),tone(TEAL,d=.18)); S.cut((5.4,0,z),[(-1,0),(3,3.6),(3,-3.6)],.8,TEAL); S.ball((-4,.8,z+1),.8,DARKIN)
def shop_sign(kind='loaf',sw=0,off=0):
    S=Obj()
    S.rod((-22,0,0),(-22,118,0),2.6,OAK); S.turn((-22,0,0),[(0,0),(5,0),(4,3),(0,3)],STONE); S.ball((-22,119,0),2.8,BRASS)
    S.rod((-22,112,0),(15,112,0),1.3,IRON); S.path([(-22,98,0),(-8,102,0),(2,111,0)],1,IRON); S.ball((16,112,0),1.8,BRASS)
    with S.at((0,112,0),rz(sw)):
        for x in(-9,9): chain(S,(x,0,0),(x,-10,0),r=1.6,w=.55)
        S.bx((0,-22,0),(15,12,1.8),tone(PINE,pat=planks(8,0,seam=.22)),.8)
        for x in(-1,1): S.bx((x*15.4,-22,0),(1,12.6,2.3),BRASSD,.4); S.bx((0,-22+x*12,0),(16,1,2.3),BRASSD,.4)
        with S.at((0,-22,0)): emblem(S,kind,2.6)
    return S
def signpost(turn=0,jolt=0):
    S=Obj(); S.turn((0,0,0),[(0,0),(8,0),(6,3),(0,3)],STONE)
    with S.at((0,0,0),rz(jolt*2)):
        S.rod((0,0,0),(0,62,0),2.8,OAK,2.3); S.turn((0,62,0),[(0,0),(3.4,0),(3.4,2),(0,5)],BRASS)
        for y,s,a,c in((54,1,0,PINE),(43,-1,0,PINE),(32,1,28,PINE)):
            with S.at((0,y,0),ry(a+turn)):
                S.cut((s*13,0,2.8),[(-s*12,-4.4),(s*9,-4.4),(s*14,0),(s*9,4.4),(-s*12,4.4)],1,tone(PINE,pat=planks(30,0,seam=.12)))
                for x,L in((5,4),(12,5.4),(19,3)): S.bx((s*x,0,4),(L/2,.8,.3),DARKIN,.2)
    return S
def banner(ph=0,droop=0,col=0):
    S=Obj(); m=(RED,TEAL,PLUM)[col]
    S.turn((-16,0,0),[(0,0),(7,0),(6,3),(3,5),(0,5)],STONE); S.rod((-16,0,0),(-16,96,0),1.8,OAK); S.ball((-16,98,0),3,BRASS)
    cloth(S,-15,92,40,26,ph,m,amp=5*(1-droop),droop=droop)
    cloth(S,-15,83,38*(1 if droop<.5 else .9),7,ph,CREAM,amp=5*(1-droop),droop=droop,z=1.4)
    return S
def bunting(ph=0,still=0):
    S=Obj()
    for x in(-62,62): S.rod((x,0,0),(x,74,0),2.2,OAK); S.turn((x,0,0),[(0,0),(5,0),(4,3),(0,3)],STONE); S.ball((x,75,0),2.6,BRASS)
    yy=lambda x:72-12*(1-(x/62)**2)
    S.path([(x,yy(x),0) for x in np.linspace(-62,62,15)],.6,ROPE)
    for i,x in enumerate(np.linspace(-52,52,11)):
        k=0 if still else math.sin(2*pi*(ph-i*.17)); m=(RED,GOLDC,TEAL,CREAM,PLUM,GREEN)[i%6]
        S.cut((x,yy(x)-1,0),[(-4.2,0),(4.2,0),(k*3.4,-11+abs(k)*1.5)],.6,m,R=rx(k*16))
    return S
def vane(a=0):
    S=Obj()
    S.turn((0,0,0),[(0,0),(13,0),(11,4),(0,4)],STONE); S.rod((0,0,0),(0,74,0),1.7,IRON); S.ball((0,34,0),3,BRASSD)
    for d in((14,0),(-14,0),(0,14),(0,-14)): S.rod((0,56,0),(d[0],56,d[1]),.8,IRON); S.ball((d[0],56,d[1]),2,BRASSD)
    with S.at((0,76,0),ry(a)):
        S.rod((-18,0,0),(18,0,0),1.2,BRASS); S.cut((19,0,0),[(0,4),(7,0),(0,-4)],1,BRASS); S.cut((-17,1.6,0),[(-7,6),(2,1),(2,-1),(-7,-5),(-3,.4)],1,BRASS)
        # the fish on top
        S.ball((-1,8,0),(8,4.4,1.6),BRASS); S.cut((-10,8,0),[(1.6,0),(-4,4.6),(-3,0),(-4,-4.6)],1,BRASS); S.ball((3.6,9.4,1.6),.9,DARKIN); S.ball((0,3.6,0),1.6,BRASSD)
    S.ball((0,77,0),2.4,BRASS)
    return S
def washing(ph=0,still=0):
    S=Obj()
    for x in(-58,58): S.rod((x,0,0),(x,66,0),2.2,OAK); S.path([(x,66,0),(x-4,71,0)],1.4,OAK); S.path([(x,66,0),(x+4,71,0)],1.4,OAK)
    yy=lambda x:64-6*(1-(x/58)**2)
    S.path([(x,yy(x),0) for x in np.linspace(-58,58,13)],.6,ROPE)
    def hang(x,w,h,m,i,notch=0):
        k=0 if still else math.sin(2*pi*(ph-i*.23))
        P=[[(x+u*w+k*h*.14*v,yy(x+u*w)-h*v-(notch*v*(1-abs(u))),k*5*v+math.sin(u*3+ph*6.28*(1-still))*1.4*v) for u in(-1,-.5,0,.5,1)] for v in(0,.33,.66,1)]
        S.sheet(P,.8,m)
        for u in(-.8,.8): S.bx((x+u*w,yy(x+u*w)+.6,1),(.9,2,1),PINE,.4)
    hang(-36,13,26,WHITE,0); hang(-8,9,20,RED,1); 
    hang(15,7,30,BLUE,2,notch=16); hang(38,12,17,CREAM,3)
    return S
def notice(n=3,flut=0,new=0):
    S=Obj()
    for x in(-24,24): S.rod((x,0,-1),(x,62,-1),2.6,OAK); S.turn((x,0,-1),[(0,0),(5,0),(4,3),(0,3)],STONE)
    S.bx((0,39,0),(26,18,2),tone(PINE,d=-.08,pat=planks(9,1,seam=.3)),.8)
    for x in(-1,1): S.cut((x*14,64,0),[(-16,-3),(16,-3),(16,0),(-16,0)],3,OAK,R=rz(-x*14))
    pp=((-13,43,8,10,4),(7,45,9,8,-5),(-2,29,10,6,2),(16,30,6,8,7))
    for i,(x,y,w,h,a) in enumerate(pp[:n]):
        with S.at((x,y+h,2.6),rz(a+(flut*5 if i%2 else -flut*4))):
            S.bx((0,-h,0),(w,h,.5),PAPER,.3,R=rx(-abs(flut)*14 if i==1 else 0))
            for r in range(int(h/2.6)-1): S.bx((-.6,-4.4-r*3.6,.9),(w*(.72 if (r+i)%3 else .5),.6,.3),tone(PAPER,d=-.5),.2)
            S.ball((0,-1.2,1.2),1.4,RED if i else BRASS)
    if new: S.ball((-13,54,4.6),2.6,BRASS); S.light((-13,54,8),'ffd070',20)
    return S
def water_wheel(a=0,stuck=0):
    """paddles sit every 30 degrees, so four drawings of 7.5 loop"""
    S=Obj(); R_=44; cy=38
    for z in(-9,9):
        S.hoop((0,cy,z),R_-6,2.2,OAK); S.hoop((0,cy,z),R_*.45,1.4,OAK)
        for i in range(6): t=math.radians(a+60*i); S.rod((0,cy,z),((R_-6)*math.cos(t),cy+(R_-6)*math.sin(t),z),1.7,OAK)
    for i in range(12):
        t=a+30*i; r_=math.radians(t); c=((R_-3)*math.cos(r_),cy+(R_-3)*math.sin(r_),0)
        S.bx(c,(5.6,1.6,12),tone(PINE,d=-.06,pat=planks(5,2)),.5,R=rz(t))
    S.turn((0,cy,-18),[(0,0),(4,0),(4,36),(0,36)],IRON,R=rx(90)); S.ball((0,cy,18),3.6,BRASS)
    for z in(-15,15):
        for s in(-1,1): S.rod((s*17,0,z),(0,cy,z),2.4,STONE)
    if not stuck:
        for k,x in enumerate((-30,-16,2,22,36)):
            f=(a/30*1.0+k*.37)%1; S.ball((x,2+f*7*(1 if k<2 else .4),12),(1.6,2.4,1.6),WATERL)
    else: S.rod((10,8,14),(48,52,14),3,DARK); S.path([(34,36,14),(46,36,14)],1.6,DARK)
    S.bx((0,.8,0),(42,.8,17),tone(WATER,d=-.22),.4)
    return S
def draw_well(d=0,turn=0,full=0):
    """a well you draw water from: d 0 bucket at the top .. 1 down the shaft"""
    S=Obj(); r=20; ST=tone(STONE,pat=ringblocks(9,7,seam=.28))
    S.turn((0,0,0),[(r-6,0),(r,0),(r,17),(r-6,17)],ST); S.turn((0,17,0),[(r-7,0),(r+1.6,0),(r+1.6,3),(r-7,3)],tone(STONE,d=.08))
    S.turn((0,8,0),[(0,0),(r-6,0),(r-6,.6),(0,.6)],VOID)
    for x in(-r-1,r+1): S.rod((x,0,0),(x,52,0),2.6,OAK)
    for s in(-1,1): S.bx((0,59,s*7),(r+9,1.6,9),tone(RED,d=-.1,pat=planks(6,0,seam=.35)),.5,R=rx(s*30))
    S.turn((-r-1,44,0),[(0,0),(2.2,0),(2.2,2*r+2),(0,2*r+2)],IRON,R=rz(-90))
    S.turn((-6,44,0),[(0,0),(4,0),(4,12),(0,12)],OAK,R=rz(-90))
    t=math.radians(turn); hx=r+6
    S.rod((hx,44,0),(hx,44+9*math.cos(t),9*math.sin(t)),1.4,IRON); S.ball((hx+2.4,44+9*math.cos(t),9*math.sin(t)),2.8,BRASS)
    by=30-24*d
    S.rod((0,44,4),(0,by+9,0),.7,ROPE)
    if d<.9:
        S.turn((0,by-2,0),[(0,0),(5,0),(6.2,8),(5.4,8),(4.4,1.4),(0,1.4)],tone(OAK,d=.04,pat=staves(10))); S.hoop((0,by+1,0),5.6,.6,IRON,R=rx(90)); S.hoop((0,by+9,0),3.6,.5,IRON)
        if full: S.turn((0,by+4.6,0),[(0,0),(5.2,0),(5.2,.8),(0,.8)],WATERL)
    return S
def pump(p=0,water=0,t=0):
    S=Obj()
    S.bx((8,2,0),(20,2,12),STONE,.8)
    S.turn((-4,4,0),[(0,0),(6,0),(6,4),(4.4,6),(4.4,34),(5.6,36),(5.6,42),(0,45)],IRON)
    S.path([(-4,30,2),(8,31,4),(13,26,4)],2.4,IRON); 
    with S.at((-4,42,0),rz(-24+p*48)):
        S.rod((0,0,0),(-20,6,0),1.5,IRON); S.ball((-21,6.4,0),3.6,BRASS)
    S.ball((-4,42,4),2.2,BRASSD)
    S.turn((14,4,4),[(0,0),(6,0),(7.4,10),(6.4,10),(5.2,1.4),(0,1.4)],tone(OAK,pat=staves(11))); S.hoop((14,8,4),6.6,.7,IRON,R=rx(90))
    if water:
        S.turn((14,11,4),[(0,0),(6,0),(6,.8),(0,.8)],WATERL if water>1 else WATER)
        for i in range(4): y=24-((i*3.6+t*1.8)%14); S.ball((13.4,y,4),(1.3,2.2,1.3),WATERL)
    return S
def awning(o=1,ph=0,goods=1,lamp=0,col=0):
    """market stall. o 0 rolled up .. 1 open"""
    S=Obj(); w=44
    for x in(-w,w):
        S.rod((x,0,-8),(x,108,-8),2.2,OAK); S.rod((x,0,16),(x,3,16),2,OAK)
    with S.on('front'): stall_front(S,o,ph,goods,col,w)
    return S
def stall_front(S,o,ph,goods,col,w):
    S.bx((0,15,6),(w,12,11),tone(PINE,pat=planks(9,1,seam=.28)),.8); S.bx((0,28,7),(w+2,1.4,13),OAK,.5)
    m=(RED,TEAL,PLUM)[col]; z0,y0=-9,109
    L=3+o*31
    def pt(u,v,drop=0):
        x=u*(w+4); z=z0+L*v*.97; y=y0-L*v*.34+math.sin(pi*v)*2.4*o-drop
        y+=math.sin(2*pi*(u*1.6-ph))*1.4*v*o
        return (x,y,z)
    n=8
    for i in range(n):
        u0=-1+2*i/n; u1=-1+2*(i+1)/n; mm=m if i%2==0 else CREAM
        S.sheet([[pt(u,v) for u in(u0,(u0+u1)/2,u1)] for v in(0,.33,.66,1)],.9,mm)
        if o>.3:
            k=math.sin(2*pi*(ph-i*.21))*1.2
            a,b,c=pt(u0,1),pt(u1,1),pt((u0+u1)/2,1,6.6*o)
            S.sheet([[a,pt((u0+u1)/2,1),b],[(a[0],a[1]-3*o,a[2]+k*.5),(c[0],c[1],c[2]+k),(b[0],b[1]-3*o,b[2]+k*.5)]],.8,mm)
    S.turn((-w-5,y0+1,z0),[(0,0),(3 if o>.5 else 5,0),(3 if o>.5 else 5,2*w+10),(0,2*w+10)],OAK,R=rz(-90))
    for x in(-w-6,w+6): S.ball((x,y0+1,z0),2.4,BRASS)
    if goods:
        for i,(x,mm) in enumerate(((-30,APPLE_),(-20,APPLE_),(-25,APPLE_))): S.ball((x,32+(4.4 if i==2 else 0),10),4,mm)
        for x in(-6,3): S.ball((x,32,11),(5,3.4,4),GOLDC)
        for x,mm in((16,TEAL),(24,PLUM),(32,GREEN)): S.turn((x,29,9),[(0,0),(3.4,0),(3.8,4),(1.6,7),(1.6,9.6),(0,9.6)],mm); S.turn((x,38.4,9),[(0,0),(1.8,0),(1.8,1.4),(0,1.4)],BRASSD)
    else:
        S.sheet([[(x,30.4,-3),(x,30.6,8),(x,30,19),(x,22,21)] for x in np.linspace(-w,w,6)],.9,tone(ROPE,d=-.2))
APPLE_=Mat('4a0f14 8a1d1c c23a26 e8692f ffb45c',gloss=.4,bias=.08)
