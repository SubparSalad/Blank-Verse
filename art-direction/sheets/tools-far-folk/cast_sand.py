"""The DESERT place, everyday people: desert woman, desert man, desert elder, desert girl. Bone cloth, clay, mint; the sun sail."""
from far import *
CAST={}; I3=np.eye(3)
MINTL=M('8cc0a8'); MINTM=M('5f9f8a'); SUNC=M('dd9a3c'); CLAYL=M('e08e62'); GOURD1=M('d9a552'); GOURD2=M('b5663a'); SANDC=Mat('7d5a34 a37a48 c79c60 e0ba7c f2d8a2',gain=.80); WATR=M('5fa3b0',gloss=.4,bias=.08); WETL=Mat('4f98ac 6fb8c8 98d6de c8eef0 f4ffff',bias=.1)
SNOWH=Mat('8a828c b8b0b4 dcd5d2 f3ede4 fffdf6',bias=.05)
# ---------------------------------------------------------------- the sun sail, wider and higher than the kit's, and one that can be trimmed.
# pose keys: srot (pitch, + is back), sroll (to the wearer's right), billow, nosail
def crv(P,n):
    """smooth curve through points"""
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for t in np.linspace(0,len(P)-1,n):
        i=min(int(t),len(P)-2); u=t-i; a,b,c,d=Q[i:i+4]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o)
def sunsail(m,edge=CLAY,rib=WOOD,h=28,out=14,fwd=11,back=8,low=9,pennants=6,tip=GOLDL,pl=3.0,strap=LEA,sag=0,rr=1.0):
    def go(F):
        if F.p.get('nosail'): return
        b,S,p=F.b,F.S,F.p; tl=b.tl; rot=rz(p.get('srot',0))@rx(p.get('sroll',0)); piv=A(-b.ch[0]-2.0,tl*.90,0); w=F.Rc.T@A(*p.wind)*.16; bi=p.get('billow',0)
        def at(z): 
            c=[(0,-low,.40),(-back*.75,2,.55),(-back,h*.50,.80),(-back*.45,h*.90,.96),(fwd*.42,h*1.0-sag*.4,1.0),(fwd+2,h*.90-sag,1.0)]
            P=crv([(x,y,z*k) for x,y,k in c],10); r=np.linspace(0,1,10)[:,None]**1.5; return np.array([F.C(*(piv+(rot@q if q[1]>0 else rz(p.get('srot',0)*.3)@q)+w*t)) for q,t in zip(P,r)])
        a,c=at(out),at(-out); n=7; G=np.zeros((6,n,3)); Rn=F.Rc@rot
        for q_,i in enumerate((2,3,5,6,8,9)):
            t0=(i-2)/7; T=a[min(i+1,9)]-a[i-1]; nn=nrm(np.cross(T,c[i]-a[i])); nn=nn*(1 if np.dot(nn,Rn@V(-1,1.4,0))>0 else -1)
            for j in range(n): t=j/(n-1); s=1-(2*t-1)**2; G[q_,j]=a[i]+(c[i]-a[i])*t+nn*s*(1.2+2.0*t0+bi*math.sin(math.pi*(.15+.8*t0)))
        S.cloth(G,.5,m,.35)
        for q in(a,c): S.chain(q,np.linspace(1.15,.85,10)*rr,rib,.3); S.ell(q[-1]+Rn@V(.7,-.1,0),F.Rc,V(1.25,1.25,1.25)*rr,tip)
        S.cone(a[0],c[0],1.0,1.0,rib); S.cone(a[2],c[2],.9,.9,rib); e=G[-1]; sw=A(*p.wind)*.10
        for j in range(pennants): 
            t=(j+.5)/pennants*(n-1); i=int(t); q=e[i]+(e[min(i+1,n-1)]-e[i])*(t-i); d=(e[-1]-e[0])/pennants*.44; S.tri(q-d,q+d,q-V(0,pl,0)+sw,.5,edge,.1)
        for q,s in((a,1),(c,-1)): S.chain([F.C(-b.ch[0]*.7,tl+2.4*b.limb,b.sw*.60*s),F.C(b.ch[0]*.55,tl+1.2,b.sw*.62*s),F.C(b.ch[0]*1.02,tl*.78,b.sw*.60*s),F.C(b.ch[0]*.95,tl*.40,b.sw*.66*s)],[.95]*4,strap,.3)
    return go
def yokec(m,trim=None,drop=5.5):
    """a round cloth collar over the shoulders"""
    def go(F):
        b=F.b; o=F.C(-.2,b.tl+2.2,0); a0,a1=-180,180; n=17; G=np.zeros((3,n,3))
        for i in range(3):
            t=i/2; 
            for j in range(n): a=math.radians(a0+(a1-a0)*j/(n-1)); c,s=math.cos(a),math.sin(a); X=3.4+(b.ch[0]+1.6-3.4)*t**.8; Z=3.6+(b.sw+2.0*b.limb-3.6)*t; y=b.tl+2.4-t*t*drop*(1-.35*abs(s)) ; G[i,j]=F.C(c*X-.2,y+(1.4*b.limb*abs(s)*t),s*Z)
        F.S.cloth(G,.7,m if trim is None else C_(m,(lambda u,w:w>.70,trim)),.4)
    return go
