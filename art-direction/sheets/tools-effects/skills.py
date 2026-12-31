"""The six heroes' skills, one sheet each. Effects only, on their own layer. Frame times follow the game's hit ticks."""
import sys
from spells import *
from flying import arrow, SHAFT, SILV
from paper import PAGE as PAGE_
from shock import trem
from swings import thr
def Cv(w=200,h=150,ax=60,ay=18): return Fx(w,h,ax,ay)
def P_(*p): return np.array(p,float)
def ln(f,pts,w,ramp,edge='ink',lv=.55,th=.4): f.lines([(np.array(pts,float),w)],ramp,lev=lambda v,t:v*.8+lv,edge=edge,th=th)
def fill(f,pts,ramp,lv,edge='ink'): f.poly(np.array(pts,float),lv,ramp,edge=edge,th=.45)
def turn(pts,c,deg): t=math.radians(deg); R=np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]); return (np.array(pts,float))@R.T+np.array(c,float)
def crk(f,c,l,w,seed=1):
    """a split in the floor running out both ways from c"""
    q=rng(seed); L=[]
    for sd in(-1,1):
        P=[np.array(c,float)]; n=max(3,int(l/10))
        for i in range(n): P.append(P[-1]+np.array((sd*l/n,(-1)**i*q.uniform(1.0,3.2))))
        L.append((np.array(P),np.linspace(w,.4,len(P))))
        j=len(P)//2; L.append((np.array([P[j],P[j]+(sd*l*.22,q.choice((-6,6)))]),[w*.6,.3]))
    f.lines([(p+[0,1.2],ww) for p,ww in L],'sand',lev=lambda v,t:v*.3+.6,th=.34); f.lines(L,'soot',lev=lambda v,t:v*.3+.15,th=.34)
def chips(f,c,n,j,seed=4,m=None,sp=1.0):
    """n pieces thrown up from c, j beats after"""
    q=rng(seed); P=[]
    for i in range(n):
        a=q.uniform(25,155); v=q.uniform(9,19)*sp; x=c[0]+math.cos(math.radians(a))*v*j*1.2; y=c[1]+math.sin(math.radians(a))*v*j-3.2*j*j
        if y>1: P.append((x,y,q.uniform(2.2,4.4),seed+i))
    if P: rocks(f,m=m or DK,P=P)
def dust(f,x,y,r,seed,holes=()): f.puffs(cloud(x,y,r,5,seed,squash=.7),'dust',seed=seed,bias=-.22,holes=holes,floor=lambda X:0*X+.5)
def hand(f,x,y,s,ramp,edge,lv=.7,m=1):
    disc(f,x,y,4.2*s,ramp,lv,edge)
    for i,(a,l) in enumerate(((122,7),(100,9),(78,9),(56,7.5))):
        d=pol(1,a if m>0 else 180-a); ln(f,[np.array((x,y))+d*3.6*s,np.array((x,y))+d*(3.6+l)*s],1.5*s,ramp,edge,lv-.1)
    d=pol(1,8 if m>0 else 172); ln(f,[np.array((x,y))+d*3.4*s,np.array((x,y))+d*8.4*s],1.7*s,ramp,edge,lv-.1)
def axe(f,c,deg,s=1.):
    H=turn([(0,-19*s),(0,15*s)],c,deg); ln(f,H,1.7*s,'wood','2c1608',.4)
    head=[(1,6),(9,4),(15,-3),(18,8),(17,19),(11,25),(8,17),(1,14)]; fill(f,turn([(x*s,y*s) for x,y in head],c,deg),'steel',.55,'1c1e2c')
    ln(f,turn([(15*s,-1*s),(17*s,8*s),(16*s,18*s),(11*s,23*s)],c,deg),.9*s,'silver',None,.8)
    fill(f,turn([(-1*s,8*s),(-8*s,6*s),(-8*s,13*s),(-1*s,12*s)],c,deg),'rust',.45,'3a1008')
