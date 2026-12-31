"""Last batch: noble child, street urchin, veteran, great-grandmother, pipe grandfather, twins, hermit, market shopper."""
from cast9 import *
CAST={}
# ================================================================ NOBLE CHILD
WINE=M('7a2a4a'); WINED=M('561c34'); LACE=M('f2ecde')
def plume(F): q=F.P(-2.0,7.4,5.4); F.S.chain([q,q+F.Rh@V(-3.6,4.6,.6),q+F.Rh@V(-8.6,5.0,.8)],[.6,1.8,.5],LACE,.3)
def yoyo(F,d=0,h=1):
    w=F.w[h]; c=w-V(0,d,0)+F.Rp@V(.6,0,0); 
    if d>2: F.S.cone(w,c,.45,.45,LACE)
    F.S.ell(c,F.Rp,(2.9,2.9,2.4),TEALK); F.S.ell(c,F.Rp,(3.1,1.0,2.7),WHITE)
CAST['noble_child']=person('Noble child','child','pale',h_bob(7,'part',9),'caa24a',title='I am not sulking. I am posing',trunk=T_(WINE,(lambda x,y,z:(x>0)&(np.abs(z)<1.2),GOLD)),seat=WINED,colour=(122,42,74),hat=flatcap(WINED),
  legs=dict(kind='shorts',m=WINED,shoe='shoe',boot=LEAD,sock=LACE),arms=dict(kind='puff',m=WINE,cuff=LACE),face=dict(nose='button',eye=(70,100,140),blush=1,gap=1,ez=3.0),base=dict(brow=1,mouth='flat'),
  extras=[coat(C_(WINE,(lambda u,w:(u<.03)|(u>.97),GOLD),(lambda u,w:w>.93,GOLD)),L=.62,open_=36,flare=4.0,fold=5),collar(LACE),cravat(LACE),plume])
NC=CAST['noble_child']; NC['stand']=dict(BEHIND,hpitch=7); NC['hold']=BEHIND; NC['gait']=dict(step=.24,up=.15,bob=.8,lean=-4,arm=.10)
nc=lambda **k:P_(REST,BEHIND,dict(yaw=60),k)
NC['rows']=[('A proper bow',[nc(lean=34,hpitch=-12,eye='shut',mouth='smile',hR=(.34,-.40,-.34),eR=(-.3,-.7,1),hL=(-.20,-.44,.62),gL='open',fR=(.24,0,.14),fL=(-.16,0,.18))],'50'),
 ('Plays with a yo-yo',[nc(hR=(.56,-.30,.40),eR=(-.3,-.9,.8),gR='open',held=(yoyo,d),hpitch=-10,eye=e,mouth=mo) for d,e,mo in ((1,'open','flat'),(8,'open','flat'),(15,'open','oh'),(7,'happy','smile'))],'12 6 18 6'),
 ('Sulks',[nc(hR=CROSSED['hR'],hL=CROSSED['hL'],eR=CROSSED['eR'],eL=CROSSED['eL'],hpitch=hp,hyaw=a,eye='shut',mouth='frown',brow=-1) for a,hp in ((-30,12),(-34,16))],'40 40'),
 ('Stamps a foot',[nc(hR=(.00,-.80,.34),hL=(.00,-.80,.34),fR=(.16,.20,.2),eye='shut',mouth='shout',brow=-1,lean=-6),nc(hR=(-.06,-.84,.34),hL=(-.06,-.84,.34),fR=(.16,0,.2),eye='glare',mouth='shout',brow=-1,lean=6,bob=-1.0)],'12 12')]+FEEL()
