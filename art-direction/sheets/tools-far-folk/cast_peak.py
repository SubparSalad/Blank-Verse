"""Everyday people of the MOUNTAIN place: pack-frame man with a hen on top, spinning grandmother, climbing youth."""
from far import *
CAST={}
# ---------------------------------------------------------------- one-pixel drawing, for things too small for the model
def flat(h,b=.6): return Mat(h+' '+h,bias=b)
INK=flat('221218'); WHT=flat('fffaf0'); BLUEP=flat('8fbfe0'); BLUED=flat('5f93bf'); REDP=flat('c8402c'); ORP=flat('f0952c')
def cam(p): return VIEW@np.asarray(p,float)
def pixel(F,p,m,z=0.0,exact=False):
    c=np.asarray(p,float) if exact else cam(p); q=V(math.floor(c[0])+.5,math.floor(c[1])+.5,c[2]+z); F.S.box(VIEWI@q,VIEWI,(.5,.5,.12),.02,m)
def art(F,p,rows,pal,z=0.0):
    c=cam(p); h=len(rows); w=max(map(len,rows)); x0=math.floor(c[0])-w//2; y0=math.floor(c[1])+h//2
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch in pal: pixel(F,V(x0+i+.5,y0-j+.5,c[2]),pal[ch],z,True)
# ---------------------------------------------------------------- the slate cape, lifted clear of the shoulders; it can also be thrown back
def gown24(m,L=.80,flare=7,fold=8,depth=.16,fringe=None,fl=2.8,y=.75,step=2,a=None,lift=0,sway=1.0):
    """skirt(), with a fringe and an optional opening: a=(from,to) degrees"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*y,0); a0,a1=a or(-180,180); G=tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.86+lift,max(b.pz,b.be[2])*.92+lift,(b.hip+F.yw*y)*L,flare*F.p.flare,m,a0,a1,cols=25,fold=fold,depth=depth,sway=sway)
        if fringe: hang(F,G,fringe,fl,step)
    return go
def cape(cols=None,rows=3,n=10,L=8.0,k=1.0,rim=None,seed=3,up=1.8,keep=None,under=True,drop=1.0):
    def go(F):
        cc=cols or SLA; b,S=F.b,F.S; r=np.random.default_rng(seed); W_=[r.integers(0,len(cc),40) for _ in range(rows+1)]; lb=b.limb; keep_=F.p.get('capekeep') or keep; w=A(*F.p.wind)*.05
        if under: S.ell(F.C(-.4,b.tl*.98,0),F.Rc,(b.ch[0]*1.08,4.2+lb,b.sw+3.9*lb),cc[-1],2)
        for i in range(rows-1,-1,-1):
            t=i/max(1,rows-1); X=(4.2+(b.ch[0]-2.0)*t**.7)*k+1.0; Z=(5.0+(b.sw+4.6*lb-5.0)*t**.75)*k; m_=n+i*2
            for j in range(m_):
                a=2*math.pi*(j+.5*(i%2))/m_; o=V(math.cos(a),0,math.sin(a))
                if keep_ and not keep_(o[0],o[2]): continue
                yy=b.tl+up*(1-.55*abs(o[0]))+(4.6*lb+1.2)-(4.6*lb+3.4)*t**1.5*k*drop-(1-t*.5)*3.2*max(0,o[0]); no=nrm(V(o[0]*Z,0,o[2]*X)); sl=math.radians(24+44*t); dn=nrm(no*math.cos(sl)-V(0,math.sin(sl),0)); nn=nrm(no*math.sin(sl)+V(0,math.cos(sl),0)); q=F.C(o[0]*X-.5,yy,o[2]*Z)+w*(i+1)*.5; R=F.Rc@frame(dn,nn); wd=math.pi*(X+Z)/m_*.54
                S.box(q+R[:,0]*L*.12*k,R,V(L*.42*k,.6,wd),.45,cc[W_[i][j%40]],0)
        if rim: S.add(5,[*(F.nb+F.Rc@V(.2,.2,0)),*F.Rc[:,0],*F.Rc[:,2],4.9*b.hs,1.8,1.0],F.nb,10,rim)
    return go
def roof(S,o,R0,h,m,trim,H,W_,L,knob,line=None):
    """the folded felt roof: o is the middle of the eaves"""
    P=lambda x,q,z:o+R0@(V(x,q,z)*h); s=math.hypot(H,W_)*.5; an=math.degrees(math.atan2(H,W_))
    for k in(1,-1):
        c=P(0,H*.5,W_*.5*k); S.box(c,R0@rx(an*k),V(L,.8,s+.4)*h,.5,line or m); e=P(0,.1,W_*k*.99); S.cone(e-R0@V(L-.4,0,0)*h,e+R0@V(L-.4,0,0)*h,1.0*h,1.0*h,trim)
    [S.cone(P(q,H+.1,0),P(q,.2,W_*k*.97),.95*h,.95*h,trim) for q in(-L,L) for k in(1,-1)]
    a,b=P(-L-.4,H+.2,0),P(L+.4,H+.2,0); S.cone(a,b,1.25*h,1.25*h,trim)
    A_,B_=cam(a),cam(b); near=[a if A_[2]>B_[2] else b] if abs(A_[0]-B_[0])<5 else(a,b)
    for q in near: S.ell(q,R0,V(1.9,1.9,1.9)*h,knob)
def house(m,trim=RUSTY,H=8.6,W_=9.6,L=8.6,line=None,y=4.4,knob=LICH,inner=None):
    """the gable hat. pose hatt=(tilt back, tilt aside, lift)"""
    def go(F):
        h=F.b.hs; a_,b_,u=(tuple(F.p.get('hatt') or (0,0,0))+(0,))[:3]; R0=F.Rh@rz(a_)@rx(b_); o=F.hc+R0@(V(-.6,y+u,0)*h); F.S.ell(F.hc+R0@(V(-1.2,3.2+u,0)*h),R0,V(7.5,6.6,7.2)*h,inner or trim); roof(F.S,o,R0,h,m,trim,H,W_,L,knob,line)
    return go
HENW=Mat('8a7264 c4ac96 ecdcc6 fbf4e6 fffdf6',bias=.08); COMB=M('c03a2c')
def hen(F,c,look=(.9,.0),k=1.0,eye='open',flap=0):
    """a fat hen, drawn to face a side of the picture"""
    S=F.S; s=1 if look[0]>=0 else -1; u=VIEWI@V(s,0,0); z=VIEWI@V(0,0,1); R=frame(u,V(0,1,0)); f=lambda x,y,q=0:c+u*x*k+V(0,y*k,0)+z*q*k; g=S.grp(); S.ell(f(0,3.6),R,V(6.2,4.8,4.8)*k,HENW,2,g); S.ell(f(-5.2,6.6),R@rz(-40),V(3.6,2.0,2.4)*k,HENW,2,g); S.ell(f(4.2,6.8),R,V(2.6,4.0,2.6)*k,HENW,2,g)
    h=f(5.2+max(0,-look[1])*3.4,10.6+look[1]*(4 if look[1]>0 else 6)); S.ell(h,R,V(2.7,2.6,2.5)*k,HENW); S.cone(h+u*2.2*k-V(0,.2,0),h+u*4.8*k-V(0,.8+0*k,0),1.1*k,.4*k,LICH); [S.ell(h+u*x*k+V(0,y*k,0),R,V(1.2,1.4,.9)*k,COMB) for x,y in((-.9,2.9),(.7,3.2))]; S.ell(h+u*2.0*k-V(0,2.4*k,0),R,V(.9,1.3,.9)*k,COMB)
    q=cam(h+u*.9*k+V(0,.5,0)); pixel(F,V(q[0],q[1],q[2]+2.9*k),INK,0,True); (pixel(F,V(q[0]-s,q[1],q[2]+2.9*k),INK,0,True) if eye=='shut' else None)
    if flap: S.ell(f(-1.0,6.0+flap,4.0),R@rz(-30*flap*.3),V(4.2,2.2,1.2)*k,M('c9a884'))
    else: S.ell(f(-.8,4.0,3.8),R@rz(-12),V(3.8,2.3,1.4)*k,M('c9a884'))
# ================================================================ MOUNTAIN MAN
ROPEY=Mat('5a3f1c 8c6830 bc9448 e0bf74'); LOADB=C_(RUSTY,(lambda u,w:0*u>1,RUSTY)); BLANKT=M('6f7d46'); SACKT=Mat('5f4c3a 94795a c4a67c e2cda2 f6e8c6',bias=.05)
def load(F,o,R,look=(.9,0),eye='open',flap=0,peck=0,henon=1):
    """the pack-frame and everything on it. o: foot of the frame, R: its forward, up and side"""
    S=F.S; f=lambda x,y,z:o+R@V(x,y,z)
    for k in(1,-1): S.chain([f(0,-1,9.2*k),f(0,46,9.2*k),f(1.0,51,8.4*k)],[1.35,1.3,1.1],WOODL,.2); S.cone(f(0,1.5,8.2*k),f(-11,1.5,8.2*k),1.2,1.1,WOODL); S.cone(f(-10.5,1.5,8.2*k),f(0,10,8.6*k),.8,.8,WOOD)
    for y in(1.5,20,44): S.cone(f(0,y,9.2),f(0,y,-9.2),1.1,1.1,WOODL)
    g=S.grp(); S.ell(f(-6.4,9.0,0),R,(6.6,7.4,11.4),SACKT,2,g); [S.ell(f(-6.4,12.4,7.0*k),R,(4.6,4.6,4.4),SACKT,2,g) for k in(1,-1)]
    S.cone(f(-6.2,21.2,17.0),f(-6.2,21.2,-17.0),5.7,5.7,BLANKT); [S.ring(f(-6.2,21.2,z),frame(R[:,0],R[:,1]),5.5,.95,LICH) for z in(15.0,11.6,-11.6,-15.0)]; [S.ell(f(-6.2,21.2,22.6*k),R,(2.6,2.6,.8),LICH) for k in(1,-1)]
    drum(S,f(-6.0,27.4,0),R,4.6,8.4,8.4,CHEESE,2); drum(S,f(-6.4,32.2,0),R,4.2,7.2,7.2,CHEESE,2)
    for k in(1,-1): S.chain([f(.6,2,4.6*k),f(-13.4,8,4.8*k),f(-12.2,22,4.4*k),f(-14.4,30,3.4*k),f(-13.6,40,3.4*k),f(.4,44,3.8*k)],[.7]*6,ROPEY,.2)
    S.box(f(-6.2,39.6,0),R,(6.4,3.0,8.4),.5,WOODL); S.box(f(-6.2,39.6,0),R,(6.7,.8,8.7),.3,WOOD); q=f(-4.6,8.0,15.4); S.ell(q,F.Rp,(3.9,3.5,3.9),IRON); S.cone(q+V(0,2.8,0),q+V(0,3.8,0),3.6,3.2,IRON); S.chain([q+F.Rp@V(3.2,3,0),q+V(0,7.6,0),q+F.Rp@V(-3.2,3,0)],[.55]*3,IRON,.1)
    c=f(-6.0,42.6,0); drum(S,c,R,3.6,5.6,7.2,CRUST,2); S.add(5,[*(c+R[:,1]*3.8),*R[:,0],*R[:,2],6.9,1.2,1.0],c,10,ROPEY)
    if henon: hen(F,c+R[:,1]*2.6+(VIEWI@V(peck*8*(1 if look[0]>0 else -1),peck*4.0,peck*22) if peck else 0),look,1.12,eye,flap)
def packon(F):
    if F.p.get('nopack'): return
    b=F.b; R=F.Rc@rz(3); o=F.C(-b.ch[0]-4.6,-6.5,0); a=F.p.get('hen') or ((1 if math.cos(math.radians(F.p.yaw))>-.1 else -1)*.9,0,'open',0,0); load(F,o,R,(a[0],a[1]),a[2],a[3],a[4])
    for k in(1,-1): F.S.chain([o+R@V(.8,30,5.2*k),F.C(-1,b.tl+6.6*b.limb,5.4*k),F.C(b.ch[0]*.98+2.6,b.tl*.86,6.4*k),F.C(b.ch[0]*.95+2.0,b.tl*.42,7.6*k),F.C(0,b.tl*.24,b.be[2]*1.02*k)],[1.25]*5,RUSTY,.3)
KILT=C_(MOSSG,(contour(4.0,.15),LICH),(band(.90,1.1),RUSTY))
CAST['mountain_man']=person('Mountain man','stout','tan',h_under(3.8,az=(-108,108)),'5a3a24',title='the echo always gets the last word',trunk=T_(FELT,(tcontour(4.8,.13),MOSSD)),seat=MOSSG,colour=(92,104,58),bodyx=dict(hip=32,be=(9.0,8.6,9.6)),
  legs=dict(m=MOSSD,shoe='boot',boot=LEAD,cuff=RUSTY),arms=dict(kind='long',m=FELT,cuff=RUSTY),hat=house(FELT,RUSTY,line=felt(FELT,MOSSD,n=1.7,t=.15)),beard=beard(4.6,1.05),face=dict(nose='bulb',fat=.6,blush=1,eye=(70,90,60),thick=1),
  extras=[gown(KILT,L=.60,flare=3,fold=4,depth=.05),cape(rim=RUSTY),legwraps(RUSTY,LICH),belt(LEAD,3.0,1.6,buckle=IRON),packon])
# ================================================================ MOUNTAIN GRANDMOTHER
WOOLW=Mat('8c7a70 b8a698 d8cab8 eee4d2 fbf6ea',bias=.02); RUSTD=M('7a3a22'); THREAD=flat('fff6e0',.5)
def buns(F):
    h=F.b.hs; cap(F,.98); F.S.ell(F.P(-3.6,-3.6,0),F.Rh,V(5.0,7.0,6.4)*h,F.hairm,2.5,F.S.p[-1][1]); bangs(F,'part',.8)
    for k in(1,-1): g=F.S.grp(); F.S.ell(F.P(-1.6,-3.4,7.6*k),F.Rh,V(3.2,3.4,3.0)*h,F.hairm,.6,g); F.S.ell(F.P(-1.0,-4.6,8.6*k),F.Rh,V(2.2,2.2,2.0)*h,F.hairm,.4,g)
def wool(F,c,k=1.0,n=11):
    g=F.S.grp()
    for i in range(n): a=i*2.4; r=0 if i==0 else 2.9; F.S.ell(c+(F.Rp@V(math.cos(a)*r,0,math.sin(a)*r)+V(0,(i%4-1.5)*2.5,0))*k,np.eye(3),V(1,1,1)*3.1*k,WOOLW)
def distaff(F):
    """a stick in the belt with a cloud of wool on top, on her far side"""
    if F.p.get('nodist'): return
    b=F.b; q=1 if math.cos(math.radians(F.p.yaw))>.8 else -1; a=F.W(-b.be[0]*.5,-1.0,(b.pz+2.6)*q); t=F.C(-7.0,b.tl+8.0,-b.sw-9.0) if q<0 else F.C(-9.5,b.tl+9.5,b.sw+5.0); F.S.cone(a,t,1.0,.9,WOODL); wool(F,t-V(0,1.0,0),1.2); F.S.cone(t-V(0,6.6,0),t-V(0,5.2,0),3.0,3.0,RUSTY); F.woolat=t-V(0,4,0)
def spindle(F,h=1,L=13,dx=0,spin=0):
    """thread from the wool to the hand, and the spindle turning below it"""
    S=F.S; w=F.w[h]; e=w+VIEWI@V(dx,-L,1); thread(F,F.woolat+F.Rp@V(2,-3,2),w,16 if math.cos(math.radians(F.p.yaw))>.8 else 0) if hasattr(F,'woolat') else None
    thread(F,w,e,2); S.cone(e+V(0,1.6,0),e-V(0,8.0,0),.8,.6,WOOD); g=S.grp(); S.ell(e-V(0,2.6,0),np.eye(3),(2.7,3.0,2.7),WOOLW,.5,g); S.cone(e-V(0,5.4,0),e-V(0,6.6,0),3.2,3.2,RUSTY); a=math.radians(spin); q=cam(e-V(0,6.0,0))+V(2.6*math.cos(a),0,3.4); pixel(F,q,ORP,0,True)
def thread(F,a,b,z=0):
    a,b=cam(a),cam(b); n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))+1; done=set()
    for i in range(n+1):
        q=a+(b-a)*i/n+V(0,0,z); k=(math.floor(q[0]),math.floor(q[1]))
        if k not in done: done.add(k); pixel(F,q,THREAD,0,True)
CAST['grandmother']=person('Mountain grandmother','gran','olive',buns,'e4ddd6',title='the weather does as it is told',trunk=T_(MOSSG,(lambda x,y,z:(x>0)&(np.abs(z)<1.3),LICH)),seat=MOSSG,colour=(158,78,42),hairm=SNOW,browm=SNOW,bodyx=dict(hip=24,tl=17.5,hunch=14,hs=1.16),
  legs=dict(kind='stocking',m=RUSTD,shoe='boot',boot=LEAD,cuff=LICH),arms=dict(kind='long',m=MOSSG,cuff=RUSTY),hat=house(RUSTY,MOSSG,H=11.5,W_=8.4,L=6.6,line=felt(RUSTY,CREAM,n=1.5,t=.15),y=3.8,inner=RUSTD),face=dict(nose='hook',age=1,eye=(88,70,40),blush=1,fat=.5),
  extras=[gown24(C_(MOSSG,(contour(3.4,.16),LICH)),L=.80,flare=8.0,fold=5,depth=.05),gown24(C_(RUSTY,(contour(2.6,.17,2),CREAM),(band(.88,1.1),RUSTD)),L=.52,flare=7.4,fold=5,depth=.05,lift=1.4),cape(rows=2,n=9,L=7.4,k=.98,rim=RUSTY,up=1.4),belt(LEAD,3.4,1.4),distaff])
# ================================================================ MOUNTAIN YOUTH
LICHD=M('7d6d26'); PINEW=M('5f6b3c'); TILES=[M('5d6672'),M('707a80'),M('4a525e')]
def tunic(m,L=.30,flare=3.4,fold=5,depth=.06,y=.75,rows=5,cols=33):
    """a short skirt that lies over the thighs instead of standing out like a plate"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*y,0); R=F.Rp; H=b.hip*L+F.yw*y; X,Z=b.be[0]*.86,max(b.pz,b.be[2])*.92; G=np.zeros((rows,cols,3)); w=A(*F.p.wind); rk=6.7*b.limb
        for q in(1,-1):
            hp=F.o+R@V(0,0,b.pz*.62*q); d=F.kn[q]-hp
            if d[1]>-14: F.S.cone(hp+d*.25,hp+d*.86,6.0*b.limb,5.6*b.limb,LICH,1)
        for j,a in enumerate(np.linspace(-math.pi,math.pi,cols)):
            out=R@nrm(V(math.cos(a),0,math.sin(a))); root=o+R@V(X*math.cos(a),0,Z*math.sin(a)); r0=np.linalg.norm(root-o)
            for i in range(rows):
                t=i/(rows-1); e=flare*t**.9+(r0+flare)*depth*(math.sin(fold*a+.6)+.35*math.sin(fold*2.3*a+1.7))*t**.7; yy=o[1]-H*t; lift=0
                for q in(1,-1):
                    hp=F.o+R@V(0,0,b.pz*.62*q); d=F.kn[q]-hp; f=min(1,max(0,(hp[1]-yy)/max(2.5,-d[1]))) if d[1]<0 else 1; e=max(e,(np.dot((hp+d*f-o)*[1,0,1],out)+rk-r0)*min(1,t*2.2) if t>0 else 0)
                    if d[1]>-14: lift=max(lift,max(0,np.dot(nrm(d*[1,0,1]),out))**2*(14+d[1])*.55*t)
                ww=w*.5*t**1.5; G[i,j]=root+out*e+V(0,-H*t+lift,0)+ww-out*min(0,np.dot(ww,out))
        F.S.cloth(G,.55,m,.45)
    return go
