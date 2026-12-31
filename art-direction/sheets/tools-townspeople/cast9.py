"""Everyday people of no trade: suitor, sweetheart, hoop child, kite child, beggar, draughts player, bird feeder, bookworm."""
from cast8 import *
CAST={}
GRN=M('5d8a3c'); REDR=M('c2303c')
def rose(F,h=1,d=(.25,1,0),at=None):
    S=F.S; w=(F.w[h] if at is None else at)+F.Rp@V(1.6,.8,0); D=nrm(F.Rp@V(*d)); t=w+D*7.5; S.cone(w-D*3,t,.65,.65,GRN)
    S.ell(t+V(0,1.2,0),F.Rp,(2.4,2.3,2.4),REDR); S.ell(t+V(0,2.6,0),F.Rp,(1.4,1.3,1.4),RED); S.ell(w+D*3+F.Rp@V(0,0,1.8),F.Rp,(.8,.6,2.0),GRN)
def keep(rows,**k): return [(n,[P_(p,**k) for p in f],t) for n,f,t in rows]
# ================================================================ SUITOR
SLATEB=M('5a6a9a'); SLATED=M('3f4a70'); TAN_=M('8a6a44')
HID=dict(hR=(-.52,-.56,.10),hL=(.10,-.82,.20),eR=(-.8,0,1),eL=(-.9,-.1,.5))
CAST['suitor']=person('Suitor','lean','rosy',h_short('part',5.0,seed=2),'c07a30',title='I was just passing. For the fifth time',trunk=T_(CREAM,(lambda x,y,z:(x>0)&(np.abs(z)>2.2),SLATEB),(lambda x,y,z:x<=0,SLATEB)),seat=TAN_,colour=(72,88,140),
  legs=dict(kind='trousers',m=TAN_,shoe='shoe',boot=LEA),arms=dict(kind='long',m=CREAM,cuff=CREAM),face=dict(nose='button',eye=(70,100,80),blush=1),base=dict(mouth='flat',brow=2),
  extras=[coat(C_(SLATEB,(lambda u,w:(u<.03)|(u>.97),SLATED)),L=.34,open_=40,flare=3.4,fold=4),cravat(M('c2303c')),buttons(BRASS,3,(-3.0,3.0),.25,.6)])
SU=CAST['suitor']; SU['stand']=dict(HID,held=(rose,1,(-.9,1,.3)),htilt=4); SU['hold']=dict(HID,held=(rose,1,(-.9,1,.3))); SU['holdw']=lambda i,s:dict(hR=HID['hR'],eR=HID['eR']); SU['gait']=dict(step=.25,up=.11,bob=1.1,arm=.28)
su=lambda **k:P_(REST,HID,dict(yaw=60,held=(rose,1,(-.9,1,.3))),k)
SU['rows']=[('Hides a rose',[su(hyaw=28,eye='side',mouth='flat'),su(hyaw=-34,eye='side',mouth='flat'),su(eye='wide',mouth='oh',brow=2,bob=1.2)],'20 20 24'),
 ('Offers the rose',[su(yaw=34,hR=(.92,-.20,.04),eR=(-.3,-.9,.8),held=(rose,1,(.5,1,0)),lean=14,eye='shut',mouth='smile',blush=1,hL=(.42,-.30,-.30),eL=(-.2,-.8,.8),gL='open'),su(yaw=34,hR=(.96,-.16,.04),eR=(-.3,-.9,.8),held=(rose,1,(.5,1,0)),lean=17,eye='open',mouth='grin',brow=2,blush=1,hL=(.42,-.30,-.30),eL=(-.2,-.8,.8),gL='open',hpitch=8)],'40 50'),
 ('Rehearses',[su(hR=(-.52,-.56,.10),hL=(.52,-.22,-.34),eL=(-.3,-.9,.8),gL='open',mouth='talk',eye='shut',hpitch=6),su(hL=(.70,-.06,.30),eL=(-.3,-.9,.6),gL='palm',mouth='talk',eye='happy',hpitch=10,lean=-4),su(hL=(.30,.30,-.26),eL=(-.2,-.6,1),gL='open',mouth='frown',eye='side',brow=1,htilt=10)],'20 20 30'),
 ('A great sigh',[su(hpitch=14,eye='happy',mouth='oh',lean=-6,bob=.8,blush=1),su(hpitch=-12,eye='shut',mouth='smile',lean=6,bob=-1.0,blush=1)],'36 36'),
 ('Dejected',[su(hR=(.20,-.88,.14),held=(rose,1,(.6,-1,.2)),hpitch=-24,lean=10,eye='sad',brow=1,mouth='frown')],'60')]+keep(FEEL(),held=(rose,1,(-.9,1,.3)),hR=HID['hR'],eR=HID['eR'])
