"""Coneback: a pine-wood pangolin whose scales have grown into an open pine cone. Walks on its hind legs with its claws folded, like a worried shopkeeper. Shuts tight and rolls."""
from wild import *
def psc(l,q,n):
    x=q[:,0]; r=l*.92-.06+(noise(q*[.25,1.,1],1,3)-.5)*.16+.10*(np.abs(q[:,1])<.7); return r,[((x>LT[0])&(np.abs(q[:,1])<2.6),TIP)]
LT=[7.9]
SM_=lambda l,q,n:(l*.92-.05,[((q[:,0]>3.4)&(np.abs(q[:,1])<1.6),TIP)])
SC=Mat('1c0c10 3a1a12 5c2e1a 84481f ad6c30 d29a50',pat=psc,bias=-.03); TIP=Mat('6a4424 a4733c d6a860 f4d694 fff0c4',bias=-.05); SM=Mat(SC.ramp,pat=SM_,bias=-.02); SKIN=fur('3a2420 664238 96695a c49880 e6c6a8',.07,bias=.03); BEL=fur('5a4034 8c6a54 bc9878 e0c4a0 f8e8c8',.07,bias=.02); CLAW=Mat('3a3028 6e5e4c a8957a dccdaa fff8e0',gloss=.25,bias=.05); PINE=Mat('0e2018 1a3a26 2f5c34 528444 86ac58 c0d480',bias=.06); NOSE=Mat('1a1012 38242a 5e4048')
P0=dict(hip=(0,24),a=48,bend=-20,neck=6,hp=-22,tail=(196,184,176,170),lift=16,fN=(3,0),fF=(-5,0),hN=(17,30),hF=(18,31),jaw=0,eye='open',ball=None,yawb=0,hy=0,legs=True,x=0,roll=0,ear=0)
def body(n,pts,rs,lift,belly=True,skip=0,far=-130):
    P=spline(pts,15); k=len(P); R=np.interp(np.linspace(0,1,k),np.linspace(0,1,len(rs)),rs); g=n.grp()
    for i in range(k-1): n.cone(P[i],P[i+1],R[i],R[i+1],SKIN,1.5,g)
    for i in range(skip,k-1):
        T=nrm(P[min(i+1,k-1)]-P[max(i-1,0)]); U=A(T[1],-T[0],0); w=R[i]*.86+1.6; l=7.0+R[i]*.46
        for f in((0,42,82,118) if i%2 else (21,62,101)):
            for s in(1,-1):
                if (f==0 and s<0) or -f*(s<0)<far: continue
                t=math.radians(f*s); N_=U*math.cos(t)+A(0,0,1)*math.sin(t); scale(n,P[i]+N_*(R[i]-.5),T,N_,l*(1 if f<110 else .8),w*(1 if f<110 else .8),lift+(4 if i%2 else 0),SC)
    if belly:
        for i in range(1,k-4): T=nrm(P[i+1]-P[i]); U=A(T[1],-T[0],0); n.ell(P[i]-U*R[i]*.30,(R[i]*.95,R[i]*.84,R[i]*.84),BEL,1.5,n.S.g+1 if i==1 else None,basis(T,(0,0,1)))
    return P,R
def head(h,q):
    g=h.grp(); h.ell((0,0,0),(6.4,5.8,5.8),SKIN,1.5,g); h.cone((3,-.8,0),(13.5,-3.2,0),4.3,1.8,SKIN,2.4,g); h.ell((14.6,-3.2,0),(1.6,1.4,1.7),NOSE); h.cone((2,-3.2,0),(10,-4.0,0),3.0,1.4,BEL,1.2)
    if q['jaw']: j=h.at((3.4,-3.6,0),rz(-q['jaw']-10)); j.cone((0,0,0),(8,.2,0),1.8,.9,BEL,.5); j.cone((1,1.1,0),(7,1.0,0),1.0,.5,MOUTH)
    for z in(1,-1): h.ell((-1.2,.2,5.6*z),(1.9,2.6-q['ear'],1.5),BEL if z>0 else SKIN)
    for i in range(3):
        for f in((0,48,-48) if i%2 else (24,-24,66,-66)): t=math.radians(f); U=A(.2-.2*i,math.cos(t),math.sin(t)); scale(h,A(1.6-i*2.7,.4,0)+U*A(1,5.3,5.3),(-1,0,0),U,5.2,4.4,q['lift']*.7+4,SM)
    for z in(1,-1):
        E={'open':['.kk','.kw'],'shut':['...','kkk'],'angry':['kk.','.kw'],'wide':['www','wkw','www']}[q['eye']]; h.stamp((5.2,1.6,4.3*z),(.65,.2,.8*z),E,{'k':'1c1014','w':'fff4dc'},tol=3.5)
def sprig(n,p,d,k=1.):
    r=np.random.default_rng(5)
    for i in range(12): a=nrm(nrm(d)+r.normal(0,.42,3)); n.cone(p,p+a*(8.5+r.uniform(-1.5,2.5))*k,.85,.35,PINE)
    n.ell(p,1.9,SC)
