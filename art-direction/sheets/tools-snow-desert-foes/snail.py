"""Snowgather: a snail that has no patience with small shells. It rolls itself bigger with fresh snow and whatever was lying in it: twigs, a red mitten, one boot."""
from snow import *
SK_='241a3a 41305c 6a5488 9880ac c8b0c8 eedce0'; SKIN=Mat(SK_,gloss=.3,bias=.03,pat=lambda l,q,n:l+(noise(q*[.5,.9,.9],1,3)-.5)*.22+.12*(noise(q,.55,9)>.70)); SOLE=Mat('5a3a56 8c607c c090a0 ecc4c0 ffeade',gloss=.25,bias=.05); YOLK=Mat('9c3a10 dc7a1c ffb93c ffe48a fffbe0',gloss=.4,bias=.18)
def psn(l,q,n):
    v=noise(q,.19,2); w=noise(q,.55,5); r=l*.86+.02+(v-.5)*.20+(w-.5)*.05; return r,[]
BALL=Mat('4a5e8a 7890b8 a8c0d8 d2e2ee f2f8fa ffffff',pat=psn,bias=.06); TWIG=Mat('20140f 3e2a1c 62452c 8a6642'); FIR=Mat('10261e 1e4430 35694a 5c9462 9cc480',bias=.05); MITT=Mat('4a0e18 86182a c4303a ea6450 ffa488',bias=.10); BOOT=Mat('1c1210 3c2618 664226 946a3e c49a64',gloss=.2,bias=.04)
def psh(l,q,n):
    a=np.arctan2(q[:,1],q[:,0]); r=np.hypot(q[:,0],q[:,1]); s=((a/(2*math.pi)-r/5.2)%1); return l-.34*(np.abs(s-.5)>.36),[]
SHELL=Mat('5a2438 8c3c4c c46a60 eca684 ffdcb0',gloss=.45,pat=psh,bias=.06)
P0=dict(x=0,s=1.,rot=0,sy=1.,ox=0,oy=0,bare=0,foot=[(24,0),(8,0),(-10,0),(-26,0)],fh=1.,neck=[(17,6),(23,13),(27,20)],eN=(6,13),eF=(3,12),eye='open',jaw=0,ball=None,hy=0,roll=0,hide=0,crumbs=0,tw=1,flat=1.)
def shellball(n,c,R,q):
    """the snowball with its finds. rot turns it on its axle"""
    F=n.at(c,rz(q['rot'])@rx(q['roll'])); g=n.grp(); F.ell((0,0,0),(R,R*q['sy'],R*.96),BALL,2,g); r=np.random.default_rng(4)
    for i in range(16): d=nrm(r.normal(0,1,3)); k=R*r.uniform(.30,.42); F.ell(d*(R-k*.62),k,BALL,3.5,g)
    if not q['tw']: return
    def on(a,b): a,b=math.radians(a),math.radians(b); return A(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))
    k=min(1.15,max(.7,R/24))
    # mitten
    d=on(118,34); M=F.at(d*(R*.98),aim(nrm(d*.75+A(-.35,.5,.35)),(0,0,1))); g=n.grp(); M.cone((0,-2,0),(0,2.4,0),3.4*k,3.4*k,WHITE,.4); M.ell((0,6.6*k,0),(4.6*k,5.2*k,2.7*k),MITT,.5,g); M.cone((3.4*k,4.8*k,0),(6.6*k,8.2*k,0),1.8*k,1.5*k,MITT,1,g)
    # twigs and a sprig of fir
    for a,b,L in((60,20,12),(196,30,11),(-70,38,10)): d=on(a,b); F.cone(d*R*.9,d*(R+L*k),1.2,.6,TWIG); u=nrm(np.cross(d,A(0,0,1))); F.cone(d*(R+L*.45*k),d*(R+L*.8*k)+u*4.2*k,.8,.45,TWIG)
    d=on(20,48); s=d*(R*.97); u=nrm(np.cross(d,A(.2,1,.3))); F.cone(s-u*2,s+u*13*k+d*2,.9,.5,TWIG); [F.cone(s+u*(1.5+i*2.3)*k,s+u*(4.6+i*2.3)*k+np.cross(d,u)*(4.6-i*.5)*z*k+d*1.3,.95,.4,FIR) for i in range(5) for z in(1,-1)]
    if R>27: # one boot, heel out
        d=on(-28,40); M=F.at(d*(R*.92),aim(d,(1,0,0))); g=n.grp(); M.cone((0,0,0),(0,8,0),4.0,3.6,BOOT,1,g); M.cone((-1,9.6,0),(7,9.8,0),3.6,3.0,BOOT,2,g); M.ring((0,1.6,0),(0,1,0),4.2,1.1,WHITE)