# ================================================================ SWEETHEART
SKY=M('7ab0c8'); SKYD=M('52809a'); CORAL=M('d8705a')
CAST['sweetheart']=person('Sweetheart','woman','deep',h_braid('part',8,M('d8705a'),shoulder=1),'1c1214',title='oh. Were you passing again?',trunk=T_(SKY,(vneck(20,5,.8),CREAM)),seat=SKY,colour=(72,128,150),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=CORAL),arms=dict(kind='puff',m=CREAM,cuff=SKY),face=dict(nose='button',eye=(74,48,36),lash=1,blush=1,earring=BRASS),base=dict(mouth='smile'),
  extras=[skirt(C_(SKY,(lambda u,w:w>.93,CREAM),(lambda u,w:(w>.80)&(w<.83),CORAL)),L=.78,flare=7.2,fold=10,depth=.13),belt(CORAL,4.4,1.1),collar(WHITE),headband(M('d8705a'),bow=CORAL)])
SW=CAST['sweetheart']; SW['stand']=dict(FOLDED,htilt=6); SW['gait']=dict(step=.20,up=.09,bob=.9,sway=2,arm=.24)
sw=lambda **k:P_(REST,FOLDED,dict(yaw=60),k)
SW['rows']=[('Watches the road',[sw(hR=(.54,.26,-.16),eR=(-.2,-1,.8),gR='open',hyaw=a,lean=6,eye=e,mouth='flat') for a,e in ((22,'side'),(-26,'side'))],'40 40'),
 ('Smells the rose',[sw(hR=(.54,-.06,-.32),hL=(.50,-.18,-.34),eR=(-.3,-1,.6),eL=(-.3,-1,.6),held=(rose,1,(0,1,0)),eye=e,mouth='smile',blush=1,htilt=t) for e,t in (('shut',4),('happy',-6))],'40 40'),
 ('Twirls her braid',[sw(hL=(.36,-.14,-.02),eL=(-.3,-.9,.9),gL='finger',eye='side',mouth='smile',htilt=10,tilt=3),sw(hL=(.40,-.06,-.14),eL=(-.3,-.9,.9),gL='finger',eye='happy',mouth='smile',htilt=4,tilt=-2)],'24 24'),
 ('Giggles',[sw(hR=(.58,.04,-.30),eR=(-.3,-1,.6),gR='open',eye='happy',mouth='laugh',hpitch=hp,bob=b,blush=1) for hp,b in ((-6,0),(2,-1.0))],'10 10'),
 ('Pretends not to notice',[sw(hR=BEHIND['hR'],hL=BEHIND['hL'],eR=BEHIND['eR'],eL=BEHIND['eL'],hpitch=16,hyaw=-26,eye='shut',mouth='flat',blush=1),sw(hR=BEHIND['hR'],hL=BEHIND['hL'],eR=BEHIND['eR'],eL=BEHIND['eL'],hpitch=10,hyaw=10,eye='side',mouth='smirk',blush=1)],'44 30')]+FEEL()
# ================================================================ HOOP CHILD
RUSTK=M('b0582c'); MOSSK=M('5e7a3a'); HOOPM=M('b88a48')
def hoop(F,at='ground',turn=0,fwd=12.0,h=1):
    S=F.S; r=9.0
    if at=='ground': c=G_(F,fwd,r+.6,5.0); ax=F.Rp@V(0,0,1)
    elif at=='over': c=(F.w[1]+F.w[-1])/2+V(0,3.0,0); ax=F.Rp@V(1,0,0)
    elif at=='face': c=(F.w[1]+F.w[-1])/2+F.Rp@V(.5,1.0,0); ax=F.Rp@V(1,0,0)
    else: c=F.w[h]+V(0,6.0,0); ax=F.Rp@V(0,0,1)
    u=nrm(np.cross(ax,V(0,1,0))) if abs(ax[1])<.9 else F.Rp@V(1,0,0); v=nrm(np.cross(u,ax))
    S.ring(c,frame(u,v),r,.8,HOOPM)
    for k in (0,1): a=math.radians(turn+180*k); S.ell(c+u*math.cos(a)*r+v*math.sin(a)*r,F.Rp,(1.3,1.3,1.3),REDR)
    if at=='ground': S.cone(F.w[h],c+u*(-r*.5)+v*(r*.86) if (u@(F.Rp@V(1,0,0)))>0 else c+u*(r*.5)+v*(r*.86),.6,.6,WOOD)
