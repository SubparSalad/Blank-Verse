"""Fishing boat: an open working boat with one mast, a tanned red lug sail, a net and catch baskets. The fisher works it."""
from tk import *; import crew
from tk import _multi
import skiff
PINE,OAK,GREY,CREAMP=skiff.PINE,skiff.OAK,skiff.GREY,skiff.CREAMP
INSIDE=Mat('2a1a12 4a2f1d 6c482a 8f653a b38650 d3ad76',bias=-.02)
TAR=Mat('0f0c11 1b161b 2a2225 3d3132 54433c 6e5a4c',bias=.10)
BLUE=Mat('0f1c36 1a3055 2a4b79 3f6c9c 6896bd a6c6da',bias=.08)
OCHRE=Mat('3a2410 65421a 96691f c08e2c e0b44c f5d884',bias=.08)
SAILM=Mat('2c100c 501d12 79311b 9e4724 bf6433 da8c52 eab37a',bias=.13)
PATCH=Mat('33140e 58261a 82381f a85028 c46c3c d89058 e8b480',bias=.10)
SILVER=Mat('2a3440 4a5a68 7a8c98 a8bcc4 d4e4e6 f6fcf8',gloss=.3,bias=.08)
SILVERB=Mat('16202e 24364a 385470 56789a 82a4c2 c4dcea',gloss=.3,bias=.04)
NETM=Mat('1a1a14 302e22 4c4832 6e6848 948c64',bias=.08); CORK=Mat('4a2a14 7a4a22 aa7236 d09a54 ecc482',bias=.1)
WICKER=Mat('3a240f 5e3d18 88602a b08642 d0aa62 e8cc8c',bias=.08)
HULL=Hull([(x,h,k,s,m,q) for x,h,k,s,m,q in [(-112,19,3,41,2.6,2.2),(-92,29,-5,35,2.5,2.1),(-55,35.5,-9,30,2.5,2.1),(-8,37.5,-10,29,2.5,2.1),(38,34,-8,32,2.3,2.0),(72,23,-4,39,1.9,1.8),(96,11,1,47,1.6,1.6),(112,3,9,54,1.4,1.4),(118,1.2,30,57,1.4,1.4)]])
FLOOR=12.0; MX=34.0; TOP=208.0
SEATS=dict(helm=(-80.,27.),mid=(-18.,24.),bow=(66.,28.))
# ---------------------------------------------------------------- sail
def sailpaint():
    def p(l,q,nn):
        x,y,z=q[:,0],q[:,1],q[:,2]
        r=l+grain(y*.6,x*.5,4)*.16
        r=np.where(((x+y*.14+400)%15)<1.0,r-.17,r)                                   # sewn cloths
        r=np.where((np.abs(y-86)<.7)|(np.abs(y-108)<.7),r-.10,r)                        # reef bands
        r=np.where((np.abs(y-89.5)<1.8)&(((x+200)%12)<1.2),r+.34,r)                  # reef points
        r=np.where((np.abs(y-111.5)<1.8)&(((x+206)%12)<1.2),r+.34,r)
        pt=((np.abs(x+30)<9)&(np.abs(y-104)<8))|((np.abs(x-2)<6)&(np.abs(y-142)<9))
        edge=((np.abs(np.abs(x+30)-9)<1)&(np.abs(y-104)<8))|((np.abs(np.abs(y-104)-8)<1)&(np.abs(x+30)<9))
        r=np.where(edge,r-.2,r)
        return _multi(r,l,[(pt,PATCH)])
    return SAILM.w(p)
