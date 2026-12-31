"""Clothes for people of far-off places. Every shape here is our own and has a reason in the weather:
north = rolls and coils (padded tubes hold warm air), desert = shade you wear (pleated shade collars, amber glass visors),
mountains = roofs (shingled capes and gabled hats, the rain runs off), islands = things that float (cork floats, hats that are small upturned boats)."""
from cast3 import *
from cast3 import C_,T_
def prof(F,y):
    """half width forward and sideways of the trunk at height y above the hips"""
    b=F.b; f=lambda c,h,r,i:r[i]*math.sqrt(max(0,1-((y-c)/r[1])**2)); a=max(f(b.tl*.80,0,b.ch,0),b.be[0]*.10+f(b.tl*.36,0,b.be,0)); z=max(f(b.tl*.80,0,b.ch,2),f(b.tl*.36,0,b.be,2),b.pz*(1 if y<4 else 0)); return max(a,b.be[0]*.7),max(z,b.be[2]*.7)
def oval(F,o,R,X,Z,r,m,g=None,k=0): F.S.add(5,[*o,*R[:,0],*R[:,2],Z,r,X/Z],o,Z*max(1,X/Z)*1.3+r+2,m,k,g)
def cloth(F,o,R,rx_,rz_,L,flare,m,a0=0,a1=360,rows=6,cols=26,fold=6,depth=.07,hem=None,wind=None,nk=1.1,drop=1.0,lift=.4,sway=1.0,r=.55):
    """like tube(), with a hem of any shape: hem(t across 0..1) stretches the length"""
    p=F.p; an=np.radians(np.linspace(a0,a1,cols)); G=np.zeros((rows,cols,3)); w=A(*(wind if wind is not None else p.wind)); rk=(7.0 if O(F.ch.get('legs',{})).kind in(None,'trousers') else 5.4)*F.b.limb
    for j,a in enumerate(an):
        out=R@V(math.cos(a),0,math.sin(a)); out[1]=0; out=nrm(out); root=o+R@V(rx_*math.cos(a),0,rz_*math.sin(a)); r0=np.linalg.norm((root-o)*[1,0,1]); need=0; H=hem(j/(cols-1)) if hem else 1
        if o[1]-L*drop<F.b.hip+3:
            for q in(1,-1):
                for pt,rad,t in((F.kn[q],rk,.5),(F.an[q]+(F.kn[q]-F.an[q])*.3,rk-.4,1.0)): d=np.dot((pt-o)*[1,0,1],out)+rad; need=max(need,(d-r0)*min(1.0,L/F.b.hip*nk) if t==1.0 else (d-r0)*.95)
        for i in range(rows):
            t=i/(rows-1); f=1+depth*(math.sin(fold*a+.6)+.35*math.sin(fold*2.3*a+1.7))*t**.7; e=flare*t**.9; e=max(e+(r0+e)*(f-1),need*min(1,t*1.9)); ww=w*sway*t**1.5; dn=float(np.dot(ww,out)); ww=ww-out*dn*(.9 if dn<0 and need>flare*.6 else 0)
            G[i,j]=root+out*(e*H**.5+lift)+V(0,-L*drop*t*H,0)+ww
    F.S.cloth(G,r,m,.45); return G
# ---------------------------------------------------------------- north: rolls and coils
def rollpat(m,n=6,depth=.22,trim=None,tw=.10):
    """horizontal padding on hanging cloth, w runs down"""
    q=Mat('000000 000000'); q.r,q.gloss,q.bias,q.gain=m.r,m.gloss,m.bias,m.gain
    def pat(l,loc,n_,info):
        w=loc[:,1]*n; s=w-np.floor(w); l=l+depth*(np.sin(s*np.pi)*1.5-1.0)+np.where(s<.16,-.22,0); return (l,[(loc[:,1]>1-tw,trim)]) if trim else l
    q.pat=pat; return q