CAST['hoop_child']=person('Hoop child','child','tan',h_curly(2.5,9,.8),'3a2214',title='forty-one without stopping! Nearly',trunk=T_(RUSTK,(vneck(14,5,.8),CREAM)),seat=MOSSK,colour=(168,86,44),hat=flatcap(MOSSK),
  legs=dict(kind='shorts',m=MOSSK,shoe='shoe',boot=LEAD,sock=CREAM),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),face=dict(nose='button',eye=(70,48,30),blush=1,gap=1,ez=3.0),base=dict(brow=2,mouth='grin'),
  extras=[belt(LEA,2.2,.8)])
HC=CAST['hoop_child']; CARRY=dict(hR=(.10,-.70,.40),eR=(-.6,-.3,1),held=(hoop,'hand',0)); HC['stand']=CARRY; HC['hold']=CARRY; HC['gait']=dict(step=.30,up=.16,bob=1.5,arm=.40)
hc=lambda **k:P_(REST,dict(yaw=40),k)
HC['rows']=[('Rolls the hoop',[P_(p,held=(hoop,'ground',i*40),hR=(.46+.06*(i%2),-.48,.24),eR=(-.6,-.4,1)) for i,p in enumerate(RUN(24))],'6 6 6 6'),
 ('Holds it high',[hc(yaw=66,hR=(.30,.66,.34),hL=(.30,.66,.34),eR=(-.2,-.4,1),eL=(-.2,-.4,1),held=(hoop,'over',t),mouth='laugh',eye='happy',hpitch=8,bob=b) for t,b in ((0,0),(30,1.6))],'14 14'),
 ('Peeks through',[hc(yaw=72,hR=(.70,.06,.22),hL=(.70,.06,.22),eR=(-.3,-1,.6),eL=(-.3,-1,.6),held=(hoop,'face',90),eye=e,mouth=mo,htilt=t) for e,mo,t in (('wide','oh',0),('happy','grin',12))],'30 30'),
 ('It got away!',[hc(yaw=30,hR=(.90,-.14,.10),hL=(.82,-.30,.12),gR='open',gL='open',lean=20,eye='wide',mouth='shout',brow=2,held=(hoop,'ground',20,30.0,-1),fR=(.40,.14,.14),fL=(-.34,.18,.14))],'40')]+FEEL()
# ================================================================ KITE CHILD
YEL=M('e8c030'); TEALK=M('2f8a86'); STR=M('e8e0cc')
def kite(F,dx=0,dy=0,tilt=0,string=True,h=1,held=False):
    S=F.S
    if held: c=(F.w[1]+F.w[-1])/2+F.Rp@V(3.6,3.0,0); W_,H_=6.5,9.0
    else: c=F.W(-7+dx*.4,56+dy,-20+dx); W_,H_=7.5,10.0
    X=F.Rp@V(0,0,1); U=V(0,1,0); a=math.radians(tilt); u=X*math.cos(a)+U*math.sin(a); v=U*math.cos(a)-X*math.sin(a)
    top=c+v*H_*.75; bot=c-v*H_; l=c-u*W_; r=c+u*W_
    S.tri(top,l,c,.55,REDR,.3); S.tri(top,c,r,.55,YEL,.3); S.tri(l,bot,c,.55,TEALK,.3); S.tri(c,bot,r,.55,REDR,.3)
    S.cone(top,bot,.45,.45,WOOD); S.cone(l,r,.45,.45,WOOD)
    if not held:
        p=bot
        for i in range(1,6):
            q=bot+V(math.sin(i*1.7+tilt*.1)*2.6,-4.2*i,0)+F.Rp@V(-1.0*i,0,0); S.cone(p,q,.45,.45,STR); S.ell(q,F.Rp,(1.6,1.0,1.6),(YEL,REDR,TEALK)[i%3]); p=q
    if string and not held: S.cone(F.w[h],c-v*2,.5,.5,STR)