ROPED=Mat('4a3a28 6e583e 927852 b0966c c8b084'); ROPEP=Mat('7a5c3a b89a66 e4d2a0 f8ecc8 fffae0',bias=.08)
def coil(F):
    """a coil of climbing rope over one shoulder and across the chest"""
    if F.p.get('nocoil'): return
    b,S=F.b,F.S; a=F.C(0,b.tl+3.2,-b.sw*.62); c=F.C(0,-1.0,b.sw*.95+1.4); Y=nrm(a-c); L=np.linalg.norm(a-c)/2+.6; X=nrm(F.Rc[:,0]-Y*np.dot(F.Rc[:,0],Y)); N=np.cross(X,Y); dp=b.ch[0]+2.3
    for i in(-1,0,1): S.add(5,[*((a+c)/2+N*i*2.3),*X,*Y,L-abs(i)*.5,1.25,dp/L],(a+c)/2,L+5,ROPEP if i else ROPED)
    q=c+Y*4.6; S.cone(q+N*3.2+X*dp*.72,q-N*3.2+X*dp*.72,1.5,1.5,RUSTY)
CAST['youth']=person('Mountain youth','lean','fair',h_braid('mess',9,RUSTY),'5a2c1e',title='the bridge is only for goats and visitors',trunk=T_(LICH,(vneck(21,6,.6),CREAM),(lambda x,y,z:(x>0)&(np.abs(z)<.5)&(y>4),LICHD)),seat=LICH,colour=(150,132,40),bodyx=dict(hunch=0,sw=6.9,tl=20.5,hip=38,bust=.85,limb=.82,ch=(5.0,7.2,6.4),be=(4.4,6.8,5.4),pz=6.2,hs=1.09,neck=6.6),
  legs=dict(m=PINEW,shoe='boot',boot=LEA,cuff=CREAM,tuck=1),arms=dict(kind='rolled',m=CREAM,cuff=CREAM,wrap=RUSTY),hat=headband(CREAM,y=1.9,w=1.3),face=dict(nose='small',lash=1,eye=(70,110,80),blush=1),
  extras=[tunic(C_(LICH,(contour(1.6,.20),LICHD),(band(.86,1.1),RUSTY)),L=.33),belt(LEA,3.2,1.5,buckle=IRON),legwraps(RUSTY,CREAM,3),cape(TILES,rows=3,n=9,L=7.6,k=1.0,rim=RUSTY,keep=lambda x,z:x<-.12 or (z<-.45 and x<.75),under=False,up=1.4,drop=1.35),coil])

