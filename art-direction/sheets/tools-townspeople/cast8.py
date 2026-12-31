"""Village gatherings and daily life: bridesmaid, best man, lantern bearer, reveller, patient, mourner, town gossip and idler."""
from cast7 import *
CAST={}
def both(h,e=(-.3,-.7,.8),g='fist'): return dict(hR=h,hL=h,eR=e,eL=e,gR=g,gL=g)
# ================================================================ BRIDESMAID
ROSE=M('c4687c'); ROSED=M('94485c'); PETAL=M('f0a8b8'); GREENV2=M('5d8a3c')
def posy(F,h=0):
    S=F.S; c=((F.w[1]+F.w[-1])/2 if h==0 else F.w[h])+F.Rp@V(2.6,2.6,0)
    S.cone(c-V(0,4.6,0),c-V(0,.4,0),1.0,1.4,GREENV2)
    for x,y,z,m in ((1.4,1.8,0,WHITE),(0,1.2,2.9,PETAL),(0,1.2,-2.9,PETAL),(-.4,4.0,0,M('e8d048')),(1.2,-.2,1.6,RED),(1.2,-.2,-1.6,RED)): S.ell(c+F.Rp@V(x,y,z),F.Rp,(2.1,2.0,2.1),m)
def petals(F,k):
    """k=0 a fistful, 1 flying up, 2 drifting down"""
    S=F.S; T=F.b.tl+22
    if k==0:
        for x,y,z in ((2.0,1.4,0),(1.4,2.2,1.4),(2.4,.8,-1.2)): S.ell(F.w[1]+F.Rp@V(x,y,z),F.Rp,(1.2,.9,1.2),PETAL)
        return
    pts=((11,8,-8),(15,12,2),(9,14,8),(19,6,-3),(13,4,11),(21,11,8),(7,11,-12),(17,16,-7),(12,18,3))
    for i,(x,y,z) in enumerate(pts): S.ell(F.W(x*(.8 if k==1 else 1.15),T+y-(0 if k==1 else 12+(i%3)*5),z),F.Rp@rx(35*i)@rz(20*i),(2.1,1.0,1.7),(PETAL,WHITE,ROSE)[i%3])
HOLDP=dict(hR=(.48,-.42,-.38),hL=(.48,-.42,-.38),eR=(-.3,-.7,.8),eL=(-.3,-.7,.8))
CAST['bridesmaid']=person('Bridesmaid','woman','olive',h_long(13,'part',5),'2e1c14',title='three dresses I tried. This is the fourth',trunk=T_(ROSE,(vneck(20,6,.9),CREAM)),seat=ROSE,colour=(160,72,96),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=ROSED),arms=dict(kind='puff',m=ROSE,cuff=CREAM),face=dict(nose='button',eye=(80,54,30),lash=1,blush=1,earring=GOLD),base=dict(mouth='smile'),
  extras=[skirt(C_(ROSE,(lambda u,w:w>.93,CREAM),(lambda u,w:(w>.62)&(w<.66),ROSED)),L=.86,flare=7.6,fold=10,depth=.13),belt(ROSED,4.4,1.2),headband(M('e8d048'),bow=WHITE)])
