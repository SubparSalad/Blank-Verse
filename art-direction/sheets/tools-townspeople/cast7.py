"""Families: mother with a baby, father with a child on their shoulders, expectant mother, toddler, schoolboy, schoolgirl, bride and groom."""
from cast6 import *
CAST={}
def merge(F,C):
    """add a second figure's parts (and face) into this scene"""
    S,c=F.S,C.S; g0,st0=S.g,S.pn
    for q,m,lay,info in zip(c.p,c.m,c.lay,c.info):
        q=list(q); q[1]+=g0
        if int(q[0])==4: q[12]+=st0
        S.p.append(q); S.m.append(m); S.lay.append(lay); S.info.append(info)
    S.poly+=c.poly; S.pn+=c.pn; S.g+=c.g
    if not hasattr(F,'stamps'): F.stamps=[]
    F.stamps.append(stamp(C))
def feel(hold,*extra):
    """laugh, surprise, sad, keeping what the hands are doing"""
    return [(n,[P_(p,hold) for p in f],t) for n,f,t in (('Laugh',laugh(),'8 8'),('Surprise',shock(),'40'),('Sad',sad(),'60'))]
SWAD=M('dfd3b4'); SWADB=M('5f8fc0'); FRILL=M('f4efe0')
def babyface(pts,n):
    def go(img,al,Z,T):
        H,W=al.shape
        if T(n)[2]<.15: return
        for q,col in pts:
            v=T(q); x=int(math.floor(v[0]+70)); y=int(math.floor(H-16-v[1]))
            if 0<=x<W and 0<=y<H and al[y,x] and Z[y,x]<v[2]+2.4: img[y,x,:3]=col
    return go
def baby(F,arm=0,cry=0,awake=0):
    S=F.S; X=F.Rp@V(1,0,0); U=V(0,1,0); Z=F.Rp@V(0,0,1)
    c=F.w[arm]+F.Rp@V(1.4,1.8,-3.0*arm) if arm else (F.w[1]+F.w[-1])/2+F.Rp@V(2.0,1.8,0)
    R=F.Rp; S.ell(c-Z*1.0,R,(4.6,4.0,6.6),SWAD); S.ell(c-Z*3.4,R,(3.9,3.4,4.6),SWAD); S.ell(c-Z*.5+X*1.2,R,(4.4,4.2,1.1),SWADB)
    hd=c+Z*6.4+U*3.2+X*1.8; skin=F.skin
    n=nrm(X*.75+U*.4+Z*.55); S.ell(hd-n*2.5+U*.6,R,(4.3,4.5,4.3),FRILL); S.ell(hd,R,(4.3,4.3,4.2),skin)
    n=n; side=nrm(np.cross(n,U)); up=nrm(np.cross(side,n))
    dark=(34,18,22); pink=(214,110,96)
    pts=[(hd+n*4.4+side*1.7+up*.3,dark),(hd+n*4.4-side*1.7+up*.3,dark),(hd+n*4.3-up*1.8,(98,30,32) if cry else pink)]
    if not hasattr(F,'stamps'): F.stamps=[]
    F.stamps.append(babyface(pts,n))
# ================================================================ MOTHER
DRESS=M('7aa06a'); DRESSD=M('567a4c'); APRN=M('e8e0cc')
CRADLE=dict(hR=(.48,-.44,-.36),hL=(.46,-.52,-.34),eR=(-.3,-.8,.8),eL=(-.3,-.8,.8),held=(baby,))
CAST['young_mother']=person('Young mother','woman','tan',h_bun('part',3.8,(-9.0,4.6)),'4a2a1c',title='she only just went down. Don’t',trunk=T_(DRESS,(vneck(20,6,.9),CREAM)),seat=DRESS,colour=(88,124,74),bodyx=dict(be=(4.6,6.6,5.6)),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEAD),arms=dict(kind='rolled',m=DRESS,cuff=CREAM),face=dict(nose='small',eye=(90,70,50),lash=1,blush=1),
  extras=[skirt(C_(DRESS,(lambda u,w:w>.93,CREAM),(lambda u,w:(w>.84)&(w<.87),DRESSD)),L=.82,flare=6.6,fold=9,depth=.11),apron(APRN,L=.60,w=54,flare=5,fold=4),belt(DRESSD,4.2,1.1),headband(M('c0506a'))])