# ================================================================ what they do
def arcs(F,p,n=2,back=0,m=None):
    """a call going out over the valley, or coming back"""
    c=cam(p); s=-1 if back else 1
    for i in range(n):
        r=5+5.5*i; done=set()
        for a in np.linspace(-.8,.8,40):
            x=c[0]+math.cos(a)*r if not back else c[0]+18-math.cos(a)*r; y=c[1]+math.sin(a)*r; k=(math.floor(x),math.floor(y))
            if k not in done: done.add(k); pixel(F,V(x,y,c[2]+3),m or WHT,0,True)
def ground(F,x=-30,z=0,look=(.9,0),eye='open',flap=0,peck=0,lean=0,henon=1): load(F,G_(F,x,2.4,z),F.Rp@rz(lean),look,eye,flap,peck,henon)
def hathand(F,h=1): w=F.w[h]; roof(F.S,w+V(0,-7.4,0)+F.Rp@V(1,0,1.5),F.Rp@rz(-8),1.0,FELT,RUSTY,8.0,8.8,8.2,LICH,felt(FELT,MOSSD,n=1.7,t=.15))
def crumb(F,h=1): F.S.ell(F.w[h]+V(0,3.4,0),np.eye(3),(2.1,1.8,2.1),CRUST)
MM=CAST['mountain_man']; ST=dict(hR=(.40,-.46,.10),hL=(.40,-.46,.10),eR=(-.3,-.6,1),eL=(-.3,-.6,1)); MM['stand']=dict(ST,lean=5); MM['gait']=dict(step=.24,up=.10,lean=11,sway=3,bob=1.3); MM['holdw']=lambda i,s:dict(ST)
MM['talk']=[P_(REST,yaw=62,lean=5,mouth=m,hR=ST['hR'],eR=ST['eR'],hL=h,eL=(-.5,-1,.35),gL=g,**k) for m,h,g,k in(('talk',(.62,-.30,.34),'palm',{}),('smile',(.60,-.14,.46),'palm',dict(htilt=5)),('talk',(.56,-.48,.24),'fist',dict(hpitch=-4)))]
off=dict(nopack=1)
MM['rows']=[('Sets down his load',[P_(ST,yaw=34,dx=8,lean=22,bob=-5,hpitch=6,brow=1,eye='wince',mouth='flat',fR=(.22,0,.24),fL=(-.18,0,.20),hen=(.9,.0,'open',0,0)),
   P_(off,yaw=30,dx=14,lean=-13,hpitch=4,bob=-5,brow=1,eye='shut',mouth='oh',fR=(.24,0,.22),fL=(.08,0,.20),hR=(-.40,-.46,.30),hL=(-.40,-.46,.30),eR=(-.6,-.3,1),eL=(-.6,-.3,1),held=(ground,-23,0,(.9,.1),'open',3,0,-7)),
   P_(off,yaw=52,dx=18,bare=1,lean=-4,hpitch=6,eye='shut',mouth='oh',hL=(.26,.30,-.04),eL=(.1,.1,1),hR=(.20,-.70,.36),held=[(ground,-40,0,(.9,0)),(hathand,1)]),
   P_(off,yaw=52,dx=18,lean=-12,htilt=-4,eye='happy',mouth='smile',hR=(-.62,-.06,.34),eR=(-.3,-.8,1),hL=HIPS['hL'],eL=HIPS['eL'],fR=(.0,0,.18),fL=(.26,0,.10),held=(ground,-34,0,(.9,-.06),'shut'))],'20 14 40 40'),
 ('Calls across the valley',[P_(off,HIPS,yaw=56,lean=-12,hpitch=14,bob=1,eye='shut',mouth='flat'),
   P_(off,yaw=48,lean=15,hpitch=10,eye='shut',mouth='shout',hL=(.46,-.02,.34),eL=(-.1,-.8,1),gL='open',hR=(-.04,-.66,.22),eR=(-.4,0,1),fR=(-.12,0,.2),fL=(.18,0,.2),held=(lambda F:arcs(F,F.P(13,-2,0)+VIEWI@V(9,1,0)),)),
   P_(off,yaw=54,lean=14,htilt=9,hyaw=8,eye='side',brow=2,mouth='flat',hR=(.10,.30,.52),eR=(-.2,-.4,1),gR='open',hL=HIPS['hL'],eL=HIPS['eL'],fR=(-.10,0,.2),fL=(.16,0,.2)),
   P_(off,yaw=56,lean=-18,hpitch=6,eye='wide',brow=2,mouth='oh',hatt=(16,0,3.0),hR=(.10,.10,.80),hL=(.10,.10,.80),eR=(-.1,-.4,1),eL=(-.1,-.4,1),gR='open',gL='open',fR=(-.14,0,.2),fL=(.24,.12,.2),pL=20,held=(lambda F:arcs(F,F.P(13,-2,0)+VIEWI@V(16,1,0),2,1),))],'20 24 50 30'),
 ('The hen has views',[P_(ST,yaw=62,lean=5,hpitch=4,eye='side',brow=1,mouth='flat',hen=(.9,-.5,'open',0,1)),
   P_(ST,yaw=62,lean=2,hyaw=-10,eye='happy',mouth='smile',hR=(-.10,.80,.50),eR=(-.3,-.2,1),gR='palm',hen=(-.9,-.2,'open',0,.1),held=(crumb,1)),
   P_(ST,yaw=62,lean=7,hpitch=-6,eye='shut',mouth='smile',blush=1,hen=(.9,-.7,'shut',0,.55))],'20 24 50')]+[(n,[P_(p,h,hen=q) for p,q in zip(P,Q)],t) for (n,P,t),h,Q in zip(FEEL(),({},{},dict(hatt=(12,0,.6),hpitch=-13)),(((.9,.2,'open',4,0),(.9,0,'open',0,0)),((.9,.4,'open',6,0),),((.9,-.6,'open',0,0),)))]