def snail(p):
    q=dict(P0); q.update(p); n=N(); W=n.at((q['x'],0,0)); R=22*q['s']
    if q['ball'] is not None: # shut, rolling
        shellball(W,A(q['ox'],R*q['sy']+q['oy'],0),R,q)
        if q['hide']<1: 
            a=q['ball']; d=pol(a,1); c=A(q['ox'],R*q['sy']+q['oy'],0)+d*(R-1.5); g=n.grp(); W.ell(c,(5,5,7),SKIN,1,g); [W.ell(c+d*3.6+A(0,1.4,4.2*z),2.9,YOLK) for z in(1,-1)]
        return n
    g=n.grp(); ft=[A(a,b+3.0*q['fh'],0) for a,b in q['foot']]; P=spline(ft,14); k=len(P)
    for i,p_ in enumerate(P): t=i/(k-1); w=11.5*math.sin(math.pi*min(1,.20+t*.98))**.6*(1 if t<.8 else 1-(t-.8)*3.4)+1.2; h=(3.4+3.8*math.sin(math.pi*min(1,.15+t*.95)))*q['fh']; W.ell(p_+A(0,h*.25,0),(5.6,h,w),SKIN,2.2,g)
    for i in range(k-1): t=i/(k-1); w=11*math.sin(math.pi*min(1,.20+t*.98))**.6*(1 if t<.8 else 1-(t-.8)*3.4)+1.6; W.box((P[i]+P[i+1])/2-A(0,3.0*q['fh']-.9,0),(2.6,.9,w+1.2),.8,SOLE,1.2,n.S.g+1 if i==0 else n.S.g)
    # neck and head
    N_=[A(a,b,0) for a,b in q['neck']]; n.S.g+=1; W.curve([ft[0]+A(-8,2,0)]+N_,8.4,6.0,SKIN,8,2.5,g); hd=N_[-1]; H=N(n.S,W.P(hd),ry(-q['hy'])); H.ell((2.0,.6,0),(7.6,6.6,7.2),SKIN,2,g); H.ell((7.0,-2.4,0),(3.4,3.6,5.6),SOLE,1.4)
    if q['jaw']: H.ell((9.4,-3.6,0),(1.8,1.2+q['jaw'],3.0),MOUTH)
    else: H.stamp((10.4,-2.4,0),(1,0,.1),['k..k','.kk.'],{'k':'4a2040'})
    for z in(1,-1): H.cone((7.6,-1.6,3.6*z),(12.0,-4.0,5.6*z),1.5,1.2,SKIN,.6)
    for z,e in((1,q['eN']),(-1,q['eF'])):
        o=A(2.6,5.2,3.6*z); t=A(e[0]+2,e[1]+4,(6.4+(e[2] if len(e)>2 else 0))*z); H.curve([o,(o+t)/2+A(-1.4,.6,.6*z),t],2.6,1.9,SKIN,6,.6); H.ell(t+A(.4,1.8,0),3.7,YOLK)
        if q['eye']=='shut': H.ell(t+A(.4,2.0,0),(3.9,3.9,3.9),SKIN); H.stamp(t+A(3.6,1.6,1.6*z),(.85,.1,.5*z),['kkk'],{'k':'160e22'},tol=4)
        else: H.stamp(t+A(3.6,1.9,1.6*z),(.85,.1,.5*z),{'open':['kk','kk'],'wide':['k'],'angry':['kk.','.kk']}[q['eye']],{'k':'160e22'},tol=4)
        if q['eye']=='angry': H.ell(t+A(.2,3.6,0),(4.0,2.0,3.9),SKIN,.5)
    # shell
    sc=A(-7+q['ox'],0,0)
    if q['bare']<1: shellball(W,sc+A(0,R*q['sy']*.96+4.5+q['oy'],0),R,q)
    else:
        c=sc+A(0,14.5+q['oy'],0); g=n.grp(); F=W.at(c,rz(q['rot']*.2)@rx(q['roll'])); F.ell((0,0,0),(10.6,10.4,6.4),SHELL,1.5,g); F.ell((0,0,2.6),(7.4,7.2,6.0),SHELL,1.2,g); F.ell((1,1,5.4),(4,4,4.4),SHELL,1.0,g)
        if q['crumbs']: r=np.random.default_rng(3); [W.ell((r.uniform(-34,16),2.6,r.uniform(-14,22)),r.uniform(2.4,5.4),BALL,1.5) for _ in range(9)]
    return n
