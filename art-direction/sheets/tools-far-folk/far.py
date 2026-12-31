"""Far folk kit: performers and people from elsewhere. Builds on the townspeople kit (../tools-townspeople), which it only imports.
Four invented places, each with one garment nobody else wears and one colour rule:
 COLD     rolled-quilt coats with a tall round collar; dark outside, warm orange lining
 DESERT   the sun sail, a shade of striped cloth on two ribs worn on the back; pale cloth, clay and mint
 MOUNTAIN the slate cape, felt tiles laid like a roof, and the gable hat; moss, slate, lichen, rust; contour-line stitching
 ISLAND   the net collar with glass floats; sea greens, coral, white; wave-edged bands"""
import sys; sys.path[:0]=['scratch/w/folk','scratch/w/far'] if 'scratch/w/folk' not in sys.path else ['scratch/w/far']
from cast3 import *; from cast1 import RUN
import cast1,cast2,cast3
GLASS=Mat('1f4a44 2f7a68 55b096 9fe0c4 e8fff2',gloss=.5,bias=.05); GLASSB=Mat('1f3f5a 2f6a90 5a9fc4 a4d6ea eefcff',gloss=.5,bias=.05)
GOLDL=Mat('5a3a16 94681f c9992f f0cc5c fff0b0',gloss=.3); INKD=M('2a2838')
# ---------------------------------------------------------------- patterns for cloth (u across, w down) and trunks (x,y,z)
def band(a,b): return lambda u,w:(w>=a)&(w<b)
def zig(at,amp,n,t): return lambda u,w:np.abs(w-at-amp*(np.abs(((u*n)%1)-.5)*4-1))<t
def wave(at,amp,n,t): return lambda u,w:np.abs(w-at-amp*np.sin(u*n*2*np.pi))<t
def below(at,amp=0,n=6): return lambda u,w:w>at+amp*np.sin(u*n*2*np.pi)
def points(at,amp,n): return lambda u,w:w>at+amp*(np.abs(((u*n)%1)-.5)*4-1)
def stripes(n,duty=.5,off=0): return lambda u,w:((u*n+off)%1)<duty
def lozenge(at,h,n,r=1.0): return lambda u,w:(np.abs(((u*n)%1)-.5)*2+np.abs((w-at)/h))<r
def contour(n,t=.12,seed=0): return lambda u,w:np.abs(((w*n+.55*np.sin(u*13+seed)+.3*np.sin(u*31+2*seed+w*5))%1)-.5)<t      # map lines
def ty(a,b): return lambda x,y,z:(y>=a)&(y<b)
def tzig(at,amp,p,t): return lambda x,y,z:np.abs(y-at-amp*(np.abs(((z+40)/p%1)-.5)*4-1))<t
def twave(at,amp,p): return lambda x,y,z:y<at+amp*np.sin((z+x*.6)*p)
def tcontour(p=4.4,t=.14): return lambda x,y,z:np.abs((((y+1.5*np.sin(z*.55+x*.4)+30)/p)%1)-.5)<t
def half(m1): return (lambda x,y,z:z>0,m1)
# ---------------------------------------------------------------- cloth helpers
def hang(F,G,m,L=2.8,step=2,r=.62,knots=None):
    """a fringe along the lower edge of a cloth"""
    for j in range(0,G.shape[1]-(1 if np.allclose(G[-1,0],G[-1,-1]) else 0),step):
        q=G[-1,j]; F.S.cone(q+V(0,.4,0),q+V(0,-L,0)+A(*F.p.wind)*.05,r,r*.75,m); (F.S.ell(q,np.eye(3),(.9,.9,.9),knots) if knots else None)