# ================================================================ STREET URCHIN
SOOT=M('6a5a4e'); SOOTD=M('4a3e36'); PATCHG=M('6a7a4a'); APPLE=M('c8382c')
def apple(F,dy=2.0,h=1): c=F.w[h]+F.Rp@V(1.0,0,0)+V(0,dy,0); F.S.ell(c,F.Rp,(2.6,2.5,2.6),APPLE); F.S.cone(c+V(0,2,0),c+V(.6,3.8,0),.5,.5,WOOD)
def smudge(F): F.S.ell(F.P(5.6,-3.0,4.0),F.Rh,(1.1,.9,1.4),SOOTD)
CAST['street_urchin']=person('Street urchin','child','olive',h_wild(5.0,8,'mess'),'2e1e14',title='what apple? I never saw no apple',trunk=T_(SOOT,(vneck(14,6,.8),CREAM),(lambda x,y,z:(x>0)&(np.abs(z-2.4)<1.8)&(np.abs(y-4.6)<1.8),PATCHG)),seat=SOOTD,colour=(96,80,66),hat=knitcap(M('8a3c2c')),
  legs=dict(kind='shorts',m=SOOTD,shoe='shoe',boot=M(SKINS['olive']),sock=M(SKINS['olive'])),arms=dict(kind='long',m=SOOT,wide=1,cuff=PATCHG),face=dict(nose='button',eye=(60,44,30),gap=1,ez=3.0),base=dict(brow=2,mouth='smirk'),
  extras=[coat(C_(SOOT,(lambda u,w:((u*9)%1<.4)&(w>.62)&(w<.86),PATCHG),(lambda u,w:w>.92,SOOTD)),L=.66,open_=40,flare=4.2,fold=5),belt(M('c8a060'),2.2,.8,knot=True),smudge])
SU2=CAST['street_urchin']; SU2['stand']=dict(POCKET,htilt=8); SU2['gait']=dict(step=.29,up=.14,bob=1.6,arm=.46)
ur=lambda **k:P_(REST,POCKET,dict(yaw=60),k)
SU2['rows']=[('Tosses an apple',[ur(hR=(.58,-.34,.10),eR=(-.3,-.9,.8),gR='open',held=(apple,dy),hpitch=hp,eye=e,mouth=mo) for dy,hp,e,mo in ((2.4,-6,'open','smirk'),(12,10,'wide','oh'),(18,16,'wide','oh'),(11,8,'happy','grin'))],'14 8 10 8'),
 ('Looks both ways',[ur(hyaw=a,eye=e,mouth='flat',lean=12,bob=-3) for a,e in ((34,'side'),(-40,'side'))],'20 20'),
 ('What apple?',[ur(hR=BEHIND['hR'],hL=BEHIND['hL'],eR=BEHIND['eR'],eL=BEHIND['eL'],hpitch=12,hyaw=-18,eye='shut',mouth='smile'),ur(hR=BEHIND['hR'],hL=BEHIND['hL'],eR=BEHIND['eR'],eL=BEHIND['eL'],hpitch=4,eye='wide',mouth='grin',brow=2)],'40 30'),
 ('Takes a bite',[ur(hR=(.54,.00,-.26),eR=(-.2,-1,.6),held=(apple,0),eye='shut',mouth='shout',hpitch=-6),ur(hR=(.50,-.22,-.22),eR=(-.2,-1,.6),held=(apple,0),eye='happy',mouth='smile')],'14 30'),
 ('Scarpers',RUN(30),'6 6 6 6')]+FEEL()
# ================================================================ VETERAN
BLUEC=M('3e5570'); BLUED=M('2c3c52'); PINE2=M('5a5448')
def crutch(F,h=-1,fwd=3.0):
    """under the arm, gripped half way down"""
    S=F.S; w=F.w[h]; sh=F.C(.6,F.b.tl-1.0,(F.b.sw+3.6)*h); foot=V(w[0],.8,w[2])+F.Rp@V(fwd,0,4.6*h)
    S.cone(sh,foot,1.1,1.0,WOODL); S.cone(sh-F.Rp@V(3.8,0,0),sh+F.Rp@V(3.8,0,0),1.8,1.8,SACKC); S.ell(w,F.Rp,(2.6,1.0,1.4),WOOD); S.ell(foot,F.Rp,(1.6,1.0,1.6),LEAD)
def medal(F,at=None):
    b=F.b; c=F.C(b.ch[0]*1.16,b.tl*.70,-4.6); F.S.box(c+V(0,2.4,0),F.Rc,(.5,1.6,1.2),.2,REDR); F.S.ell(c,F.Rc,(.9,1.9,1.9),GOLD)
