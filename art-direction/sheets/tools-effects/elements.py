"""Water, wine, steam, fire, frost and storm. Fire is red orange with smoke, storm is sea green, amber is left alone."""
from shock import *
def lick(x,y,h,w,lean,k,seed,n=16):
    """one tongue of fire: fat below the middle, pointed, with an S in it"""
    q=rng(seed+k*31); s=q.choice([-1,1]); t=np.linspace(0,1,n); X=x+lean*t**1.4*h+s*h*.10*np.sin(t*math.pi*1.5+q.uniform(0,2))*t**.5; Y=y+h*t; W=w*(np.sin(np.clip(t*.86+.14,0,1)**.62*math.pi)**.9)+.05; W[0]=w*.62; return np.stack([X,Y],1),W
def fire(f,L,k=0,seed=0,smoke=(),heart=.55,lo=0,ramp='fire'):
    """L: tongues (x,y,height,width,lean). The hot heart is drawn as a smaller flame inside the big one"""
    if smoke: f.puffs(sum([cloud(x,y,r,6,seed+i*3+k) for i,(x,y,r) in enumerate(smoke)],[]),'smoke',seed=seed+k,edge='ink')
    P=[lick(x,y,h,w,l,k,seed+i*7) for i,(x,y,h,w,l) in enumerate(L)]
    f.lines(P,ramp,lev=lambda v,t:np.clip(.22+.36*v+.10*(1-t),0,.62),edge='ink')
    In=[lick(x,y,h*heart,w*.62,l,k,seed+i*7) for i,(x,y,h,w,l) in enumerate(L) if w>1.6]
    f.lines(In,ramp,lev=lambda v,t:.60+.40*v-.10*t)
def jet(f,k,L,w0,w1,ramp,seed=0,a=0,n=5,holes=True,edge='ink',tail=1.):
    """a long flame or spray from a mouth at (0,0) to the right"""
    q=rng(seed+k*13); S=[]; u=pol(1,a); m=np.array([-u[1],u[0]])
    for i in range(n):
        o=(i-(n-1)/2)/max(1,(n-1)/2); l=L*(1-.26*abs(o))*q.uniform(.80,1.08); t=np.linspace(0,1,20); off=o*(w0*.4+(w1-w0*.4)*t**.8)+np.sin(t*7-k*1.57+i*1.9)*w1*.16*t; S.append((np.array([u*(l*x)+m*y for x,y in zip(t,off)]),(w0*.55+(w1*.46-w0*.55)*np.clip(t/.62,0,1))*np.clip((1-t)/.36,0,1)**.62*tail+.05))
    f.lines(S,ramp,lev=lambda v,t:np.clip(.92-.62*t+.30*v-.12,0.05,.999),edge=edge)
def shards(f,P,ramp='frost',seed=0,m=None):
    """ice crystals: (x,y,length,angle,half width)"""
    n=N(); M=m or Mat(R_['frost'],gloss=.35,bias=.10)
    for i,(x,y,l,a,w) in enumerate(P):
        q=rng(seed+i); d=pol(1,a); F=frame_(d); c=A(x,y,0)
        n.plate(c+A(d[0]*l*.45,d[1]*l*.45,(i%3-1)*3),F@ry(q.uniform(-35,35)),[(-w*.72,-l*.45),(w*.62,-l*.45),(w,l*.12),(w*.10,l*.55),(-w*.95,l*.02)],w*.55,.35,M)
    f.solid(n)
