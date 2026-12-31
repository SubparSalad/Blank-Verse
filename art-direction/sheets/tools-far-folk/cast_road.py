"""People on the road, from no one place: pilgrim, young pilgrim, sailor ashore, old salt, explorer."""
from far import *
CAST={}
OAT=Mat('5e4a40 8f7762 bda586 dcc8a4 efe2c4 fbf4de',bias=.03); OATD=M('8d7459'); BERRY=M('a03a5c'); BERRYD=M('6e2742'); TIN=Mat('3a3a42 666871 94989b c0c2bd e9e6d8',gloss=.2,bias=.06); BELLM=Mat('3a2410 6e4818 a87524 d8a63c f6dc84',gloss=.2); FLAT=Mat('5a4436 8a6d4f b8976c d8bd8c f0ddb2',bias=.04)
UP=V(0,1,0)
def fr(F,x,y,z): return F.Rp@V(x,y,z)
def hangcoat(m,L=.62,open_=12,flare=4,fold=5,depth=.06,top=None,rows=7,cols=29,sway=1.0,rag=0):
    """coat skirts that lie on the legs: every row asks where the leg is at its own height, so a short jacket stays slim and a long coat clears the knee"""
    def go(F):
        b,p=F.b,F.p; y=F.yw*.9 if top is None else top; o=F.W(b.be[0]*.05,y,0); op=p.get('open',open_); L_=(b.hip+y)*(p.get('skL') or L); L_=min(L_,o[1]-1.6)
        R=F.Rp@rz(-p.lean*.5-b.hunch*.15); X=b.be[0]*1.02+.5; Z=max(b.pz,b.be[2])*1.0+.7; an=np.radians(np.linspace(op,360-op,cols)); G=np.zeros((rows,cols,3)); w=A(*p.wind); rk=7.0*b.limb; r=np.random.default_rng(7).uniform(-1,1,cols)*rag
        for j,a in enumerate(an):
            out=R@V(math.cos(a),0,math.sin(a)); out[1]=0; out=nrm(out); root=o+R@V(X*math.cos(a),0,Z*math.sin(a)); r0=np.linalg.norm((root-o)*[1,0,1]); hi=0
            for i in range(rows):
                t=i/(rows-1); yy=root[1]-L_*t*(1+(r[j] if i==rows-1 else 0)); need=0
                for q in(1,-1):
                    hp=F.W(0,0,b.pz*.62*q); kn,ak=F.kn[q],F.an[q]
                    if kn[1]>hp[1]-3: P_s=[kn]                                    # knee drawn up: the cloth lies over it
                    else: P_s=[hp+(kn-hp)*np.clip((hp[1]-yy)/(hp[1]-kn[1]),0,1)] if yy>kn[1] else [kn+(ak-kn)*np.clip((kn[1]-yy)/max(1,kn[1]-ak[1]),0,1)*.85]
                    for pt in P_s: need=max(need,np.dot((pt-o)*[1,0,1],out)+rk*(1.0 if yy>kn[1] else .92)-r0)
                f=depth*(math.sin(fold*a+.6)+.35*math.sin(fold*2.3*a+1.7))*t**.7; e=flare*p.flare*t**.9+(r0+flare)*f; hi=max(hi*.97,e,min(need,need*min(1,t*4.6))); ww=w*sway*t**1.5; dn=float(np.dot(ww,out)); ww=ww-out*dn*(.9 if dn<0 and hi>e+.5 else 0); G[i,j]=V(root[0],yy,root[2])+out*hi+ww
        F.S.cloth(G,.55,m,.45)
    return go
# ---------------------------------------------------------------- way-tokens: plain cut tin, one shape for each stop
def _ngon(n,r,a=0): return [(math.cos(a+i*2*math.pi/n)*r,math.sin(a+i*2*math.pi/n)*r) for i in range(n)]
TOK=dict(round=_ngon(10,1.0),square=[(-.9,-.9),(.9,-.9),(.9,.9),(-.9,.9)],peak=[(-1.1,-.9),(1.1,-.9),(0,1.1)],drop=[(0,1.3),(.95,-.1),(.6,-.95),(-.6,-.95),(-.95,-.1)],kite=[(0,1.25),(.95,0),(0,-1.25),(-.95,0)],
 house=[(-.85,-1),(.85,-1),(.85,.15),(0,1.15),(-.85,.15)],bar=[(-.5,-1.3),(.5,-1.3),(.5,1.3),(-.5,1.3)],leaf=[(0,1.3),(.8,.3),(.5,-.7),(0,-1.2),(-.5,-.7),(-.8,.3)],step=[(-1,-1),(1,-1),(1,0),(0,0),(0,1),(-1,1)])
def token(S,c,kind,r=2.3,m=None,flat=None):
    q,u,v=face_cam(); R=frame(u,v) if flat is None else flat; S.plate(c,R,[(x*r,y*r) for x,y in TOK[kind]],.45,.25,m or TIN)
def wayhat(m,toks,brim=15.5,y=5.6,tip=5,r=2.7,band=BERRY,x=-1.2,H=3.6,thread=3.4,pin=None):
    """wide flat hat: a plate with a low flat crown, tin tokens hung from the rim (angle from the front, shape)"""
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(tip); o=F.P(x,y,0); S.ell(o,R,V(brim,.95,brim*.97)*h,m); S.add(5,[*o,*R[:,0],*R[:,2],brim*.94*h,.8*h,1.0],o,brim*h*1.3,m)
        drum(S,o,R,H*h,7.6*h,6.7*h,m,2); S.add(5,[*(o+R@V(0,1.1*h,0)),*R[:,0],*R[:,2],7.6*h,.85*h,1.0],o,11*h,band)
        sw=A(*F.p.wind)*.45+A(*(F.p.tok or (0,0,0)))
        for a,k in toks:
            t=math.radians(a); e=o+R@V(math.cos(t)*brim*.96,0,math.sin(t)*brim*.94)*h; c=e+nrm(-UP*8+sw)*(thread+r); S.cone(e,c,.45,.45,LEAD); token(S,c-UP*.4,k,r)
        if pin: S.box(o+R@V(5.6,2.6,5.4)*h,R@ry(-44)@rx(8),(.5,2.0,1.9),.4,pin)
    return go
TOKS=[(88,'drop'),(124,'square'),(158,'peak'),(202,'house'),(236,'kite'),(272,'leaf')]
def hoodback(m,lin,k=1.0):
    """a deep hood lying open on the back, its lining showing"""
    def go(F):
        b,S=F.b,F.S; g=S.grp(); S.ell(F.C(-b.ch[0]-1.4*k,b.tl*.74,0),F.Rc@rz(-12),V(3.4,7.0,7.0)*k,m,2,g); S.ell(F.C(-b.ch[0]-2.4*k,b.tl*.34,0),F.Rc,V(2.2,4.0,3.2)*k,m,2,g)
        R=F.Rc@rz(58); o=F.C(-b.ch[0]-1.2*k,b.tl+.6,0); S.ell(o,R,V(4.6,1.8,6.2)*k,lin); S.add(5,[*o,*R[:,0],*R[:,2],7.2*k,1.7*k,.78],o,12*k,m)
        for q in(1,-1): S.chain([F.C(-b.ch[0]*.8,b.tl+3.2,5.6*q*k),F.C(1.2,b.tl+2.6,5.4*q*k),F.C(b.ch[0]*.95,b.tl*.86,3.0*q*k)],[2.0*k,1.9*k,1.3*k],m,.8); S.chain([F.C(-b.ch[0]*.6,b.tl+4.0,3.9*q*k),F.C(1.6,b.tl+3.0,3.9*q*k),F.C(b.ch[0]*1.02,b.tl*.88,1.6*q*k)],[1.4*k,1.4*k,1.1*k],lin,.6)
    return go
def bellstaff(F,swing=0,top=25,foot=None,m=WOODL,d=None,up=0,ding=0,h=1):
    """a staff whose tip bends over and carries one small bell"""
    S=F.S; w=F.w[h]; f=V(w[0],1+up,w[2])+fr(F,1.0,0,0) if foot is None else G_(F,*foot); D=nrm(w-f) if d is None else nrm(fr(F,*d)); f=w-D*(w[1]-1)/max(.3,D[1]) if d is not None and foot is None else f
    t=w+D*top; o=nrm(fr(F,.80,0,.55*h)); S.chain([f,w,t],[1.25,1.35,1.3],m,.1); e=t+D*2.6+o*6.6; S.chain([t,t+D*3.4+o*1.6,t+D*4.4+o*4.2,e],[1.3,1.25,1.1,.95],m,.4); S.cone(w+D*4,w+D*7.4,1.75,1.75,BERRY)
    R=frame(o,UP); n=nrm(-UP+o*math.sin(math.radians(swing))*1.4); c=e+n*4.4; S.cone(e,c,.45,.45,LEAD); bell(S,c+n*1.0,frame(np.cross(-n,V(.01,.02,1)),-n),2.6,BELLM)
    if ding: q,u,v=face_cam(); [S.cone(c+(u*math.cos(math.radians(a))+v*math.sin(math.radians(a)))*7.0,c+(u*math.cos(math.radians(a))+v*math.sin(math.radians(a)))*10.5,.75,.75,GOLDL) for a in ((-150,180,150) if ding<0 else (-35,0,35))]
    return c
def h_road(hair,m):
    """hair with a headscarf that only shows when the hat is off"""
    def go(F): hair(F); (kerchief(m,'back',low=-.8)(F) if F.p.get('bare') else None)
    return go
