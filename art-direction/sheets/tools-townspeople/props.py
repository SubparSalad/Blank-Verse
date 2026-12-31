"""Things people carry and use. Each takes the figure first; hands are F.w[1] (right) and F.w[-1] (left), forearm directions F.a."""
from parts import *
CRUST=Mat('5a2d14 8f4c1e c47a2c e6a94a f8d583'); GREENV=M('5d8a3c'); FIREC=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.2)
def drum(S,c,R,H,r0,r1,m,n=3,g=None):
    """flat-ended round vessel: base at c, axis R[:,1], radius r0 at the base and r1 at the rim"""
    g=S.grp() if g is None else g; Q=frame(R[:,0],R[:,2]); N=12
    for i in range(n): t=(i+.5)/n; r=r0+(r1-r0)*t; S.plate(c+R[:,1]*H*t,Q,[(math.cos(j*2*math.pi/N+.26)*r,math.sin(j*2*math.pi/N+.26)*r) for j in range(N)],H/n*.5,.35,m,.8,g)
    return g
def cane(F,h=1,m=WOOD,top='knob',foot=None,L=None):
    w=F.w[h]; f=foot if foot is not None else w*A(1,0,1)+F.Rp@V(2.5,0,0); f=A(f[0],1.0,f[2]); d=nrm(w-f); S=F.S; S.cone(f,w+d*3.0,1.15,1.35,m)
    if top=='knob': S.ell(w+d*3.6,F.Rp,(1.9,1.7,1.9),m)
    if top=='crook': S.chain([w+d*2.5,w+d*6,w+d*7.4+F.Rp@V(2.2,0,0),w+d*5.4+F.Rp@V(4.0,0,0)],[1.25,1.25,1.2,1.0],m,.4)
    if top=='wrench':   # Gran's yard spanner, jaws up
        t=w+d*7; S.cone(w-d*2,t,1.3,1.7,IRON); R=frame(d,F.Rp@V(0,0,1)); 
        S.ell(t+d*1.5,R,(3.2,3.6,1.7),STEEL,.6)
        for k in(1,-1): S.chain([t+d*1.5+R[:,1]*2.4*k,t+d*5.0+R[:,1]*3.4*k,t+d*7.6+R[:,1]*2.3*k],[1.7,1.6,1.1],STEEL,.5)
def wrench(F,h=1,L=14):
    w=F.w[h]; a=F.a[h]; d=nrm(np.cross(a,F.Rp@V(0,0,1))*1.0+V(0,.6,0)+a*.3); S=F.S; S.cone(w-d*4,w+d*L*.6,1.2,1.4,IRON); t=w+d*L*.62; R=frame(d,F.Rp@V(0,0,1)); S.ell(t,R,(3,3.2,1.5),STEEL)
    for k in(1,-1): S.chain([t+R[:,1]*2.1*k,t+d*3.2+R[:,1]*3.0*k,t+d*5.2+R[:,1]*2.0*k],[1.5,1.4,1.0],STEEL,.5)
def rod(F,h=1,d=(0,1,0),a=10,b=10,m=WOOD,r=1.1,world=False):
    w=F.w[h]; D=nrm(A(*d) if world else F.Rp@A(*d)); F.S.cone(w-D*b,w+D*a,r,r,m); return w,D
def ladle(F,h=1,d=(.5,-1,0),L=13):
    w=F.w[h]; D=nrm(F.Rp@A(*d)); F.S.cone(w-D*3,w+D*L,.8,.7,IRON); q=w+D*L; F.S.ell(q,F.Rp,(2.7,2.0,2.7),STEEL); F.S.ell(q+V(0,.9,0),F.Rp,(2.0,1.0,2.0),FIREC)
def pot(F,at=(15,0),y=0,r=9.5,H=11,m=IRON,soup=FIREC,steam=0):
    """a yard cauldron on the ground in front"""
    S=F.S; o=F.Rp@V(at[0],0,at[1])+V(0,y,0)+V(F.p.dx,0,0); S.ell(o+V(0,H*.52,0),F.Rp,(r,H*.56,r),m); S.add(5,[*(o+V(0,H*.95,0)),*F.Rp[:,0],*F.Rp[:,2],r*.86,1.2,1.0],o+V(0,H,0),r*1.4,m); S.ell(o+V(0,H*.98,0),F.Rp,(r*.82,2.3,r*.82),soup)
    for k in range(3): a=k*2.1+.5; S.cone(o+V(math.cos(a)*r*.6,2.6,math.sin(a)*r*.6),o+V(math.cos(a)*r*.75,0.6,math.sin(a)*r*.75),1.2,.9,m)