CAST['kite_child']=person('Kite child','small','olive',h_bob(8,'fringe',4),'2a1c16',title='it is not stuck. It is resting',trunk=T_(YEL,(lambda x,y,z:(y%4.2)<1.4,TEALK)),seat=TEALK,colour=(190,140,20),
  legs=dict(kind='shorts',m=TEALK,shoe='shoe',boot=REDR,sock=CREAM),arms=dict(kind='rolled',m=YEL,cuff=TEALK),face=dict(nose='button',eye=(56,40,30),blush=1,gap=1,ez=3.0),base=dict(brow=2,mouth='smile'),
  extras=[belt(REDR,2.0,.8)])
KC=CAST['kite_child']; HOLDK=dict(hR=(.62,-.24,-.16),hL=(.62,-.24,-.16),eR=(-.3,-.8,.8),eL=(-.3,-.8,.8),held=(kite,0,0,8,False,1,True))
KC['stand']=HOLDK; KC['hold']=HOLDK; KC['gait']=dict(step=.30,up=.17,bob=1.6,arm=.40)
kc=lambda **k:P_(REST,dict(yaw=52,hR=(.40,.20,.34),hL=(.30,-.20,.10),eR=(-.3,-.8,1),eL=(-.4,-.8,.8),hpitch=18),k)
KC['rows']=[('Flies the kite',[kc(held=(kite,dx,dy,t),eye='happy',mouth='grin',lean=-7) for dx,dy,t in ((0,0,-8),(-3,3,6),(0,5,14),(3,2,2))],'14 14 14 14'),
 ('Tugs the string',[kc(held=(kite,0,0,0),lean=-4,mouth='flat',brow=1),kc(held=(kite,-5,-8,-22),lean=-20,hR=(.20,-.10,.30),hL=(.24,-.24,.08),fR=(.34,0,.2),fL=(-.24,0,.16),mouth='frown',eye='glare',brow=-1),kc(held=(kite,3,7,16),lean=-10,mouth='laugh',eye='happy')],'16 16 24'),
 ('Runs to lift it',[P_(p,held=(kite,(0,-2,0,2)[i],(-10,-6,-8,-5)[i],(-14,-4,8,-4)[i]),hR=(.16,.34,.34),eR=(-.6,-.2,1),hyaw=0) for i,p in enumerate(RUN(30))],'6 6 6 6'),
 ('Oh, it fell',[P_(REST,yaw=62,hpitch=-20,lean=8,eye='sad',brow=1,mouth='frown',hR=(.62,-.34,-.16),hL=(.62,-.34,-.16),eR=(-.3,-.8,.8),eL=(-.3,-.8,.8),held=(kite,0,0,-30,False,1,True))],'60')]+FEEL()
# ================================================================ BEGGAR
RAG=M('6e6658'); RAGD=M('4e4840'); SACKC=M('8a7450')
def cupw(F,h=1,n=0):
    w=F.w[h]+F.Rp@V(2.2,1.2,0); F.S.cone(w-V(0,1.8,0),w+V(0,2.0,0),2.3,3.0,STEEL)
    [F.S.ell(w+V(0,2.0+i*.4,0)+F.Rp@V((i%2)-.5,0,(i%3)-1),F.Rp,(1.0,.6,1.0),GOLD) for i in range(n)]
CAST['beggar']=person('Beggar','oldm','tan',h_under(5.6,b='wisps'),'b8b0a4',title='a copper, or only a good morning',trunk=T_(RAG,(lambda x,y,z:(x>0)&(np.abs(z+3.4)<2.2)&(np.abs(y-7.0)<2.6),SACKC),(vneck(20.5,7,.6),CREAM)),seat=RAGD,colour=(104,92,72),beard=beard(6.0,1.0),bodyx=dict(hunch=22),
  legs=dict(kind='trousers',m=RAGD,shoe='shoe',boot=LEAD,cuff=SACKC),arms=dict(kind='long',m=RAG,cuff=RAGD),face=dict(nose='long',age=1,eye=(96,116,130)),browm=M('b8b0a4'),base=dict(mouth='flat',brow=1),
  extras=[coat(C_(RAG,(lambda u,w:(((u*11)%1)<.45)&(w>.62)&(w<.80),SACKC),(lambda u,w:w>.90,RAGD)),L=.62,open_=30,flare=4.6,fold=6),belt(SACKC,3.0,.9,knot=True),hood(RAGD)])
