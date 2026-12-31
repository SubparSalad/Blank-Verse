"""Second versions of common townspeople, part 3: dock worker, maid, cook, milkmaid."""
import sys; sys.path[:0]=['scratch/w/folk','scratch/w/second']
from second2 import *
CAST={}
def who(key,name,*a,**k): CAST[key]=person(name,*a,folder=key,**k); return CAST[key]
def ellr(F,c,m,r): F.S.ell(c,F.Rp,(r,r,r),m)
# ================================================================ DOCK WORKER 2: tall strong woman, gold bandana knotted on top, teal shirt, brown overalls. Flips her cargo hook; carries a keg under each arm.
TEAL=M('2f8a86'); TEALD=M('1f605e'); BRWN_=M('7a5236'); MUSG=M('d8a43a')
def bandfront(m):
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-1.5,3.4,0),F.Rh,V(7.8,6.8,7.7)*h,m,1.2,g,'cap'); ring_h(F,4.1,7.4,7.3,.9,m,tip=14,x=-1.0)
        q=F.P(5.0,10.0,0); S.ell(q,F.Rh,V(1.7,1.6,1.7)*h,m)
        for k in(1,-1): S.chain([q,F.P(6.0,12.2,2.6*k),F.P(5.4,13.0,5.4*k)],[1.5*h,1.8*h,.55*h],m,.3)
    return go
def hook(F,h=1,ang=0,at=None):
    S=F.S; w=F.w[h] if at is None else at; q,u,v=facing(); a=math.radians(ang); X=u*math.cos(a)+v*math.sin(a); Y=-u*math.sin(a)+v*math.cos(a)
    S.cone(w-X*3.6,w+X*3.6,1.6,1.6,WOODL); S.chain([w,w+Y*5.2,w+Y*9.0+X*1.2,w+Y*9.8+X*4.6,w+Y*7.0+X*6.4],[1.0,1.1,1.1,1.0,.25],STEEL,.2)
def beltHook(F):
    if not F.p.get('nohook'): hook(F,1,180,F.W(F.b.be[0]*.5,1.4,F.b.pz+2.4))
def keg_(F,c,L=15,r=6.4):
    S=F.S; ax=F.Rp@V(1,0,0); R=frame(F.Rp@V(0,0,1),ax); a=c-ax*(L/2)
    drum(S,a,R,L/2,r*.84,r,OAK,2); drum(S,c,R,L/2,r,r*.84,OAK,2); [S.ring(c+ax*t,frame(F.Rp@V(0,0,1),V(0,1,0)),r*(.90 if abs(t)>4 else .98),.8,IRON) for t in(-5.6,-2.0,2.0,5.6)]; S.ell(c+ax*(L/2+.3),F.Rp,(.8,r*.74,r*.74),OAKL); S.ell(c+ax*(L/2+.9),F.Rp,(.6,1.3,1.3),IRON)
OAK=M('c9975a'); OAKL=M('e0bd80')
def kegs(F):
    for k in(1,-1): keg_(F,F.C(2.0,F.b.tl*.40,k*(F.b.sw+4.4)))
D2=who('dock-worker-2','Dock worker 2','big','deep',h_under(3.4,b='none'),'241a1c',title='one trip. It’s always one trip',trunk=T_(TEAL,(lambda x,y,z:(y<9.6),BRWN_),(front(5.6,-9,17.5),BRWN_),(lambda x,y,z:(np.abs(np.abs(z)-5.2)<1.1)&(y>15),BRWN_),(vneck(23.5,5,.8),M(SKINS['deep']))),seat=BRWN_,colour=(34,110,108),
  bodyx=dict(hip=40,tl=23.5,sw=10.2,ua=12.8,fa=12.2,ch=(6.8,8.4,10.0),be=(6.2,7.6,8.2),pz=8.4,limb=1.22,hs=1.06,hand=1.2,boot=1.14,hunch=0,bust=.9,neck=6.4),
  legs=dict(m=BRWN_,shoe='boot',boot=LEAD,cuff=LEA,tuck=1,strap=LEAD),arms=dict(kind='short',m=TEAL,cuff=TEALD),hat=bandfront(MUSG),face=dict(nose='small',eye=(66,44,30),lash=1,earring=BRASS,jaw=1.02,my=0),base=dict(brow=0),
  extras=[belt(LEA,9.6,1.3,buckle=BRASS),buttons(BRASS,2,(-4.6,4.6),.72,.78),beltHook])