def cone(p):
    q=dict(P0); q.update(p); n=N(); x=q['x']; T_=q['tail']; W=n.at((x,0,0),rx(q['roll']))
    if q['ball'] is not None:
        r0=q['ball']; o=A(q['hip'][0],q['hip'][1],0); sq=q.get('sq',1.); B=W.at(o,np.diag([1/sq**.5,sq,1.])@rz(-r0)) if sq!=1 else W.at(o,rz(-r0)); g=n.grp(); B.ell((0,0,0),(14.5,14.5,14),SC)
        for k,(z,cnt) in enumerate(((-13,5),(-9,8),(-3,10),(3.4,10),(9.4,8),(13.2,5))):
            rr=math.sqrt(max(14.6**2-z*z*1.02,9)); 
            for i in range(cnt): t=2*math.pi*(i+(k%2)*.5)/cnt; U=nrm(A(math.cos(t)*rr,math.sin(t)*rr,z)); T=A(math.sin(t),-math.cos(t),0); scale(B,U*14.0-T*4,T,U,11.5,8.6*(1 if abs(z)<10 else .8),q['lift'],SC)
        sprig(B,A(-5,14.5,3),A(-.9,.75,.2),.9); return n
    h0=A(*q['hip'],0); a,b=q['a'],q['bend']; tr=walk(h0,[(a,9),(a+b*.5,9),(a+b,8)]); tl=walk(h0,[(t,11.5) for t in T_]); pts=tr[::-1]+tl[1:]; P,R=body(W,pts,[6.4,8.6,10.2,10.4,8.6,6.6,4.8,2.8],q['lift'],skip=0)
    T=nrm(P[-1]-P[-2]); sprig(W,P[-1]+T*1.5,T+A(0,.25,0))
    sh=tr[-1]; hd=sh+pol(a+b+q['neck'],10.5,0); W.cone(sh,hd,6.2,4.6,SKIN,2); hh=N(n.S,W.P(hd),ry(-q['hy'])@rz(q['hp'])); head(hh,q)
    for z,f in((1,q['fN']),(-1,q['fF'])):
        rt=h0+A(1,-2.5,6.0*z); ft=A(q['hip'][0]*.0+f[0],f[1]+3.2,8.2*z); bend=f[2] if len(f)>2 else 0; g=n.grp(); W.ell(rt+A(1,-1,1.0*z),(7.6,8.4,5.0),SKIN,2,g); j,e=limb(W,rt,ft,9.5,9.5,(1,.2,.2*z),(6.0,4.6,3.6),SKIN,2,g); F=W.at(e,rz(-bend)); F.ell((2.4,-1.0,0),(5.4,2.6,3.6),SKIN,1,g)
        [F.cone((5.6,-1.0,k*2.1),(10.0,-2.4,k*2.7),1.35,.5,CLAW,.2) for k in(-1,0,1)]
    for z,f in((1,q['hN']),(-1,q['hF'])):
        s=tr[2]*.55+tr[3]*.45+A(0,-1,5.6*z); w=A(f[0],f[1],(f[2] if len(f)>2 else 4.6)*z)+A(0,0,0); d=f[3:6] if len(f)>5 else (.8,-.9,-.25*z); j,e=limb(W,s,w,9.5,9.5,(-.5,-1,.5*z),(3.9,3.1,2.8),SKIN,1.4); d=nrm(A(*d)); W.ell(e+d*1.2,2.9,SKIN); X=basis(d,(0,1,.4)); 
        for k in(-1,0,1): o=e+d*2+X[:,1]*k*1.9; W.curve([o,o+d*4.4+X[:,2]*1.3+X[:,1]*k*.4,o+d*8.6-X[:,2]*.9+X[:,1]*k*.6],1.35,.45,CLAW,5,.3)
    return n
