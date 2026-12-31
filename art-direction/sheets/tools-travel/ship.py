"""Small sailing ship: two masts, square sails forward, a gaff sail and jib, a raised stern cabin with windows and a lantern.
Built in parts: the hull with its standing rigging, the sails and the flag are each their own scene, so they are also saved as layers."""
from tk import *; from tk import _multi
import crew, goods
import fishboat as fb, skiff
INSIDE,GREYB,OAK,PINE=fb.INSIDE,skiff.GREY,skiff.OAK,skiff.PINE
OCHRE=fb.OCHRE; TAR=fb.TAR
WALNUT=Mat('140b0a 24140f 382016 4f2f1f 6a422a 8a5a38',bias=.09)
WINE=Mat('1c0a10 351019 531a24 742a30 96413c b46250',bias=.10)
TRIM=Mat('4a3c2c 7a6848 a89870 d0c296 ece2bc',bias=.08)
CANVAS=Mat('4a4438 726a56 9a9078 c0b598 ddd3b4 f0e9d0 fbf7e4',bias=.10)
BAND=Mat('200d12 3a161e 5a222a 7a3434 9c5048 bc7260 d89a84',bias=.10)
TEAL=Mat('06222a 0c3a42 14585c 247a76 44a092 7ac4ae',bias=.12)
GLASS=Mat('0c1a2c 17304a 28486a 45688a 6f93ae a9c6d4',gloss=.4,bias=.1)
LIT=Mat('c07820 e8a838 ffd060 ffe89a fff6cc',glow=1,bias=.5)
MMX,FMX=-30.0,52.0; MTOP,FTOP=250.0,226.0; DK,QD,FD_=34.0,62.0,56.0
HULL=Hull([(-142,26,6,90,2.6,2.2),(-118,42,-8,84,2.5,2.1),(-84,51,-18,76,2.5,2.1),(-62,54,-20,62,2.5,2.1),(-40,56,-22,50,2.5,2.1),(10,57,-22,48,2.5,2.1),(60,49,-20,53,2.3,2.0),
    (96,35,-14,64,1.9,1.8),(122,18,-4,72,1.6,1.6),(138,5,10,78,1.4,1.4),(144,1.4,44,80,1.4,1.4)])
SEATS=dict(helm=(-106.,0.,QD),deck=(6.,6.,DK),fore=(98.,0.,FD_))
def hs(x): return float(HULL.sheer(x))
def hw(x,y=None): return float(HULL.half(x,y))
def deckstrip(n,x0,x1,y,mat,g,N_=9):
    xs=np.linspace(x0,x1,N_)
    for a,b in zip(xs[:-1],xs[1:]):
        ha,hb_=hw(a,y)-1,hw(b,y)-1; pa,pb,pc,pd=A(a,y,ha),A(b,y,hb_),A(b,y,-hb_),A(a,y,-ha)
        n.tri(pa,pb,pc,1.0,mat,k=.4,g=g); n.tri(pa,pc,pd,1.0,mat,k=.4,g=g)
def windows(n,lit):
    glass=LIT if lit else GLASS
    for z in (1,-1):
        for x in (-122,-104,-86):
            y=hs(x)-19; h=hw(x,y)+.7; a=(hw(x+5,y)-hw(x-5,y))/10
            m=n.at((x,y,z*h),ry(-z*math.degrees(math.atan(a))))
            m.box((0,0,0),(5.6,7.0,1.2),.6,TRIM); m.box((0,0,z*.8),(4.2,5.6,.9),.4,glass)
            m.box((0,0,z*1.7),(.5,5.6,.3),.1,TRIM); m.box((0,0,z*1.7),(4.2,.5,.3),.1,TRIM)
    for z in (-14,0,14):                                                      # the stern windows
        y=hs(-142)-22
        n.box((-143.2,y,z),(1.0,7.6,5.6),.5,TRIM); n.box((-144,y,z),(.9,6.2,4.2),.3,glass); n.box((-144.8,y,z),(.3,6.2,.5),.1,TRIM)