BM=CAST['bridesmaid']; BM['stand']=dict(HOLDP,held=(posy,)); BM['hold']=dict(HOLDP,held=(posy,)); BM['holdw']=lambda i,s:dict(hR=HOLDP['hR'],hL=HOLDP['hL']); BM['gait']=dict(step=.19,up=.08,bob=.8,lean=0)
FOL=dict(hR=(.36,-.62,-.22),hL=(.36,-.62,-.22),eR=(-.5,-.3,1),eL=(-.5,-.3,1))
BM['rows']=[('Throws petals',[P_(REST,yaw=58,hL=(.48,-.40,-.30),eL=(-.3,-.7,.8),hR=(.30,-.42,.24),eR=(-.4,-.6,1),mouth='smile',held=(petals,0)),P_(REST,yaw=58,hL=(.48,-.40,-.30),eL=(-.3,-.7,.8),hR=(.62,.50,.16),eR=(-.3,-1,.5),gR='open',mouth='laugh',eye='happy',lean=-5,hpitch=10,held=(petals,1)),P_(REST,yaw=58,hL=(.48,-.40,-.30),eL=(-.3,-.7,.8),hR=(.56,-.06,.34),eR=(-.3,-1,.5),gR='open',mouth='grin',eye='happy',held=(petals,2))],'20 8 30'),
 ('Claps',[P_(REST,both((.60,-.20,-.38),g='open'),yaw=62,mouth='laugh',eye='happy'),P_(REST,both((.58,-.20,-.10),g='open'),yaw=62,mouth='grin',eye='happy',bob=1.0)],'8 8'),
 ('Dabs an eye',[P_(REST,yaw=62,hR=(.60,.32,-.34),eR=(-.2,-1,.6),hL=(.44,-.46,-.30),eL=(-.3,-.7,.8),held=[(posy,-1),(hanky,1,0)],eye='shut',mouth='smile',brow=2,hpitch=-6,blush=1),P_(REST,yaw=62,hR=(.58,.22,-.14),eR=(-.2,-1,.6),hL=(.44,-.46,-.30),eL=(-.3,-.7,.8),held=[(posy,-1),(hanky,1,1)],eye='happy',mouth='laugh',brow=2,blush=1)],'30 30'),
 ('Waves',[P_(REST,yaw=64,hR=(.20,.60,.46),eR=(-.2,-.6,1),gR='open',hL=(.44,-.46,-.30),eL=(-.3,-.7,.8),held=(posy,-1),mouth='laugh',eye='happy'),P_(REST,yaw=64,hR=(.20,.66,.22),eR=(-.2,-.6,1),gR='open',hL=(.44,-.46,-.30),eL=(-.3,-.7,.8),held=(posy,-1),mouth='grin')],'12 12')]+[(n,[P_(p,held=(posy,-1),hL=(.44,-.46,-.30),eL=(-.3,-.7,.8)) for p in f],t) for n,f,t in FEEL()]
# ================================================================ BEST MAN
TEAL=M('2f6c70'); TEALD=M('214c50'); TAUPE=M('6e5a48')
def cup(F,h=1):
    w=F.w[h]+F.Rp@V(2.0,1.8,0); S=F.S; S.cone(w-V(0,3.0,0),w+V(0,1.2,0),1.0,1.0,GOLD); S.ell(w-V(0,3.2,0),F.Rp,(2.4,.7,2.4),GOLD); S.cone(w+V(0,2.2,0),w+V(0,6.2,0),2.2,3.3,GOLD); S.ell(w+V(0,8.2,0),F.Rp,(2.7,.6,2.7),PLUMD)
CAST['best_man']=person('Best man','man','fair',h_short('part',5.2,seed=8),'6a3c1c',title='I had the ring a moment ago',trunk=T_(CREAM,(lambda x,y,z:(x>0)&(np.abs(z)>2.6)&(y<17),TEAL),(lambda x,y,z:(x<=0)&(y<17),TEALD)),seat=TAUPE,colour=(44,104,108),beard=moustache(1.0,.3),
  legs=dict(kind='trousers',m=TAUPE,shoe='shoe',boot=LEA),arms=dict(kind='rolled',m=CREAM,cuff=WHITE),face=dict(nose='long',eye=(70,100,120)),base=dict(mouth='smile',brow=2),
  extras=[belt(LEA,2.8,1.1,buckle=BRASS),cravat(M('c4687c')),buttons(BRASS,3,0,.3,.7),lambda F:(F.S.ell(F.C(F.b.ch[0]*1.14,F.b.tl*.78,-5.0),F.Rc,(1.5,1.8,1.6),M('e8d048')),F.S.ell(F.C(F.b.ch[0]*1.12,F.b.tl*.66,-5.0),F.Rc,(.9,1.5,.9),GREENV2))])
BE=CAST['best_man']; BE['stand']=dict(STRAPS,hpitch=2); BE['gait']=dict(step=.28,up=.13,bob=1.1,arm=.38)
TOAST=dict(hL=ONEHIP['hL'],eL=ONEHIP['eL'])
BE['rows']=[('Raises a toast',[P_(REST,TOAST,yaw=60,hR=(.58,-.24,.14),eR=(-.3,-.9,.7),held=(cup,1),mouth='talk',brow=2),P_(REST,TOAST,yaw=60,hR=(.56,.40,.34),eR=(-.2,-.8,.8),held=(cup,1),mouth='laugh',eye='happy',lean=-6,hpitch=10),P_(REST,TOAST,yaw=60,hR=(.48,.02,-.24),eR=(-.2,-1,.6),held=(cup,1),mouth='flat',eye='shut',hpitch=18,lean=-7)],'24 30 24'),
 ('Claps',[P_(REST,both((.56,-.22,-.40),g='open'),yaw=62,mouth='laugh',eye='happy'),P_(REST,both((.56,-.22,-.10),g='open'),yaw=62,mouth='grin',eye='happy',bob=1.0)],'8 8'),
 ('Where is it?',[P_(REST,yaw=62,hR=(.42,-.30,-.34),hL=(.10,-.74,.04),eR=(-.3,-.8,.9),eL=(-.8,0,1),hpitch=-14,eye='wide',mouth='oh',brow=1),P_(REST,yaw=62,hL=(.42,-.30,-.34),hR=(.10,-.74,.04),eL=(-.3,-.8,.9),eR=(-.8,0,1),hpitch=-8,hyaw=20,eye='wide',mouth='frown',brow=1,blush=1),P_(REST,yaw=62,hR=(.62,.06,.06),eR=(-.3,-1,.5),held=(ring_box,1,0),hL=ONEHIP['hL'],eL=ONEHIP['eL'],mouth='grin',eye='happy',brow=2,hpitch=6)],'16 16 40'),
 ('Full as a barrel',[P_(REST,yaw=58,hR=(.40,-.66,-.30),hL=(.40,-.66,-.30),eR=(-.5,-.3,1),eL=(-.5,-.3,1),gR='open',gL='open',lean=-10,hpitch=8,eye='shut',mouth=mo,bob=bo) for mo,bo in (('oh',0),('smile',-1.0))],'30 30')]+FEEL()
