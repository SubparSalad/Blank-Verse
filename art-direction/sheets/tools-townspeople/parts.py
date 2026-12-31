"""Hair, hats, beards, clothes and props. Every part is a function of the figure, so any person can wear any of them."""
from folk import *
# ---------------------------------------------------------------- cloth
def tube(F,o,R,rx_,rz_,L,flare,m,a0=0,a1=360,rows=5,cols=26,fold=7,depth=.09,lift=0,wind=None,rag=0,cover=True,top=0,k=.45,sway=1.0,pull=0,nk=1.15):
    """cloth hung from an oval: a skirt (full circle), an apron (front part) or a coat (open front). Angles in degrees from the front."""
    S,p=F.S,F.p; full=abs(a1-a0)>=359; an=np.radians(np.linspace(a0,a1,cols)); G=np.zeros((rows,cols,3)); w=A(*(wind if wind is not None else p.wind)); r=np.random.default_rng(7); rg=r.uniform(-1,1,cols)*rag
    if full: rg[-1]=rg[0]
    for j,a in enumerate(an):
        out=nrm(R@V(math.cos(a),0,math.sin(a))); out[1]=0; out=nrm(out); root=o+R@V(rx_*math.cos(a),0,rz_*math.sin(a)); r0=np.linalg.norm((root-o)*[1,0,1])
        need=0; rk=(7.0 if O(F.ch.get('legs',{})).kind in(None,'trousers') else 5.4)*F.b.limb
        if cover:
            for q in(1,-1):
                for pt,rad,t in((F.kn[q],rk,.5),(F.an[q]+(F.kn[q]-F.an[q])*.3,rk-.4,1.0)):
                    d=np.dot((pt-o)*[1,0,1],out)+rad; need=max(need,(d-r0)*min(1.0,L/F.b.hip*nk) if t==1.0 else (d-r0)*.95)
        for i in range(rows):
            t=i/(rows-1); f=1+depth*(math.sin(fold*a+.6)+.35*math.sin(fold*2.3*a+1.7))*t**.7
            e=flare*t**.9; e=max(e+(r0+e)*(f-1),need*min(1,t*1.9)); ww=w*sway*t**1.5; dn=float(np.dot(ww,out)); ww=ww-out*dn*(.9 if dn<0 and need>flare*.6 else 0); G[i,j]=root+out*(e+lift)+V(0,top-L*t*(1+(rg[j] if i==rows-1 else 0))*(1-.10*min(1.5,np.linalg.norm(w)/12)*t),0)+ww
    S.cloth(G,.55,m,k); return G
def skirt(m,L=.80,flare=7,fold=8,depth=.16,rag=0,over=None):
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*.75,0); tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.86,max(b.pz,b.be[2])*.92,(b.hip+F.yw*.75)*L,flare*F.p.flare,m,-180,180,cols=33,fold=fold,depth=depth,rag=rag)
    return go
def apron(m,L=.62,w=62,flare=7,fold=3,off=1.0,rag=0,tie=None,depth=.05):
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*.85,0); tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.98+off,max(b.pz,b.be[2])*.98+off,(b.hip+F.yw*.85)*L,flare*F.p.flare+.4,m,-w,w,rows=5,cols=12,fold=fold,depth=depth,rag=rag,nk=2.0,lift=.8)
        belt(m if tie is None else tie,y=F.yw*.85,r=.85,knot=True)(F)
    return go
def coat(m,L=.62,open_=24,flare=5,fold=5,rag=0,top=None,depth=.07):
    def go(F):
        b=F.b; y=F.yw*.9 if top is None else top; o=F.W(b.be[0]*.05,y,0); op=F.p.get('open',open_); L_=(b.hip+y)*L
        if F.p.get('sit'): L_=min(L_,o[1]-3)
        tube(F,o,F.Rp@rz(-F.p.lean*.5-F.b.hunch*.15),b.be[0]*1.02+.5,max(b.pz,b.be[2])*1.0+.7,L_,flare*F.p.flare,m,op,360-op,cols=26,fold=fold,depth=depth,rag=rag)
    return go
