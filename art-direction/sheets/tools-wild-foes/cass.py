"""Casque Runner: a shaggy black bird as tall as a person, with a horn helmet, a blue neck and one dagger of a claw on each foot. Lowers its helmet and charges; rears and kicks."""
from wild import *
def plume(l,q,n): return l+(noise(q*[.55,1.5,1.5],.6,4)-.5)*.34,[]
BLK=Mat('040308 0c0c16 171a2a 262e42 3e4e60 6c8490',pat=plume,gloss=.14); BL2=Mat('08060c 141222 221e38 363254 544e70 8478a0',pat=plume,gloss=.14)
NECK=Mat('081844 0e3686 1864c8 30a8e8 8ce4f8',gloss=.25,bias=.04); NAPE=Mat('46080c 8e1c0e d0440e f4881c ffc852',bias=.05); FACE=Mat('143c5c 226c94 46a8c4 9ce0e4 e0fcf8',bias=.06); WAT=Mat('3a0610 7c1420 bc2c28 e85c3c ffa078',bias=.05,gloss=.2)
def pcq(l,q,n): return l-.16*(np.abs(((q[:,0]*.30+q[:,1]*.10)%1)-.5)>.42)+(noise(q,.7,8)-.5)*.12,[]
CASQ=Mat('2e1c0c 5e401c 96702e cca454 f0d88c fff4c4',pat=pcq,gloss=.3,bias=.03); BEAK=Mat('0c0808 241c1e 463a3a 786864 b4a498',gloss=.3); CLAW=Mat('120c0e 30262a 55474a 90807e'); DAG=Mat('4a3820 8e744a ceb684 f8ecc4',gloss=.4,bias=.05)
def pleg(l,q,n): return l-.14*(np.abs(((q[:,1]*.34)%1)-.5)>.38)+(noise(q,.8,6)-.5)*.2,[]
LEG=Mat('1a1412 342a24 54453a 7e6c5a a8947e d0c0a8',pat=pleg,bias=.02)
P0=dict(x=0,y=55,pitch=8,roll=0,nk=[(14,3),(22,11),(22,23),(23,34),(27,42)],hp=-8,hy=0,jaw=0,eye='open',fN=(14,0,0),fF=(-12,0,0),puff=0,wat=0,legz=6.5,neckr=0,tail=0,sit=False)
def foot(n,p,m,bend=0,z=1):
    F=n.at(p,rz(-bend))
    for a,L,inner in((-30,11,0),(2,13,0),(30,10,0)):
        d=A(math.cos(math.radians(a)),-.08,math.sin(math.radians(a))); e=d*L+A(0,.5,0); F.cone((0,1.2,0),e,2.2,1.3,m,.4); F.cone(e,e+d*3.4+A(0,-1.0,0),1.0,.25,CLAW)
    i=A(math.cos(math.radians(-30*z)),0,math.sin(math.radians(-30*z))); b=i*10+A(0,1.8,0); F.curve([b,b+i*7+A(0,2.0,0),b+i*13.5+A(0,-1.6,0)],2.1,.25,DAG,7,.2)
    F.cone((0,1.2,0),(-4,.2,0),1.8,.9,m,.4)
