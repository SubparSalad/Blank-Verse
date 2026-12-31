"""More working folk, two: bookbinder, candle maker, gravedigger, dyer."""
from trades import *
CAST={}
def mid(F): return (F.w[1]+F.w[-1])/2
# ================================================================ BOOKBINDER: small round spectacles, ink-black oversleeves, and always more books than arms
BBLU=M('33456b'); BBLUD=M('222e4a'); BLOUSE=M('e6dcc6'); LAPR=M('9c6a3c'); LAPRD=M('6d4526'); AUB='8c3a22'
BOOKS=[M('7a2f2c'),M('2f5a48'),M('b07a2a'),M('4a3a6a'),M('2e4a74'),M('8a4a2a')]
def specs(F):
    S=F.S
    for k in(1,-1): q=F.P(8.3,-.3,2.9*k); S.ring(q,frame(F.Rh[:,2],F.Rh[:,1]),2.3,.42,IRON); S.cone(F.P(8.0,0,4.9*k),F.P(1.0,.4,7.8*k),.35,.35,IRON)
    S.cone(F.P(8.6,0,1.0),F.P(8.6,0,-1.0),.35,.35,IRON)
def bk(F,c,R,i,X=4.6,Z=6.4,t=1.7): S=F.S; S.box(c,R,(X,t,Z),.4,BOOKS[i%6]); S.box(c+R@V(.6,0,0),R,(X-.1,t-.6,Z-.5),.2,WHITE); [S.cone(c+R@V(-X-.1,-t,z),c+R@V(-X-.1,t,z),.5,.5,GOLD) for z in(-3,3)]
def stack(F,n=4,lean=0,dy=0):
    c=mid(F)+F.Rp@V(2.4,.6+dy,0)
    for i in range(n): bk(F,c+V(0,i*3.5,0)+F.Rp@V(lean*i*i*.34,0,(0,.9,-.7,.5,-.4,.8)[i%6]),F.Rp@ry((0,9,-7,5,-10,6)[i%6])@rz(-lean*i*3),i)
def fallbooks(F,k=1):
    stack(F,2)
    for i,(x,y,z,a) in enumerate(((13,40,8,35),(17,26,-7,-50),(10,56,-9,70),(20,8,6,12))[:2+k*2]): bk(F,G_(F,x,y if k else y+10,z),F.Rp@rz(a)@rx(a*.5),i+2)
def sewframe(F,x=19,H=24,cords=1):
    S=F.S; stool(F,15,x,9.0); Y=17.4
    for i in range(3): bk(F,G_(F,x,Y+i*2.2,0),F.Rp,i+1,5.0,7.0,1.0)
    for z in(-8,8): S.cone(G_(F,x+4,16,z),G_(F,x+4,35,z),1.0,1.0,WOODL)
    S.cone(G_(F,x+4,35,-8),G_(F,x+4,35,8),1.0,1.0,WOODL); [S.cone(G_(F,x+4,35,z),G_(F,x+4,23,z),.4,.4,THRD) for z in(-4,0,4)]
def needle(F,z=0):
    w=F.w[1]; S=F.S; S.cone(w+F.Rp@V(1.0,.4,0),w+F.Rp@V(6.4,2.0,0),.55,.2,STEEL); S.chain([w+F.Rp@V(1.4,.5,0),w+F.Rp@V(3,-5,-2),G_(F,19,24,z)],[.3]*3,WHITE,.1)
def press(F,a=0,x=27,H=26):
    S=F.S; S.box(G_(F,x,H-3,0),F.Rp,(9,1.6,13),.3,WOOD)
    for dx in(-7,7):
        for z in(-11,11): S.cone(G_(F,x+dx,1,z),G_(F,x+dx,H-4,z),1.3,1.3,WOOD)
    bk(F,G_(F,x,H+1,0),F.Rp,0,6.0,8.0,2.6); S.box(G_(F,x,H+5,0),F.Rp,(8,1.4,11),.3,WOODL)
    for z in(-10,10): S.cone(G_(F,x,H-2,z),G_(F,x,H+15,z),1.4,1.4,IRON)
    S.box(G_(F,x,H+15,0),F.Rp,(2.4,1.4,12),.3,IRON); S.cone(G_(F,x,H+6,0),G_(F,x,H+20,0),1.5,1.5,STEEL); P=lambda t:G_(F,x+math.cos(t)*11,H+20,math.sin(t)*11); S.cone(P(a),P(a+math.pi),1.0,1.0,IRON); S.ell(P(a),F.Rp,(1.8,1.8,1.8),BRASS); S.ell(P(a+math.pi),F.Rp,(1.8,1.8,1.8),BRASS)
