"""Long Jetty: a sea spider as tall as a pier, and mistaken for one. It stands in the shallows with planks on its back and waits for somebody to walk underneath."""
from tide import *
def pile(l,q,n):
    """tarred timber above, mussels and weed below the water line. q is in world units, y up"""
    y=q[:,1]; r=l+(noise(q*[1.2,.16,1.2],1,2)-.5)*.30; w=24+3*np.sin(q[:,0]*.9)+2*noise(q,.3,4); mus=(y<w)&(noise(q,.62,7)>.46); salt=(np.abs(y-w-1.6)<1.3); return r,[(y<w,WEEDY),(mus,MUSS),(salt,SALT)]
PILE=Mat('17120f 33271e 57422f 7e6448 a88c68 ccb48c',pat=pile,bias=.03); WEEDY=Mat('141c10 2a3a1c 4a5c2a 748440',bias=.06); MUSS=Mat('141626 2a2e4a 4c5478 8a92a8',bias=.08,gloss=.4); SALT=Mat('8a8474 c4bca4 f0e8d0',bias=.10)
PLK=Mat('221a16 45352a 6e5844 9a8468 c4b090 e8dcbc',pat=lambda l,q,n:l+(noise(q*[1.4,1.4,.10],1,3)-.5)*.34,bias=.04); BOD=Mat('3a1014 6a1e1a a03a24 d0643a f09c60 ffd098',pat=lambda l,q,n:(l+(noise(q,.8,1)-.5)*.14,[(np.abs((q[:,0]%6.2)-3.1)<.65,BODD)]),bias=.03); BODD=Mat('2c0c12 4c1616 7a2a1e a84a2c'); JNT=Mat('4a1814 86301e c0582e ec9450 ffcc8c',bias=.05); EYES=Mat('b87410 f0b428 ffe470 fffbd0',bias=.35,gain=.7,glow=1); BARN=Mat('6a6258 a49a88 d8ceb4 f8f0dc',bias=.08)
HX=(10.5,2.6,-5.6,-13.5); FT=((25,21),(5,26),(-19,26),(-40,20))
P0=dict(x=0,y=79,pitch=0,roll=0,phase=None,FN=None,near={},far={},snap=0,look=0,eye=1,neck=0,lamp=1,planks=1,spread=1.,rope=0,stack=0,knee=0,hop=0)
def jetty(p):
    """near/far: {leg number from the front: (dx, lift, dz)} moves that foot"""
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=B.grp()
    B.cone((-16,0,0),(12,.6,0),4.6,5.0,BOD,2,g); B.cone((12,.6,0),(25,-1,0),4.2,3.6,BOD,2,g); B.cone((-16,0,0),(-25,3,0),3.6,1.0,BOD,2,g); [B.ell((hx,.2,4.2*z),(3.4,3.2,4.0),BOD,2,g) for hx in HX for z in(1,-1)]
    # legs: hip, high knee, long pile down to the ground
    for z,mv in(((1,q['near']),(-1,q['far'])) if not q['stack'] else ()):
        for i,hx in enumerate(HX):
            fx,fz=FT[i]; fx*=q['spread']; sx=lift=0
            if q['phase'] is not None: w=(q['phase']+(i%2)*.5+(0 if z>0 else .25))%1; sx=math.cos(w*2*math.pi)*7; lift=max(0,math.sin(w*2*math.pi))*11
            hip=B.P((hx,1,7.2*z)); f=A(fx+sx,lift+1.6,fz*z*q['spread'])+A(q['x']*.4,0,0); m=mv.get(i)
            if m: f=f+A(m[0],m[1],m[2]*z)
            pole=A(fx*.02,1,.9*z) if not q['knee'] else A(fx*.02,1-q['knee']*.8,(.9+q['knee']*1.4)*z)
            if m and len(m)>3: pole=A(*m[3])
            dist=np.linalg.norm(f-hip); kn,f=ik(hip,f,24,86 if dist>72 else max(dist-6,30),pole); d=nrm(f-kn); g2=n.grp(); n.cone(hip,kn,2.3,2.7,PILE,.5,g2); n.ell(kn,3.7,JNT,.6); n.cone(kn,f,2.9,2.4,PILE,.5,g2); n.ell(B.P((hx,.6,8.2*z)),3.4,JNT,.6); n.cone(f+A(0,1.2,0),f-A(0,.6,0),3.3,3.1,IRON,.3)
            if (i+(z>0))%2: c=f-d*(15+i*2); barn(n,c+A(1.6,0,2.4*1),(.5,.3,1),1.7,BARN)
    if q['stack']:
        T=PILE.w(lambda l,qq,nn:l+(noise(qq*[1.2,.16,1.2],1,2)-.5)*.3)
        for k,(yy,zz,ln,dx) in enumerate(((3.0,11,62,0),(3.0,3.5,66,-3),(3.0,-4,60,2),(3.0,-11.5,64,-1),(8.6,8,58,3),(8.6,0,62,-2),(8.6,-8,56,1))):
            a=A(q['x']-ln/2+dx,yy,zz); b=A(q['x']+ln/2+dx,yy,zz); n.cone(a,b,2.9,2.8,PILE,.3); n.ell(b+A(1.4,0,0),(2.0,3.0,3.0),IRON,.2); n.ell(a,(2.0,3.0,3.0),JNT,.2)
    # head: long snout, four lamps of eyes on a turret
    H=B.at((25,-1,0),ry(-q['look'])@rz(q['neck'])); g=H.grp(); H.cone((0,0,0),(8,.4,0),4.6,4.0,BOD,1.4,g); s=q['snap']; up=H.at((8,1.4,0),rz(s*.4)); dn=H.at((8,-1.2,0),rz(-s*.6)); up.cone((0,0,0),(11,-1.6,0),3.2,1.2,JNT,1); dn.cone((0,0,0),(10,-.6,0),2.7,1.0,JNT,1)
    if s>8: H.cone((8,0,0),(14,0,0),1.7,.9,MOUTH)
    H.cone((2,3,0),(2.6,9.4,0),3.4,2.9,BOD,1.2,g); 
    for a in(34,-34,146,-146):
        t=math.radians(a); e=(2.6+2.5*math.cos(t),9.0,2.7*math.sin(t)); H.ell(e,2.25,EYES if q['eye'] else BODD,.1)
        if q['eye']: H.stamp((e[0]+1.6*math.cos(t),e[1],e[2]+1.6*math.sin(t)),(math.cos(t),0,math.sin(t)),['k','k'],{'k':'2a0c10'},tol=3)
    H.cone((2.6,11,0),(2.8,13.6,0),2.5,.7,JNT,.4)
    if q['eye']: H.glow((5,9,5),13,.45,(255,200,90))
    # what is left of the pier: two joists, five planks, a mooring ring with a rope end
    k=q['planks']; dk=B.at((-5,12.5,0),rz(2))
    for z in(6.5,-6.5): dk.box((0,-2.6,z),(29,1.5,1.5),.4,PLK); [dk.cone((x,-3,z),(x*.8,-11,z*.55),1.3,1.6,JNT) for x in(-14,0,12)]
    r=np.random.default_rng(5)
    for i in range(9):
        if i==6: continue
        x=26-i*6.5; R=ry(r.uniform(-6,6))@rx(r.uniform(-4,4)*k)@rz(r.uniform(-4,4)*k); hw=(12,14.5,13,15,12.5,14,0,13.5,11.5)[i]; dk.box((x,.4+(i in(3,7))*.6,r.uniform(-1.4,1.4)),(2.7,1.0,hw),.35,PLK,0,None,R)
    P=dk.at((-22,0,12),rx(9)@rz(8)); P.cone((0,-4,0),(0,12.5,0),2.5,2.3,PILE.w(lambda l,qq,nn:l+(noise(qq*[1.2,.16,1.2],1,2)-.5)*.3),.3); P.disc((0,14.0,0),(0,1,0),2.5,.4,PLK); [P.ring((0,y,0),(0,1,0),2.6,.75,ROPE) for y in(7.6,9.0)]; c=q['rope']; P.curve([(0,8,2.6),(-3+c*.5,2,5.4),(-4+c,-7,6.4),(-3+c*2,-16,6.0)],.95,.9,ROPE,8); P.ell((-3+c*2,-17,6),1.7,ROPE)
    return n
