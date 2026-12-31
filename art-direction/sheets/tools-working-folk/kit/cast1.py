"""Sennet Strand: the breaking yard."""
from moves import *
def person(name,body,skin,hair,hairc,**k):
    c=dict(name=name,body=body,skinm=M(SKINS.get(skin,skin),bias=.04),facem=M(SKINS.get(skin,skin),bias=.20,gain=.8),hairm=M(hairc,gain=1.0,bias=.05),hair=hair); c.update(k); return c
CAST={}
CAPI=Mat('1d1a20 38363c 59565a 827c78 b3a99c',gloss=.12)
def h_scarfed():
    def go(F): lock(F,(5.6,4.4,2.0),(.3,-.35,1),4.6,1.3); lock(F,(5.6,4.4,-1.0),(.3,-.35,-1),5.4,1.3); lock(F,(3.6,2.6,5.6),(.2,-1,.2),5.4,1.2); lock(F,(3.6,2.6,-5.6),(.2,-1,-.2),5.4,1.2)
    return go
def T_(base,*rules):
    """trunk colour by place. rule: (test(x forward,y above the hips,z side), Mat)"""
    m=Mat('000000 000000'); m.r,m.gloss,m.bias,m.gain=base.r,base.gloss,base.bias,base.gain
    def pat(l,loc,n,info):
        if info is None: return l
        y=loc[:,1]+info[1]; x=loc[:,0]+(info[2] if len(info)>2 else 0); z=loc[:,2]+(info[3] if len(info)>3 else 0); l=l+.07*np.sin(y*.9+z*.8)
        return (l,[(t(x,y,z),mm) for t,mm in rules])
    m.pat=pat; return m
def C_(base,*rules,fold=0):
    """cloth colour by place on the sheet: u across 0..1, w down 0..1"""
    m=Mat('000000 000000'); m.r,m.gloss,m.bias,m.gain=base.r,base.gloss,base.bias,base.gain
    def pat(l,loc,n,info):
        u,w=loc[:,0],loc[:,1]; return (l+fold*np.sin(u*26+w*2),[(t(u,w),mm) for t,mm in rules])
    m.pat=pat; return m
front=lambda w,y0=-9,y1=99:(lambda x,y,z:(x>0)&(np.abs(z)<w)&(y>y0)&(y<y1))
def vneck(tl,d=7,w=.55): return lambda x,y,z:(x>0)&(np.abs(z)<(y-(tl-d))*w)
def straps(z0,w=1.0,back=True): return lambda x,y,z:(np.abs(np.abs(z)-z0)<w)&((x>0)|back)
# --- Gran Grizzel: tiny, wide, runs the yard. Red scarf, plum dress, a breaker's leather apron, the yard's keys, a spanner for a stick
RED=M('a8402f'); PLUM=M('6d5270'); PLUMD=M('4b3850'); GREYW=Mat('6f6570 a59c9c d2cabb efe7d4 fffaea',bias=.05); APR=M('80593a'); APRD=M('5c3d28'); TEALW=M('3d6d6b')
def spots(x,y,z): return ((x*0+np.abs(((z+20)%4.4)-2.2)<.75)&(np.abs(((y+20)%4.4)-2.2)<.75))
def dotpat(l,loc,n,info): x,y,z=loc[:,0],loc[:,1],loc[:,2]; a=np.arctan2(z,-x)*4.2; k=(np.abs((a%4.2)-2.1)<.7)&(np.abs(((y+40+2.1*(np.floor(a/4.2)%2))%4.2)-2.1)<.7); return (l,[(k,CREAM)])
REDK=M('a8402f',pat=dotpat)
def keys(F):
    q=F.W(F.b.be[0]*.72,1.5,-F.b.pz*.86); S=F.S; S.ring(q,frame(F.Rp@V(.5,0,-.8),V(0,1,0)),2.3,.6,BRASS)
    for i in(-1,0,1): S.cone(q+V(0,-2,0),q+V(0,-6.4+abs(i),0)+F.Rp@V(.9*i,0,1.4*i),.65,.65,BRASS); S.ell(q+V(0,-6.6+abs(i),0)+F.Rp@V(.9*i,0,1.4*i),F.Rp,(1.0,.9,1.0),BRASS)