def belt(m=LEA,y=3.2,r=1.15,buckle=None,knot=False,grow=.7):
    def go(F):
        b=F.b; o=F.W(b.be[0]*.08,y,0); R=F.Rl if y>4 else F.Rp; X=b.be[0]*max(.94,math.sqrt(max(.2,1-((y-b.tl*.36)/b.be[1])**2))) if y>2 else b.be[0]; Z=max(b.pz if y<5 else 0,b.be[2]*math.sqrt(max(.2,1-((y-b.tl*.36)/b.be[1])**2)))+grow; X+=grow
        F.S.add(5,[*o,*R[:,0],*R[:,2],Z,r,X/Z],o,Z*1.3+2,m)
        if buckle is not None: F.S.box(o+R@V(X+.6,0,0),R,(.8,1.6,1.8),.4,buckle)
        if knot: 
            q=o+R@V(-X-.6,0,0); F.S.ell(q,R,(1.3,1.5,1.7),m)
            for k in(1,-1): F.S.chain([q,q+R@V(-1.4,1.2,3.2*k),q+R@V(-1.6,-1.8,3.0*k)],[.7,1.0,.6],m,.3); F.S.chain([q,q+R@V(-1.8,-4,1.0*k),q+R@V(-1.6,-8,1.8*k)],[.7,.8,.9],m,.3)
    return go
def shawl(m,drop=1.0,knot=None,fringe=None):
    def go(F):
        b,S=F.b,F.S; g=S.grp(); S.ell(F.C(-.4,b.tl*.93,0),F.Rc,(b.ch[0]*1.18,5.6*drop+1.2,b.sw+3.3*b.limb),m,2.5,g,'shawl'); S.ell(F.C(-.2,b.tl*1.05,0),F.Rc,(b.ch[0]*.92,3.6,b.sw*.8),m,2.5,g,'shawl')
        q=F.C(b.ch[0]*1.12,b.tl*.74,0); S.ell(q,F.Rc,(1.4,1.6,1.7),knot or m)
        for k in(1,-1): S.chain([q,q+F.Rc@V(.6,-3.6,1.8*k),q+F.Rc@V(.4,-7.4,2.4*k)],[1.0,1.5,1.2],knot or m,.4)
        S.tri(F.C(-b.ch[0]*1.12,b.tl*.9,5),F.C(-b.ch[0]*1.12,b.tl*.9,-5),F.C(-b.ch[0]*1.25,b.tl*.9-12*drop,0),.8,m,.5)
    return go
def scarf(m,tail=1,long=9,side=1):
    def go(F):
        b,S=F.b,F.S; o=F.nb+F.Rc@V(.4,.8,0); g=S.grp(); S.add(5,[*o,*F.Rc[:,0],*F.Rc[:,2],4.2*b.hs*.9,1.7,1.0],o,8,m); S.add(5,[*(o+F.Rc@V(.5,-1.4,0)),*F.Rc[:,0],*F.Rc[:,2],4.9*b.hs*.9,1.5,1.0],o,8,m)
        if tail:
            q=o+F.Rc@V(4.6,-1.8,1.8*side); w=A(*F.p.wind)*.3
            S.chain([q,q+V(0,-long*.5,0)+F.Rp@V(1.2,0,.6*side)+w*.4,q+V(0,-long,0)+F.Rp@V(1.0,0,.9*side)+w],[1.5,1.8,1.9],m,.4)
    return go
def collar(m,open_=True):
    def go(F):
        b=F.b; 
        for k in(1,-1): F.S.chain([F.C(-3.0,b.tl+2.6,1.8*k),F.C(1.0,b.tl+2.4,3.6*k),F.C(4.4,b.tl-.2,1.5*k)],[1.2,1.3,1.0],m,.5)
    return go
def lapels(m,y0=.15,w=2.6):
    """a coat's open edge: two raised strips down the front"""
    def go(F):
        b=F.b; t=b.tl; cx,bx=b.ch[0],b.be[0]
        for k in(1,-1): F.S.chain([F.C(-3.6,t+2.4,2.0*k),F.C(.4,t+2.2,4.4*k),F.C(cx*.86,t*.88,(w+1.0)*k),F.C(cx*1.02,t*.66,w*k),F.C(bx*1.12,t*.36,w*k),F.C(bx*1.08,t*y0,(w+.6)*k)],[1.5,1.6,1.4,1.1,1.0,1.0],m,.6)
    return go