def bil(u,v,T,C,Pk,Th): return (T*(1-u)+C*u)*(1-v)+(Th*(1-u)+Pk*u)*v
def sail(n,state='full',swing=16,t=0,hoist=1.0):
    """state: full, slack, rolled, half. Drawn in the sail's own frame: x toward the bow, y up, z to the viewer"""
    s=n.at((MX,0,0),ry(swing))
    if state=='rolled':
        h=40
        a,b=A(18,h-4,-5),A(-86,h+9,-5)
        s.cone(a,b,2.3,1.6,woodgrain(OAK.w(bias=.1),0))
        K=13; pts=[]; rs=[]
        for i in range(K+1):
            u=i/K; w=math.sin(math.pi*(.08+u*.84)); sag=3.0*w+1.5
            pts.append(a+(b-a)*u+A(0,-sag*.85,1.2+(i%2)*.8)); rs.append(2.0+sag*.75+(1.1 if i%2 else -.4))
        crease=sailpaint().w(lambda l,q,nn:l+grain(q[:,0],q[:,1]*.55+q[:,2]*.55,9)*.75-np.where(((q[:,0]*.9+q[:,1]*2.2+300)%9)<1.6,.13,0))
        s.chain(pts,rs,crease,k=1.0)
        for i in (2,6,10): s.ring(pts[i],nrm(b-a),rs[i]+.5,.85,ROPE)
        return
    T=A(17,66,-4); Th=A(20,158,-4); Pk=A(-66,TOP-4,-4); C=A(-83,68,-4)
    if state=='slack': C=A(-72,60+math.sin(t*math.pi/2)*3,-4); T=A(16,64,-4)
    if state=='half': Th=A(19,104,-4); Pk=A(-72,142,-4); C=A(-80,52,-4); T=A(16,54,-4)
    N_u,N_v=15,17; G=np.zeros((N_v,N_u,3))
    for i in range(N_v):
        v=i/(N_v-1)
        for j in range(N_u):
            u=j/(N_u-1); p=bil(u,v,T,C,Pk,Th)
            bu=math.sin(math.pi*u); bv=math.sin(math.pi*min(1,v*.92+.04))
            if state=='full':
                bel=bu*bv*(17+1.6*math.sin(t*math.pi/2+v*3))
                p=p+A(bel*.42,0,-bel)
                p[1]+=bu*(1-v)*7-bu*v*1.5; p[0]-=(u**3)*bv*6-0*v
            else:
                ph=t*math.pi/2
                fold=math.sin(u*11+v*3.2+ph)*(4.6*bu+1.2)*(1-v*.55)
                if state=='half': fold=math.sin(u*7+ph)*2.2*bu+math.sin(v*19+u*2)*3.2*max(0,.62-v)     # creases gather at the foot
                p=p+A(math.sin(v*9+ph)*1.4*u,0,fold-bu*bv*3)
                p[1]+=-bu*(1-v)*(9+2*math.sin(ph+u*4))+math.sin(u*7+ph)*2*u*(1-v)
                p[0]+=(u**2)*math.sin(v*5+ph)*3.5
            G[i,j]=p
    s.sheet(G,.75,sailpaint(),k=.3)
    for line,r in ((G[0],.85),(G[:,0],.85),(G[:,-1],.85)): s.chain(list(line),[r]*len(line),ROPE,.2)
    s.cone(Th+A(5,-3,1.5),Pk+A(-6,4,1.5),2.3,1.6,woodgrain(OAK.w(bias=.1),0))
    for k in (0,4,8,12): p=G[-1,k]; s.ring(p+A(0,1.0,1.0),(1,.6,0),2.9,.75,ROPE)
    sh=n.P((-104,40,-16)); c=s.P(C)                                        # the sheet, from the clew to the quarter
    mid=(c+sh)/2+n.D(A(0,-(14 if state=='slack' else 1.5),0))
    n.S.add if False else None
    n.curve([n.inv(c),n.inv(mid),n.inv(sh)],.75,.75,ROPE,10,.2)
    s.cone(T,A(2,FLOOR+22,0),.7,.7,ROPE)
    if state=='half': s.cone(Th+A(-3,3,0),A(0,TOP-2,0),.7,.7,ROPE)