CAST['veteran']=person('Veteran','man','tan',h_short('part',3.6,seed=6),'9a948c',title='did I ever tell you about the bridge?',trunk=T_(BLUEC,(lambda x,y,z:(x>0)&(np.abs(z)<.9),BRASS)),seat=PINE2,colour=(58,82,112),beard=moustache(1.4,.7),browm=M('9a948c'),
  legs=dict(kind='trousers',m=PINE2,shoe='boot',boot=LEA,cuff=LEA),arms=dict(kind='long',m=BLUEC,cuff=BLUED),face=dict(nose='broad',age=1,eye=(70,86,110)),base=dict(mouth='flat',brow=1),
  extras=[coat(C_(BLUEC,(lambda u,w:(u<.03)|(u>.97),BLUED),(lambda u,w:w>.92,BLUED)),L=.62,open_=30,flare=4.6,fold=5),belt(LEA,3.0,1.3,buckle=BRASS),buttons(BRASS,3,2.2,.35,.75),medal])
VT=CAST['veteran']; CRU=dict(hL=(.20,-.66,.20),eL=(-.8,-.2,.8),held=(crutch,-1))
VT['stand']=dict(CRU,hR=ONEHIP['hR'],eR=ONEHIP['eR'],tilt=4); VT['hold']=CRU; VT['gait']=dict(step=.18,up=.07,bob=1.8,sway=5,lean=5,arm=.22)
vt=lambda **k:P_(REST,CRU,dict(yaw=58),k)
VT['rows']=[('Tells a war story',[vt(hR=(.62,-.14,.34),eR=(-.3,-.9,.7),gR='palm',mouth='talk',brow=2),vt(hR=(.40,.42,.46),eR=(-.2,-.8,.8),gR='open',mouth='shout',eye='wide',brow=2,lean=-7),vt(hR=(.80,-.10,.04),eR=(-.3,-.9,.8),gR='point',mouth='talk',brow=1,lean=9)],'24 24 24'),
 ('Polishes his medal',[vt(hR=(.46,-.20+d,-.56),eR=(-.3,-.9,.8),held=[(crutch,-1),(cloth_,1,WHITE,4)],hpitch=-18,mouth='smile',eye='shut' if d else 'open') for d in (0,.08)],'14 14'),
 ('Salutes',[vt(hR=(.34,.46,-.08),eR=(-.2,-.4,1),gR='open',mouth='flat',brow=0,hpitch=4,lean=-4)],'60'),
 ('That old knee',[vt(hR=(.42,-.88,-.12),eR=(-.6,-.3,1),gR='open',lean=28,hpitch=-6,eye=e,mouth=mo,brow=1,bob=-2) for e,mo in (('shut','frown'),('shut','oh'))],'24 24')]+keep(FEEL(),held=(crutch,-1),hL=CRU['hL'],eL=CRU['eL'])
# ================================================================ GREAT-GRANDMOTHER
LILAC=M('8a7aa8'); LILACD=M('66588a'); ROCKW=M('7a4a28')
def rocker(F,a=0.0):
    """a rocking chair under her; a is its tip in degrees"""
    S=F.S; H=13.0; R=rz(a); C0=G_(F,-3,0,0)
    q=lambda x,y,z:C0+F.Rp@(R@V(x,y,0))+F.Rp@V(0,0,z)
    S.box(q(0,H,0),F.Rp@R,(7.0,1.0,8.4),.5,ROCKW)
    for k in (1,-1):
        S.chain([q(-14,4.6,7.6*k),q(-8,1.6,7.6*k),q(0,.8,7.6*k),q(8,1.6,7.6*k),q(13,4.0,7.6*k)],[1.1]*5,ROCKW,.3)
        S.cone(q(5,H,7.2*k),q(6,1.6,7.6*k),1.0,.9,ROCKW); S.cone(q(-6,H,7.2*k),q(-7,1.6,7.6*k),1.0,.9,ROCKW)
        S.cone(q(-6.4,H,7.4*k),q(-11,H+24,7.4*k),1.1,1.0,ROCKW); S.cone(q(-9.4,H+9,8.4*k),q(5,H+9,8.6*k),1.0,1.0,ROCKW)
    S.box(q(-9.8,H+19,0),F.Rp@R,(1.0,4.0,7.6),.6,ROCKW)
