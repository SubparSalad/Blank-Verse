"""Things that fly, are thrown, or are knocked loose. Drawn flying to the right; mirror for the other way."""
from hits import *
from kit import frame
SILV=Mat('343a50 5e677e 959db0 d2d6da fffff4',gloss=.25,bias=.04); SHAFT=Mat('3a2016 6e4426 a87446 d8aa70',bias=.1); FLE=Mat('4a4e64 7c8298 b4bac8 e8eaec fffffa',bias=.12)
RFLE=Mat('4a1014 8c2420 c84a34 f0906c',bias=.12); IRON=Mat('22242e 454a58 787f8c b4b9bf eef0ee',gloss=.2); CLAY=Mat('43180e 7a321a b45a2c dc8c50 f6c48c',bias=.06); BRZ=Mat('2f1c10 6a4418 a8782a dcae48 fff0a4',gloss=.3)
MARB=Mat('5c4a5a 95808c c8b6b6 eee2d8 fffcf4',bias=.10); COAL=Mat('140e14 2a1e24 4a3436 74504a',bias=.0); ROPE=Mat('5a3e1e 94703a c8a45c ecd494',bias=.08)
def arrow(n,tip,a,roll=0,L=41,sh=SHAFT,fl=FLE,hd=SILV,cut=1.):
    d=np.array([math.cos(math.radians(a)),math.sin(math.radians(a)),0]); F=frame(d,A(.05,1,.1) if abs(d[1])<.9 else A(1,0,0)); T=np.array([tip[0],tip[1],0.])-d*L; P=lambda *v:T+F@A(*v)
    n.cone(P(0,0,0),P(L*cut-3,0,0),.62,.62,sh)
    if cut==1: n.cone(P(L-5,0,0),P(L-3.6,0,0),1.5,1.4,hd); n.cone(P(L-3.6,0,0),P(L,0,0),1.5,.2,hd)
    for k in(0,120,240): Q=F@K.rx(k+roll); n.plate(T+F@A(4.6,0,0)+Q@A(0,1.2,0),Q,[(-3.4,-1.0),(3.6,-1.0),(1.6,1.0),(-3.4,1.3)],.12,.2,fl)
def wake(f,tip,a,L,ramp,k,n=5,gap=2.3,seed=0,w=.9,ln=(18,34)):
    """air behind a flying thing: thin lines, new ones each time"""
    q=rng(seed*9+k); u=pol(1,a); m=np.array([-u[1],u[0]])
    for j in range(n):
        o=(j-(n-1)/2); s=L+q.uniform(0,9)+3*abs(o); l=q.uniform(*ln)*(1-.12*abs(o)); c=np.asarray(tip,float)+m*o*gap; f.lines([spk(c-u*s,c-u*(s+l),w,peak=.25)],ramp,lev=lambda v,t:v*.6+.62-.4*t,th=.34)
def fly_arrow(a,L=41,ramp='silver',n=5,W=None,**k):
    F=[]; r=max(abs(math.cos(math.radians(a))),abs(math.sin(math.radians(a)))); w=190; h=190
    for i in range(3): f=Fx(w,h,95,95); wake(f,(0,0),a,L-6,ramp,i,n,seed=int(a)+7); m=N(); arrow(m,(0,0),a,roll=i*40,L=L,**k); f.solid(m); F.append(f)
    return F
def stuck(a,ang_,L=41,cut=.72,**k):
    """an arrow standing in something, quivering: each swing of the shaft is its own drawing"""
    F=[]
    for i,(b,z) in enumerate(zip(ang_,range(9))):
        f=Fx(110,96,60,20); m=N(); d=math.radians(a+b); L_=L*cut; T=np.array([-math.cos(d)*L_,-math.sin(d)*L_]); dr=np.array([math.cos(d),math.sin(d),0]); Fm=frame(dr,A(.05,1,.1) if abs(dr[1])<.9 else A(1,0,0)); P=lambda *v:np.array([*T,0])+Fm@A(*v)
        bow=[(0,0,0),(L_*.45,b*.10,0),(L_,0,0)]; m.chain([P(*v) for v in K.spline(bow,6)],[.62]*7,k.get('sh',SHAFT),.3)
        for r in(0,120,240): Q=Fm@K.rx(r+20); m.plate(P(4.6,0,0)+Q@A(0,1.2,0),Q,[(-3.4,-1.0),(3.6,-1.0),(1.6,1.0),(-3.4,1.3)],.12,.2,k.get('fl',FLE))
        f.solid(m); F.append(f)
    return F