def pouch(m=LEA,side=1,y=1.5,x=.3,k=1.0):
    def go(F):
        b=F.b; q=F.W(b.be[0]*x,y,(max(b.pz,b.be[2])+1.2)*side); S=F.S; S.box(q,F.Rp@ry(-12*side),V(2.6,2.7,1.5)*k,.7,m); S.box(q+V(0,1.7*k,0)+F.Rp@V(0,0,.5*side),F.Rp@ry(-12*side),V(2.9,1.1,1.7)*k,.5,m); S.ell(q+F.Rp@V(0,.4,2.0*side*k),F.Rp,(.8,.8,.7),BRASS)
    return go
def buttons(m=BRASS,n=4,z=0,y0=.25,y1=.85):
    def go(F):
        b=F.b
        for i in range(n):
            t=y0+(y1-y0)*i/(n-1); y=t*b.tl; a=b.ch[0]*math.sqrt(max(0,1-((y-b.tl*.8)/b.ch[1])**2)); c=b.be[0]*.10+b.be[0]*math.sqrt(max(0,1-((y-b.tl*.36)/b.be[1])**2)); X=max(a,c)+.35; zz=z if isinstance(z,(list,tuple)) else [z]
            for q in zz: F.S.ell(F.C(X*math.sqrt(max(.2,1-(q/b.be[2])**2)),y,q),F.Rc,(.7,.8,.8),m)
    return go
# ---------------------------------------------------------------- hair
def cap(F,k=1.0,dx=0,dy=0,m=None): F.S.ell(F.P(-1.7+dx,1.9+dy,0),F.Rh,V(7.3,7.2,7.2)*F.b.hs*k,m or F.hairm,1.2)
def lock(F,q,d,L,w,droop=.15,m=None,n=3,curl=0):
    h=F.b.hs; q=A(*q); d=nrm(A(*d)); a=F.P(*q); D=F.Rh@d; sw=A(*F.p.wind)*.012; pts=[a]; c=a
    for i in range(n-1): D=nrm(D+V(0,-droop,0)*(i+.5)+sw*(i+1)+F.Rh@V(curl*(i),0,0)*.2); c=c+D*L*h/(n-1); pts.append(c)
    F.S.chain(pts,[w*h*(1-.82*(i/(n-1))**1.5) for i in range(n)],m or F.hairm,.35)
def bangs(F,kind='part',L=1.0,m=None):
    # side pieces hang in front of the ear, and the temple locks stop above the brow, so a face in profile stays clear
    T=dict(part=[((5.6,5.0,1.2),(.45,-.75,.65),4.2,1.6),((5.8,5.0,-.6),(.45,-.7,-.7),4.6,1.7),((4.4,5.0,3.2),(.0,-.8,.75),3.6,1.7),((4.4,5.0,-3.2),(.0,-.8,-.75),3.8,1.8),((1.0,4.0,5.8),(-.12,-1,.16),7.6,1.8),((1.0,4.0,-5.8),(-.12,-1,-.16),7.8,1.8)],
      fringe=[((5.9,5.2,z),(.42,-.9,z*.05),4.2,1.5) for z in(0,1.8,-1.8)]+[((5.0,5.2,3.4*k),(.1,-.9,.4*k),3.2,1.6) for k in(1,-1)]+[((1.2,4.0,5.8*k),(-.12,-1,.15*k),7.6,1.8) for k in(1,-1)],
      back=[((4.6,5.6,z),(-.2,.75,z*.08),3.6,2.0) for z in(0,2.2,-2.2,4.0,-4.0)],
      mess=[((5.8,5.2,.8),(.5,-.6,.5),3.6,1.5),((5.8,5.2,-1.4),(.5,-.7,-.4),4.0,1.6),((4.6,5.2,3.4),(.1,-.7,.7),3.4,1.6),((4.6,5.2,-3.6),(.1,-.7,-.7),3.6,1.6),((4.4,6.2,.4),(.5,.7,.2),3.6,1.6),((1.0,4.0,5.8),(-.15,-1,.3),6.2,1.7),((1.0,4.0,-5.8),(-.15,-1,-.3),6.2,1.7)],
      wisps=[((5.4,5.0,2.2),(.3,-.7,.6),3.4,1.1),((1.2,3.8,5.9),(-.05,-1,.15),7.0,1.2),((1.2,3.8,-5.9),(-.05,-1,-.15),7.0,1.2)],none=[])[kind]
    for q,d,l,w in T: lock(F,q,d,l*L,w,.12,m)
