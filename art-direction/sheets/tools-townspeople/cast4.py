"""Streets, docks and children, for any story: boy, girl, maid, cook, dock worker, fiddler, ferryman, coachman, lamplighter."""
from cast3 import *
from cast1 import RUN
CAST={}
def facing(): q=nrm(VIEWI@V(0,0,1)); u=nrm(np.cross(V(0,1,0),q)); return q,u,np.cross(q,u)
def h_puffs(r=4.6,b='fringe',tie=RED):
    def go(F):
        h_under(3.0,b=b,az=(-100,100))(F); S=F.S
        for k in(1,-1):
            g=S.grp(); c=V(-2.8,4.0,8.6*k); S.ell(F.P(-2.2,3.6,6.2*k),F.Rh,V(1.7,1.7,1.7)*F.b.hs,tie)
            for i in range(9): a=i*2.4; q=c+V(math.cos(a)*(1.9 if i else 0),(i%3-1)*1.9,math.sin(a)*(1.9 if i else 0)); S.ell(F.P(*q),F.Rh,V(1,1,1)*r*.62*F.b.hs,F.ch['hairm'],1.2,g)
    return go
# ================================================================ BOY
SKYB=M('5f86a8'); BRK=M('8c4a32'); APPLE=M('b8362c',gloss=.35)
def hoop(F,spin=0,x=21,z=2,stick=1):
    S=F.S; r=12.5; c=G_(F,x,r+1,z); S.ring(c,frame(F.Rp@V(1,0,0),V(0,1,0)),r,.95,WOODL)
    for i in range(3): a=math.radians(spin+120*i); S.ell(c+F.Rp@V(math.cos(a)*r,0,0)+V(0,math.sin(a)*r,0),F.Rp,(1.4,1.4,1.3),RED)
    if stick: w=F.w[1]; e=c+F.Rp@V(-r*.72,0,1.0)+V(0,r*.72,0); S.cone(w-nrm(e-w)*3,e,.8,.7,WOOD)
CAST['boy']=person('Boy','child','olive',h_short('mess',5.2,seed=8),'2c2024',title='five more minutes!',trunk=T_(CREAM,(lambda x,y,z:(np.abs(z)>1.9)|(x<0),SKYB)),seat=BRK,colour=(64,98,130),bodyx=dict(hip=23,tl=14.6),
  legs=dict(kind='shorts',m=BRK,shoe='shoe',boot=LEAD,sock=MUST),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),hat=flatcap(M('6c5a44')),face=dict(nose='button',eye=(66,46,32),blush=1,gap=1,ez=3.0,ear=1.15),
  extras=[buttons(BRASS,3,2.6,.2,.7),belt(LEA,1.8,.9)])
BO=CAST['boy']; BO['stand']=dict(POCKET,htilt=-3); BO['gait']=dict(step=.31,up=.18,bob=1.4,arm=.44)
kneel=dict(yaw=50,bob=-9,lean=16,hpitch=-6,fR=(-.30,.0,.14),fL=(.26,0,.18),kR=(1,-.6,.2),kL=(1,.5,.2))
def marbles(F,k=0):
    cols=[M('4f7fae',gloss=.4),RED,GREENV,M('d8b13e',gloss=.4),TEALW]
    for i,(x,z) in enumerate(((21,-4),(24,1),(20,5),(26,-6),(26,6))): S=F.S; d=(3.5*k if i==1 else 0); S.ell(G_(F,x+d,1.9,z+d*.6),F.Rp,(1.7,1.7,1.7),cols[i])
def apple(F,h=1,bite=0): c=F.w[h]+F.Rp@V(1.6,1.4,0); F.S.ell(c,F.Rp,(2.8,2.7,2.8),APPLE); F.S.cone(c+V(0,2.2,0),c+V(.4,4.2,0),.45,.45,WOOD); (F.S.ell(c+F.Rp@V(-1.4,.6,1.6),F.Rp,(1.6,1.6,1.4),CREAM) if bite else None)
BO['rows']=[('Rolls his hoop',[P_(p,hR=(.62,-.40,.10),eR=(-.5,-.6,.7),held=(hoop,-i*50)) for i,p in enumerate(RUN(14))],'6 6 6 6'),
 ('Run',RUN(14),'6 6 6 6'),
 ('Marbles',[P_(kneel,eye='open',hR=(.74,-.66,-.10),eR=(-.4,-.2,1),hL=(.30,-.70,.10),eL=(-.6,0,1),held=(marbles,0)),P_(kneel,mouth='grin',hR=(.84,-.62,-.06),eR=(-.4,-.2,1),gR='point',hL=(.30,-.70,.10),eL=(-.6,0,1),held=(marbles,1)),P_(kneel,mouth='laugh',eye='happy',lean=6,hR=(.10,.62,.40),eR=(0,-.3,1),hL=(.30,-.70,.10),eL=(-.6,0,1),held=(marbles,2.2))],'30 8 24'),
 ('Eats an apple',[P_(POCKET,yaw=62,hR=(.46,-.12,-.08),eR=(-.3,-1,.7),held=(apple,1,0)),P_(POCKET,yaw=62,eye='happy',mouth='smile',hR=(.40,.10,-.30),eR=(-.1,-1,.7),held=(apple,1,1))],'20 24'),
 ('Waves',[P_(yaw=68,mouth='grin',hL=(.10,.66,.56),eL=(-.2,-.8,.6),gL='open',hR=POCKET['hR'],eR=POCKET['eR']),P_(yaw=68,mouth='grin',hL=(.10,.74,.30),eL=(-.2,-.8,.6),gL='open',hR=POCKET['hR'],eR=POCKET['eR'])],'8 8')]+FEEL()+[('Not me!',[P_(yaw=66,htilt=8,eye='side',brow=2,mouth='smirk',hR=BEHIND['hR'],eR=BEHIND['eR'],hL=BEHIND['hL'],eL=BEHIND['eL'])],'50')]