CAST['gran']=person('Gran Grizzel','gran','rosy',h_scarfed(),'d8d0c4',title='runs the yard, hears what suits her',trunk=T_(PLUM,(front(5.4,-9,15.5),APR),(vneck(18.5,5,.5),CREAM)),seat=PLUMD,colour=(150,46,38),
  legs=dict(kind='stocking',m=GREYW,shoe='boot',boot=M('5a3d2a'),cap=CAPI,cuff=GREYW),arms=dict(kind='rolled',cuff=CREAM),hat=kerchief(REDK,'chin',low=-.4),face=dict(nose='bulb',jaw=1.03,fat=.55,age=1,chin=.9,eye=(66,92,62),blush=1,ear=1.1),browm=GREYW,
  extras=[skirt(PLUMD,L=.77,flare=4.6,fold=8),apron(C_(APR,(lambda u,w:patch(u,w,.66,.55,.15,.16),APRD),(lambda u,w:patch(u,w,.28,.78,.12,.1,2),M('9c7a50')),(lambda u,w:w>.93,APRD)),L=.66,w=56,flare=4.6,tie=APRD),shawl(TEALW,.72),keys])
# --- Lars: yardhand. Huge, gentle, harness of tools
SHIRTW=Mat('6a5a54 9c8a78 c9b89c e6d9be faf0da',bias=.03); OLIVE=M('5a5b38'); HARN=M('5a3a26')
CAST['lars']=person('Lars','big','deep',None,'2a1c18',title='yardhand, talks to cranes',trunk=T_(SHIRTW,(lambda x,y,z:(x>0)&(np.abs(z)<7.4)&(y>3)&(y<30)&(np.abs(z)>2.6+.10*(y-6)),HARN),(lambda x,y,z:(x<=0)&(y>2)&(np.abs(np.abs(z)-np.abs(y-13.5)*.55)<1.7),HARN),(lambda x,y,z:(np.abs(np.abs(z)-3.4-.10*(y-6))<.6)&(x>0)&(y>3),M('8a6240')),(vneck(25,5,.6),M(SKINS['deep']))),seat=OLIVE,colour=(74,82,44),
  legs=dict(m=OLIVE,baggy=1,tuck=1,shoe='boot',boot=LEA,cap=CAPI,strap=LEAD),arms=dict(kind='none',wrap=None),beard=beard(3.0,1.0,True),face=dict(nose='broad',jaw=1.1,eye=(50,32,26),earring=BRASS),
  extras=[belt(LEAD,5.2,1.4,buckle=BRASS),pouch(HARN,1,1.2),pouch(HARN,-1,1.2),lambda F:F.S.ring(F.C(-F.b.ch[0]-1.2,14,0),frame(F.Rc@V(0,0,1),F.Rc@V(0,1,0)),2.0,.7,BRASS)])
# --- Wyn: fifty, bad knees, sat with Rosalva. Rope mender
ROSE=M('a8596a'); ROSED=M('6e4152'); INK=M('3c4a63')
CAST['wyn']=person('Wyn','woman','fair',h_bob(8,'part',flip=.35),'7a5236',title='mends the yard’s ropes, and mentions her knees',trunk=T_(ROSE,(vneck(20,6,.55),CREAM),(front(1.0,0,14),ROSED)),seat=INK,colour=(140,66,86),bodyx=dict(hip=35,be=(5.0,6.6,6.0),pz=7.2),
  legs=dict(m=INK,shoe='boot',boot=LEA,baggy=1,tuck=1,kneewrap=CREAM),arms=dict(kind='rolled',cuff=CREAM,glove=LEA),hat=headband(TEALW),face=dict(nose='long',eye=(70,96,60),lash=1,age=1),
  extras=[tuck:=coat(M('8a4a5c'),L=.42,open_=30,flare=4.2,fold=6),belt(LEA,4.2,1.1,buckle=BRASS),lambda F:ropecoil(F,F.W(0,-2.5,-F.b.pz-3.2),frame(F.Rp@V(1,0,0),V(0,1,0)),4.4)])
