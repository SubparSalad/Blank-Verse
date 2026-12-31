"""Working folk, two: people who look after others. Apothecary, healer, clerk, postal carrier, chimney sweep, cobbler."""
from makers import *
CAST={}
# ================================================================ APOTHECARY: tall and slow-moving, a soft tower of a cap, wide sleeves, a belt of coloured bottles across his chest
SAGE=M('6d8757'); SAGED=M('46593b'); CAPO=M('c18a38'); CAPOD=M('8a5d24'); GLZ=lambda h:M(h,gloss=.45); BOTT5=[GLZ('b8443a'),GLZ('3f7fa8'),GLZ('d9a83a'),GLZ('6a4a8a'),GLZ('4f9a6a')]; MORT=Mat('3c3a46 5a5864 7e7b84 a5a19f c9c4b8'); MARB=Mat('6c6a72 98959a c4c0bd e6e1d8 fdfaf0',bias=.05)
def softcap(m,band):
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); S.cone(F.P(-1.0,4.6,0),F.P(-1.0,8.0,0),7.5*h,7.3*h,band,.4); 
        for y,x,r in((9.6,-1.2,7.6),(12.8,-1.8,7.3),(15.8,-3.0,6.4),(18.0,-4.8,4.8)): S.ell(F.P(x,y,0),F.Rh@rz(8),V(r,3.2,r)*h,m,1.8,g)
        S.ell(F.P(-6.4,18.6,0),F.Rh,V(1.7,1.6,1.7)*h,band)
    return go
def bandolier(F):
    b,S=F.b,F.S; t=b.tl; P=[]
    for i in range(7): u=i/6; z=6.6-13.6*u; y=t*(.98-.72*u); X=max(b.ch[0]*math.sqrt(max(.05,1-((y-t*.8)/b.ch[1])**2-(z/b.ch[2])**2*.7)),b.be[0]*math.sqrt(max(.05,1-((y-t*.36)/b.be[1])**2-(z/b.be[2])**2*.7)))+.9; P.append(F.C(X,y,z))
    S.chain([F.C(-2,t+2.2,6.6)]+P+[F.C(-b.be[0]*.7,t*.18,-6.4)],[1.5]*9,LEA,.2)
    for i in(1,2,3,4,5): q=P[i]+F.Rc@V(1.1,0,0); S.cone(q-F.Rc@V(0,1.4,0),q+F.Rc@V(0,.8,0),1.35,1.35,BOTT5[i-1]); S.cone(q+F.Rc@V(0,1.6,0),q+F.Rc@V(0,2.6,0),.75,.75,CREAM)
def satchel(m,flap=None,side=-1,k=1.0,sign=None,drop=-5,strap=True):
    def go(F):
        b,S=F.b,F.S; q=F.W(-.5,drop,(max(b.pz,b.be[2])+3.4*k)*side); R=F.Rp@rx(4*side); S.box(q,R,V(6.0,5.2,2.4)*k,.9,m); S.box(q+R@V(0,2.6,.6*side)*k,R,V(6.3,3.0,2.3)*k,.8,flap or m); S.box(q+R@V(0,.2,3.0*side)*k,R,V(1.1,1.0,.5)*k,.3,BRASS)
        if sign: sign(F,q+R@V(0,2.6,2.7*side)*k,R)
        if strap: S.chain([q+R@V(-4.5,4.6,0)*k,F.C(-b.ch[0]*1.02,b.tl*.62,1.0*side),F.C(-2.2,b.tl+2.6,-4.8*side),F.C(b.ch[0]*.95,b.tl*.80,-3.0*side),F.C(b.ch[0]*1.12,b.tl*.5,1.6*side),q+R@V(4.6,4.6,0)*k],[1.05]*6,m if flap is None else flap,.3)
    return go
def mortar(F,a=0,up=3.0,drop=0):
    c=F.w[-1]+V(0,up,0)+F.Rp@V(.6,0,0); S=F.S; S.cone(c-V(0,2.4,0),c+V(0,2.4,0),2.4,4.5,MORT); S.cone(c-V(0,3.6,0),c-V(0,2.6,0),2.9,2.2,MORT); S.ring(c+V(0,2.6,0),frame(F.Rp[:,0],F.Rp[:,2]),4.5,.8,MARB); S.ell(c+V(0,2.9,0),F.Rp,(3.8,.9,3.8),GREENV)
    if a is not None: w=F.w[1]; e=c+V(0,2.6-drop,0)+F.Rp@V(math.cos(a)*2.0,0,math.sin(a)*2.0); D=nrm(e-w); S.cone(w-D*5,e,1.2,1.7,MARB)
CAST['apothecary']=person('Apothecary','lean','deep',h_under(3.4,az=(-100,100)),'cfc8c0',title='one drop. I said one drop',trunk=T_(SAGE,(lambda x,y,z:(x>0)&(np.abs(z)<2.4),CREAM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-2.8)<.6),SAGED)),seat=M('4a4238'),colour=(82,104,64),hairm=SNOW,browm=SNOW,bodyx=dict(hip=39,tl=22.5,sw=8.2,hunch=8,ch=(5.2,7.6,7.4),be=(5.2,7,6.4)),
  legs=dict(m=M('54483c'),shoe='slipper',boot=CAPOD),arms=dict(kind='long',m=SAGE,wide=1,cuff=CAPO),hat=softcap(CAPO,CAPOD),beard=beard(2.6,.96,True),face=dict(nose='broad',eye=(56,38,28),age=1,glasses=None,earring=BRASS),
  extras=[robe(C_(SAGE,(lambda u,w:(w>.93)|(u<.035)|(u>.965),CAPO),(lambda u,w:patch(u,w,.24,.66,.03,.06),M('a86a8a')),(lambda u,w:patch(u,w,.27,.74,.02,.04,3),M('4f7fae'))),L=.80,open_=11,flare=6.4,fold=7),belt(M('8a4a5e'),4.0,1.6),bandolier,satchel(LEA,LEAD,1,.9)])
AP=CAST['apothecary']; mo=dict(hL=(.46,-.42,-.10),eL=(-.5,-.5,.9),gL='palm'); AP['stand']=dict(FOLDED,hpitch=2); AP['gait']=dict(step=.21,up=.09,bob=.9,arm=.22,lean=4,sway=1); AP['near']=dict(hR=(.30,-.56,-.12),eR=(-.6,-.2,1))
def flask(F,h,m,fill=.6,puff=0,tilt=0):
    c=F.w[h]+V(0,4.4,0)+F.Rp@V(1.0,0,0); S=F.S; R=F.Rp@rz(-tilt); S.ell(c,R,(3.7,3.6,3.7),m); S.cone(c+R[:,1]*3,c+R[:,1]*7.4,1.4,1.2,AQUA); S.ring(c+R[:,1]*7.6,frame(R[:,0],R[:,2]),1.3,.5,AQUA)
    for i in range(puff): S.ell(c+V(0,11+4.2*i,0)+F.Rp@V(1.2*math.sin(i*2),0,1.6*math.cos(i*2.3)),F.Rp,V(1,1,1)*(2.0+.9*i),M('c98ab0') if i%2 else M('a86ab0'))
    return c+R[:,1]*8