def shintie(m): return lambda F:[F.S.cone(F.an[k]+(F.kn[k]-F.an[k])*.34,F.an[k]+(F.kn[k]-F.an[k])*.22,4.4*F.b.limb,4.3*F.b.limb,m,.2) for k in(1,-1)] and None
BONED=M('b59c7a')
def gownc(m,L=.80,flare=7,fold=8,depth=.16,fringe=None,fl=2.8,sway=1.0,lift=0,y=.75,a=None,cols=25):
    """gown(), but it settles on the ground when the wearer kneels or sits"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*y,0); L_=(b.hip+F.yw*y)*L; mx=max(4,o[1]-1.2-(F.p.get('floor',0))); lost=max(0,L_-mx) if not F.p.get('air') else 0; a0,a1=a or(-180,180)
        G=tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.86+lift,max(b.pz,b.be[2])*.92+lift,L_-lost,flare*F.p.flare+lost*.22*(0 if F.p.get('sit') else 1),m,a0,a1,rows=4,cols=cols,fold=fold,depth=depth,sway=sway)
        if fringe: hang(F,G,fringe,fl,2)
    return go
def coatc(m,L=.62,open_=24,flare=5,fold=5,depth=.05,cols=20,lift=1.2):
    """coat(), with fewer pieces; it lies over the gown when the wearer sits"""
    def go(F):
        b=F.b; y=F.yw*.9; o=F.W(b.be[0]*.05,y,0); L_=(b.hip+y)*L; mx=max(4,o[1]-(6 if F.p.get('sit') else 1.5)); lost=max(0,L_-mx); s_=1 if F.p.get('sit') else 0
        tube(F,o,F.Rp@rz((-F.p.lean*.5-b.hunch*.15)*(1-s_)),b.be[0]*1.02+lift+s_*.6,max(b.pz,b.be[2])*1.0+lift+.3+s_*.6,L_-lost,flare*F.p.flare+lost*.18,m,open_,360-open_,rows=4,cols=cols,fold=fold,depth=depth,nk=1.3,lift=s_*1.2)
    return go
def kneecap(m,ks=(1,-1),r=6.4): return lambda F:[F.S.ell(F.kn[k],I3,V(1,1,1)*r*F.b.limb,m,1) for k in ks] and None
def tail(m,a=38,w=11,L=.34,y=3.0,fr=None,bandm=None,lift=1.1):
    """the loose end of a sash, lying on the skirt"""
    def go(F):
        if F.p.get('notail'): return
        b=F.b; o=F.W(b.be[0]*.05,F.yw*.75,0); G=tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.86,max(b.pz,b.be[2])*.92,(b.hip+F.yw*.75)*L,7*F.p.flare*L*1.25,m if bandm is None else C_(m,(band(.66,.80),bandm)),a-w,a+w,rows=4,cols=4,fold=0,depth=0,lift=lift,nk=1.0)
        if fr: hang(F,G,fr,2.6,1,.7)
    return go
def whorl(m,trim=None,H=11,lean=4.5,side=-1.6,n=5,r0=7.5,r1=2.6,tip=1):
    """the elders' head cloth: wound on a slant into a leaning shell"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.4,3.2,0),F.Rh,V(7.7,7.2,7.5)*h,m,1,None,'cap')
        for i in range(n):
            t=i/(n-1); R=F.Rh@rz(12+10*t)@rx(13); o=F.P(-1.0-lean*t**1.3,4.3+H*t**.95,side*t); r=r0+(r1-r0)*t**1.15; S.add(5,[*o,*R[:,0],*R[:,2],r*h,(2.0-.5*t)*h,1.02],o,14,trim if trim and i%2 else m); S.ell(o,R,V(r,1.7,r)*h,trim if trim and i%2 else m)
        if tip: q=F.P(-1.0-lean,4.3+H,side); S.chain([q,q+F.Rh@V(-1.8,2.6,-.4)*h,q+F.Rh@V(-4.4,3.2,-.6)*h],[2.0*h,1.6*h,.7*h],m,.6); S.ell(q+F.Rh@V(-4.6,3.2,-.6)*h,F.Rh,V(1.2,1.2,1.2)*h,GOLDL)
    return go
def openwrap(m,trim,tail=1):
    """the men's head cloth: two slanting turns with the hair standing out of the top, one long end behind"""
    def go(F):
        S=F.S; h=F.b.hs; around(F,[(84,3,5.4,2.7),(60,7,5.6,2.7)],lambda q,r:q*.8+V(-.55,.55,.10)+V(*r.uniform(-.25,.25,3)),7,droop=.04)
        for i,(y,r,t,mm) in enumerate(((3.6,7.45,14,m),(6.3,6.8,17,trim))): R=F.Rh@rz(t)@rx(14); o=F.P(-1.1,y,0); S.add(5,[*o,*R[:,0],*R[:,2],r*h,2.0*h,1.02],o,14,mm)
        if tail: w=A(*F.p.wind); q=F.P(-7.4,1.2,-4.6); S.ell(q,F.Rh,V(2.0,2.0,2.2)*h,m); P=[q,q+F.Rh@V(-2.2,-4.6,-.8)*h+w*.12,q+F.Rh@V(-2.4,-10,-.8)*h+w*.42,q+F.Rh@V(-1.8,-15,-.6)*h+w*.85]; S.chain(P,[1.5*h,2.0*h,2.1*h,1.8*h],m,.4); S.cone(P[-1],P[-1]+nrm(P[-1]-P[-2])*2.4*h,2.0*h,1.9*h,trim)
    return go
def furled2(m,m2,edge,rib=WOOD):
    """the sail rolled round its ribs, slantwise across the back"""
    def go(F):
        if F.p.get('nosail'): return
        b,S=F.b,F.S; a,c=F.C(-b.ch[0]-3.6,b.tl*1.72,b.sw*1.35),F.C(-b.ch[0]-3.6,-b.tl*.40,-b.sw*1.30); d=nrm(a-c); N=9; g=S.grp()
        for i in range(N): t0,t1=i/N,(i+1)/N; rr=lambda t:1.7+1.7*math.sin(math.pi*min(1,max(0,t)))**.6; S.cone(c+(a-c)*t0,c+(a-c)*t1,rr(t0),rr(t1),m if i%2 else m2,.3)
        for t in(.28,.72): q=c+(a-c)*t; S.cone(q-d*.8,q+d*.8,3.8,3.8,edge,.3)
        for e,k in((a,1),(c,-1)): S.cone(e,e+d*4.6*k,1.0,.85,rib); S.ell(e+d*5.0*k,F.Rc,(1.35,1.35,1.35),GOLDL)
        S.chain([c+(a-c)*.72,F.C(1,b.tl+2.6,b.sw*.55),F.C(b.ch[0]*1.05,b.tl*.62,-1),F.C(b.be[0]*.9,b.tl*.2,-b.sw*.85),c+(a-c)*.28],[1.0]*5,LEA,.3)
    return go
def pleats(m,dark,n=16,duty=.26): return C_(m,(lambda u,w:((u*n+.1)%1)<duty,dark))
# ================================================================ DESERT WOMAN
CAST['woman']=person('Desert woman','woman','brown',h_braid('part',7,CLAY,shoulder=0),'2a1a1a',title='there is always room for one more in the shade',trunk=T_(BONE,(ty(-9,6),BONE)),seat=BONE,colour=(176,84,56),
  legs=dict(m=CLAY,shoe='slipper',boot=LEA,baggy=1,tuck=1),arms=dict(kind='short',m=BONE,wrap=MINTD),face=dict(nose='small',eye=(66,42,30),lash=1,earring=GOLDL),
  extras=[gownc(C_(BONE,(band(.84,.95),CLAY),(zig(.70,.045,7,.030),MINTD)),L=.66,flare=6,fold=9,depth=.13),yokec(CLAY,MINTD),sash(MINTM,3.4,2.8),tail(MINTM,48,12,.36,fr=CLAY),shintie(MINTD),sunsail(C_(BONE,(stripes(4.5,.45,.27),CLAY)),MINTD),beltbits([(-34,gourd(GOURD1,1.2)),(-150,gourd(GOURD2,1.0))],0.6,3.4)])
