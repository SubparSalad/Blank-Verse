"""Weapon arcs, one row for every attack drawing set, fitted to where the weapon really goes.
Cells share one size; the anchor is the hero's own ground point, so an arc drops straight onto the hero."""
from fx import *
CW,CH,AX,AY=248,184,104,28
def cell(): return Fx(CW,CH,AX,AY)
def El(c,rx,ry,a0,a1,tilt=0): return arcp(c,rx,ry,a0,a1,60,tilt)
def arc(c,rx,ry,a0,am,a1,depth,ramp,tilt=0,seed=0,lw=.95,n=4):
    """four drawings: up to the first strike pose, all the way, the four lines alone, the last strokes"""
    sd=1 if a1<a0 else -1; F=[]
    for k in range(4):
        f=cell(); a=a0 if k<2 else a0+(a1-a0)*[.0,.0,.14,.30][k]
        trail_arc(f,El(c,rx,ry,a,am if k==0 else a1,tilt),depth,ramp,k,side=sd,seed=seed,lw=lw,n=n); F.append(f)
    return F
def path(pts,depth,ramp,side,mid=.6,seed=0,lw=.95):
    P=spl(pts,12); F=[]
    for k in range(4):
        f=cell(); Q=P[:int(len(P)*mid)] if k==0 else P[int(len(P)*[0,0,.12,.28][k]):]; trail_arc(f,Q,depth,ramp,k,side=side,seed=seed,lw=lw); F.append(f)
    return F
def thr(f,a,b,w,ramp,k,seed=0,blunt=False):
    """a straight thrust: a pale needle in front, four lines drawn after it"""
    a,b=np.asarray(a,float),np.asarray(b,float); d=b-a; L=np.linalg.norm(d); u=d/L; n=np.array([-u[1],u[0]]); q=rng(seed*5+k)
    at=lambda s,o:a+d*s+n*o
    spread=lambda s:1-.55*s   # the lines close in toward the point
    for j in range(4):
        o=(j-1.5)*w*.62; g=abs(j-1.5)
        if k==0: S=[(q.uniform(.02,.14)+.10*g,.62+.06*(2-g))]
        elif k==1: S=[(q.uniform(0,.10)+.05*g,.72+.06*(2-g))]
        elif k==2: c=q.uniform(.30,.55); S=[(.10+.05*g,c-.07),(c+.07,.94-.05*g)]
        else: s=q.uniform(.15,.75); S=[(s,s+q.uniform(.10,.20))]
        for s0,s1 in S:
            t=np.linspace(s0,s1,14); P=np.stack([at(x,o*spread(x)) for x in t]); f.lines([(P,[1.0,1.0,.9,.7][k]*(.4+.6*np.linspace(0,1,14)**.6 if k<2 else np.sin(np.linspace(.08,.98,14)*math.pi)**.5+.05))],ramp,lev=lambda v,t:v*.9+.32,th=.36)
    if k<2:
        s0,ww=((.30,w*1.05),(.56,w*.72))[k]; t=np.linspace(0,1,30); P=np.stack([at(s0+(1.03-s0)*x,0) for x in t]); W=ww*np.sin(np.clip(t**(.75 if not blunt else 1.6),0,1)*math.pi)**(.9 if not blunt else .55)+.05
        f.lines([(P,W)],ramp,lev=lambda v,t:v*.75+.30+.22*t,lo=1)
    if blunt and k in(0,1,2):   # a dull end pushes a cap of air
        r=w*[1.25,1.7,2.1][k]; f.lines([(np.stack([at(1.0+.03*k,0)+r*(u*math.cos(x)*.55+n*math.sin(x)) for x in np.linspace(-1.35,1.35,22)*[1,1,.55][k]]),[1.5,1.2,.8][k]*np.sin(np.linspace(.12,.88,22)*math.pi))],ramp,lev=lambda v,t:v*.8+.35)
    if k>=2: f.dots([(*at(q.uniform(.4,1.08),q.uniform(-w,w)),q.integers(1,4)) for _ in range(5 if k==2 else 4)],ramp)
    return f