# ================================================================ LANTERN BEARER
AMBERD=M('a8601c'); MUSTD=M('c8982c'); PLEAF=M('4d7a44'); PAPR=M('e86838',bias=.2)
def plantern(F,h=1,sway=0,raise_=0):
    """a paper lantern on a short pole"""
    S=F.S; w=F.w[h]; D=nrm(F.Rp@V(.45,1,.45)); tip=w+D*18
    S.cone(w-D*5,tip,1.0,.9,WOODL); c=tip+F.Rp@V(1.0+sway,-8.0,4.0); S.cone(tip,c+V(0,5.0,0),.6,.6,LEAD)
    S.ell(c,F.Rp,(4.6,5.2,4.6),FIREC); S.ell(c+V(0,4.8,0),F.Rp,(2.6,.9,2.6),LEAD); S.ell(c-V(0,4.9,0),F.Rp,(2.4,.9,2.4),LEAD)
    S.ell(c+V(0,1.6,0),F.Rp,(4.85,.45,4.85),PAPR); S.ell(c-V(0,1.6,0),F.Rp,(4.85,.45,4.85),PAPR); S.cone(c-V(0,5.4,0),c-V(0,8.0,0),.5,.9,PAPR)
def flowercrown(F):
    for i in range(9):
        a=(i/8-.5)*4.6; F.S.ell(F.P(5.2*math.cos(a)*.8-.6,6.6-abs(a)*.35,math.sin(a)*7.0),F.Rh,(1.35,1.3,1.35),(RED,WHITE,M('e8d048'),PLEAF)[i%4])
HOLDL=dict(hR=(.36,-.30,.52),eR=(-.3,-1,.7),held=(plantern,1,0))
CAST['lantern_bearer']=person('Lantern bearer','woman','brown',h_braid('part',7,M('e8b84a'),shoulder=1),'1f1416',title='mind the wax, it was my turn to hold it',trunk=T_(MUSTD,(vneck(20,6,.9),CREAM)),seat=MUSTD,colour=(168,108,28),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=LEAD),arms=dict(kind='puff',m=CREAM,cuff=MUSTD),face=dict(nose='small',eye=(74,50,40),lash=1,blush=1),base=dict(mouth='smile'),
  extras=[skirt(C_(MUSTD,(lambda u,w:w>.93,AMBERD),(lambda u,w:((w>.70)&(w<.74))|((w>.82)&(w<.85)),RED)),L=.80,flare=7.4,fold=9,depth=.13),apron(M('a8382c'),L=.46,w=40,flare=4,fold=3),belt(LEAD,4.2,1.1),flowercrown])
LB=CAST['lantern_bearer']; LB['stand']=dict(HOLDL,hL=(.08,-.84,.22)); LB['hold']=HOLDL; LB['holdw']=lambda i,s:dict(held=(plantern,1,(1.2,0,-1.2,0)[i])); LB['gait']=dict(step=.24,up=.11,bob=1.0,arm=.3)
lb=lambda **k:P_(REST,HOLDL,dict(yaw=58),k)
LB['rows']=[('Lifts the light',[lb(mouth='smile'),lb(hR=(.30,.40,.52),eR=(-.3,-1,.5),mouth='grin',eye='happy',hpitch=10)],'30 40'),
 ('Peers into the dark',[lb(hR=(.56,.02,.42),hL=(.54,.26,-.14),eL=(-.2,-1,.8),gL='open',lean=10,eye='side',mouth='flat',brow=1,hyaw=a) for a in (16,-22)],'40 40'),
 ('This way!',[lb(hL=(.40,.20,.50),eL=(-.3,-1,.5),gL='open',mouth='laugh',eye='happy',hyaw=-20),lb(hL=(.66,.16,.20),eL=(-.3,-1,.5),gL='open',mouth='talk',hyaw=-10)],'14 14'),
 ('Lantern sways',[lb(held=(plantern,1,s),htilt=t,eye='happy',mouth='smile') for s,t in ((-2.0,-5),(0,0),(2.0,5),(0,0))],'14 14 14 14')]+feel(dict(hR=HOLDL['hR'],eR=HOLDL['eR'],held=HOLDL['held']))
