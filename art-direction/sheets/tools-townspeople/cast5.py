"""Two children of the story: Fennimore (eleven, and the staff he borrowed) and Mirabel (six, and the puddle)."""
from cast4 import *
CAST={}
# the staff follows Zenobia's sheet (tools-heroes/zen.py): pale wood, bronze window ring, amber light, two bells, blue ribbon
PWOOD=Mat('2c1c17 4d3525 74553a 9a7a55 bfa27b'); BRONZ=Mat('15302b 23504a 3a786a 65a58b a6d3ae',gloss=.25,gain=.85); AMBR=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.2,gloss=.3); CORD=Mat('24436b 3b6a9a 6a9cc4',bias=.1); CORDB=Mat('1f3a66 2f5f9a 4a86c4 7fb4de',bias=.1)
def fstaff(F,h=1,d=(0,1,0),back=None,L=88,dim=0):
    S=F.S; w=F.w[h]; d=nrm(F.Rp@A(*d)); back=(w[1]-1)/max(.3,d[1]) if back is None else back; q=nrm(VIEWI@V(0,0,1)*.8+F.Rp@V(.5,0,0)); X=nrm(np.cross(d,q)); Z=np.cross(X,d); R=np.array([X,d,Z]).T
    bot=w-d*back; top=w+d*(L-back-13); P=lambda *v_:top+R@A(*v_); S.chain([bot,w+X*.5,top],[1.2,1.3,1.4],PWOOD,.6); S.cone(bot,bot+d*2.6,1.6,1.5,BRASS)
    for t in(2.5,6.0): S.cone(top-d*t,top-d*(t-1.2),2.1,2.1,BRONZ)
    S.cone(P(0,0,0),P(0,2,0),2.3,1.6,BRONZ); S.ring(P(0,9,0),R,7.2,1.15,BRONZ); S.cone(P(0,15.8,0),P(0,20,0),1.5,.4,BRONZ); S.ell(P(0,17,0),R,(1.9,1.2,1.9),BRASS); S.ell(P(0,9,0),R,(3.0,3.6,2.4),AMBR if not dim else BRONZ); S.cone(P(0,2,0),P(0,5.6,0),1.0,.7,BRASS); S.cone(P(0,12.6,0),P(0,15.4,0),.7,1.0,BRASS)
    for s in(1,-1): a=P(7.4*s,8.2,0); b=a-V(0,3.4,0); S.ell(a,R,(1.3,1.3,1.3),BRASS); S.cone(a,b,.4,.4,BRASS); S.cone(b+V(0,.8,0),b-V(0,1.6,0),1.1,2.0,BRASS)
    p=P(0,-1.5,0); wd=A(*F.p.wind); S.ell(p,np.eye(3),(2.2,1.7,2.2),CORD); [S.chain([p,p+V(0,-3.4,0)+wd*.3+X*(1.2*k),p+V(0,-7.5,0)+wd*.8+X*(2.0*k),p+V(0,-11-1.5*k,0)+wd*1.3+X*(1.2*k)],[.8,1.0,1.1,1.2],CORD,.2) for k in(1,-1)]
def h_queue(tie,b='part',L=8.5,at=(-7.6,-2.2)):
    """old-fashioned: combed back and tied low with a ribbon bow"""
    def go(F):
        cap(F,1.01); swept(F,at,5.2); bangs(F,b); S=F.S
        for z in(-1.0,1.0): lock(F,(at[0]-.8,at[1]-.8,z),(-.55,-.85,z*.10),L,2.1,.9,n=5)
        c=V(at[0]-1.6,at[1]-.4,0); S.ell(F.P(*c),F.Rh,V(1.5,1.9,1.9)*F.b.hs,tie)
        for k in(1,-1): S.ell(F.P(*(c+V(-.4,1.0,3.4*k))),F.Rh@rx(24*k),V(1.3,2.0,3.0)*F.b.hs,tie); S.chain([F.P(*c),F.P(*(c+V(-1.4,-3.4,2.0*k))),F.P(*(c+V(-1.6,-7.0,2.8*k)))],[.8,1.1,1.2],tie,.2)
    return go