def lantern(n,lit):
    x,y=-143,hs(-142)+1
    n.cone((x,y,0),(x-2,y+9,0),1.3,1.1,IRON); c=A(x-2,y+15,0)
    n.box(c,(4.2,5.6,4.2),1.0,OCHRE); n.box(c,(3.0,4.2,4.8),.4,LIT if lit else GLASS); n.box(c,(4.8,4.2,3.0),.4,LIT if lit else GLASS)
    n.cone(c+A(0,5,0),c+A(0,11,0),4.4,.8,OCHRE)
    if lit:
        n.glow(c+A(0,0,6),70,1.5,(255,178,70))
        for x_ in (-122,-104,-86): n.glow((x_,hs(x_)-19,hw(x_)+10),26,.8,(255,170,64))
def wheel_(n):
    c=A(-90,QD+17,0)
    n.cone((-90,QD,0),c,3.2,2.4,OAK)
    n.ring(c,(1,0,0),10.5,1.5,woodgrain(OAK.w(bias=.16),1))
    for k in range(8):
        a=k*math.pi/4; d=A(0,math.cos(a),math.sin(a)); n.cone(c,c+d*14,.9,.9,OAK.w(bias=.14))
    n.ell(c,3.0,OCHRE)
def railposts(n,x0,x1,step,h,z_in=2.4):
    for z in (1,-1):
        top=[]
        for x in np.arange(x0,x1+.1,step):
            zz=z*(hw(x)-z_in); y=hs(x)
            n.cone((x,y,zz),(x,y+h,zz),1.1,1.0,woodgrain(OAK.w(bias=.12),1)); top.append((x,y+h,zz))
        n.chain(top,[1.3]*len(top),OAK.w(bias=.18),.3)
def standing(n):
    """masts, bowsprit and the rigging that never moves"""
    for x,top,r in ((MMX,MTOP,4.6),(FMX,FTOP,4.2)):
        n.cone((x,DK,0),(x,top*.62,0),r,r*.78,woodgrain(OAK.w(bias=.14),1))
        n.cone((x,top*.62,0),(x,top+8,0),r*.66,r*.36,woodgrain(OAK.w(bias=.16),1))
        n.disc((x,top*.62,0),(0,1,0),r+5,1.3,OAK.w(bias=.06)); n.ell((x,top+9,0),(2.4,2.2,2.4),OCHRE)
        for z in (1,-1):                                                       # shrouds with a few ratlines
            legs=[(x-24,hs(x-24)+1,z*(hw(x-24)-.5)),(x-12,hs(x-12)+1,z*(hw(x-12)-.3))]
            hi=(x,top*.62-3,z*3)
            for a in legs: n.cone(a,hi,.6,.6,ROPE)
            if z>0:
                for u in np.linspace(.12,.74,7):
                    a,b=A(*legs[0])*(1-u)+A(*hi)*u,A(*legs[1])*(1-u)+A(*hi)*u; n.cone(a,b,.5,.5,ROPE)
    n.cone((124,66,0),(184,97,0),3.6,1.9,woodgrain(OAK.w(bias=.14),0))
    n.cone((FMX,FTOP,0),(182,97,0),.6,.6,ROPE); n.cone((MMX,MTOP,0),(FMX,FTOP*.62,0),.6,.6,ROPE); n.cone((MMX,MTOP+4,0),(-138,hs(-138)+2,0),.55,.55,ROPE)
    n.cone((182,95,0),(140,30,0),.6,.6,ROPE)
