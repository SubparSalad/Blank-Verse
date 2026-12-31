"""Professor Zenobia Quaverley, 68, song collector, and Fennimore the staff."""
from figs import *
B=Bones(l1=14.6,l2=14.0,hip=4.4,sh=(-.6,20.6,8.4),u=11.4,f=11.2,head=(2.2,31.0,0),stand=34)
SKIN=Mat('431f1f 74402c a5663f cb8d55 e9b983',bias=.05); FACEM=Mat('6a372b 9a5a3a c08050 dca468 efc490',bias=.27,gain=.8)
HAIR=Mat('4b4456 7d7685 aaa3a8 d4ccc6 f2ece0 fffdf4',bias=.12); HAIRD=Mat('4b4456 7d7685 aaa3a8 c4bcba',bias=.0); COAT=Mat('4a260f 78430f a96713 d08f1e ecb83f fbdc7a',bias=.02); LIN=Mat('3a1c16 5b2f1e 7d4628'); COAT.lin=LIN
COLL=Mat('2b1512 4a2519 6b3a25 8d5534 ad7446'); PLUM=Mat('26101f 43182f 652543 87375a a85274',bias=.04); PANT=Mat('1f121d 35202f 4c3044 65445a',bias=.03); SCARF=Mat('2a1024 4c1a37 742a4e 9b4166 c0647f',bias=.06)
SHIRT=Mat('6d5d58 a3917f d3c3a5 f3e8cb',bias=.12); BOOT=Mat('24160f 45291a 6b4429 94663f b98d5e',bias=.04); SOLE=Mat('1a1210 2b1d17 41301f'); BRASS=Mat('2f1c10 5a3916 86601f b4862e dcb14e ffe9a0',gloss=.25,gain=.8)
PAPER=Mat('8d7a69 bba98f e4d7b8 fbf4dd fffdf2',bias=.2); INK=Mat('5d5060 7d6f78',bias=.3); LEATH=Mat('2a1610 4b2918 6f4125 936038 b3834f'); PAGE=Mat('a8957c e4d7b8 fbf4dd fffdf2',bias=.2); PENC=Mat('5a1a16 9c2f22 d1503a',bias=.2); LEAD=Mat('e8c48c f6dfb2',bias=.3); QUILL=Mat('2b3550 465a7e 7389ab b3c4d4',bias=.12); CHINA=Mat('7f8a9c b4c0ca e4ebea fffffb',bias=.15); CHINB=Mat('2c4a7a 41689e',bias=.2)
WOOD=Mat('2c1c17 4d3525 74553a 9a7a55 bfa27b'); BRONZ=Mat('15302b 23504a 3a786a 65a58b a6d3ae',gloss=.25,gain=.85); AMBER=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.2,gloss=.3); CORD=Mat('24436b 3b6a9a 6a9cc4',bias=.1)
def ppaper(l,loc,n,info): return (l,[((np.abs(loc[:,1]%1.9-.95)<.42)&(np.abs(loc[:,0])<2.0),INK)])
PAPER.pat=ppaper
def pcoat(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[(w>.95,COLL)])
COAT.pat=pcoat
def pscarf(l,loc,n,info): return l+.12*np.sign(np.sin(loc[:,1]*2.4 if info is None else loc[:,1]*30))
SCARF.pat=pscarf
def pquill(l,loc,n,info): return (l,[(np.abs(loc[:,1]-.05*loc[:,0])<.35,SHIRT),(loc[:,0]>6.2,LEAD0)])
LEAD0=Mat('1c2238 2b3550 465a7e',bias=.1); QUILL.pat=pquill
def phair(l,loc,n,info):
    if info is None: return l
    az=np.arctan2(loc[:,2],loc[:,1]-1.5); return l+.13*np.sin(az*13)
