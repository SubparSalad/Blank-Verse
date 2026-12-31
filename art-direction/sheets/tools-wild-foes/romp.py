"""Marsh Romp: three otters who fight as one. They swing each other like a flail, stand on each other's shoulders and fall over on purpose, and rest holding paws."""
from wild import *
def wet(l,q,n): return l+(noise(q*[.5,1.6,1.6],.42,3)-.5)*.30,[]
COATS={'big':(Mat('120c0c 2c1c18 4c3226 74503a a47c5a d4b48c',pat=wet,gloss=.22),Mat('5a4a3c 98846a ccb894 ecdfc0 fffaea',bias=.0)),'mid':(Mat('200e0a 4a2214 7c3c1e ac602e d8925a f4c894',pat=wet,gloss=.22),Mat('6a4e38 a88a64 dcc498 f6e8c8 fffdf2',bias=.0)),'small':(Mat('14161c 2a2e38 484e58 6c7278 989c9c ccccc4',pat=wet,gloss=.22),Mat('6a6058 a69c8c d6cebc f2ecdc ffffff',bias=.0))}
NOSE=Mat('0c080c 241a20 4a3c44 9a8a92',gloss=.6); PAW=Mat('1c1416 3c2c2c 64504a 947c6e'); WEED=Mat('1c300c 3a5a14 64861e 98b832 d0e468',pat=lambda l,q,n:(l+(noise(q,.9,5)-.5)*.5,[]),bias=.06); MOU=Mat('4a0e16 8a2430 c85054 f09a90'); WHI=Mat('b0a898 e8e2d2 ffffff',bias=.2); TOOTH=Mat('c8bc9c f4ecd4 ffffff',bias=.2)
def otter(n,k,o=(0,0,0),yaw=0,tilt=0,roll=0,hip=(0,13),sp=(84,88),head=(0,0),hN=None,hF=None,fN=None,fF=None,tail=(200,190,180),eye='open',jaw=0,whisk=True,seg=13.,tz=0,neck=0,local=None):
    """hip in the otter's own plane, sp = angles of two back segments, head=(nod, turn). hN.. fF are points in the shared space; local=True reads them in the otter's own"""
    S={'big':1.16,'mid':1.0,'small':.84}[k]; F,B=COATS[k]; W=SN(n.S,n.P(o),n.R@ry(yaw)@rz(tilt)@rx(roll),S); inv=lambda p:None if p is None else (A(*p) if local else W.inv(n.P(p)))
    h0=A(hip[0],hip[1],0); m=h0+pol(sp[0],seg); c=m+pol(sp[1],seg); nk=c+pol(sp[1]+neck,8.4); pts=spline([h0,m,c,nk],9); rs=np.interp(np.linspace(0,1,10),[0,.25,.55,.8,1],[7.8,8.2,7.2,5.8,5.4]); g=W.grp(); W.chain(pts,list(rs),F,1.5,g)
    # pale throat and belly on the front side
    for i in range(1,9):
        T=nrm(pts[i+1]-pts[i-1] if i<9 else pts[i]-pts[i-1]); U=A(T[1],-T[0],0); W.cone(pts[i]+U*rs[i]*.34,pts[min(i+1,9)]+U*rs[min(i+1,9)]*.34,rs[i]*.76,rs[min(i+1,9)]*.76,B,.5)
    # tail: thick at the root, flat at the end
    P=[h0-pol(sp[0],4)]; 
    for i,a in enumerate(tail): P.append(P[-1]+pol(a,10.5,tz*(i+1)))
    W.curve(P,5.4,1.3,F,10,1.2)
    # head: broad and flat, wide muzzle
    H=W.at(nk+pol(sp[1]+neck,3.6),ry(-head[1])@rz(head[0])); H=SN(H.S,H.o,H.R,S*1.3); g=H.grp(); H.ell((1,1.6,0),(7.0,5.6,6.6),F,1.5,g); H.ell((5.2,.4,0),(4.6,3.6,4.8),F,1.4,g); H.ell((7.6,-1.0,2.0),(3.0,2.5,2.7),B,.8); H.ell((7.6,-1.0,-2.0),(3.0,2.5,2.7),B,.8); H.ell((10.2,1.0,0),(1.7,1.4,2.1),NOSE)
    d=H.at((3,-2.2,0),rz(-jaw)); d.cone((0,-.6,0),(5.6,-.8,0),3.4,2.2,B,.6)
    if jaw>8: d.ell((4.4,1.1,0),(3.4,.8,2.2),MOU,.3); [H.cone((9.0,-2.6,z),(9.2,-4.6,z),.7,.25,TOOTH) for z in(1.2,-1.2)]
    for z in(1,-1):
        H.ell((-2.4,4.8,5.0*z),(1.7,1.9,1.2),F,.3); H.stamp((6.0,3.4,4.4*z),(.6,.35,.72*z),{'open':['.w','kk','kk'],'shut':['...','kkk'],'angry':['bb.','kkb','kk.'],'wide':['www','wkw','www'],'dizzy':['k.k','.k.','k.k']}[eye],{'k':'0c080c','w':'fffaf0','b':'1a0e0c'},tol=3)
        if whisk: H.curve([(8.2,-.8,4.0*z),(8.0,-1.4,7.6*z),(6.4,-3.0,10.6*z)],.32,.2,WHI,4,.1); H.curve([(8.0,-1.8,3.8*z),(7.2,-3.4,7.0*z)],.3,.2,WHI,3,.1)
    if k=='big':
        for i,(a,b_,z,r) in enumerate(((-1,6.6,0,4.2),(-4,5.4,3,3.4),(-4,5.4,-3.2,3.4),(2.4,6.6,2.6,2.8),(2.2,6.6,-2.8,2.8),(-6.6,2.4,.6,3.0))): H.ell((a,b_,z),(r,r*.55,r),WEED,.6)
        for z in(-2.6,3.6): H.curve([(-5,3.4,z),(-8,-1,z*1.3),(-8.4,-6.4,z*1.4)],1.1,.6,WEED,5,.3)
    # limbs, short, with webbed paws
    out={}
    for nm,z,rt,t,df in(('hN',1,c-pol(sp[1],1.5),hN,None),('hF',-1,c-pol(sp[1],1.5),hF,None),('fN',1,h0,fN,None),('fF',-1,h0,fF,None)):
        arm_=nm[0]=='h'; r0=rt+A(0,0,(4.6 if arm_ else 4.2)*z); U=pol(sp[1]-90,1)
        t=inv(t)
        if t is None: t=(r0+U*9+pol(sp[1],-7)+A(0,0,1*z)) if arm_ else A(h0[0]+3.5,1.6,5.4*z)
        l=9.6 if arm_ else 9.4; pole=A(-.6,-.8,.5*z) if arm_ else A(1,.3,.3*z); j,e=ik(r0,t,l,l,pole); g=W.grp(); W.cone(r0,j,4.0 if arm_ else 5.0,2.7,F,1.4,g); W.cone(j,e,2.7,2.2,F,1.2,g); v=nrm(e-j) if arm_ else nrm(A(1,-.05,.1*z) if abs(e[1])<6 and abs(tilt)<20 and local is None and roll==0 else nrm(e-j)+A(.5,0,0)); L=5.6 if arm_ else 9.0
        W.cone(e,e+v*L*.6,2.6,3.2 if not arm_ else 2.8,PAW,.6); sd=nrm(np.cross(v,A(0,1,.01)))
        for a in(-.5,0,.5): W.cone(e+v*L*.5,e+v*L+sd*a*L*.8,1.6,.9,PAW,.4)
        out[nm]=W.P(e+v*2)
    out['chest']=W.P(c); out['hip']=W.P(h0); out['top']=W.P(nk+pol(sp[1],7)); return out