def pours2(F,k=0):
    e=flask(F,1,BOTT5[1],tilt=75 if k else 20); t=flask(F,-1,BOTT5[k and 3 or 0],puff=3 if k==2 else 0)
    if k==1: S=F.S; S.chain([e,e+(t-e)*.4+V(0,.6,0),t],[.7,.7,.6],BOTT5[1],.1)
def scales(F,t=0):
    w=F.w[-1]+V(0,1,0); S=F.S; S.cone(w,w+V(0,3.6,0),.6,.6,BRASS); X=nrm(F.Rp@V(.75,0,.62)); a=math.radians(t); U=X*math.cos(a)+V(0,1,0)*math.sin(a); c=w-V(0,3.4,0); S.cone(c-U*8.4,c+U*8.4,.75,.75,BRASS); S.cone(w,c,.7,.7,BRASS)
    for k in(1,-1):
        e=c+U*8.2*k; q=e-V(0,9.0,0); [S.cone(e,q+X*2.8*j,.35,.35,BRASS) for j in(1,-1)]; S.ell(q-V(0,.4,0),frame(X,V(0,1,0)),(3.7,1.1,3.4),BRASS); S.ell(q+V(0,1.2,0),F.Rp,(2.0,1.5,2.0),GREENV if k>0 else IRON)
gr=lambda a,dy=0,**k:P_(mo,dict(yaw=60,hpitch=-10,hL=(.56,-.62,-.04),eL=(-.5,-.4,1),hR=(.54+.05*math.cos(a),-.12+dy,-.02+.05*math.sin(a)),eR=(-.3,-.5,1),held=(mortar,a)),k)
AP['rows']=[('Grinds the leaves',[gr(0),gr(1.6,-.04),gr(3.1,mouth='smile'),gr(4.7,-.04)],'9 9 9 9'),
 ('A little of this',[P_(yaw=60,hpitch=-6,mouth='flat',hR=(.50,-.06,.24),eR=(-.3,-1,.7),hL=(.62,-.40,.06),eL=(-.4,-.7,.8),held=(pours2,0)),P_(yaw=60,hpitch=-8,eye='wince',mouth='flat',hR=(.54,.02,.06),eR=(-.3,-1,.7),hL=(.62,-.44,.06),eL=(-.4,-.7,.8),held=(pours2,1)),P_(yaw=60,lean=-7,hpitch=4,eye='wide',brow=2,mouth='oh',hR=(.44,-.14,.34),eR=(-.3,-1,.7),hL=(.72,-.30,.12),eL=(-.4,-.7,.8),held=(pours2,2))],'24 16 40'),
 ('Weighs it out',[P_(yaw=58,hpitch=-3,eye='open',mouth='flat',hL=(.90,.20,.14),eL=(-.1,-1,.5),hR=(.34,-.40,-.10),eR=(-.6,-.4,1),held=(scales,12)),P_(yaw=58,hpitch=-3,htilt=5,eye='side',brow=2,mouth='smile',hL=(.90,.20,.14),eL=(-.1,-1,.5),hR=(.34,-.40,-.10),eR=(-.6,-.4,1),held=(scales,0))],'24 40'),
 ('Sniffs, regrets it',[P_(yaw=64,hpitch=-6,eye='shut',mouth='flat',hL=(.42,-.10,-.16),eL=(-.2,-1,.8),hR=AP['near']['hR'],eR=AP['near']['eR'],held=(lambda F:bottle(F,-1,BOTT5[4]),)),P_(yaw=64,lean=-9,hpitch=12,eye='wince',brow=1,mouth='wobble',hL=(.82,-.16,.16),eL=(-.2,-1,.6),hR=(.30,.16,.12),eR=(0,-.6,1),gR='open',held=(lambda F:bottle(F,-1,BOTT5[4]),))],'30 40'),
 ('Take this one',[P_(yaw=58,lean=5,mouth='talk',brow=2,hL=(.84,-.12,.10),eL=(-.2,-1,.5),gL='palm',hR=(.42,.14,.24),eR=(-.1,-1,.5),gR='finger',held=(lambda F:bottle(F,-1,BOTT5[0]),))],'50')]+FEEL()+[('Thinks',think(),'60')]
# ================================================================ HEALER: warm and quick, white veil to the waist, cornflower dress, rust half-cape, a bag with a leaf on it
CORN=M('5b7fb8'); CORND=M('3b5888'); RUSTC=M('b0563a'); VEIL=Mat('8d8698 b7b0bb dcd6d6 f6f1e8 ffffff',bias=.06)
def leafsign(F,q,R): S=F.S; Q=frame(R@V(.7,.72,0),R[:,1]*1.0+R[:,0]*-.1); S.ell(q,Q,(2.1,1.05,.5),GREENV); S.cone(q-Q[:,0]*1.6,q-Q[:,0]*3.0,.45,.4,GREENV)
def veil(m,band,L=25):
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.7,2.6,0),F.Rh,V(8.0,7.8,7.9)*h,m,1.4,g,'cap'); ring_h(F,4.8,7.3,7.3,1.1,band,tip=15,x=-.9)
        for k in(1,-1): S.chain([F.P(-.6,3.6,7.4*k),F.P(-1.6,-2.8,7.3*k),F.P(-3.2,-8.8,7.0*k)],[1.5*h,1.9*h,1.7*h],m,.9,g)
        w=A(*F.p.wind); G=np.zeros((6,11,3)); 
        for i in range(6):
            for j in range(11): t=i/5; a=math.radians(-104+208*j/10); r=7.4*h+(2.6+1.3*math.sin(j*2.1+.5))*t; o=F.P(-1.7,3.0,0); G[i,j]=o+F.Rh@V(-math.cos(a)*r,0,math.sin(a)*r)*1.0+V(0,-L*t,0)+F.Rp@V(-1.0*t,0,0)+w*t**1.5*1.0
        S.cloth(G,.6,m,.6)
    return go
CAST['healer']=person('Healer','woman','brown',h_under(3.2,b='part',az=(-90,90)),'2f1d18',title='sit. Sit. Now tell me where it hurts',trunk=T_(CORN,(front(3.4,-9,18),VEIL),(vneck(20,4,.8),VEIL)),seat=CORN,colour=(66,98,152),bodyx=dict(sw=7.0,limb=.86),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=LEA),arms=dict(kind='rolled',m=CORN,cuff=VEIL),hat=veil(VEIL,RUSTC),face=dict(nose='small',eye=(76,50,32),lash=1),
  extras=[sskirt(C_(CORN,(lambda u,w:w>.94,CORND)),L=.84,flare=6.2,fold=9,depth=.13),sapron(C_(VEIL,(lambda u,w:(w>.86)&(w<.90),CORN)),L=.68,w=46,flare=5.8,tie=VEIL),shawl(RUSTC,.55),satchel(LEA,None,1,.95,leafsign)])
