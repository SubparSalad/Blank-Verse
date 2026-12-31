"""By trade, for any story: baker, guard, fisher, innkeeper, milkmaid, pie seller, smith, washerwoman."""
from cast1 import *; from cast1 import CAST as _C1
CAST={}
FLOUR=Mat('b9a88e d9ccb0 f0e7d2 fffaea fffef8',bias=.1); MILK=Mat('c9bfb0 e6dfd0 f6f1e4 fffdf6 ffffff',bias=.25); DOUGH=Mat('8d6f4a c0a070 e2c898 f4e4bc fff6dc',bias=.08); HOT=Mat('b23a10 e8641a ff9d2c ffd060 fff3b8',bias=.4); SPARK=Mat('ff8a20 ffb840 ffe080 fff6c8 ffffff',bias=.6)
WATER=M('5f93a5',gloss=.3); SUDS=Mat('b7c6c8 d5e2e0 eef5f0 ffffff ffffff',bias=.2)
MAIL=Mat('24232b 45444e 6f6e78 9c9aa0 c8c5c4',gloss=.1); MAIL.pat=lambda l,loc,n,info:l+.10*np.sign(np.sin(loc[:,1]*3.0)*np.sin((loc[:,0]+loc[:,2])*2.6))
def G_(F,x,y,z): return F.Rp@V(x,0,z)+V(F.p.dx,y,0)      # a place on the ground plan in front of the figure
def table(F,x=18,H=29,X=8,Z=13,m=WOODL):
    S=F.S; S.box(G_(F,x,H,0),F.Rp,(X,1.3,Z),.5,m)
    for a in(1,-1):
        for b in(1,-1): S.cone(G_(F,x+(X-1.6)*a,H-1,(Z-1.8)*b),G_(F,x+(X-1.2)*a,1,(Z-1.4)*b),1.4,1.2,WOOD)
    S.cone(G_(F,x-X+1.6,8,Z-1.6),G_(F,x-X+1.6,8,-Z+1.6),.9,.9,WOOD)
def stamp_(F,h,off): return F.w[h]+F.Rp@V(*off)
def split(x): return [x]
def carry(ch,up,yaw=20,**k): return [P_(p,up,k) for p in walk(yaw,ch)]
FEEL=lambda: [('Laugh',laugh(),'8 8'),('Surprise',shock(),'40'),('Sad',sad(),'60')]
# ================================================================ BAKER
OCH=M('b98528'); COCO=M('5b3f33'); OCHD=M('8f6320')
def towel(F):
    q=F.W(F.b.be[0]*.55,3.4,F.b.pz*1.02); d=F.Rp@V(.2,0,1); F.S.box(q-V(0,5.0,0)+d*.8,F.Rp@ry(-60),(3.0,5.8,.8),.5,WHITE); F.S.box(q-V(0,8.6,0)+d*.95,F.Rp@ry(-60),(3.05,.7,.95),.2,RED)
CAST['baker']=person('Baker','matron','rosy',h_bun('mess',4.7,(-7.6,7.4)),'6f5850',title='flour to the elbows, and pleased about it',trunk=T_(COCO,(front(5.6,-9,16),OCH),(lambda x,y,z:(np.abs(np.abs(z)-4.8)<.9)&(y>14),OCH),(vneck(20.5,5,.8),CREAM)),seat=COCO,colour=(150,98,22),
  legs=dict(kind='stocking',m=CREAM,shoe='boot',boot=LEA),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),hat=headband(M('c99a35'),w=1.5),face=dict(nose='bulb',fat=.9,eye=(74,50,40),blush=1),
  extras=[skirt(COCO,L=.80,flare=7,fold=8),apron(C_(OCH,(lambda u,w:patch(u,w,.66,.30,.14,.09),FLOUR),(lambda u,w:patch(u,w,.40,.62,.20,.13,3),FLOUR),(lambda u,w:patch(u,w,.80,.80,.10,.06,1),FLOUR),(lambda u,w:w>.94,OCHD)),L=.68,w=60,flare=7,tie=CREAM),towel])