# ================================================================ DESERT MAN
CAST['man']=person('Desert man','lean','rosy',h_under(3.4,az=(-104,104)),'6a3a22',title='the wind says after lunch',trunk=T_(MINTD,(lambda x,y,z:(x>0)&(np.abs(z-2.2)<.9)&(y>4),BONE)),seat=MINTD,colour=(44,112,96),bodyx=dict(hunch=2),
  legs=dict(m=BONE,shoe='slipper',boot=LEA,baggy=1,tuck=1),arms=dict(kind='rolled',m=MINTD,cuff=BONE),hat=openwrap(BONE,CLAY),beard=moustache(.72,.25),face=dict(nose='long',eye=(70,104,110),thick=1),
  extras=[gownc(C_(MINTD,(band(.80,.92),BONE)),L=.42,flare=2.8,fold=6,depth=.07),sash(CLAY,3.6,2.8),tail(CLAY,42,11,.40,fr=BONE),shintie(CLAY),furled2(BONE,CLAY,MINTD),beltbits([(-42,gourd(GOURD1,1.0))],.6,3.2)])
# ================================================================ DESERT ELDER
def forkbeard(L=9,m=SNOWH,tie=MINTD):
    def go(F):
        beard(3.4,1.0,True,m)(F); h=F.b.hs
        for k in(1,-1):
            q=F.P(5.0,-8.2,1.9*k); d=F.Rh@V(.25,-1,.22*k); d=nrm(d+V(0,-.6,0)); pts=[q+d*t*h+A(*F.p.wind)*.04*t/4 for t in(0,L*.5,L)]; F.S.chain(pts,[2.3*h,2.0*h,1.4*h],m,.4); F.S.cone(pts[-1]-d*2.4,pts[-1]-d*.8,1.9*h,1.8*h,tie); F.S.cone(pts[-1],pts[-1]+d*2.6,1.4*h,.4*h,m)
    return go
def stoolx(F,o,R,op=1.0,H=15,W_=8.5,seat=CLAY,wd=WOODL):
    """the folding stool: two crossed frames and a cloth seat. op: 1 open, 0 folded"""
    S=F.S; a=.62*op+.06; X=H*math.sin(a)*.72; Y=H*math.cos(a*.72)
    for z in(1,-1):
        for s in(1,-1): S.cone(o+R@V(X*s,0.8,W_*z*(.92 if s>0 else 1.0)),o+R@V(-X*s,Y,W_*z*(.92 if s>0 else 1.0)),1.15,1.05,wd)
    for s in(1,-1): S.cone(o+R@V(X*s,Y,W_),o+R@V(X*s,Y,-W_),1.15,1.15,wd); S.cone(o+R@V(X*s,2.2,W_*.95),o+R@V(X*s,2.2,-W_*.95),.8,.8,wd)
    G=np.array([[o+R@V(X*(-1+2*j/4),Y+.6-(2.2*op+.0)*(1-(2*j/4-1)**2)*(1 if op>.3 else -1.5),W_*(-.88+1.76*i/2)) for j in range(5)] for i in range(3)]); S.cloth(G,.7,C_(seat,(lambda u,w:(np.abs(w-.5)<.14),MINTL)),.4)
def slungstool(F):
    if F.p.get('nostool'): return
    b=F.b; R=F.Rc@rx(24); o=F.C(-b.ch[0]-5.4,-4.0,-3.0); stoolx(F,o,R,0,19,6.4); F.S.box(o+R@V(-1.6,13.5,0),R,(.6,5.0,5.0),.5,C_(CLAY)); F.S.box(o+R@V(-2.2,13.5,0),R,(.5,1.5,5.1),.4,MINTL); F.S.chain([F.C(-b.ch[0]-3,b.tl*.95,-5),F.C(-1,b.tl+2.6,-5.5),F.C(b.ch[0]*1.05,b.tl*.70,0),F.C(b.be[0]*1.0,b.tl*.25,6)],[.9]*4,LEA,.3)
CAST['elder']=person('Desert elder','lean','deep',h_under(4.2,az=(-104,104)),'e6e0d8',title='wait. No. Wait. It is still my turn',trunk=T_(CLAYD,(lambda x,y,z:(x>0)&(np.abs(z)<3.0),BONE)),seat=BONE,colour=(150,74,52),hairm=SNOWH,browm=SNOWH,bodyx=dict(hunch=9,hip=38,tl=21.5,sw=8.0),
  legs=dict(m=BONE,shoe='slipper',boot=CLAYD),arms=dict(kind='long',m=CLAYD,wide=1,cuff=MINTL),hat=whorl(BONE,CLAY),beard=forkbeard(),face=dict(nose='hook',age=1,eye=(64,46,36),thick=1,ear=1.2),
  extras=[gownc(C_(BONE,(band(.72,.80),MINTD),(band(.88,.95),CLAY),(lambda u,w:((u*16+.1)%1)<.24,BONED)),L=.93,flare=5.0,fold=0,depth=0,cols=25,lift=.6),coatc(C_(CLAYD,(lambda u,w:(u<.05)|(u>.95)|(w>.93),MINTL)),L=.70,open_=34,flare=7.2,fold=5,depth=.05),yokec(CLAYD,MINTL,6.5),sash(MINTD,3.8,2.8),slungstool])
# ================================================================ DESERT GIRL
CAST['girl']=person('Desert girl','child','tan',h_bob(6.5,'fringe',seed=6,flip=.5),'4a2618',title='she will grow into it',trunk=T_(SUNC,(ty(8.4,10.4),BONE)),seat=SUNC,colour=(176,112,28),bodyx=dict(hip=22.5,tl=14.4),
  legs=dict(m=BONE,shoe='slipper',boot=LEA,baggy=1,tuck=1),arms=dict(kind='short',m=SUNC),face=dict(nose='button',eye=(86,58,34),ez=3.0,lash=1),
  extras=[gownc(C_(SUNC,(band(.78,.92),BONE)),L=.60,flare=4.6,fold=6,depth=.09),sash(MINTD,1.6,2.0),tail(MINTD,40,14,.42,fr=BONE),sunsail(C_(BONE,(stripes(4.5,.45,.27),MINTD)),CLAY,h=28,out=16,fwd=14,back=8,low=7,pennants=6,sag=2)])
W=CAST['woman']; MN=CAST['man']; EL=CAST['elder']; GL=CAST['girl']
W['stand']=dict(ONEHIP); W['gait']=dict(step=.26,up=.11,sway=3,arm=.30)
MN['stand']=dict(REST); MN['gait']=dict(step=.30,up=.13,arm=.30,lean=5)
EL['stand']=dict(BEHIND); EL['gait']=dict(step=.17,up=.06,arm=.16,sway=1,lean=2)
GL['stand']=dict(STRAPS,hR=(.38,-.20,.04),hL=(.38,-.20,.04)); GL['gait']=dict(step=.31,up=.20,bob=1.5,arm=.42)

# ---------------------------------------------------------------- things
ROCK=M('b08c68')
def flask(F,h=1,d=(0,1,0),m=GOURD1,s=1.0,back=.4):
    """a drinking gourd in the hand; d is the way its neck points"""
    S=F.S; w=F.w[h]+F.a[h]*1.2; D=nrm(F.Rp@A(*d)); R=frame(D,V(0,.1,1)); c=w-D*back*s; g=S.grp(); S.ell(c-D*3.4*s,R,V(4.3,4.0,4.0)*s,m,1.4,g); S.ell(c+D*1.6*s,R,V(2.6,2.2,2.2)*s,m,1.4,g); S.cone(c+D*3.0*s,c+D*7.0*s,1.2*s,1.0*s,m,1.0,g); S.cone(c-D*.4*s,c+D*.4*s,2.3*s,2.3*s,CLAYD); return c+D*7.4*s