# ---------------------------------------------------------------- grandmother
CLOUD=Mat('565a72 747a92 959cb0 b8bfcc dde2e8 f6f8f8',bias=-.10,gain=.92)
def cloud(F,x,y,k=1.0,rain=0,s=0):
    """one small cloud, where the viewer sees it: x across, y up from the ground"""
    c=VIEWI@V(x,0,-4)+V(0,y,0); S=F.S; n0=len(S.p)
    for a,b_,r in((0,0,7.6),(-9,-1.6,5.8),(9.5,-1.4,6.0),(-3.6,4.4,5.6),(5.0,4.0,5.0),(-15,-3.0,3.8),(15.5,-3.0,3.6)): F.S.ell(c+VIEWI@V(a,b_,0)*k,np.eye(3),V(r,r*.80,r*.8)*k,CLOUD,1.0)
    for n in('p','m','lay','info'): L=getattr(S,n); setattr(S,n,L[n0:]+L[:n0])   # the shader only lights the first 512 pieces
    q=cam(c)
    for i in range(rain): X=q[0]+((i*7+s*3)%27-13)*k; Y=q[1]-9*k-((i*11+s*5)%31)*.8; [pixel(F,V(X,Y-j,q[2]+16),BLUEP if j<2 else BLUED,0,True) for j in range(3)]
