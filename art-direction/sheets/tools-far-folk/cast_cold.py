"""Everyday people of the COLD place: mother with a baby in her pouch-hood, sled man, round child, elder with the fish lamp."""
from far import *
CAST={}
# ---------------------------------------------------------------- one-pixel drawing, for things too small for the model
def flat(h,b=.6): return Mat(h+' '+h,bias=b)
INK=flat('221218'); PINK=flat('e08a78'); LIP=flat('8a2c30'); WHT=flat('fffaf0'); SNOWP=flat('f4fbff'); BLUEP=flat('9cc4e0')
def cam(p): return VIEW@np.asarray(p,float)
def pixel(F,p,m,z=0.0,exact=False):
    """fills exactly the one screen pixel that p falls on; z moves it toward the viewer"""
    c=np.asarray(p,float) if exact else cam(p); q=V(math.floor(c[0])+.5,math.floor(c[1])+.5,c[2]+z); F.S.box(VIEWI@q,VIEWI,(.5,.5,.12),.02,m)
def art(F,p,rows,pal,z=0.0):
    """a little drawing facing the viewer, its middle on p"""
    c=cam(p); h=len(rows); w=max(map(len,rows)); x0=math.floor(c[0])-w//2; y0=math.floor(c[1])+h//2
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch in pal: pixel(F,V(x0+i+.5,y0-j+.5,c[2]),pal[ch],z,True)
def snowball(F,c,r=2.6): F.S.ell(c,np.eye(3),(r,r,r),SNOWM)
SNOWM=Mat('8fa6c4 b9cbe0 dfeaf4 f8fcff ffffff',bias=.14); BLANK=M('d9772e',bias=.05); STEAMM=Mat('c9ccd4 dfe2e6 f0f2f2 ffffff',bias=.35)
def steam(F,c,k=0,n=3):
    for i in range(n): F.S.ell(c+V(0,3.0+3.4*i,0)+F.Rp@V(0,0,0)+VIEWI@V(1.5*math.sin(i*1.9+k*1.7),0,0),np.eye(3),V(1,1,1)*(1.35-.25*i),STEAMM)
# ---------------------------------------------------------------- the rolled-quilt coat, mended so that nothing shows between the rolls
def quilt(m,L=.42,n=5,flare=3.0,r=2.7,trim=LINING,fur=None,shape=None,y=None,hem=1.0,fwd=0):
    """skirt of the coat. shape(t) -> how much wider than the hips, for round or bell coats"""
    def go(F):
        b,S=F.b,F.S; top=F.yw*.9 if y is None else y; g=S.grp(); R=F.Rp; bot=-b.hip*L; o=F.W(b.be[0]*.05,0,0); C=[]; tl_=math.tan(math.radians(F.p.lean*.62+b.hunch*.35)); rk_=lambda q:6.0*b.limb/max(.62,(F.o[1]-F.kn[q][1])/(np.linalg.norm(F.kn[q]-F.o)+1e-6))
        for i in range(n):
            t=i/(n-1); yy=top+(bot-top)*t; e_=shape(t) if shape else flare*t**.8; X=b.be[0]*1.0+e_; Z=max(b.pz,b.be[2])*1.0+e_; hi=lo=0
            for q in(1,-1):
                rk=min(rk_(q),6.0*b.limb*1.2) if i else 6.0*b.limb; f=min(1,max(0,-yy/(b.hip-F.kn[q][1] if b.hip-F.kn[q][1]>3 else 3))); d=R.T@(F.kn[q]-o); hi=max(hi,d[0]*f+rk*.86); lo=min(lo,d[0]*f-rk*.86); Z=max(Z,abs(d[2])*f+rk*.8)
            hi=max(hi,X); lo=min(lo,-X); cx=(hi+lo)/2; X=(hi-lo)/2
            for q in(1,-1):
                rk=min(rk_(q),6.0*b.limb*1.2) if i else 6.0*b.limb; f=min(1,max(0,-yy/max(3,o[1]-F.kn[q][1]))); hz=A(0,0,b.pz*.62*q); d=hz+(R.T@(F.kn[q]-o)-hz)*f; e=math.hypot((d[0]-cx)/X,d[2]/Z)+rk*.95/max(X,Z)
                if e>1: X*=e; Z*=e
            C.append((cx+fwd*(1-t)**1.5+max(0,yy)*tl_,yy,X,Z))
        for i,(cx,yy,X,Z) in enumerate(C):
            last=i==n-1; c=F.W(cx+b.be[0]*.05,max(yy,3.4-F.o[1]),0); rr=r*(hem if last else 1); S.add(5,[*c,*R[:,0],*R[:,2],Z-r*.35,rr,(X-r*.35)/(Z-r*.35)],c,max(X,Z)+r+2,(fur or trim) if last else m,0 if last else 1.0,None if last else g)
        G=np.array([[F.W(cx+b.be[0]*.05+(X-r*.75)*math.cos(a),max(yy,3.4-F.o[1]),(Z-r*.75)*math.sin(a)) for a in np.linspace(-math.pi,math.pi,25)] for cx,yy,X,Z in C]); S.cloth(G,1.3,m,.3)
    return go
def collar_(m,lin=LINING,H=2,r=1.9,R_=5.6,dip=13,low=1.4):
    """the tall round collar, lower at the front so the mouth stays clear"""
    def go(F):
        S,b=F.S,F.b; R=F.Rc@rz(-dip); g=S.grp()
        for i in range(H+1): o=F.nb+F.Rc@V(.2-.4*i,-.6-low+2.3*i,0); last=i==H; S.add(5,[*o,*R[:,0],*R[:,2],R_*b.hs*(1+.05*i),r,1.02],o,13,lin if last else m,0 if last else .8,None if last else g)
    return go
def cap_(m,lin=LINING,tail=5,pom=None,fur=None,flop=0,out=0):
    """the soft ear cap. a pose may push it: cap=(tilt forward, sideways, slip down). out: how far the flaps stand off. flop: a long tip that falls over"""
    def go(F):
        S=F.S; h=F.b.hs; tf,ts,dn=F.p.get('cap') or (0,0,0); R=F.Rh@rx(ts)@rz(-tf); P=lambda x,y,z:F.hc+R@(V(x,y-dn,z)*h); fl=out+(F.p.get('flap') or 0)
        S.ell(P(-1.2,3.4,0),R,V(7.9,7.6,7.7)*h,m,1,None,'cap'); o=P(-.7,4.4,0); q=R@rz(11); S.add(5,[*o,*q[:,0],*q[:,2],7.2*h,1.7*h,7.3/7.2],o,7.2*h*1.4+2,fur or lin)
        for k in(1,-1):
            a=P(-1.0,2.6,7.0*k); d=nrm(V(-.05,-1,.05*k+fl*k)); d=R@d; S.chain([a,a+d*5.2*h,a+d*(5.2+tail)*h],[2.4*h,2.6*h,1.5*h],m,.8); S.ell(a+d*(6.4+tail)*h,R,V(1.5,1.5,1.5)*h,fur or lin)
        if flop: 
            g=S.grp(); pts=[P(-1.4,6.6,0),P(-2.2,10.4,-3.2),P(-2.6,10.4,-8.2),P(-3.0,6.6,-12.2)]; w=A(*F.p.wind)*.15; pts[-1]=pts[-1]+w; S.chain(pts,[6.2*h,4.8*h,3.4*h,1.8*h],m,1.5,g); S.ell(pts[-1]+R@V(-.2,-2.4,-.4)*h,R,V(2.7,2.7,2.7)*h,pom or fur or lin)
        elif pom: S.ell(P(-2.0,11.6,0),R,V(1,.96,1)*(pom[1] if isinstance(pom,tuple) else 2.4)*h,pom[0] if isinstance(pom,tuple) else pom)
    return go