def rig(n,state,swing,t):
    n.cone((MX,FLOOR,0),(MX,TOP+12,0),3.6,2.0,woodgrain(OAK.w(bias=.12),1))
    n.ring((MX,TOP+2,0),(0,1,0),2.4,.8,IRON); n.ell((MX,TOP+13,0),(2.6,2.2,2.6),OCHRE)
    wag=[0,2.4,0,-2.4][t%4] if state!='rolled' else [0,1.0,0,-1.0][t%4]
    fl=np.zeros((3,9,3))
    for i in range(9):
        u=i/8; z=math.sin(u*6+t*math.pi/2)*2.6*u; yc=TOP+7.5-u*3+wag*u; hw=4.6*(1-u*.82)
        for k in range(3): fl[k,i]=(MX-2-u*30,yc+hw*(1-k),z)
    n.sheet(fl,.75,OCHRE.w(lambda l,q,nn:l+np.where(np.abs(q[:,1]-(TOP+6))<1.3,-.3,.05)),k=.3)
    for z in (1,-1):
        n.cone((MX,TOP-4,0),(MX-12,float(HULL.sheer(MX-12))+1,z*(float(HULL.half(MX-12))-1)),.62,.62,ROPE)
    n.cone((MX,TOP-2,0),(116,56,0),.62,.62,ROPE)
    sail(n,state,swing,t)
# ---------------------------------------------------------------- gear
def fish(n,c,d,L=13,m=None):
    d=nrm(d); m=m or SILVER; m=m.w(lambda l,q,nn:l-np.where(nn[:,1]>.55,.16,0))
    R=aim(np.cross(d,(0,0,1)) if abs(d[2])<.9 else A(0,1,0),d)
    n.ell(c,(L*.5,L*.17,L*.12),m,R=R); n.tri(c-d*L*.42,c-d*L*.68+R[:,1]*L*.18,c-d*L*.68-R[:,1]*L*.18,.6,m)
    n.ell(c+d*L*.33+R[:,1]*.6+A(0,0,L*.11),.9,IRON)
def basket(n,c,full=True,r=12.,h=17.,seed=0):
    c=A(*c); DARKW=WICKER.w(bias=-.34,gain=.6)
    weave=WICKER.w(lambda l,q,nn:l+np.where(((q[:,1]*.45).astype(int)+(np.arctan2(q[:,2]-c[2],q[:,0]-c[0])*7).astype(int))%2==0,.14,-.17))
    K=8; g=n.grp()
    for i in range(K):                                                               # a hollow wall of woven rings, flat at the top
        u=i/(K-1); n.ring(c+A(0,1.2+u*(h-1.2),0),(0,1,0),r*(.72+.28*math.sin(u*math.pi/2)),1.45,weave,k=.4,g=g)
    n.ring(c+A(0,h+.9,0),(0,1,0),r+.3,1.2,WICKER.w(bias=.16))
    n.disc(c+A(0,1.6,0),(0,1,0),r*.7,.6,DARKW); n.disc(c+A(0,h-5,0),(0,1,0),r*.9,.5,DARKW)
    if full:
        for i,(dx,dz,dy,ang,up) in enumerate(((-6,-3,2,.3,.25),(5,-4,2.5,2.7,.35),(-1,3,4,-.5,.1),(6,4,2,.9,.7),(-6,4,2.5,2.2,.8),(1,-2,6,.15,-.1),(0,0,6.5,3.0,1.1))):
            d=nrm(A(math.cos(ang+seed),up,math.sin(ang+seed)*.6))
            fish(n,c+A(dx*r/12,h+dy,dz*r/12),d,13,SILVER if (i+seed)%2 else SILVERB)
def heap(n,c,size=(19,8,15),seed=1):
    """a net in a pile with its corks"""
    c=A(*c)
    def p(l,q,nn):
        x,y,z=q[:,0],q[:,1],q[:,2]; g=(((x+y*1.2+z*.6+300)%6)<1.3)|(((x-y*1.4-z*.8+300)%6)<1.3)
        return l+np.where(g,.3,-.2)+grain(x,z,3)*.2
    for i,(dx,dy,dz,s) in enumerate(((0,0,0,1.),(-11,-1,4,.72),(10,-2,-3,.66),(3,3,5,.55))):
        n.ell(c+A(dx,dy,dz),(size[0]*s*.72,size[1]*s,size[2]*s*.72),NETM.w(p),k=3,g=902)
    for i in range(7):
        a=i*.95+seed; n.ell(c+A(math.cos(a)*13,size[1]*.55+2*math.sin(i*2.1),math.sin(a)*9),(3.0,2.0,2.0),CORK)
