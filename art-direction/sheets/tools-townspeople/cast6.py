"""A court by role, for any story and any name: king, queen, chancellor, herald, courtier (his and hers), palace servant, off-duty soldier, judge."""
from cast5 import *
CAST={}
KRED=M('96303a'); KREDD=M('661f2c'); FUR=Mat('9a8f8c c9bfb4 ece4d4 fffaee ffffff',bias=.12); SMOKE=M('5b5560')
FUR.pat=lambda l,loc,n,info:(l,[((np.abs((loc[:,2]+30)%5.2-2.6)<.75)&(np.abs((loc[:,1]+30+2.4*(np.floor((loc[:,2]+30)/5.2)%2))%4.8-2.4)<1.0),LEAD)]) if info is None else l
IVOR=Mat('a8908a d2bfae efe3cc fbf4e2 ffffff',bias=.14); IVRO=Mat('b894a0 dcc0c2 f4e4dc fdf5ec ffffff',bias=.14); LILAC=M('8a72b8'); LEMON=M('e4c860')
BROC=Mat('a8908a d2bfae efe3cc fbf4e2 ffffff',bias=.14); BROC.pat=lambda l,loc,n,info:(l,[((np.abs((loc[:,2]+60)%6-3)+np.abs((loc[:,1]+60)%8-4)*.8<1.15),GOLD)])
def furhem(m,w0=.88): return C_(m,(lambda u,w:w>w0,WHITE),(lambda u,w:(w>w0+.02)&(np.abs((u*17)%1-.5)<.13),LEAD),(lambda u,w:np.abs(w-w0)<.012,GOLD))
def sitT(**k): return P_(dict(yaw=60,bob=-7,sit=1,fR=(.50,0,.20),fL=(.50,0,.20),kR=(.6,1,.3),kL=(.6,1,.3)),k)
def throne(F,H=25,m=GOLD,cush=KRED,top=62):
    S=F.S; S.box(G_(F,-1,H-3,0),F.Rp,(9.5,3.0,12.5),.8,cush); S.box(G_(F,-1,H-6.6,0),F.Rp,(10,1.2,13),.5,m); S.box(G_(F,-11.5,H+15,0),F.Rp@rz(5),(1.6,20,11.5),1.0,cush); S.box(G_(F,-12.6,H+16,0),F.Rp@rz(5),(1.2,22,13),.8,m)
    for k in(1,-1):
        S.cone(G_(F,-11,2,12.5*k),G_(F,-14.5,top-6,12.5*k),1.5,1.4,m); S.ell(G_(F,-14.7,top-3.6,12.5*k),F.Rp,(2.2,2.4,2.2),m); S.cone(G_(F,8,1.6,12.5*k),G_(F,8,H+9,12.5*k),1.4,1.4,m); S.chain([G_(F,-12,H+10.5,12.5*k),G_(F,0,H+10,12.6*k),G_(F,9.5,H+9.5,12.5*k)],[1.5,1.6,1.9],m,.4); S.ell(G_(F,8,1.8,12.5*k),F.Rp,(2.4,1.7,2.0),m)
    S.ell(G_(F,-14.6,top-1,0),F.Rp,(1.6,4.6,5.4),m); S.ell(G_(F,-13.4,top-1,0),F.Rp,(1.6,2.4,2.4),RED)
def sceptre(F,h=1,d=(.12,1,.05),up=13,dn=9): w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*dn,w+D*up,.9,.9,GOLD); S.ell(w+D*(up+2.4),F.Rp,(2.4,2.4,2.4),GOLD); S.ell(w+D*(up+5.2),F.Rp,(1.3,1.7,1.3),RED); S.ell(w-D*dn,F.Rp,(1.3,1.3,1.3),GOLD)
INKP=Mat('a8946c d0bd93 ecdcb4 f8eecf fffbe8',bias=.12); INKP.pat=lambda l,loc,n,info:(l,[((np.abs(loc[:,1]%2.2-1.1)<.38)&(np.abs(loc[:,2])<3.6),M('7d6f78'))]) if info is None else l
def scroll(F,L=13,seal=1):
    a,b=F.w[1],F.w[-1]; c=(a+b)/2+F.Rp@V(1.6,0,0); S=F.S; Z=nrm(b-a) if np.linalg.norm(b-a)>3 else F.Rp@V(0,0,-1); S.cone(c-Z*6+V(0,2.6,0),c+Z*6+V(0,2.6,0),1.3,1.3,INKP); S.box(c+V(0,2.4-L/2,0)+F.Rp@V(.6,0,0),F.Rp@rz(6),(.35,L/2,4.8),.2,INKP); S.cone(c-Z*5.6+V(0,2.2-L,0),c+Z*5.6+V(0,2.2-L,0),1.2,1.2,INKP)
    for k in(1,-1): S.ell(c+Z*6.6*k+V(0,2.6,0),F.Rp,(1.1,1.1,1.1),GOLD)
    if seal: S.ell(c+V(0,3.6-L,0)+F.Rp@V(1.5,0,2.4),F.Rp,(1.0,1.5,1.5),RED)
def rolled(F,h=1): w=F.w[h]; D=nrm(F.Rp@V(.5,.5,0)); F.S.cone(w-D*6,w+D*8,1.5,1.5,PAPER); F.S.cone(w-D*.2,w+D*2.2,1.75,1.75,RED)
def goblet(F,h=1,m=GOLD): w=F.w[h]+F.Rp@V(1.4,1.4,0); S=F.S; S.cone(w-V(0,2.6,0),w+V(0,1,0),.8,.8,m); S.ell(w-V(0,2.8,0),F.Rp,(1.8,.6,1.8),m); S.cone(w+V(0,2.0,0),w+V(0,4.6,0),1.7,2.4,m); S.ell(w+V(0,6.4,0),F.Rp,(1.9,.5,1.9),PLUMD)
def chainof(m=GOLD,med=None,drop=.40):
    def go(F): b=F.b; S=F.S; p=lambda k:[F.C(-.5,b.tl+2.0,b.sw*.62*k),F.C(b.ch[0]*.98,b.tl*.84,b.sw*.66*k),F.C(b.ch[0]*1.18,b.tl*.62,b.sw*.40*k),F.C(b.ch[0]*1.22,b.tl*drop+1.6,0)]; [S.chain(p(k),[.85]*4,m,.2) for k in(1,-1)]; S.ell(F.C(b.ch[0]*1.26,b.tl*drop,0),F.Rc,(.9,2.2,2.2),med or m)
    return go
# ================================================================ KING
CAST['king']=person('King','man','olive',h_bob(6.6,'back',flip=.15),'8d8078',title='every four minutes, somebody wants a decision',trunk=T_(CREAM,(lambda x,y,z:(x>0)&(np.abs(z)<.6),GOLD)),seat=KREDD,colour=(120,38,46),bodyx=dict(sw=9.4,ch=(6.4,7.8,9.0),be=(7.2,7.4,8.0),pz=7.6,hand=1.15),
  legs=dict(m=KREDD,shoe='slipper',boot=GOLD),arms=dict(kind='long',m=KRED,cuff=WHITE),hat=crown(GOLD,RED,n=8,H=4.4,y=5.4,rad=7.8),beard=beard(5.6,1.02),face=dict(nose='long',age=1,eye=(86,84,96)),browm=M('6e645e'),base=dict(brow=2),
  extras=[robe(C_(BROC,(lambda u,w:w>.93,GOLD),(lambda u,w:(u<.03)|(u>.97),GOLD)),L=.86,open_=5,flare=3.4,fold=5),belt(GOLD,4.0,1.4),cloak(furhem(KRED),L=.95,open_=64,flare=6.6,cape=FUR,clasp=GOLD,fold=6),chainof(GOLD,GOLD,.50)])