C=dict(yaw=34,pitch=9,size=(272,200),foot=(130,20),zoom=1.0)
def D(f,yaw=34,**k): n=N(); f(n); return render(n,**{**C,'yaw':yaw,**k})
def four(n,k,x,z=0,ph=None,head=(4,0),eye='open',yaw=0,tail=(172,176,182),y=0,sp=(6,20),jaw=0,neck=18):
    """on all fours; ph = None stands, 0..3 is the bounding run"""
    s={'big':1.16,'mid':1.,'small':.84}[k]; hy=13.
    if ph is None: H_,F_=((25,1.6),(22,1.6)),((-13,1.6),(-8,1.6))
    else: hy,sp,H_,F_,y=[(14,(24,-6),((37,9),(34,12)),((-26,5),(-22,8)),9*s),(12.5,(-16,2),((27,1.6),(22,1.6)),((-20,12),(-17,15)),0),(16,(62,-52),((12,1.6),(8,2.5)),((16,1.6),(11,1.6)),0),(12,(34,18),((24,12),(20,14)),((-16,1.6),(-20,1.6)),0)][ph]
    P=lambda p,zz:(x+p[0]*s,y+p[1]*s,z+zz*s)
    return otter(n,k,o=(x,y,z),yaw=yaw,hip=(-10,hy),sp=sp,neck=neck,head=head,hN=P(H_[0],5.5),hF=P(H_[1],-5.5),fN=P(F_[0],6),fF=P(F_[1],-6),tail=tail,eye=eye,jaw=jaw)