HE=CAST['healer']; HE['stand']=dict(FOLDED,htilt=4); HE['gait']=dict(step=.25,up=.09,bob=1.0,arm=.24); HE['near']=dict(hR=(.34,-.58,-.18),eR=(-.6,-.2,1))
def roll_(F,L=1,down=6):
    a=F.w[1]; b=F.w[-1]+V(0,2.0,0); S=F.S; X=F.Rp[:,2]; S.cone(b-X*1.8,b+X*1.8,2.5,2.5,VEIL); G=np.array([[a+X*1.5+V(0,0,0),a-X*1.5],[(a+b)/2+X*1.5-V(0,2.0*L,0),(a+b)/2-X*1.5-V(0,2.0*L,0)],[b+X*1.5+V(0,1.4,0),b-X*1.5+V(0,1.4,0)]]); S.cloth(G,.6,VEIL,.3); G=np.array([[a+X*1.5,a-X*1.5],[a+X*1.5-V(0,down,0)+F.Rp@V(1,0,0),a-X*1.5-V(0,down,0)+F.Rp@V(1.4,0,0)]]); S.cloth(G,.6,VEIL,.3)
def spoon(F): w=F.w[-1]; D=nrm(F.Rp@V(1,.10,0)); F.S.cone(w-D*2,w+D*7,.6,.5,STEEL); F.S.ell(w+D*8.4,frame(D,V(0,1,0)),(2.1,1.0,1.6),STEEL); F.S.ell(w+D*8.4+V(0,.7,0),F.Rp,(1.4,.6,1.2),BOTT5[0]); bottle(F,1,BOTT5[0])
def herb(S,q,F):
    r=np.random.default_rng(int(abs(q[0]*7+q[2]*3))%97); [S.chain([q,q+V(r.uniform(-1.4,1.4),3.4,r.uniform(-1.4,1.4)),q+V(r.uniform(-3,3),6.2,r.uniform(-3,3))],[.6,.8,.4],GREENV,.2) for i in range(2)]; S.ell(q+V(r.uniform(-2,2),6.4,r.uniform(-2,2)),F.Rp,(1.3,1.2,1.3),(M('b58ac8'),WHITE,M('e0b840'))[r.integers(3)])
def herbs(F): basket(F,F.w[-1]-V(0,8.6,0),6.4,5.5,WOODL,herb,True)
def cot(F,x=25):
    """a stool with a bowl of steaming water and folded cloths"""
    S=F.S; stool(F,15,x,7.6); c=G_(F,x,17,0); S.ell(c+V(0,1.6,0),F.Rp,(5.8,2.6,5.8),TERRA); S.ell(c+V(0,3.6,0),F.Rp,(4.6,1.2,4.6),WATER); [S.ell(c+V(0,8+4*i,0)+F.Rp@V(1.6*math.sin(i*2.2),0,1.2*math.cos(i*2)),F.Rp,V(1,1,1)*(1.2+.3*i),SUDS) for i in range(2)]
wr=lambda **k:P_(dict(yaw=44,bob=-13,sit=1,lean=12,hpitch=-14,fR=(-.34,0,.16),fL=(.28,0,.2),kR=(1,-.6,.2),kL=(1,.5,.2)),k)
HE['rows']=[('Rolls a bandage',[wr(hR=(.50,-.30,.24),hL=(.72,-.36,-.10),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=[(roll_,1),(cot,)]),wr(hR=(.58,-.10,.10),hL=(.66,-.40,-.08),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=[(roll_,.6),(cot,)]),wr(hR=(.46,-.38,.34),hL=(.74,-.30,-.08),eR=(-.4,-.6,1),eL=(-.4,-.6,1),mouth='smile',held=[(roll_,1.4),(cot,)])],'12 12 16'),
 ('One spoonful',[P_(yaw=54,lean=8,hpitch=-2,mouth='talk',brow=2,hL=(.80,-.04,.08),eL=(-.2,-1,.5),hR=(.34,-.46,.10),eR=(-.6,-.5,.9),held=(spoon,)),P_(yaw=54,lean=12,hpitch=-2,mouth='oh',brow=2,hL=(.90,.06,.06),eL=(-.2,-1,.5),hR=(.34,-.46,.10),eR=(-.6,-.5,.9),held=(spoon,))],'24 30'),
 ('Feels for a fever',[P_(yaw=52,lean=10,hpitch=-3,eye='sad',brow=1,mouth='flat',hL=(.90,.02,.06),eL=(-.2,-1,.4),gL='open',hR=(.34,-.58,-.18),eR=(-.6,-.2,1))],'50'),
 ('Carries herbs',[P_(p,hL=(.42,-.40,.20),eL=(-.7,-.5,.8),held=(herbs,)) for p in walk(24,HE)],'8 8 8 8'),
 ('Comes running',[P_(p,mouth='flat',brow=1) for p in RUN(14)],'6 6 6 6'),
 ('You’ll be fine',[P_(REST,yaw=62,eye='happy',mouth='smile',htilt=7,hL=(.62,-.10,.20),eL=(-.3,-1,.5),gL='open',hR=(.34,-.40,-.24),eR=(-.4,-.6,1))],'60')]+FEEL()
# ================================================================ CLERK: bent like a question mark, green eyeshade, collar to the ears, black ink-sleeves, a ledger he won't put down
MAUV=M('6e6480'); MAUVD=M('4a4258'); SHADE=M('3f8a5e',gloss=.3); INKB=Mat('15141c 26242f 3a3844 55525f 7d7a84'); LEDG=M('7a3434')
def eyeshade(F):
    S=F.S; h=F.b.hs; ring_h(F,3.8,7.7,7.6,1.0,SHADE,tip=8,x=-1.0); R=F.Rh@rz(-16); g=S.grp(); S.ell(F.P(5.6,3.4,0),R,V(6.4,.9,7.6)*h,SHADE,1.0,g)
def hicollar(m):
    def go(F): 
        o=F.nb+F.Rc@V(.4,2.4,0); F.S.cone(o-F.Rc@V(0,2.6,0),o+F.Rc@V(0,1.2,0),4.6*F.b.hs*.95,4.9*F.b.hs*.95,m); [F.S.tri(o+F.Rc@V(4.0,1.8,1.0*k),o+F.Rc@V(3.0,1.8,3.8*k),o+F.Rc@V(5.4,-3.0,2.0*k),.6,m,.2) for k in(1,-1)]
    return go