# ================================================================ PILGRIM
CAST['pilgrim']=person('Pilgrim','matron','olive',h_road(h_bun('part',4.2,(-9.0,-2.6),BERRY),BERRY),'4a3630',title='one more hill, she says, at every hill',trunk=T_(OAT,(lambda x,y,z:(x>0)&(np.abs(z)<.6),OATD),(vneck(20.5,6,.8),BERRY)),seat=OAT,colour=(146,50,82),
  legs=dict(kind='stocking',m=BERRYD,shoe='boot',boot=LEA,cuff=OATD),arms=dict(kind='long',wide=1,cuff=BERRY),hat=wayhat(FLAT,TOKS,pin=MOSSG),face=dict(nose='bulb',fat=.5,eye=(70,52,36),blush=1,age=1),
  extras=[hangcoat(C_(OAT,(lambda u,w:w>.92,BERRY),(lambda u,w:(np.abs(u-.27)<.035)&(np.abs(w-.70)<.075),OATD),(lambda u,w:(np.abs(u-.70)<.035)&(np.abs(w-.45)<.07),BERRYD)),L=.78,open_=8,flare=4.6,fold=5),hoodback(OAT,BERRY),belt(LEA,8.6,1.5,buckle=BRASS,grow=1.3),pouch(LEA,-1,1.2)])
PI=CAST['pilgrim']; ps=dict(hR=(.56,-.24,.42),eR=(-.5,-.7,.7),held=(bellstaff,)); PI['hold']=ps; PI['stand']=dict(ps,hL=(.08,-.84,.24)); PI['sidex']=.30; PI['gait']=dict(step=.24,up=.10,sway=4,lean=5,arm=.24,bob=1.2); PI['holdw']=lambda i,s:dict(hR=(.56+(.12,.02,-.06,.02)[i],-.24+(0,.05,0,0)[i],.42),held=(bellstaff,(14,0,-14,0)[i]))
# ================================================================ YOUNG PILGRIM
GRN=M('3f8a55'); GRND=M('2a5f3b'); STRAWH=M('d0a54e')
def bundle(F,c=None,R=None,k=1.08,parts=1):
    """far too much: bag, two rolls, a pot, a pan, one snowshoe, an umbrella and a glass float"""
    b,S=F.b,F.S; R=F.Rc if R is None else R; c=F.C(-b.ch[0]-8.6,b.tl*.66,0) if c is None else c; P=lambda *v:c+R@(A(*v)*k)
    g=S.grp(); S.box(P(0,0,0),R,V(5.6,9.6,9.6)*k,2.8,LEA,1.2,g); S.box(P(-.6,8.0,0),R,V(6.4,3.2,10.0)*k,2.0,M('8a5c36')); [S.box(P(-6.6,1.5,4.4*s),R,V(.7,8.6,.9)*k,.3,LEAD) for s in(1,-1)]
    S.cone(P(.2,14.4,12.6),P(.2,14.4,-12.6),3.8*k,3.8*k,GRN); [S.ring(P(.2,14.4,6.6*s),frame(R[:,0],R[:,1]),3.8*k,.8,CREAM) for s in(1,-1)]
    S.cone(P(.4,-11.8,9.4),P(.4,-11.8,-9.4),3.2*k,3.2*k,M('b06a48')); [S.ring(P(.4,-11.8,5.0*s),frame(R[:,0],R[:,1]),3.2*k,.7,LEAD) for s in(1,-1)]
    if parts:
        a,e=P(-3.4,-7,12.2),P(-3.4,31,15.4); d=nrm(e-a); S.cone(a,a+d*8*k,.8,.8,WOOD); S.cone(a+d*9*k,a+d*30*k,2.7*k,1.3*k,BERRY); S.cone(a+d*30*k,a+d*34*k,.6,.5,WOOD); S.ring(a+d*13*k,frame(nrm(np.cross(d,R[:,2])),np.cross(d,nrm(np.cross(d,R[:,2])))),2.5*k,.6,CREAM)     # umbrella, right
        q=P(-3.0,21.5,-14.0); Q=R@rx(-8); S.ring(q,frame(Q[:,1],Q[:,2]),4.8*k,.95*k,WOODL,1.75); [S.cone(q+Q@V(0,y,-4.2)*k,q+Q@V(0,y,4.2)*k,.6,.6,CORD) for y in(-3.4,0,3.4)]; S.cone(q-Q@V(0,8.2,0)*k,q-Q@V(0,14,0)*k,1.2*k,.9*k,WOODL)      # snowshoe, left
        q=P(-1.2,-1.0,-13.6); S.ell(q,R,V(4.6,4.8,4.0)*k,IRON); S.add(5,[*(q+R@V(0,3.4,0)*k),*R[:,0],*R[:,2],3.6*k,.8,1.0],q,6*k,STEEL)
        q=P(-5.0,-4.0,11.2); S.ell(q,R@ry(-30),V(1.3,4.6,4.6)*k,M('74767e',gloss=.2)); S.cone(q+R@V(0,4,0)*k,q+R@V(0,9.4,.6)*k,.85,.85,IRON)
        q=P(-1.0,-15.6,11.0); S.cone(P(.4,-11.8,9.4),q,.45,.45,CORD); S.ell(q-UP*1.4,R,V(2.8,2.8,2.8)*k,GLASS)
    return c
def bstraps(F):
    b,S=F.b,F.S
    for s in(1,-1): S.chain([F.C(-b.ch[0]-1.5,b.tl*.95,b.sw*.7*s),F.C(-.5,b.tl+2.9,b.sw*.66*s),F.C(b.ch[0]*.95,b.tl*.80,b.sw*.70*s),F.C(b.ch[0]*.7,b.tl*.34,b.sw*.95*s),F.C(-b.ch[0]*.4,b.tl*.2,b.sw*1.05*s)],[1.0]*5,LEAD,.3)
def pack_on(F):
    if not F.p.get('nopack'): bstraps(F); bundle(F)
CAST['young_pilgrim']=person('Young pilgrim','child','rosy',h_under(5.2,b='mess',seed=6),'c08a42',title='packed for every weather, and one that isn’t real',trunk=T_(GRN,(lambda x,y,z:(x>0)&(np.abs(z)<.5),GRND)),seat=GRN,colour=(44,110,66),bodyx=dict(hip=27,tl=16,sw=5.8,ua=9.4,fa=9.2,ch=(4.6,6.0,5.4),be=(4.3,5.6,4.9),limb=.74,hs=1.07),
  legs=dict(m=M('6d5645'),shoe='boot',boot=LEA,tuck=1,cuff=OAT),arms=dict(kind='long',m=OAT,wide=1,cuff=OATD),hat=wayhat(FLAT,[(92,'round'),(180,'peak'),(268,'square')],brim=12.4,y=6.4,tip=12,band=GRN,H=3.2,r=2.6,thread=2.8),face=dict(nose='button',eye=(64,104,96),ez=3.0,gap=1),browm=M('9a6a34'),
  extras=[hangcoat(C_(GRN,(lambda u,w:w>.86,GRND)),L=.42,open_=16,flare=2.8,fold=4,depth=.04),belt(CORD,6.2,1.2,grow=1.0),scarf(OAT,1,7,-1),pack_on])
YP=CAST['young_pilgrim']; YP['stand']=dict(STRAPS,lean=9,hpitch=4); YP['gait']=dict(step=.27,up=.13,lean=14,bob=1.5,sway=4); YP['holdw']=lambda i,s:dict(STRAPS)
YP['near']=dict(hR=STRAPS['hR'],eR=STRAPS['eR'],lean=9)
# ================================================================ SAILOR ASHORE
SBLUE=M('2f63a8'); SBLUED=M('1f4274'); MARI=M('e0a035'); CANV=M('8f7a58'); SAILC=Mat('6f6460 a3958a d0c3ae ebe0c8 fbf5e2',bias=.06); JUTE=Mat('5a4630 8c7048 bfa06c e2cc98 f8ecc8')
def tubeleg(F,k,rs,m,hem=.40,k0=0.0):
    """one wide trouser leg as cloth: rs gives the radius at the hip, the knee and the hem; hem is how far above the ankle it ends"""
    b=F.b; hip=F.W(0,0,b.pz*.62*k); kn,an=F.kn[k],F.an[k]; end=an+(kn-an)*hem; toe=nrm(fr(F,1,0,0)); pts=[hip,(hip+kn)/2,kn+(hip-kn)*.12,kn+(end-kn)*.35,end]; r=[rs[0],(rs[0]+rs[1])/2,rs[1],rs[1]+(rs[2]-rs[1])*.35,rs[2]]; G=np.zeros((5,17,3)); w=A(*F.p.wind)*.18
    for i,p in enumerate(pts):
        d=nrm(pts[min(i+1,4)]-pts[max(i-1,0)]); u=nrm(toe-d*np.dot(toe,d)+V(1e-5,0,0)) if abs(np.dot(toe,d))<.97 else nrm(UP-d*np.dot(UP,d)); v=np.cross(d,u)
        for j in range(17): a=2*math.pi*j/16; f=1+.06*(i/4)*math.sin(5*a+k); G[i,j]=p+(u*math.cos(a)+v*math.sin(a))*r[i]*b.limb*f+(w*(i/4)**2 if i>2 else 0)
    F.S.cone(hip,kn,5.2*b.limb,5.2*b.limb,m); F.S.cloth(G,.6,m,.5)
def wides(m,rs=(6.0,6.4,8.0),hem=.42):
    return lambda F:[tubeleg(F,k,rs,m,hem) for k in(1,-1)] and None