def wedge(F,h=1,up=2.4):
    c=F.w[h]+F.a[h]*2.0+V(0,up,0); F.S.plate(c,frame(F.Rp[:,0],F.Rp[:,2]),[(-3.6,-3.0),(4.6,0),(-3.6,3.0)],1.7,.5,CHEESE)
def wheel(F,h=-1): c=F.w[h]+F.Rp@V(1.0,2.6,1.0); S=F.S; drum(S,c-V(0,.4,0),F.Rp,4.4,6.6,6.6,CHEESE,2); S.plate(c+F.Rp@V(4.6,2.2,1.4),frame(F.Rp[:,0],F.Rp[:,2]),[(-4.4,0),(3.4,-3.0),(3.4,3.0)],2.4,.3,M('b87d22'))
GM=CAST['grandmother']; sp_=dict(hL=(.46,-.36,.30),eL=(-.5,-.4,1),held=(spindle,-1,6)); GM['stand']=dict(sp_,hR=(.00,-.60,.24),eR=(-.4,0,1)); GM['hold']=dict(sp_); GM['gait']=dict(step=.24,up=.11,sway=6,lean=4,arm=.24,bob=1.0); GM['near']=dict(hR=(.00,-.60,.24),eR=(-.4,0,1))
GM['talk']=[P_(sp_,yaw=62,mouth=m,hR=h,eR=(-.5,-.6,1),gR=g,**k) for m,h,g,k in(('talk',(.34,-.44,.46),'palm',{}),('flat',(.30,-.30,.56),'palm',dict(htilt=5,brow=2)),('talk',(.36,-.30,.40),'finger',dict(hpitch=-4)))]
free=dict(nodist=0)
GM['rows']=[('Spins as she walks',[P_(p,hL=h,eL=(-.3,-.8,1),hR=r,eR=(-.4,-.6,1),mouth=m,eye=e,held=(spindle,-1,L,0,a)) for p,h,r,L,m,e,a in zip(walk(28,GM),((.80,-.16,.20),(.80,-.06,.20),(.80,-.16,.20),(.72,-.30,.20)),((.30,-.42,.30),(.38,-.30,.24),(.30,-.42,.30),(.26,-.52,.30)),(11,16,20,7),('flat','smile','oh','smile'),('open','open','shut','happy'),(0,90,180,270))],'10 10 10 10'),
 ('Scolds a cloud',[P_(yaw=62,hpitch=14,lean=-3,eye='open',brow=3,mouth='flat',hR=(.34,-.24,.56),eR=(-.4,-.8,.8),gR='palm',hL=(-.02,-.60,.22),eL=(-.4,0,1),held=(cloud,6,108,1.0,11,0)),
   P_(yaw=56,hpitch=16,lean=-7,bob=1.5,eye='glare',brow=-1,mouth='shout',hR=(.10,.52,.84),eR=(-.2,-.2,1),gR='finger',hL=(-.02,-.60,.22),eL=(-.4,0,1),held=(cloud,8,109,1.0,6,1)),
   P_(yaw=48,hpitch=8,lean=8,eye='glare',brow=-1,mouth='talk',hR=(-.02,-.60,.24),eR=(-.4,0,1),hL=(.86,.24,.20),eL=(-.3,-1,.5),gL='point',held=(cloud,46,108,.62,2,2)),
   P_(REST,yaw=66,lean=-4,hpitch=6,eye='shut',brow=2,mouth='smile',hR=HIPS['hR'],eR=HIPS['eR'],hL=HIPS['hL'],eL=HIPS['eL'])],'24 24 24 40'),
 ('Shares her cheese',[P_(yaw=58,lean=3,eye='open',mouth='smile',hR=(.42,-.56,.16),eR=(-.4,-.4,1),gR='palm',hL=(.56,-.10,.26),eL=(-.4,-.8,.8),held=[(wheel,1),(wedge,-1)]),
   P_(yaw=58,lean=13,bob=.6,eye='happy',mouth='smile',blush=1,hR=(.36,-.60,.20),eR=(-.4,-.2,1),gR='palm',hL=(1.0,-.04,.20),eL=(-.4,-.8,.8),gL='palm',held=[(wheel,1),(wedge,-1)]),
   P_(yaw=58,lean=9,eye='glare',brow=3,mouth='talk',hR=(.36,-.60,.20),eR=(-.4,-.2,1),gR='palm',hL=(.84,.26,.34),eL=(-.4,-.8,.8),gL='palm',held=[(wheel,1),(wedge,-1)])],'20 40 30')]+[('Laugh',[P_(p) for p in laugh()],'8 8'),('Surprise',shock(hatt=(8,0,2)),'40'),('Sad',[P_(sad()[0],sp_)],'60'),
 ('You are too thin',[P_(yaw=54,lean=14,htilt=8,hpitch=4,eye='side',brow=3,mouth='flat',hR=(.00,-.60,.24),eR=(-.4,0,1),hL=(.92,-.12,.16),eL=(-.4,-.8,.8),gL='point')],'50')]