def block(f,x,y,w,h,lv=.45,ramp='stone',edge='1a1824'):
    fill(f,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],ramp,lv,edge)
    fill(f,[(x,y+h),(x+2.4,y+h-2.4),(x+w-2.4,y+h-2.4),(x+w,y+h)],ramp,lv+.28,None)
    fill(f,[(x,y),(x+2.4,y+2.4),(x+w-2.4,y+2.4),(x+w,y)],ramp,max(.05,lv-.22),None)
def envelope(f,x,y,deg,s=1.):
    Q=lambda p:turn([(a*s,b*s) for a,b in p],(x,y),deg)
    fill(f,Q([(-8,-5.4),(8,-5.4),(8,5.4),(-8,5.4)]),'paper',.78,'4a3420'); ln(f,Q([(-8,5.4),(0,-1),(8,5.4)]),.7,'paper',None,.35); disc(f,*Q([(0,-1)])[0],2.0*s,'red',.45,'3a0c10')
def teacup(f,x,y,k,s=1.):
    fill(f,[(x-9*s,y+9*s),(x+9*s,y+9*s),(x+6*s,y),(x-6*s,y)],'paper',.82,'3a2a20'); ln(f,arcp((x+9*s,y+5.2*s),4*s,3.4*s,-90,95,n=14),1.2,'paper','3a2a20',.6)
    ln(f,[(x-7*s,y+6*s),(x+7*s,y+6*s)],.9,'glaze','141c5a',.3); ln(f,[(x-12*s,y-1),(x+12*s,y-1)],1.6,'paper','3a2a20',.55)
    for i,dx in enumerate((-4,3)):
        u=np.linspace(0,1,18); P=np.stack([x+dx*s+2.4*np.sin(u*7+k*1.6+i*2),y+11*s+u*15*s],1); ln(f,P,np.sin(np.linspace(.1,.95,18)*math.pi)*1.3+.1,'steam','7c94a4',.6)
def arr(f,tip,a,L=30,roll=0): m=N(); arrow(m,tip,a,roll=roll,L=L); f.solid(m)
def streak(f,x0,x1,y,w,ramp,edge=None,lv=.6): f.lines([spk((x1,y),(x0,y),w,peak=.12)],ramp,lev=lambda v,t:v*.8+lv,edge=edge,th=.36)
class Sheet:
    def __init__(s): s.R=[]
    def add(s,name,times,F,note,loop=False,layer='front'): s.R.append(dict(name=name,times=times,frames=F,note=note,layer=layer,loop=loop))