MO=CAST['young_mother']; MO['stand']=dict(CRADLE,htilt=6,hpitch=-7); MO['hold']=CRADLE; MO['holdw']=lambda i,s:dict(hR=(.48,-.44+(.01,-.01,.01,-.01)[i],-.36),hL=(.46,-.52+(.01,-.01,.01,-.01)[i],-.34)); MO['gait']=dict(step=.20,up=.09,bob=.8,lean=0,sway=1)
ck=lambda **k:P_(REST,CRADLE,dict(yaw=62),k)
MO['rows']=[('Rocks the baby',[ck(hpitch=-12,htilt=t*1.2,tilt=t,eye='happy' if t else 'open',mouth='smile') for t in (0,5,0,-5)],'18 18 18 18'),
 ('Lifts the baby high',[ck(hR=(.62,-.04,-.28),hL=(.60,-.12,-.26),eR=(-.3,-1,.6),eL=(-.3,-1,.6),mouth='grin',hpitch=4),ck(hR=(.56,.98,-.10),hL=(.56,.92,-.08),eR=(-.2,-1,.6),eL=(-.2,-1,.6),mouth='laugh',eye='happy',hpitch=14,lean=-5)],'20 40'),
 ('Shh, asleep',[ck(hR=(.52,-.02,-.38),eR=(-.3,-1,.5),gR='finger',hL=(.46,-.48,-.30),held=(baby,-1),eye='shut',mouth='oh',hpitch=4),ck(hR=(.52,-.02,-.38),eR=(-.3,-1,.5),gR='finger',hL=(.46,-.48,-.30),held=(baby,-1),eye='side',brow=1,hpitch=4)],'36 36'),
 ('Feeds the baby',[ck(hR=(.54,-.28,-.30),hL=(.46,-.48,-.32),held=[(baby,-1),(lambda F:(F.S.cone(F.w[1]-F.Rp@V(.4,0,.6),F.w[1]+F.Rp@V(1.2,2.8,-2.6),1.6,1.3,WHITE),F.S.ell(F.w[1]+F.Rp@V(1.4,3.6,-3.2),F.Rp,(.9,1.0,.9),M('c98a4a'))),)],hpitch=-14,eye='shut' if i else 'open',mouth='smile') for i in (0,1)],'30 12'),
 ('A big yawn',[ck(hpitch=12,eye='shut',mouth='shout',brow=2),ck(hpitch=-6,eye='shut',mouth='flat',htilt=10)],'24 30')]+feel(dict(held=(baby,),hR=CRADLE['hR'],hL=CRADLE['hL'],eR=CRADLE['eR'],eL=CRADLE['eL']))
# ================================================================ FATHER WITH A CHILD ON HIS SHOULDERS
KIDC=M('d6553a'); KIDCD=M('a63a28')
KID=person('Kid','small','olive',h_puffs(4.0,'fringe',M('f0c040')),'8a4a22',trunk=T_(KIDC,(lambda x,y,z:y>9.6,WHITE)),seat=KIDC,title='',colour=(1,1,1),
  legs=dict(kind='shorts',m=KIDC,shoe='shoe',boot=LEAD,sock=WHITE),arms=dict(kind='puff',m=WHITE,cuff=KIDC),face=dict(nose='button',eye=(60,40,30),blush=1,ez=3.0,gap=1),base=dict(brow=2,mouth='smile'),
  extras=[skirt(KIDC,L=.45,flare=2.8,fold=6,depth=.10)])
def rider(F):
    k=dict(F.p.get('kid',{})); sh=F.Rp.T@(F.C(0,F.b.tl,0)-V(F.p.dx,0,0)); hp=18.0
    foot=((sh[0]+5.4)/hp,(sh[1]-1.0-4.6)/hp,9.6/hp)
    kp=dict(yaw=F.p.yaw,dx=F.p.dx,shift=(sh[0]-5.0,sh[2]),bob=sh[1]+12.0-hp,fR=foot,fL=foot,pR=10,pL=10,kR=(1,.5,.8),kL=(1,.5,.8),hR=(.66,.02,.04),hL=(.66,.02,.04),eR=(-.2,-.6,1),eL=(-.2,-.6,1),gR='open',gL='open',lean=2,hpitch=0)
    kp.update(k); merge(F,Fig(KID,kp))
HOLDA=dict(hR=(.30,-.05,-.04),hL=(.30,-.05,-.04),eR=(-.4,-.8,.8),eL=(-.4,-.8,.8),gR='fist',gL='fist')
CAST['father']=person('Father','man','rosy',h_short('part',4.6,seed=5),'a8501e',title='no, I cannot see. Yes, I am fine',trunk=T_(M('5a7d96'),(vneck(21,6,1.0),CREAM)),seat=BRK,colour=(70,104,130),beard=beard(3.0,.94),
  legs=dict(kind='trousers',m=BRK,shoe='boot',boot=LEA,tuck=1,cuff=LEA),arms=dict(kind='rolled',m=M('5a7d96'),cuff=CREAM),face=dict(nose='broad',eye=(70,90,70),thick=1),base=dict(mouth='smile',brow=2),
  extras=[belt(LEA,2.6,1.3,buckle=BRASS),buttons(BRASS,3,0,.3,.8),rider])
