"""Second versions of common townspeople, part 1: innkeeper, baker, smith, fisher.
Same trade, somebody else entirely: another face, build, age, skin, hair, clothes, and one habit of their own."""
import sys; sys.path[:0]=['scratch/w/folk','scratch/w/second']
from cast4 import *
CAST={}
def who(key,name,*a,**k): CAST[key]=person(name,*a,folder=key,**k); return CAST[key]
# ---------------------------------------------------------------- shared small things
def drape(F,z,m,w=3.4,front=9,back=11,off=1.2):
    """a cloth over one shoulder: front hem, over the top, down the back"""
    b=F.b; t=b.tl; cx=b.ch[0]; P=[(cx+off+.6,t-front),(cx+off+.2,t-front*.45),(cx*.55,t+2.2),(-.4,t+4.6*b.limb**.5),(-cx*.75,t+2.0),(-cx-off,t-back*.5),(-cx-off-.6,t-back)]
    G=np.zeros((len(P),4,3))
    for i,(x,y) in enumerate(P):
        for j in range(4): G[i,j]=F.C(x+.25*math.sin(j*2.2),y,z+(j/3-.5)*2*w*np.sign(z))
    F.S.cloth(G,.6,m,.5)
def bowtie(m):
    def go(F): b=F.b; q=F.C(b.ch[0]*.98,b.tl*.98,0); F.S.ell(q,F.Rc,(1.2,1.3,1.3),m); [F.S.ell(q+F.Rc@V(-.3,0,2.7*k),F.Rc@rx(18*k),(1.0,1.9,2.2),m) for k in(1,-1)]
    return go
def neckerchief(m,side=1):
    def go(F):
        b,S=F.b,F.S; o=F.nb+F.Rc@V(.5,.2,0); g=S.grp(); S.add(5,[*o,*F.Rc[:,0],*F.Rc[:,2],4.5*b.hs*.9,1.5,1.0],o,8,m); q=o+F.Rc@V(4.6,-1.4,.6*side); S.ell(q,F.Rc,(1.2,1.2,1.3),m)
        for k in(1,-1): S.chain([q,q+F.Rc@V(.5,-2.6,1.7*k),q+F.Rc@V(.2,-5.0,2.6*k)],[.8,1.4,.4],m,.3)
    return go
def steam(F,at,n=3,k=1.0):
    r=np.random.default_rng(n); [F.S.ell(at+V(0,4.6*i*k,0)+F.Rp@V(2.2*math.sin(i*1.7+n),0,2.0*math.cos(i*2.1+n)),F.Rp,V(1,1,1)*(2.5+.5*i)*k*(1-.10*i),STEAM) for i in range(n)]
STEAM=Mat('b9bcc0 d6d6d2 ecebe2 fbf8ec ffffff',bias=.25)
def mir(p):
    """swap left and right"""
    q=dict(p)
    for a in('h','e','f','t','p','k','w','g'):
        r,l=p.get(a+'R'),p.get(a+'L')
        for n,v in((a+'R',l),(a+'L',r)): q.pop(n,None); (q.__setitem__(n,v) if v is not None else None)
    return q
# ================================================================ INNKEEPER 2: a round bald man with side whiskers, check waistcoat, slate apron, a towel on his shoulder. He polishes mugs. All of them. Always.
CHK=M('b88434'); CHKD=M('6e4424'); SLT=M('4a6478'); SLTD=M('33485a'); ASH=Mat('4d484c 7d7674 aca39b d3c9ba efe6d4',bias=.05); REDT=M('a83a34')
TOWL=C_(WHITE,(lambda u,w:((w>.05)&(w<.10))|((w>.13)&(w<.17))|((w>.87)&(w<.92))|((w>.95)),REDT))
def bell(F,h=1,sw=0):
    w=F.w[h]; D=nrm(V(0,1,0)+F.Rp@V(sw,0,0)); S=F.S; S.cone(w-D*2,w+D*4,1.0,1.0,WOOD); t=w+D*4.5; S.ell(t+D*1.0,F.Rp,(2.4,2.2,2.4),BRASS); S.cone(t+D*1.5,t+D*6.0,2.3,3.9,BRASS); S.ell(t+D*7.0,F.Rp,(1.2,1.2,1.2),IRON)
def candle(F,h=-1):
    w=F.w[h]; S=F.S; c=w+V(0,1.6,0)+F.Rp@V(1,0,0); S.ell(c,F.Rp,(4.0,.9,4.0),BRASS); S.ring(c+F.Rp@V(-4.2,.2,0),frame(F.Rp@V(1,0,0),V(0,1,0)),1.5,.5,BRASS); S.cone(c,c+V(0,7,0),1.4,1.3,WHITE); flame(S,c+V(0,8.2,0),.95)
