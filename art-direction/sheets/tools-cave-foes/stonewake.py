"""Stonewake: a pale cave salamander that swims through the stone floor as if it were water, and surfaces in humps. Blind, grinning, with a ruff of crimson gills."""
from cave import *
SKIN=Mat('4c2c46 865a72 bc8a94 e2b8ae f6ded0 fffaf0',pat=lambda l,q,n:l+(noise(q,.45,6)-.5)*.10,bias=.02,gloss=.3,gain=.9)
BELLY=Mat('6a4458 a8767c d8a89a f2d0ba fff0da',bias=.10,gloss=.25); GROOVE=Mat('4c2c46 865a72 bc8a94 e2b8ae',bias=-.04)
GILL=Mat('32061a 70102c b01e3c e24458 ff8c86 ffd0c0',bias=.12,gloss=.35,gain=.95); GILT=Mat('70102c b01e3c ee5a62 ffaaa0',bias=.22)
FIN=Mat('5a2038 9a4058 d06e74 f0a69c',bias=.08); THROAT=Mat('8a4a5c c47c80 eeb0a0 ffdcc4 fff6e6 ffffff',bias=.16,gloss=.4); MOUTH=Mat('2a0612 56101e 8c2432',bias=0); TOOTH=Mat('a89880 e8dcc0 fffaee',bias=.1)
def floorcut(img,al,Z,project,zoom,foot):
    """nothing below the floor is drawn: the stone is solid to look at"""
    H,W=al.shape; M=project(np.eye(3)).T; y,x=np.mgrid[0:H,0:W]
    P=np.stack([(x+.5-foot[0])/zoom,(H-foot[1]-y-.5)/zoom,np.where(al,Z,0)],-1); gone=al&((P@M)[...,1]<0); al[gone]=False; lab,k=nd.label(al,np.ones((3,3))); gone|=al&np.isin(lab,np.flatnonzero(np.bincount(lab.ravel())<14)); al[gone]=False; img[gone]=0
def gill(n,a,pts,size):
    """one feathery stalk: a curved stem with filaments on both sides"""
    q=spline([a]+pts,10); g=n.grp(); n.chain(q,[3.0*size-(1.9*size)*i/10 for i in range(11)],GILL,.6,g)
    for i in range(2,11):
        t=q[i]-q[i-1]; t=nrm(t); side=nrm(np.cross(t,(0,0,1))); L=(7.0-abs(i-6)*.8)*size
        for s in(1,-1): n.cone(q[i],q[i]+(side*s*.85+t*.6)*L,1.35*size,.45,GILT if i%2 else GILL,.3)
def head(h,q):
    g=h.grp(); m=q['mouth']
    h.ell((-1,0,0),(11.5,8.4,10.6),SKIN,2,g); h.ell((8,.4,0),(11.0,6.2,8.6),SKIN,3,g); h.ell((15.5,.2,0),(5.6,4.6,6.8),SKIN,2.4,g)
    if m:   # jaw drops open
        j=h.at((0,-3.4,0),rz(-m*9)); g2=j.grp(); j.ell((8,-2.2,0),(11,3.2,7.6),BELLY,2,g2); j.ell((15,-1.6,0),(4.6,2.4,5.6),BELLY,2,g2); h.ell((8,-4.2-m*.8,0),(9.4,2.0+m*1.1,6.4),MOUTH,1)
        for z in(-4.4,0,4.4): h.cone((17,-3.4,z),(17.4,-6.2,z),1.0,.3,TOOTH,.2)
    else: h.ell((8,-3.6,0),(11.2,3.8,8.0),BELLY,2,g)
    for z in(1,-1):
        E=q['eye']; at=A(9.5,3.6,6.6*z); v=(.35,.45,.82*z)
        ST={'calm':['kk..','..kk'],'angry':['kk..','kkkk','.kk.'],'shut':['kkkk'],'wide':['.kk.','kwkk','.kk.'],'dizzy':['k.k','.k.','k.k']}[E]; ST=[r[::-1] for r in ST] if z<0 and E in('calm','angry') else ST
        h.stamp(at,v,ST,{'k':'3a1a2c','w':'ffffff'},tol=4)
        h.stamp((19.4,1.2,3.0*z),(1,.15,.3*z),['k'],{'k':'86506a'},tol=4)
    h.stamp((15.5,-2.4,6.6),(.45,-.15,.88),['k.......','.kk...kk','...kkk..'] if not m else ['k'],{'k':'6a2c40'},tol=4)
    fan=q['fan']; sag=q['sag']
    for z in(1,-1):
        for i,(up,back,size) in enumerate(((62,6,1.0),(26,13,1.14),(-12,16,.94))):
            a=up+fan*(1-i*.5); a=a*(1-sag)-55*sag; d=A(-cosd(a),sind(a),.72*z); base=A(-6,2.2-i*2.6,8.4*z)
            gill(h,base,[base+d*9+A(0,1.5,0),base+d*(16+back*.25)+A(-1,2.6-sag*5,0)],size*(1.08 if z>0 else .9))