HAIR.pat=phair
def head(S,c,R,q):
    P=lambda *v_:c+R@A(*v_); g=S.grp()
    S.ell(c,R,(6.7,7.0,6.0),FACEM,2,g); S.ell(P(2.0,-4.1,0),R,(4.7,4.3,4.4),FACEM,2.5,g); S.cone(P(6.4,-.9,0),P(7.9,-2.4,0),.5,.95,FACEM,.8,g)
    for s in(1,-1): S.ell(P(-.6,-1.4,6.0*s),R,(1.7,2.3,1.0),SKIN); S.ell(P(-.3,-4.4,6.5*s),R,(.8,.9,.8),BRASS)
    S.ell(P(-2.9,1.5,0),R,(6.5,6.6,6.6),HAIRD)
    top=A(-4.6,8.8,.4); S.ell(P(-2.5,2.6,0),R,(6.6,6.6,6.7),HAIR,0,None,1)
    # parted a little off centre: big soft waves over the brow, tucked behind the ears, drawn up into a knot
    for L_ in ([(4.2,8.0,-1.6),(5.7,6.2,2.2),(4.4,3.4,5.6),(.6,1.4,7.0),(-4.6,2.6,6.4)],[(4.2,8.0,-1.6),(5.5,6.0,-4.2),(3.4,3.0,-6.4),(-.4,1.4,-7.0),(-4.6,2.6,-6.4)]): S.chain([P(*v_) for v_ in L_],[1.2,1.9,1.9,1.7,1.2],HAIR,.8)
    for L_ in ([(3.2,8.6,-1.4),(2.6,7.4,4.4),(-1.8,5.2,7.0),(-6.4,5.2,4.6)],[(3.2,8.6,-1.4),(2.4,7.2,-5.6),(-1.8,5.2,-7.0),(-6.4,5.2,-4.6)],[(2.4,9.2,-1.2),(-.8,9.6,2.6),(-4.6,8.8,1.6)]): S.chain([P(*v_) for v_ in L_],[1.0,1.8,1.7,1.2],HAIR,.8)
    for z_ in(-5.2,-1.8,1.8,5.2): S.chain([P(-5.2,-4.6,z_*.7),P(-8.4,-.4,z_),P(-8.6,4.2,z_*.8),P(*top)],[1.0,1.8,1.8,1.2],HAIR,.5)
    S.ell(P(-4.9,11.6,.5),R,(4.5,3.9,4.5),HAIR,0,None); S.ring(P(-4.8,9.4,.5),R@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,3.7,1.0,SCARF)
    S.chain([P(-1.4,13.4,2.6),P(-4.6,15.6,1.4),P(-8.4,13.6,-1.4)],[1.2,1.5,1.0],HAIR,.6)
    for s,l_ in((1,1),(-1,.8)): S.chain([P(2.6,1.2,6.4*s),P(3.0,-2.6,6.9*s),P(2.0,-6.4*l_,6.6*s)],[1.0,.8,.3],HAIR,.4)
    # a red pencil and a quill pushed through the knot
    a,b=P(-10.2,9.0,4.6),P(1.4,14.6,-5.4); S.cone(a,b,.75,.75,PENC); S.cone(b,b+nrm(b-a)*1.6,.75,.3,LEAD)
    a=P(-6.4,11.6,2.4); d=R@nrm(A(-1.1,.62,.42)); F=frame(d,R@A(.4,.9,-.5)); S.plate(a+d*7,F,[(-7,-.3),(-3.5,-.9),(0,-1.9),(4.5,-1.7),(8.5,.6),(6,1.3),(3.4,.9),(2.6,1.7),(-1,1.5),(-4,.6)],.2,.25,QUILL)
