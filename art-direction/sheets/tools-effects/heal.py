"""Healing, getting up, items, and the small marks that sit over a head to show a state."""
from held import *
def leafshape(f,x,y,r,tilt,ramp='leaf',edge='1c3a1e'):
    t=math.radians(tilt); R=lambda a,b:(x+a*math.cos(t)-b*math.sin(t),y+a*math.sin(t)+b*math.cos(t))
    u=np.linspace(0,1,12); P=[R(-r+2*r*q,.52*r*math.sin(q*math.pi)**.9) for q in u]+[R(r-2*r*q,-.52*r*math.sin(q*math.pi)**.9) for q in u[1:-1]]
    f.poly(P,lambda X,Y:np.where((X-x)*-math.sin(t)+(Y-y)*math.cos(t)>0,.78,.45),ramp,edge=edge,th=.45); f.lines([([R(-r*.8,0),R(r*.75,0)],.42)],ramp,lev=lambda v,t_:v*0+.95,th=.3)
def mote(f,x,y,r,tail,ramp='heal',edge='2c7050',dx=0):
    if tail>1: f.spike((x,y-r*.4),(x+dx,y-r-tail*.6),r*.5,ramp,lev=lambda v,t:v*.35+.22+.2*(1-t),edge=edge)
    f.star((x,y),[(90*i,r*(1.55 if i%2 else 1.2),r*.52) for i in range(4)],r*.92,ramp,lev=lambda v,t:v*1.05+.2,edge=edge)
def chev(f,x,y,w,h,ramp,edge,th=1.6,down=False,lv=.6):
    s=-1 if down else 1; f.lines([(np.array([(x-w,y),(x,y+s*h),(x+w,y)]),th)],ramp,lev=lambda v,t:v*.8+lv,edge=edge,th=.4)
def flame(f,x,y,w,h,sway,edge='6a1612'):
    u=np.linspace(0,1,16)
    def shape(W_,H_,sw,yy):
        L=[(x-W_*math.sin(math.pi*min(q*1.0+.0,1))*(1-q)**.45*1.35+sw*q**2,yy+H_*q) for q in u]; Rr=[(x+W_*math.sin(math.pi*q)*(1-q)**.45*1.35+sw*q**2,yy+H_*q) for q in u[::-1]]
        return [(x,yy-W_*.55)]+L+Rr
    f.poly(shape(w,h,sway,y),lambda X,Y:np.clip(.45-.35*(Y-y)/h,0,.99),'fire',edge=edge,th=.45)
    f.poly(shape(w*.55,h*.62,sway*.6,y),lambda X,Y:np.clip(.86-.2*(Y-y)/h,0,.99),'fire',th=.45)
def star5(f,x,y,r,rot=0,ramp='gold',edge='8a5010'):
    P=[(x+math.cos(math.radians(rot+90+36*i))*(r if i%2==0 else r*.45),y+math.sin(math.radians(rot+90+36*i))*(r if i%2==0 else r*.45)) for i in range(10)]
    f.poly(P,lambda X,Y:np.clip(.62+((Y-y)-(X-x))/(r*3),.2,.99),ramp,edge=edge,th=.4)