C=dict(yaw=34,pitch=11,size=(176,128),foot=(86,18),zoom=1.12)
D=lambda yaw=34,**k:render(cone(k),**{**C,'yaw':yaw})
def rows():
    idle=[D(),D(hip=(0,23.4),hN=(17,29),hF=(18,30.6),hp=-24),D(hip=(0,23),a=47,hN=(17.8,28.4),hF=(17.2,30.8),hp=-26,lift=20,tail=(197,186,178,172)),D(hip=(0,23.4),hN=(16.2,29.6),hF=(18.6,29.2),hp=-18,hy=18)]
    wk=[D(fN=(9,0),fF=(-8,1,20),a=42,hip=(0,22.6),hN=(18,27),hF=(19,28),roll=3,tail=(194,186,180,176)),D(fN=(1,0),fF=(0,6,30),a=44,hip=(0,24.4),hN=(18,29),hF=(19,30),tail=(198,184,174,166)),D(fN=(-8,1,20),fF=(9,0),a=42,hip=(0,22.6),hN=(18,27),hF=(19,28),roll=-3,tail=(194,186,180,176)),D(fN=(0,6,30),fF=(1,0),a=44,hip=(0,24.4),hN=(18,29),hF=(19,30),tail=(192,180,172,166))]
    w1=[D(a=58,hip=(-1,23.6),hp=-16,tail=(186,166,150,140),lift=26,eye='angry',hN=(18,36),hF=(19,37)),D(yaw=-24,a=52,hip=(-2,22),hp=-20,tail=(170,140,118,104),lift=32,eye='angry',fN=(6,0),fF=(-5,0),hN=(17,32),hF=(17,32)),D(yaw=-28,a=54,hip=(-2,21.6),hp=-20,tail=(162,130,108,94),lift=36,eye='angry',fN=(6,0),fF=(-5,0),hN=(17,33),hF=(17,33))]
    a1=[D(yaw=-84,a=46,hip=(4,23),hp=-24,tail=(182,172,160,150),lift=26,eye='shut',fN=(5,0),fF=(-4,3,20),hN=(16,30),hF=(16,30)),D(yaw=-150,a=26,hip=(-8,20),hp=-20,tail=(192,186,184,186),lift=40,eye='shut',fN=(4,0),fF=(-14,0),hN=(16,16),hF=(16,16),bend=-14),D(yaw=-150,a=27,hip=(-8,20.6),hp=-20,tail=(190,184,180,178),lift=24,eye='shut',fN=(4,0),fF=(-14,0),hN=(16,18),hF=(16,18),bend=-14),D(yaw=-60,a=42,hip=(0,23),hp=-22,tail=(200,190,180,172),fN=(4,0),fF=(-4,3,20))]
    w2=[D(a=30,bend=-46,hip=(0,24.5),neck=-20,hp=-52,tail=(178,214,264,325),hN=(15,16),hF=(16,16),eye='shut',lift=10),D(ball=-30,hip=(-2,19),sq=.86,lift=8),D(ball=-55,hip=(-5,18.4),sq=.82,lift=6)]
    a2=[D(ball=r,hip=(x,h),lift=5) for r,x,h in((20,0,21),(80,3,24),(140,3,27),(200,0,23))]
    un=[D(ball=250,hip=(2,20),sq=.9,lift=18),D(a=24,bend=-40,hip=(0,18),neck=-6,hp=-34,tail=(196,196,196,192),hN=(19,6),hF=(20,6),lift=30,eye='shut'),D(a=40,hip=(0,22),hN=(18,24),hF=(19,25),lift=20)]
    gd=[D(a=32,bend=-54,hip=(-2,24.5),neck=-26,hp=-60,tail=(180,224,278,340),hN=(13,15),hF=(14,15),eye='shut',lift=8),D(ball=-10,hip=(-2,20),sq=.94,lift=3)]
    hit=[D(a=72,bend=26,hip=(-6,24),neck=20,hp=24,jaw=26,eye='shut',lift=46,tail=(214,206,198,190),hN=(12,48,9,.5,.8,.3),hF=(16,50,9,.5,.8,-.3),fN=(4,3,-20),fF=(-6,0),ear=.8,roll=6)]
    st=[D(a=30,bend=-16,hip=(0,20),hp=-40,neck=-16,jaw=10,eye='shut',lift=52,hN=(21,8,8),hF=(22,8,8),tail=(204,198,190,184),roll=4),D(a=27,bend=-16,hip=(0,19.4),hp=-34,neck=-18,hy=18,jaw=14,eye='shut',lift=48,hN=(21,7.4,8),hF=(22,7.4,8),tail=(206,202,194,188),roll=-3)]
    de=[D(a=36,bend=-30,hip=(-2,17),hp=-30,neck=-10,eye='shut',lift=40,hN=(17,12,8),hF=(18,12,8),fN=(8,1,-10),fF=(4,0),tail=(200,192,184,180)),D(a=62,bend=-34,hip=(-5,11),hp=-40,neck=-30,eye='shut',lift=26,fN=(12,1.5,-34),fF=(13,1.5,-34),hN=(10,13),hF=(11,14),tail=(186,180,176,170)),D(a=58,bend=-44,hip=(-5,10.4),hp=-34,neck=-26,hy=24,eye='open',lift=14,fN=(12,1.5,-34),fF=(13,1.5,-34),hN=(11,12),hF=(12,13),tail=(184,170,120,60))]
    return [('Idle','wrings its claws',idle,'14 14 14 14'),('Walk','waddles upright',wk,'8 8 8 8'),('Warning 1','scales rise, back turned',w1,'8 8 12'),('Attack 1','spins and slaps its tail down',a1,'4 5 16 8'),('Warning 2','tucks itself in',w2,'8 8 12'),('Attack 2','rolls (repeat as needed)',a2,'4 4 4 4'),('Unroll','',un,'5 8 8'),('Shut','guards from every side',gd,'5 hold'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','stuck open, soft underneath',st,'14 14'),('Defeated','sits down and hides behind its tail',de,'8 10 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]][:int(sys.argv[2]) if len(sys.argv)>2 else 99],z=2,cols=6)
    else: sheet.go('coneback','Coneback','Forest foe. Shuts tight, rolls, and is soft only when its scales stick open. # drawings.',rows(),C,rough='',move=-1.2,fx=470,bg=('bgstrand',(.80,.98,.80),.8))
