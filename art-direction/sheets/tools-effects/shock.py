"""Sound, light and shock: rings, tolls, sparks, flashes. Anchor: the middle of the thing that makes it."""
from ground import *
def trem(c,r,a0,a1,amp,freq,ph=0,s=(1,1),n=None):
    """a trembling ring: the drawn line itself shakes, so you see that it is sound"""
    n=n or max(24,int(abs(a1-a0)/2.2)); a=np.radians(np.linspace(a0,a1,n)); rr=r+amp*np.sin(a*freq+ph); return np.stack([c[0]+rr*np.cos(a)*s[0],c[1]+rr*np.sin(a)*s[1]],1)
def rings(f,k,R,ramp,seed=0,n=3,gap=8,freq=14,amp=1.7,a0=0,a1=360,s=(1,1),c=(0,0),w=1.9,steps=(.22,.5,.76,.94,1.06,1.15),br=None):
    """n rings, the first one furthest. They tremble, thin out and break"""
    q=rng(seed+k*7); K_=min(k,5)
    for j in range(n):
        r=R*steps[K_]-j*gap*(.7+.3*K_/2)
        if r<4: continue
        wj=w*[1.15,1.1,.95,.75,.6,.45][K_]*(1-.20*j); cuts=[0,0,2,4,6,8][K_]; span=a1-a0; full=abs(span)>=359
        if cuts==0: segs=[(a0,a1)]
        else: g=[0,0,.10,.26,.44,.62][K_]; o=q.uniform(0,1); segs=[(a0+span*((i+o*(1 if full else 0))/cuts),a0+span*((i+o*(1 if full else 0)+1-g*q.uniform(.7,1.3))/cuts)) for i in range(cuts)]
        for x,y in segs:
            P=trem(c,r,x,y,amp*[.6,1,1.1,1,.8,.5][K_]*(1-.2*j),freq,ph=k*2.1+j,s=s); m=len(P); W=np.full(m,wj) if cuts==0 and full else wj*np.sin(np.linspace(.06,.94,m)*math.pi)**.6+.05
            f.lines([(P,W)],ramp,lev=lambda v,t,j=j:v*.55+[.62,.55,.45,.36,.26,.16][K_]-.10*j,th=.36)
def zig(a,b,n,amp,seed):
    q=rng(seed); a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; L=np.linalg.norm(d); u=d/L; m=np.array([-u[1],u[0]]); t=np.linspace(0,1,n+1); s=1; P=[]
    for i,x in enumerate(t): P.append(a+d*(x+(q.uniform(-.25,.25)/n if 0<i<n else 0))+m*(0 if i in(0,n) else s*amp*q.uniform(.45,1.1))); s=-s
    return np.array(P)