def drops(F,c,n=5,r=5,seed=2,m=WETL,fall=9,k=1.0):
    rr=np.random.default_rng(seed)
    for i in range(n): q=c+V(rr.uniform(-r,r),-rr.uniform(0,fall),rr.uniform(-1,3)); F.S.ell(q,I3,V(1.0,1.5,1.0)*k*rr.uniform(.8,1.2),m)
def stream(F,a,b,r=.95,m=WATR,arc=.0): c=[a+(b-a)*t+V(0,-arc*0+arc*math.sin(math.pi*t),0) for t in np.linspace(0,1,7)]; F.S.chain(c,[r]*7,m,.2)
def spring(F,x=22,z=0,r=10,rip=0):
    """a water hole with a kerb of stones"""
    S=F.S; c=G_(F,x,0,z); S.ell(c+V(0,1.4,0),F.Rp,(r,1.2,r*.86),WATR); rr=np.random.default_rng(5)
    for i in range(11): a=i*2*math.pi/11; S.ell(c+F.Rp@V(math.cos(a)*r,0,math.sin(a)*r*.86)+V(0,1.7,0),F.Rp@ry(math.degrees(-a)),V(2.2,2.1,2.9)*rr.uniform(.85,1.15),[DUNE,BONED,M('b98a62')][i%3])
    if rip: S.add(5,[*(c+V(0,2.5,0)),*F.Rp[:,0],*F.Rp[:,2],4.0,.5,1.0],c,8,WETL)
def hem(F,r=8): pass
def shoe(F,c,R,k=1.0,m=LEA): S=F.S; g=S.grp(); S.ell(c+R@V(-1.6,.6,0)*k,R,V(5.2,3.8,3.8)*k,m,1.6,g); S.ell(c+R@V(3.6,-.2,0)*k,R,V(4.8,3.3,3.9)*k,m,1.2,g); S.box(c+R@V(1.0,-2.8,0)*k,R,V(7.6,.9,3.7)*k,.7,SOLE); S.ell(c+R@V(-2.2,3.6,0)*k,R,V(2.8,1.0,2.6)*k,LEAD)
def bareon(F,k):
    """one bare foot, drawn over the shoe"""
    an,kn=F.an[k],F.kn[k]; p=F.p; pt=p.pR if k>0 else p.pL; t=p.tR if k>0 else p.tL; toe=nrm(ry(-(p.yaw+(t if t is not None else 18)*k))[:,0]); z=math.radians(pt or 0); f=nrm(toe*math.cos(z)+V(0,math.sin(z),0)); up=nrm(V(0,1,0)-f*f[1]); R=frame(f,up); b=F.b.boot; P=lambda *q:an+R@(A(*q)*b); S=F.S; g=S.grp(); m=M(SKINS.get('brown'),bias=.12)
    S.cone(an+nrm(kn-an)*8,an,3.2*F.b.limb+1.2,4.4*b,m,1.2,g); S.ell(P(2.2,-2.4,0),R,V(7.6,4.6,4.9)*b,m,1.6,g); S.ell(P(7.4,-3.0,0),R,V(5.0,3.6,5.0)*b,m,1.0,g)
def heap(F,c,r,h,m=SANDC,d=.75,n=11):
    """a cone of loose sand standing on the ground"""
    G=np.zeros((4,n,3)); rr=np.random.default_rng(int(r*10)); q=rr.uniform(-.05,.05,n); q[-1]=q[0]
    for i in range(4):
        t=i/3
        for j in range(n): a=2*math.pi*j/(n-1); G[i,j]=c+V(math.cos(a)*r*t*(1+q[j]),h*(1-t)**1.25,math.sin(a)*r*d*t*(1+q[j]))
    F.S.cloth(G,.7,m,.8)
ROCKS=[M('b08c68',gain=.86),M('9c7756',gain=.86),M('bf9d78',gain=.86)]
def dripstone(F,x=33,to=None):
    """stacked stones with a spout and a basin: where the desert keeps its water"""
    S=F.S; c=lambda a,y,z=0:G_(F,x+a,y,z)
    for i,(y,h,w,a,t) in enumerate(((6,6.4,9.6,5,2),(18.6,6.6,8.4,4,-4),(31,6.2,8.8,5,3),(43,6.4,7.6,4,-3),(52.6,3.6,8.6,5,2))): S.box(c(a,y),F.Rp@ry(t*2)@rz(t),(5.4-.2*i,h,w),1.7,ROCKS[i%3])
    S.box(c(4,48.6),F.Rp,(5.8,1.1,8.6),.5,CLAY); S.cone(c(0,41.5),c(-8,40.0),2.2,1.7,CLAYD)
    drum(S,c(-8,.4),F.Rp,8,7.4,9.4,ROCKS[1],2); S.add(5,[*c(-8,8.4),*F.Rp[:,0],*F.Rp[:,2],8.8,1.2,1.0],c(-8,8),12,ROCKS[2]); S.ell(c(-8,8.6),F.Rp,(7.8,1.0,7.8),WATR); e=c(-10.0,39.2); t=c(-10,9) if to is None else to; stream(F,e,t,1.15); S.ell(t+V(0,.4,0),F.Rp,(2.6,1.3,2.6),WETL)
def kneelp(ch,yaw=42,**k):
    """down on the near knee"""
    return P_(dict(yaw=yaw,bob=-.44*dict(BODY[ch['body']],**ch.get('bodyx',{}))['hip'],lean=14,hpitch=-6,fR=(-.52,.05,.13),fL=(.30,0,.20),pR=-52,kR=(1,-.9,.15),kL=(1,.7,.2)),k)
gust=lambda y,a=-12,b=1.5:tuple(V(a,b,0))      # wind in the world's own directions, so it blows the same way whoever faces where
# ================================================================ DESERT WOMAN: rows
def dips(F): e=flask(F,1,(.10,1,0),GOURD1,1.15); dripstone(F,38,e+V(0,.6,0))
def drinks(F): e=flask(F,-1,(-.62,-.95,.0),GOURD1,1.1); m=F.P(8.2,-3.6,0); stream(F,e,V(m[0],m[1],m[2]),.8); F.S.ell(m+V(1.5,-2.5,1),I3,(1,1.4,1),WETL)
def shakes(F): e=flask(F,1,(.25,.95,.0),GOURD1,1.15); [F.S.ell(e+V(x,y,0),I3,(1.1,1.5,1.1),WETL) for x,y in((-3.2,3),(1.0,5.6),(4.6,2.4))]
def ahh(F): flask(F,1,(.3,.95,.1),GOURD1,1.1)
def pouring(F,h,r):
    w=F.w[1]; c=w+F.Rp@V(4.5,-1.5,0); shoe(F,c,F.Rp@rz(-118),.88); e=c+V(1.2,-6.0,0); g=V(e[0]+.6,h*1.0,e[2]); F.S.cone(e,g,1.3,1.7,SANDC); heap(F,V(e[0]+.6,.4,e[2]),r,h)