R=(8.0,10.2,10.6,9.8,8.4,6.6,4.6,2.8,1.4)
P0=dict(sp=((34,38,0),(24,16,1),(12,-12,2),(-6,14,0),(-18,13,-2),(-28,-10,0),(-38,11,2),(-48,9,0),(-54,19,0)),x=0,y=0,hp=(0,0,0),tilt=-8,turn=26,roll=0,mouth=0,eye='calm',fan=0,sag=0,throat=0,feet=((28,2),(31,0)),fin=1,dive=0)
def wake(p):
    q=dict(P0); q.update(p); n=N(); W=n.at((q['x'],q['y'],0))
    pts=[A(*v) for v in q['sp']]; path=spline(pts,64); m=len(path); rad=lambda t:float(np.interp(t*(len(R)-1),range(len(R)),R))
    g=W.grp(); W.chain(path,[rad(i/(m-1)) for i in range(m)],SKIN,1.6,g)
    # pale underside and costal grooves
    for i in range(3,m-12,5):
        t=nrm(path[i+1]-path[i-1]); W.ring(path[i],t,rad(i/(m-1))*1.0,.7,GROOVE,1,.2)
    # crest along the tail half
    for i in range(int(m*.52),m-1,2):
        t=nrm(path[i+1]-path[i-1]); up=A(0,1,0)-t*t[1]; up=nrm(up) if np.linalg.norm(up)>.2 else A(-1,0,0)
        if q['fin']: r=rad(i/(m-1)); W.tri(path[i]+up*(r-1.2),path[i+2 if i+2<m else m-1]+up*(r-1.2),(path[i]+path[min(i+2,m-1)])/2+up*(r+3.0+4.0*math.sin((i/(m-1)-.52)/.48*math.pi)),.8,FIN,.4)
    # small front hands, with fingers
    for s,(fx,fy) in zip((1,-1),q['feet']):
        k=int(m*.12); a=path[k]+A(0,-3,7*s); e=A(fx,fy,14*s); mid=(a+e)/2+A(-5,1,3*s); W.curve([a,mid,e],3.0,2.0,SKIN,8,1)
        [W.chain([e,e+A(cosd(d)*4.2,sind(d)*2.4-.6,sind(d*1.3)*2.6*s),e+A(cosd(d)*6.6,sind(d)*3.4-2.2,sind(d*1.3)*3.6*s)],[1.6,1.2,.8],BELLY,.3) for d in(34,-4,-42)]
    h=W.at(path[0]+A(*q['hp']),rz(q['tilt'])@rx(q['roll'])@ry(-q['turn'])); head(BigN(h,1.14),q)
    if q['throat']: h.ell((7+q['throat']*2,-9-q['throat']*2,0),(6.5+q['throat']*3,3.5+q['throat']*5,7.5+q['throat']*2.4),THROAT,1.6)
    n.S.fn=[floorcut]; return n
