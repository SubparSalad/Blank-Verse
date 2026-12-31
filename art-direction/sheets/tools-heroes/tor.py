"""Torquil Ravenel, 38, and Sister Celandine the longbow. Tall, grey before his time, in charcoal, with one red glove. He hardly moves; when he does, it is over."""
from figs import *
B=Bones(l1=21.0,l2=20.4,hip=4.6,sh=(-.4,25.6,9.0),u=14.4,f=14.0,head=(1.4,39.6,0),stand=47.6)
SKIN=Mat('56302a 8e5b48 c08a6b e2b591 f5dabb',bias=.05); FACEM=Mat('784a3c a8725a d0a07e ecc6a2 f8e0c4',bias=.25,gain=.8)
HAIR=Mat('2f323e 4b4f5d 727886 9da3ab c6c9c8 eaeae4',bias=.02); HAIRT=Mat('2f323e 4b4f5d 727886 9da3ab c6c9c8 eaeae4',bias=.0); HAIRD=Mat('343743 4b4f5c 696e7a',bias=.02); BEARD=Mat('4b4f5d 727886 a4a9af c6c9c8',bias=.12)
COAT=Mat('14151d 242732 393e4c 555c6d 7b8595 a6b0bb',bias=.05); LIN=Mat('1d1922 332c3b 504657 6f6274',bias=.05); COAT.lin=LIN; COATL=Mat('242732 393e4c 555c6d 7b8595',bias=.12); SKIRT=Mat('14151d 242732 393e4c 555c6d 7b8595 a6b0bb',bias=-.09); SKIRT.lin=LIN
PANT=Mat('17141a 2a262d 423c45 5e565e',bias=.04); BOOT=Mat('100d11 211b20 3a3034 5a4b4c 836f6a',bias=.04,gloss=.15); SOLE=Mat('0c0a0c 19151a 29232a'); SHIRT=Mat('6e707f a9abb6 dcdcde fbf8f0',bias=.12)
GLOVE=Mat('430c16 7a1622 b22731 dc4a45 f59078',bias=.10); SILV=Mat('2c3140 58627a 8d9aac c4cdd5 f4f8f8',gloss=.35,gain=.85,bias=.04); LEATH=Mat('1f1412 3d2822 5f4032 855d47 ab8062',bias=.03)
ASH=Mat('4b3a36 7c6658 b0997e dac9a8 f6ecd2',bias=.10); GRIPM=Mat('241a24 43303f 664b5c',bias=.05); AMBER=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.2,gloss=.3); STR=Mat('b9b3a4 f4eede fffef6',bias=.25); BEAD=Mat('5a2a18 96502a cf8646 f4c07c',bias=.15); FLOW=Mat('b27d10 ecbc2a ffe96a fffbc0',bias=.25)
FLETCH=Mat('4c5060 838897 bcc0c6 ecebe6',bias=.08); SHAFT=Mat('5d4334 957053 c8a27a',bias=.1); PAPER=Mat('8d7a69 bba98f e4d7b8 fbf4dd fffdf2',bias=.2); INK=Mat('5d5060 7d6f78',bias=.3); WAX=Mat('5a1420 94202c c23c3c',bias=.1); CHINA=Mat('55606e 8d99a5 c6ced2 eef2f0',bias=.12)
def ppaper(l,loc,n,info): return (l,[((np.abs(loc[:,1]%1.7-.85)<.36)&(np.abs(loc[:,0])<2.4),INK)])
PAPER.pat=ppaper
def pcoat(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((w>.955)|(u<.03)|(u>.97),COATL)])
COAT.pat=pcoat; SKIRT.pat=pcoat
def phair(l,loc,n,info):
    return l+.08*np.sign(np.sin(loc[:,2]*2.6+.5))-.22*np.clip((loc[:,0]-1.5)/3,0,1)