FA=CAST['father']; FA['stand']=dict(HOLDA); FA['hold']=HOLDA; FA['gait']=dict(step=.27,up=.11,bob=1.5,lean=0,sway=2)
fa=lambda kid=None,**k:P_(REST,HOLDA,dict(yaw=62,kid=kid or {}),k)
KWAVE=dict(hR=(.10,.80,.40),gR='open',eR=(-.2,-.5,1),mouth='laugh',eye='happy')
FA['rows']=[('Giddy up!',[fa(KWAVE,bob=b,mouth='grin',fR=(.14,l,.17),eye='open') for b,l in ((0,.0),(-2.4,.0),(1.6,.10),(-2.4,.0))],'8 8 8 8'),
 ('Look, over there!',[fa(dict(hR=(.90,.16,.06),gR='point',eR=(-.3,-1,.4),mouth='oh',brow=2,eye='wide'),hyaw=20,eye='wide',mouth='oh'),fa(dict(hR=(.90,.20,.06),gR='point',eR=(-.3,-1,.4),mouth='laugh',eye='happy'),mouth='smile')],'30 30'),
 ('Peekaboo',[fa(dict(hR=(.54,-.05,-.18),hL=(.54,-.05,-.18),eR=(0,-.2,1),eL=(0,-.2,1),mouth='grin'),eye='shut',mouth='laugh',htilt=6),fa(dict(hR=(.30,.40,.46),hL=(.30,.40,.46),eR=(0,-.4,1),eL=(0,-.4,1),mouth='laugh',eye='happy'),eye='wide',mouth='oh',brow=2)],'30 16'),
 ('Sleepy passenger',[fa(dict(hpitch=-28,htilt=14,eye='shut',mouth='flat',lean=14,hR=(.40,.06,-.02),hL=(.40,.06,-.02)),eye='side',mouth='smile',hpitch=8),fa(dict(hpitch=-32,htilt=16,eye='shut',mouth='oh',lean=16,hR=(.40,.04,-.02),hL=(.40,.04,-.02)),eye='side',mouth='flat',hpitch=8)],'50 50')]+feel(HOLDA)
def tinyshirt(F,s=0):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.4,.4,0); S=F.S; m=M('9fc0d8'); S.box(c,F.Rp,(.8,4.4-s,3.2),.6,m); [S.box(c+F.Rp@V(0,2.8-s,4.4*k*(1-.35*s)),F.Rp@rx(35*k),(.8,1.7,2.0),.5,m) for k in (1,-1)]; S.ell(c+F.Rp@V(.5,4.4-s,0),F.Rp,(1.0,1.2,1.5),WHITE)
# ================================================================ EXPECTANT MOTHER
PLUM=M('8a5a86'); PLUMD_=M('63405f')
BELLY=dict(hR=(.54,-.60,-.30),hL=(.50,-.52,-.30),eR=(-.6,-.5,.8),eL=(-.6,-.5,.8),gR='open',gL='open')
CAST['expectant_mother']=person('Expectant mother','woman','brown',h_braid('part',8,M('e8b84a'),shoulder=1),'24161a',title='kicks like a mule, this one',trunk=T_(PLUM,(vneck(20,6,.9),CREAM),(lambda x,y,z:(x>0)&(np.abs(y-12.6)<.6),GOLD)),seat=PLUM,colour=(120,76,116),bodyx=dict(be=(9.4,8.6,8.2),pz=7.8,hip=35),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=LEAD),arms=dict(kind='puff',m=CREAM,cuff=PLUM),face=dict(nose='button',eye=(74,50,40),lash=1,blush=1,earring=GOLD),base=dict(mouth='smile'),
  extras=[skirt(C_(PLUM,(lambda u,w:w>.94,CREAM),(lambda u,w:(w>.86)&(w<.88),GOLD)),L=.80,flare=7.0,fold=9,depth=.11),headband(M('e8b84a'))])
EM2=CAST['expectant_mother']; EM2['stand']=dict(hR=BELLY['hR'],eR=BELLY['eR'],hL=(.04,-.84,.24),gR='open'); EM2['gait']=dict(step=.18,up=.07,bob=.7,lean=-3,sway=3,arm=.16); EM2['hold']=dict(hR=BELLY['hR'],eR=BELLY['eR'],gR='open')
BACK=dict(hR=(-.34,-.54,.14),eR=(-.6,0,1),hL=BELLY['hL'],eL=BELLY['eL'],gR='open',gL='open')
EM2['rows']=[('Aching back',[P_(REST,BACK,yaw=58,lean=-10,hpitch=16,eye='shut',mouth='oh',brow=2),P_(REST,BACK,yaw=58,lean=-13,hpitch=20,eye='shut',mouth='flat',hR=(-.34,-.46,.14))],'30 30'),
 ('A kick!',[P_(REST,BELLY,yaw=60,hpitch=-16,eye='wide',mouth='oh',brow=2),P_(REST,BELLY,yaw=60,hpitch=-14,eye='happy',mouth='laugh',lean=-4)],'24 36'),
 ('Knits a tiny sock',[sit(hpitch=-8,eye='open',mouth='smile',**kh(.03),held=[(chair,),(knit,.8)]),sit(hpitch=-8,**kh(-.03),held=[(chair,),(knit,-.8)]),sit(hpitch=4,eye='side',mouth='talk',**kh(.03),held=[(chair,),(knit,.8)])],'14 14 24'),
 ('Sits down, slowly',[P_(REST,yaw=56,lean=16,bob=-4,hR=(.30,-.66,.30),hL=(.20,-.70,.30),mouth='flat',brow=2,held=(chair,)),sit(-7,hR=(.40,-.56,-.10),hL=(.40,-.56,-.10),hpitch=6,eye='shut',mouth='oh',held=(chair,)),sit(-9,hR=(.48,-.54,-.28),hL=(.48,-.54,-.28),eye='happy',mouth='smile',held=(chair,))],'20 24 40'),
 ('Folds tiny clothes',[P_(REST,yaw=60,hpitch=-14,hR=(.52,-.34,-.14+i*.04),hL=(.52,-.34,-.14-i*.04),eR=(-.3,-.8,.8),eL=(-.3,-.8,.8),held=(tinyshirt,i)) for i in (0,1,0)],'16 16 24')]+FEEL()