def ledger(F,h=1): R=F.Rc@rz(-14); q=F.w[h]+F.Rp@V(1.6,3.8,-1.8*h); book(F,q,R,4.8,6.6,LEDG); F.S.box(q+R@V(-3.8,0,0),R,(.8,6.7,1.7),.3,BRASS)
CAST['clerk']=person('Clerk','lean','pale',h_short('back',3.4,seed=14),'4a3a30',title='form nine. No, the other form nine',trunk=T_(MAUV,(lambda x,y,z:(x>0)&(np.abs(z)<.45),MAUVD),(lambda x,y,z:(x<=0),MAUVD),(vneck(23,7,.42),WHITE)),seat=M('4b4650'),colour=(96,86,116),bodyx=dict(hip=36,tl=21.5,sw=7.0,limb=.78,hunch=17,neck=8,pz=5.8,ch=(4.6,7.4,6.4),be=(4.8,7,5.8)),
  legs=dict(m=M('57515c'),shoe='shoe',boot=INKB),arms=dict(kind='long',m=WHITE,cuff=INKB),hat=eyeshade,face=dict(nose='long',eye=(84,100,96),jaw=.95),
  extras=[hicollar(WHITE),cravat(INKB),buttons(BRASS,3,1.4,.18,.5),lambda F:[F.S.cone(F.w[k]-F.a[k]*2.2,F.el[k]+F.a[k]*1.0,3.0,3.3,INKB,.5) for k in(1,-1)],lambda F:F.S.chain([F.P(2.4,-.6,-7.4),F.P(-3.0,.4,-8.2),F.P(-7.4,-1.4,-8.2),F.P(-10.4,-3.4,-7.6)],[.4,.7,1.4,.4],WHITE,.3)])
CL=CAST['clerk']; lg=dict(hR=(.30,-.34,-.10),eR=(-.6,-.5,1),held=(ledger,1)); CL['hold']=dict(lg); CL['stand']=dict(lg); CL['gait']=dict(step=.19,up=.08,bob=.8,arm=.16,lean=5); CL['holdw']=lambda i,s:dict(hR=(.30,-.34+(0,.02,0,.02)[i],-.10))
def desk(F,t=0,x=19,H=39,stampd=None):
    S=F.S; R=F.Rp@rz(-14); c=G_(F,x,H,0); S.box(c-V(0,3.6,0),F.Rp,(7.6,3.4,13),.6,WOOD); S.box(c+V(0,.8,0),R,(8.8,1.0,14),.4,WOODL)
    for a in(1,-1):
        for b in(1,-1): S.cone(G_(F,x+6*a,H-6,11*b),G_(F,x+6.8*a,1,11.6*b),1.4,1.2,WOOD)
    S.box(G_(F,x,10,0),F.Rp,(1.0,1.2,11),.3,WOOD); p=c+R@V(-.6,2.2,0); S.box(p,R,(6.2,.5,8.8),.2,PAPER); [S.cone(p+R@V(4.0-2.0*i,.9,-6.6),p+R@V(4.0-2.0*i,.9,-6.6+(12 if i<2 else 3+t)),.38,.38,INKB) for i in range(4)]
    q=c+R@V(6.6,2.4,-11); S.cone(q,q+V(0,3.0,0),1.9,1.5,INKB)
def qwrite(F): w=F.w[1]; S=F.S; S.cone(w+V(0,.6,0),w-V(0,2.8,0)+F.Rp@V(1.6,0,0),.45,.3,LEAD); S.chain([w,w+V(0,5.4,0)-F.Rp@V(2.0,0,-.6),w+V(0,11,0)-F.Rp@V(5.4,0,-1.0)],[.6,1.7,.4],WHITE,.3)
def stamper(F): w=F.w[1]; S=F.S; S.cone(w+V(0,2.0,0),w-V(0,1.5,0),1.4,1.2,WOODL); S.box(w-V(0,3.2,0),F.Rp,(2.3,1.3,2.3),.4,RED)
wrt=lambda x,z,t,**k:P_(dict(yaw=44,lean=8,hpitch=-14,hR=(x,-.34,z),eR=(-.5,-.4,1),hL=(.62,-.40,-.06),eL=(-.4,-.4,1),gL='open',held=[(desk,t),(qwrite,)]),k)
def sheaf(F,n=6,mess=0):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(1,1.6,0); r=np.random.default_rng(3)
    for i in range(n): F.S.box(c+V(0,1.7*i,0)+F.Rp@V(r.uniform(-1,1)*mess,0,r.uniform(-1.4,1.4)*mess),F.Rp@ry(r.uniform(-14,14)*mess),(4.6,.75,6.2),.2,PAPER if i%3 else WHITE)
def flying(F,k=0):
    r=np.random.default_rng(6)
    for i in range(9): 
        y=(34+i*8.0-22*k) if k<2 else 1.2; q=G_(F,12+r.uniform(-10,18),max(1.4,y),r.uniform(-14,16)); R=F.Rp@ry(r.uniform(0,90))@rz(r.uniform(-55,55)*(1 if y>2 else 0))@rx(r.uniform(-40,40)*(1 if y>2 else 0)); F.S.box(q,R,(4.4,.4,3.4),.2,PAPER if i%2 else WHITE)
CL['rows']=[('Writes it down',[wrt(.56,.16,0),wrt(.60,.06,3),wrt(.62,-.06,6),wrt(.46,.22,8,eye='side',hpitch=-4,mouth='smirk')],'9 9 9 20'),
 ('Stamps it',[P_(yaw=44,lean=2,hpitch=-6,brow=-1,mouth='flat',hR=(.42,.24,.10),eR=(-.2,-.4,1),hL=(.62,-.40,-.06),eL=(-.4,-.4,1),gL='open',held=[(desk,8),(stamper,)]),P_(yaw=44,lean=14,hpitch=-16,bob=-1,eye='wince',mouth='grin',hR=(.60,-.36,.08),eR=(-.5,-.2,1),hL=(.62,-.40,-.06),eL=(-.4,-.4,1),gL='open',held=[(desk,8),(stamper,)])],'16 20'),
 ('Too much paper',[P_(p,hR=(.50,-.56,.02),hL=(.50,-.56,.02),eR=(-.6,-.2,.8),eL=(-.6,-.2,.8),held=(sheaf,16,1.1),eye='side' if i%2 else 'open',brow=1) for i,p in enumerate(walk(26,CL))],'8 8 8 8'),
 ('Oh no',[P_(shock()[0],yaw=54,hR=(.40,.10,.40),hL=(.50,.10,.40),held=(flying,0)),P_(shock()[0],yaw=54,lean=-2,hR=(.40,.02,.36),hL=(.60,-.20,.36),mouth='wobble',held=(flying,1)),P_(sad()[0],yaw=54,lean=12,held=(flying,2))],'10 10 50'),
 ('Not today',[P_(lg,yaw=60,hpitch=6,eye='shut',brow=2,mouth='flat',hL=(.62,.04,.16),eL=(-.2,-1,.5),gL='open')],'50')]+[('Laugh',[P_(p,lg) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],lg)],'40'),('Sad',[P_(sad()[0],lg)],'60')]