def gild(F,glint=0):
    S=F.S; c=F.w[-1]+F.Rp@V(2.6,3.4,0); R=F.Rp@ry(-20); S.box(c,R,(2.0,8.0,5.6),.6,BOOKS[0]); [S.box(c+R@V(2.1,y,0),R,(.35,.6,4.8),.2,GOLD) for y in(-5,-2.4,3,5.6)]; w=F.w[1]; t=c+R@V(2.6,1.0,0); S.cone(w,t,.7,.5,WOODL); S.ell(t,F.Rp,(1.0,1.0,1.0),BRASS)
    if glint: bits(F,c+R@V(4,3,0),6,5,SPARK,7,.6)
def reading(F,turn=0):
    c=mid(F)+F.Rp@V(2.2,2.0,0); S=F.S; R=F.Rp@rz(52); book(F,c,R,4.6,7.4,M('c0503a'),True); [S.ell(c+R@V(1.0,-1.2,z),R,(1.4,.5,2.2),GOLD) for z in(-4,4)]; [S.box(c+R@V(3.6,1.4,z),R,(1.6,.5,3.0),.2,WHITE) for z in(-3.6,3.6)]
    if turn: S.cloth(np.array([[c+R@V(-4,1,0),c+R@V(4,1,0)],[c+R@V(-4,6.6,2.4),c+R@V(4,6.6,2.4)]]),.5,WHITE,.1)
CAST['bookbinder']=person('Bookbinder','woman','fair',h_bun('fringe',4.6,(-6.4,7.0),tie=LAPRD),AUB,title='binds them shut, reads them anyway',trunk=T_(BLOUSE,(vneck(20,3,.7),M(SKINS['fair']))),seat=BBLU,colour=(52,70,112),
  legs=dict(kind='stocking',m=BLOUSE,shoe='shoe',boot=LEAD),arms=dict(kind='long',m=BLOUSE,cuff=LEAD,wrap=Mat('121118 22212a 34333d 4c4b55 6d6b73'),wide=.4),face=dict(nose='button',eye=(70,104,66),lash=1,blush=1),
  extras=[sskirt(BBLU,L=.82,flare=5.4,fold=8,depth=.12),sapron(C_(LAPR,(lambda u,w:w>.93,LAPRD),(lambda u,w:(np.abs(u-.5)<.012)&(w>.2),LAPRD)),L=.60,w=56,flare=4.0,tie=LAPRD),collar(BLOUSE),specs])
BD=CAST['bookbinder']; bd=dict(hR=(.50,-.36,-.06),hL=(.50,-.36,-.06),eR=(-.3,-.8,1),eL=(-.3,-.8,1),gR='open',gL='open',held=(stack,4)); BD['hold']=dict(bd); BD['stand']=dict(bd); BD['gait']=dict(step=.23,up=.09,arm=.02,lean=-1,bob=.8); BD['holdw']=lambda i,s:dict(hR=(.50,-.36+(0,.03,0,.03)[i],-.06),hL=(.50,-.36+(0,.03,0,.03)[i],-.06),held=(stack,4,(0,.5,0,-.5)[i]))
bdw=lambda **k:P_(dict(yaw=34,fR=(-.12,0,.18),fL=(.14,0,.18),eR=(-.4,-.6,1),eL=(-.4,-.6,1)),k)
BD['rows']=[('Sews the pages',[wsit(yaw=34,lean=8,hR=r,hL=(.62,-.56,-.12),held=[(stool,13),(sewframe,),(needle,z)]) for r,z in(((.66,-.44,.02),4),((.50,-.20,.20),0),((.66,-.48,-.14),-4))],'14 12 14'),
 ('Turns the press',[bdw(lean=l,hpitch=-6,mouth=m,brow=b,eye=e,hR=(.72,.02,.20),hL=(.72,.02,-.16),held=(press,a)) for a,l,m,b,e in((1.2,6,'flat',0,'open'),(1.7,12,'grin',-1,'wince'),(2.2,18,'wobble',-1,'wince'))],'14 14 24'),
 ('Gilds the spine',[P_(yaw=56,lean=4,hpitch=-14,mouth='flat',eye=e,hR=(.62,-.14+d,-.10),eR=(-.3,-.8,1),gR='finger',hL=(.52,-.34,.02),eL=(-.4,-.8,1),held=(gild,g)) for d,e,g in((.10,'squint',0),(-.08,'squint',0),(0,'happy',1))],'14 14 30'),
 ('Reads one anyway',[P_(yaw=66,lean=2,hpitch=-14,eye=e,brow=b,mouth=m,hR=(.50,-.30,-.02),hL=(.50,-.30,-.02),eR=(-.3,-.8,1),eL=(-.3,-.8,1),gR='open',gL='open',held=(reading,t)) for e,b,m,t in(('open',0,'flat',0),('wide',2,'o',1),('happy',1,'smile',0))],'44 20 44'),
 ('One book too many',[P_(yaw=40,lean=-6,hpitch=10,eye='wide',brow=2,mouth='oh',hR=(.56,-.20,-.06),hL=(.56,-.20,-.06),eR=(-.3,-.8,1),eL=(-.3,-.8,1),gR='open',gL='open',fR=(-.08,0,.2),fL=(.24,.06,.2),held=(stack,6,1.5)),P_(yaw=40,lean=14,hpitch=-14,eye='wince',mouth='shout',hR=(.70,-.34,.14),hL=(.70,-.34,.14),eR=(-.3,-.6,1),eL=(-.3,-.6,1),gR='open',gL='open',held=(fallbooks,1))],'20 40')]+FEEL()
