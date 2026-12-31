"""Falsetwig: a mantis as tall as a hazel sapling that stands among saplings and waits to be walked past. Bark limbs, leaf wings, two catkins for feelers."""
from wild import *
def pbk(l,q,n): r=l+(noise(q*[1.4,.35,1.4],1,3)-.5)*.26-.13*(np.abs(((q[:,1]*.16+noise(q,.3,2)*.5)%1)-.5)>.44); return r,[((noise(q,.42,14)>.80),LICH)]
BARK=Mat('17100e 33241c 574030 7e6246 aa8c66 d8c098',pat=pbk,bias=.0); LICH=Mat('46563c 76886a a8b894 d6dcc0',bias=.04); INNER=Mat('5a1c1e 98343a d05e50 f49a78 ffd0ac',bias=.04)
def plf(l,q,n):
    v=np.abs(q[:,1])<.55; s=np.abs(((q[:,0]*.22-np.abs(q[:,1])*.20)%1)-.5)>.42; e=(noise(q,.5,7)>.76); return l+.10*(q[:,1]>0)-.15*s,[(v,VEIN),(e&~v,TAN)]
LEAF=Mat('14240f 28431a 45682a 6c923a 9cba52 d4dc88',pat=plf,bias=.02); VEIN=Mat('4a5a20 8a9a44 c8cc7c eef0b8',bias=.05); TAN=Mat('4a2c12 7e5220 b88434 e4bc5c',bias=.03); BUD=Mat('3a4a18 6a8030 a4b850 dce48c',bias=.08); CAT=Mat('5e4a14 94782a ccaa48 f0da80 fff4bc',bias=.08); EYEG=Mat('2a5a3a 5c9c5c a8d884 e8f8b8 ffffff',gloss=.5,bias=.12)
P0=dict(x=0,hip=(0,40),ab=(204,196,186),th=(74,84),hp=-10,hy=0,aN=None,aF=None,claw=(0,0),wing=0,legs=None,mouth=0,eye='open',ant=0,roll=0,spread=1.,sway=0,knee=.62)
THORN=Mat('6a4a30 b08c5c e8d09c fff6d4',bias=.12); BLADE=Mat('3a2416 6e4a2a a87a44 dcb478 fce8b8',bias=.06,gloss=.2)
class BigN(N):
    """the same frame with every part drawn k times larger"""
    def __init__(s,n,k): N.__init__(s,n.S,n.o,n.R); s.k=k
    def P(s,q): return s.o+s.R@(np.asarray(q,float)*s.k)
    def cone(s,a,b,r1,r2,m,k=0,g=None): return N.cone(s,a,b,r1*s.k,r2*s.k,m,k,g)
    def ell(s,c,r,m,k=0,g=None,R=I3): r=(r,r,r) if np.isscalar(r) else r; return N.ell(s,c,tuple(x*s.k for x in r),m,k,g,R)
def leaf(n,c,d,U,l,w,m=LEAF,bend=0,g=None):
    F=n.at(c,basis(d,U)); F.plate((0,0,0),I3,[(0,-.5),(l*.18,-w*.55),(l*.45,-w*.78),(l*.75,-w*.5),(l,0),(l*.75,w*.5),(l*.45,w*.78),(l*.18,w*.55),(0,.5)],.22,.35,m,0,g); return F
def arm(n,sh,z,up,fo,cl,m=BARK):
    """grabbing arm: long coxa, thorned upper, folding blade. up, fo, cl are angles"""
    a=sh; b=a+pol(up,15,2.2*z); c=b+pol(fo,23,1.5*z); d=c+pol(cl,22,0); g=n.grp(); n.cone(a,b,2.4,2.0,m,.6,g); g=n.grp(); n.cone(b,b*.55+c*.45,2.6,3.7,m,.8,g); n.cone(b*.55+c*.45,c,3.7,2.2,m,.8,g); V=nrm(c-b); Nn=nrm(np.cross(V,A(0,0,1)))
    if np.dot(Nn,d-c)<0: Nn=-Nn
    for i in range(5): p=b+V*(4.5+i*3.6)+Nn*2.0; n.cone(p,p+Nn*4.6+V*1.4,1.0,.25,THORN)
    n.cone(b+V*5+A(0,0,2.5*z)+Nn*.6,b+V*17+A(0,0,2.0*z)+Nn*.6,1.7,.9,INNER)
    s_=1 if np.cross(d-c,V)[2]<0 else -1; n.curve([c,c+(d-c)*.5+nrm(np.cross(d-c,A(0,0,1)))*2.4*s_,d],2.3,.35,BLADE,7,.4); n.ell(c,2.5,m)
    leaf(n,c-V*1.5+A(0,0,1.4*z),nrm(V*.7-Nn*.8+A(0,0,.3*z)),A(0,0,z),10,6.5); return d