def gown(m,L=.80,flare=7,fold=8,depth=.16,fringe=None,fl=2.8,y=.75,step=2,a=None,lift=0,sway=1.0):
    """skirt(), with a fringe and an optional opening: a=(from,to) degrees"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*y,0); a0,a1=a or(-180,180); G=tube(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.86+lift,max(b.pz,b.be[2])*.92+lift,(b.hip+F.yw*y)*L,flare*F.p.flare,m,a0,a1,cols=33,fold=fold,depth=depth,sway=sway)
        if fringe: hang(F,G,fringe,fl,step)
    return go
def drape(m,pts,r=.55,k=.4,rows=5):
    """cloth between two edges. pts(F) gives two lists of points of equal length"""
    def go(F):
        a,b=pts(F); a,b=[np.array(q,float) for q in(a,b)]; G=np.stack([a+(b-a)*(i/(rows-1)) for i in range(rows)]); F.S.cloth(G,r,m,k)
    return go
def ribbon(F,pts,w,m,r=.5,tw=0):
    """a flat streamer through points, w wide (facing the viewer unless twisted)"""
    P=np.array(pts,float); n=len(P); T_g=np.gradient(P,axis=0); q=nrm(VIEWI@V(0,0,1)); G=np.zeros((2,n,3))
    for i in range(n): s=nrm(np.cross(q,nrm(T_g[i]))); c=math.cos(tw*i*.9); G[0,i]=P[i]+s*w*.5*(.35+.65*abs(c)); G[1,i]=P[i]-s*w*.5*(.35+.65*abs(c))
    F.S.cloth(G,r,m,.3)
def face_cam(): q=nrm(VIEWI@V(0,0,1)); u=nrm(np.cross(V(0,1,0),q)); return q,u,np.cross(q,u)
def fringed_shawl(m,fr,drop=.8,n=22,L=3.0):
    def go(F):
        shawl(m,drop)(F); b=F.b
        for i in range(n):
            a=2*math.pi*i/n; q=F.C(-.4+b.ch[0]*1.20*math.cos(a),b.tl*.93-(5.6*drop+1.2)*.42,(b.sw+3.3*b.limb)*1.0*math.sin(a)); F.S.cone(q,q-F.Rc@V(0,L,0)+F.Rc@V(math.cos(a),0,math.sin(a))*.6,.75,.55,fr)
    return go
def beltbits(items,y=1.0,out=3.0):
    """things hung on a belt: (angle from the front in degrees, function(S,point,F))"""
    def go(F):
        b=F.b
        for a,f in items: t=math.radians(a); f(F.S,F.W((b.be[0]+out)*math.cos(t),y,(max(b.pz,b.be[2])+out)*math.sin(t)),F)
    return go
def gourd(m,s=1.0): return lambda S,q,F:(S.ell(q-V(0,4.4*s,0),F.Rp,V(2.9,3.0,2.9)*s,m,1.2,(g:=S.grp())),S.ell(q-V(0,.6*s,0),F.Rp,V(1.7,1.8,1.7)*s,m,1.2,g),S.cone(q+V(0,.8*s,0),q+V(0,2.0*s,0),.7*s,.7*s,LEA))
def bell(S,c,R=None,r=1.8,m=GOLDL): R=np.eye(3) if R is None else R; S.cone(c+R[:,1]*r*.9,c-R[:,1]*r*.7,r*.62,r*1.12,m); S.ell(c-R[:,1]*r*1.15,R,(r*.42,)*3,INKD)
def necklace(m,n=9,r=.95,drop=5.0,m2=None):
    def go(F):
        b=F.b
        for i in range(n):
            t=(i/(n-1)-.5)*2; q=F.C(b.ch[0]*(1.02-.55*abs(t)**2)+.6,b.tl*1.02-drop*(1-t*t),t*b.sw*.62); F.S.ell(q,F.Rc,(r,r,r),m2 if m2 and i%2 else m)
    return go
# ---------------------------------------------------------------- COLD
LINING=M('d9772e',bias=.05); LININGL=M('eda64e',bias=.06); FURW=Mat('6e6468 a59a96 d2c8ba efe7d8 fffaf0',bias=.05)
def quilted(base,line=None,p=4.2):
    """trunk colour with stitched rolls"""
    m=Mat('000000 000000'); m.r,m.gloss,m.bias,m.gain=base.r,base.gloss,base.bias,base.gain
    def pat(l,loc,n,info): return l if info is None else l+.17*np.cos(((loc[:,1]+info[1])/p)*2*np.pi)
    m.pat=pat; return m
def rollcoat(m,L=.42,n=5,flare=3.0,r=2.7,trim=None,fur=None,y=None):
    """the skirt of the coat: soft rolls, each a little wider, that open round the knees when the wearer walks"""
    def go(F):
        b,S=F.b,F.S; top=F.yw*.9 if y is None else y; g=S.grp(); R=F.Rp; bot=-b.hip*L; o=F.W(b.be[0]*.05,0,0); rk=6.0*b.limb
        for i in range(n):
            t=i/(n-1); yy=top+(bot-top)*t; X=b.be[0]*1.0+flare*t**.8; Z=max(b.pz,b.be[2])*1.0+flare*t**.8; hi=lo=0
            for q in(1,-1):
                f=min(1,max(0,-yy/(b.hip-F.kn[q][1] if b.hip-F.kn[q][1]>3 else 3))); d=R.T@(F.kn[q]-o); hi=max(hi,d[0]*f+rk*.86); lo=min(lo,d[0]*f-rk*.86); Z=max(Z,abs(d[2])*f+rk*.8)
            hi=max(hi,X); lo=min(lo,-X); cx=(hi+lo)/2; X=(hi-lo)/2; 
            for q in(1,-1):   # the oval must hold the whole knee, not only its middle
                f=min(1,max(0,-yy/max(3,o[1]-F.kn[q][1]))); hz=A(0,0,b.pz*.62*q); d=hz+(R.T@(F.kn[q]-o)-hz)*f; e=math.hypot((d[0]-cx)/X,d[2]/Z)+rk*.95/max(X,Z); 
                if e>1: X*=e; Z*=e
            mm=(trim if trim and i==n-1 else m); c=F.W(cx+b.be[0]*.05,yy,0)
            S.add(5,[*c,*R[:,0],*R[:,2],Z-r*.35,r*(1.0 if i<n-1 or not fur else 1.25),(X-r*.35)/(Z-r*.35)],c,max(X,Z)+r+2,(fur if fur and i==n-1 else mm),1.0 if mm is m else 0,g if mm is m and not(fur and i==n-1) else None)
        # fill, so nothing shows between the rolls
        G=tube(F,F.W(b.be[0]*.05,top,0),R,b.be[0]*.55,max(b.pz,b.be[2])*.6,top-bot-2,flare*.3,m,-180,180,rows=4,cols=20,fold=0,depth=0,cover=False)
    return go
def rollsleeves(m,cuff=LINING,n=5,r=4.5):
    def go(F):
        b,S=F.b,F.S
        for k in(1,-1):
            sh,el,w=F.C(0,b.tl,b.sw*k),F.el[k],F.w[k]-F.a[k]*3.2; g=S.grp()
            for i in range(n):
                t=(i+.4)/n*2; q=sh+(el-sh)*t if t<1 else el+(w-el)*(t-1); d=nrm(el-sh) if t<1 else F.a[k]; S.ell(q,frame(d,V(.1,1,.2)),V(3.4,r,r)*b.limb**.7,m,.8,g)
            S.cone(F.w[k]-F.a[k]*3.6,F.w[k]-F.a[k]*2.2,3.9*b.limb**.7,4.1*b.limb**.7,cuff,.4)
    return go
def drumcollar(m,lin=LINING,H=2,r=1.9,R_=5.6,open_=True):
    """tall round collar, lining turned out at the top"""
    def go(F):
        S,b=F.S,F.b; R=F.Rc; g=S.grp()
        for i in range(H+1): o=F.nb+R@V(.2-.5*i,-.6+2.3*i,0); mm=lin if i==H else m; S.add(5,[*o,*R[:,0],*R[:,2],R_*b.hs*(1+.05*i),r,1.02],o,12,mm,.8 if mm is m else 0,g if mm is m else None)
    return go
def earcap(m,lin=LINING,tail=5,top=None,fur=None):
    """soft cap with two flaps that hang past the ears, lining showing at the edge"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.2,3.4,0),F.Rh,V(7.9,7.6,7.7)*h,m,1,None,'cap'); ring_h(F,4.4,7.3,7.2,1.7,fur or lin,tip=11,x=-.7)
        for k in(1,-1): S.chain([F.P(-1.0,2.6,7.0*k),F.P(-.8,-2.6,7.4*k),F.P(-.4,-2.6-tail,7.0*k)],[2.4*h,2.6*h,1.3*h],m,.8); S.ell(F.P(-.4,-3.6-tail,7.0*k),F.Rh,V(1.4,1.4,1.4)*h,fur or lin)
        if top: S.ell(F.P(-2.0,11.4,0),F.Rh,V(2.4,2.3,2.4)*h,top)
    return go