def around(F,rows,dirf,seed=3,m=None,droop=.2,az=(-140,140),wm=1.0):
    """locks set in rings over the skull. rows: (height angle, how many, length, width); az measured from the back"""
    r=np.random.default_rng(seed)
    for el,n,L,w in rows:
        a0,a1=(max(az[0],-114),min(az[1],114)) if el<38 else az      # low rows stop at the ear, so the cheek and eye stay clear
        for i in range(n):
            z=math.radians(a0+(a1-a0)*(i+.5)/n+r.uniform(-6,6)); e=math.radians(el+r.uniform(-5,5)); q=V(-math.cos(e)*math.cos(z),math.sin(e),math.cos(e)*math.sin(z)); lock(F,q*V(6.7,6.7,6.4)*.95+V(-.8,.6,0),dirf(q,r),L*r.uniform(.85,1.15),w*wm,droop,m)
def h_short(b='part',L=4.2,seed=3):
    def go(F): cap(F); around(F,[(60,5,L,2.6),(30,7,L,2.6),(5,7,L,2.5),(-18,6,L*.8,2.2)],lambda q,r:q*.35+V(-.35,-.75,0)+V(*r.uniform(-.15,.15,3)),seed); bangs(F,b)
    return go
def h_wild(L=6.5,seed=5,b='mess'):
    def go(F): cap(F); around(F,[(78,3,L*.8,3),(52,6,L,3),(26,7,L,3),(0,7,L,2.9),(-20,5,L*.8,2.5)],lambda q,r:q*.9+V(-.4,.25,0)+V(*r.uniform(-.25,.25,3)),seed); bangs(F,b)
    return go
def h_bob(L=9,b='part',seed=3,flip=.25):
    def go(F): cap(F,1.02); around(F,[(35,8,L,2.8),(8,9,L,2.8),(-12,8,L*.75,2.6)],lambda q,r:q*V(.3,0,.3)+V(0,-1,0)+q*V(flip,0,flip),seed,droop=.0,az=(-118,118)); bangs(F,b,1.15)
    return go
def h_long(L=17,b='part',seed=3):
    def go(F): cap(F,1.03); around(F,[(30,7,L,3.0),(4,8,L,3.0),(-14,7,L*.9,2.8)],lambda q,r:q*V(.32,0,.32)+V(0,-1,0),seed,droop=.0,az=(-108,108)); bangs(F,b,1.3)
    return go
def swept(F,at,L=5.4,w=2.2,seed=3):
    """hair combed back over the skull toward a tie point"""
    A_=V(*at,0)
    def d(q,r): t=A_-q*V(6.7,6.7,6.4); t=t-q*np.dot(t,q)*.92; return t/(np.linalg.norm(t)+1e-6)+q*.05
    around(F,[(66,3,L,w),(42,7,L,w),(15,8,L,w),(-12,8,L*.9,w*.92)],d,seed,droop=0,az=(-128,128))
def h_bun(b='part',size=3.9,at=(-9.6,4.2),tie=None,wisps=True,seed=3):
    def go(F):
        cap(F,1.01); swept(F,at,seed=seed); bangs(F,b); c=F.P(at[0],at[1],0); h=F.b.hs; g=F.S.grp()
        F.S.ell(c,F.Rh,V(size*.9,size,size)*h,F.hairm,.5,g)
        for i in range(3): a=math.radians(i*120+20); F.S.ell(c+F.Rh@V(-size*.35,math.sin(a)*size*.42,math.cos(a)*size*.42)*h,F.Rh,V(size*.62,size*.62,size*.62)*h,F.hairm,.35)
        if tie: q=F.P(at[0]+size*.62,at[1]-size*.05,0); F.S.ring(q,frame(F.Rh@V(0,0,1),F.Rh@V(.25,1,0)),size*.72*h,.85*h,tie)
        if wisps: lock(F,(-5,-4.2,3),(-.3,-1,.2),4,1.0); lock(F,(-5,-4.2,-3),(-.3,-1,-.2),4.4,1.0)
    return go