def up(n,k,o,lean=0,head=(0,0),hN=None,hF=None,eye='open',yaw=0,tail=(214,194,178),jaw=0,sp=None,feet=None,hip=14,tilt=0):
    """upright on the hind feet; lean > 0 leans toward the heroes"""
    return otter(n,k,o=o,yaw=yaw,tilt=tilt,hip=(0,hip),sp=sp or (88-lean*.8,90-lean*1.3),head=head,hN=hN,hF=hF,fN=feet and feet[0],fF=feet and feet[1],tail=tail,eye=eye,jaw=jaw)
def ride(n,under,k,lean=0,**kw):
    """stands on the shoulders of the one below"""
    t=under['top']; c=under['chest']; s={'big':1.16,'mid':1.,'small':.84}[k]; o=(t[0]-4,t[1]-3,t[2]); return up(n,k,o,lean,hip=8,feet=((c[0]+7,c[1]+6,c[2]+8),(c[0]+7,c[1]+6,c[2]-8)),**kw)
def fly(n,k,a,b,z=0,head=(0,0),eye='angry',jaw=0,grab=None,tail=None,feet=None,sag=8):
    """stretched out through the air from a (hips) toward b, belly down; grab = where the paws hold"""
    a,b=A(*a),A(*b); d=math.degrees(math.atan2(b[1]-a[1],math.hypot(b[0]-a[0],b[2]-a[2]))); y=-math.degrees(math.atan2(b[2]-a[2],b[0]-a[0])); s={'big':1.16,'mid':1.,'small':.84}[k]
    g=grab or [b+A(0,0,0)]*2; f=feet or [a-nrm(b-a)*16*s+A(0,0,4),a-nrm(b-a)*16*s-A(0,0,4)]
    return otter(n,k,o=a,yaw=y,hip=(0,0),sp=(d-sag,d+sag),head=head,hN=g[0],hF=g[1],fN=f[0],fF=f[1],tail=tail or (180+d,184+d,190+d),eye=eye,jaw=jaw)