# ================================================================ GIRL
SUNY=M('d9a62e'); SUNYD=M('a87a1e'); WELL=M('3f7a6a'); PINKR=M('c0607a')
def kite(F,sw=0,h=1):
    S=F.S; w=F.w[h]; q,u,v=facing(); c=V(w[0]+27+sw*2,116+sw*1.5,w[2]); a=math.radians(-28+sw*7); X=u*math.cos(a)+v*math.sin(a); Y=-u*math.sin(a)+v*math.cos(a); P=[c+Y*10,c+X*7.5+Y*1.5,c-Y*13,c-X*7.5+Y*1.5]; m=c+Y*1.5
    for i in range(4): S.tri(m,P[i],P[(i+1)%4],.5,(RED if i%2 else SUNY),.1)
    S.cone(P[0]+q,P[2]+q,.4,.4,WOOD); S.cone(P[1]+q,P[3]+q,.4,.4,WOOD); t=[P[2]+(-u*(2+3.4*i)-v*(3.0*i))+u*math.sin(i*1.5+sw)*2.0 for i in range(5)]; S.chain(t,[.45]*5,LINE,.1)
    for i in(1,2,3,4): S.ell(t[i],frame(X,Y),(1.9,1.0,.8),(PINKR,WELL)[i%2])
    S.chain([w,w+(m-w)*.5-V(0,3.4,0),m],[.4]*3,LINE,.1); S.cone(w-F.Rp@V(0,0,2.4),w+F.Rp@V(0,0,2.4),1.2,1.2,WOODL)
def puddle(F,sp=0):
    S=F.S; S.ell(G_(F,3,.5,0),F.Rp,(17,.7,14),WATER)
    if sp:
        for i in range(9): a=i*.72; r=15+3*(i%2); S.ell(G_(F,3+math.cos(a)*r,(6+7*(i%3))*sp,math.sin(a)*r*.8),F.Rp,V(1.4,2.0,1.4)*(1.1-.2*(i%2)),WATER)
def chalk(F,n=0):
    S=F.S; c=lambda x,z:G_(F,x,.6,z); o=(35,-2); S.add(5,[*c(*o),*F.Rp[:,0],*F.Rp[:,2],5.0,.7,1.0],c(*o),9,SUNY)
    for i in range(4+4*n): a=i*math.pi/4; S.cone(c(o[0]+math.cos(a)*7,math.sin(a)*7),c(o[0]+math.cos(a)*10.5,math.sin(a)*10.5),.65,.65,WHITE)
def flower(F,h=1): w=F.w[h]; S=F.S; q,u,v=facing(); t=w+V(0,8.4,0)+F.Rp@V(1.2,0,0); S.chain([w-V(0,3,0),w+V(0,3,0),t],[.55]*3,GREENV,.2); [S.ell(t+(u*math.cos(a)+v*math.sin(a))*2.2,frame(u,v),(1.6,1.6,.9),WHITE) for a in np.linspace(0,6.28,7)[:-1]]; S.ell(t+q*1.0,F.Rp,(1.4,1.4,1.4),SUNY)
CAST['girl']=person('Girl','child','deep',h_puffs(),'1f1618',title='jumps in every puddle twice',trunk=T_(SUNY,(lambda x,y,z:(x>0)&(np.abs(z)<.5),SUNYD)),seat=SUNY,colour=(150,104,22),bodyx=dict(hip=21.5),
  legs=dict(kind='stocking',m=M('8a5a6a'),shoe='boot',boot=WELL,cuff=CREAM),arms=dict(kind='long',wide=1,cuff=SUNYD),face=dict(nose='button',eye=(64,42,32),blush=1,lash=1,ez=3.0),
  extras=[coat(C_(SUNY,(lambda u,w:w>.86,SUNYD)),L=.60,open_=3,flare=4.6,fold=5,depth=.05),collar(SUNYD),buttons(WHITE,3,1.6,.15,.8),lambda F:F.S.box(F.W(F.b.be[0]*.9,-3.4,3.2),F.Rp,(1.2,1.8,2.0),.6,SUNYD)])
GI=CAST['girl']; GI['stand']=dict(BEHIND,htilt=5); GI['gait']=dict(step=.31,up=.20,bob=1.5,arm=.42)
GI['rows']=[('Flies a kite',[P_(REST,yaw=40,hpitch=16,lean=-6,mouth='grin',hR=(.52,.10+.04*i,.06),eR=(-.4,-.9,.6),hL=(.34,-.22+.05*i,.02),eL=(-.4,-.8,.8),held=(kite,s)) for i,s in((0,-1),(1,0),(2,1),(1,0))],'10 10 10 10'),
 ('Splash!',[P_(yaw=62,bob=-3,lean=8,mouth='grin',hR=(-.20,-.70,.40),hL=(-.20,-.70,.40),fR=(0,0,.14),fL=(0,0,.14)),P_(yaw=62,bob=9,mouth='laugh',eye='happy',hR=(.10,.50,.70),hL=(.10,.50,.70),eR=(0,-.3,1),eL=(0,-.3,1),gR='open',gL='open',fR=(.06,.44,.14),fL=(-.02,.50,.14),held=(puddle,0)),P_(yaw=62,bob=-4,mouth='laugh',eye='happy',hR=(.06,.10,.86),hL=(.06,.10,.86),eR=(0,-.3,1),eL=(0,-.3,1),gR='open',gL='open',fR=(.02,0,.20),fL=(.02,0,.20),held=(puddle,1))],'8 8 16'),
 ('Draws a chalk sun',[P_(kneel,yaw=46,lean=22,hpitch=-10,hR=(.86,-.62,-.02),eR=(-.4,-.2,1),hL=(.40,-.78,.06),eL=(-.6,0,1),held=(chalk,0)),P_(kneel,yaw=46,lean=22,hpitch=-8,mouth='smile',hR=(.90,-.58,-.14),eR=(-.4,-.2,1),hL=(.40,-.78,.06),eL=(-.6,0,1),held=(chalk,1))],'16 16'),
 ('For you',[P_(yaw=62,mouth='smile',eye='happy',lean=5,hL=(.86,.04,.04),eL=(-.4,-1,.5),held=(flower,-1),hR=(-.34,-.62,-.08),eR=(-.8,0,1))],'60'),('Run',RUN(14),'6 6 6 6')]+FEEL()+[('Shy',[P_(REST,yaw=70,htilt=8,hpitch=-8,eye='side',mouth='smile',blush=1,hR=BEHIND['hR'],eR=BEHIND['eR'],hL=BEHIND['hL'],eL=BEHIND['eL'])],'50')]