def draped(n,x=-48,t=0):
    """a length of net hung over the near side to dry"""
    pts=np.zeros((7,9,3))
    for i in range(7):
        for j in range(9):
            u=j/8; xx=x-24+u*48; hb=float(HULL.half(xx)); sy=float(HULL.sheer(xx))
            path=[(hb-9,sy+2.5),(hb-4,sy+4),(hb+1.6,sy+2.2),(hb+2.6,sy-4),(hb+2.6,sy-11),(hb+2.2,sy-17),(hb+2.0,sy-22)]
            z,y=path[i]; y+=math.sin(u*9+i)*1.6*(i>2)-(i>4)*math.sin(math.pi*u)*4
            pts[i,j]=(xx+math.sin(i*1.7+j)*1.2,y,z)
    for i in (0,2,4,6): n.chain(list(pts[i]),[.62]*9,NETM.w(bias=.12),.2)
    for j in range(9): n.chain(list(pts[:,j]),[.62]*7,NETM.w(bias=.12),.2)
    for i in (3,5):
        for j in range(8): n.cone(pts[i,j],pts[i+1,j+1] if i+1<7 else pts[i-1,j+1],.55,.55,NETM)
    for j in (0,2,4,6,8): n.ell(pts[6,j],(2.8,2.0,2.2),CORK)