# ================================================================ CANDLE MAKER: young man in a wax-stiff apron, a rod of tapers hung by their wicks
WAXY=M('e8d28c'); WAXW=M('f2e6c0'); CPLUM=M('5c3f62'); CPLUMD=M('3f2a46'); CAPN=M('b85a34'); WICK=M('4a3a2a')
def taper(S,c,L,r,m=None): S.cone(c,c-V(0,L,0),r*.62,r,m or WAXY)
def dips(F,r=1.3,L=11,c=None,n=4,W=13):
    S=F.S; c=mid(F) if c is None else c; z=F.Rp@V(0,0,1); S.cone(c-z*W,c+z*W,1.0,1.0,WOOD)
    for i in range(n):
        q=c+z*(-W+3.4+i*(2*W-6.8)/(n-1))
        for dx in(-1.7,1.7): top=q+F.Rp@V(dx,-3.2,0); S.cone(q,top,.35,.35,WICK); taper(S,top,L,r)
def vat(F,x=26,fill=None,H=15,r=10): S=F.S; drum(S,G_(F,x,.6,0),F.Rp,H,r*.88,r,WOOD,3); [S.add(5,[*G_(F,x,H*t,0),*F.Rp[:,0],*F.Rp[:,2],r*(.90+.10*t)+.3,.8,1.0],G_(F,x,H*t,0),r*1.5,IRON) for t in(.22,.8)]; S.ell(G_(F,x,H+.6,0),F.Rp,(r*.84,.9,r*.84),fill or WAXW)
def dipping(F,y,r): vat(F); dips(F,r,11,G_(F,26,y,0),3,8.5)
def flame(S,q,k=1.0): S.ell(q+V(0,2.0*k,0),np.eye(3),(1.5*k,2.7*k,1.5*k),HOT); S.ell(q+V(0,1.4*k,0),np.eye(3),(.8*k,1.4*k,.8*k),SPARK)
def candle(F,h=-1,lit=0,L=10,smoke=0):
    S=F.S; a=F.w[h]+F.Rp@V(1.4,0,0); S.cone(a-V(0,2,0),a+V(0,L,0),1.9,1.7,WAXY); t=a+V(0,L+1.4,0); S.cone(a+V(0,L,0),t,.35,.35,WICK); S.ell(a-V(0,2.2,0),F.Rp,(3.4,.9,3.4),BRASS); S.ell(a+V(.0,L-1.0,0)+F.Rp@V(1.6,0,0),F.Rp,(.8,2.4,.8),WAXY)
    if lit: flame(S,t,lit)
    for i in range(smoke): S.ell(t+V(0,3+i*3.4,0)+F.Rp@V(math.sin(i*2.2)*1.8,0,0),F.Rp,V(1,1,1)*(1.1+.4*i),SMOKW)
def match_(F,lit=1): a=F.w[1]; t=F.w[-1]+F.Rp@V(1.4,11.4,0); d=nrm(t-a); e=a+d*min(8,np.linalg.norm(t-a)); F.S.cone(a,e,.5,.5,WOODL); (flame(F.S,e,.8) if lit else None)
def wicksnip(F,o=1):
    w=F.w[1]; t=F.w[-1]+F.Rp@V(1.4,11.8,0); D=nrm(t-w)
    for k in(1,-1): u=nrm(D+V(0,.3*o*k+.03*k,0)); F.S.cone(t-u*6,t,.8,.4,IRON); F.S.ring(t-u*7.6,frame(F.Rp[:,0],V(0,1,0)),1.4,.5,IRON)
def flatcap_(F): S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.0,5.6,0),F.Rh@rz(6),V(7.6,3.6,7.8)*h,CAPN,1.6,g); S.ell(F.P(5.6,4.4,0),F.Rh@rz(-8),V(4.4,.9,5.4)*h,CAPN,.8,g)
CAST['candle_maker']=person('Candle maker','man','tan',h_under(4.0,az=(-125,125)),'3a2416',title='early nights would ruin the business',trunk=T_(CPLUM,(vneck(21,6,.7),WAXW)),seat=M('6a5a48'),colour=(94,62,100),bodyx=dict(limb=.9,sw=7.8,hip=36,tl=20.5),
  legs=dict(m=M('6a5a48'),shoe='shoe',boot=LEA),arms=dict(kind='rolled',m=CPLUM,cuff=CPLUMD),hat=flatcap_,face=dict(nose='small',eye=(70,48,30),blush=1),
  extras=[sapron(C_(M('cdbb8e'),(lambda u,w:patch(u,w,.28,.72,.14,.11),WAXW),(lambda u,w:patch(u,w,.70,.44,.09,.10,2),WAXY),(lambda u,w:patch(u,w,.56,.90,.20,.08,4),WAXW),(lambda u,w:w>.95,M('9a8660'))),L=.68,w=60,flare=4.4,tie=M('8a6a44'))])