def hull(p,S=None):
    n=N(S).at((0,p.get('y',0),0),rz(p.get('pitch',0))@rx(p.get('roll',0))); H=HULL; lit=p.get('lit',False)
    H.put(n,planked(H,WALNUT,INSIDE,n=11,bands=((.91,1.2,TRIM),(.77,.91,WINE),(.73,.77,OCHRE)),seed=11,line=.2,L=90,rib=17),'shell',2.6)
    H.put(n,woodgrain(OAK.w(bias=.14)),'rim',2.8,1.0); H.put(n,boards(PINE.w(bias=-.04),7,2,0,80),'floor',2.0,DK)
    deck=boards(PINE.w(bias=.02),7,2,0,999)
    deckstrip(n,-140,-70,QD,deck,903); deckstrip(n,80,128,FD_,deck,904,7)
    n.box((-70,(DK+QD)/2,0),(1.8,(QD-DK)/2,hw(-70,QD)-1.5),.6,boards(WALNUT.w(bias=.12),7,2,1,999))     # cabin front, with its door
    n.box((-68,DK+12,14),(1.2,12,8),.5,boards(OAK.w(bias=.1),4,2,1,999)); n.ell((-66.5,DK+12,9),1.2,OCHRE)
    n.box((80,(DK+FD_)/2,0),(1.6,(FD_-DK)/2,hw(80,FD_)-1.5),.6,boards(WALNUT.w(bias=.12),7,2,1,999))
    for k in range(3): n.box((-66+k*5,DK+22-k*8,-24),(3,1.2,9),.3,OAK.w(bias=.14))                        # steps up to the quarterdeck
    x0=HULL.x0; hb=hw(x0); sy=hs(x0)
    n.box((x0+.4,(sy+10)/2,0),(2.0,(sy-10)/2,hb-.6),.8,boards(WALNUT.w(bias=.08),7,1,2,999)); n.box((x0+.2,sy+1.0,0),(2.6,1.8,hb+1.4),.7,OCHRE)
    n.box((x0+.2,sy-12,0),(2.4,1.1,hb+.4),.4,OCHRE)
    n.plate(A(x0-5,8,0),I3,[(-9,-22),(-9,34),(-2,40),(4,40),(4,-22)],1.6,.8,woodgrain(WALNUT.w(bias=.12),1))  # rudder
    n.chain([(x,float(H.keel(x))+.4,0) for x in np.linspace(108,143,9)]+[(145,66,0),(146,82,0)],[2.0]*8+[2.3,2.5,3.0],OAK.w(bias=.1),.6)
    n.curve([A(145,80,0),A(152,84,0),A(155,78,0),A(150,73,0),A(147,77,0)],3.0,1.2,OCHRE,n=8,k=.8)     # a carved scroll for a figurehead
    windows(n,lit); lantern(n,lit); wheel_(n)
    railposts(n,-134,-74,15,13); railposts(n,92,128,12,10)
    standing(n)
    hx=20; n.box((hx,DK+3,-8),(15,3,16),.6,OAK.w(bias=.0))                                              # hatch with a grating
    for i in range(-2,3): n.box((hx+i*5.5,DK+6.4,-8),(1,.6,14),.2,WALNUT.w(bias=.16))
    for i in range(-2,3): n.box((hx,DK+6.4,-8+i*6),(13,.6,1),.2,WALNUT.w(bias=.16))
    for g in p.get('gear',()):
        if g=='cargo':
            goods.barrel(n,(64,DK,-28),9,22); goods.barrel(n,(70,DK,-8),9,22); goods.crate(n,(-52,DK,-30),(10,9,10),14)
        if g=='morecargo':
            goods.crate(n,(-8,DK,-32),(11,10,11),-8); goods.sack(n,(40,DK,26),.95,20); goods.sack(n,(38,DK+2,-34),.9,-30)
        if g=='coils':
            for x,z in ((66,30),(-56,32)):
                for i in range(3): n.ring((x,DK+2+1.7*i,z),(0,1,0),8-.6*(i%2),1.1,ROPE)
    pl=p.get('plank')                                                        # the gangplank: 0 stowed, else its angle
    if pl is None: n.box((6,DK+4,30),(34,1.3,6),.5,boards(OAK.w(bias=.1),4,2,0,999))
    else:
        a=A(6,hs(6)+2,hw(6)-1); e=a+A(0,-math.sin(math.radians(pl))*78,math.cos(math.radians(pl))*78)
        d=nrm(e-a); up=nrm(A(0,d[2],-d[1])); R=np.array([A(1,0,0),up,np.cross(A(1,0,0),up)]).T
        n.box((a+e)/2,(11,1.4,40),.5,boards(OAK.w(bias=.14),5,0,2,999),R=R)
        for k in range(1,8): c=a+d*(k*10); n.box(c+up*1.8,(10,.9,1.1),.3,WALNUT.w(bias=.12),R=R)
        for x in (-11,11): n.chain([a+A(x,9,-2),(a+e)/2+A(x,6,0),e+A(x,1,0)],[.6]*3,ROPE,.2)
    if p.get('anchor'):                                                        # anchor cable down into the water
        n.curve([A(108,hs(108)-9,hw(108,hs(108)-9)),A(122,24,hw(108)+8),A(134,-6,hw(108)+14)],1.0,1.0,ROPE,14,.2)
    else:
        a=A(112,hs(112)-14,hw(112,hs(112)-14)+2.5)
        n.cone(a+A(0,9,0),a+A(0,-13,0),1.8,1.8,IRON.w(bias=.14)); n.ring(a+A(0,11,0),(0,0,1),3.0,1.0,IRON.w(bias=.14))
        n.curve([a+A(-11,-7,0),a+A(-6,-14,0),a+A(0,-15,0),a+A(6,-14,0),a+A(11,-7,0)],1.6,1.6,IRON.w(bias=.14),n=6,k=.4)
    m=p.get('moor')
    if m is not None:
        for x,dx in ((-128,-34),(112,30)):
            a=A(x,hs(x)-3,hw(x,hs(x)-3)); d=a[1]-1; n.curve([a,a+A(dx*.35,-d*.5-m,9),a+A(dx*.7,-d*.86-m*.5,17),a+A(dx,-d,24)],.95,.95,ROPE,14,.2)
            n.ell(a,2.4,IRON)
    return n