def mitt(F,k,m,th=True): c=F.w[k]; a=F.a[k]; h=F.b.hand; F.S.ell(c+a*.8*h,frame(a,V(0,1,.1)),V(3.6,2.9,3.0)*h,m,.8,(g:=F.S.grp())); F.S.ell(c+a*.6*h+V(0,2.0*h,0),frame(a,V(0,1,.1)),V(1.7,1.6,1.4)*h,m,.8,g)
def mittens(m): return lambda F:[mitt(F,k,m) for k in(1,-1)] and None
# ---------------------------------------------------------------- DESERT
BONE=Mat('7a6654 a8927a d0bc9c ecdcbc fbf2da',bias=.05); CLAY=M('c0694a'); CLAYD=M('8f4a38'); MINT=M('6fae98'); MINTD=M('3f7a6c'); DUNE=M('d8b27a')
def sail(m,edge=CLAY,rib=WOOD,h=24,out=10,fwd=9,arch=4,back=7,pennants=5,k=1.0,tip=GOLDL):
    """the sun sail: two ribs rise from a frame on the back, bend forward over the head, and hold a stretched cloth"""
    def go(F):
        if F.p.get('nosail'): return
        b,S=F.b,F.S; tl=b.tl; sw=A(*F.p.wind)*.10; up=F.p.get('sail',0); C_p=lambda x,y,z:F.C(x,tl+y*k-tl*.0,z)
        path=lambda z:[C_p(-b.ch[0]-2.0,-7/k,z*.42),C_p(-b.ch[0]-back*.8,4,z*.66)+sw*.3,C_p(-b.ch[0]-back,h*.62,z*.9)+sw*.7,C_p(-back*.45,h*.95+up,z)+sw,C_p(fwd*.45,h+up,z)+sw,C_p(fwd+3.5,h-1.8+up*1.3,z*.98)+sw]
        a,c=path(out*k),path(-out*k); n=7; G=np.zeros((len(a)-1,n,3))
        for i in range(1,len(a)):
            for j in range(n): t=j/(n-1); s=(1-(2*t-1)**2); G[i-1,j]=a[i]+(c[i]-a[i])*t+V(0,arch*s*(.25+.75*(i>=3))*k*.6,0)-F.Rc@V(1.6*s*(i<3),0,0)
        S.cloth(G,.5,m,.35)
        for p_ in(a,c): S.chain(p_,[1.1,1.0,.95,.9,.8,.7],rib,.3); S.ell(p_[-1]+F.Rc@V(.6,0,0),F.Rc,(1.1,1.1,1.1),tip)
        S.cone(a[0],c[0],1.1,1.1,rib); S.cone(a[1],c[1],.9,.9,rib)
        e=G[-1]
        for j in range(pennants): t=(j+.5)/pennants*(n-1); i=int(t); q=e[i]+(e[min(i+1,n-1)]-e[i])*(t-i); d=(e[-1]-e[0])/pennants*.42; S.tri(q-d,q+d,q-V(0,3.4*k,0)+sw*.4,.45,edge,.1)
        for q in(a,c):   # straps to the front
            z=q[0]; s=1 if q is a else -1; S.chain([F.C(-2,tl+2.2*b.limb,b.sw*.62*s),F.C(b.ch[0]*.95,tl*.84,b.sw*.66*s),F.C(b.ch[0]*.9,tl*.45,b.sw*.72*s)],[.9]*3,LEA,.3)
    return go