def bolt(f,a,b,w,seed,ramp='storm',n=7,amp=7,forks=3,glow=True):
    """lightning as a drawn jagged stroke with a hard pale heart"""
    P=zig(a,b,n,amp,seed); q=rng(seed+5); W=np.linspace(w,w*.55,len(P)); L=[(P,W)]
    for i in range(forks): j=int(q.integers(1,len(P)-2)); d=P[j+1]-P[j]; e=P[j]+np.array([d[0]*math.cos(z)-d[1]*math.sin(z),d[0]*math.sin(z)+d[1]*math.cos(z)])*q.uniform(.9,1.6) if (z:=q.choice([-.8,.8])*q.uniform(.7,1.2)) else P[j]; L.append((zig(P[j],e,3,amp*.35,seed+i+9),np.linspace(w*.55,.2,4)))
    f.lines(L,ramp,lev=lambda v,t:v*1.5+.12,th=.4); return P
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    F=[Fx(130,130) for _ in range(6)]; [rings(f,k,50,'bell',seed=2,n=2,gap=9,freq=16) for k,f in enumerate(F)]; add('Handbell rings','3 4 4 4 4 4',F,'Handbell. The line itself trembles')
    F=[]
    for k in range(6): f=Fx(140,130,18,65); rings(f,k,104,'bell',seed=4,n=3,gap=13,freq=22,a0=-34,a1=34,w=2.2,steps=(.24,.46,.66,.84,.98,1.08)); F.append(f)
    add('Sound thrown forward','3 4 4 4 4 4',F,'Handbell attack 2, any shout')
    F=[]
    for k in range(7): f=Fx(330,224,165,112); rings(f,min(k,5),[128,128,128,128,128,128,134][k],'bell',seed=6,n=3,gap=17,freq=20,amp=2.4,s=(1,.62),w=3.0) if k<6 else rings(f,5,140,'bell',seed=9,n=1,s=(1,.62),w=1.4,amp=2); F.append(f)
    add('Great bell tolls','4 5 5 5 5 5 5',F,'Low Bell. Use Cracked floor from the ground sheet under it',layer='behind')
    F=[]
    for k in range(5):
        f=Fx(150,84,18,42); q=rng(k)
        for j,(y,l,w) in enumerate(((0,1,2.2),(9,.9,1.6),(-9,.9,1.6),(18,.74,1.1),(-18,.74,1.1))): a=[6,16,36,66,92][k]; b=[44,92,112,118,120][k]*l; f.lines([spk((a,y*(.35+a/90*.9)),(max(b,a+4),y*(.35+b/90*.9)),w*[1,1,.8,.6,.4][k],peak=.75)],'steam',lev=lambda v,t:v*.7+.38,th=.36)
        if k<4: f.puffs(sum([cloud(x,y,[4,6,5.4,3.6][k],6,i+k*5) for i,(x,y) in enumerate([[(4,0)],[(6,5),(12,-4)],[(3,13),(18,-10)],[(0,22),(20,-15)]][k])],[]),'steam',holes=[(),(),[(4,10,3)],[(1,19,2.6),(21,-17,2.4)]][k],seed=k)
        F.append(f)
    add('Whistle blast','3 4 4 4 4',F,'Yard whistle and steam pipes')
    # ---- shock
    F=[]
    for k in range(4):
        f=Fx(120,80); q=rng(40+k)
        for i in range(4): a=q.uniform(0,360); p=np.array([q.uniform(-34,34),q.uniform(-13,13)]); e=p+pol(q.uniform(16,27),a)*[1,.8]; f.lines([(zig(p,e,4,3.6,k*9+i),np.linspace(1.7,.4,5))],'storm',lev=lambda v,t:v*1.4+.25,edge='17505c')
        f.dots([(q.uniform(-44,44),q.uniform(-22,22),int(q.integers(2,5)),int(q.integers(1,3))) for _ in range(6)],'storm'); F.append(f)
    add('Shock lines','3 3 3 3',F,'Rope Eel, laid along its back. Sea green, never purple',loop=True)
    F=[]
    for k in range(6):
        f=Fx(120,120); q=rng(60+k); n=[4,8,8,6,4,2][k]; r0,r1=[(2,20),(4,40),(16,46),(28,50),(36,52),(42,52)][k]
        for i in range(n): a=360*(i+q.uniform(-.2,.2))/n+k*17; f.lines([(zig(pol(r0,a),pol(r1*q.uniform(.75,1.05),a+q.uniform(-10,10)),4 if k<4 else 2,[3,5,5,4,3,2][k],k*30+i),np.linspace([2.6,2.8,2.0,1.4,1.0,.8][k],.35,5 if k<4 else 3))],'storm',lev=lambda v,t:v*1.4+.18)
        if k<2: f.star((0,0),[(i*60+15,[14,20][k],3) for i in range(6)],[5,7][k],'storm',lev=lambda v,t:v*2+.45)
        f.dots([(*pol(q.uniform(r1*.6,r1*1.1),q.uniform(0,360)),int(q.integers(1,4)),int(q.integers(1,3))) for _ in range(7)],'storm'); F.append(f)
    add('Shock lands','2 3 4 4 4 3',F,'')
    F=[]
    for k in range(4):
        f=Fx(110,84); q=rng(80); 
        for i in range(26):
            x=q.uniform(-44,44); y=38-((q.uniform(0,76)+k*5.5*(1+.4*(i%3)))%76); tw=(i+k)%4; x+=math.sin(k*1.57+i)*2
            if tw==0: f.lines([([(x-2,y),(x+2,y)],[.6,.6]),([(x,y-2),(x,y+2)],[.6,.6])],'gold',lev=lambda v,t:.9,th=.3)
            else: f.dots([(x,y,[4,3,2,1][tw],2 if tw==1 else 1)],'gold')
        F.append(f)
    add('Spark dust','6 6 6 6',F,'Lamp Moth. Falls and winks',loop=True)
    # ---- light of the lamps
    F=[]
    for k in range(6):
        f=Fx(190,96,95,18); 
        for i in range(7):
            a=180*(i+.5)/7; l=[22,58,66,60,48,30][k]*(1-.16*(i%2)); r0=[3,8,24,38,44,28][k]
            if k>=5 and i%2: continue
            f.lines([spk(pol(r0,a)*[1,.8],pol(max(l,r0+6),a)*[1.18,.95],[4,5,3.6,2.2,1.2,.8][k],peak=.55)],'lamp',lev=lambda v,t:v*1.3+[.4,.35,.25,.2,.1,.05][k])
        w=[16,44,62,72,76,0][k]
        if w: f.lines([(np.stack([np.linspace(-w,w,40),np.zeros(40)],1),np.sin(np.linspace(.04,.96,40)*math.pi)**.6*[5,6,4,2.4,1.2,0][k]+.05)],'lamp',lev=lambda v,t:v*1.3+[.5,.45,.35,.22,.1,0][k])
        F.append(f)
    add('Lamp strikes the ground','2 3 4 5 5 5',F,'Lamp Sentry and Old Sentry. Bars of light stand up from the floor',ground=True)
    F=[]
    for k in range(5): f=Fx(60,60); r=[4,11,16,9,4][k]; f.star((0,0),[(90*i+[0,8,16,24,32][k],r*(1 if i%2 else .72),[1.4,1.9,2.0,1.4,1.0][k]) for i in range(4)],[1.6,2.6,2.2,1.5,.9][k],'hit',lev=lambda v,t:v*2+.45); F.append(f)
    add('Glint','3 3 4 3 3',F,'Before a big blow: on the blade, or running round the peacock’s wheel')
    # ---- wind and weight
    F=[]
    for k in range(4):
        f=Fx(150,60,75,24)
        for j,(y,rx_,o) in enumerate(((-6,40,0),(4,54,130),(15,46,250))):
            a=o+k*90; 
            for s0,l in((0,150),(190,90)): P=arcp((0,y),rx_,rx_*.20,a+s0,a+s0+l,44); f.lines([(P,np.sin(np.linspace(.03,.97,44)*math.pi)**.7*[1.5,1.2,1.3][j]+.05)],'paper',lev=lambda v,t:v*.5+.45+.1*t,th=.36)
        F.append(f)
    add('Wind of a spin','3 3 3 3',F,'Sour Vintage and any whirling foe. Split it: half in front, half behind',loop=True)
    F=[]
    for k in range(6):
        f=Fx(230,84,115,26); w=[26,56,80,96,104,108][k]
        for sc,wd in((1,2.6),(.72,1.5)):
            if k>3 and sc<1: continue
            n=[1,1,3,5,7,9][k]
            for i in range(n): g=[0,0,.12,.3,.5,.7][k]; a=360*i/n+20; f.lines([(arcp((0,0),w*sc,w*sc*.17,a,a+360/n*(1-g),60),wd*[1.3,1.2,1,.8,.6,.45][k]*(np.sin(np.linspace(.04,.96,60)*math.pi)**.5 if n>1 else np.ones(60)))],'paper',lev=lambda v,t:v*.5+.45,th=.36)
        if 0<k<6: ground_ring(f,k-1,w*.95,8,seed=21,n=8,r0=5.5)
        F.append(f)
    add('Stomp ring','3 3 4 4 5 5',F,'Upper Half’s fists, Stray Arch, Low Bell. Jump it',layer='ground',ground=True)
    return R
if __name__=='__main__':
    import book; book.make('sound-and-shock','Sound, light and shock','# drawings. Bells, whistles, sparks and lamps. A sound is a line that trembles, so it never looks like a magic ring.',rows(),'the middle of whatever makes it')