# ================================================================ TODDLER
ROMP=M('e8a83a'); ROMPD=M('b87820')
TOD=dict(hip=13.0,tl=10.8,sw=4.5,ua=5.8,fa=5.6,ch=(4.1,4.5,4.3),be=(4.5,4.4,4.6),pz=4.6,limb=.74,hs=1.08,neck=4.4,hand=.76,boot=.76)
CAST['toddler']=person('Toddler','small','pale',h_curly(2.6,7,.82),'d89a48',title='NO. (means yes)',trunk=T_(ROMP,(lambda x,y,z:(x>0)&(y>6.6),CREAM)),seat=ROMP,colour=(176,118,30),bodyx=TOD,
  legs=dict(kind='shorts',m=ROMP,shoe='shoe',boot=M('9a5a3a'),sock=WHITE),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),face=dict(nose='button',eye=(66,96,150),blush=1,ez=3.0,ear=1.1,gap=1),base=dict(brow=2,mouth='smile'),
  extras=[lambda F:[F.S.ell(F.C(F.b.ch[0]*1.14,F.b.tl*.62,3.0*k),F.Rc,(.9,1.1,1.1),BRASS) for k in (1,-1)]])
TO=CAST['toddler']; OUT=dict(hR=(.14,-.40,.70),hL=(.14,-.40,.70),eR=(-.6,-.3,1),eL=(-.6,-.3,1),gR='open',gL='open')
TO['stand']=dict(OUT,hR=(.10,-.64,.46),hL=(.10,-.64,.46)); TO['gait']=dict(step=.20,up=.16,bob=1.8,sway=7,arm=.10,lean=5); TO['hold']=OUT
def blocks(F,n=3):
    cols=[RED,SKYB,GREENV,M('d8b13e')]
    for i in range(n): F.S.box(G_(F,12.0,2.3+4.5*i,(0 if i<2 else .6)),F.Rp@ry(12*i),(2.2,2.2,2.2),.4,cols[i%4])
    F.S.box(G_(F,15.0,2.3,7.0),F.Rp@ry(30),(2.2,2.2,2.2),.4,cols[3])