def furled(m,edge=CLAY,rib=WOOD,L=30):
    """the same sail rolled up and worn slantwise across the back"""
    def go(F):
        b,S=F.b,F.S; a,c=F.C(-b.ch[0]-3.4,b.tl*1.5,b.sw*1.05),F.C(-b.ch[0]-3.4,-b.tl*.25,-b.sw*1.05); d=nrm(a-c); S.chain([c,c+(a-c)*.3,c+(a-c)*.7,a],[1.6,2.9,2.7,1.5],m,1); [S.cone(q-d*1.0,q+d*1.0,3.1,3.1,edge,.4) for q in(c+(a-c)*.25,c+(a-c)*.75)]; S.cone(a,a+d*4.5,.9,.8,rib); S.cone(c,c-d*4,.9,.8,rib); S.ell(a+d*5,F.Rc,(1.1,1.1,1.1),GOLDL)
        S.chain([a-d*6,F.C(1,b.tl+2.6,b.sw*.55),F.C(b.ch[0]*1.05,b.tl*.62,-1),F.C(b.be[0]*.9,b.tl*.2,-b.sw*.85),c+d*6],[.9]*5,LEA,.3)
    return go
def sash(m,y=3.0,w=2.6,tail=None,side=1,fr=None):
    """a broad cloth belt wound twice, tails at one hip"""
    def go(F):
        b,S=F.b,F.S; belt(m,y-1.2,w*.62,grow=.6)(F); belt(m,y+1.2,w*.62,grow=.5)(F)
        if tail: q=F.W(b.be[0]*.80+2.2,y-1,(b.be[2])*.72*side+1.2*side); G=np.stack([[q+F.Rp@V(.5+1.1*i,-tail*i/3,(-1.7+3.4*j/2)*(1+.12*i))+A(*F.p.wind)*.3*(i/3)**1.5 for j in range(3)] for i in range(4)]); S.cloth(G,.6,m,.3); [S.cone(G[-1,j],G[-1,j]-V(0,2.6,0),.65,.5,fr or m) for j in range(3)]
    return go