def cordmitts(m,cord=None):
    """mittens on a cord that runs up the sleeves and round the neck"""
    def go(F):
        b=F.b
        for k in(1,-1):
            if F.p.get('nomitt')!=k and not F.p.get('bareh'): mitt(F,k,m)
        if cord:
            for k in(1,-1): F.S.chain([F.C(-1,b.tl+2.6,4.2*k),F.C(b.ch[0]*1.0+.8,b.tl*.80,3.6*k),F.C(b.be[0]*1.0+1.6,b.tl*.52,b.be[2]*.62*k),F.C(b.be[0]*.7+1.2,b.tl*.40,b.be[2]*1.04*k)],[.8]*4,cord,.2)
    return go
GLOW=Mat('d8641a f08c28 fcbc48 ffdc78 fff4c0',bias=.20)
def handlamp(F,c,k=1.0,hang=None):
    """the hand-warmer: a round clay pot with a glowing belly and three windows"""
    S=F.S; z=VIEWI@V(0,0,1); u=VIEWI@V(1,0,0); S.ell(c,np.eye(3),V(4.8,4.2,4.8)*k,GLOW); S.cone(c-V(0,4.6,0)*k,c-V(0,3.4,0)*k,3.0*k,3.6*k,LEAD); S.cone(c+V(0,3.6,0)*k,c+V(0,5.4,0)*k,3.4*k,1.4*k,LEAD); S.chain([c+u*2.0*k+z*3.4*k+V(0,3,0)*k,c+u*2.4*k+z*4.4*k,c+u*2.0*k+z*3.4*k-V(0,3,0)*k],[.55]*3,LEAD,.1); S.chain([c-u*2.0*k+z*3.4*k+V(0,3,0)*k,c-u*2.4*k+z*4.4*k,c-u*2.0*k+z*3.4*k-V(0,3,0)*k],[.55]*3,LEAD,.1)
    if hang is not None: S.chain([c+V(0,5.4,0)*k,hang],[.55,.55],LEA)
# ================================================================ MOTHER, with a baby in the pouch-hood
NIGHT=M('44487a'); NIGHTD=M('31345c'); BABYS=M(SKINS['rosy'],bias=.42,gain=.45); PLUMC=M('6a4468')
def tot(F,c,r=5.2,look=(.35,.05),eye='open',mouth='flat',skin=BABYS,cap=None,roll=0):
    """a baby's head: a round face with a cap; eyes and mouth are placed pixel by pixel. look: to the right and up, seen by the viewer"""
    S=F.S; d=nrm(V(look[0],look[1],math.sqrt(max(.05,1-look[0]**2-look[1]**2)))); D=VIEWI@d; R=frame(D,VIEWI@V(math.sin(math.radians(roll)),math.cos(math.radians(roll)),0)); f=lambda x,y,z:c+R@(V(x,y,z)*r)
    S.ell(c,R,V(1,.98,1.04)*r,skin); [S.ell(f(.42,-.38,.55*k),R,V(.5,.46,.46)*r,skin) for k in(1,-1)]
    S.ell(f(-.34,.34,0),R,V(1.05,1.0,1.12)*r,cap or PLUMC); q=R@rz(20); o=f(-.12,.62,0); S.add(5,[*o,*q[:,0],*q[:,2],r*.92,r*.22,1.0],o,r*1.6,LINING); S.ell(f(-.40,1.50,0),R,V(.36,.36,.36)*r,LININGL)
    C0=cam(c)
    def put(q,dx,dy,m):
        x,y=math.floor(q[0]+dx)+.5-C0[0],math.floor(q[1]+dy)+.5-C0[1]; pixel(F,V(q[0]+dx,q[1]+dy,C0[2]+math.sqrt(max(1,(r*1.02)**2-x*x-y*y))+.45),m,0,True)
    for k in(1,-1):
        p=f(.93,.04,.42*k); c_=cam(p); z=0
        if (R@V(.9,0,.40*k))@(VIEWI@V(0,0,1))<.25: continue
        P=lambda dx,dy,m:put(c_,dx,dy,m)
        if eye=='open': P(0,0,INK); P(0,-1,INK)
        elif eye=='shut': P(0,-1,INK); P(-1 if k<0 else 1,-1,INK) if False else None; P(1 if cam(p)[0]>cam(c)[0]+d[0]*r else -1,-1,INK)
        elif eye=='happy': P(0,0,INK); s=1 if cam(p)[0]>cam(c)[0]+d[0]*r else -1; P(s,-1,INK)
        elif eye=='wide': P(0,1,INK); P(0,0,INK); P(0,-1,INK)
        s=1 if cam(p)[0]>cam(c)[0]+d[0]*r else -1; P(s,-2,PINK) if eye!='wide' else None
    m=cam(f(.95,-.50,0)); P=lambda dx,dy,q:put(m,dx,dy,q); P(0,0,LIP)
    if mouth=='laugh': P(1,0,LIP); P(0,-1,PINK); P(1,-1,PINK)
    if mouth=='oh': P(0,-1,LIP)
def pouch_baby(F):
    """the pouch-hood on her back; the baby turns to whoever is looking. pose: baby=(eye, mouth, look right, look up, roll, rise), arm: a hand on her cap"""
    S,b=F.S,F.b; s=math.sin(math.radians(F.p.yaw)); eye,mo,lx,ly,ro,up=(F.p.get('baby') or ('open','flat',None,.06,0,0)); lx=(.42 if abs(s)<.6 else -.30 if s>0 else .30) if lx is None else lx
    fr=max(0,s); bz=(4.2+6.6*fr)*(F.p.get('bside') or 1); g=S.grp(); back=-b.ch[0]-4.2
    S.ell(F.C(back+.6,b.tl*.52,bz*.30),F.Rc,(6.6,9.4,8.8),F.ch['trunk0'],2,g); S.ell(F.C(back+.2,b.tl*.86,bz*.55),F.Rc,(6.2,6.4,7.2),F.ch['trunk0'],2,g)
    o=F.C(back+.6,b.tl*.98+up*.5+2.2,bz*.92); c=F.C(back+.4,b.tl+8.2+up,bz*1.05); a=F.Rc@rz(-6); S.add(5,[*o,*a[:,0],*a[:,2],5.3,2.0,1.0],o,9,LINING); S.ell(c-V(0,5.4,0),F.Rc,(4.0,4.0,4.4),PLUMC)
    tot(F,c,5.2,(lx,ly),eye,mo,roll=ro)
    q=F.p.get('arm')
    if q is not None: t=F.P(*q); S.chain([c-V(0,5,0)+F.Rc@V(1.5,0,0),(c+t)/2+V(0,-1.5,0),t],[1.7,1.6,1.4],PLUMC,.4); S.ell(t,np.eye(3),(1.7,1.7,1.7),LININGL)
    for k in(1,-1): S.chain([F.C(-2,b.tl+2.4,5.8*k),F.C(b.ch[0]*1.0+.8,b.tl*.80,5.0*k),F.C(b.be[0]*.9+1.6,b.tl*.38,b.be[2]*.9*k),F.C(-1,b.tl*.22,b.be[2]+2.0*k*k)] if k>0 else [F.C(-2,b.tl+2.4,-5.8),F.C(b.ch[0]*1.0+.8,b.tl*.80,-5.0),F.C(b.be[0]*.9+1.6,b.tl*.38,-b.be[2]*.9),F.C(-1,b.tl*.22,-b.be[2]-2.0)],[1.2]*4,LINING,.3)