SIT_T=dict(yaw=54,bob=-8.0,fR=(.80,.02,.28),fL=(.80,.02,.28),kR=(.2,1,.4),kL=(.2,1,.4),lean=2)
TO['rows']=[('Toddles',[P_(REST,OUT,yaw=58,tilt=t,bob=b,lean=6,mouth='grin',fR=fr,fL=fl,pR=10,pL=10) for t,b,fr,fl in ((6,0,(.16,.10,.17),(-.12,0,.17)),(0,-1,(.08,0,.17),(.0,0,.17)),(-6,0,(-.12,0,.17),(.16,.10,.17)),(0,-1,(.0,0,.17),(.08,0,.17)))],'8 8 8 8'),
 ('Plonk!',[P_(REST,SIT_T,hR=(.10,-.60,.50),hL=(.10,-.60,.50),eye='wide',mouth='oh',brow=2,gR='open',gL='open'),P_(REST,SIT_T,hR=(.20,-.80,.34),hL=(.20,-.80,.34),eye='happy',mouth='laugh',gR='open',gL='open')],'16 40'),
 ('Stacks blocks',[P_(REST,SIT_T,hR=(.80,-.60,-.10),hL=(.50,-.70,.30),eR=(-.4,-.5,1),eL=(-.4,-.5,1),hpitch=-12,held=(blocks,1)),P_(REST,SIT_T,hR=(.86,-.28,-.12),hL=(.50,-.70,.30),eR=(-.4,-.5,1),eL=(-.4,-.5,1),hpitch=-6,held=(blocks,2)),P_(REST,SIT_T,hR=(.86,-.02,-.10),hL=(.50,-.70,.30),eR=(-.4,-.5,1),eL=(-.4,-.5,1),hpitch=4,mouth='oh',held=(blocks,3)),P_(REST,SIT_T,hR=(.30,.40,.60),hL=(.30,.40,.60),eye='happy',mouth='laugh',gR='open',gL='open',held=(blocks,3))],'20 20 20 30'),
 ('Waaah',[P_(REST,SIT_T,hR=(.54,.04,-.30),hL=(.54,.04,-.30),eR=(0,-.6,1),eL=(0,-.6,1),eye='shut',mouth='shout',brow=2,hpitch=8,blush=1),P_(REST,SIT_T,hR=(.54,.10,-.30),hL=(.54,.10,-.30),eR=(0,-.6,1),eL=(0,-.6,1),eye='shut',mouth='shout',brow=2,hpitch=14,blush=1,bob=-9.0)],'10 10'),
 ('Up!',[P_(REST,yaw=62,hR=(.26,.70,.20),hL=(.26,.70,.20),eR=(0,0,1),eL=(0,0,1),gR='open',gL='open',mouth='oh',hpitch=18,eye='wide',bob=b,fR=(.0,0 if b<1 else .08,.17),fL=(.0,0 if b<1 else .08,.17)) for b in (0,2)],'14 14'),
 ('Hiding',[P_(REST,yaw=62,hR=(.96,.70,-.24),hL=(.96,.70,-.24),eR=(0,-.6,1),eL=(0,-.6,1),gR='open',gL='open',mouth='smile',eye='shut'),P_(REST,yaw=62,hR=(.30,.14,.55),hL=(.30,.14,.55),gR='open',gL='open',mouth='laugh',eye='wide',hpitch=4)],'30 20')]+FEEL()
# ================================================================ SCHOOLBOY
BLAZ=M('2f6b4c'); BLAZD=M('1f4a34'); GREYS=M('7d828c')
CAST['schoolboy']=person('Schoolboy','child','rosy',h_short('part',5.0,seed=11),'d9aa55',title='the dog ate my other homework',trunk=T_(BLAZ,(lambda x,y,z:(x>0)&(np.abs(z)<1.7),CREAM),(lambda x,y,z:(x>0)&(np.abs(z)<.6)&(y>5),RED)),seat=GREYS,colour=(46,104,74),bodyx=dict(hip=23.6,tl=15.0),
  legs=dict(kind='shorts',m=GREYS,shoe='shoe',boot=LEAD,sock=WHITE),arms=dict(kind='long',cuff=CREAM),face=dict(nose='small',eye=(70,104,140),blush=1,ear=1.1),base=dict(brow=2),
  extras=[collar(WHITE),buttons(BRASS,2,2.4,.2,.6),belt(LEA,1.8,.9),satchel])
SB=CAST['schoolboy']; SB['stand']=dict(BEHIND,htilt=-4); SB['gait']=dict(step=.30,up=.17,bob=1.3,arm=.44)
def stone(F,d=0,h=0): F.S.ell(G_(F,10.0+d,1.6+h,3.0),F.Rp,(1.8,1.4,1.8),M('9a958c'))
SB['rows']=[('Late for school',RUN(14),'6 6 6 6'),
 ('Sums on his slate',[P_(REST,yaw=62,hL=(.54,-.28,-.30),eL=(-.4,-.8,1),hR=(.66,-.34,-.36+d),eR=(-.3,-.7,1),hpitch=-14,brow=br,eye=ey,mouth=mo,held=(slate,-1,w)) for d,br,ey,mo,w in ((.0,1,'open','flat',0),(.04,1,'open','flat',1),(.0,3,'side','frown',1))],'20 20 30'),
 ('Hand up!',[P_(REST,yaw=62,hR=(.16,.94,.12),eR=(-.2,-.2,1),gR='open',hL=BEHIND['hL'],mouth='oh',eye='wide',brow=2,hpitch=8),P_(REST,yaw=62,hR=(.04,.90,.30),eR=(-.2,-.2,1),gR='open',hL=BEHIND['hL'],mouth='grin',brow=2,hpitch=8,bob=1.6,fR=(.0,.06,.17),fL=(.0,.06,.17))],'16 16'),
 ('Kicks a stone',[P_(REST,yaw=36,hpitch=-14,fR=(-.34,.14,.17),hR=BEHIND['hR'],hL=(.34,-.50,.40),lean=4,held=(stone,0,0)),P_(REST,yaw=36,hpitch=-8,fR=(.60,.20,.14),fL=(-.04,0,.17),hR=(-.20,-.50,.34),hL=(.50,-.30,.30),mouth='grin',held=(stone,5,3)),P_(REST,yaw=36,hpitch=4,fR=(.30,.06,.16),hR=(-.1,-.7,.3),eye='open',mouth='smile',held=(stone,16,7))],'20 6 30')]+FEEL()
