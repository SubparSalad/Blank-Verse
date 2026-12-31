from okit import *
"""Doors, gates and the save well. Rule for doors: the lamp beside or above it burns when you can go in, and is out when it is locked."""
_O='22130f 40241a 633a24 875530 ab7541 c9975b'; _ST='3a3440 5d5560 837a7e a89e98 c9bfb0 e6dcc6'; _VR='1c2429 33404a 50606a 74868a 9caca6 c6cfbf'; _TE='0c2a30 164c52 247478 409f9a 7cc8b6'
WARM=Mat('2a140f 4a2415 78401d a8642b',gain=.5,bias=.18); STEPS=Mat(_ST,bias=.02); PLAST=Mat('6e5344 a5866a d2b48e ecd8b4 fff3d8',bias=.02)
def archpts(w,h,rise,n=12): return [(-w,0),(w,0)]+[(w*math.cos(a),h-rise+rise*math.sin(a)) for a in np.linspace(0,pi,n)]
def surround(S,w,h,rise,t,d,m,z=0):
    """an upside-down U: the frame a door hangs in"""
    o=[(w+t,0)]+[((w+t)*math.cos(a),h-rise+(rise+t)*math.sin(a)) for a in np.linspace(0,pi,14)]+[(-w-t,0),(-w,0)]+[(w*math.cos(a),h-rise+rise*math.sin(a)) for a in np.linspace(pi,0,14)]+[(w,0)]
    S.cut((0,0,z),o,d,m)
def lampbox(S,c,lamp,k=1.5,arm=1,sway=0,side=1):
    if arm: S.path([(c[0]-side*4,c[1]+7*k,c[2]-4),(c[0]-side*4,c[1]+9.4*k,c[2]-2),(c[0],c[1]+9.4*k,c[2])],.8,IRON)
    with S.at((c[0],c[1]+9*k,c[2]),rz(sway)): lantern(S,(0,-7.6*k,0),lamp,k,m=LCAP)
LCAP=Mat('1c1210 3d2514 6b4720 94692c b8893e',gloss=.1,bias=-.02)
def dark(S,w,h,rise,warm=0,z=-6):
    S.cut((0,0,z),archpts(w,h,rise),.5,VOID)
    if warm: S.cut((0,0,z+.8),[(-w*.7,0),(w*.7,0),(w*.45,h*.42),(-w*.45,h*.42)],.4,WARM)
def house(o=0,lamp=1,jolt=0,sway=0,boards=0,col=_TE,fall=0):
    S=Obj(); w,h=21,92; P=Mat(col,bias=.0,pat=planks(7)); 
    surround(S,w,h,16,5,4,Mat(_O,bias=.02,pat=planks(9,1,seam=.12))); S.bx((0,-1,6),(w+9,2.2,8),STONEB); dark(S,w,h,16,o>.3)
    with S.at((-w+1,1,1.5),ry(-o*104)):
        with S.at((w-1+jolt,0,0)):
            S.cut((0,0,0),archpts(w-.8,h-1.4,15.4),1.3,P)
            for y in(16,62): S.cut((-3,y,1.7),[(-w+4,-2.2),(8,-2.2),(14,0),(8,2.2),(-w+4,2.2)],.5,IRON)
            S.hoop((w-6,40,3),2.6,.8,BRASS); S.ball((w-6,43,2.4),1.6,BRASS); S.bx((w-6,33,1.7),(2,2.6,.4),BRASSD)
            S.cut((0,72,1.4),disc(6.4,16),.5,BRASSD); S.cut((0,72,1.8),disc(5,16),.5,LIT1 if lamp else GLASS0); S.bx((0,72,2.4),(5,.5,.4),BRASSD); S.bx((0,72,2.4),(.5,5,.4),BRASSD)
    lampbox(S,(w+15,62,6),lamp,1.5,sway=sway); S.bx((w+9,76,1),(3,4,2),IRON)
    if boards:
        for i,(y,a) in enumerate(((24,9),(46,-7),(68,12))):
            if i<boards: 
                f=fall*(1+i*.3); S.bx((f*3,y-f*(y-3)*.5,9+f*6),(w+8,3.6,1.0),PINEV if 0 else Mat('3a2217 66402a 946540 bb8a58 d9b27c f0d5a2',pat=planks(30,0,grain=.1)),R=rz(a+f*22)); [S.ball((s*(w+4)+f*3,y+s*(w+4)*math.tan(math.radians(a))-f*(y-3)*.5,10.6+f*6),.9,IRON) for s in(-1,1)]
    if lamp: S.light((w+15,62,8),'ffb450',int(70*lamp))
    return S