def wrap(m,trim=None,tail=1,high=1.0):
    """long cloth wound round the head in a slanting coil, end down one side: seen from the front it climbs to the right"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.4,3.0,0),F.Rh,V(7.7,7.2,7.5)*h,m,1,None,'cap')
        for i,(y,r,t) in enumerate(((4.3,7.2,14),(6.6,6.4,9),(8.9,5.0,5))): 
            R=F.Rh@rz(t)@rx(9); o=F.P(-1.0-.2*i,y*high,0); S.add(5,[*o,*R[:,0],*R[:,2],r*h,1.75*h,1.02],o,14,trim if trim and i==1 else m)
        if tail: q=F.P(-5.6,1.6,-5.2); S.chain([q,q+F.Rh@V(-1.6,-5,-1.0)*h+A(*F.p.wind)*.1,q+F.Rh@V(-1.4,-11,-.8)*h+A(*F.p.wind)*.4],[1.5*h,1.9*h,1.6*h],m,.4); S.cone(q+F.Rh@V(-1.4,-11,-.8)*h+A(*F.p.wind)*.4,q+F.Rh@V(-1.4,-13,-.8)*h+A(*F.p.wind)*.5,1.7*h,1.6*h,trim or m)
    return go
# ---------------------------------------------------------------- MOUNTAIN
SLA=[M('5d6672'),M('707a80'),M('4a525e')]; LICH=M('b5a23e'); MOSSG=M('5f6b3c'); MOSSD=M('414a2c'); RUSTY=M('a4532e'); FELT=M('8a7458')
def slates(cols=None,rows=3,n=10,L=8.0,k=1.0,rim=None,seed=3,y=1.0):
    """the slate cape: felt tiles laid over the shoulders like a roof, each row over the next"""
    def go(F):
        cc=cols or SLA; b,S=F.b,F.S; r=np.random.default_rng(seed); W_=[r.integers(0,len(cc),40) for _ in range(rows+1)]
        lb=b.limb; S.ell(F.C(-.4,b.tl*.96,0),F.Rc,(b.ch[0]*1.10,4.4+lb,b.sw+4.0*lb),cc[-1],2)
        for i in range(rows-1,-1,-1):
            t=i/max(1,rows-1); X=(4.2+(b.ch[0]-2.0)*t**.7)*k+1.0; Z=(5.0+(b.sw+4.6*lb-5.0)*t**.75)*k; m_=n+i*2
            for j in range(m_):
                a=2*math.pi*(j+.5*(i%2))/m_; o=V(math.cos(a),0,math.sin(a)); yy=(b.tl+(4.6*lb+1.2)-(4.6*lb+3.4)*t**1.5*k)*y-(1-t*.5)*3.2*max(0,o[0]); no=nrm(V(o[0]*Z,0,o[2]*X)); sl=math.radians(24+44*t); dn=nrm(no*math.cos(sl)-V(0,math.sin(sl),0)); nn=nrm(no*math.sin(sl)+V(0,math.cos(sl),0)); q=F.C(o[0]*X-.5,yy,o[2]*Z); R=F.Rc@frame(dn,nn); w=math.pi*(X+Z)/m_*.54
                S.box(q+R[:,0]*L*.12*k,R,V(L*.42*k,.55,w),.45,cc[W_[i][j%40]],0)
        if rim: S.add(5,[*(F.nb+F.Rc@V(.2,-.8,0)),*F.Rc[:,0],*F.Rc[:,2],4.9*b.hs,1.8,1.0],F.nb,10,rim)
    return go
def gable(m,trim=RUSTY,H=8.6,W_=9.6,L=9.4,bobbles=True,line=None,y=4.6):
    """the gable hat: stiff felt folded over a ridge, like the roof of a small house"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.2,3.2,0),F.Rh,V(7.5,6.6,7.2)*h,trim); s=math.hypot(H,W_)*.5; an=math.degrees(math.atan2(H,W_))
        for k in(1,-1):
            c=F.P(-.6,y+H*.5,W_*.5*k); R=F.Rh@rx(an*k); S.box(c,R,V(L,.8,s+.4)*h,.5,line or m); e=F.P(-.6,y+.1,W_*k*.99); S.cone(e-F.Rh@V(L-.4,0,0)*h,e+F.Rh@V(L-.4,0,0)*h,1.0*h,1.0*h,trim)
        a,b=F.P(-.6-L-.4,y+H+.2,0),F.P(-.6+L+.4,y+H+.2,0); S.cone(a,b,1.25*h,1.25*h,trim)
        if bobbles: [S.ell(q,F.Rh,V(1.8,1.8,1.8)*h,LICH) for q in(a,b)]
    return go