# --- Marl: the yard store. Bread, tea and sticking plaster
FERN=M('55744a'); STRIPE=M('b9b08e'); 
CAST['marl']=person('Marl','stout','tan',h_under(4.2),'3a251c',title='keeps the yard store: bread, tea, sticking plaster',trunk=T_(FERN,(front(6.4,-9,15),STRIPE),(lambda x,y,z:(x>0)&(np.abs(z)<6.4)&(y<15)&(((z+20)%3.6)<1.3),M('5e7f86')),(vneck(21.5,6,.6),CREAM),(lambda x,y,z:(np.abs(np.abs(z)-5.4)<.8)&(y>14),STRIPE)),seat=LEAD,colour=(66,98,58),
  legs=dict(m=M('6b533d'),shoe='shoe',boot=LEAD,sock=CREAM),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),beard=muttons(),hat=flatcap(M('7f3c42')),face=dict(nose='bulb',fat=.8,eye=(60,42,34)),base=dict(brow=2),
  extras=[apron(C_(STRIPE,(lambda u,w:(u*6%1)<.38,M('5e7f86'))),L=.60,w=58,flare=3.0,tie=CREAM,depth=.0),lambda F:F.S.chain([F.P(2.4,3.6,6.8),F.P(6.4,4.6,6.6)],[.7,.55],WOODL)])
# --- Old Perrin: was there the morning it came
MOSS=M('566039'); BARK=M('6b4c34'); RUST=M('a24a2c')
CAST['perrin']=person('Old Perrin','oldm','rosy',h_under(4.6),'d9d2c4',title='was here the morning it came',trunk=T_(MOSS,(front(2.6,3),RUST)),seat=BARK,colour=(86,96,48),legs=dict(m=BARK,shoe='boot',boot=LEAD,cuff=LEA),arms=dict(kind='long',wide=1,cuff=M('444c2c')),beard=beard(3.4,.92),hat=flatcap(M('7a6248')),
  face=dict(nose='hook',age=1,thick=1,eye=(78,86,96),ear=1.25),base=dict(hR=(.62,-.62,.12),eR=(-.5,-.6,.6),gR='fist'),
  extras=[coat(C_(MOSS,(lambda u,w:patch(u,w,.30,.62,.05,.13),M('9a7f52')),(lambda u,w:patch(u,w,.74,.8,.04,.1,3),BARK),(lambda u,w:patch(u,w,.55,.5,.03,.1,5),M('707a48'))),L=.68,open_=26,flare=5.5,rag=.05),lapels(M('444c2c')),scarf(RUST,1,12)])
# --- Tam and Nan: the yard's children
CAST['tam']=person('Tam','child','tan',h_wild(5.6),'7a4a26',title='a Skip Crab, and sometimes a crane',trunk=T_(M('5f8a55'),(lambda x,y,z:(y%4.4)<1.5,CREAM)),seat=M('6a4e36'),colour=(70,110,62),legs=dict(m=M('6a4e36'),shoe='boot',boot=LEAD,baggy=1,tuck=1),arms=dict(kind='rolled',cuff=CREAM),
  face=dict(nose='button',eye=(70,48,34),blush=1,gap=1,ez=3.0),extras=[scarf(RED,1,7),belt(Mat('4a3115 7d5a26 b0863c d8b361'),2.2,.9),lambda F:[F.S.cone(F.C(4.2*(1 if 1 else 0),13.4,2.6*k),F.C(4.6,4,3.2*k),.8,.8,LEA) for k in(1,-1)]])
SEA=M('43628c'); 
CAST['nan']=person('Nan','child','fair',h_braids('fringe',4,M('a8402f')),'4a2c22',title='knows a rhyme with a hole in it',trunk=T_(SEA,(lambda x,y,z:patch(z/10+.5,y/20,.78,.42,.10,.07),CREAM),(lambda x,y,z:y>12.6,M('34507a'))),seat=M('7b5a3c'),colour=(52,84,130),
  legs=dict(kind='stocking',m=M('7a6a72'),shoe='boot',boot=LEA,sock=CREAM),arms=dict(kind='long',wide=1,cuff=M('34507a')),face=dict(nose='button',eye=(58,78,110),blush=1,lash=1,ez=3.0),
  extras=[skirt(M('8a6238'),L=.62,flare=4.4,fold=6),lambda F:tube(F,F.W(.3,F.yw*.9,0),F.Rl,F.b.be[0]*1.02,F.b.be[2]*1.06,6.2,1.6,SEA,-180,180,rows=3,cols=16,fold=5,depth=.05,cover=False)])