def bowl(F,h=1,m=WOODL,fill=FIREC,up=2.6): c=F.w[h]+V(0,up,0); F.S.ell(c,F.Rp,(4.2,2.5,4.2),m); F.S.ell(c+V(0,1.3,0),F.Rp,(3.4,1.6,3.4),fill)
def pie(F,h=1,up=3.0,r=6.6,m=CRUST):
    c=F.w[h]+V(0,up,0); S=F.S; S.cone(c,c+V(0,.8,0),r*.72,r*.86,IRON); S.ell(c+V(0,2.0,0),F.Rp,(r,2.7,r),m); 
    for i in range(12): a=i*math.pi/6; S.ell(c+V(math.cos(a)*r*.93,1.6,math.sin(a)*r*.93),F.Rp,(1.5,1.1,1.5),m)
    for a in(0,2.1,4.2): S.cone(c+V(math.cos(a)*1.2,4.5,math.sin(a)*1.2),c+V(math.cos(a)*3.6,4.0,math.sin(a)*3.6),.55,.45,LEAD)
def tray(F,up=1.2,X=6.5,Z=11,m=WOODL,load='pies',fwd=1.0,n=6):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(fwd,0,0)+V(0,up,0); S=F.S; S.box(c,F.Rp,(X,.8,Z),.4,m)
    for k in(1,-1): S.box(c+F.Rp@V(0,1.2,Z*k),F.Rp,(X,1.4,.6),.4,m); S.box(c+F.Rp@V(X*k,1.2,0),F.Rp,(.6,1.4,Z),.4,m)
    r=np.random.default_rng(2)
    for i in range(n):
        q=c+F.Rp@V((-.45 if i%2 else .45)*X,2.6,(-1+2*(i//2+.5)/(n/2))*Z*.8)
        if load=='pies': S.ell(q,F.Rp,(2.9,2.0,3.0),CRUST); S.ell(q+V(0,1.5,0),F.Rp,(1.0,.8,1.0),LEAD)
        if load=='buns': S.ell(q,F.Rp,(2.9,2.6,3.0),CRUST)
        if load=='fish': fish(S,q,F.Rp@V(.3,0,1),5)
        if load=='cups': S.cone(q,q+V(0,2.6,0),1.6,1.9,BRASS)
FISHM=Mat('26303c 46586a 7b93a3 b9cbcf eef4ea',gloss=.35)
def fish(S,c,d,L=7,m=None):
    d=nrm(A(*d)); m=m or FISHM; R=frame(d,V(0,0,1) if abs(d[1])>.8 else V(0,1,0)); S.ell(c,R,(L*.62,L*.30,L*.18),m); t=c-d*L*.58; S.tri(t,t-d*L*.36+R[:,1]*L*.26,t-d*L*.36-R[:,1]*L*.26,.4,m); S.ell(c+d*L*.40+R[:,2]*L*.13,R,(.5,.5,.5),IRON); S.ell(c+d*L*.40-R[:,2]*L*.13,R,(.5,.5,.5),IRON)
def basket(F,c,r=6,H=5.5,m=WOODL,load=None,handle=False):
    S=F.S; drum(S,c-V(0,H*.75,0),F.Rp,H*1.45,r*.70,r*.93,m); S.add(5,[*(c+V(0,H*.75,0)),*F.Rp[:,0],*F.Rp[:,2],r*.95,.9,1.0],c+V(0,H,0),r*1.4,m); r_=np.random.default_rng(4)
    if load:
        for i in range(7): a=i*2*math.pi/6; q=c+V(math.cos(a)*r*.52*(i<6),H*.95+(1.6 if i==6 else 0),math.sin(a)*r*.52*(i<6)); load(S,q,F)
    if handle: S.chain([c+F.Rp@V(0,H*.8,r*.9),c+F.Rp@V(0,H*.8+7,r*.55),c+F.Rp@V(0,H*.8+7,-r*.55),c+F.Rp@V(0,H*.8,-r*.9)],[.8]*4,m,.4)
TURN=Mat('6b3b55 9a5a78 d4b7a8 efe3cf fffbec'); CHEESE=Mat('7a4a16 b87d22 e2b03a f6d873 fff3b8')
def turnip(S,q,F): S.ell(q,F.Rp,(2.5,2.3,2.5),TURN); S.chain([q+V(0,2,0),q+V(.6,4.6,.4)],[.7,.9],GREENV,.2); S.chain([q+V(0,2,0),q+V(-.9,4.2,-.4)],[.6,.8],GREENV,.2)
def cheese(S,c,R,r=5.2,h=2.6,m=CHEESE,cut=False):
    for i in range(3): S.cone(c+R[:,1]*(h*(-.5+i*.5)),c+R[:,1]*(h*(-.5+i*.5)+.1),r,r,m) if False else None
    n=14; S.plate(c,frame(R[:,0],R[:,2]),[(math.cos(i*2*math.pi/n)*r,math.sin(i*2*math.pi/n)*r) for i in range(n)],h*.5,.5,m)
def bread(S,q,d,L=9,m=CRUST): d=nrm(A(*d)); R=frame(d,V(0,1,.01)); S.ell(q,R,(L*.6,L*.22,L*.24),m); [S.cone(q+d*t*L*.25+V(0,L*.2,0)-R[:,2]*1.0,q+d*(t*L*.25+.8)+V(0,L*.2,0)+R[:,2]*1.0,.45,.45,CREAM) for t in(-1,0,1)]
def ropecoil(F,c,R,r=5.2,m=None):
    m=m or Mat('4a3115 7d5a26 b0863c d8b361')
    for i in range(3): F.S.ring(c+R[:,2]*(i-1)*1.1,R,r-.4*i,.85,m,1.25)
def sack(F,c,R,X=9,Y=6.5,Z=6.5,m=None,tie=True,sag=.8):
    m=m or CREAM; S=F.S; g=S.grp(); S.ell(c,R,(X*.8,Y,Z),m,3,g,'mid'); S.ell(c+R[:,0]*X*.5-R[:,1]*sag,R,(X*.6,Y*.95,Z*.95),CREAM,3,g); S.ell(c-R[:,0]*X*.5-R[:,1]*sag,R,(X*.6,Y*.92,Z*.95),CREAM,3,g)
    for a in(1,-1):
        for b in(1,-1): S.cone(c+R[:,0]*X*1.0*a+R[:,2]*Z*.55*b-R[:,1]*sag,c+R[:,0]*X*1.16*a+R[:,2]*Z*.75*b,1.7,.7,CREAM)
def tankard(F,h=1,m=WOODL): w=F.w[h]+F.Rp@V(1.6,.6,0); F.S.cone(w-V(0,2.2,0),w+V(0,2.6,0),2.5,2.5,m); F.S.ell(w+V(0,4.6,0),F.Rp,(2.6,1.3,2.6),WHITE)
def mug(F,h=1,m=WHITE): w=F.w[h]+F.Rp@V(1.6,.8,0); F.S.cone(w-V(0,1.0,0),w+V(0,1.4,0),1.9,2.1,m)
def cloth_(F,h=1,m=WHITE,L=9):
    w=F.w[h]; q=F.Rp; F.S.chain([w+V(0,1,0),w+q@V(.6,-L*.5,1),w+q@V(.4,-L,1.4)],[1.2,2.2,2.6],m,.5)
def broom(F,foot,h=1):
    w=(F.w[1]+F.w[-1])/2; f=F.Rp@V(foot[0],0,foot[1])+V(0,1.5,0); d=nrm(F.w[h]-f); S=F.S; S.cone(f+d*7,F.w[h]+d*8,1.0,1.0,WOODL); g=S.grp(); S.cone(f+d*8,f+d*1.2,1.8,4.0,CRUST,1,g); S.cone(f+d*7.6,f+d*6.4,2.6,2.7,LEA)
def halberd(F,h=1,foot=None,top=34,m=WOOD,d=None):
    w=F.w[h]; f=(F.Rp@V(foot[0],0,foot[1])+V(F.p.dx,.6,0)) if foot is not None else w-V(0,1,0)*w[1]; D=nrm(w-f) if d is None else nrm(F.Rp@A(*d)); S=F.S; S.cone(f,w+D*top,1.25,1.25,m); t=w+D*(top+2); R=frame(F.Rp@V(.72,0,.70),D)
    S.cone(t-D*4,t+D*3,1.9,1.7,IRON); S.cone(t+D*3,t+D*13,1.9,.2,STEEL); S.plate(t,R,[(1,3.5),(5,6),(8.5,6.5),(9.5,0),(8,-6),(4.5,-5),(1,-2.5)],.4,.3,STEEL); S.plate(t,frame(-R[:,0],R[:,1]),[(1,2.6),(4,1.8),(7,-1.8),(4,-1.4),(1,-2)],.4,.3,IRON)
def book(F,c,R,X=4.2,Y=5.4,m=None,open_=False):
    m=m or M('7a2f2c'); S=F.S
    if open_:
        for k in(1,-1): Q=R@ry(-18*k); S.box(c+Q[:,2]*Y*.52*k,Q,(X,.6,Y*.5),.3,m); S.box(c+Q[:,2]*Y*.5*k+V(0,.9,0),Q,(X*.9,.5,Y*.45),.3,WHITE)
    else: S.box(c,R,(X,Y,1.3),.4,m); S.box(c+R[:,0]*.5,R,(X*.92,Y*.9,1.0),.3,WHITE)
def pinwheel(F,h=1,spin=0,m1=None,m2=None):
    w=F.w[h]; S=F.S; D=nrm(V(0,1,0)+F.Rp@V(.15,0,0)); t=w+D*11; S.cone(w-D*2.5,t,.75,.75,WOODL); q=nrm(VIEWI@V(0,0,1)); u=nrm(np.cross(V(0,1,0),q)); v_=np.cross(q,u); m1=m1 or M('3e74a8'); m2=m2 or WHITE; c=t+q*1.4
    for i in range(4):
        a=math.radians(spin+90*i); e=lambda r,b: c+(u*math.cos(a+b)+v_*math.sin(a+b))*r
        S.tri(c,e(6.6,.05),e(4.4,.85),.45,m1 if i%2 else m2,.1); 
    S.ell(c+q*.8,F.Rp,(1,1,1),BRASS)
VIEWI=np.linalg.inv(VIEW)
def lantern(F,h=1,drop=5):
    w=F.w[h]; c=w-V(0,drop+3.4,0); S=F.S; S.ring(w-V(0,drop*.4,0),frame(F.Rp@V(0,0,1),V(0,1,0)),2.4,.5,IRON); S.box(c,F.Rp,(2.7,3.4,2.7),.6,FIREC); S.cone(c+V(0,3.6,0),c+V(0,5.4,0),3.1,1.0,IRON); S.box(c-V(0,3.8,0),F.Rp,(3.1,.7,3.1),.4,IRON)
    for a in(1,-1):
        for b in(1,-1): S.cone(c+F.Rp@V(2.6*a,-3.6,2.6*b),c+F.Rp@V(2.6*a,3.6,2.6*b),.5,.5,IRON)
def bucket(F,c,m=WOODL,fill=None,r=4.6,H=7):
    S=F.S; drum(S,c-V(0,H*.5,0),F.Rp,H,r*.8,r*.97,m); [S.add(5,[*(c+V(0,H*t,0)),*F.Rp[:,0],*F.Rp[:,2],r*(.92+.12*t),.6,1.0],c,r*1.6,IRON) for t in(-.3,.45)]
    S.ell(c+V(0,H*.62,0),F.Rp,(r*.8,1.0,r*.8),fill or LEAD)
def crate(F,c,X=7,Y=5,Z=8,m=WOODL,load=None):
    S=F.S; S.box(c,F.Rp,(X,Y,Z),.5,m); [S.box(c+V(0,Y*t,0),F.Rp,(X+.5,.7,Z+.5),.3,WOOD) for t in(-.8,.8)]
    if load: r=np.random.default_rng(1); [load(S,c+F.Rp@V((i%3-1)*X*.55,Y+1.2,(i//3-1)*Z*.6),F) for i in range(9)]