# ================================================================ MAID
DUSK=M('4c4a63'); DUSKD=M('34324a')
def duster(F,h=1,d=(.6,1,0)):
    w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*3,w+D*6,.8,.8,WOODL); g=S.grp(); t=w+D*10; [S.ell(t+D*(i%3-1)*2.6+frame(D,V(0,1,.1))@V(0,math.cos(i*2.1)*2.0,math.sin(i*2.1)*2.0),frame(D,V(0,1,.1)),(3.4,1.8,1.8),PEARL if i%2 else M('c9a48a'),1.2,g) for i in range(7)]
def teatray(F):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.6,1.6,0); S=F.S; S.box(c,F.Rp,(5.6,.6,9.6),.4,STEEL); q=c+F.Rp@V(.4,3.4,-1.5); S.ell(q,F.Rp,(3.2,3.0,3.4),PEARL); S.ell(q+V(0,3.0,0),F.Rp,(1.0,.9,1.0),TEALW); S.chain([q+F.Rp@V(0,.2,3.0),q+F.Rp@V(0,1.0,5.0),q+F.Rp@V(0,2.8,5.8)],[.9,.8,.7],PEARL,.3); S.ring(q+F.Rp@V(0,.2,-3.8),frame(F.Rp[:,2],V(0,1,0)),1.7,.5,PEARL)
    for z in(-7.6,6.6): e=c+F.Rp@V(1.8,.6,z); S.cone(e+V(0,.6,0),e+V(0,2.2,0),1.2,1.7,TEALW)
CAST['maid']=person('Maid','woman','pale',h_bun('part',3.8,(-8.6,1.6)),'2b2026',title='knows which stair creaks',trunk=T_(DUSK,(front(3.6,2,17),WHITE)),seat=DUSK,colour=(66,64,96),bodyx=dict(sw=6.6,limb=.80),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEAD),arms=dict(kind='long',cuff=WHITE),hat=mobcap(WHITE,DUSK,.9),face=dict(nose='small',eye=(84,90,120),lash=1,blush=1),
  extras=[skirt(DUSK,L=.84,flare=6.2,fold=9,depth=.12),apron(C_(WHITE,(lambda u,w:(w>.86)&(w<.91),GREYW)),L=.70,w=58,flare=6.0,fold=4,tie=WHITE),collar(WHITE)])
MD=CAST['maid']; MD['stand']=dict(FOLDED); MD['gait']=dict(step=.23,bob=.8,arm=.22)
swp=lambda x,**k:P_(dict(yaw=48,lean=9,hpitch=-6,hR=(.56+x*.012,-.40,-.10),hL=(.50+x*.02,-.80,-.06),eR=(-.3,-.8,1),eL=(-.4,-.4,1),held=(broom,(25+x,-2),1)),k)
MD['rows']=[('Dusts',[P_(yaw=46,hpitch=6,hyaw=8,hL=(.74,.26+a,.22+z),eL=(-.2,-1,.5),held=(duster,-1,(.7,1,-.3-z*3)),hR=HIPS['hR'],eR=HIPS['eR'],mouth=m) for a,z,m in((0,-.06,'flat'),(.08,.06,'smile'),(0,.16,'flat'))],'8 8 8'),
 ('Carries the tea',carry(MD,dict(hR=(.54,-.46,.10),hL=(.54,-.46,.10),eR=(-.6,-.3,.8),eL=(-.6,-.3,.8),held=(teatray,)),20),'9 9 9 9'),('Sweeps',[swp(-5),swp(4),swp(8,mouth='smile')],'10 8 10'),
 ('Listens in',[P_(yaw=24,lean=16,hpitch=4,htilt=6,eye='side',brow=2,mouth='oh',hR=(.26,.18,-.02),eR=(.0,-.6,1),gR='open',hL=(-.10,-.80,.20),fR=(-.18,0,.12),fL=(.16,0,.12))],'60'),
 ('Curtsies',[P_(yaw=70,bob=-5,lean=8,hpitch=-12,eye='shut',mouth='smile',flare=1.25,hR=(.10,-.60,.52),hL=(.10,-.60,.52),eR=(-.4,0,1),eL=(-.4,0,1),fR=(-.14,0,.12),fL=(.10,0,.12))],'44')]+FEEL()
# ================================================================ COOK
CHECK=M('8b8f9c'); CHECK.pat=lambda l,loc,n,info:(l,[(((np.floor((loc[:,1]+40)/2.2)+np.floor((loc[:,2]+40)/2.2)+np.floor((loc[:,0]+40)/2.2))%2)>0,SLATE)])
def knife(F,h=1): w=F.w[h]; S=F.S; S.cone(w-F.Rp@V(1,0,0),w+F.Rp@V(2.5,-.4,0),1.0,1.0,WOOD); S.box(w+F.Rp@V(6.6,-1.6,0),F.Rp@rz(-6),(4.6,1.9,.5),.2,STEEL)
def board(F,n=3):
    table(F,19,30,8.5,13); S=F.S; S.box(G_(F,18,32,0),F.Rp,(6.4,.7,9.4),.3,CRUST); q=G_(F,18,34.4,-5); turnip(S,G_(F,20,35.0,-8),F); S.cone(q,G_(F,18,34.0,1.5),2.0,1.5,M('d9782c'))
    for i in range(n): S.ell(G_(F,18+(i%2)*2.6-1,33.6,3.4+i*1.8),F.Rp,(1.6,.7,1.6),M('d9782c'))
