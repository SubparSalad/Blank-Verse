"""Dust, chips, cracks, splashes: what the floor does. Anchor: the ground point."""
from hits import *
def ground_ring(f,k,W,H,ramp='dust',seed=0,n=9,hs=(.35,.75,1.,1.1,1.15,1.2),rs=(.62,.95,1.05,.92,.66,.40),r0=9,y0=2,back=True,chips=None):
    """dust thrown out low to both sides and rolling up at the ends"""
    q=rng(seed); B=[]; Ho=[]; kk=min(k,5); xs=[]; fl=[]
    for i in range(n):
        u=(i+.5)/n*2-1; u+=q.uniform(-.10,.10)/n*4; x=u*W*hs[kk]; big=.42+.80*abs(u)**1.3; hgt=H*(.14+.86*abs(u)**1.5)*[.6,.9,1.0,1.15,1.32,1.5][kk]*q.uniform(.6,1.15); r=r0*rs[kk]*big*q.uniform(.7,1.25); z=-10*abs(u); yc=y0+hgt*.6
        B+=cloud(x,yc,r,6,seed*50+i+k*17,z=z); xs.append(x); fl.append(yc-r*[2,1.6,.55,.22,.02,-.12][kk])
        if k>=2 and (i%2==0 or k>3): Ho.append((x+r*q.uniform(-.5,.5),yc-r*[0,0,.55,.30,.12,0][kk],r*[0,0,.40,.62,.70,.72][kk]))
    o=np.argsort(xs); xs,fl=np.array(xs)[o],np.array(fl)[o]; p=q.uniform(0,6)
    f.puffs(B,ramp,holes=Ho,seed=seed+k,floor=lambda X:np.maximum(np.interp(X,xs,fl)+1.1*np.sin(X*.55+p),y0-4),clean=5 if k>=2 else 0)
    if k>=3:
        for i in range(3): u=q.uniform(-1,1); f.lines([curl(u*W*.9,y0+H*q.uniform(.9,1.6)+k*2,q.uniform(3,5.5),q.uniform(160,260),q.uniform(-120,0),[0,0,0,1.7,1.4,1.0][kk])],ramp,lev=lambda v,t:v*.45+.4)
def crack(f,arms,w,ramp='soot',seed=0,sy=.40,light=None,t=1.):
    """a break in the floor seen from the side: jagged arms flattened by the view. arms: (angle, length)"""
    q=rng(seed); L=[]; hi=[]
    for a,l in arms:
        P=[np.zeros(2)]; d=a; n=max(3,int(l/9))
        for i in range(n): d=a+q.uniform(-34,34); P.append(P[-1]+pol(l/n,d))
        P=np.array(P)*[1,sy]; m=max(2,int(round((len(P))*t))); L.append((P[:m],np.linspace(w,.35,len(P))[:m]))
        if l>26 and t>.7: j=len(P)//2; L.append((np.array([P[j],P[j]+pol(l*.3,a+q.choice([-52,52]))*[1,sy]]),[w*.5,.3]))
    f.lines([(P+[0,-1.0],W) for P,W in L],light or 'sand',lev=lambda v,t:.55+v*.2,th=.34); f.lines(L,ramp,lev=lambda v,t:.18+.3*(1-v),th=.34)
def slab(n,x,y,w,h,d,tilt,lean,seed,m=None):
    q=rng(seed); R=rz(tilt)@ry(q.uniform(-25,25))@rx(lean); P=[(-w*q.uniform(.85,1),-h*.5),(w*q.uniform(.8,1),-h*.5),(w*q.uniform(.7,.95),h*q.uniform(.3,.5)),(w*q.uniform(-.2,.3),h*q.uniform(.45,.62)),(-w*q.uniform(.6,.95),h*q.uniform(.25,.5))]
    n.plate((x,y,0),R,P,d,.8,m or STONE)
def tongue(x0,x1,h,w0,w1,head,droop=0.,n=20):
    """one lick of water: thick at the foot, thin in the neck, round at the head"""
    t=np.linspace(0,1,n); P=bez((x0,-1),(x0*.75+x1*.25,h*.62),(x1*.92,h*1.06),(x1,h*(1-droop)),n=n); W=w0+(w1-w0)*np.clip(t/.72,0,1)**.7; W=W+(head-w1)*np.clip((t-.72)/.28,0,1)**1.4; return P,W