def rolls(m,m2=None,y0=1.0,y1=None,n=6,r=1.9,alt=2,open_=None):
    """the padded coat itself: tubes laid round the trunk, every second or third one in the trim colour"""
    def go(F):
        b=F.b; top=y1 if y1 is not None else b.tl*1.0; g=F.S.grp()
        for i in range(n):
            y=y0+(top-y0)*i/(n-1); X,Z=prof(F,y); R=F.Rc if y>b.tl*.45 else F.Rl; o=F.C(b.be[0]*.06*(1 if y<b.tl*.6 else 0),y,0); mm=m2 if (m2 is not None and i%alt==alt-1) else m; oval(F,o,R,X-.35,Z-.35,r,mm,None if mm is not m else g,.5)
    return go
def rollarms(m,m2=None,r=4.1,cuff=None,n=3):
    def go(F):
        l=F.b.limb; S=F.S
        for k in(1,-1):
            sh=F.C(0,F.b.tl,F.b.sw*k); el,w=F.el[k],F.w[k]; g=S.grp(); a=nrm(el-sh); f=nrm(w-el); Ra=frame(a,V(0.1,1,.2)); Rf=frame(f,V(.1,1,.2)); Lu,Lf=np.linalg.norm(el-sh),np.linalg.norm(w-el)
            for i in range(n+1): S.ell(sh+a*Lu*(i/(n)),Ra,V(2.6,r*(1.10-.05*i),r*(1.10-.05*i))*V(1,l,l),m2 if m2 is not None and i==n-1 else m,.6,None if m2 is not None and i==n-1 else g)
            for i in range(n): S.ell(el+f*(Lf-3.2)*((i+.6)/n),Rf,V(2.5,r*(.98-.03*i),r*(.98-.03*i))*V(1,l,l),m,.6,g)
            S.ring(w-f*2.2,frame(np.cross(f,V(.1,1,.2)),np.cross(f,np.cross(f,V(.1,1,.2)))),2.9*l,1.35,cuff or m2 or m)
    return go
def chimney(m,m2=None,h=2,rad=6.3):
    """tall padded collar: high behind the ears, low under the chin"""
    def go(F):
        hs=F.b.hs; S=F.S
        for i in range(h):
            y=.4+2.9*i; q=[(math.cos(a)*(rad-.4+.5*i)-.5,y+(3.4*(1-math.cos(a))*.5)-1.0,math.sin(a)*(rad+1.0+.4*i)) for a in np.radians(np.linspace(28 if i else 0,332 if i else 360,13))]; S.chain([F.nb+F.Rc@V(*v_)*hs*.96+V(0,.4,0) for v_ in q],[1.9*hs]*len(q),(m2 if (m2 is not None and i==h-1) else m),.5)
    return go