def shop(o=0,lamp=1,jolt=0,ring=0):
    """glazed shop door with a striped blind and a little bell on a spring that the door knocks"""
    S=Obj(); w,h=21,90; R_=Mat('3c0f17 6b1a20 9f2c27 c9472f e57850',bias=0,pat=planks(8))
    S.cut((0,0,0),[(w+5,0),(w+5,h+5),(-w-5,h+5),(-w-5,0),(-w,0),(-w,h),(w,h),(w,0)],4,Mat(_O,bias=.04,pat=planks(9,1,seam=.12))); S.bx((0,-1,6),(w+8,2.2,8),STONEB); S.cut((0,0,-6),rect(w,h/2,0,h/2),.5,VOID)
    if o>.3: S.cut((0,0,-5),[(-w*.8,0),(w*.8,0),(w*.6,h*.6),(-w*.6,h*.6)],.4,WARM)
    with S.at((-w+1,1,1.5),ry(-o*100)):
        with S.at((w-1+jolt,0,0)):
            q=w-1.4; S.bx((0,15,0),(q,15,1.3),R_); S.bx((0,h-5,0),(q,4,1.3),R_); [S.bx((s*(q-2.4),h/2,0),(2.4,h/2-1,1.3),R_) for s in(-1,1)]
            S.bx((0,55,0),(q-4,26,.5),LIT1 if lamp else GLASS0); S.bx((0,55,.8),(.7,26,.6),R_); [S.bx((0,y,.8),(q-4,.7,.6),R_) for y in(46,64)]
            S.cut((0,38,1.8),[(-7,0),(7,0),(7,7),(-7,7)],.5,CREAM); S.path([(-5,45,1.9),(0,49,1.6),(5,45,1.9)],.4,ROPE)
            S.rod((w-6,34,2),(w-6,34,5),.9,BRASSD); S.ball((w-6,34,5.4),2.2,BRASS)
    # blind
    P=[[(x,h+14-j*4.2,3+j*4.4) for x in np.linspace(-w-10,w+10,9)] for j in range(4)]; S.sheet(P,.7,Mat('6e5344 a5866a d2b48e ecd8b4 fff3d8',bias=.05,pat=lambda l,loc,n,info:(l,[((np.floor(loc[:,0]*7+.0)%2)>0,RED)]))); 
    for i in range(7): S.cut((-w-10+(i+.5)*(2*w+20)/7,h+1.4,16.6),arc(0,0,(2*w+20)/14,180,360,8),.5,RED if i%2 else CREAM)
    with S.at((w-7,h-3,7),rz(ring)): bell(S,(0,-1,0),.85,m=BRASS,clap=-ring*1.4)
    S.path([(w-7,h+1,3),(w-7,h-1,7)],.6,IRON)
    if lamp: S.light((0,55,4),'ffc070',60)
    return S
def inn(o=0,lamp=1,jolt=0,sway=0):
    S=Obj(); w,h=32,98; P=Mat('27130f 4a2617 744022 9c6034 c08a55',bias=0,pat=planks(8)); r=20
    surround(S,w,h,r,6,5,Mat(_ST,bias=.0,pat=blocks(40,11,seam=.24))); S.bx((0,-1,8),(w+10,2.2,10),STONEB); S.cut((0,h+3,5.6),[(-5,-4),(5,-4),(6.4,6),(-6.4,6)],1.4,STEPS); dark(S,w,h,r,o>.25)
    for s in(-1,1):
        with S.at((s*(w-1),1,1.5),ry(s*o*106)):
            with S.at((-s*(w-1)+jolt*s*.6,0,0)):
                q=[(0,0),(s*(w-1),0)]+[(s*(w-1)*math.cos(a),h-r-1+(r-1)*math.sin(a)) for a in np.linspace(0,pi/2,8)]; S.cut((s*.4,0,0),q,1.4,P)
                win=[(s*7,54),(s*24,54),(s*24,74),(s*17,84),(s*7,87)]; S.cut((0,0,1.4),win,.5,BRASSD); S.cut((s*15.5*.12,69*.12,1.9),[(x*.88,y*.88) for x,y in win],.5,LIT1 if lamp else GLASS0); S.bx((s*15.5,69,2.4),(.5,14,.4),BRASSD); S.bx((s*15.5,67,2.4),(8,.5,.4),BRASSD)
                S.cut((s*15.5,28,1.4),rect(9,16),.5,Mat('27130f 4a2617 744022 9c6034 c08a55',bias=.08)); [S.bx((s*(w-7),y,1.8),(6,1.7,.5),IRON) for y in(12,46)]
                S.rod((s*4,34,3.6),(s*4,48,3.6),1.1,BRASS); [S.ball((s*4,y,3),1.5,BRASS) for y in(34,48)]
    for s in(-1,1): lampbox(S,(s*(w+16),60,6),lamp,1.6,sway=sway,side=s); S.bx((s*(w+11),75,1),(3,4,2),IRON); S.light((s*(w+16),62,8),'ffb450',70) if lamp else None
    return S