B=CAST['baker']; B['gait']=dict(step=.23,up=.10,sway=5,arm=.24); B['stand']=dict(HIPS)
B['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def pie_mid(F): c=(F.w[1]+F.w[-1])/2; q=F.w[1].copy(); F.w[1]=c+F.Rp@V(1.5,0,0); pie(F,1,2.6); F.w[1]=q
def dough(F,sx=5,sy=2.2,puff=0,x=17,H=29):
    table(F,x+1,H); S=F.S; S.ell(G_(F,x,H+1.4+sy*.8,0),F.Rp,(sx,sy,sx*1.25),DOUGH); r=np.random.default_rng(3)
    for i in range(5): S.ell(G_(F,x+r.uniform(-5,6),H+1.6,r.uniform(-10,10)),F.Rp,(1.6,.5,1.6),FLOUR)
    S.cone(G_(F,x+6,H+2.6,-10),G_(F,x+6,H+2.6,-3),1.3,1.3,WOODL)
    if puff:
        for i in range(6): a=i*1.05; S.ell(G_(F,x+math.cos(a)*8,H+4+2.4*(i%2),math.sin(a)*9),F.Rp,(1.7,1.4,1.7),FLOUR)
kn=lambda h,e=(-.5,-.4,1),**k:P_(dict(yaw=42,hR=h,hL=h,eR=e,eL=e,gR='fist',gL='fist'),k)
piehi=dict(hR=(.44,.20,.46),eR=(-.1,-1,.6),gR='palm',held=(pie,1,3.2),hL=HIPS['hL'],eL=HIPS['eL'])
B['rows']=[('Kneads',[kn((.66,-.70,-.18),lean=18,hpitch=-14,held=(dough,6.4,1.7)),kn((.52,-.62,-.20),lean=8,hpitch=-12,held=(dough,5.0,2.9)),kn((.66,-.72,-.18),lean=20,hpitch=-14,bob=-1,held=(dough,6.8,1.5)),kn((.50,-.40,-.12),lean=2,hpitch=-6,mouth='smile',held=(dough,5.0,2.8,1))],'12 12 12 14'),
 ('Pie, fresh out',[P_(piehi,yaw=66,lean=-5,hpitch=10,eye='happy',mouth='laugh'),P_(piehi,yaw=66,lean=-2,bob=-.8,hpitch=6,eye='happy',mouth='smile')],'20 20'),('Carries the pie',carry(B,dict(hR=(.62,-.36,-.10),hL=(.62,-.36,-.10),eR=(-.4,-.8,.8),eL=(-.4,-.8,.8),gR='palm',gL='palm',held=(pie_mid,)),20),'8 8 8 8')]+FEEL()+[('Wipes her brow',[P_(REST,yaw=62,lean=-3,eye='shut',brow=2,mouth='flat',hR=(.24,.34,-.06),eR=(.1,.1,1),hL=HIPS['hL'],eL=HIPS['eL'])],'50')]
# ================================================================ GUARD
HELM=Mat('2b2a33 4b4d58 73767f 9b9da0 cfcdc6 f4efe4',gloss=.08); WINE=M('6f3348'); WINED=M('4c2234')
badge=lambda x,y,z:(x>0)&(np.abs(z)<3.4)&(y>8.5-(3.4-np.abs(z))*.0)&(y<16.5)
def pauld(F): [F.S.ell(F.C(0,F.b.tl+.2,F.b.sw*1.02*k),F.Rc,V(4.9,4.4,4.6)*F.b.limb,WINE,1) for k in(1,-1)]
def coif(F):
    o=F.nb+F.Rc@V(.4,.4,0); F.S.add(5,[*o,*F.Rc[:,0],*F.Rc[:,2],5.0*F.b.hs,2.3,1.0],o,9,MAIL); F.S.ell(F.C(-.2,F.b.tl*.98,0),F.Rc,(F.b.ch[0]*.98,3.2,F.b.sw*.92),MAIL,1.5)
def coifhead(F): F.S.ell(F.P(-1.8,-.6,0),F.Rh,V(7.4,8.4,7.4)*F.b.hs,MAIL,1.0,None,'cap')
CAST['guard']=person('Guard','stout','fair',coifhead,'5a4030',title='on since midnight',trunk=T_(WINE,(lambda x,y,z:(x>0)&(np.abs(z)<4.3)&(y>7.6)&(y<17.4),WINED),(badge,CREAM),(lambda x,y,z:badge(x,y,z)&(((z>0)&(y>12.5))|((z<=0)&(y<=12.5))),RED)),seat=WINED,colour=(112,44,66),bodyx=dict(be=(8.4,8.2,9.2),pz=8.4),
  legs=dict(m=M('3b3640'),shoe='boot',boot=LEA,cap=HELM,guard=HELM),arms=dict(kind='long',m=MAIL,glove=LEA),hat=kettle(HELM),face=dict(nose='small',fat=.8,eye=(78,56,44)),
  extras=[pauld,coif,skirt(C_(WINE,(lambda u,w:w>.90+.05*np.sin(u*60),CREAM)),L=.50,flare=3.2,fold=5,rag=.05),belt(LEA,5.0,1.4,buckle=BRASS),pouch(LEA,1,1.0)])
GU=CAST['guard']; HB=(halberd,1); GU['hold']=dict(hR=(.74,-.30,.22),eR=(-.4,-.8,.7),held=HB); GU['stand']=dict(hR=(.74,-.30,.22),eR=(-.4,-.8,.7),held=HB); GU['gait']=dict(step=.23,sway=2,bob=1.2,arm=.26)
GU['holdw']=lambda i,s:dict(hR=(.74+(.05,.0,-.04,.0)[i],-.30+(.0,.03,0,.02)[i],.22))
gh=dict(GU['hold'],hR=(.46,-.30,.46)); GU['talk']=[P_(gh,yaw=62,mouth='talk',hL=(.62,-.34,.30),eL=(-.5,-1,.35),gL='palm'),P_(gh,yaw=62,htilt=5,hL=(.60,-.20,.42),eL=(-.5,-1,.35),gL='palm'),P_(gh,yaw=62,mouth='talk',hpitch=-4,hL=(.56,-.46,.20),eL=(-.5,-1,.35))]; lean_=dict(hR=(.42,-.14,.20),hL=(.52,-.34,-.24),eR=(-.3,-1,.6),eL=(-.3,-1,.6),held=HB)
GU['rows']=[('Yawns',[P_(gh,yaw=64,hpitch=2,eye='shut',mouth='flat',brow=2),P_(gh,yaw=64,hpitch=14,lean=-5,eye='shut',mouth='oh',brow=1,hL=(.34,.16,-.06),eL=(.1,-1,.5),gL='open'),P_(gh,yaw=64,hpitch=-4,bob=-.8,eye='sad',mouth='flat',brow=1)],'20 40 30'),
 ('Asleep on his feet',[P_(lean_,yaw=58,lean=7,hpitch=-5,bob=-1,eye='shut',mouth='flat'),P_(lean_,yaw=58,lean=9,hpitch=-11,htilt=8,bob=-2,eye='shut',mouth='oh')],'50 50'),
 ('Halt!',[P_(gh,yaw=52,lean=8,eye='glare',brow=-1,mouth='shout',hL=(.86,.10,.10),eL=(-.2,-1,.5),gL='open',fR=(.14,0,.2),fL=(-.10,0,.2))],'50'),
 ('Points the way',[P_(gh,yaw=52,mouth='talk',hL=(.94,.06,.16),eL=(-.2,-1,.4),gL='point')],'50'),
 ('Salutes',[P_(gh,yaw=66,lean=-4,hpitch=4,brow=2,mouth='flat',hL=(.22,.30,.10),eL=(.1,-.2,1),gL='open')],'50')]+[('Laugh',[P_(p,gh) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],gh)],'40'),('Sad',[P_(sad()[0],gh)],'60')]