# ================================================================ POSTAL CARRIER: always mid-stride; red cap and short red cape, a bag as big as she is, a brass horn
POSTR=M('bd3b30'); POSTRD=M('7c2420'); CREAMS=M('e0cfa6'); NAVP=M('38455f'); BAG=M('9a6a3a'); BAGD=M('6a4524')
def postcap(F):
    S=F.S; h=F.b.hs; R=F.Rh@rz(-5); g=S.grp(); S.cone(F.P(-.6,5.0,0),F.P(-.8,7.6,0),7.7*h,7.8*h,POSTRD,.4,g); S.ell(F.P(-1.0,8.8,0),R,V(8.8,2.7,8.7)*h,POSTR,1.2); S.ell(F.P(6.4,5.6,0),F.Rh@rz(-14),V(4.0,.9,5.8)*h,INKB,.3); S.ell(F.P(7.4,8.2,0),F.Rh,V(.8,1.7,1.9)*h,BRASS)
def envelope(S,c,R,k=1.0,seal=RED): S.box(c,R,V(3.6,2.5,.45)*k,.2,WHITE); [S.cone(c+R@V(3.2*a,2.1,.6)*k,c+R@V(0,-.1,.6)*k,.32,.32,CREAMS) for a in(1,-1)]; S.ell(c+R@V(0,-.2,.8)*k,R,V(.9,.9,.4)*k,seal)
def mailbag(F):
    b,S=F.b,F.S; satchel(BAG,BAGD,1,1.5,None,-6.5)(F); z=max(b.pz,b.be[2])+4.6; q=F.W(-.5,2.4,z)
    for i,(x,t) in enumerate(((-5,-14),(-.5,6),(4.4,20))): R=F.Rp@rz(t)@rx(8); S.box(q+F.Rp@V(x,2.4,-.8+.7*i),R,(2.6,4.0,.5),.2,WHITE if i!=1 else PAPER)
def horn(F,at=None,D=None):
    b,S=F.b,F.S; o=F.C(b.ch[0]+2.0,b.tl*.44,-2.6) if at is None else at; D=nrm(F.Rp@V(.25,-.35,-.9)) if D is None else D; U=nrm(np.cross(D,F.Rp@V(1,0,.2))); U=U if U[1]>0 else -U; S.chain([o,o+D*4,o+D*7-U*2.6,o+D*4.4-U*4.6,o+D*1.8-U*2.6,o+D*4.6-U*.6,o+D*11],[.7,.8,.9,.95,1.0,1.1,1.3],BRASS,.2); S.cone(o+D*11,o+D*14.4,1.3,3.5,BRASS); S.ell(o+D*14.6,frame(D,U),(.4,2.8,2.8),LEAD)
def cape_s(m,trim,L=11,sp=1.0):
    def go(F):
        b=F.b; y=b.tl*1.02; o=F.C(-.6,y,0); tube(F,o,F.Rc,b.ch[0]*.98,b.sw+2.2*b.limb,L,2.6*sp,C_(m,(lambda u,w:w>.86,trim)),9,351,rows=4,cols=24,fold=5,depth=.05,cover=False,sway=.8); g=F.S.grp(); F.S.ell(F.C(-.4,b.tl*1.0,0),F.Rc,(b.ch[0]*1.12,4.0,b.sw+2.6*b.limb),m,2,g); F.S.ell(F.C(-.2,b.tl*1.1,0),F.Rc,(b.ch[0]*.9,2.8,b.sw*.75),m,2,g); F.S.ell(F.C(b.ch[0]*1.12,b.tl*.98,0),F.Rc,(.9,1.2,1.2),BRASS)
    return go
CAST['postal_carrier']=person('Postal carrier','woman','tan',h_bob(8.6,'fringe',seed=8,flip=.5),'8a3d20',title='rain, hail, geese',trunk=T_(CREAMS,(lambda x,y,z:(x>0)&(np.abs(z)<.45),NAVP)),seat=NAVP,colour=(168,48,40),bodyx=dict(hip=37,sw=6.8,limb=.86,tl=19.5),
  legs=dict(kind='shorts',m=NAVP,shoe='boot',boot=LEA,cuff=CREAMS,sock=CREAMS),arms=dict(kind='rolled',m=CREAMS,cuff=POSTR,glove=None),hat=postcap,face=dict(nose='button',eye=(70,104,66),lash=1,blush=1),
  extras=[mailbag,cape_s(POSTR,CREAMS),belt(LEA,3.4,1.1,buckle=BRASS)])
PC=CAST['postal_carrier']; PC['stand']=dict(STRAPS,hR=(.12,-.70,.34),eR=(-.8,-.1,.8)); PC['gait']=dict(step=.32,up=.16,bob=1.3,arm=.40,lean=6); PC['near']=dict(hR=(.12,-.70,.34),eR=(-.8,-.1,.8))
def blowhorn(F): a=F.P(8.4,-4.4,0); D=nrm(F.w[-1]-a+V(0,2,0)); horn(F,a,D)
lett=lambda h,k=1.25:(lambda F:envelope(F.S,F.w[h]+V(0,2.4,0)+F.Rp@V(2.0,0,0),frame(F.Rp@V(.45,0,-.9),V(0,1,0))@ry(180),k))
def dig(F): S=F.S; q=F.w[1]; [envelope(S,q+F.Rp@V(x,y,z),F.Rp@rz(t),.9) for x,y,z,t in((-3,6,2,30),(4,9,1,-20),(1,13,3,60))]
bagrun=lambda yaw,**k:[P_(p,k) for p in RUN(yaw)]
PC['rows']=[('Runs the round',[P_(p,hL=(.92,.02+.08*(i%2),.16),eL=(-.2,-1,.5),held=(lett(-1),)) for i,p in enumerate(RUN(14))],'6 6 6 6'),
 ('Letter for you!',[P_(yaw=54,lean=5,mouth='laugh',eye='happy',hL=(.88,.04,.10),eL=(-.2,-1,.5),hR=PC['near']['hR'],eR=PC['near']['eR'],held=(lett(-1,1.35),)),P_(yaw=54,lean=2,mouth='smile',hL=(.84,-.06,.10),eL=(-.2,-1,.5),hR=PC['near']['hR'],eR=PC['near']['eR'],held=(lett(-1,1.35),))],'30 30'),
 ('Sounds the horn',[P_(yaw=40,lean=-2,hpitch=2,mouth='flat',hL=(.66,.20,-.18),hR=(.40,.14,-.20),eR=(-.2,-1,.8),eL=(-.2,-1,.6),held=(blowhorn,)),P_(yaw=40,lean=-9,hpitch=10,eye='shut',blush=1,mouth='flat',hL=(.66,.36,-.16),hR=(.38,.26,-.18),eR=(-.2,-1,.8),eL=(-.2,-1,.6),held=(blowhorn,))],'14 40'),
 ('It’s in here somewhere',[P_(yaw=58,lean=8,hpitch=-18,twist=10,hR=(.04,-.60,.36),eR=(-.8,.1,.9),hL=(.24,-.60,-.40),eL=(-.4,-.2,1),mouth='flat'),P_(yaw=58,lean=10,hpitch=-20,twist=12,hR=(.10,-.54,.40),eR=(-.8,.2,.9),hL=(.20,-.60,-.42),eL=(-.4,-.2,1),mouth='flat',brow=-1,held=(dig,))],'12 12'),
 ('Out of breath',[P_(yaw=52,lean=30,hpitch=8,bob=-4,eye='shut',mouth='oh',hR=(.30,-.86,.12),hL=(.30,-.86,.12),fR=(.06,0,.26),fL=(.04,0,.26)),P_(yaw=52,lean=34,hpitch=2,bob=-5,eye='shut',mouth='talk',hR=(.30,-.84,.14),hL=(.30,-.84,.14),fR=(.06,0,.26),fL=(.04,0,.26))],'16 16'),
 ('Salutes',[P_(yaw=64,lean=-4,hpitch=4,mouth='grin',hL=(.34,.50,.30),eL=(.3,-.3,1),gL='open',hR=PC['near']['hR'],eR=PC['near']['eR'])],'50')]+FEEL()