# ================================================================ REVELLER
RUSSET=M('8c4a2c'); OCHRE=M('b8862c'); PINE=M('3e5a3a')
def mugf(F,h=1): tankard(F,h)
CAST['reveller']=person('Reveller','stout','rosy',h_under(4.4,b='wisps'),'7a4a24',title='one more, and then another one more',trunk=T_(OCHRE,(vneck(21,8,.8),CREAM),(lambda x,y,z:(x>0)&(np.abs(z)<1.1)&(y<13),LEAD)),seat=RUSSET,colour=(160,104,34),beard=beard(2.6,1.0),hat=flatcap(PINE),
  legs=dict(kind='trousers',m=RUSSET,shoe='boot',boot=LEA,baggy=1,cuff=LEAD),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),face=dict(nose='bulb',fat=.8,eye=(70,90,60),blush=1),base=dict(mouth='grin',blush=1),
  extras=[belt(LEA,3.0,1.5,buckle=BRASS),pouch(LEA,-1)])
RV=CAST['reveller']; MUGH=dict(hR=(.46,-.40,.04),eR=(-.4,-.8,.8),held=(mugf,1)); RV['stand']=dict(MUGH,hL=(.10,-.80,.30),tilt=3,htilt=8); RV['hold']=MUGH; RV['gait']=dict(step=.22,up=.09,bob=1.6,sway=5,arm=.34)
rv=lambda **k:P_(REST,MUGH,dict(yaw=60,blush=1),k)
RV['rows']=[('Raises his mug',[rv(hR=(.46,.46,.22),eR=(-.2,-.8,.8),mouth='shout',eye='happy',lean=-7,hpitch=10,hL=(.10,-.60,.46)),rv(hR=(.46,.30,.22),eR=(-.2,-.8,.8),mouth='laugh',eye='happy',lean=-4,hpitch=6,bob=-1.0,hL=(.10,-.66,.42))],'20 20'),
 ('A long swig',[rv(hR=(.52,.00,-.26),eR=(-.2,-1,.6),eye='shut',mouth='flat',hpitch=10,lean=-4),rv(hR=(.50,.12,-.26),eR=(-.2,-1,.6),eye='shut',mouth='flat',hpitch=26,lean=-13),rv(eye='happy',mouth='laugh',blush=1,hL=(.54,-.06,-.34),eL=(-.2,-1,.6),gL='open')],'20 30 30'),
 ('Hiccup!',[rv(eye='side',mouth='flat',hpitch=-6,tilt=4),rv(bob=2.6,eye='wide',mouth='oh',brow=2,hpitch=10,hL=(.30,-.40,.40),gL='open'),rv(eye='shut',mouth='smile',htilt=10,hL=(.50,-.14,-.34),eL=(-.2,-1,.6),gL='open')],'40 8 30'),
 ('Sways',[rv(tilt=t,htilt=t*1.4,dx=t*.25,eye='happy',mouth='smile',fR=(0,.0 if t<=0 else .02,.26),fL=(0,.0 if t>=0 else .02,.26)) for t in (-8,0,8,0)],'18 12 18 12'),
 ('Nods off',[rv(hpitch=-22,eye='shut',mouth='flat',lean=6,hR=(.34,-.60,.10),htilt=12),rv(hpitch=-32,eye='shut',mouth='oh',lean=12,hR=(.30,-.66,.10),htilt=16,bob=-1.6),rv(hpitch=6,eye='wide',mouth='oh',brow=2,lean=-3)],'40 40 16')]+feel(dict(MUGH))