def pan(F,h=1,up=0,tilt=0):
    w=F.w[h]; R=F.Rp@rz(tilt); S=F.S; S.cone(w-R@V(1.6,0,0),w+R@V(6,0,0),.95,.85,IRON); c=w+R@V(11.6,.2,0); drum(S,c-R[:,1]*.6,R,2.2,4.8,6.2,IRON,2); S.ell(c+R[:,1]*1.9,R,(4.6,.5,4.6),LEAD); e=c+V(0,2.4+up,0)+F.Rp@V(up*.35,0,0); S.ell(e,F.Rp@rz(up*4),(4.4,1.0,4.4),CRUST); S.ell(e+(F.Rp@rz(up*4))[:,1]*.5,F.Rp@rz(up*4),(3.4,.8,3.4),SUNY)
CAST['cook']=person('Cook','big','rosy',h_short('none',2.6,seed=4),'3a2a22',title='nobody leaves hungry, nobody touches the spoons',trunk=T_(WHITE,(lambda x,y,z:(x>0)&(np.abs(z)<.55),GREYW)),seat=CHECK,colour=(120,60,50),bodyx=dict(be=(9.6,9,10.4),pz=9.0,tl=23.5,hip=34,hunch=0),
  legs=dict(m=CHECK,shoe='clog',boot=LEAD),arms=dict(kind='rolled',m=WHITE,cuff=WHITE),hat=bakerhat(WHITE),beard=moustache(1.5,.0,curl=1.0),base=dict(brow=2),face=dict(nose='bulb',fat=1.0,eye=(60,44,36),blush=1),
  extras=[buttons(RED,4,(-3.2,3.2),.15,.75),scarf(RED,1,4,1),apron(C_(M('cfd3d6'),(lambda u,w:(u*9%1)<.30,M('5f7fa0'))),L=.60,w=66,flare=3.4,fold=3,tie=WHITE)])