# ================================================================ FENNIMORE
FENC=M('4f7a80'); FENCD=M('335358'); HONEY='c08a3e'; BREE=M('5c4638')
def cards(F,h=-1,n=5):
    w=F.w[h]; q,u,v=facing(); back=Mat('27405e 37597d 4c78a0 6a97ba 9cc0d6',bias=.1); 
    for i in range(n): a=math.radians(20-(i-(n-1)/2)*17); X=u*math.cos(a-math.pi/2+.0)+v*math.sin(a-math.pi/2); Y=u*math.cos(a+math.pi/2-math.radians(20)+math.radians(0))*0+(u*math.sin(math.radians((i-(n-1)/2)*15))+v*math.cos(math.radians((i-(n-1)/2)*15))); X=np.cross(Y,q); c=w+Y*6.4+q*(1.2+.35*i); F.S.box(c,frame(X,Y),(2.6,3.9,.25),.3,CREAM); F.S.box(c+q*.25,frame(X,Y),(1.8,3.0,.25),.2,back)
def onecard(F,h=1): w=F.w[h]; q,u,v=facing(); Y=nrm(u*.3+v); X=np.cross(Y,q); c=w+Y*4.6+q*1.5; F.S.box(c,frame(X,Y),(2.6,3.9,.25),.3,CREAM); F.S.box(c+q*.25,frame(X,Y),(.9,.9,.2),.2,RED)
def motes(F,k=0):
    r=np.random.default_rng(4)
    for i in range(9): a=i*2.4; q=F.C(0,0,0)+F.Rp@V(math.cos(a)*(11+3*(i%3)),0,math.sin(a)*(13+3*(i%2)))+V(0,-8+((i*7+k*7)%44),0); F.S.ell(q,F.Rp,V(1,1,1)*(1.35-.02*((i*7+k*7)%44)),AMBR)
def sword(F):
    S=F.S; a,b=F.w[1],F.w[-1]; c=(a+b)/2+F.Rp@V(1.6,2.2,0); D=nrm(F.Rp@V(.15,.10,-1)); X=nrm(np.cross(V(0,1,0),D)); R=frame(D,V(0,1,0)); S.plate(c+D*5.5,R,[(-6,-1.7),(8,-1.7),(10.5,-.4),(9.2,.5),(11.6,1.7),(-6,1.7)],.45,.3,STEEL); S.cone(c-D*1.2-V(0,3.6,0),c-D*1.2+V(0,3.6,0),1.0,1.0,BRASS); S.cone(c-D*2,c-D*8,1.15,1.05,LEAD); S.ell(c-D*8.8,F.Rp,(1.6,1.6,1.6),BRASS)
CAKE=Mat('9c6f4a c79a6a e8c696 f8e4bc fff6de',bias=.1)
def cake(F,lit=12,smoke=0):
    S=F.S; x=22; drum(S,G_(F,x,.5,0),F.Rp,21,8.2,8.6,WOOD); S.ell(G_(F,x,22.6,0),F.Rp,(10.0,.8,10.0),WHITE); R=F.Rp@rx(7)@rz(-5); c=G_(F,x,23,0); drum(S,c,R,7,8.0,7.8,CAKE); drum(S,c+R[:,1]*7,R,3,8.2,7.8,PINKR); 
    for i in range(12): a=i*math.pi/6+.2; r=5.9 if i%2 else 3.6; q=c+R@V(math.cos(a)*r,10.2,math.sin(a)*r); S.cone(q,q+V(0,3.6,0),.62,.55,(WHITE,CORD)[i%2]); (flame(S,q+V(0,3.8,0),.55) if (i<lit) else None)
    if smoke: [S.ell(c+V(0,17+4*i,0)+F.Rp@V(1.5+2*i,0,math.sin(i)*2),F.Rp,V(1,1,1)*(1.2+.4*i),SNOW) for i in range(3)]
def breath(F): [F.S.ell(F.P(11.5+3.2*i,-3.2+1.2*i,.6*i),F.Rp,V(1.7,1.2,1.4)*(1+.35*i),SNOW) for i in range(2)]
CAST['fennimore']=person('Fennimore','child','fair',h_queue(CORDB),HONEY,title='technically the oldest one here',trunk=T_(FENC,(lambda x,y,z:(x>0)&(np.abs(z)<2.9),CREAM)),seat=BREE,colour=(48,92,100),bodyx=dict(hip=25.5,tl=15.4,sw=5.7,ua=9.0,fa=8.7),
  legs=dict(kind='stocking',m=WHITE,shoe='shoe',boot=LEAD),arms=dict(kind='long',wide=1,cuff=CREAM),face=dict(nose='button',eye=(66,110,150),blush=1,ez=3.0,ear=1.1),base=dict(brow=2,mouth='smile'),
  extras=[coat(C_(FENC,(lambda u,w:w>.92,FENCD),(lambda u,w:(u<.03)|(u>.97),FENCD)),L=.60,open_=36,flare=4.6,fold=5),collar(FENCD),cravat(WHITE),lambda F:F.S.ell(F.C(F.b.ch[0]*1.12,F.b.tl*.86,0),F.Rc,(.9,1.2,1.1),AMBR),lambda F:[F.S.box(F.an[k]+(ry(-F.p.yaw)@V(5.6,1.2,0))*V(1,1,1)*.7,F.Rp,(1.0,1.0,1.2),.3,BRASS) for k in(1,-1)]])