def coilhat(m,m2=None,n=4,r0=7.7,taper=1.55,r=1.55,y=3.7,alt=3,tip=7,lean=-.5,knob=None):
    """a cap wound from one long felt rope, like a beehive"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.2,3.4,0),F.Rh,V(7.2,7.0,7.1)*h,m,0,None,'cap')
        for i in range(n): rr=max(1.0,r0-taper*i-(.16*i*i if taper<1.6 else 0)); ring_h(F,y+i*r*1.62,rr*.99,rr*.97,r,(m2 if m2 is not None and i%alt==alt-1 else m),tip=tip*(1-i*.12),x=-1.0+lean*i)
        if knob: S.ell(F.P(-1.0+lean*n,y+n*r*1.62+.3,0),F.Rh,V(1.9,1.9,1.9)*h,knob)
    return go
def rollbrim(m,m2=None,r=2.6,y=4.6,rad=7.3,crown=None,tip=8,wind=0):
    """one fat padded roll round the brow, over a low cap"""
    def go(F):
        S=F.S; h=F.b.hs; S.ell(F.P(-1.2,3.6,0),F.Rh,V(7.3,7.0,7.2)*h,crown or m,0,None,'cap'); ring_h(F,y,rad,rad*.98,r,m,tip=tip,x=-1.0)
        if m2:
            R=F.Rh@rz(tip); c=F.P(-1.0,y,0)
            for a in np.radians(np.arange(20,380,45)): q=c+R@V(math.cos(a)*rad,0,math.sin(a)*rad*.98)*h; S.ring(q,frame(R@V(math.cos(a),0,math.sin(a)),V(0,1,0)+R@V(-math.sin(a),0,math.cos(a))*.35),r*h*.72,.95*h,m2)
    return go
def rolllegs(m,m2=None,n=5,a=.16,b=.92,r=5.0):
    def go(F):
        l=F.b.limb; S=F.S
        for k in(1,-1):
            kn,an,hp=F.kn[k],F.an[k],F.W(0,0,F.b.pz*.62*k); L1,L2=np.linalg.norm(an-kn),np.linalg.norm(hp-kn); g=S.grp()
            for i in range(n):
                t=(a+(b-a)*i/(n-1))*(L1+L2); p,d=(an+(kn-an)*t/L1,nrm(kn-an)) if t<L1 else (kn+(hp-kn)*(t-L1)/L2,nrm(hp-kn)); mm=m2 if m2 is not None and i%3==1 else m; S.ell(p,frame(d,F.Rp@V(.1,0,1)),V(2.9,r*l,r*l),mm,.5,g if mm is m else None)
    return go
def poke(m,trim,L=.5,w=26,flare=3.0,tie=None): return apron(C_(m,(lambda u,w_:(w_>.90)|(u<.05)|(u>.95),trim)),L=L,w=w,flare=flare,tie=tie or trim,fold=2)
def earcoils(m,m2=None,r=2.9):
    """two flat coils over the ears"""
    def go(F):
        h=F.b.hs; Q=frame(F.Rh[:,0],F.Rh[:,1])
        for k in(1,-1): F.S.ring(F.P(-.8,-.8,7.4*k),Q,r*h,1.15*h,m); F.S.ell(F.P(-.8,-.8,7.6*k),F.Rh,V(1.9,1.9,1.2)*h,m2 or m)
    return go
def toggles(m=WOODL,n=3,y0=.25,y1=.85,out=1.9):
    def go(F):
        b=F.b
        for i in range(n): y=b.tl*(y0+(y1-y0)*i/max(1,n-1)); X,_=prof(F,y); F.S.cone(F.C(X+out,y,-1.9),F.C(X+out,y,1.9),.85,.85,m)
    return go
# ---------------------------------------------------------------- desert: shade you wear
AMBERG=Mat('6b2f10 a8541a dd8a28 f8bd58 fff0b8',bias=.12,gloss=.5,gain=.8)
def shadecollar(m,m2,R0=5.6,back=15,side=14.5,frnt=9,drop=3.6,n=20,rim=None,tilt=0):
    """a pleated shade on reed ribs, worn round the neck"""
    def go(F):
        S=F.S; o=F.nb+F.Rc@V(-.2,-.6,0); R=F.Rc@rz(-tilt); c=n+1; G=np.zeros((4,c,3))
        for j in range(c):
            a=2*math.pi*j/n; ca,sa=math.cos(a),math.sin(a); lim=(frnt if ca>0 else back)*abs(ca)**1.0; rad=math.sqrt((ca*(frnt if ca>0 else back))**2+(sa*side)**2)
            for i in range(4): t=i/3; r=R0+(rad-R0)*t; G[i,j]=o+R@V(ca*r,-drop*t**1.5+(.9 if j%2 else -.4)*t+.6,sa*r)
        S.cloth(G,.5,C_(m,(lambda u,w:((u*n)%2)<1.0,m2),(lambda u,w:w>.86,rim or m2)),.2)
    return go
def visor(glass=None,band=None,x=5.6,y=4.6,X=6.6,Z=7.4,tip=-16):
    """a half moon of smoked glass on a headband"""
    def go(F):
        S=F.S; h=F.b.hs; ring_h(F,y-.4,7.3,7.2,1.15,band or LEA,tip=6,x=-.9); n=12; R=F.Rh@rz(tip); Q=frame(R[:,0],R[:,2]); pts=[(math.cos(a)*X*h,math.sin(a)*Z*h) for a in np.radians(np.linspace(-88,88,n))]; S.plate(F.P(x-3.2,y+.2,0),Q,pts,.35,.3,glass or AMBERG); S.chain([F.P(x-3.2,y+.2,0)+Q@V(p[0],p[1],0) for p in pts],[.62*h]*n,band or LEA,.2)
    return go
def panels(m,L=.80,w=30,flare=3.2,front=True,back=True,hem=None,depth=.03,y=.95):
    """two long loose panels, front and back, open at the sides so the wind goes through"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*y,0)
        for a,on in((0,front),(180,back)):
            if on: cloth(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*1.02+.6,max(b.pz,b.be[2])*1.0+.6,(b.hip+F.yw*y)*L,flare*F.p.flare,m,a-w,a+w,rows=6,cols=10,fold=3,depth=depth,hem=hem,nk=2.0,lift=.6)
    return go