# ---------------------------------------------------------------- what they do
G=CAST['gran']; G['gait']=dict(step=.24,up=.10,sway=7,lean=5,arm=.22); G['stand']=dict(hR=(-.02,-.62,.20),hL=(-.02,-.62,.20),eR=(-.4,0,1),eL=(-.4,0,1))
stir=lambda a,**k:P_(dict(yaw=42,lean=12,hpitch=-8,hR=(.62+.16*math.cos(a),-.50,-.10+.24*math.sin(a)),eR=(-.4,-.5,1),hL=(-.02,-.62,.2),eL=(-.4,0,1),held=[(ladle,1,(.25-.12*math.cos(a),-1,-.2*math.sin(a)),12),(pot,(20,0))]),k)
G['near']=dict(hR=(-.02,-.66,.22),eR=(-.4,0,1))
G['rows']=[('More soup: stirring',[stir(0),stir(1.6,mouth='smile'),stir(3.1),stir(4.7,mouth='smile')],'12 12 12 12'),
 ('Serving',[P_(yaw=46,lean=16,hpitch=-14,hR=(.60,-.60,-.05),eR=(-.4,-.5,1),hL=(.52,-.62,.10),eL=(-.4,-.5,1),held=[(ladle,1,(.2,-1,0),12),(bowl,-1,WOODL,LEAD),(pot,(20,0))]),P_(yaw=46,lean=4,mouth='smile',hR=(.62,-.36,-.10),eR=(-.4,-.6,1),hL=(.62,-.50,.0),eL=(-.4,-.5,1),held=[(ladle,1,(.2,-1,-.4),8),(bowl,-1),(pot,(20,0))]),P_(yaw=58,lean=8,mouth='smile',eye='happy',hR=(.84,-.34,-.12),hL=(.84,-.34,-.12),eR=(-.2,-1,.5),eL=(-.2,-1,.5),gR='palm',gL='palm',held=(bowl,1))],'14 14 40'),
 ('Hears what suits her',[P_(yaw=64,htilt=-9,hpitch=2,eye='shut',brow=2,mouth='flat',hR=(.16,.22,.10),eR=(-.3,-.4,1),gR='open',**{k:HIPS[k] for k in('hL','eL')})],'60'),
 ('Laugh',laugh(),'8 8'),('Cross',[P_(angry(44)[0],hL=(.94,.02,.06),eL=(-.2,-1,.4),gL='point',hR=HIPS['hR'],eR=HIPS['eR'])],'40'),
 ('Pretends not to cry',[P_(yaw=66,lean=6,hpitch=-8,htilt=-6,eye='shut',brow=1,mouth='wobble',hL=(.50,.14,.02),eL=(-.2,-1,.7),hR=(.22,-.76,.14),held=(cloth_,-1,CREAM,7),tear=1)],'60'),
 ('Surprise',shock(),'40')]
L_A=CAST['lars']; L_A['stand']=dict(hR=(.22,-.80,.26),hL=(.22,-.80,.26)); L_A['gait']=dict(step=.25,up=.11,sway=2.5,lean=6,arm=.30); SKR=Mat('55433d 8a735f b9a07f dcc8a0 f4e6c4',bias=.05); SKR.pat=lambda l,loc,n,info:(l,[(np.abs(np.abs(loc[:,0])-1.7)<.75,M('b0503c'))])
SK=lambda F,h=1:sack(F,F.C(-2.0,F.b.tl+8.6,F.b.sw*1.12*h),F.Rc@rz(6),11.5,7.0,7.0,SKR,sag=1.6); up1=dict(hR=(.44,.36,.16),eR=(.5,-1,.9),htilt=-12,hyaw=-8)
CR=lambda F,y=9,x=17:crate(F,F.Rp@V(x,0,0)+V(0,y,0),6.5,6,8,load=None)
L_A['rows']=[('Lifts',[P_(yaw=30,bob=-15,lean=34,hpitch=14,fR=(.12,0,.28),fL=(.12,0,.28),hR=(.52,-.80,-.10),hL=(.52,-.80,-.10),eR=(-.4,0,1),eL=(-.4,0,1),held=(CR,6.6,17)),P_(yaw=30,bob=-7,lean=10,eye='shut',mouth='grin',fR=(.10,0,.26),fL=(.10,0,.26),hR=(.62,-.56,-.10),hL=(.62,-.56,-.10),eR=(-.4,-.4,1),eL=(-.4,-.4,1),held=(CR,30,18)),P_(yaw=30,bob=-1,lean=-8,mouth='smile',hR=(.62,-.44,-.10),hL=(.62,-.44,-.10),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=(CR,42,16))],'20 8 40'),
 ('Carries a sack',[P_(p,up1,held=(SK,1)) for p in walk(28,L_A)],'10 10 10 10'),
 ('Laugh',laugh(),'8 8'),('Looks up, worried',[P_(REST,yaw=58,hpitch=22,lean=-6,eye='wide',brow=1,mouth='wobble',hR=(-.10,.62,-.30),eR=(-.1,.2,1),hL=(-.10,.62,-.30),eL=(-.1,.2,1))],'50'),
 ('Shy',[P_(REST,yaw=66,htilt=9,hpitch=-6,eye='side',brow=2,mouth='smile',blush=1,hR=(-.10,.22,-.10),eR=(-.2,.3,1))],'50'),('Sad',sad(),'60')]