# ---------------------------------------------------------------- youth
STONEM=M('7d8288'); STONED=M('5c626c'); STONEH=20
def stone(F,x,h=14,r=11.5,seed=1):
    """a standing stone with a mossy cap, where the viewer sees it"""
    S=F.S; g=S.grp(); rr=np.random.default_rng(seed); c=V(x,0,-1)
    for i in range(3): S.ell(c+V(rr.uniform(-1,1),h*(.16+.30*i),0),np.eye(3),(r*(1.06-.10*i),h*.34,r*.8*(1.05-.1*i)),STONEM,2.0,g)
    S.ell(c+V(0,h-1.6,0),np.eye(3),(r*.84,1.9,r*.66),MOSSG); S.ell(c+V(-r*.55,h-3.4,r*.40),np.eye(3),(2.8,2.6,1.6),MOSSG)
def pillar(F,x,h=24,r=7.5):
    """a tall marker of three flat stones, wider at the foot"""
    S=F.S; y=0
    for i,(rr,hh,dx) in enumerate(((1.45,.40,.0),(1.18,.34,1.0),(.98,.26,-.8))): t=h*hh; S.box(V(x+dx,y+t/2,-1),ry(12-14*i),(r*rr,t/2,r*rr*.8),2.4,STONEM); y+=t
    S.ell(V(x-3.0,h-1.2,r*.62),np.eye(3),(3.0,1.8,1.8),MOSSG); S.ell(V(x+5.5,h*.38,r*.95),np.eye(3),(3.4,1.6,1.6),MOSSG)