CAST['mother']=person('Cold-country mother','woman','rosy',h_under(5.5,b='part'),'6e3f24',title='the baby has opinions about the hat',trunk=quilted(NIGHT),trunk0=quilted(NIGHT),seat=NIGHT,colour=(72,78,140),
  legs=dict(m=NIGHTD,shoe='boot',boot=M('6a4a3a'),cuff=FURW,tuck=1),arms=dict(kind='long',m=NIGHT,cuff=LINING,glove=LINING),hat=cap_(NIGHT,LINING,4,None,FURW),face=dict(nose='button',blush=1,eye=(70,110,130),lash=1),
  extras=[quilt(NIGHT,L=.52,n=6,flare=3.4),rollsleeves(NIGHT),collar_(NIGHT),pouch_baby,cordmitts(LINING)])
# ================================================================ MAN, who hauls the sled
SPRUCE=M('33604f'); SPRUCED=M('22433a'); FROST=Mat('6c7c90 a4b4c4 d4e0ea f4faff',bias=.1); BONEW=Mat('8a7a64 c4b494 ece0c4 fffaea',bias=.05)
def muffs(m=LINING,band=LEAD):
    """round ear muffs on a strap: he will not wear the cap"""
    def go(F):
        h=F.b.hs; F.S.chain([F.P(-.4,10.4*math.cos(math.radians(t))+1.0,10.2*math.sin(math.radians(t))) for t in range(-100,101,20)],[1.25*h]*11,band,.3)
        for k in(1,-1): F.S.ell(F.P(-.4,-1.0,10.0*k),F.Rh,V(4.2,4.4,2.7)*h,m)
    return go
def frosted(F):
    """rime on the beard and the front curls"""
    for x,y,z in((6.4,-9.8,-2.6),(6.8,-10.6,.2),(6.4,-9.8,2.8),(4.8,-8.6,4.9),(4.8,-8.6,-4.9)): F.S.ell(F.P(x,y,z),F.Rh,V(1.9,2.1,1.7)*F.b.hs,FROST,1.0)
def toggles(F,n=3):
    b=F.b
    for i in range(n): y=b.tl*(.80-.26*i); X=max(b.ch[0]*math.sqrt(max(0,1-((y-b.tl*.8)/b.ch[1])**2)),b.be[0]*1.1*math.sqrt(max(.1,1-((y-b.tl*.36)/b.be[1])**2)))+.9; F.S.cone(F.C(X,y,-3.6),F.C(X,y,3.6),.75,.75,LINING); F.S.cone(F.C(X+.8,y-1.0,.2),F.C(X+.8,y+1.0,-.2),1.2,1.2,BONEW)
CAST['man']=person('Cold-country man','big','deep',h_curly(2.7,seed=7,vol=.98,b=False),'35262a',title='the dog is supposed to pull the sled',trunk=quilted(SPRUCE,p=5.2),trunk0=quilted(SPRUCE,p=5.2),seat=SPRUCE,colour=(44,104,84),bodyx=dict(hip=36,be=(8.0,8.4,9.6),hunch=2),
  legs=dict(m=M('6b5a48'),shoe='boot',boot=M('4c3a34'),cuff=FURW,tuck=1),arms=dict(kind='long',m=SPRUCE,cuff=LINING,glove=LINING),hat=muffs(),beard=lambda F:(beard(5.5,1.12)(F),frosted(F)),face=dict(nose='broad',thick=1,eye=(66,44,34),fat=.4,blush=1),
  extras=[quilt(SPRUCE,L=.30,n=4,flare=2.6,r=3.4),rollsleeves(SPRUCE,n=5,r=4.4),collar_(SPRUCE,R_=6.0,r=2.2),toggles,mittens(LINING)])
# ================================================================ CHILD, round as a ball
WINEC=M('8e3348'); WINEC2=M('6c2438')
def ball(m,r=3.1,R0=12.2,n=6,trim=LINING):
    """the too-big coat: rolls piled into a ball from chin to knee"""
    def go(F):
        b,S=F.b,F.S; g=S.grp(); lo=F.W(0,-b.hip*.30,0); hi=F.C(0,b.tl*1.02,0); ax=nrm(hi-lo); H=np.linalg.norm(hi-lo); R=frame(F.Rp[:,0]-ax*np.dot(F.Rp[:,0],ax),ax); G=[]
        for i in range(n):
            t=i/(n-1); w=math.sqrt(max(0,1-((t-.44)/.72)**2)); X=(R0*w)*1.0; c=lo+ax*H*t; X=max(X,6.2); last=i==0
            S.add(5,[*c,*R[:,0],*R[:,2],X-r*.4,r*(1.12 if last else 1),1.0],c,X+r+2,trim if last else m,0 if last else 1.0,None if last else g); G.append([c+R@V(math.cos(a)*(X-r*.8),0,math.sin(a)*(X-r*.8)) for a in np.linspace(-math.pi,math.pi,21)])
        S.cloth(np.array(G),1.3,m,.3)
    return go
def bigsleeves(m,cuff=LINING):
    """sleeves far too long, turned back twice"""
    def go(F):
        b,S=F.b,F.S
        for k in(1,-1):
            sh,el,w=F.C(0,b.tl*.92,b.sw*k),F.el[k],F.w[k]-F.a[k]*1.6; g=S.grp()
            for i in range(4): t=(i+.7)/4*2; q=sh+(el-sh)*t if t<1 else el+(w-el)*(t-1); d=nrm(el-sh) if t<1 else F.a[k]; S.ell(q,frame(d,V(.1,1,.2)),V(2.9,4.3,4.3),m,.8,g)
            S.cone(w-F.a[k]*2.0,w-F.a[k]*.2,3.9,4.2,cuff,.4)
    return go
CAST['child']=person('Cold-country child','child','brown',h_under(3.6,b='fringe'),'20161a',title='cannot reach own nose in this coat',trunk=quilted(WINEC),trunk0=quilted(WINEC),seat=WINEC,colour=(150,48,72),bodyx=dict(hip=22.5,tl=14.0,sw=9.4,ua=8.6,fa=8.6),
  legs=dict(m=WINEC2,shoe='boot',boot=M('5a4436'),cuff=FURW,tuck=1),arms=dict(kind='long',m=WINEC,cuff=LINING,glove=LINING),hat=cap_(WINEC,LINING,3.4,(FURW,3.4),LINING,out=.55),face=dict(nose='button',blush=1,eye=(60,38,30),ez=3.0,gap=1),
  extras=[ball(WINEC),bigsleeves(WINEC),collar_(WINEC,H=1,R_=6.0,r=2.0,low=.4,dip=10),cordmitts(LINING)])