def tugs(F):
    shoe(F,F.w[1]*.5+F.w[-1]*.5+F.Rp@V(1.5,-.5,0),F.Rp@rz(40),.9); bareon(F,1)
W['rows']=[('Fills a gourd',[P_(yaw=24,lean=20,bob=-3,hpitch=-8,fR=(-.12,0,.2),fL=(.18,0,.18),hR=(.78,-.70,-.12),eR=(-.4,-.4,.9),hL=(-.02,-.62,.22),eL=(-.4,0,1),held=(dips,)),P_(ONEHIP,yaw=58,lean=-3,hpitch=8,htilt=-6,mouth='smile',eye='side',hR=(.36,-.02,.66),eR=(-.3,-1,.5),hL=HIPS['hL'],eL=HIPS['eL'],held=(shakes,)),
   P_(yaw=26,lean=-8,hpitch=22,eye='shut',mouth='oh',hL=(.74,.66,-.10),eL=(-.1,-.4,1),fR=(.10,0,.2),fL=(-.12,0,.16),hR=HIPS['hR'],eR=HIPS['eR'],held=(drinks,)),P_(ONEHIP,yaw=62,lean=-4,hpitch=8,eye='happy',mouth='laugh',hR=(.40,-.36,.30),eR=(-.5,-.8,.6),hL=HIPS['hL'],eL=HIPS['eL'],held=(ahh,))],'24 12 30 40'),
 ('Sand in her shoe',[P_(yaw=18,lean=6,bob=-3,hpitch=-4,eye='wince',mouth='frown',fL=(-.05,0,.10),fR=(.56,.42,.10),pR=34,kR=(.6,1,.4),hR=(.84,-.62,.10),eR=(-.6,0,1),hL=(.84,-.56,-.16),eL=(-.4,0,1),held=(tugs,)),
   P_(yaw=30,lean=-3,hpitch=-6,eye='open',brow=1,mouth='flat',fL=(.0,0,.10),fR=(-.16,.26,.12),pR=-40,kR=(1,.2,.2),hR=(.78,-.02,.02),eR=(-.4,-.9,.6),hL=(-.10,-.20,.80),eL=(-.4,-.6,1),gL='open',held=[(pouring,4,7),(bareon,1)]),
   P_(yaw=36,lean=-6,hpitch=2,eye='side',brow=2,mouth='flat',fL=(.0,0,.10),fR=(-.16,.26,.12),pR=-40,kR=(1,.2,.2),hR=(.78,.06,.02),eR=(-.4,-.9,.6),hL=(-.10,-.30,.70),eL=(-.4,-.6,1),gL='open',held=[(pouring,18,17),(bareon,1)])],'18 24 50'),
 ('Trims her sail',[P_(yaw=24,lean=-14,hpitch=6,eye='wince',mouth='oh',srot=26,billow=5,wind=(-16,3,0),hR=(.36,-.10,.10),eR=(-.2,-.8,.8),hL=(.44,.24,.30),eL=(-.2,-.8,.8),fR=(-.30,0,.16),fL=(.26,.10,.16),pL=24),
   P_(yaw=30,lean=8,hpitch=6,brow=-1,mouth='flat',srot=2,billow=3,wind=(-15,2,0),hL=(.50,.80,.46),eL=(-.2,-.4,1),hR=(.36,-.24,-.04),eR=(-.4,-.6,.9),fR=(-.36,0,.18),fL=(.26,0,.18),pR=-14),
   P_(yaw=30,lean=26,hpitch=16,brow=0,mouth='grin',srot=-2,billow=3.5,wind=(-17,2,0),hL=(.62,.70,.46),eL=(-.2,-.4,1),hR=(-.20,-.70,.30),eR=(-.8,0,.8),fR=(-.52,.04,.18),fL=(.26,0,.18),pR=-26)],'14 14 40'),
 ('Room for one more',[P_(yaw=64,lean=0,tilt=-6,hyaw=-8,htilt=-4,mouth='talk',brow=2,sroll=-26,hR=HIPS['hR'],eR=HIPS['eR'],hL=(.34,-.30,.70),eL=(-.4,-1,.3),gL='palm'),P_(yaw=64,lean=2,tilt=-8,hyaw=-6,htilt=-8,eye='happy',mouth='smile',sroll=-34,hR=HIPS['hR'],eR=HIPS['eR'],hL=(.30,-.14,.80),eL=(-.4,-1,.3),gL='palm')],'24 50')]+FEEL()

# ================================================================ DESERT MAN: rows
RIBB=M('e0704a')
def ribbonstick(F,path,h=-1,tip=20,d=(.05,1,0)):
    """a stick with a long ribbon; path: steps from the tip in the world's own directions"""
    w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*7,w+D*tip,1.0,.8,WOOD); t=w+D*tip; S.ell(t+D*.8,I3,(1.3,1.3,1.3),GOLDL); P=[t-D*1.5]
    for x,y in path: P.append(P[-1]+V(x,y,0))
    P=crv(P,12); T=np.gradient(P,axis=0); N=np.stack([nrm(np.cross(V(0,0,1),q)) for q in T]); G=np.stack([P+N*1.9,P-N*1.9]); S.cloth(G,.45,C_(RIBB,(lambda u,w:u>.82,BONE)),.3)
def spout(F,h=1,tilt=0,s=.86,m=GOURD2):
    """a round gourd with a long thin spout and a loop to hold it by"""
    S=F.S; w=F.w[h]; R=F.Rp@rz(-tilt); c=w+R@V(4.2,-4.4,0)*s; g=S.grp(); S.ell(c,R,V(5.2,4.9,5.0)*s,m,1.4,g); S.ell(c+R@V(-.4,4.4,0)*s,R,V(2.4,2.2,2.4)*s,m,1.2,g); S.ell(c+R@V(-.4,6.8,0)*s,R,V(1.3,1.1,1.3)*s,GOLDL); S.cone(c+R@V(-.3,-.1,0)*s,c+R@V(.3,-.1,0)*s,5.3*s,5.3*s,m)
    P=[c+R@V(3.6,-1.4,0)*s,c+R@V(8.0,.4,0)*s,c+R@V(9.8,5.6,0)*s,c+R@V(12.4,7.6,0)*s]; S.chain(P,[1.5*s,1.1*s,.9*s,1.0*s],m,.6); S.chain([c+R@V(-1.2,5.6,0)*s,w+R@V(-1.4,.2,0),c+R@V(-4.6,1.6,0)*s],[.8]*3,LEAD,.3); return P[-1]