def squarecollar(m,front=9,back=13,w=2.4,tog=None):
    """a big square of cloth with a hole for the head, lying square on the chest and on the back"""
    def go(F):
        b,S=F.b,F.S; t=b.tl; lb=b.limb; W_=b.sw+w; fx=b.ch[0]+2.4; top=t+3.9*lb+.5; sw=A(*F.p.wind)*.35
        pr=[(fx+.6,t-front),(fx+.4,t-front*.45),(fx-1.0,t+.6),(2.4,top),(-2.2,top),(-fx+1.0,t+1.0),(-fx-.6,t-back*.4),(-fx-1.6,t-back)]; G=np.zeros((8,9,3))
        for i,(x,y) in enumerate(pr):
            for j in range(9):
                z=(j/8*2-1); dip=2.6*math.exp(-(z*W_/4.2)**2) if 1<i<6 else 0; sag=-1.4*abs(z)**3*(1 if i in(0,7) else 0); out=(1-abs(z)**4*.25) if i in(0,1,6,7) else 1; G[i,j]=F.C(x*out,y-dip+sag,z*W_)+(sw if i==7 else sw*.4 if i==6 else 0)
        S.cloth(G,.65,m,.4)
        for q in(G[0,0],G[0,-1],G[7,0],G[7,-1]): S.ell(q-UP*.8,F.Rc,(1.5,1.5,1.5),tog or JUTE)
    return go