CAST['great_grandmother']=person('Great-grandmother','gran','pale',h_bun('part',3.2,(-8.8,3.6)),'e8e4dc',title='sit down, child. Longer than that',trunk=T_(LILAC,(vneck(17.5,4,.7),CREAM)),seat=LILAC,colour=(110,96,142),hat=lambda F:(F.S.ell(F.P(-3.4,6.4,0),F.Rh,V(5.2,3.0,5.8)*F.b.hs,WHITE),F.S.ell(F.P(-1.6,5.8,0),F.Rh,V(5.0,1.2,6.6)*F.b.hs,WHITE)),browm=M('d8d4cc'),
  legs=dict(kind='stocking',m=LEAD,shoe='slipper',boot=LILACD),arms=dict(kind='long',m=LILAC,cuff=CREAM),face=dict(nose='long',age=1,eye=(96,110,124),glasses=BRASS),base=dict(mouth='smile',brow=1),
  extras=[skirt(C_(LILAC,(lambda u,w:w>.92,LILACD)),L=.72,flare=4.4,fold=7,depth=.10),shawl(M('e8dcc0'),1.3)])
GG=CAST['great_grandmother']; GG['stand']=dict(hR=(.40,-.56,.02),eR=(-.5,-.6,.8),hL=(.30,-.66,-.20),held=(cane,1),hpitch=-4); GG['hold']=dict(hR=(.40,-.56,.02),eR=(-.5,-.6,.8),held=(cane,1)); GG['gait']=dict(step=.13,up=.05,bob=.6,lean=8,sway=3,arm=.18)
gsit=lambda a=0.0,**k:P_(REST,dict(yaw=40,bob=-9,sit=1,shift=(-2,0),fR=(.54,0,.24),fL=(.54,0,.24),kR=(.6,1,.3),kL=(.6,1,.3),hR=(.46,-.56,-.20),hL=(.46,-.58,-.20),eR=(-.4,-.6,1),eL=(-.4,-.6,1),lean=-a,held=(rocker,a)),k)
GG['rows']=[('Rocks by the fire',[gsit(a,eye=e,mouth='smile') for a,e in ((0,'open'),(5,'happy'),(0,'open'),(-5,'happy'))],'16 16 16 16'),
 ('Over her spectacles',[gsit(hpitch=-12,eye='wide',brow=2,mouth='flat',htilt=6),gsit(hpitch=-10,eye='side',brow=2,mouth='smirk',htilt=-4)],'40 40'),
 ('Tells an old tale',[gsit(hR=(.66,-.14,.24),gR='open',mouth='talk',brow=2),gsit(hR=(.52,.18,.30),gR='finger',mouth='oh',eye='wide',brow=2,lean=8),gsit(hR=(.62,-.24,.40),gR='palm',hL=(.62,-.24,.40),gL='palm',mouth='laugh',eye='happy')],'24 24 24'),
 ('Waves you closer',[gsit(hR=(.62,y,.10),gR='open',mouth='smile',lean=10) for y in (.00,-.22)],'12 12'),
 ('Nods off',[gsit(a,hpitch=hp,eye='shut',mouth=mo,htilt=12) for a,hp,mo in ((-2,-20,'flat'),(2,-28,'oh'))],'60 60')]