CO=CAST['cook']; CO['stand']=dict(HIPS); CO['gait']=dict(step=.23,up=.09,sway=5,bob=1.3,arm=.26); CO['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
chp=lambda y,n,**k:P_(dict(yaw=36,lean=8,hpitch=-14,hR=(.58,y,-.02),eR=(-.5,-.3,1),hL=(.56,-.50,-.30),eL=(-.4,-.2,1),held=[(board,n),(knife,1)]),k)
CO['rows']=[('Chops',[chp(-.20,2),chp(-.44,3),chp(-.20,4),chp(-.44,5,mouth='smile')],'5 5 5 5'),
 ('Flips a pancake',[P_(yaw=40,hpitch=-6,hR=(.60,-.50,.10),eR=(-.6,-.3,.8),held=(pan,1,0,0),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=40,hpitch=6,mouth='oh',eye='wide',hR=(.72,-.46,.10),eR=(-.6,-.3,.8),held=(pan,1,17,10),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=40,hpitch=4,mouth='smile',hR=(.66,-.50,.10),eR=(-.6,-.3,.8),held=(pan,1,6,4),hL=HIPS['hL'],eL=HIPS['eL'])],'16 9 9'),
 ('Tastes the soup',[P_(yaw=60,hpitch=-6,hR=(.50,-.10,-.10),eR=(-.3,-1,.8),held=(ladle,1,(-.2,.5,-.7),7),hL=HIPS['hL'],eL=HIPS['eL'],mouth='oh'),P_(yaw=60,eye='happy',mouth='smile',hpitch=6,hR=(.44,.20,.26),eR=(-.3,-1,.8),gR='open',hL=HIPS['hL'],eL=HIPS['eL'])],'20 40'),
 ('Out of my kitchen!',[P_(yaw=54,lean=8,eye='glare',brow=-1,mouth='shout',hR=(.10,.56,.46),eR=(-.2,-.2,1),held=(ladle,1,(.3,1,0),12),hL=(.80,.04,.10),eL=(-.3,-1,.5),gL='point'),P_(yaw=54,lean=11,eye='glare',brow=-1,mouth='shout',hR=(.24,.48,.40),eR=(-.2,-.2,1),held=(ladle,1,(.9,.8,0),12),hL=(.84,.02,.10),eL=(-.3,-1,.5),gL='point')],'7 7')]+FEEL()+[('Proud',smile(hR=CROSSED['hR'],eR=CROSSED['eR'],hL=CROSSED['hL'],eL=CROSSED['eL']),'60')]
# ================================================================ DOCK WORKER
SAIL=M('d8cdb0'); NAVYS=M('3d4f6e'); 
def tattoo(F):
    for k in(1,-1): e=F.el[k]; w=F.w[k]; m=e+(w-e)*.45; F.S.cone(m-F.a[k]*1.2,m+F.a[k]*1.2,3.4*F.b.limb*.86,3.2*F.b.limb*.86,NAVYS)
def shoulder(F,load='crate'):
    c=F.C(-1.0,F.b.tl+9.6,-F.b.sw-5.0)
    if load=='crate': crate(F,c,8.4,6.6,8.0)
    else: sack(F,c-V(0,1,0),F.Rp,11,5.6,6.4)
def haul(F,s=0): S=F.S; a,b=F.w[1],F.w[-1]; d=nrm(F.Rp@V(1,-.30,0)); S.chain([b+d*42,a,b,b-d*4,G_(F,-10,8,6),G_(F,-16,1.4,4),G_(F,-9,1.4,-3)],[1.0]*7,CRUST,.2)
def roll(F,spin=0):
    S=F.S; R=frame(F.Rp@V(1,0,0),F.Rp@V(0,0,1)); r=13; c=G_(F,31,r+.6,0); ax=F.Rp@V(0,0,1); drum(S,c-ax*9,R,9,r*.84,r,WOODL,2); drum(S,c,R,9,r,r*.84,WOODL,2)
    for t in(-7,-3,3,7): S.ring(c+ax*t,frame(F.Rp@V(1,0,0),V(0,1,0)),r*(.88 if abs(t)>5 else .97),.75,IRON)
    a=math.radians(spin); S.ell(c+ax*9.4+F.Rp@V(math.cos(a)*7,0,0)+V(0,math.sin(a)*7,0),F.Rp,(1.9,1.9,1.0),LEAD); S.cone(c+ax*9.6-(F.Rp@V(math.cos(a),0,0)+V(0,math.sin(a),0))*6.4,c+ax*9.6-(F.Rp@V(math.cos(a),0,0)+V(0,math.sin(a),0))*2,.6,.6,WOOD)
CAST['dock_worker']=person('Dock worker','big','fair',h_under(3.6,az=(-104,104)),'a8481f',title='if it floats, they have unloaded it',trunk=T_(SAIL,(lambda x,y,z:(y%4.6)<1.7,NAVYS)),seat=M('5b5346'),colour=(52,72,108),bodyx=dict(hunch=2),
  legs=dict(m=M('5b5346'),shoe='boot',boot=LEA,baggy=1,tuck=1),arms=dict(kind='none',wrap=LEA),hat=knitcap(M('8c3b32')),beard=beard(6.5,1.1),face=dict(nose='broad',thick=1,eye=(70,104,124),earring=BRASS),
  extras=[belt(LEAD,3.4,1.6,buckle=BRASS),tattoo,lambda F:(ropecoil(F,F.W(1,-4,F.b.pz+2.4),frame(F.Rp[:,0],V(0,1,0)),4.4) if not F.p.get('norope') else None)])
DW=CAST['dock_worker']; DW['stand']=dict(CROSSED); DW['gait']=dict(step=.25,up=.10,sway=3,bob=1.3,arm=.30,out=.16); DW['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
sh_=dict(hL=(.06,.50,.40),eL=(.2,-.3,1),htilt=-6)
DW['rows']=[('Carries a crate',carry(DW,dict(sh_,held=(shoulder,'crate')),56),'9 9 9 9'),('Carries a sack',carry(DW,dict(sh_,held=(shoulder,'sack')),56),'9 9 9 9'),
 ('Hauls the rope',[P_(yaw=20,norope=1,lean=-14+6*a,bob=-5,brow=-1,mouth='flat' if a else 'shout',hR=(.58+.20*a,-.36,-.04),hL=(.74+.20*a,-.36,-.04),eR=(-.6,-.4,.8),eL=(-.6,-.4,.8),fR=(-.30,0,.18),fL=(.40,0,.18),held=(haul,)) for a in(1,.4,0)],'8 8 14'),
 ('Rolls a barrel',[P_(p,lean=42,hpitch=14,bob=p['bob']-3,hR=(.50,-.84,.04),hL=(.60,-.80,.04),eR=(-.5,-.2,1),eL=(-.5,-.2,1),gR='palm',gL='palm',held=(roll,-i*60)) for i,p in enumerate(walk(18,DW))],'9 9 9 9'),
 ('Wipes the brow',[P_(ONEHIP,yaw=62,hpitch=6,eye='shut',mouth='oh',hL=(.30,.28,-.10),eL=(.0,-.3,1)),P_(ONEHIP,yaw=62,hpitch=4,eye='shut',mouth='smile',hL=(.32,.28,.14),eL=(.0,-.3,1))],'14 14')]+FEEL()
# ================================================================ FIDDLER
PATCHC=M('8a4b5a'); VARN=M('a4501f',gloss=.35)
def fiddle(F,t=0,up=0):
    S=F.S; a=F.C(F.b.ch[0]*.9,F.b.tl*1.10,-F.b.sw*.45); b=F.w[-1]; D=nrm(b-a); N=nrm(V(0,1,0)*.8+F.Rp@V(.5,0,.35)); R=frame(D,N); g=S.grp(); S.ell(a+D*3.4,R,(3.9,1.5,4.1),VARN,.8,g); S.ell(a+D*8.6,R,(3.2,1.5,3.3),VARN,.8,g); S.cone(a+D*11,b+D*3.4,.95,.8,LEAD); S.ell(b+D*4.4,F.Rp,(1.3,1.3,1.3),VARN); S.cone(a+D*2+N*1.9,a+D*12+N*1.7,.4,.35,CREAM)
    w=F.w[1]; m=a+D*7.4+N*2.5; X=nrm(m-w); S.cone(w-X*2,m+X*(9-t),.55,.45,WOOD); S.cone(w-X*1-N*1.0,m+X*(8.4-t)-N*.7,.35,.35,WHITE)
def tucked(F): S=F.S; a=F.w[1]+F.Rp@V(-2,-1,3.0); D=nrm(F.Rp@V(.9,-.5,0)); R=frame(D,F.Rp@V(0,0,1)); g=S.grp(); S.ell(a-D*3,R,(3.9,1.5,4.1),VARN,.8,g); S.ell(a+D*2.4,R,(3.2,1.5,3.3),VARN,.8,g); S.cone(a+D*5,a+D*13,.95,.8,LEAD); S.ell(a+D*13.6,F.Rp,(1.3,1.3,1.3),VARN)
CAST['fiddler']=person('Fiddler','lean','brown',h_curly(2.8,seed=12,vol=1.06),'4a2a1e',title='one more, and then one more',trunk=T_(PATCHC,(lambda x,y,z:(x>0)&(np.abs(z)<5.0),M('e0b95a')),(vneck(22,10,.7),WHITE),(lambda x,y,z:(x>0)&(np.abs(z)<.5),LEAD)),seat=M('3a3440'),colour=(120,60,78),
  legs=dict(m=M('3a3440'),shoe='shoe',boot=LEA,sock=RED),arms=dict(kind='long',m=PATCHC,cuff=CREAM),face=dict(nose='long',eye=(70,100,80),earring=BRASS),beard=goatee(1.6),
  extras=[coat(C_(PATCHC,(lambda u,w:patch(u,w,.30,.55,.05,.10),TEALW),(lambda u,w:patch(u,w,.62,.74,.05,.09,2),MUST),(lambda u,w:w>.94,M('5e3040'))),L=.56,open_=40,flare=5.4,fold=5),scarf(TEALW,1,8,1)])
FD=CAST['fiddler']; FD['gait']=dict(step=.27,up=.13,bob=1.3); FD['stand']=dict(ONEHIP)
pl=dict(hL=(.62,.04,.34),eL=(-.2,-1,.2),htilt=-10)
bw=lambda x,y,t: dict(hR=(.52+x,-.04+y,-.10),eR=(-.1,-.4,1),held=(fiddle,t))
FD['rows']=[('Plays a slow one',[P_(pl,bw(.02,.08,0),yaw=58,eye='shut'),P_(pl,bw(-.03,.0,4),yaw=58,eye='shut',lean=2),P_(pl,bw(-.08,-.10,7),yaw=58,eye='shut',lean=4,mouth='smile'),P_(pl,bw(-.03,.0,4),yaw=58,eye='shut',lean=2)],'14 14 14 14'),
 ('Plays a reel',[P_(pl,bw(.04,.10,0),yaw=58,mouth='grin',bob=-2,fR=(.10,.10,.2),pR=20),P_(pl,bw(-.08,-.08,7),yaw=58,mouth='grin',bob=1,lean=-3,eye='happy'),P_(pl,bw(.04,.10,0),yaw=58,mouth='grin',bob=-2,fL=(.12,.10,.2),pL=20),P_(pl,bw(-.08,-.08,7),yaw=58,mouth='grin',bob=1,lean=-3,eye='happy')],'6 6 6 6'),
 ('Plays as he walks',[P_(p,pl,bw((.04,-.02,-.08,-.02)[i],(.10,.0,-.08,.0)[i],(0,4,7,4)[i])) for i,p in enumerate(walk(30,FD))],'8 8 8 8'),
 ('Takes a bow',[P_(yaw=62,lean=6,hR=(.05,-.70,.10),held=(tucked,),hL=(.40,.10,.60),eL=(-.2,-.6,1),gL='open'),P_(yaw=62,lean=36,hpitch=-8,eye='happy',mouth='smile',hR=(.05,-.70,.10),held=(tucked,),hL=(-.10,.20,.84),eL=(-.2,-.2,1),gL='open',fR=(-.14,0,.14),fL=(.12,0,.14))],'14 44')]+FEEL()
# ================================================================ FERRYMAN
OILS=M('4f6358'); OILSD=M('35453e'); RIV=M('7a6a4c')
def pole(F,x=4,top=30,z=0): S=F.S; w=F.w[1]; f=G_(F,x,.5,z); D=nrm(w-f); S.cone(f,w+D*top,1.25,1.15,WOODL); S.cone(f,f+D*5,1.6,1.6,IRON)
def toss(F,t=0):
    S=F.S; w=F.w[1]
    if t==0: ropecoil(F,w-V(0,4.5,0),frame(F.Rp[:,0],V(0,1,0)),4.6)
    else: e=w+F.Rp@V(27,14,0); ropecoil(F,e,frame(F.Rp[:,0],V(0,1,0)),4.0); S.chain([e-F.Rp@V(3,3,0),w+F.Rp@V(10,3,0),F.w[-1],G_(F,2,14,-8)],[.9]*4,CRUST,.2)
CAST['ferryman']=person('Ferryman','oldm','tan',h_under(5.0,az=(-108,108)),'a9a298',title='it is the river that does the work',trunk=T_(OILS,(lambda x,y,z:(x>0)&(np.abs(z)<4.6),CREAM)),seat=RIV,colour=(66,90,76),bodyx=dict(hunch=12,hip=36,tl=21.5,sw=8.4),
  legs=dict(m=RIV,shoe='wader',boot=OILSD,cuff=LEA),arms=dict(kind='long',m=OILS,wide=1,cuff=OILSD),hat=strawhat(M('b89a5c'),OILSD,brim=13.4,crown=4.6),beard=beard(5.0,1.0),face=dict(nose='long',age=1,eye=(84,110,120)),browm=SNOW,
  extras=[coat(C_(OILS,(lambda u,w:w>.93,OILSD)),L=.62,open_=30,flare=4.0,fold=4),lapels(OILSD),belt(CRUST,4.0,1.3,knot=True)])
FM=CAST['ferryman']; fp=dict(hR=(.54,-.16,.30),eR=(-.5,-.7,.7),held=(pole,14,26,8)); FM['hold']=dict(fp); FM['stand']=dict(fp); FM['sidex']=.40; FM['gait']=dict(step=.22,up=.09,sway=2,lean=3,arm=.2); FM['holdw']=lambda i,s:dict(hR=(.54+(.10,.02,-.05,.02)[i],-.16+(0,.04,0,0)[i],.30))
pol=lambda x,h,l,b,**k:P_(dict(yaw=22,lean=l,bob=b,hR=(h+.06,.04,-.62),hL=(h-.02,-.34,.08),eR=(-.4,-.6,.9),eL=(-.4,-.5,.9),fR=(-.26,0,.16),fL=(.28,0,.16),held=(pole,x+8,24,-9)),k)
FM['rows']=[('Poles the ferry',[pol(24,.78,8,-1),pol(16,.66,14,-3,brow=1),pol(6,.52,18,-5,brow=1,mouth='flat'),pol(16,.64,4,0)],'14 14 18 14'),
 ('Throws the line',[P_(yaw=30,lean=-8,hR=(-.40,-.40,.30),eR=(-.6,0,1),held=(toss,0),hL=(.56,-.20,.10),eL=(-.4,-1,.5),fR=(-.22,0,.14),fL=(.24,0,.14)),P_(yaw=30,lean=12,mouth='talk',hR=(.84,.22,.06),eR=(-.3,-1,.5),gR='open',held=(toss,1),hL=(.30,-.40,.10),eL=(-.4,-.8,.8),fR=(-.22,0,.14),fL=(.24,0,.14))],'16 24'),
 ('The fare, please',[P_(fp,yaw=58,mouth='talk',brow=2,hL=(.76,-.26,.10),eL=(-.4,-1,.5),gL='palm'),P_(fp,yaw=58,mouth='flat',eye='side',brow=2,hL=(.76,-.20,.10),eL=(-.4,-1,.5),gL='palm')],'30 30'),
 ('Holds up the lantern',[P_(yaw=54,lean=4,hpitch=4,hyaw=8,hL=(.64,.30,.52),eL=(-.2,-1,.5),held=(lantern,-1,4),hR=HIPS['hR'],eR=HIPS['eR'])],'60')]+[('Laugh',[P_(p,fp) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],fp)],'40'),('Sad',[P_(sad()[0],fp)],'60')]