def slab(o=0,lamp=1,shake=0):
    """dungeon door: one carved slab that sinks into the floor. The ring in the middle is what you push"""
    S=Obj(); w,h=26,96; F=Mat(_ST,bias=-.02,pat=blocks(15,12,seam=.25)); D=Mat(_ST,bias=.05,pat=rough(.08,.35))
    for s in(-1,1): S.bx((s*(w+7),h/2+2,-2),(7,h/2+2,8),F,1)
    S.bx((0,h+9,-2),(w+16,6,9),Mat(_ST,bias=.03,pat=blocks(26,20,seam=.25)),1); S.cut((0,h+9,7.4),disc(4,12),.6,BRASS if lamp else BRASSD); S.cut((0,0,-9),rect(w,h/2,0,h/2),.5,VOID); S.bx((0,-1,2),(w+16,2.4,9),STONEB)
    dy=-o*(h+4); y0=max(0,-dy)
    if y0<h-2:
        Y=lambda y:y+dy
        top=Y(h); S.bx((shake,(top+1)/2,-3),(w-.6,(top-1)/2,2.2),D,.6)
        def seen(y,r): return Y(y)-r>1.4
        if seen(54,15): S.hoop((shake,Y(54),-.4),14,1.3,D); S.hoop((shake,Y(54),0),6,1.6,BRASS); S.cut((shake,Y(54),-.6),disc(5,14),.6,LIT if lamp==2 else BRASSD)
        for a in range(0,360,45):
            c,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); 
            if seen(54+s_*19,1): S.rod((shake+c*17,Y(54+s_*17),-.6),(shake+c*21,Y(54+s_*21),-.6),1.0,STONE)
        for y in(12,88):
            if seen(y,2): S.bx((shake,Y(y),-.8),(w-4,1.1,.6),STONE)
    S.bx((0,.9,-3),(w,.5,3.4),IROND)
    if lamp==2: S.light((0,54+dy,3),'ffb450',50)
    return S
def portcullis(o=0,shake=0):
    S=Obj(); w,h=30,92; F=Mat(_ST,bias=-.02,pat=blocks(15,12,seam=.25))
    for s in(-1,1): S.bx((s*(w+7),h/2+2,-2),(7,h/2+2,8),F,1)
    S.bx((0,h+12,-2),(w+16,9,9),Mat(_ST,bias=.02,pat=blocks(15,12,seam=.25)),1); S.cut((0,0,-9),rect(w,h/2,0,h/2),.5,VOID) if 0 else None
    lift=o*(h-12); 
    for x in np.linspace(-w+5,w-5,6): 
        a=6+lift; b=h+3
        if a<b: S.rod((x+shake,a,-2),(x+shake,b,-2),1.35,IRON)
        if a-6<h+2: S.rod((x+shake,a,-2),(x+shake,a-6,-2),1.35,IRON,.2)
    for y in np.arange(18,h+2,16):
        if y+lift<h+3: S.bx((shake,y+lift,-1.4),(w-1,1.4,1.2),IRON); [S.ball((x+shake,y+lift,.2),1.3,IRONL) for x in np.linspace(-w+5,w-5,6)]
    chain(S,(-w-7,h+4,7.6),(-w-7,38+0*lift,7.6)); S.bx((-w-7,34-0,8),(3,4.4,2.4),BRASS,1); S.hoop((-w-7,h+6,7.6),3,1.2,IRON,R=ry(90)); S.bx((0,-1,2),(w+16,2.4,9),STONEB)
    return S