# ================================================================ FISHER
COAL=M('474550'); SAIL=M('b6a27e'); STAIN=M('8a6a48')
def catch(F):
    q=F.W(1.0,3.2,F.b.pz+2.2); [fish(F.S,q+V(0,-6.2-1.4*k,0)+F.Rp@V(2.4*k-1.2,0,.6),V(0,1,0)+.12*(F.Rp@V(k-.5,0,0)),9.5) for k in(0,1)]; F.S.chain([q+V(0,.8,0),q-V(0,1.6,0)],[.7,.7],WOODL)
CAST['fisher']=person('Fisher','lean','tan',h_under(5.2,b='none'),'2c2320',title='it isn’t superstition, it’s manners',trunk=T_(COAL,(front(4.6,-9,16),SAIL),(lambda x,y,z:(np.abs(np.abs(z)-4.0)<.8)&(y>14),SAIL),(vneck(22,6,.5),M(SKINS['tan']))),seat=COAL,colour=(40,92,96),
  legs=dict(m=COAL,shoe='wader',boot=M('33303a',gloss=.2)),arms=dict(kind='rolled',m=COAL,cuff=M('6b6874')),hat=kerchief(TEALW,'back',low=-.4),beard=goatee(1.4),face=dict(nose='long',jaw=1.02,eye=(60,70,64)),
  extras=[apron(C_(SAIL,(lambda u,w:patch(u,w,.62,.40,.12,.10),STAIN),(lambda u,w:patch(u,w,.34,.66,.10,.14,2),STAIN),(lambda u,w:patch(u,w,.80,.70,.10,.07,4),M('6f7079'))),L=.72,w=56,flare=3.4,tie=TEALW,depth=.03),catch])
FI=CAST['fisher']; FI['stand']=dict(CROSSED); LINE=Mat('b9b2a4 d9d2c2 f0ead8 ffffff ffffff',bias=.3)
def angle(F,d,L=40,line=None,fishy=0,bend=0,load=None):
    """rod in the right hand; line runs to a place (forward, height, side)"""
    S=F.S; w=F.w[1]; D=nrm(F.Rp@A(*d)); up=V(0,1,0); p=[w-D*7,w+D*L*.45,w+D*L*.8-up*bend*.35,w+D*L-up*bend]; S.chain(p,[1.3,1.0,.75,.5],WOODL,.1); S.cone(w-D*7,w-D*1,1.6,1.5,LEA)
    if line is not None: e=G_(F,*line); S.cone(p[-1],e,.5,.5,LINE); 
    if line is not None and fishy: fish(S,e-V(0,5,0),(0.25*fishy,1,.1),13)
    if line is not None and not fishy: S.ell(e,F.Rp,(1.3,1.5,1.3),RED)
two=dict(eR=(-.5,-.7,.7),eL=(-.5,-.7,.7))
FI['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
FI['rows']=[('Casts a line',[P_(two,yaw=22,lean=-10,hR=(-.18,.50,.16),hL=(.10,.42,-.10),fR=(-.10,0,.16),fL=(.12,0,.16),held=(angle,(-.75,.70,0),40)),P_(two,yaw=22,lean=10,hR=(.62,.10,-.04),hL=(.52,-.06,-.12),fR=(-.10,0,.16),fL=(.16,0,.16),mouth='oh',held=(angle,(.86,.62,0),40,(66,34,0)))],'20 8'),
 ('Waits',[P_(two,yaw=26,hR=(.50,-.44,-.08),hL=(.36,-.58,-.16),held=(angle,(.90,.46,0),38,(56,1.8,0))),P_(two,yaw=26,bob=-.6,eye='side',hR=(.50,-.46,-.08),hL=(.36,-.60,-.16),held=(angle,(.90,.45,0),38,(56,.9,0)))],'50 50'),
 ('A bite',[P_(two,yaw=26,lean=-6,brow=2,eye='wide',mouth='oh',hR=(.46,-.30,-.08),hL=(.34,-.46,-.16),held=(angle,(.88,.52,0),38,(52,1.0,0),0,9)),P_(two,yaw=26,lean=-20,eye='wince',mouth='grin',hR=(.34,-.04,-.08),hL=(.24,-.24,-.16),fR=(-.06,0,.2),fL=(.22,0,.2),held=(angle,(.70,.72,0),38,(46,1.0,0),0,14)),P_(two,yaw=34,lean=-8,eye='happy',mouth='laugh',hR=(.40,.10,-.04),hL=(.28,-.10,-.14),held=(angle,(.66,.75,0),36,(40,46,0),1,3))],'10 24 50'),
 ('Arms crossed',[P_(REST,CROSSED,yaw=54,eye='side',mouth='flat')],'60')]+FEEL()
# ================================================================ INNKEEPER
BRICK=M('9a4b38'); PINE=M('3f5c46'); 
def jugpour(F,h=1,tilt=0,ale=True):
    w=F.w[h]; R=F.Rp@rz(-tilt); S=F.S; c=w+R@V(3.4,.6,0); S.cone(c-R[:,1]*3.4,c+R[:,1]*3.8,3.4,2.5,BRICK); S.ell(c-R[:,1]*3.0,R,(3.5,2.2,3.5),BRICK); S.chain([c+R@V(-2.6,2.8,0),w-R@V(.6,-.4,0),c+R@V(-3.0,-2.2,0)],[.7,.7,.7],BRICK,.2); S.ell(c+R@V(2.2,3.9,0),R,(1.2,.7,1.0),BRICK)
    return c+R@V(3.0,3.9,0)
def pours(F,tilt,stream):
    e=jugpour(F,1,tilt); mug(F,-1,WHITE)
    if stream: t=F.w[-1]+F.Rp@V(1.6,2.0,0); F.S.chain([e,e+(t-e)*.35+V(0,1.0,0),t],[.8,.8,.7],HOT,.1)
CAST['innkeeper']=person('Innkeeper','woman','olive',h_bun('part',4.2,(-9.8,2.6),tie=BRICK),'4b3430',title='you’re short, love. The stove’s free',trunk=T_(PINE,(lambda x,y,z:(x>0)&(np.abs(z)<1.6)&(y>5),LEAD),(lambda x,y,z:(x>0)&(np.abs(z)<3.2)&(y>5)&((y%3.4)<1.0),CREAM),(vneck(20.5,6,.75),CREAM)),seat=BRICK,colour=(150,62,44),bodyx=dict(be=(5.4,6.6,6.6),pz=7.8,sw=7.4,limb=.92),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=LEAD),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),face=dict(nose='long',eye=(84,58,40),lash=1,age=1,earring=BRASS),
  extras=[skirt(BRICK,L=.86,flare=6.4,fold=9,depth=.12),apron(C_(WHITE,(lambda u,w:(w>.84)&(w<.89),BRICK)),L=.60,w=48,flare=5.6,tie=WHITE),keys])