quarters=lambda a,b_,e:C_(a,(lambda u,w:(u<.5)==(np.where(w<.5,w<.0,w>.70)),b_),(lambda u,w:((u<.09)|(u>.91)|(w<.05)|(w>.955)),e))
def tailcap(m,roll,tail=9,side=1):
    """a knitted cap with a long soft end, knotted at the tip"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.8,5.4,0),F.Rh@rz(12),V(7.5,5.9,7.4)*h,m,1,None,'cap'); ring_h(F,4.3,7.3,7.2,1.8,roll,tip=12,x=-1.0); w=A(*F.p.wind)*.35+A(*(F.p.tok or (0,0,0))); a=F.P(-2.4,8.0,1.0*side); c=a+F.Rh@V(-3.6,1.2,5.6*side)*h; e=c+F.Rh@V(-2.0,-2.0,2.6*side)*h*(tail/9)-UP*tail*.55+w
        S.chain([a,c,e],[4.2*h,2.9*h,1.6*h],m,.6); S.ell(e,F.Rh,V(2.2,2.2,2.2)*h,MARI)
    return go
def kitbag(S,c,a,R,r=5.8):
    """a soft canvas bag from its round base c to its tied neck a: sags, bulges, and ends in a gathered frill"""
    d=nrm(a-c); L=np.linalg.norm(a-c); g=S.grp(); drum(S,c,frame(R[:,1],d),3,r*.94,r,CANV,1,g)
    for t,k in((.12,1.0),(.30,1.05),(.50,.98),(.68,1.04),(.84,.88)): S.ell(c+d*L*t,frame(d,R[:,1]),(L*.17,r*k,r*k),CANV,2.5,g)
    S.cone(a-d*4,a-d*1.0,r*.66,2.4,CANV,1.5,g); S.ring(a,frame(R[:,1],np.cross(d,R[:,1])),2.0,1.1,JUTE); X=R[:,1]; Y=np.cross(d,X); [S.cone(a+d*.4,a+d*(4.6+.8*(i%2))+(X*math.cos(i*1.05)+Y*math.sin(i*1.05))*(3.6+.5*(i%2)),1.2,1.0,CANV,.3) for i in range(6)]
    for t in(.20,.60): q=c+d*L*t; S.ring(q,frame(R[:,1],np.cross(d,R[:,1])),r*1.02,.9,SBLUE)
def duffel(F):
    if F.p.get('nobag'): return
    b,S=F.b,F.S; a=F.C(-b.ch[0]-3.8,b.tl+13,-b.sw-4.0); c=F.C(-b.ch[0]-6.0,-10,b.sw*1.15); d=nrm(a-c); g=S.grp(); R=frame(d,F.Rc@V(-1,0,0)); kitbag(S,c,a,frame(d,F.Rc@V(-1,0,0)))
    S.chain([a-d*2,F.C(1.0,b.tl+4.0*b.limb,-b.sw*.8),F.w[-1],F.w[-1]-UP*4],[1.0]*4,JUTE,.2); S.ell(c+d*6-F.Rc@V(5.6,0,0),np.eye(3),(2.4,2.4,2.4),GLASSB)
CAST['sailor_ashore']=person('Sailor ashore','man','deep',h_short('none',2.8,seed=4),'1c1518',title='the land will stop rocking any day now',trunk=T_(SBLUE,(lambda x,y,z:y<5.2,SBLUED)),seat=SAILC,colour=(38,82,146),bodyx=dict(hip=38,tl=20.5,sw=8.2,limb=.94,hs=1.08),
  legs=dict(kind='bare',m=SAILC,shoe='slipper',boot=LEA),arms=dict(kind='rolled',m=SBLUE,cuff=SBLUED),hat=tailcap(SAILC,SBLUE),face=dict(nose='broad',eye=(58,38,30),thick=1),
  extras=[wides(SAILC),squarecollar(quarters(SAILC,MARI,SBLUED)),belt(JUTE,2.2,1.2),duffel])
SA=CAST['sailor_ashore']; bg=dict(hL=(.42,-.10,.0),eL=(-.2,-1,.6)); SA['stand']=dict(bg,hR=(.06,-.84,.28),fR=(.04,0,.30),fL=(-.03,0,.26),tilt=3); SA['hold']=bg; SA['near']=dict(ONEHIP,hR=HIPS['hR'])
SA['gait']=dict(step=.24,up=.15,bob=1.6,lean=0,out=.30,sway=11)
SA['holdw']=lambda i,s:dict(hR=((.02,-.70,.56),(-.05,-.50,.80),(.20,-.72,.50),(.10,-.88,.24))[i],eR=(-.6,0,1),htilt=(0,-9,0,9)[i],shift=(0,(0,-2.6,0,2.6)[i]),lean=(6,-5,6,-5)[i])
# ================================================================ OLD SALT
OILY=Mat('4a3012 7d5317 b57e1f dca534 f3cb5e ffeeaa',gloss=.30,bias=.03); OILYD=M('8a5c1c'); INDI=M('3a4668'); PITCH=M('3b3636')
def glassup(F,ext=1.0,sag=0,z=-1.6):
    """the spyglass at her far eye"""
    S=F.S; a=F.P(8.2,.2,z); b_=(F.w[-1]+F.w[1])/2; d=nrm(F.Rh@V(1,0,0)+UP*sag); spy(S,a,d,ext)
def spy(S,a,d,ext=1.0,k=1.0):
    """spyglass from the eye end: two brass draws and a dark leather barrel"""
    c=a; S.cone(c,c+d*.6*k,1.9*k,1.9*k,GOLDL)
    for r,L,m in((1.35,4.6*ext,BRASS),(1.8,5.6*ext,BRASS),(2.5,8.4,PITCH)): S.cone(c+d*r*.6*k,c+d*(L-r*.4)*k,r*k,r*k,m); c=c+d*L*k; S.cone(c-d*.5*k,c+d*.3*k,(r+.6)*k,(r+.6)*k,GOLDL)
def spybelt(F):
    if F.p.get('nospy'): return
    b=F.b; a=F.W(b.be[0]*.9+2.2,14.5,4.6); d=nrm(F.W(b.be[0]*.9+3.0,-2,6.6)-a); a=a+d*1.0; spy(F.S,a,d,.40,1.0)
def oversh(tie,s=-1,r=2.3):
    """a thick braid brought forward over one shoulder"""
    def go(F):
        cap(F,.95); swept(F,(-6.5,-3.6),6.4,1.7); [lock(F,(x,y,.5*k),(f,-.42,k),L,1.9,.10) for k in(1,-1) for x,y,f,L in((5.0,5.5,-.02,6.4),(3.4,6.2,-.12,7.0))]; F.S.chain([F.P(6.6,5.2,.1),F.P(5.6,7.0,.1),F.P(4.0,8.1,.1)],[.55]*3,M('a39ca4'),.2); b,S=F.b,F.S; h=b.hs; P=[F.P(-6.0,-4.6,3.4*s),F.C(-1.0,b.tl+5.6*b.limb,b.sw*.62*s),F.C(b.ch[0]*.92,b.tl+1.4,b.sw*.64*s),F.C(b.ch[0]+2.4,b.tl*.70,b.sw*.52*s),F.C(max(b.ch[0],b.be[0])+2.6,b.tl*.36,b.sw*.46*s)]; T_=[]
        for i in range(4): T_+=[P[i]+(P[i+1]-P[i])*t for t in(0,.34,.67)]
        T_.append(P[4]); q,u,v=face_cam()
        for i,c in enumerate(T_): d=nrm(T_[min(i+1,12)]-T_[max(0,i-1)]); sd=nrm(np.cross(d,q)); S.ell(c+sd*(.8 if i%2 else -.8),frame(d,sd),V(2.3,r*(1-.022*i),r*(1-.022*i)),F.hairm)
        d=nrm(T_[-1]-T_[-3]); e=T_[-1]+d*2.0; S.ell(e,frame(d,sd),(1.3,2.0,2.0),tie); S.cone(e+d*1.4,e+d*4.4,1.7,.7,F.hairm)
    return go
def oneear(m,k=1): return lambda F:F.S.ring(F.P(-.3,-4.9,6.9*k),frame(F.Rh[:,0],F.Rh[:,1]),1.7*F.b.hs,.65*F.b.hs,m)
def highcollar(m,r=6.4,H=1.9):
    def go(F): o=F.nb+F.Rc@V(-.6,-.4,0); R=F.Rc@rz(12); F.S.add(5,[*o,*R[:,0],*R[:,2],r*F.b.hs*.95,H,1.0],o,12,m)
    return go
CAST['old_salt']=person('Old salt','gran','b4704c',oversh(INDI),'e4dfda',title='has an opinion about your knots',trunk=T_(OILY,(lambda x,y,z:(x>0)&(np.abs(z)<.6),OILYD),(vneck(19.5,5,.9),INDI)),seat=INDI,colour=(154,104,28),hairm=Mat('6d6875 9c95a0 c8c1c4 e9e3dc fffdf6',gain=1.15,bias=-.02),browm=SNOW,
  bodyx=dict(hip=27,tl=19.5,sw=9.4,hunch=8,ch=(7.0,7.4,8.8),be=(7.8,7.8,8.8),pz=9.0,limb=1.10,hs=1.17,bust=.9),
  legs=dict(m=INDI,shoe='boot',boot=PITCH,cuff=INDI,tuck=1),arms=dict(kind='long',m=OILY,wide=1,cuff=OILYD),face=dict(nose='hook',fat=.3,age=1,eye=(86,124,140),thick=1,blush=1,chin=.8),
  extras=[hangcoat(C_(OILY,(lambda u,w:w>.92,OILYD),(lambda u,w:(u<.03)|(u>.97),OILYD)),L=.80,open_=10,flare=3.0,fold=4,depth=.04),highcollar(INDI),lapels(OILYD),belt(PITCH,8.4,1.4,buckle=GOLDL,grow=.9),oneear(GOLDL),spybelt])
OS=CAST['old_salt']; OS['stand']=dict(HIPS,fR=(.04,0,.34),fL=(-.02,0,.32)); OS['near']=dict(hR=HIPS['hR'],eR=HIPS['eR']); OS['gait']=dict(step=.24,up=.10,sway=7,bob=1.0,arm=.26,lean=3,out=.26)
# ================================================================ EXPLORER
TERRA=M('b5542c'); TERRAD=M('7c3620'); SANDY=M('c7ab7c'); GREYH=M('8a827f'); PAPR=Mat('a8946c d0bd93 ecdcb4 f8eecf fffbe8',bias=.10)
def h_mane(r=3.2,seed=5,vol=1.10,streak=None):
    """big loose curls with grey streaks, tied low"""
    def go(F):
        cap(F,1.0); rr=np.random.default_rng(seed); h=F.b.hs
        for el,n in((82,1),(56,6),(30,8),(4,9),(-20,8),(-44,6)):
            for i in range(n):
                z=math.radians(-124+248*(i+.5)/n) if el<70 else 0; e=math.radians(el); q=V(-math.cos(e)*math.cos(z),math.sin(e),math.cos(e)*math.sin(z))*V(8.4,7.6,7.8)*vol+V(-1.8,.6,0)+V(*rr.uniform(-.5,.5,3)); st=streak is not None and (.30<math.sin(z)*math.cos(e)<.62 or -.92<math.sin(z)*math.cos(e)<-.76) and el>-30
                F.S.ell(F.P(*q),F.Rh,V(1,1,1)*r*h*rr.uniform(.85,1.12),streak if st else F.hairm)
        for j,z in enumerate((-4.2,-1.4,1.4,4.2)): F.S.ell(F.P(4.4-abs(z)*.25,7.4-abs(z)*.15,z),F.Rh,V(1,1,1)*r*.84*h,streak if streak is not None and j==3 else F.hairm)
    return go
def goggles(F,down=0):
    S=F.S; h=F.b.hs; y=5.0; ring_h(F,y,7.6,7.4,.95,LEAD,tip=4,x=-.6)
    for k in(1,-1):
        q=F.P(7.6,y+.3,2.9*k); d=nrm(F.Rh@V(1,.22,.16*k)); R=frame(d,F.Rh[:,1]); S.ell(q,R,V(1.0,2.5,2.5)*h,GLASSB); S.ring(q+d*.5*h,frame(R[:,1],R[:,2]),2.5*h,.75*h,BRASS)
def tubeback(F):
    """rolled maps in a leather tube, slung across the back"""
    b,S=F.b,F.S; a=F.C(-b.ch[0]-3.6,b.tl+5,b.sw+1.6); c=F.C(-b.ch[0]-4.4,-3,-b.sw*.9); d=nrm(a-c); R=frame(d,F.Rc@V(-1,0,0)); drum(S,c,frame(R[:,1],d),np.linalg.norm(a-c),4.0,4.4,LEA,3)
    for t in(.12,.93): S.ring(c+(a-c)*t,frame(R[:,1],R[:,2]),4.3,.9,BRASS)
    for i,(u,v,L) in enumerate(((1.6,.6,10),(-1.6,1.4,7.5),(.2,-1.8,12.5))): q=a+R[:,1]*u+R[:,2]*v; S.cone(q-d*2,q+d*L*.9,1.55,1.55,PAPR); S.cone(q+d*L*.45,q+d*L*.52,1.8,1.8,(RED,TEALW,LEAD)[i])
    S.chain([a-d*3,F.C(-.5,b.tl+3.4*b.limb,b.sw*.62),F.C(b.ch[0]*1.0,b.tl*.66,0),F.C(b.be[0]*1.0,b.tl*.30,-b.sw*.75),c+d*3],[1.0]*5,LEAD,.3)
def kneetile(F):
    d=nrm(fr(F,1,0,.1)); q=F.kn[1]+d*4.4*F.b.limb; S=F.S; S.box(q,frame(d,UP),(.7,2.4,2.4),.4,SLA[1]); S.box(q+d*.5,frame(d,UP),(.5,1.0,1.0),.2,LICH)
def pockets(m,flap):
    def go(F):
        b,S=F.b,F.S
        q=F.C(b.ch[0]*.95+1.6,b.tl*.62,-b.sw*.52); R=F.Rc@ry(24); S.box(q,R,(.9,2.2,2.3),.5,m); S.box(q+R@V(.4,2.0,0),R,(.9,.8,2.6),.4,flap); [S.cone(q+R@V(0,2.4,t),q+R@V(.2,5.2+t*.4,t),.6,.6,c) for t,c in((-1.0,GOLDL),(1.0,TEALW))]      # pencils
        for z in(1,-1):
            q=F.W(b.be[0]*.95+2.6,-1.6,b.pz*.66*z); R=F.Rp@ry(-30*z)@rz(8); S.box(q,R,(1.1,3.0,2.8),.6,m); S.box(q+R@V(.5,2.4,0),R,(1.1,1.0,3.1),.4,flap)
            q=F.W(-1.6,-1.6,(b.pz+3.0)*z); S.box(q,F.Rp,(2.7,3.0,1.1),.6,m); S.box(q+fr(F,0,2.4,.4*z),F.Rp,(3.0,1.0,1.1),.4,flap)
    return go
CAST['explorer']=person('Explorer','lean','brown',h_mane(streak=GREYH),'2e2022',title='never lost, only early',trunk=T_(TERRA,(lambda x,y,z:(x>0)&(np.abs(z)<.6),TERRAD),(vneck(22,7,.6),CREAM)),seat=M('6a5a48'),colour=(158,70,36),browm=M('4a3a3c'),bodyx=dict(sw=7.4,hip=40,tl=21,bust=.55,limb=.88,hs=1.08,hunch=0),
  legs=dict(m=M('6a5a48'),shoe='boot',boot=LEA,cuff=LEAD,tuck=1,strap=LEAD,kneewrap=None),arms=dict(kind='rolled',m=TERRA,cuff=SANDY),face=dict(nose='long',eye=(64,44,32),lash=1,age=1),
  extras=[hangcoat(C_(TERRA,(lambda u,w:w>.90,TERRAD)),L=.36,open_=9,flare=2.8,fold=4,depth=.03),pockets(M('9a4526'),SANDY),belt(LEAD,8.6,1.4,buckle=BRASS,grow=1.2),kneetile,scarf(TEALW,0),tubeback,goggles,lambda F:(ropecoil(F,F.W(2.0,-8.0,-F.b.pz-4.6),frame(nrm(fr(F,.80,0,.60)),UP),5.2) if not F.p.get('norope') else None)])
EX=CAST['explorer']; EX['stand']=dict(ONEHIP,hpitch=5,lean=-2); EX['near']=dict(hR=HIPS['hR'],eR=HIPS['eR']); EX['gait']=dict(step=.32,up=.15,lean=5,bob=1.4,arm=.42)

# ================================================================ PILGRIM'S DAYS
def bare_foot(F,k,spread=0,both=None):
    """takes the boot off foot k and draws the foot, sole or side, with toes"""
    S=F.S; b=F.b; L=O(F.ch['legs']); drop=[L.boot,L.cuff,SOLE]; keep=[i for i in range(len(S.p)) if not(any(S.m[i] is m for m in drop) and np.linalg.norm(np.array(S.p[i][19:22])-F.an[k])<15*b.boot)]
    S.p=[S.p[i] for i in keep]; S.m=[S.m[i] for i in keep]; S.lay=[S.lay[i] for i in keep]; S.info=[S.info[i] for i in keep]
def footskin(F,k,f,up,spread=0,sc=1.0):
    S=F.S; an=F.an[k]; kn=F.kn[k]; f=nrm(f); up=nrm(up-f*np.dot(up,f)); R=frame(f,up); h=F.b.boot*sc; g=S.grp(); S.cone(an+(kn-an)*.34,an,3.2*F.b.limb,2.9*F.b.limb,F.skin,1,g); S.ell(an+R@V(-1.0,-1.6,0)*h,R,V(3.2,2.9,2.8)*h,F.skin,1.2,g); S.ell(an+R@V(4.0,-2.2,0)*h,R,V(5.0,2.3,3.2)*h,F.skin,1.2,g)
    for i in range(5): z=(-2.8+1.4*i)*(1+.45*spread); S.ell(an+R@V(8.9-.35*abs(i-1)-(.2*i),-1.9+(.8*spread if i in(0,4) else 0),z*k*-1)*h,R,V(1.5 if i==0 else 1.15,1.2 if i==0 else .95,.95 if i==0 else .75)*h,F.skin)
def empty_boot(F,x,z,a=0,tip=0,m=LEA):
    S=F.S; R=F.Rp@ry(a)@rz(tip); k=F.b.boot; an=G_(F,x,5.6*k+(2 if tip else 0),z); g=S.grp(); S.cone(an,an+R@V(0,8,0),4.0*k,4.5*k,m,1,g); S.ell(an+R@V(2.4,-2,0)*k,R,V(6.9,4.1,4.2)*k,m,1.8,g); S.box(an+R@V(3.2,-5,0)*k,R,V(8.6,1,4.1)*k,.8,SOLE); S.ell(an+R@V(0,11.4,0),R,(3.0,1.0,3.0),PITCH); S.ring(an+R@V(0,10.2,0),frame(R[:,0],R[:,2]),4.2*k,1.0,OATD)
STONE=M('8d8f8a'); STONED=M('5d625f'); DIRT=M('6b5a44')
def waystone(F,x=25,z=0,leaves=0,pebble=0):
    S=F.S; g=S.grp(); c=G_(F,x,0,z); S.box(c+UP*8.6,F.Rp@rz(-3),(7.0,8.4,8.0),3.4,STONE,3,g); S.ell(c+UP*16.4,F.Rp@rz(6),(6.2,7.4,7.2),STONE,3,g); S.ell(c+UP*1.0,F.Rp,(11,2.2,12),MOSSG); S.ell(c+fr(F,-2.0,21.8,2.0),F.Rp,(4.8,1.6,4.6),MOSSG)
    o=nrm(fr(F,.35,0,1)); [S.cone(c+o*7.9+UP*(9+3.2*i)+fr(F,-2.6+.7*i,0,0),c+o*7.9+UP*(9+3.2*i)+fr(F,2.0-.7*i,0,0),.75,.75,STONED) for i in range(3)]
    if pebble: S.ell(c+UP*25.6,F.Rp,(3.0,1.8,3.0),M('b9a58a')); S.ell(c+UP*28.4,F.Rp,(2.0,1.3,2.0),M('9c6f5a'))
    if leaves:
        for i,(a,y,u) in enumerate(((-3,30,8),(8,33,2),(15,27,-4),(12,20,10),(20,14,6))): S.ell(c+fr(F,a,y,u),frame(nrm(V(math.cos(i),math.sin(i*1.7),.2)),UP),(2.2,.8,1.4),(RUSTY,LICH,MOSSG)[i%3])
def staff_by(F,x,z,h=58,lean=0,face=1):
    S=F.S; f=G_(F,x,1,z); t=f+fr(F,lean,h,0); D=nrm(t-f); o=nrm(fr(F,.80*face,0,.55)); S.cone(f,t,1.25,1.3,WOODL); e=t+D*2.6+o*6.6; S.chain([t,t+D*3.4+o*1.6,t+D*4.4+o*4.2,e],[1.3,1.25,1.1,.95],WOODL,.4); S.cone(e,e-UP*4,.45,.45,LEAD); bell(S,e-UP*5.2,np.eye(3),2.6,BELLM); S.cone(f+D*h*.52,f+D*(h*.52+3.4),1.75,1.75,BERRY)
def steps(F,H=16,X=9,Z=15,back=1): S=F.S; S.box(G_(F,-4,H*.5,0),F.Rp,(X,H*.5,Z),1.0,STONE); S.box(G_(F,-4,H-.8,0),F.Rp,(X+.8,1.2,Z+.8),.7,M('a9a79c')); (S.box(G_(F,-4-X*1.6,H*.92,0),F.Rp,(X*.7,H*.92,Z),1.0,STONED) if back else None)
def hatheld(F,lift=0,at=None,k=1.0):
    """her hat held out by the brim, tipped so the crown and the whole front row of tokens can be seen"""
    S=F.S; q,u,v=face_cam(); n=nrm(q*.62+v*.80); R=frame(u,n); c=((F.w[1]+F.w[-1])/2 if at is None else at)+UP*lift+q*3.0; r=15.0*k; f=R[:,2]*(1 if np.dot(R[:,2],q)>0 else -1)
    S.ell(c,R,(r,1.0,r),FLAT); S.add(5,[*c,*R[:,0],*R[:,2],r*.94,.9,1.0],c,r*1.3,FLAT); drum(S,c,R,4.4,7.8*k,6.8*k,FLAT,2); S.add(5,[*(c+n*1.2),*R[:,0],*R[:,2],7.8*k,.95,1.0],c,11,BERRY); S.box(c+n*2.6+u*5.4+f*5.2,frame(u*.7+f*-.7,n),(1.9,2.0,.6),.4,MOSSG)
    for i,(a,t) in enumerate(TOKS[:5]): x=(-13.2+6.6*i)*k; e=c+u*x+f*math.sqrt(max(0,(r*.96)**2-x*x)); L=3.2+1.8*(i%2); S.cone(e,e-UP*L+q,.42,.42,LEAD); token(S,e-UP*(L+2.4)+q*1.4,t,3.2,M('7b808a',gloss=.25))
kn2=dict(yaw=40,bob=-14,lean=12,hpitch=-6,open=32,fR=(-.34,.02,.16),fL=(.34,0,.20),kR=(1,-.7,.2),kL=(1,.5,.2),pR=-40)
sp=lambda **k:P_(dict(yaw=52,bob=-11,sit=1,open=10,lean=-2,fR=(.62,0,.24),fL=(.62,0,.20),kR=(.7,1,.2),kL=(.7,1,.2)),k)
def feet(k,f,spread=0,sc=1.0): return lambda F:(bare_foot(F,k),footskin(F,k,fr(F,*f),fr(F,-f[1],f[0]+.01,0) if abs(f[0])+abs(f[1])>.3 else UP,spread,sc)) and None
LB=lambda *a:(bellstaff,*a,-1)
PI['rows']=[('Rings, and waits',[P_(yaw=48,lean=-4,hL=(.62,.08,.40),eL=(-.4,-.8,.7),held=LB(-46,22,None,WOODL,None,9,0),hR=HIPS['hR'],eR=HIPS['eR'],hpitch=8,mouth='smile'),P_(yaw=48,lean=6,mouth='talk',brow=2,hL=(.70,-.06,.40),eL=(-.4,-.8,.7),held=LB(46,22,None,WOODL,None,3,1),hR=(-.20,-.44,.56),eR=(-.8,0,.6),gR='open',fR=(-.14,.03,.16),pR=-26,fL=(.14,0,.16)),P_(yaw=48,lean=9,htilt=12,hyaw=8,eye='side',brow=2,mouth='oh',hL=(.58,-.24,.40),eL=(-.5,-.7,.7),held=LB(0,25,None,WOODL,None,0,0),hR=(.12,.20,.36),eR=(-.3,-.4,1),gR='open'),P_(yaw=58,lean=-2,hpitch=-2,eye='shut',mouth='smile',hL=(.50,-.20,.02),hR=(.50,-.34,-.16),eR=(-.4,-.8,1),eL=(-.4,-.8,1),held=LB(0,16,(15,0,0),WOODL,None,0,0),fR=(.20,0,.10),pR=18)],'12 14 40 60'),
 ('Greets the old stone',[P_(kn2,mouth='flat',lean=20,hR=(.92,-.30,.10),eR=(-.4,-.4,1),gR='open',hL=(.34,-.66,.06),eL=(-.5,0,1),held=[(waystone,25,0,1),(staff_by,40,-12)]),P_(kn2,lean=20,hpitch=-10,mouth='oh',hR=(.90,-.34,-.06),eR=(-.4,-.5,1),hL=(.46,-.62,.0),eL=(-.5,0,1),held=[(waystone,25,0,0,1),(staff_by,40,-12)]),P_(kn2,lean=24,hpitch=4,eye='happy',mouth='smile',hR=(.88,-.46,.10),eR=(-.4,-.3,1),gR='open',hL=(.30,-.66,.0),eL=(-.3,-.2,1),held=[(waystone,25,0,0,1),(staff_by,40,-12)])],'16 24 60'),
 ('Oh, her poor feet',[sp(lean=-16,hpitch=8,eye='wince',mouth='grin',fR=(.86,.40,.14),kR=(.5,1,.3),pR=30,hR=(.76,-.34,.0),hL=(.72,-.30,-.12),eR=(-.5,-.4,1),eL=(-.5,-.4,1),held=(steps,)),
   sp(lean=9,hpitch=-8,eye='shut',mouth='oh',fR=(.46,.46,-.10),kR=(.55,.3,1),fL=(.52,0,.22),hR=(.62,-.62,-.10),hL=(.68,-.58,-.02),eR=(-.4,0,1),eL=(-.4,0,1),held=[(steps,),(feet(1,(.9,.2,-.4)),),(empty_boot,33,12,20)]),
   sp(lean=-20,hpitch=14,eye='happy',mouth='smile',fR=(.98,.14,.26),fL=(.98,.14,.16),hR=(-.42,-.66,.24),hL=(-.42,-.66,.24),eR=(-1,.1,.4),eL=(-1,.1,.4),held=[(steps,),(feet(1,(.35,1,0),1),),(feet(-1,(.35,1,0),1),),(empty_boot,8,21,30),(empty_boot,16,24,-10,0)])],'20 24 60'),
 ('One from every stop',[P_(yaw=64,bare=1,eye='happy',mouth='grin',lean=-3,hR=(.50,-.40,.42),hL=(.50,-.40,.42),eR=(-.5,-.3,1),eL=(-.5,-.3,1),held=(hatheld,-1)),P_(yaw=64,bare=1,mouth='talk',brow=2,htilt=5,hL=(.52,-.30,.52),eL=(-.5,-.6,1),hR=(.74,-.66,.30),eR=(-.5,-.2,1),gR='point',held=(lambda F:hatheld(F,0,at=F.w[-1]+F.Rp@V(2,0,11)),)),P_(yaw=66,htilt=-10,lean=-4,eye='happy',mouth='laugh',tok=(10,0,0),hR=(.26,.40,.62),eR=(.0,-.2,1),gR='open',hL=HIPS['hL'],eL=HIPS['eL'])],'50 40 30')]+[('Laugh',[P_(p,ps) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],ps)],'40'),('Sad',[P_(sad()[0],ps)],'60')]

# ================================================================ YOUNG PILGRIM'S DAYS
def ground_bundle(F,x,z,a=0,tip=0,y=None,parts=1): R=F.Rp@ry(a)@rz(tip); bundle(F,G_(F,x,(17 if y is None else y),z),R,1.0,parts)
def tokstring(F,h=-1,n=3,k=1.0):
    S=F.S; w=F.w[h]; q,u,v=face_cam(); w=w+q*2.5
    for i,(t,x) in enumerate((('round',-7.6),('peak',0),('square',7.6))): c=w+u*x*k-UP*(9.6-abs(x)*.45)*k; S.cone(w-UP*1,c,.42,.42,CORD); token(S,c-UP*1.0,t,3.1*k)
rn=RUN(14)
yp0=dict(nopack=1)
asl=dict(yaw=22,nopack=1,eye='shut')
rnA=dict(hL=(.80,.42,.24),eL=(-.4,-1,.5),gL='open',hR=(-.42,-.40,.34),eR=(-1,-.2,.4)); rnB=dict(hR=(.80,.02,.26),eR=(-.4,-1,.5),gR='open',hL=(-.40,-.46,.34),eL=(-1,-.2,.4))
YP['rows']=[('Wait for me!',[P_(p,rnA if i<2 else rnB,lean=18,mouth='shout' if i<2 else 'oh',brow=1,tok=(-5,0,0)) for i,p in enumerate(rn)],'6 6 6 6'),
 ('Counts the tokens',[P_(yaw=68,lean=8,hpitch=-6,mouth='talk',hL=(.52,-.06,.44),eL=(-.4,-1,.6),held=(tokstring,-1),hR=(.60,-.42,.10),eR=(-.4,-.8,.9),gR='point'),P_(yaw=68,lean=6,htilt=10,brow=1,eye='side',mouth='flat',hL=(.46,-.04,.60),eL=(-.4,-1,.6),held=(tokstring,-1),hR=(.36,-.02,.44),eR=(-.2,-.6,1),gR='finger'),P_(yaw=70,lean=-2,hpitch=8,eye='happy',mouth='laugh',hL=(.30,.42,.66),eL=(-.2,-.8,.7),held=(tokstring,-1),hR=(.16,.30,.72),eR=(-.2,-.6,1),fL=(.08,.10,.18),pL=22)],'24 40 40'),
 ('Oh no',[P_(yaw=28,lean=-20,hpitch=-6,eye='wide',brow=2,mouth='oh',bob=1,hR=(.06,.16,.86),hL=(.60,.34,.60),eR=(0,-.4,1),eL=(0,-.4,1),gR='open',gL='open',fR=(-.06,0,.18),fL=(.44,.30,.16),pL=40),P_(yaw=24,lean=-84,bob=-7,hpitch=36,eye='wide',mouth='wobble',brow=1,skL=.16,hR=(.46,.66,.60),hL=(.56,.80,.30),eR=(0,-.4,1),eL=(0,-.4,1),gR='open',gL='open',fR=(.62,1.05,.20),fL=(.86,.80,.20),pR=80,pL=60)],'8 50'),
 ('Just resting my eyes',[P_(asl,bob=-20,lean=-12,hpitch=12,mouth='shout',skL=.2,fR=(.86,.0,.22),fL=(.66,0,.20),kR=(.5,1,.3),kL=(.5,1,.3),hR=(.10,.62,.62),hL=(.10,.66,.62),eR=(-.6,0,1),eL=(-.6,0,1),held=(ground_bundle,-15,0,0,-6)),P_(asl,bob=-20,lean=-8,hpitch=-26,htilt=12,mouth='smile',skL=.2,fR=(.46,.0,.20),fL=(.52,0,.10),kR=(.4,1,.5),kL=(.4,1,.3),hR=(.56,-.42,.0),hL=(.56,-.50,-.10),eR=(-.4,-.2,1),eL=(-.4,-.2,1),held=[(ground_bundle,-15,0,0,-6)]),P_(asl,yaw=20,bare=1,bob=-7,lean=88,hyaw=58,hpitch=30,htilt=-74,mouth='oh',skL=.3,fR=(-.72,.06,.14),fL=(-.60,.02,.16),pR=-50,pL=-40,hR=(.10,-.74,.60),hL=(.94,-.10,.50),eR=(-.6,.2,.6),eL=(-.6,.2,.6),gR='open',gL='open',held=[(ground_bundle,12,-1,0,-90,7.5)])],'20 60 60')]+FEEL()
# ================================================================ THE SAILOR'S LEAVE
def groundbag(F,x=-37,z=-12,tip=7):
    S=F.S; R=rz(tip); c=V(x,1,z); d=R[:,1]; kitbag(S,c,c+d*24,frame(d,V(1,0,0)),8.0); S.ell(c+d*6+R@V(6.6,1,4.6),R,(2.5,2.5,2.5),GLASSB)
def ropework(F,k=0):
    S=F.S; a,b=F.w[1],F.w[-1]; q,u,v=face_cam(); m=(a+b)/2+q*2.0; J=JUTE; f=lambda *p:m+u*p[0]+v*p[1]+q*(p[2] if len(p)>2 else 0)
    if k==0:   # a loop, and the end going round it
        S.chain([a+q,f(-3,-2),f(1.5,-6),f(5,-3.6),f(3.6,1.6),f(-1.5,1.6),f(-3.6,-3.4,1.4),f(-1,-7.2,1.4),b+q],[1.05]*9,J,.2); S.chain([a,a-UP*7+u*-1.5,a-UP*14+u*.5],[1.0,1.0,.8],J,.3); S.chain([b,b-UP*6+u*2,b-UP*11+u*1],[1.0,1.0,.8],J,.3)
    if k==1:   # pulled tight, ends flying
        S.chain([a,m+UP*.4,b],[1.05]*3,J,.1); [S.ell(m+u*x+v*y,frame(u,v),(2.1,1.9,1.9),J) for x,y in((-1.8,.4),(1.8,.4),(0,-1.4),(0,1.8))]; S.chain([a,a+u*-5+v*4,a+u*-9+v*1],[1.0,.95,.7],J,.3); S.chain([b,b+u*5+v*5,b+u*8+v*10],[1.0,.95,.7],J,.3)
def fancyknot(F,h=-1,k=1.0):
    """five loops, a plait round the middle and two tails"""
    S=F.S; q,u,v=face_cam(); c=F.w[h]+UP*9*k+q*2.5
    for i in range(5):
        a=math.radians(90+72*i); d=u*math.cos(a)+v*math.sin(a); e=np.cross(q,d); S.ring(c+d*5.6*k+q*(.5*(i%2)),frame(d,e),2.7*k,1.15*k,JUTE if i%2 else MARI,1.25)
    S.ell(c+q*1.2,frame(u,v),V(3.0,3.0,1.6)*k,SBLUE); S.ell(c+q*2.4,frame(u,v),V(1.3,1.3,1.0)*k,MARI)
    for x in(-1,1): S.chain([c-v*3*k,F.w[h]-UP*3+u*x*2,F.w[h]-UP*11+u*x*4.4],[1.1,1.05,.9],JUTE,.3); S.ell(F.w[h]-UP*12+u*x*4.4,F.Rp,(1.5,1.7,1.5),MARI)
def mooring(F,x=15,z=0,H=38):
    S=F.S; c=G_(F,x,.5,z); drum(S,c,F.Rp,H,5.6,5.0,WOOD,4); drum(S,c+UP*H,F.Rp,2.4,6.4,6.2,PITCH,1); [S.add(5,[*(c+UP*y),*F.Rp[:,0],*F.Rp[:,2],5.8,1.1,1.0],c+UP*y,9,JUTE) for y in(8,10.4,12.8)]
nb=dict(nobag=1); gb=(groundbag,)
SA['talk']=[P_(REST,bg,yaw=66,mouth='talk',hR=(.40,-.34,.62),eR=(-.5,-1,.35),gR='palm'),P_(REST,bg,yaw=66,mouth='smile',htilt=-6,tilt=4,hR=(.26,-.18,.72),eR=(-.5,-1,.35),gR='palm'),P_(REST,bg,yaw=66,mouth='talk',hpitch=-4,hR=(.52,-.50,.44),eR=(-.5,-1,.35))]
SA['rows']=[('The wave was this high',[P_(nb,yaw=50,bob=-13,lean=16,hpitch=8,mouth='smirk',brow=2,fR=(.02,0,.34),fL=(.10,0,.34),hL=(.80,-.60,.16),eL=(-.4,-.4,1),gL='open',hR=(.20,-.62,.20),eR=(-.6,0,1),held=gb),P_(nb,yaw=54,lean=-3,hpitch=6,mouth='talk',brow=2,hL=(.74,.06,.28),eL=(-.3,-1,.6),gL='palm',hR=HIPS['hR'],eR=HIPS['eR'],fR=(-.04,0,.26),fL=(.10,0,.26),held=gb),P_(nb,yaw=62,bob=4.5,lean=-7,hpitch=16,eye='wide',brow=2,mouth='shout',hL=(.20,.93,.30),hR=(.14,.86,.50),eL=(-.2,0,1),eR=(-.2,0,1),gL='open',gR='open',fR=(-.02,.09,.20),fL=(.04,.09,.20),pR=-42,pL=-42,held=gb)],'24 24 50'),
 ('A jig on the spot',[P_(nb,yaw=46,hR=HIPS['hR'],hL=HIPS['hL'],eR=HIPS['eR'],eL=HIPS['eL'],bob=2,lean=-6,hpitch=4,mouth='grin',fR=(.30,.50,.20),kR=(1,.8,.5),pR=-30,fL=(-.02,.06,.12),pL=-34,tok=(-3,6,0),held=gb),
   P_(nb,yaw=74,bob=13,tilt=-13,mouth='laugh',eye='happy',hL=(.06,.84,.52),eL=(-.2,0,1),gL='open',hR=(-.02,-.60,.26),eR=(-.4,0,1),fR=(.0,.46,.62),fL=(.0,.40,-.22),kR=(.7,0,1),kL=(.7,0,1),pR=-30,pL=-30,tok=(0,12,0),held=gb),
   P_(nb,CROSSED,yaw=54,bob=-8,lean=-13,hpitch=10,mouth='smirk',eye='shut',fL=(.66,.06,.14),pL=42,fR=(-.12,0,.26),tok=(-6,0,0),held=gb),
   P_(nb,yaw=112,bob=1,lean=10,tilt=8,mouth='laugh',eye='happy',hR=(.10,.26,.90),hL=(.10,.40,.86),eR=(-.2,.1,1),eL=(-.2,.1,1),gR='open',gL='open',fR=(.02,.0,.10),fL=(-.46,.46,.30),kL=(.6,-.3,.6),pL=-70,tok=(9,4,0),held=gb)],'8 8 8 8'),
 ('Ties a fancy one',[P_(nb,yaw=66,lean=6,hpitch=-14,mouth='oh',brow=1,hR=(.54,-.42,.12),hL=(.54,-.42,.12),eR=(-.4,-.5,1),eL=(-.4,-.5,1),held=[(ropework,0),gb]),P_(nb,yaw=66,lean=-3,hpitch=-4,eye='wince',mouth='grin',hR=(.36,-.26,.56),hL=(.36,-.26,.56),eR=(-.4,-.3,1),eL=(-.4,-.3,1),held=[(ropework,1),gb]),P_(nb,yaw=64,lean=-4,eye='happy',mouth='grin',hL=(.50,.02,.62),eL=(-.3,-1,.6),held=[(fancyknot,-1),gb],hR=HIPS['hR'],eR=HIPS['eR'])],'24 12 60'),
 ('Did the ground just move?',[P_(nb,yaw=60,bob=-5,tilt=13,htilt=-12,hpitch=-8,eye='wide',brow=2,mouth='wobble',hR=(.14,.02,.92),hL=(.24,-.20,.86),eR=(-.2,-.2,1),eL=(-.2,-.2,1),gR='open',gL='open',fR=(.0,0,.50),fL=(.06,.0,.40),held=gb),P_(nb,yaw=26,bob=-9,lean=16,hpitch=6,htilt=-8,eye='shut',mouth='wobble',brow=1,hR=(.86,-.16,-.16),hL=(.84,.06,-.20),eR=(-.1,-.3,1),eL=(-.1,-.3,1),fR=(-.16,0,.36),fL=(.02,0,.44),held=[(mooring,17),gb])],'40 50')]+[('Laugh',[P_(p,bg) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],bg)],'40'),('Sad',[P_(sad()[0],bg)],'60')]

# ================================================================ THE OLD SALT'S OPINIONS
def bollard(F,x=-1,H=12): S=F.S; c=G_(F,x,.5,0); drum(S,c,F.Rp,H-3,7.0,5.8,IRON,2); drum(S,c+UP*(H-3),F.Rp,3.4,9.4,9.0,IRON,1); [S.add(5,[*(c+UP*y),*F.Rp[:,0],*F.Rp[:,2],7.4,1.1,1.0],c+UP*y,10,JUTE) for y in(2.2,4.4)]
HULL=M('8a4f2c'); TOYS=Mat('9a8c78 cbbda2 eadfc4 faf3dd',bias=.05)
def tinyship(F,h=-1,at=None,rise=0,k=1.0,wake=0,sail=1):
    S=F.S; q,u,v=face_cam(); c=(F.w[h]+UP*4.2 if at is None else at)+q*1.6; a=math.radians(rise); X=u*math.cos(a)+v*math.sin(a); Y=np.cross(q,X); R=frame(X,Y); S.plate(c,R,[(-6.4*k,1.6*k),(-5.0*k,-2.0*k),(3.6*k,-2.0*k),(7.4*k,2.2*k)],1.6,.5,HULL)
    S.cone(c+Y*1*k,c+Y*12.4*k,.6,.5,WOODL)
    if sail: S.plate(c+Y*2.6*k+q*.6,R,[(.9*k,0),(6.0*k,.4*k),(1.0*k,8.6*k)],.4,.2,TOYS); S.plate(c+Y*2.6*k+q*.6,R,[(-.9*k,0),(-4.6*k,.2*k),(-.9*k,6.6*k)],.4,.2,TOYS)
    if wake: [S.cone(c-X*(9+3.6*i)*k+Y*(1.5*math.sin(i*2.2)-1)*k,c-X*(11+3.6*i)*k+Y*(1.5*math.sin(i*2.2+.8)-1)*k,.7,.7,FOAM) for i in range(2)]
def whittler(F,h=1,d=(.7,.5,-.5),chips=0):
    S=F.S; w=F.w[h]; D=nrm(fr(F,*d)); S.cone(w-D*2,w+D*3.0,1.2,1.1,WOOD); S.cone(w+D*3.4,w+D*8.4,1.15,.5,STEEL)
    for i in range(chips): S.ell(G_(F,29+4.5*(i%3),1.2,-10+5*i),frame(nrm(V(math.cos(i*2),.2,math.sin(i*2))),UP),(2.0,.8,1.2),TOYS)
nsp=dict(nospy=1); st=lambda **k:P_(dict(yaw=50,bob=-10,skL=.40,open=26,fR=(.60,0,.30),fL=(.60,0,.26),kR=(.6,1,.4),kL=(.6,1,.4)),k)
OS['rows']=[('Reads the weather',[P_(nsp,yaw=22,lean=-5,hpitch=6,eye='shut',mouth='flat',hR=(.80,.34,-.24),eR=(-.3,-.8,.9),hL=(.92,.40,-.12),eL=(-.3,-.8,.9),fR=(-.12,0,.30),fL=(.20,0,.26),held=(glassup,1.15,.10,-1.2)),
   P_(yaw=30,lean=9,hpitch=2,eye='side',brow=3,mouth='flat',nospy=1,hL=(.44,.44,.0),eL=(-.1,-.2,1),gL='open',hR=(.22,-.70,.30),eR=(-.8,0,.8),fR=(-.16,0,.30),fL=(.26,.04,.24),pL=14,held=(lambda F:spy(F.S,F.w[1]-UP*0+fr(F,-5,2,0),nrm(fr(F,.9,-.35,.2)),.5,.95),)),
   P_(yaw=66,lean=-3,mouth='talk',brow=2,hL=(.42,.50,.52),eL=(-.3,-1,.6),gL='point',hR=HIPS['hR'],eR=HIPS['eR'])],'50 40 40'),
 ('Now you listen',[P_(yaw=60,lean=9,hpitch=2,eye='glare',brow=3,mouth='shout',hL=(.54,.16,.36),eL=(-.4,-1,.6),gL='finger',hR=HIPS['hR'],eR=HIPS['eR'],fL=(.12,0,.30)),P_(yaw=48,lean=20,hpitch=12,htilt=-8,eye='side',brow=3,mouth='talk',hL=(.90,-.08,.20),eL=(-.4,-1,.6),gL='point',hR=(-.22,-.60,.20),eR=(-.8,0,.8),fL=(.26,0,.26),fR=(-.10,.0,.28)),P_(CROSSED,yaw=70,lean=-6,hpitch=8,eye='shut',brow=2,mouth='smirk',fR=(.02,0,.36),fL=(.02,0,.34))],'24 40 50'),
 ('Whittles a tiny ship',[st(lean=6,hpitch=-12,eye='open',brow=3,mouth='flat',hR=(.66,-.22,.22),eR=(-.4,-.7,.9),hL=(.80,-.36,.22),eL=(-.4,-.6,.9),held=[(bollard,),(tinyship,-1,None,16,1.0,0,0),(whittler,1,(.8,-.05,-.6),4)]),st(lean=10,hpitch=-2,eye='shut',mouth='oh',hR=(.34,-.66,.10),eR=(-.6,0,1),hL=(.80,-.10,.20),eL=(-.4,-.8,.8),held=[(bollard,),(tinyship,-1,None,0,.9),(whittler,1,(.7,-.2,.3),6)]),st(lean=-8,hpitch=10,eye='happy',mouth='laugh',hR=(-.10,-.66,.30),eR=(-.8,0,1),hL=(.84,.42,.30),eL=(-.3,-1,.6),fL=(.80,.16,.24),pL=30,held=[(bollard,),(tinyship,-1,None,20,1.1)])],'20 20 60'),
 ('Sings the long one',[P_(yaw=60,lean=-7,hpitch=12,eye='shut',mouth='flat',brow=2,bob=.8,hR=(.40,-.28,-.34),eR=(-.1,-.6,1),gR='open',hL=(.10,-.74,.36)),P_(yaw=56,lean=-9,hpitch=20,eye='shut',mouth='shout',brow=2,hR=(.40,-.28,-.34),eR=(-.1,-.6,1),gR='open',hL=(.70,.40,.62),eL=(-.4,-1,.4),gL='palm',fL=(.16,0,.30)),P_(yaw=64,lean=8,hpitch=-6,htilt=8,eye='shut',mouth='oh',brow=1,hR=(.36,-.44,-.30),eR=(-.1,-.4,1),hL=(.62,-.24,.74),eL=(-.4,-1,.4),gL='palm',fR=(.02,0,.36))],'14 30 30')]+FEEL()
# ================================================================ THE EXPLORER'S ERRORS
SPARKS=M('8fb3c4',gloss=.6)
def rock(F,h=-1,k=1.0,at=None): S=F.S; c=(F.w[h]+UP*3.4 if at is None else at); g=S.grp(); S.box(c,F.Rp@rz(20)@rx(15),V(3.6,3.0,3.4)*k,1.4,STONED,1,g); S.box(c+fr(F,1.6,1.4,.6)*k,F.Rp@rz(-14),V(2.2,2.0,2.6)*k,1.0,STONED,1,g); q,u,v=face_cam(); [S.box(c+q*3.6*k+u*x*k+v*y*k,frame(u*.8+v*.6,q),(.95,.5,.95),.2,SPARKS) for x,y in((-1.6,.6),(1.4,-1.2),(.8,2.2))]
def lens(F,h=1,big=0,eyec=None):
    """a brass reading lens; big draws her eye, enormous, inside it"""
    S=F.S; w=F.w[h]; q,u,v=face_cam(); r=5.0 if big else 3.8; c=F.P(9.5,.4,2.6)+q*3 if big else w+nrm(UP*.9+u*.45)*8.2+q*1.5; D=nrm(c-w); S.cone(w-D*1.5,c-D*r,.95,.85,WOOD); S.ell(c,frame(u,v),(r,r,.5),(WHITE if big else GLASSB)); S.ring(c+q*.3,frame(u,v),r,.85,BRASS)
    if big: S.ell(c+q*.7-u*.3,frame(u,v),(2.4,2.6,.5),M('6a4630')); S.ell(c+q*1.2-u*.3,frame(u,v),(1.25,1.45,.4),INKD); S.ell(c+q*1.6+u*.6+v*1.0,frame(u,v),(.6,.6,.3),WHITE); S.chain([c+q*1.2-u*r*.75+v*2.0,c+q*1.2+v*3.5,c+q*1.2+u*r*.75+v*2.0],[.6]*3,INKD,.2)
def notebook(F,h=-1): book(F,F.w[h]+fr(F,1.5,2.2,0),F.Rp@rz(34),4.4,6.6,TEALW,True); q=F.w[h]+fr(F,1.5,2.2,0)+(F.Rp@rz(34))@V(0,1.6,0); [S_.cone(q+(F.Rp@rz(34))@V(x,0,-4.6),q+(F.Rp@rz(34))@V(x,0,-1.6+.5*(i%2)),.35,.35,LEAD) for S_ in(F.S,) for i,x in enumerate((-2.2,-.6,1.0,2.4))]
def pencil(F,h=1,d=(.5,-.7,-.4)): w=F.w[h]; D=nrm(fr(F,*d)); F.S.cone(w-D*6.0,w+D*4.6,.85,.85,M('3f74b0')); F.S.cone(w+D*4.8,w+D*6.4,.7,.25,INKD); F.S.cone(w-D*7.2,w-D*6.0,.95,.95,RED)
def chart(F,turn=0,big=1.0):
    """a map with one mountain, one river and one red cross-roads spot, so anyone can see when it is upside down"""
    S=F.S; q,u,v=face_cam(); o=nrm(fr(F,1,0,0)); q=nrm(q*.75+o*.5); u=nrm(np.cross(UP,q)); v=np.cross(q,u); c=(F.w[1]+F.w[-1])/2+q*1.8+UP*2.6; a=math.radians(turn); U=u*math.cos(a)+v*math.sin(a); W_=-u*math.sin(a)+v*math.cos(a); R=frame(U,W_); X,Y=12.0*big,8.6*big; S.box(c,R,(X,Y,.4),.3,PAPR); f=c+q*.6
    S.plate(f+U*-4.6+W_*-1.6,R,[(-5.0,-3.6),(5.0,-3.6),(0,6.0)],.35,.1,M('5f7a52')); S.plate(f+U*-4.6+W_*-1.6+q*.3,R,[(-1.7,2.6),(1.7,2.6),(0,6.0)],.35,.1,WHITE); S.chain([f+U*3.0+W_*7.4,f+U*4.4+W_*2.4,f+U*2.6+W_*-2.0,f+U*5.0+W_*-7.4],[.95]*4,M('4f86a8'),.3); S.ell(f+U*8.4+W_*3.4,frame(U,W_),(1.5,1.5,.5),RED)
def signpost(F,x=36,z=-10,to=1):
    S=F.S; f=V(x,1,z); S.cone(f,f+UP*62,1.7,1.5,WOOD); q,u,v=face_cam(); S.plate(f+UP*53+q*2.2,frame(u*to,v),[(-11,-3.6),(8,-3.6),(12.5,0),(8,3.6),(-11,3.6)],.8,.3,WOODL); [S.cone(f+UP*(54.4-2.6*i)+q*3.4-u*7,f+UP*(54.4-2.6*i)+q*3.4+u*(5-3*i),.5,.5,LEAD) for i in(0,1)]; S.ell(f+UP*1,np.eye(3),(6,2.0,5),MOSSG)
wr=dict(yaw=62,hL=(.56,-.38,.18),eL=(-.4,-.6,.9),gL='palm')
EX['rows']=[('A most unusual stone',[P_(yaw=34,bob=-19,lean=26,hpitch=6,eye='wide',brow=2,mouth='oh',norope=1,skL=.24,open=30,fR=(-.30,.02,.14),pR=-40,kR=(1,-.6,.2),fL=(.30,0,.18),kL=(1,.5,.2),hR=(.74,-.58,.04),eR=(-.4,-.2,1),hL=(.30,-.56,.10),eL=(-.5,0,1),held=(lambda F:rock(F,1,1.1),)),P_(yaw=62,lean=7,hpitch=-2,mouth='oh',brow=2,wR=(13.5,20.5,8.5),eR=(-.4,-.7,.9),hL=(.62,-.12,.40),eL=(-.4,-.9,.8),gL='palm',held=[(rock,-1),(lens,1,1)]),P_(yaw=58,lean=-3,hpitch=8,eye='wince',mouth='laugh',hL=(.52,.02,.16),eL=(-.3,-1,.8),held=[(rock,-1,.9)],hR=(.20,-.62,.34),eR=(-.7,0,.9))],'24 50 30'),
 ('Writes it all down',[P_(wr,lean=6,hpitch=-12,mouth='flat',hR=(.66,-.20,-.34),eR=(-.4,-.6,1),held=[(notebook,-1),(pencil,1,(.25,-1,-.35))]),P_(wr,yaw=66,lean=-2,hpitch=12,htilt=8,eye='side',brow=2,mouth='smirk',hR=(.40,-.04,.36),eR=(-.3,-.8,1),held=[(notebook,-1),(pencil,1,(-.1,1,.35))])],'30 40'),
 ('The map is the right way up',[P_(yaw=62,lean=5,hpitch=-6,brow=-1,eye='open',mouth='frown',hR=(.60,-.34,.38),hL=(.60,-.34,.38),eR=(-.5,-.6,.8),eL=(-.5,-.6,.8),held=(chart,180)),P_(yaw=62,lean=-2,htilt=-14,brow=3,eye='side',mouth='oh',hR=(.56,-.52,.26),hL=(.62,-.14,.34),eR=(-.5,-.4,.8),eL=(-.5,-.8,.8),held=(chart,96)),P_(yaw=62,lean=-6,hpitch=8,brow=2,eye='happy',mouth='laugh',hR=(.60,-.30,.38),hL=(.60,-.30,.38),eR=(-.5,-.6,.8),eL=(-.5,-.6,.8),held=(chart,0))],'50 16 40'),
 ('This way!',[P_(yaw=48,lean=-3,hpitch=10,htilt=6,brow=2,mouth='flat',hL=(.38,-.02,.10),eL=(-.1,-1,.6),hR=HIPS['hR'],eR=HIPS['eR'],held=(signpost,42,-14)),P_(yaw=150,lean=-7,hpitch=8,brow=2,mouth='laugh',eye='happy',hR=(.92,.18,.10),eR=(-.3,-1,.5),gR='point',hL=HIPS['hL'],eL=HIPS['eL'],fR=(.24,0,.16),fL=(-.14,0,.16),held=(signpost,42,-14))],'40 60'),
 ('Off, with total confidence',[P_(p,lean=-7,hpitch=9,eye='happy' if i%2 else 'shut',mouth='grin',brow=2,hL=(.94,.16,.10),eL=(-.3,-1,.5),gL='point',hR=(-.14,-.62,.30),eR=(-.8,0,1)) for i,p in enumerate(walk(14,dict(gait=dict(step=.40,up=.24,bob=1.8,arm=.3))))],'8 8 8 8')]+FEEL()

PI['rough']='The little tokens on her hat are only a few pixels each, so some shapes run together.'
YP['rough']='From the side the big pack hides the arms, and the pack does not bounce when running.'
SA['rough']='The wide trousers turn a little stiff at the knee in side view.'
OS['rough']='The spyglass gets lost against the yellow coat at small size.'
EX['rough']='The grey streaks read as patches from the front.'

for k,b in (('pilgrim',dict(mouth='smile')),('young_pilgrim',dict(brow=2)),('sailor_ashore',dict(mouth='smile')),('old_salt',dict(mouth='smirk',brow=3)),('explorer',dict(mouth='smile',brow=2))): CAST[k]['base']=b      # their everyday faces