def felt(base,lines,n=2.0,t=.12,seed=0,scale=8.0):
    """stitched contour lines on a solid part (hat panels, boots): lines drawn in the part's own space"""
    m=Mat('000000 000000'); m.r,m.gloss,m.bias,m.gain=base.r,base.gloss,base.bias,base.gain
    m.pat=lambda l,loc,nn,info:(l,[(np.abs((((loc[:,2]+1.0*np.sin(loc[:,0]*.45+seed)+40)/scale*n)%1)-.5)<t,lines)]); return m
def legwraps(m,m2=None,n=4):
    def go(F):
        l=F.b.limb
        for k in(1,-1):
            a,kn=F.an[k],F.kn[k]
            for i in range(n): t=.30+.15*i; q=a+(kn-a)*t; d=nrm(kn-a); F.S.cone(q-d*1.0,q+d*1.0,(4.3+.22*i)*l,(4.5+.22*i)*l,m2 if m2 and i%2 else m,.3)
    return go
# ---------------------------------------------------------------- ISLAND
CORAL=M('d86a52'); CORALD=M('a2463c'); LAGO=M('2f8f8a'); LAGOD=M('1f6266'); FOAM=Mat('7fa8a6 b4cfc6 dbe8dc f4f6ea fffef8',bias=.06); CORD=Mat('5a4630 8c7048 bfa06c e2cc98 f8ecc8')
def netcollar(m=CORD,fl=(GLASS,GLASSB),n=12,L=10,k=1.0,balls=True):
    """the net collar: knotted cord from a neck ring over the shoulders, glass floats along the edge"""
    def go(F):
        b,S=F.b,F.S; R=F.Rc; g=S.grp(); o=F.nb+R@V(.2,-1.0,0); S.add(5,[*o,*R[:,0],*R[:,2],4.6*b.hs*.95,1.2,1.0],o,9,m)
        def at(a,t):
            a=2*math.pi*a/n; c,s=math.cos(a),math.sin(a); lb=b.limb; q=min(1,t/.45); X=4.2+(b.ch[0]+.9-4.2)*q**.8+1.0*max(0,t-.45); Z=4.4+(b.sw+3.0*lb-4.4)*q+2.2*lb*max(0,(t-.45)/.55)**.6
            yf=b.tl*1.02-2.0*q-L*k*max(0,t-.3); ys=b.tl+4.6*lb+1.0*(1-q)-(L*.92*k+1.5)*max(0,(t-.45)/.55)**1.3; return F.C(c*X-.3,yf*(1-abs(s)**1.6)+ys*abs(s)**1.6,s*Z)
        T=(.10,.42,.72,1.0)
        for i in range(n):
            for r_ in range(3):
                s0=.5*(r_%2); S.cone(at(i+s0,T[r_]),at(i+s0+.5,T[r_+1]),.55,.55,m,0); S.cone(at(i+s0,T[r_]),at(i+s0-.5,T[r_+1]),.55,.55,m,0)
            if balls: q=at(i,1.0); S.ell(q-V(0,1.2,0),F.Rc,V(1.7,1.7,1.7)*(1.0 if i%3 else 1.25)*b.limb**.3,fl[i%len(fl)])
    return go