IN=CAST['innkeeper']; IN['stand']=FOLDED; IN['gait']=dict(step=.24,up=.08,sway=2,arm=.24); IN['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def tray1(F,load='cups',up=2.0,h=1):
    c=(F.w[h] if h else (F.w[1]+F.w[-1])/2+F.Rp@V(2.5,0,0))+V(0,up,0); S=F.S; S.ell(c,F.Rp,(8.4,1.0,8.4),WOOD); S.ell(c+V(0,.7,0),F.Rp,(7.4,.7,7.4),WOODL)
    for i,(x,z) in enumerate(((3,3),(-3.4,2),(1,-4))): q=c+F.Rp@V(x,1,z); S.cone(q,q+V(0,4.6,0),2.2,2.2,WOODL); S.ell(q+V(0,5.4,0),F.Rp,(2.3,1.2,2.3),WHITE)
trh=dict(hR=(.40,.02,.44),eR=(-.1,-1,.6),gR='palm',held=(tray1,))
def wipes(F,x=0): table(F,19,30); c=(F.w[1]); F.S.box(V(c[0],32,c[2]),F.Rp@ry(20*x),(3.6,1.0,3.0),.7,WHITE); mug_at(F,24,32,-8)
def mug_at(F,x,y,z,m=WOODL): q=G_(F,x,y,z); F.S.cone(q,q+V(0,4.4,0),2.2,2.2,m); F.S.ell(q+V(0,5.0,0),F.Rp,(2.3,1.1,2.3),WHITE)
IN['rows']=[('Carries a tray',carry(IN,dict(hR=(.56,-.40,.02),hL=(.56,-.40,.02),eR=(-.5,-.8,.7),eL=(-.5,-.8,.7),gR='palm',gL='palm',held=(tray1,'cups',1.6,0)),20),'8 8 8 8'),
 ('Serves a drink',[P_(trh,yaw=52,lean=4,mouth='smile',hL=(.72,-.36,.02),eL=(-.3,-1,.4),held=[(tray1,),(tankard,-1)]),P_(trh,yaw=52,lean=12,eye='happy',mouth='smile',hL=(.94,-.30,.02),eL=(-.3,-1,.4),held=[(tray1,),(tankard,-1)])],'14 40'),
 ('Pours',[P_(yaw=50,hpitch=-8,hR=(.62,-.16,.16),eR=(-.4,-.4,1),hL=(.80,-.56,-.10),eL=(-.3,-1,.5),held=(pours,20,0)),P_(yaw=50,hpitch=-10,lean=4,hR=(.60,-.06,.12),eR=(-.4,-.2,1),hL=(.84,-.56,-.12),eL=(-.3,-1,.5),mouth='smile',held=(pours,82,1))],'14 40'),
 ('Wipes the table',[P_(yaw=42,lean=16,hpitch=-14,hR=(.72,-.66,.18),eR=(-.4,-.4,1),hL=(.44,-.78,.22),eL=(-.7,0,.6),held=(wipes,1)),P_(yaw=42,lean=16,hpitch=-14,hR=(.80,-.66,-.16),eR=(-.4,-.4,1),hL=(.44,-.78,.22),eL=(-.7,0,.6),held=(wipes,-1))],'12 12'),
 ('Welcome in',[P_(REST,yaw=68,eye='happy',mouth='smile',lean=-3,htilt=6,hR=(.40,-.22,.56),hL=(.40,-.22,.56),eR=(-.4,-1,.3),eL=(-.4,-1,.3),gR='palm',gL='palm')],'60')]+FEEL()+[('Stern',[P_(angry(60)[0],HIPS,mouth='flat',lean=3)],'50')]
# ================================================================ MILKMAID
SKY=M('4f7ba0'); BUTTER=M('c9a24a')
def pail(F,c,fill=MILK,r=4.4,H=8,tilt=0):
    R=F.Rp@rz(-tilt); S=F.S; drum(S,c-R[:,1]*H*.5,R,H,r*.80,r*1.0,WOODL); [S.add(5,[*(c+R[:,1]*H*t),*R[:,0],*R[:,2],r*(.93+.12*t),.55,1.0],c,r*1.7,IRON) for t in(-.3,.36)]
    if fill is not None: S.ell(c+R[:,1]*H*.52,R,(r*.84,.9,r*.84),fill)
    return c+R[:,1]*H*.5+R[:,0]*r*.9
def yoke(F,sw=0):
    S=F.S; y=F.b.tl+2.6; a,b=F.C(-1.6,y,21),F.C(-1.6,y,-21); S.chain([a,F.C(-1.8,y+1.4,8),F.C(-1.8,y+1.4,-8),b],[1.1,1.6,1.6,1.1],WOODL,.3)
    for e,k in((a,1),(b,-1)): q=V(e[0],17,e[2])+F.Rp@V(sw*k,0,0); S.cone(e,q+V(0,5,0),.55,.55,WOODL); [S.cone(q+V(0,8,0),q+F.Rp@V(0,3.6,3.8*z),.5,.5,IRON) for z in(1,-1)]; pail(F,q)
def pourmilk(F,tilt=70,stream=1,held=0):
    w=(F.w[1]+F.w[-1])/2; e=pail(F,w+V(0,0,0),MILK if tilt<40 else None,4.6,8.4,tilt); g=G_(F,17,5.0,0); pail(F,g,MILK,5.6,9)
    if stream: t=g+V(0,4.6,0); F.S.chain([e-V(0,.4,0),e+(t-e)*V(.7,.25,.7),t],[1.5,1.2,1.1],MILK,.2); F.S.ell(t+V(0,.4,0),F.Rp,(2.4,1.0,2.4),MILK)
CAST['milkmaid']=person('Milkmaid','woman','fair',h_braids('fringe',5,SKY,out=.35,back=.25),'b98a3e',title='and I said to her, if he wants the red cow',trunk=T_(SKY,(lambda x,y,z:(x>0)&(np.abs(z)<.8)&(y>4),CREAM),(lambda x,y,z:(x>0)&(np.abs(z)<2.8)&(y>4)&((y%3.2)<.9),CREAM),(vneck(20.5,7,.8),CREAM)),seat=SKY,colour=(58,100,140),bodyx=dict(sw=6.6,limb=.80),
  legs=dict(kind='stocking',m=CREAM,shoe='clog',boot=WOODL),arms=dict(kind='puff',m=CREAM,cuff=SKY),hat=kerchief(M('d9cdb4'),'back',low=-.5),face=dict(nose='small',eye=(64,104,130),lash=1,blush=1),
  extras=[skirt(C_(SKY,(lambda u,w:(w>.86)&(w<.93),CREAM)),L=.76,flare=6.4,fold=9,depth=.13),apron(C_(BUTTER,(lambda u,w:((u*9+w*6)%1<.16)|((u*9-w*6)%1<.16),CREAM)),L=.52,w=50,flare=5.4,tie=BUTTER)])
MI=CAST['milkmaid']; MI['stand']=dict(FOLDED,htilt=3); MI['gait']=dict(step=.25,up=.10,sway=2,arm=.30)
yk=dict(hR=(.10,-.34,.74),hL=(.10,-.34,.74),eR=(-.6,-.8,.4),eL=(-.6,-.8,.4))
MI['rows']=[('Carries the milk',[P_(p,yk,held=(yoke,s)) for p,s in zip(walk(74,MI),(1.4,0,-1.4,0))],'9 9 9 9'),
 ('Pours the milk',[P_(yaw=34,lean=6,hpitch=-10,hR=(.60,-.36,-.12),hL=(.60,-.36,-.12),eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(pourmilk,20,0)),P_(yaw=34,lean=12,hpitch=-14,hR=(.62,-.26,-.10),hL=(.62,-.34,-.12),eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(pourmilk,84,1)),P_(yaw=34,lean=12,hpitch=-4,mouth='talk',hR=(.62,-.26,-.10),hL=(.62,-.34,-.12),eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(pourmilk,84,1))],'16 20 20'),
 ('Gossip',[P_(REST,yaw=60,lean=10,htilt=6,eye='side',brow=2,mouth='smirk',hL=(.36,.10,-.04),eL=(.1,-1,.5),gL='open',hR=HIPS['hR'],eR=HIPS['eR']),P_(REST,yaw=60,lean=11,htilt=6,eye='open',brow=2,mouth='talk',hL=(.36,.10,-.04),eL=(.1,-1,.5),gL='open',hR=HIPS['hR'],eR=HIPS['eR'])],'12 12'),
 ('Shy',[P_(REST,yaw=70,htilt=8,hpitch=-6,eye='side',mouth='smile',blush=1,hR=(.36,-.62,-.30),hL=(.36,-.64,-.30),eR=(-.4,-.3,1),eL=(-.4,-.3,1))],'60')]+FEEL()
# ================================================================ PIE SELLER
CHERRY=M('a03c34'); MUST=M('c08f35'); SLATE=M('4c5566')
def necktray(F,up=0,n=6):
    S=F.S; c=F.W(F.b.be[0]+7.0,F.yw+1.0+up,0); S.box(c,F.Rp,(6.4,.9,12),.4,WOOD); [S.box(c+F.Rp@V(6.2*k,1.6,0),F.Rp,(.6,1.9,12),.3,WOODL) for k in(1,-1)]; [S.box(c+F.Rp@V(0,1.6,12*k),F.Rp,(6.4,1.9,.6),.3,WOODL) for k in(1,-1)]
    for i in range(n): q=c+F.Rp@V((-1 if i%2 else 1)*2.9,2.9,(i//2-1)*7.4); S.ell(q,F.Rp,(3.0,2.2,3.3),CRUST); S.ell(q+V(0,1.7,0),F.Rp,(1.0,.8,1.0),LEAD)
    for k in(1,-1): S.chain([c+F.Rp@V(-4,1.8,11*k),F.C(F.b.ch[0]*.9,F.b.tl*.86,6.4*k),F.C(-1,F.b.tl+2.2,4.0*k)],[.9,.9,.9],LEA,.2)
CAST['pie_seller']=person('Pie seller','man','rosy',h_under(4.6,az=(-100,100)),'8a4a24',title='hot pies! Made in the shade!',trunk=T_(CHERRY,(lambda x,y,z:(x>0)&(np.abs(z)<1.9)&(y>4),CREAM),(vneck(22,8,.6),CREAM)),seat=M('5a4048'),colour=(150,52,42),bodyx=dict(be=(6.6,7,7.6),pz=7.4),
  legs=dict(m=M('5a4048'),shoe='shoe',boot=LEAD,sock=MUST),arms=dict(kind='rolled',m=CREAM,cuff=MUST),hat=tophat(SLATE,MUST,H=8,brim=10.4,top=6.6),beard=moustache(1.15,.1,curl=1.4),face=dict(nose='bulb',fat=.4,eye=(70,96,70),blush=1),
  extras=[lambda F:F.S.ell(F.C(F.b.ch[0]*1.02,F.b.tl*.93,0),F.Rc,(1.3,1.5,1.5),MUST),lambda F:[F.S.ell(F.C(F.b.ch[0]*1.0,F.b.tl*.93,2.6*k),F.Rc@rx(20*k),(1.0,1.8,2.2),MUST) for k in(1,-1)],necktray])
PS=CAST['pie_seller']; th=dict(hR=(.54,-.54,.14),hL=(.54,-.54,.14),eR=(-.8,-.2,.8),eL=(-.8,-.2,.8)); PS['stand']=th; PS['gait']=dict(step=.25,sway=2); PS['holdw']=lambda i,s:th
PS['talk']=[P_(yaw=62,mouth='talk',**{**th,'hL':(.62,-.14,.56),'eL':(-.4,-1,.5)},gL='palm'),P_(yaw=62,mouth='smile',htilt=5,**th),P_(yaw=62,mouth='talk',hpitch=-4,**{**th,'hL':(.70,-.02,.48),'eL':(-.4,-1,.5)},gL='palm')]
pieh=lambda F,h=-1:(F.S.ell(F.w[h]+V(0,3,0),F.Rp,(3.0,2.2,3.3),CRUST),F.S.ell(F.w[h]+V(0,4.7,0),F.Rp,(1.0,.8,1.0),LEAD))
PS['rows']=[('Hot pies!',[P_(th,yaw=60,lean=-6,hpitch=12,eye='happy',mouth='shout',hL=(.42,.30,.14),eL=(.1,-1,.6),gL='open'),P_(th,yaw=60,lean=-3,hpitch=6,bob=-.8,eye='open',brow=2,mouth='talk',hL=(.42,.24,.18),eL=(.1,-1,.6),gL='open')],'14 14'),
 ('Sells one',[P_(th,yaw=56,mouth='smile',hL=(.66,-.18,.10),eL=(-.3,-1,.5),gL='palm',held=(pieh,-1)),P_(th,yaw=56,lean=10,eye='happy',mouth='smile',hL=(1.0,.02,.10),eL=(-.3,-1,.5),gL='palm',held=(pieh,-1))],'14 40'),
 ('Haggles',[P_(th,yaw=60,eye='glare',brow=3,mouth='smirk',hL=(.60,.06,.26),eL=(-.3,-1,.5),gL='finger'),P_(th,yaw=60,lean=-6,brow=1,eye='shut',mouth='wobble',hL=(.30,-.24,-.30),eL=(-.1,-.8,1),gL='open')],'30 40'),
 ('Laugh',[P_(th,yaw=66,lean=-8,hpitch=12,eye='happy',mouth='laugh'),P_(th,yaw=66,lean=-3,hpitch=5,bob=-1,eye='happy',mouth='laugh')],'8 8'),('Surprise',[P_(shock()[0])],'40'),('Offended',[P_(th,yaw=48,lean=-7,hpitch=10,eye='shut',brow=2,mouth='frown')],'50'),('Sad',[P_(sad()[0],th)],'60')]
# ================================================================ SMITH
SOOT=M('3d3034'); HIDE=M('7a4d30'); FOX=M('4f5a63')
def anvil(F,x=20,H=25):
    S=F.S; drum(S,G_(F,x,.5,0),F.Rp,11,7.6,7.0,WOOD); S.ring(G_(F,x,8.5,0),frame(F.Rp@V(1,0,0),F.Rp@V(0,0,1)),7.4,.6,IRON); S.box(G_(F,x,H-11.6,0),F.Rp,(4.6,1.7,6.0),.8,IRON); S.box(G_(F,x,H-7.0,0),F.Rp,(2.8,3.6,3.4),.9,IRON); S.box(G_(F,x,H-2.0,-1),F.Rp,(4.2,2.4,8.4),.7,IRON); S.cone(G_(F,x,H-1.8,7),G_(F,x,H-.6,16),2.2,.6,IRON); S.box(G_(F,x,H+.3,-1),F.Rp,(3.9,.4,8.0),.3,STEEL)
def hammer(F,h=1,d=None,L=8):
    w=F.w[h]; D=nrm(F.Rp@A(*d)) if d is not None else nrm(np.cross(F.a[h],F.Rp@V(0,0,1))); S=F.S; S.cone(w-D*3.4,w+D*L,1.0,1.0,WOODL); t=w+D*L; X=nrm(np.cross(D,F.Rp@V(0,0,1))); S.box(t,frame(X,D),(4.6,2.3,2.3),.6,STEEL)
def forge(F,hd,spark=0,x=20,H=25):
    anvil(F,x,H); hammer(F,1,hd); S=F.S; w=F.w[-1]; e=G_(F,x+.5,H+1.8,3.5); D=nrm(e-w); S.cone(w-D*4,e-D*5,1.0,1.0,IRON); S.cone(e-D*5.5,e,1.4,1.4,HOT); S.cone(e-D*.5,e+F.Rp@V(0,0,3.6),1.4,1.2,HOT)
    if spark:
        r=np.random.default_rng(spark); c=G_(F,x+1,H+3,3)
        for i in range(9): a=r.uniform(.1,3.0); q=c+(F.Rp@V(math.cos(a)*r.uniform(5,14)*(1 if i%2 else .6),0,r.uniform(-9,9)))+V(0,abs(math.sin(a))*r.uniform(3,14),0); S.ell(q,F.Rp,V(1,1,1)*r.uniform(.6,1.1),SPARK)
CAST['smith']=person('Smith','big','brown',h_tail('wisps',13,(-8.4,5.0),RED),'2b1a18',title='edges, grips and leather',trunk=T_(SOOT,(front(7.4,-9,18),HIDE),(lambda x,y,z:(np.abs(np.abs(z)-6.0)<1.0)&(y>16),HIDE),(vneck(24.5,5,.8),M(SKINS['brown']))),seat=FOX,colour=(120,62,34),bodyx=dict(hip=37,tl=23,sw=9.8,ua=12.6,fa=12,ch=(6.4,8,9.4),be=(6.0,7.6,7.6),pz=8.2,limb=1.20,hs=1.10,hand=1.2,hunch=0,bust=1.15,neck=6.4),
  legs=dict(m=FOX,shoe='boot',boot=LEAD,cap=IRON,baggy=1,tuck=1),arms=dict(kind='short',m=SOOT),face=dict(nose='broad',jaw=1.02,eye=(70,44,30),lash=1,earring=STEEL),hat=headband(RED,w=1.5),
  extras=[apron(C_(HIDE,(lambda u,w:patch(u,w,.6,.4,.16,.12),M('5a3622')),(lambda u,w:patch(u,w,.3,.75,.08,.06,3),SOOT),(lambda u,w:w>.94,M('5a3622'))),L=.66,w=58,flare=4.0,tie=LEAD,depth=.03),lambda F:F.S.cone(F.W(1.5,3,-F.b.pz-1.4),F.W(3.5,-9,-F.b.pz-2.0),1.0,1.0,WOODL)])
SM=CAST['smith']; SM['stand']=ONEHIP; SM['gait']=dict(step=.26,up=.11,sway=2.5,lean=4,arm=.32); SM['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
fo=lambda hR,eR,hd,sp=0,**k:P_(dict(yaw=36,hR=hR,eR=eR,hL=(.46,-.62,.16),eL=(-.6,-.2,.8),fR=(-.06,0,.22),fL=(.10,0,.20),held=(forge,hd,sp)),k)
blade=lambda F,h=1,d=(.4,.9,-.2):(lambda w,D:(F.S.plate(w+D*2,frame(D,F.Rp@V(0,0,1)),[(0,-1.5),(0,1.5),(17,1.2),(21,0),(17,-1.2)],.4,.3,STEEL),F.S.cone(w-D*4,w+D*2,1.0,1.0,LEA)))(F.w[h],nrm(F.Rp@A(*d)))
SM['rows']=[('Hammers',[fo((.10,.66,.10),(.2,.4,1),(-.35,1,0),lean=-6,eye='glare'),fo((.44,.36,.02),(-.1,.2,1),(.7,.8,0),lean=6,eye='glare'),fo((.68,-.40,.02),(-.4,-.4,1),(.98,-.16,0),1,lean=16,hpitch=-10,eye='wince',mouth='grin'),fo((.52,-.02,.06),(-.3,-.1,1),(.8,.7,0),2,lean=6,hpitch=-6)],'14 4 10 8'),
 ('Tries the edge',[P_(yaw=54,hpitch=2,htilt=-6,eye='side',brow=3,mouth='flat',hR=(.56,-.20,.02),eR=(-.3,-1,.6),hL=(.50,-.40,-.30),eL=(-.3,-.8,1),held=(blade,1)),P_(yaw=54,hpitch=2,htilt=-6,eye='happy',mouth='smile',hR=(.60,-.06,.02),eR=(-.3,-1,.6),hL=(.56,.10,-.20),eL=(-.3,-1,.6),gL='open',held=(blade,1,(.2,1,-.2)))],'40 40'),
 ('Arms folded',[P_(REST,CROSSED,yaw=66,mouth='smirk',brow=2)],'60'),('Wipes her brow',[P_(REST,yaw=62,lean=-3,eye='shut',brow=2,mouth='flat',hL=(.24,.34,-.06),eL=(.1,.1,1),hR=HIPS['hR'],eR=HIPS['eR'])],'50')]+FEEL()+[('Cross',angry(),'40')]
# ================================================================ WASHERWOMAN
LILAC=M('8b6f93'); LAUR=M('5f7d63')
def tub(F,x=19,r=11,H=11,rub=0):
    S=F.S; c=G_(F,x,0,0); drum(S,c+V(0,.6,0),F.Rp,H,r*.88,r*1.0,WOODL); [S.add(5,[*(c+V(0,y,0)),*F.Rp[:,0],*F.Rp[:,2],r*(.90+.012*y),.7,1.0],c+V(0,y,0),r*1.4,IRON) for y in(4,H-1.5)]; S.ell(c+V(0,H+.8,0),F.Rp,(r*.86,1.3,r*.86),WATER)
    rr=np.random.default_rng(6); [S.ell(c+V(0,H+1.8,0)+F.Rp@V(rr.uniform(-7,7),0,rr.uniform(-8,8)),F.Rp,V(1,.9,1)*rr.uniform(1.3,2.4),SUDS) for i in range(9)]
    b=G_(F,x+1,H+4,0); R=F.Rp@rz(28); S.box(b,R,(1.0,8.6,5.4),.5,WOODL); [S.box(b+R@V(-1.0,-4+2.2*i,0),R,(.6,.55,4.4),.2,STEEL) for i in range(5)]
    q=(F.w[1]+F.w[-1])/2; S.chain([F.w[1],q-V(0,1.6,0),F.w[-1]],[2.0,2.6,2.0],LILAC,.8); S.chain([q,q-V(0,6,0)+F.Rp@V(2,0,0)],[2.2,1.8],LILAC,.8)
def sheet_(F,L=32,m=WHITE,pegs=1,sway=0):
    a,b=F.w[1],F.w[-1]; G=np.zeros((5,9,3)); 
    for i in range(5):
        for j in range(9): t=j/8; q=a+(b-a)*(t*1.24-.12); G[i,j]=q+V(0,-L*i/4-1.6*math.sin(t*math.pi)*(1-i/4),0)+F.Rp@V(1.2+1.3*math.sin(j*1.5+i*.5)+sway*(i/4)**1.6,0,0)
    F.S.cloth(G,.55,m,.4)
def hang(F,**k): 
    a,b=F.w[1],F.w[-1]; d=nrm(b-a); F.S.chain([a-d*17+V(0,2.6,0),a+V(0,2.2,0),b+V(0,2.2,0),b+d*17+V(0,2.6,0)],[.55]*4,LINE,.1); sheet_(F,**k); [F.S.box(q+V(0,2.0,0),F.Rp,(.8,1.6,.7),.2,WOODL) for q in(a,b)]
from itertools import cycle
_lin=cycle([WHITE,LILAC,WHITE,WHITE,LILAC,WHITE,WHITE]); linen=lambda S,q,F:S.ell(q,F.Rp,(3.0,2.0,2.8),next(_lin))
def bask(F): c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.5,1.0,0); basket(F,c,8.2,7,WOODL,linen)
CAST['washerwoman']=person('Washerwoman','woman','deep',h_under(3.4,az=(-90,90)),'241816',title='nobody listens to washing',trunk=T_(LAUR,(vneck(20.5,6,.7),CREAM)),seat=LAUR,colour=(66,98,74),bodyx=dict(hip=34,tl=20.5,sw=8.0,be=(6.2,7,7.2),ch=(5.8,7,7.4),pz=8.8,limb=1.0,bust=1.25,hs=1.14,neck=5.8),
  legs=dict(kind='bare',shoe='clog',boot=WOOD),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),hat=kerchief(M('d08a3c'),'back',low=-.3),face=dict(nose='broad',fat=.4,eye=(60,40,30),lash=1,earring=BRASS),
  extras=[skirt(C_(LAUR,(lambda u,w:(w>.88),M('43594a'))),L=.70,flare=6.6,fold=8,depth=.14),apron(C_(M('cfc3a8'),(lambda u,w:patch(u,w,.5,.7,.24,.14),M('a9b3a8'))),L=.54,w=54,flare=5.8,tie=CREAM)])
WA=CAST['washerwoman']; WA['stand']=dict(ONEHIP,htilt=-3); WA['gait']=dict(step=.24,up=.10,sway=4,arm=.26); WA['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
sc=lambda y,x,**k:P_(dict(yaw=34,lean=24,hpitch=-12,bob=-3,fR=(-.04,0,.2),fL=(.08,0,.2),hR=(x,y,-.12),hL=(x,y,-.12),eR=(-.6,-.1,1),eL=(-.6,-.1,1),held=(tub,)),k)
bk=dict(hR=(.50,-.58,.30),hL=(.50,-.58,.30),eR=(-.8,-.2,.6),eL=(-.8,-.2,.6),held=(bask,))
WA['rows']=[('Scrubs',[sc(-.62,.74),sc(-.76,.66,lean=28,mouth='grin'),sc(-.62,.74,mouth='smile'),sc(-.76,.66,lean=28)],'9 9 9 9'),
 ('Hangs a sheet',[P_(yaw=-58,lean=-4,hpitch=12,hR=(.42,.66,.50),hL=(.42,.66,.50),eR=(0,-.4,1),eL=(0,-.4,1),held=(hang,)),P_(yaw=-58,lean=-3,hpitch=10,hR=(.42,.66,.50),hL=(.42,.66,.50),eR=(0,-.4,1),eL=(0,-.4,1),held=(lambda F:hang(F,sway=6),))],'24 24'),
 ('Carries the basket',carry(WA,bk,20,lean=-2),'8 8 8 8'),
 ('Stops to talk',[P_(bk,yaw=62,mouth='talk',brow=2,htilt=5),P_(bk,yaw=62,mouth='flat',eye='side',brow=2,htilt=-4)],'10 10')]+FEEL()+[('Stern',[P_(angry(60)[0],HIPS,mouth='flat',lean=3)],'50')]

for k,v in dict(guard='from the side, the helmet catches too much light',innkeeper='the jug is hard to make out as she pours',smith='the sparks are small at game size',washerwoman='the hanging sheet needs more folds',fisher='no ripples yet where the line meets the water').items(): CAST[k]['rough']=v