# ================================================================ CHIMNEY SWEEP: small, wiry, black from hat to heel but for an orange scarf; dented stovepipe hat, round brush over the shoulder
SOOTC=M('3d3a42'); SOOTD=M('27252d'); ROPEB=M('8a6a44'); SCARO=M('dd7a2c'); BRIST=Mat('121118 22212a 34333d 4c4b55 6d6b73'); SOOTP=Mat('211d22 332e33 474147 5e565a')
def sootface(l,loc,n,info):
    x,y,z=loc[:,0],loc[:,1],loc[:,2]
    if info=='skull': return (l,[((x>0)&(patch(z,y,3.9,-1.9,1.9,1.3)|patch(z,y,-3.4,3.6,2.1,1.1,2)),SOOTP)])
    if info=='jaw': return (l,[((x>0)&patch(z,y,-2.6,-1.0,1.7,1.5,1),SOOTP)])
    return l
def chimbrush(F,c,D,r=9.5):
    S=F.S; U=nrm(np.cross(D,V(.31,.2,.9))); W_=np.cross(D,U); g=S.grp()
    for i in range(22): a=i*2*math.pi/22; q=U*math.cos(a)+W_*math.sin(a); S.cone(c+q*1.2,c+q*r*(1.0 if i%2 else .90)+D*(.9 if i%2 else -.7),.95,.62,BRIST,.2,g)
    S.ell(c,frame(D,U),(1.8,2.6,2.6),WOOD); S.ell(c+D*1.6,frame(D,U),(1.0,1.2,1.2),IRON)
def shbrush(F,h=1): w=F.w[h]; e=F.C(-9.0,F.b.tl+20.5,F.b.sw*.9*h); D=nrm(e-w); F.S.cone(w-D*13,e,.95,.95,WOODL); [F.S.cone(w+D*t,w+D*(t+1.8),1.35,1.35,BRASS) for t in(8.5,)]; chimbrush(F,e,D)
def coilrod(F):
    b,S=F.b,F.S; c=F.C(-b.ch[0]-2.4,b.tl*.40,0); R=frame(F.Rc@V(0,0,1),F.Rc@V(0,1,0)); [S.ring(c+F.Rc@V(-.9*i,0,0),R,7.4-.5*i,.85,ROPEB) for i in range(3)]; S.chain([F.C(-2.0,b.tl+2.4,-4.4),F.C(b.ch[0]*.95,b.tl*.82,-2.4),F.C(b.ch[0]*1.08,b.tl*.48,2.0),F.C(b.be[0]*.3,b.tl*.16,b.be[2]+1.0)],[.95]*4,ROPEB,.2)
CAST['chimney_sweep']=person('Chimney sweep','man','fair',h_under(5.0,b='mess',az=(-108,108)),'a85a2a',title='shake his hand for luck, then wash yours',trunk=T_(SOOTC,(lambda x,y,z:(x>0)&(np.abs(z)<2.2),M('8d857c')),(lambda x,y,z:patch(z/16+.5,y/20,.76,.40,.12,.13),M('5f4a5e'))),seat=SOOTD,colour=(70,62,74),facem=(lambda m:m)(Mat(' '.join('%02x%02x%02x'%tuple(int(v) for v in c) for c in M(SKINS['fair'],bias=.20,gain=.8).r),bias=.21,gain=.8,pat=sootface)),bodyx=dict(hip=32,tl=18.5,sw=6.8,limb=.80,ua=11,fa=10.6,ch=(4.8,6.6,6.4),be=(4.4,6.2,5.4),pz=5.8,hs=1.10),
  legs=dict(m=SOOTD,shoe='boot',boot=INKB,kneewrap=M('6b5a48')),arms=dict(kind='long',m=SOOTC,cuff=SOOTD,glove=None),hat=tophat(SOOTC,SCARO,H=13.5,brim=9.6,top=5.7,tip=5),face=dict(nose='button',eye=(66,120,140),gap=1,ear=1.2),
  extras=[coat(C_(SOOTC,(lambda u,w:patch(u,w,.30,.62,.07,.20),M('6b5a48')),(lambda u,w:patch(u,w,.72,.5,.06,.16,3),M('5f4a5e'))),L=.40,open_=32,flare=4.0,rag=.12,fold=6),lapels(SOOTD),coilrod,scarf(SCARO,1,11)])
CS=CAST['chimney_sweep']; sb=dict(hR=(.34,-.36,.12),eR=(-.6,-.5,1),held=(shbrush,1)); CS['hold']=dict(sb); CS['stand']=dict(sb,hL=(.08,-.70,.10),eL=(-.8,0,1),htilt=-4); CS['gait']=dict(step=.30,up=.16,bob=1.5,arm=.36,lean=2); CS['holdw']=lambda i,s:dict(hR=(.34,-.36+(0,.03,0,.03)[i],.12))
def pushup(F,L=30): 
    a,b=F.w[1],F.w[-1]; D=nrm(b-a+V(0,9,0)); S=F.S; S.cone(a-D*10,b+D*L,.95,.95,WOODL); chimbrush(F,b+D*L,D,8.6)