def shells(m=FOAM,n=7,drop=4.6): return necklace(m,n,1.1,drop,CORAL)
def barefeet(skin): return M(SKINS.get(skin,skin),bias=.04)
def anklets(m,m2=None):
    def go(F): [F.S.cone(F.an[k]+(F.kn[k]-F.an[k])*(.16+.10*i),F.an[k]+(F.kn[k]-F.an[k])*(.22+.10*i),3.9*F.b.limb,3.9*F.b.limb,m2 if m2 and i else m,.2) for k in(1,-1) for i in(0,1)]
    return go
def flowerpin(m,at=(1.0,3.6,7.0),c=GOLDL,r=2.0,n=5):
    def go(F):
        h=F.b.hs; q=F.P(*at); o=nrm(F.Rh@(A(*at)*[.3,.4,1])); u=nrm(np.cross(o,F.Rh@V(0,1,.01))); v=np.cross(o,u)
        for i in range(n): a=i*2*math.pi/n; F.S.ell(q+(u*math.cos(a)+v*math.sin(a))*r*.95*h,frame(u*math.cos(a)+v*math.sin(a),o),V(r*.8,.7,r*.62)*h,m)
        F.S.ell(q+o*.8*h,F.Rh,V(.9,.9,.9)*h,c)
    return go
CAST={}