# ================================================================ ELDER, with the fish lamp
PLUMQ=M('5e4068'); PLUMQD=M('452d50')
LENS=Mat('b9c9cc d3e0e0 e6efec f6fbf6',bias=.25,gain=.4); FOG=Mat('d5dde2 e8eef0 f8fbfb ffffff',bias=.4,gain=.4); SKYL=Mat('3fae8c 5fd0a4 9cf0c4 d8ffe4',bias=.25)
def specs(F):
    """big round spectacles. pose: fog='fog' when steamed over, 'sky' when the lights shine in them (use eye='none')"""
    S=F.S; h=F.b.hs; f=F.p.get('fog')
    for k in(1,-1):
        d=F.Rh@nrm(V(1,0,.16*k)); R=frame(F.Rh@nrm(V(-.16*k,0,1)),F.Rh[:,1]); c=F.P(6.6,.1,3.15*k); S.ring(c,R,2.75*h,.55*h,BRASS); S.ell(c+d*(.0 if not f else 1.0),R,V(2.6,2.6,.5 if not f else 1.0)*h,FOG if f=='fog' else SKYL if f=='sky' else LENS)
        S.cone(F.P(6.0,.4,5.6*k),F.P(1.0,.3,7.0*k),.55,.55,BRASS)
def chestbraid(F):
    """one long white braid down the front of the coat"""
    b=F.b; X=b.be[0]+6.2; P=[F.nb+F.Rc@V(5.4,1.6,-3.8),F.C(b.ch[0]*1.0+3.6,b.tl*.80,-3.6),F.W(X-1.2,F.yw+1.5,-3.4),F.W(X,F.yw*.2,-3.4),F.W(X+1.4,-6.5,-3.4)]; n=7
    for i in range(n): t=i/(n-1)*(len(P)-1.001); j=int(t); q=P[j]+(P[j+1]-P[j])*(t-j); d=nrm(P[j+1]-P[j]); sd=nrm(np.cross(d,F.Rp[:,0])); F.S.ell(q+sd*(.7 if i%2 else -.7),frame(d,sd),V(2.9,2.3,2.2),SNOW)
    F.S.cone(P[-1]-V(0,1.4,0),P[-1]-V(0,3.4,0),2.1,2.1,LINING); F.S.cone(P[-1]-V(0,3.8,0),P[-1]-V(0,7.4,0),1.9,.7,SNOW)
CAST['elder']=person('Cold-country elder','gran','pale',h_under(5.0,b='wisps'),'dfe2e6',title='was not asleep',trunk=quilted(PLUMQ),trunk0=quilted(PLUMQ),seat=PLUMQ,colour=(104,66,118),hairm=SNOW,browm=SNOW,bodyx=dict(hunch=14,hip=26),
  legs=dict(m=PLUMQD,shoe='boot',boot=M('5a4436'),cuff=FURW,tuck=1),arms=dict(kind='long',m=PLUMQ,cuff=LINING,glove=LINING),hat=cap_(PLUMQ,LINING,2.2,FURW,LINING,flop=1),face=dict(nose='bulb',age=1,eye=(90,110,130),blush=1,fat=.4),
  extras=[quilt(PLUMQ,L=.70,n=6,r=3.0,shape=lambda t:-2.6+7.4*t**.75,fwd=2.4),rollsleeves(PLUMQ,r=4.2),collar_(PLUMQ),chestbraid,specs,mittens(LINING)])

# ================================================================ things they use
DOGG=Mat('4a4c5c 6e7286 9498a8 bcc0c8 dfe2e4',bias=.05); DOGW=Mat('8a8c9c bcbec8 e4e4e4 fbfaf6 ffffff',bias=.1); BLK=M('8e3348'); NOSEK=flat('2a1a22')
def doghead(F,c,look=(.8,.0),eye='open',tongue=0,k=1.0):
    """a big soft dog's head that looks to a side of the picture (look: right, up)"""
    S=F.S; d=nrm(V(look[0],look[1],math.sqrt(max(.04,1-look[0]**2-look[1]**2)))); R=frame(VIEWI@d,VIEWI@V(0,1,0)); f=lambda x,y,z:c+R@(V(x,y,z)*k)
    S.ell(c,R,V(5.0,4.7,5.2)*k,DOGG,1); S.ell(f(1.2,-1.6,0),R,V(4.6,3.4,4.7)*k,DOGW,1); S.cone(f(3.6,-1.4,0),f(7.2,-1.9,0),2.5*k,1.9*k,DOGW,1); S.ell(f(8.8,-1.2,0),R,V(1.3,1.1,1.4)*k,NOSEK)
    for z in(1,-1): S.tri(f(-1.6,2.6,5.0*z),f(.4,3.6,1.2*z),f(-1.8,6.8,4.4*z),1.1*k,DOGG,.6)
    for z in(1,-1):
        q=cam(f(4.1,1.0,2.1*z)); 
        if (R@V(1,0,.55*z))@(VIEWI@V(0,0,1))<.1: continue
        if eye=='open': pixel(F,V(q[0],q[1],q[2]+.7),INK,0,True); pixel(F,V(q[0],q[1]-1,q[2]+.7),INK,0,True)
        else: s_=1 if look[0]>0 else -1; [pixel(F,V(q[0]+i*s_,q[1]-1+(abs(i)==1)*0,q[2]+.7),INK,0,True) for i in(-1,0,1)]
    if tongue: S.ell(f(6.6,-4.6,0),R,V(1.1,1.9,1.3)*k,M('d8605e'))
def sled(F,dog=0,x=-45,rope=1):
    """long sled, tied load, and the dog on top. dog 0 asleep, 1 looks up, 2 enjoys the ride"""
    S=F.S; L=17; o=lambda a,y,z:G_(F,x+a,y,z)
    for z in(7.4,-7.4): S.chain([o(-L,1.4,z),o(L-4,1.4,z),o(L+1.5,3.4,z),o(L+3,8.0,z)],[1.2]*4,WOODL,.4); [S.cone(o(a,1.4,z),o(a,5.6,z),1.0,1.0,WOOD) for a in(-11,0,10)]
    S.box(o(-1,6.4,0),F.Rp,(L-1,1.1,8.6),.5,WOODL); S.cone(o(L+3,8.0,7.4),o(L+3,8.0,-7.4),1.1,1.1,WOODL)
    g=S.grp(); S.ell(o(-2,11.6,0),F.Rp,(14.2,6.4,8.6),BLK,2,g); S.ell(o(-10,11.0,0),F.Rp,(6.6,5.6,8.2),BLK,2,g); [S.add(5,[*o(a,10.4,0),*F.Rp[:,1],*F.Rp[:,2],8.6,.85,.80],o(a,10.4,0),11,LININGL) for a in(-9,6)]
    c=o(-2,21.4,0); g=S.grp(); S.ell(c,F.Rp,(11.5,6.6,8.0),DOGG,2,g); S.ell(c+F.Rp@V(-6,.8,0),F.Rp,(7.4,6.8,7.4),DOGG,2,g); S.chain([c+F.Rp@V(-12,2.0,2),c+F.Rp@V(-10.4,-2.4,8.0),c+F.Rp@V(-2.0,-4.0,9.4)],[3.0,3.7,2.6],DOGW,1.0)
    S.ell(c+F.Rp@V(9.8,-4.6,4.4),F.Rp,(3.8,2.0,2.3),DOGW); S.ell(c+F.Rp@V(6.4,-1.6,2.4),F.Rp,(4.4,4.6,5.4),DOGW)
    if dog==0: doghead(F,c+F.Rp@V(10.4,.6,1.5),(.86,-.22),'shut',0,1.25)
    if dog==1: doghead(F,c+F.Rp@V(9.0,7.6,1.0),(.80,.06),'open',0,1.25)
    if dog==2: doghead(F,c+F.Rp@V(9.0,8.4,1.0),(.70,.16),'shut',1,1.25)
    if rope:
        w=F.w[1]; m=F.C(-F.b.ch[0]-1,F.b.tl+2.4,F.b.sw*.55); S.chain([F.w[-1],w,F.C(2.5,F.b.tl+4.6,F.b.sw*.62),m,o(L+3,8.4,2)],[.9]*5,CRUST,.2)