def drop(f,x,y,r,k,ramp,a=0,edge='ink',st=1.):
    """a blob of jelly or water in flight; its shape swims"""
    t=np.linspace(0,TAU,60,False); s=[(1.18,.86),(1.0,1.02),(.88,1.14),(1.02,.98)][k%4]; q=pol(1,a); m=np.array([-q[1],q[0]]); R=r*(1+.07*np.sin(3*t+k*1.6)); P=[np.array([x,y])+q*(c*s[0]*rr*(1.0 if c>0 else st))+m*(d*s[1]*rr*(1 if c>0 else (1-.30*(st-1)*abs(c)))) for c,d,rr in zip(np.cos(t),np.sin(t),R)]
    cx,cy=x-r*.34,y+r*.40; f.poly(P,lambda X,Y:np.where(np.hypot(X-cx,(Y-cy)*1.2)<r*.24,.99,np.clip(.30+.40*np.clip(np.hypot(X-x-r*.2,Y-y+r*.2)/r-.25,0,1)+.16*((Y-y)>r*.35)+.22*(np.hypot(X-x-r*.32,Y-y+r*.42)<r*.36),0,.95)),ramp,edge=edge)
def disc_(m,c,R,r=13,h=1.5):
    ax=R@A(0,0,1); m.disc(A(*c),ax,r,h,MARB,r=1.0,n=22); m.disc(A(*c),ax,r*.66,h+1.3,BRZ,r=.3,n=18); m.disc(A(*c),ax,r*.46,h+1.6,MARB,r=.4,n=16); m.disc(A(*c),ax,r*.18,h+2.2,BRZ,r=.3,n=10)
    for i in range(3): a=TAU*i/3; [m.ell(A(*c)+R@A(math.cos(a)*r*.86,math.sin(a)*r*.86,(h+.9)*z),1.5,BRZ) for z in(1,-1)]
def tile(m,x,y,s,seed,col):
    q=rng(seed); R=ry(q.uniform(0,360))@rx(q.uniform(0,360))@rz(q.uniform(0,360)); m.plate((x,y,0),R,[(-s,-s),(s,-s),(s,s),(-s,s)],s*.20,s*.12,col); m.plate(A(x,y,0)+R@A(0,0,s*.22),R,[(-s*.45,0),(0,-s*.45),(s*.45,0),(0,s*.45)],s*.08,.1,TG if col is TB else TB)
