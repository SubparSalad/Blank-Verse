"""Object kit: everything in a town or dungeon that moves or is used and is not alive.
Built on a copy of the heroes' renderer, so size, light, tones and outline match. One unit is one game pixel, y up, front of the object is +z.
House rules for objects:  1 polished brass is the part you touch   2 a burning lamp means there is still something here   3 the lamp goes out when it is done"""
from core import *; from contextlib import contextmanager
PITCH=20; I=np.eye(3); pi=math.pi
V=lambda yaw=0,pitch=PITCH: rx(pitch)@ry(yaw)
def rnd(*a):  # steady noise for a place
    x=math.sin(sum(v*w for v,w in zip(a,(12.9898,78.233,37.719,9.151))))*43758.5453; return x-math.floor(x)
def nz(u,v,s=0): return np.modf(np.abs(np.sin(np.floor(u)*12.9898+np.floor(v)*78.233+s*37.7)*43758.5453))[0]
def tone(m,d=0,**k): n=Mat('000000'); n.r,n.gloss,n.pat,n.bias,n.gain=m.r,m.gloss,m.pat,m.bias+d,m.gain; [setattr(n,a,b) for a,b in k.items()]; return n
# ---- patterns (loc is the part's own x,y,z in pixels)
def planks(w=5,ax=0,seam=.30,grain=.05,off=0,end=None):
    def f(l,loc,n,info):
        a=loc[:,ax]+off; b=loc[:,1-ax]; q=np.modf(np.abs(a+500*w)/w)[0]; i=np.floor((a+500*w)/w)
        return l-seam*(q<.9/w)+(np.modf(np.abs(np.sin(i*12.99)*43758.5))[0]-.5)*.14+grain*np.sin(b*.55+i*2.1+np.sin(a*2.2+i)*1.2)
    return f
def blocks(w=12,h=8,seam=.3,ax=0,off=0,var=.16):
    def f(l,loc,n,info):
        y=loc[:,1]+400*h+off; r=np.floor(y/h); a=np.where(np.abs(n[:,0])>5,loc[:,2],loc[:,ax])+400*w+(r%2)*w/2; q=np.modf(a/w)[0]*w; t=np.modf(y/h)[0]*h; i=np.floor(a/w)
        return l-seam*((q<1)|(t<1))+(nz(i,r)-.5)*var
    return f
def ringblocks(n=12,h=7,seam=.3,off=0,var=.16):
    def f(l,loc,N,info):
        y=loc[:,1]+400*h+off; r=np.floor(y/h); a=(np.arctan2(loc[:,2],loc[:,0])/(2*pi)+1)*n+(r%2)*.5; q=np.modf(a)[0]; t=np.modf(y/h)[0]*h; i=np.floor(a)%n
        return l-seam*((q<.09)|(t<1))+(nz(i,r)-.5)*var
    return f
def staves(n=14,seam=.28):
    def f(l,loc,N,info):
        a=(np.arctan2(loc[:,2],loc[:,0])/(2*pi)+1)*n; q=np.modf(a)[0]; i=np.floor(a)%n; return l-seam*(q<.12)+(nz(i,i)-.5)*.13
    return f
def stripes(m2,w=8,ax=0,off=0): return lambda l,loc,n,info:(l,[((np.floor((loc[:,ax]+off+400*w)/w)%2)>0,m2)])
def ustripes(m2,k=6): return lambda l,loc,n,info:(l,[((np.floor(loc[:,0]*k)%2)>0,m2)])
def rough(a=.10,s=.45,sd=0): return lambda l,loc,n,info: l+a*np.sin(loc[:,0]*s+sd+2.1*np.sin(loc[:,1]*s*.8+sd))*np.cos(loc[:,2]*s*1.1+loc[:,1]*s*.5+sd)*1.3
def both(*F):
    def f(l,loc,n,info):
        sw=[]
        for g in F:
            r=g(l,loc,n,info)
            if isinstance(r,tuple): l=r[0]; sw+=r[1]
            else: l=r
        return (l,sw) if sw else l
    return f