FE=CAST['fennimore']; FE['stand']=dict(FOLDED,htilt=3); FE['gait']=dict(step=.28,up=.14,bob=1.1,arm=.32)
sp=dict(hR=(.52,-.16,.34),eR=(-.5,-.7,.7),held=(fstaff,)); side=dict(sp,hR=(.86,-.18,.30))
hold=lambda q,**k:P_(dict(yaw=18,lean=13+q,bob=-3,hpitch=2,brow=-1,eye='open',mouth='flat',hR=(.94,.10,.16),hL=(.94,.16,.10),eR=(-.2,-.8,1),eL=(-.2,-.8,1),gR='open',gL='open',fR=(-.40,0,.16),fL=(.22,0,.16)),k)
hug=dict(hR=(.40,-.10,-.52),hL=(.38,-.20,-.52),eR=(.1,-1,.8),eL=(.1,-1,.8))
FE['rows']=[('With the staff, down',[P_(p,sp) for p in stand(90,FE)],'44 44 6'),('With the staff, side',[P_(p,side) for p in stand(12,FE)],'44 44 6'),('With the staff, walk',[P_(p,side,hR=(.86+(.08,.02,-.04,.02)[i],-.18+(0,.04,0,0)[i],.30)) for i,p in enumerate(walk(12,FE))],'8 8 8 8'),
 ('Holds the door',[hold(0),hold(2,eye='shut',brow=1),hold(1)],'20 14 20'),
 ('Lets go',[hold(-4,brow=2,held=(motes,0)),P_(yaw=40,hpitch=6,eye='open',brow=2,mouth='oh',hR=(.60,-.30,.30),hL=(.60,-.30,.30),gR='palm',gL='palm',held=(motes,2)),P_(yaw=62,hpitch=10,eye='shut',mouth='smile',hR=(.20,-.76,.34),hL=(.20,-.76,.34),gR='palm',gL='palm',held=(motes,4))],'24 24 60'),
 ('Plays cards',[P_(yaw=62,eye='open',hpitch=-6,hL=(.50,-.36,-.02),eL=(-.4,-.8,.8),hR=(.36,-.60,-.10),eR=(-.5,-.4,1),held=(cards,)),P_(yaw=62,eye='side',brow=2,mouth='smirk',hL=(.44,-.24,-.12),eL=(-.4,-.8,.8),hR=(.36,-.60,-.10),eR=(-.5,-.4,1),held=(cards,)),P_(yaw=62,mouth='grin',hL=(.44,-.36,-.02),eL=(-.4,-.8,.8),hR=(.66,-.02,.30),eR=(-.3,-1,.6),held=[(cards,-1,4),(onecard,1)])],'40 40 30'),
 ('Counts',[P_(yaw=62,hpitch=-8,hL=(.50,-.22,-.06),eL=(-.3,-1,.7),gL='open',hR=(.52,-.10,-.24),eR=(-.2,-1,.7),gR='point',mouth='talk'),P_(yaw=62,hpitch=8,eye='side',brow=2,mouth='flat',hL=(.50,-.22,-.06),eL=(-.3,-1,.7),gL='open',hR=(.52,-.20,.02),eR=(-.2,-1,.7),gR='point')],'20 40'),
 ('I’m actually cold!',[P_(hug,yaw=62,eye='happy',mouth='laugh',lean=3,shift=(-.6,0),held=(breath,)),P_(hug,yaw=62,eye='happy',mouth='laugh',lean=3,shift=(.6,0),bob=.6)],'5 5'),
 ('Carries the sword',carry(FE,dict(hR=(.50,-.50,.04),hL=(.50,-.50,.04),eR=(-.6,-.3,.8),eL=(-.6,-.3,.8),held=(sword,)),30),'9 9 9 9'),
 ('Twelve candles',[P_(yaw=40,mouth='smile',blush=1,hR=BEHIND['hR'],eR=BEHIND['eR'],hL=BEHIND['hL'],eL=BEHIND['eL'],held=(cake,12)),P_(yaw=40,lean=20,hpitch=6,eye='shut',mouth='oh',blush=1,hR=BEHIND['hR'],eR=BEHIND['eR'],hL=BEHIND['hL'],eL=BEHIND['eL'],held=(cake,12)),P_(yaw=40,brow=2,mouth='oh',eye='wide',hR=(.30,-.60,.24),hL=(.30,-.60,.24),held=(cake,1,1))],'50 14 50'),
 ('Run',RUN(14),'6 6 6 6')]+FEEL()+[('Bright red',[P_(REST,FOLDED,yaw=68,htilt=6,hpitch=-6,eye='side',mouth='smile',blush=1)],'60')]