# ================================================================ SICKBED PATIENT
GOWN=M('b8c4d4'); STRIPEB=M('7488a8'); BLANK=M('9a4a44'); SLIP=M('a0484a'); NOSE=M('d85a50')
def blanket_(F):
    """a quilt round the shoulders, open at the front, down to the knees"""
    b,S=F.b,F.S; t=b.tl; N,Mc=6,11; G=np.zeros((N,Mc,3)); low=-b.hip*(.30 if F.p.get('sit') else .54)
    for i in range(N):
        u=i/(N-1)
        for j in range(Mc):
            a=math.radians(48+j*(264/(Mc-1))); c,sn=math.cos(a),math.sin(a)
            top=F.C(c*(b.ch[0]*1.22)-.8,t*1.02,sn*(b.sw+2.8)); mid=F.C(c*(b.be[0]+5.4)-2.2,t*.42,sn*(b.sw+6.4)); bot=F.W(c*(b.be[0]+7.0)-3.0,low,sn*(b.pz+7.4))
            G[i,j]=top*(1-u)**2+mid*2*u*(1-u)+bot*u*u
    S.cloth(G,.9,C_(BLANK,(lambda u,w:(((u*9)%1)<.16)|(((w*6)%1)<.14),M('d8a860'))),.5)
    for k in (1,-1): S.chain([F.C(-1.6,t+1.8,4.4*k),F.C(b.ch[0]*.9,t*.92,5.0*k),F.C(b.ch[0]*1.25,t*.66,3.2*k)],[2.2,2.0,1.5],BLANK,.5)
def rednose(F): F.S.ell(F.P(F.b.hs*7.6,-1.0,0),F.Rh,(1.5,1.4,1.6),NOSE)
def stool_(F,H=17):
    S=F.S; c=G_(F,-6.0,H,0); S.ell(c,F.Rp,(7.0,1.5,8.5),WOODL); [S.cone(G_(F,-6+5*a,H,7*b),G_(F,-6+7*a,1,9.6*b),1.4,1.2,WOOD) for a in(1,-1) for b in(1,-1)]
def mugh_(F,h=1,steam=0):
    mug(F,h,M('8a5a30')); w=F.w[h]+F.Rp@V(1.6,.8,0)
    if steam: [F.S.ell(w+V(math.sin(i*1.9)*1.4,4.0+i*2.6,0),F.Rp,(1.1,1.3,1.1),WHITE) for i in range(3)]
CAST['patient']=person('Patient','oldm','pale',h_under(3.6,b='wisps'),'8a7a6c',title='it is only a cold. Probably',trunk=T_(GOWN,(lambda x,y,z:((z+30)%4.0)<1.1,STRIPEB),(vneck(20.5,5,.6),M(SKINS['pale']))),seat=GOWN,colour=(96,110,140),bodyx=dict(hunch=16,boot=.78),
  hat=knitcap(M('5a6f96'),M('e8e0cc')),legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=SLIP),arms=dict(kind='long',m=GOWN,cuff=CREAM),face=dict(nose='bulb',eye=(70,90,100),blush=1),base=dict(mouth='flat',brow=1),
  extras=[skirt(C_(GOWN,(lambda u,w:((u*18)%1)<.28,STRIPEB),(lambda u,w:w>.93,CREAM)),L=.68,flare=4.4,fold=6,depth=.09),blanket_,rednose])
PT=CAST['patient']; HUG=dict(hR=(.46,-.38,-.40),hL=(.46,-.46,-.36),eR=(-.3,-.8,.8),eL=(-.3,-.8,.8),gR='fist',gL='fist')
PT['stand']=dict(HUG,hpitch=-6); PT['hold']=HUG; PT['gait']=dict(step=.14,up=.05,bob=.6,lean=5,sway=2)
pt=lambda **k:P_(REST,HUG,dict(yaw=58),k)
sitp=dict(bob=-9,sit=1,fR=(.52,0,.20),fL=(.52,0,.20),kR=(.6,1,.3),kL=(.6,1,.3))
PT['rows']=[('Coughs',[pt(hR=(.60,.10,-.34),eR=(-.2,-1,.6),eye='shut',mouth='oh',lean=lean_,hpitch=hp,bob=bo) for lean_,hp,bo in ((4,-4,0),(16,-16,-1.4),(9,-8,0))],'20 10 16'),
 ('Sneezes',[pt(eye='shut',mouth='oh',brow=2,lean=-10,hpitch=18,hR=(.50,-.10,-.30),gR='open'),pt(eye='shut',mouth='shout',lean=26,hpitch=-22,bob=-2,hR=(.66,.06,-.34),eR=(-.2,-1,.6),gR='open'),pt(eye='side',mouth='flat',brow=1,hR=(.60,.08,-.34),eR=(-.2,-1,.6),gR='finger')],'24 8 30'),
 ('Sips his broth',[P_(REST,sitp,yaw=58,hR=(.58,-.30,-.30),hL=(.54,-.42,-.30),eR=(-.3,-.8,.8),eL=(-.3,-.8,.8),held=[(stool_,),(mugh_,1,1)],eye='shut',mouth='smile'),P_(REST,sitp,yaw=58,hR=(.56,.02,-.32),hL=(.54,-.42,-.30),eR=(-.2,-1,.6),eL=(-.3,-.8,.8),held=[(stool_,),(mugh_,1,0)],eye='shut',mouth='flat',hpitch=8)],'40 30'),
 ('Shivers',[pt(dx=d,eye='shut',mouth='frown',brow=1,hR=(.46,-.34,-.46),hL=(.46,-.42,-.42),htilt=d*4,lean=6) for d in (-.9,.9)],'5 5'),
 ('Dozes off',[P_(REST,sitp,yaw=58,hR=(.44,-.60,-.20),hL=(.44,-.62,-.22),eR=(-.5,-.4,1),eL=(-.5,-.4,1),held=[(stool_,)],eye='shut',mouth=mo,hpitch=hp,htilt=12,lean=ln) for mo,hp,ln in (('flat',-22,6),('oh',-30,11))],'50 50')]+feel(HUG)