def sitdog(F,x=20,z=-2,look=(-.72,.16),eye='open',tongue=0,paw=0):
    """the dog sits in front of him"""
    S=F.S; e=lambda a,y,q:G_(F,x+a*1.3,y*1.3,z+q*1.3); g=S.grp(); S.ell(e(3.2,7.2,0),F.Rp,(8.0,9.0,8.2),DOGG,2,g); S.ell(e(-.4,14.0,0),F.Rp,(6.9,9.4,7.2),DOGG,2,g); S.ell(e(-3.0,13.0,0),F.Rp,(5.0,8.0,6.0),DOGW,1)
    for q in(2.8,-2.8): S.cone(e(-3.4,11,q),e(-4.4,2.2,q),2.7,2.3,DOGW); S.ell(e(-5.4,1.8,q),F.Rp,(3.6,2.0,2.4),DOGW)
    S.ell(e(4.6,2.6,5.0),F.Rp,(6.0,3.2,2.8),DOGW); S.chain([e(8.6,3.6,0),e(12.2,6.0,1),e(12.6,10.6+paw,1)],[2.6,3.7,2.6],DOGW,.8); c=e(-2.4,24.0,0); doghead(F,c,look,eye,tongue,1.3); return c
FLAKE=['...#...','.#.#.#.','..###..','#######','..###..','.#.#.#.','...#...']; FLAKES=['.#.','###','.#.']
def flake(F,p,big=1): art(F,p,FLAKE if big else FLAKES,{'#':SNOWP})
def puff(F,c,k=1.0): [F.S.ell(c+VIEWI@V(x,y,0)*k,np.eye(3),V(1,1,1)*r*k,STEAMM) for x,y,r in((0,0,1.2),(2.8,1.0,1.7),(6.2,2.6,1.3))]
def breath(F,k=1.0): puff(F,F.P(11,-4.0,0),k)
# ================================================================ MOTHER: her days
MO=CAST['mother']; MO['stand']=dict(hR=(.26,-.74,.10),hL=(.26,-.74,.10),eR=(-.7,-.1,1),eL=(-.7,-.1,1),htilt=2); MO['gait']=dict(step=.24,up=.10,bob=1.0,arm=.28,lean=6); MO['near']=dict(hR=(.26,-.70,.02),eR=(-.7,-.1,1))
rk=lambda t,b,**k:P_(dict(yaw=58,lean=12,tilt=t,hyaw=-22,hpitch=-4,hR=(-.18,-.62,.16),eR=(-.8,.1,.9),hL=(-.10,-.66,.10),eL=(-.8,.1,.9),bob=-1.0,baby=b),k)
BIRD=dict(up=['g..........','gwg........','.wwg.......','.wwwg...ww.','..wwwwwwwkw','ggwwwwwwwwo','.gwwwwwww..','...gwwg....'],dn=['........ww.','gg.wwwwwwkw','.gwwwwwwwwo','..gwwwwww..','...wwwg....','..wwwg.....','..wwg......','.wg........'])
def bird(F,x,y,k='up'): art(F,F.hc+VIEWI@V(x,y,6),BIRD[k],{'w':WHT,'k':INK,'g':flat('a8bcd0'),'o':flat('f08a30')})
def lampin(F,h=-1,drop=3.0,k=1.0): w=F.w[h]; handlamp(F,w-V(0,drop+5.6*k,0),k,w)
def lampmid(F,up=1.0): c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.4,up,0); handlamp(F,c,1.05)
MO['rows']=[('Rocks the baby',[rk(13,('wide','laugh',None,.10,12,1.2),eye='side',mouth='smile',fL=(.02,.05,.34),pL=-14,shift=(0,3)),rk(-13,('open','oh',None,.0,-12,.6),mouth='talk',eye='shut',fR=(.02,.05,.34),pR=-14,shift=(0,-3),hyaw=0),
   rk(9,('shut','oh',.30,-.05,12,.6),yaw=112,bside=-1,hyaw=-12,mouth='smile',eye='side',brow=2,lean=14),rk(-3,('shut','flat',.50,-.12,20,-1.0),mouth='smile',eye='shut',blush=1,htilt=16,hyaw=-6,lean=8)],'20 20 20 40'),
 ('Baby pulls her cap',[P_(REST,yaw=62,hyaw=-8,eye='side',mouth='flat',cap=(-8,10,-1),arm=(-3.4,6.6,6.4),baby=('open','flat',.55,.25,-6,1.5),hR=(.20,-.76,.12),hL=(.20,-.76,.12)),
   P_(REST,yaw=62,lean=4,eye='none',mouth='oh',cap=(33,4,-.6),arm=(-4.0,6.4,6.8),baby=('happy','laugh',.45,.30,8,3.2),hR=(.42,-.34,.46),hL=(.46,-.26,.46),eR=(-.3,-1,.5),eL=(-.3,-1,.5),gR='open',gL='open'),
   P_(REST,yaw=62,lean=-4,hpitch=6,eye='happy',mouth='laugh',cap=(-17,-9,-1.6),arm=(-6.4,7.0,5.8),baby=('happy','laugh',.30,.20,-8,2.2),hR=(.30,-.58,.06),hL=(.34,-.54,-.14),eR=(-.4,-.2,1),eL=(-.4,-.2,1))],'16 20 40'),
 ('Warms her hands',[P_(REST,yaw=60,hpitch=-8,hL=(.60,-.18,.12),eL=(-.4,-1,.5),hR=(.54,-.50,.02),eR=(-.4,-.4,1),gR='palm',held=(lampin,-1),mouth='flat'),
   P_(REST,yaw=60,hpitch=-6,lean=5,eye='shut',mouth='smile',blush=1,hR=(.50,-.40,-.02),hL=(.50,-.40,-.02),eR=(-.4,-.4,1),eL=(-.4,-.4,1),held=(lampmid,2.0),baby=('open','flat',.40,.0,0,.6)),
   P_(REST,yaw=62,lean=2,hyaw=-26,eye='happy',mouth='smile',hR=(.02,-.02,.62),eR=(-.3,-.8,1),hL=(.24,-.74,.10),held=(lampin,1,1.6),baby=('happy','laugh',-.40,-.12,-8,1.0))],'20 40 40'),
 ('Shows the baby a bird',[P_(REST,yaw=54,hpitch=14,lean=-4,mouth='oh',hL=(.62,.52,.26),eL=(-.2,-.8,.7),gL='point',hR=(-.06,-.70,.16),eR=(-.8,0,1),baby=('open','flat',.45,.10,0,.5),held=(bird,38,22,'up')),P_(REST,yaw=54,hpitch=12,lean=-4,hyaw=-14,eye='happy',mouth='smile',hL=(.60,.58,.26),eL=(-.2,-.8,.7),gL='point',hR=(-.06,-.70,.16),eR=(-.8,0,1),baby=('wide','oh',.55,.42,0,2.2),held=(bird,16,28,'dn'))],'16 30')]+[('Laugh',[P_(p,baby=b) for p,b in zip(laugh(),(('happy','laugh',None,.15,6,1.5),('happy','laugh',None,.05,-6,.4)))],'8 8'),('Surprise',shock(baby=('wide','oh',None,.10,0,1.6)),'40'),('Sad',sad(baby=('open','flat',.55,.05,8,1.0),hL=(.26,-.74,.10)),'60'),
 ('Asleep at last',[P_(REST,yaw=58,lean=9,htilt=6,hpitch=-6,eye='side',brow=2,mouth='oh',hL=(.46,-.08,-.06),eL=(.0,-1,.8),gL='finger',hR=(-.10,-.68,.14),eR=(-.8,0,1),baby=('shut','flat',None,-.12,16,-.8))],'60')]