IRONL=Mat('2a2a31 42434d 6b6c78 9b9da6 d0d2d4',gloss=.3)
def chain(S,a,b,m=IRON,sag=0,r=1.5,w=.65):
    a,b=A(*a),A(*b); L=np.linalg.norm(b-a); n=max(2,int(L/2.9)); u=nrm(b-a); ref=A(0,1,0) if abs(u[1])<.8 else A(1,0,0)
    for i in range(n+1):
        t=i/n; c=a+(b-a)*t+A(0,-4*sag*t*(1-t),0); S.hoop(c,r*.72,w,m,R=frame(u,ref) if i%2 else frame(u,A(0,.2,1)),e=1.5)
def garden(o=0,jolt=0):
    S=Obj(); w=20; W_=Mat('6d6672 a39da2 d3ced0 f3f0ec ffffff',bias=.0,pat=planks(40,0,grain=.05))
    for s in(-1,1): S.bx((s*(w+4),22,0),(3.2,22,3.2),STONEB,.6); S.turn((s*(w+4),44,0),[(0,0),(4.6,0),(4.6,2),(2.4,4),(0,7)],STONE); 
    with S.at((-w,3,0),ry(-o*92)):
        with S.at((w,0,0)):
            for i in range(6): x=-w+3.6+i*(2*w-7.2)/5; yy=26+7*math.sin(pi*(i+.5)/6); S.cut((x,0,0),[(-2.1,0),(2.1,0),(2.1,yy),(0,yy+3.4),(-2.1,yy)],.7,W_)
            for y in(6,22): S.bx((0,y,-1.4),(w-1.4,1.7,.8),W_)
            S.bx((0,14,-1.4),(w-2,1.5,.7),W_,R=rz(24)); S.ball((w-4,22,2),1.7,BRASS); S.bx((w-3,19,1.2),(2.4,1,.7),BRASS); [S.bx((-w+4,y,1),(4,1.2,.6),IRON) for y in(6,22)]
    return S
def clipx(P,lim):
    out=[]
    for i,(x,y) in enumerate(P):
        px,py=P[i-1]
        if (x<=lim)!=(px<=lim): t=(lim-px)/(x-px); out.append((lim,py+(y-py)*t))
        if x<=lim: out.append((x,y))
    return out if len(out)>2 else [(lim,0),(lim+.1,0),(lim,.1)]
def hatch(o=0,turn=0,lamp=1,shake=0):
    """machine door: a round plate that rolls away behind the wall"""
    S=Obj(); w,H=44,104; r=34; cy=42; C_=Mat(_VR,bias=-.02,pat=both(rough(.08,.22),lambda l,loc,n,info:l-.24*((np.abs(loc[:,1]-70)<.6)|(np.abs(loc[:,0])>40.5)*(np.abs(loc[:,0])<41.4)))); D_=Mat('24160f 4a2e16 74501f 9d7230 c29a4c d9b86c',gloss=.12,bias=-.03,pat=rough(.09,.3))
    hole=[(r*math.cos(a),cy+r*math.sin(a)) for a in np.linspace(-pi/2+.62,3*pi/2-.62,36)]; fy=hole[0][1]
    S.cut((0,0,0),[(w,0),(w,H-9),(w-9,H),(-w+9,H),(-w,H-9),(-w,0),(hole[-1][0],0)]+hole[::-1]+[(hole[0][0],0)],2.2,C_); S.cut((0,cy,-9),disc(r+1,30),.5,VOID)
    for i in range(16):
        a=-pi/2+.7+i*(2*pi-1.4)/15; S.ball(((r+3.6)*math.cos(a),cy+(r+3.6)*math.sin(a),2.6),1.4,BRASSD)
    S.path([(x*1.01,cy+(y-cy)*1.01,2.6) for x,y in hole],1.3,BRASS)
    if o<1:
        x=o*2*r*.98+shake; lim=w-2.5
        P=clipx(disc(r-.6,36,x,0),lim)
        S.cut((0,cy,-4),P,1.6,D_); ang=turn-math.degrees(x/r)
        for k,a_ in enumerate(np.linspace(0,2*pi,7)[:-1]):
            q0=(x+13*math.cos(a_),13*math.sin(a_)); q1=(x+(r-6)*math.cos(a_),(r-6)*math.sin(a_))
            if max(q0[0],q1[0])<lim: S.rod((q0[0],cy+q0[1],-2.2),(q1[0],cy+q1[1],-2.2),1.3,BRASSD)
        if x+10<lim:
            with S.at((x,cy,-1),rz(ang)): S.hoop((0,0,1),10,1.5,BRASS); [S.rod((0,0,1),(10*math.cos(a),10*math.sin(a),1),1.1,BRASS) for a in np.linspace(0,2*pi,4)[:-1]]; S.ball((0,0,1.4),3,BRASS); S.ball((0,10,1.6),2,RED)
    S.bx((0,7,1),(21,7,1.6),C_,.6); S.bx((0,13.6,1.8),(21,1.2,1.2),BRASSD)
    S.bx((0,-1,3),(w+3,2,8),Mat(_VR,pat=planks(6)))
    for s in(-1,1): S.ball((s*(w-9),H-12,4),(4,4.6,4),LIT if lamp else GLASS0); S.hoop((s*(w-9),H-12,2.6),5,1.0,BRASSD); S.light((s*(w-9),H-12,5),'ffb450',44) if lamp else None
    return S