# ================================================================ COACHMAN
BOTT=M('3c5a46'); BOTTD=M('273f31'); FAWN=M('b89868')
def whip(F,s=0):
    S=F.S; w=F.w[1]; D=nrm(F.Rp@A(*((-.4,1,0) if s==0 else (1,.5,0)))); t=w+D*17; S.cone(w-D*4,t,1.0,.6,LEAD); S.cone(w-D*4,w-D*1,1.3,1.3,BRASS)
    q=[t,t+F.Rp@V(-8,3,0),t+F.Rp@V(-15,-5,2),t+F.Rp@V(-11,-14,2)] if s==0 else ([t,t+F.Rp@V(7,7,0),t+F.Rp@V(15,3,0),t+F.Rp@V(20,-5,0),t+F.Rp@V(25,-2,0)] if s==1 else [t,t+F.Rp@V(6,-3,0),t+F.Rp@V(9,-13,0),t+F.Rp@V(5,-22,0)]); S.chain(q,[.55]*len(q),LEAD,.2)
def furled(F): S=F.S; w=F.w[1]; D=nrm(V(0,1,0)+F.Rp@V(.10,0,0)); S.cone(w-D*7,w+D*19,1.0,.6,LEAD); S.cone(w-D*7,w-D*2,1.3,1.3,BRASS); S.chain([w+D*19,w+D*15+F.Rp@V(2.6,0,0),w+D*7+F.Rp@V(2.0,0,0),w+D*5],[.5]*4,LEAD,.2)
def box_seat(F,sw=0):
    S=F.S; S.box(G_(F,-3,8,0),F.Rp,(9,8,13),.8,BURG); S.box(G_(F,-3,17,0),F.Rp,(9.6,1.6,13.6),.9,LEAD); S.box(G_(F,13,3,0),F.Rp@rz(20),(6,.9,12),.4,WOOD); [S.cone(G_(F,-3+9.2*0,16,13.2*k),G_(F,-3,1.0,13.2*k),.8,.8,BRASS) for k in(1,-1)]
    for k in(1,-1): w=F.w[k]; S.chain([w,w+F.Rp@V(9,-5+sw*1.5*k,-1*k),w+F.Rp@V(20,-7.5+sw*2*k,-1.5*k),w+F.Rp@V(34,-6+sw,-2*k)],[.48]*4,LEA,.2)