HAIRT.pat=phair
def head(S,c,R,q):
    P=lambda *v_:c+R@A(*v_); g=S.grp()
    S.ell(c,R,(6.3,7.2,5.6),FACEM,2,g); S.ell(P(1.8,-4.8,0),R,(4.6,4.6,3.9),FACEM,2.4,g); S.cone(P(6.0,.2,0),P(8.0,-2.2,0),.55,1.0,FACEM,.8,g)
    for s in(1,-1): S.ell(P(-.6,-1.2,5.6*s),R,(1.6,2.3,1.0),SKIN)
    # short beard along the chin
    S.ell(P(4.7,-7.6,0),R,(2.0,2.1,2.0),BEARD,.6); S.cone(P(5.6,-8.6,0),P(5.9,-10.6,0),1.3,.5,BEARD,.6)
    # hair combed back into a tail
    h=S.grp(); S.ell(P(-2.3,1.2,0),R,(6.7,7.2,6.2),HAIRT,1.4,h)
    for z_,x0,y0 in((0,4.9,5.4),(-2.6,4.7,5.6),(2.6,4.7,5.6),(-4.8,2.9,4.6),(4.8,2.9,4.6)):
        S.chain([P(x0,y0,z_*.9),P(1.8,8.0-abs(z_)*.36,z_*1.04),P(-3.4,8.4-abs(z_)*.44,z_*1.07),P(-7.4,4.6-abs(z_)*.2,z_*.85),P(-8.6,.0,z_*.35)],[.4,1.0,1.3,1.4,1.2],HAIR,1.4,h)
    for s in(1,-1): S.chain([P(2.9,3.6,4.9*s),P(-.6,2.9,5.7*s),P(-4.6,1.0,5.4*s),P(-8.0,-1.2,1.6*s)],[.6,1.3,1.6,1.3],HAIR,1.4,h); S.chain([P(1.2,1.2,5.6*s),P(-3.0,-1.6,5.6*s),P(-7.6,-2.4,1.8*s)],[.6,1.3,1.2],HAIR,1.3,h); S.chain([P(1.2,2.0,5.8*s),P(1.6,-2.8,5.6*s)],[1.0,.5],HAIR,.5,h)
    S.chain([P(4.6,5.6,2.4),P(6.7,3.6,3.7),P(6.6,.2,4.6),P(5.8,-2.4,5.0)],[.7,.75,.6,.3],HAIR,.3)
    k=P(-8.8,-1.4,0); S.ell(k,R,(1.8,1.8,1.8),GRIPM); wd=A(*q['wind']); pts=[k]; 
    for d in trail(k,5,3.6,wd*.9,1.2,q['ph'],1.1): d=A(d[0],min(d[1],.45),d[2]); d=d/max(np.linalg.norm(d),1e-6)*3.4; pts.append(pts[-1]+d)
    pts[1]=k+(pts[1]-k)*.7+R@A(-1.8,0,0); S.chain(pts,[1.4,2.1,2.2,1.9,1.4,.5],HAIR,.6)
def leg(S,j,s,q):
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; g=S.grp(); d=nrm(kn-ank); S.cone(hip,kn,5.0,4.0,PANT,2,g); S.cone(kn,ank+d*13,4.1,3.7,PANT,2,g); b=S.grp()
    S.cone(ank+d*13.5,ank,4.1,3.1,BOOT,1.6,b); S.cone(ank+d*13.8,ank+d*11.8,4.5,4.4,BOOT); pt=q['p'+('R' if s>0 else 'L')]
    f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,up); P=lambda *v_:ank+F@A(*v_)
    S.ell(P(1.8,-2.0,0),F,(5.8,3.6,3.3),BOOT,1.8,b); S.ell(P(6.4,-2.9,0),F,(4.6,2.8,3.1),BOOT,1.4,b); S.box(P(3.4,-5.2,0),F,(7.4,.8,3.1),.6,SOLE); S.box(P(-2.8,-4.7,0),F,(2.0,1.6,2.7),.5,SOLE)
    S.cone(P(.6,1.6,3.3),P(.6,1.6,-3.3),.75,.75,SILV)
def arrow(S,tail,d,L=43,lay='weapon',letter=False):
    lay0=S.layer; S.layer=lay; d=nrm(d); tail=np.asarray(tail,float); F=frame(d,A(.05,1,.1) if abs(d[1])<.9 else A(1,0,0)); P=lambda *v_:tail+F@A(*v_)
    S.cone(tail,P(L-3,0,0),.62,.62,SHAFT); S.cone(P(L-4,0,0),P(L-2.6,0,0),1.5,1.4,SILV); S.cone(P(L-2.6,0,0),P(L+1.4,0,0),1.4,.2,SILV)
    for a in(0,120,240): Q=F@rx(a); S.plate(tail+F@A(4.6,0,0)+Q@A(0,1.2,0),Q,[(-3.4,-1.0),(3.6,-1.0),(1.6,1.0),(-3.4,1.3)],.12,.2,FLETCH)
    if letter: S.cone(P(12,0,0),P(19,0,0),1.7,1.7,PAPERP); S.ell(P(15.5,.4,1.2),F,(1.0,1.0,1.0),WAX)
    S.layer=lay0