# ---------------------------------------------------------------- sails
def canvas(band=None,sm=15,seed=4):
    def p(l,q,nn):
        y,z=q[:,1],q[:,2]
        r=l+grain(y*.7,z*.4,seed)*.12
        r=np.where(((z+400)%sm)<1.0,r-.14,r)
        if band is None: return r
        y0,y1=band; m=(y>y0)&(y<y1); r=np.where((np.abs(y-y1-7)<1.6)&(((z+200)%11)<1.2),r-.22,r)
        return _multi(r,l,[(m,BAND)])
    return CANVAS.w(p)
def square(n,mx,yt,yb,wt,wb,brace,state,t,band=True):
    """a square sail: yard along local z, belly toward the bow"""
    s=n.at((mx,0,0),ry(brace)); ph=t*math.pi/2; off=6.0
    s.cone((off,yt,-wt-6),(off,yt,wt+6),2.2,2.2,woodgrain(OAK.w(bias=.14),2))
    s.ring((off-3,yt,0),(0,1,0),4.0,1.2,IRON)
    if state=='rolled':
        K=13; pts=[]; rs=[]
        for i in range(K):
            u=i/(K-1)*2-1; sag=3.0*(1-u*u)+2.4
            pts.append(A(off+1.6,yt-sag*.8,u*wt)); rs.append(2.0+sag*.55+(1.0 if i%2 else -.3))
        s.chain(pts,rs,canvas(sm=7).w(lambda l,q,nn:l+grain(q[:,2],q[:,1]*.5,9)*.6-np.where(((q[:,2]*.9+q[:,1]*2.3+300)%9)<1.6,.13,0)),k=1.0)
        for i in (2,6,10): s.ring(pts[i],(0,0,1),rs[i]+.6,.9,ROPE)
        return
    H=yt-yb
    if state=='half': H*=.5
    Nu,Nv=13,13; G=np.zeros((Nv,Nu,3))
    for i in range(Nv):
        v=i/(Nv-1)
        for j in range(Nu):
            u=j/(Nu-1)*2-1; hwid=wt+(wb-wt)*v*(1 if state!='half' else .5)
            y=yt-v*H+(1-u*u)*9*v**3; z=u*hwid; x=off
            if state=='full':
                x+=(16+1.8*math.sin(ph+v*2.5))*(1-.7*u*u)*math.sin(math.pi*min(1,v*.84+.05))*(H/70)**.5
            elif state=='slack':
                x+=2.5+math.sin(u*9+v*2+ph)*3.4*v+math.sin(v*7+ph)*1.2; y+=-(1-u*u)*5*v*v+math.sin(u*8+ph)*2.6*v**2; z*=1-.07*v
            else:
                x+=3+math.sin(v*17+u*3+ph)*3.0*v; y+=math.sin(u*9+ph)*2.6*v
            G[i,j]=(x,y,z)
    yb_=yt-H
    bd=(yt-H*.66,yt-H*.46) if band and state!='half' else None
    s.sheet(G,.75,canvas(bd),k=.3)
    for line in (G[0],G[-1],G[:,0],G[:,-1]): s.chain(list(line),[.8]*len(line),ROPE,.2)
    if state=='half':
        roll=[G[-1,j]+A(1.5,0,0) for j in range(Nu)]; s.chain(roll,[2.6+(j%2)*.8 for j in range(Nu)],canvas(sm=7),k=1.0)
    for j,z in ((0,1),(-1,1)):
        c=G[-1,j]; w=s.P(c); d=n.inv(w); dk=A(d[0]-10,hs(d[0]-10)+1,math.copysign(hw(d[0]-10)-2,d[2]))
        n.cone(d,dk,.68,.68,ROPE)