def thrust(a,b,w,ramp,seed=0,blunt=False): return [thr(cell(),a,b,w,ramp,k,seed,blunt) for k in range(4)]
T4='4 3 3 3'
def rows():
    """(hero, name of the attack, starts with drawing n, times, drawings)"""
    R=[]; add=lambda *a:R.append(a)
    add('Caz','Attack 1, chop',3,'4 4 3 3',arc((12,44),59,62,152,16,-44,30,'rust',seed=1))
    add('Caz','Attack 2, sweep',2,'3 4 3 3',arc((3,40),66,22,188,312,374,26,'rust',12,seed=2))
    add('Caz','Attack 3, rising spin',2,'4 4 3 3',arc((4,66),58,60,-62,24,96,28,'rust',seed=3))
    add('Caz','Air attack',2,'4 4 3 3',arc((6,62),59,60,150,4,-60,28,'rust',seed=4))
    add('Severine','Attack 1, thrust',3,'4 3 3 3',thrust((14,44),(88,48),7,'navy',1))
    add('Severine','Attack 2, sweep',2,'3 4 3 3',arc((4,38),74,27,186,306,352,20,'navy',-7,seed=5))
    add('Severine','Attack 3, the lift',2,'3 4 3 3',arc((4,48),70,70,-44,10,52,18,'navy',seed=6))
    add('Severine','Attack 3, the strike',5,'4 4 3 3',arc((-2,48),78,80,112,-12,-30,20,'navy',seed=7))
    add('Severine','Air attack',2,'4 3 3 3',thrust((4,74),(64,8),7,'navy',2))
    add('Zenobia','Attack 1, jab',3,'3 3 3 3',thrust((22,44),(76,45),8,'must',3,True))
    add('Zenobia','Attack 2, bonk',3,'3 4 3 3',arc((6,46),68,60,136,38,-36,18,'must',seed=8))
    add('Zenobia','Attack 3, turn and rap',3,'5 4 3 3',path([(-34,30),(8,24),(46,36),(69,62),(65,88),(42,108)],18,'must',-1,.62,seed=9))
    add('Zenobia','Air attack, parasol',2,'4 4 3 3',arc((0,72),52,62,84,-28,-64,18,'must',seed=10))
    add('Briska','Attack 1, Pell cuts',2,'4 3 3 3',arc((12,42),38,35,126,-8,-46,13,'green',seed=11,lw=.85))
    add('Briska','Attack 2, Mell cuts',2,'4 3 3 3',arc((10,42),40,37,-56,18,66,13,'green',seed=12,lw=.85))
    add('Briska','Attack 3, spinning kick',3,'4 4 3 3',arc((2,49),42,13,176,330,372,11,'green',4,seed=13,lw=.85))
    add('Briska','Air attack',2,'4 3 3 3',arc((10,48),34,38,104,-36,-66,14,'green',seed=14,lw=.85))
    add('Evariste','Attack 1, heave',3,'3 4 3 3',arc((0,50),62,54,208,346,412,28,'sky',seed=15,lw=1.1))
    add('Evariste','Attack 2, let it fall',3,'3 4 3 3',arc((-2,42),64,68,132,-6,-40,32,'sky',seed=16,lw=1.1))
    add('Evariste','Attack 3, round and round',3,'4 4 3 3',arc((2,48),64,22,176,340,378,26,'sky',6,seed=17,lw=1.1))
    add('Evariste','Air attack, straight down',2,'4 4 3 3',arc((-6,74),48,58,116,-34,-66,26,'sky',seed=18,lw=1.1))
    add('Torquil','Attack 1, the string lets go',3,'3 4 4 4',loose((40,71),0,(33,118),(18,22)))
    add('Torquil','Attack 2, the string lets go',3,'3 4 4 4',loose((36,55),2,(28,100),(17,10),seed=1))
    add('Torquil','Attack 3, stab with the arrow',2,'3 4 3 3',thrust((18,65),(76,66),6,'silver',4))
    add('Torquil','Attack 3, the string lets go',5,'3 4 4 4',loose((36,72),4,(25,118),(15,22),seed=2))
    add('Torquil','Air attack, the string lets go',2,'3 4 4 4',loose((32,68),-45,(60,111),(-20,52),seed=3))
    return R
def loose(c,a,s0,s1,ramp='silver',seed=0):
    """a bowstring let go: it quivers as four fine lines, and the air opens in front of the bow"""
    c,s0,s1=[np.asarray(v,float) for v in(c,s0,s1)]; u=pol(1,a); n=np.array([-u[1],u[0]]); F=[]; q=rng(seed+90)
    for k in range(4):
        f=cell(); t=np.linspace(0,1,30); M=s0+(s1-s0)*t[:,None]
        if k<3:
            amp=[0,7.5,4.5][k]
            for j in ([0] if k==0 else [-1.5,-.5,.5,1.5]):
                w=np.full(30,[1.3,.8,.6][k]); z=slice(0,30) if k<2 else slice(int(6+2*abs(j)),int(24-2*abs(j))); f.lines([((M+u*(np.sin(t*math.pi)*(amp*j/2))[:,None])[z],w[z])],ramp,lev=lambda v,t:v*.6+[.7,.55,.45][k],th=.34)
        if k==0: f.star(c+u*2,[(a+x,l,w) for x,l,w in((0,15,2.6),(90,9,2.),(-90,9,2.),(180,5,1.8),(42,7,1.4),(-42,7,1.4))],2.6,ramp,lev=lambda v,t:v*.6+.55)
        elif k<3:
            r=[0,13,19][k]; g=[0,10,22][k]
            for x0,x1 in([(-1.45,1.45)] if k==1 else [(-1.35,-.45),(.55,1.4)]): x=np.linspace(x0,x1,24); f.lines([(np.stack([c+u*(g+r*.34*math.cos(v))+n*r*math.sin(v) for v in x]),[0,1.7,1.0][k]*np.sin(np.linspace(.12,.9,24)*math.pi)+.05)],ramp,lev=lambda v,t:v*.8+.38)
        for j in range(-2,3):
            if k==0: continue
            g0,g1=[0,(8+2*abs(j),34-5*abs(j)),(24+3*abs(j),46-3*abs(j)),(40+q.uniform(0,10),54+q.uniform(-2,6))][k]
            if k==3 and j%2: continue
            f.lines([spk(c+u*g1+n*j*3.2,c+u*g0+n*j*3.6,[0,1.2,1.0,.8][k],peak=.3)],ramp,lev=lambda v,t:v*.8+.4,th=.36)
        F.append(f)
    return F