def stones(F,*a): [stone(F,*q) for q in a]
def on(h,x,**k):
    """stand the pose on top of a stone h high at x"""
    q=P_(REST,k); q['dx']=x; q['bob']=q.get('bob',0)+h; q['fR']=(q['fR'][0],q['fR'][1]+h/38,q['fR'][2]); q['fL']=(q['fL'][0],q['fL'][1]+h/38,q['fL'][2]); return q
GOATW=Mat('8a7664 bca690 e4d6c0 f8f0e0 fffcf4',bias=.06); GOATB=M('8a5a3a')
def kid(F,eye='open',up=0,side=1):
    """a young goat across her shoulders, legs held in front"""
    S=F.S; b=F.b; y=b.tl+5.0; R=F.Rc; g=S.grp(); S.ell(F.C(-3.6,y,0),R,(4.8,4.9,11.6),GOATW,2,g); S.ell(F.C(-2.4,y,9.6*side),R,(4.3,4.5,4.6),GOATW,2,g); S.ell(F.C(-3.4,y+2.0,-3.0*side),R,(4.4,3.8,4.6),GOATB,1)
    for k in(1,-1): t=F.w[k]; [S.chain([F.C(-1.0,y-1,10.0*k),F.C(3.2,y-3.0,(9.4+q)*k),t+V(0,.8,0)+F.Rp@V(q*.6,0,0),t-V(0,5.0,0)+F.Rp@V(q,0,0)],[2.0,1.7,1.4,1.2],GOATW,.6) for q in(0,1.8)]; [S.ell(t-V(0,5.8,0)+F.Rp@V(q,0,0),np.eye(3),(1.5,1.3,1.5),LEAD) for q in(0,1.8)]
    c=F.C(1.0,y+5.8+up,13.0*side); d=VIEWI@nrm(V(-.42*side,-.05,.9)); Q=frame(d,V(0,1,0)); f=lambda x,q,z:c+Q@V(x,q,z); S.ell(c,Q,(4.0,3.8,3.6),GOATW); S.cone(f(2.4,-1.0,0),f(5.0,-2.4,0),2.5,1.9,GOATW,1)
    for z in(1,-1): S.chain([f(-.6,1.0,3.0*z),f(-.6,-.4,6.6*z)],[1.5,1.0],GOATB,.3); S.cone(f(-.4,3.2,1.6*z),f(-1.8,6.4,2.2*z),1.0,.5,LEAD)
    for z in(1,-1):
        q=cam(f(3.4,.8,2.0*z)); pixel(F,V(q[0],q[1],q[2]+1.6),INK,0,True); (pixel(F,V(q[0],q[1]-1,q[2]+1.6),INK,0,True) if eye=='open' else pixel(F,V(q[0]+(1 if z*side<0 else -1),q[1],q[2]+1.6),INK,0,True))
    q=cam(f(6.6,-2.2,0)); pixel(F,V(q[0],q[1],q[2]+.8),flat('c07a6a'),0,True)