W_=CAST['wyn']; W_['gait']=dict(step=.22,up=.09,sway=2,arm=.24); RC=Mat('4a3115 7d5a26 b0863c d8b361')
def coiling(F,n=2):
    a,b=F.w[1],F.w[-1]; c=(a+b)/2; 
    for i in range(n): F.S.ring(b+V(0,-3.4,0)+F.Rp@V(0,0,.9*i),frame(F.Rp@V(1,0,.2),V(0,1,0)),4.6-.4*i,.8,RC,1.2)
    F.S.chain([a,(a+b)/2+V(0,-5.5,0),b+V(0,.6,0)],[.8,.8,.8],RC,.3); F.S.chain([a,a+V(0,-9,0)+F.Rp@V(1,0,1.4),V(a[0],1.6,a[2])+F.Rp@V(5,0,3)],[.8,.8,.8],RC,.3)
co=lambda h,n,**k:P_(dict(yaw=58,hpitch=-9,hL=(.52,-.42,-.06),eL=(-.4,-.6,1),hR=h,eR=(-.4,-.6,1),held=(coiling,n)),k)
W_['rows']=[('Coils rope',[co((.46,-.46,.34),1),co((.60,-.16,.40),1),co((.66,-.10,.10),2),co((.56,-.40,-.06),2,mouth='smile')],'10 10 10 10'),
 ('Her knees',[P_(yaw=48,lean=30,bob=-4,hpitch=16,eye='wince',brow=1,mouth='frown',hR=(.50,-.74,-.10),eR=(-.4,0,1),hL=(-.26,-.56,.10),eL=(-.7,0,.8),fR=(.12,0,.2),fL=(-.08,0,.2))],'60'),
 ('Fond',smile(hR=(.44,-.30,-.42),eR=(-.1,-.8,.8),hL=(.40,-.46,-.40),eL=(-.1,-.8,.8)),'60'),('Laugh',laugh(),'8 8'),('Sad',sad(),'60'),('Surprise',shock(),'40')]
MA=CAST['marl']; MA['gait']=dict(step=.23,sway=3); br=lambda F,h=1,d=(0,0,1):bread(F.S,F.w[h]+V(0,2.6,0),F.Rp@A(*d),11)
def shelf(F):
    o=F.Rp@V(17,0,0); S=F.S; S.box(o+V(0,15,0),F.Rp,(6,1.2,15),.4,WOODL); [S.box(o+V(0,7.4,0)+F.Rp@V(0,0,11.5*k),F.Rp,(4.5,7.2,1.2),.4,WOOD) for k in(1,-1)]
MA['rows']=[('Serves',[P_(yaw=44,lean=8,hR=(.60,-.52,.10),hL=(.55,-.55,.10),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=(br,1)),P_(yaw=44,lean=-2,mouth='talk',hpitch=5,hR=(.56,-.12,.06),hL=HIPS['hL'],eL=HIPS['eL'],eR=(-.3,-1,.6),gR='palm',held=(br,1,(1,0,.6))),P_(yaw=44,lean=12,mouth='smile',eye='happy',hR=(.90,-.24,-.06),hL=(.80,-.34,-.02),eR=(-.3,-1,.6),eL=(-.3,-1,.6),gR='palm',gL='palm',held=(br,1))],'16 16 40'),
 ('Wipes his hands',[P_(yaw=68,hpitch=-8,hR=(.46,-.52,-.18),hL=(.46,-.56,-.20),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=(cloth_,1,WHITE,8)),P_(yaw=68,hpitch=-8,bob=-.5,hR=(.46,-.58,-.26),hL=(.50,-.48,-.14),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=(cloth_,-1,WHITE,8))],'12 12'),
 ('Laugh',laugh(),'8 8'),('Shrug',shrug(),'50'),('Suspicious',[P_(REST,yaw=52,lean=10,htilt=6,eye='glare',brow=3,mouth='smirk',hR=(.38,.08,-.26),eR=(.1,-1,.5),**{k:HIPS[k] for k in('hL','eL')})],'50'),('Surprise',shock(),'40')]