def beads(ms,y=None,r=1.05,n=9,rad=5.0,dip=5.0):
    """a string of glass beads that hangs on the chest"""
    def go(F):
        b=F.b
        for i in range(n): t=-1+2*i/(n-1); zz=t*b.ch[2]*.62; yy=b.tl*(1.02)-dip*(1-t*t)-1.0; X,_=prof(F,yy); q=F.C(X*math.sqrt(max(.12,1-(zz/(b.ch[2]*1.02))**2))+.7,yy,zz); F.S.ell(q,F.Rc,V(1,1,1)*r*(1.25 if i==n//2 else 1),ms[i%len(ms)])
    return go
# ---------------------------------------------------------------- mountains: roofs
def shingled(m,m2,m3=None,rows=4,n=18,dark=None):
    """overlapping tongues of felt, laid like slates"""
    q=Mat('000000 000000'); q.r,q.gloss,q.bias,q.gain=m.r,m.gloss,m.bias,m.gain
    def pat(l,loc,n_,info):
        w=np.clip(loc[:,1],0,.9999)*rows; u=loc[:,0]*n; r=np.floor(w); s=w-r; x=u+.5*(r%2); c=np.floor(x); f=np.abs(x-c-.5)*2; edge=1.0-.42*f**2; low=s>edge; c2=np.where(low,np.floor(u+.5*((r+1)%2)),c); r2=np.where(low,r+1,r); h=np.sin(c2*12.9898+r2*78.233)*43758.5453; h=h-np.floor(h)
        l=l+np.where(low,-.20,.10*(s-.4))+np.where((~low)&(s>edge-.13),.12,0); return (l,[(h<.30,m2)]+([(h>.80,m3)] if m3 else []))
    q.pat=pat; return q
def zig(n,d=.16): return lambda t:1-d*abs(((t*n)%1)*2-1)
def shinglecape(m,L=17,flare=5.5,open_=20,n=18,rag=.16,top=.99,neck=None,rx=1.12,rz_=1.0):
    def go(F):
        b=F.b; o=F.C(-.6,b.tl*top,0); S=F.S; cloth(F,o,F.Rc if abs(F.p.lean)<40 else F.Rp,b.ch[0]*rx,b.sw+3.0*b.limb*rz_,L,flare,m,open_,360-open_,rows=7,cols=2*n+1,fold=3,depth=.02,hem=zig(n,rag),nk=.6,sway=.55,lift=.2)
        g=S.grp(); S.ell(F.C(-.5,b.tl*.98,0),F.Rc,(b.ch[0]*1.12,3.9,b.sw+3.0*b.limb*rz_),neck or m,2.0,g,'shawl')
    return go
def gable(m,m2,ridge=None,X=9.5,H=9.0,Z=9.6,y=4.0,over=1.6,tip=0,across=False,ties=None,ribs=3):
    """a felt hat folded like a pitched roof: the rain goes left and right, never down the neck"""
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(tip); c=F.P(-.6,y,0); e=(lambda a,u,z:c+R@V(a,u,z)*h) if not across else (lambda a,u,z:c+R@V(z,u,a)*h); S.ell(F.P(-1.0,3.2,0),F.Rh,V(7.3,6.9,7.3)*h,m,0,None,'cap')
        for k in(1,-1):
            g=S.grp(); a,b_,d,f=e(X,H,0),e(-X,H,0),e(X-.6,-1.0,Z*k),e(-X+.6,-1.0,Z*k); S.tri(a,b_,d,.75*h,m,.2,g); S.tri(b_,f,d,.75*h,m,.2,g)
            S.cone(d,f,1.05*h,1.05*h,m2)
            for i in range(1,ribs): t=i/ribs; S.cone(a+(d-a)*t+(e(0,1,0)-e(0,0,0))*.5,b_+(f-b_)*t+(e(0,1,0)-e(0,0,0))*.5,.55*h,.55*h,m2)
        for s in(1,-1): S.tri(e((X-over)*s,H-.6,0),e((X-over)*s,.2,Z*.80),e((X-over)*s,.2,-Z*.80),.6*h,m2,.2)
        S.cone(e(X+.6,H+.3,0),e(-X-.6,H+.3,0),1.25*h,1.25*h,ridge or m2)
        if ties:
            for k in(1,-1): S.chain([F.P(1.0,2.0,7.0*k),F.P(1.8,-4.2,6.0*k),F.P(3.6,-8.0,1.2*k)],[.75*h,.75*h,.7*h],ties,.2)
            S.ell(F.P(4.0,-8.4,0),F.Rh,V(1.1,1.1,1.3)*h,ties)
    return go
def legwrap(m,m2=None,n=5,a=.12,b=.86,r=3.7):
    """long bands wound up the shin"""
    def go(F):
        l=F.b.limb
        for k in(1,-1):
            kn,an=F.kn[k],F.an[k]; d=nrm(kn-an); x=nrm(np.cross(d,V(.2,.1,1)))
            for i in range(n): t=a+(b-a)*i/(n-1); c=an+(kn-an)*t; D=nrm(d+x*.22); F.S.ring(c,frame(nrm(np.cross(D,V(.1,.2,1))),np.cross(D,nrm(np.cross(D,V(.1,.2,1))))),(r-.2+.9*t)*l-.6,1.05,m2 if m2 is not None and i%2 else m)
    return go
# ---------------------------------------------------------------- islands: things that float
def scallop(m,m2,n=11,rows=5,trim=None):
    """stamped waves: rows of half moons"""
    q=Mat('000000 000000'); q.r,q.gloss,q.bias,q.gain=m.r,m.gloss,m.bias,m.gain
    def pat(l,loc,n_,info):
        w=loc[:,1]*rows; r=np.floor(w); s=w-r; u=loc[:,0]*n+.5*(r%2); f=(u-np.floor(u)-.5)*2; d=np.sqrt(f**2+(s*1.15-.1)**2); return (l,[((d>.62)&(d<.98)&(s>.05),m2)]+([(loc[:,1]>.9,trim)] if trim else []))
    q.pat=pat; return q
def boathat(m,m2,X=12.6,H=5.4,Z=7.9,y=4.4,tip=-3,up=3.4,seat=None):
    """a little hull worn keel up; it bails the boat as well"""
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(tip); c=F.P(-.8,y,0); e=lambda a,u,z:c+R@V(a,u,z)*h; g=S.grp(); S.ell(e(0,.2,0),R,V(X*.80,H,Z)*h,m,2.4,g,'cap')
        for k in(1,-1): S.cone(e(X*.55*k,.8,0),e(X*1.02*k,up,0),3.6*h,.9*h,m,2.6,g)
        S.chain([e(X*1.08,up+.6,0),e(X*.62,H*.72+.9,0),e(0,H+.25,0),e(-X*.62,H*.72+.9,0),e(-X*1.08,up+.6,0)],[.75*h,.85*h,.9*h,.85*h,.75*h],m2,.3)
        for k in(1,-1): S.chain([e(X*1.04,up-.4,0),e(X*.62,.1,Z*.62*k),e(0,-.9,Z*1.0*k),e(-X*.62,.1,Z*.62*k),e(-X*1.04,up-.4,0)],[.8*h]*5,m2,.3)
    return go
def floats(ms,kind='belt',n=9,r=2.2,y=2.6,line=None,side=1):
    """painted cork floats on a cord: whoever goes over the side comes up again"""
    def go(F):
        b=F.b; S=F.S
        if kind=='belt':
            X,Z=prof(F,y); X,Z=X+1.6,Z+1.6; o=F.W(b.be[0]*.06,y,0); R=F.Rp; oval(F,o,R,X,Z,.6,line or CRUST)
            for i in range(n): a=2*math.pi*(i+.5)/n; q=o+R@V(math.cos(a)*X,0,math.sin(a)*Z); Q=frame(R@V(-math.sin(a)*X,0,math.cos(a)*Z),V(0,1,0)); S.ell(q,Q,(r*1.12,r*.92,r*.92),ms[i%len(ms)])
        else:   # across the body, shoulder to hip
            A0=[(b.sw*.80*side,b.tl*1.02),(b.sw*.42*side,b.tl*.86),(0,b.tl*.62),(-b.be[2]*.45*side,b.tl*.38),(-b.be[2]*.80*side,b.tl*.14)]
            for f in(1,-1):
                P=[]
                for z,yy in A0: X,Z=prof(F,yy); P.append(F.C(f*(X*math.sqrt(max(.05,1-min(.97,(z/(Z*1.05))**2)))+.8),yy,z))
                S.chain(P,[.6]*5,line or CRUST,.1)
                for i,q in enumerate(P): S.ell(q,frame(nrm(P[min(i+1,4)]-P[max(i-1,0)]),F.Rc@V(1,0,0)),(r*1.12,r*.92,r*.92),ms[i%len(ms)])
    return go
def wrap(m,L=.56,flare=3.4,knot=1,km=None,hem=None):
    """a length of old sail wound round the hips and knotted at one side"""
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*.55,0); s=knot; h=hem or (lambda t:1-.26*math.exp(-((t-(.25 if s>0 else .75))/.10)**2)); cloth(F,o,F.Rp@rz(-F.p.lean*.4),b.be[0]*.96+.4,max(b.pz,b.be[2])*.98+.4,(b.hip+F.yw*.55)*L,flare*F.p.flare,m,0,360,rows=6,cols=31,fold=5,depth=.07,hem=h)
        X,Z=prof(F,3); q=F.W(b.be[0]*.2,F.yw*.42,(Z+1.0)*s); S=F.S; S.ell(q,F.Rp,(2.2,1.9,1.7),km or m); [S.chain([q,q+F.Rp@V(1.2*k,-4,1.0*s)+A(*F.p.wind)*.2,q+F.Rp@V(2.2*k,-9,.8*s)+A(*F.p.wind)*.5],[1.0,1.7,1.2],km or m,.4) for k in(1,-1)]
    return go
def feet(skin): return dict(shoe='slipper',boot=skin)

# ---------------------------------------------------------------- shared props
def stool(F,H=None,m=WOODL,r=6.5):
    h=(F.b.hip+F.p.bob-5.2) if H is None else H; o=F.W(-1.5,0,0)*A(1,0,1); S=F.S; S.cone(o+V(0,h-1.2,0),o+V(0,h-1.0,0),r,r,m)
    for a in(.6,2.7,4.8): S.cone(o+V(math.cos(a)*r*.6,h-1.5,math.sin(a)*r*.6),o+V(math.cos(a)*r*.95,.9,math.sin(a)*r*.95),1.2,1.0,WOOD)
def block(F,m=WOODL,X=7,Z=8): h=F.b.hip+F.p.bob-4.8; o=F.W(-2,0,0)*A(1,0,1); F.S.box(o+V(0,h/2,0),F.Rp,(X,h/2,Z),1.0,m)
def breath(F,n=3,m=None):
    """a puff in cold air"""
    for i in range(n): F.S.ell(F.P(11+4.2*i,-4.4+1.0*i,.6*(-1)**i),F.Rh,V(1,.85,1)*(1.3+.8*i),m or SUDS)
def line(F,a,b,r=.42,m=None,sag=0): F.S.chain([a,(a+b)/2-V(0,sag,0),b],[r]*3,m or LINE,.1)
def seatskirt(m,L=.80,**k):
    """a long skirt that stops at the ground when its owner sits down"""
    full=skirt(m,L=L,**k)
    def go(F):
        if not F.p.get('sit'): return full(F)
        y=F.W(0,F.yw*.85,0)[1]; skirt(m,L=min(L,max(.2,(y-5.5)/(F.b.hip+F.yw*.85))),**k)(F)
    return go