# ================================================================ MOURNER
BLK=M('3a3444'); BLKD=M('2a2534'); VEILD=M('4a4458'); LILY=M('f4efe0')
def lily(F,h=1,d=(.35,1,0)):
    S=F.S; w=F.w[h]+F.Rp@V(1.2,.6,0); D=nrm(F.Rp@V(*d)); t=w+D*9; S.cone(w-D*4,t,.7,.7,GREENV2)
    for a in range(5):
        an=a*1.2566; S.ell(t+F.Rp@V(math.cos(an)*1.9,1.0,math.sin(an)*1.9),F.Rp,(1.5,1.3,1.5),LILY)
    S.ell(t+V(0,1.8,0),F.Rp,(.9,.9,.9),M('e8d048')); S.ell(w+D*3+F.Rp@V(0,0,1.6),F.Rp,(.8,.6,2.0),GREENV2)
def laid(F,d=16):
    S=F.S; c=G_(F,d,1.4,2.0); S.cone(c-F.Rp@V(0,0,6),c+F.Rp@V(0,0,3),.7,.7,GREENV2)
    for a in range(5): an=a*1.2566; S.ell(c+F.Rp@V(math.cos(an)*1.8,.6,4.6+math.sin(an)*1.8),F.Rp,(1.5,1.1,1.5),LILY)
def mveil(F):
    S=F.S; G=np.zeros((6,7,3))
    for i in range(6):
        t=i/5
        for j in range(7):
            u=j/6-.5
            top=F.P(-3.6-abs(u)*1.0,8.0-abs(u)*3.0,u*14)
            low=F.C(-F.b.ch[0]-2.8-1.8*(1-abs(u)*2),F.b.tl*.45,u*20)
            G[i,j]=top*(1-t)+low*t+F.Rp@V(-2.2*math.sin(t*math.pi)-.4,0,0)
    S.cloth(G,.55,VEILD,.4); S.ell(F.P(1.6,8.4,0),F.Rh,(4.6,1.4,6.6),VEILD)
CLASP=dict(hR=(.46,-.50,-.40),hL=(.46,-.50,-.40),eR=(-.3,-.7,.8),eL=(-.3,-.7,.8))
CAST['mourner']=person('Mourner','woman','fair',h_bun('part',3.8,(-9.0,3.0)),'6a4a34',title='he always liked these ones',trunk=T_(BLK,(vneck(20,3,.6),VEILD)),seat=BLK,colour=(74,66,94),
  legs=dict(kind='stocking',m=BLKD,shoe='shoe',boot=BLKD),arms=dict(kind='long',m=BLK,cuff=VEILD),face=dict(nose='small',eye=(84,100,120),lash=1),base=dict(mouth='flat',brow=1),
  extras=[skirt(C_(BLK,(lambda u,w:w>.93,VEILD)),L=.90,flare=6.4,fold=9,depth=.12),belt(BLKD,4.2,1.0),mveil,lambda F:F.S.ell(F.C(F.b.ch[0]*1.1,F.b.tl*.74,0),F.Rc,(1.0,1.4,1.3),BRASS)])