KI=CAST['king']; KI['stand']=dict(hR=(.40,-.52,.02),eR=(-.6,-.4,1),held=(sceptre,),hL=(.10,-.80,.18)); KI['hold']=dict(held=(sceptre,)); KI['gait']=dict(step=.20,bob=.8,sway=1,lean=0); KI['holdw']=lambda i,s:dict(hR=(.40+(.05,.01,-.03,.01)[i],-.50,.10),eR=(-.6,-.4,1)); KI['sidex']=.10
th_=dict(hR=(.40,-.46,.34),eR=(-.7,-.3,.7),hL=(.40,-.46,.34),eL=(-.7,-.3,.7))
KI['rows']=[('On the throne',[sitT(**th_,held=(throne,)),sitT(**th_,hpitch=-6,eye='shut',held=(throne,)),sitT(**th_,hyaw=-24,eye='side',held=(throne,))],'60 20 40'),
 ('Bored on the throne',[sitT(hR=th_['hR'],eR=th_['eR'],hL=(.34,.10,-.02),eL=(.1,-1,.6),htilt=12,hpitch=-6,eye='side',brow=3,mouth='flat',held=(throne,)),sitT(hR=th_['hR'],eR=th_['eR'],hL=(.34,.10,-.02),eL=(.1,-1,.6),htilt=14,hpitch=-8,eye='shut',mouth='flat',held=(throne,))],'50 20'),
 ('Gives the order',[P_(yaw=56,mouth='talk',brow=1,hL=(.56,.22,.40),eL=(-.3,-.8,.8),held=(sceptre,-1,(.2,1,.1),13,8),hR=(.30,-.62,-.02),eR=(-.6,-.3,1)),P_(yaw=56,mouth='shout',brow=-1,lean=6,hL=(.66,.04,.30),eL=(-.3,-.9,.7),held=(sceptre,-1,(1,.16,0),13,8),hR=(.30,-.62,-.02),eR=(-.6,-.3,1))],'14 40'),
 ('Reads the treaty',[P_(yaw=64,hpitch=-10,hR=(.52,-.20,-.10),hL=(.52,-.20,-.10),eR=(-.4,-.8,.9),eL=(-.4,-.8,.9),held=(scroll,)),P_(yaw=64,hpitch=2,brow=3,mouth='frown',hR=(.52,-.24,-.10),hL=(.52,-.24,-.10),eR=(-.4,-.8,.9),eL=(-.4,-.8,.9),held=(scroll,))],'50 40'),
 ('A tired king',[P_(yaw=62,hpitch=-14,eye='shut',mouth='flat',brow=2,hR=(.36,.24,-.18),eR=(.0,-.8,1),hL=(.10,-.80,.18))],'60')]+FEEL()+[('A royal nod',[P_(yaw=66,hpitch=-14,eye='shut',mouth='smile',hR=(.40,-.52,.02),eR=(-.6,-.4,1),held=(sceptre,),hL=(.10,-.80,.18))],'40')]
# ================================================================ QUEEN
MIDB=M('2f3f6b'); MIDBD=M('1f2a4a'); SILV=Mat('5b5f70 8b91a3 bcc3cd e4e8ea ffffff',gloss=.35)
def fanruff(m,m2,r=11.5):
    def go(F):
        S=F.S; c=F.C(-2.2,F.b.tl+4.2,0); R=frame(-F.Rc[:,2],F.Rc@nrm(V(-.16,1,0))); P=lambda k,n=11:[(math.cos(math.radians(a))*r*k*(1+.05*(i%2)),math.sin(math.radians(a))*r*k*(1+.05*(i%2))) for i,a in enumerate(np.linspace(-12,192,n))]+[(0,-2.4)]
        S.plate(c,R,P(1.0),.35,.25,m); S.plate(c+R[:,2]*.0+F.Rc@V(.5,0,0),R,P(.80),.35,.2,m2)
    return go
def h_piled(tie=SILV):
    """a high braided crown of hair"""
    def go(F):
        cap(F,1.02); swept(F,(-3.0,9.0),6.4,2.1); bangs(F,'part',.7); S=F.S
        for j,(y,r,n) in enumerate(((8.2,5.4,12),(11.2,4.3,10),(13.6,2.9,7))): g=S.grp(); [S.ell(F.P(-2.4-.5*j+math.cos(a)*r,y+(.5 if i%2 else 0),math.sin(a)*r),F.Rh@ry(-math.degrees(a))@rx(28),V(1.7,1.7,2.3)*F.b.hs,F.hairm,.4,g) for i,a in enumerate(np.linspace(0,2*math.pi,n,endpoint=False))]
        S.ell(F.P(-3.6,14.6,0),F.Rh,V(2.6,2.0,2.6)*F.b.hs,F.hairm)
    return go
def tiara(m=SILV,gem=None):
    def go(F):
        ring_h(F,6.0,7.5,7.5,.9,m,tip=10,x=-.7); R=F.Rh@rz(10); h=F.b.hs
        for i,(a,H) in enumerate(((0,6.4),(26,4.4),(-26,4.4),(50,3.0),(-50,3.0))): a=math.radians(a); q=F.P(math.cos(a)*7.4-.7,6.6+math.cos(a)*1.0,math.sin(a)*7.4); F.S.cone(q,q+R[:,1]*H*h,1.3,.4,m); F.S.ell(q+R[:,1]*H*h*.98,R,(.9,.9,.9),gem or m)
    return go
from parts import ring_h
ICE=Mat('56709c 86a6cc b4d2e6 dceef4 f8ffff',bias=.12)
CAST['queen']=person('Queen','woman','deep',h_piled(),'1d1620',title='will not have that word used in front of a window',trunk=T_(MIDB,(lambda x,y,z:(x>0)&(np.abs(z)<.5+y*.20),SILV),(vneck(20.5,5,.9),M(SKINS['deep']))),seat=ICE,colour=(44,58,104),bodyx=dict(hip=40,tl=21,neck=7.4,be=(4.0,6.6,5.0)),
  legs=dict(kind='stocking',m=ICE,shoe='slipper',boot=SILV),arms=dict(kind='long',wide=1,cuff=SILV),hat=tiara(SILV,Mat('2a5a8a 3f82b8 74b4dc c0e4f4 ffffff',gloss=.4)),face=dict(nose='long',eye=(110,82,50),lash=1,earring=SILV),
  extras=[skirt(C_(MIDB,(lambda u,w:np.abs(u-.5)<.05+.09*w,ICE),(lambda u,w:(np.abs(u-.5)<.05+.09*w)&(((w*7)%1)<.16),SILV),(lambda u,w:np.abs(np.abs(u-.5)-.055-.09*w)<.011,SILV),(lambda u,w:(w>.93)&(np.abs(u-.5)>.06+.09*w),SILV)),L=.90,flare=9.6,fold=10,depth=.11),belt(SILV,4.6,1.1),fanruff(PEARL,SILV,17.5)])