# ---- colours, dark to light
_OAK='22130f 40241a 633a24 875530 ab7541 c9975b'; _PINE='3a2217 66402a 946540 bb8a58 d9b27c f0d5a2'; _DARK='170f10 2c1c19 47302a 63463a 806050'
_BRASS='38200f 6b4216 9f6f22 cf9c34 f0c95c fff0b4'; _IRON='15151b 292a32 42434d 60616b 84858c adaeb0'; _STONE='3a3440 5d5560 837a7e a89e98 c9bfb0 e6dcc6'
_VERD='132a2b 23484a 3a6d69 5c948a 8cbcab c4dfc9'; _CLAY='46201a 74382a a2553a c57850 df9f74 f3c79e'; _SLATE='1b1e2c 2e3346 484f66 69718a 8f97aa'
OAK=Mat(_OAK,bias=.03); OAKP=Mat(_OAK,bias=.03,pat=planks(5)); OAKV=Mat(_OAK,bias=.03,pat=planks(5,1)); PINE=Mat(_PINE,bias=.02); PINEP=Mat(_PINE,bias=.0,pat=planks(6,1)); PINEV=Mat(_PINE,bias=.0,pat=planks(6)); DARK=Mat(_DARK,bias=.03); DARKP=Mat(_DARK,pat=planks(5)); 
BRASS=Mat(_BRASS,gloss=.35,bias=.04,gain=.9); BRASSD=Mat('24160f 4a2e16 74501f 9d7230 c29a4c',gloss=.15); IRON=Mat(_IRON,gloss=.25,bias=.02); IROND=Mat('101016 1e1f27 31323b 494a54 666770',gloss=.15); RUST=Mat('2a1412 4e251a 7b3e24 a45c33 c5824f',pat=rough(.16,.5),bias=.03)
STONE=Mat(_STONE,pat=rough(.07,.5),bias=.0); STONEB=Mat(_STONE,pat=blocks(13,8)); SLATE=Mat(_SLATE,pat=rough(.06,.4),bias=.03); MOSS=Mat('1c2a16 33461f 53682b 7c8f3e a8b45c',bias=.05)
VERD=Mat(_VERD,gloss=.2,bias=.03,pat=rough(.07,.35)); CLAY=Mat(_CLAY,bias=.02); CLAYD=Mat('30171a 552822 7d4031 a05c42 bd7d5c')
ROPE=Mat('4a3115 7d5a26 b0863c d8b361 efd592',bias=.04); LEATH=Mat('27130f 4a2617 744022 9c6034 c08a55'); 
RED=Mat('3c0f17 6b1a20 9f2c27 c9472f e57850',bias=.06); CREAM=Mat('6e5344 a5866a d2b48e ecd8b4 fff3d8',bias=.08); BLUE=Mat('10182f 1d2f55 2f4f84 4c7bb0 82aed3',bias=.06); TEAL=Mat('0c2a30 164c52 247478 409f9a 7cc8b6',bias=.05); GREEN=Mat('14261a 264428 41673a 659050 96b96f',bias=.05); PLUM=Mat('24122c 3f1f48 643766 8f5a88 ba8aac',bias=.05); GOLDC=Mat('5a2f12 8e5417 c08224 e3ae42 f7d47c',bias=.05); PAPER=Mat('7a5c48 b4957a dcc49e f2e2bd fff7de',bias=.12); WHITE=Mat('6d6672 a39da2 d3ced0 f3f0ec ffffff',bias=.08)
VOID=Mat('0b080d 120d13 1b141b 261c22',gain=.6); DARKIN=Mat('140c0e 21140f 33201a 48302a',gain=.8)
GLASS0=Mat('1a2430 2b3b48 43565f 667a7d 9fb0a8',gloss=.5,bias=.05); LIT=Mat('d8781c f7a832 ffd564 fff0a8 fffbe0',gain=.5,bias=.42,gloss=.2); LIT1=Mat('8a3a12 c0601a e8922c ffc85c ffe9a4',gain=.5,bias=.36); FLAME=Mat('b8321a e0561c f98a26 ffc64c fff3b0',gain=.35,bias=.45); EMBER=Mat('3a1210 7a2014 c23f18 f07a22 ffc050',gain=.5,bias=.2)
WATER=Mat('0f2c3c 184c5e 2c7a86 57aaa8 9fdccb e2fff0',gloss=.4,bias=.06); WATERL=Mat('1c5a78 2e8fb0 5cc6d8 a4ecec eaffff',gain=.5,bias=.3); NOTE=Mat('1c3f86 2f6fc4 5aa6ec a9dcff f0fbff',gain=.5,bias=.36)
AMBER=Mat('8f2a0c c8480e ee7a16 ffa82e ffd676 fff4c0',bias=.10,gloss=.35,gain=.9)
class Obj(Scene):
    """a Scene with a moving frame, so a lid or a door can be built flat and then turned on its hinge"""
    def __init__(s): super().__init__(); s.R=I; s.o=A(0,0,0); s.lights=[]; s.use=None; s.foot_=None
    @contextmanager
    def at(s,o=(0,0,0),R=I):
        a,b=s.R,s.o; s.o=b+a@A(*o); s.R=a@R
        try: yield s
        finally: s.R,s.o=a,b
    @contextmanager
    def on(s,layer):
        a=s.layer; s.layer=layer
        try: yield s
        finally: s.layer=a
    def p_(s,q): return s.o+s.R@np.asarray(q,float)
    def bx(s,c,h,m,r=.5,R=I,k=0,g=None,info=None): return s.box(s.p_(c),s.R@R,h,r,m,k,g,info)       # h: half sizes
    def rod(s,a,b,r,m,r2=None,k=0,g=None,info=None): return s.cone(s.p_(a),s.p_(b),r,r if r2 is None else r2,m,k,g,info)
    def path(s,pts,r,m,g=None,k=0):
        g=s.grp() if g is None else g
        for a,b in zip(pts[:-1],pts[1:]): s.rod(a,b,r,m,g=g,k=k)
        return g
    def ball(s,c,r,m,R=I,k=0,g=None,info=None): r=(r,)*3 if np.isscalar(r) else r; return s.ell(s.p_(c),s.R@R,r,m,k,g,info)
    def cut(s,c,poly,h,m,R=I,r=.35,k=0,g=None,info=None): return s.plate(s.p_(c),s.R@R,poly,h,r,m,k,g,info)     # flat shape in local x,y with thickness h either way in z
    def turn(s,c,prof,m,R=I,r=.3,k=0,g=None,info=None): return s.lathe(s.p_(c),s.R@R,prof,r,m,k,g,info)          # turned on a lathe
    def hoop(s,c,rad,r,m,R=I,e=1,k=0,g=None): return s.ring(s.p_(c),s.R@R,rad,r,m,e,k,g)               # ring in local x,y
    def sheet(s,P,r,m,k=.5,g=None): return s.cloth(np.array([[s.p_(q) for q in row] for row in P]),r,m,k,g)
    def shard(s,c,r,L,tip,m,R=I,n=6,k=0,g=None): return s.gem(s.p_(c),s.R@R,r,L,tip,n,m,k,g)           # a pointed crystal standing on c
    @contextmanager
    def up(s,c,R=I):
        """at c, but upright again whatever the lid or arm is doing"""
        a,b=s.R,s.o; s.o=b+a@A(*c); s.R=R
        try: yield s
        finally: s.R,s.o=a,b
    def light(s,c,col='ffb450',rad=60): s.lights.append((s.p_(c),col,rad))