def gaff(n,state,swing,t):
    s=n.at((MMX,0,-3),ry(swing)); ph=t*math.pi/2; away=-1 if abs(swing)<20 else 1
    T=A(-5,66,0); C=A(-98,76,0); Th=A(-5,170,0); Pk=A(-78,216,0)
    s.cone((-3,64,0),(-102,75,0),2.6,2.0,woodgrain(OAK.w(bias=.14),0))
    if state=='rolled':
        K=12; pts=[]; rs=[]
        for i in range(K):
            u=i/(K-1); sag=2.5*math.sin(math.pi*(.1+u*.8))+1.6
            pts.append(T*(1-u)+C*u+A(0,4.5+sag*.3,1+(i%2)*.8)); rs.append(2.0+sag*.7+(1.0 if i%2 else -.4))
        s.chain(pts,rs,canvas(sm=7).w(lambda l,q,nn:l+grain(q[:,0],q[:,1]*.55+q[:,2]*.55,9)*.6-np.where(((q[:,0]*.9+q[:,1]*2.2+300)%9)<1.6,.13,0)),k=1.0)
        for i in (2,5,9): s.ring(pts[i],nrm(C-T),rs[i]+.6,.9,ROPE)
        s.cone((-3,84,0),(-74,92,0),2.2,1.6,woodgrain(OAK.w(bias=.14),0))
        return
    if state=='half': Th=A(-5,122,0); Pk=A(-84,158,0)
    Nu,Nv=12,15; G=np.zeros((Nv,Nu,3))
    for i in range(Nv):
        v=i/(Nv-1)
        for j in range(Nu):
            u=j/(Nu-1); p=(T*(1-u)+C*u)*(1-v)+(Th*(1-u)+Pk*u)*v
            bu=math.sin(math.pi*u); bv=math.sin(math.pi*min(1,v*.9+.05))
            if state=='full': p=p+A(0,bu*(1-v)*4,away*bu*bv*(14+1.5*math.sin(ph+v*3)))
            else:
                p=p+A(math.sin(v*8+ph)*1.6*u,-bu*(1-v)*7,math.sin(u*10+v*3+ph)*3.6*bu*(1-v*.4))
                p[1]+=math.sin(u*7+ph)*2.0*u*(1-v)
            G[i,j]=p
    def paint(l,q,nn):
        x,y=q[:,0],q[:,1]; r=l+grain(y*.6,x*.4,6)*.12; return np.where(((x+y*.22+400)%14)<1.0,r-.14,r)
    s.sheet(G,.75,CANVAS.w(paint),k=.3)
    for line in (G[0],G[:,0],G[:,-1]): s.chain(list(line),[.8]*len(line),ROPE,.2)
    s.cone(Th+A(3,-3,1.2),Pk+A(-5,3,1.2),2.4,1.7,woodgrain(OAK.w(bias=.14),0))
    s.cone(Pk,A(0,MTOP-30,0),.6,.6,ROPE)
    n.cone(n.inv(s.P(C)),(-132,hs(-132)+4,0),.6,.6,ROPE)