def braid(F,q,d,n=6,r=2.0,tie=None,droop=.35,step=2.5):
    h=F.b.hs; c=F.P(*q); D=F.Rh@nrm(A(*d)); sw=A(*F.p.wind)*.03; sd=nrm(np.cross(D,F.Rh@V(1,0,.3)))
    for i in range(n): R=frame(D,sd); F.S.ell(c+sd*(.75 if i%2 else -.75)*h,R,V(step*.86,r*(1-.35*i/n),r*(1-.35*i/n))*h,F.hairm); c=c+D*step*h; D=nrm(D+V(0,-droop,0)+sw)
    if tie: F.S.ell(c-D*step*.35*h,frame(D,sd),V(1.0,1.5,1.5)*h,tie)
    F.S.cone(c,c+D*3.0*h,1.4*h,.4*h,F.hairm)
def h_braids(b='fringe',n=5,tie=None,out=.7,back=-.5,y=-2.4):
    def go(F):
        cap(F,1.01); around(F,[(45,7,6,2.4),(15,8,6,2.4),(-10,7,5,2.2)],lambda q,r:V(0,-1,0)+q*V(.4,0,.4),3,droop=0); bangs(F,b)
        for k in(1,-1): braid(F,(-1.8,y,6.2*k),(back,-.35,out*k),n,1.9,tie)
    return go
def h_braid(b='part',n=8,tie=None,shoulder=0):
    def go(F):
        cap(F,1.01); around(F,[(45,7,6,2.4),(15,8,6,2.4),(-10,7,5,2.2)],lambda q,r:V(-.3,-.9,0)+q*V(.2,0,-.2),3,droop=0); bangs(F,b,1.1)
        if shoulder: braid(F,(-3.5,-4.0,4.6*shoulder),(.35,-.7,.55*shoulder),n,2.2,tie,.25)
        else: braid(F,(-7.0,-2.6,0),(-.55,-.7,0),n,2.3,tie,.3)
    return go
def h_tail(b='mess',L=12,at=(-8.6,4.4),tie=None):
    def go(F):
        cap(F,1.01); swept(F,at); bangs(F,b)
        for z in(-1.5,0,1.5): lock(F,(at[0],at[1]-abs(z)*.4,z),(-.75,-.25,z*.12),L*(1-.10*abs(z)),2.5,.95,n=5)
        if tie: F.S.ell(F.P(at[0]-.2,at[1],0),F.Rh,V(1.3,2.3,2.3)*F.b.hs,tie)
    return go
def h_fringe(seed=3,L=4.2,top=None):
    """bald on top, hair round the sides and back"""
    def go(F):
        around(F,[(4,9,L,2.2),(-16,9,L,2.1)],lambda q,r:q*.55+V(-.1,-.75,0)+V(*r.uniform(-.2,.2,3)),seed,az=(-104,104))
        if top: [lock(F,(-1+i,7.0,z),(-.6,.6,z*.2),4.4,.9) for i,z in enumerate((-1.2,.4,1.4))]
    return go
def h_curly(r=2.7,seed=2,vol=1.0,b=True):
    def go(F):
        cap(F,1.0); rr=np.random.default_rng(seed); h=F.b.hs
        for el,n in((84,1),(58,6),(30,9),(4,10),(-20,8)):
            for i in range(n):
                z=math.radians(-138+276*(i+.5)/n) if el<70 else 0; e=math.radians(el); q=V(-math.cos(e)*math.cos(z),math.sin(e),math.cos(e)*math.sin(z))*V(7.4,7.6,7.2)*vol+V(-1.0,1.0,0)+V(*rr.uniform(-.5,.5,3)); F.S.ell(F.P(*q),F.Rh,V(1,1,1)*r*h*rr.uniform(.85,1.15),F.hairm)
        if b: [F.S.ell(F.P(5.2-abs(z)*.22,5.0-abs(z)*.12,z),F.Rh,V(1,1,1)*r*.78*h,F.hairm) for z in(-4,-1.4,1.4,4)]
    return go
