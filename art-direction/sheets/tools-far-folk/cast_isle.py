"""The ISLAND place, everyday people: island man, island woman, island boy, island grandmother. Sea greens, coral, white; the net collar with glass floats."""
from far import *
CAST={}; I3=np.eye(3)
SEAG=M('4fa58c'); SEAL=M('86c2a4'); FOAMD=M('c9cdb8'); WATR=M('4f9fb0',gloss=.3); SPR=Mat('5fa9ba 8fcbd4 c4e8ea eefafa ffffff',bias=.05); SNOWH=Mat('8a828c b8b0b4 dcd5d2 f3ede4 fffdf6',bias=.05); BASK=M('b98a4e'); BASKD=M('8a5f30'); SHELLP=M('e8b8a0'); CORALL=M('ef8a70'); ROPE=M('c8a468')
def sleeveless(kind='none',**k): return dict(kind=kind,**k)
def netc(m=CORD,fl=(GLASS,GLASSB),n=10,L=9,k=1.0,rc=.72,rf=2.1,wide=1.0):
    """the net collar, in cord thick enough to read: a neck ring, a net over the shoulders, glass floats along the edge"""
    def go(F):
        b,S=F.b,F.S; R=F.Rc; o=F.nb+R@V(.2,-1.0,0); S.add(5,[*o,*R[:,0],*R[:,2],4.6*b.hs*.95,1.35,1.0],o,9,m); lb=b.limb; bx=max(b.ch[0],b.be[0]*.72)
        def at(a,t):
            a=2*math.pi*a/n; c,s=math.cos(a),math.sin(a); q=min(1,t/.5); X=4.2+(b.ch[0]+1.3-4.2)*q**.8+1.4*max(0,t-.5)+(bx-b.ch[0])*t; Z=4.4+(b.sw+3.3*lb-4.4)*q*wide+2.4*lb*max(0,(t-.5)/.5)**.6
            yf=b.tl*1.02-1.6*q-L*k*max(0,t-.25); ys=b.tl+4.6*lb+1.0*(1-q)-(L*.95*k+1.5)*max(0,(t-.45)/.55)**1.3; return F.C(c*X-.3,yf*(1-abs(s)**1.6)+ys*abs(s)**1.6,s*Z)
        T=(.12,.56,1.0)
        for i in range(n):
            for r_ in range(2):
                s0=.5*(r_%2); S.cone(at(i+s0,T[r_]),at(i+s0+.5,T[r_+1]),rc,rc,m,0); S.cone(at(i+s0,T[r_]),at(i+s0-.5,T[r_+1]),rc,rc,m,0)
            q=at(i,1.0); S.ell(q-V(0,1.4,0),F.Rc,V(1,1,1)*rf*b.limb**.3*(1.0 if i%3 else 1.18),fl[i%len(fl)])
    return go