CM=CAST['candle_maker']; cm=dict(hR=(.56,-.26,.10),hL=(.56,-.26,.10),eR=(-.3,-.7,1),eL=(-.3,-.7,1),held=(dips,)); CM['hold']=dict(cm); CM['stand']=dict(cm); CM['gait']=dict(step=.24,up=.10,arm=.02,lean=0); CM['holdw']=lambda i,s:dict(hR=(.56,-.26+(0,.035,0,.035)[i],.10),hL=(.56,-.26+(0,.035,0,.035)[i],.10))
cmw=lambda **k:P_(dict(yaw=32,fR=(-.14,0,.18),fL=(.16,0,.18),eR=(-.4,-.6,1),eL=(-.4,-.6,1)),k)
CM['rows']=[('Dips the candles',[cmw(lean=l,bob=b,hpitch=p,mouth='flat',hR=(.72,a,.06),hL=(.72,a,.06),held=(dipping,y,r)) for l,b,p,a,y,r in((2,0,-10,-.08,40,.8),(22,-3,-18,-.60,22,1.3),(4,0,-10,-.06,40,1.6))],'18 24 30'),
 ('Trims the wick',[P_(yaw=56,lean=4,hpitch=-10,mouth='flat',eye=e,hR=(.50,.10,-.10),eR=(-.2,-1,1),hL=(.56,-.34,.0),eL=(-.4,-.6,1),held=[(candle,),(wicksnip,o)]) for o,e in((1,'open'),(0,'squint'))],'14 24'),
 ('Lights one',[P_(yaw=56,lean=2,hpitch=-6,eye=e,mouth=m,hR=r,eR=(-.2,-1,1),hL=(.56,-.34,.0),eL=(-.4,-.6,1),held=h) for r,e,m,h in(((.34,-.46,.20),'open','flat',[(candle,),(lambda F:(F.S.cone(F.w[1],F.w[1]+F.Rp@V(7,2,0),.5,.5,WOODL),flame(F.S,F.w[1]+F.Rp@V(7,2,0),.8)),)]),((.46,.12,-.08),'squint','o',[(candle,),(match_,)]),((.34,-.30,.14),'happy','smile',[(candle,-1,1.1)]))],'16 16 44'),
 ('Draught',[P_(yaw=56,lean=10,hpitch=-8,eye='side',brow=1,mouth='flat',hR=(.62,.0,-.34),eR=(-.1,-1,1),gR='open',hL=(.56,-.30,.0),eL=(-.4,-.6,1),held=(candle,-1,.8)),P_(yaw=56,lean=2,hpitch=-4,eye='shut',brow=2,mouth='frown',hR=(.20,-.70,.20),hL=(.56,-.30,.0),eL=(-.4,-.6,1),held=(candle,-1,0,10,3))],'24 50'),
 ('Hot wax',[P_(yaw=60,lean=-8,hpitch=4,eye='wince',mouth='shout',bob=1.2,fR=(.05,.12,.18),hR=r,eR=(-.2,-.8,1),gR='open',hL=(.56,-.34,.0),eL=(-.4,-.6,1),held=[(candle,-1,1.0),(lambda F:bits(F,F.w[1]+V(0,3,0),5,6,WAXW,9,.8),)]) for r in((.40,.22,.36),(.46,-.10,.44))],'8 8')]+FEEL()
# ================================================================ GRAVEDIGGER: an old beanpole in a long coat and a flat black hat; a spade, a lantern, no complaints
GCOAT=M('453c34'); GCOATD=M('2c261f'); GHAT=M('2a2630'); SCARF=M('7d8c4a'); GSTUB=Mat('6a6468 8d878a b0aaaa d2cdc8 f0ebe2'); MOUND=M('6e4c30'); STN=Mat('4a4a52 6a6a70 8b8a8c aaa8a6 c9c6c0')
def gravehat(F):
    if F.p.get('bare'): return
    S=F.S; h=F.b.hs; disc(F,3.9,12.0,11.2,1.0,GHAT,tip=-4,x=-.6); S.cone(F.P(-1.0,4.4,0),F.P(-1.3,9.4,0),6.8*h,6.0*h,GHAT,1.0); ring_h(F,5.4,6.9,6.8,.9,SCARF,x=-1.0)