# ================================================================ SCHOOLGIRL
PIN=M('3f5e9c'); PIND=M('2c4470')
def rope(F,a=0):
    a=math.radians(a); pts=[]
    for t in np.linspace(0,1,13):
        base=F.w[1]*(1-t)+F.w[-1]*t; bu=math.sin(math.pi*t)**.5
        off=F.Rp@V(math.sin(a)*26*bu,0,0)+V(0,math.cos(a)*26*bu,0); p=base+off; p=np.array([p[0],max(.8,p[1]),p[2]]); pts.append(p+F.Rp@V(0,0,(t-.5)*-10*bu))
    F.S.chain(pts,[.55]*len(pts),M('c8a060'))
    for k in (1,-1): F.S.cone(F.w[k]-F.Rp@V(0,0,0),F.w[k]+F.Rp@V(0,-2.6,0),.9,.9,RED)
CAST['schoolgirl']=person('Schoolgirl','child','brown',h_braids('fringe',5,RED,out=.9),'231618',title='I did it already. Twice',trunk=T_(PIN,(lambda x,y,z:(x>0)&(np.abs(z)>2.4)&(y>6),CREAM),(lambda x,y,z:(x<0)&(y>8),CREAM)),seat=PIN,colour=(56,86,150),
  legs=dict(kind='stocking',m=WHITE,shoe='shoe',boot=LEAD),arms=dict(kind='puff',m=CREAM,cuff=PIN),face=dict(nose='button',eye=(64,44,30),lash=1,blush=1,ez=3.0,gap=1),base=dict(brow=2,mouth='smile'),
  extras=[skirt(C_(PIN,(lambda u,w:w>.93,PIND)),L=.60,flare=5.4,fold=8,depth=.13),collar(WHITE),belt(PIND,2.4,.8),satchel])
SG=CAST['schoolgirl']; SG['stand']=dict(STRAPS,htilt=4); SG['gait']=dict(step=.29,up=.16,bob=1.5,arm=.44)
hop=dict(hR=(.10,-.66,.56),hL=(.10,-.66,.56),eR=(-.4,-.4,1),eL=(-.4,-.4,1))
SG['rows']=[('Skips rope',[P_(REST,hop,yaw=70,mouth=mo,eye=ey,bob=bo,fR=(.0,l,.12),fL=(.0,l,.12),held=(rope,a)) for a,bo,l,mo,ey in ((0,0,0,'smile','open'),(90,0,0,'grin','open'),(180,5,.22,'laugh','happy'),(270,0,0,'grin','open'))],'6 6 6 6'),
 ('Reads her book',[P_(REST,yaw=60,hR=(.56,-.28,-.34),hL=(.56,-.28,-.34),eR=(-.3,-.8,.9),eL=(-.3,-.8,.9),hpitch=-13,eye=ey,mouth=mo,brow=br,held=(openbook,)) for ey,mo,br in (('open','flat',1),('wide','oh',2),('happy','smile',2))],'36 24 24'),
 ('Hand up!',[P_(REST,yaw=62,hR=(.16,.94,.12),eR=(-.2,-.2,1),gR='open',hL=STRAPS['hL'],eL=STRAPS['eL'],mouth='oh',eye='wide',brow=2,hpitch=8),P_(REST,yaw=62,hR=(.04,.90,.30),eR=(-.2,-.2,1),gR='open',hL=STRAPS['hL'],eL=STRAPS['eL'],mouth='grin',brow=2,hpitch=8,bob=1.6)],'16 16'),
 ('Not telling',[P_(REST,BEHIND,yaw=66,htilt=10,eye='side',mouth='smirk',brow=2,hyaw=20),P_(REST,BEHIND,yaw=66,htilt=-8,eye='shut',mouth='smile',brow=2,hyaw=-16,hpitch=8)],'40 40')]+FEEL()
# ================================================================ BRIDE
SNOWW=M('eeeadf'); SNOWD=M('c9c3b8'); VEILM=M('dfe6ee')
def bouquet(F,at=0,h=1):
    S=F.S; c=((F.w[1]+F.w[-1])/2 if at==0 else F.w[h])+F.Rp@V(2.4,2.6,0)
    S.cone(c-V(0,5.5,0),c-V(0,.5,0),1.1,1.5,GREENV)
    for i,(x,y,z,m) in enumerate(((1.4,1.6,0,RED),(0,1.0,3.0,M('f0b0c0')),(0,1.0,-3.0,M('f0b0c0')),(.2,3.8,1.6,WHITE),(.2,3.8,-1.6,RED),(-1.6,2.8,0,M('e8d048')),(1.2,0.0,1.8,WHITE),(1.2,0.0,-1.8,RED))): S.ell(c+F.Rp@V(x,y,z),F.Rp,(2.1,2.0,2.1),m)
    for k in (1,-1): S.ell(c+F.Rp@V(-.4,0,4.6*k),F.Rp,(1.6,.9,2.2),GREENV)