def jib(n,state,t,cz=12):
    T=A(172,92,0); Hd=A(FMX+6,FTOP*.86,0); C=A(84,88,cz); ph=t*math.pi/2
    if state in ('rolled',):
        K=14; pts=[T+(Hd-T)*(i/(K-1)*.62)+A(-1,-1.5,0) for i in range(K)]
        n.chain(pts,[1.8+2.4*math.sin(math.pi*min(1,i/(K-1)*.9+.05))+(.5 if i%2 else -.3) for i in range(K)],canvas(sm=7),k=1.0); return
    if state=='half': Hd=T+(Hd-T)*.62
    Nu,Nv=8,12; G=np.zeros((Nv,Nu,3))
    for i in range(Nv):
        v=i/(Nv-1); l=Hd+(T-Hd)*v; r=Hd+(C-Hd)*v
        for j in range(Nu):
            u=j/(Nu-1); p=l*(1-u)+r*u; bu=math.sin(math.pi*u); bv=math.sin(math.pi*v*.9+.1)
            if state=='full': p=p+A(bu*v*3,0,bu*bv*(11+1.4*math.sin(ph+v*4)))
            else: p=p+A(0,-bu*v*8,math.sin(u*9+v*4+ph)*3.2*bu*v)
            G[i,j]=p
    n.sheet(G,.7,CANVAS.w(lambda l,q,nn:l+grain(q[:,0]*.6,q[:,1]*.4,8)*.12-.02),k=.3)
    for line in (G[:,0],G[:,-1],G[-1]): n.chain(list(line),[.75]*len(line),ROPE,.2)
    n.cone(G[-1,-1],(72,hs(72)+2,hw(72)-3),.55,.55,ROPE)
def sails(n,p,view):
    st=p.get('sail','full'); t=p.get('t',0); br=p.get('brace',-56 if view=='side' else -16); sw=p.get('swing',-12 if view=='side' else -6 if st=='rolled' else -36)
    cz=12 if view=='side' else 40
    if st=='half':
        square(n,FMX,142,76,50,56,br,'half',t); square(n,FMX,196,150,34,46,br,'rolled',t,False); gaff(n,'half',sw,t); jib(n,'half',t,cz)
    else:
        square(n,FMX,142,76,50,56,br,st,t); square(n,FMX,196,150,34,46,br,st,t,False); gaff(n,st,sw,t); jib(n,st,t,cz)
def flags(n,p):
    t=p.get('t',0); ph=t*math.pi/2
    calm=p.get('sail')in('slack','rolled')
    for x,top,L,hgt,m in ((MMX,MTOP+9,56,13,TEAL),(FMX,FTOP+9,30,8,OCHRE)):
        G=np.zeros((3,10,3))
        for i in range(10):
            u=i/9
            w=math.sin(u*6-ph)*3.0*u; half=hgt*.5*(1-u*.8)
            if calm: xx,yy=x+2+u*L*.42,top-u*u*L*.45; zz=math.sin(u*9+ph)*2.0*u
            else: xx,yy,zz=x+2+u*L,top-u*3+math.sin(u*5-ph)*2.4*u,w
            for k in range(3): G[k,i]=(xx,yy+half*(1-k),zz)
        band=m.w(lambda l,q,nn,T=top:l+np.where(np.abs(q[:,1]-(T-1))<1.6,.28,.06))
        n.sheet(G,.75,band if not calm else m,k=.3)