def heldhat(F,h=-1): S=F.S; c=F.w[h]+F.Rp@V(2.4,.4,0); R=F.Rp@rz(78); S.ell(c,R,(10,1.0,9.4),GHAT); S.ell(c+R@V(0,2.6,0),R,(5.6,3.2,5.6),GHAT); S.ring(c+R@V(0,1.4,0),frame(R[:,0],R[:,2]),5.6,.7,SCARF)
def spade(F,t,a,load=0):
    """from the hand-grip point t down to the blade at a"""
    S=F.S; d=nrm(a-t); side=nrm(np.cross(d,F.Rp@V(1,0,.05))); S.cone(t,a-d*6,1.15,1.15,WOODL); S.cone(t-side*3.2,t+side*3.2,1.1,1.1,WOODL); R=frame(d,side); S.box(a-d*1.0,R,(5.6,4.4,.8),1.0,IRON); S.box(a+d*4.0,R,(1.0,3.8,.6),.4,STEEL)
    if load: g=S.grp(); [S.ell(a+V(x,2.2,z),F.Rp,(3.0,2.2,3.0),MOUND,1.4,g) for x,z in((-2,0),(2,1),(0,-2))]
def spadedown(F,x=13,z=9): spade(F,F.w[1]+V(0,3,0),G_(F,x,5,z))
def mound(F,x=30,z=0,k=1.0):
    g=F.S.grp(); [F.S.ell(G_(F,x+dx*k,2.0+dy*k,z+dz*k),F.Rp,V(r,r*.62,r)*k,MOUND,2.0,g) for dx,dy,dz,r in((0,0,0,7.4),(5,-.6,4,5.4),(-4,-.6,-5,5.4),(1,3.4,0,5.0))]; q=np.random.default_rng(8); [F.S.ell(G_(F,x+q.uniform(-10,10)*k,q.uniform(1,6.5)*k,z+q.uniform(-8,8)*k),F.Rp,V(1.7,1.4,1.7),M('8f6a46') if i%3 else LEAD) for i in range(14)]
def seatmound(F):
    g=F.S.grp(); [F.S.ell(G_(F,x,y,z),F.Rp,(rx_,ry_,rz_),MOUND,2.4,g) for x,y,z,rx_,ry_,rz_ in((-5,4,0,14,8,15),(-5,12,0,10,8,11),(-6,17,0,8,6,9),(-13,3,9,7,5,7),(-12,3,-10,8,5,7))]; q=np.random.default_rng(8); [F.S.ell(G_(F,q.uniform(-20,6),q.uniform(1,9),q.uniform(-16,16)),F.Rp,V(1.7,1.4,1.7),M('96704a') if i%3 else LEAD) for i in range(22)]
def stone(F,x=25,z=0): S=F.S; S.box(G_(F,x,8,z),F.Rp,(2.2,8,7),.6,STN); S.ell(G_(F,x,16,z),F.Rp,(2.2,5.0,7),STN); [S.cone(G_(F,x-2.3,y,z-4),G_(F,x-2.3,y,z+4-(i*2)),.4,.4,LEAD) for i,y in enumerate((13,10,7))]; [flower(S,G_(F,x-6,2.6,z+dz),F.Rp,1.9,FL5[c]) for dz,c in((-4,1),(2,3))]
def hiplantern(F):
    if F.p.get('nolamp'): return
    b=F.b; q=F.W(.5,-1.0,-(max(b.pz,b.be[2])+3.0)); S=F.S; S.box(q-V(0,3.6,0),F.Rp,(2.4,3.0,2.4),.6,FIREC); S.cone(q-V(0,.4,0),q+V(0,1.2,0),2.8,.9,IRON); S.box(q-V(0,7.0,0),F.Rp,(2.8,.7,2.8),.3,IRON); [S.cone(q+F.Rp@V(2.3*a,-6.6,2.3*b_),q+F.Rp@V(2.3*a,-.6,2.3*b_),.45,.45,IRON) for a in(1,-1) for b_ in(1,-1)]
CAST['gravedigger']=person('Gravedigger','oldm','pale',h_under(3.6,az=(-120,120),low=1),'b8b2ac',title='no complaints so far',trunk=T_(GCOAT,(front(.5,0),GCOATD),(vneck(20,5,.8),SCARF),(lambda x,y,z:(x>0)&(np.abs(z-1.6)<.55)&((y%4)<1.1)&(y<13),BRASS)),seat=GCOATD,colour=(70,62,52),browm=GSTUB,bodyx=dict(hip=40,tl=20,ua=13,fa=12.6,limb=.86,hs=1.12,sw=7.4,hunch=16),
  legs=dict(m=GCOATD,shoe='boot',boot=LEAD),arms=dict(kind='long',m=GCOAT,cuff=GCOATD),hat=gravehat,beard=moustache(1.3,1.3,GSTUB),face=dict(nose='hook',age=1,fat=0,eye=(90,104,112),jaw=1.0),
  extras=[lambda F:coat(C_(GCOAT,(lambda u,w:w>.95,GCOATD),(lambda u,w:patch(u,w,.72,.62,.07,.10),MOUND)),L=.22 if F.p.get('sit') else .66,open_=12,flare=4.0,fold=6)(F),belt(LEAD,3.0,1.3,buckle=BRASS),scarf(SCARF,1,9),hiplantern])