D2['stand']=dict(ONEHIP,hR=(-.02,-.66,.22),hL=(.10,-.88,.20)); D2['gait']=dict(step=.27,up=.11,sway=3,bob=1.3,arm=.34,out=.16); D2['near']=dict(hR=(.10,-.86,.22))
flip=lambda h,ang,up=0,**k:P_(dict(yaw=58,nohook=1,hR=h,eR=(-.5,-.8,.5),hL=HIPS['hL'],eL=HIPS['eL'],held=(lambda F:hook(F,1,ang,F.w[1]+V(0,up,0)+F.Rp@V(.3*up,0,.55*up)),)),k)
kg=dict(hR=(.40,-.66,.26),hL=(.40,-.66,.26),eR=(-.6,.2,1),eL=(-.6,.2,1),held=(kegs,))
D2['rows']=[('Flips her hook',[flip((.52,-.34,.14),0,mouth='smirk'),flip((.56,-.14,.14),-120,14,hpitch=6,brow=2,eye='wide',mouth='grin'),flip((.56,-.14,.14),-250,27,hpitch=14,brow=2,mouth='oh'),flip((.52,-.34,.14),-360,0,eye='happy',mouth='smile')],'20 6 8 30'),
 ('A keg under each arm',[P_(p,kg,nohook=1) for p in walk(52,D2)],'9 9 9 9'),
 ('Whistles for the crane',[P_(yaw=54,lean=-7,hpitch=10,mouth='oh',eye='shut',hR=(.34,.10,-.14),eR=(-.1,-1,.7),gR='finger',hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=54,lean=2,hpitch=14,mouth='shout',eye='wide',brow=2,hL=(.20,.58,.46),eL=(-.2,-1,.6),gL='open',hR=HIPS['hR'],eR=HIPS['eR'])],'30 30'),
 ('Flexes',[P_(yaw=72,mouth='grin',eye='open',brow=2,hR=(.04,.34,.44),hL=(.04,.34,.44),eR=(-.1,-.25,1),eL=(-.1,-.25,1),gR='fist',gL='fist',fR=(0,0,.24),fL=(0,0,.24)),P_(yaw=72,mouth='grin',eye='happy',bob=-1,hR=(.06,.48,.34),hL=(.06,.48,.34),eR=(-.1,-.10,1),eL=(-.1,-.10,1),gR='fist',gL='fist',fR=(0,0,.24),fL=(0,0,.24))],'16 30')]+FEEL()
# ================================================================ MAID 2: small, stout, forty-five, white headscarf tied high, moss green dress. Runs a finger along things and looks at what comes off.
MOSS2=M('5c7740'); MOSSD=M('3e5530'); OAT=M('d3bd8e'); DUSTG=M('8c8478')
def kerchief(m):
    def go(F):
        S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-2.2,3.3,0),F.Rh,V(7.6,6.7,7.6)*h,m,1.4,g,'cap'); ring_h(F,4.6,7.2,7.3,.85,MOSSD,tip=20,x=-1.4)
        q=F.P(-8.4,-.4,0); S.ell(q,F.Rh,V(1.6,1.5,1.7)*h,MOSSD)
        for k in(1,-1): S.chain([q,F.P(-9.6,-2.8,2.2*k),F.P(-9.4,-5.0,3.4*k)],[1.1*h,1.3*h,.4*h],MOSSD,.3)
    return go
