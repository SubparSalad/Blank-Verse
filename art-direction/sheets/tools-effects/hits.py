"""What a blow looks like where it lands. Anchor: the point of contact."""
from fx import *
def ang(n,seed,a0=0,span=360,j=.3): q=rng(seed); return [a0+span*(i+.5+q.uniform(-j,j))/n for i in range(n)]
def rays(n,L,w,seed,j=.35,a0=0,span=360,short=.52):
    q=rng(seed); return [(a,L*(1 if i%2==0 else short)*q.uniform(1-j,1.02),w*q.uniform(.8,1.12)) for i,a in enumerate(ang(n,seed+50,a0,span))]
def sq(P,s,c=(0,0),tilt=0):
    """flatten a set of points: s=(x,y)"""
    P=np.asarray(P,float)-c; t=math.radians(tilt); R=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]); return (P*np.array(s))@R.T+c
def burst(f,k,R,n=12,seed=0,ramp='hit',w=None,c=(0,0),s=(1,1),tilt=0,a0=0,span=360,ring=True,bits=9,long=None):
    """one blow in up to six drawings. R: reach at its widest. long: angles of a few points that shoot out far"""
    c=np.asarray(c,float); w=w or R*.115; q=rng(seed*13+k); S=lambda P:sq(P,s,c,tilt); L=[]
    ry_=rays(n,R,w,seed,a0=a0,span=span)
    if long: ry_+=[(a+q.uniform(-2,2),R*l,w*1.15) for a,l in long]
    if k==0:
        L=[(lambda P,W:(S(P),W))(*spk(c,c+pol(l*.62,a),ww*1.5)) for a,l,ww in ry_[::2]+(ry_[-len(long):] if long else [])]; L.append((np.array([c,c+[.01,0]]),R*.25)); f.lines(L,ramp,lev=lambda v,t:v*2.4+.42)
    if k==1:
        L=[(lambda P,W:(S(P),W))(*spk(c,c+pol(l,a),ww)) for a,l,ww in ry_]; L.append((np.array([c,c+[.01,0]]),R*.27)); f.lines(L,ramp,lev=lambda v,t:v*1.8+.12)
    if k==2:
        L=[(lambda P,W:(S(P),W))(*spk(c+pol(R*.30,a),c+pol(l*1.12,a),ww*.85,peak=.35)) for a,l,ww in ry_]; f.lines(L,ramp,lev=lambda v,t:v*1.5+.10)
        if ring: g=q.uniform(0,360); f.lines([(S(arcp(c,R*.22,R*.22,g,g+235)),np.sin(np.linspace(.1,.95,40)*math.pi)*R*.075)],ramp,lev=lambda v,t:v*.9+.25)
    if k==3:
        L=[(lambda P,W:(S(P),W))(*spk(c+pol(R*.62,a),c+pol(l*1.22+R*.10,a),ww*.55,peak=.4)) for a,l,ww in ry_ if l*1.22>R*.66]; f.lines(L,ramp,lev=lambda v,t:v*1.3+.12)
        if ring:
            for i in range(3): g=q.uniform(0,360); f.lines([(S(arcp(c,R*.36,R*.36,g,g+q.uniform(35,70))),np.sin(np.linspace(.08,.96,40)*math.pi)*R*.045+.1)],ramp,lev=lambda v,t:v*.8+.15)
    if k==4:
        L=[(lambda P,W:(S(P),W))(*spk(c+pol(l*1.0,a),c+pol(l*1.30+R*.05,a),max(ww*.32,.7),peak=.5)) for i,(a,l,ww) in enumerate(ry_) if l>R*.6 and i%4!=1]; f.lines(L,ramp,lev=lambda v,t:v*1.0+.12)
    if k>=2:
        m=[0,0,bits,bits,int(bits*.8),int(bits*.55)][k]
        f.dots([(*S(np.array([c+pol(R*q.uniform([0,0,.45,.6,.75,.85][k],[0,0,1.0,1.15,1.25,1.3][k]),a0+q.uniform(0,span))]))[0],int(q.integers(1,5 if k<4 else 3)),int(q.integers(1,3 if k<4 else 2))) for _ in range(m)],ramp)
    return f