def mantis(p):
    q=dict(P0); q.update(p); n=N(); W=n.at((q['x'],0,0),rx(q['roll'])); h0=A(q['hip'][0],q['hip'][1],0); t1,t2=q['th']; m1=h0+pol(t1,17); m2=m1+pol(t2,19); g=n.grp()
    W.ell(h0,(6.6,4.6,4.4),BARK,2,g); W.curve([h0,m1+A(-.6,0,0),m2],3.5,2.8,BARK,9,1,g)
    for i,(t,z,a) in enumerate(((.24,1,30),(.46,-1,150),(.72,1,20))): b=h0*(1-t)+m2*t; W.cone(b,b+pol(a,4.6,2.4*z),1.3,.8,BARK,.8); leaf(W,b+pol(a,4.6,2.4*z),nrm(pol(a+q['sway'],1,.5*z)),A(0,.45,1.*z),8.5+i,6,LEAF)
    # abdomen, a swollen twig with rings and a leaf shoot
    P=[h0]; [P.append(P[-1]+pol(a,10.5)) for a in q['ab']]; g=n.grp(); S=spline(P,12); rs=np.interp(np.linspace(0,1,13),[0,.35,.75,1],[3.8,6.0,4.6,1.8]); W.chain(S,list(rs),BARK,1.2,g); [W.ring(S[i],S[i+1]-S[i-1],rs[i]+.05,.7,BARK,1,x=(0,0,1)) for i in(2,4,6,8,10)]
    dT=nrm(S[-1]-S[-2]); [leaf(W,S[-1],nrm(rot2(dT,a)+A(0,0,b)),A(0,.5,.8),l,l*.62,m) for a,b,l,m in((-28,.3,13,LEAF),(26,.2,11,LEAF),(0,-.4,9,BUD))]
    # leaf wings lie on the back, or open
    w=q['wing']; bA=nrm(P[2]-P[0]); up=nrm(A(-bA[1],bA[0],0)); up=up if up[1]>0 else -up
    for z in(-1,1):
        for k in range(2):
            d=nrm(bA*(1-.35*w)+up*(.14+w*(.62+.5*k))+A(0,0,z*(.10+w*(.55-.1*k)))); U=nrm(up*(1-.4*w)+A(0,0,z*(.75+.4*w))-bA*w*.3*(1-k)); leaf(W,h0+up*3.6+A(3-k*4,0,2.0*z),d,U,(34 if k==0 else 27)*(1+.2*w),14 if k==0 else 12,LEAF)
    # four walking legs, jointed twigs
    for i in range(2):
        for z in(1,-1):
            f=(q['legs'] or {}).get((i,z),(0,0)); fx,lift=f[0],f[1]; sp=q['spread']; x0=(31,-31)[i]*sp; ft=A(q['hip'][0]*.35+x0+fx+(z<0)*(-3 if i else 5)*sp,lift+.9,((17,19)[i]*sp+(1-sp)*3)*z); rt=h0+A(3-i*5,-2,3.4*z); W.cone(h0+A(3-i*5,0,0),rt,2.4,1.8,BARK,.6); e=ft; o=nrm(ft*A(1,0,1)-rt*A(1,0,1)+A(.01,0,.01*z)); up=q['knee']+(f[2] if len(f)>2 else 0); j=rt+nrm(o*(.25+.75*sp)+A(0,up*sp-(1-sp)*1.2,0))*(17+9*sp); g=n.grp(); W.cone(rt,j,2.1,1.5,BARK,.5,g); W.cone(j,e,1.5,.8,BARK,.5,g); W.ell(j,2.1,BARK,.5,g); W.cone(e,e+A(3.4*(1-1.4*i),-.3,1.2*z),.85,.5,BARK)
            if (i,z) in((0,1),(1,1)): leaf(W,j,nrm(A(.4-.9*i,.9,.4*z)),A(0,.4,.9*z),7.5,5.4,LEAF)
    # arms
    for z,a,df in((-1,q['aF'],(-56,44,-116)),(1,q['aN'],(-66,34,-128))): arm(W,m2+A(-.4,-3,2.6*z),z,*(a or df))
    # triangular head
    hd=m2+pol(t2-14,4.6); W.cone(m2,hd,2.0,1.6,BARK,.8); h=N(n.S,W.P(hd),ry(-q['hy'])@rz(q['hp'])); g=h.grp(); h=BigN(h,1.28); h.ell((1.4,1.0,0),(4.0,4.0,5.8),BARK,1.2,g); h.cone((2.4,-.4,0),(5.4,-5.4,0),3.2,1.2,BARK,1.6,g); h.cone((0,4.2,0),(-1.6,8.4,0),1.7,.5,BARK,.8,g)
    for z in(1,-1):
        h.ell((2.3,2.8,5.6*z),(3.0,3.8,2.9),EYEG if q['eye']!='shut' else BARK); 
        if q['eye']!='shut': h.stamp((4.4,3.2,7.0*z),(.65,.1,.75*z),['kk','kk'] if q['eye']=='open' else ['k'] if q['eye']=='wide' else ['kkk','.kk'],{'k':'102014'},tol=4)
        a=q['ant']; h.curve([(3.4,5.0,2.0*z),(8+a*2,12-a*2,4.5*z),(12+a*4,15-a*9,7*z)],.75,.55,BARK,6,.2); e=A(12+a*4,15-a*9,7*z); h.chain([e,e+A(1.6,-3.4,.4*z),e+A(1.8,-7.6,.6*z)],[1.3,1.7,1.0],CAT,.3)
        if q['mouth']: h.cone((5.0,-5.2,1.0*z),(6.8,-7.6,2.6*z),.9,.4,INNER)
    h.stamp((5.6,-3.6,0),(1,-.1,0),['kk'],{'k':'1a0e10'})
    return n