FEATH=M('6b4a3a'); FEATL=M('e3d3b0')
def duster(F):
    S=F.S; a=F.W(-1.5,1.5,F.b.pz+2.6); d=nrm(F.Rp@V(-.35,-.75,.62)); S.cone(a-d*4,a+d*6.5,.8,.8,WOODL)
    o=a+d*6.5; X=nrm(np.cross(d,V(0,0,1))); Y=np.cross(d,X)
    for i in range(8):
        t=i*math.pi/4; D=nrm(d*1.25+X*math.cos(t)*.78+Y*math.sin(t)*.78); S.chain([o,o+D*4.6,o+D*8.0+V(0,-1.0,0)],[1.5,1.6,.35],FEATH if i%2 else FEATL,.35)
    S.cone(o,o+d*8.5,1.8,.4,FEATL)
def mantel(F,x=21):
    table(F,x,31,6.0,13); S=F.S; q=G_(F,x+1,33,-9); S.ell(q+V(0,3,0),F.Rp,(3.0,3.6,3.0),M('4f7fae',gloss=.4)); S.cone(q+V(0,6.2,0),q+V(0,9,0),1.2,1.6,M('4f7fae',gloss=.4))
    c=G_(F,x+1,32.6,10); S.cone(c,c+V(0,5,0),2.2,.9,BRASS); S.cone(c+V(0,5,0),c+V(0,10,0),.8,.8,WHITE); flame(S,c+V(0,11,0),.6)
def dusty(F,h=1): t=F.w[h]+V(0,6.8,0); F.S.ell(t,F.Rp,(2.4,2.1,2.4),DUSTG)
def motes_(F,h=1):
    t=F.w[h]+V(0,6.8,0)
    for i,(a,b) in enumerate(((4,1),(7,4),(9,-1),(6,-4),(11,2))): F.S.ell(t+F.Rp@V(a,b,0),F.Rp,(1.8-.12*i,)*3,DUSTG)
def flap(F,s=0):
    S=F.S; a,b=F.w[1],F.w[-1]; G=np.zeros((5,7,3)); d=F.Rp@V(1,0,0)
    for i in range(5):
        for j in range(7):
            t=i/4; u=j/6; top=a*(1-u)+b*u; out=(4.0*math.sin(t*3.0+s*2.0) if s else 2.0*t); G[i,j]=top+V(0,-22*t,0)+d*(out*t+2.0+math.sin(u*9+s)*1.0)
    S.cloth(G,.7,C_(CREAM,(lambda u,w:((u*4)%1<.28)|((w*4)%1<.28),M('5b86b8'))),.5)
def linen_stack(F):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.5,1.5,0)
    for i,m in enumerate((WHITE,LILAC,WHITE,OAT,WHITE)): F.S.box(c+V(0,2.6*i,0),F.Rp@ry((i*29%11)-5),(4.6,1.2,7.6-.3*i),.6,m)
MA2=who('maid-2','Maid 2','matron','olive',h_under(3.0,b='wisps',az=(-100,100)),'3a2620',title='who left this like this?',trunk=T_(MOSS2,(vneck(19.5,7,.6),CREAM)),seat=MOSS2,colour=(74,100,50),
  bodyx=dict(hip=28,tl=19.5,sw=8.0,ch=(6.4,7.2,8.2),be=(8.6,8.2,9.2),pz=9.2,limb=1.06,hs=1.18,neck=5.0,bust=1.25,hand=1.02,boot=.95),
  legs=dict(kind='stocking',m=LEAD,shoe='clog',boot=LEA),arms=dict(kind='rolled',m=MOSS2,cuff=WHITE),hat=kerchief(WHITE),face=dict(nose='broad',fat=.8,blush=1,eye=(60,40,30),age=1),
  extras=[skirt(C_(MOSS2,(lambda u,w:(w>.88)&(w<.93),MOSSD)),L=.84,flare=6.0,fold=8,depth=.12),apron(C_(OAT,(lambda u,w:patch(u,w,.72,.45,.07,.06),M('b89e70')),(lambda u,w:w>.93,M('b89e70'))),L=.62,w=54,flare=5.6,fold=3,tie=OAT),shawl(CREAM,.55,knot=OAT),duster])