BG=CAST['beggar']; CUP=dict(hR=(.60,-.40,.14),eR=(-.4,-.8,.8),held=(cupw,1,1)); BG['stand']=dict(CUP,hL=(.10,-.80,.18),hpitch=-4); BG['hold']=CUP; BG['gait']=dict(step=.17,up=.06,bob=.8,lean=6,arm=.2)
bg=lambda **k:P_(REST,CUP,dict(yaw=58),k)
GSIT=dict(bob=-22,sit=1,fR=(.62,0,.24),fL=(.50,0,.24),kR=(.2,1,.3),kL=(.2,1,.3))
BG['rows']=[('Holds out his cup',[bg(hR=(.66,-.30,.02),mouth='talk',eye='open',brow=2,lean=8),bg(hR=(.72,-.26,.02),mouth='smile',eye='open',brow=2,lean=10,hpitch=6)],'30 30'),
 ('Bows his thanks',[bg(hR=(.50,-.38,.02),hL=(.42,-.30,-.30),eL=(-.2,-.8,.8),gL='open',lean=24,hpitch=-14,eye='shut',mouth='smile')],'50'),
 ('Counts his coins',[bg(hR=(.52,-.36,-.26),hL=(.58,-.24,-.34),eL=(-.3,-.8,.8),gL='finger',held=(cupw,1,4),hpitch=-20,mouth=mo,brow=2,eye=e) for mo,e in (('talk','open'),('grin','happy'))],'30 40'),
 ('Rests by the road',[P_(REST,GSIT,yaw=54,hR=(.56,-.38,-.06),eR=(-.4,-.8,.8),hL=(.50,-.46,-.20),eL=(-.4,-.8,.8),held=(cupw,1,2),eye=e,mouth='flat',hpitch=hp) for e,hp in (('open',-6),('shut',-18))],'60 60')]+keep(FEEL(),held=(cupw,1,1))
# ================================================================ DRAUGHTS PLAYER
OCH=M('a8763a'); CHKD=M('5a3420'); CHKL=M('ecdcb4'); MEN=M('b8303c'); MENB=M('2c2430')
def table(F,H=29,fwd=17.0,move=0):
    """a small table with a draughts board on it"""
    S=F.S; c=G_(F,fwd,H,0)
    S.box(c,F.Rp,(7.6,.9,8.6),.4,WOODL)
    for a in (1,-1):
        for b in (1,-1): S.cone(G_(F,fwd+5.6*a,H,6.6*b),G_(F,fwd+6.0*a,1,7.0*b),1.2,1.0,WOOD)
    S.box(c+V(0,1.3,0),F.Rp,(5.6,.45,6.4),.2,CHKL)
    for i in range(4):
        for j in range(4):
            if (i+j)%2: S.box(c+F.Rp@V((i-1.5)*2.7,1.75,(j-1.5)*3.1),F.Rp,(1.25,.3,1.45),.1,CHKD)
    for x,z,m in ((-1.5,-.5,MEN),(-1.5,1.5,MEN),(-.5,.5,MEN),(.5,-1.5,MENB),(1.5,-.5,MENB),(1.5,1.5,MENB)):
        S.ell(c+F.Rp@V(x*2.7,2.6,z*3.1),F.Rp,(1.3,.8,1.3),m)
def chairw(F,H=19):
    S=F.S; c=G_(F,-10.0,H,0); S.box(c,F.Rp,(5.6,1.0,7.0),.5,WOODL)
    for a in (1,-1):
        for b in (1,-1): S.cone(G_(F,-10+4.4*a,H,5.6*b),G_(F,-10+5.0*a,1,6.2*b),1.2,1.0,WOOD)
    for b in (1,-1): S.cone(G_(F,-15.2,H,5.6*b),G_(F,-16.4,H+17,5.6*b),1.1,1.0,WOOD)
    S.box(G_(F,-16.3,H+15,0),F.Rp,(.9,2.4,6.6),.4,WOODL)