FLAT=rx(-90)      # local y becomes +z? used to lay a flat shape on the ground: x right, y away from the viewer
def arc(cx,cy,r,a0,a1,n=10,ry_=None): return [(cx+r*math.cos(math.radians(a)),cy+(ry_ or r)*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def halfring(r,t,a0=0,a1=180,n=12): return arc(0,0,r,a0,a1,n)+arc(0,0,r-t,a1,a0,n)
def disc(r,n=20,cx=0,cy=0): return arc(cx,cy,r,0,360-360/n,n)
def rect(w,h,cx=0,cy=0): return [(cx-w,cy-h),(cx+w,cy-h),(cx+w,cy+h),(cx-w,cy+h)]
def star(n,r0,r1,a=90): return [((r0 if i%2==0 else r1)*math.cos(math.radians(a+180*i/n)),(r0 if i%2==0 else r1)*math.sin(math.radians(a+180*i/n))) for i in range(2*n)]
# ---- shared parts
def rivets(S,pts,m=BRASS,r=.9):
    g=S.grp()
    for p in pts: S.ball(p,r,m,g=g)
def flame(S,c,t=0,k=1.0,m=FLAME):
    """a flame drawn afresh for each beat: t 0..3"""
    x=[0,1.1,-.4,-1.2][t%4]*k; h=[7,8.6,6.6,8.0][t%4]*k; g=S.grp(); c=A(*c)
    S.ball(c+A(0,1.7*k,0),(2.5*k,2.7*k,2.5*k),m,g=g,k=1.5); S.rod(c+A(0,2.6*k,0),c+A(x,h*.72,0),2.0*k,m,1.1*k,g=g,k=1.5); S.rod(c+A(x,h*.72,0),c+A(x*1.9,h*1.12,0),1.1*k,m,.2,g=g,k=1)
def lantern(S,c,lit=1,k=1.0,R=I,m=BRASS,t=0,side=0):
    """our little lamp: a stubby round glass between two brass caps with a ring on top. lit 0 out, 1 burning, 2 bright, .5 dying"""
    g_=GLASS0 if lit==0 else LIT1 if lit==.5 else LIT
    with S.at(c,R):
        S.turn((0,0,0),[(0,-4.6*k),(2.6*k,-4.6*k),(3.0*k,-3.2*k),(0,-3.0*k)],m); S.ball((0,-.2*k,0),(2.9*k,3.3*k,2.9*k),g_)
        S.turn((0,0,0),[(0,2.6*k),(3.2*k,2.4*k),(1.4*k,4.6*k),(0,4.8*k)],m); S.hoop((0,6.0*k,0),1.2*k,.45*k,m)
        if k>=1.3:
            for a in range(0,360,90): S.rod((2.9*k*math.cos(math.radians(a+45)),-3.4*k,2.9*k*math.sin(math.radians(a+45))),(2.9*k*math.cos(math.radians(a+45)),2.6*k,2.9*k*math.sin(math.radians(a+45))),.4*k,m)
        if lit: S.light((0,0,0),'ffb450' if lit>=1 else 'c0601a',int((40 if lit<2 else 64)*k*lit**.5))
def bell(S,c,k=1.0,R=I,m=BRASS,clap=0,rim=None,crown=True):
    """a bell hung from c (the crown), mouth down; clap: how far the clapper has swung, in degrees"""
    with S.at(c,R):
        S.turn((0,0,0),[(0,0),(1.6*k,0),(2.9*k,-1.2*k),(3.5*k,-4.6*k),(4.3*k,-7.4*k),(5.8*k,-9.4*k),(5.4*k,-9.9*k),(3.6*k,-8.2*k),(0,-7.6*k)],m,r=.25*k)
        S.turn((0,-7.8*k,0),[(0,-.7*k),(4.1*k,-.7*k),(3.6*k,.4*k),(0,.4*k)],VOID,r=.1); S.hoop((0,-9.5*k,0),5.5*k,.55*k,rim or m,R=rx(90))
        if crown: S.hoop((0,1.2*k,0),1.3*k,.55*k,m)
        a=math.radians(clap); S.rod((0,-6*k,0),(9.6*k*math.sin(a)*.55,-6*k-5.0*k*math.cos(a),0),.5*k,IROND); S.ball((9.6*k*math.sin(a)*.55,-6*k-5.0*k*math.cos(a),0),1.35*k,IROND)
def shot(f,p,yaw=0,size=(160,152),foot=(80,24),pitch=PITCH,layers=True):
    """one drawing: f(**p) returns an Obj. Gives full, back, front pictures and the light points"""
    S=f(**p); M=V(yaw,pitch); full=render(S,M,size=size,foot=foot); L=[]
    for q,c,r in S.lights: v=M@q; L.append([int(round(v[0]+foot[0])),int(round(size[1]-foot[1]-v[1])),c,r])
    if not layers or 'front' not in S.lay: return full,None,None,L
    back=render(S,M,size=size,foot=foot,only=('body',)); fr=full.copy(); fr[(full==back).all(-1)]=0; return full,back,fr,L
def look(items,out,k=4,cols=6,bg=(240,230,206),size=(160,152),foot=(80,24),caz=True):
    """enlarged proof: items are (fn, pose, yaw)"""
    from multiprocessing import get_context
    global _I; _I=(items,size,foot)
    with get_context('fork').Pool(4) as po: F=po.map(_lk,range(len(items)))
    B=[Image.fromarray(a).getbbox() for a in F]; x0=min(b[0] for b in B)-2; y0=min(b[1] for b in B)-2; x1=max(b[2] for b in B)+2; y1=max(b[3] for b in B)+2; w,h=x1-x0,y1-y0; n=len(F); r=(n+cols-1)//cols
    C=Image.new('RGB',(w*min(n,cols),h*r),bg)
    for i,a in enumerate(F): c=Image.fromarray(a).crop((x0,y0,x1,y1)); C.paste(c,(i%cols*w,i//cols*h),c)
    C.resize((C.width*k,C.height*k),0).save(out); print(out,C.width*k,C.height*k)
def _lk(i): f,p,yaw=(_I[0][i]+(0,))[:3]; return shot(f,p,yaw,_I[1],_I[2],layers=False)[0]
