"""Weather, finds and the small marks of a walk about town. None of it belongs to a story."""
from heal import *
WOOD=Mat(R_['wood'],bias=.1); LEATHER=Mat('2e1612 4c241a 70382a 94523c b87458',bias=.08)
TW,TH=128,96
def tile(): return Fx(TW,TH,TW//2,TH//2)
def wrap(x,y): return ((x+TW/2)%TW-TW/2,(y+TH/2)%TH-TH/2)
def each_wrap(x,y):
    for dx in(-TW,0,TW):
        for dy in(-TH,0,TH): yield x+dx,y+dy
def coin(f,x,y,r,turn):
    w=max(abs(math.cos(turn))*r,1.0); a=np.linspace(0,math.tau,28,endpoint=False)
    f.poly(np.stack([x+w*np.cos(a),y+r*np.sin(a)],1),lambda X,Y:np.clip(.62+((Y-y)-(X-x))/(r*3.4),.15,.99),'gold',edge='ink',th=.45)
    if w>r*.55: f.poly(np.stack([x+w*.45*np.cos(a),y+r*.45*np.sin(a)],1),.3,'gold',th=.5); f.dots([(x-w*.6,y+r*.5,4)],'gold')
def gstar(f,x,y,r,rot=0): f.star((x,y),[(rot+90*i,r*(1 if i%2 else .72),max(r*.22,.8)) for i in range(4)],max(r*.3,1.1),'gold',lev=lambda v,t:v*1.5+.45,edge='8a5010')
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    def loop(n,t,F,note='',**k): add(n,t,F,note,loop=True,**k)
    q=rng(1); D=[(q.uniform(0,TW),q.uniform(0,TH),q.uniform(7,12)) for _ in range(38)]
    F=[]
    for k in range(4):
        f=tile(); L=[]
        for x,y,l in D:
            xx,yy=wrap(x-k*TH/4*.25,y-k*TH/4)
            for a,b in each_wrap(xx,yy):
                if -TW/2-12<a<TW/2+12 and -TH/2-12<b<TH/2+12: L.append(spk((a,b),(a+l*.25,b+l),.85,peak=.2))
        f.lines(L,'frost',lev=lambda v,t:v*.8+.4,th=.36); F.append(f)
    loop('Rain, a tile to repeat','3 3 3 3',F,'A tile 128 by 96, centred on the anchor. Lay them edge to edge over the picture')
    q=rng(5); S=[(q.uniform(-60,60),q.uniform(-1,1),q.uniform(0,1)) for _ in range(9)]
    F=[]
    for k in range(4):
        f=Fx(150,30,75,8)
        for i,(x,z,o) in enumerate(S):
            t=(o+k/4)%1; y=z*5
            if t<.5: f.lines([spk((x,y),(x-3-4*t,y+2+9*t),.9),spk((x,y),(x+3+4*t,y+2+9*t),.9),spk((x,y),(x,y+4+8*t),.8)],'frost',lev=lambda v,t_:v*.7+.45,th=.36)
            else: f.lines([(arcp((x,y),3+9*(t-.5),1+2.4*(t-.5),20,340,n=14),.7)],'frost',lev=lambda v,t_:v*.6+.45,th=.34)
        F.append(f)
    loop('Rain hits the floor','3 3 3 3',F,'Scatter along the floor while it rains',layer='ground')
    q=rng(9); Sn=[(q.uniform(0,TW),q.uniform(0,TH),int(q.integers(1,4)),q.uniform(0,6.3)) for _ in range(46)]
    F=[]
    for k in range(6):
        f=tile()
        for x,y,s,ph in Sn:
            xx,yy=wrap(x+3*math.sin(math.tau*k/6+ph),y-k*TH/6)
            if s==3: f.dots([(xx-1,yy,4),(xx+1,yy,4),(xx,yy+1,4),(xx,yy-1,4),(xx,yy,4)],'snow')
            else: f.dots([(xx,yy,4 if s==2 else 3,s)],'snow')
        F.append(f)
    loop('Snow, a tile to repeat','7 7 7 7 7 7',F,'A tile 128 by 96. Lay them edge to edge')
    q=rng(12); Lf=[(q.uniform(0,TW),q.uniform(0,TH),q.uniform(3.4,5.2),q.uniform(0,360),int(q.integers(0,3))) for _ in range(8)]
    F=[]
    for k in range(8):
        f=tile()
        for x,y,r,ph,c in Lf:
            xx,yy=wrap(x+9*math.sin(math.tau*k/8+ph/57),y-k*TH/8)
            for a,b in each_wrap(xx,yy):
                if -TW/2-8<a<TW/2+8 and -TH/2-8<b<TH/2+8: leafshape(f,a,b,r,ph+k*45*(1 if c else -1),['leaf','petal','rust'][c],['1c3a1e','a05c08','6a2016'][c])
        F.append(f)
    loop('Leaves, a tile to repeat','7 7 7 7 7 7 7 7',F,'Green, yellow and russet. A tile 128 by 96')
    q=rng(15); Fl=[(q.uniform(-55,55),q.uniform(-30,30),q.uniform(3,9),q.uniform(0,6.3),int(q.integers(0,6))) for _ in range(9)]
    F=[]
    for k in range(6):
        f=Fx(150,90)
        for x,y,a,ph,off in Fl:
            xx=x+a*math.cos(math.tau*k/6+ph); yy=y+a*.6*math.sin(math.tau*k/3+ph); b=(k+off)%6
            if b<2: glint(f,(xx,yy),[3.6,2.8][b],rot=90)
            elif b<5: f.dots([(xx,yy,[2,1,1][b-2],2)],'lamp',edge='2a645e')
        F.append(f)
    loop('Fireflies','8 8 8 8 8 8',F,'Night. Anchor in the middle of the swarm')
    F=[]
    for k in range(6):
        f=Fx(100,110,30,6); n=13
        for i in range(n-1,-1,-1):
            t=(i+k/6)/n; y=5+t*84; x=30*t**1.7+2.5*math.sin(t*11); r=3.0+9.5*t**.8
            if t>.66: r*=1-(t-.66)*1.5
            if r>1.2: f.puffs(cloud(x,y,r,5,40+(i%3)),'steam',seed=i%3,holes=[(x-r*.6,y+r*.3,r*1.1*(t-.55))] if t>.6 else (),edge=None,bias=-.12)
        F.append(f)
    loop('Chimney smoke','9 9 9 9 9 9',F,'Anchor on the top of the chimney',layer='behind')
    F=[]
    for k in range(6):
        f=Fx(70,76,35,12)
        f.poly([(-15,1),(15,1),(10,-4),(-10,-4)],.25,'soot',th=.4)
        n=N()
        for a,b in(((-15,0,-4),(12,5,3)),((15,0,-4),(-12,5,3)),((-13,1,5),(13,3,-6))): n.cone(a,b,3.2,2.7,WOOD)
        f.solid(n,pitch=10)
        sw=[2,-1,1,-2,2,-2][k]; h=[24,28,22,27,25,23][k]
        flame(f,-6,3,4.4,h*.6,-sw); flame(f,7,3,4.2,h*.66,sw); flame(f,0,2,6.4,h,sw*1.2)
        rocks(f,[(x,y,3.6,i+7) for i,(x,y) in enumerate(((-17,-3),(-10,-6),(-1,-7),(9,-6),(17,-3)))])
        for i in range(6):
            t=(i/6+k/6)%1; x=8*math.sin(i*2.3+t*5); y=20+t*40
            f.dots([(x,y,4 if t<.4 else 3 if t<.7 else 2,2 if t<.5 else 1)],'fire')
        F.append(f)
    loop('Campfire','6 6 6 6 6 6',F,'Logs, stones, flame and rising embers. Anchor on the floor')
    F=[]
    for k in range(6):
        f=Fx(120,36)
        for j in range(3):
            t=(k/6+j/3)%1; r=5+44*t; cuts=1 if t<.45 else 4 if t<.75 else 7; span=360/cuts
            for c in range(cuts):
                P=arcp((0,0),r,r*.22,c*span+j*30,c*span+j*30+span*(1 if cuts==1 else .62),n=max(10,int(r)))
                f.lines([(P,1.5*(1-t*.55))],'water',lev=lambda v,t_:v*.6+.6-.15*t,th=.36,edge='1e4a7c' if t<.45 else None)
        F.append(f)
    loop('Ripples on water','7 7 7 7 7 7',F,'Where a drop, a line or a step touches water',layer='ground')
    F=[]
    for k in range(7):
        f=Fx(90,90,45,38)
        if k<2: gstar(f,0,0,[9,20][k]); 
        if k==1: [f.spike(pol(12,a),pol(27,a),1.8,'gold',lev=lambda v,t:v*1.3+.4,edge='8a5010') for a in range(45,360,90)]
        if k>=2:
            r=[0,0,15,13,11,9,5][k]; gstar(f,0,[0,0,2,6,9,11,12][k],r)
            if k<5:
                for i in range(8): a=45*i+k*11; f.spike(pol(r+5+k*2,a),pol(r+12+k*2,a),1.4,'gold',lev=lambda v,t:v*1.3+.4,edge='8a5010')
            for i,(x,y) in enumerate(((-18,8),(17,-6),(-9,-16),(14,19))):
                if (i+k)%2==0: gstar(f,x,y+k*2,3.8)
        F.append(f)
    add('Something found','3 3 5 5 6 6 8',F,'Over a chest, a sparkle on the floor or a gift. Anchor on the thing')
    q=rng(22); Co=[(q.uniform(-1,1),q.uniform(.65,1.1),q.uniform(0,6.3)) for _ in range(7)]
    F=[]
    for k in range(7):
        f=Fx(130,110,65,8)
        for u,v,ph in Co:
            t=(k+1)/7*1.5; x=u*44*min(t,1.25); y=v*150*t-135*t*t
            if y<=4: tt=t-v*150/135; y=4+max(0,34*v*tt-135*tt*tt)
            coin(f,x,y,4.6,ph+k*1.4 if k<5 else 1.2*(k==5))
        F.append(f)
    add('Coins spill','3 3 3 4 4 5 12',F,'Money from a chest, a pot or a beaten foe. Anchor on the floor')
    q=rng(24); St=[(q.uniform(0,360),q.uniform(.8,1.15)) for _ in range(12)]; back,F=[],[]
    for k in range(8):
        f=Fx(120,160,60,16); fb=Fx(120,160,60,16)
        if k<5:
            for j in range(2):
                y=[4,22,46,72,94][k]-j*18
                if y<2: continue
                for c in range(6):
                    a=(c*60+k*17+j*30)%360; a0,a1=a+4,a+[46,46,44,38,30][k]
                    for x0,x1,far in((a0,min(a1,180),True),(max(a0,180),min(a1,360),False),(360,a1,True)) if a0<180 else ((a0,min(a1,360),False),(360,a1,True)):
                        if x1-x0<5: continue
                        (fb if far else f).lines([(arcp((0,y),30-j*5,7,x0,x1,n=10),[2.6,2.6,2.4,2.0,1.5][k]*(1-.3*j)*(.75 if far else 1))],'gold',lev=lambda v,t,far=far:v*.8+(.25 if far else .55),edge='8a5010',th=.4)
            for i in range(5):
                a=(72*i+k*31)%360; z=math.sin(math.radians(a)); gstar(fb if z>0 else f,27*math.cos(math.radians(a)),max(6,[4,22,46,72,94][k]-10+9*z),3.0 if z>0 else 3.8)
        else:
            d=[0,0,0,0,0,16,32,42][k]; gstar(f,0,96,[0,0,0,0,0,22,15,8][k])
            for a,v in St:
                p=pol(d*v,a); gstar(f,p[0]*1.25,96+p[1]-(k-5)**2*2.5,[0,0,0,0,0,5.0,4.4,3.0][k],45)
        F.append(f); back.append(fb)
    add('Level up, far side','4 4 4 4 4 4 5 8',back,'Draw behind the figure, at the same time as the near side',layer='behind')
    add('Level up, near side','4 4 4 4 4 4 5 8',F,'Rings climb the body and break into stars over the head. Anchor on the floor')
    F=[]
    for k in range(6):
        f=Fx(80,70,40,30); bob=[0,1,2,2,1,0][k]; n=N()
        for s in(-1,1):
            m=n.at((s*7.6,bob,0),ry(s*24)@rx(-52)); m.plate((0,0,-1.2),I3,[(-8.6,-7.8),(8.6,-7.8),(8.6,7.8),(-8.6,7.8)],.7,.4,LEATHER); m.plate((0,0,.4),I3,[(-7.4,-6.8),(7.4,-6.8),(7.4,6.8),(-7.4,6.8)],.9,.5,PAGE)
        if k in(1,2,3,4):
            a=[0,35,72,108,145,0][k]; dx=math.cos(math.radians(a)); n.at((6.6*dx,bob+3+7*math.sin(math.radians(a)),3),ry(-a+90 if False else 0)@rz((1-dx)*0)@rx(-52)@ry(a)).plate((0,0,0),I3,[(-6.4,-6.6),(6.4,-6.6),(6.4,6.6),(-6.4,6.6)],.3,.2,PAGE)
        f.solid(n)
        for i in range(4):
            a=math.tau*(i/4+k/24); glint(f,(27*math.cos(a),bob+4+13*math.sin(a)),[4.2,3.0,2.2,3.0][(i+k)%4],rot=90)
        F.append(f)
    loop('Saving spot','9 9 9 9 9 9',F,'A floating open book with turning pages. Anchor in the middle of it')
    F=[]
    for k in range(5):
        f=Fx(66,22,33,9)
        for j,(x,y) in enumerate(((-13,-2),(9,2))):
            if k==4 and j==0: continue
            keep=[1,1,.8,.55,.3][k]; q=rng(j*9)
            pts=[(x+a,y+b,int(q.integers(0,2))) for a in range(-8,11) for b in range(-3,4) if (((a+2)/5.8)**2+(b/2.9)**2<1 or ((a-6.8)/3.2)**2+(b/2.2)**2<1) and q.uniform()<keep]
            f.dots(pts,'mud')
        F.append(f)
    add('Footprints','30 30 20 20 20',F,'Left in sand, snow or mud. They wear away, drawing by drawing',layer='ground')
    # ---- marks over a head
    def mark(): return Fx(44,44,22,22)
    def pop(n,F,note,t='3 3 4 30'): add(n,t,F,note)
    def bang(f,x,y,s,ramp='red',edge='5a1018'):
        f.poly([(x-3.4*s,y+11*s),(x+3.4*s,y+11*s),(x+1.5*s,y-3*s),(x-1.5*s,y-3*s)],lambda X,Y:np.where(X<x,.75,.5),ramp,edge=edge,th=.45); disc(f,x,y-8*s,2.7*s,ramp,.6,edge)
    F=[]
    for k in range(4):
        f=mark(); bang(f,0,[-2,3,0,0][k],[.7,1.15,1.0,1.0][k])
        if k in(1,2): f.lines([spk((s*7,6+i*0),(s*(14+k),10),1.5) for s in(-1,1)]+[spk((s*7,-1),(s*(15+k),-2),1.3) for s in(-1,1)],'gold',lev=lambda v,t:v+.5,edge='8a5010')
        F.append(f)
    pop('Surprise',F,'Someone sees something. Also a foe spotting the party')
    F=[]
    for k in range(4):
        f=mark(); s=[.7,1.15,1.0,1.0][k]; y=[-2,2,0,0][k]
        a=np.radians(np.linspace(170,-80,26)); P=np.stack([5.4*s*np.cos(a),y+6*s+5*s*np.sin(a)],1); P=np.concatenate([P,[(0,y-2*s)]])
        f.lines([(P,2.0*s)],'glaze',lev=lambda v,t:v*.9+.45,edge='141c5a',th=.4); disc(f,0,y-8*s,2.6*s,'glaze',.6,'141c5a'); F.append(f)
    pop('Question',F,'Puzzled')
    F=[]
    for k in range(4):
        f=mark(); s=[.7,1.2,1.0,1.1][k]
        for sx,sy_ in((-1,1),(1,1),(-1,-1),(1,-1)): f.lines([(bez((sx*2.6*s,sy_*11*s),(sx*2.2*s,sy_*2.2*s),(sx*11*s,sy_*2.6*s),n=16),1.9*s)],'red',lev=lambda v,t:v*.8+.45,edge='5a1018',th=.4)
        F.append(f)
    add('Cross','3 3 5 5',F,'Annoyed or angry. Play twice')
    F=[]
    for k in range(4):
        f=mark(); y=[7,4,0,-3][k]; s=[.75,1,1.05,1.05][k]
        f.poly([(0,y+10*s),(5*s,y),(4.6*s,y-4*s),(0,y-7*s),(-4.6*s,y-4*s),(-5*s,y)],lambda X,Y:np.clip(.9-((X+1.8)**2+(Y-y+2)**2)**.5/10,0,.99),'water',edge='ink',th=.45); f.dots([(-2.4,y-1,4,2)],'water'); F.append(f)
    pop('Sweat drop',F,'Awkward. Slides down beside the head','5 5 6 20')
    F=[]
    for k in range(4):
        f=mark(); a=np.radians(np.linspace(-58,238,40)); f.poly(np.concatenate([np.stack([15*np.cos(a),2+9*np.sin(a)],1),[(-11,-11)]]),lambda X,Y:np.where(Y>0,.82,.62),'paper',edge='ink',th=.45)
        for i in range(min(k,3)): f.dots([(-9+i*7,3,0,3)],'ink')
        F.append(f)
    add('At a loss','8 10 10 24',F,'Dots arrive one at a time')
    F=[]
    for k in range(4):
        f=mark(); l=[5,10,11,9][k]; r=[5,6,8,10][k]
        for a,m in((140,1),(105,1.2),(75,1.2),(40,1)): f.spike(pol(r+l*m,a)+[0,-6],pol(r,a)+[0,-6],2.3 if k<3 else 1.6,'gold',lev=lambda v,t:v*1.2+.45,edge='8a5010')
        F.append(f)
    add('Glad','3 3 5 8',F,'A bright idea or good news')
    return R
if __name__=='__main__':
    import book; book.make('field','Weather, finds and field marks','# drawings. Rain, snow, leaves and fire, treasure and level up, a saving spot, and marks over a head for talk.',rows(),'the floor or the middle of the thing, as each row’s note says')