def lampdoor(n=0,o=0,shake=0):
    """three lamps to light somewhere else; each one shows here. With all three the leaves part"""
    S=Obj(); w,h=30,90; F=Mat('1b1e2c 2e3346 484f66 69718a 8f97aa',bias=.05,pat=blocks(16,12,seam=.25)); L_=Mat('132a2b 23484a 3a6d69 5c948a 8cbcab c4dfc9',bias=-.04,pat=rough(.08,.3))
    for s in(-1,1): S.bx((s*(w+8),h/2+2,-2),(8,h/2+2,8),F,1)
    S.cut((0,h+3,-2),[(-w-19,0),(w+19,0),(w+19,10),(w+6,22),(-w-6,22),(-w-19,10)],8,F); S.cut((0,0,-10),rect(w,h/2,0,h/2),.5,VOID); S.bx((0,-1,2),(w+18,2.4,9),Mat('1b1e2c 2e3346 484f66 69718a 8f97aa',pat=blocks(16,8)))
    for s in(-1,1):
        x=s*o*w*.93; a=max(0,abs(x)+.4); b=w
        if a<b-1:
            S.bx((s*(a+b)/2+shake,h/2,-4),((b-a)/2,h/2,1.6),L_,.4); [S.bx((s*(a+b)/2+shake,y,-2.2),((b-a)/2,1.4,.5),BRASSD) for y in(8,45,82)]
            S.rod((s*(a+2.2)+shake,36,-1.4),(s*(a+2.2)+shake,54,-1.4),1.3,BRASS)
            for y in(20,32,58,70): 
                if b-a>16: S.cut((s*(a+16)+shake,y,-2.2),[(0,4),(4,0),(0,-4),(-4,0)],.6,VERD)
    for i,x in enumerate((-20,0,20)):
        on=i<n; S.hoop((x,h+13+(3 if x==0 else 0),7),5.4,1.2,BRASS); S.ball((x,h+13+(3 if x==0 else 0),6.4),(4.6,4.6,2.6),LIT if on else GLASS0)
        if on: S.light((x,h+13,9),'ffb450',46)
    return S