GD=CAST['gravedigger']; gd=dict(hR=(.40,-.52,.24),eR=(-.6,-.3,1),held=(spadedown,)); GD['hold']=dict(hR=gd['hR'],eR=gd['eR'],held=(spadedown,)); GD['stand']=dict(gd,hL=BEHIND['hL'],eL=BEHIND['eL']); GD['gait']=dict(step=.30,up=.11,arm=.22,lean=4,bob=.8); GD['holdw']=lambda i,s:dict(held=(lambda F:(lambda a:spade(F,a+F.Rp@V(5,-4,0),a+F.Rp@V(-24,21,0)))(F.w[1]+F.Rp@V(1,1,0)),),hR=(.46,-.20,.14),eR=(-.2,-1,.6))
def digpose(F,k):
    w=F.w[-1]; t=F.w[1]
    a=(G_(F,31,6,0),w+nrm(w-t)*16,w+nrm(w-t)*15)[k]; spade(F,t-nrm(a-t)*2,a,k==1); mound(F,31,0,.8)
    if k==2: bits(F,a+F.Rp@V(-3,6,0),10,9,MOUND,6,1.3)
gv=lambda **k:P_(dict(yaw=28,fR=(-.20,0,.2),fL=(.24,0,.2),eR=(-.4,-.4,1),eL=(-.4,-.4,1),brow=-1),k)
GD['rows']=[('Digs',[gv(lean=26,bob=-4,hpitch=-14,mouth='flat',hR=(.40,-.30,.14),hL=(.66,-.62,-.04),held=(digpose,0)),gv(lean=8,bob=-2,hpitch=-6,eye='wince',mouth='flat',hR=(.16,-.50,.14),hL=(.62,-.34,-.06),held=(digpose,1)),gv(lean=-10,hpitch=6,eye='shut',mouth='oh',hR=(.10,-.14,.30),hL=(.38,.36,.0),held=(digpose,2))],'18 14 16'),
 ('Mops his brow',[P_(yaw=58,lean=8,hpitch=p,eye=e,brow=b,mouth=m,hR=(.60,-.36,-.10),eR=(-.3,-.7,1),hL=l,eL=(0,-.5,1),gL='open',held=(spadedown,17,0)) for p,e,b,m,l in((-4,'shut',1,'oh',(.36,.34,-.14)),(2,'shut',2,'flat',(.36,.36,.16)))],'30 30'),
 ('Stops for lunch',[P_(yaw=52,bob=-16,sit=1,lean=6,hpitch=-6,open=30,fR=(.52,0,.28),fL=(.46,0,.28),kR=(.6,1,.5),kL=(.6,1,.5),hR=r,eR=(-.3,-.8,1),hL=(.40,-.60,.10),eL=(-.5,-.4,1),mouth=m,eye=e,nolamp=1,held=[(seatmound,),(lambda F:(bread(F.S,F.w[1]+F.Rp@V(1.6,1.0,0),F.Rp@V(.3,.2,-1),L),spade(F,G_(F,8,38,17),G_(F,13,4,17))),)]) for r,m,e,L in(((.52,-.46,-.02),'smile','open',10),((.40,.06,-.22),'o','shut',9),((.50,-.40,-.02),'flat','happy',7))],'30 24 36'),
 ('Raises the lantern',[P_(yaw=y,lean=4,hpitch=p,eye=e,brow=b,mouth='flat',nolamp=1,hL=h,eL=(-.1,-1,.8),hR=(.40,-.52,.24),eR=(-.6,-.3,1),held=[(spadedown,),(lantern,-1,4)]) for y,p,e,b,h in((40,2,'squint',-1,(.64,.34,.14)),(66,6,'wide',2,(.56,.42,.34)))],'40 40'),
 ('Pays respects',[P_(yaw=30,lean=8,hpitch=-20,eye='shut',mouth='flat',bare=1,fR=(-.24,0,.2),fL=(.22,0,.2),brow=1,hR=(.36,-.34,-.30),eR=(-.4,-.6,1),hL=(.40,-.36,-.26),eL=(-.4,-.6,1),held=[(stone,27),(heldhat,)]),P_(yaw=30,lean=28,bob=-8,hpitch=-16,eye='shut',mouth='smile',bare=1,fR=(-.24,0,.2),fL=(.22,0,.2),hR=(.70,-.66,.02),eR=(-.3,-.5,1),gR='finger',hL=(.30,-.46,-.20),eL=(-.4,-.6,1),held=[(stone,27),(heldhat,),(lambda F:flower(F.S,F.w[1]+F.Rp@V(2.6,0,0),F.Rp@rz(-30),2.2,WHITE),)])],'44 44')]+[('Laugh',laugh(),'8 8'),('Surprise',shock(),'40'),('Sad',sad(),'60')]