# ================================================================ MAN: his days
MN=CAST['man']; MN['stand']=dict(hR=(.18,-.80,.26),hL=(.18,-.80,.26),eR=(-.7,-.1,.8),eL=(-.7,-.1,.8)); MN['gait']=dict(step=.24,up=.10,sway=4,bob=1.3,arm=.28,out=.17)
hl=dict(hR=(.30,-.26,-.04),eR=(-.3,-.8,1),hL=(.44,-.44,-.20),eL=(-.3,-.8,1),lean=32,hpitch=18,dx=26,shift=(-2,0))
hug=dict(hR=(.36,-.34,-.40),hL=(.42,-.24,-.44),eR=(.1,-.5,1),eL=(.1,-.5,1))
def pat_(F,**k): sitdog(F,**k)
MN['rows']=[('Hauls the sled',[P_(p,hl,held=(sled,d),mouth=m,eye=e,brow=b) for p,d,m,e,b in zip(walk(20,MN),(0,0,1,2),('flat','oh','flat','grin'),('open','shut','open','open'),(1,1,1,0))],'10 10 10 10'),
 ('Stamps his feet warm',[P_(hug,yaw=66,bob=1.5,tilt=5,fL=(-.16,.24,.18),kL=(1,-.3,.2),pL=-34,mouth='grin',eye='shut',brow=1),P_(hug,yaw=66,bob=1.5,tilt=-5,fR=(-.16,.24,.18),kR=(1,-.3,.2),pR=-34,mouth='grin',eye='open',brow=1),P_(yaw=60,lean=8,hpitch=-6,eye='shut',mouth='oh',hR=(.44,-.14,-.10),hL=(.44,-.14,-.10),eR=(-.1,-.9,1),eL=(-.1,-.9,1),held=(lambda F:puff(F,F.P(8.5,-3.0,0)+VIEWI@V(6,1,6),1.1),))],'9 9 30'),
 ('Catches a snowflake',[P_(REST,yaw=60,hpitch=16,lean=-6,eye='wide',mouth='oh',hL=(.52,-.30,.20),eL=(-.4,-1,.5),gL='palm',held=(lambda F:flake(F,F.hc+V(0,8,0)+VIEWI@V(20,0,8)),)),
   P_(REST,yaw=60,hpitch=-8,lean=6,eye='open',brow=2,mouth='smile',hL=(.58,-.34,.10),eL=(-.4,-1,.5),gL='palm',held=(lambda F:flake(F,F.w[-1]+V(0,6.4,0)+VIEWI@V(3,0,4)),)),
   P_(REST,yaw=60,hpitch=-12,lean=8,eye='sad',brow=1,mouth='flat',hL=(.56,-.36,.08),eL=(-.4,-1,.5),gL='palm',held=(lambda F:art(F,F.w[-1]+V(0,4.6,0)+VIEWI@V(3,0,5),['.b.','bbb','bwb'],{'b':BLUEP,'w':WHT}),))],'24 40 40'),
 ('Good dog',[P_(REST,yaw=24,dx=-20,lean=36,hpitch=14,bob=-3,mouth='smile',fR=(-.10,0,.18),fL=(.16,0,.18),hR=(.66,-.62,-.04),eR=(-.4,-.4,1),hL=(.10,-.80,.20),held=(sitdog,38,0,(-.72,.14),'open',0)),P_(REST,yaw=24,dx=-20,lean=38,hpitch=16,bob=-3,eye='happy',mouth='laugh',fR=(-.10,0,.18),fL=(.16,0,.18),hR=(.76,-.44,-.02),eR=(-.4,-.4,1),hL=(.10,-.80,.20),held=(sitdog,39,0,(-.60,.34),'shut',1,3))],'16 16')]+FEEL()
SKYW=M('8fc0dc',gloss=.4)
# ================================================================ CHILD
CH_=CAST['child']; CH_['stand']=dict(hR=(.22,-.60,.72),hL=(.22,-.60,.72),eR=(-.6,-.1,1),eL=(-.6,-.1,1),tilt=0); CH_['gait']=dict(step=.34,up=.20,bob=1.4,sway=7,out=.16); CH_['holdw']=lambda i,s:dict(hR=(.10-.34*s,-.48,.72),hL=(.10+.34*s,-.48,.72),eR=(-.6,-.1,1),eL=(-.6,-.1,1),flap=.25*(abs(s)))
CH_['near']=dict(CH_['stand'])
OUT=dict(eR=(-.5,-.2,1),eL=(-.5,-.2,1)); ICE=Mat('6f9ec4 97c0dc bfe0ee e6f8fc ffffff',gloss=.3,bias=.12)
def inhand(F,h=1,r=3.4,up=2.6): snowball(F,F.w[h]+F.a[h]*2.0+V(0,up,0),r)
def heap(F,x=16,z=0): g=F.S.grp(); [F.S.ell(G_(F,x+a,1.0,z+q),F.Rp,(r,r*.62,r),SNOWM,2,g) for a,q,r in((0,0,7),(6,3,5),(-3,-7,5))]
def thrown(F):
    c=cam(F.w[1]); q=V(c[0]+30,c[1]+5,c[2]); snowball(F,VIEWI@q,3.4); [snowball(F,VIEWI@(q-V(6+4.4*i,-.6+.5*i*i-1.0*i,0)),1.5-.35*i) for i in range(3)]
def ice(F,x=0,r=31,puffs=0):
    F.S.ell(V(F.p.dx+x,-1.2,0),np.eye(3),(r,1.7,13),ICE)
    if puffs: [F.S.ell(V(F.p.dx+x+a,y,8),np.eye(3),V(1,1,1)*q,SNOWM) for a,y,q in((-22,4,2.4),(-27,8,1.6),(21,4,2.2),(27,7,1.5),(-19,10,1.3),(24,13,1.2))]