# ---------------------------------------------------------------- put together
SZ=(440,340); FT=(214,56)
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
def scene(p): return N().at((0,p.get('y',0),0),rz(p.get('pitch',0))@rx(p.get('roll',0)))
def sh(n,yaw): b=shot(n,yaw=yaw,size=SZ,foot=FT,water=0,own=n.fr); b.n=n; b.yaw=yaw; return b
def diff(a,b): k=(a!=b).any(-1); r=np.zeros_like(a); r[k]=a[k]; return r
FRONT={'side':lambda x,y,z:(z>30)&(x<150),'down':lambda x,y,z:x>60,'up':lambda x,y,z:x<-108}
def despeck(a,small=12):
    """drop stray dots left where a rope is finer than a pixel"""
    L,n=nd.label(a[...,3]>0,np.ones((3,3)))
    if n>1:
        c=np.bincount(L.ravel()); a[(c[L]<small)&(L>0)]=0
    return a
def ship_(p,yaw=10,crew_=(),carry=None):
    v=view(yaw); n=hull(p)
    if carry: carry(n)
    bh=sh(n,yaw); bc=bh
    for who,pose,at,tR,tL in crew_:
        ch=crew.cast(who); pose=dict(pose); pose['yaw']=yaw+pose.pop('face',0)
        bc=fb.aboard(bc,pose,at,tR=tR,tL=tL,who=who)
    s=scene(p); sails(s,p,v); bs=sh(s,yaw)
    f=scene(p); flags(f,p); bf=sh(f,yaw)
    h=done(bh); c1=mix(bh,bs); c2=mix(c1,bf)
    img=done(mix(mix(bc,bs),bf))
    r=dict(img=despeck(img),hull=despeck(h),sails=diff(done(c1),h),flag=diff(done(c2),done(c1)),front=front(bh,FRONT[v]),water=lap(bh,p.get('t',0),seed=13,deep=3))
    r['pts']={k:[round(float(c),1) for c in bh.px(ry(-yaw)@n.P((x,y+1,z)))[:2]] for k,(x,z,y) in SEATS.items()}
    return r
def stand(face=0,**k): return dict(dict(face=face,lean=0,bob=0,fR=(.08,0,.16),fL=(-.12,0,.18),eR=(-.4,-.7,.8),eL=(-.4,-.7,.8),hR=(.10,-.86,.22),hL=(.02,-.88,-.22)),**k)
def helmsman(i,turn=0): return ('fisher',stand(0,bob=(0,-1,0,-1)[i%4],eR=(-.7,-.5,.6),eL=(-.7,-.5,.6)),(-106,QD+1,0),(-90,QD+27+turn,11),(-90,QD+26-turn,-11))
def hand(i,x=4,z=20,face=60): return ('dock_worker',stand(face,bob=(0,-1,0,-1)[(i+1)%4]),(x,DK+1,z),None,None)
RUN=[dict(pitch=.8,roll=1.8,y=0),dict(pitch=.2,roll=1.2,y=1.4),dict(pitch=-.9,roll=1.7,y=.2),dict(pitch=-.2,roll=2.4,y=-1.1)]
CALM=[dict(pitch=0,roll=.9,y=0),dict(pitch=.2,roll=.3,y=.6),dict(pitch=0,roll=-.6,y=0),dict(pitch=-.2,roll=0,y=-.6)]
GEAR=['cargo','coils']
def sailing(yaw,i,lit=False):
    r=dict(RUN[i])
    if view(yaw)!='side': r['roll']=[1.2,.2,-1.2,-.2][i]
    return ship_(dict(r,sail='full',t=i,gear=GEAR,lit=lit),yaw,[helmsman(i,(0,2,0,-2)[i]),hand(i,4,-26 if view(yaw)=='up' else 20)])