def h_wind(L=15,seed=4,d=(-.9,.25,.3)):
    def go(F): cap(F,1.02); around(F,[(60,5,L*.8,2.8),(32,7,L,2.9),(6,7,L,2.8),(-14,6,L*.9,2.6)],lambda q,r:q*.3+A(*d)+V(*r.uniform(-.2,.2,3)),seed,droop=.05); bangs(F,'mess',1.1)
    return go
# ---------------------------------------------------------------- hats
def ring_h(F,y,X,Z,r,m,tip=0,x=0):
    o=F.P(x,y,0); R=F.Rh@rz(tip); h=F.b.hs; F.S.add(5,[*o,*R[:,0],*R[:,2],Z*h,r*h,X/Z],o,Z*h*1.4+r,m)
def disc(F,y,X,Z,t,m,tip=0,x=0,z=0): R=F.Rh@rz(tip); F.S.ell(F.P(x,y,z),R,V(X,t,Z)*F.b.hs,m)
def flatcap(m,band=None):
    def go(F):
        R=F.Rh@rz(-6); S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.2,6.0,0),R,V(8.4,3.6,8.3)*h,m,1.6,g,'cap'); S.ell(F.P(3.2,6.2,0),R,V(5.4,2.4,6.6)*h,m,1.6,g,'cap'); S.ell(F.P(7.4,5.0,0),F.Rh@rz(-4),V(3.6,.9,5.2)*h,m,.4); S.ell(F.P(-1.4,8.9,0),R,V(1,.7,1)*h,m)
    return go
def kerchief(m,knot='back',low=0,trim=None):
    """scarf over the hair: tied behind, or under the chin"""
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.5,2.4,0),F.Rh,V(7.9,7.6,7.7)*h,m,1.4,g,'cap'); ring_h(F,3.9-low,7.35,7.3,.95,trim or m,tip=16,x=-1.0)
        if knot=='back':
            q=F.P(-8.4,-1.6,0); S.ell(q,F.Rh,V(1.5,1.4,1.7)*h,m)
            for k in(1,-1): S.chain([q,q+F.Rh@V(-2.4,-2.6,1.6*k)*h,q+F.Rh@V(-2.8,-6.4,2.2*k)*h+A(*F.p.wind)*.2],[1.1*h,1.7*h,.7*h],m,.4)
        else:
            for k in(1,-1): S.chain([F.P(1.6,1.0,7.1*k),F.P(2.6,-4.4,6.2*k),F.P(4.2,-8.6,1.6*k)],[1.4*h,1.6*h,1.1*h],m,.6)
            S.ell(F.P(4.8,-9.0,0),F.Rh,V(1.3,1.3,1.5)*h,m); S.tri(F.P(-6.8,-1,4.4),F.P(-6.8,-1,-4.4),F.P(-8.4,-10.5,0),1.0*h,m,.6)
            for k in(1,-1): S.chain([F.P(5.0,-9.2,0),F.P(5.4,-11.6,1.8*k),F.P(5.0,-13.6,2.4*k)],[.9*h,1.1*h,.6*h],m,.3)
    return go
def bandana(m):
    def go(F): kerchief(m,'back',low=-.6)(F)
    return go
def kettle(m=STEEL):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(-2); S.ell(F.P(-.4,4.6,0),R,V(8.3,7.0,8.1)*h,m); disc(F,3.7,12.2,11.6,1.0,m,tip=-2,x=.2); ring_h(F,3.9,10.9,10.6,.8,m,tip=-2,x=.2); S.ell(F.P(-.4,8.2,0),R,V(8.0,4.0,1.0)*h,m); S.ell(F.P(-.4,12.0,0),R,V(1.0,1.0,1.0)*h,BRASS)
        for k in(1,-1): S.chain([F.P(.6,2,7.0*k),F.P(1.4,-4.6,5.9*k),F.P(3.4,-8.3,1.2*k)],[.8,.8,.8],LEA,.2)
    return go