MA2['stand']=dict(HIPS); MA2['gait']=dict(step=.24,up=.09,sway=4,bob=1.1,arm=.28); MA2['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
tr=lambda z,x=0,**k:P_(dict(yaw=36,lean=10,hpitch=-14,brow=1,hR=(.62+x,-.42,z),eR=(-.4,-.8,.8),gR='point',hL=HIPS['hL'],eL=HIPS['eL'],held=(mantel,)),k)
look_f=dict(yaw=58,hR=(.44,-.02,-.20),eR=(-.1,-1,.6),gR='finger',hL=HIPS['hL'],eL=HIPS['eL'])
sh_=lambda y,s,**k:P_(dict(yaw=40,hR=(.62,y,.34),hL=(.62,y,.34),eR=(-.4,-.9,.6),eL=(-.4,-.9,.6),held=(flap,s)),k)
MA2['rows']=[('Runs a finger along it',[tr(-.16),tr(.20),P_(look_f,held=(dusty,),eye='side',brow=3,mouth='frown'),P_(look_f,held=(motes_,),mouth='oh',hpitch=-2,eye='shut',brow=1)],'14 14 44 18'),
 ('Shakes out a cloth',[sh_(-.02,0,hpitch=6,lean=-4),sh_(-.34,1,lean=10,mouth='flat'),sh_(-.20,2,lean=2,mouth='smile')],'10 8 14'),
 ('Carries the linen',carry(MA2,dict(hR=(.56,-.52,.02),hL=(.56,-.52,.02),eR=(-.6,-.3,.9),eL=(-.6,-.3,.9),held=(linen_stack,)),22),'9 9 9 9'),
 ('Tut, tut',[P_(HIPS,yaw=62,hyaw=-16,htilt=6,eye='shut',brow=2,mouth='flat'),P_(HIPS,yaw=62,hyaw=16,htilt=6,eye='shut',brow=2,mouth='frown')],'14 14'),
 ('Well, I never',[P_(REST,yaw=56,lean=10,htilt=8,eye='side',brow=2,mouth='talk',hL=(.34,.12,-.08),eL=(.1,-1,.5),gL='open',hR=HIPS['hR'],eR=HIPS['eR']),P_(REST,yaw=56,lean=-6,bob=.6,eye='wide',brow=2,mouth='oh',hR=(.34,-.20,-.30),eR=(-.1,-.7,1),hL=(.34,-.24,-.30),eL=(-.1,-.7,1),gR='open',gL='open')],'24 24')]+FEEL()
# ================================================================ COOK 2: small, wiry, older; grey topknot with wooden spoons through it, tomato red dress. Salts from a great height.
TOM=M('c04a32'); TOMD=M('8a2e22'); APRN=M('e1cfa8'); APRS=M('b85a30')
def spoonknot(F):
    S=F.S; h=F.b.hs; cap(F,1.01); swept(F,(-4.0,8.8),5.4,2.2); g=S.grp(); c=F.P(-3.4,11.2,0); S.ell(c,F.Rh,V(3.8,3.2,3.8)*h,F.hairm,.6,g); S.ell(c+F.Rh@V(0,2.4,0)*h,F.Rh,V(2.4,1.8,2.4)*h,F.hairm,.8,g)
    for k,(a,b) in zip((1,-1),(((-3.0,9.6,-9.0),(-3.6,14.6,10.6)),((-4.0,14.4,-8.6),(-3.0,9.0,10.0)))):
        p,q=F.P(*a),F.P(*b); d=nrm(q-p); S.cone(p,q,.75,.75,WOODL); S.ell(q+d*2.0,frame(d,V(0,1,0)),(3.0,2.1,1.0),WOODL)
def spoonh(F,h=1,d=(.1,1,0),L=12):
    w=F.w[h]; D=nrm(F.Rp@A(*d)); F.S.cone(w-D*3,w+D*L,.85,.8,WOODL); F.S.ell(w+D*(L+2.0),frame(D,F.Rp@V(0,0,1)),(3.0,2.3,1.1),WOODL)
def stew(F,x=20,H=14): pot(F,at=(x,0),r=9.0,H=H,soup=FIREC); steam(F,G_(F,x,H+5,0),2,.42)
def saltfall(F,k=0,x=20,H=14):
    w=F.w[-1]; t_=G_(F,x,H+2,0); S=F.S
    for i in range(11):
        t=((i/11)+k*.033)%1; p=w+(t_-w)*t+F.Rp@V(math.sin(i*3.1)*2.0*t,0,math.cos(i*2.3)*2.6*t); S.ell(p,F.Rp,(.8,.8,.8),SNOW)
def carrypot(F):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.0,-6.0,0); S=F.S; S.ell(c+V(0,5,0),F.Rp,(8.0,6.4,8.0),IRON); S.ell(c+V(0,10.4,0),F.Rp,(6.6,2.0,6.6),FIREC); S.add(5,[*(c+V(0,10,0)),*F.Rp[:,0],*F.Rp[:,2],7.0,1.1,1.0],c+V(0,10,0),12,IRON); steam(F,c+F.Rp@V(4.0,13,0),2,.36)
CK=who('cook-2','Cook 2','lean','brown',spoonknot,'b9b2ae',title='more salt. No. More. There',trunk=T_(TOM,(vneck(18.5,5,.8),CREAM)),seat=TOM,colour=(152,62,44),hairm=ASH,browm=ASH,
  bodyx=dict(hip=30,tl=18.5,sw=6.6,ua=10.4,fa=10.2,ch=(4.8,6.4,6.2),be=(4.6,6.2,5.6),pz=6.0,limb=.78,hs=1.16,hunch=10,neck=5.6,hand=.94,boot=.9,bust=.8),
  legs=dict(kind='stocking',m=CREAM,shoe='slipper',boot=LEAD),arms=dict(kind='rolled',m=TOM,cuff=CREAM),face=dict(nose='small',age=1,fat=0,eye=(70,48,30),chin=1.0),base=dict(brow=0),
  extras=[skirt(C_(TOM,(lambda u,w:(w>.84)&(w<.90),TOMD)),L=.82,flare=5.6,fold=8,depth=.12),apron(C_(APRN,(lambda u,w:patch(u,w,.60,.40,.10,.09),APRS),(lambda u,w:patch(u,w,.34,.66,.12,.08,3),APRS),(lambda u,w:patch(u,w,.78,.74,.06,.05,1),TOMD),(lambda u,w:w>.94,APRS)),L=.70,w=58,flare=5.2,fold=3,tie=TOMD),neckerchief(CREAM)])