def diamond_(f,x,y,r): f.poly([(x,y+r*1.2),(x+r*.75,y),(x,y-r*1.2),(x-r*.75,y)],lambda X,Y:np.where((Y-y)-(X-x)>0,.85,.45),'gold',edge='ink',th=.45)
def disc(f,x,y,r,ramp,lv,edge='ink',sq=1.):
    a=np.linspace(0,math.tau,32,endpoint=False); f.poly(np.stack([x+r*np.cos(a),y+r*sq*np.sin(a)],1),lv,ramp,edge=edge,th=.45)
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    def body(): return Fx(90,140,45,14)
    q=rng(4); V=[(q.uniform(0,math.tau),q.uniform(0,.55),q.uniform(2.0,3.4)) for _ in range(13)]
    F=[]
    for k in range(7):
        f=body()
        for i,(ph,delay,r) in enumerate(V):
            t=(k/6)*1.45-delay
            if not 0<=t<=1: continue
            a=ph+t*4.2; x=math.cos(a)*(27-9*t); y=4+t*92+math.sin(a)*4; mote(f,x,y,r*(.7+.6*math.sin(t*math.pi)),3+16*math.sin(t*math.pi),dx=-math.sin(a)*4)
            if i%4==1: leafshape(f,-x*1.05,max(y-6,5),4.2,ph*57+t*300,'heal','2c7050')
        if k in(5,6): star4_(f,0,[0,0,0,0,0,94,100][k],[0,0,0,0,0,9,6][k])
        if k<2: f.lines([(arcp((0,3),[20,30][k],[5,8][k],200,340),1.5),(arcp((0,3),[20,30][k],[5,8][k],20,160),1.5)],'heal',lev=lambda v,t:v*.9+.45,edge='2c7050')
        F.append(f)
    add('Healing on one','4 4 4 4 4 5 6',F,'Green motes wind up round the body. Anchor on the floor')
    F=[]
    for k in range(7):
        f=Fx(250,76,125,30); r=[30,58,84,100,112,114,116][k]; w=[2.6,2.4,2.0,1.6,1.2,.9,.7][k]
        for i in range(18):
            a=20*i+k*9; P=arcp((0,0),r,r*.2,a+3,a+[16,15,13,11,9,6,4][k],n=6); f.lines([(P,w)],'heal',lev=lambda v,t:v*.6+.3,edge='2c7050',th=.4)
        if 1<=k<=4:
            for i in range(9): a=40*i+17; p=pol(r*.86,a)*[1,.2]; mote(f,p[0],p[1]+[0,4,9,15,20][k],2.0,2+k)
        F.append(f)
    add('Healing on all, ring on the floor','3 4 4 4 4 5 5',F,'Spreads under the party. Then play the one-body row on each of them',layer='ground')
    F=[]
    q=rng(9); Lv=[(q.uniform(20,160),q.uniform(.6,1.15),q.uniform(0,360)) for _ in range(12)]
    for k in range(8):
        f=Fx(160,134,80,14)
        if k<3:
            d=[.88,.62,.34][k]
            for i in range(10):
                a=36*i+[0,8,16][k]; p=pol(1,a)*[52*d+10,26*d+5]; c=np.array([0,10]); mote(f,*(c+[p[0],abs(p[1])]),[2.6,3.0,3.4][k],0); f.spike(c+[p[0]*1.05,abs(p[1])*1.1],c+[p[0]*1.35,abs(p[1])*1.5],1.2,'heal',lev=lambda v,t:v*.8+.4,edge='2c7050')
        elif k==3:
            f.star((0,12),[(a,l,3.4) for a,l in((0,36),(180,36),(90,26),(40,22),(140,22))],12,'heal',lev=lambda v,t:v*.95+.28,edge='2c7050')
        else:
            t=k-3
            for i,(a,v,ph) in enumerate(Lv):
                d=[0,22,38,50,58][t]*v; p=pol(d,a)*[1.1,1.3]; y=12+p[1]-[0,0,2,8,16][t]
                if t==4 and i%2: continue
                leafshape(f,p[0],max(y,4),[0,5.4,5.0,4.4,3.6][t],ph+t*55*(1 if i%2 else -1),'leaf' if i%3 else 'heal','1c3a1e' if i%3 else '2c7050')
            if t<=2:
                for i in range(6): mote(f,-25+10*i,14+t*20+(i%3)*7,2.0,8)
        F.append(f)
    add('Getting up again','4 4 3 4 4 5 5 8',F,'Play on the fallen one, then stand them up on the fourth drawing. Anchor on the floor')
    F=[]
    for k in range(6):
        f=Fx(74,76,37,35); y=[-10,-2,3,3,3,4][k]; tilt=[0,-6,0,38,70,70][k]
        if k<5:
            t=math.radians(tilt); Rt=lambda a,b:(a*math.cos(t)-b*math.sin(t),y+a*math.sin(t)+b*math.cos(t))
            a=np.radians(np.linspace(115,425,30)); body_=[Rt(8*math.cos(z),8*math.sin(z)) for z in a]
            f.poly(body_+[Rt(3.0,12.5),Rt(-3.0,12.5)],lambda X,Y:np.clip(.75-((X+2)**2+(Y-y-2)**2)**.5/20,0,.99),'glass',edge='ink',th=.45)
            f.poly([Rt(*p) for p in((-6.5,-1),(6.5,-1),(5.4,-5),(2.5,-6.8),(-2.5,-6.8),(-5.4,-5))],.6,'heal',th=.45)
            if k<2: f.poly([Rt(*p) for p in((-3.6,12.5),(3.6,12.5),(3.2,16.5),(-3.2,16.5))],.6,'wood',edge='ink')
            f.dots([(*Rt(-4.5,3),4,2),(*Rt(-5,0),4)],'glass')
        if k==2: f.poly([(5,22),(12,25),(13,31),(7,28)],.7,'wood',edge='ink')
        if k==3: f.poly([(15,28),(21,26),(19,33),(14,33)],.55,'wood',edge='ink')
        if k>=3:
            for i,(x,yy,r) in enumerate([[(-13,8,4),(-18,18,2.4),(-6,20,2)],[(-16,4,4.5),(-23,15,3),(-9,23,2.6),(2,26,2)],[(-20,-4,3),(-27,10,2.4),(-12,27,2),(6,30,3),(18,18,2.2),(14,-8,2)]][k-3]): mote(f,x,yy,r,0)
        F.append(f)
    add('Item used','4 5 5 4 4 8',F,'A flask pops over the head of whoever uses it. Anchor at that spot')
    # ---- marks over a head
    def mark(): return Fx(44,44,22,22)
    def loop(n,F,note,t='7 7 7 7'): add(n,t,F,note,loop=True)
    F=[]
    for k in range(4):
        f=mark(); flame(f,-7,-6,3.6,[11,13,10,12][k],[2,-1,1,-2][k]); flame(f,7,-6,3.4,[12,10,13,10][k],[-2,1,-1,2][k]); flame(f,0,-7,5.2,[17,19,20,18][k],[-2,2,-1,1][k]); f.dots([([-9,8,3,-4][k],[10,13,15,11][k],3)],'fire'); F.append(f)
    loop('Burning',F,'Over the head of anyone on fire','5 5 5 5')
    F=[]
    for k in range(4):
        f=mark(); y=[2,0,-2,-1][k]
        a=np.radians(np.linspace(-20,200,24)); f.lines([(np.stack([4.6*np.cos(a),y+5+4.6*np.sin(a)],1),1.6)],'steel',lev=lambda v,t:v*.5+.35,edge='ink',th=.4)
        f.poly([(-7,y+4),(7,y+4),(11,y-10),(-11,y-10)],lambda X,Y:np.clip(.55-(X/28)+(Y-y)/60,.05,.99),'steel',edge='ink',th=.45)
        f.poly([(-6,y+1.5),(6,y+1.5),(6.5,y),(-6.5,y)],.85,'steel',th=.4)
        for x in(-15,15): f.lines([spk((x,y+6-k*2),(x,y-4-k*2),1.1,peak=.8)],'steel',lev=lambda v,t:v*.8+.45,edge='1c1e2c',th=.4)
        F.append(f)
    loop('Slowed',F,'Weighed down','9 9 9 9')
    F=[]
    for k in range(4):
        f=mark(); dx=[-1,1,-1,1][k]
        f.poly([(dx,9),(dx+4.6,0),(dx+4.2,-4),(dx,-6.6),(dx-4.2,-4),(dx-4.6,0)],lambda X,Y:np.clip(.9-((X-dx+1.6)**2+(Y+2)**2)**.5/9,0,.99),'water',edge='ink',th=.45)
        f.dots([(dx-2,-1,4,2)],'water')
        for s in(-1,1):
            x0=s*(11+(2 if (k%2==0)==(s<0) else 0)); f.lines([(np.array([(x0,9),(x0+3*s,5),(x0,1),(x0+3*s,-3),(x0,-7)]),1.15)],'paper',lev=lambda v,t:v*.6+.6,edge='ink')
        F.append(f)
    loop('Shaken',F,'Trembling and sweating','4 4 4 4')
    F=[]
    for k in range(4):
        f=mark(); x=[-9,-3,3,9][k]
        for j,(o,h) in enumerate(((0,11),(-6,8),(-11,5))):
            xx=x+o if x+o>-14 else x+o+24
            f.lines([spk((xx,-h),(xx,h),[2.4,1.8,1.2][j],peak=.5)],'amber',lev=lambda v,t:v*1.2+.35,edge='8c3a08')
        diamond(f,-x,[10,-8,11,-9][k],2.6,15); F.append(f)
    loop('Skipping',F,'Time stutters on this one','8 4 4 8')
    F=[]
    for k in range(4):
        f=mark(); y=[0,1,1,0][k]
        a=np.radians(np.linspace(-58,238,40)); f.poly(np.concatenate([np.stack([13*np.cos(a),y+2+9*np.sin(a)],1),[(-9,y-11)]]),lambda X,Y:np.where(Y>y,.82,.62),'paper',edge='ink',th=.45)
        f.dots([(-7,y+3,0,2),(-1,y+3,0,2),(5,y+3,0,2)],'ink')
        if k: f.lines([(np.array([(-13,y-8),(-13+26*[0,.55,1,1][k],y-8+22*[0,.55,1,1][k])]),1.9)],'red',lev=lambda v,t:v*.8+.45,edge='5a1018')
        F.append(f)
    loop('Quiet',F,'Cannot call out moves. The stroke falls across the words','6 4 4 16')
    F=[]
    for k in range(6):
        f=mark()
        P=sorted([(math.radians(120*i+k*20),i) for i in range(3)],key=lambda a:-math.sin(a[0]))
        for a,i in P:
            x,y=13*math.cos(a),-6*math.sin(a); star5(f,x,y+2,[6.0,5.2,5.6][i]*(.82 if math.sin(a)<0 else 1) if True else 5,rot=k*24*(1 if i%2 else -1))
        F.append(f)
    add('Dizzy','5 5 5 5 5 5',F,'Stars round the head',loop=True)
    F=[]
    for k in range(4):
        f=mark()
        for i,(x,y0,r) in enumerate(((-7,-8,4.2),(6,-4,3.4),(0,2,2.6),(-4,8,2.0))):
            y=y0+k*3; y=y-22 if y>13 else y; disc(f,x+[0,1,0,-1][(k+i)%4],y,r,'leaf',.55,'1c3a1e'); f.dots([(x+[0,1,0,-1][(k+i)%4]-r*.4,y+r*.4,4)],'leaf')
        F.append(f)
    loop('Poisoned',F,'Sour bubbles rise','8 8 8 8')
    F=[]
    for k in range(4):
        f=mark(); cx,cy=-5,-3+[0,1,2,1][k]; bx=f.box(cx-10,cy-10,cx+10,cy+10); X,Y=f.grid(bx)
        m=(np.hypot(X-cx,Y-cy)<9.6)&(np.hypot(X-cx-4.8,Y-cy-3.4)>8.0); f.put(m,np.clip(.66+((Y-cy)-(X-cx))/34,0,.99),'silver',bx,edge='ink')
        for x,y,r in [[(7,4,3.4),(13,11,2.2)],[(8,6,3.6),(14,13,2.6),(3,0,1.8)],[(9,8,3.0),(15,15,2.0),(4,2,2.4)],[(10,10,2.4),(5,4,3.0)]][k]: glint(f,(x,y),r,'lamp',rot=90)
        F.append(f)
    loop('Asleep',F,'A small moon and drifting glints','10 10 10 10')
    for name,icon,up in(('Attack up','sword',True),('Guard up','shield',True),('Attack down','sword',False),('Guard down','shield',False)):
        F=[]
        for k in range(4):
            f=mark()
            if icon=='sword':
                f.poly([(-7,12),(-4.4,12.5),(-2.2,8),(-2.2,-5),(-8.8,-5),(-8.8,8)],lambda X,Y:np.where(X<-5.5,.88,.55),'steel',edge='ink')
                f.poly([(-12,-5),(1,-5),(1,-8),(-12,-8)],.6,'gold',edge='ink'); f.poly([(-7.4,-8),(-3.6,-8),(-3.6,-13),(-7.4,-13)],.5,'wood',edge='ink')
            else:
                f.poly([(-13,11),(2,11),(2,1),(-1,-6),(-5.5,-11),(-10,-6),(-13,1)],lambda X,Y:np.where(X<-5.5,.62,.38),'navy',edge='ink')
                diamond_(f,-5.5,1.5,5.2)
            for i in range(2):
                y=(-10+i*9+k*2.2) if up else (8-i*9-k*2.2)
                chev(f,10,y,5,4.4,'red' if up else 'steel','5a1018' if up else '1c1e2c',1.7,down=not up,lv=.55 if (up and i) or (not up and not i) else .35)
            F.append(f)
        loop(name,F,f'{"Raised" if up else "Lowered"} {"attack" if icon=="sword" else "guard"}')
    return R
def star4_(f,x,y,r): f.star((x,y),[(90*i,r*(1 if i%2 else .7),max(r*.22,.8)) for i in range(4)],max(r*.3,1.1),'heal',lev=lambda v,t:v*1.6+.5,edge='2c7050')
if __name__=='__main__':
    import book; book.make('healing-and-states','Healing and states','# drawings. Healing, getting someone up, using an item, and the small marks over a head. Marks are about twenty pixels, anchored a little above the head.',rows(),'the floor under the figure, or for the marks and the flask the middle of the drawing')