def keg(F,x=21,flow=0):
    S=F.S; r=9.5; c=G_(F,x+3,23,0); ax=F.Rp@V(1,0,0); R=frame(F.Rp@V(0,0,1),ax)
    for k in(1,-1): S.cone(G_(F,x-4,13.5,7*k),G_(F,x-6,1,8.5*k),1.3,1.2,WOOD); S.cone(G_(F,x+12,13.5,7*k),G_(F,x+14,1,8.5*k),1.3,1.2,WOOD); S.box(G_(F,x+4,14,6*k),F.Rp,(10,1.2,1.2),.4,WOOD)
    a=c-ax*8; drum(S,a,R,8,r*.84,r,WOODL,2); drum(S,c,R,8,r,r*.84,WOODL,2); [S.ring(c+ax*t,frame(F.Rp@V(0,0,1),V(0,1,0)),r*(.90 if abs(t)>5 else .98),.75,IRON) for t in(-6.6,-2.8,2.8,6.6)]
    q=a-ax*1.0-V(0,5.4,0); S.cone(q+ax*1,q-ax*3.6,1.1,1.1,BRASS); S.cone(q-ax*3,q-ax*3-V(0,2.2,0),1.0,.9,BRASS); S.cone(q-ax*2.4,q-ax*2.4+V(0,2.8,0),.8,1.1,WOOD)
    if flow: t=F.w[1]+F.Rp@V(1.6,3.5,0); e=q-ax*3-V(0,2.6,0); S.cone(e,V(e[0],max(t[1]-1,3),e[2]),.8,.8,HOT)
def counter(F,x=16,H=36,mugs=1):
    S=F.S; S.box(G_(F,x,H,0),F.Rp,(6.6,1.4,17),.6,WOODL); S.box(G_(F,x+1,H*.5-.5,0),F.Rp,(4.6,H*.5-1.4,15.4),.5,WOOD)
    if mugs: q=G_(F,x-.4,H+1,-12.0); S.cone(q,q+V(0,4.4,0),2.2,2.2,STEEL); S.ell(q+V(0,5.0,0),F.Rp,(2.2,1.0,2.2),WHITE)
I2=who('innkeeper-2','Innkeeper 2','stout','brown',h_fringe(L=5.0),'8d8480',title='go on, I’m listening',trunk=T_(CHK,(lambda x,y,z:(((z+20)%4.2)<1.1)|(((y+20)%4.6)<1.1),CHKD),(vneck(21.5,9,.62),CREAM)),seat=UMB,colour=(140,88,34),hairm=ASH,browm=ASH,
  bodyx=dict(hip=34.5,tl=22.5,be=(9.8,8.8,10.2),ch=(7.2,8,9.2)),legs=dict(m=UMB,shoe='shoe',boot=LEAD,sock=CREAM),arms=dict(kind='rolled',m=CREAM,cuff=REDT),beard=muttons(ASH),face=dict(nose='broad',fat=.9,eye=(60,40,30),thick=1,ear=1.2,chin=.8),
  extras=[apron(C_(SLT,(lambda u,w:w>.93,SLTD),(lambda u,w:patch(u,w,.62,.55,.10,.10),SLTD)),L=.68,w=64,flare=3.6,tie=CREAM,depth=.03),bowtie(REDT),lambda F:drape(F,-6.2,TOWL,2.9) if not F.p.get('nowel') else None])