TWIG=M('5a3c28')
def snowman(F,head=1,at=None,k=1.0):
    """a small snow figure with a cap like the child's own. head 1 on, 0 fallen, 2 crooked"""
    S=F.S; c=((F.w[1]+F.w[-1])/2+F.Rp@V(1.5,5.0,0)) if at is None else at; q,u,v=(VIEWI@V(0,0,1),VIEWI@V(1,0,0),VIEWI@V(0,1,0)); S.ell(c,np.eye(3),V(5.4,5.0,5.4)*k,SNOWM); 
    for s in(1,-1): S.cone(c+u*4.4*s+v*1.5,c+u*10.0*s+v*5.6,.75,.6,TWIG); S.cone(c+u*8.2*s+v*4.2,c+u*8.0*s+v*7.4,.6,.5,TWIG)
    t=(c+v*8.2*k) if head==1 else (c+v*7.4*k+u*3.0*k) if head==2 else (c+u*13*k-v*9*k); S.ell(t,np.eye(3),V(4.1,3.9,4.1)*k,SNOWM); S.ell(t+v*2.9*k,np.eye(3),V(3.7,2.5,3.7)*k,WINEC); S.ell(t+v*1.7*k,np.eye(3),V(4.2,1.2,4.2)*k,LINING); S.ell(t+v*5.4*k,np.eye(3),V(1.5,1.4,1.5)*k,FURW); z=cam(t)+V(0,0,4.3*k)
    pixel(F,z+V(-1.6,.2,0),INK,0,True); pixel(F,z+V(1.4,.2,0),INK,0,True); S.cone(t+q*3.8*k-v*.6,t+q*4.6*k-v*1.0+u*1.8,.8,.35,M('d9772e'))
    for y in(1.0,-2.0): pixel(F,cam(c)+V(0,y,5.3*k),INK,0,True)
CH_['rows']=[('Throws a snowball',[P_(OUT,yaw=46,bob=-6,lean=22,hpitch=-6,mouth='grin',hR=(.80,-.60,.10),hL=(.80,-.60,.10),fR=(-.10,0,.24),fL=(.10,0,.24),held=[(heap,20),(lambda F:snowball(F,(F.w[1]+F.w[-1])/2+F.Rp@V(2,1,0),3.4),)]),
   P_(OUT,yaw=30,lean=-12,hpitch=4,mouth='grin',eye='glare',brow=-1,hR=(-.42,.66,.36),eR=(-.6,.2,1),hL=(.72,.10,.30),fR=(-.24,0,.16),fL=(.34,.16,.16),pL=20,held=(inhand,1)),
   P_(OUT,yaw=30,lean=16,mouth='laugh',eye='wince',hR=(.96,-.16,.34),eR=(-.3,-.3,1),gR='open',hL=(-.40,-.30,.62),fR=(-.36,.20,.16),pR=-50,fL=(.26,0,.16),held=(thrown,),flap=.3),
   P_(OUT,yaw=70,htilt=6,eye='side',brow=2,mouth='smirk',hR=(-.30,-.62,.52),hL=(-.30,-.62,.52),eR=(-.6,0,1),eL=(-.6,0,1))],'16 14 14 40'),
 ('Slides on the ice',[P_(OUT,yaw=38,lean=16,mouth='laugh',eye='open',hR=(.10,.02,.92),hL=(.10,.16,.92),fR=(.06,0,.10),fL=(-.72,.52,.16),pL=-60,kL=(.6,-1,.2),wind=tuple(ry(-16)@V(-9,1.5,0)),flap=.5,held=(ice,)),
   P_(OUT,yaw=58,lean=-20,tilt=-8,bob=1,mouth='oh',eye='wide',brow=2,hR=(.0,.55,.80),hL=(.0,-.06,.98),fR=(.70,.40,.34),pR=40,fL=(.10,0,.06),flap=.7,held=(ice,)),
   P_(OUT,yaw=44,lean=-20,bob=-12.5,hpitch=6,mouth='wobble',eye='wince',brow=1,hR=(-.10,-.62,.80),hL=(-.10,-.62,.80),fR=(.92,.60,.30),pR=66,kR=(.3,1,.3),fL=(.92,.66,.30),pL=66,kL=(.3,1,.3),cap=(10,7,.4),flap=.5,held=(ice,0,31,1)),
   P_(OUT,yaw=54,lean=-8,bob=-12.5,hpitch=10,mouth='laugh',eye='happy',hR=(.06,.62,.74),hL=(.06,.62,.74),fR=(.80,.16,.40),pR=50,kR=(.3,1,.3),fL=(.80,.16,.40),pL=50,kL=(.3,1,.3),cap=(-7,-7,0),held=(ice,))],'10 12 20 40'),
 ('Shows off a snow figure',[P_(OUT,yaw=66,lean=-6,hpitch=8,mouth='laugh',eye='happy',hR=(.50,.44,.06),hL=(.50,.44,.06),eR=(-.3,-.4,1),eL=(-.3,-.4,1),held=(lambda F:snowman(F,1,F.hc+V(0,20.5,0)+F.Rp@V(5,0,0)),)) if 0 else P_(OUT,yaw=62,lean=-4,mouth='laugh',eye='happy',hR=(.78,-.24,.0),hL=(.78,-.24,.10),gR='palm',gL='palm',held=(lambda F:snowman(F,1,(F.w[1]+F.w[-1])/2+VIEWI@V(17,5,6)),)),
   P_(OUT,yaw=62,lean=6,mouth='oh',eye='wide',brow=2,hR=(.78,-.24,.0),hL=(.78,-.24,.10),gR='palm',gL='palm',held=(lambda F:snowman(F,0,(F.w[1]+F.w[-1])/2+VIEWI@V(17,5,6)),))],'50 40'),
 ('Snow on the tongue',[P_(OUT,yaw=60,lean=-12,hpitch=26,eye='shut',mouth='laugh',hR=(-.20,-.30,.80),hL=(-.20,-.30,.80),held=(lambda F:[flake(F,F.hc+VIEWI@V(x,y,8),b) for x,y,b in((15,15,1),(27,2,0),(-16,20,0),(2,27,0),(-24,4,0),(30,22,0))] and None,))],'50'),
 ('Run',[P_(p,OUT,hR=(-.24,.06*s,.86),hL=(-.24,-.06*s,.86),flap=.5) for p,s in zip(RUN(14),(1,0,-1,0))],'6 6 6 6')]+[(n,[P_(p,OUT,h) for p in P],t) for (n,P,t),h in zip(FEEL(),(dict(hR=(.40,-.40,.40),hL=(.40,-.40,.40)),dict(hR=(.30,.10,.86),hL=(.30,.10,.86),flap=.9),dict(hR=(.20,-.72,.56),hL=(.20,-.72,.56),flap=-.35)))]