CAST['coachman']=person('Coachman','stout','pale',h_under(3.8,az=(-100,100)),'7a4a2c',title='never late, whatever the clock says',trunk=T_(BOTT,(vneck(21,6,.7),CREAM)),seat=FAWN,colour=(56,86,66),bodyx=dict(hip=34),
  legs=dict(m=FAWN,shoe='boot',boot=LEAD,cuff=FAWN),arms=dict(kind='long',wide=1,cuff=BOTTD,glove=LEA),hat=tophat(M('33323c'),FAWN,H=8.5,brim=10.6,top=6.9,tip=-2),beard=muttons(),base=dict(brow=2),face=dict(nose='bulb',fat=.9,eye=(66,84,110),blush=1),
  extras=[coat(C_(BOTT,(lambda u,w:w>.94,BOTTD),(lambda u,w:(u<.03)|(u>.97),BOTTD)),L=.74,open_=13,flare=5.0,fold=5),buttons(BRASS,4,(-2.6,2.6),.1,.62),lambda F:cloak(C_(BOTTD,(lambda u,w:w>.84,BRASS)),L=.20,open_=26,flare=5.0,clasp=None,depth=.03)(F),scarf(CREAM,1,7,1)])
CH=CAST['coachman']; wh=dict(hR=(.40,-.52,.22),eR=(-.6,-.5,.8),held=(furled,)); CH['hold']=dict(wh); CH['stand']=dict(wh); CH['sidex']=.22; CH['gait']=dict(step=.23,up=.09,sway=4,bob=1.1,arm=.24); CH['holdw']=lambda i,s:dict(hR=(.40+(.08,.02,-.04,.02)[i],-.52+(0,.04,0,0)[i],.22))
drv=lambda y,s,**k:P_(dict(yaw=36,bob=-15,sit=1,open=36,lean=-3+s*2,fR=(.44,.05,.20),fL=(.44,.05,.20),kR=(.6,1,.3),kL=(.6,1,.3),hR=(.58,-.40+y,.0),hL=(.58,-.40-y,.0),eR=(-.6,-.4,.8),eL=(-.6,-.4,.8),held=(box_seat,s)),k)
CH['rows']=[('Drives the coach',[drv(0,0),drv(.03,1,mouth='talk'),drv(-.03,0),drv(0,-1)],'9 9 9 9'),('Cracks the whip',[P_(yaw=34,lean=-6,hR=(-.10,.60,.30),eR=(-.6,.2,.8),held=(whip,0),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=34,lean=8,mouth='shout',brow=1,hR=(.80,.16,.10),eR=(-.4,-1,.5),held=(whip,1),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=34,lean=5,hR=(.72,-.10,.10),eR=(-.4,-1,.5),held=(whip,2),hL=HIPS['hL'],eL=HIPS['eL'])],'14 6 14'),
 ('Tips his hat',[P_(wh,yaw=62,mouth='smile',eye='happy',hpitch=-6,hL=(.34,.44,.06),eL=(-.1,-.3,1))],'50'),
 ('Cold hands',[P_(yaw=64,lean=6,hpitch=-8,mouth='oh',eye='shut',hR=(.44,-.02,-.22),hL=(.44,-.02,-.22),eR=(-.2,-1,.8),eL=(-.2,-1,.8)),P_(yaw=64,lean=6,hpitch=-8,eye='shut',hR=(.46,-.14,-.20),hL=(.46,-.08,-.24),eR=(-.2,-1,.8),eL=(-.2,-1,.8)),P_(yaw=64,lean=6,hpitch=-8,eye='shut',hR=(.46,-.08,-.24),hL=(.46,-.14,-.20),eR=(-.2,-1,.8),eL=(-.2,-1,.8))],'24 6 6'),
 ('Step up, please',[P_(wh,yaw=40,mouth='talk',lean=6,hL=(.76,-.10,.44),eL=(-.4,-1,.5),gL='palm')],'50')]+[('Laugh',[P_(p,wh) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],wh)],'40'),('Sad',[P_(sad()[0],wh)],'60')]