def splash(f,k,W,H,seed=0,ramp='water',arms=7,drops=14,foam=True):
    """a crown of water: round-headed tongues rise, lean out, thin in the neck and let go of drops"""
    q=rng(seed); sc=H/60; L=[]; D=[]; tops=[]
    for i in range(arms):
        u=((i+.5)/arms*2-1); j=q.uniform(-.06,.06); v=q.uniform(.72,1.08); big=1-.42*abs(u)**1.4; x0=(u+j)*W*[.24,.34,.44,.52][min(k,3)]; x1=(u+j)*W*[.34,.66,.96,1.16][min(k,3)]; h=H*big*v*[.42,.92,1.06,.90][min(k,3)]
        if k<4: P,w=tongue(x0,x1,h,[6.4,6.4,4.4,2.4][k]*sc,[4.2,2.8,1.7,.9][k]*sc,[3.6,3.6,3.0,2.2][k]*sc*q.uniform(.8,1.15),[0,.02,.10,.24][k]); L.append((P,w)); tops.append((x1,h))
        if k==3: L[-1]=(L[-1][0][9:],L[-1][1][9:])
    if k<3: m=[.36,.46,.54][k]*W; hh=[.17,.20,.10][k]*H; L.append((np.stack([np.linspace(-m,m,24),np.full(24,-.5)],1),hh*np.sin(np.linspace(.12,.88,24)*math.pi)**.6))
    if L: f.lines(L,ramp,lev=lambda v,t,X,Y:np.where(v<.34,.88,.60-.30*v)+.16*np.clip(Y/H,0,1)-.10*(X>0)*(v<.34)+.10*np.sin(X*.55+Y*.30)*(v>.4),th=.45)
    if k in(1,2): f.lines([spk((x*.55,h*.28),(x*.86,h*.80),1.0*sc,peak=.5) for x,h in tops[1:-1:1]],ramp,lev=lambda v,t:.62+.3*v,th=.4)
    if k>=1:
        for i,(x,y,vx,vy) in enumerate(fall(drops,seed+3,H*1.65,[0,.42,.72,1.02,1.34,1.6][k],H*1.35,28,124)):
            if y<1: continue
            r=[0,1.9,2.3,2.4,2.0,1.5][k]*q.uniform(.55,1.1)*max(sc,.55); d=nrm([vx,vy]); x*=W/H*.85; f.lines([([(x,y),(x-d[0]*r*1.7,y-d[1]*r*1.7)],[r,r*.35])],ramp,lev=lambda v,t:np.where(v<.45,.9,.45)-.1*t)
    if foam:
        a=[.5,.8,1.0,1.15,1.28,1.38][k]*W
        for i,sd in enumerate((1,-1)): f.lines([(np.stack([np.linspace(sd*a*.35,sd*a,18),np.linspace(-1.5,.5,18)+np.sin(np.linspace(0,5,18)+k)*.7],1),np.sin(np.linspace(.1,.95,18)*math.pi)*[2.2,2.4,2.0,1.6,1.2,.8][k]+.05)],ramp,lev=lambda v,t:.70+.3*v)
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    F=[]
    for k in range(3): f=Fx(56,36,34,6); f.puffs([cloud(-3,3,3.6,5,1)+[(3,1.5,2)],cloud(-9,4.5,4.2,6,2)+cloud(0,3,2.6,4,3),cloud(-14,7,3.2,5,4)+[(-4,5,1.8)]][k],'dust',holes=[(),[(-7,2.4,2.2)],[(-12.5,5,2.6)]][k]); F.append(f)
    add('Running step','4 5 5',F,'Every second step, behind the heel')
    F=[]
    for k in range(5): f=Fx(120,56,96,8); q=rng(k); ks=[cloud(-6,5,6,7,1)+cloud(4,3,4,5,2),cloud(-16,7,8,8,3)+cloud(-2,5,6,6,4)+[(8,2,2.5)],cloud(-32,9,8.5,8,5,z=-2)+cloud(-14,8,8,7,6)+cloud(0,4,3.6,5,7),cloud(-46,12,7.5,7,8)+cloud(-24,11,6.5,7,9)+cloud(-6,6,2.8,4,10),cloud(-58,15,5.4,6,11)+cloud(-34,14,4.4,5,12)][k]; f.puffs(ks,'dust',holes=[(),(),[(-28,4,5),(-11,3,4)],[(-42,8,6),(-21,7,5)],[(-55,12,4.6),(-32,11,3.8)]][k],seed=k); f.lines([spk((-10-k*12,y),(-34-k*17,y+1),w) for y,w in([(3,1.2),(11,1.0),(18,.9)] if 0<k<4 else [])],'dust',lev=lambda v,t:.75+.2*v); F.append(f)
    add('Dash','3 4 4 5 5',F,'Starts at the back foot, thrown the other way')
    F=[Fx(120,46,60,8) for _ in range(5)]; [ground_ring(f,k,34,11,seed=3,n=7,r0=6) for k,f in enumerate(F)]
    add('Landing','3 4 5 5 5',F,'After a jump')
    F=[]
    for k in range(6):
        f=Fx(230,104,115,14)
        if k<2: f.lines([(sq(arcp((0,2),[34,64][k],[34,64][k],0,360,70),(1,.16),(0,2)),[2.6,1.7][k])],'steam',lev=lambda v,t:v*.6+.4)
        ground_ring(f,k,70,26,seed=8,n=11,r0=12); rocks(f,[(x,y,s,i+k*20) for i,((x,y,*_),s) in enumerate(zip(fall(9,4,74,[.05,.30,.58,.88,1.2,1.5][k],78,30,120,(0,4)),[4,2.6,3.4,2.2,4.6,2.8,3,2.2,3.6])) if y>-6]); F.append(f)
    add('Heavy landing','3 4 5 6 6 6',F,'Giants, a stomp, a machine dropping its foot')
    F=[]
    for k in range(5):
        f=Fx(130,54,40,8); f.puffs(sum([cloud(x,y,r,6,i+k*8,z=i) for i,(x,y,r) in enumerate([[(4,4,5)],[(4,5,6.5),(16,4,5),(26,3,3)],[(4,7,6),(20,7,7),(36,5,5.5),(48,3,3)],[(8,10,4.8),(27,11,6),(46,9,6),(61,5,3.6)],[(30,15,4),(52,13,4.6),(68,8,2.8)]][k])],[]),'dust',holes=[(),(),[(3,3,4)],[(7,6,4),(26,7,4.5),(45,5,4)],[(29,12,3.4),(51,9,3.8)]][k],seed=k)
        if k<4: f.lines([spk((0+k*9,1),(26+k*17,1),1.3,peak=.7),spk((-4+k*9,-2),(12+k*17,-2),1.0,peak=.7)],'sand',lev=lambda v,t:.1+.2*v)
        F.append(f)
    add('Skid','3 4 5 5 5',F,'Stopping hard, or being pushed back on guard')
    F=[]
    for k in range(5): f=Fx(180,62,90,8); ground_ring(f,k,58,13,seed=14,n=9,r0=8.5); F.append(f)
    add('Knocked flat','3 5 5 6 6',F,'Under the whole length of a falling body')
    F=[]
    for k in range(5): f=Fx(120,84,60,14); T=[.06,.28,.54,.82,1.1][k]; f.puffs(sum([cloud(x,3+k*2.2,[4.5,6,5.4,4.2,2.6][k],6,i+k*4) for i,x in enumerate(([-3,5],[-9,2,11],[-14,1,16],[-18,20],[-22,24])[k])],[]),'sand',holes=[(),(),[(1,3,4.4)],[(-17,6,3.4),(19,6,3.4)],[(-21,9,2.2),(23,9,2.2)]][k],seed=k); rocks(f,[(x,y,s,i+k*20) for i,((x,y,*_),s) in enumerate(zip(fall(7,6,56,T,70,28,124,(0,3)),[2.6,3.6,2.0,3.0,2.2,3.8,2.4])) if y>-5]); F.append(f)
    add('Stone chips, a tap','3 4 5 5 5',F,'The hammer set down hard. Replaces the plain lumps on Evariste’s sheet')
    F=[]
    for k in range(7):
        f=Fx(210,140,105,18); T=[.05,.26,.50,.76,1.03,1.30,1.56][k]
        if k<6: ground_ring(f,min(k,5),44,24,'sand',seed=19,n=8,r0=11)
        rocks(f,[(x,y,s,i+k*30) for i,((x,y,*_),s) in enumerate(zip(fall(14,9,98,T,92,34,112,(0,3)),[6,3,4.4,7.4,2.6,5,3.4,6.4,2.8,4.2,8,3.2,5.2,3])) if y>-7]); F.append(f)
    add('Stone chips, a blow','3 4 5 5 6 6 6',F,'The big hammer blows. Each stone is turned and drawn again')
    arms=[(10,60),(168,64),(58,34),(218,46),(318,44)]
    F=[]
    for k in range(5):
        f=Fx(170,60,85,28); crack(f,[(a,l*[.45,1,1,1,1][k]) for a,l in arms],[2.4,3.0,2.8,1.9,1.1][k],seed=4,t=[.6,1,1,1,1][k]); F.append(f)
    add('Cracked floor','2 4 60 20 20',F,'Hold the third drawing as long as you like',layer='ground')
    F=[]
    for k in range(7):   # slabs of floor come up, hang, and drop
        f=Fx(220,120,110,22); up=[.25,.85,1.0,.92,.55,.18,0][k]; n=N()
        if k<6:
            for i,(x,w,h,t) in enumerate([(-58,12,22,24),(-36,14,34,14),(-10,16,44,5),(16,15,40,-8),(40,14,30,-17),(60,11,20,-27)]): 
                hh=h*up*[1,1,1,1,.9,.8][k]
                if hh>3: slab(n,x+(x*.08*k),hh*.42-2,w,hh+4,5,t*(1+.25*k),12,i+1)
            f.solid(n,pitch=10)
        ground_ring(f,min(max(k-1,0),5),84,14 if k<5 else 10,'sand',seed=22,n=12,r0=9)
        rocks(f,[(x,y,s,i+k*25) for i,((x,y,*_),s) in enumerate(zip(fall(9,12,78,[.05,.28,.55,.84,1.12,1.4,1.6][k],82,36,108,(0,6)),[4,3,5,2.6,3.6,4.4,3,2.6,4])) if y>-6]); F.append(f)
    add('Floor heaves up','3 4 16 5 5 5 5',F,'Stone moves of heroes and giants')
    F=[]
    for k in range(6):   # a ridge that runs along the ground
        f=Fx(120,56,62,10); q=rng(k); n=N()
        for i in range(5): x=-26+i*13+[0,2,4,6,8,10][k]; h=[7,13,22,16,9][i]*q.uniform(.8,1.15); slab(n,x-4,h*.32,6,h,4,q.uniform(-20,8)-8,10,i*7+k*3)
        f.solid(n,pitch=8); f.puffs(sum([cloud(x,3+i,r,5,i+k*6) for i,(x,r) in enumerate(((-40+q.uniform(-4,4),4),(-26+q.uniform(-4,4),5),(24+q.uniform(-3,3),4)))],[]),'sand',seed=k); rocks(f,[(q.uniform(-34,26),q.uniform(14,32),q.uniform(1.6,3),i+k*9) for i in range(5)]); F.append(f)
    add('Running ridge','4 4 4 4 4 4',F,'Moves along the Battle Line while it plays',loop=1)
    F=[]
    for k in range(4): f=Fx(60,40,30,8); splash(f,[0,1,2,4][k],12,[10,14,14,14][k],seed=2,arms=5,drops=6); F.append(f)
    add('Step in shallow water','3 4 4 4',F,'Wet sand, streams, flooded halls')
    F=[]
    for k in range(6): f=Fx(170,100,85,14); splash(f,k,46,48,seed=6,arms=10,drops=18); F.append(f)
    add('Splash','3 4 5 5 5 5',F,'Landing or falling in water')
    F=[]
    for k in range(4): f=Fx(80,44,42,8); f.puffs([cloud(-2,3,4,6,1),cloud(-7,6,5.4,7,2)+cloud(6,4,4,5,3),cloud(-13,9,4.4,6,4)+cloud(10,7,3.2,5,5),cloud(-18,12,2.6,5,6)][k],'snow',holes=[(),(),[(-12,6,3.2)],[(-17,10,2)]][k]); q=rng(k); f.dots([(q.uniform(-22,20),q.uniform(1,10+k*7),int(q.integers(2,5)),int(q.integers(1,3 if k<3 else 2))) for _ in range(7+k*2)],'snow'); F.append(f)
    add('Snow kicked up','4 5 5 6',F,'')
    F=[]
    for k in range(5):
        f=Fx(110,76,55,10); q=rng(3)
        for i,(x,y,vx,vy) in enumerate(fall(12,31,52,[.08,.34,.66,1.05,1.5][k],[60,60,52,40,30][k],24,132)):
            a=q.uniform(0,360)+k*q.uniform(50,120); l=q.uniform(3,5.5); w=l*.34*abs(math.cos(k*1.1+i))+.5
            if y>-4: P,W=spk((x,y)-pol(l*.5,a),(x,y)+pol(l*.5,a),w,peak=.45); f.lines([(P,W)],'leaf' if i%4 else 'gold',lev=lambda v,t:.30+.5*v+.02*i,edge='ink')
        if k<3: f.lines([spk((x,0),(x*1.5,[7,10,6][k]+(i%3)*3),1.2) for i,x in enumerate(range(-16,18,5))],'leaf',lev=lambda v,t:.4+.4*t)
        F.append(f)
    add('Grass and leaves','3 5 6 7 8',F,'Meadows and forest floor')
    return R
if __name__=='__main__':
    import book; book.make('ground','Ground','# drawings. What the floor does under feet, falls and hammers. Swap the dust row for water, snow or leaves to suit the place.',rows(),'the ground point')