def gleam(f,c,r,ramp='hit',w=1.6,rot=0):
    c=np.asarray(c,float); f.star(c,[(rot+90*i,r*(1 if i%2 else .62),w) for i in range(4)],w*1.2,ramp,lev=lambda v,t:v*2+.3)
def verve(f,x,y,z,tilt=0,ramp='navy'):
    """Verve coming back: a drawn drop of blue light, point uppermost, with a pale heart. z: height"""
    r=z*.29; t=math.radians(tilt); R=lambda a,b:(x+a*math.cos(t)-b*math.sin(t),y+a*math.sin(t)+b*math.cos(t))
    a=np.radians(np.linspace(148,392,30)); P=[R(r*math.cos(q),r*math.sin(q)) for q in a]
    P+=[R(r*.52,r*1.20),R(r*.20,r*1.72),R(-r*.10,r*2.45),R(-r*.30,r*1.60),R(-r*.60,r*1.08)]
    hx,hy=R(-r*.24,r*.22); f.poly(P,lambda X,Y:np.clip(1.22-np.hypot(X-hx,Y-hy)/(r*1.45),0,.999),ramp,edge='ink',th=.45)
    f.dots([(*R(-r*.38,r*.16),4,2),(*R(-r*.52,-r*.18),3)],ramp)
def rock(f,x,y,s,seed,yaw=0,ramp=None,squash=.8):
    """an angular chip, cut fresh each time"""
    q=rng(seed); m=ramp or STONE; n=N(); g=n.grp(); R=ry(q.uniform(0,360))@rx(q.uniform(0,360))@rz(q.uniform(0,360)); pts=[(s*q.uniform(.72,1.1)*math.cos(a),s*q.uniform(.6,1.0)*squash*math.sin(a)) for a in np.linspace(0,TAU,int(q.integers(5,7)),False)+q.uniform(0,.5)]
    n.plate((x,y,0),R,pts,s*q.uniform(.30,.5),s*.10,m); f.solid(n)
STONE=Mat(R_['stone'],bias=.14,gain=1.0); SAND=Mat('6a4e34 94714e bd9a70 dcc096 f4e2bc',bias=.03)
def rocks(f,P,m=None):
    """many chips in one go: (x,y,size,seed)"""
    n=N(); m=m or STONE
    for x,y,s,sd in P:
        q=rng(sd); R=ry(q.uniform(0,360))@rx(q.uniform(0,360)); c=int(q.integers(5,7)); pts=[(s*q.uniform(.75,1.1)*math.cos(a),s*q.uniform(.6,.95)*math.sin(a)) for a in np.linspace(0,TAU,c,False)]
        n.plate((x,y,0),R,pts,s*q.uniform(.28,.5),s*.08,m)
    f.solid(n)
def fall(n,seed,v,t,g=26,a0=20,span=140,c=(0,0),vj=.5):
    """thrown things: where n pieces are after t beats"""
    q=rng(seed); o=[]
    for i in range(n): a=math.radians(a0+span*(i+q.uniform(.1,.9))/n); s=v*q.uniform(1-vj,1); o.append((c[0]+s*math.cos(a)*t,c[1]+s*math.sin(a)*t-g*t*t/2,s*math.cos(a),s*math.sin(a)-g*t))
    return o
def streaks(f,P,ln,w,ramp,lev=None):
    L=[]
    for x,y,vx,vy in P: d=np.array([vx,vy]); d=d/(np.linalg.norm(d)+1e-9); L.append(spk((x,y),(x-d[0]*ln,y-d[1]*ln),w))
    f.lines(L,ramp,lev=lev or (lambda v,t:.95-.75*t+v*.2),th=.34)