TB=Mat('101850 2038a0 3868d8 80b8f4 e8fbff',gloss=.25,bias=.04); TG=Mat('0c3c30 1c7050 40ac68 98e090 f4ffd8',gloss=.2,bias=.05); TO=Mat('4a1a0c 98401c d87c30 f8bc64 fff0c0',gloss=.2,bias=.05)
def bird(f,x,y,k,sc=1.15):
    """a small brown bird from the side, wings beating. k: 0 up, 1 level, 2 down, 3 coming up"""
    m=N(); B=Mat('3a2418 6a4428 9c6c40 cc9c68 f0d0a0',bias=.08); D=Mat('241610 48301c 70503a 98785a c0a080',bias=.10); W=Mat('8c7460 c4ac8c f0e2c4 fffaea',bias=.12); O=Mat('a04010 e88020',bias=.2); p=lambda *v:A(x,y+[-1,0,1.2,.4][k],0)+A(*v)*sc
    g=m.grp(); m.ell(p(0,0,0),(5.4*sc,3.1*sc,2.6*sc),B,1.4,g); m.ell(p(5.0,2.0,0),2.7*sc,B,1.4,g); m.ell(p(1.0,-1.3,.6),(4.0*sc,2.2*sc,2.2*sc),W); m.cone(p(7.0,1.8,0),p(9.8,1.3,0),.9*sc,.1,O); m.ell(p(6.0,2.8,2.0),.75*sc,Mat('100810 201018'))
    m.plate(p(-7.4,.6,0),rz(8),[(-4.2*sc,-1.5*sc),(3.2*sc,-1.3*sc),(3.2*sc,1.0*sc),(-4.6*sc,1.7*sc)],.8,.3,D)
    tip=[(-3.0,12.5),(-6.5,6.0),(-3.5,-9.5),(-8.0,3.0)][k]; ch=[6.2,4.6,6.0,4.0][k]
    for z,c in((-1,D),(1,B)):
        o=A(1.2,1.6,1.6*z); t=A(tip[0]-(1.5 if z<0 else 0),tip[1]*(1 if z>0 else .86),5.0*z); r_=[o+A(1.6,0,0),o+(t-o)*.55+A(1.9,.6,0),t]; u=[o+A(-ch*.6,-.4,0),o+(t-o)*.5+A(-ch*.72,-.5,0),t+A(-1.0,-.6,0)]
        G=[[p(*a),p(*b)] for a,b in zip(r_,u)]; m.sheet(G,.75*sc,c,.4); m.sheet([[p(*(a+A(0,0,.7*z))),p(*(a+(b-a)*.35+A(0,0,.7*z)))] for a,b in zip(r_,u)],.6*sc,D if z>0 else B,.3)
    f.solid(m,yaw=-16,pitch=8)
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    # ---- arrows
    for nm,a,use in(('Arrow, level',0,'Torquil, attacks 1 to 3. The point is the anchor'),('Arrow, slightly down',-25,'Torquil, Pin'),('Arrow, down',-46,'Torquil, air attack'),('Arrow, up',61,'Torquil, Forgive the Arrow'),('Arrow, straight down',-90,'Arrows coming back down')): add(nm,'3 3 3',fly_arrow(a),use,loop=True)
    F=[]
    for k,b in enumerate((0,9,-7,4,-2,0)):
        f=stuck(-62,[b])[0]
        if k<4: 
            g=Fx(110,96,60,20); g.over(f); ps=[(cloud(-3,2,3.4,5,1)+cloud(4,2,3,5,2),()),(cloud(-7,3,3.8,5,3)+cloud(8,3,3.4,5,4),[(-7,1,2),(8,1,2)]),(cloud(-11,5,3,5,5)+cloud(12,5,2.8,5,6),[(-11,3,2.2),(12,3,2.0)]),([(-14,8,1.7),(16,8,1.4)],())][k]; g.puffs(ps[0],'dust',holes=ps[1],seed=k); f=g
        F.append(f)
    add('Arrow into the ground','3 3 3 4 5 60',F,'The shaft shivers and stops. Hold the last one, then let it blink out',ground=True)
    F=[]
    for k,b in enumerate((0,8,-6,3,0)): f=Fx(110,96,60,48); f.over(stuck(-8,[b],cut=.66)[0],0,28); F.append(f)
    for k in(0,1):
        if k==0: burst(F[0],0,13,7,seed=4,bits=0)
        else: burst(F[1],2,13,7,seed=4,bits=4)
    add('Arrow into a foe','3 3 4 5 40',F,'Anchor on the spot that was hit, and move it with the foe')
    F=[]
    for k in range(6):
        f=Fx(120,120,60,40); T=k*.18; x,y=-26*T*1.6,58*T-62*T*T; m=N(); a=20+k*78; d=pol(14,a); arrow(m,(x+d[0],y+d[1]),a,roll=k*50,L=29)
        if k==0: burst(f,1,13,8,seed=7,bits=0)
        f.solid(m); F.append(f)
    add('Arrow knocked aside','3 3 4 4 4 4',F,'Off a shield or a guard. It turns end over end')
    for nm,a in(('Harbour arrow, level',0),('Harbour arrow, down',-38)): add(nm,'3 3 3',fly_arrow(a,L=31,ramp='paper',n=3,fl=RFLE,hd=IRON),'Harbour Archer. Shorter, red feathers, three lines',loop=True)
    # ---- lamp light: three bars, as if through a slatted window
    F=[]
    for k in range(4):
        f=Fx(100,60,70,30); q=rng(k)
        for j in(-1,0,1):
            l=[(24,34,22),(30,26,28),(22,36,26),(28,30,20)][k][j+1]; f.lines([([(4-abs(j)*5,j*6.4),(4-abs(j)*5-l,j*6.4)],[2.5,.7])],'lamp',lev=lambda v,t:v*1.5+.28-.40*t,edge='2a645e'); f.lines([spk((-l-8-abs(j)*4,j*6.4),(-l-24-abs(j)*4,j*6.4),1.0,peak=.4)],'lamp',lev=lambda v,t:.3+.3*v)
        F.append(f)
    add('Lamp bolt','3 3 3 3',F,'Lamp Walker and Old Sentry. Three bars, like light through a slatted lamp',loop=True)
    F=[]
    for k in range(5):
        f=Fx(110,110); q=rng(30+k)
        if k<2:
            for j in(-1,0,1): f.lines([([(-(14,6)[k],j*(6.4,10)[k]),((4,12)[k]-abs(j)*5,j*(6.4,10)[k])],[(3.4,3.0)[k],(3.4,1.6)[k]])],'lamp',lev=lambda v,t:v*1.6+.35)
        if k>=1:
            r=[0,18,27,35,41][k]; z=[0,3.2,3.0,2.4,1.5][k]
            for i in range(9): a=i*40+q.uniform(-8,8); c=pol(r*q.uniform(.7,1.05),a); s=z*q.uniform(.7,1.2); t=math.radians(q.uniform(0,90)); P=[c+np.array([math.cos(t+h),math.sin(t+h)])*s*1.35*(1 if h%2<1.5 or True else 1)*np.array([1,1]) for h in np.arange(4)*math.pi/2]; f.poly(P,[0,.9,.8,.55,.35][k],'lamp')
        F.append(f)
    add('Lamp bolt lands','3 4 4 4 4',F,'The bars break into panes')
    # ---- the discus, tiles, coals, stones
    F=[]
    for k in range(4): f=Fx(110,60,70,30); wake(f,(0,0),0,13,'paper',k,3,6,seed=3,w=1.1,ln=(14,26)); m=N(); disc_(m,(0,0,0),rx(-66)@rz(k*30)@ry([8,-6,-14,0][k])); f.solid(m); F.append(f)
    add('Discus','4 4 4 4',F,'Upper Half. The studs travel round the rim',loop=True)
    F=[]
    for k in range(5):
        f=Fx(230,214,40,92); m=N()
        for i in range(9): a=-24+i*13; r=[14,48,84,118,148][k]*(1-.10*(i%3)); d=pol(1,a); g=k*k*1.7; c=(d[0]*r,d[1]*r-g); tile(m,*c,[3.6,4.4,4.4,4.0,3.4][k],i*7+k*31,[TB,TG,TB,TO][i%4])
        for i in range(9):
            a=-24+i*13; r=[14,48,84,118,148][k]*(1-.10*(i%3)); d=pol(1,a); c=np.array([d[0]*r,d[1]*r-k*k*1.7])
            if 0<k<4: f.lines([spk(c-d*7,c-d*(18+4*(i%2)),1.0)],'glaze',lev=lambda v,t:.75-.4*t)
        f.solid(m); F.append(f)
    add('Nine tiles in a fan','3 4 4 4 4',F,'Tile Peacock, attack 1')
    F=[]
    for k in range(5):
        f=Fx(120,80,60,14); m=N(); P=fall(6,41,62,[.12,.42,.78,1.1,1.42][k],86,30,122,(0,8))
        for i,(x,y,*_) in enumerate(P): tile(m,x,max(y,1.5),3.4,i*5+(k if y>1.5 else 3)*29,[TB,TG,TO][i%3])
        f.solid(m); F.append(f)
    add('Tiles knocked loose','3 4 5 5 8',F,'Tile Peacock when hit',ground=True)
    F=[]
    for k in range(6):
        f=Fx(170,120,50,18); P=fall(9,52,94,[.10,.32,.56,.82,1.08,1.36][k],96,22,86,(0,14)); m=N()
        for i,(x,y,vx,vy) in enumerate(P):
            y=max(y,2); s=[4.4,3.0,3.6,2.6,4.0,2.8,3.4,2.4,3.8][i]
            if k<5: d=nrm([vx,vy]); f.lines([spk((x-d[0]*s*.6,y-d[1]*s*.6),(x-d[0]*(s*3.4+4*(4-k)),y-d[1]*(s*3.4+4*(4-k))),s*.62)],'fire',lev=lambda v,t:.80-.62*t+v*.1)
        rocks(f,[(x,max(y,2),[4.4,3.0,3.6,2.6,4.0,2.8,3.4,2.4,3.8][i],i+(k*20 if y>2 else 77)) for i,(x,y,*_) in enumerate(P)],COAL)
        f.dots([(P[i][0]+q[0],max(P[i][1],2)+q[1],3 if k<4 else 2,2 if k<3 else 1) for i in range(9) for q in((-1,0),(1.4,1.2)) if (i+k)%5],'fire'); F.append(f)
    add('Scattered coals','3 4 5 5 5 8',F,'Furnace Hand. Red at the heart, dark at the edge',ground=True)
    F=[]
    for k in range(4): f=Fx(90,60,55,30); wake(f,(0,0),0,8,'paper',k,3,5,seed=5,ln=(8,18)); rocks(f,[(0,0,9,40)],STONE) if False else None; m=N(); q=rng(3); Rr=rz(-k*52)@ry(k*34); pts=[(8.6*q.uniform(.8,1.08)*math.cos(t),7.6*q.uniform(.8,1.05)*math.sin(t)) for t in np.linspace(0,TAU,7,False)]; m.plate((0,0,0),Rr,pts,4.6,1.6,STONE); f.solid(m); F.append(f)
    add('Thrown stone','4 4 4 4',F,'Anyone who picks up a rock',loop=True)
    F=[]
    for k in range(5): f=Fx(80,96,40,12); rocks(f,[(x+rng(i).uniform(-1,1),max(66-h-150*([.04,.22,.42,.62,.80][k])**2*(.8+.1*(i%3)),1.5),[2.8,1.8,3.4,2.0,2.6][i],i+k*13) for i,(x,h) in enumerate(((-14,0),(-5,9),(3,-2),(12,12),(20,4)))]); F.append(f)
    add('Pebbles fall','4 4 4 4 8',F,'Stray Arch, old walls and ceilings',ground=True)
    F=[]
    for k in range(5):
        f=Fx(130,110,65,40); L=[]
        for i in range(8):
            q=rng(60+i); a=q.uniform(20,160); v=q.uniform(26,46); T=[.1,.42,.85,1.35,1.9][k]; x=v*math.cos(math.radians(a))*T**.7+math.sin(T*3+i)*3; y=v*math.sin(math.radians(a))*T**.7-9*T*T; t=math.radians(i*47+k*63); w=[2.8,3.0][i%2]; sq_=abs(math.cos(k*.9+i)); c=np.array([x,y]); d=np.array([math.cos(t),math.sin(t)]); f.lines([([c-d*w*1.1,c,c+d*w*1.1],[w*.35,w*(.42+.5*sq_),w*.25])],PINK,lev=lambda v_,t_:v_*.8+.25,edge='ink')
        F.append(f)
    add('Petals shaken loose','3 5 6 7 8',F,'Lower Half and any foe with flowers')
    # ---- soft things
    F=[]
    for k in range(4): f=Fx(80,50,50,25); drop(f,0,0,7.4,k,'goo',st=1.35); f.dots([(-13-(k*5)%9,2-(k*3)%5,3,2),(-20-(k*3)%7,-3+(k*2)%5,2,1)],'goo'); F.append(f)
    add('Jelly drop','4 4 4 4',F,'Glass Jelly and Slow Jelly. It swims in the air',loop=True)
    F=[]
    for k in range(5):
        f=Fx(90,56,45,10)
        if k<3: f.lines([([(-[8,15,17][k],-.5),(0,.5),([8,15,17][k],-.5)],[[2.4,1.6,1.0][k],[6.5,3.6,2.2][k],[2.4,1.6,1.0][k]])],'goo',lev=lambda v,t:v*.8+.2,edge='ink')
        for i,(x,y,vx,vy) in enumerate(fall(7,71,62,[.08,.26,.48,.72,.95][k],120,24,132,(0,2))):
            if y>0: drop(f,x,y,[2.8,2.6,2.3,1.9,1.4][k],i+k,'goo')
        F.append(f)
    add('Jelly drop lands','3 4 5 5 5',F,'',ground=True)
    # ---- the bird on the old sentry's hat
    F=[]
    for k in range(4): f=Fx(60,60,30,28); bird(f,0,0,k); F.append(f)
    add('Bird flies off','4 4 4 4',F,'Old Sentry’s lodger. Fly it up and away while it plays',loop=True)
    F=[]
    for k in range(4):
        f=Fx(90,80,20,30); T=[.05,.30,.60,.95][k]; x,y=52*T,58*T-52*T*T; m=N(); u=pol(3.2,40+k*95); m.cone((x-u[0],y-u[1],0),(x+u[0],y+u[1],0),2.5,3.0,Mat('5a3820 946440 c89864 ecc894',bias=.1)); f.solid(m)
        if k<3: f.lines([spk(pol(3+k*5,a),pol([10,14,17][k]+3*(i%2),a),1.2,peak=.3) for i,a in enumerate((14,40,66,92))],'steam',lev=lambda v,t:.6+.4*v)
        F.append(f)
    add('Cork pops','3 4 4 5',F,'Sour Vintage, warning 2')
    return R
PINK=hexs('6a2038 a83e58 e07c88 f8b8b4 fff0e4')
if __name__=='__main__':
    import book; book.make('flying','Things that fly','# drawings. Arrows, bolts, thrown things and pieces knocked loose, all drawn flying to the right. Every turn in the air is a new drawing.',rows(),'the point or the middle of the thing')