FLETQ=Mat('3a3a48 565a6c 7c8294 a6acb8 ccd0d6',bias=.0)
PAPERP=Mat('8d7a69 bba98f e4d7b8 fbf4dd fffdf2',bias=.2)
def bow(S,grip,up,fwd,pull=None,arr=0,wind=(0,0,0),ph=0,lay='weapon'):
    """Sister Celandine. up: along her, fwd: the way she shoots; pull: where the string is held"""
    lay0=S.layer; S.layer=lay; up=nrm(up); f=nrm(A(*fwd)-up*(A(*fwd)@up)); sd=np.cross(up,f); F=np.array([f,up,sd]).T; P=lambda x,y,z=0:grip+F@A(x,y,z)
    d=0 if pull is None else max(0,np.linalg.norm(pull-grip)-13); xt,yt=-13-.40*d,51-.32*d
    for s in(1,-1):
        T_=[0,.14,.32,.52,.72,.88,1.0]; X=[xt*t**2.0+(3.6 if t==1 else 1.0 if t==.88 else 0)+2.0*math.sin(t*math.pi)*(.6 if d<4 else 1.2) for t in T_]; Y=[s*yt*t for t in T_]
        S.chain([P(x,y) for x,y in zip(X,Y)],[1.9,1.75,1.55,1.4,1.2,1.0,.8],ASH,.5); S.cone(P(X[-1]+.3,Y[-1]),P(X[-2]+.3,Y[-2]-s*(-4)),1.35,1.35,SILV); S.cone(P(X[2],Y[2]-s*.8),P(X[2],Y[2]+s*.8),2.1,2.1,SILV); S.cone(P(X[4],Y[4]-s*.6),P(X[4],Y[4]+s*.6),1.7,1.7,SILV)
        # a little silver leaf either side of the heart
        S.plate(P(2.0,s*9.0),np.array([F[:,0],F[:,1]*s,F[:,2]*s]).T,[(-1.6,-4.4),(1.8,-3),(3.6,3.6),(.2,1.6),(-1.6,4)],.35,.35,SILV)
        e=P(xt+1.2,s*yt*.985); S.cone(e,P(xt+1.2,0) if pull is None else pull,.42,.42,STR)
    S.cone(P(0,-4.6),P(0,4.6),2.0,2.0,GRIPM); S.ell(P(1.2,6.6),F,(2.1,2.6,2.3),AMBER); S.cone(P(0,4.4),P(0,5.2),2.4,2.4,SILV); S.cone(P(0,-4.4),P(0,-5.2),2.4,2.4,SILV)
    # her beads and a yellow flower
    b=P(.5,-6.4); w=A(*wind)*.5; q_=b
    for i,st in enumerate(trail(b,6,2.2,w,.7,ph)): q_=q_+st; S.ell(q_,np.eye(3),(1.0,1.0,1.0),BEAD if i%3 else SILV)
    for a in range(5): S.ell(q_+A(0,-1.4,0)+rz(72*a)@A(0,1.4,0),np.eye(3),(1.05,1.05,.8),FLOW)
    if arr and pull is not None: arrow(S,pull,grip+up*2.0-pull,lay=lay,letter=arr==2)
    S.layer=lay0
def inhand(hand='R',d=(1,0,0),back=8,letter=False):
    def f(S,j): c=j.wr[1 if hand=='R' else -1]; u=nrm(A(*d)); arrow(S,c-u*back,u,letter=letter)
    return f