def scrap(o=0,jolt=0,lamp=1):
    """a door made of whatever the sea brought: ship plate, half a table, somebody's sign. It goes up on a rope, and the bucket comes down"""
    S=Obj(); w,h=23,84; T_=Mat(_O,bias=.0,pat=planks(8,1,seam=.15))
    for s in(-1,1): S.bx((s*(w+4),h/2+6,0),(3.6,h/2+6,3.6),T_,.6)
    S.bx((0,h+13,0),(w+16,3.4,3.8),Mat(_O,bias=.04,pat=planks(80,0)),.6,R=rz(1.6)); S.cut((0,0,-6),rect(w+1,h/2+4,0,h/2+4),.5,VOID); S.bx((0,-1,3),(w+8,2,7),OAKP)
    up=o*(h-14)
    clip=h+8
    with S.at((jolt,up,2+0),I):
        def pc(x,y,a,b,m,z=0,rr=0):
            top=min(y+b,clip-up); 
            if top-(y-b)>1: S.bx((x,(top+y-b)/2,z),(a,(top-y+b)/2,.9),m,.4,R=rz(rr))
        pc(-11,20,11.4,20,RUST); pc(11,17,11.4,17,PINEV); pc(0,54,22.6,14.6,Mat(_VR,pat=rough(.09,.3))); pc(9,74,13.6,9.6,Mat('5a2f12 8e5417 c08224 e3ae42 f7d47c',bias=-.04,pat=planks(9,1,seam=.2))); pc(-13,76,9.6,8,OAKP); pc(11,36.6,11.4,3,CREAM,.4)
        if 50+up<clip-4: S.cut((-9,56,1.4),disc(5.4,16),.5,BRASSD); S.cut((-9,56,1.9),disc(4,14),.5,LIT1 if lamp else GLASS0)
        for x,y in((-20,38),(-2.6,38),(-20,3),(20,43),(-20,43),(20,66),(2,3),(20,3)):
            if y+up<clip-2: S.ball((x,y,1.3),1.1,IRONL)
        S.bx((0,1.4,1.6),(9,1.5,1),BRASS)
    S.hoop((w+12,h+13,4),4.2,1.3,IRON); S.ball((w+12,h+13,4),1.7,BRASSD)
    S.path([(0,h+17,1),(w+12,h+17.4,4)],.7,ROPE); yb=h-10-o*(h-30); S.path([(w+16,h+13,4),(w+16,yb+12,4)],.7,ROPE)
    with S.at((w+16,yb,4),rz(jolt*4)):
        S.turn((0,0,0),[(0,-1),(4.6,-1),(6.2,9),(5.4,9),(4.2,0),(0,0)],Mat('15151b 292a32 42434d 60616b 84858c adaeb0',gloss=.2)); S.path([(-5.8,9,0),(0,13,0),(5.8,9,0)],.5,IRON); [S.ball((x,8.4,z),(2.2,1.6,2.2),RUST if x<0 else IRONL) for x,z in((-2.4,1),(2,1.6),(.4,-2))]
    return S
def trap(o=0,jolt=0):
    """trapdoor in the floor with the top of a ladder"""
    S=Obj(); w,d=22,17; F=Mat(_O,bias=.06,pat=planks(7))
    for s in(-1,1): S.bx((s*(w+2.4),.8,0),(2.4,1.2,d+4.6),OAK); S.bx((0,.8,s*(d+2.4)),(w+4.6,1.2,2.4),OAK)
    S.bx((0,.1,0),(w,.4,d),VOID)
    if o>.2: 
        for x in(-6,6): S.rod((x,.6,-d+3),(x,17,-d+1),1.2,PINE)
        S.rod((-6,8,-d+2),(6,8,-d+2),1,PINE); S.rod((-6,14,-d+1.4),(6,14,-d+1.4),1,PINE)
    with S.at((0,1.6,-d-.4),rx(-o*112)):
        with S.at((0,0,d+.4)):
            S.cut((jolt,.6,0),rect(w-.4,d-.2),.8,F,R=rx(-90)); [S.bx((jolt+x,1.8,0),(1.7,.6,d-1),IRON) for x in(-13,13)]; S.hoop((jolt,2.2,d-6),3.4,.9,BRASS,R=rx(-78)); S.bx((jolt,1.8,d-9.4),(2.4,.6,1.4),BRASSD)
    return S