# ================================================================ PIPE GRANDFATHER
CARD=M('6a7a4a'); CARDD=M('4c5a34'); PIPEW=M('5a2e1a'); SMOKE=M('cfd0d6',bias=.1)
def pipe(F,smoke=0,h=None,ring=0):
    S=F.S
    if h is None:
        a=F.P(F.b.hs*7.2,-3.8,1.6); b=a+F.Rh@V(5.6,-1.8,1.4)
    else:
        b=F.w[h]+F.Rp@V(1.6,1.6,0); a=b-F.Rp@V(5.0,-1.2,0)
    S.cone(a,b,.7,.8,PIPEW); S.cone(b-V(0,1.0,0),b+V(0,2.6,0),1.6,2.0,PIPEW)
    for i in range(smoke): S.ell(b+V(math.sin(i*2.1)*1.6,5.0+i*3.6,0)+F.Rp@V(i*.8,0,0),F.Rp,(1.3+i*.35,1.3+i*.3,1.3+i*.35),SMOKE)
    if ring:
        c=F.P(F.b.hs*7.2+5+ring*4,-2.0+ring*3.2,2.0); S.ring(c,frame(nrm(F.Rp@V(0,0,1)),V(0,1,0)),2.0+ring*1.3,.7,SMOKE)
CAST['pipe_grandfather']=person('Pipe grandfather','oldm','rosy',h_under(3.6,az=(-116,116)),'d0c8bc',title='now where did I put it? Ah',trunk=T_(CARD,(vneck(20.5,9,.55),CREAM)),seat=M('6a5442'),colour=(96,112,68),beard=beard(3.0,1.0),browm=M('d0c8bc'),
  legs=dict(kind='trousers',m=M('6a5442'),shoe='slipper',boot=M('8a3c34')),arms=dict(kind='long',m=CARD,cuff=CARDD),face=dict(nose='bulb',age=1,eye=(80,100,90),blush=1),base=dict(mouth='smile',brow=1),
  extras=[buttons(WOODL,4,0,.12,.56),lapels(CARDD)])
PG=CAST['pipe_grandfather']; PG['stand']=dict(BEHIND,held=(pipe,),hpitch=2); PG['hold']=dict(BEHIND,held=(pipe,)); PG['gait']=dict(step=.19,up=.07,bob=.8,lean=5,arm=.2)
pg=lambda **k:P_(REST,BEHIND,dict(yaw=54,held=(pipe,)),k)
PG['rows']=[('Lights his pipe',[pg(hR=(.60,.02,-.30),hL=(.52,-.16,-.34),eR=(-.3,-.9,.8),eL=(-.3,-.9,.8),held=[(pipe,),(lambda F:flame(F.S,F.P(F.b.hs*12.6,-1.8,3.0),.5),)],hpitch=-8,eye='shut',mouth='flat'),pg(hR=(.56,-.10,-.28),eR=(-.3,-.9,.8),held=(pipe,2),eye='happy',mouth='smile')],'30 30'),
 ('Smoke rings',[pg(held=(pipe,0,None,r),eye=e,mouth='oh',hpitch=8) for r,e in ((0,'shut'),(1,'shut'),(2,'open'),(3,'happy'))],'20 14 14 24'),
 ('Points with it',[pg(hR=(.74,-.14,.16),eR=(-.3,-.9,.8),held=(pipe,1,1),mouth='talk',brow=2),pg(hR=(.66,.06,.22),eR=(-.3,-.9,.8),held=(pipe,0,1),mouth='flat',brow=1,hpitch=6)],'24 24'),
 ('Strokes his beard',[pg(hR=(.56,y,-.36),eR=(-.2,-1,.6),gR='open',eye='side',mouth='flat',htilt=7) for y in (-.02,-.18)],'24 24')]+keep(FEEL(),held=(pipe,))
# ================================================================ TWINS
TWA=M('c85a3c'); TWB=M('3c7a9a'); TWL=M('e8e0cc')
def twinfig(main,cap_):
    return person('Twins','small','fair',h_bob(6,'fringe',2),'b8782c',title='he started it',trunk=T_(main,(lambda x,y,z:y>9.6,TWL)),seat=main,colour=(176,92,60),
      legs=dict(kind='shorts',m=main,shoe='shoe',boot=LEAD,sock=TWL),arms=dict(kind='puff',m=TWL,cuff=main),face=dict(nose='button',eye=(70,90,60),blush=1,gap=1,ez=3.0),base=dict(brow=2,mouth='smile'),
      extras=[belt(cap_,2.0,.8),headband(cap_,bow=cap_)])