# ================================================================ MIRABEL
MARI=M('d8913a'); MARID=M('a8642a'); PUDD=M('5f93a5',gloss=.35)
def bow_(m,at=(-1.0,8.6,3.4),k=1.0):
    def go(F): S=F.S; c=V(*at); S.ell(F.P(*c),F.Rh,(1.4*k,1.4*k,1.4*k),m); [S.ell(F.P(*(c+V(-.4,1.0,3.0*s*k))),F.Rh@rx(28*s),(1.4*k,2.2*k,2.7*k),m) for s in(1,-1)]
    return go
def lane_puddle(F,sp=0): S=F.S; S.ell(G_(F,7,.5,0),F.Rp,(15,.7,12),PUDD); S.ell(G_(F,4,.9,-2),F.Rp,(6,.5,3.5),SUDS); ([S.ell(G_(F,7+math.cos(i*.78)*(13+2*(i%2)),(5+6*(i%3))*sp,math.sin(i*.78)*(11+2*(i%2))),F.Rp,V(1.3,1.9,1.3)*(1.1-.2*(i%2)),PUDD) for i in range(8)] if sp else None)
def note(F,k=0): q,u,v=facing(); c=F.P(6,2,0)+u*(11+3*k)+v*(1+4*k); F.S.ell(c,frame(u,v),(2.5,2.0,1.0),NAVYS); F.S.cone(c+u*2.0,c+u*2.0+v*9,.75,.75,NAVYS); F.S.cone(c+u*2.0+v*9,c+u*5.6+v*6.2,1.1,.7,NAVYS)
CAST['mirabel']=person('Mirabel','small','fair',h_bob(6.4,'fringe',flip=.55),'a87238',title='Papa! Did you SEE?',trunk=T_(MARI,(lambda x,y,z:y>9.4,WHITE)),seat=MARI,colour=(160,92,30),bodyx=dict(boot=.74),
  legs=dict(kind='stocking',m=M('b8403a'),shoe='shoe',boot=LEAD,sock=WHITE),arms=dict(kind='puff',m=WHITE,cuff=MARI),hat=bow_(RED,k=1.15),face=dict(nose='button',eye=(66,80,130),blush=1,lash=1,ez=3.0,gap=1),base=dict(brow=2,mouth='smile'),
  extras=[skirt(C_(MARI,(lambda u,w:(w>.80)&(w<.88),WHITE),(lambda u,w:w>.95,MARID)),L=.60,flare=5.6,fold=7,depth=.12),lambda F:[F.S.cone(F.C(F.b.ch[0]*.95,F.b.tl*.98,3.0*k),F.C(F.b.ch[0]*.96,F.b.tl*.30,2.6*k),.9,.9,MARI) for k in(1,-1)],belt(MARID,2.6,.8,knot=True)])