MN=CAST['mourner']; MN['stand']=dict(CLASP,held=(lily,1),hpitch=-9,eye='sad'); MN['hold']=dict(CLASP,held=(lily,1)); MN['holdw']=lambda i,s:dict(hR=CLASP['hR'],hL=CLASP['hL'],hpitch=-8); MN['gait']=dict(step=.15,up=.06,bob=.4,lean=4)
mn=lambda **k:P_(REST,CLASP,dict(yaw=60,held=(lily,1)),k)
MN['rows']=[('Bows her head',[mn(hpitch=-24,lean=9,eye='shut'),mn(hpitch=-28,lean=11,eye='shut',bob=-.6,htilt=5)],'50 50'),
 ('Lays a flower',[mn(yaw=52,bob=-7,lean=18,fR=(.20,0,.18),fL=(-.14,0,.18),hR=(.86,-.34,-.10),eR=(-.3,-.8,.8),held=(lily,1,(1,.25,0)),eye='sad',hpitch=-14),
   mn(yaw=52,bob=-10,lean=32,fR=(.20,0,.18),fL=(-.14,0,.18),hR=(.74,-.82,-.10),eR=(-.3,-.8,.8),gR='open',held=(laid,),eye='shut',hpitch=-16),
   mn(yaw=52,held=(laid,),hR=CLASP['hR'],hpitch=-20,eye='sad',lean=6)],'30 40 60'),
 ('Dabs her eyes',[mn(hR=(.60,.30,-.34),eR=(-.2,-1,.6),held=[(lily,-1),(hanky,1,0)],eye='shut',mouth='frown',hpitch=-12),mn(hR=(.58,.24,-.12),eR=(-.2,-1,.6),held=[(lily,-1),(hanky,1,1)],eye='shut',mouth='flat',hpitch=-8)],'30 30'),
 ('Looks to the sky',[mn(hpitch=18,eye='sad',mouth='flat',brow=1,lean=-3),mn(hpitch=18,eye='shut',mouth='smile',brow=2,lean=-3)],'60 60'),
 ('A small smile',[mn(hpitch=-3,eye='happy',mouth='smile',htilt=7)],'60')]
# ================================================================ TOWN GOSSIP
SAGE=M('8a9a5a'); VIOL=M('6c5284'); HENNA=M('a85a30')
def bask(F,h=-1):
    basket(F,F.w[h]+V(0,-6.0,0)+F.Rp@V(1.6,0,0),r=5.2,H=4.6,load=None,handle=True)
    for x,z,m in ((1.4,1.8,HENNA),(-.6,-1.8,SAGE),(1.0,-.6,CREAM)): F.S.ell(F.w[h]+V(0,-5.6,0)+F.Rp@V(1.6+x,0,z),F.Rp,(2.2,2.0,2.2),m)
GOS=dict(hL=(.28,-.60,.30),eL=(-.6,-.2,1),held=(bask,-1))
CAST['town_gossip']=person('Town gossip','matron','tan',h_under(3.6,az=(-100,100)),'7a7068',title='now, you did not hear this from me',trunk=T_(VIOL,(vneck(20,6,.8),CREAM)),seat=VIOL,colour=(100,72,124),hat=kerchief(M('b8485a')),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEAD),arms=dict(kind='rolled',m=VIOL,cuff=CREAM),face=dict(nose='long',eye=(70,100,80),lash=1,blush=1),base=dict(mouth='smirk',brow=2),
  extras=[skirt(C_(VIOL,(lambda u,w:w>.93,CREAM)),L=.80,flare=6.0,fold=8,depth=.11),apron(SAGE,L=.56,w=52,flare=5,fold=4),shawl(HENNA,1.0)])
GS=CAST['town_gossip']; GS['stand']=dict(GOS,hR=ONEHIP['hR'],eR=ONEHIP['eR'],htilt=6); GS['hold']=GOS; GS['gait']=dict(step=.23,up=.10,bob=1.1,sway=2,arm=.30)
gs=lambda **k:P_(REST,GOS,dict(yaw=60,hR=ONEHIP['hR'],eR=ONEHIP['eR']),k)
GS['rows']=[('Whispers',[gs(hR=(.58,.04,.02),eR=(-.3,-1,.6),gR='open',lean=14,hyaw=-22,eye='side',mouth='talk'),gs(hR=(.58,.04,.02),eR=(-.3,-1,.6),gR='open',lean=16,hyaw=-22,eye='side',mouth='smirk',htilt=7)],'10 10'),
 ('Looks both ways',[gs(hyaw=a,eye=e,mouth='flat',lean=8) for a,e in ((34,'side'),(0,'open'),(-40,'side'),(0,'open'))],'22 8 22 8'),
 ('No! Really?',[gs(hR=(.56,.02,-.30),eR=(-.2,-1,.6),gR='open',eye='wide',mouth='oh',brow=2,lean=-9,hpitch=8),gs(hR=(.52,-.30,.26),eR=(-.3,-1,.5),gR='open',eye='wide',mouth='laugh',brow=2,lean=-4)],'30 20'),
 ('Mark my words',[gs(hR=(.56,.22,.14),eR=(-.3,-1,.5),gR='finger',mouth='talk',brow=1,hpitch=6),gs(hR=(.62,.04,.14),eR=(-.3,-1,.5),gR='finger',mouth='flat',brow=1,hpitch=-6,lean=7)],'14 14'),
 ('Knows it all',[gs(hR=(.40,-.54,-.36),eR=(-.4,-.6,1),eye='shut',mouth='smile',brow=2,hpitch=a) for a in (10,-8)],'24 24')]+feel(dict(held=(bask,-1),hL=GOS['hL'],eL=GOS['eL']))