def folded(F,h=-1): q=F.w[h]+F.Rp@V(0,-2.0,1.8*h); F.S.box(q,F.Rp,(5.0,5.6,1.0),.3,CHKL); [F.S.box(q+F.Rp@V((i-1.5)*2.4,(j-1.5)*2.6,1.1*h),F.Rp,(1.15,1.25,.25),.1,CHKD) for i in range(4) for j in range(4) if (i+j)%2]
def man_(F,h=1): F.S.ell(F.w[h]+F.Rp@V(.8,1.8,0),F.Rp,(1.7,1.0,1.7),MEN)
CAST['draughts_player']=person('Draughts player','stout','pale',h_under(4.0,az=(-112,112)),'b4aea6',title='your move. It has been your move since noon',trunk=T_(CREAM,(lambda x,y,z:(x>0)&(np.abs(z)>2.8)&(y<17),OCH),(lambda x,y,z:(x<=0)&(y<17),OCH)),seat=M('5a4a3c'),colour=(150,104,48),beard=moustache(1.3,.5),browm=M('b4aea6'),
  legs=dict(kind='trousers',m=M('5a4a3c'),shoe='slipper',boot=M('7a3a34')),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),face=dict(nose='bulb',age=1,eye=(70,80,100),glasses=BRASS),base=dict(mouth='flat',brow=1),
  extras=[belt(LEA,2.8,1.3,buckle=BRASS),buttons(BRASS,3,0,.3,.7)])
DP=CAST['draughts_player']; DP['stand']=dict(BEHIND,hL=(.18,-.66,.22),eL=(-.7,-.3,1),held=(folded,-1)); DP['hold']=dict(hL=(.18,-.66,.22),eL=(-.7,-.3,1),held=(folded,-1)); DP['gait']=dict(step=.22,up=.09,bob=1.0,sway=2,arm=.28)
ds=dict(bob=-10,sit=1,shift=(-6,0),dx=0,fR=(.55,0,.30),fL=(.55,0,.30),kR=(.6,1,.3),kL=(.6,1,.3))
dp=lambda **k:P_(REST,ds,dict(yaw=40,hR=(.62,-.40,-.10),hL=(.62,-.40,-.10),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=[(chairw,),(table,)]),k)
DP['rows']=[('Studies the board',[dp(hR=(.46,.04,-.34),eR=(-.1,-1,.6),gR='open',hpitch=h,lean=10,eye=e,htilt=t) for h,e,t in ((-14,'open',0),(-10,'side',8))],'50 40'),
 ('Makes his move',[dp(hR=(.56,-.14,-.10),held=[(chairw,),(table,),(man_,1)],hpitch=-8,brow=2),dp(hR=(.84,-.34,-.14),held=[(chairw,),(table,),(man_,1)],hpitch=-14,lean=18),dp(hR=(.50,-.28,.04),hpitch=4,eye='happy',mouth='smile')],'24 16 30'),
 ('Crown me!',[dp(hR=(.22,.62,.40),hL=(.22,.62,.40),eR=(-.3,-.6,1),eL=(-.3,-.6,1),gR='open',gL='open',eye='happy',mouth='laugh',hpitch=8,lean=-6)],'50'),
 ('Grumbles',[dp(hR=CROSSED['hR'],hL=CROSSED['hL'],eR=CROSSED['eR'],eL=CROSSED['eL'],eye='side',mouth=mo,brow=-1,hpitch=2,htilt=t) for mo,t in (('frown',6),('talk',-4))],'30 16'),
 ('Nods off',[dp(hR=(.44,-.62,-.16),hL=(.44,-.62,-.16),eye='shut',mouth=mo,hpitch=hp,htilt=12,lean=ln) for mo,hp,ln in (('flat',-20,-4),('oh',-28,0))],'60 60')]+keep(FEEL(),held=(folded,-1),hL=(.18,-.66,.22),eL=(-.7,-.3,1))
# ================================================================ BIRD FEEDER
HEATH=M('7a5a7a'); HEATHD=M('5c425c'); PIGEON=M('8a92a4'); PIGD=M('5a6276'); SEED=M('e8c868'); BAGM=M('b89a6a')
def bird(F,fwd,z,peck=0,face=1,y=0,at=None,m=PIGEON):
    S=F.S; c=G_(F,fwd,4.0+y,z) if at is None else at; d=F.Rp@V(-1.0*face,0,.4)
    S.ell(c,F.Rp,(3.8,2.9,2.8),m); hd=c+d*3.2+V(0,(2.8 if not peck else -.9),0); S.ell(hd,F.Rp,(1.9,1.9,1.8),PIGD)
    S.cone(hd+d*1.2,hd+d*3.4+V(0,-.6 if not peck else -1.4,0),.7,.5,GOLD); S.cone(c-d*2.4,c-d*6.4+V(0,1.0,0),1.6,.8,PIGD)
    if at is None and y==0:
        for k in (1,-1): S.cone(c+F.Rp@V(0,-1.8,.9*k),c+F.Rp@V(0,-3.0,.9*k),.5,.5,REDR)
    if y>0:
        for k in (1,-1): S.tri(c+F.Rp@V(0,.8,1.4*k),c+F.Rp@V(-1.6,4.8,6.0*k),c+F.Rp@V(2.2,1.2,3.6*k),.55,m,.3)