I2['stand']=dict(BEHIND,lean=-3); I2['gait']=dict(step=.23,up=.09,sway=5,bob=1.2,arm=.24); I2['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def polish(F,a=0):
    m=F.w[-1]+F.Rp@V(2.2,1.8,0); S=F.S; S.cone(m-V(0,2.6,0),m+V(0,2.8,0),2.6,2.7,STEEL); S.ring(m+F.Rp@V(0,0,-3.4),frame(F.Rp[:,2],V(0,1,0)),1.7,.55,STEEL); w=F.w[1]; S.chain([w+F.Rp@V(1,0,-1),w+F.Rp@V(1.6,-3.4,-.4),w+F.Rp@V(1.2,-7.0,.4)],[2.1,2.1,1.6],WHITE,.6)
pl2=lambda a,**k:P_(dict(yaw=62,hpitch=-9,nowel=1,hL=(.54,-.40,-.10),eL=(-.5,-.6,.8),hR=(.60+.07*math.cos(a),-.30+.08*math.sin(a),-.16),eR=(-.4,-.7,.9),held=(polish,a)),k)
bl_=lambda hR,sw,**k:P_(dict(yaw=60,hR=hR,eR=(-.2,-.6,.9),held=(bell,1,sw),hL=HIPS['hL'],eL=HIPS['eL'],mouth='shout'),k)
lc=lambda **k:P_(dict(yaw=42,lean=12,bob=-1.5,hR=(.60,-.32,-.12),eR=(.2,-1,.5),hL=(.62,-.36,.06),eL=(.2,-1,.4),fR=(-.10,0,.14),fL=(.06,0,.16),held=(counter,)),k)
I2['rows']=[('Polishes a mug',[pl2(0),pl2(2.1),pl2(4.2,mouth='smile')],'9 9 9'),('Holds it to the light',[P_(yaw=58,nowel=1,hpitch=9,eye='side',brow=3,mouth='flat',hL=(.62,.20,.18),eL=(-.3,-1,.5),hR=(.40,-.46,-.10),eR=(-.4,-.6,.9),held=(polish,)),P_(yaw=58,nowel=1,hpitch=-6,eye='shut',brow=2,mouth='frown',hL=(.54,-.40,-.10),eL=(-.5,-.6,.8),hR=(.60,-.30,-.16),eR=(-.4,-.7,.9),held=(polish,))],'50 30'),
 ('Go on, I’m listening',[lc(mouth='flat',brow=2),lc(hpitch=-8,eye='shut',mouth='smile',brow=2),lc(htilt=8,brow=1,eye='sad',mouth='flat')],'50 24 50'),
 ('Fills from the barrel',[P_(yaw=30,lean=22,bob=-8,hpitch=2,fR=(-.12,0,.20),fL=(.16,0,.18),hR=(.42,-.78,-.12),eR=(-.6,0,.8),hL=(.66,-.36,.02),eL=(-.4,-.6,.8),held=[(keg,21,1),(mug,1,STEEL)]),P_(yaw=30,lean=22,bob=-8,hpitch=8,mouth='smile',hyaw=-14,fR=(-.12,0,.20),fL=(.16,0,.18),hR=(.42,-.78,-.12),eR=(-.6,0,.8),hL=(.66,-.36,.02),eL=(-.4,-.6,.8),held=[(keg,21,1),(mug,1,STEEL)])],'30 30'),
 ('Lights you up the stairs',carry(I2,dict(hL=(.60,-.06,.30),eL=(-.3,-1,.5),held=(candle,-1)),24),'10 10 10 10'),
 ('Last orders!',[bl_((.30,.40,.30),-.5,lean=-3,hpitch=6),bl_((.42,.30,.30),.9,lean=2,hpitch=3)],'8 8')]+FEEL()+[('Stern',[P_(REST,CROSSED,yaw=60,eye='glare',brow=3,mouth='flat')],'50')]
# ================================================================ BAKER 2: a long thin young man, low white cap on curls, striped shirt, linen apron to the shins. He taps every loaf and listens to it.
PBL=M('6f93b8'); LIN=M('d2b98c'); LIND=M('a88d62'); TANG=M('d8702c')
def pillbox(m,band=None):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(8); o=F.P(-2.0,6.2,0); drum(S,o,R,4.6*h,6.5*h,6.9*h,m,2); S.ell(o+R[:,1]*4.4*h,R,V(6.7,1.7,6.7)*h,m)
        if band: S.add(5,[*(o+R[:,1]*.5*h),*R[:,0],*R[:,2],6.7*h,1.0*h,1.0],o,9*h,band)
    return go
def loaf(S,q,F,k=1.0,turn=0): bread(S,q,F.Rp@V(math.sin(turn),0,math.cos(turn)),9*k)
def peel(F,x=0,n=2,y=0):
    """the long wooden shovel for an oven: runs through both hands"""
    S=F.S; a,b=F.w[1],F.w[-1]; D=nrm(b-a); D=nrm(V(D[0],D[1],D[2])); e=b+D*26; S.cone(a-D*13,e,1.0,1.0,WOODL); R=frame(D,V(0,1,0)); c=e+D*8; S.box(c,R,(8.6,.6,6.4),.5,WOODL); S.cone(e-D*2,e+D*3,1.4,2.4,WOODL)
    for i in range(n): S.ell(c+D*(-3.4+7.0*i)+V(0,2.4,0),R,(3.3,2.7,5.0),CRUST); [S.cone(c+D*(-3.4+7.0*i+s)+V(0,5.0,0)+R[:,2]*-1.6,c+D*(-3.4+7.0*i+s)+V(0,5.0,0)+R[:,2]*1.6,.45,.45,CREAM) for s in(-1.0,1.0)]
def headboard(F,n=6):
    S=F.S; c=F.P(-1.4,12.4,0); S.box(c,F.Rp,(16,.9,6.0),.5,WOOD)
    for i in range(n): q=c+F.Rp@V(-12.5+5.0*i,2.8,0); S.ell(q,F.Rp,(2.9,2.6,5.0),CRUST); S.cone(q+V(0,2.5,0)+F.Rp@V(-.8,0,-1.4),q+V(0,2.5,0)+F.Rp@V(.8,0,1.4),.45,.45,CREAM)
def buns(F,ph):
    a,b=F.w[1],F.w[-1]; u=(b-a)
    for i in range(3):
        t=(ph+i/3)%1; 
        if t<.62: s=t/.62; q=a+u*s+V(0,4+44*4*s*(1-s),0)+F.Rp@V(3,0,0)
        else: s=(t-.62)/.38; q=b-u*s+V(0,3.2,0)
        F.S.ell(q,F.Rp,(3.0,2.6,3.0),CRUST)
def rap(F,kn=0): c=F.w[-1]+V(0,3.2,0); F.S.ell(c,F.Rp@rz(20),(5.6,4.2,5.2),CRUST); [F.S.cone(c+F.Rp@rz(20)@V(-2,4.0,z),c+F.Rp@rz(20)@V(2.2,3.9,z),.5,.5,CREAM) for z in(-2,0,2)]
B2=who('baker-2','Baker 2','lean','deep',h_curly(2.3,seed=4,vol=.95),'201718',title='hollow is good. Hollow is bread',trunk=T_(CREAM,(front(4.6,-9,16.5),LIN),(lambda x,y,z:(np.abs(np.abs(z)-4.0)<.9)&(y>14),LIN),(lambda x,y,z:((z+x*.6+20)%3.0)<1.15,PBL)),seat=PBL,colour=(70,102,140),
  bodyx=dict(hip=40.5,tl=22.5,sw=7.4),legs=dict(m=M('4f6680'),shoe='clog',boot=WOODL),arms=dict(kind='rolled',m=CREAM,cuff=PBL),hat=pillbox(WHITE,PBL),face=dict(nose='broad',jaw=.96,eye=(58,38,30),ear=1.15),
  extras=[apron(C_(LIN,(lambda u,w:patch(u,w,.62,.40,.16,.11),FLOUR),(lambda u,w:patch(u,w,.30,.66,.14,.10,3),FLOUR),(lambda u,w:w>.95,LIND)),L=.80,w=62,flare=3.4,tie=TANG,depth=.03),neckerchief(TANG)])
B2['arms']['m']=C_(CREAM); B2['arms']['m']=CREAM; B2['stand']=dict(hR=(.02,-.84,.20),eR=(-.9,0,.6),hL=(.42,-.42,-.30),eL=(-.4,-.5,1),htilt=-4,tilt=2.5); B2['gait']=dict(step=.27,up=.12,bob=1.2,arm=.32); B2['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
pe=lambda x,l,n,y=0,**k:P_(dict(yaw=24,lean=l,hR=(.14+x,-.52+y,-.02),hL=(.62+x,-.42+y,-.10),eR=(-.8,-.3,.8),eL=(-.4,-.8,.8),fR=(-.20,0,.14),fL=(.22,0,.14),held=(peel,0,n)),k)
B2['rows']=[('Loaves in, loaves out',[pe(-.10,-4,2),pe(.26,16,2,hpitch=-6),pe(.02,2,0,eye='shut',mouth='oh',brow=2),pe(.24,14,2,.02,mouth='smile'),pe(-.12,-6,2,.04,mouth='smile',eye='happy')],'16 14 14 10 30'),
 ('Taps it and listens',[P_(yaw=60,hyaw=-6,htilt=9,eye='side',brow=2,mouth='flat',hL=(.46,-.08,.02),eL=(-.4,-1,.6),gL='palm',hR=(.56,-.02,-.12),eR=(-.3,-1,.7),held=(rap,)),P_(yaw=60,hyaw=-6,htilt=11,eye='shut',brow=2,mouth='flat',hL=(.46,-.06,.02),eL=(-.4,-1,.6),gL='palm',hR=(.48,.0,.0),eR=(-.3,-1,.7),held=(rap,)),P_(yaw=60,hpitch=5,eye='happy',mouth='grin',hL=(.60,-.06,.10),eL=(-.4,-1,.6),gL='palm',hR=(.40,.16,.26),eR=(-.3,-1,.7),gR='finger',held=(rap,))],'20 10 50'),
 ('Carries the bread',[P_(p,hR=(.06,.72,.30),eR=(-.4,0,1),held=(headboard,)) for p in walk(20,B2)],'8 8 8 8'),
 ('Juggles three buns',[P_(yaw=70,hpitch=10,mouth=m,eye='open',brow=2,hR=(.46,-.42+a,.16),hL=(.46,-.42-a,.16),eR=(-.8,-.4,.5),eL=(-.8,-.4,.5),gR='palm',gL='palm',held=(buns,ph)) for ph,a,m in((.02,.05,'grin'),(.11,-.03,'grin'),(.20,.04,'oh'),(.28,-.04,'grin'))],'5 5 5 5'),
 ('Up since three',[P_(yaw=66,hpitch=4,eye='sad',mouth='flat',brow=1,hR=HIPS['hR'],eR=HIPS['eR'],hL=(.16,-.84,.2)),P_(yaw=66,lean=-9,hpitch=14,eye='shut',mouth='shout',hR=(-.06,.70,.44),eR=(-.4,0,1),hL=(-.06,.50,.56),eL=(-.4,-.2,1),bob=1),P_(yaw=66,lean=3,hpitch=-8,bob=-.6,eye='shut',mouth='flat',hR=(.34,.12,-.10),eR=(0,-.7,1),hL=(.16,-.84,.2))],'30 40 24')]+FEEL()
# ================================================================ SMITH 2: short, very wide, ginger going grey, plaited beard with a brass ring, goggles on a bald head. He lights his pipe off the work.
OXB=M('8e3c30'); BLK=M('4a3a36'); BLKD=M('32262a'); GING=Mat('4a2016 7f3c1e b0622c d08d4e ecc490',bias=.05); OCHT=M('8a6a3e')
def goggles(F):
    dn=F.p.get('gog'); S=F.S; h=F.b.hs; y,x=(.2,6.9) if dn else (6.2,4.4); R=F.Rh@rz(0 if dn else 42); g=S.grp()
    ring_h(F,.6 if dn else 3.4,7.6,7.1,.8,LEAD,tip=0 if dn else 32,x=-1.2)
    for k in(1,-1): q=F.P(x,y,2.9*k); S.ell(q,R,V(1.5,2.6,2.6)*h,BRASS,.3,g); S.ell(q+R@V(1.0,0,0)*h,R,V(.9,1.8,1.8)*h,SMOK if dn else GLS)
GLS=Mat('16363e 2a626a 4c9a9c 9adcd0 f0fff4',gloss=.6); SMOK=Mat('3a1c10 7a3410 c4661c ffb84a fff0b8',gloss=.6)
def plait(m=None,ring=BRASS,L=11):
    def go(F):
        mm=m or F.hairm; S=F.S; h=F.b.hs; beard(4.2,1.12,True,mm)(F); a=F.P(6.6,-9.6,0); D=nrm(F.Rc@V(.30,-1,0)); 
        for i in range(4): S.ell(a+D*(i*2.5)*h+F.Rh@V(0,0,(.8 if i%2 else -.8))*h,frame(D,F.Rh@V(0,0,1)),V(2.0,2.5-.22*i,2.5-.22*i)*h,mm,.3)
        q=a+D*9.6*h; S.cone(q-D*.6*h,q+D*1.2*h,1.9*h,1.8*h,ring); S.cone(q+D*1.6*h,q+D*4.4*h,1.6*h,.5*h,mm)
    return go
S2=who('smith-2','Smith 2','big','rosy',None,'b0622c',title='I only talk to it so it listens',trunk=T_(OXB,(front(8.0,-9,19),BLK),(lambda x,y,z:(np.abs(np.abs(z)-6.4)<1.2)&(y>17),BLK),(vneck(23,5,.7),M(SKINS['rosy']))),seat=OCHT,colour=(140,58,42),hairm=GING,browm=GING,
  bodyx=dict(hip=30,tl=23.5,sw=11.6,ua=12.4,fa=11.8,be=(9.2,8.6,10.6),ch=(8.0,8.6,11.0),pz=9.2,limb=1.40,hs=1.14,hunch=2,hand=1.36,boot=1.18,neck=5.6),legs=dict(m=OCHT,shoe='boot',boot=LEAD,cap=IRON,baggy=1,tuck=1),arms=dict(kind='none',glove=LEA),
  beard=plait(),face=dict(nose='bulb',thick=1,jaw=1.08,fat=.5,eye=(84,110,120),ear=1.2,browy=0),extras=[goggles,apron(C_(BLK,(lambda u,w:w>.94,BLKD),(lambda u,w:patch(u,w,.58,.42,.13,.10),BLKD),(lambda u,w:patch(u,w,.34,.70,.05,.05,2),HOT)),L=.72,w=66,flare=3.0,tie=LEAD,depth=.03)])
S2['stand']=dict(ONEHIP,hL=(.04,-.86,.30)); S2['gait']=dict(step=.27,up=.11,sway=5,lean=3,bob=1.3,arm=.30,out=.18); S2['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def sledge(F,d=(0,1,0),sp=0,x=25,H=23):
    anvil(F,x,H); S=F.S; a,b=F.w[1],F.w[-1]; D=nrm(F.Rp@A(*d)); m=b; S.cone(a-D*4,b+D*13,1.15,1.15,WOODL); t=b+D*14; X=nrm(np.cross(D,F.Rp@V(0,0,1))); S.box(t,frame(X,D),(6.0,3.0,3.0),.7,STEEL)
    S.cone(G_(F,x-9,H+2.4,6),G_(F,x+1,H+2.0,1),1.4,1.5,HOT); S.cone(G_(F,x-18,H+2.8,10),G_(F,x-9,H+2.4,6),1.1,1.1,IRON)
    if sp:
        r=np.random.default_rng(sp+3); c=G_(F,x+1,H+3,0)
        for i in range(12): an=r.uniform(.1,3.0); q=c+F.Rp@V(math.cos(an)*r.uniform(6,17),0,r.uniform(-9,9))+V(0,abs(math.sin(an))*r.uniform(3,16),0); S.cone(q,q+nrm(q-c)*r.uniform(2.5,5.0),.9,.45,SPARK)
def tongs(F,e,hot=1,L=7,h=1):
    w=F.w[h]; D=nrm(e-w); S=F.S; S.cone(w-D*4,e,1.0,.9,IRON); S.cone(w-D*4+V(0,1.6,0),e,.8,.9,IRON); q=e; 
    if hot: S.cone(q-D*1,q+D*L,1.5,1.4,HOT)
    return D
def quench(F,s=0):
    S=F.S; c=G_(F,25,8,0); bucket(F,c,WOODL,WATER,8.4,14); e=G_(F,24,(26 if s==0 else 19),0); w=F.w[1]; D=nrm(e-w); S.cone(w-D*4,e,1.0,.9,IRON); 
    if s==0: S.cone(e,e-V(0,8,0),1.6,1.4,HOT)
    else: S.cone(e,e-V(0,2,0),1.5,1.5,IRON); steam(F,G_(F,25,20,0),3 if s==1 else 5,1.35)
def pipelight(F,lit=0):
    q=F.P(7.6,-3.6,-1.0); e=F.P(13.4,-5.2,-1.6); S=F.S; S.cone(q,e,.65,.75,WOOD); S.cone(e-V(0,.8,0),e+V(0,2.8,0),1.7,1.9,WOOD); S.ell(e+V(0,3.6,0),F.Rp,(1.4,.7,1.4),HOT if lit else BLKD)
    if lit==1: w=F.w[-1]; t=e+V(0,5.0,0); D=nrm(t-w); S.cone(w-D*3,t-D*6,1.0,1.0,IRON); S.cone(t-D*6,t,1.4,1.3,HOT)
    if lit==2: steam(F,e+V(1,9,0),4,.8)
sl=lambda hR,hL,d,sp=0,**k:P_(dict(yaw=34,gog=1,hR=hR,hL=hL,eR=(-.3,-.2,1),eL=(-.3,-.2,1),fR=(-.18,0,.24),fL=(.18,0,.22),held=(sledge,d,sp)),k)
S2['rows']=[('Swings the sledge',[sl((-.10,.36,-.04),(.04,.60,-.10),(-.62,.72,0),lean=-12,hpitch=6),sl((.40,.36,-.12),(.58,.44,-.16),(.50,.90,0),lean=2),sl((.48,-.46,-.12),(.78,-.36,-.16),(1,.06,0),1,lean=20,hpitch=-4,mouth='grin'),sl((.44,-.24,-.12),(.72,-.06,-.16),(.95,.42,0),2,lean=10)],'18 4 14 8'),
 ('Into the water',[P_(yaw=38,gog=1,lean=6,hpitch=-8,hR=(.66,-.20,-.02),eR=(-.4,-.6,.9),hL=(.10,-.80,.26),held=(quench,0)),P_(yaw=38,gog=1,lean=12,hpitch=-4,eye='shut',mouth='flat',hR=(.68,-.46,-.02),eR=(-.4,-.6,.9),hL=(.44,.10,.10),eL=(-.2,-.8,1),gL='open',held=(quench,1)),P_(yaw=38,lean=2,hpitch=4,mouth='grin',hR=(.68,-.46,-.02),eR=(-.4,-.6,.9),hL=HIPS['hL'],eL=HIPS['eL'],held=(quench,2))],'16 14 40'),
 ('Lights his pipe',[P_(yaw=58,eye='side',brow=3,hpitch=-3,hL=(.70,-.14,.16),eL=(-.3,-1,.6),hR=HIPS['hR'],eR=HIPS['eR'],held=(pipelight,1)),P_(yaw=58,eye='happy',hpitch=6,lean=-4,hL=(.20,-.76,.20),eL=(-.7,0,.7),hR=HIPS['hR'],eR=HIPS['eR'],held=(pipelight,2))],'30 60'),
 ('Is it straight?',[P_(yaw=40,lean=4,hpitch=0,eye='side',brow=3,mouth='flat',hR=(.42,.02,.08),eR=(-.2,-.8,1),hL=(.80,.03,-.02),eL=(-.2,-1,.6),gL='open',held=(lambda F:blade(F,1,(1,.03,-.10)),)),P_(yaw=40,lean=2,hpitch=6,eye='happy',mouth='laugh',hR=(.30,-.10,.66),eR=(-.5,-.8,.6),hL=HIPS['hL'],eL=HIPS['eL'],held=(lambda F:blade(F,1,(-.05,1,.25)),))],'50 40'),
 ('Has a word with it',[P_(yaw=58,lean=8,hpitch=-8,mouth='talk',brow=1,hL=(.62,-.30,.02),eL=(-.4,-.8,.8),hR=HIPS['hR'],eR=HIPS['eR'],held=(lambda F:hammer(F,-1,(.4,1,0),7),)),P_(yaw=58,lean=8,hpitch=-8,mouth='shout',brow=-1,eye='glare',hL=(.62,-.24,.02),eL=(-.4,-.8,.8),hR=(.70,-.02,.12),eR=(-.3,-1,.7),gR='finger',held=(lambda F:hammer(F,-1,(.4,1,0),7),))],'20 20')]+FEEL()
# ================================================================ FISHER 2: a square old woman in rust oilskins and a sou'wester, grey plait, a net over one shoulder. The fish gets bigger every time she tells it.
OIL=Mat('5a2614 8e4220 c46a30 e49450 f8c48a',gloss=.22,bias=.02); OILD=M('8a4220'); NAVJ=M('34466a'); NETM=Mat('16302e 24464a 356266 578a88'); CORK=M('e8d9ae')
NETM.pat=lambda l,loc,n,info:(l,[((np.abs(((loc[:,0]*1.0+loc[:,1])*6)%1-.5)<.17)|(np.abs(((loc[:,0]*1.0-loc[:,1])*6)%1-.5)<.17),M('8fb8a4'))])
def souwester(m,md):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(6); g=S.grp(); S.ell(F.P(-1.2,4.8,0),R,V(7.9,6.2,7.8)*h,m,1.5,g); 
        G=np.zeros((3,25,3))      # brim: short in front, long and low behind
        for i in range(3):
            for j in range(25):
                a=2*math.pi*j/24; c=math.cos(a); e=(1-c)/2; r_=7.0+(i/2)*(4.0+3.4*e**1.5); G[i,j]=F.P(-1.0+c*r_,4.4-(i/2)*(.9+5.2*e**1.3)-e*1.2,math.sin(a)*r_*.98)
        S.cloth(G,.75*h,C_(m,(lambda u,w:w>.80,md)),.4); ring_h(F,4.6,7.9,7.8,.8,md,tip=5,x=-1.0)
    return go
def netsash(F):
    b=F.b; t=b.tl; cx,bx=b.ch[0],b.be[0]; P=[(cx*.3,t+3.6,-6.4),(cx+1.6,t*.78,-4.6),(bx+2.0,t*.42,-.6),(bx+1.6,t*.12,4.4),(bx*.3,.6,b.pz+2.8),(-bx*.9,t*.18,5.0),(-cx-1.8,t*.60,-1),(-cx*.7,t+2.0,-5.6)]
    G=np.zeros((len(P),4,3))
    for i,(x,y,z) in enumerate(P):
        for j in range(4): G[i,j]=F.C(x,y+(j/3-.5)*8.4,z+(j/3-.5)*4.4)
    F.S.cloth(G,.9,NETM,.5); [F.S.ell(F.C(*P[i])+F.Rc@V(1.2,-4.4,-2.2),F.Rc,(1.6,1.5,1.5),CORK) for i in(1,2,3)]; [F.S.ell(F.C(*P[i])+F.Rc@V(-1.2,-4.2,-2.0),F.Rc,(1.6,1.5,1.5),CORK) for i in(5,6)]
def netfly(F,s=0):
    """the thrown net: a wide shallow bell with corks round the rim"""
    S=F.S; a=F.w[1]
    if s==0: G=[(a,1.5),(a-V(0,7,0),3.0),(a-V(0,17,0),4.2)]; g=S.grp(); [S.cone(G[i][0],G[i+1][0],G[i][1],G[i+1][1],NETM,.8,g) for i in(0,1)]; [S.ell(G[2][0]+F.Rp@V(math.cos(t)*4,-2,math.sin(t)*4),F.Rp,(1.3,1.3,1.3),CORK) for t in(0,1.6,3.1,4.7)]; return
    c=G_(F,48,34 if s==1 else 12,0); R_=20 if s==1 else 23; H=13 if s==1 else 5; M_=np.zeros((4,17,3))
    for i in range(4):
        for j in range(17): t=2*math.pi*j/16; r=R_*(i/3)**.8; M_[i,j]=c+F.Rp@V(math.cos(t)*r+(3 if s==1 else 0)*(1-i/3),0,math.sin(t)*r*.9)+V(0,H*(1-(i/3)**1.6)+(1.5*math.sin(3*t) if i==3 and s==1 else 0),0)
    S.cloth(M_,.6,NETM,.3); [S.ell(M_[3,j],F.Rp,(1.5,1.4,1.5),CORK) for j in range(0,16,2)]; S.chain([M_[0,0],(M_[0,0]+F.w[1])/2+V(0,3,0),F.w[1]],[.5]*3,LINE,.1)
def lapnet(F,s=0):
    crate(F,G_(F,-2,7.5,0),7,7,8); a,b=F.w[1],F.w[-1]; G=np.zeros((5,7,3)); S=F.S; m=(a+b)/2
    for i in range(5):
        for j in range(7): z=(j/6-.5)*17; G[i,j]=(m+F.Rp@V(0,1.0-abs(z)*.10,z) if i==0 else G_(F,[0,17,21,21.5,25][i],[0,17,9,2.4,.9][i]+.5*math.sin(j*2),z*[0,1.0,1.1,1.2,1.35][i]))
    S.cloth(G,.7,NETM,.4); [S.ell(G[4,j],F.Rp,(1.5,1.4,1.5),CORK) for j in(0,2,4,6)]; S.cone(a-F.Rp@V(1,0,0),a+F.Rp@V(2.6,2.0+2*s,-2.0),.7,.5,WOODL)
fbasket=lambda F:basket(F,F.W(3.0,3.5,F.b.pz+7.5),7.4,6,WOODL,lambda S,q,G:fish(S,q+V(0,1,0),F.Rp@V(.5,.8,.3),8))
F2=who('fisher-2','Fisher 2','matron','pale',h_braid('wisps',7,NAVJ,shoulder=1),'9c9690',title='it was this big. No, bigger',trunk=T_(OIL,(lambda x,y,z:(x>0)&(np.abs(z)<.6),OILD),(vneck(20.5,4,1.1),NAVJ)),seat=NAVJ,colour=(158,76,34),hairm=ASH,browm=ASH,bodyx=dict(hip=34,sw=9.0,bust=1.0),
  legs=dict(m=NAVJ,shoe='wader',boot=M('3a3634',gloss=.25)),arms=dict(kind='long',wide=1,m=OIL,cuff=OILD),hat=souwester(OIL,OILD),face=dict(nose='hook',age=1,fat=.4,blush=1,eye=(70,104,120)),
  extras=[coat(C_(OIL,(lambda u,w:w>.92,OILD),(lambda u,w:(u<.02)|(u>.98),OILD)),L=.62,open_=6,flare=5.4,fold=4,depth=.05),lambda F:F.S.add(5,[*(F.nb+F.Rc@V(.5,.4,0)),*F.Rc[:,0],*F.Rc[:,2],4.6*F.b.hs*.92,1.6,1.0],F.nb,9,NAVJ),lambda F:netsash(F) if not F.p.get('nonet') else None])
F2['stand']=dict(POCKET,hL=(.10,-.72,.06),eL=(-.8,0,1)); F2['gait']=dict(step=.24,up=.10,sway=5,bob=1.2,arm=.24); F2['near']=dict(hR=POCKET['hR'],eR=POCKET['eR'])
big=lambda s,**k:P_(dict(yaw=74,hR=(.44-.10*s,-.36+.12*s,.02+.36*s),hL=(.44-.10*s,-.36+.12*s,.02+.36*s),eR=(-.6,-.6,.7),eL=(-.6,-.6,.7),gR='open',gL='open'),k)
F2['rows']=[('Throws the net',[P_(yaw=30,nonet=1,lean=-6,twist=-18,hR=(-.34,-.02,.34),eR=(-.6,.2,1),hL=(.50,-.24,.06),eL=(-.4,-.8,.8),fR=(-.14,0,.2),fL=(.16,0,.2),held=(netfly,0)),P_(yaw=30,nonet=1,lean=14,hR=(.74,.06,.10),eR=(-.3,-.8,.8),gR='open',hL=(.78,.10,.20),eL=(-.3,-.8,.8),gL='open',fR=(-.16,0,.2),fL=(.18,0,.2),mouth='grin',held=(netfly,1)),P_(yaw=30,nonet=1,lean=4,hR=(.56,-.44,.10),eR=(-.4,-.6,.8),hL=(.50,-.50,.10),eL=(-.4,-.6,.8),fR=(-.16,0,.2),fL=(.18,0,.2),held=(netfly,2))],'18 10 40'),
 ('Mends the net',[P_(yaw=48,nonet=1,bob=-18,sit=1,open=26,hpitch=-10,fR=(.52,0,.24),fL=(.48,0,.24),kR=(.6,1,.3),kL=(.6,1,.3),hR=(.60+.05*s,-.50+.10*s,.02),hL=(.58,-.56,.10),eR=(-.4,-.4,1),eL=(-.4,-.4,1),mouth=m,held=(lapnet,s)) for s,m in((0,'flat'),(1,'flat'),(0,'smile'))],'14 14 14'),
 ('This big',[big(.3,mouth='talk'),big(1.0,mouth='talk',brow=2,hpitch=3),big(1.9,mouth='laugh',eye='wide',brow=2,hpitch=6,lean=-4)],'24 24 50'),
 ('Smells the weather',[P_(yaw=66,hpitch=-2,eye='shut',mouth='oh',hL=(.40,.10,-.28),eL=(-.1,-1,.6),gL='finger',hR=POCKET['hR'],eR=POCKET['eR']),P_(yaw=66,hpitch=10,eye='side',brow=3,mouth='flat',hL=(.34,.56,.24),eL=(-.2,-.5,.8),gL='finger',hR=POCKET['hR'],eR=POCKET['eR'])],'16 50'),
 ('Brings in the catch',carry(F2,dict(hR=(.24,-.50,.62),eR=(-.6,-.1,1),held=(fbasket,)),30),'9 9 9 9')]+FEEL()
for k,v in {'innkeeper-2':'the mug under the barrel tap is hard to make out','baker-2':'the sleeves are plain where the shirt is striped','smith-2':'the sparks are pale on a light background','fisher-2':'from the front, the net could pass for a scarf'}.items(): CAST[k]['rough']=v