PE=CAST['perrin']; PE['base']={}; CN=(cane,1,WOODL,'knob'); PE['hold']=dict(hR=(.44,-.52,.06),eR=(-.7,-.4,.7),held=CN); PE['stand']=dict(hR=(.44,-.54,.06),eR=(-.7,-.4,.7),held=CN)
PE['gait']=dict(step=.15,up=.06,sway=2,arm=.14,lean=4,bob=.7); PE['holdw']=lambda i,s:dict(hR=(.46+(.10,.02,-.04,.02)[i],-.52+(.0,.04,0,.0)[i],.08))
LH=dict(hL=(.60,-.12,.20),eL=(-.3,-1,.5))
PE['talk']=[P_(yaw=56,mouth='talk',held=CN,**PE['hold']|dict(held=CN),hL=(.50,-.34,.20),eL=(-.3,-1,.5),gL='palm') if 0 else P_(PE['hold'],yaw=56,mouth='talk',hL=(.50,-.34,.20),eL=(-.3,-1,.5),gL='palm'),P_(PE['hold'],yaw=56,hpitch=-5,hL=(.44,-.48,.18),eL=(-.3,-1,.5)),P_(PE['hold'],yaw=56,mouth='talk',hL=(.56,-.24,.28),eL=(-.3,-1,.5),gL='palm')]
PE['rows']=[('Has an opinion',[P_(PE['hold'],LH,yaw=44,mouth='shout',brow=-1,eye='glare',gL='finger'),P_(PE['hold'],LH,yaw=44,mouth='talk',brow=-1,eye='glare',gL='finger',hL=(.62,-.02,.16),lean=4)],'10 10'),
 ('Points with the cane',[P_(yaw=30,lean=-4,mouth='shout',brow=-1,hL=(.86,.16,.10),eL=(-.2,-1,.4),held=(rod,-1,(1,.30,0),17,5,WOODL),**{k:HIPS[k] for k in('hR','eR')})],'40'),
 ('That morning',[P_(PE['hold'],yaw=70,hpitch=-16,lean=5,eye='shut',brow=1,mouth='flat',hL=(.46,-.46,-.30),eL=(-.4,-.6,1))],'70'),('Laugh',[P_(p,PE['hold']) for p in laugh()],'8 8'),('Glad you came back',smile(**PE['hold']),'60')]
TM=CAST['tam']; TM['gait']=dict(step=.32,up=.18,bob=1.4,arm=.46); crab=lambda s,**k:P_(dict(yaw=90,lean=10,bob=-6,tilt=8*s,fR=(.05,.16 if s>0 else 0,.55),fL=(.05,.16 if s<0 else 0,.55),kR=(.4,.5,1),kL=(.4,.5,1),hR=(.10,.40,.86),hL=(.10,.40,.86),eR=(0,-1,.3),eL=(0,-1,.3),gR='open',gL='open',mouth='grin'),k)
RUN=lambda yaw,**k:[P_(dict(yaw=yaw,lean=14,mouth='grin',bob=b,twist=8*s,fR=fr,fL=fl,pR=pr,pL=pl,hR=(.10-.46*s,-.60,.20),hL=(.10+.46*s,-.60,.20),eR=(-1,-.4,.3),eL=(-1,-.4,.3),wind=tuple(ry(-yaw)@V(-9,1.5,0))),k) for s,b,fr,fl,pr,pl in((1,0,(.52,.12,.1),(-.46,.34,.1),18,-60),(0,-1.4,(.10,0,.1),(-.30,.50,.1),0,-75),(-1,0,(-.46,.34,.1),(.52,.12,.1),-60,18),(0,-1.4,(-.30,.50,.1),(.10,0,.1),-75,0))]
crn=lambda a,**k:P_(dict(yaw=24,eye='wide',mouth='flat',hR=(.94,.06+a,-.12),hL=(.94,.06+a,-.12),eR=(0,.6,1),eL=(0,.6,1),fR=(.0,0,.14),fL=(.30,.42,.14)),k)
TM['rows']=[('Skip Crab',[crab(1),crab(0,bob=-3),crab(-1),crab(0,bob=-3)],'8 6 8 6'),('Run',RUN(14),'6 6 6 6'),('I’m a crane!',[crn(0),crn(-.40,fL=(.36,.0,.14),bob=-1),crn(.10,mouth='grin')],'20 6 20'),
 ('Cheer',[P_(yaw=70,mouth='laugh',eye='happy',hR=(.05,.78,.62),hL=(.05,.78,.62),eR=(0,0,1),eL=(0,0,1),fR=(.1,.20,.2),fL=(-.05,.26,.2),bob=5),P_(yaw=70,mouth='laugh',eye='happy',hR=(.10,.50,.84),hL=(.10,.50,.84),eR=(0,-.3,1),eL=(0,-.3,1),bob=-3)],'8 8'),('Amazed',shock(),'40'),('Sulk',[P_(sad(64)[0],mouth='frown',eye='side',brow=-1,hR=(.36,-.52,-.34),hL=(.36,-.56,-.34),eR=(-.2,-.5,1),eL=(-.2,-.5,1))],'50')]