def cup(F,h=-1,m=CLAY,full=1): w=F.w[h]+V(0,2.6,0); S=F.S; S.ell(w,F.Rp,(3.5,2.8,3.5),m); S.ell(w+V(0,1.9,0),F.Rp,(2.8,.9,2.8),WATR if full else CLAYD); return w+V(0,2.0,0)
def pourhigh(F,tilt,run=1,splash=0):
    e=spout(F,-1,tilt); t=cup(F,1)
    if run: q=e+V(1.0,-1.6,0); P=crv([e,q,V(t[0]+(q[0]-t[0])*.55+.5,t[1]+(q[1]-t[1])*.55,t[2]+(q[2]-t[2])*.5),t],9); F.S.chain(list(P),[1.0]*9,WATR,.2)
    if splash: [F.S.ell(t+V(x,y,2),I3,(1.0,1.3,1.0),WETL) for x,y in((-3.5,3.0),(3.8,2.4),(1.2,5.0))]
def offers(F): cup(F,-1); spout(F,1,0)
MD_=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def listenring(F,x=17): pass
MN['rows']=[('Reads the wind',[P_(yaw=40,hpitch=12,lean=-3,eye='open',brow=2,hL=(.62,.30,.14),eL=(-.2,-1,.6),held=(ribbonstick,[(9,3),(9,-2),(9,2),(8,-1)]),wind=(6,0,0),**MD_),P_(yaw=40,hpitch=8,lean=2,eye='side',brow=1,hL=(.62,.26,.14),eL=(-.2,-1,.6),held=(ribbonstick,[(3,-6),(-1,-7),(2,-7),(-1,-6)]),**MD_),
   P_(yaw=40,hpitch=4,lean=-8,eye='wide',brow=2,mouth='oh',hL=(.62,.28,.14),eL=(-.2,-1,.6),held=(ribbonstick,[(-8,4),(-10,-3),(-10,3),(-9,-2)]),hR=(.20,-.16,.66),eR=(-.3,-1,.5),gR='open',wind=(-14,2,0),fR=(-.16,0,.18),fL=(.16,0,.16))],'30 24 40'),
 ('Listens to the sand',[kneelp(MN,28,nosail=1,flare=1.2,lean=26,hpitch=-14,hR=(.70,-.76,.06),eR=(-.5,-.2,1),gR='open',hL=(.34,-.56,.10),eL=(-.7,0,1),held=(kneecap(MINTD,(-1,)),)),
   P_(yaw=20,nosail=1,bob=-18,lean=126,hpitch=38,hyaw=46,htilt=50,eye='shut',mouth='smile',flare=1.2,fR=(-.40,.06,.14),fL=(-.28,.02,.2),pR=-60,pL=-60,kR=(.8,-1,.1),kL=(.8,-1,.1),hR=(.10,-.42,.50),hL=(.70,-.30,.50),eR=(-.8,.5,1),eL=(-.4,.6,1),gR='open',gL='open'),
   kneelp(MN,56,nosail=1,flare=1.2,lean=2,hpitch=6,eye='wide',brow=2,mouth='oh',hL=(.56,.02,.30),eL=(-.3,-1,.5),gL='finger',hR=(.40,-.60,.06),eR=(-.6,0,1),held=(kneecap(MINTD,(-1,)),))],'20 60 40'),
 ('Pours from a great height',[P_(yaw=30,hpitch=-8,lean=8,hL=(.34,.14,.16),eL=(-.5,-.4,1),hR=(.88,-.72,-.12),eR=(-.4,-.6,.7),held=(pourhigh,40)),P_(yaw=30,hpitch=6,lean=4,mouth='smile',hL=(.38,.84,.0),eL=(-.2,-.4,1),hR=(.96,-.50,-.12),eR=(-.4,-.6,.7),held=(pourhigh,46)),
   P_(yaw=34,hpitch=10,lean=-6,bob=2.5,eye='shut',brow=2,mouth='smirk',hL=(.26,.98,.0),eL=(-.1,0,1),hR=(.90,-.64,-.12),eR=(-.4,-.6,.7),fR=(-.04,.05,.14),fL=(.06,.05,.12),pR=-24,pL=-24,held=(pourhigh,54,1,1)),P_(yaw=58,lean=8,eye='happy',mouth='smile',hL=(.86,-.12,.10),eL=(-.4,-1,.5),hR=(.24,-.62,.28),eR=(-.7,-.2,.8),held=(offers,))],'12 12 40 40'),
 ('Into the wind',[P_(p,yaw=16,lean=24,hpitch=6,eye='wince',mouth='flat',wind=(-22,4,0),hL=(.44,-.30,-.20),eL=(-.2,-.6,1)) for p in walk(16,MN)],'10 10 10 10')]+FEEL()

# ================================================================ DESERT ELDER: rows. The game is ours: pebbles are laid on a round cloth about a peg, and the pebble the peg's shadow touches is out
CLAYP=M('c0583a',gloss=.2); MINTP=M('4f9c86',gloss=.2)
def table_(F,x=23,H=17,sh=.3,peb=((.5,.75,0,2),(1.7,.85,1,1),(2.8,.8,1,3),(4.4,.6,0,1),(5.6,.75,1,1))):
    S=F.S; o=G_(F,x,H,0); r=10.5
    for z in(1,-1):
        for s in(1,-1): S.cone(G_(F,x+6.0*s,1,5.4*z),G_(F,x-5.0*s,H-1,5.4*z),1.05,1.0,WOOD)
    drum(S,o-V(0,.6,0),F.Rp,2.0,r,r,WOODL,1); S.ell(o+V(0,1.5,0),F.Rp,(r*.95,.7,r*.95),BONE); S.add(5,[*(o+V(0,1.7,0)),*F.Rp[:,0],*F.Rp[:,2],r*.90,.6,1.0],o,14,CLAY); S.cone(o+V(0,1.6,0),o+V(0,8.4,0),.9,.7,WOOD); S.ell(o+V(0,8.8,0),I3,(1.3,1.3,1.3),GOLDL)
    for a,q,c,n in peb:
        for i in range(n): S.ell(o+V(math.cos(a)*r*q,3.0+2.7*i,math.sin(a)*r*q),I3,(2.3,1.7,2.3),[CLAYP,MINTP][c])