# ---------------------------------------------------------------- boat
def boat(p={},S=None):
    """p: y, pitch, roll, sail (full, slack, rolled, half), swing, t, rope, gear (list)"""
    n=N(S).at((0,p.get('y',0),0),rz(p.get('pitch',0))@rx(p.get('roll',0))); H=HULL
    H.put(n,planked(H,TAR,INSIDE,n=7,bands=((.86,1.2,BLUE),(.73,.86,OCHRE),(.60,.73,BLUE.w(bias=.0))),seed=7,line=.22,L=74,rib=15),'shell',2.3)
    H.put(n,woodgrain(OAK.w(bias=.10)),'rim',2.3,.8); H.put(n,boards(GREY,6,2,0,70),'floor',2.0,FLOOR)
    R=rx(90)
    for x0,x1,dy in ((66,114,-3.5),):                                                # small foredeck
        xs=np.linspace(x0,x1,8); poly=[(x,float(H.half(x))-.8) for x in xs]+[(x,-float(H.half(x))+.8) for x in xs[::-1]]
        for a,b in zip(xs[:-1],xs[1:]):
            ya,yb=float(H.sheer(a))+dy,float(H.sheer(b))+dy; ha,hb_=float(H.half(a))-1,float(H.half(b))-1
            pa,pb,pc,pd=A(a,ya,ha),A(b,yb,hb_),A(b,yb,-hb_),A(a,ya,-ha)
            m=boards(OAK.w(bias=.12),5,2,0,999); n.tri(pa,pb,pc,1.0,m,k=.4,g=903); n.tri(pa,pc,pd,1.0,m,k=.4,g=903)
    for x,y in (SEATS['helm'],SEATS['mid']):
        w=float(H.half(x,y)); n.box((x,y,0),(6,1.3,w-1.6),.6,boards(OAK.w(bias=.08),6,0,2,999,off=3))
    x0=H.x0; hb=float(H.half(x0)); sy=float(H.sheer(x0))
    n.box((x0+.4,sy-10,0),(1.6,11,hb-.6),.8,boards(BLUE,7,1,2,999))                  # transom
    n.box((x0+.4,sy+1.2,0),(2.0,1.4,hb+1.2),.7,woodgrain(OAK.w(bias=.10),2))
    n.plate(A(x0-4,4,0),I3,[(-7,-13),(-7,sy-6),(-1,sy-2),(3,sy-2),(3,-13)],1.3,.7,woodgrain(OAK.w(bias=.06),1))   # rudder
    n.cone((x0-3,sy,0),(x0-1,sy+9,0),2.2,2.0,OAK); n.cone((x0-1,sy+8,0),(x0+30,sy+10,0),1.9,1.4,woodgrain(OAK.w(bias=.14),0))
    n.tiller=n.P((x0+27,sy+10,0))
    xb=H.x1; n.chain([(x,float(H.keel(x))+.4,0) for x in np.linspace(xb-34,xb-.8,9)]+[(xb+.4,59,0),(xb+1.0,66,0)],[1.8]*8+[2.0,2.2,2.6],OAK.w(bias=.08),.6)
    n.ell((xb+1.1,67,0),(3.0,2.4,3.0),OCHRE)
    for z in (1,-1):                                                                 # an eye painted on each bow
        x=88.; c=A(x,float(H.sheer(x))-9.0,z*(float(H.half(x,float(H.sheer(x))-9.0))+.9))
        n.ell(c,(7.0,3.6,1.2),CREAMP.w(bias=.3),R=ry(-z*23)); n.ell(c+A(1.3,0,z*1.0),(2.3,2.3,1.0),TAR.w(bias=-.2)); n.chain([c+A(-8,1.0,z*.3),c+A(-1,5.2,z*.8),c+A(7,2.0,z*.3)],[1.0,1.15,.8],TAR.w(bias=-.2),.3)
    rig(n,p.get('sail','full'),p.get('swing',16),p.get('t',0))
    for g in p.get('gear',()):
        if g=='heap': heap(n,(48,FLOOR+10,4),(21,11,15))
        if g=='drape': draped(n)
        if g=='baskets': basket(n,(0,FLOOR,-9),seed=1); basket(n,(3,FLOOR,13),full=False)
        if g=='catch': [basket(n,(x,FLOOR,z),seed=i+2) for i,(x,z) in enumerate(((-2,-12),(-22,4),(5,10),(-44,-6)))]
        if g=='empties': [basket(n,(x,FLOOR,z),full=False) for x,z in ((2,-10),(-40,6))]
        if g=='coil':
            [n.ring((76,float(H.sheer(76))-2+1.6*i,0),(0,1,0),7-.5*(i%2),1.0,ROPE) for i in range(3)]
    r=p.get('rope')
    if r is not None:
        a=A(104,float(H.sheer(104))+1,0); n.curve([a,a+A(9,-22-r,5),a+A(21,-37-r,9),a+A(34,-44-r*.5,11),a+A(46,-46,12)],.8,.8,ROPE,18,.2)
        n.ring(a,(0,1,0),3.2,1.0,ROPE)
    if p.get('anchor',True) and r is None:
        a=A(100,float(H.sheer(100))+2.5,8); n.cone(a,a+A(-13,-1,0),1.2,1.2,IRON); n.curve([a+A(-1,-1,0),a+A(2,-2,5),a+A(5,3,8)],1.2,.5,IRON,6,.3); n.curve([a+A(-1,-1,0),a+A(2,-2,-5),a+A(5,3,-8)],1.2,.5,IRON,6,.3)
    return n
SZ=(340,292); FT=(164,44)
def pic(p={},yaw=10,water=0,**k): n=boat(p); b=shot(n,yaw=yaw,size=SZ,foot=FT,water=water,own=n.fr,**k); b.n=n; b.yaw=yaw; return b
def V(b,p): return ry(-b.yaw)@b.n.P(p)
def hip(ch): return skiff.fk_hip(ch)
def aboard(b,pose,at,tR=None,tL=None,who='fisher'):
    """seat or stand a person in b. at, tR, tL in the boat's own coordinates"""
    ch=dict(crew.cast(who)); f=b.n.P(at); h={}
    pose=dict(pose); pose.setdefault('norope',1)
    if tR is not None or tL is not None: pose=crew.reach(ch,pose,tR=None if tR is None else V(b,tR)-ry(-b.yaw)@f,tL=None if tL is None else V(b,tL)-ry(-b.yaw)@f)
    else: pose['held']=None
    r=crew.board(b,ch,pose,f); r.px,r.n,r.yaw=b.px,b.n,b.yaw; return r