def veil(F):
    S=F.S; G=np.zeros((6,7,3))
    for i in range(6):
        t=i/5
        for j in range(7):
            u=j/6-.5
            top=F.P(-3.6-abs(u)*1.0,7.4-abs(u)*3.0,u*12)
            low=F.C(-F.b.ch[0]-3.6-2.2*(1-abs(u)*2),F.b.tl*.30,u*22)
            G[i,j]=top*(1-t)+low*t+F.Rp@V(-3.0*math.sin(t*math.pi)-.5,0,0)
    S.cloth(G,.55,VEILM,.4)
    for i in range(7): a=(i/6-.5)*2.4; S.ell(F.P(4.6*math.cos(a)*.6+.4,8.4-abs(a)*.8,math.sin(a)*6.4),F.Rh,(1.2,1.2,1.2),(RED,WHITE,M('e8d048'))[i%3])
HOLDB=dict(hR=(.44,-.46,-.40),hL=(.44,-.46,-.40),eR=(-.3,-.7,.8),eL=(-.3,-.7,.8))
CAST['bride']=person('Bride','woman','fair',h_bun('part',4.0,(-9.0,4.8)),'8c5a2c',title='today, I am unbothered',trunk=T_(SNOWW,(vneck(20,7,1.0),M('d8946a'))),seat=SNOWW,colour=(150,110,140),
  legs=dict(kind='stocking',m=SNOWW,shoe='shoe',boot=SNOWD),arms=dict(kind='puff',m=SNOWW,cuff=SNOWD),face=dict(nose='small',eye=(78,100,140),lash=1,blush=1,earring=WHITE),base=dict(mouth='smile'),
  extras=[skirt(C_(SNOWW,(lambda u,w:w>.93,SNOWD),(lambda u,w:((w>.62)&(w<.66))|((w>.80)&(w<.82)),SNOWD)),L=.93,flare=10.0,fold=11,depth=.12),belt(M('8aa8c8'),4.6,1.3),veil])
BR=CAST['bride']; BR['stand']=dict(HOLDB,held=(bouquet,),hpitch=-3); BR['hold']=dict(HOLDB,held=(bouquet,)); BR['holdw']=lambda i,s:dict(hR=HOLDB['hR'],hL=HOLDB['hL']); BR['gait']=dict(step=.16,up=.07,bob=.5,lean=0)
br=dict(HOLDB,held=(bouquet,))
BR['rows']=[('Tosses the bouquet',[P_(REST,br,yaw=64,hR=(.50,-.28,-.24),hL=(.50,-.28,-.24),mouth='grin',eye='happy',held=(bouquet,)),P_(REST,yaw=64,lean=-12,hpitch=16,hR=(.20,.78,.24),hL=(.20,.78,.24),eR=(-.2,-.4,1),eL=(-.2,-.4,1),gR='open',gL='open',mouth='laugh',eye='happy',held=(lambda F:(F.S.ell(F.W(-12,F.b.tl+38,0),F.Rp,(2.4,2.4,2.4),RED),F.S.ell(F.W(-14,F.b.tl+36,3),F.Rp,(2,2,2),WHITE),F.S.ell(F.W(-12,F.b.tl+35,-3),F.Rp,(2,2,2),M('f0b0c0')),F.S.cone(F.W(-12,F.b.tl+34,0),F.W(-11,F.b.tl+29,0),1.1,1.4,GREENV)),)),P_(REST,yaw=64,hyaw=-30,hpitch=6,hR=(.06,.40,.40),hL=(.06,.40,.40),eye='wide',mouth='oh',brow=2)],'20 20 40'),
 ('Curtsey',[P_(REST,br,yaw=62,bob=-6,lean=10,hpitch=-10,eye='shut',mouth='smile',fR=(.10,0,.16),fL=(-.18,0,.16))],'50'),
 ('Twirls',[P_(REST,yaw=y,tilt=2,mouth='laugh',eye='happy',hR=(.10,-.20,.72),hL=(.10,-.20,.72),eR=(-.4,-.5,1),eL=(-.4,-.5,1),gR='open',gL='open',flare=1.34) for y in (58,12,-60,-118)],'8 8 8 8'),
 ('Blows a kiss',[P_(REST,br,yaw=62,hR=(.58,.02,-.30),eR=(-.2,-1,.6),gR='open',hL=HOLDB['hL'],held=(bouquet,1,-1),mouth='oh',eye='shut'),P_(REST,br,yaw=62,hR=(.82,.08,.12),eR=(-.3,-1,.5),gR='open',held=(bouquet,1,-1),mouth='smile',eye='happy')],'24 30'),
 ('Happy tears',[P_(REST,br,yaw=62,hR=(.54,.02,-.34),eR=(-.2,-1,.6),gR='open',held=(bouquet,1,-1),eye='shut',mouth='smile',brow=2,hpitch=-6,blush=1),P_(REST,br,yaw=62,hR=(.54,.06,-.34),eR=(-.2,-1,.6),gR='open',held=(bouquet,1,-1),eye='happy',mouth='laugh',brow=2,blush=1)],'30 30')]+[(n,[P_(p,held=(bouquet,1,-1),hL=(.44,-.46,-.30),eL=(-.3,-.7,.8)) for p in f],t) for n,f,t in FEEL()]
