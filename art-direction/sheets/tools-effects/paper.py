"""Loose pages and small lights. Nothing here belongs to a story: pages carry plain handwriting. Anchor: named per sheet note."""
from ground import *
PEN=Mat('3a2c34 54424c 6e5a60')
PAGE=Mat('8a7a64 b8a888 dccfb0 f4ead0 fffaea',bias=.12)
def _writing(l,loc,n):
    x,y=loc[:,0],loc[:,1]+20; row=np.floor(y/3.4).astype(int)
    gap=((row*37)%5-2)*1.3; end=np.where(row%3==0,1.2,3.6)
    on=(np.abs(y%3.4-1.7)<.55)&(np.abs(x-gap)>.6)&(x>-3.8)&(x<end)&(np.abs(loc[:,1])<5.6)
    return (l,[(on,PEN)])
PAGE.pat=_writing
SHEET=[(-5.4,-7),(5.4,-7),(5.4,7),(-5.4,7)]
def pages(f,P,m=None):
    """P: (x,y,yaw,pitch,roll) for each page"""
    n=N()
    for p in P:
        x,y,a,b,c=p[:5]; s=p[5] if len(p)>5 else 1.; n.at((x,y,0),ry(a)@rx(b)@rz(c)).plate((0,0,0),I3,[(u*s,v*s) for u,v in SHEET],.35,.2,m or PAGE)
    f.solid(n)