MI2=CAST['mirabel']; MI2['stand']=dict(BEHIND,htilt=-4); MI2['gait']=dict(step=.34,up=.22,bob=1.6,arm=.46)
air=dict(yaw=30,bob=20,mouth='laugh',eye='happy',lean=6,fR=(.66,1.24,.12),fL=(-.66,1.10,.12),pR=12,pL=-42,hR=(-.15,.34,.86),hL=(.20,.44,.80),eR=(0,-.3,1),eL=(0,-.3,1),gR='open',gL='open',wind=(-2,5.5,0),flare=1.25)
MI2['rows']=[('In the air for ten years',[P_(air,held=(lane_puddle,0))],'600'),
 ('She comes down',[P_(air,bob=9,fR=(.42,.52,.12),fL=(-.24,.56,.12),pR=0,pL=-24,wind=(0,8,0),held=(lane_puddle,0)),P_(yaw=40,bob=-5,lean=10,mouth='laugh',eye='shut',fR=(.12,0,.2),fL=(.05,0,.2),hR=(.05,.05,.86),hL=(.05,.05,.86),eR=(0,-.3,1),eL=(0,-.3,1),gR='open',gL='open',wind=(0,5,0),held=(lane_puddle,1)),P_(yaw=48,mouth='grin',fR=(.06,0,.2),fL=(.06,0,.2),hR=(.05,-.56,.60),hL=(.05,-.56,.60),gR='open',gL='open',held=(lane_puddle,0))],'6 8 40'),
 ('Did you SEE?',[P_(yaw=58,mouth='shout',eye='wide',brow=2,hpitch=12,hR=(.30,.40,.70),hL=(.30,.40,.70),eR=(0,-.4,1),eL=(0,-.4,1),gR='open',gL='open'),P_(yaw=58,mouth='laugh',eye='happy',hpitch=12,bob=3,fR=(.0,.12,.17),fL=(.0,.12,.17),hR=(.24,.60,.56),hL=(.24,.60,.56),eR=(0,-.4,1),eL=(0,-.4,1),gR='open',gL='open')],'8 8'),
 ('You’ve gone OLD',[P_(yaw=34,hpitch=18,mouth='oh',eye='wide',brow=2,hL=(.74,.44,.10),eL=(-.2,-1,.4),gL='point',hR=(.02,-.80,.24)),P_(yaw=34,hpitch=18,htilt=8,mouth='grin',hL=BEHIND['hL'],eL=BEHIND['eL'],hR=BEHIND['hR'],eR=BEHIND['eR'])],'40 40'),
 ('It doesn’t come out',[P_(yaw=60,eye='shut',brow=-1,mouth='oh',blush=1,lean=6,hR=(-.05,-.70,.40),hL=(-.05,-.70,.40),eR=(-.6,0,1),eL=(-.6,0,1)),P_(yaw=60,eye='open',brow=3,mouth='flat',blush=1,lean=0,hR=(-.05,-.70,.40),hL=(-.05,-.70,.40),eR=(-.6,0,1),eL=(-.6,0,1))],'20 30'),
 ('I DID it!',[P_(yaw=54,eye='open',mouth='oh',brow=2,hpitch=6,hR=(.10,-.70,.36),hL=(.10,-.70,.36),held=(breath,)),P_(yaw=54,eye='happy',mouth='laugh',bob=6,fR=(.10,.36,.2),fL=(-.05,.30,.2),hR=(.05,.80,.50),hL=(.05,.80,.50),eR=(0,0,1),eL=(0,0,1),wind=(0,3,0)),P_(yaw=54,eye='happy',mouth='laugh',bob=-2,hR=(.20,.30,.76),hL=(.20,.30,.76),eR=(0,-.3,1),eL=(0,-.3,1))],'24 8 8'),
 ('Come ON!',[P_(p,hyaw=58,mouth='shout',hR=(-.50,.40,.30),eR=(-.4,-.4,1),gR='open') for p in RUN(14)],'6 6 6 6'),
 ('Cough',[P_(yaw=60,lean=10,hpitch=-12,eye='shut',mouth='oh',hR=(.40,.06,-.34),eR=(-.1,-.8,1),hL=(.26,-.60,-.20)),P_(yaw=60,lean=4,hpitch=-4,eye='open',mouth='flat',hR=(.42,-.10,-.26),eR=(-.1,-.8,1),hL=(.26,-.60,-.20))],'7 10'),
 ('Reaches up for a hug',[P_(yaw=30,hpitch=20,mouth='smile',eye='happy',hR=(.66,.40,.66),hL=(.66,.46,.50),eR=(-.2,-.8,1),eL=(-.2,-.8,1),gR='open',gL='open',fR=(.05,.05,.14),fL=(.05,.05,.14),pR=-22,pL=-22,bob=1.6)],'60'),
 ('Swings her legs',[P_(yaw=52,bob=5,fR=(.74,.50+a,.2),fL=(.74,.50-a,.2),kR=(.6,1,.2),kL=(.6,1,.2),pR=20*a*4,pL=-20*a*4,hR=(.04,-.78,.30),hL=(.04,-.78,.30),mouth='smile',htilt=4*a*5,held=(chair,18,18,-1)) for a in(.20,0,-.20,0)],'10 6 10 6')]+FEEL()+[('Shy',[P_(REST,yaw=70,htilt=8,hpitch=-8,eye='side',mouth='smile',blush=1,hR=BEHIND['hR'],eR=BEHIND['eR'],hL=BEHIND['hL'],eL=BEHIND['eL'])],'50')]
FE['rough']='From the side the staff hides one bell.'; MI2['rough']='Her hair could lift more in the jump.'