def three(c,rx,ry,a0,am,a1,depth,ramp='paper',**k): return arc(c,rx,ry,a0,am,a1,depth,ramp,n=3,lw=1.2,**k)
def claw(c,rx,ry,a0,am,a1,gap,ramp='paper',tilt=0,seed=0,w=3.4):
    """three nails side by side, the middle one longest"""
    F=[]
    for k in range(4):
        f=cell()
        for j in range(3):
            s=1-j*gap/max(rx,ry); b0=a0+(a1-a0)*([.04,.10,.30,.52][k]+.05*abs(j-1)); b1=(am if k==0 else a1)-(a1-a0)*.05*abs(j-1); P=El(c,rx*s,ry*s,b0,b1,tilt); t=np.linspace(0,1,60); W=w*[1,.95,.55,.30][k]*(1 if j==1 else .8)*np.sin(np.clip(t**1.5,0,1)*math.pi*.93+.06)**.9+.05
            if k==3: W=W*(np.sin(t*19+j*2+seed)>-.25)+.02
            f.lines([(P,W)],ramp,lev=lambda v,t:v*.8+.25+.2*t,edge='ink' if k<2 else None)
        F.append(f)
    return F
def bite(c,r,ramp='paper',n=5,seed=0):
    """two rows of drawn teeth that meet"""
    F=[]; c=np.asarray(c,float)
    for k in range(5):
        f=cell(); g=[.95,.30,.02,.16,.30][k]*r; al=[1,1,1,.62,.3][k]
        for sd in(1,-1):
            for i in range(n):
                u=(i+.5)/n*2-1; x=u*r; L=r*(.62-.16*abs(u))*(1 if (i%2)^(sd<0) else .74)*al; y0=sd*(g+L*.98*(1 if k<3 else .8)+r*.10*(1-u*u)); f.lines([spk(c+[x+(0 if sd>0 else r/n*.8),y0],c+[x*.96+(0 if sd>0 else r/n*.8),y0-sd*L],r/n*.92*(1 if k<3 else .6),n=10)],ramp,lev=lambda v,t:.42+.45*v+.15*t,edge='ink' if k<3 else None)
        if k==2: f.lines([(np.stack([c[0]+np.linspace(-1.25,1.25,20)*r,np.full(20,c[1])],1),2.0*np.sin(np.linspace(.05,.95,20)*math.pi))],'hit',lev=lambda v,t:.6+.4*v)
        F.append(f)
    return F
def foe_rows():
    R=[]
    def add(n,t,F,note): R.append(dict(name=n,times=t,frames=F,note=note))
    add('Claw down','3 4 3 3',claw((10,34),52,48,118,20,-46,9),'Three nails: any beast with paws')
    add('Claw up','3 4 3 3',claw((8,40),50,46,-70,30,84,9,seed=1),'The second blow of a pair')
    add('Bite','3 3 5 3 3',bite((46,34),20),'Wolves, eels, big fish. Closes on the third drawing')
    add('Big bite','4 4 6 4 4',bite((58,44),34,n=6,seed=2),'Giants and machines with jaws')
    add('Club or fist overhead','4 4 3 3',three((4,44),66,66,146,8,-42,38,seed=21),'Brutes, machines, a mast swung like a bat')
    add('Tail or arm swept low','3 4 3 3',three((4,20),86,20,184,316,366,18,seed=22,tilt=-2),'Along the floor. Jump it')
    add('Short blade','3 3 3 3',three((10,42),44,40,120,0,-48,16,seed=23),'Bandits, sailors, small guards')
    add('Pole or tusk thrust','4 3 3 3',[thr(cell(),(18,40),(100,42),11,'paper',k,31) for k in range(4)],'Tusks, horns, boathooks, a charge')
    return R
def hero_rows():
    return [dict(name=f'{h}. {n}',times=t,frames=F,note=f'Starts with drawing {st} of the attack',with_=dict(hero=h,attack=n,start_on_drawing=st),ground=True) for h,n,st,t,F in rows()]
if __name__=='__main__':
    import book
    book.make('swings','Weapon arcs of the six heroes','# drawings, fitted to where each weapon really goes. The blade’s pale edge leads, and the swing comes apart behind it into four fine lines, in each hero’s own colour.',hero_rows(),'the hero’s own ground point')
    book.make('foe-swings','Arcs for foes','# drawings in bone colour with three lines instead of four, so you can tell a foe’s blow from a hero’s at once. Scale by picking the row, never by stretching.',foe_rows(),'ground point of the foe, facing right')