def glint(f,c,r,ramp='lamp',rot=0,edge='2a645e',w=.24):
    f.star(c,[(rot+90*i,r*(1 if i%2==0 else .72),max(r*w,.8)) for i in range(4)],max(r*.30,1.1),ramp,lev=lambda v,t:v*1.6+.34,edge=edge)
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    F=[]
    for k in range(8):
        f=Fx(32,32); a=k*45; pages(f,[(0,0,a,22*math.sin(math.radians(a)),18*math.cos(math.radians(a)))]); F.append(f)
    add('Page turning over','4 4 4 4 4 4 4 4',F,'One loose page. Move it along any path while it plays',loop=True)
    F=[]
    for k in range(6):
        f=Fx(172,66,10,33)
        P=[]
        for j in range(5):
            p=j+k/6; x=p*27; y=15*math.sin(p*1.9)+[0,4,-3,2,-1][int(p)%5]*.6; a=p*113; P.append((x,y,a,30*math.sin(p*2.3),(p*71)%360))
        pages(f,P)
        for j,(y,l,x0) in enumerate(((17,26,20),(-15,22,62),(4,18,104))):
            x=x0+((k*7+j*11)%34); f.lines([spk((x,y+2*math.sin(x/15)),(x+l,y+2*math.sin((x+l)/15)),1.0,peak=.5)],'steam',lev=lambda v,t:v*.8+.3,th=.36)
        F.append(f)
    add('Gust of pages','3 3 3 3 3 3',F,'Flying right. Anchor at the start of the gust',loop=True)
    back,front=[],[]
    for k in range(8):
        fb,ff=Fx(104,64),Fx(104,64); Pb,Pf=[],[]
        for j in range(7):
            p=(j+k/8); a=math.tau*p/7; z=math.sin(a); x=36*math.cos(a); y=-13*z+7*math.sin(a*2+1)
            pg=(x,y,p*360/7*1.7,24*math.sin(p*2.1),30*math.cos(p*1.3),.82 if z>0 else 1.)
            (Pb if z>0 else Pf).append(pg)
        if Pb: pages(fb,Pb)
        if Pf: pages(ff,Pf)
        back.append(fb); front.append(ff)
    add('Pages circling, far side','5 5 5 5 5 5 5 5',back,'Draw behind the figure, with the near side at the same time. Anchor on the chest',layer='behind',loop=True)
    add('Pages circling, near side','5 5 5 5 5 5 5 5',front,'Draw over the figure',loop=True)
    F=[]
    q=rng(12); V=[(a+q.uniform(-14,14),q.uniform(.8,1.15),q.uniform(0,360)) for a in range(20,380,45)]
    for k in range(6):
        f=Fx(176,150,88,68); d=[5,17,30,40,47,52][k]
        pages(f,[(math.cos(math.radians(a))*d*v*1.25,math.sin(math.radians(a))*d*v*.9-[0,0,1,5,11,19][k],ph+k*58,28*math.sin(k+ph/40),ph+k*(31 if v>1 else -37),[.7,1,1,1,.92,.84][k]) for i,(a,v,ph) in enumerate(V) if not(k==5 and i%2)])
        if k<2: f.star((0,0),[(i*45,[20,30][k]*(1 if i%2==0 else .6),2.6) for i in range(8)],[6,5][k],'paper',lev=lambda v,t:v*1.4+.5,edge='ink')
        F.append(f)
    add('Pages burst','2 3 4 4 5 6',F,'A stack knocked apart, or a paper guard taking a blow')
    F=[]
    q=rng(31); V=[(q.uniform(-1,1),q.uniform(.2,1),q.uniform(0,360)) for _ in range(12)]
    for k in range(5):
        f=Fx(110,90,55,36); n=N()
        for i,(u,v,ph) in enumerate(V):
            t=(k+1)/5; x=u*46*t; y=v*48*t-44*t*t; s=2.2+1.2*(i%3)/2
            if k==4 and i%3==0: continue
            n.plate((x,y,0),ry(ph+k*70)@rx(ph/3+k*40)@rz(ph+k*50),[(-s,-s*.7),(s,-s*.4),(-s*.2,s)],.25,.15,PAGE)
        f.solid(n); F.append(f)
    add('Torn scraps','3 4 4 5 6',F,'Small bits when paper is cut or struck')
    F=[]
    for k in range(8):
        f=Fx(70,84,35,8)
        if k<6:
            y=[62,50,39,28,17,8][k]; x=[0,11,4,-11,-4,6][k]; roll=[10,-34,-6,34,8,-14][k]; pages(f,[(x,y,[0,30,10,-30,-8,12][k],[-10,-35,-55,-30,-60,-72][k],roll)])
        else: pages(f,[(6,3,14,-77,-8)])
        F.append(f)
    add('Page settles on the floor','6 6 6 6 6 6 10 30',F,'Falls rocking from side to side. Anchor on the floor',layer='front')
    F=[]
    for k in range(6):
        f=Fx(132,58,6,29); ph=math.tau*k/6; x=np.linspace(0,112,57); y=9*np.sin(x/15-ph)*np.clip(x/34,0,1); tw=np.cos(x/19-ph); w=1.2+5.2*np.abs(tw)*np.sin(np.clip(x/112,0,1)*math.pi)**.35
        top=np.stack([x,y+w],1); bot=np.stack([x,y-w],1); P=np.concatenate([top,bot[::-1]])
        f.poly(P,lambda X,Y:np.where(np.cos(X/19-ph)>0,.82,.42),'paper',edge='ink',th=.45)
        D=[]
        for i in range(3,54,1):
            if tw[i]>.45 and w[i]>3.5:
                if i%5: D+= [(x[i],y[i]+1.6,1),(x[i]+1,y[i]+1.6,1)]
                if (i+2)%6>1: D+= [(x[i],y[i]-1.6,1),(x[i]+1,y[i]-1.6,1)]
        f.dots(D,'ink'); F.append(f)
    add('Ribbon of writing','4 4 4 4 4 4',F,'Unwinds from a book or a hand. Anchor at its start',loop=True)
    # ---- lights
    F=[]
    for k in range(6):
        f=Fx(46,46); r=[9,11,12.5,11,9,8][k]; glint(f,(0,0),r,rot=90 if k in(2,3) else 90)
        for i in range(3): a=120*i+k*20; glint(f,pol(15.5,a)*[1,.8],[2.6,3.4,2.2][(i+k)%3],rot=45)
        F.append(f)
    add('Floating light','6 6 6 6 6 6',F,'A small light that hangs in the air. Staff tip, lantern, a marker',loop=True)
    F=[]
    for k in range(6):
        f=Fx(96,110,48,8); q=rng(5)
        for i in range(7):
            x=q.uniform(-36,36); o=q.uniform(0,1); t=(o+k/6)%1; y=4+t*88; r=2.2+5.0*math.sin(t*math.pi)
            f.spike((x+3*math.sin(t*9+i),y-r*.6),(x+3*math.sin(t*9+i-1.0),y-r*2.4),r*.22,'lamp',lev=lambda v,t:v*.9+.3,edge='2a645e') if t>.1 else None
            glint(f,(x+3*math.sin(t*9+i),y),r,rot=90)
        F.append(f)
    add('Lights rising','6 6 6 6 6 6',F,'Slow motes off the floor. Anchor on the floor',loop=True)
    F=[]
    q=rng(8); V=[(a+q.uniform(-12,12),q.uniform(.85,1.1)) for a in range(0,360,40)]
    for k in range(7):
        f=Fx(130,130)
        if k<5:
            d=[46,36,25,15,7][k]
            for a,v in V:
                p=pol(d*v,a); t=pol(d*v+[5,9,11,9,5][k],a+6); f.spike(p,t,[1.3,1.7,1.9,1.7,1.4][k],'lamp',lev=lambda v,t:v*1.2+.35,edge='2a645e'); 
        glint(f,(0,0),[3,5,7,10,14,19,13][k],rot=90 if k<6 else 45,w=.2)
        if k==6:
            for a,v in V[::2]: glint(f,pol(21*v,a),2.6,rot=45)
        F.append(f)
    add('Light gathers','5 4 4 3 3 4 6',F,'Before a light move. Anchor at the hand or staff tip')
    F=[]
    for k in range(6):
        f=Fx(180,150)
        if k<4:
            r=[40,66,58,40][k]
            f.star((0,0),[(i*45+(22 if k>1 else 0),r*(1 if i%2==0 else .56),[5.4,5,3.2,1.8][k]*(1 if i%2==0 else .8)) for i in range(8)],[13,16,8,3.5][k],'lamp',lev=lambda v,t:v*1.3+.4,edge='2a645e')
        if k>=2:
            q=rng(19)
            for i in range(10): a=36*i+q.uniform(-9,9); d=[0,0,44,54,62,66][k]*q.uniform(.75,1.1); glint(f,pol(d,a)*[1.2,1],[0,0,5.5,4.6,3.4,2.2][k],rot=45 if i%2 else 90)
        F.append(f)
    add('Light bursts','2 3 3 4 4 5',F,'Release. Never fills the screen white')
    return R
if __name__=='__main__':
    import book; book.make('pages-and-light','Pages and light','# drawings. Loose pages, torn scraps, a ribbon of writing and small lights. None of them belongs to one story or one hero.',rows(),'named in each row’s note')