def gownc(m,L=.80,flare=7,fold=8,depth=.12,y=.75,cols=25,lift=0,sway=1.0):
    """gown() from the kit, but it settles on the ground when the wearer kneels or sits"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*y,0); L_=(b.hip+F.yw*y)*L; mx=max(4,o[1]-1.4); lost=max(0,L_-mx) if not F.p.get('air') else 0
        tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.88+lift,max(b.pz,b.be[2])*.94+lift,L_-lost,flare*F.p.flare+lost*.22,m,-180,180,rows=5,cols=cols,fold=fold,depth=depth,sway=sway)
    return go
def tail(m,a=38,w=11,L=.34,bandm=None,lift=1.1):
    def go(F):
        if F.p.get('notail'): return
        b=F.b; o=F.W(b.be[0]*.05,F.yw*.75,0); G=tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.88,max(b.pz,b.be[2])*.94,(b.hip+F.yw*.75)*L,7*F.p.flare*L*1.25,m if bandm is None else C_(m,(band(.62,.80),bandm)),a-w,a+w,rows=4,cols=4,fold=0,depth=0,lift=lift,nk=1.0)
    return go
def knot(m,z=1,y=2.6):
    """the knot of a wrapped skirt, at one hip"""
    def go(F):
        b=F.b; q=F.W(b.be[0]*.62,y,max(b.pz,b.be[2])*.80*z+1.4*z); S=F.S; S.ell(q,F.Rp,(2.3,2.0,2.3),m); w=A(*F.p.wind)*.15
        for d in(-1,1): S.chain([q,q+F.Rp@V(1.2,-3.4,1.6*d)+w*.4,q+F.Rp@V(1.6,-8.0,2.4*d)+w],[1.1,1.9,1.5],m,.4)
    return go
def shorthem(m,t=.66): return lambda F:[F.S.cone(F.W(0,0,F.b.pz*.62*k)+(F.kn[k]-F.W(0,0,F.b.pz*.62*k))*t,F.W(0,0,F.b.pz*.62*k)+(F.kn[k]-F.W(0,0,F.b.pz*.62*k))*(t+.14),6.2*F.b.limb,6.3*F.b.limb,m,.3) for k in(1,-1)] and None
def armband(m,t=.5): return lambda F:[F.S.cone(F.C(0,F.b.tl,F.b.sw*k)+(F.el[k]-F.C(0,F.b.tl,F.b.sw*k))*(t-.06),F.C(0,F.b.tl,F.b.sw*k)+(F.el[k]-F.C(0,F.b.tl,F.b.sw*k))*(t+.08),3.7*F.b.limb,3.6*F.b.limb,m,.2) for k in(1,-1)] and None
def h_mane(r=2.8,seed=4,vol=1.04,brow=ROPE):
    """thick curls kept off the face, with a cord round the brow"""
    def go(F):
        cap(F,1.0); rr=np.random.default_rng(seed); h=F.b.hs
        for el,n,a in((84,1,0),(58,6,150),(32,8,138),(6,8,112),(-18,7,104),(-36,5,80)):
            for i in range(n): z=math.radians(-a+2*a*(i+.5)/n); e=math.radians(el); q=V(-math.cos(e)*math.cos(z),math.sin(e),math.cos(e)*math.sin(z))*V(7.6,7.6,7.2)*vol+V(-1.4,1.0,0)+V(*rr.uniform(-.5,.5,3)); F.S.ell(F.P(*q),F.Rh,V(1,1,1)*r*h*rr.uniform(.88,1.15),F.hairm)
        [F.S.ell(F.P(4.6-abs(z)*.22,6.4-abs(z)*.14,z),F.Rh,V(1,1,1)*r*.80*h,F.hairm) for z in(-4,-1.4,1.4,4)]
        if brow: ring_h(F,3.9,7.3,7.1,1.05,brow,tip=10,x=-.9)
    return go
# ================================================================ ISLAND MAN
CAST['man']=person('Island man','big','olive',h_mane(),'33211c',title='you can hear him from the next island',trunk=T_(LAGOD,(twave(4.6,1.3,.8),LAGO)),seat=FOAMD,colour=(36,120,118),bodyx=dict(hip=36,tl=23.5,sw=10.6,be=(9.4,9.2,10.4),pz=9.2,ch=(8.0,8.8,10.4),limb=1.22,hunch=0,hand=1.22,boot=1.06,neck=6.0),
  legs=dict(kind='shorts',m=FOAMD,shoe='slipper',boot=barefeet('olive')),arms=dict(kind='none'),beard=beard(4.6,1.16),face=dict(nose='broad',fat=.7,eye=(74,56,38)),
  extras=[netc(n=11,L=9.5),sash(CORAL,3.4,2.8),tail(CORAL,-34,12,.40,bandm=FOAM),shorthem(LAGO)])
# ================================================================ ISLAND WOMAN
def h_sea(L=17,seed=3,pin=CORAL):
    """long hair, heavy with sea water. wring=1: gathered over the near shoulder into the hands"""
    def go(F):
        h=F.b.hs; hw=F.p.get('wring')
        if hw:
            cap(F,1.02); swept(F,(-4.0,-3.4),seed=seed); bangs(F,'back',1.0); a=F.P(-4.6,-4.2,5.4); b1,b2=(F.w[-1],F.w[1]) if F.w[-1][1]>F.w[1][1] else(F.w[1],F.w[-1]); d=nrm(b2-b1); e=b2+d*6.5; P=[a,a+(b1-a)*.55+V(0,1.6,0),b1,b2,e]; F.S.chain(P,[3.4*h,3.0*h,2.4*h,2.3*h,1.0*h],F.hairm,.6)
            if hw==2: n=8; [F.S.ell(b1+(b2-b1)*(i/(n-1))+nrm(np.cross(d,V(0,0,1)))*(1.0 if i%2 else -1.0),frame(d,V(0,.2,1)),V(2.0,2.9,2.7)*h*.9,F.hairm) for i in range(n)]
        elif F.p.get('toss'):
            cap(F,1.02); r=np.random.default_rng(4); around(F,[(50,6,L*.9,3.0),(24,7,L*1.1,3.0),(0,7,L*1.1,2.9)],lambda q,r:q*.35+V(-.85,.55,0)+V(*r.uniform(-.2,.2,3)),seed,droop=.30); bangs(F,'back',1.0)
        else:
            cap(F,1.03); around(F,[(32,7,L*.95,3.1),(6,8,L,3.1),(-14,7,L*.92,2.9)],lambda q,r:q*V(.45,0,.45)+V(-.10,-1,0),seed,droop=.0,az=(-106,106)); bangs(F,'part',1.3)
        if pin: q=F.P(-1.0,4.0,7.2); F.S.ell(q,F.Rh,V(1.5,1.9,1.2)*h,GLASS)
    return go
CAST['woman']=person('Island woman','woman','deep',h_sea(),'1d1826',title='carries the boat, the oars and the conversation',trunk=T_(CORALD,(twave(12.2,1.1,.9),CORAL)),seat=CORAL,colour=(196,84,66),bodyx=dict(hip=37,tl=21.5,sw=8.6,ch=(5.8,7.2,7.6),be=(5.0,6.8,6.4),pz=7.6,limb=1.02,hs=1.10,hand=1.04,boot=.96,bust=1.1,ua=11.8,fa=11.6),
  legs=dict(kind='bare',shoe='slipper',boot=barefeet('deep')),arms=dict(kind='none'),face=dict(nose='broad',eye=(64,44,34),lash=1,earring=GLASS),
  extras=[gownc(C_(CORAL,(below(.84,.030,7),FOAM),(wave(.58,.040,6,.045),FOAM)),L=.74,flare=5.0,fold=6,depth=.07),netc(n=10,L=6.5,k=.9),sash(FOAM,3.2,2.2),knot(FOAM,-1),anklets(CORD,CORAL)])
# ================================================================ ISLAND BOY
def h_wet(L=5.6,seed=5):
    """wet hair: a few thick, shining points stuck to the head"""
    def go(F):
        cap(F,.99); around(F,[(66,4,L,2.7),(36,6,L,2.8),(8,7,L,2.6),(-14,6,L*.75,2.1)],lambda q,r:q*.30+V(-.10,-.85,0)+V(*r.uniform(-.22,.22,3)),seed,droop=.12); bangs(F,'mess',1.05); lock(F,(1.5,8.4,.6),(.35,.9,.2),3.8,1.4,.3)
    return go
def fpend(F): b=F.b; F.S.chain([F.C(-1,b.tl+2.2,3.2),F.C(b.ch[0]*.95,b.tl*.86,2.0),F.C(b.ch[0]*1.12,b.tl*.66,0),F.C(b.ch[0]*.95,b.tl*.86,-2.0),F.C(-1,b.tl+2.2,-3.2)],[.6]*5,CORD,.2); F.S.ell(F.C(b.ch[0]*1.22,b.tl*.56,0),F.Rc,(1.9,1.9,1.9),GLASSB)
CAST['boy']=person('Island boy','child','fair',h_wet(),'8a3f22',title='it does not even hurt',trunk=T_(FOAM,(lambda x,y,z:((y+1)%5)<2.2,SEAG)),seat=CORAL,colour=(44,128,108),bodyx=dict(hip=23,tl=14.4),
  legs=dict(kind='shorts',m=CORAL,shoe='slipper',boot=barefeet('fair')),arms=dict(kind='none'),face=dict(nose='button',eye=(60,110,110),ear=1.15,ez=2.5),
  extras=[shorthem(FOAM),belt(ROPE,1.6,1.0),fpend])
# ================================================================ ISLAND GRANDMOTHER
def h_cloud(pins=CORAL):
    """white hair in one soft roll round the face and a big loose knot low at the back, pinned with little branches of coral"""
    def go(F):
        cap(F,1.0); S=F.S; h=F.b.hs; g=S.grp()
        for i in range(9): a=math.radians(-112+28*i); y=7.3-4.6*(i-4)**2/16+(.7 if i%2 else -.4); S.ell(F.P(4.5*math.cos(a)-.2,y,7.2*math.sin(a)),F.Rh,V(2.9,2.8+.4*(i%2),2.8)*h,F.hairm,.3,g)
        for x,y,z,r in((-1.2,9.2,2.6,2.7),(-1.4,9.4,-2.4,2.6),(-4.4,8.4,4.2,2.9),(-4.6,8.8,0,3.1),(-4.4,8.2,-4.2,2.9),(-6.8,3.6,3.4,3.6),(-6.8,3.6,-3.4,3.6),(-6.0,-1.4,5.2,3.0),(-6.0,-1.4,-5.2,3.0)): S.ell(F.P(x,y,z),F.Rh,V(1,1,1)*r*h,F.hairm,.35,g)
        c=(-10.6,1.6,0); S.ell(F.P(*c),F.Rh,V(4.6,4.8,5.2)*h,F.hairm,1.2,g); [S.ell(F.P(c[0]-1.6,c[1]+2.6*math.cos(t),2.9*math.sin(t)),F.Rh,V(3.0,2.8,2.9)*h,F.hairm,1.0,g) for t in(0,1.57,3.14,4.71)]
        for o,d,k0 in(((-3.0,8.6,5.8),(-.25,1,.55),.95),((-10.5,5.4,2.4),(-.35,1,.35),.8)):
            q=F.P(*o); u=nrm(F.Rh@V(*d)); s=nrm(np.cross(u,F.Rh@V(.55,0,1))); k=h*k0; S.chain([q,q+u*3.6*k,q+u*7.0*k],[1.15*k,1.05*k,.85*k],pins,.3)
            for j,l in((1,3.0),(-1,4.4)): S.cone(q+u*l*k,q+u*(l+2.2)*k+s*2.8*j*k,.95*k,.8*k,pins)
    return go
CAST['grandmother']=person('Island grandmother','gran','brown',h_cloud(),'e8e2da',title='let me look at you. You are too thin',trunk=T_(SEAG,(twave(5.0,1.0,1.0),LAGOD)),seat=SEAG,colour=(56,132,108),hairm=SNOWH,browm=SNOWH,bodyx=dict(hip=26,hunch=10,tl=18.5,sw=8.2,be=(9.2,8.0,9.6),pz=10.0,ch=(7.4,7.2,8.2)),
  legs=dict(kind='bare',shoe='slipper',boot=barefeet('brown')),arms=dict(kind='short',m=SEAG),face=dict(nose='broad',fat=.9,age=1,eye=(58,40,32),earring=CORAL),
  extras=[gownc(C_(SEAG,(below(.82,.035,8),FOAM),(wave(.56,.045,7,.050),LAGOD)),L=.82,flare=6.0,fold=6,depth=.06),netc(n=11,L=6.0,k=.9,fl=(GLASS,GLASS,GLASSB)),anklets(CORD,CORAL)])
MN=CAST['man']; W=CAST['woman']; BO=CAST['boy']; GM=CAST['grandmother']
MN['stand']=dict(HIPS,brow=2,mouth='smile'); MN['gait']=dict(step=.24,up=.10,sway=5,bob=1.4,arm=.30,out=.17)
W['stand']=dict(ONEHIP,htilt=-3); W['gait']=dict(step=.26,up=.11,sway=3,arm=.30)
BO['stand']=dict(BEHIND,htilt=5); BO['gait']=dict(step=.31,up=.19,bob=1.5,arm=.44)
GM['stand']=dict(FOLDED); GM['gait']=dict(step=.15,up=.06,sway=7,arm=.20,lean=2,bob=.8)

# ---------------------------------------------------------------- things
def cam(): q=nrm(VIEWI@V(0,0,1)); u=nrm(np.cross(V(0,1,0),q)); return q,u,np.cross(q,u)
def conch(F,tip,D,s=1.0):
    """a great spiral shell with its point cut off to blow through"""
    S=F.S; D=nrm(D); R=frame(D,V(0,1,.05)); g=S.grp()
    S.cone(tip,tip+D*3*s,.9*s,1.5*s,ROPE)
    for i,(d,r) in enumerate(((3.6,1.9),(6.2,3.0),(9.2,4.2),(12.6,5.4))): S.ell(tip+D*d*s,R,V(2.4+.35*i,r,r)*s,FOAM if i%2 else SHELLP,.6)
    for a in range(5): t=a*1.256+.5; o=R@V(0,math.cos(t),math.sin(t)); S.cone(tip+D*12.6*s+o*4.4*s,tip+D*13.0*s+o*7.6*s,1.5*s,.5*s,FOAM)
    c=tip+D*16.2*s; S.ell(c,R,V(3.6,4.8,5.0)*s,FOAM,1.0); S.ell(c+D*2.0*s-R[:,1]*.6*s,R,V(2.6,3.9,4.0)*s,CORALL); return c+D*4*s
def horn(F,D=(.9,.42,0),s=.9): e=conch(F,F.P(8.6,-4.4,0),F.Rp@A(*D),s); return e
def toots(F,D=(.9,.42,0)):
    e=horn(F,D); d=nrm(F.Rp@A(*D)); d=nrm(V(d[0],d[1],0)); n=V(-d[1],d[0],0)
    for k in(1,2): F.S.chain([e+d*(2.5+4.6*k)+n*w*(2.6+2.6*k)-d*abs(w)**2*(1.0+.9*k) for w in(-1,-.5,0,.5,1)],[.85]*5,FOAM,.2)
def lowhorn(F,h=1,D=(.2,.9,.0)): w=F.w[h]; d=nrm(F.Rp@A(*D)); conch(F,w-d*9,d,.9)
def paddle(F,h=1,back=(-13,15,2.5),front=9,L=30):
    """over the shoulder, blade up behind"""
    S=F.S; w=F.w[h]; b=F.C(back[0],F.b.tl+back[1],F.b.sw*(1 if h>0 else -1)+back[2]); D=nrm(b-w); e=w+D*L; S.cone(w-D*front,e,1.25,1.25,WOODL); S.cone(w-D*(front+.4),w-D*(front-3.4),1.9,1.9,CORAL); q,u,v=cam(); X=nrm(D-q*np.dot(D,q)); Y=np.cross(q,X); R=frame(X,Y)
    S.plate(e+X*1.5,R,[(-3,-1.4),(2,-4.2),(11,-5.2),(17,-3.4),(18.6,0),(17,3.4),(11,5.2),(2,4.2),(-3,1.4)],.6,.6,PADM)
PADM=Mat('6b4424 966537 c08c50 dfb679 f3d9a4'); PADM.pat=lambda l,loc,n,info:(l,[((loc[:,0]>8+1.0*np.sin(loc[:,1]*1.2))&(loc[:,0]<12.4+1.0*np.sin(loc[:,1]*1.2)),LAGO)])
def drops(F,c,n=6,rx_=6,fall=12,seed=2,k=1.0):
    rr=np.random.default_rng(seed)
    for i in range(n): F.S.ell(c+V(rr.uniform(-rx_,rx_),-rr.uniform(0,fall),rr.uniform(-1,4)),I3,V(1.0,1.5,1.0)*k*rr.uniform(.8,1.25),SPR)
def crab(F,c,k=1.0,claws=(1,1),turn=0,d=None):
    """a small cross crab, seen from the front"""
    S=F.S; q,u,v=cam(); a=math.radians(turn); X=u*math.cos(a)+v*math.sin(a); Y=-u*math.sin(a)+v*math.cos(a); R=frame(X,Y); P=lambda x,y,z=0:c+(X*x+Y*y+q*z)*k; S.ell(P(0,3.2),R,V(5.6,3.2,3.6)*k,CORAL); S.ell(P(0,2.2,2.0),R,V(3.6,1.6,2.2)*k,CORALL)
    for z in(1,-1):
        S.cone(P(1.7*z,5.6,1),P(2.0*z,8.0,1.4),.7*k,.7*k,CORAL); S.ell(P(2.0*z,8.8,1.8),I3,V(1.25,1.35,1.25)*k,INKD)
        up=claws[0 if z>0 else 1]; e=P(8.0*z,4.2+3.4*up,1.5); S.chain([P(4.6*z,3.6,1),P(7.6*z,2.4+2.0*up,1),e],[1.1*k,1.1*k,1.2*k],CORAL,.4); S.ell(e+(X*.6*z+Y*1.8)*k,R,V(2.3,2.9,1.7)*k,CORAL); S.cone(e+(X*1.7*z+Y*3.6)*k,e+(X*.7*z+Y*6.2)*k,1.1*k,.5*k,CORAL); S.cone(e+(-X*.7*z+Y*3.6)*k,e+(-X*.1*z+Y*5.8)*k,.9*k,.4*k,CORALL)
        for i in range(3): S.chain([P((3.6+.6*i)*z,2.0,-.5),P((6.4+.9*i)*z,2.6-.4*i,-.5),P((7.2+1.0*i)*z,-.2,-.5)],[.8*k,.75*k,.6*k],CORALD,.2)
def meshnet(F,a,b,L=15,cols=6,rows=3,over=.15,fwd=5,fl=True,sag=2.0):
    """a piece of net held open between two hands"""
    S=F.S; f=F.Rp@V(1,0,0)
    def at(t,w): t2=t*(1+2*over)-over; return a+(b-a)*t2+V(0,-L*w-sag*4*t*(1-t)*(1-w),0)+f*fwd*math.sin(w*1.8)
    for r_ in range(rows):
        for j in range(cols):
            o=.5*(r_%2)
            for s in(.5,-.5):
                x0,x1=(j+.25+o)/cols,(j+.25+o+s)/cols
                if -.01<=x1<=1.01 and x0<=1.01: S.cone(at(x0,r_/rows),at(x1,(r_+1)/rows),.62,.62,CORD)
    S.chain([at(t,0) for t in np.linspace(0,1,6)],[.95]*6,ROPE,.1)
    if fl: [S.ell(at((j+.5)/5,1.0)-V(0,1.3,0),I3,(2.0,2.0,2.0),(GLASS,GLASSB)[j%2]) for j in range(5)]
    return at
def shuttle(F,h=1,d=(1,.1,0)): w=F.w[h]+F.a[h]*2.0; D=nrm(F.Rp@A(*d)); R=frame(D,V(0,1,.1)); F.S.box(w+D*2.5,R,(4.0,.8,1.5),.5,FOAM); F.S.cone(w+D*6,w+D*8.6,1.1,.4,FOAM)
def seatb(F,H=15,r=8.2):
    """an upturned basket to sit on"""
    c=G_(F,-2,0,0); drum(F.S,c+V(0,.5,0),F.Rp,H,r,r*.86,BASK); [F.S.add(5,[*(c+V(0,y,0)),*F.Rp[:,0],*F.Rp[:,2],r*k_,.95,1.0],c+V(0,y,0),r*1.4,BASKD) for y,k_ in((1.4,1.0),(H*.55,.95))]
def headbasket(F,load='fish',peek=0):
    c=F.P(-1.0,10.4,0)+V(0,4.2,0); r=9.0; S=F.S; F.S.add(5,[*F.P(-1.0,8.6,0),*F.Rp[:,0],*F.Rp[:,2],3.6,1.4,1.0],F.P(-1,8.6,0),8,FOAM); drum(S,c-V(0,3.6,0),F.Rp,6.6,r*.72,r*.98,BASK); [S.add(5,[*(c+V(0,y,0)),*F.Rp[:,0],*F.Rp[:,2],r*k_,.95,1.0],c,r*1.5,BASKD) for y,k_ in((-1.4,.86),(3.2,1.0))]
    if load: 
        for i,(x,z,d) in enumerate(((3,3.2,1),(-3,2.2,-1),(1,-3.4,1),(-1,0,-1))): fish(S,c+F.Rp@V(x,4.0+.9*(i==3)*2,z),F.Rp@V(d,.35,.5),9.5,FISHC if i%2 else None)
    if peek: crab(F,c+V(3.0,2.2 if peek==1 else 4.6,0),.82,(1,.2) if peek==1 else(1.3,1.3))
FISHC=Mat('5a2a28 98483c d4735a f0a486 fbdcc0',gloss=.3)
BOATM=Mat('5a3a22 85582f ab7a44 cda065 ecd09a'); BOATM.pat=lambda l,loc,n,info:(l,[((loc[:,1]>2.2+.9*np.sin(loc[:,0]*.42))&(loc[:,1]<5.4+.9*np.sin(loc[:,0]*.42)),FOAM),((loc[:,1]<-.6),BASKD)])
def boat(F,y=11.5,x=2,half=47,sw=0):
    c=F.P(-.5,8.2,0); c=V(c[0]+x,c[1]+y-8.0,c[2]); R=F.Rp@rz(sw); k=half/48; F.S.plate(c,R,[(-48*k,-3),(-39*k,-.5),(0,.2),(39*k,-.5),(48*k,-3),(46*k,2),(36*k,7),(18*k,9.4),(0,10),(-18*k,9.4),(-36*k,7),(-46*k,2)],6.5,2.2,BOATM)
def pond(F,x=62,r=24,z=0,m=WATR): F.S.ell(V(x,.2,z),I3,(r,.8,9),m)
def ripple(F,x,k=1.0): 
    for i in(1,2): F.S.add(5,[x,1.0,0,1,0,0,0,0,1,2.4*i*k*1.4,.45,2.2],V(x,1,0),14*k,SPR)
def shade_(F,r): F.S.ell(V(F.p.dx,.2,0),I3,(r*1.4,.5,r),M('5f6a5c'))
def leaf(F,h=1,tilt=0,L=17,W_=8.5,up=5):
    """a broad leaf on its stalk, for a fan"""
    S=F.S; w=F.w[h]; q,u,v=cam(); a=math.radians(90-tilt); D=u*math.cos(a)+v*math.sin(a); R=frame(D,np.cross(q,D)); S.cone(w-D*4.5,w+D*up,1.0,.9,GREENV); pts=[(0,0),(1.0,.62),(4.5,1.0),(9.5,.90),(14,.52),(17,0),(14,-.52),(9.5,-.90),(4.5,-1.0),(1.0,-.62)]; c=w+D*up+q*1.0; S.plate(c,R,[(x*L/17,y*W_) for x,y in pts],.45,.5,LEAFM); S.cone(c+q*.9,c+D*L*.92+q*.9,.7,.45,SEAL)
LEAFM=Mat('23452f 34683c 4f8f4a 7ab55e b2d884'); LEAFM.pat=lambda l,loc,n,info:l-.16*((((loc[:,0]-np.abs(loc[:,1])*.7)/4.0)%1)<.30)
def shell(S,c,k=1.0,m=SHELLP,m2=CORAL):
    """a small scallop facing the viewer"""
    q,u,v=cam(); R=frame(u,v); S.plate(c,R,[(-1.2*k,-2.0*k),(-3.6*k,1.0*k),(-2.2*k,3.2*k),(0,3.8*k),(2.2*k,3.2*k),(3.6*k,1.0*k),(1.2*k,-2.0*k)],.6*k,.6,m); [S.cone(c+q*1.1*k+(u*x*.2-v*1.4)*k,c+q*1.1*k+(u*x+v*2.4)*k,.42*k,.42*k,m2) for x in(-1.9,0,1.9)]
def handshell(F,h=1,k=1.25,m=SHELLP,m2=CORAL): shell(F.S,F.w[h]+F.a[h]*3.0+V(0,2.4,0),k,m,m2)
def sorting(F,x=22,left=5,toss=0):
    """a flat tray of shells and a bowl for the good ones"""
    S=F.S; c=G_(F,x,0,0); drum(S,c+V(0,.4,0),F.Rp,6,9.6,11,BASK,1); S.add(5,[*(c+V(0,6.4,0)),*F.Rp[:,0],*F.Rp[:,2],10.6,1.1,1.0],c,16,BASKD)
    for i in range(left): a=i*2*math.pi/max(1,left)+.4; shell(S,c+V(math.cos(a)*6.4,8.6+(i%2)*.8,math.sin(a)*4),1.0,(SHELLP,FOAM,CORALL)[i%3],(CORAL,LAGO,FOAM)[i%3])
def tide(F,x=40,h=1.0): water(F,x,86,1.25*h)
# ================================================================ ISLAND MAN: rows
JOY=dict(eye='happy',mouth='laugh')
MN['rows']=[('Laughs with all of him',[P_(REST,JOY,yaw=60,lean=-20,hpitch=22,bob=-1,hR=(.40,-.52,.06),hL=(.40,-.56,.0),eR=(-.3,-.4,1),eL=(-.3,-.4,1),fR=(.12,0,.26),fL=(.06,0,.26)),P_(REST,JOY,yaw=46,lean=34,hpitch=16,bob=-6,hR=(.46,-.74,.12),eR=(-.6,-.2,1),gR='open',hL=(-.10,-.50,.44),eL=(-.8,.2,1),fR=(-.10,0,.24),fL=(.18,.16,.22),pL=20),
   P_(REST,yaw=64,lean=-3,hpitch=4,eye='happy',mouth='smile',htilt=6,tear=1,hR=HIPS['hR'],eR=HIPS['eR'],hL=(.30,.20,.10),eL=(.0,-.7,1),gL='finger')],'10 10 40'),
 ('Blows the shell horn',[P_(yaw=54,lean=-10,hpitch=10,eye='shut',brow=2,mouth='oh',bob=1,hR=(.46,-.50,.16),hL=(.56,-.30,.02),eR=(-.6,-.3,.9),eL=(-.5,-.4,.9),held=(lambda F:conch(F,F.w[1]+F.Rp@V(2,1,5),F.Rp@V(.25,.42,-.9),.95),)),P_(yaw=30,lean=-6,hpitch=16,eye='shut',brow=1,mouth='flat',hR=(.62,.12,.0),hL=(.66,.30,-.06),eR=(-.3,-1,.6),eL=(-.2,-1,.6),fR=(-.12,0,.24),fL=(.18,0,.22),held=(toots,(.86,.52,0))),
   P_(yaw=58,lean=4,htilt=-8,hyaw=6,eye='side',brow=2,mouth='smile',hR=(.12,-.52,.40),eR=(-.8,-.2,.8),hL=(.10,.34,.44),eL=(-.1,-.4,1),gL='open',held=(lowhorn,1,(.25,.9,.25)))],'20 40 40'),
 ('Dances the empty boat',[P_(yaw=70,bob=-4,tilt=-9,htilt=8,eye='happy',mouth='grin',hL=(.30,-.04,.80),eL=(-.4,-.6,.8),hR=(.60,-.34,-.50),eR=(-.2,-.6,1),fR=(.0,0,.26),fL=(.14,.10,.62),pL=30,wind=(-3,0,0)),P_(yaw=70,bob=11,eye='happy',mouth='laugh',hR=(.06,.82,.42),hL=(.06,.82,.42),eR=(0,-.2,1),eL=(0,-.2,1),gR='open',gL='open',fR=(.10,.62,.36),fL=(.10,.62,.36),pR=-30,pL=-30,kR=(.4,.2,1),kL=(.4,.2,1),held=(shade_,13)),
   P_(yaw=70,bob=-4,tilt=9,htilt=-8,eye='happy',mouth='grin',hR=(.30,-.04,.80),eR=(-.4,-.6,.8),hL=(.60,-.34,-.50),eL=(-.2,-.6,1),fL=(.0,0,.26),fR=(.14,.08,.62),pR=4,tR=30,wind=(3,0,0)),P_(yaw=70,bob=-9,lean=4,eye='happy',mouth='laugh',hR=(.20,-.04,.90),hL=(.20,-.04,.90),eR=(-.4,-1,.3),eL=(-.4,-1,.3),gR='palm',gL='palm',fR=(.08,0,.50),fL=(.08,0,.50),tR=40,tL=40)],'10 8 10 20'),
 ('Off with the paddle',carry(MN,dict(hR=(.34,-.16,.10),eR=(-.4,-.9,.6),mouth='smile',held=(paddle,)),22),'9 9 9 9')]+FEEL()
# ================================================================ ISLAND WOMAN: rows
def lap(m,r=6.6):
    """thighs and shins under a skirt when sitting, in one piece"""
    def go(F):
        g=F.S.grp()
        for k in(1,-1): h=F.W(0,-1.5,F.b.pz*.45*k); n=F.kn[k]; F.S.chain([h,n,n+(F.an[k]-n)*.50+V(-1.5,0,0)],[r*1.2*F.b.limb,r*F.b.limb,r*.98*F.b.limb],m,2.6,g)
        a=(F.kn[1]+F.kn[-1])/2; F.S.ell(a+F.Rp@V(-3,-2.0,0),F.Rp,V(6.5,5.0,5.5)*F.b.limb,m,2.6,g)
    return go
sitw=lambda **k:P_(dict(yaw=40,bob=-15,lean=6,hpitch=-8,fR=(.44,0,.24),fL=(.38,0,.24),kR=(.6,1,.35),kL=(.6,1,.35)),k)
def mends(F,cord=0,pull=0):
    seatb(F); lap(CORAL)(F); at=meshnet(F,F.w[-1]+F.Rp@V(1,0,-6),(F.w[1] if not pull else F.C(F.b.ch[0]+13,1,F.b.sw*.5))+F.Rp@V(1,0,4),12,5,2,.10,6); shuttle(F,1,(.7,.5,.2) if pull else (.8,-.3,-.4))
    if pull: F.S.cone(at(.7,.1),F.w[1],.6,.6,CORD)
def showsnet(F): seatb(F); lap(CORAL)(F); meshnet(F,F.w[-1],F.w[1],17,6,3,.06,3)
hb=dict(hR=HIPS['hR'],eR=HIPS['eR'],lean=0,hpitch=0)
W['rows']=[('Mends a net collar',[sitw(hR=(.60,-.42,.0),hL=(.58,-.46,.02),eR=(-.4,-.5,1),eL=(-.4,-.5,1),held=(mends,)),sitw(lean=-2,hpitch=0,brow=-1,hR=(.44,.16,.46),eR=(-.3,-.8,.8),hL=(.58,-.46,.02),eL=(-.4,-.5,1),held=(mends,0,1)),sitw(yaw=54,lean=-3,hpitch=2,eye='happy',mouth='smile',hR=(.56,-.12,.30),hL=(.56,-.12,.30),eR=(-.3,-1,.7),eL=(-.3,-1,.7),held=(showsnet,))],'20 12 40'),
 ('Fish on her head',[P_(p,hb,hL=(p['hL'][0],-.80,.30),held=(headbasket,)) for p in walk(22,W)],'9 9 9 9'),
 ('Somebody is in there',[P_(ONEHIP,yaw=64,eye='side',brow=2,mouth='flat',htilt=0,held=(headbasket,'fish',1)),P_(yaw=64,lean=-3,eye='wide',brow=2,mouth='oh',hR=(.20,.40,.62),hL=(.20,.40,.62),eR=(-.2,-.8,.6),eL=(-.2,-.8,.6),gR='open',gL='open',fR=(.02,0,.24),fL=(.02,0,.24),held=(headbasket,'fish',2))],'30 40'),
 ('Wrings out the sea',[P_(yaw=64,wring=1,tilt=12,lean=6,htilt=16,hpitch=-4,mouth='flat',hR=(.44,-.34,.30),hL=(.62,-.04,-.62),eR=(-.4,-.6,.9),eL=(-.1,-.7,1),held=(lambda F:drops(F,F.w[1]-V(0,9,0),4,3,14),)),P_(yaw=64,wring=2,tilt=16,lean=8,htilt=18,hpitch=-4,eye='wince',mouth='grin',hR=(.46,-.50,.34),hL=(.62,.0,-.60),eR=(-.6,-.2,1),eL=(-.1,-.7,1),fR=(.04,0,.28),fL=(.0,0,.24),held=(lambda F:(drops(F,F.w[1]-V(0,9,0),11,5,30,5,1.1),F.S.ell(G_(F,F.w[1][0]*.5,.4,12),I3,(9,.6,6),WATR)),)),
   P_(yaw=58,toss=1,lean=-12,hpitch=14,eye='happy',mouth='smile',hR=(-.30,-.40,.60),hL=(.10,-.10,.80),eR=(-.6,-.4,.8),eL=(-.5,-1,.4),gR='open',gL='open',held=(lambda F:[F.S.ell(F.P(*q),I3,(1.1,1.4,1.1),SPR) for q in((-22,10,3),(-25,3,0),(-18,15,0),(-12,17,4),(-24,-4,5),(-5,15,-2))],))],'16 24 30'),
 ('Takes the boat home',carry(W,dict(hR=(.16,.78,.34),hL=(.16,.78,.34),eR=(.2,-.2,1),eL=(.2,-.2,1),hpitch=-2,lean=2,held=(boat,)),16),'9 9 9 9')]+FEEL()

# ================================================================ ISLAND BOY: rows
def crabup(F,h=-1,**k): crab(F,F.w[h]+F.a[h]*2.0+V(0,1.0,0),.95,**k)
def crabon(F,h=-1,turn=180,o=(0,-1.5,0)): crab(F,F.w[h]+F.a[h]*4.0+V(*o),.95,(-.2,-.2),turn)
def crabgo(F,x=30): crab(F,V(x,1.5,6),.95,(1.2,1.2))
def stars(F,h=-1): w=F.w[h]+F.a[h]*3; q,u,v=cam(); [F.S.cone(w+(u*math.cos(a)+v*math.sin(a))*9+q*3,w+(u*math.cos(a)+v*math.sin(a))*13+q*3,.9,.6,GOLDL) for a in(.3,1.1,1.9)]
def stone(F,p,k=1.0): F.S.ell(p,I3,V(3.2,1.7,2.4)*k,STONE if 'STONE' in globals() else M('8b8f96'))
def water(F,x0,x1,h=1.0,seed=1):
    """a low swell seen from the side: rounded, thinning away, with a white lip where it comes in"""
    S=F.S; n=max(6,int((x1-x0)/6)); X=np.linspace(x0+3,x1-1,n); g=S.grp()
    for z,o,y0 in((-5,0,1.9),(5,1.9,1.1)): S.chain([V(x,(y0+.8*math.sin(x*.42+o))*h,z) for x in X],[(1.2+1.5*(1-i/(n-1)))*h for i in range(n)],WATR,1.0,g)
    S.chain([V(x0+.6,1.4*h,-8),V(x0-1.6,1.7*h,-2),V(x0-1.0,1.5*h,4),V(x0+1.4,1.2*h,9)],[1.6*h,2.1*h,2.3*h,1.5*h],SPR,.8)
    for x,l,z in((.24,.11,8.5),(.52,.13,8.5),(.80,.09,8.5)): a=x0+(x1-x0)*x; S.chain([V(a,1.3*h,z),V(a+(x1-x0)*l*.5,2.3*h,z),V(a+(x1-x0)*l,1.3*h,z)],[.4,.85*h,.4],SPR,.3)
def sea(F,x0=34,x1=85): water(F,x0,x1,1.0)
def skip(F,air=(72,9),hops=((46,1.0),(62,.75))):
    sea(F); [ripple(F,x,k) for x,k in hops]
    for x,k in hops: [F.S.cone(V(x,1,2),V(x+d*3.6*k,6.5*k+1,2),.9*k,.4,SPR) for d in(-1,0,1)]
    stone(F,V(*air,1)) if air else None
def splash(F,k=1.0):
    S=F.S; S.ell(V(F.p.dx,.4,0),I3,(30*k,1.0,13),WATR); r=np.random.default_rng(3)
    for i in range(13):
        a=i*2*math.pi/13+.2; o=V(math.cos(a),0,math.sin(a)*.6); b=V(F.p.dx,0,0)+o*14; H=(9 if o[2]>.15 else 24)+r.uniform(-3,5); t=b+o*(9+H*.35)+V(0,H,0); m=(SPR,WATR,FOAM)[i%3]; S.cone(b,(b+t)/2+V(0,H*.18,0),4.2,2.8,m,.8); S.cone((b+t)/2+V(0,H*.18,0),t,2.8,.9,m,.8); S.ell(t+o*4+V(0,3.5+r.uniform(0,4),0),I3,(1.3,1.6,1.3),SPR)
    g=S.grp()
    for x,y,m in((-14,7,SPR),(-7,12,WATR),(1,9,WATR),(8,12.5,WATR),(15,7,SPR)): S.ell(V(F.p.dx+x,y*.5,15),I3,(5.6,y*.66,3.2),m,3.0,g)
    for x,y in((-7,11),(8,11.5),(1,7)): S.ell(V(F.p.dx+x,y,17),I3,(3.2,1.8,2.2),SPR,1.0)
    for i in range(9): a=i*2*math.pi/9; S.ell(V(F.p.dx+math.cos(a)*15,3.0,math.sin(a)*8+2),I3,(6.0,4.4,3.4),(FOAM,SPR)[i%2],1.0)
BO['rows']=[('Look what I caught',[P_(yaw=62,lean=-8,hpitch=8,htilt=6,brow=2,mouth='grin',hR=HIPS['hR'],eR=HIPS['eR'],hL=(.20,.62,.62),eL=(-.3,-.7,1),gL='open',fR=(.0,0,.30),fL=(.06,0,.30),held=(crabup,)),P_(yaw=62,lean=-4,hpitch=2,eye='wide',brow=2,mouth='shout',hR=(.10,.10,.80),eR=(-.4,-.9,.6),gR='open',hL=(.44,.10,.70),eL=(-.3,-.8,.8),gL='finger',fR=(-.02,0,.26),fL=(.04,0,.26),tR=14,tL=14,bob=2,held=[(crabon,),(stars,)]),
   P_(yaw=60,lean=10,tilt=-6,hpitch=10,eye='wince',mouth='wobble',tear=1,hR=(.16,-.10,.78),eR=(-.4,-.9,.6),gR='open',hL=(.40,.16,.86),eL=(-.3,-.8,.8),gL='finger',fR=(.0,0,.18),fL=(.16,.40,.40),pL=-20,bob=3,held=[(crabon,-1,150,(1,-1,0)),(shade_,9)]),P_(yaw=80,lean=6,hpitch=-6,htilt=-8,eye='side',brow=3,mouth='frown',blush=1,hR=(.22,-.42,.34),eR=(-.6,-.5,.8),hL=(.30,-.38,-.10),eL=(-.4,-.7,.9),fR=(.02,0,.16),fL=(.04,0,.20),tR=-10,held=(crabgo,36))],'34 16 8 40'),
 ('Skims a stone',[P_(yaw=24,dx=-24,lean=-12,bob=-3,hpitch=4,eye='side',mouth='smirk',hR=(-.72,-.22,.46),eR=(-.4,-.7,.8),hL=(.70,.0,.20),eL=(-.2,-.9,.5),gL='open',fR=(-.32,0,.22),fL=(.34,.10,.18),pL=16,held=(lambda F:(sea(F),stone(F,F.w[1]+F.a[1]*5.4)),)),P_(yaw=24,dx=-24,lean=26,bob=-5,hpitch=14,eye='open',brow=-1,mouth='oh',hR=(.84,-.30,.10),eR=(-.4,-.6,.8),gR='open',hL=(-.56,.10,.44),eL=(-.3,-.8,.8),gL='open',fR=(-.46,.04,.18),fL=(.46,0,.18),tR=-20,held=(lambda F:(sea(F),stone(F,V(38,12,2)),[F.S.cone(V(26-5*i,12.5+i*.4,2),V(30-5*i,12.4,2),.45,.45,FOAM) for i in(0,1)]),)),
   P_(yaw=30,dx=-24,lean=-6,bob=2,hpitch=6,eye='wide',brow=2,mouth='laugh',hR=(.16,.72,.44),eR=(-.4,-.8,.6),hL=(.16,.72,.44),eL=(-.4,-.8,.6),fR=(-.04,0,.24),fL=(.08,0,.24),tR=16,tL=16,held=(skip,))],'20 8 40'),
 ('Cannonball!',[P_(yaw=36,lean=36,bob=-8,hpitch=20,brow=-1,mouth='grin',hR=(-.66,-.20,.40),hL=(-.66,-.16,.40),eR=(-.2,.2,1),eL=(-.2,.2,1),fR=(.02,0,.22),fL=(.10,0,.22),tR=16,tL=16),P_(yaw=40,bob=22,lean=-6,hpitch=14,eye='happy',mouth='laugh',hR=(.10,.86,.44),hL=(.10,.86,.44),eR=(-.3,-.6,.8),eL=(-.3,-.6,.8),gR='open',gL='open',fR=(-.26,.66,.30),fL=(.24,.98,.26),pR=-40,pL=-16,wind=(0,-3,0),held=(shade_,9)),
   P_(yaw=36,bob=32,lean=34,hpitch=-2,eye='wince',mouth='grin',hR=(.80,-.30,.06),hL=(.80,-.30,.06),eR=(-.1,-.6,1),eL=(-.1,-.6,1),fR=(.34,1.86,.14),fL=(.40,1.86,.14),pR=-34,pL=-34,kR=(1,1,.1),kL=(1,1,.1),wind=(0,3,0),held=(shade_,7)),P_(yaw=62,bob=-14,hpitch=10,eye='happy',mouth='laugh',hR=(.10,.30,.86),hL=(.10,.30,.86),eR=(-.3,-.8,.7),eL=(-.3,-.8,.7),gR='open',gL='open',fR=(-.30,0,.30),fL=(-.30,0,.30),kR=(1,.2,.3),kL=(1,.2,.3),held=(splash,))],'16 8 14 44'),
 ('Run',RUN(22),'6 6 6 6')]+FEEL()
# ================================================================ ISLAND GRANDMOTHER: rows
sitg=lambda **k:P_(dict(yaw=38,bob=-7,lean=6,hpitch=-6,fR=(.52,0,.28),fL=(.44,0,.28),kR=(.6,1,.4),kL=(.6,1,.4)),k)
def gseat(F): seatb(F,14,10); lap(SEAG,5.8)(F)
def notes(F):
    q,u,v=cam()
    for x,y,k in((15,-2,1.25),(26,9,1.1)): c=F.P(8,0,0)+u*x+v*y; F.S.ell(c,frame(u,v),V(2.2,1.6,1.2)*k,GLASSB); F.S.cone(c+u*1.7*k,c+(u*1.7+v*7)*k,.7*k,.7*k,GLASSB); F.S.cone(c+(u*1.7+v*7)*k,c+(u*4.2+v*5)*k,.8*k,.5*k,GLASSB)
def parcel(F):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(3,1.5,0); q,u,v=cam(); F.S.plate(c-V(0,.5,0),frame(F.Rp[:,2],F.Rp@V(1,.35,0)),[(-9,-3),(-4,-5),(4,-5),(9,-3),(10,0),(8,4),(0,6),(-8,4),(-10,0)],.6,.6,LEAFM); [F.S.ell(c+u*x+V(0,2.6+y,0)+q*1.0,I3,(3.3,2.8,3.0),FOAM) for x,y in((-3.6,0),(3.6,0),(0,3.8))]
    [F.S.chain([c+u*(x+1.2*s)+v*(10+4*i) for i,s in enumerate((0,1,-.6))],[.6,.7,.4],SPR,.2) for x in(-3,3)]
gfan=dict(yaw=60,hL=(.44,-.10,.30),eL=(-.3,-.8,.9),hR=HIPS['hR'],eR=HIPS['eR'])
GM['rows']=[('Fans herself',[P_(gfan,eye='shut',mouth='smile',hpitch=8,htilt=-4,held=(leaf,-1,16)),P_(gfan,eye='shut',mouth='oh',hpitch=12,lean=-4,htilt=4,hL=(.40,-.04,.62),wind=(-3,1,0),held=(leaf,-1,52)),P_(gfan,yaw=64,eye='side',brow=2,mouth='smirk',lean=3,htilt=6,hL=(.46,-.42,.34),held=(leaf,-1,50,17,9))],'14 14 40'),
 ('Sorts shells',[sitg(lean=16,hpitch=-14,mouth='flat',hR=(.76,-.44,.0),eR=(-.4,-.6,.9),hL=(.46,-.50,.10),eL=(-.5,-.4,.9),held=[(gseat,),(sorting,27)]),sitg(lean=-2,hpitch=2,brow=2,mouth='oh',hR=(.40,-.52,.10),eR=(-.5,-.3,1),hL=(.62,.06,.16),eL=(-.3,-.9,.6),held=[(gseat,),(sorting,27,4),(handshell,-1)]),
   sitg(yaw=56,lean=0,hpitch=2,htilt=-14,eye='shut',mouth='smile',hR=(.36,-.54,.10),eR=(-.5,-.3,1),hL=(.12,.30,.46),eL=(-.2,-.6,1),held=[(gseat,),(sorting,27,4),(lambda F:shell(F.S,F.P(1.5,-.5,-9.6),1.25),)]),sitg(lean=-4,hpitch=6,eye='happy',brow=1,mouth='grin',hR=(-.50,.34,.40),eR=(-.4,-.7,.8),gR='open',hL=(.46,-.50,.10),eL=(-.5,-.4,.9),held=[(gseat,),(sorting,27,4),(lambda F:shell(F.S,F.w[1]+F.Rp@V(-13,12,0),1.0),)])],'24 20 44 16'),
 ('Sings to the tide',[P_(yaw=40,dx=-14,lean=-6,hpitch=10,eye='shut',brow=2,mouth='oh',hR=(.44,-.36,.10),hL=(.44,-.36,.10),eR=(-.6,-.4,.9),eL=(-.6,-.4,.9),held=(tide,40)),P_(yaw=44,dx=-14,lean=-12,hpitch=16,eye='shut',brow=2,mouth='laugh',hR=(.34,.02,.72),hL=(.34,.10,.66),eR=(-.4,-.8,.7),eL=(-.4,-.8,.7),gR='open',gL='open',held=[(tide,30,1.5),(notes,)]),
   P_(yaw=52,dx=-14,lean=6,hpitch=-6,htilt=8,eye='happy',mouth='smile',hR=(.40,-.22,-.16),eR=(-.4,-.7,.9),gR='palm',hL=(.46,-.50,.44),eL=(-.4,-.6,.8),gL='open',held=(tide,8,1.1))],'30 34 40'),
 ('Pinches a cheek',[P_(yaw=30,lean=14,hpitch=10,eye='happy',mouth='grin',hL=(.92,-.02,.10),eL=(-.3,-.8,.8),gL='open',hR=HIPS['hR'],eR=HIPS['eR'],fR=(-.10,0,.26),fL=(.14,0,.26)),P_(yaw=60,lean=2,htilt=8,eye='sad',brow=1,mouth='talk',hR=(.42,-.14,.40),hL=(.42,-.14,.40),eR=(-.4,-.8,.8),eL=(-.4,-.8,.8),gR='open',gL='open'),P_(yaw=34,lean=2,hpitch=6,eye='happy',mouth='smile',hR=(.88,-.44,.06),hL=(.88,-.44,.06),eR=(-.4,-.7,.9),eL=(-.4,-.7,.9),gR='palm',gL='palm',held=(parcel,))],'30 24 40')]+FEEL()

MN['rough']='From the side his curls take up half the head.'
W['rough']='When she wrings her hair the hands are hard to tell from the hair.'
BO['rough']='The strip of sea is thin and stops short.'
GM['rough']='Her front foot pokes over the hem when she walks sideways.'