def strawhat(m,band=None,brim=12.5,crown=6.0,tip=-3):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(tip); S.cone(F.P(-.8,4.2,0),F.P(-1.0,4.4+crown,0),7.6*h,5.4*h,m); disc(F,4.1,brim,brim*.96,.85,m,tip=tip,x=-.5); 
        if band: ring_h(F,5.3,7.8,7.7,1.0,band,tip=tip,x=-.8)
    return go
def knitcap(m,pom=None,roll=None):
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.3,3.2,0),F.Rh,V(7.8,7.9,7.6)*h,m,0,None,'cap'); ring_h(F,3.6,7.4,7.2,1.55,roll or m,tip=12,x=-.8)
        if pom: S.ell(F.P(-2.4,11.6,0),F.Rh,V(2.2,2.1,2.2)*h,pom)
    return go
def mobcap(m,band=None,frill=1.0):
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.8,4.6,0),F.Rh,V(8.8,6.8,8.8)*h,m); ring_h(F,3.4,7.5,7.4,1.0,band or m,tip=14,x=-1.0)
        for i in range(16): a=math.radians(i*22.5); q=V(math.cos(a)*8.6-1.0,2.6-math.cos(a)*1.9*-1,math.sin(a)*8.5); S.ell(F.P(*q),F.Rh,V(1.7,1.1,1.7)*h*frill,m)
    return go
def bakerhat(m):
    def go(F):
        S=F.S; h=F.b.hs; S.cone(F.P(-1.0,5.0,0),F.P(-1.0,7.8,0),7.3*h,7.2*h,m)
        for i in range(8): a=math.radians(i*45); S.ell(F.P(-1.2+math.cos(a)*4.2,11.6,math.sin(a)*4.2),F.Rh,V(3.8,3.4,3.8)*h,m,1.0,None)
        S.ell(F.P(-1.2,13.2,0),F.Rh,V(5.4,3.0,5.4)*h,m)
    return go
def tophat(m,band=None,H=11,brim=11,top=6.8,feather=None,tip=-4):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(tip); up=R[:,1]; o=F.P(-.8,4.6,0); g=S.grp()
        for i in range(5): t=i/4; S.ell(o+up*(1+t*(H-3))*h,R,V(top*(.98+.05*t),2.2,top*(.98+.05*t))*h,m,1.2,g)
        disc(F,4.6,brim,brim*.95,.85,m,tip=tip,x=-.6)
        if band: F.S.add(5,[*(o+up*1.8*h),*R[:,0],*R[:,2],(top+.3)*h,1.0*h,1.0],o,12,band)
        if feather: S.chain([o+up*2*h+F.Rh@V(-1,0,7)*h,o+up*8*h+F.Rh@V(-4,0,8.6)*h,o+up*12*h+F.Rh@V(-8.5,0,8)*h],[.7,1.5,.3],feather,.4)
    return go
def widehat(m,band=None,brim=13,crown=5.5,droop=0,feather=None,flowers=None,tip=-5):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(tip); S.ell(F.P(-1.0,6.2,0),R,V(7.6,crown,7.5)*h,m); disc(F,4.4,brim,brim*.98,1.0,m,tip=tip,x=-.8); ring_h(F,4.2-droop,brim*.93,brim*.92,.9,m,tip=tip,x=-.8)
        if band: ring_h(F,5.6,7.8,7.7,1.1,band,tip=tip,x=-.9)
        if feather: S.chain([F.P(-1,6,7.4),F.P(-5,11.5,8.2),F.P(-11.5,13,7.4),F.P(-15,10,6.6)],[.7,1.7,1.5,.4],feather,.4)
        if flowers: [S.ell(F.P(3.0-i*2.6,7.0+.5*(i%2),6.8-.4*i),R,V(1.7,1.6,1.5)*h,flowers[i%len(flowers)]) for i in range(4)]
    return go
def h_under(L=4.6,seed=3,b='none',az=(-112,112),low=1):
    """hair that shows below a hat"""
    def go(F):
        cap(F,.96); around(F,[(2,9,L,2.3),(-17,9,L*.9,2.2)][:2 if low else 1],lambda q,r:q*.4+V(-.1,-.85,0)+V(*r.uniform(-.12,.12,3)),seed,az=az); bangs(F,b)
    return go