def helm(p,yaw,who='fisher',**k):
    b=pic(p,yaw); ch=crew.cast(who); x,y=SEATS['helm']; h=y-FLOOR+4.6
    pose=dict(yaw=yaw+(14 if abs(yaw)<45 else 0),bob=h-hip(ch),lean=-4,fR=(.78,.05,.14),fL=(.70,.05,.16),kR=(.35,1,.2),kL=(.35,1,.2),eR=(-.6,-.7,.5),eL=(-.6,-.7,.5),**k)
    t=b.n.inv(b.n.tiller)
    return aboard(b,pose,(x,FLOOR+1,0),tR=t+A(0,1,2),tL=(x+11,y+8,-9),who=who)
LOAD=[(16,66,6),(20,50,24),(23,32,42),(None,None,4)]
def loading(p,i,yaw=10):
    bx,by,ln=LOAD[i]; x,y=-16,FLOOR+1
    g=['heap'] if bx is not None else ['heap']
    p=dict(p,gear=g+['loaded%d'%i])
    b0=pic(dict(p,gear=['heap']),yaw); n=b0.n
    basket(n,(-42,FLOOR,-8),seed=4)
    c=(x+bx,by,9) if bx is not None else (x+25,FLOOR,11)
    basket(n,c,seed=2)
    b=shot(n,yaw=yaw,size=SZ,foot=FT,water=0,own=n.fr); b.n=n; b.yaw=yaw
    ch=crew.cast('fisher')
    pose=dict(yaw=yaw+8,lean=ln,bob=(-2,-6,-12,0)[i],fR=(.10,0,.18),fL=(-.14,0,.18),eR=(-.4,-.7,.8),eL=(-.4,-.7,.8))
    if bx is not None:
        return aboard(b,pose,(x,y,9),tR=A(*c)+A(-2,8,11),tL=A(*c)+A(-2,8,-11))
    return aboard(b,dict(pose,hR=(.10,-.86,.20),hL=(.04,-.88,-.2)),(x,y,9))
def netline(n,a,w,sag=0,fishy=True,seed=2):
    """net running from the hands a over the stern into the water at w"""
    a,w=A(*a),A(*w); G=np.zeros((10,5,3)); d=nrm(w-a); pp=nrm(A(-d[1],d[0],0))
    for i in range(10):
        u=i/9
        base=a*(1-u)+w*u+A(0,-math.sin(math.pi*u)*sag+math.sin(math.pi*min(1,u*1.8))*12*(u<.56),0)
        for j in range(5):
            v=j/4-.5
            G[i,j]=base+pp*v*(6+22*math.sin(math.pi*min(1,u*.75)))+A(math.sin(i*2+j)*1.4,math.cos(i+j*1.3)*1.2,v*(8+14*u)+4)
    for i in range(0,10): n.chain(list(G[i]),[.6]*5,NETM.w(bias=.2),.2)
    for j in range(5): n.chain(list(G[:,j]),[.65]*10,NETM.w(bias=.2),.2)
    for i in (1,3,5,7):
        n.ell(G[i,0],(2.7,2,2.2),CORK); n.ell(G[i+1,4],(2.7,2,2.2),CORK)
    if fishy:
        for k,(i,j) in enumerate(((3,1),(4,3),(6,2),(2,2))): fish(n,G[i,j]+A(0,0,3),(math.cos(k*2.2),.6,math.sin(k*2.2)),12)