# ================================================================ DYER: broad and cheerful, ochre head wrap, blue to the elbows, a paddle taller than she is
LINEN=M('d8c9a4'); LINEND=M('a8946c'); IND=Mat('101c48 1c2e70 2c489c 4a6cc4 86a6e8',bias=.02); MADD=M('b83a34'); WELD=M('e0b030'); OCH=M('d88c24'); OCHD=M('a05f14')
def headwrap(F):
    S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.6,3.0,0),F.Rh,V(8.2,7.6,8.1)*h,OCH,1.4,g,'cap'); ring_h(F,4.0,7.5,7.5,1.3,OCHD,tip=14,x=-.9); S.ell(F.P(-3.4,10.4,0),F.Rh,V(6.0,4.4,6.6)*h,OCH,2.0,g,'cap'); S.ell(F.P(3.6,8.6,1.6),F.Rh,V(2.8,2.4,3.0)*h,OCHD,1.0)
    for k in(1,-1): S.chain([F.P(2.8,9.4,1.8),F.P(2.0,13.4,1.8+3.4*k),F.P(.4,14.4,1.8+6.0*k)],[1.6*h,1.7*h,.5],OCH,.6)
def paddle(F,a,b,blade=None):
    S=F.S; d=nrm(b-a); S.cone(a,b,1.1,1.2,WOODL); R=frame(d,nrm(np.cross(d,F.Rp@V(1,0,.05)))); S.box(b+d*4,R,(6.0,3.2,1.0),.9,blade or WOODL)
def paddleup(F): w=F.w[1]; paddle(F,w+V(0,28,0)+F.Rp@V(-1,0,0),w-V(0,w[1]-12,0)+F.Rp@V(2,0,1),IND)
def dyevat(F,x=27,m=None): vat(F,x,m or IND,19,11)
def stir(F,a): dyevat(F); t=G_(F,27+math.cos(a)*6,17,math.sin(a)*6); d=nrm(t-F.w[1]); paddle(F,F.w[1]-d*6,t,IND); F.S.ring(G_(F,27+math.cos(a)*3,20.4,math.sin(a)*3),frame(F.Rp[:,0],F.Rp[:,2]),5.4,.5,M('6f8ad0'))
def drips(F,c,n=6,seed=4,L=14,m=None): q=np.random.default_rng(seed); [F.S.ell(c+F.Rp@V(q.uniform(-2.5,2.5),-q.uniform(1,L),q.uniform(-4,4)),F.Rp,(.8,1.5,.8),m or IND) for i in range(n)]
def hang(F,a,b,L,m,wav=1.0):
    G=np.zeros((7,7,3))
    for i in range(7):
        for j in range(7): u=j/6; t=i/6; G[i,j]=a*(1-u)+b*u-V(0,L*t,0)+F.Rp@V(math.sin(u*10+wav)*1.6*t,0,0)
    F.S.cloth(G,.9,m,.4)
def liftcloth(F,y):
    dyevat(F); w=F.w[1]; e=G_(F,27,y,0); d=nrm(e-w); paddle(F,w-d*6,e,IND); c=e+d*3; z=F.Rp@V(0,0,5.4); L=min(e[1]-19,17); hang(F,c-z,c+z,L,IND); drips(F,c-V(0,L,0),7,4,max(2,c[1]-L-21))
def wring(F,k=0):
    S=F.S; a=F.w[1]; b=F.w[-1]; P=[a*(1-t)+b*t+F.Rp@V(math.sin(t*9+k*2)*1.8,math.cos(t*9+k*2)*1.8,0) for t in(0,.2,.4,.6,.8,1)]; S.chain([a+F.Rp@V(-2,-7,1)]+P+[b+F.Rp@V(-2,-7,-1)],[2.0,2.6,2.9,3.0,3.0,2.9,2.6,2.0],IND,.2); drips(F,(a+b)/2,8+k*3,3+k,22); S.ell(G_(F,14,1.2,0),F.Rp,(8,1.0,9),IND)
def dryline(F,k=0):
    S=F.S; x=29; [S.cone(G_(F,x,1,z),G_(F,x,54,z),1.4,1.4,WOOD) for z in(-24,24)]; S.cone(G_(F,x,53,-24),G_(F,x,53,24),.6,.6,LEA)
    for z,m,L in((-15,MADD,26),(0,IND,30+k*2),(15,WELD,24)): hang(F,G_(F,x,53,z-6),G_(F,x,53,z+6),L,m,z+k*2); S.ell(G_(F,x,53.6,z),F.Rp,(1.6,1.0,6.4),m)