def headband(m,y=1.9,tip=58,w=1.35,bow=None):
    """an arch over the crown from behind one ear to the other"""
    def go(F):
        h=F.b.hs; pts=[F.P(-1.2+.6*math.cos(math.radians(t))-1.9*(1-math.cos(math.radians(t))),1.9+7.5*math.cos(math.radians(t))*1.03,7.75*math.sin(math.radians(t))) for t in range(-108,109,18)]
        F.S.chain(pts,[w*h]*len(pts),m,.4)
        if bow: q=F.P(-.4,8.0,4.4); [F.S.ell(q+F.Rh@V(-1.4*k,1.0,.6*k),F.Rh@rz(35*k),V(2.4,1.3,1.0)*h,m) for k in(1,-1)]; F.S.ell(q,F.Rh,(1,1,1),m)
    return go
def crown(m=BRASS,gem=None,n=7,H=3.4,y=5.0,rad=7.3):
    def go(F):
        S=F.S; h=F.b.hs; ring_h(F,y,rad,rad,1.0,m,tip=6,x=-.9); R=F.Rh@rz(6)
        for i in range(n): a=2*math.pi*i/n; q=V(math.cos(a)*rad-.9,y+1-math.cos(a)*.0,math.sin(a)*rad); b_=F.P(*q); S.cone(b_,b_+R[:,1]*H*h,1.3*h,.5*h,m); S.ell(b_+R[:,1]*H*h,R,(.9,.9,.9),gem or m)
    return go
def hood(m,trim=None):
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-2.0,1.8,0),F.Rh,V(8.3,8.6,8.4)*h,m,2,g,'cap'); S.ell(F.P(-3.4,-5.4,0),F.Rh,V(6.4,5,7.4)*h,m,2,g,'cap'); ring=[(4.8,-6.5,5.2),(4.6,-2,7.2),(4.2,3.4,6.6),(4.6,7.6,3.4),(4.8,8.8,0)]; pts=[F.P(*q) for q in ring]+[F.P(x,y,-z) for x,y,z in ring[-2::-1]]; S.chain(pts,[1.3*h]*len(pts),trim or m,.5)
    return go
# ---------------------------------------------------------------- beards
def moustache(w=1.0,droop=.5,m=None,curl=0):
    def go(F):
        for k in(1,-1): F.S.chain([F.P(7.1,-3.4,.2*k),F.P(6.7,-3.8,2.4*k*w),F.P(5.4,-4.0-droop*2.2+curl,4.6*k*w)],[1.05*F.b.hs,1.15*F.b.hs,.35],m or F.hairm,.4)
    return go
def beard(L=5,w=1.0,must=True,m=None,seed=1):
    def go(F):
        mm=m or F.hairm; S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(2.6,-6.2,0),F.Rh,V(4.8,3.6+L*.16,5.0*w)*h,mm,1.5,g); 
        for k in(1,-1): S.chain([F.P(.6,-.6,6.1*k),F.P(1.6,-4.2,5.6*k),F.P(3.4,-6.4,3.4*k)],[1.2*h,1.9*h,1.9*h],mm,1.0,g)
        r=np.random.default_rng(seed)
        for z in(-3.2,-1.7,0,1.7,3.2): lock(F,(4.6-abs(z)*.3,-6.8,z*w),(.35,-1,z*.06),L*(1.1-.13*abs(z))*r.uniform(.9,1.1),2.0,.1,mm)
        if must: moustache(.95,.5,mm)(F)
    return go
def goatee(L=3,m=None):
    def go(F): lock(F,(5.2,-7.0,0),(.2,-1,0),L+1.5,1.9,.1,m); moustache(.7,.6,m)(F)
    return go
def muttons(m=None):
    def go(F):
        for k in(1,-1): F.S.chain([F.P(.6,.4,6.2*k),F.P(1.8,-3.6,5.9*k),F.P(3.6,-5.8,4.4*k)],[1.3*F.b.hs,2.2*F.b.hs,1.5*F.b.hs],m or F.hairm,.8)
        moustache(1.0,.3,m)(F)
    return go