def peb(F,h=1,c=MINTP,up=1.2,f=1.2): F.S.ell(F.w[h]+F.a[h]*2.6*f+V(0,up,0),I3,(2.3,2.0,2.3),c)
seat=lambda F:stoolx(F,G_(F,-1.5,0,0),F.Rp,1.0,17,8.5)
def sits(**k): return P_(dict(yaw=34,bob=-14.5,sit=1,nostool=1,floor=1,lean=4,fR=(.40,0,.24),fL=(.34,0,.24),kR=(.6,1,.35),kL=(.6,1,.35),hL=(.38,-.62,.10),eL=(-.4,0,1)),k)
P0=((.5,.75,0,2),(1.7,.85,1,1),(2.8,.8,1,3),(4.4,.6,0,1),(5.6,.75,1,1)); P1=((.5,.75,0,3),)+P0[1:]
def carriesfold(F,op=0,R=None): c=(F.w[1]+F.w[-1])/2; R=F.Rp@rx(0) if R is None else R; stoolx(F,c-R@V(0,10,0),R,op,19,6.4); (F.S.box(c+R@V(-.6,2.4,0),R,(1.2,5.2,5.4),.5,CLAY),F.S.box(c+R@V(-.6,2.4,0),R,(1.4,1.4,5.6),.4,MINTL)) if op<.2 else None
EL['rows']=[('A game of pebbles',[sits(lean=16,hpitch=-14,eye='open',brow=1,mouth='flat',hR=(.42,.02,-.10),eR=(-.1,-.9,.7),hL=(.46,-.56,.10),held=[(seat,),(table_,)]),sits(lean=-6,hpitch=8,eye='side',brow=2,mouth='smirk',hR=(.46,-.20,.44),eR=(-.3,-1,.5),hL=(.56,.40,.24),eL=(-.2,-1,.5),held=[(seat,),(table_,),(peb,-1,CLAYP)]),
   sits(lean=24,hpitch=-12,eye='open',brow=-1,mouth='grin',hL=(.80,-.34,.10),eL=(-.4,-.5,.9),gL='point',hR=(-.10,-.64,.30),eR=(-.8,0,1),held=[(seat,),(table_,23,17,.3,P1)]),sits(lean=-8,hpitch=12,eye='happy',brow=2,mouth='smile',held=[(seat,),(table_,23,17,.3,P1)],**{k:CROSSED[k] for k in('hR','eR','hL','eL')})],'40 24 14 40'),
 ('Asleep mid-move',[sits(lean=16,hpitch=-20,eye='shut',mouth='flat',hR=(.78,-.30,.04),eR=(-.4,-.5,.9),held=[(seat,),(table_,),(peb,1,CLAYP)]),sits(lean=22,bob=-15.2,hpitch=-34,htilt=10,eye='shut',mouth='oh',hR=(.76,-.42,.04),eR=(-.4,-.5,.9),held=[(seat,),(table_,),(peb,1,CLAYP)]),
   sits(lean=-4,hpitch=10,eye='wide',brow=2,mouth='shout',hR=(.80,-.14,.10),eR=(-.4,-.8,.8),gR='open',hL=(.40,.06,.50),eL=(-.3,-1,.5),gL='open',held=[(seat,),(table_,),(lambda F:F.S.ell(G_(F,34,31,0),I3,(1.9,1.7,1.9),CLAYP),)])],'50 60 30'),
 ('You moved it',[sits(yaw=44,lean=14,hpitch=2,eye='glare',brow=3,mouth='talk',hL=(.86,.02,.10),eL=(-.3,-1,.5),gL='point',hR=(.34,-.60,.10),eR=(-.5,0,1),held=[(seat,),(table_,)])],'50'),
 ('Takes a seat',[P_(yaw=58,nostool=1,lean=2,mouth='flat',hR=(.44,-.36,.02),hL=(.44,-.36,.02),eR=(-.5,-.6,.8),eL=(-.5,-.6,.8),held=(carriesfold,0)),P_(yaw=40,nostool=1,lean=22,hpitch=-8,hR=(.66,-.80,.06),hL=(.66,-.80,.06),eR=(-.6,-.2,.8),eL=(-.6,-.2,.8),held=(lambda F:stoolx(F,G_(F,22,0,0),F.Rp,1.0,17,8.5),)),
   P_(yaw=34,nostool=1,sit=1,floor=1,bob=-9,lean=24,hpitch=8,eye='wince',mouth='frown',fR=(.32,0,.2),fL=(.26,0,.2),hR=(-.26,-.56,.16),eR=(-.8,0,1),hL=(.50,-.56,.10),eL=(-.4,0,1),held=(seat,)),sits(yaw=50,lean=-4,hpitch=8,eye='shut',mouth='smile',hR=(.40,-.62,.10),eR=(-.4,0,1),held=(seat,))],'20 16 14 50')]+FEEL()
# ================================================================ DESERT GIRL: rows
LIZ=M('3f9468'); LIZS=M('e8b440')
def lizard(F,c,d=(1,0,0),up=(0,1,0),k=1.0,wag=0):
    """a fat little lizard with a frill"""
    D=nrm(A(*d)); U=nrm(A(*up)-D*np.dot(A(*up),D)); Zz=np.cross(D,U); R=frame(D,U); S=F.S; g=S.grp(); P=lambda x,y,z:c+(D*x+U*y+Zz*z)*k
    S.ell(P(0,2.6,0),R,V(4.4,2.5,2.6)*k,LIZ,1.2,g); S.ell(P(5.4,4.2,0),R,V(3.0,2.3,2.3)*k,LIZ,1.0,g); S.chain([P(-3,2.4,0),P(-7,2.6,1.6*wag),P(-10.4,4.2,-.6*wag),P(-12.4,7.0,-1.4*wag)],[1.9*k,1.5*k,1.0*k,.6*k],LIZ,1.0,g)
    S.ell(P(3.2,5.0,0),R,V(.9,3.4,3.3)*k,LIZS); S.ell(P(6.4,5.2,1.7),I3,V(.9,1.0,.9)*k,INKD); S.ell(P(6.4,5.2,-1.7),I3,V(.9,1.0,.9)*k,INKD); [S.ell(P(-1.8+i*2.2,4.8,0),R,V(.8,.8,.9)*k,LIZS) for i in range(3)]
    for x in(2.6,-2.4):
        for z in(1,-1): S.chain([P(x,2.0,2.0*z),P(x+.6,2.0,4.0*z),P(x+1.4,.5,4.6*z)],[1.0*k,.9*k,.8*k],LIZ,.3)
DUNEM=Mat('8a6238 b0854f cfa668 e4c186 f3dcaa',gain=.84); DUNEM.pat=lambda l,loc,n,info:l-.16*((np.abs((((loc[:,1]+loc[:,0]*.42+1.8*np.sin(loc[:,0]*.15))/9)%1)-.5)<.11))
def dune(F,pts,z=-15,h=8): F.S.plate(V(0,0,z),I3,[(x,y) for x,y in pts],h,1.6,DUNEM)
DP=[(-66,.4),(-62,9),(-56,26),(-49,40),(-42,45),(-35,41),(-20,31),(0,19),(20,9),(40,3.6),(60,1.6),(82,.4)]
def dy(x): return float(np.interp(x,[q[0] for q in DP],[q[1] for q in DP]))+1.4
def board(F,x,a,off=0,y=None):
    y=dy(x) if y is None else y; R=rz(a); c=V(x,y+1.0+off,1); S=F.S; S.box(c,R,(13.5,.8,4.6),.8,CLAY); S.box(c+R@V(0,.6,0),R,(9,.6,1.2),.4,BONE); S.chain([c+R@V(12.6,0,0),c+R@V(16.4,2.4,0)],[1.4,1.0],CLAY,.8)