C=dict(yaw=32,pitch=13,size=(224,150),foot=(104,20),zoom=1.0)
D=lambda yaw=32,**k:render(snail(k),**{**C,'yaw':yaw})
def rows():
    BF=[(24,0),(8,0),(-10,0),(-26,0)]
    def idle(s_,**k):
        k=dict(s=s_,**k)
        return [D(**k),D(**k,neck=[(17,6),(23.5,12.4),(28,19)],eN=(7,12),eF=(2,12.5),rot=3),D(**k,neck=[(17,6),(23.8,11.6),(29,17.6)],eN=(8,10.6),eF=(3,13.6),rot=1),D(**k,neck=[(17,6),(23.4,12.4),(27.6,19.4)],eN=(6,12.6),eF=(4,12),rot=-2)]
    wk=[D(foot=BF,rot=0),D(foot=[(33,0),(15,0),(-6,0),(-26,0)],neck=[(24,6),(31,11),(36,17)],eN=(7,12),eF=(4,11),rot=-5,ox=2),D(foot=[(33,0),(16,0),(-6,5),(-20,0)],neck=[(24,6),(30,13),(33,21)],ox=5,oy=2,rot=-1),D(foot=[(27,0),(11,0),(-11,1),(-24,0)],neck=[(20,6),(26,13),(30,20)],ox=1,rot=5)]
    big=dict(s=1.45,ox=-2)
    w1=[D(neck=[(15,6),(17,10),(17,14)],eN=(2,9),eF=(0,9),eye='angry',rot=8),D(ball=62,rot=30,ox=-7),D(ball=78,rot=44,ox=-12)]
    a1=[D(ball=30,rot=-25,ox=0),D(ball=-55,rot=-115,ox=10),D(ball=-145,rot=-205,ox=16),D(ball=-235,rot=-295,ox=12)]
    w2=[D(foot=[(16,13),(7,6),(-8,0),(-25,0)],neck=[(16,22),(22,30),(24,38)],ox=-9,oy=7,eye='angry',rot=16),D(foot=[(6,26),(2,14),(-6,4),(-22,0)],neck=[(10,34),(16,42),(18,50)],ox=-14,oy=12,eye='angry',jaw=1,rot=32)]
    a2=[D(foot=BF,neck=[(23,4),(31,5),(38,9)],ox=13,oy=-4,sy=.82,eye='angry',jaw=2,rot=-42,eN=(2,13),eF=(0,12)),D(foot=BF,neck=[(20,7),(27,12),(32,18)],ox=9,oy=6,sy=1.08,eye='shut',rot=-30),D(foot=BF,ox=4,oy=0,eye='open',rot=-12)]
    hit=[D(x=-7,neck=[(13,8),(14,16),(11,23)],eye='wide',rot=20,oy=3,eN=(-2,14),eF=(-4,12),jaw=2,foot=[(20,3),(6,0),(-12,0),(-28,0)])]
    st=[D(bare=1,crumbs=1,eye='wide',neck=[(17,8),(21,17),(22,26)]),D(bare=1,crumbs=1,eye='wide',rot=26,roll=8,neck=[(16,8),(17,16),(15,25)],eN=(1,14),eF=(6,11),jaw=1)]
    de=[D(bare=1,crumbs=1,eye='shut',neck=[(18,6),(24,9),(29,11)],eN=(8,6),eF=(5,6)),D(bare=1,crumbs=1,eye='shut',neck=[(18,4),(25,3.5),(31,3)],eN=(9,0),eF=(6,0),fh=.82,hy=14)]
    return [('Idle','middle size',idle(1.),'16 14 16 14'),('Walk','creeps, the ball nodding',wk,'12 10 12 10'),('Idle, small','just started out',[idle(.62)[0],idle(.62)[2]],'18 18'),('Idle, big','left alone too long',[idle(1.45,ox=-2)[0],idle(1.45,ox=-2)[2]],'22 22'),
        ('Grows','rolls up fresh snow',[D(ball=-20,rot=-60,s=.82,ox=2),D(ball=-150,rot=-190,s=1.2,ox=6),D(s=1.45,ox=-2,eye='wide')],'14 14 24'),
        ('Warning 1','tucks in and rocks back',w1,'12 10 26'),('Attack 1','rolls right over',a1,'5 5 5 5'),('Warning 2','rears up, ball held high',w2,'14 30'),('Attack 2','slams it down',a2,'4 22 16'),
        ('Hit','',hit,'28'),('Held in time','',[held(a2[0])],'hold'),('Staggered','snow knocked off, a very small shell',st,'16 16'),('Defeated','too ashamed to look up',de,'14 hold')]
NOTE="""## How it fights
- A snail that rolls itself a bigger shell out of snow. Left alone it grows (small, middle, big: `Idle, small`, `Idle`, `Idle, big`, and `Grows`).
- The attack rows are drawn at the middle size.
- **Roll (Attack 1):** tucks in and rocks back, then rolls over the hero. A bigger ball hits harder.
- **Slam (Attack 2):** rears up with the ball and drops it. Slow to lift again.
- **The opening:** break the snow. A tiny shell is left and it is soft until it can roll up new snow.
- Keep it from growing: hitting it often stops the next size.

## Effects it needs, on their own layer (for "Draw battle effects")
- Snow spray behind the ball while it rolls.
- A burst of snow where the slam lands.
- The ball breaking into chunks when the snow is knocked off.
"""
SEQ=[('Idle',0,None),('Walk',-.45,None),('Walk',-.45,None),('Grows',0,None),('Idle, big',0,None),('Warning 1',0,None),('Attack 1',-3.2,'guard',0),('Idle',2.2,None),('Warning 2',0,None),('Attack 2',-.6,'hit',2),('Idle',.5,None),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('snowgather','Snowgather','Snow foe. A snail that rolls itself a bigger shell. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(.88,.96,1.12),.6),seq=SEQ,fx=440)