# ================================================================ ELDER
RIBF=M('b8501c'); FISHF=Mat('d8701c f09a30 fcbc48 ffd870 fff0b0',bias=.26); FISHF.pat=lambda l,loc,n,info:(l,[(np.abs(((loc[:,0]+30.6)/3.4%1)-.5)<.13,RIBF)])
def fishlamp(F,h=1,top=30,swing=0,side=None,foot=0):
    """the elder's lamp: a fat little fish, its skin stretched over ribs, with a candle inside, on a bent pole"""
    S=F.S; w=F.w[h]; s=side or (1 if cam(w)[0]>=cam(F.hc)[0] else -1); u=VIEWI@V(s,0,0); f=V(w[0],.8,w[2])+F.Rp@V(foot,0,0); t=V(w[0],top+w[1],w[2]); S.cone(f,t,1.15,1.05,WOOD); e=t+u*8.4+V(0,1.0,0); S.chain([t,t+u*2.6+V(0,3.4,0),e],[1.05,1.0,.8],WOOD,.4)
    a=math.radians(swing); c=e+u*math.sin(a)*9-V(0,9.6*math.cos(a),0); S.cone(e,c+V(0,4,0),.5,.5,LEA); z=VIEWI@V(0,0,1); R=frame(u,V(0,1,0)); g=S.grp(); S.ell(c,R,(6.9,5.4,4.6),FISHF)
    S.tri(c-u*5.4,c-u*11.0+V(0,4.6,0),c-u*9.0,.6,LINING,.3); S.tri(c-u*5.4,c-u*11.0-V(0,4.6,0),c-u*9.0,.6,LINING,.3); S.tri(c+u*2+V(0,4.4,0),c-u*3.4+V(0,4.2,0),c-u*3.6+V(0,7.8,0),.6,LINING,.3); S.tri(c+z*4.4-V(0,.6,0),c+z*4.8-u*3.4+V(0,.6,0),c+z*4.8-u*3.2-V(0,3.0,0),.5,LINING,.2)
    q=cam(c+u*4.2+V(0,1.2,0)); [pixel(F,V(q[0]+i,q[1]+j,q[2]+4.2),INK if (i,j)!=(0,0) else WHT,0,True) for i in(0,1) for j in(0,1)]; S.ell(c+u*7.0-V(0,.9,0),R,(.9,1.3,1.5),RIBF)
CUPM=M('8a5a78')
def cup(F,h=-1,st=2,k=0,up=2.4): c=F.w[h]+F.a[h]*1.0+V(0,up,0); S=F.S; S.cone(c-V(0,1.4,0),c+V(0,2.0,0),2.5,3.0,BONEW); S.add(5,[*(c+V(0,3.6,0)),1,0,0,0,0,1,2.7,.8,1.0],c+V(0,3,0),5,LINING); S.ell(c+V(0,3.6,0),np.eye(3),(2.4,.8,2.4),LEAD); steam(F,c+V(0,3.6,0),k,st) if st else None
EL=CAST['elder']; pl_=dict(hR=(.44,-.36,.34),eR=(-.6,-.4,.9)); cu_=dict(hL=(.46,-.46,.06),eL=(-.4,-.7,1)); both=P_(pl_,cu_,held=[(fishlamp,),(cup,)]); lamp1=P_(pl_,held=(fishlamp,))
EL['hold']=dict(both); EL['stand']=dict(both); EL['sidex']=.60; EL['gait']=dict(step=.17,up=.07,sway=3,lean=4,bob=.8,arm=.1); EL['holdw']=lambda i,s:dict(hR=(.44+(.08,.02,-.04,.02)[i],-.36+(0,.04,0,0)[i],.34),held=[(fishlamp,1,30,(7,0,-7,0)[i]),(cup,-1,2,i)])
bub=lambda r:(lambda F:(F.S.ell(F.P(9.6,-1.8,0)+VIEWI@V(r*1.25+1.5,-r*.55,r*.5),np.eye(3),V(1,1,1)*r,BUBM),pixel(F,cam(F.P(9.6,-1.8,0)+VIEWI@V(r*1.25+1.5,-r*.55,r*.5))+V(-r*.4,r*.4,r),WHT,0,True)) and None)
BUBM=Mat('7fb4d8 a8d4ec cdeaf6 eefaff',gloss=.4,bias=.2)
EL['rows']=[('Steam on the glasses',[P_(pl_,yaw=62,hpitch=-4,eye='shut',mouth='flat',hL=(.46,-.10,-.10),eL=(-.1,-.9,1),held=[(fishlamp,),(cup,-1,0)]),
   P_(pl_,yaw=62,fog='fog',eye='none',brow=2,mouth='flat',hL=(.46,-.34,-.06),eL=(-.3,-.7,1),held=[(fishlamp,),(cup,-1,3,1)]),
   P_(pl_,yaw=112,lean=6,fog='fog',eye='none',brow=2,mouth='talk',hL=(.60,-.36,.30),eL=(-.3,-.9,.7),held=[(fishlamp,),(cup,-1,2)]),
   P_(both,yaw=62,lean=-4,hpitch=4,eye='happy',mouth='laugh',blush=1)],'20 24 40 40'),
 ('Naps standing up',[P_(both,yaw=60,lean=4,hpitch=-6,eye='shut',mouth='flat',held=[(fishlamp,),(cup,-1,1)]),P_(pl_,yaw=60,lean=12,tilt=5,hpitch=-16,htilt=8,bob=-1.4,eye='shut',mouth='oh',hL=(.34,-.66,-.10),eL=(-.3,-.5,1),held=[(fishlamp,1,30,-6),(cup,-1,0),(bub(3.8),)]),
   P_(pl_,yaw=60,lean=-6,hpitch=4,bob=1,eye='wide',brow=2,mouth='talk',hL=(.50,-.16,.30),eL=(-.2,-1,.5),gL='finger',held=(fishlamp,1,30,10))],'30 60 40'),
 ('Points at the sky lights',[P_(pl_,yaw=58,lean=-6,hpitch=16,fog='sky',eye='none',brow=2,mouth='oh',hL=(.40,-.46,.10),eL=(-.4,-1,.5),held=(fishlamp,)),P_(pl_,yaw=58,lean=-8,hpitch=18,fog='sky',eye='none',brow=2,mouth='talk',hL=(.62,.58,.28),eL=(-.2,-.8,.7),gL='point',held=(fishlamp,)),P_(pl_,yaw=62,lean=-2,hpitch=6,eye='happy',mouth='smile',blush=1,hL=(.36,-.36,-.34),eL=(-.1,-.7,1),gL='open',held=(fishlamp,))],'24 40 40'),
 ('Snow was deeper then',[P_(pl_,yaw=62,mouth='talk',brow=2,hL=(.62,-.62,.30),eL=(-.4,-.2,1),gL='open',held=(fishlamp,)),P_(pl_,yaw=62,lean=-4,hpitch=8,bob=1.5,mouth='shout',eye='wide',brow=2,hL=(.34,.80,.40),eL=(-.2,-.5,1),gL='open',held=(fishlamp,))],'20 40')]+[('Laugh',[P_(p,lamp1,hL=p['hL'],eL=p['eL']) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],lamp1,hL=(.50,-.02,.42))],'40'),('Sad',[P_(sad()[0],both)],'60')]
for k,v in dict(mother='the baby is only a few pixels, so its face is simple',man='the rope is thin where it meets the sled',child='the arms hide against the coat from the side',elder='the braid is lost from behind').items(): CAST[k]['rough']=v