def straw(f,P,ln,seed,ramp='straw'):
    q=rng(seed); L=[]
    for x,y,*_ in P: a=q.uniform(0,360); l=ln*1.25*q.uniform(.6,1.1); b=q.uniform(-.25,.25); d=pol(l/2,a); t=np.linspace(-1,1,8)[:,None]; L.append((np.array([x,y])+d*t+np.array([-d[1],d[0]])*b*.6*(1-t*t),np.linspace(.8,.5,8)))
    f.lines(L,ramp,lev=lambda v,t:v*.5+.35+.2*t,edge='ink')
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    F=[burst(Fx(80,80),k,30,12,seed=2,bits=7) for k in range(5)]; add('Light hit','2 3 3 3 3',F,'The first and second blow of a combo')
    F=[]
    for k in range(6): f=Fx(124,124); burst(f,k,47,16,seed=5,bits=13); F.append(f)
    add('Heavy hit','3 4 4 4 4 3',F,'Axe, hammer, a big foe')
    F=[]
    lg=[(18,1.5),(108,1.35),(198,1.45),(288,1.3)]
    for k in range(7):
        f=Fx(216,204)
        if k<6: burst(f,k,54,18,seed=9,bits=16,long=lg)
        if 1<=k<=5:   # the four lines run out sideways from the last blow of a combo
            q=rng(90+k)
            for j in range(4):
                for sd in(1,-1): a=np.array([sd*[0,58,62,68,74,80][k],(j-1.5)*5.8]); b=a+[sd*[0,16,20,16,10,5][k]*(1-.16*abs(j-1.5)),(j-1.5)*1.4]; f.lines([spk(a,b,[0,1.3,1.2,1.0,.9,.8][k],peak=.3)],'hit',lev=lambda v,t:v*.8+.3,th=.36)
        if k==6: q=rng(77); f.dots([(*pol(q.uniform(50,76),q.uniform(0,360)),int(q.integers(0,3))) for _ in range(9)],'hit')
        F.append(f)
    add('Last hit of a combo','3 4 4 4 4 3 3',F,'Freeze the picture 7 ticks on the second drawing')
    F=[]
    for k in range(5):   # a blade: one long sliver across, then it parts
        f=Fx(140,120); a=-38; u,n_=pol(1,a),pol(1,a+90); q=rng(30+k)
        if k==0: f.lines([(np.stack([u*x for x in np.linspace(-34,40,30)]),2.8*np.sin(np.linspace(.03,.97,30)*math.pi)**.7)],'hit',lev=lambda v,t:v*2+.4)
        if k==1: f.lines([(np.stack([u*x+n_*2.5*math.sin((x+56)/112*math.pi) for x in np.linspace(-56,56,40)]),5.2*np.sin(np.linspace(.02,.98,40)*math.pi)**1.3)]+[spk((0,0),pol(l,g),2.6) for g,l in((52,22),(232,19),(20,13),(200,12))],'hit',lev=lambda v,t:v*1.7+.1)
        if k==2:
            for s in(1,-1): f.lines([(np.stack([u*x+n_*s*(1.2+4.0*math.sin((x+60)/120*math.pi)) for x in np.linspace(-58,60,40)]),1.7*np.sin(np.linspace(.02,.98,40)*math.pi)**1.1)],'hit',lev=lambda v,t:v*1.4+.12)
            f.lines([spk(pol(8,g),pol(l,g),1.8,peak=.3) for g,l in((50,25),(233,22),(12,16),(196,16))],'hit',lev=lambda v,t:v*1.2+.12)
        if k==3:
            for s,x0,x1 in((1,-52,-14),(1,22,62),(-1,-34,8),(-1,30,54)): f.lines([(np.stack([u*x+n_*s*(3+5*math.sin((x+60)/120*math.pi)) for x in np.linspace(x0,x1,20)]),1.1*np.sin(np.linspace(.05,.95,20)*math.pi))],'hit',lev=lambda v,t:v+.12)
        if k==4: f.lines([spk(u*x+n_*y,u*(x+l)+n_*y*1.1,.8,peak=.5) for x,y,l in((-58,5,12),(44,7,14),(-20,-9,9),(20,-8,8))],'hit',lev=lambda v,t:v+.12)
        if k>=2: f.dots([(*(u*q.uniform(-46,54)+n_*q.uniform(-15,15)),int(q.integers(1,4)),int(q.integers(1,3 if k<4 else 2))) for _ in range([0,0,9,8,6][k])],'hit')
        F.append(f)
    add('Cut','2 3 4 3 3',F,'Blades and claws. Turn it with the swing: mirror it for a rising cut')
    F=[]
    for k in range(5):   # a point: small star, and lines that come out of the far side
        f=Fx(150,84,56); q=rng(40+k); burst(f,min(k,5),[17,22,22,22,22][k],8,seed=4,bits=[0,0,3,4,3][k],ring=k<3)
        if k:
            f.lines([spk((g0,o),(g0+l,o*1.9),w,peak=.18) for g0,o,l,w in [(([0,12,24,40,58][k])+q.uniform(-3,3),(j-1.5)*5.0,[0,46,46,30,16][k]*(1-.17*abs(j-1.5)),[0,2.0,1.6,1.1,.8][k]) for j in range(4)]],'hit',lev=lambda v,t:v*1.3+.12+.1*(1-t))
        F.append(f)
    add('Thrust','2 3 4 3 3',F,'Spear and arrow. The lines leave on the far side')
    F=[]
    for k in range(6):   # something heavy and dull: the air is pushed out in a ring
        f=Fx(148,112); burst(f,k,[34,40,42,42,42,42][k],10,seed=6,w=6.4,s=(1.12,.82),bits=[0,0,6,7,6,5][k],ring=False)
        if 1<=k<=4:
            r=[0,33,46,56,63][k]; q=rng(60+k); g=q.uniform(0,360); segs=[(g,g+345)] if k==1 else [(g+i*120+q.uniform(-14,14),g+i*120+[0,0,96,60,28][k]) for i in range(3)]
            for a,b in segs: f.lines([(sq(arcp((0,0),r,r,a,b,60),(1.1,.74)),np.sin(np.linspace(.04,.96,60)*math.pi)**.5*[0,2.4,2.0,1.4,.9][k]+.05)],'steam',lev=lambda v,t:v*.9+.3)
        F.append(f)
    add('Blunt hit','3 4 4 4 4 3',F,'Hammer, staff, fists and pillows')
    F=[]
    for k in range(7):   # metal: sparks that fly far and drop
        f=Fx(150,134,58,68)
        if k<4: burst(f,k,[20,24,24,22][k],9,seed=11,bits=0,ring=k<3)
        if k: P=fall(15,3,64,[0,.26,.52,.80,1.08,1.36,1.62][k],62,-28,200); P=[p for i,p in enumerate(P) if i%7>=k-3]; streaks(f,P,[0,15,14,11,9,6,3][k],[0,1.5,1.3,1.1,1.0,.9,.8][k],'fire',lev=lambda v,t,kk=k:(1.0 if kk<4 else .82 if kk<6 else .6)-.55*t+v*.1)
        F.append(f)
    add('Hit on metal','2 3 4 4 4 4 4',F,'Machines and bells. Sparks fall back down')
    F=[]
    for k in range(6):
        f=Fx(150,104,72,44)
        if k<3: burst(f,k,[18,21,21][k],8,seed=12,bits=0,ring=False)
        if k:
            h=[(),(),[(-6,-2,5)],[(-14,3,5),(8,7,5)],[(-17,8,4),(12,13,4),(0,20,4)],()][k]
            if k<5: f.puffs(sum([cloud(x*[0,.6,.85,1.05,1.2][k],y*[0,.6,.9,1.25,1.6][k],r*[0,.9,1.1,.95,.62][k],6,i+k*9,z=-i) for i,(x,y,r) in enumerate([(-14,2,8),(9,4,9),(-2,11,7),(20,-2,5)])],[]),'sand',holes=h,seed=k,under=k<3)
            rocks(f,[(x,y,[0,4.4,3.0,3.6,2.5][i%5]+(1.8 if i%5==0 else 0),i*7+k*31) for i,(x,y,*_) in enumerate(fall(8,5,50,[0,.24,.50,.78,1.06,1.34][k],52,8,165)) if i%5!=0 or k<5])
        F.append(f)
    add('Hit on stone','3 4 4 5 5 5',F,'Stone skin, walls, shells. Every chip turns')
    F=[]
    for k in range(6):
        f=Fx(120,110,60,50)
        if k<3: burst(f,k,[16,19,19][k],8,seed=14,bits=0,ring=False)
        if k:
            T=[0,.22,.48,.78,1.10,1.44][k]; P=fall(15,8,48,T,26,-10,200)
            straw(f,[p for i,p in enumerate(P) if i%8<9-k],[0,9,9,8,8,7][k],k+4)
            f.puffs(sum([cloud(x,y,[0,4.6,4.4,3.8,3.0,2.2][k],5,i+k) for i,(x,y,*_) in enumerate(fall(4,21,34,T,14,20,150))],[]),'paper',edge='ink',seed=k)
        F.append(f)
    add('Hit on cloth and straw','2 4 4 5 6 6',F,'Coats, uniforms, padded machines. Stuffing drifts')
    F=[]
    for k in range(6):
        f=Fx(140,104,70,50); q=rng(70+k)
        if k<2: burst(f,k,[15,17][k],7,seed=15,bits=0,ring=False)
        if k and k<4:   # a crown of jelly thrown up, then strands, then drops
            L=[]
            for i,a in enumerate(ang([0,11,9,7][k],k+80,j=.35)): l=[0,24,31,36][k]*q.uniform(.7,1.05); r0=[0,6,13,24][k]; P=np.stack([pol(r,a) for r in np.linspace(r0,l,10)]); L.append((P,np.concatenate([np.linspace([0,3.4,2.2,1.0][k],[0,1.3,.8,.6][k],7),[ [0,2.4,2.3,2.0][k]*.7,[0,3.0,2.9,2.4][k],[0,2.4,2.2,1.8][k]]])))
            if k==1: L.append((arcp((0,0),8,8,0,360,40),2.4))
            f.lines(L,'goo',lev=lambda v,t,X,Y:.30+.35*v+.018*(Y-X*.6)*.6,edge='ink',under=k<2)
        if k>=3:
            for i,(x,y,*_) in enumerate(fall(9,16,44,[0,0,0,.85,1.15,1.45][k],40,-10,200)): r=[0,0,0,2.6,2.2,1.6][k]*q.uniform(.6,1.1); f.lines([([(x,y),(x,y+r*1.1)],[r,r*.45])],'goo',lev=lambda v,t:.35+.5*v*t+.2*v,edge='ink')
        F.append(f)
    add('Hit on jelly','2 4 4 5 5 5',F,'Soft foes. Strands first, then drops')
    F=[]
    for k in range(4):
        f=Fx(72,72); q=rng(k)
        if k<2: f.lines([spk((0,0),pol(l*[.6,1][k],a),w) for a,l,w in((35,20,2.6),(128,17,2.4),(212,14,2.2),(300,12,2.0),(80,9,2.0))]+[([(0,0),(.01,0)],[4.6,3.2][k])],'steel',lev=lambda v,t:v*1.6+.28)
        if k==2: f.lines([spk(pol(9,a),pol(l,a),1.4,peak=.4) for a,l in((36,25),(130,22),(214,18),(298,16))]+[(arcp((0,0),6,6,140,330),1.0)],'steel',lev=lambda v,t:v*1.1+.2)
        if k==3: f.lines([spk(pol(20,a),pol(l,a),.8,peak=.4) for a,l in((36,28),(130,25),(214,23))],'steel',lev=lambda v,t:v+.2)
        F.append(f)
    add('No use','2 3 3 3',F,'A blow that bounces off armour. Small and cold on purpose')
    F=[]
    for k in range(5):   # guard: a short bowed wall of air in front of the weapon
        f=Fx(84,108,30); q=rng(20+k); H=[28,38,43,46,48][k]; X=[0,4,6,8,10][k]
        for j in range([1,3,3,3,2][k]):
            g=[(-1,1)] if k<2 else [(-1,-.18),(.12,1)] if k==2 else [(-.95,-.5),(.45,.85)] if k==3 else [(-.8,-.6),(.62,.8)]
            for a,b in g: y=np.linspace(a,b,30); f.lines([(np.stack([X-j*6.0+13*np.cos(y*1.25)-8,y*H*(1-.13*j)],1),[4.6,3.0,2.1,1.4,.9][k]*(1 if j==0 else .5)*np.sin(np.linspace(.04,.96,30)*math.pi)**.6+.05)],'snow',lev=lambda v,t:v*1.1+.25)
        if k==1: f.lines([spk((9,y),(9+l,y*1.5),1.8) for y,l in((0,20),(13,15),(-13,15),(25,10),(-25,10))],'snow',lev=lambda v,t:v*1.2+.3)
        if k==2: f.lines([spk((18,y),(18+l,y*1.35),1.2,peak=.3) for y,l in((0,18),(18,13),(-18,13),(33,8),(-33,8))],'snow',lev=lambda v,t:v*1.2+.3)
        F.append(f)
    add('Guard','2 3 4 4 3',F,'In front of the raised weapon')
    F=[]
    for k in range(7):   # a guard timed to the hit gives back Verve: one note jumps out
        f=Fx(112,124,34,56); q=rng(26+k)
        if k<5:
            H=[30,44,50,54,56][k]
            for j in range([1,4,4,4,3][k]):   # four bowed lines
                g=[(-1,1)] if k<2 else [(-1,-.2),(.08,1)] if k==2 else [(-.95,-.45),(.35,.9)] if k==3 else [(-.85,-.6),(.6,.82)]
                for a,b in g: y=np.linspace(a,b,34); f.lines([(np.stack([[2,8,12,15,18][k]-j*[0,4.2,4.8,5.0,5.0][k]+15*np.cos(y*1.2)-9,y*H*(1-.07*j)],1),([5.6,3.8,2.2,1.5,1.0][k] if j==0 else 1.15)*np.sin(np.linspace(.04,.96,34)*math.pi)**.6+.05)],'gold',lev=lambda v,t:v*1.2+.25)
            if k in(1,2): f.lines([spk((14,y),(14+l,y*1.5),2.0,peak=.2) for y,l in((0,30),(15,22),(-15,22),(30,14),(-30,14))],'gold',lev=lambda v,t:v*1.3+.25)
        if k: verve(f,[0,6,10,12,13,13,13][k],[0,16,28,37,42,44,45][k],[0,19,25,25,24,22,19][k],tilt=[0,26,11,-6,-11,-5,0][k])
        if k in(5,6): f.dots([(13+q.uniform(-12,12),46+q.uniform(-12,12),int(q.integers(2,5))) for _ in range(5)],'gold')
        F.append(f)
    add('Guard, well timed','2 3 4 4 5 6 6',F,'A well timed guard gives Verve back, so a drop of it jumps out')
    F=[]
    for k in range(5):   # light on the ground: flat steps of light, no blur
        f=Fx(180,60); q=rng(k); r=[52,74,68,54,36][k]; X,Y=f.grid((0,f.H*SS,0,f.W*SS)); a=np.arctan2(Y*3.1,X); e=1+.022*np.sin(5*a+k)+.014*np.sin(9*a+k*2.1); d=np.hypot(X,Y*3.1)/(r*e); m=d<1
        if k>=3: m&=d<[0,0,0,.88,.8][k]
        f.put(m,np.clip((1-d)*[1.6,1.35,1.05,.85,.6][k]+.02,0,.999),'gold',th=.5); F.append(f)
    add('Light on the ground','2 6 10 14 18',F,'Lay it on the floor under the hit, brightening what is there. Full in 2 ticks, gone in 50',layer='ground, add light')
    return R
if __name__=='__main__':
    import book; book.make('hits','Hits','# drawings. What a blow looks like where it lands, on a layer of its own so any hero or foe can use it. Times are in sixtieths of a second.',rows(),'where the blow lands')