NA=CAST['nan']; NA['gait']=dict(step=.32,up=.18,bob=1.4,arm=.42)
def rope(F,a):
    r,l=F.w[1],F.w[-1]; c=(r+l)/2; u=F.Rp@V(math.cos(a),0,0)+V(0,math.sin(a),0); H=31 if math.sin(a)>0 else 27; m=c+u*H; m=V(m[0],max(m[1],.9),m[2]); z=(r-l)/2; F.S.chain([r+(m-r)*math.sin(t*math.pi/2)*0+0*z if 0 else c+z*math.cos(t*math.pi)*(1+.35*math.sin(t*math.pi))+u*(np.dot(m-c,u))*math.sin(t*math.pi) for t in np.linspace(0,1,11)],[.6]*11,M('c9a45c'),.2)
    for q in(r,l): F.S.cone(q-F.Rp@V(0,0,1.6*np.sign(np.dot(q-c,F.Rp[:,2]))),q+F.Rp@V(0,0,3*np.sign(np.dot(q-c,F.Rp[:,2]))),1.0,1.0,WOOD)
sk=lambda a,b,f,**k:P_(dict(yaw=64,bob=b,mouth='grin',fR=(.02,f,.12),fL=(.02,f,.12),pR=-30 if f>.1 else 0,pL=-30 if f>.1 else 0,hR=(.26,-.52,.46),hL=(.26,-.52,.46),eR=(-1,-.3,.2),eL=(-1,-.3,.2),held=(rope,a),wind=(0,b*.8,0)),k)
NA['rows']=[('Skipping: Seven went down',[sk(1.57,-1,0),sk(.2,-2.4,0),sk(-1.57,5,.24,mouth='laugh'),sk(3.0,1,.06)],'7 6 8 6'),('Never walks if she can run',[P_(p,hL=(.80,.34,.30),eL=(-.2,-1,.4),held=(pinwheel,-1,i*28)) for i,p in enumerate(RUN(16))],'6 6 6 6'),
 ('Pinwheel',[P_(REST,yaw=64,hpitch=6,mouth='smile',hL=(.66,.10,.52),eL=(-.3,-1,.4),held=(pinwheel,-1,i*30)) for i in range(3)],'6 6 6'),('Laugh',laugh(),'8 8'),('Shy',[P_(REST,yaw=70,htilt=8,hpitch=-8,eye='side',mouth='smile',blush=1,hR=(-.40,-.60,-.10),hL=(-.40,-.60,-.10),eR=(-.8,0,1),eL=(-.8,0,1))],'50'),('Sad',sad(),'60')]
for k,v in dict(gran='from behind, her two boots read as one dark shape',perrin='from behind, the coat hides the stoop').items():
    if v: CAST[k]['rough']=v
CAST['lars']['stand']=dict(FOLDED)
CAST['wyn']['stand']=dict(ONEHIP)
CAST['marl']['stand']=dict(FOLDED)
CAST['tam']['stand']=dict(BEHIND)
CAST['nan']['stand']=dict(BEHIND,htilt=4)