QU=CAST['queen']; QU['stand']=dict(FOLDED,hpitch=4); QU['gait']=dict(step=.16,up=.05,bob=.4,arm=.08,lean=0); QU['near']=dict(hR=(.30,-.62,-.06),eR=(-.6,-.3,1))
qh=dict(hR=(.30,-.62,-.06),eR=(-.6,-.3,1))
QU['rows']=[('On the throne',[sitT(bob=-10,flare=.80,fR=(.30,0,.14),fL=(.30,0,.14),**th_,held=(throne,25,SILV,MIDBD)),sitT(bob=-10,flare=.80,fR=(.30,0,.14),fL=(.30,0,.14),**th_,eye='shut',held=(throne,25,SILV,MIDBD)),sitT(bob=-10,flare=.80,fR=(.30,0,.14),fL=(.30,0,.14),**th_,hpitch=5,hyaw=-20,eye='side',brow=2,held=(throne,25,SILV,MIDBD))],'60 6 40'),
 ('You may go',[P_(qh,yaw=60,hpitch=5,eye='side',brow=2,hL=(.62,.10,.10),eL=(-.3,-1,.5),gL='open'),P_(qh,yaw=60,hpitch=5,eye='shut',brow=2,hL=(.62,-.14,.42),eL=(-.3,-1,.5),gL='open')],'14 30'),
 ('Opens the festival',[P_(yaw=70,mouth='talk',hpitch=6,hR=(.40,.10,.72),hL=(.40,.10,.72),eR=(-.2,-.8,1),eL=(-.2,-.8,1),gR='palm',gL='palm'),P_(yaw=70,mouth='smile',hpitch=6,hR=(.24,.40,.74),hL=(.24,.40,.74),eR=(-.2,-.8,1),eL=(-.2,-.8,1),gR='open',gL='open')],'30 40'),
 ('A toast',[P_(qh,yaw=62,mouth='smile',hL=(.62,.14,.16),eL=(-.3,-1,.5),held=(goblet,-1,SILV)),P_(qh,yaw=62,hpitch=6,eye='shut',hL=(.36,.02,-.26),eL=(-.1,-1,.7),held=(goblet,-1,SILV))],'40 30'),
 ('A careful letter',[P_(yaw=62,hpitch=-10,hR=(.52,-.30,-.10),hL=(.52,-.30,-.10),eR=(-.4,-.8,.9),eL=(-.4,-.8,.9),held=(scroll,9,1)),P_(yaw=62,hpitch=2,eye='side',brow=3,mouth='flat',hR=(.52,-.36,-.10),hL=(.52,-.36,-.10),eR=(-.4,-.8,.9),eL=(-.4,-.8,.9),held=(scroll,9,1))],'50 50')]+FEEL()+[('Cold anger',[P_(REST,CROSSED,yaw=60,hpitch=6,eye='glare',brow=3,mouth='flat')],'60')]
# ================================================================ CHANCELLOR
INKB=M('35333f'); INKBD=M('22212b'); BONE=M('d8cba8'); VIO=M('6a4a7c')
def skullcap(m): 
    def go(F): F.S.ell(F.P(-1.6,4.6,0),F.Rh,V(7.4,5.4,7.3)*F.b.hs,m); F.S.ell(F.P(-2.0,10.1,0),F.Rh,V(1.0,.9,1.0)*F.b.hs,m)
    return go
def ledger(F):
    w=F.w[-1]; c=w+F.Rp@V(1.6,1.8,1.4); book(F,c,F.Rp@rz(24),5.0,8.4,VIO,True)
def keysat(F): S=F.S; q=F.W(1.0,1.4,F.b.pz+2.0); S.ring(q-V(0,1.6,0),frame(F.Rp[:,0],V(0,1,0)),2.0,.5,BRASS); [S.cone(q-V(0,3.4,0)+F.Rp@V(k*1.3,0,0),q-V(0,8.0,0)+F.Rp@V(k*2.2,0,0),.6,.6,BRASS) for k in(-1,0,1)]
wq=lambda F:F.S.chain([F.w[1]-F.Rp@V(-.8,2.0,0),F.w[1]+F.Rp@V(-1.4,4.0,.6),F.w[1]+F.Rp@V(-4.6,8.6,1.2)],[.4,1.1,.3],WHITE,.2)
CAST['chancellor']=person('Chancellor','lean','fair',h_under(4.6,az=(-104,104)),'b9b4b2',title='has already read it, twice',trunk=T_(INKB,(lambda x,y,z:(x>0)&(np.abs(z)<2.6),BONE)),seat=INKB,colour=(62,58,78),bodyx=dict(hunch=10,hip=39),
  legs=dict(m=INKBD,shoe='slipper',boot=INKBD),arms=dict(kind='long',wide=1,cuff=VIO),hat=skullcap(VIO),beard=lambda F:(goatee(5.2)(F)),face=dict(nose='hook',age=1,eye=(96,112,120)),browm=M('8d8886'),
  extras=[robe(C_(INKB,(lambda u,w:(u<.05)|(u>.95),BONE),(lambda u,w:w>.95,VIO)),L=.90,open_=5,flare=3.6,fold=6),lambda F:tube(F,F.C(-.6,F.b.tl*1.02,0),F.Rc,F.b.ch[0]*1.12,F.b.sw+2.4,8.0,2.6,VIO,30,330,rows=3,cols=20,fold=5,depth=.04,cover=False),chainof(GOLD,GOLD,.34),belt(LEAD,4.0,1.1),keysat])
CN=CAST['chancellor']; CN['stand']=dict(hR=(.42,-.44,-.34),hL=(.42,-.48,-.36),eR=(-.3,-.6,1),eL=(-.3,-.6,1),lean=3); CN['gait']=dict(step=.20,up=.06,bob=.5,arm=.12,lean=4)
CN['rows']=[('Writes it down',[P_(yaw=60,hpitch=-14,hL=(.50,-.40,-.04),eL=(-.5,-.6,.8),gL='palm',hR=(.56,-.24,-.16+z),eR=(-.2,-1,.6),held=[(ledger,),(wq,)]) for z in(-.06,.06,-.02)],'8 8 8'),
 ('Unrolls the law',[P_(yaw=62,hpitch=-6,mouth='talk',hR=(.56,-.08,-.10),hL=(.56,-.08,-.10),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(scroll,24)),P_(yaw=62,hpitch=6,eye='side',brow=2,mouth='flat',hR=(.56,-.08,-.10),hL=(.56,-.08,-.10),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(scroll,24))],'40 40'),
 ('A word in your ear',[P_(yaw=38,lean=18,hpitch=6,eye='side',mouth='talk',hL=(.44,.10,-.10),eL=(.0,-.9,.8),gL='open',hR=(.16,-.72,-.02)),P_(yaw=38,lean=18,hpitch=6,eye='side',mouth='smirk',hL=(.44,.10,-.10),eL=(.0,-.9,.8),gL='open',hR=(.16,-.72,-.02))],'16 16'),
 ('I think not',[P_(yaw=62,eye='shut',brow=2,mouth='flat',hyaw=h,hL=(.48,.16,.16),eL=(-.2,-1,.5),gL='finger',hR=(.20,-.66,-.14)) for h in(-10,10)],'10 10'),
 ('Bows',[P_(yaw=62,lean=30,hpitch=-10,eye='shut',hR=(.44,-.40,-.34),hL=(.44,-.44,-.36),eR=(-.3,-.6,1),eL=(-.3,-.6,1))],'50')]+FEEL()