# ================================================================ GROOM
NAVYG=M('2b3560'); NAVYGD=M('1c2340'); IVOR=M('e8ddc0')
def tophat_h(F,h=-1):
    c=F.w[h]+F.Rp@V(1.6,-1.4,2.2*h); R=F.Rp@rz(14); S=F.S; S.ell(c,R,(7.6,1.0,7.0),NAVYGD); g=S.grp(); [S.ell(c+R@V(0,1.6+2.0*i,0),R,(4.6,1.6,4.6),NAVYG,1.2,g) for i in range(4)]
def ring_box(F,h=1,opened=1):
    c=F.w[h]+F.Rp@V(2.4,1.8,0); S=F.S; S.box(c,F.Rp,(1.8,1.6,2.6),.4,M('7a2838')); (S.box(c+F.Rp@V(-1.6,3.2,0),F.Rp@rz(-20),(.6,1.8,2.6),.4,M('7a2838')),S.ell(c+F.Rp@V(.4,2.6,0),F.Rp,(1.1,1.1,1.1),GOLD)) if opened else None
CAST['groom']=person('Groom','lean','deep',h_curly(2.2,4,.58),'1c1418',title='I rehearsed this in front of a goat',trunk=T_(IVOR,(lambda x,y,z:(x>0)&(np.abs(z)>3.4),NAVYG),(lambda x,y,z:x<=0,NAVYG)),seat=NAVYG,colour=(52,64,112),bodyx=dict(hunch=0,limb=.94,sw=8.0),
  legs=dict(kind='trousers',m=NAVYGD,shoe='shoe',boot=LEAD),arms=dict(kind='long',m=NAVYG,cuff=WHITE),face=dict(nose='button',eye=(64,44,30)),base=dict(mouth='smile',brow=2),
  extras=[coat(C_(NAVYG,(lambda u,w:(u<.035)|(u>.965),NAVYGD)),L=.56,open_=44,flare=4.4,fold=5),cravat(WHITE),buttons(GOLD,3,0,.35,.8),lambda F:(F.S.ell(F.C(F.b.ch[0]*1.14,F.b.tl*.78,-5.0),F.Rc,(1.5,1.8,1.6),RED),F.S.ell(F.C(F.b.ch[0]*1.12,F.b.tl*.66,-5.0),F.Rc,(.9,1.5,.9),GREENV))])
GR=CAST['groom']; GR['stand']=dict(BEHIND,hpitch=3); GR['gait']=dict(step=.25,up=.11,bob=.9,lean=0,arm=.28)
GR['rows']=[('Fixes his collar',[P_(REST,yaw=62,hR=(.34,-.04,-.34),hL=(.34,-.04,-.34),eR=(-.3,-1,.8),eL=(-.3,-1,.8),htilt=h,eye='shut' if h else 'open',mouth='flat',brow=2) for h in (0,9)],'30 30'),
 ('Bows',[P_(REST,yaw=62,lean=36,hpitch=-10,eye='shut',mouth='smile',hR=(.40,-.46,-.36),eR=(-.3,-.6,1),hL=(-.30,-.62,.20),eL=(-.6,0,1))],'50'),
 ('The ring',[P_(REST,yaw=52,bob=-14,lean=4,fR=(.50,0,.18),fL=(-.34,0,.18),kR=(1,.6,.3),kL=(.3,-1,.3),hR=(.76,-.20,-.08),eR=(-.3,-.8,.8),held=(ring_box,1,0),mouth='oh',brow=2,hpitch=10),P_(REST,yaw=52,bob=-14,lean=4,fR=(.50,0,.18),fL=(-.34,0,.18),kR=(1,.6,.3),kL=(.3,-1,.3),hR=(.80,-.06,-.08),eR=(-.3,-.8,.8),held=(ring_box,1,1),mouth='smile',brow=2,hpitch=14)],'24 60'),
 ('Wipes his brow',[P_(REST,yaw=62,hR=(.48,.30,-.34),eR=(-.3,-.8,1),gR='open',hL=BEHIND['hL'],eye='shut',mouth='oh',brow=2,blush=1),P_(REST,yaw=62,hR=(.36,.36,.06),eR=(-.3,-.8,1),gR='open',hL=BEHIND['hL'],eye='side',mouth='flat',brow=2,blush=1)],'24 24'),
 ('Holds his hat',[P_(REST,yaw=62,hL=(.30,-.66,.14),eL=(-.5,-.3,1),hR=(.44,-.42,-.30),eR=(-.3,-.8,.8),eye='happy',mouth='smile',held=(tophat_h,-1))],'50')]+FEEL()