def spray(F,x,n=9,k=1.0,seed=3,back=16):
    rr=np.random.default_rng(seed)
    for i in range(n): a=rr.uniform(0,1); F.S.ell(V(x-4-a*back,dy(x-4-a*back)+rr.uniform(1,9)*k*(1.2-a),rr.uniform(-6,8)),I3,V(1,1,1)*rr.uniform(.9,1.9),SANDC)
def ride(x,a,**k):
    """standing on the board at x along the dune, the slope at a degrees"""
    hip=22.5; y=dy(x)+1.8; s=math.tan(math.radians(a)); f=lambda q:(y+q*hip*s)/hip
    return P_(dict(yaw=22,dx=x,air=1,bob=y-5,lean=2,fR=(-.34,f(-.34),.10),fL=(.38,f(.38),.10),pR=a,pL=a,tR=10,tL=10,kR=(.5,.8,.7),kL=(.8,.8,.3)),k)
def shadow(F,r): F.S.ell(V(0,.2,0),I3,(r*1.4,.5,r),M('6b5a48'))
def onsail(F): c=F.C(-1,F.b.tl+29.5,0); lizard(F,c,(-.9,.1,.5),(0,1,0),1.0,1)
def plop(F):
    heap(F,V(-4,.4,-6),30,9); q=F.P(-1.0,8.6,0); g=F.S.grp(); F.S.ell(q,F.Rh,(5.6,2.6,5.4),SANDC,1,g); F.S.ell(q+V(-.4,2.4,0),F.Rh,(2.9,2.2,2.9),SANDC,1.5,g); R=rz(74)@rx(58); c=V(44,12.5,-6); F.S.box(c,R,(13.5,.8,4.6),.8,CLAY); F.S.box(c+R@V(-1,.6,0),R,(8,.6,1.2),.4,BONE); heap(F,V(41,.4,-4),9,4.5)
GL['rows']=[('Run',[P_(p,srot=10,billow=2) for p in RUN(14)],'6 6 6 6'),
 ('Down the dune',[ride(-42,-8,yaw=30,lean=12,bob=dy(-42)-4,hpitch=-12,eye='wide',mouth='flat',hR=(.30,-.10,.62),hL=(.30,-.10,.62),eR=(-.4,-1,.3),eL=(-.4,-1,.3),gR='open',gL='open',held=[(dune,DP),(board,-42,-8),(kneecap(SUNC),)]),
   ride(-18,-31,lean=-6,mouth='grin',srot=14,billow=3,wind=(-9,4,0),hR=(-.20,.10,.80),hL=(.50,.20,.60),eR=(-.4,-1,.3),eL=(-.2,-1,.3),gR='open',gL='open',held=[(dune,DP),(board,-18,-31),(spray,-26)]),
   ride(16,-26,lean=-16,mouth='laugh',eye='happy',srot=24,billow=4,wind=(-16,7,0),hR=(-.10,.70,.60),hL=(.40,.72,.50),eR=(-.2,-.4,1),eL=(0,-.4,1),gR='open',gL='open',held=[(dune,DP),(board,16,-26),(spray,6,16,1.7,5,24)]),
   P_(yaw=40,bob=-10.5,lean=-10,notail=1,mouth='laugh',eye='happy',hpitch=8,sroll=-10,srot=20,hR=(.05,.34,.76),hL=(.20,.40,.66),eR=(-.2,-1,.4),eL=(-.2,-1,.4),gR='open',gL='open',fR=(.92,.02,.30),fL=(.86,.10,.34),pR=62,pL=52,kR=(.3,1,.3),kL=(.3,1,.3),held=[(plop,),(kneecap(SUNC),)])],'24 10 10 40'),
 ('The wind takes her',[P_(yaw=58,bob=-7,lean=14,hpitch=8,eye='side',mouth='grin',hR=(.38,-.10,.10),hL=(.38,-.10,.10),eR=(-.3,-.8,1),eL=(-.3,-.8,1),fR=(.04,0,.24),fL=(-.04,0,.24),wind=(3,0,0)),
   P_(yaw=58,bob=15,air=1,lean=4,hpitch=4,mouth='grin',srot=6,billow=6,wind=(3,2,0),hR=(.30,.10,.50),hL=(.30,.10,.50),eR=(-.2,-1,.7),eL=(-.2,-1,.7),fR=(.18,.40,.16),fL=(-.22,.62,.16),pR=-30,pL=-50,held=(shadow,9)),
   P_(yaw=58,bob=31,air=1,lean=-4,hpitch=6,eye='wide',brow=2,mouth='laugh',srot=2,billow=8,wind=(4,4,0),hR=(.20,.34,.62),hL=(.20,.34,.62),eR=(-.1,-1,.6),eL=(-.1,-1,.6),fR=(.36,1.26,.20),fL=(-.10,1.18,.20),pR=20,pL=-30,held=(shadow,7)),
   P_(yaw=58,bob=-8,lean=6,hpitch=2,eye='happy',mouth='laugh',sroll=-22,srot=-8,hR=(.10,.36,.80),hL=(.10,.36,.80),eR=(0,-.6,1),eL=(0,-.6,1),gR='open',gL='open',fR=(.10,0,.40),fL=(.10,0,.40),held=(kneecap(SUNC),))],'14 8 30 24'),
 ('Chases a lizard',[P_(yaw=22,lean=30,bob=-5,hpitch=10,eye='open',mouth='grin',hR=(.74,-.16,.20),hL=(.74,-.10,.20),eR=(-.3,-1,.5),eL=(-.3,-1,.5),gR='open',gL='open',fR=(-.40,.06,.12),fL=(.34,.22,.12),pR=-30,pL=14,held=(lambda F:lizard(F,V(48,0,0),(1,0,0),wag=1),)),
   P_(yaw=20,lean=66,bob=-3,hpitch=30,eye='wide',mouth='shout',srot=44,billow=3,wind=(-12,4,0),air=1,hR=(.90,-.10,.20),hL=(.92,.06,.20),eR=(-.1,-1,.5),eL=(-.1,-1,.5),gR='open',gL='open',fR=(-.96,.50,.12),fL=(-.80,.80,.12),pR=-60,pL=-80,held=(lambda F:lizard(F,V(58,2,0),(1,.35,0),wag=-1),)),
   P_(yaw=52,bob=-12,lean=10,hpitch=2,eye='side',brow=2,mouth='flat',hR=(.34,-.36,.56),hL=(.34,-.36,.56),eR=(-.5,-1,.3),eL=(-.5,-1,.3),gR='palm',gL='palm',fR=(-.42,.05,.16),fL=(.34,0,.20),pR=-52,kR=(1,-.9,.15),kL=(1,.7,.2),held=[(onsail,),(kneecap(SUNC,(-1,)),)])],'10 10 50')]+FEEL()

CAST['woman']['rough']='The gourds at her belt run together when seen small.'
CAST['man']['rough']='With his ear to the sand he is mostly a folded shape.'
CAST['elder']['rough']='The pebbles on his little table are very small.'
CAST['girl']['rough']='The dune ends in a hard edge at the bottom.'