def leg(S,j,s,q):
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; g=S.grp(); S.cone(hip,kn,5.2,4.6,PANT,2,g); S.cone(kn,ank+(kn-ank)*.55,4.7,4.6,PANT,2,g)
    b=S.grp(); S.cone(ank+(kn-ank)*.58,ank+(kn-ank)*.5,4.1,3.7,BOOT,.8,b); S.cone(ank+(kn-ank)*.5,ank,3.5,3.7,BOOT,1,b); pt=q['p'+('R' if s>0 else 'L')]
    f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,up); P=lambda *v_:ank+F@A(*v_)
    S.ell(P(2.2,-2.1,0),F,(6.4,3.9,4.0),BOOT,1.8,b); S.ell(P(6.0,-2.6,0),F,(4.2,3.3,4.0),BOOT,1.4,b); S.box(P(2.8,-5.2,0),F,(7.8,1.0,4.0),.8,SOLE); S.box(P(-2.6,-5.1,0),F,(2.4,1.4,3.5),.6,SOLE)
    for k in(0,1,2): d=nrm(kn-ank); c=ank+d*(1.5+2.4*k); S.cone(c+j.toe[s]*3.6-np.cross(d,j.toe[s])*1.2,c+j.toe[s]*3.6+np.cross(d,j.toe[s])*1.2,.5,.5,SHIRT)
def staff(S,grip,d,face,L=88,back=46,glow=1):
    """Fennimore: a tall pale staff with a bronze window ring, two little bells and a boy's blue ribbon"""
    S.layer='weapon'; d=nrm(d); R=frame(d,face); R=np.array([np.cross(d,R[:,1]),d,R[:,1]]).T  # columns: across, along, facing
    bot=grip-d*back; top=grip+d*(L-back-13); P=lambda *v_:top+R@A(*v_)
    m=grip+R[:,0]*.7; S.chain([bot,m,top],[1.25,1.35,1.5],WOOD,.6); S.cone(bot-d*.2,bot+d*2.6,1.7,1.6,BRASS)
    for t in(2.5,6.0): S.cone(top-d*t,top-d*(t-1.2),2.2,2.2,BRONZ)
    S.cone(P(0,0,0),P(0,2.0,0),2.4,1.6,BRONZ); S.ring(P(0,9.0,0),R,7.2,1.15,BRONZ,.92)
    S.cone(P(0,15.8,0),P(0,20.0,0),1.5,.4,BRONZ); S.ell(P(0,17.0,0),R,(1.9,1.2,1.9),BRASS)
    S.ell(P(0,9.0,0),R,(3.0,3.6,2.4),AMBER); S.cone(P(0,2,0),P(0,5.6,0),1.0,.7,BRASS); S.cone(P(0,12.6,0),P(0,15.4,0),.7,1.0,BRASS)
    for s in(1,-1):
        a=P(7.4*s,8.2,0); S.ell(a,R,(1.3,1.3,1.3),BRASS); b=a+nrm(A(0,-1,0)+d*0)*3.4; S.cone(a,b,.4,.4,BRASS); S.cone(b+A(0,.8,0),b-A(0,1.6,0),1.1,2.1,BRASS)
    return P(0,-1.5,0),R
def ribbon(S,p,wind,ph=0):
    w=A(*wind); s=nrm(np.cross(w+A(0,-6,0),A(0,0,1)))*1.2
    for k,n in((0,5),(1,4)): strip(S,p,trail(p,n,3.2,w*.8,2.2,ph+k*2.1),s,CORD)
    S.ell(p,np.eye(3),(2.2,1.7,2.2),CORD)
def papers(S,c,n,rad,ph=0,h=26,seed=3,tilt=.5):
    """song sheets whirling round a point"""
    r=np.random.default_rng(seed)
    for k in range(n):
        a=2*math.pi*k/n+ph; rr=rad*r.uniform(.75,1.15); p=A(*c)+A(math.cos(a)*rr,h*(k/n-.5)+r.uniform(-3,3),math.sin(a)*rr*.8)
        R=ry(math.degrees(-a)+r.uniform(-40,40))@rz(r.uniform(-50,50)*tilt*2)@rx(r.uniform(-50,50)*tilt*2); S.plate(p,R,[(-2.7,-3.6),(2.7,-3.6),(2.7,3.6),(-2.7,3.6)],.15,.2,PAPER)