def rows():
    def idle(t):
        w=(0,2,4,2)[t]; r=(0,5,9,4)[t]
        def f(n):
            a=up(n,'big',(-8,0,-4),lean=w*.5,head=(-2,(0,0,12,0)[t]),hN=(8,30-w*.4,15),hF=(8,30-w*.4,-10),tail=(212,190,176))
            ride(n,a,'small',lean=w,head=(-4-w,(12,12,-14,0)[t]),hN=(a['top'][0]+11,a['top'][1]+17+w,9),hF=(a['top'][0]+11,a['top'][1]+17+w,-9),tail=(236+r,214+r,196+r))
            four(n,'mid',36,2,head=(4+w,(0,14,14,0)[t]),tail=(170+r,176,186-r))
        return D(f)
    def raft(t):
        """on their backs in a row, holding paws"""
        def f(n):
            for i,(k,x,z,e) in enumerate((('small',40,30,'shut'),('mid',6,0,'shut' if t else 'open'),('big',-28,-32,'shut'))):
                s={'big':1.16,'mid':1.,'small':.84}[k]; up_=(0,1.6,0)[(i+t)%3]
                Y=24; otter(n,k,o=(x,Y,z),yaw=0,roll=52,hip=(-4,11+up_),sp=(184,174),neck=-18,head=(52,0),hN=(x-24*s,Y+26+up_,z+14*s),hF=(x-24*s,Y+26+up_,z-8*s),fN=(x+18,Y+14+up_,z+12),fF=(x+20,Y+14+up_,z-4),tail=(-6,2,12+up_*6),eye=e)
        return D(f,yaw=20,pitch=30)
    def run(t):
        def f(n): four(n,'big',-58,-18,ph=t); four(n,'mid',6,10,ph=(t+1)%4); four(n,'small',60,-10,ph=(t+2)%4)
        return D(f)
    # the flail: big holds mid by the feet, mid holds small by the paws
    def flail(ang,yb,lean,byaw,zz=0,stretch=1.,eye='angry',jaw=0,bx=-20,drop=0,vy=34,small_eye='angry',vyaw=34):
        def f(n):
            c,sn=math.cos(math.radians(ang)),math.sin(math.radians(ang)); d=A(c,yb,sn); d=nrm(d); h=A(bx,vy,0)+d*15*stretch
            up(n,'big',(bx,0,0),lean=lean,yaw=byaw,head=(0,0),hN=h+A(0,2,3),hF=h+A(0,2,-3),eye=eye,tail=(200,184,176),jaw=jaw)
            a=h+d*17; b=a+d*26; m=b+d*22; fly(n,'mid',a,b,grab=[m+A(0,0,6),m-A(0,0,6)],feet=[h+A(0,-3,6),h-A(0,3,6)],head=(16,0),eye='wide',tail=(255,268,292),sag=15)
            a2=m+d*16+A(0,-drop,0); b2=a2+d*23; e=b2+d*20; fly(n,'small',a2,b2,feet=[m+A(0,-2,5),m-A(0,2,5)],grab=[e+A(0,6,10),e+A(0,-4,-10)],head=(18,0),eye=small_eye,jaw=26 if small_eye=='angry' else 0,tail=(262,276,300),sag=-14)
        return D(f,yaw=vyaw)
    w1=[D(lambda n:(up(n,'big',(-6,0,0),lean=8,head=(-6,0),hN=(20,20,8),hF=(20,20,-4),eye='angry'),four(n,'mid',36,-8,head=(8,60),eye='wide',yaw=0),four(n,'small',66,0,head=(4,0),tail=(170,160,150)))),flail(158,-.12,-6,0,bx=16,vy=36,small_eye='wide',vyaw=30),flail(176,.16,-14,0,bx=20,vy=38,small_eye='wide',vyaw=30)]
    a1=[flail(-62,.05,10,-34,bx=-8,vy=36,vyaw=34),flail(6,.02,24,0,bx=-34,vy=40,vyaw=26),flail(10,-.03,26,0,bx=-34,vy=40,drop=1,vyaw=26),D(lambda n:(up(n,'big',(-30,0,-4),lean=26,head=(-16,0),hN=(-6,10,8),hF=(-6,10,-10),eye='shut',jaw=12),four(n,'mid',12,10,head=(-10,20),eye='shut'),four(n,'small',54,-6,head=(6,0),eye='angry')))]
    def stack(l,x=0,eye='angry',spread=0,armsup=0):
        def f(n):
            a=up(n,'big',(x,0,0),lean=l[0],eye=eye,hN=(x+16,34,14),hF=(x+16,34,-12)); b=ride(n,a,'mid',lean=l[1],eye=eye,hN=(a['top'][0]+14,a['top'][1]+16,11),hF=(a['top'][0]+14,a['top'][1]+16,-11),tail=(250,232,214)); t=b['top']
            ride(n,b,'small',lean=l[2],eye='wide' if armsup else eye,hN=(t[0]+4+armsup*4,t[1]+26+armsup*12,13),hF=(t[0]+4+armsup*4,t[1]+26+armsup*12,-13),tail=(250,232,214),jaw=20*armsup)
        return D(f,size=(272,200))
    def topple(an,y,x,eye='wide',flat=False):
        """the whole stack comes down like a plank"""
        def f(n):
            d=pol(an,1); p=A(x,y,0)
            for i,k in enumerate(('big','mid','small')):
                s={'big':1.16,'mid':1.,'small':.84}[k]; a=p+d*12*s; b=a+d*26*s; q=b+d*20*s
                fly(n,k,a,b,grab=[b+d*13*s+A(0,2+(0 if flat else -4),13*s),b+d*13*s+A(0,2+(0 if flat else -4),-13*s)],feet=[a-d*15*s+A(0,0,6),a-d*15*s-A(0,0,6)],head=(12 if not flat else 16,0),eye=eye,jaw=0 if flat else 22,tail=(194,182,174) if not flat else (176,182,188),sag=3 if flat else 6); p=q-d*3
        return D(f)
    w2=[D(lambda n:(lambda a:(ride(n,a,'mid',lean=20,eye='open',hN=(10,72,10),hF=(10,72,-10),tail=(230,215,200)),four(n,'small',34,-4,head=(26,30),eye='open')))(up(n,'big',(-8,0,0),lean=2,hN=(10,34,14),hF=(10,34,-12),eye='angry'))),stack((-1,2,-2),x=-4),stack((3,7,12),x=-8,armsup=1)]
    a2=[topple(52,8,-30),topple(17,9,-34),topple(0,9.5,-34,eye='shut',flat=True),D(lambda n:(four(n,'big',-44,-8,head=(2,30),eye='open'),four(n,'mid',8,12,head=(-12,0),eye='shut'),up(n,'small',(58,0,0),head=(0,-30),eye='open')))]
    hit=[D(lambda n:(up(n,'big',(-14,2,-4),lean=-26,tilt=6,head=(24,0),jaw=30,eye='shut',hN=(14,44,20),hF=(8,52,-14),tail=(200,170,150)),otter(n,'small',o=(-6,96,0),yaw=20,tilt=150,hip=(0,0),sp=(84,60),head=(10,0),hN=(-30,84,10),hF=(-34,92,-10),fN=(12,108,10),fF=(14,100,-8),tail=(260,230,210),eye='wide',jaw=26),otter(n,'mid',o=(38,30,20),yaw=0,tilt=-52,hip=(0,0),sp=(120,96),head=(20,0),hN=(66,52,30),hF=(70,40,8),fN=(26,12,28),fF=(20,20,12),tail=(210,190,180),eye='shut',jaw=26)))]
    def sit(n,k,x,z,yaw,head,eye='dizzy',lean=0,**kw):
        s={'big':1.16,'mid':1.,'small':.84}[k]; c,q=math.cos(math.radians(yaw)),-math.sin(math.radians(yaw)); P=lambda u,y,w:(x+(u*c-w*q)*s,y*s,z+(u*q+w*c)*s)
        return otter(n,k,o=(x,0,z),yaw=yaw,hip=(0,8.5),sp=(100-lean,84-lean),head=head,hN=kw.get('hN') or P(9,12,9),hF=kw.get('hF') or P(9,12,-9),fN=P(15,4,8),fF=P(15,4,-8),tail=kw.get('tail') or (186,180,176),eye=eye,jaw=kw.get('jaw',0))
    st=[D(lambda n:(sit(n,'big',-16,-10,12,(-16,-20),lean=-6),sit(n,'mid',18,12,-30,(-20,14),lean=8),sit(n,'small',44,-8,10,(-10,30),lean=-6))),D(lambda n:(sit(n,'big',-16,-10,12,(-10,16),lean=4),sit(n,'mid',18,12,-30,(-14,-18),lean=-6),sit(n,'small',44,-8,10,(-20,-14),lean=8)))]
    de=[D(lambda n:(sit(n,'big',-10,-4,0,(-6,0),eye='wide'),four(n,'mid',30,2,head=(10,150),eye='wide'),four(n,'small',58,-6,head=(10,150),eye='wide'))),D(lambda n:(sit(n,'big',4,0,-6,(-14,0),eye='shut',hN=(24,40,9),hF=(24,40,-7)),four(n,'mid',-26,18,yaw=0,head=(4,30),eye='wide'),up(n,'small',(-26,0,-20),head=(0,20),eye='wide'))),D(lambda n:(sit(n,'big',4,0,-6,(-20,0),eye='shut',hN=(24,38,8),hF=(24,38,-6),lean=6),sit(n,'mid',-26,18,-10,(-6,30),eye='open'),up(n,'small',(-28,0,-16),lean=12,head=(-8,0),eye='open',hN=(-6,44,-6),hF=(-8,46,-16))))]
    return [('Idle','a wobbling heap, always watching',[idle(t) for t in range(4)],'14 10 14 10'),('Raft','rests on its back, holding paws',[raft(0),raft(1)],'26 26'),('Run','bounding in a line',[run(t) for t in range(4)],'6 6 6 6'),('Warning 1','the big one grabs the others',w1,'10 8 14'),('Attack 1','swings them like a flail',a1,'4 6 14 12'),('Warning 2','up on each other\'s shoulders',w2,'10 10 14'),('Attack 2','falls over on purpose',a2,'6 4 18 12'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','',st,'14 14'),('Defeated','the small ones hide behind the big one',de,'8 10 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=6)
    else: sheet.go('marsh-romp','Marsh Romp','Swamp foe. Three otters who fight as one. # drawings.',rows(),C,rough='',move=-1.8,fx=470,bg=('bgstrand',(.78,.92,.80),.7))