def cass(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=n.grp(); pf=q['puff']
    B.ell((1,0,0),(19,15.5+pf,10.5+pf*.5),BLK,2,g); B.ell((-11,0,0),(14,13+pf,9),BLK,4,g); B.ell((12,3,0),(9,10,7.6),BLK,3,g)
    # the hair-like coat: rows of hanging locks, longest over the rump
    r=np.random.default_rng(5); rows=[]; rows2=[]
    for i in range(9):
        x=14-i*4.6
        for j,th in enumerate((18,52,86,122)):
            for z in(1,-1):
                if z<0 and j>1: continue
                t=math.radians(th+((i%2)*14)-7); h=15.5*math.sqrt(max(1-((x-0)/24)**2,.1))+pf*.6; b=(x+r.uniform(-1.4,1.4),math.cos(t)*h*.93,math.sin(t)*z*h*.66)
                d=(-1.0-(i>5)*.3,-.55-(j>2)*.7+pf*.20+(math.cos(t))*(.25+pf*.12),z*.18*math.sin(t)); (rows if (i+j)%3 else rows2).append((b,d,8.6+(i>5)*(i-5)*2.6+pf*.8,2.3))
    locks(B,rows,BLK,2); locks(B,rows2,BL2,3)
    tl=math.radians(q['tail']); locks(B,[((-20,3-k*3,z*(2+k)),(-1,-.3+tl-k*.28,z*.14),17-k*2,2.6) for k in range(3) for z in(1,-1)],BLK,7)
    # stubby wing with three bare quills
    for z in(1,):
        w=A(6,-1,10.6*z); B.cone(w,w+A(-6,-4,1.5*z),3.2,2.0,BL2,.6)
        for k,a in enumerate((196,214,232)): e=w+A(-6,-4,1.5*z); B.curve([e,e+pol(a,6,1*z),e+pol(a+14,11,1.6*z)],.9,.25,DAG if k==1 else CLAW,6,.2)
    # neck: blue in front, fire at the back
    N0=[A(a,b,0) for a,b in q['nk']]; pts=spline(N0,14); rs=np.interp(np.linspace(0,1,15),[0,.22,.55,1],[8.2,5.0,3.9,3.8])+q['neckr']*np.interp(np.linspace(0,1,15),[0,.4,.8,1],[0,3.2,1,0]); g=B.grp(); B.chain(pts[3:],list(rs[3:]),NECK,.8,g); B.chain(pts[:5],list(rs[:5]),BLK,1.4)
    for i in range(5,14):
        T=nrm(pts[min(i+1,14)]-pts[i-1]); U=A(T[1],-T[0],0); B.cone(pts[i]-U*rs[i]*.52,pts[i+1]-U*rs[i+1]*.52,rs[i]*.62,rs[i+1]*.62,NAPE,.3)
    locks(B,[(tuple(pts[i]+A(0,0,z*3)),(-.6,-.8,z*.3),7,2.0) for i in(1,2,3,4) for z in(1,-1,0)],BLK,9)
    a=math.radians(q['wat'])
    for k,(i,z,L) in enumerate(((9,2.6,12),(8,-1.4,10))):
        T=nrm(pts[i+1]-pts[i-1]); U=A(T[1],-T[0],0); s=pts[i]+U*rs[i]*.7+A(0,0,z); e=s+A(math.sin(a)*L+1.2,-math.cos(a)*L,z*.2); B.curve([s,(s+e)/2+A(1.6,0,0),e],1.7,2.2,WAT,6,.4)
    # head, bill and helmet
    h=N(n.S,B.P(N0[-1]),ry(-q['hy'])@rz(q['hp'])); g=h.grp(); h.ell((1,.6,0),(6.0,4.8,4.0),FACE,1,g); h.cone((3,.4,0),(9,-.6,0),3.4,2.2,FACE,1.0,g)
    u=h.at((8,-.2,0),rz(q['jaw']*.3)); d=h.at((7,-2.0,0),rz(-q['jaw']*.7)); u.curve([(0,0,0),(7,-.4,0),(12,-2.6,0)],2.4,.7,BEAK,7,.3); d.curve([(0,0,0),(6,0,0),(10.6,-.8,0)],1.5,.5,BEAK,6,.3)
    if q['jaw']>10: d.ell((4,1.0,0),(4,.8,1.4),WAT,.3)
    h.plate((0,0,0),I3,[(-4.6,2.6),(-5.2,8),(-2.6,13),(1.8,13.6),(5.6,10),(8.4,4.6),(9,1.8),(3,2.6)],1.5,1.0,CASQ,.8)
    for z in(1,-1):
        h.ell((2.8,1.4,3.6*z),(2.2,2.1,1.2),NAPE,.3); h.stamp((3.4,1.6,5.0*z),(.45,.2,.86*z),{'open':['.k','kk'],'shut':['...','kkk'],'angry':['kk.','.kk'],'wide':['yky','yky'],'dizzy':['k.k','.k.','k.k']}[q['eye']],{'k':'160a08','y':'ffe070'},tol=3.5)
    # legs: thick, scaled, the ankle high and bent back
    for z,f in((1,q['fN']),(-1,q['fF'])):
        hip=B.P((-3,-8,q['legz']*z)); ft=A(f[0],f[1]+2.0,(q['legz']+1)*z); n.cone(B.P((-1,-3,q['legz']*.8*z)),hip+(ft-hip)*.22,7.6,3.6,BLK,2)
        j,e=ik(hip,ft,23,25,(-1,.2,0)) if not q['sit'] else (A(q['x']-18,4.0,ft[2]*1.25),ft*A(1,1,1.2)); g=n.grp(); n.cone(hip,j,3.4,2.9,LEG,.4,g); n.ell(j,3.2,LEG,.4,g); n.cone(j,e,2.8,2.5,LEG,.4,g); foot(n,e,LEG,f[2] if len(f)>2 else 0,z)
    return n
C=dict(yaw=30,pitch=10,size=(232,176),foot=(98,18),zoom=1.0)
D=lambda yaw=30,**k:render(cass(k),**{**C,'yaw':yaw})
def rows():
    S=P0['nk']
    def k(*d): return [(a+x,b+y) for (a,b),(x,y) in zip(S,((0,0),)*(5-len(d))+tuple(d))]
    idle=[D(),D(y=54.4,nk=k((0,-.6),(0,-1),(0,-1)),wat=8),D(y=54,nk=k((-.4,-1),(-1,-1.6),(-1,-1.8)),hp=-12,wat=14,puff=.6),D(y=54.4,nk=k((0,-.6),(0,-1),(0,-1)),hy=26,wat=6)]
    low=[(14,3),(24,9),(30,13),(37,13),(44,12)]
    wk=[D(y=54,fN=(20,0),fF=(-12,2,30),nk=k((2,-1),(3,-2),(4,-2))),D(y=56,fN=(8,0),fF=(2,13,20),nk=k((0,0),(1,0),(1,0))),D(y=54,fN=(-12,2,30),fF=(20,0),nk=k((2,-1),(3,-2),(4,-2))),D(y=56,fN=(2,13,20),fF=(8,0),nk=k((0,0),(1,0),(1,0)))]
    boom=[D(y=52,pitch=4,nk=[(14,3),(23,8),(27,15),(30,20),(35,23)],hp=-30,puff=1.4,neckr=.35,eye='angry'),D(y=51,pitch=2,nk=[(14,3),(24,6),(30,10),(33,13),(38,14)],hp=-44,puff=2.8,neckr=.7,eye='shut',tail=18),D(y=50.4,pitch=2,nk=[(14,3),(24,5),(30,8),(33,11),(38,12)],hp=-48,puff=3.4,neckr=.9,eye='shut',jaw=12,tail=24,wat=-14)]
    w1=[D(y=52,pitch=0,nk=[(14,3),(23,9),(27,19),(31,26),(37,29)],hp=-24,eye='angry',fN=(10,0),fF=(-10,0)),D(y=50,x=-4,pitch=-8,nk=low,hp=-30,eye='angry',fN=(20,9,-24),fF=(-10,0),tail=10,puff=1),D(y=48,x=-6,pitch=-12,nk=[(14,3),(24,7),(30,9),(37,8),(44,6)],hp=-34,eye='angry',fN=(-18,3,44),fF=(8,0),tail=20,puff=2,wat=14)]
    a1=[D(y=52,x=8,pitch=-12,nk=low,hp=-32,eye='angry',fN=(24,6,-10),fF=(-20,5,40),wat=30,tail=14),D(y=50,x=22,pitch=-16,nk=[(14,3),(25,6),(33,8),(41,7),(49,5)],hp=-28,eye='angry',fN=(10,0),fF=(-34,14,60),wat=55,tail=30),D(y=53,x=26,pitch=4,nk=[(14,3),(24,11),(30,20),(34,29),(38,38)],hp=30,eye='shut',fN=(20,0),fF=(-4,0),wat=-30,tail=4,jaw=8),D(y=55,x=8,nk=k((2,-2),(3,-3),(4,-3)),fN=(12,0),fF=(-6,0),wat=10)]
    w2=[D(y=54,pitch=18,x=-2,nk=[(14,3),(20,13),(18,25),(19,36),(24,44)],hp=-10,eye='angry',puff=1.6),D(y=58,pitch=30,x=-6,nk=[(14,3),(18,14),(13,25),(13,36),(19,43)],hp=-34,eye='angry',fF=(-10,0),fN=(14,20,-20),puff=2.6,tail=-14,jaw=14),D(y=59,pitch=36,x=-8,nk=[(14,3),(17,14),(10,24),(9,35),(15,42)],hp=-46,eye='angry',fF=(-8,0),fN=(8,34,30),puff=3.2,tail=-18,jaw=22)]
    a2=[D(y=57,pitch=32,x=4,nk=[(14,3),(17,14),(13,25),(14,35),(19,42)],hp=-36,eye='angry',fF=(-4,0),fN=(50,44,-46),puff=2,wat=-20),D(y=54,pitch=28,x=10,nk=[(14,3),(19,13),(19,23),(21,32),(27,39)],hp=-24,eye='angry',fF=(2,0),fN=(58,22,10),puff=1.4,wat=20),D(y=60,pitch=16,x=12,nk=[(14,3),(20,12),(21,23),(23,33),(28,40)],hp=-14,eye='angry',fF=(52,42,-40),fN=(16,18,30),puff=2,wat=40,tail=14),D(y=52,x=4,pitch=4,nk=k((1,-3),(2,-5),(3,-6)),fN=(12,0),fF=(-10,0),puff=.6)]
    hit=[D(y=55,x=-12,pitch=30,roll=6,nk=[(14,3),(17,13),(9,22),(1,28),(-2,37)],hp=26,jaw=36,eye='shut',fN=(14,18,-20),fF=(-10,0),puff=4,wat=-60,tail=-24)]
    st=[D(y=43,pitch=2,nk=[(14,3),(25,8),(31,5),(33,-5),(38,-11)],hp=-40,eye='dizzy',jaw=12,fN=(14,0),fF=(-12,0),legz=9,wat=20,puff=1),D(y=41.4,pitch=0,roll=-5,nk=[(14,3),(25,7),(29,2),(27,-8),(30,-16)],hp=-30,hy=24,eye='dizzy',jaw=18,fN=(14,0),fF=(-12,0),legz=9,wat=-10,puff=1)]
    SIT=dict(sit=True,fN=(14,0),fF=(6,0),legz=8)
    de=[D(y=34,pitch=14,nk=k((0,-2),(0,-4),(0,-6)),hp=-16,eye='wide',fN=(16,0),fF=(-6,0),legz=9,puff=1),D(y=19,pitch=6,nk=[(14,3),(23,9),(24,19),(24,27),(28,33)],hp=-20,eye='shut',puff=1.6,**SIT),D(y=18,pitch=2,nk=[(14,3),(24,6),(26,13),(17,17),(8,16)],hp=-10,hy=150,eye='shut',puff=2.6,**SIT)]
    return [('Idle','tall, stiff and watchful',idle,'16 12 18 12'),('Walk','high, deliberate steps',wk,'9 9 9 9'),('Boom','drops its head and booms, coat on end',boom,'10 10 26'),('Warning 1','lowers its helmet and scrapes',w1,'8 8 16'),('Attack 1','charges helmet first',a1,'4 6 14 10'),('Warning 2','rears up on one foot',w2,'8 8 14'),('Attack 2','two kicks with the dagger claw',a2,'4 8 8 12'),('Hit','',hit,'28'),('Held in time','',[held(a2[0])],'hold'),('Staggered','',st,'14 14'),('Defeated','sits down and tucks its head away',de,'10 12 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=6)
    else: sheet.go('casque-runner','Casque Runner','Forest foe. A tall shaggy bird that charges behind its helmet and kicks. # drawings.',rows(),C,rough='',move=-1.4,fx=470,bg=('bgstrand',(.74,.92,.74),.7))