# ================================================================ IDLER
DUN=M('8a7a50'); PATCH=M('5a7a8a'); PATCH2=M('a85a4a'); HAY=M('d8b860')
def straw_(F):
    a=F.P(F.b.hs*7.4,-3.6,1.0); F.S.cone(a,a+F.Rh@V(5.6,-1.2,3.6),.6,.5,HAY)
CAST['idler']=person('Idler','lean','olive',h_under(5.4,b='wisps'),'4a3426',title='busy. Very busy. Later',trunk=T_(DUN,(vneck(22,8,.7),CREAM),(lambda x,y,z:(x>0)&(np.abs(z-4.0)<2.2)&(np.abs(y-8.0)<2.6),PATCH)),seat=UMBR if 'UMBR' in globals() else M('6b533d'),colour=(128,112,68),hat=strawhat(M('a89050'),PATCH2,brim=13.0,crown=5.0),
  legs=dict(kind='trousers',m=M('6b533d'),shoe='boot',boot=LEA,tuck=0,cuff=DUN),arms=dict(kind='rolled',m=DUN,cuff=CREAM),face=dict(nose='long',eye=(80,100,70)),base=dict(mouth='smile'),
  extras=[belt(M('c8a060'),2.8,.9,knot=True),straw_])
def coin(F,h=2): F.S.ell(F.w[1]+F.Rp@V(.8,0,0)+V(0,h+1.6,0),F.Rp,(.8,2.2,2.2),GOLD)
ID=CAST['idler']; ID['stand']=dict(POCKET,lean=-6,tilt=4); ID['gait']=dict(step=.24,up=.09,bob=1.3,sway=3,arm=.26,lean=-4)
ix=lambda **k:P_(REST,POCKET,dict(yaw=60),k)
ID['rows']=[('A big stretch',[ix(hR=(.10,.20,.62),hL=(.10,.20,.62),eR=(-.4,-.6,1),eL=(-.4,-.6,1),eye='shut',mouth='oh',hpitch=8),ix(hR=(.02,.86,.34),hL=(.02,.86,.34),eR=(-.3,0,1),eL=(-.3,0,1),eye='shut',mouth='shout',lean=-12,hpitch=16,bob=1.4),ix(eye='happy',mouth='smile',hpitch=-4)],'24 40 30'),
 ('Chews a straw',[ix(hR=(.52,.02,-.28),eR=(-.2,-1,.6),gR='finger',eye='side',mouth='flat',htilt=h) for h in (7,-2)],'30 30'),
 ('Tips his hat',[ix(hR=(.40,.40,.16),eR=(-.3,-.8,.8),gR='fist',mouth='grin',eye='happy',hpitch=h,lean=ln) for h,ln in ((0,-4),(-14,8))],'18 30'),
 ('Flips a coin',[ix(hR=(.50,-.34,.46),eR=(-.3,-.9,.8),gR='open',hpitch=-12,mouth='smirk',held=(coin,2)),ix(hR=(.46,-.08,.54),eR=(-.3,-.9,.8),gR='open',hpitch=14,eye='wide',mouth='flat',held=(coin,24)),ix(hR=(.48,-.30,.46),eR=(-.3,-.9,.8),gR='fist',hpitch=-6,eye='happy',mouth='grin')],'20 14 30'),
 ('Naps on his feet',[ix(hR=CROSSED['hR'],hL=CROSSED['hL'],eR=CROSSED['eR'],eL=CROSSED['eL'],eye='shut',mouth=mo,hpitch=hp,lean=-10,fR=(.20,0,.10),fL=(-.02,0,.18),htilt=10) for mo,hp in (('flat',-18),('oh',-24))],'60 60')]+FEEL()