def flock(F,p=(0,1,0),extra=0):
    for (fwd,z),pk in zip(((24,13),(33,-1),(22,-15)),p): bird(F,fwd,z,pk,1)
def crumbs(F,k):
    for i,(x,y,z) in enumerate(((8,3,-2),(11,6,3),(14,2,7),(12,-2,-5),(16,5,-1),(10,-5,4),(17,-3,3))): F.S.ell(F.w[1]+F.Rp@V(x*(.55 if k==1 else 1.0),y*(1 if k==1 else .5)-(0 if k==1 else 14),z),F.Rp,(.8,.8,.8),SEED)
def bagc(F,h=-1):
    q=F.w[h]+F.Rp@V(1.6,-2.8,0); F.S.ell(q,F.Rp,(3.4,3.8,3.6),BAGM); F.S.ell(q+V(0,3.8,0),F.Rp,(2.0,1.0,2.2),SEED)
CAST['bird_feeder']=person('Bird feeder','gran','fair',h_bun('part',3.4,(-8.6,3.0)),'d8d2c8',title='that one with the limp gets the big crumb',trunk=T_(HEATH,(vneck(17.5,5,.8),CREAM)),seat=HEATH,colour=(108,78,108),browm=M('c8c2b8'),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEAD),arms=dict(kind='long',m=HEATH,cuff=CREAM),face=dict(nose='bulb',age=1,eye=(90,110,130),blush=1),base=dict(mouth='smile'),
  extras=[skirt(C_(HEATH,(lambda u,w:w>.92,HEATHD)),L=.76,flare=5.4,fold=8,depth=.11),apron(CREAM,L=.52,w=48,flare=4,fold=4),shawl(M('5a8a6a'),1.1)])
BF=CAST['bird_feeder']; BAG=dict(hL=(.44,-.48,-.22),eL=(-.4,-.7,.8),held=(bagc,-1)); BF['stand']=dict(BAG,hR=(.30,-.66,.16),htilt=5); BF['hold']=BAG; BF['gait']=dict(step=.18,up=.07,bob=.9,sway=3,arm=.24)
bf=lambda **k:P_(REST,BAG,dict(yaw=44),k)
BF['rows']=[('Scatters crumbs',[bf(hR=(.34,-.54,-.20),eR=(-.4,-.6,1),hpitch=-12,held=[(bagc,-1),(flock,(0,0,0))]),bf(hR=(.80,-.06,.16),eR=(-.3,-1,.6),gR='open',hpitch=-4,mouth='talk',held=[(bagc,-1),(crumbs,1),(flock,(0,0,0))]),bf(hR=(.66,-.20,.34),eR=(-.3,-1,.6),gR='open',hpitch=-14,eye='happy',held=[(bagc,-1),(crumbs,2),(flock,(1,0,1))])],'24 10 30'),
 ('Watches them peck',[bf(hR=(.40,-.56,-.20),lean=14,hpitch=-18,eye='happy',held=[(bagc,-1),(flock,p)]) for p in ((1,0,0),(0,1,0),(0,0,1),(1,1,0))],'14 14 14 14'),
 ('A bold one',[bf(hR=(.72,-.02,.20),eR=(-.3,-1,.6),gR='palm',eye='wide',mouth='oh',brow=2,held=[(bagc,-1),(lambda F:bird(F,0,0,pk,-1,at=F.w[1]+V(0,3.4,0)),),(flock,(0,1,0))]) for pk in (0,1)],'30 16'),
 ('Shoo, greedy!',[bf(hR=(.76,.20,.30),eR=(-.3,-1,.6),gR='open',lean=12,eye='glare',brow=-1,mouth='shout',held=[(bagc,-1),(lambda F:(bird(F,22,8,0,1,y=16),bird(F,14,-11,1,1)),)]),bf(hR=(.60,.34,.40),eR=(-.3,-1,.6),gR='open',lean=4,eye='happy',mouth='laugh',held=[(bagc,-1),(lambda F:(bird(F,28,10,0,1,y=28),bird(F,14,-11,0,1)),)])],'20 30')]+keep(FEEL(),held=(bagc,-1),hL=BAG['hL'],eL=BAG['eL'])