def slack(i): return ship_(dict(CALM[i],sail='slack',t=i,gear=GEAR),10,[helmsman(i),hand(i)])
def making(i):
    st=['rolled','half','slack','full'][i]
    return ship_(dict(CALM[i],sail=st,t=i,gear=GEAR),10,[helmsman(i),hand(i,-42,22,180)])
def moored(yaw,i): return ship_(dict(CALM[i%4],sail='rolled',t=i,gear=GEAR,moor=(0,2,.5,-1.5)[i%4],anchor=False),yaw,[hand(i,30,24,80)] if i%2 else [])
PLANK=[None,4,22,33]
def lowering(i): return ship_(dict(CALM[i],sail='rolled',t=i,gear=GEAR,moor=(0,2,.5,-1.5)[i],plank=PLANK[i]),10,[hand(i,6,30,80)])
def loading(i):
    """a docker walks up the plank with a sack on the shoulder"""
    a=A(6,hs(6)+2,hw(6)-1); e=a+A(0,-math.sin(math.radians(33))*78,math.cos(math.radians(33))*78)
    u=(.94,.66,.40,.10)[i]; feet=a+(e-a)*u+A(0,2.6,0)
    step=[((.24,.10,.14),(-.20,0,.14)),((.02,.02,.14),(.02,.10,.14)),((-.20,0,.14),(.24,.10,.14)),((.02,.10,.14),(.02,.02,.14))][i]
    ch=crew.cast('dock_worker'); 
    pose=stand(-100,lean=12,bob=(-3,-1,-3,-1)[i],fR=step[0],fL=step[1])
    bag=feet+A(11,70,-1)
    return ship_(dict(CALM[i],sail='rolled',t=i,gear=GEAR+['morecargo'],moor=(0,2,.5,-1.5)[i],plank=33),10,[('dock_worker',pose,tuple(feet),tuple(bag+A(5,2,4)),None)],carry=lambda n:goods.sack(n,tuple(bag),.72,20))
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='sailing-ship','Small sailing ship',(70,44,30),SZ,FT,2
WHAT='A small two-masted ship: square sails on the foremast, a gaff sail and jib, a stern cabin with windows and a lantern, a wheel on the quarterdeck, a gangplank. The hull, sails and flags are also saved as separate layers.'
BESIDE=[('fisher','01_stand_down_1')]
ROUGH='- To change the sails without redrawing the ship, draw `hull/`, then `sails/`, then `flag/`. `img` (frames/) also has the crew aboard.\n'
ROWS=[('Sailing side',[lambda i=i:sailing(10,i) for i in range(4)],'12 12 12 12','sea'),
 ('Sailing down',[lambda i=i:sailing(90,i) for i in range(4)],'12 12 12 12','sea'),
 ('Sailing up',[lambda i=i:sailing(-90,i) for i in range(4)],'12 12 12 12','sea'),
 ('Night',[lambda i=i:sailing(10,i,True) for i in range(4)],'12 12 12 12','sea'),
 ('Slack sails',[lambda i=i:slack(i) for i in range(4)],'18 18 18 18','sea'),
 ('Making sail',[lambda i=i:making(i) for i in range(4)],'30 22 18 30','sea'),
 ('Moored',[lambda i=i:moored(10,i) for i in range(4)],'20 20 20 20','sea'),
 ('Moored down and up',[lambda:moored(90,0),lambda:moored(-90,1)],'30 30','sea'),
 ('Lowering the plank',[lambda i=i:lowering(i) for i in range(4)],'30 14 14 30','sea'),
 ('Loading',[lambda i=i:loading(i) for i in range(4)],'14 14 14 14','sea')]
CLIP=[('Sailing side',5,5),('Slack sails',2,0),('Making sail',2,0),('Loading',3,0),('Night',3,3)]