YO=CAST['youth']; YO['stand']=dict(ONEHIP,htilt=-3); YO['gait']=dict(step=.31,up=.15,bob=1.4,arm=.40,lean=4); YO['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
W2=((-31,16,11.5,1),(31,16,11.5,2)); gust=lambda x,y=0:(x,y,0); arm=dict(eR=(-.3,-.3,1),eL=(-.3,-.3,1))
YO['rows']=[('Leaps from stone to stone',[on(16,-31,yaw=24,bob=-11,lean=26,hpitch=16,brow=-1,mouth='grin',hR=(-.62,-.42,.20),hL=(-.56,-.38,.30),fR=(.12,0,.12),fL=(-.14,.04,.12),pL=-20,wind=gust(-3),held=(stones,)+W2),
   P_(arm,yaw=24,dx=0,bob=33,lean=14,hpitch=10,mouth='laugh',eye='open',hR=(-.62,.06,.44),hL=(.66,.42,.30),fR=(.86,1.12,.10),fL=(-.84,1.30,.12),pR=14,pL=-50,kL=(.6,-1,.2),wind=gust(-16,4),held=(stones,)+W2),
   on(16,31,yaw=30,bob=-9,lean=20,hpitch=4,eye='wide',brow=2,mouth='oh',hR=(.10,-.06,.94),hL=(.10,.34,.86),fR=(.06,0,.06),fL=(-.62,.40,.14),pL=-55,kL=(.6,-1,.2),wind=gust(-6,2),held=(stones,)+W2,**arm),
   on(16,31,yaw=66,lean=-5,hpitch=6,eye='happy',mouth='grin',hR=HIPS['hR'],hL=HIPS['hL'],eR=HIPS['eR'],eL=HIPS['eL'],fR=(.02,0,.16),fL=(.02,0,.16),held=(stones,)+W2)],'16 10 14 40'),
 ('Whistles for the goats',[P_(ONEHIP,yaw=60,lean=-4,hpitch=8,eye='shut',mouth='oh',hL=(.42,-.04,-.02),eL=(-.1,-.8,1),gL='point',held=(lambda F:arcs(F,F.P(12,-3,0)+VIEWI@V(6,2,0)),)),P_(ONEHIP,yaw=48,lean=4,hpitch=4,eye='open',brow=2,mouth='smile',hL=(.36,.44,.02),eL=(-.1,-.2,1),gL='open')],'30 40'),
 ('Carries a tired kid home',[P_(p,hR=(.34,-.26,.40),hL=(.34,-.26,.40),eR=(-.5,-.8,.8),eL=(-.5,-.8,.8),lean=8,nocoil=1,mouth=m,eye=e,held=(kid,k,u)) for p,m,e,k,u in zip(walk(66,YO),('smile','flat','smile','smile'),('open','open','happy','open'),('open','open','shut','shut'),(.8,.6,-.4,-.8))],'10 10 10 10'),
 ('Balances on one leg',[on(24,0,yaw=62,bob=0,eye='open',mouth='smile',hR=(.0,.06,.96),hL=(.0,.06,.96),fR=(.0,0,.03),fL=(.20,.42,.10),kL=(1,.4,.6),pL=-10,held=(pillar,0),**arm),
   on(24,0,yaw=62,bob=0,lean=5,tilt=6,hpitch=6,eye='shut',mouth='smile',blush=1,hR=(.0,.62,.62),hL=(.0,.62,.62),fR=(.0,0,.03),fL=(-.40,.70,.16),pL=-70,kL=(.4,-1,.6),held=(pillar,0),**arm),
   on(24,0,yaw=58,bob=-2,lean=-14,tilt=-12,eye='wide',brow=2,mouth='wobble',hR=(.10,.72,.50),hL=(.10,-.24,.95),gR='open',gL='open',fR=(.02,0,.03),fL=(.62,.34,.24),pL=24,wind=gust(4,3),held=(pillar,0),**arm)],'30 40 14')]+FEEL()
for k,v in dict(mountain_man='from the front the load hides behind him',grandmother='the thread is a single pixel wide',youth='the cape is only a few tiles from the front').items(): CAST[k]['rough']=v