def sheet_(hand='L',R=np.eye(3),fold=1.0,off=(0,2.6,0)):
    """a letter; fold below 1 closes it"""
    def f(S,j):
        s=1 if hand=='R' else -1; S.layer='item'; F=j.Rc@ry(90)@R; c=j.wr[s]+j.ad[s]*2.6+F@A(*off)
        for k in(1,-1): Q=F@rx(k*(1-fold)*70); S.plate(c+Q@A(0,2.4*k*fold,0),Q,[(-3.4,-2.5),(3.4,-2.5),(3.4,2.5),(-3.4,2.5)],.15,.2,PAPER)
        S.layer='body'
    return f
def cup(hand='L',tip=0):
    def f(S,j):
        s=1 if hand=='R' else -1; c=j.wr[s]+j.ad[s]*1.6+A(0,1.8,0); u=nrm(A(0,1,0)*math.cos(math.radians(tip))-j.Rh[:,0]*math.sin(math.radians(tip))); S.layer='item'; S.cone(c-u*2.6,c+u*2.6,1.9,1.9,SILV); S.cone(c+u*2.6,c+u*4.2,1.0,1.1,SILV); S.cone(c-u*1.6,c+u*1.4,2.15,2.15,LEATH); S.layer='body'
    return f
def build(p):
    S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind'])
    for s in(1,-1): leg(S,j,s,q)
    S.ell(W(0,.8,0),j.Rp,(5.2,5.2,6.2),PANT,2)
    g=S.grp(); S.ell(C(-.2,19.6,0),j.Rc,(5.8,8.2,7.8),COAT,3,g); S.ell(C(0,9.6,0),j.Rc,(5.0,8.0,6.0),COAT,3,g); S.ell(C(-.2,4.0,0),j.Rc,(5.3,3.6,6.3),COAT,2,g)
    S.cone(C(.2,26,0),C(1.0,33.0,0),3.0,2.8,SKIN); S.cone(C(1.6,25.2,0),C(2.0,29.8,0),3.9,3.4,SHIRT); S.ell(C(4.9,24.6,0),j.Rc,(1.5,3.0,2.4),SHIRT)
    # tall open collar
    for s in(1,-1): S.chain([C(-3.4,31.4,2.4*s),C(-.6,32.0,4.8*s),C(3.2,29.8,5.4*s),C(5.2,25.4,3.8*s)],[1.2,1.5,1.4,1.0],COAT,.6); S.chain([C(-3.2,28.0,3.0*s),C(0,28.4,4.8*s),C(3.8,27.0,4.0*s)],[1.8,2.0,1.7],COAT,.6); S.chain([C(5.4,25.4,3.6*s),C(6.4,20.6,3.8*s),C(5.6,16.0,1.0*s)],[1.1,1.3,.6],COATL,.5)
    S.chain([C(-3.4,31.4,2.4),C(-4.0,31.4,0),C(-3.4,31.4,-2.4)],[1.2,1.3,1.2],COAT,.5); S.chain([C(-3.2,28,3),C(-4.2,28,0),C(-3.2,28,-3)],[1.8,2.0,1.8],COAT,.5)
    for k in range(4): S.ell(C(5.7-.16*k,18.0-3.6*k,3.0),j.Rc,(.8,.8,.8),SILV)
    for s in(1,-1): S.chain([C(.6,31.8,5.4*s),C(3.5,29.9,5.9*s),C(5.7,25.4,4.4*s)],[.45,.45,.45],SILV,.1)
    # belt, and the strap that carries the quiver
    S.chain([C(5.2,5.0,3.6),C(5.7,4.8,0),C(5.0,5.0,-3.8),C(0,5.2,-6.8),C(-5.0,5.4,-3.6),C(-5.4,5.4,0),C(-5.0,5.4,3.6),C(0,5.2,6.8),C(5.2,5.0,3.6)],[1.25]*9,LEATH,.3); S.box(C(6.2,4.9,-.4),j.Rc,(.7,1.7,1.9),.4,SILV)
    S.chain([C(2.0,25.6,-7.2),C(5.8,19.0,-2.4),C(5.2,10.6,4.6),C(1.0,5.6,7.4)],[.9,.95,.95,.9],LEATH,.3); S.chain([C(2.0,25.6,-7.2),C(-5.0,21.0,-4.0),C(-5.6,11.0,3.4),C(-1.0,5.6,7.4)],[.9]*4,LEATH,.3)
    # long skirts, open in front, one split behind
    o=C(-.3,4.6,0); LG=q.get('skirt',36)
    for a,b,n in((26,178,9),(182,334,9)): cs=np.linspace(a,b,n); skirt(S,j,o,j.Rc,LG,8,cs,SKIRT,rad=(5.2,6.4),flare=7.0,side=2.6,wind=wd,tip=1+.03*np.sin(cs*.09),fold=1.9,nf=6.5,margin=1.1,legr=(4.9,4.5,4.4))
    # quiver on the right hip
    qd=nrm(j.Rp@A(-.52,.82,.10)+wd*.004); qc=W(-4.4,3.0,8.6); S.cone(qc-qd*13,qc+qd*9,2.7,3.3,LEATH); S.cone(qc+qd*7.6,qc+qd*9.6,3.7,3.8,SILV); S.cone(qc-qd*13.4,qc-qd*11.6,3.0,3.1,SILV); Fq=frame(qd,j.Rp[:,2])
    for k,(a,b) in enumerate(((1.2,.9),(-1.0,1.3),(.2,-1.4),(-1.7,-.6))[:q.get('left',4)]):
        t=qc+qd*(14.5+k%2*1.4)+Fq@A(0,a*1.2,b*1.2); S.cone(t-qd*6,t+qd*3,.55,.55,SHAFT)
        for r_ in(0,120,240): Q=Fq@rx(r_+k*30); S.plate(t+Q@A(-.4,1.1,0),Q,[(-2.6,-1),(2.4,-1),(2.4,.8),(-1.4,.6)],.1,.2,FLETQ)
    for s,k in((1,'R'),(-1,'L')):
        sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); g=S.grp(); S.ell(sh+j.Rc@A(0,-.6,-.8*s),j.Rc,(4.1,4.4,3.7),COAT,2,g); S.cone(sh,el,3.6,3.0,COAT,2,g)
        if s>0: S.cone(el,w-a*7.5,3.0,2.8,COAT,1.6,g); S.cone(w-a*8.6,w-a*7.2,3.4,3.6,GLOVE); S.cone(w-a*7.2,w-a*1,2.8,2.1,GLOVE); hand(S,w,j.ad[s],GLOVE,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
        else: S.cone(el,w-a*3.2,3.0,2.5,COAT,1.6,g); S.cone(w-a*9.2,w-a*2.8,3.2,2.6,LEATH); S.cone(w-a*8,w-a*7.4,3.4,3.3,SILV); S.cone(w-a*4.4,w-a*3.8,3.0,2.95,SILV); S.cone(w-a*3,w-a*1,2.0,1.9,SKIN); hand(S,w,j.ad[s],SKIN,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
    head(S,j.hc,j.Rh,q)
    if q.get('slung'):
        u=j.Rc@nrm(A(0,.86,.50)); bow(S,C(-7.6,16.0,1.0),u,j.Rc@A(1,0,0),None,0,wd,q['ph']); S.layer='body'
    elif q['wpn'] is not None:
        gp,u,f,pull,arr=q['wpn']; gp=j.wr[{'R':1,'L':-1}[gp]] if isinstance(gp,str) else A(*gp); pull=None if isinstance(pull,(int,float)) else j.wr[{'R':1,'L':-1}[pull]] if isinstance(pull,str) else A(*pull); bow(S,gp,A(*u),A(*f),pull,arr,wd,q['ph']); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
def tired(mk,at,T,Rh,a,sg,q):
    for s in(1,-1):
        if T(Rh@A(.8,0,.5*s))[2]<.35: continue
        x,y,z=at(6.0,-2.0,2.9*s); px=mk(x,y,z); px(0,0,(176,118,96))
FACE=Face(eye=(92,122,146),lash=(36,28,36),white=(246,244,238),brow=(74,76,88),mouth=(116,62,56),shade=(188,136,108),z=2.9,y=.4,my=-5.2,extra=tired)
def shot(p,layers=False,**k): return shoot(build,FACE,p,layers,**k)
STAND=dict(yaw=90,lean=1,pel=(0,47.2,0),fR=(-5.5,6.2,0),fL=(5.5,6.2,0),tR=14,tL=-14,hR=(-3,46,11),hL=(3,45,11),eR=(-1,-.2,-.4),eL=(1,-.2,-.4),gL='flat',aL=(-.8,-.5,.2),wind=(0,0,0),slung=1,mouth='shut',eyes='half')