def sootpuff(F,c,n,r,s=2.6,seed=2):
    q=np.random.default_rng(seed); g=F.S.grp(); [F.S.ell(c+F.Rp@V(q.uniform(-1,1)*r,0,q.uniform(-1,1)*r*.8)+V(0,q.uniform(-1,1)*r*.7,0),F.Rp,V(1,1,1)*s*q.uniform(.7,1.3),SOOTP if i%3 else SOOTC,1.0,g) for i in range(n)]
def hatoff(F):
    S=F.S; w=F.w[-1]; R=F.Rp@rz(-30); g=S.grp(); c=w+R@V(1,2.0,0); S.ell(c,R,(9.4,1.0,9.0),SOOTC); [S.ell(c+R@V(0,2+3.0*i,0),R,(5.8+.1*i,2.4,5.8+.1*i),SOOTC,1.0,g) for i in range(4)]; S.add(5,[*(c+R@V(0,2.4,0)),*R[:,0],*R[:,2],6.0,1.0,1.0],c,12,SCARO)
pu=lambda y,**k:P_(dict(yaw=46,hpitch=14,hR=(.34,y-.42,-.04),hL=(.44,y,-.16),eR=(-.3,-.5,1),eL=(-.3,-.8,1),fR=(-.06,0,.2),fL=(.10,0,.2)),k)
CS['rows']=[('Brush up the flue',[pu(.10,bob=-2,held=(pushup,20)),pu(.40,bob=1.0,mouth='grin',held=(pushup,18)),pu(.16,bob=-1.4,held=(pushup,20)),pu(.44,bob=1.2,eye='shut',mouth='grin',held=[(pushup,18),(lambda F:sootpuff(F,F.w[-1]+V(4,12,0),7,8,2.2),)])],'12 10 12 10'),
 ('Soot, coming down',[P_(sb,yaw=58,hpitch=10,eye='wide',brow=2,mouth='oh',held=[(shbrush,1),(lambda F:sootpuff(F,F.hc+V(3,16,0),12,9,3.0),)]),P_(sb,yaw=58,lean=4,bob=-2,hpitch=-8,eye='shut',mouth='flat',hL=(.30,.20,.10),eL=(0,-.3,1),held=[(shbrush,1),(lambda F:sootpuff(F,F.hc+V(4,2,6),22,13,3.6,5),)]),P_(sb,yaw=58,lean=10,hpitch=-8,eye='wince',mouth='shout',hL=(.44,-.02,-.22),eL=(-.1,-1,.8),held=[(shbrush,1),(lambda F:sootpuff(F,G_(F,10,16,4),9,14,2.4,8),)])],'14 24 24'),
 ('Tips his hat',[P_(sb,yaw=64,lean=8,hpitch=-6,eye='happy',mouth='grin',bare=1,hL=(.46,.10,.34),eL=(-.2,-1,.6),held=[(shbrush,1),(hatoff,)])],'50'),
 ('A lucky handshake',[P_(sb,yaw=50,lean=8,eye='open',mouth='grin',hL=(.86,-.16,.10),eL=(-.3,-1,.4),gL='open'),P_(sb,yaw=50,lean=9,eye='happy',mouth='laugh',hL=(.84,-.02,.10),eL=(-.3,-1,.4),gL='open')],'12 12'),
 ('Rooftop dance',[P_(sb,yaw=60,bob=2,tilt=-8,mouth='laugh',eye='happy',fR=(.05,0,.10),fL=(.30,.34,.30),hL=(.10,.30,.86),eL=(0,-1,.3),gL='open'),P_(sb,yaw=60,bob=-2,mouth='grin',fR=(.05,0,.2),fL=(-.05,0,.2),hL=(.20,-.40,.60),eL=(-.4,-.4,1)),P_(sb,yaw=60,bob=2,tilt=8,mouth='laugh',eye='happy',fL=(.05,0,.10),fR=(.30,.34,.30),hL=(.10,.30,.86),eL=(0,-1,.3),gL='open')],'10 6 10')]+[('Laugh',[P_(p,sb) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],sb)],'40'),('Sad',[P_(sad()[0],sb)],'60')]
# ================================================================ COBBLER: a round old woman hung with other people's shoes; magnifiers pushed up, leather apron, moss-green dress
MOSSG=M('6b7a3c'); MOSSGD=M('454f28'); HIDEL=M('a8743f'); LAST=M('c89a5c')
def shoe_(S,c,R,m,k=1.0,h=4.0): g=S.grp(); S.ell(c+R@V(1.4,0,0)*k,R,V(5.0,1.9,2.2)*k,m,1.0,g); S.ell(c+R@V(-1.8,1.0,0)*k,R,V(2.5,2.4,2.1)*k,m,1.0,g); S.cone(c+R@V(-1.8,1.4,0)*k,c+R@V(-2.0,h,0)*k,2.1*k,2.2*k,m,.8,g); S.box(c+R@V(.6,-1.8,0)*k,R,V(5.4,.6,2.1)*k,.3,SOLE); S.ell(c+R@V(-2.0,h+.3,0)*k,R,V(1.7,.5,1.7)*k,LEAD)
def hungshoes(F):
    b,S=F.b,F.S; t=b.tl
    for k,(m1,m2) in((1,(RED,M('4f6f8a'))),(-1,(M('8a5a34'),M('6b4a6e')))):
        a=F.C(-2.4,t+3.2,4.6*k); q=F.C(b.ch[0]*.98,t*.78,6.2*k); e=F.C(b.be[0]*1.12,t*.40,6.4*k); S.chain([a,F.C(1.6,t+2.8,5.6*k),q,e],[.6]*4,LEAD,.1); R=F.Rc@ry(-30*k)@rz(-52); shoe_(S,e-V(0,2.4,0)+F.Rc@V(.6,0,.6*k),R,m1,.86); a2=F.C(-b.ch[0]-1.2,t*.66,5.6*k); S.chain([a,a2],[.6]*2,LEAD,.1); shoe_(S,a2-V(0,3,0)-F.Rc@V(1.4,0,0),F.Rc@ry(180+30*k)@rz(-52),m2,.86)