HAUL=[dict(h=(-96,48),lean=26,sg=2,y=.0),dict(h=(-82,54),lean=6,sg=5,y=.5),dict(h=(-72,52),lean=-12,sg=7,y=.2),dict(h=(-90,58),lean=12,sg=3,y=-.4)]
def haul(i,yaw=10):
    H_=HAUL[i]; b=pic(dict(sail='rolled',y=H_['y'],gear=['baskets','coil'],pitch=-.4),yaw); n=b.n
    hx,hy=H_['h']; netline(n,(hx,hy,0),(-138,-3,8),sag=H_['sg'])
    b=shot(n,yaw=yaw,size=SZ,foot=FT,water=0,own=n.fr); b.n=n; b.yaw=yaw
    pose=dict(yaw=yaw+180-12,lean=H_['lean'],bob=-7,fR=(.22,0,.2),fL=(-.22,0,.2),kR=(1,.1,.3),kL=(1,.1,.3),eR=(-.6,-.6,.6),eL=(-.6,-.6,.6))
    return aboard(b,pose,(-62,FLOOR+1,0),tR=(hx,hy,-8),tL=(hx+6,hy-4,8))
# ---------------------------------------------------------------- the sheet
FRONT={'side':lambda x,y,z:z>13,'down':lambda x,y,z:x>-40,'up':lambda x,y,z:x<-96}
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
def pack(b,t,v,lapped=True):
    r=dict(img=done(b),front=front(b,FRONT[v]),pts={k:[round(float(c),1) for c in b.px(ry(-b.yaw)@b.n.P((x,FLOOR+1,0)))[:2]] for k,(x,y) in SEATS.items()})
    if lapped: r['water']=lap(b,t,seed=5,deep=3)
    return r
def pk(b,t): return dict(img=done(b),water=lap(b,t,seed=5,deep=3))
RUN=[dict(pitch=1.0,roll=2.6,y=0),dict(pitch=.2,roll=1.8,y=1.2),dict(pitch=-1.1,roll=2.4,y=.2),dict(pitch=-.2,roll=3.2,y=-1.0)]
CALM=skiff.ROCK
def sailing(yaw,i):
    v=view(yaw); sw=16 if v=='side' else 68
    r=dict(RUN[i]); 
    if v!='side': r['roll']=[1.2,.2,-1.2,-.2][i]
    return pk(helm(dict(r,sail='full',swing=sw,t=i,gear=['heap','baskets','drape'] if v=='side' else ['heap','baskets']),yaw),i)
def slack(i): return pk(helm(dict(CALM[i],sail='slack',swing=12,t=i,gear=['heap','baskets','drape']),10,brow=1),i)
def moored(yaw,i): return pack(pic(dict(CALM[i],sail='rolled',t=i,rope=[0,1.6,.4,-1.2][i],gear=['heap','empties','drape']),yaw),i,view(yaw))
def making(i): return pk(helm(dict(CALM[i],sail=['rolled','half','slack','full'][i],swing=14,t=i,gear=['heap','baskets']),10),i)
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='fishing-boat','Fishing boat',(122,58,36),SZ,FT,2
WHAT='An open fishing boat with one mast, a tanned red lug sail, a drying net, a net pile and catch baskets. Painted eyes on the bow. The fisher works her.'
BESIDE=[('fisher','01_stand_down_1')]
ROUGH=''
ROWS=[('Sailing side',[lambda i=i:sailing(10,i) for i in range(4)],'12 12 12 12','sea'),
 ('Sailing down',[lambda i=i:sailing(90,i) for i in range(4)],'12 12 12 12','sea'),
 ('Sailing up',[lambda i=i:sailing(-90,i) for i in range(4)],'12 12 12 12','sea'),
 ('Slack sail',[lambda i=i:slack(i) for i in range(4)],'18 18 18 18','sea'),
 ('Making sail',[lambda i=i:making(i) for i in range(4)],'24 20 16 30','sea'),
 ('Moored',[lambda i=i:moored(10,i) for i in range(4)],'20 20 20 20','sea'),
 ('Loading the catch',[lambda i=i:pk(loading(dict(CALM[i%4],sail='rolled',rope=0),i),i) for i in range(4)],'16 14 24 22','sea'),
 ('Hauling the net',[lambda i=i:pk(haul(i),i) for i in range(4)],'16 14 16 12','sea')]
CLIP=[('Sailing side',5,6),('Slack sail',2,0),('Hauling the net',3,0),('Sailing down',3,0)]
if __name__=='__main__':
    import tsheet; tsheet.make('fishboat')