# ================================================================ HERALD
AZUR=M('3f78a8'); SUNF=M('e0b040'); 
def tabard(m1,m2,L=.40):
    q=lambda f:(lambda u,w:((u<.5)!=(f<0)))
    def go(F):
        b=F.b; y=F.yw*.9; o=F.W(b.be[0]*.05,y,0); R=F.Rp@rz(-F.p.lean*.5)
        for a0,a1,f in((-58,58,1),(122,238,-1)): tube(F,o,R,b.be[0]*1.06+.7,max(b.pz,b.be[2])*1.02+.9,(b.hip+y)*L,3.6*F.p.flare,C_(m1,(lambda u,w,f=f:(u>.5),m2),(lambda u,w:(w>.93)|(u<.03)|(u>.97),GOLD)),a0,a1,rows=4,cols=14,fold=3,depth=.04,nk=1.4,lift=.4)
    return go
def trumpet(F,h=1,d=(1,.12,0),banner=1):
    S=F.S; w=F.w[h]; D=nrm(F.Rp@A(*d)); a=w-D*7; b=w+D*17; S.cone(a,b,.75,.9,BRASS); S.cone(b,b+D*4.6,1.0,3.4,BRASS); S.ell(b+D*6.8,frame(D,V(0,1,.01)),(.6,2.7,2.7),LEAD); S.ell(a,F.Rp,(1.1,1.1,1.1),BRASS)
    if banner: X=nrm(V(D[0],0,D[2])); c=w+D*9; S.box(c-V(0,6.4,0),frame(X,V(0,1,0)),(5.4,5.4,.35),.2,AZUR); S.box(c-V(0,6.4,0),frame(X,V(0,1,0)),(1.3,5.4,.6),.2,SUNF); S.box(c-V(0,12.0,0),frame(X,V(0,1,0)),(5.4,.6,.6),.2,SUNF)
def tucktrump(F): S=F.S; a=F.C(2,F.b.tl*.30,F.b.sw+2.6); D=nrm(F.Rp@V(.25,-1,0)); S.cone(a-D*9,a+D*11,.8,.9,BRASS); S.cone(a+D*11,a+D*15,1.0,3.0,BRASS)
CAST['herald']=person('Herald','man','brown',h_bob(5.0,'part',flip=.3),'2a1a16',title='what they said, only louder',trunk=T_(AZUR,(lambda x,y,z:(z*x>0),SUNF),(lambda x,y,z:np.abs(z)<.5,GOLD)),seat=WHITE,colour=(52,102,146),bodyx=dict(hip=38,limb=.92),
  legs=dict(m=Mat('8f8a90 bdb6b4 e0d9d0 f4eee2 fffdf6'),shoe='boot',boot=LEA,tuck=1,cuff=GOLD),arms=dict(kind='puff',m=SUNF,cuff=AZUR),hat=widehat(AZUR,GOLD,brim=9.4,crown=4.8,feather=RED,tip=6),face=dict(nose='small',eye=(74,54,40)),base=dict(brow=2),
  extras=[tabard(AZUR,SUNF),belt(LEA,4.0,1.2,buckle=GOLD),collar(WHITE)])
HE=CAST['herald']; HE['stand']=dict(hR=(-.02,-.86,.14),hL=(-.02,-.86,.14),hpitch=5,held=(tucktrump,)); HE['gait']=dict(step=.30,up=.16,bob=1.2,lean=0,arm=.40); HE['hold']=dict(held=(tucktrump,))
tr=lambda a,**k:P_(dict(yaw=22,hpitch=6+a,lean=-4,hR=(.60,.16+a*.01,-.30),eR=(-.2,-.9,.8),hL=HIPS['hL'],eL=HIPS['eL'],eye='shut',mouth='oh',blush=1,held=(trumpet,1,(1,.14+a*.012,-.02))),k)
HE['rows']=[('Sounds the trumpet',[tr(-6,mouth='flat',blush=0,eye='open'),tr(4),tr(6),tr(4)],'14 8 8 8'),
 ('Hear ye!',[P_(yaw=64,mouth='shout',brow=1,hpitch=6,hR=(.54,-.14,-.10),hL=(.54,-.14,-.10),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(scroll,16)),P_(yaw=64,mouth='talk',hpitch=-6,hR=(.54,-.14,-.10),hL=(.54,-.14,-.10),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(scroll,16))],'12 12'),
 ('Announces a guest',[P_(yaw=58,mouth='shout',hpitch=8,hL=(.70,.24,.52),eL=(-.2,-.8,.8),gL='palm',hR=BEHIND['hR'],eR=BEHIND['eR'])],'50'),
 ('Runs with news',[P_(p,hL=(.62,.30,.20),eL=(-.2,-1,.5),mouth='oh',held=(rolled,-1)) for p in RUN(14)],'6 6 6 6'),
 ('Out of breath',[P_(yaw=52,lean=34,hpitch=14,bob=-2+b,mouth='oh',eye='shut',hR=(.24,-.86,.20),hL=(.24,-.86,.20),eR=(-.6,0,1),eL=(-.6,0,1)) for b in(0,1.4)],'12 12'),
 ('Salutes',[P_(yaw=68,hpitch=5,hR=(.26,.36,.10),eR=(-.2,-.3,1),gR='open',hL=(-.02,-.88,.12))],'40')]+FEEL()
# ================================================================ COURTIER, his
PEACH=M('e0906a'); PEACHD=M('b0604a'); AQUA=M('4a9a94'); POWD=Mat('a49a9e cfc6c4 ece5dd fbf6ee ffffff',bias=.10)
def h_wig(tie=LEAD,rolls=3):
    """powdered, brushed back, with rolled curls over the ears and a bow at the neck"""
    def go(F):
        cap(F,1.05,m=F.hairm); swept(F,(-8.0,-1.0),5.8,2.4); S=F.S; h=F.b.hs
        for z in(-3.4,-1.2,1.2,3.4): lock(F,(5.0,5.6,z),(-.5,.8,z*.06),4.2,2.4,.05)
        for k in(1,-1): [S.cone(F.P(-2.8+.3*i,1.8-2.7*i,7.0*k),F.P(1.6-.2*i,1.8-2.7*i,6.8*k),1.55*h,1.55*h,F.hairm) for i in range(rolls)]
        c=V(-8.8,-2.4,0); lock(F,(-8.6,-2.4,0),(-.4,-.9,0),8.5,2.4,.05); [S.ell(F.P(*(c+V(-.3,.8,2.8*k))),F.Rh@rx(20*k),V(1.2,1.9,2.6)*h,tie) for k in(1,-1)]; S.ell(F.P(*c),F.Rh,V(1.5,1.6,1.6)*h,tie)
    return go