def lens2(F): S=F.S; h=F.b.hs; ring_h(F,4.6,7.6,7.5,.85,LEAD,tip=8,x=-1.0); R=F.Rh@rz(30); [ (S.ring(F.P(6.0,6.8,2.7*k),frame(R[:,2],R[:,1]),2.2*h,.6*h,BRASS),S.ell(F.P(6.0,6.8,2.7*k),R,V(.6,1.9,1.9)*h,AQUA)) for k in(1,-1)]
CAST['cobbler']=person('Cobbler','gran','olive',h_bun('wisps',3.6,(-8.8,1.8)),'8a8288',title='you walk on the outside of your left foot',trunk=T_(MOSSG,(front(5.4,-9,15),HIDEL),(lambda x,y,z:(np.abs(np.abs(z)-4.6)<.9)&(y>13.5),HIDEL),(vneck(18.5,4,.8),CREAM)),seat=MOSSG,colour=(96,104,52),hairm=M('8a8288'),browm=GREYW,bodyx=dict(hip=26,tl=19,hunch=13),
  legs=dict(kind='stocking',m=RED,shoe='boot',boot=LEA,cap=BRASS),arms=dict(kind='rolled',m=MOSSG,cuff=CREAM),hat=lens2,face=dict(nose='bulb',fat=.8,age=1,eye=(66,54,44),chin=.5),
  extras=[sskirt(C_(MOSSG,(lambda u,w:w>.92,MOSSGD)),L=.78,flare=4.8,fold=8),sapron(C_(HIDEL,(lambda u,w:patch(u,w,.62,.44,.12,.13),M('7a5028')),(lambda u,w:patch(u,w,.30,.70,.10,.09,2),INKB),(lambda u,w:w>.93,M('7a5028'))),L=.66,w=58,flare=4.6,tie=LEAD),hungshoes])
CB=CAST['cobbler']; CB['stand']=dict(FOLDED,htilt=-4); CB['gait']=dict(step=.23,up=.10,sway=6,lean=4,arm=.22); CB['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
def lastpost(F,x=25,H=22,hit=0,nail=1):
    S=F.S; S.box(G_(F,x,1.4,0),F.Rp,(6.5,1.4,6.5),.5,WOOD); S.cone(G_(F,x,2,0),G_(F,x,H-3,0),1.9,1.6,IRON); c=G_(F,x,H,0); R=F.Rp@rz(180)@rx(0); g=S.grp(); S.ell(c+F.Rp@V(1.6,0,0),F.Rp,(6.0,2.2,2.7),TEALW,1,g); S.ell(c+F.Rp@V(-2.8,-.8,0),F.Rp,(2.8,2.6,2.5),TEALW,1,g); S.cone(c+F.Rp@V(-3.2,-1,0),c+F.Rp@V(-3.6,-6.4,0),2.5,2.7,TEALW,.8,g); S.box(c+F.Rp@V(.8,2.4,0),F.Rp,(6.6,.8,2.6),.4,HIDEL)
    if nail: q=c+F.Rp@V(2.4,3.0,0); S.cone(q,q+V(0,2.6 if not hit else 1.0,0),.45,.7,STEEL)
    if hit: bits(F,c+V(2,5,0),5,5,SPARK,4,.8)
def hamr(F,d=(1,.6,0),L=6.5): ham(F,F.w[1]-nrm(F.Rp@A(*d))*2.5,nrm(F.Rp@A(*d)),L)
ck_=lambda **k:P_(dict(yaw=32,bob=-6,sit=1,lean=9,hpitch=-14,fR=(.56,0,.46),fL=(.50,0,.46),kR=(.6,1,.7),kL=(.6,1,.7),hL=(.66,-.50,.02),eL=(-.4,-.3,1)),k)
seatg=(stool,15,-1,8.2)
def stitch(F,out=0):
    a,b=F.w[-1],F.w[1]; S=F.S; c=a+F.Rp@V(1.0,2.0,1.6); shoe_(S,c,F.Rp@ry(20)@rz(12),RED,1.35); e=c+F.Rp@V(-.4,1.6,2.6); S.chain([e,(e+b)/2-V(0,.8,0),b],[.45]*3,WHITE,.1); S.cone(b,b+nrm(e-b)*4.0,.5,.3,STEEL)
def hole(F,k=0): c=F.w[1]+F.Rp@V(2.4,3.0,-.4); S=F.S; R=F.Rp@ry(-50)@rz(74); shoe_(S,c,R,M('8a5a34'),1.4); q=c+R@V(2.6,-3.4,0); S.ell(q,R,(2.0,.5,1.7),LEAD); (S.cone(q,q-R[:,1]*4.6,1.0,.85,M(SKINS['olive'])) if k else None)
def pair_(F): c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.0,3.0,0); [shoe_(F.S,c+F.Rp@V(0,0,3.4*k),F.Rp,RED,1.3,5.6) for k in(1,-1)]
CB['rows']=[('Nails a sole',[ck_(hR=(.40,.36,.16),eR=(-.1,-.2,1),lean=6,held=[seatg,(lastpost,),(hamr,(-.2,1,0))]),ck_(hR=(.72,.06,.06),eR=(-.2,-.3,1),lean=12,held=[seatg,(lastpost,),(hamr,(.7,.7,0))]),ck_(hR=(.84,-.16,.04),eR=(-.3,-.4,1),lean=16,eye='wince',mouth='grin',held=[seatg,(lastpost,25,22,1),(hamr,(1,-.35,-.1))])],'14 4 14'),
 ('Stitches',[ck_(hR=(.50,-.34,.10),eR=(-.4,-.4,1),hL=(.56,-.44,-.06),held=[seatg,(stitch,)]),ck_(hR=(.36,-.02,.44),eR=(-.2,-.6,1),hL=(.56,-.44,-.06),hpitch=-10,held=[seatg,(stitch,)]),ck_(hR=(.24,.22,.62),eR=(0,-.8,1),hL=(.56,-.44,-.06),hpitch=-8,eye='side',held=[seatg,(stitch,)])],'12 10 16'),
 ('Finds the hole',[P_(yaw=58,hpitch=-2,eye='open',brow=2,mouth='flat',hR=(.66,-.26,.10),eR=(-.2,-1,.7),hL=(.70,-.40,-.02),eL=(-.3,-1,.7),held=(hole,0)),P_(yaw=58,lean=-3,hpitch=4,eye='side',brow=2,mouth='smirk',hR=(.66,-.22,.10),eR=(-.2,-1,.7),hL=(.70,-.30,-.04),eL=(-.3,-1,.7),held=(hole,1))],'30 40'),
 ('Good as new',[P_(yaw=58,lean=6,eye='happy',mouth='smile',hR=(.80,-.36,-.06),hL=(.80,-.36,-.06),eR=(-.3,-1,.6),eL=(-.3,-1,.6),gR='palm',gL='palm',held=(pair_,))],'50'),
 ('Looks at your feet',[P_(yaw=62,lean=14,hpitch=-26,eye='open',brow=-1,mouth='flat',hR=ONEHIP['hR'],eR=ONEHIP['eR'],hL=(.40,.02,-.26),eL=(.0,-1,.5)),P_(yaw=62,lean=2,hpitch=2,htilt=8,eye='shut',mouth='frown',brow=1,hR=ONEHIP['hR'],eR=ONEHIP['eR'],hL=(.58,-.18,.24),eL=(-.4,-1,.4),gL='palm')],'40 40')]+FEEL()