def book(hand='L',up=(0,1,0),tilt=0,shut=False):
    def f(S,j):
        s=1 if hand=='R' else -1; c=j.wr[s]+j.ad[s]*2.2+A(0,1.6,0); n=nrm(A(*up)); S.layer='item'; fw=nrm(j.Rc[:,0]-n*(j.Rc[:,0]@n)); F=frame(fw,n)
        for k in((1,-1) if not shut else(1,)):
            Q=F@rx(-16*k); S.box(c+Q@A(0,0,3.3*k),Q,(4.4,.5,3.3),.3,LEATH); S.box(c+Q@A(0,.8,3.2*k),Q,(4.0,.5,2.9),.3,PAGE)
        S.layer='body'
    return f
def pencil(hand='R',d=(.3,-.8,.3)):
    def f(S,j):
        c=j.wr[1 if hand=='R' else -1]; a=nrm(A(*d)); S.layer='item'; S.cone(c-a*3.4,c+a*3.6,.75,.75,PENC); S.cone(c+a*3.6,c+a*5.2,.75,.25,LEAD); S.layer='body'
    return f
def sheet_(hand='L',R=np.eye(3)):
    def f(S,j):
        s=1 if hand=='R' else -1; S.layer='item'; S.plate(j.wr[s]+j.ad[s]*4+A(0,3.2,0),j.Rc@ry(90)@R,[(-3,-4),(3,-4),(3,4),(-3,4)],.15,.2,PAPER); S.layer='body'
    return f
def cup(hand='L',tip=0):
    def f(S,j):
        s=1 if hand=='R' else -1; c=j.wr[s]+j.ad[s]*1.6+A(0,1.8,0); u=nrm(A(0,1,0)*math.cos(math.radians(tip))-j.Rh[:,0]*math.sin(math.radians(tip))); S.layer='item'; S.cone(c-u*1.6,c+u*1.6,1.7,2.3,CHINA); S.cone(c-u*.4,c+u*.2,2.15,2.2,CHINB); S.layer='body'
    return f
def whirl(n,rad,ph,h=30,c=(0,44,0),seed=3):
    def f(S,j): S.layer='fx'; papers(S,c,n,rad,ph,h,seed); S.layer='body'
    return f
def loose(pts,seed=1):
    def f(S,j):
        r=np.random.default_rng(seed); S.layer='fx'
        for p in pts: S.plate(A(*p),ry(r.uniform(-60,60))@rz(r.uniform(-40,40))@rx(r.uniform(-40,40)),[(-2.4,-3.2),(2.4,-3.2),(2.4,3.2),(-2.4,3.2)],.15,.2,PAPER)
        S.layer='body'
    return f
def specs(S,j):
    """the glasses in her two hands, being cleaned"""
    S.layer='item'; c=(j.wr[1]+j.wr[-1])/2+A(0,2.2,0)+j.Rc[:,0]*2; F=j.Rc@ry(90)
    for s in(1,-1): S.ring(c+F[:,0]*2.6*s,F,2.0,.5,BRASS); S.ell(c+F[:,0]*2.6*s,F,(1.8,1.8,.4),CHINA)
    S.layer='body'