# ================================================================ BOOKWORM
INDG=M('46508a'); INDGD=M('323a66'); MUSTB=M('c8982c'); BK=(M('a8382c'),M('3e6a4a'),M('6c5284'),M('b0742c'))
def stack(F,n=4):
    S=F.S; c=(F.w[1]+F.w[-1])/2+F.Rp@V(4.4,1.0,0)
    for i in range(n):
        q=c+V(0,3.1*i,0)+F.Rp@V((i%2)*.8-.4,0,((i*3)%3-1)*.9); S.box(q,F.Rp@ry((i*23)%17-8),(4.4,1.45,6.2),.3,BK[i%4]); S.box(q+F.Rp@V(.7,0,0),F.Rp@ry((i*23)%17-8),(4.2,.8,5.7),.1,CREAM)
def spill(F):
    for i,(x,y,z,a) in enumerate(((17,12,7,35),(22,2,-5,0),(14,20,-9,-50),(25,1.6,8,12))):
        c=G_(F,x,max(1.6,y),z); R=F.Rp@rz(a)@ry(30*i); F.S.box(c,R,(3.6,1.15,4.8),.3,BK[i%4]); F.S.box(c+R@V(.5,0,0),R,(3.5,.7,4.4),.1,CREAM)
CAST['bookworm']=person('Bookworm','woman','olive',h_bun('fringe',4.0,(-8.8,5.2)),'3a2418',title='one more chapter. I said that at supper',trunk=T_(MUSTB,(vneck(20,5,.7),CREAM)),seat=INDG,colour=(70,80,138),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEA),arms=dict(kind='long',m=INDG,cuff=MUSTB),face=dict(nose='small',eye=(74,56,36),lash=1,glasses=IRON),base=dict(mouth='flat',brow=1),
  extras=[skirt(C_(INDG,(lambda u,w:w>.93,INDGD)),L=.82,flare=5.6,fold=8,depth=.11),coat(C_(INDG,(lambda u,w:(u<.04)|(u>.96),MUSTB)),L=.44,open_=40,flare=3.6,fold=4),belt(LEA,3.6,1.0),satchel])
BW=CAST['bookworm']; READ=dict(hR=(.54,-.26,-.34),hL=(.54,-.26,-.34),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(openbook,M('c2482c')))
BW['stand']=dict(READ,hpitch=-14); BW['hold']=READ; BW['holdw']=lambda i,s:dict(hR=READ['hR'],hL=READ['hL'],hpitch=-14); BW['gait']=dict(step=.17,up=.07,bob=.6,lean=3)
bw=lambda **k:P_(REST,READ,dict(yaw=58),k)
BW['rows']=[('Turns a page',[bw(hpitch=-14),bw(hpitch=-12,hR=(.62,-.14,-.42),gR='finger'),bw(hpitch=-14,eye='wide',brow=2,hR=(.56,-.20,-.30))],'50 12 30'),
 ('Oh no, not him!',[bw(hpitch=-12,eye='wide',mouth='oh',brow=2,lean=-8),bw(hpitch=-16,eye='sad',mouth='frown',brow=1,lean=10)],'30 40'),
 ('Looks up, miles away',[bw(hR=(.40,-.46,-.34),hL=(.40,-.46,-.34),hpitch=14,hyaw=a,eye='happy',mouth='smile',htilt=8) for a in (-18,14)],'44 44'),
 ('One more stack',[P_(REST,yaw=54,hR=(.56,-.46,-.20),hL=(.56,-.46,-.20),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),held=(stack,4),htilt=t,mouth=mo,eye=e,lean=ln) for t,mo,e,ln in ((10,'smile','open',-6),(-12,'oh','wide',-10))],'30 20'),
 ('Oops',[P_(REST,yaw=42,hR=(.72,-.10,.10),hL=(.66,-.22,.10),eR=(-.3,-1,.6),eL=(-.3,-1,.6),gR='open',gL='open',lean=18,eye='wide',mouth='shout',brow=2,fR=(.34,0,.16),fL=(-.30,.12,.16),held=(spill,))],'50')]+keep(FEEL(),held=(openbook,M('c2482c')),hR=READ['hR'],hL=READ['hL'])
