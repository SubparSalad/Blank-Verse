"""States worn on the whole body. Anchor: the floor under the figure (heroes are about 90 tall)."""
from field import *
def crystal(f,x,y,h,w,tilt=0,ramp='frost',edge='34549c',lv=(.9,.55)):
    """a faceted spike standing on (x,y)"""
    t=math.radians(tilt); R=lambda a,b:(x+a*math.cos(t)-b*math.sin(t),y+a*math.sin(t)+b*math.cos(t))
    f.poly([R(-w,0),R(-w*.8,h*.68),R(0,h),R(0,0)],lv[0],ramp,edge=edge,th=.45); f.poly([R(0,0),R(0,h),R(w*.85,h*.62),R(w,0)],lv[1],ramp,edge=edge,th=.45)
    f.lines([([R(-w*.45,h*.2),R(-w*.4,h*.55)],.6)],ramp,lev=lambda v,tt:v*0+.99,th=.3)
def zz(f,a,b,seed,w=1.8,ramp='storm',edge='17505c',n=4,amp=4): f.lines([(zig(a,b,n,amp,seed),np.linspace(w,.35,n+1))],ramp,lev=lambda v,t:v*1.4+.3,edge=edge,th=.4)
def plate_(f,x,y,w,h,ramp='glass',edge='3c5c84',lv=.6):
    P=[(x,y+h),(x+w,y+h*.45),(x+w,y-h*.45),(x,y-h),(x-w,y-h*.45),(x-w,y+h*.45)]
    f.lines([(np.array(P+[P[0]]),1.3)],ramp,lev=lambda v,t:v*.8+lv,edge=edge,th=.4)
    f.lines([spk((x-w*.5,y+h*.1),(x+w*.1,y+h*.55),.9,peak=.5)],ramp,lev=lambda v,t:v*.3+.9,th=.34)