def mirror(F,h=-1): w=F.w[h]; q,u,v=facing(); c=w+V(0,7.6,0); F.S.cone(w-V(0,2.6,0),w+V(0,4.0,0),.85,.8,GOLD); F.S.ell(c,frame(u,v),(3.9,4.6,.8),GOLD); F.S.ell(c+q*.7,frame(u,v),(2.9,3.6,.6),SILV)
def hanky(F,h=-1,s=0): w=F.w[h]; S=F.S; G=np.zeros((4,4,3)); [G.__setitem__((i,j),w+F.Rp@V(.8+math.sin(i*1.1+s)*1.4,0,(j-1.5)*(.8+i*.7))-V(0,i*3.0,0)) for i in range(4) for j in range(4)]; S.cloth(G,.5,C_(WHITE,(lambda u,w_:w_>.86,PEARL)),.3)
CAST['courtier_man']=person('Court gentleman','lean','rosy',h_wig(LILAC),'d9d2cc',title='heard it from someone who heard it from someone',trunk=T_(LILAC,(lambda x,y,z:(x>0)&(np.abs(z)<3.8),LEMON),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-4.1)<.6),GOLD)),seat=LEMON,colour=(122,98,168),hairm=POWD,bodyx=dict(sw=7.0,hunch=0),
  legs=dict(kind='stocking',m=WHITE,shoe='shoe',boot=LEAD),arms=dict(kind='long',wide=1,cuff=LEMON),face=dict(nose='long',eye=(88,120,110),blush=1),base=dict(brow=2),
  extras=[coat(C_(LILAC,(lambda u,w:(u<.03)|(u>.97),GOLD),(lambda u,w:w>.94,GOLD),(lambda u,w:patch(u,w,.30,.30,.03,.07),GOLD),(lambda u,w:patch(u,w,.70,.30,.03,.07),GOLD)),L=.52,open_=36,flare=8.4,fold=7,depth=.12),cravat(WHITE),buttons(GOLD,4,(-2.6,2.6),.15,.6),lambda F:[F.S.ell(F.w[k]-F.a[k]*2.2,F.Rp,(2.6,1.4,2.6),WHITE) for k in(1,-1)],lambda F:[F.S.box(F.an[k]+(ry(-F.p.yaw)@V(6.0,1.6,0))*.8,F.Rp,(1.1,1.0,1.4),.3,GOLD) for k in(1,-1)]])
CM=CAST['courtier_man']; CM['stand']=dict(hR=(.10,-.52,.34),eR=(-.6,-.1,1),hL=(.40,-.40,.24),eL=(-.4,-.8,.8),htilt=-4,hpitch=4); CM['gait']=dict(step=.24,up=.12,bob=1.3,sway=3,arm=.22,lean=-2); CM['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
CM['rows']=[('The grand bow',[P_(yaw=60,lean=4,hR=(.40,.10,.66),eR=(-.2,-.6,1),gR='open',hL=(-.20,-.40,.60),eL=(-.4,-.2,1),mouth='smile'),P_(yaw=60,lean=38,hpitch=-6,eye='shut',mouth='smile',hR=(.50,-.50,-.20),eR=(-.2,-.4,1),gR='open',hL=(-.34,.10,.74),eL=(-.2,-.2,1),gL='open',fR=(.44,0,.10),fL=(-.16,0,.18),bob=-3)],'12 50'),
 ('Behind the hand',[P_(yaw=48,lean=8,eye='side',brow=2,mouth='talk',hL=(.42,.08,.10),eL=(.0,-.9,.8),gL='open',hR=HIPS['hR'],eR=HIPS['eR']),P_(yaw=48,lean=8,eye='happy',brow=2,mouth='laugh',hL=(.42,.08,.10),eL=(.0,-.9,.8),gL='open',hR=HIPS['hR'],eR=HIPS['eR'])],'14 14'),
 ('Checks the mirror',[P_(yaw=58,hL=(.62,.0,.20),eL=(-.3,-1,.5),held=(mirror,-1),hR=(.18,.24,.30),eR=(.0,-.2,1),gR='open',mouth='smile',htilt=5),P_(yaw=58,hL=(.62,.0,.20),eL=(-.3,-1,.5),held=(mirror,-1),hR=HIPS['hR'],eR=HIPS['eR'],eye='shut',mouth='smile',hpitch=8)],'20 40'),
 ('Waves a handkerchief',[P_(yaw=62,mouth='smile',hL=(.40,.40+a,.50),eL=(-.2,-.8,.8),held=(hanky,-1,s),hR=HIPS['hR'],eR=HIPS['eR']) for a,s in((0,0),(.10,1.6))],'8 8'),
 ('Dances',[P_(yaw=y,bob=b,twist=t,mouth='smile',eye='happy',hR=(.10,.44,.56),eR=(-.1,-.5,1),gR='open',hL=(.20,-.30,.70),eL=(-.4,-.5,1),gL='open',fR=fr,fL=fl,pR=-20) for y,b,t,fr,fl in((62,0,8,(.24,.10,.16),(0,0,.14)),(62,2,-8,(.02,.16,.16),(0,.04,.14)),(40,0,-8,(0,0,.14),(.24,.10,.16)),(62,2,8,(0,.04,.14),(.02,.16,.16)))],'8 8 8 8')]+FEEL()+[('Scandalised',[P_(yaw=56,lean=-10,eye='wide',brow=2,mouth='oh',hL=(.22,.10,-.14),eL=(-.2,-.6,1),gL='open',hR=(.10,-.10,.80),eR=(-.4,-.4,1),gR='open')],'40')]
# ================================================================ COURTIER, hers
MINT=M('8cc0a0'); MINTD=M('5a9078'); ROSEP=Mat('b98a98 dcb0b8 f0d0d2 fbe8e4 ffffff',bias=.10)
def h_tower(m2=None):
    def go(F):
        cap(F,1.03); S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.6,7.6,0),F.Rh,V(6.9,6.4,6.9)*h,F.hairm,1.4,g); S.ell(F.P(-2.4,13.6,0),F.Rh,V(6.2,6.2,6.4)*h,F.hairm,1.4,g); S.ell(F.P(-2.8,18.6,0),F.Rh,V(4.6,3.8,4.8)*h,F.hairm,1.4,g)
        for k in(1,-1):
            for i in range(3): S.cone(F.P(-4.2+.6*i,3.0+4.0*i,(7.2-.4*i)*k),F.P(1.2,4.0+4.0*i,(6.4-.4*i)*k),1.7*h,1.7*h,F.hairm)
            lock(F,(-3.6,-1.6,5.8*k),(.05,-1,.10*k),11,1.7,.0,curl=.3)
        [S.ell(F.P(4.4-.5*i,9.6+1.1*i,3.6-2.1*i),F.Rh,V(1.5,1.5,1.5)*h,(RED,WHITE,GOLD)[i%3]) for i in range(4)]; S.chain([F.P(-2,20,2),F.P(-5,26,2.4),F.P(-9.5,28,1.6)],[.8,1.8,.6],MINTD,.3)
    return go