TW2=twinfig(TWB,TWA)
def twin(F):
    k=dict(F.p); k['held']=None; k['dx']=F.p.dx+18.0; k.update(F.p.get('twin') or {}); merge(F,Fig(TW2,k))
CAST['twins']=twinfig(TWA,TWB); TW=CAST['twins']; TW['extras']=TW['extras']+[twin]; TW['base']=dict(brow=2,mouth='smile',dx=-9.0)
TW['stand']={}; TW['gait']=dict(step=.28,up=.15,bob=1.5,arm=.40)
tw=lambda other=None,**k:P_(REST,dict(yaw=72,twin=other or {}),k)
UPR=dict(hR=(.16,.70,.44),gR='open',eR=(-.2,-.6,1)); UPL=dict(hL=(.16,.70,.44),gL='open',eL=(-.2,-.6,1))
PAT=dict(hR=(.90,-.10,-.20),hL=(.90,-.34,-.20),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),gR='open',gL='open')
PAT2=dict(hR=(.90,-.34,-.20),hL=(.90,-.10,-.20))
TW['rows']=[('Copycats',[tw(dict(mouth='flat'),mouth='laugh',eye='happy',**UPR),tw(dict(mouth='laugh',eye='happy',**UPR)),tw(dict(mouth='flat'),mouth='laugh',eye='happy',**UPL),tw(dict(mouth='laugh',eye='happy',**UPL))],'20 20 20 20'),
 ('Pat-a-cake',[P_(REST,h,yaw=18,dx=-9.0,mouth=m,eye=e,twin=P_(h,yaw=162,dx=10.0)) for h,m,e in ((PAT,'grin','open'),(P_(PAT,PAT2),'laugh','happy'))],'14 14'),
 ('A secret',[tw(dict(yaw=90,hyaw=0,eye='wide',mouth='oh',brow=2),yaw=30,lean=14,hR=(.58,.10,.02),gR='open',eR=(-.3,-1,.6),mouth='talk',eye='side'),tw(dict(yaw=90,eye='happy',mouth='laugh'),yaw=30,lean=14,hR=(.58,.10,.02),gR='open',eR=(-.3,-1,.6),mouth='smirk',eye='side')],'30 30'),
 ('It was him!',[tw(dict(yaw=150,hR=(.86,-.06,-.06),gR='point',mouth='shout',brow=-1),yaw=30,hR=(.86,-.06,-.06),gR='point',mouth='shout',brow=-1,eye='shut'),tw(dict(yaw=130,hR=CROSSED['hR'],hL=CROSSED['hL'],eR=CROSSED['eR'],eL=CROSSED['eL'],eye='shut',mouth='frown',brow=-1),yaw=50,hR=CROSSED['hR'],hL=CROSSED['hL'],eR=CROSSED['eR'],eL=CROSSED['eL'],eye='shut',mouth='frown',brow=-1)],'30 40')]+[(n,[P_(p,twin={}) for p in f],t) for n,f,t in FEEL()]
# ================================================================ HERMIT
LEAF=M('5a7a3c'); LEAFD=M('3e5828'); HAIRH=M('c8c4b8'); ROPE_=M('c8a060')
def stick_(F,h=1):
    S=F.S; w=F.w[h]+F.Rp@V(.6,0,0); foot=V(w[0],.8,w[2])+F.Rp@V(1.6,0,1.2*h); top=w+(w-foot)*.9
    top=np.array([top[0],min(top[1],F.b.hip+F.b.tl+22),top[2]]); S.cone(foot,top,1.0,1.2,WOOD); S.ell(top,F.Rp,(2.4,2.2,2.4),WOOD); S.ell(top+V(0,2.6,0)+F.Rp@V(1.4,0,0),F.Rp,(1.6,1.0,1.2),LEAF)