PANES=((24,20),(39,20),(31.5,37),(24,54),(39,54),(31.5,71),(24,88),(39,88))
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    def loop(n,t,F,note='',**k): add(n,t,F,note,loop=True,**k)
    def body(): return Fx(120,136,60,14)
    q=rng(2)
    # fire
    S=[(-17,4,4.0,15),(15,8,3.6,13),(-10,40,3.2,11),(13,52,3.0,11),(-14,68,2.8,9),(8,26,3.0,10),(2,0,4.4,16),(9,78,2.4,8)]
    F=[]
    for k in range(4):
        f=body()
        for i,(x,y,w,h) in enumerate(S):
            flame(f,x,y,w,h*[1,1.25,.85,1.1][(i+k)%4],[2,-1,1,-2][(i+k)%4])
        for i in range(6): t=(i/6+k/4)%1; f.dots([(((i*37)%34)-17+2*math.sin(i+t*6),20+t*80,4 if t<.4 else 3,2 if t<.6 else 1)],'fire')
        F.append(f)
    loop('Burning',"5 5 5 5",F,'Flames catch on coat and boots')
    # poison
    B=[(q.uniform(-24,24),q.uniform(0,1),q.uniform(2.2,4.6)) for _ in range(9)]
    F=[]
    for k in range(6):
        f=body()
        for i,(x,y0,o,r) in enumerate(((-27,6,0,4.6),(22,4,.5,5.4),(-18,34,.3,2.8),(29,40,.8,3.4),(-30,58,.62,3.8),(14,66,.15,2.4),(27,74,.4,4.2),(-12,82,.9,3.0))):
            t=(o+k/6)%1; y=y0+t*16; xx=x+2.4*math.sin(t*7+i); rb=r*(.65+.5*t)
            if t>.8: [f.dots([(xx+pol(rb*1.5,a)[0],y+pol(rb*1.5,a)[1],4,2)],'leaf') for a in range(45,405,90)]
            else: f.lines([(arcp((xx,y),rb,rb,0,360,n=24),.9)],'leaf',lev=lambda v,t_:v*.6+.55,edge='1c3a1e',th=.4); f.dots([(xx-rb*.45,y+rb*.4,5,2 if rb>3.4 else 1)],'leaf')
        for i,x in enumerate((-12,9)): y=64-((k+i*3)%6)*11; f.poly([(x,y+6),(x+2.4,y),(x,y-2.6),(x-2.4,y)],.7,'leaf',edge='1c3a1e',th=.45)
        F.append(f)
    loop('Poisoned','7 7 7 7 7 7',F,'Sour bubbles and drips')
    # freezing
    ice=[(-22,0,30,6.5,12),(19,0,36,7,-10),(-12,0,18,5,4),(10,0,20,5,-3),(-24,26,22,4.6,24),(23,30,24,4.6,-26),(-20,56,20,4.0,34),(20,60,18,4.0,-36),(-9,84,13,3.6,20),(8,86,15,3.6,-16)]
    F=[]
    for k in range(5):
        f=body(); n=[3,5,7,9,10][k]
        for i,(x,y,h,w,tl) in enumerate(ice[:n]): crystal(f,x,y,h*(.55 if i>=n-2 and k<4 else 1),w*(.8 if i>=n-2 and k<4 else 1),tl)
        if k<4: [glint(f,(q.uniform(-22,22),q.uniform(10+k*16,30+k*18)),3.4,'frost',rot=90,edge='34549c') for _ in range(3)]
        F.append(f)
    add('Freezing over','3 3 3 4 4',F,'Crystals climb from the boots. Stop the figure on the third drawing')
    F=[]
    for k in range(3):
        f=body()
        for x,y,h,w,tl in ice: crystal(f,x,y,h,w,tl)
        for x0,y0 in((-14,50),(2,24),(-4,70)): f.lines([spk((x0,y0),(x0+16,y0+19),.8,peak=.5)],'frost',lev=lambda v,t:v*.3+.85,th=.34)
        glint(f,[(-20,58),(16,28),(4,92)][k],6,'frost',rot=90,edge='34549c'); F.append(f)
    loop('Frozen','14 14 14',F,'Held. The figure shows between the crystals')
    F=[]
    q=rng(8); V=[(q.uniform(0,360),q.uniform(.6,1.2),q.uniform(3,6.5),q.uniform(0,360)) for _ in range(18)]
    for k in range(5):
        f=Fx(170,150,85,14)
        if k==0:
            for x,y,h,w,tl in ice[::2]: crystal(f,x*1.15,y,h*.9,w,tl*1.4)
        for i,(a,v,s,ph) in enumerate(V):
            d=[14,32,48,58,66][k]*v; p=pol(1,a)*[d,d*.8]; y=max(3,46+p[1]-[0,2,9,22,38][k])
            if k==4 and i%2: continue
            crystal(f,p[0],y,s*2.2*[1,1,.9,.75,.6][k],s*.55,ph+k*40)
        F.append(f)
    add('Ice breaks','2 3 3 4 5',F,'Free again')
    # storm
    F=[]
    for k in range(4):
        f=body(); r=rng(30+k)
        for i in range(6):
            x=r.uniform(-18,18); y=r.uniform(6,84); zz(f,(x,y),(x+r.uniform(-14,14),y+r.uniform(-18,18)),k*11+i)
        glint(f,(r.uniform(-16,16),r.uniform(20,70)),5,'storm',rot=45,edge='17505c'); F.append(f)
    loop('Shocked','4 4 4 4',F,'Sparks crawl over the body. It cannot act')
    # stone
    def rockset(f,n):
        P=[(-15,2,7,1),(13,3,7.5,2),(-3,1,5,3),(-12,13,5.5,4),(11,16,6,5),(-9,27,5,6),(9,32,4.6,7),(-15,52,5.2,8),(14,56,5,9),(-6,42,3.6,10),(-11,70,4.6,11),(10,73,4.2,12),(0,88,4,13)]
        rocks(f,P[:n])
    F=[]
    for k,n in enumerate((3,5,8,11,13)):
        f=body(); rockset(f,n)
        if k<4: f.puffs(cloud(-18+k*9,[4,16,32,55][k],5,6,k),'dust',seed=k)
        F.append(f)
    add('Turning to stone','4 4 4 4 6',F,'Stone crust builds from the feet up. Hold the last one while it lasts')
    F=[]
    for k in range(5):
        f=Fx(160,136,80,14); n=N(); r=rng(90)
        for i in range(16):
            a=r.uniform(0,360); d=[6,18,30,38,44][k]; y=r.uniform(4,86); x=r.uniform(-12,12)+math.cos(math.radians(a))*d; y=max(3,y-[0,3,14,32,60][k])
            if k==4 and i%2: continue
            rocks(f,[(x,y,r.uniform(3,5.5)*[1,1,.9,.8,.7][k],i*3+k)])
        F.append(f)
    add('Stone falls away','2 3 3 4 6',F,'Cured')
    # blind, curse
    F=[]
    for k in range(4):
        f=Fx(44,44,22,22)
        f.puffs([(-6+[0,1,0,-1][k],0,6.6),(2,[1,0,-1,0][k],7.4),(9-[0,1,0,-1][k],-1,5.4),(-1,4,5),(4,-4,5)],'soot',seed=k%2)
        for s in(-1,1): f.lines([spk((s*11,-2),(s*(17+k%2*2),-4-s*k%3),1.6)],'soot',lev=lambda v,t:v*.5+.3,th=.36)
        F.append(f)
    loop('Blinded','8 8 8 8',F,'A blot over the eyes. Anchor on the eyes')
    F=[]
    for k in range(6):
        f=body()
        for j,(y0,rise,Rd,side) in enumerate(((2,40,22,1),(8,46,25,-1),(30,34,18,1),(44,36,21,-1),(16,30,27,1))):
            t=(k/6+j*.37)%1; base=y0+t*rise*.55; L=rise*math.sin(math.pi*min(1,t*.8+.15))
            u=np.linspace(0,1,30); x=side*(Rd+5*np.sin(u*7+j+t*5)-9*u**2); y=base+L*u
            x=x+np.where(u>.75,-side*np.sin((u-.75)*14)*6,0); y=y-np.where(u>.8,(u-.8)*30,0)
            f.lines([(np.stack([x,y],1),np.linspace(3.0,.5,30))],'soot',lev=lambda v,t_:v*.7+.15+.3*t_,edge='ink',th=.42)
            diamondx(f,side*(Rd+7),base+6+t*20,1.8+1.4*(j%2))
        for i,x in enumerate((-19,17)): f.dots([(x,(58,30)[i]+((k+i*3)%6)*2,3,2)],'red')
        F.append(f)
    loop('Cursed','7 7 7 7 7 7',F,'Black threads wind up the body')
    # quick and slow
    F=[]
    q=rng(4); L=[(q.uniform(8,82),q.uniform(14,30),q.uniform(0,1)) for _ in range(7)]
    for k in range(4):
        f=body()
        for y,l,o in L:
            t=(o+k/4)%1; x=-8-t*30; f.lines([spk((x,y),(x-l*(1-t*.5),y),1.5*(1-t*.6),peak=.1)],'sky',lev=lambda v,t_:v*.8+.45,edge='1d568e',th=.4)
        for i in range(2): x=-12-((k/4+i/2)%1)*26; chev_r(f,x,4,4,3.4,'sky','1d568e')
        F.append(f)
    loop('Hastened','4 4 4 4',F,'Strokes stream off the back. Draw behind the figure',layer='behind')
    F=[]
    for k in range(4):
        f=body()
        for i,x in enumerate((-24,-13,14,25)):
            y=44-((k*7+i*11)%28); f.poly([(x,y+10),(x+2.6,y+2),(x,y-1),(x-2.6,y+2)],.5,'steel',edge='1c1e2c',th=.45)
        for s_ in(-1,1):
            d=(0,1,2,1)[k]*s_
            for j,(x,y) in enumerate(((9,11),(13,8),(17,9),(21,7))): f.lines([(arcp((s_*x,y),2.6 if j%2 else 1.6,1.6 if j%2 else 2.6,0,360,n=14),.8)],'steel',lev=lambda v,t:v*.5+.45,edge='1c1e2c',th=.4)
            disc(f,s_*28+d,6,6.2,'steel',.34,'1c1e2c'); disc(f,s_*28+d-2,8.4,1.8,'steel',.8,None)
            f.lines([([(s_*28+d-9,0),(s_*28+d+9,0)],1.0)],'soot',lev=lambda v,t:v*.3+.2,th=.34)
        F.append(f)
    loop('Dragged down','9 9 9 9',F,'Slowed: iron weights drag at the ankles')
    # good states
    F=[]
    q=rng(6); G=[(q.uniform(0,6.3),q.uniform(0,1),q.uniform(3,4.6)) for _ in range(6)]
    for k in range(6):
        f=body()
        for i,(ph,o,r) in enumerate(G):
            t=(o+k/6)%1; a=ph+t*5; x=math.cos(a)*(24-8*t); y=4+t*80
            if i%2: leafshape(f,x,y,r,a*70,'heal','2c7050')
            else: mote(f,x,y,2.4*math.sin(t*math.pi)+.9,5*math.sin(t*math.pi))
        F.append(f)
    loop('Mending','8 8 8 8 8 8',F,'Health returns a little at a time')
    for n_,ramp,edge,note in(('Strength raised','red','5a1018','Attack aura: arrows rise round the legs'),('Spirit raised','glaze','141c5a','Spells hit harder')):
        F=[]
        for k in range(6):
            f=body()
            for i,x in enumerate((-24,-15,16,25,-20,21)):
                t=(i*.17+k/6)%1; y=4+t*(52 if i<4 else 74); s=math.sin(t*math.pi)
                if s>.25: chev(f,x,y,2.6+2.6*s,2.4+2.4*s,ramp,edge,.8+1.0*s,lv=.45); f.lines([spk((x,y-2),(x,y-6-8*s),1.0,peak=.05)],ramp,lev=lambda v,t_:v*.8+.4,edge=edge,th=.4)
            F.append(f)
        loop(n_,'6 6 6 6 6 6',F,note)
    back,front=[],[]
    for k in range(6):
        fb,ff=body(),body()
        for i in range(6):
            a=math.tau*(i/6+k/36); z=math.sin(a); x=28*math.cos(a); y=38-z*8
            plate_(fb if z>0.05 else ff,x,y,(4.4 if z<=0 else 3.4)*max(abs(z),.45),9 if z<=0 else 7,'glaze' ,'141c5a',.35 if z>0 else .6)
        back.append(fb); front.append(ff)
    loop('Guard raised, far side','6 6 6 6 6 6',back,'With the near side, plates circle the waist',layer='behind')
    loop('Guard raised, near side','6 6 6 6 6 6',front,'Defence up')
    F=[]
    for k in range(4):
        f=body()
        for i,(x,y) in enumerate(PANES):
            plate_(f,x,y,7.5,11,lv=.8 if i//2==k else .45)
        F.append(f)
    loop('Barrier','8 8 8 8',F,'Panes stand in front. A shine runs up them')
    F=[]
    for k in range(5):
        f=body()
        for i,(x,y) in enumerate(PANES):
            s=[1.14,1.08,1.0,.95,.95][k]
            if k<3 or (i+k)%2: plate_(f,x-[3,1,0,0,0][k],y,7.5*s,11*s,lv=.95 if k<2 else .55)
        if k<3: gleam(f,(33,54),[15,21,12][k],'glass',w=2.4)
        F.append(f)
    add('Barrier takes a blow','2 3 4 5 6',F,'The panes flex and shine')
    F=[]
    for k in range(4):
        f=body()
        for i,(a0,y) in enumerate(((0,66),(180,34))):
            a=math.radians(a0+k*22); x=27*math.cos(a); yy=y+5*math.sin(a)
            f.poly([(x-5,yy-10),(x-2,yy+11),(x+6,yy+7),(x+3,yy-12)],lambda X,Y,x=x,yy=yy:np.where((X-x)-(Y-yy)*.5<0,.85,.45),'silver',edge='ink',th=.45)
            glint(f,(x-2,yy+4),[4,6,3,2][(k+i*2)%4],rot=90)
        F.append(f)
    loop('Mirror ward','8 8 8 8',F,'Sends a spell back. Two shards circle')
    F=[]
    for k in range(7):
        f=body(); y=[2,18,38,58,78,94,96][k]
        if k<6:
            for j,ph in enumerate((0,math.pi)):
                a=np.linspace(0,1,40); yy=y-28*(1-a); x=24*np.sin(a*5.5+ph+k); m=yy>0
                if m.sum()>3: f.lines([(np.stack([x[m],yy[m]],1),(2.6*a**.7+.3)[m])],'water',lev=lambda v,t:v*.7+.35+.3*t,edge='1e4a7c',th=.4)
        for i in range([0,2,4,6,8,10,8][k]):
            a=36*i+k*13; p=pol(20+k*4.5,a); diamondx(f,p[0],max(4,46+p[1]*1.1),2.4)
        if k>=4: [glint(f,(x,yy),[0,0,0,0,5,6,3.5][k],rot=90) for x,yy in((-18,70),(20,46),(2,94))]
        F.append(f)
    add('Cleansed','3 3 3 4 4 5 6',F,'Water winds up the body and throws the bad state off')
    return R
def diamondx(f,x,y,r): f.poly([(x,y+r*1.3),(x+r*.7,y),(x,y-r*1.3),(x-r*.7,y)],lambda X,Y:np.where((Y-y)-(X-x)>0,.6,.25),'soot',edge='ink',th=.45)
def chev_r(f,x,y,w,h,ramp,edge): f.lines([(np.array([(x-w,y+h),(x,y),(x-w,y-h)])+[0,h+2],1.5)],ramp,lev=lambda v,t:v*.8+.5,edge=edge,th=.4)
if __name__=='__main__':
    import book; book.make('status-on-body','States on the body','# drawings. What a state looks like on the whole figure, to go with the small mark over its head.',rows(),'the floor under the figure')