def caz():
    S=Sheet()
    # Hullsplitter
    F=[]
    top=(-10,108); arc_=spl([(-24,92),(-2,116),(28,104),(48,66),(52,4)],14)
    for k in range(6):
        f=Cv(190,160,60,20)
        if k==0: glint(f,top,7,'hit',rot=45,edge='7a3a10')
        elif k==1: trail_arc(f,arc_,26,'rust',0,side=1,seed=3,lw=1.3)
        else:
            if k<4: trail_arc(f,arc_,26,'rust',k-1,side=1,seed=3,lw=1.3)
            if k in(2,3): burst(f,k,30,n=10,seed=5,ramp='hit',c=(52,7),s=(1,.7))
            crk(f,(52,3),[0,0,20,34,40,40][k],[0,0,3.0,3.0,2.4,1.6][k])
            chips(f,(52,4),9,[0,0,.6,1.3,2.2,3.0][k],seed=9)
            if k>=3: dust(f,32-k,5,4+k,k); dust(f,74+k*2,5,4+k,k+7)
        F.append(f)
    S.add('Hullsplitter','11 4 3 4 5 6',F,'Overhead chop that splits the floor. Verve 15. Anchor at Caz’s feet')
    # Dead Stop
    F=[]
    def jaw(f,x,sd):
        for y in(14,62):
            fill(f,[(x,y),(x-sd*20,y),(x-sd*20,y+7),(x-sd*7,y+7),(x-sd*7,y+(17 if y<40 else -10)),(x,y+(17 if y<40 else -10))] if y<40 else [(x,y+7),(x-sd*20,y+7),(x-sd*20,y),(x-sd*7,y),(x-sd*7,y-14),(x,y-14)],'steel',.45,'14161f')
        fill(f,[(x,8),(x+sd*6,12),(x+sd*6,66),(x,70)],'steel',.3,'14161f'); ln(f,[(x+sd*1.2,14),(x+sd*1.2,64)],1.1,'silver',None,.8)
        for y in(18,39,60): disc(f,x+sd*3,y,2.0,'rust',.6,'2a0c06')
    for k in range(5):
        f=Cv(180,110,90,16); g=[52,19,23,22,22][k]
        for sd in(-1,1):
            jaw(f,sd*g,sd)
            if k==0: [streak(f,sd*(g+30),sd*(g+9),y,1.6,'silver','34364a') for y in(16,39,62)]
        if k==1: burst(f,1,20,n=8,seed=2,c=(-14,39),s=(.8,1.2)); burst(f,1,20,n=8,seed=4,c=(14,39),s=(.8,1.2))
        if k>=2: [star4(f,x,y,z) for x,y,z in((-34,78,5),(36,30,4),(30,80,3.4),(-36,8,3))[:k]]
        F.append(f)
    S.add('Dead Stop','12 3 3 4 6',F,'Iron jaws slam shut round the foe. Then use the stopped time sheet. Verve 25. Anchor on the floor under it')
    # Crane Swing
    F=[]
    for k in range(8):
        f=Cv(216,130,108,22)
        def sweep(a0,a1,y,ph,seed):
            P=arcp((0,y),66,15,a0,a1,n=60); trail_arc(f,P,13,'rust',ph,side=-1 if a1>a0 else 1,seed=seed,lw=1.25)
        if k==0: sweep(150,250,30,0,1)
        elif k==1: sweep(180,420,34,0,2)
        elif k==2: sweep(270,510,36,2,2); dust(f,-56,5,6,1)
        elif k==3: sweep(200,520,48,1,3)
        elif k==4: sweep(330,600,50,2,3); dust(f,58,5,7,2)
        elif k==5: sweep(160,520,62,1,4); sweep(0,200,24,2,5)
        elif k==6: sweep(260,520,64,2,4)
        else: sweep(300,520,66,3,4)
        if k>=2:
            for i in range(4):
                x=(-1)**i*(92-(k-2)*11-i*4)
                if abs(x)>24: streak(f,x+(14 if x>0 else -14),x,5+i*4,1.4,'sand','6a4e34')
        F.append(f)
    S.add('Crane Swing','13 5 4 5 4 5 4 8',F,'Three turns that drag foes into a heap. Verve 20. Anchor at Caz’s feet',layer='front')
    # Cast Off
    F=[]
    for k in range(6):
        f=Cv(120,80,80,40); a=-60*k
        P=arcp((0,0),24,24,90+a+20,90+a+170,n=30); ln(f,P,np.linspace(.2,2.2,30),'silver','34364a',.55)
        axe(f,(0,0),a)
        for j,r in enumerate((30,38,46)):
            T=trem((2,0),r+(k%2)*2,150,210,1.8,26,ph=k*2+j); ln(f,T,np.sin(np.linspace(.08,.92,len(T))*math.pi)*(1.4-j*.3)+.1,'paper','4a3420',.6)
        F.append(f)
    S.add('Cast Off','3 3 3 3 3 3',F,'The axe in flight, shouting all the way. Flies out and comes back. Verve 18',loop=True)
    # Cutting Torch
    F=[]
    path_=spl([(18,6),(46,20),(58,52),(48,92),(22,112)],14)
    for k in range(7):
        f=Cv(170,176,45,20)
        m=len(path_); n=[int(m*.45),int(m*.8),m,m,m,m,m][k]; Q=path_[:n]
        if k<5:
            ln(f,Q,[3.4,3.8,3.4,2.4,1.4][k],'fire','6a1612',.45,th=.45); ln(f,Q,[1.8,2.0,1.8,1.1,.6][k],'fire',None,.98)
        for i,t in enumerate((.12,.26,.4,.55,.7,.86)):
            p=Q[min(int(t*(m-1)),len(Q)-1)]
            if 1<=k<=4 and t<=n/m: blaze(f,p[0]-1,p[1],[0,4.4,5,4,2.6][k]*(1+.3*(i%2)),[0,16,26,24,14][k]*(1-.07*i),i*2+k*1.7)
        if k<5:
            tip=Q[-1]; q=rng(k*5+2)
            if k<3: glint(f,tip,[9,11,8][k],'gold',edge='8a3010',rot=20*k)
            for i in range([10,16,18,12,7][k]):
                a=q.uniform(-70,40); d=q.uniform(8,26+k*9); p0=Q[int(q.uniform(.35,1)*(len(Q)-1))]; e=p0+pol(d,a)-(0,(d*d)/90)
                f.spike(e,e-pol(q.uniform(5,11),a-18),1.2,'gold',lev=lambda v,t:v*.9+.4,edge='8a3010')
        q=rng(k+31)
        for i in range([2,6,10,14,12,9,6][k]): f.dots([(q.uniform(20,110),max(2,q.uniform(4,110)-k*4),int(q.integers(2,5)),int(q.integers(1,3)))],'gold')
        if k>=4: f.puffs(cloud(40-(k-4)*3,112+(k-4)*9,7+k-4,5,k),'smoke',seed=k,holes=[(44,120+(k-4)*9,5)] if k==6 else ())
        F.append(f)
    S.add('Cutting Torch','11 4 5 4 6 6 8',F,'A rising cut, white hot like a torch, sparks pouring off. Verve 25. Anchor at Caz’s feet')
    # Keelpost
    F=[]
    def keel(f,h,br,lit):
        fill(f,[(30,0),(42,0),(40,h),(36,h+8),(32,h)],'rust',.38,'2a0c06'); ln(f,[(33.6,3),(34.6,h)],1.2,'rust',None,.7)
        for i,y in enumerate((18,36,54,72)):
            if y<h*br:
                for sd in(-1,1):
                    P=bez((36,y-4),(36+sd*20,y-2),(36+sd*24,y+14),n=14); ln(f,P,np.linspace(3.0,.8,14),'rust','2a0c06',.3+lit*.2); disc(f,36,y-4,1.6,'gold',.6,None)
    for k in range(6):
        f=Cv(150,130,50,18); h=[20,60,84,84,84,84][k]; keel(f,h,[0,.5,1,1,1,1][k],1 if k==3 else 0); crk(f,(36,2),[18,32,32,28,28,28][k],2.2,seed=3)
        if k<3: dust(f,14,5,7+k*2,k); dust(f,60,5,7+k*2,k+4); chips(f,(36,4),6,.5+k*.8,seed=21)
        if k==3: glint(f,(36,h+14),9,'gold',edge='8a5010')
        if k==4: glint(f,(58,52),5,'gold',edge='8a5010',rot=45)
        if k==5: glint(f,(16,34),4,'gold',edge='8a5010',rot=45)
        F.append(f)
    S.add('Keelpost','4 4 8 6 30 30',F,'A ribbed post stands where the axe went in. Foes cannot pass. Hold the last two while it lasts. Verve 25',layer='front')
    # All Hands
    F=[]
    for k in range(6):
        f=Cv(210,172,60,20); c=(6,84)
        for j in range(3):
            r=10+k*13-j*13
            if 8<r<64:
                for a0,a1 in((20,80),(100,160)):
                    T=trem(c,r,a0,a1,2.0,24,ph=k+j); ln(f,T,np.sin(np.linspace(.08,.92,len(T))*math.pi)**.6*max(.6,2.4-r*.022)+.1,'paper','4a3420',.6)
        if k<2: glint(f,c,8-k*2,'gold',edge='8a5010')
        if k>=2:
            for i,(x,y) in enumerate(((20,116),(42,90),(30,60),(58,128),(62,66))):
                d=(k-2)*17+i*3; e=np.array((x+d,y+(58-y)*(k-2)*.16)); [chev_r(f,e[0]-off,e[1]-5,7,6,'rust','3a1008') for off in((0,9) if k<5 else (0,))]
        F.append(f)
    S.add('All Hands','6 4 4 4 5 7',F,'A yard whistle, and every friend turns on one target. Verve 30. Anchor at Caz’s feet')
    # Bring Them Home
    F=[]
    ends=[(70,4),(112,18),(150,2),(188,22),(212,6),(96,40),(170,46)]
    def rope(f,a,b,sag,t,w=1.5):
        u=np.linspace(0,t,40); P=np.stack([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-sag*np.sin(u*math.pi)],1); ln(f,P,w,'wood','2c1608',.55)
        if t>=1: fill(f,[(b[0]-3,b[1]+4),(b[0]+5,b[1]+1),(b[0]+2,b[1]-3),(b[0]-2,b[1])],'steel',.6,'14161f')
    for k in range(10):
        f=Cv(280,180,40,22); h=(4,62)
        if k==0: [glint(f,h,11,'gold',edge='8a5010'),trail_arc(f,arcp(h,30,30,200,-60,n=50),12,'rust',0,side=1,seed=2)]
        elif k<=2:
            for i,e in enumerate(ends): rope(f,h,e,-26+i*3,[.45,.9][k-1])
        elif k<=5:
            for i,e in enumerate(ends): rope(f,h,e,[10,3,0][k-3]*(1+(i%2)*.4),1,1.5 if k<5 else 1.9)
            if k==5: [glint(f,(h[0]+(e[0]-h[0])*.6,h[1]+(e[1]-h[1])*.6),6,'gold',edge='8a5010') for e in ends[::2]]
        elif k==6:
            for i,e in enumerate(ends):
                for t0,t1 in((0,.22),(.4,.6),(.78,1.0)):
                    u=np.linspace(t0,t1,10); P=np.stack([h[0]+(e[0]-h[0])*u,h[1]+(e[1]-h[1])*u+(-1)**i*6*(t0+.2)],1); ln(f,P,1.4,'wood','2c1608',.55)
            burst(f,1,58,n=16,seed=12,ramp='gold',c=(140,40),s=(1.25,.9))
        else:
            j=k-6; burst(f,min(j+1,4),62,n=16,seed=12,ramp='gold',c=(140,40),s=(1.25,.9)); crk(f,(140,3),[60,86,92][j-1],[3.4,2.6,1.6][j-1],seed=8)
            chips(f,(140,6),16,j*.9,seed=31,sp=1.2)
            if j<3: dust(f,92,6,9+j*3,j); dust(f,190,6,9+j*3,j+5)
        F.append(f)
    S.add('Bring Them Home','10 6 6 8 8 20 6 6 8 10',F,'Lines go out to every foe, hold them fast, then let go all at once. Verve 100. Anchor at Caz’s feet')
    return S.R