C=dict(yaw=32,pitch=10,size=(236,204),foot=(118,34),zoom=1.12); D=lambda **k:render(jetty(k),**C)
def rows():
    idle=[D(y=79,rope=0),D(y=80.4,look=12,rope=1.4),D(y=81,look=18,snap=4,rope=2),D(y=80,look=4,rope=.6)]
    mv=[D(phase=i/4,y=79+(1.6 if i%2 else 0),rope=(0,2,0,-2)[i],roll=(1.6,0,-1.6,0)[i]) for i in range(4)]
    w1=[D(near={0:(8,30,-4)},pitch=5,y=80,look=-6),D(near={0:(14,58,-8,(.35,1,.5))},pitch=9,y=83,snap=14,look=-4),D(near={0:(20,70,-8,(.35,1,.5))},pitch=11,y=84,snap=20,x=-3,look=-4)]
    a1=[D(near={0:(30,38,-9,(.4,1,.5))},pitch=-2,x=5,snap=14),D(near={0:(36,-1,-6)},pitch=-9,x=8,y=68,snap=2,rope=4),D(near={0:(34,-1,-6)},pitch=-8,x=7,y=70,snap=2,rope=2),D(near={0:(12,14,-3)},pitch=-2,x=3,y=76)]
    w2=[D(y=86,spread=.82,snap=6),D(y=95,spread=.66,snap=14,eye=1,pitch=3),D(y=96,spread=.64,snap=22,pitch=4)]
    a2=[D(y=66,spread=1.1,pitch=-3,snap=14,knee=.45),D(y=30,spread=1.3,pitch=-2,snap=26,knee=1.1,rope=5),D(y=27,spread=1.34,snap=30,knee=1.2,rope=2),D(y=56,spread=1.1,snap=10,knee=.4)]
    hit=[D(y=74,pitch=17,roll=-9,x=-9,spread=1.08,look=26,snap=30,planks=4,rope=6,near={0:(14,30,4),3:(-8,0,4)})]
    sg=[D(y=62,roll=10,pitch=-6,spread=1.2,knee=.6,look=-24,snap=10,planks=2.4,near={1:(14,0,2)}),D(y=59,roll=13,pitch=-4,spread=1.24,knee=.7,look=24,snap=14,planks=2.8,far={2:(-10,0,2)})]
    de=[D(y=50,spread=1.3,knee=.9,snap=20,planks=2),D(y=15,stack=1,snap=6,look=-8,eye=1),D(y=14,stack=1,snap=0,look=0,eye=0,planks=.4)]
    return [('Idle','stands like it was built there',idle,'16 14 16 14'),('Move','walks the shallows',mv,'9 9 9 9'),('Warning 1','lifts a front pile',w1,'8 10 14'),('Attack 1','stamps',a1,'4 14 8 8'),('Warning 2','stands up on its toes',w2,'9 10 14'),('Attack 2','drops its whole deck',a2,'5 14 10 9'),('Hit','',hit,'28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','leans like a rotten pier',sg,'18 18'),('Defeated','folds itself into a stack of timber',de,'10 12 hold')]
if __name__=='__main__': run('long-jetty','Long Jetty',SUB,rows,C,how='a sea spider that passes for a pier. It raises a front leg, then stamps it down. Second attack: it stands up on its toes and drops its whole deck on whoever walks under it. Beaten, it folds into a stack of timber.',effects='splash and splinters where a leg or the deck lands.',move=-1.4,fx=465,rough='the far legs cross behind the near ones and are hard to separate.')