RIM=8
def well(lamp=1,glow=0,studs=0,t=0,sway=0,cold=0):
    """the save point: an old stone well with a lamp over it. glow 0 dark water .. 2 bright; studs: how many of the eight brass studs in the rim have lit"""
    S=Obj(); ST=Mat(_ST,bias=.03,pat=ringblocks(8,8,seam=.26)); r=25
    S.turn((0,0,0),[(0,0),(r+5,0),(r+5.6,1.2),(r+4.6,3),(r+1,3.4),(0,3.4)],Mat(_ST,bias=-.03,pat=ringblocks(11,20,seam=.2)))
    S.turn((0,0,0),[(r-7,2),(r+.4,2),(r,19),(r-7,19)],ST); S.turn((0,19,0),[(r-8,0),(r+2.4,0),(r+2.8,1.4),(r+2.2,4),(r-7.6,4)],Mat(_ST,bias=.08,pat=ringblocks(8,30,seam=.24,off=8)))
    DEEP=Mat('081722 0e2430 133445 1b4757 27606c',gain=.4); MID=Mat('184c5e 246a78 3a909c 62bcc0 9ce4de',gain=.5,bias=.1); HI=Mat('2c7a86 46a6b0 74cdd0 a4ecec d4fbf4',gain=.4,bias=.15)
    S.turn((0,18.4,0),[(0,0),(r-7,0),(r-7,.6),(0,.6)],(VOID if cold else DEEP if glow==0 else MID if glow==1 else HI))
    if not cold:
        for i,(rr,z) in enumerate((((5+t*3.2)%14,1),((12+t*3.2)%14,-1))): S.hoop((0,19.2,0),max(1.2,rr),.45,(MID if lamp else Mat('133445 1b4757 27606c',gain=.3)) if glow==0 else HI if glow==1 else Mat('d4fbf4 ffffff',gain=.2),R=rx(90))
    for i in range(RIM):
        a=math.radians(90+i*360/RIM); on=i<studs; S.ball(((r-2.6)*math.cos(a),24.6 if on else 23,(r-2.6)*math.sin(a)),(3.2,3.1,3.2) if on else (2.9,2.0,2.9),Mat('2c7a86 62c8d0 a4ecec ffffff',gain=.9,bias=.3) if on else BRASSD)
        if on: S.light(((r-2.6)*math.cos(a),24,(r-2.6)*math.sin(a)),'9fe8ee',16)
    # iron arch from side to side with the lamp
    P=[(-r+1,4,0),(-r+1,46,0)]+[((r-1)*math.cos(a),46+20*math.sin(a),0) for a in np.linspace(pi,0,12)]+[(r-1,46,0),(r-1,4,0)]
    if cold: P=P[:8]; 
    S.path(P,1.7,IRON); [S.turn((s*(r-1),3.4,0),[(0,0),(4,0),(4,2),(2.6,4),(0,4)],IRON) for s in(-1,1)]
    if cold:
        S.path([(r-1,4,0),(r-1,20,0),(r+3,33,3)],1.7,IRON); [S.bx((x,24.4,z),(27,1.3,4.6),PINEP if 0 else Mat('3a2217 66402a 946540 bb8a58 d9b27c f0d5a2',bias=-.06,pat=planks(60,0,grain=.1)),R=ry(a)) for x,z,a in((0,-7,5),(1,5,-7))]
        lantern(S,(r+13,7,14),0,1.9,R=rz(74),m=LCAP)
    else:
        for s in(-1,1): S.path([(s*(r-2),44,0),(s*(r-9),50,0),(s*(r-12),56,0)],.9,IRON)
        S.path([(0,66,0),(0,61,0)],.8,IRON)
        with S.at((0,62,0),rz(sway)): lantern(S,(0,-14,0),lamp,2.2,m=LCAP)
        # bucket on the rim and its rope
        S.path([(r-2,40,1.6),(r-3,30,6),(r-5,25,11)],.7,ROPE); S.turn((r-5,23.4,12),[(0,0),(3.8,0),(4.8,7),(4,7),(3.2,1),(0,1)],Mat(_O,bias=.05,pat=staves(9))); S.hoop((r-5,25.4,12),4.3,.6,BRASSD,R=rx(90)); S.hoop((r-5,29,12),4.8,.5,BRASSD,R=rx(90))
        if glow: S.light((0,14,0),'7fdfe6',30+glow*22)
    return S
if __name__=='__main__':
    B=dict(size=(200,190),foot=(100,34))
    look([(house,{},0),(house,dict(o=.5),0),(house,dict(o=1),0),(house,dict(lamp=0,boards=3),0),(shop,{},0),(shop,dict(o=.6,ring=24),0),(inn,{},0),(inn,dict(o=.5),0),(inn,dict(o=1),0),(slab,{},0),(slab,dict(o=.45,lamp=2),0),(portcullis,{},0),(portcullis,dict(o=.6),0),(garden,{},0)],'scratch/w/out/d1.png',cols=7,k=2,**B)
    look([(garden,dict(o=.8),0),(hatch,{},0),(hatch,dict(o=.4,turn=90),0),(hatch,dict(o=1),0),(lampdoor,dict(n=1),0),(lampdoor,dict(n=3,o=.5),0),(scrap,{},0),(scrap,dict(o=.6),0),(trap,{},0),(trap,dict(o=1),0),(well,dict(lamp=0),0),(well,dict(glow=1,t=1),0),(well,dict(glow=2,studs=5,t=2),0),(well,dict(cold=1),0)],'scratch/w/out/d2.png',cols=7,k=2,**B)