def streak_v(f,x,y0,y1,w,ramp): f.lines([spk((x,y1),(x,y0),w,peak=.1)],ramp,lev=lambda v,t:v*.8+.6,edge='34364a',th=.36)
def severine():
    S=Sheet(); navy=('navy','0c1030')
    F=[]
    for k in range(6):
        f=Cv(210,90,40,-18)
        if k==0: glint(f,(10,54),7,'glaze',edge='141c5a',rot=45)
        else:
            thr(f,(8,52),(96,52),[5,7,6,5,4,3][k],'glaze',[0,0,1,2,3][k-1],seed=4)
            if k in(1,2,3): ln(f,[(100,52),([0,128,140,150][k],52)],.55,'paper','4a3420',.9)
            if k==2: burst(f,1,20,n=8,seed=6,ramp='hit',c=(98,52))
            if k==3: burst(f,2,24,n=8,seed=6,ramp='hit',c=(98,52))
        F.append(f)
    S.add('Good Posture','9 3 4 5 6 7',F,'One long, exactly straight thrust. Verve 15. Anchor at Severine’s feet')
    def pennant(f,x,y,h,k,flip=1):
        ln(f,[(x,y),(x,y+h)],1.5,'wood','2c1608',.45); fill(f,[(x,y+h),(x+3,y+h+8),(x,y+h+14),(x-3,y+h+8)],'silver',.7,'1c1e2c')
        u=np.linspace(0,1,12); w=3*np.sin(u*5+k*1.4)*u
        fill(f,list(zip(x-flip*u*30,y+h-1+w))+list(zip(x-flip*u[::-1]*30,y+h-19+19*.5*u[::-1]+w[::-1])),'navy',.5,'070a20'); ln(f,list(zip(x-flip*u*22,y+h-7+w*.9+u*2)),1.1,'gold','5a3808',.6)
    F=[]
    for k in range(5):
        f=Cv(120,144,60,16)
        pennant(f,-6,[30,0,-2,0,0][k],78,k)
        if k==0: [streak_v(f,x,128,108,1.4,'silver') for x in(-14,2)]
        if k==1: burst(f,1,18,n=8,seed=9,c=(-6,4),s=(1.3,.5)); dust(f,-20,5,6,1); dust(f,10,5,6,2)
        if k>=2: [chev(f,24,y,9,7,'glaze','141c5a',2.0,down=True,lv=.5) for y in((92,74,56) if k>2 else (92,74))]
        F.append(f)
    S.add('Stand Fast','14 3 3 4 6',F,'A colour is planted and the order given. Then use the stopped time sheet. Verve 25. Anchor on the floor under the foe')
    F=[]
    def bar(f,x,h):
        for i,y in enumerate((8,31,54)):
            z=x+(3 if i==1 else 0)
            fill(f,[(z-7,y+22),(z+7,y+22),(z+7,y+10),(z,y),(z-7,y+10)],'gold',.5,'3a2004'); fill(f,[(z-5,y+20),(z+5,y+20),(z+5,y+11),(z,y+4),(z-5,y+11)],'navy',.5,None); ln(f,[(z,y+7),(z,y+18)],1.0,'silver',None,.9)
    for k in range(8):
        f=Cv(210,100,45,16)
        if k==0: glint(f,(8,54),7,'glaze',edge='141c5a',rot=45)
        hits_=((1,2,42),(3,4,66),(5,6,54))
        for n_,(a,b,y) in enumerate(hits_):
            if k==a: thr(f,(6,y),(82,y),6,'glaze',1,seed=n_); burst(f,1,15,n=8,seed=n_,c=(82,y))
            if k==b: thr(f,(6,y),(84,y),5,'glaze',2,seed=n_); burst(f,2,18,n=8,seed=n_,c=(84,y))
        if k>=5:
            bar(f,[0,0,0,0,0,96,116,134][k],15)
            [streak(f,[0,0,0,0,0,62,76,92][k],[0,0,0,0,0,92,112,130][k],y,1.6,'silver','34364a') for y in(14,38,58)]
            dust(f,[0,0,0,0,0,88,106,124][k],5,[0,0,0,0,0,7,9,8][k],k)
        F.append(f)
    S.add('Close Ranks','12 4 4 4 4 4 6 8',F,'Three thrusts, then a line pushes back. Verve 20. Anchor at Severine’s feet')
    F=[]
    for k in range(8):
        f=Cv(120,150,60,16); h=[14,34,58,82,96,104,110,110][k]
        for ph in(0,math.pi):
            u=np.linspace(0,1,70); x=(26-16*u)*np.sin(u*9+ph+k*.5); y=2+h*u
            if k<7: ln(f,np.stack([x,y],1),np.sin(np.linspace(.05,.96,70)*math.pi)**.6*[2,2.6,3,3,2.6,2,1.2][k]+.1,'glaze','141c5a',.45)
        q=rng(3)
        for i in range(10):
            t=(q.uniform(0,1)+k*.13)%1; x=q.uniform(-24,24)
            if k>=1 and t*110<h+10: mote(f,x,4+t*104,q.uniform(1.6,3.2),7,'lamp','2a645e')
        if 2<=k<=5: [chev(f,0,y,11,9,'gold','7a4a08',2.0,lv=.6) for y in((18,36,54)[:k-1] if k<5 else (58,78))]
        if k>=6: gleam(f,(0,62),[30,18][k-6],'lamp',w=3.4)
        F.append(f)
    S.add('Get Up, My Dear','6 6 6 6 8 8 8 10',F,'Play when the chant ends: two ribbons lift the fallen friend. Verve 40. Anchor on the floor under them')
    F=[]
    for k in range(8):
        f=Cv(312,110,72,18); hx=[14,44,74,104,134,170,198,212][k]
        if k<6:
            for y,l,w in((30,54,2.4),(44,80,3.0),(58,62,2.4),(70,36,1.8)): streak(f,hx-l,hx-(y%3)*4,y,w,'glaze','141c5a')
        for i in range(min(k+1,7)):
            x=8+i*27; age=k-i
            if age<4: f.lines([(arcp((x,3+(i%2)*4),5,2.6,-30,210,n=16),1.3)],'soot',lev=lambda v,t:v*.3+.2,th=.36)
            if 1<=age<=2: dust(f,x-6,6+age*2,4+age*2,i)
        if k in(1,3,5): burst(f,1,18,n=8,seed=k,c=(hx-6,44))
        if k>=6: ln(f,arcp((206,72),18,14,150,[-40,-70][k-6],n=30),np.linspace(.4,2.6,30),'gold','7a4a08',.6); glint(f,(226,70),[6,4][k-6],'gold',edge='7a4a08')
        F.append(f)
    S.add('Cavalry Manners','10 4 4 4 4 6 6 8',F,'Straight through, and a polite flourish after. Verve 28. Anchor where the run starts')
    F=[]
    q=rng(11); lances=[(y,q.uniform(0,34),q.uniform(.8,1.2)) for y in(8,24,40,56,72,88)]
    def lance(f,x,y,s,k):
        ln(f,[(x-52*s,y),(x,y)],1.4,'wood','2c1608',.45); fill(f,[(x,y+3),(x+12,y),(x,y-3)],'silver',.75,'1c1e2c')
        u=np.linspace(0,1,8); w=2.4*np.sin(u*6+k*2+y)*u; fill(f,list(zip(x-4-u*18,y+w+1))+list(zip(x-4-u[::-1]*18,y-7+4*u[::-1]+w[::-1])),'navy' if int(y/16)%2 else 'gold',.55,'070a20')
    for k in range(10):
        f=Cv(372,130,82,18); x=[-20,-2,0,30,82,140,196,244,262,262][k]
        if k<3:
            for y,o,s in lances[:[2,4,6][k]]: lance(f,x+o,y,s,k)
            [glint(f,(x+o+14,y),5,'gold',edge='7a4a08') for y,o,s in lances[k:k+2]]
        elif k<8:
            for y,o,s in lances:
                lance(f,min(x+o,252),y,s,k); streak(f,max(-58,x+o-110),x+o-58,y+1,1.4,'silver','34364a')
            [dust(f,max(-40,x-24-i*34),6,9+(i%2)*3,i+k) for i in range(4)]
            if k in(6,7): burst(f,k-5,34,n=12,seed=14,c=(246,48),s=(.8,1.2))
        else:
            j=k-8; [dust(f,30+i*46+j*(i%2)*8,8+j*5+(i%2)*4,[13,7][j],i+20) for i in range(5)]
            for y,o,s in lances[j::2]: glint(f,(150+o*2,y),[5,3][j],'gold',edge='7a4a08',rot=45)
        F.append(f)
    S.add('The Charge Nobody Ordered','8 8 16 6 6 6 6 6 8 10',F,'A rank of lances appears and goes through everything. Verve 100. Anchor at Severine’s feet')
    return S.R
if __name__=='__main__':
    import book, skills2
    who=sys.argv[1]
    fn={'caz':caz,'severine':severine,**skills2.ALL}[who]
    names=dict(caz='Caz',severine='Severine',zenobia='Zenobia',briska='Briska',evariste='Evariste',torquil='Torquil')
    book.make('skills-'+who,names[who]+': skills','# drawings. Effects only, to lay over the hero. Times follow the game’s hit ticks.',fn(),'the floor point named in each note; faces right')