C=dict(yaw=30,pitch=11,size=(236,176),foot=(122,22),zoom=1.0)
def P(**k): return k
def sp(*v): return dict(sp=v)
IDLE=((34,38,0),(24,16,1),(12,-12,2),(-6,14,0),(-18,13,-2),(-28,-10,0),(-38,11,2),(-48,9,0),(-54,19,0))
def bob(dh=0,d1=0,d2=0,dx=0,tail=0): return ((34+dx,38+dh,0),(24,16+dh*.4,1),(12,-12,2),(-6,14+d1,0),(-18,13+d1,-2),(-28,-10,0),(-38,11+d2,2),(-48,9+d2,0),(-54,19+d2+tail,0))
def roll_(ph):
    """the humps travel back along the body as it swims"""
    def y(x,a=16): return a*math.sin((x*.105)+ph)-1
    xs=(30,19,8,-4,-16,-27,-38,-48,-55); return ((34,32+4*math.sin(ph),0),)+tuple((x,y(x),2*math.sin(x*.1+ph)) for x in xs[1:-1])+((-55,y(-55)+8,0),)
UP=((24,74,0),(20,54,1),(16,34,2),(6,16,0),(-10,8,-2),(-20,-14,0),(-32,6,2),(-42,12,0),(-50,24,0))
ROWS=[('Idle','sways, fanning its gills',[P(sp=bob()),P(sp=bob(2,1,-1,1),fan=7),P(sp=bob(3,2,-2,1,3),fan=12,turn=30),P(sp=bob(1,1,0,0,2),fan=5,turn=28)],'15 13 15 13'),
 ('Move','swims through the floor in humps',[P(sp=roll_(a),feet=((27+4*cosd(b),max(0,7*sind(b))),(30-4*cosd(b),max(0,-7*sind(b))))) for a,b in((0,0),(1.57,90),(3.14,180),(4.71,270))],'8 8 8 8'),
 ('Warning 1','sinks until only a ripple of gill shows',[P(sp=bob(-12,-4,-4),eye='angry',tilt=-22,fan=-14,feet=((30,0),(32,0))),P(sp=((34,8,0),(24,-12,1),(12,-24,2),(-6,4,0),(-18,8,-2),(-28,-14,0),(-38,4,2),(-48,2,0),(-54,10,0)),eye='angry',tilt=-4,feet=((28,-14),(31,-14)),fan=14),P(sp=((30,-2,0),(20,-24,1),(8,-30,2),(-8,-16,0),(-20,-10,-2),(-28,-22,0),(-38,-6,2),(-48,3,0),(-54,15,0)),eye='angry',tilt=6,feet=((28,-24),(31,-24)),fan=24)],'7 8 16'),
 ('Attack 1','bursts up from underneath',[P(sp=UP,mouth=3,eye='angry',tilt=34,fan=24,feet=((32,56),(34,62))),P(sp=((34,82,0),(28,62,1),(18,44,2),(2,34,0),(-12,22,-2),(-20,6,0),(-26,-10,2),(-32,-22,0),(-36,-30,0)),mouth=3,eye='angry',tilt=6,fan=30,feet=((44,64),(46,70))),P(sp=((46,42,0),(34,42,1),(20,36,2),(6,18,0),(-8,4,-2),(-20,-12,0),(-30,2,2),(-40,10,0),(-46,20,0)),mouth=2,eye='angry',tilt=-30,fan=10,feet=((50,26),(48,30))),P(sp=bob(-8,3,3),tilt=-14,eye='calm',fan=-6,feet=((30,0),(32,0)))],'4 16 7 9'),
 ('Warning 2','draws back and fills its throat',[P(sp=((24,40,0),(18,18,1),(10,-10,2),(-7,15,0),(-19,14,-2),(-28,-10,0),(-38,12,2),(-48,10,0),(-54,20,0)),eye='angry',tilt=2,throat=.6,fan=-8),P(sp=((15,44,0),(14,21,1),(8,-8,2),(-8,17,0),(-20,16,-2),(-29,-10,0),(-39,13,2),(-49,11,0),(-55,22,0)),eye='shut',tilt=12,throat=1.6,fan=-16)],'9 16'),
 ('Attack 2','spits limewater (the spray is a separate effect)',[P(sp=((44,34,0),(30,18,1),(14,-8,2),(-5,14,0),(-18,13,-2),(-28,-10,0),(-38,11,2),(-48,9,0),(-54,19,0)),mouth=3,eye='angry',tilt=-4,fan=20,turn=16),P(sp=((48,32,0),(33,17,1),(16,-8,2),(-4,13,0),(-18,12,-2),(-28,-10,0),(-38,10,2),(-48,8,0),(-54,17,0)),mouth=2.4,eye='shut',tilt=-6,fan=14,turn=16),P(sp=bob(-3,0,0,2),mouth=.6,eye='calm',fan=2)],'4 18 9'),
 ('Hit','',[P(sp=((8,52,0),(12,28,1),(10,-6,2),(-7,18,0),(-19,17,-2),(-29,-8,0),(-39,15,2),(-49,13,0),(-56,28,0)),mouth=2,eye='wide',tilt=34,fan=-30,roll=14,feet=((30,26),(30,34)))],'28'),
 ('Held in time','',[HELD(P(sp=UP,mouth=3,eye='angry',tilt=34,fan=24,feet=((32,56),(34,62))))],'hold'),
 ('Staggered','flops half out of the floor',[P(sp=((40,9,4),(28,9,2),(14,7,2),(0,3,0),(-14,0,-2),(-26,3,0),(-38,9,2),(-48,7,0),(-54,13,0)),eye='dizzy',tilt=-4,sag=.42,mouth=1,feet=((34,0),(38,0)),turn=34),P(sp=((40,11,4),(28,9,2),(14,5,2),(0,1,0),(-14,2,-2),(-26,6,0),(-38,11,2),(-48,9,0),(-54,17,0)),eye='dizzy',tilt=4,sag=.52,mouth=1,feet=((34,0),(38,0)),turn=34)],'14 14'),
 ('Defeated','floats to the top of the floor, belly up, and goes under',[P(sp=((36,22,0),(26,12,1),(14,8,2),(0,8,0),(-14,7,-2),(-26,6,0),(-36,7,2),(-46,6,0),(-52,12,0)),eye='dizzy',tilt=16,roll=80,sag=.6,mouth=2,feet=((30,26),(14,28))),P(sp=((38,8,0),(27,6,1),(14,5,2),(0,4,0),(-14,3,-2),(-26,3,0),(-36,4,2),(-46,3,0),(-52,9,0)),eye='dizzy',tilt=2,roll=165,sag=.35,mouth=1.6,feet=((30,22),(18,24))),P(sp=((34,0,0),(24,-7,1),(12,-10,2),(-2,-6,0),(-16,-11,-2),(-28,-12,0),(-38,-7,2),(-46,-3,0),(-52,9,0)),eye='dizzy',tilt=12,roll=165,sag=.2,mouth=1.6,feet=((32,15),(16,17)))],'9 14 hold')]
if __name__=='__main__': main('stonewake','Stonewake','Cave foe. Swims through the stone floor, bursts up and spits limewater. # drawings.',wake,C,ROWS,rough='cut off cleanly at floor level; the ripples in the stone are a separate effect.',move=-1.4,fx=450,effects=[
    'Rings and crumbs of stone where the body passes through the floor (every row but Held in time), travelling with it in Move.',
    'Burst of rubble under it as it comes up: Attack 1, drawing 1.',
    'A jet of milky limewater from the mouth, and a splash on the hero: Attack 2, drawings 1 and 2.',
    'Slowed marker on the hero hit by limewater.',
    'A last ring spreading where it goes under: Defeated, drawing 3.'])