def sprig(F,h=1): w=F.w[h]; [F.S.ell(w+F.Rp@V(math.cos(i*2.2)*2.2,2.0+i*1.2,math.sin(i*2.2)*2.2),F.Rp,(1.8,1.0,1.4),LEAF) for i in range(4)]; F.S.cone(w-V(0,2,0),w+V(0,6,0),.5,.5,LEAFD)
def rock(F): F.S.ell(G_(F,-9.0,7.0,0),F.Rp,(9.0,8.0,12.0),M('8a8680')); F.S.ell(G_(F,-13.0,4.0,9.0),F.Rp,(5.0,4.4,5.0),M('76726c'))
def rags(F):
    low=F.p.get('sit') or F.p.bob<-6
    skirt(C_(LEAF,(lambda u,w:(w>.72)&(((u*14)%1)<.45),LEAFD)),L=.34 if low else .58,flare=2.0 if low else 4.6,fold=9,depth=.18,rag=.3)(F)
CAST['hermit']=person('Hermit','lean','tan',h_long(16,'mess',9),'c8c4b8',title='go away. Well, come in first',trunk=T_(LEAF,(vneck(22,6,.6),M(SKINS['tan']))),seat=LEAFD,colour=(78,104,56),beard=beard(8.5,1.05),browm=HAIRH,bodyx=dict(hunch=18),
  legs=dict(kind='shorts',m=LEAFD,shoe='shoe',boot=M('b89a5c'),sock=M(SKINS['tan'])),arms=dict(kind='long',m=LEAF,wide=1,cuff=LEAFD),face=dict(nose='long',age=1,eye=(90,120,80)),base=dict(mouth='flat',brow=1),
  extras=[rags,belt(ROPE_,3.0,.9,knot=True),pouch(LEA,-1)])
HM=CAST['hermit']; STK=dict(hR=(.46,-.40,.20),eR=(-.4,-.8,.8),held=(stick_,1)); HM['stand']=STK; HM['hold']=STK; HM['gait']=dict(step=.22,up=.09,bob=1.2,lean=7,arm=.26)
hm=lambda **k:P_(REST,STK,dict(yaw=58),k)
HM['rows']=[('Squints at you',[hm(lean=16,eye=e,mouth='flat',brow=-1,htilt=t,hL=(.52,.30,-.16),gL='open',eL=(-.2,-1,.8)) for e,t in (('glare',0),('side',9))],'40 40'),
 ('Shoos you off',[hm(hR=(.56,.26,.36),eR=(-.3,-1,.6),mouth='shout',eye='glare',brow=-1,lean=a,hL=(.10,-.70,.40)) for a in (-4,10)],'14 14'),
 ('Gathers herbs',[P_(REST,yaw=52,bob=-13,lean=28,fR=(.30,0,.22),fL=(-.22,0,.20),hR=(.82,-.60,-.06),eR=(-.3,-.8,.8),hL=(.40,-.60,.20),mouth='flat',eye='open',hpitch=-6),P_(REST,yaw=58,hR=(.60,.00,-.16),eR=(-.3,-1,.6),held=(sprig,1),hL=(.12,-.80,.18),mouth='smile',eye='happy')],'40 40'),
 ('Sits and thinks',[P_(REST,yaw=48,bob=-21,sit=1,shift=(-4,0),fR=(.60,0,.24),fL=(.40,0,.24),kR=(.4,1,.3),kL=(.4,1,.3),hR=(.56,.00,-.30),eR=(.0,-1,.5),gR='open',hL=(.44,-.62,-.10),held=(rock,),eye=e,mouth='flat',hpitch=-8) for e in ('open','shut')],'60 60')]+keep(FEEL(),held=(stick_,1),hR=STK['hR'],eR=STK['eR'])
# ================================================================ MARKET SHOPPER
BERRY=M('a83c5c'); BERRYD=M('7a2a42'); MELON=M('8ab048'); MELOND=M('5a8030'); LEEK=M('d8e0b0')
def shopbag(F,h=-1,full=1):
    c=F.w[h]+V(0,-6.4,0)+F.Rp@V(1.6,0,1.2*h); basket(F,c,r=5.8,H=5.2,load=None,handle=True)
    if full:
        for x,y,z,m in ((2.0,.6,1.6,APPLE),(-1.0,1.0,-2.0,MELON),(.4,1.6,.2,M('e08a2c'))): F.S.ell(c+F.Rp@V(x,y,z),F.Rp,(2.4,2.2,2.4),m)
        F.S.cone(c+F.Rp@V(-1.6,0,2.4),c+F.Rp@V(-2.6,8.0,3.6),1.2,1.0,LEEK); F.S.ell(c+F.Rp@V(-2.8,9.4,3.9),F.Rp,(1.6,2.2,1.6),GRN)