def build(p,parts=True):
    S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind'])
    for s in(1,-1): leg(S,j,s,q)
    S.ell(W(0,.8,0),j.Rp,(5.6,5.2,6.8),PANT,2)
    # waistcoat and shirt, then the great coat over them
    g=S.grp(); S.ell(C(.9,16.0,0),j.Rc,(5.4,7.4,6.4),PLUM,3,g); S.ell(C(.9,7.0,0),j.Rc,(5.6,6.4,6.4),PLUM,3,g); S.ell(C(2.2,22.0,0),j.Rc,(3.9,3.6,3.6),SHIRT)
    for k in range(4): S.ell(C(6.5-.1*k,17.5-3.6*k,0),j.Rc,(.8,.8,.8),BRASS)
    S.cone(C(.4,22,0),C(1.6,27.4,0),3.0,2.8,SKIN)
    g=S.grp(); S.ell(C(-2.4,17.0,0),j.Rc,(6.2,8.6,8.4),COAT,3,g); S.ell(C(-2.2,8.0,0),j.Rc,(6.2,8.0,7.6),COAT,3,g)
    for s in(1,-1): S.chain([C(1.0,20.5,6.6*s),C(3.0,13.0,6.0*s),C(3.2,4.0,6.2*s)],[2.6,2.3,2.0],COAT,1.6,g)
    # coat skirts: one wide sweep, open at the front
    o=C(-.6,4.0,0); cols=np.r_[np.linspace(24,100,6),np.linspace(122,238,7),np.linspace(260,336,6)]; tip=1+.05*np.sin(np.arange(19)*2.2)
    G,O=skirt(S,j,o,j.Rc,30.5+min(0,(q['pel'][1]-34)*.0),7,cols,COAT,rad=(6.6,8.0),flare=7.5,side=4.5,wind=wd,tip=tip,fold=1.1,margin=1.4,legr=(5.0,4.8,4.4))
    j.G=G
    # big collar and plum scarf
    for s in(1,-1): S.chain([C(-5.4,24.0,2.6*s),C(-1.6,25.0,6.0*s),C(3.6,21.4,5.6*s),C(5.6,15.0,4.0*s),C(5.6,8.6,3.8*s)],[2.2,2.5,2.1,1.7,.8],COLL,.8)
    S.chain([C(-5.4,24.0,3.0),C(-6.4,24.4,0),C(-5.4,24.0,-3.0)],[2.2,2.4,2.2],COLL,.8)
    S.ring(C(.6,25.2,0),j.Rc@rz(14)@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,5.1,2.3,SCARF); sp=C(-3.4,25.2,-3.2); sw=wd*1.2; sd=nrm(np.cross(sw+A(0,-6,.1),A(0,0,1)))*2.3
    strip(S,sp,[A(*(j.Rc@A(-2.6,-.4,-.6)))]+trail(sp,8,3.1,sw,1.5,q['ph']),lambda i:sd*(.78+.05*i),SCARF)
    e=C(4.6,23.0,2.2); strip(S,e,trail(e,3,3.0,wd*.4,.4,0),j.Rc@A(0,0,1.7),SCARF)
    # pockets stuffed with songs
    def pocket(ci,ri,n,seed):
        a,b=G[ri,ci],G[ri+2,ci]; out=nrm(np.cross(b-a,G[ri,min(ci+1,G.shape[1]-1)]-G[ri,ci-1])); out=out*np.sign(out@O[ri,ci]+1e-6); dn=nrm(b-a); F=frame(np.cross(-dn,out),-dn); c=(a+b)/2+out*1.0
        S.box(c+dn*1.0,F,(4.3,4.0,1.0),.7,COAT); S.box(c-dn*2.6,F,(4.6,1.1,1.3),.5,COLL); r=np.random.default_rng(seed)
        for k in range(n):
            t=(k-(n-1)/2)*2.6; Q=F@rz(r.uniform(-16,16)-t*3); S.plate(c-dn*(6.2+r.uniform(-1.4,1.4))+F[:,0]*t+out*(.2+.35*(k%2)),Q,[(-2,-3.4),(2,-3.4),(2,3.2),(-2,3.2)],.15,.2,PAPER)
        q_=c-dn*7.0-F[:,0]*3.4; S.cone(q_+dn*3,q_-dn*3.2,1.35,1.35,PAPER)
    pocket(3,2,3,1); pocket(15,2,2,4)
    # satchel with a tin cup
    s0=C(-3.6,24.2,6.4); s1=C(5.4,13.0,-1.6); s2=C(1.6,3.0,-8.6); S.chain([s0,C(3.4,20.0,3.2),s1,s2],[1.0,1.0,1.0,1.0],LEATH,.3); S.chain([s0,C(-7.6,17.0,2.0),C(-6.4,6.0,-6.4),s2],[1.0]*4,LEATH,.3)
    bs=G[1,14]+O[1,14]*2.2+wd*.12; F=frame(np.cross(A(0,1,0),O[1,14]),A(0,1,0)); S.box(bs+A(0,-3,0),F,(5.6,4.6,1.9),1.0,LEATH); S.box(bs+A(0,-.4,0)+O[1,14]*1.0,F,(5.9,2.6,1.5),.8,COLL); S.box(bs+A(0,-3.4,0)+O[1,14]*2.4,F,(.8,1.2,.5),.3,BRASS)
    for k,t in enumerate((-2.8,.2,2.6)): S.plate(bs+A(0,3.2+k%2,0)+F[:,0]*t,F@rz(-t*5),[(-1.9,-3),(1.9,-3),(1.9,3),(-1.9,3)],.15,.2,PAPER)
    cp=G[2,4]+O[2,4]*1.6+A(0,-1.0,0) if False else C(5.2,8.0,5.4)+j.Rp@A(1.6,-3.0,0); S.cone(cp,cp+A(0,-2.8,0),2.0,1.5,CHINA); S.ring(cp+A(0,-1.3,0)+j.Rp@A(.6,0,1.9),np.eye(3),1.1,.45,CHINA)
    # arms: wide sleeves with turned-back cuffs
    for s,k in((1,'R'),(-1,'L')):
        sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); g=S.grp(); S.ell(sh+j.Rc@A(0,-.6,-.8*s),j.Rc,(4.6,4.6,4.2),COAT,2,g); S.cone(sh,el,4.0,3.9,COAT,2,g); S.cone(el,w-a*4.6,3.9,4.2,COAT,1.6,g)
        S.cone(w-a*5.6,w-a*4.0,4.4,4.6,COLL); S.cone(w-a*4,w-a*1.5,2.3,2.2,SKIN); hand(S,w,j.ad[s],SKIN,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
    head(S,j.hc,j.Rh,q)
    if q['wpn'] is not None:
        gp,d,*r=q['wpn']; gp=j.wr[{'R':1,'L':-1}[gp]] if isinstance(gp,str) else A(*gp); f=A(*r[0]) if r else A(0,0,1); rp,_=staff(S,gp,A(*d),f,back=r[1] if len(r)>1 else 46); ribbon(S,rp,wd,q['pel'][1]); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
def wrinkle(mk,at,T,Rh,a,sg,q):
    for s in(1,-1):
        if T(Rh@A(.8,0,.5*s))[2]<.3: continue
        x,y,z=at(6.0,-2.9,3.6*s); px=mk(x,y,z); px(0,0,(176,112,72))
FACE=Face(eye=(96,56,30),lash=(44,22,24),white=(255,250,236),brow=(236,230,222),mouth=(104,40,34),z=3.05,y=-.2,my=-5.0,glasses=((112,58,30),(250,230,196),(255,255,248)),extra=wrinkle)
def shot(p,layers=False,**k): return shoot(build,FACE,p,layers,**k)
STAND=dict(yaw=90,lean=5,pel=(0,34,0),fR=(-6.5,6.2,0),fL=(6.5,6.2,0),tR=22,tL=-22,hR=(-15,42,9),hL=(11,38,5),eR=(-1,-.2,-.5),eL=(1,.1,-.6),wind=(0,0,0),wpn=('R',(0.03,1,0.02),(0,0,1),36),mouth='smile')
if __name__=='__main__':
    import time; t=time.time(); ims=[shot(turn(STAND,y)) for y in(90,42,0,-48,-90)]; print(time.time()-t,view(ims,5,3,crop=(34,8,154,160)))