C=dict(yaw=34,pitch=11,size=(216,172),foot=(98,18),zoom=1.0)
D=lambda yaw=34,**k:render(mantis(k),**{**C,'yaw':yaw})
def rows():
    idle=[D(),D(sway=6,hip=(0,39.6),th=(75,87),hp=-8,ant=.1),D(sway=10,hip=(0,39.2),th=(76,90),hp=-6,ant=.2,hy=18),D(sway=5,hip=(0,39.6),th=(75,86),hp=-9,ant=.1)]
    hide=[D(hip=(0,48),spread=.10,th=(91,87),ab=(126,118,104),aN=(70,84,116),aF=(104,96,66),wing=.75,eye='shut',ant=.6),D(hip=(0,48),spread=.10,th=(93,91),ab=(128,120,106),aN=(72,88,120),aF=(106,100,70),wing=.75,eye='shut',ant=.5,sway=10),D(hip=(0,46),spread=.25,th=(84,80),ab=(140,132,120),aN=(20,64,60),aF=(40,80,50),wing=.6,eye='wide')]
    wk=[D(x=0,hip=(0,39),legs={(0,1):(9,0),(1,-1):(9,0),(0,-1):(-7,0),(1,1):(-7,0)},th=(70,80)),D(hip=(1,40),legs={(0,1):(2,0),(1,-1):(2,0),(0,-1):(2,8),(1,1):(2,8)},th=(74,86),sway=8),D(hip=(0,39),legs={(0,1):(-7,0),(1,-1):(-7,0),(0,-1):(9,0),(1,1):(9,0)},th=(70,80)),D(hip=(1,40),legs={(0,1):(2,8),(1,-1):(2,8),(0,-1):(2,0),(1,1):(2,0)},th=(74,86),sway=-8)]
    w1=[D(hip=(-3,38),th=(82,98),aN=(-40,70,-60),aF=(-34,76,-50),eye='angry',wing=.2),D(hip=(-6,37),th=(92,112),aN=(4,66,-40),aF=(12,76,-20),eye='angry',wing=.45,hp=-20,ab=(200,190,176)),D(hip=(-7,36.4),th=(94,116),aN=(8,70,-34),aF=(16,82,-14),eye='angry',wing=.55,hp=-24,ab=(198,188,172))]
    a1=[D(x=4,hip=(5,34),th=(46,40),aN=(4,30,-10),aF=(8,40,0),eye='angry',hp=-4,wing=.5,ab=(196,188,180)),D(x=8,hip=(9,30),th=(32,20),aN=(-20,-14,-30),aF=(-14,-4,-20),eye='angry',hp=4,wing=.3,legs={(1,1):(-6,0),(1,-1):(-6,0)}),D(x=7,hip=(8,31),th=(36,28),aN=(-30,20,-150),aF=(-24,28,-140),eye='angry',hp=-4,wing=.1,legs={(1,1):(-6,0),(1,-1):(-6,0)}),D(x=3,hip=(3,36),th=(60,66),aN=(-54,40,-126),aF=(-48,48,-116),eye='open')]
    w2=[D(hip=(-3,40),th=(84,96),aN=(-20,50,-40),aF=(-10,60,-30),wing=.8,eye='wide',mouth=1,ab=(190,178,164)),D(hip=(-5,42),th=(90,104),aN=(-8,56,-20),aF=(24,76,6),wing=1.15,eye='wide',mouth=1,ab=(182,166,150),knee=.8),D(hip=(-5,42.6),th=(91,106),aN=(-6,60,-14),aF=(28,80,12),wing=1.25,eye='wide',mouth=1,ab=(180,162,146),knee=.8)]
    a2=[D(x=2,hip=(2,58),th=(66,68),aN=(10,60,10),aF=(20,70,20),wing=1.4,eye='angry',mouth=1,legs={(0,1):(-4,26),(0,-1):(-4,26),(1,1):(4,18),(1,-1):(4,18)},ab=(200,196,190)),D(x=12,hip=(14,46),th=(24,10),aN=(-30,-40,-60),aF=(-24,-30,-50),wing=1.0,eye='angry',mouth=1,hp=-6,legs={(0,1):(-2,14),(0,-1):(-2,16),(1,1):(-8,20),(1,-1):(-8,22)},ab=(190,184,180)),D(x=12,hip=(12,30),th=(30,8),aN=(-34,-30,-70),aF=(-28,-20,-60),wing=.7,eye='angry',mouth=1,hp=-14,knee=1.0),D(x=6,hip=(4,33),th=(56,60),aN=(-54,30,-126),aF=(-48,40,-116),wing=.3)]
    hit=[D(x=-6,hip=(-6,40),th=(104,126),aN=(20,50,-20),aF=(60,100,40),wing=.9,eye='wide',mouth=1,hp=30,ab=(214,218,210),legs={(0,1):(6,14),(0,-1):(2,8)},roll=5,ant=-1)]
    st=[D(hip=(0,26),th=(52,38),aN=(-60,-40,-84),aF=(-54,-32,-74),eye='shut',hp=-40,ant=-.8,ab=(200,206,204),knee=1.1,roll=5,wing=.35),D(hip=(0,25),th=(48,32),aN=(-60,-44,-94),aF=(-54,-36,-84),eye='shut',hp=-34,ant=-1,ab=(202,208,206),knee=1.1,roll=-4,wing=.3)]
    de=[D(hip=(0,24),th=(60,54),aN=(-50,-30,-80),aF=(-44,-20,-70),eye='shut',hp=-30,knee=1.0,wing=.4),D(hip=(0,9),th=(22,8),aN=(-24,0,-10),aF=(-18,8,0),eye='shut',hp=-8,knee=.9,ab=(184,180,178),wing=.1,ant=-.6),D(hip=(0,7),th=(10,4),aN=(-14,2,4),aF=(-6,8,8),eye='shut',hp=0,knee=.25,ab=(180,178,176),wing=.05,ant=-.9)]
    return [('Idle','sways like a sapling',idle,'18 14 18 14'),('Hidden','stands among real saplings, then unfolds',hide,'30 30 8'),('Walk','one careful step at a time',wk,'10 10 10 10'),('Warning 1','rears back',w1,'8 8 16'),('Attack 1','snatch, very fast',a1,'2 14 10 10'),('Warning 2','opens its leaves',w2,'8 10 14'),('Attack 2','leaps and lands with both arms',a2,'8 5 16 10'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','',st,'14 14'),('Defeated','pretends to be a fallen branch',de,'8 10 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=6)
    else: sheet.go('falsetwig','Falsetwig','Forest foe. Hides as a sapling and snatches faster than anything else. # drawings.',rows(),C,rough='',move=-.8,fx=470,bg=('bgstrand',(.80,.98,.80),.8))