def panniers(m,front_,trim):
    def go(F):
        b=F.b; o=F.W(b.be[0]*.05,F.yw*.75,0); [F.S.ell(F.W(0,-1.0,(b.pz+3.4)*k),F.Rp,(5.4,3.8,5.6),m,2) for k in(1,-1)]
        tube(F,o-V(0,1.5,0),F.Rp,b.be[0]*1.15,b.pz+7.6,(b.hip+F.yw*.75)*.90-1.5,4.8*F.p.flare,C_(m,(lambda u,w:np.abs(u-.5)<.10+.04*w,front_),(lambda u,w:(np.abs(u-.5)<.10+.04*w)&((w*4%1)<.22),trim),(lambda u,w:w>.94,trim)),-180,180,cols=33,fold=9,depth=.09)
    return go
def sweetbox(F): c=F.w[-1]+F.Rp@V(1.4,2.0,0); F.S.box(c,F.Rp,(3.4,1.6,4.2),.5,ROSEP); [F.S.ell(c+F.Rp@V((i%2-.5)*2.6,2.2,(i//2-1)*2.4),F.Rp,(1.1,1.0,1.1),(RED,LEAD,CREAM)[i%3]) for i in range(6)]
def quizz(F,h=1): w=F.w[h]; q,u,v=facing(); D=nrm(v+u*.2); F.S.cone(w-D*3,w+D*5,.6,.6,GOLD); F.S.ring(w+D*7.8,frame(u,v),2.6,.6,GOLD)
CAST['courtier_woman']=person('Court lady','woman','pale',h_tower(),'d8a0ac',title='fainted twice this season, both times on purpose',trunk=T_(MINT,(lambda x,y,z:(x>0)&(np.abs(z)<.8+y*.15),ROSEP),(lambda x,y,z:(x>0)&(np.abs(z)<.8+y*.15)&((y%5)<1.6),RED),(vneck(20,6,1.0),M(SKINS['pale']))),seat=IVRO,colour=(84,146,112),hairm=ROSEP,browm=M('a06a72'),bodyx=dict(be=(3.8,6.6,4.6),sw=6.4),
  legs=dict(kind='stocking',m=CREAM,shoe='slipper',boot=RED),arms=dict(kind='rolled',m=MINT,cuff=WHITE),face=dict(nose='small',eye=(80,120,130),lash=1,blush=1,earring=GOLD),
  extras=[panniers(MINT,IVRO,ROSEP),lambda F:F.S.ring(F.nb+V(0,.3,0),frame(F.Rc[:,0],F.Rc[:,2]),3.2,.7,RED)])
CW=CAST['courtier_woman']; wide=dict(hR=(.12,-.46,.60),eR=(-.6,-.2,1),hL=(.12,-.46,.60),eL=(-.6,-.2,1),gR='open',gL='open'); CW['stand']=dict(wide,htilt=4,hpitch=3); CW['gait']=dict(step=.14,up=.05,bob=.5,arm=.0,lean=0,sway=2); CW['holdw']=lambda i,s:dict(wide); CW['near']=dict(hR=wide['hR'],eR=wide['eR'])
CW['rows']=[('One more sweet',[P_(yaw=62,eye='side',hL=(.50,-.36,.10),eL=(-.5,-.8,.8),gL='palm',hR=(.56,-.22,-.02),eR=(-.3,-1,.7),gR='point',held=(sweetbox,)),P_(yaw=62,eye='happy',mouth='smile',hL=(.50,-.36,.10),eL=(-.5,-.8,.8),gL='palm',hR=(.36,.08,-.22),eR=(-.1,-1,.8),held=(sweetbox,))],'20 30'),
 ('Quite the coat',[P_(wide,yaw=58,hpitch=6,brow=2,hR=(.42,.18,-.16),eR=(.0,-.9,.9),held=(quizz,1)),P_(wide,yaw=58,hpitch=-8,brow=3,mouth='flat',hR=(.42,.10,-.16),eR=(.0,-.9,.9),held=(quizz,1))],'40 40'),
 ('Faints',[P_(yaw=62,lean=-8,hpitch=14,eye='shut',mouth='oh',hR=(.24,.40,-.10),eR=(.0,-.2,1),gR='open',hL=(-.10,-.50,.60),gL='open'),P_(yaw=62,lean=-24,hpitch=22,bob=-5,eye='shut',mouth='oh',hR=(.16,.44,.02),eR=(.0,-.2,1),gR='open',hL=(-.40,-.50,.50),gL='open'),P_(yaw=62,lean=-24,hpitch=8,bob=-5,eye='side',mouth='smirk',hR=(.16,.44,.02),eR=(.0,-.2,1),gR='open',hL=(-.40,-.50,.50),gL='open')],'16 40 20'),
 ('Curtsies',[P_(wide,yaw=70,bob=-7,lean=10,hpitch=-10,eye='shut',mouth='smile',flare=1.3,fR=(-.14,0,.12),fL=(.10,0,.12))],'50'),
 ('Dances',[P_(yaw=y,bob=b,tilt=t,eye='happy',mouth='smile',hR=(.20,.46,.44),eR=(-.1,-.5,1),gR='open',hL=(.14,-.46,.62),eL=(-.6,-.2,1),gL='open') for y,b,t in((66,0,4),(12,1.4,0),(-90,0,-4),(120,1.4,0))],'10 10 10 10')]+FEEL()
# ================================================================ PALACE SERVANT
LIVG=M('5a7a3e'); LIVGD=M('3c552a')
def cloche(F,h=-1,open_=0): c=F.w[h]+V(0,2.0,0)+F.Rp@V(1.0,0,0); S=F.S; S.ell(c,F.Rp,(8.0,.8,8.0),SILV); S.ell(c+V(0,1.6,0),F.Rp,(5.4,5.2,5.4),SILV); S.ell(c+V(0,7.4,0),F.Rp,(1.1,1.2,1.1),GOLD)
def candel(F,h=1,lit=3):
    S=F.S; w=F.w[h]; q,u,v=facing(); t=w+V(0,9,0); S.cone(w-V(0,5,0),t,.9,.8,SILV); S.ell(w-V(0,5.4,0),F.Rp,(2.8,.9,2.8),SILV)
    for i,k in enumerate((0,1,-1)): e=t+u*5.6*k+v*(3 if k==0 else 1.2); S.chain([t-V(0,2,0),t+u*3.4*k-V(0,1.6,0) if k else t,e],[.7]*3,SILV,.2); S.cone(e,e+V(0,4.4,0),.95,.9,WHITE); (flame(S,e+V(0,4.8,0),.8) if i<lit else None)
def taper(F,h=-1): w=F.w[h]; D=nrm(F.Rp@V(.4,1,0)); F.S.cone(w-D*2,w+D*8,.6,.5,WOODL); flame(F.S,w+D*8.4,.6)
def armcloth(F,h=-1):
    a=F.el[h]; w=F.w[h]; c=a+(w-a)*.55; X=nrm(V((w-a)[0],0,(w-a)[2])+V(1e-6,0,0)); F.S.box(c-V(0,3.6,0),frame(X,V(0,1,0)),(3.0,5.4,2.7),1.0,WHITE); F.S.box(c-V(0,7.4,0),frame(X,V(0,1,0)),(3.0,.5,2.9),.5,LIVG)
CAST['palace_servant']=person('Palace servant','man','tan',h_wig(LIVGD,2),'cfc6be',title='was never here, saw nothing',trunk=T_(LIVG,(lambda x,y,z:(x>0)&(np.abs(z)<3.6),CREAM),(lambda x,y,z:(x>0)&(np.abs(z)<3.6)&((z%2.4)<.9),GOLD)),seat=CREAM,colour=(80,112,54),hairm=POWD,browm=M('6a4a34'),bodyx=dict(sw=8.0,limb=.90),
  legs=dict(kind='stocking',m=WHITE,shoe='shoe',boot=LEAD),arms=dict(kind='long',cuff=GOLD,glove=WHITE),face=dict(nose='small',eye=(76,60,44)),
  extras=[coat(C_(LIVG,(lambda u,w:(u<.03)|(u>.97),GOLD),(lambda u,w:w>.94,GOLD)),L=.50,open_=52,flare=3.4,fold=3),cravat(WHITE),buttons(GOLD,3,(-4.4,4.4),.3,.8)])
PV=CAST['palace_servant']; PV['stand']=dict(hR=(-.02,-.86,.12),hL=(.40,-.36,.10),eL=(-.7,-.4,.5),hpitch=5,held=(armcloth,)); PV['gait']=dict(step=.24,bob=.4,arm=.14,lean=0); PV['near']=dict(hR=BEHIND['hR'],eR=BEHIND['eR'])
PV['rows']=[('Carries a silver dish',[P_(p,hL=(.52,-.02,.36),eL=(-.3,-1,.5),gL='palm',hR=(-.30,-.60,-.10),eR=(-.8,0,1),held=(cloche,-1)) for p in walk(40,PV)],'9 9 9 9'),
 ('Lights the candles',[P_(yaw=58,hL=(.60,-.34,.34),eL=(-.4,-.8,.8),hR=(.62,-.02,-.44),eR=(-.2,-1,.5),held=[(candel,-1,1),(taper,1)]),P_(yaw=58,hL=(.60,-.34,.34),eL=(-.4,-.8,.8),hR=(.40,-.26,-.10),eR=(-.4,-.8,.8),held=[(candel,-1,3),(taper,1)],mouth='smile')],'24 24'),
 ('This way, please',[P_(yaw=58,lean=10,hpitch=-6,mouth='talk',hL=(.62,-.28,.60),eL=(-.3,-.8,.8),gL='palm',hR=(-.30,-.60,-.10),eR=(-.8,0,1))],'50'),
 ('Did not hear that',[P_(BEHIND,yaw=66,hpitch=6,eye='open',brow=2),P_(BEHIND,yaw=66,hpitch=6,eye='side',brow=2,mouth='smirk')],'60 20'),
 ('Nobody is looking',[P_(yaw=62,hpitch=8,eye='shut',mouth='shout',hL=(.34,.14,-.16),eL=(-.1,-.8,1),gL='open',hR=(-.10,-.60,.46),eR=(-.6,.2,1)),P_(yaw=66,twist=14,mouth='smile',eye='happy',fR=(.20,.10,.18),pR=-15,hR=(.10,.34,.60),eR=(-.1,-.5,1),gR='open',hL=(.10,.34,.60),eL=(-.1,-.5,1),gL='open',bob=1.5)],'40 14')]+FEEL()
# ================================================================ OFF-DUTY SOLDIER
QUIL=M('b09a72'); QUIL.pat=lambda l,loc,n,info:l-.16*((np.abs((loc[:,1]+loc[:,2]+60)%4.4-2.2)<.35)|(np.abs((loc[:,1]-loc[:,2]+60)%4.4-2.2)<.35)) if info is None else l
SOLR=M('7a2f38')
def helmarm(F,h=-1,q=None):
    c=F.w[h]+F.Rp@V(1.6,1.6,4.6*(-1 if h<0 else 1)) if q is None else q; S=F.S; R=F.Rp@rz(10); S.ell(c+R[:,1]*2.0,R,(6.6,7.4,6.2),STEEL); S.ell(c-R[:,1]*1.0,R,(8.6,1.2,7.8),IRON); S.box(c+R[:,0]*6.4+R[:,1]*-2.6,R,(.6,3.4,1.0),.3,STEEL); S.box(c+R[:,1]*3.6,R,(6.9,.7,6.5),.3,BRASS)
    S.chain([c+R@V(4.6,8.0,0),c+R@V(0,11.6,0),c+R@V(-6.0,9.6,0),c+R@V(-9.4,3.4,0)],[1.4,2.4,2.2,.9],RED,.5)
def rag_(F): c=F.w[-1]; helmarm(F); w=F.w[1]; F.S.ell(w+F.Rp@V(1.2,-1.0,0),F.Rp,(2.4,1.2,2.4),CREAM)
def bench(F,H=18): S=F.S; S.box(G_(F,-1,H,0),F.Rp,(5.6,1.2,16),.5,WOODL); [S.cone(G_(F,-1+3*a,H,13*b),G_(F,-1+3.6*a,1,13.4*b),1.4,1.2,WOOD) for a in(1,-1) for b in(1,-1)]
def dice(F,k=0): t=G_(F,25,0,-3); drum(F.S,t,F.Rp,24,9,10.5,WOODL); [F.S.box(t+V(0,26+(11-4*i if k==0 else 0),0)+F.Rp@V(-2+4*i+k,0,2-4*i),F.Rp@ry(30*i+k*40)@rz(20*(1-k)),(1.7,1.7,1.7),.4,WHITE) for i in(0,1)]
CAST['off_duty_soldier']=person('Off-duty soldier','woman','fair',h_short('mess',3.6,seed=21),'5a3a26',title='not until sunrise, thank you',trunk=T_(QUIL,(lambda x,y,z:(x>0)&(np.abs(z)<1.6),CREAM),(vneck(21,8,.6),CREAM)),seat=SOLR,colour=(120,46,54),bodyx=dict(sw=8.4,limb=1.02,hip=37,tl=21,ch=(5.8,7.2,7.8),be=(5.2,6.8,6.6),bust=.9,hand=1.05,boot=1.02),
  legs=dict(m=SOLR,shoe='boot',boot=LEAD,tuck=1,cuff=LEA,strap=LEA),arms=dict(kind='rolled',m=CREAM,cuff=CREAM,wrap=LEA),face=dict(nose='broad',eye=(84,110,84),thick=1),base=dict(brow=2),
  extras=[lambda F:tube(F,F.W(.3,F.yw*.8,0),F.Rp,F.b.be[0]*1.04+.4,F.b.pz+.9,9.5,1.6,QUIL,16,344,rows=3,cols=22,fold=6,depth=.03),belt(LEA,3.6,1.5,buckle=STEEL),scarf(SOLR,1,8,1)])
OS=CAST['off_duty_soldier']; OS['stand']=dict(ONEHIP,held=(helmarm,-1),hL=(.10,-.56,.26),eL=(-.7,-.1,.9)); OS['gait']=dict(step=.27,up=.12,sway=3,bob=1.2,arm=.32); OS['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
sb=lambda **k:P_(dict(yaw=56,bob=-14,fR=(.48,0,.24),fL=(.42,0,.24),kR=(.6,1,.35),kL=(.6,1,.35)),k)
OS['rows']=[('Polishes her helmet',[sb(hpitch=-10,hL=(.42,-.52,-.04),eL=(-.5,-.4,1),hR=(.50,-.36+a,-.22+z),eR=(-.4,-.6,1),held=[(bench,),(rag_,)]) for a,z in((0,-.05),(.05,.03),(0,.08))],'7 7 7'),
 ('Rolls the dice',[P_(yaw=44,lean=16,hpitch=-8,hL=(.74,.02,.10),eL=(-.3,-.8,.8),gL='open',hR=HIPS['hR'],eR=HIPS['eR'],held=(dice,0)),P_(yaw=44,lean=10,hpitch=-8,mouth='laugh',eye='happy',hL=(.20,.56,.44),eL=(0,-.3,1),hR=HIPS['hR'],eR=HIPS['eR'],held=(dice,1))],'10 40'),
 ('A mug after the watch',[P_(yaw=60,mouth='smile',hR=(.56,.06,.20),eR=(-.3,-1,.6),held=(tankard,1),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=60,hpitch=12,eye='shut',hR=(.40,.14,-.20),eR=(-.1,-1,.8),held=(tankard,1),hL=HIPS['hL'],eL=HIPS['eL'])],'30 24'),
 ('Boots off the clock',[sb(lean=-14,hpitch=12,eye='shut',mouth='oh',fR=(.86,.02,.14),fL=(.80,.10,.10),hR=(-.10,.40,.42),eR=(-.2,-.2,1),hL=(-.10,.40,.42),eL=(-.2,-.2,1),held=(bench,)),sb(lean=-15.5,hpitch=14,eye='shut',mouth='oh',fR=(.86,.02,.14),fL=(.80,.10,.10),hR=(-.10,.40,.42),eR=(-.2,-.2,1),hL=(-.10,.40,.42),eL=(-.2,-.2,1),held=(bench,))],'50 50'),
 ('Captain’s coming!',[P_(yaw=68,hpitch=5,eye='wide',mouth='flat',hR=(.26,.36,.06),eR=(-.2,-.3,1),gR='open',hL=(-.02,-.88,.12))],'50')]+FEEL()
# ================================================================ JUDGE
JUD=M('8c2a34'); JUDD=M('5e1a26'); HORSE=Mat('a89c8e cfc4b2 ebe2d0 faf4e6 ffffff',bias=.10)
def h_fullwig():
    """long court wig in rows of small rolled curls"""
    def go(F):
        cap(F,1.07); S=F.S; h=F.b.hs
        for z in(-4,-1.4,1.4,4): lock(F,(4.6,6.0,z),(-.4,.7,z*.10),4.4,2.5,.05)
        for k in(1,-1):
            for j in range(6):
                for i in range(3): x=-5.4+3.1*i+.1*j; z=(7.0+.25*j)-(1.1 if i==0 else 0); S.ell(F.P(x+(.5*j if i==2 else 0),3.6-2.9*j,z*k),F.Rh,V(1.75,1.5,1.55)*h,F.hairm,.3)
        for j in range(6): [S.ell(F.P(-8.0,4.6-2.7*j,z+(1.2 if j%2 else 0)-.6),F.Rh,V(1.6,1.6,1.9)*h,F.hairm,.5) for z in(-4.6,-1.6,1.4,4.4)]
    return go
def desk(F,gav=0):
    S=F.S; S.box(G_(F,20,16,0),F.Rp,(6,15.5,17),.8,WOOD); S.box(G_(F,20,32.4,0),F.Rp,(7.4,1.2,18.4),.5,WOODL); [S.box(G_(F,26.2,16,9*k),F.Rp,(.5,11,6),.4,WOODL) for k in(1,-1)]; S.ell(G_(F,21,34.0,6),F.Rp,(3.0,.9,3.0),WOODL); S.box(G_(F,19,34.4,-7),F.Rp,(3.2,.8,4.4),.2,PAPER)
def gavel(F,h=1,d=(1,.4,0)): w=F.w[h]; D=nrm(F.Rp@A(*d)); X=F.Rp@V(0,0,1); X=nrm(np.cross(D,X)); S=F.S; S.cone(w-D*2.5,w+D*8,.9,.85,WOODL); t=w+D*8.6; S.cone(t-X*3.2,t+X*3.2,2.1,2.1,WOOD); S.cone(t-X*1,t+X*1,2.35,2.35,BRASS)
CAST['judge']=person('Judge','matron','olive',h_fullwig(),'cfc6b6',title='will hear the other side now',trunk=T_(JUD,(lambda x,y,z:(x>0)&(np.abs(z)<2.2),INKBD)),seat=JUD,colour=(126,38,48),hairm=HORSE,browm=M('7a6a5e'),bodyx=dict(hip=33,hand=1.15),
  legs=dict(m=INKBD,shoe='shoe',boot=INKBD),arms=dict(kind='long',wide=1,cuff=INKBD),face=dict(nose='hook',fat=.4,age=1,eye=(70,56,44),glasses=IRON),
  extras=[robe(C_(JUD,(lambda u,w:(u<.06)|(u>.94),INKBD),(lambda u,w:w>.93,INKBD)),L=.90,open_=4,flare=5.2,fold=7),lambda F:[F.S.box(F.C(F.b.ch[0]*1.14,F.b.tl*.80,1.5*k),F.Rc@rx(5*k),(.5,3.6,1.3),.3,WHITE) for k in(1,-1)]])
JU=CAST['judge']; JU['stand']=dict(FOLDED,brow=2); JU['gait']=dict(step=.20,up=.06,bob=.8,sway=3,arm=.14); JU['near']=dict(hR=(.30,-.62,-.06),eR=(-.6,-.3,1))
bn=lambda **k:P_(dict(yaw=50,hL=(.60,-.36,.10),eL=(-.5,-.4,1),hR=(.60,-.36,.10),eR=(-.5,-.4,1)),k)
JU['rows']=[('Order!',[bn(hL=(.50,.30,.34),eL=(-.3,-.6,.9),mouth='flat',held=[(desk,),(gavel,-1,(.1,1,0))]),bn(hL=(.62,-.08,.20),eL=(-.4,-.7,.8),mouth='shout',brow=-1,lean=8,held=[(desk,),(gavel,-1,(1,-.35,0))])],'12 14'),
 ('Hears the case',[bn(hpitch=-8,eye='open',brow=2,held=(desk,)),bn(hL=(.44,.02,-.10),eL=(.1,-1,.7),htilt=8,eye='side',held=(desk,))],'50 50'),
 ('Writes it down',[bn(hpitch=-14,hR=(.68,-.30,-.30+z),eR=(-.4,-.6,1),held=[(desk,),(wq,)]) for z in(-.04,.05)],'8 8'),
 ('Resting her eyes',[bn(hpitch=-18,eye='shut',mouth='flat',held=(desk,)),bn(hpitch=-21,bob=-.6,eye='shut',mouth='oh',held=(desk,))],'50 50'),
 ('Over the glasses',[P_(yaw=60,hpitch=-10,eye='glare',brow=3,mouth='flat',lean=6,hR=(.36,.08,.10),eR=(.0,-.9,1),hL=(.30,-.62,-.06),eL=(-.6,-.3,1))],'50'),
 ('The verdict',[P_(yaw=62,mouth='talk',hR=(.52,-.16,-.10),hL=(.52,-.16,-.10),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(scroll,14))],'40')]+FEEL()