def frame_(d): y=np.array([d[0],d[1],0.]); x=np.array([d[1],-d[0],0.]); return np.array([x,y,[0,0,1.]]).T
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    # ---- water
    F=[]
    for k in range(5):
        f=Fx(130,70,14,34); L=[34,78,96,96,96][k]; s0=[0,0,14,46,78][k]; t=np.linspace(s0/110,L/110,26); P=np.stack([t*110,np.sin(t*2.7)*13-t*t*20],1); W=[3.2,3.8,3.6,3.0,2.0][k]*(.62+.38*np.sin(t*16-k*1.9))*np.sin(np.linspace(.12,.97,26)*math.pi)**.35
        f.lines([(P,W)],'water',lev=lambda v,t:np.where(v<.42,.90,.42)+.12*np.sin(t*22)); 
        for i in range(5): q=rng(k*11+i); x=q.uniform(s0,L); j=x/110; y=math.sin(j*2.7)*13-j*j*20+q.uniform(-9,7); f.lines([([(x,y),(x-3,y+.6)],[1.4,.4])],'water',lev=lambda v,t:.55+.4*v)
        F.append(f)
    add('Water spit','3 4 4 4 3',F,'Tide Crab. Leaves the mouth, stretches, lets go')
    F=[]
    for k in range(4): f=Fx(110,64,55,32); drop(f,0,0,7.0,k,'water',st=1.5,edge='ink'); wake(f,(0,0),0,9,'water',k,3,4,seed=8,ln=(8,18)); F.append(f)
    add('Water ball','3 3 3 3',F,'A slower, rounder spit',loop=True)
    F=[]
    for k in range(5): f=Fx(110,90,55,14); splash(f,k,24,34,seed=11,arms=7,drops=10); F.append(f)
    add('Water lands','3 4 5 5 5',F,'',ground=True)
    F=[]
    for k in range(8):
        f=Fx(130,190,65,14); H=[24,84,128,142,142,120,70,24][k]; w=[17,13,11,10.5,10.5,11,13,15][k]
        if k<7:
            L=[]; q=rng(k)
            for i in range(5): o=(i-2)*w*.42; ph=k*1.7+i*1.3; t=np.linspace(0,1,26); h=H*(1-.10*abs(i-2)*q.uniform(.6,1.4)); L.append((np.stack([o*(1.30-.5*np.sin(t*math.pi))+np.sin(t*6-ph)*1.7+(o*.9*np.clip((t-.86)/.14,0,1)**2 if k<5 else 0),-1+h*t],1),w*.34*(1-.42*t)*(1 if k<5 else 1-.25*(k-4)*np.sin(t*14+ph)**2)+(1.6*np.clip((t-.9)/.1,0,1) if k<5 else 0)))
            f.lines(L,'water',lev=lambda v,t,X,Y,k=k:np.where(v<.30,.86,.52-.24*v)+.12*np.sin(Y*.22+X*.5+k*1.7)+.08*t)
            for sd in(-1,1):
                if 1<k<6: P,W=tongue(sd*4,sd*(16+q.uniform(-2,6)),H*.13,3.4,1.8,2.6,.45); P[:,1]+=H*.90; f.lines([(P,W)],'water',lev=lambda v,t:np.where(v<.4,.92,.55))
        for i,(x,y,vx,vy) in enumerate(fall(12,17,44,[0,.2,.45,.8,1.15,1.5,1.9,2.3][k],36,30,120,(0,H*.9 if k<5 else 128-18*(k-4)))):
            if y>0 and k: f.lines([([(x,y),(x-vx*.05,y-vy*.05)],[1.7,.6])],'water',lev=lambda v,t:.5+.45*v)
        a=[18,26,32,36,38,40,42,44][k]; f.lines([(np.stack([np.linspace(sd*7,sd*a,18),np.sin(np.linspace(0,5,18)+k)*.8-.5],1),2.3*np.sin(np.linspace(.1,.95,18)*math.pi)+.05) for sd in(1,-1)],'water',lev=lambda v,t:.7+.3*v); F.append(f)
    add('Water spout','4 4 4 5 5 5 5 5',F,'Rises through the floor. Drawings 4 and 5 can go round to hold it',ground=True)
    F=[]
    for k in range(6):
        f=Fx(150,80,75,12); ph=k/6*TAU; b=f.box(-66,-4,66,60); X,Y=f.grid(b); u=(X+58)/104; h=40*np.clip(u,0,1)**1.5*(1+.05*np.sin(u*9-ph))+2.0*np.sin(X*.16+ph); hook=46; m1=(X>-58)&(X<46)&(Y<h)&(Y>-1); f.put(m1,np.clip(.30+.10*np.sin((h-Y)*.42)+.42*(h-Y<2.4)+.16*np.sin(X*.22-Y*.12+ph)*(h-Y<18),0.02,.999),'water',b)
        c=(41,29); 
        for r,w in((13,4.6),(8.6,2.6)): P=arcp(c,r,r*.92,118,-62-10*math.sin(ph),30); f.lines([(P,np.linspace(w,w*.30,30))],'water',lev=lambda v,t:np.where(v<.42,.9,.45)+.1*t)
        q=rng(k+70); f.puffs([(c[0]+q.uniform(3,15)+i*.6,8+i*2.6+q.uniform(-2,2),q.uniform(2.4,4.6)) for i in range(7)]+[(x,h_,q.uniform(1.8,3.2)) for x,h_ in((36,42),(28,38),(48,3),(38,2))],'water',lo=2,seed=k); f.dots([(c[0]+q.uniform(4,24),q.uniform(20,48),int(q.integers(3,5)),int(q.integers(1,3))) for _ in range(9)],'water'); F.append(f)
    add('Wave rolls along','4 4 4 4 4 4',F,'Moves with the Battle Line. The curl breaks again and again',loop=True,ground=True)
    # ---- wine
    F=[]
    for k in range(5):
        f=Fx(120,80,14,52); q=rng(k+3); s=[0,0,0,.30,.66][k]; e=[.34,.78,1,1,1][k]; L=[]
        for i in range(5): t=np.linspace(s+.04*abs(i-2),e*(1-.05*abs(i-2)),22); L.append((np.stack([t*84,(i-2)*(2+t*7.5)-t*t*30+np.sin(t*8-k*1.6+i)*1.6],1),(2.6+2.6*t)*np.sin(np.linspace(.12,.95,22)*math.pi)**.5))
        f.lines(L,'wine',lev=lambda v,t,X,Y:np.where(v<.34,.74,.26+.22*v)+.10*np.sin(X*.2+Y*.4),edge='ink'); f.dots([(84*q.uniform(s,e*1.1),-30*q.uniform(.1,1)+q.uniform(-16,16),int(q.integers(2,4)),2) for _ in range(6)],'wine'); F.append(f)
    add('Wine thrown from the mouth','4 5 6 5 4',F,'Sour Vintage, attack 2')
    F=[]
    for k in range(6):
        f=Fx(130,36,65,16); a=[16,36,47,47,40,22][k]; b_=f.box(-56,-12,56,12); X,Y=f.grid(b_); an=np.arctan2(Y/.21,X); r=np.hypot(X,Y/.21); e=a*(1+.07*np.sin(3*an+1)+.05*np.sin(5*an+2+k*.8)+.03*np.sin(9*an+k)); m=r<e; gl=(np.abs(Y-2.2-.8*np.sin(X*.12+k*1.6))<.8)&(X>-a*.55)&(X<a*.15+6*math.sin(k)); l=np.where(gl,.90,np.where(e-r<3.4,.52,np.where((Y<-1.5)&(e-r<9),.18,.30))); f.put(m,l,'wine',b_,edge='ink')
        for i in range([5,3,1,1,0,0][k]): q=rng(i+k*5); drop(f,q.uniform(-a*.6,a*.6),q.uniform(4,12),1.6,i,'wine')
        F.append(f)
    add('Puddle','3 4 24 24 8 8',F,'Spreads, sits and dries. Drawings 3 and 4 take turns while it lies there',layer='ground',ground=True)
    # ---- steam
    F=[]
    for k in range(6):
        f=Fx(140,120,24,30); Q=[[(6,3,4)],[(10,6,6),(22,13,5)],[(14,10,7),(30,21,8),(43,28,5)],[(24,20,6.5),(42,34,9),(58,40,6)],[(38,36,5.6),(55,50,7.6),(72,52,5)],[(54,56,4),(70,66,5),(86,64,3.4)]][k]; f.puffs(sum([cloud(x,y,r,8,i+k*9) for i,(x,y,r) in enumerate(Q)],[]),'steam',holes=[[],[],[(8,6,3.4)],[(20,15,5),(40,28,4.5)],[(36,32,4.6),(53,45,5.6),(71,48,4)],[(53,53,3.6),(69,62,4.4),(85,61,3)]][k],seed=k,clean=6)
        if k<4: f.lines([spk((0+k*5,0+k*3),((16,26,30,30)[k],(8,13,16,17)[k]),[2.6,2.4,1.6,1][k])],'steam',lev=lambda v,t:.7+.3*v)
        F.append(f)
    add('Steam','3 4 5 6 7 8',F,'Pipes, kettles, furnace doors')
    # ---- fire
    F=[]
    for k in range(4): f=Fx(130,50,12,25); jet(f,k,96,2.6,7.4,'fire',seed=3); f.lines([spk((-1,0),(30+(k%2)*7,0),2.2,peak=.2)],'fire',lev=lambda v,t:.9+.1*v); F.append(f)
    add('Torch flame','3 3 3 3',F,'Welding Moth, attack 2',loop=True)
    F=[]
    for k in range(4): f=Fx(80,70,40,8); fire(f,[(-9,0,19,5.6,.02),(9,0,17,5.2,-.02),(0,0,34,8.4,.03),(-3,8,30,4.6,-.06)],k,seed=5); q=rng(k); f.dots([(q.uniform(-10,10),30+((i*13+k*9)%26),3-(i%2),2-(i%2)) for i in range(4)],'fire'); F.append(f)
    add('Fire on the ground','5 5 5 5',F,'Burns where it was dropped',loop=True,ground=True)
    F=[]
    for k in range(7):
        f=Fx(150,130,75,40)
        if k==0: f.star((0,0),[(i*45+10,18*(1 if i%2 else .7),4.4) for i in range(8)],8,'fire',lev=lambda v,t:v*2+.5)
        elif k<4: s=[0,1,1.25,1.2][k]; fire(f,[(x*s,-12+abs(x)*.12,h*s,w*s*[0,1,1,.72][k],x*.016) for x,h,w in((-20,26,7),(20,28,7),(-10,40,8.6),(11,38,8.6),(0,52,10),(-29,14,4.6),(29,15,4.6))],k,seed=9,smoke=[[],[],[(-14,34,8),(16,38,8),(0,48,9)],[(-18,46,10),(17,50,10),(0,60,11),(-4,40,9)]][k],heart=[0,.62,.52,.36][k])
        else: Q=[[(-20,56,9),(17,60,10),(0,68,11),(4,48,8)],[(-23,66,7),(18,70,8),(-1,76,8)],[(-25,74,4.4),(20,78,5),(0,82,4.6)]][k-4]; f.puffs(sum([cloud(x,y,r,7,i+k*3) for i,(x,y,r) in enumerate(Q)],[]),'smoke',holes=[[(3,44,6)],[(-22,61,5),(18,65,6),(0,71,5)],[(-24,71,3.4),(20,74,4),(0,79,3.6)]][k-4],edge='ink',seed=k,clean=6); 
        if k==4: fire(f,[(-14,-8,14,3.4,0),(3,-10,18,4,0),(17,-8,12,3,0)],k,seed=9,heart=.4)
        if k>=2: q=rng(k+90); f.dots([(q.uniform(-34,34)*(1+k*.08),q.uniform(0,30)+k*10,int(q.integers(1,5)),int(q.integers(1,3))) for _ in range(9 if k<5 else 5)],'fire')
        F.append(f)
    add('Fire bursts','2 4 5 5 5 6 6',F,'A foe struck by fire')
    F=[]
    for k in range(6):
        f=Fx(170,120,20,50)
        if k<4: jet(f,k,[34,74,96,70][k],[7,9,8,4][k],[13,21,25,20][k],'fire',seed=12,n=7,a=-6); 
        if k==3: f.puffs(sum([cloud(x,y,r,6,i) for i,(x,y,r) in enumerate([(64,14,9),(84,2,10),(70,-14,8)])],[]),'smoke',edge='ink')
        if k>3: Q=[[(74,24,9),(98,12,10),(82,-4,8)],[(84,36,6),(110,24,6.5),(92,8,5)]][k-4]; f.puffs(sum([cloud(x,y,r,6,i+k) for i,(x,y,r) in enumerate(Q)],[]),'smoke',holes=[[],[(83,33,4.4),(110,21,4.6),(91,6,3.6)]][k-4],edge='ink',seed=k,clean=6)
        q=rng(k); f.dots([(q.uniform(20,110),q.uniform(-28,28),int(q.integers(2,5)),int(q.integers(1,3))) for _ in range(7 if k<5 else 3)],'fire'); F.append(f)
    add('Furnace door opens','3 5 6 5 6 7',F,'Furnace Hand, from the belly')
    # ---- frost
    F=[]; C=[(-24,0,22,112,5),(24,0,24,68,5),(-13,-2,36,101,6.4),(14,-2,33,78,6),(0,-3,48,91,7.4),(-34,1,13,128,3.8),(34,1,14,54,3.8),(6,-4,22,86,5.4),(-7,-4,20,96,5)]
    for k in range(7):
        f=Fx(130,96,65,14); g=[.30,.86,1.06,1.0,0,0,0][k]
        if g: shards(f,[(x,y,l*g,a,w*(.7+.3*g)) for x,y,l,a,w in C])
        if k in(2,3): f.star((3,30),[(90*i,[9,6][k-2]*(1 if i%2 else .7),1.7) for i in range(4)],2,'frost',lev=lambda v,t:.9); f.star((-15,18),[(90*i,[5,8][k-2]*(1 if i%2 else .7),1.4) for i in range(4)],1.5,'frost',lev=lambda v,t:.9)
        if k>=4:
            P=fall(13,23,70,[0,0,0,0,.14,.42,.74][k],66,10,160,(0,16)); shards(f,[(x*1.0,y,[11,9,7][k-4]*(1 if i%2 else .7),i*61+k*70,[3.4,2.8,2.2][k-4]) for i,(x,y,*_) in enumerate(P) if y>0],seed=k*13)
        if k!=3: f.puffs(sum([cloud(x,2+max(0,k-3)*3,r*[.7,1,.9,.8,1.1,.8,.5][k],5,i+k) for i,(x,r) in enumerate(((-30,5),(-15,4.4),(14,4.6),(31,5)))],[]),'snow',seed=k,holes=[] if k<5 else [(x,-1+(k-3)*3,r*.7) for x,r in((-30,5),(-15,4.4),(14,4.6),(31,5))])
        F.append(f)
    add('Frost grows and breaks','3 4 5 18 3 5 6',F,'Hold the fourth drawing while a foe is frozen to the spot',ground=True)
    F=[]
    for k in range(5): f=Fx(110,90,55,45); g=[.35,.9,1.1,1.25,1.4][k]; shards(f,[(*pol([4,9,15,26,36][k],a),[12,19,19,13,8][k]*(1 if i%2 else .72),a,[3,4,3.6,2.8,2][k]) for i,a in enumerate(ang(9,33))],seed=k*7); [f.star((0,0),[(60*i+k*20,[12,15][k],3) for i in range(6)],[4,4][k],'frost',lev=lambda v,t:v+.55)] if k<2 else 0; q=rng(k); f.dots([(*pol(q.uniform(12,44)*g*.8,q.uniform(0,360)),4,int(q.integers(1,3))) for _ in range(7)],'frost'); F.append(f)
    add('Frost hit','2 4 4 5 5',F,'A foe struck by frost')
    # ---- storm
    F=[]
    for k in range(6):
        f=Fx(130,240,65,18)
        if k==0: bolt(f,(-6,205),(-2,120),1.8,4,n=5,amp=6,forks=1)
        if k in(1,2,3): bolt(f,(-10+k*6,208),(0,0),[0,5.0,3.6,1.8][k],[0,6,19,27][k],n=11,amp=11,forks=[0,4,3,1][k])
        if 0<k<5:
            n=[0,9,9,7,4][k]; 
            for i in range(n): a=180*(i+.5)/n; r0,r1=[0,4,14,24,32][k],[0,34,42,46,44][k]*(1 if i%2 else .7); f.lines([(zig(pol(r0,a)*[1,.62],pol(r1,a)*[1.1,.62],3,2.6,k*20+i),np.linspace([0,2.6,2,1.3,.9][k],.3,4))],'storm',lev=lambda v,t:v*1.3+.2)
        if k>=2: ground_ring(f,k-1,34,14,'soot' if k<0 else 'smoke',seed=31,n=6,r0=6)
        if k>=4: q=rng(k); [f.lines([(zig(p:=pol(q.uniform(6,30),q.uniform(10,170)),p+pol(9,q.uniform(0,360)),3,2,i+k*4),[1.1,1,.8,.3])],'storm',lev=lambda v,t:v+.3) for i in range(4 if k==4 else 2)]
        F.append(f)
    add('Storm strikes','2 3 3 4 5 5',F,'One bolt from above. The second and third drawings are two different bolts, so it flickers',ground=True)
    return R
from flying import drop,wake
if __name__=='__main__':
    import book; book.make('elements','Water, fire, frost and storm','# drawings. Fire is red orange with real smoke, lightning is sea green, ice is cut like glass. Amber is kept for stopped time.',rows(),'the mouth, the middle or the ground point, as the row says')