def shoulderhank(F):
    b,S=F.b,F.S
    for k,m in enumerate((MADD,WELD,IND)):
        z=-(b.sw*.55+k*2.8); S.chain([F.C(b.ch[0]*1.05+.6,b.tl*.34,z),F.C(b.ch[0]*.9,b.tl*.82,z),F.C(0,b.tl+3.4,z),F.C(-b.ch[0]*.9,b.tl*.82,z),F.C(-b.ch[0]*1.05-.6,b.tl*.40,z)],[2.2,1.8,1.6,1.8,2.2],m,.3)
CAST['dyer']=person('Dyer','matron','deep',lambda F:None,'1c1214',title='blue to the elbows since spring',trunk=T_(LINEN,(vneck(20.5,5,.9),M(SKINS['deep'])),(lambda x,y,z:(x>0)&(((z+4)/2.6)**2+((y-9)/3.2)**2<1),IND)),seat=LINEND,colour=(36,58,130),
  legs=dict(kind='stocking',m=LINEND,shoe='clog',boot=WOODL),arms=dict(kind='short',m=LINEN,cuff=LINEND,wrap=IND,glove=IND),hat=headwrap,face=dict(nose='broad',fat=1.0,eye=(58,38,26),earring=GOLD,lash=1,blush=0),
  extras=[sskirt(M('b06a44'),L=.78,flare=6.0,fold=9,depth=.13),sapron(C_(LINEN,(lambda u,w:patch(u,w,.30,.56,.17,.14),IND),(lambda u,w:patch(u,w,.66,.34,.11,.12,2),MADD),(lambda u,w:patch(u,w,.74,.76,.14,.12,5),WELD),(lambda u,w:patch(u,w,.56,.66,.05,.10,7),IND),(lambda u,w:patch(u,w,.20,.82,.09,.05,9),MADD),(lambda u,w:patch(u,w,.46,.40,.10,.035,11),IND),(lambda u,w:patch(u,w,.82,.50,.035,.07,13),IND),(lambda u,w:patch(u,w,.40,.86,.04,.04,3),IND),(lambda u,w:w>.90,IND)),L=.66,w=64,flare=5.4,tie=LINEND),shoulderhank])
DY=CAST['dyer']; dy=dict(hR=(.40,-.40,.32),eR=(-.6,-.4,1),held=(paddleup,)); DY['hold']=dict(dy); DY['stand']=dict(dy,hL=ONEHIP['hR'],eL=ONEHIP['eR']); DY['gait']=dict(step=.23,up=.09,sway=5,arm=.26)
dyw=lambda **k:P_(dict(yaw=28,fR=(-.14,0,.2),fL=(.18,0,.2),eR=(-.4,-.5,1),eL=(-.4,-.5,1)),k)
DY['rows']=[('Stirs the vat',[dyw(lean=8+4*math.cos(a),hpitch=-10,mouth='smile' if i==2 else 'flat',hR=(.40+.08*math.cos(a),-.08,.06+.1*math.sin(a)),hL=(.64+.08*math.cos(a),-.30,-.10+.08*math.sin(a)),held=(stir,a)) for i,a in enumerate((0,2.1,4.2))],'12 12 12'),
 ('Lifts it out',[dyw(lean=l,hpitch=p,bob=b,mouth=m,eye=e,brow=br,hR=r,hL=h,held=(liftcloth,y)) for l,p,b,m,e,br,r,h,y in((14,-14,-2,'flat','open',0,(.34,-.34,.10),(.60,-.44,-.08),30),(-4,6,0,'grin','wince',-1,(.24,.00,.12),(.58,.04,-.10),46))],'24 36'),
 ('Wrings it out',[P_(yaw=54,lean=12,hpitch=-10,bob=-2,eye='wince',mouth=m,brow=-1,fR=(.0,0,.26),fL=(.06,0,.26),hR=(.52,-.34,.22),hL=(.52,-.34,.22),eR=(-.1,-.3,1),eL=(-.1,-.3,1),tilt=t,held=(wring,k)) for m,k,t in(('flat',0,4),('grin',1,-4))],'14 14'),
 ('Hangs it to dry',[dyw(yaw=32,lean=2,hpitch=8,eye=e,mouth=m,hR=(.74,r,.10),hL=(.74,l,.10),gR='open',gL='open',held=(dryline,k)) for r,l,k,e,m in((.20,-.08,0,'open','flat'),(-.14,.16,1,'happy','smile'))],'24 24'),
 ('Those are not coming off',[P_(yaw=66,lean=0,hpitch=-14,eye=e,brow=b,mouth=m,hR=(.60,-.24,.14),hL=(.60,-.24,.14),eR=(-.3,-.8,1),eL=(-.3,-.8,1),gR=g,gL=g) for e,b,m,g in(('open',0,'flat','palm'),('side',2,'wobble','open'))]+[P_(yaw=66,hpitch=8,htilt=8,eye='shut',brow=2,mouth='smirk',hR=(.30,-.36,.56),hL=(.30,-.36,.56),eR=(-.5,-1,.3),eL=(-.5,-1,.3),gR='palm',gL='palm')],'30 30 44')]+FEEL()