# ================================================================ LAMPLIGHTER
COBALT=M('46557e'); COBD=M('2f3a5a'); AMBER=M('d08a34')
def flame(S,c,k=1.0): S.ell(c+V(0,1.2,0)*k,np.eye(3),V(1.9,2.9,1.9)*k,FIREC); S.ell(c+V(0,.7,0)*k,np.eye(3),V(1.1,1.6,1.1)*k+0,Mat('ffcf60 ffe48a fff3c0 fffbe6 ffffff',bias=.8))
class O_:
    """the same figure with the left hand standing in for the right, for props that ask for hand 1"""
    def __init__(s,F,h): s.F=F; s.w={1:F.w[h],-1:F.w[-h]}; s.a={1:F.a[h],-1:F.a[-h]}
    def __getattr__(s,k): return getattr(s.F,k)
def lpole(F,d=(.05,1,0),top=34,down=None,lit=1):
    S=F.S; w=F.w[1]; D=nrm(F.Rp@A(*d)); dn=(w[1]-1)/max(D[1],.2) if down is None else down; t=w+D*top; S.cone(w-D*dn,t,1.05,.95,WOOD); S.cone(t-D*3,t,1.4,1.7,BRASS); (flame(S,t+D*1.2) if lit else None)
def ladder(F):
    S=F.S; y=F.b.tl+3.0
    z0=-F.b.sw-.6; dz=(0,-1.5)
    for k in(0,1): S.cone(F.C(-28,y-5+7*k,z0-1.5*k),F.C(26,y+1+7*k,z0-1.5*k),1.0,1.0,WOODL)      # on the far shoulder, so the face stays clear
    for i in range(7): t=-24+8*i; S.cone(F.C(t,y-2+t*.11,z0),F.C(t,y+5+t*.11,z0-1.5),.8,.8,WOODL)
def upladder(F,wipe=0):
    S=F.S; a=lambda t,z:G_(F,12+14*t,1+96*t,z)
    for z in(5.4,-5.4): S.cone(a(0,z),a(1,z),1.1,1.1,WOODL)
    for i in range(9): t=.06+.11*i; S.cone(a(t,5.4),a(t,-5.4),.85,.85,WOODL)
    cloth_(F,1,WHITE,5)
CAST['lamplighter']=person('Lamplighter','lean','tan',h_tail('mess',10,(-8.4,1.6),AMBER),'5a3222',title='forty lamps, and she knows them all by name',trunk=T_(COBALT,(lambda x,y,z:(x>0)&(np.abs(z)<.45),COBD)),seat=M('9a8660'),colour=(66,82,126),bodyx=dict(sw=7.0,hip=38,bust=.8,limb=.84),
  legs=dict(m=M('9a8660'),shoe='boot',boot=LEAD,tuck=1,cuff=LEA),arms=dict(kind='long',cuff=COBD),hat=flatcap(COBD,BRASS),face=dict(nose='small',eye=(96,72,44),lash=1),
  extras=[coat(C_(COBALT,(lambda u,w:w>.90,COBD)),L=.34,open_=8,flare=3.6,fold=4),belt(LEA,4.2,1.4,buckle=BRASS),scarf(AMBER,1,12,-1),buttons(BRASS,4,(-2.2,2.2),.2,.8),pouch(LEA,-1,1.0),lambda F:drum(F.S,F.W(-2,-7.5,F.b.pz+2.6),F.Rp,5.5,1.9,1.9,BRASS,1)])
LL=CAST['lamplighter']; lp=dict(hR=(.48,-.34,.30),eR=(-.5,-.7,.7),held=(lpole,)); LL['hold']=dict(lp); LL['stand']=dict(lp); LL['sidex']=.32; LL['gait']=dict(step=.28,up=.12,arm=.26); LL['holdw']=lambda i,s:dict(hR=(.48+(.10,.02,-.05,.02)[i],-.34+(0,.04,0,0)[i],.30))
LL['rows']=[('Lights the lamp',[P_(yaw=36,hpitch=16,lean=-4,hR=(.52,.10+y,-.04),hL=(.46,-.26+y,-.04),eR=(-.4,-.7,.8),eL=(-.4,-.6,.8),held=(lpole,(.42,1,0),46,20),mouth=m) for y,m in((-.10,'flat'),(.06,'oh'),(.02,'smile'))],'14 10 30'),
 ('Carries the ladder',carry(LL,dict(hL=(.30,.10,.10),eL=(-.2,-1,.6),held=(ladder,)),16),'9 9 9 9'),
 ('Up the ladder',[P_(yaw=30,bob=19,hpitch=10,lean=4,fR=(.40,.55,.10),fL=(.34,.26,.10),kR=(1,.3,.3),kL=(1,.3,.3),hR=(.66,.52,.06+z),eR=(-.3,-1,.6),hL=(.62,-.10,.04),eL=(-.3,-1,.6),held=(upladder,)) for z in(-.10,.14)],'10 10'),
 ('Shields the flame',[P_(yaw=56,hpitch=-4,hyaw=10,mouth='smile',hL=(.62,-.36,.34),eL=(-.4,-.8,.8),held=(lambda F:(lpole(O_(F,-1),(.1,1,0),13)),),hR=(.66,.06,-.02),eR=(-.3,-1,.6),gR='open')],'50'),
 ('Yawns',[P_(lp,yaw=62,hpitch=10,eye='shut',mouth='shout',hL=(.34,.12,-.16),eL=(-.1,-.8,1),gL='open')],'60')]+[('Laugh',[P_(p,lp) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],lp)],'40'),('Sad',[P_(sad()[0],lp)],'60')]

BO['rough']='The hoop has no wobble yet.'; GI['rough']='The kite string is one straight pull.'; MD['rough']='The tea set is small.'; CO['rough']='The knife is thin at this size.'; DW['rough']='The tattoos are plain bands.'; FD['rough']='The bow is one pixel thin.'; FM['rough']='The river itself is not drawn.'; CH['rough']='The coach seat is a plain box.'; LL['rough']='The ladder rungs are thin.'