def melon(F,at=1,h=1):
    c=((F.w[1]+F.w[-1])/2 if at==0 else F.w[h])+F.Rp@V(2.0,1.4,0); F.S.ell(c,F.Rp,(4.4,4.2,4.4),MELON); [F.S.ell(c,F.Rp@ry(a),(4.5,4.0,.8),MELOND) for a in (30,100)]
CAST['market_shopper']=person('Market shopper','matron','brown',h_bun('part',4.2,(-9.2,4.8)),'241612',title='two for a copper? Three, surely',trunk=T_(BERRY,(vneck(20,6,.8),CREAM)),seat=BERRY,colour=(150,52,84),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=LEAD),arms=dict(kind='rolled',m=BERRY,cuff=CREAM),face=dict(nose='broad',eye=(70,46,32),lash=1,blush=1,earring=GOLD),base=dict(mouth='smile',brow=1),
  extras=[skirt(C_(BERRY,(lambda u,w:w>.93,BERRYD),(lambda u,w:(w>.82)&(w<.85),CREAM)),L=.80,flare=6.0,fold=8,depth=.11),apron(M('e8dcc0'),L=.50,w=50,flare=4,fold=4),belt(BERRYD,4.2,1.1),headband(M('e8b84a'))])
MS=CAST['market_shopper']; SHOP=dict(hL=(.22,-.70,.30),eL=(-.7,-.3,1),held=(shopbag,-1)); MS['stand']=dict(SHOP,hR=ONEHIP['hR'],eR=ONEHIP['eR']); MS['hold']=SHOP; MS['gait']=dict(step=.23,up=.10,bob=1.2,sway=3,arm=.32)
ms=lambda **k:P_(REST,SHOP,dict(yaw=56),k)
MS['rows']=[('Haggles',[ms(hR=(.62,.06,.20),eR=(-.3,-1,.6),gR='finger',mouth='talk',brow=2,hpitch=4),ms(hR=(.62,.06,.02),eR=(-.3,-1,.6),gR='finger',mouth='shout',brow=1,hpitch=-4,lean=8),ms(hR=ONEHIP['hR'],eR=ONEHIP['eR'],eye='shut',mouth='frown',hyaw=-30,hpitch=12)],'18 18 40'),
 ('Sniffs a melon',[ms(hR=(.56,-.20,-.28),eR=(-.3,-.9,.8),held=[(shopbag,-1),(melon,)],eye='open',mouth='flat'),ms(hR=(.54,.04,-.30),eR=(-.2,-1,.6),held=[(shopbag,-1),(melon,)],eye='shut',mouth='smile',hpitch=-8)],'30 40'),
 ('Counts her change',[ms(hR=(.52,-.30,-.30),gR='open',held=[(shopbag,-1),(lambda F:[F.S.ell(F.w[1]+F.Rp@V((i%2)*1.6+.6,1.8+i*.35,(i%3-1)*1.4),F.Rp,(1.2,.6,1.2),GOLD) for i in range(4)],)],hpitch=-18,mouth=mo,eye=e) for mo,e in (('talk','open'),('frown','side'))],'30 30'),
 ('Too heavy!',[ms(hR=(.34,-.82,-.24),hL=(.34,-.82,-.24),eR=(-.4,-.4,1),eL=(-.4,-.4,1),lean=l,bob=b,eye='shut',mouth=mo,brow=2,blush=1,held=(shopbag,-1)) for l,b,mo in ((22,-4,'shout'),(-6,0,'oh'))],'24 30')]+keep(FEEL(),held=(shopbag,-1),hL=SHOP['hL'],eL=SHOP['eL'])