CK['stand']=dict(HIPS); CK['gait']=dict(step=.27,up=.12,sway=3,bob=1.2,arm=.36,lean=8); CK['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
hi=lambda k,**kw:P_(dict(yaw=14,hL=(.86,.56,.06),eL=(-.1,-1,.4),gL='fist',hR=(-.30,-.62,-.04),eR=(-.8,0,1),held=[(stew,),(saltfall,k)]),kw)
ta=dict(yaw=52,hR=(.46,-.06,-.22),eR=(-.1,-1,.6),held=(ladle,1,(-.35,-.20,-.1),9),hL=HIPS['hL'],eL=HIPS['eL'])
CK['rows']=[('Salt from a great height',[hi(0,eye='open',brow=2,mouth='flat',hpitch=-12),hi(1,eye='shut',mouth='smile',hpitch=6,brow=2),hi(2,eye='side',mouth='flat',hpitch=-12,brow=3,htilt=8)],'10 10 16'),
 ('Tastes it',[P_(yaw=46,lean=8,hR=(.62,-.38,.0),eR=(-.4,-.6,.8),held=[(stew,),(ladle,1,(.2,-1,0),12)],hL=HIPS['hL'],eL=HIPS['eL']),P_(ta,eye='shut',mouth='oh'),P_(ta,eye='wince',mouth='frown',brow=1),P_(yaw=52,mouth='smile',eye='happy',htilt=6,hR=(.46,-.30,-.10),eR=(-.3,-1,.6),held=(ladle,1,(.2,-.7,-.1),10),hL=HIPS['hL'],eL=HIPS['eL'])],'16 18 20 30'),
 ('Out of my kitchen!',[P_(yaw=24,lean=4,eye='glare',brow=-1,mouth='shout',hR=(-.34,.56,.40),eR=(-.6,-.4,1),held=(spoonh,1,(-.8,.7,0),11),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=26,lean=16,eye='glare',brow=-1,mouth='shout',hR=(.90,-.10,.24),eR=(-.3,-.8,.8),held=(spoonh,1,(1,.45,0),11),hL=HIPS['hL'],eL=HIPS['eL'],fR=(.14,0,.2),fL=(-.10,0,.2))],'12 12'),
 ('Carries the pot',carry(CK,dict(hR=(.58,-.36,.26),hL=(.58,-.36,.26),eR=(-.4,-.6,.9),eL=(-.4,-.6,.9),held=(carrypot,)),22),'9 9 9 9'),
 ('Perfect',[P_(HIPS,yaw=60,hR=(.40,.02,-.28),eR=(-.1,-.9,.8),gR='fist',eye='shut',mouth='oh'),P_(HIPS,yaw=60,hR=(.66,.14,.28),eR=(-.3,-1,.6),gR='open',eye='happy',mouth='smile',hpitch=6)],'24 30')]+FEEL()
# ================================================================ MILKMAID 2: broad, forty, short dark curls under a straw hat, rose dress. Carries the milk on her head, and drinks some of it.
ROSED2=M('b25a70'); ROSEDD=M('83404f'); STRAW=M('c7a25a'); TANA=M('bd9a64')
STRAWD=M('9a7436')
def sunhat(F):
    S=F.S; h=F.b.hs; tip=-5; R=F.Rh@rz(tip); drum(S,F.P(-.9,4.6,0),R,5.6*h,7.6*h,7.0*h,STRAW,4); disc(F,4.3,13.2,12.8,.75,STRAW,tip=tip,x=-.6)
    for r in(11.4,): ring_h(F,4.85,r,r*.97,.45,STRAWD,tip=tip,x=-.6)
    ring_h(F,5.6,7.5,7.4,1.15,ROSEDD,tip=tip,x=-.9)
    for k in(-1,1): S.chain([F.P(-8.0,4.6,1.6*k),F.P(-10.2,2.6,2.6*k),F.P(-10.8,.4,3.2*k)],[.8*h,.9*h,.4*h],ROSEDD,.2)
def headpail(F):
    c=F.P(-1.2,18.6,0); pail(F,c,MILK,7.4,11.6)
def churn(F,x=19):
    S=F.S; c=G_(F,x,.5,0); drum(S,c,F.Rp,19,6.6,5.2,WOODL,3); [S.add(5,[*(c+V(0,y,0)),*F.Rp[:,0],*F.Rp[:,2],6.7-y*.07,.65,1.0],c+V(0,y,0),10,IRON) for y in(3.5,14.5)]; top=c+V(0,19.4,0); S.ell(top,F.Rp,(5.4,1.1,5.4),WOOD); h=(F.w[1]+F.w[-1])/2; S.cone(top,h+V(0,1.5,0),.95,.95,WOODL); S.cone(h+V(0,1.5,0)-F.Rp@V(0,0,3),h+V(0,1.5,0)+F.Rp@V(0,0,3),.9,.9,WOODL)
def cupm(F,h=1,tilt=0): mug_at_=None; w=F.w[h]+F.Rp@V(1.4,.6,0); R=F.Rp@rz(tilt); F.S.cone(w-R@V(0,2.0,0),w+R@V(0,2.0,0),2.3,2.5,STEEL); F.S.ell(w+R@V(0,2.6,0),R,(2.2,.8,2.2),MILK)
def stache(F):
    for k in(1,-1): F.S.chain([F.P(7.6,-3.2,.2*k),F.P(7.3,-3.3,2.0*k),F.P(6.6,-4.2,3.6*k)],[.9,1.0,.5],MILK,.2)
def butterpat(F): pass
MI2=who('milkmaid-2','Milkmaid 2','matron','rosy',h_curly(2.0,seed=9,vol=.88),'2a1c20',title='I only check it’s good',trunk=T_(ROSED2,(vneck(22,8,.75),CREAM)),seat=ROSED2,colour=(150,70,90),
  bodyx=dict(hip=34,tl=22,sw=9.4,ch=(7.0,8.0,9.0),be=(7.6,8.0,8.8),pz=9.0,limb=1.16,hs=1.10,hand=1.1,boot=1.05,bust=1.3,neck=5.6),
  legs=dict(kind='stocking',m=CREAM,shoe='boot',boot=LEA),arms=dict(kind='rolled',m=CREAM,cuff=ROSED2),hat=sunhat,face=dict(nose='small',fat=.8,blush=1,eye=(70,48,34),lash=1),
  extras=[skirt(C_(ROSED2,(lambda u,w:(w>.84)&(w<.91),CREAM)),L=.74,flare=7.0,fold=8,depth=.13),apron(C_(TANA,(lambda u,w:patch(u,w,.65,.55,.10,.09),M('9a7a4a')),(lambda u,w:w>.93,M('9a7a4a'))),L=.55,w=52,flare=6.0,fold=3,tie=CREAM)])
MI2['stand']=dict(HIPS); MI2['gait']=dict(step=.24,up=.08,sway=5,bob=.6,arm=.14,lean=0); MI2['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
ch_=lambda y,**k:P_(dict(yaw=34,lean=6,hR=(.60,y,-.20),hL=(.60,y,-.20),eR=(-.3,-.6,1),eL=(-.3,-.6,1),held=(churn,)),k)
MI2['rows']=[('Milk on her head',[P_(p,hR=HIPS['hR'],eR=HIPS['eR'],held=(headpail,),lean=0,hpitch=0) for p in walk(36,MI2)],'9 9 9 9'),
 ('Churns the butter',[ch_(-.04,bob=1,mouth='flat'),ch_(-.34,bob=-2,lean=12,mouth='smile',eye='shut'),ch_(-.20,mouth='talk')],'10 10 10'),
 ('Calls the cows',[P_(yaw=52,lean=8,hpitch=6,mouth='shout',eye='shut',brow=2,hR=(.38,.06,-.18),eR=(-.1,-.9,.8),hL=(.38,.06,-.18),eL=(-.1,-.9,.8),gR='open',gL='open'),P_(yaw=52,lean=-4,hpitch=10,mouth='oh',hR=(.38,.06,-.18),eR=(-.1,-.9,.8),hL=(.38,.06,-.18),eL=(-.1,-.9,.8),gR='open',gL='open')],'30 30'),
 ('Has a taste',[P_(yaw=58,hR=(.48,-.30,.02),eR=(-.3,-1,.6),held=(cupm,),hL=HIPS['hL'],eL=HIPS['eL'],eye='side',brow=2,mouth='smirk'),P_(yaw=58,hR=(.46,-.02,-.18),eR=(-.1,-1,.6),held=(cupm,1,50),hL=HIPS['hL'],eL=HIPS['eL'],eye='shut',mouth='flat',hpitch=10),P_(yaw=64,hR=(.48,-.34,.04),eR=(-.3,-1,.6),held=[(cupm,),(stache,)],hL=HIPS['hL'],eL=HIPS['eL'],eye='happy',mouth='grin',htilt=6),P_(yaw=64,hR=(.38,.02,-.30),eR=(-.1,-1,.7),gR='open',hL=HIPS['hL'],eL=HIPS['eL'],eye='shut',mouth='smile')],'30 20 50 16'),
 ('On her head, hands free',[P_(REST,yaw=62,hR=(.62,-.06,.40),hL=(.62,-.06,.40),eR=(-.3,-1,.5),eL=(-.3,-1,.5),gR='palm',gL='palm',held=(headpail,),mouth='grin',eye='happy')],'60')]+FEEL()
for k,v in {'dock-worker-2':'the hook on her belt is small at this size','maid-2':'the dust on her finger is just a grey dot','cook-2':'the salt is hard to see on a pale background','milkmaid-2':'the milk moustache is only a few pale pixels'}.items(): CAST[k]['rough']=v
