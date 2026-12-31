"""More working folk, one: weaver, barber, cooper, rope maker."""
from land import *
CAST={}
def rod_(S,a,b,r,m): S.cone(a,b,r,r,m)
def post(F,x,z,h,r=1.3,m=WOOD): F.S.cone(G_(F,x,1,z),G_(F,x,h,z),r,r,m)
# ================================================================ WEAVER: tiny old woman, mustard shawl, long plum skirt, a drop spindle that never stops
WTEAL=M('2f6a62'); MUST=M('d29a2c'); PLM=M('6a3f62'); SILV2=M('c9c2bc'); THRD=M('efe4c8'); STRIPE=[M('b8412f'),M('efe4c8'),M('2f5f8a'),M('d8a02c')]
def spindle(F,L=10,a=0,h=1):
    S=F.S; w=F.w[h]; q=w-V(0,L,0); S.cone(w,q,.4,.4,THRD); S.ell(q-V(0,.8,0),F.Rp@ry(a),(3.2,1.3,3.2),WOOD); S.ell(q-V(0,2.4,0),F.Rp,(2.4,1.9,2.4),STRIPE[0]); S.cone(q,q-V(0,6.4,0),.7,.45,WOODL); S.ell(F.w[-1]+V(0,1.4,0),F.Rp,(2.6,2.3,2.6),THRD); S.cone(F.w[-1],w,.35,.35,THRD)
def loom(F,n=4,x=15,y=18,W=20,H=15,pick=0):
    S=F.S; c=G_(F,x,y,0); R=F.Rp@rz(34)@ry(-16); P=lambda dy,dz,dx=0:c+R@V(dx,dy,dz)
    for a,b in(((-H/2,-W/2),(-H/2,W/2)),((H/2,-W/2),(H/2,W/2)),((-H/2,-W/2),(H/2,-W/2)),((-H/2,W/2),(H/2,W/2))): S.cone(P(*a),P(*b),1.2,1.2,WOODL)
    for i in range(8): z=-W/2+2+i*(W-4)/7; rod_(S,P(-H/2,z),P(H/2,z),.65,THRD)
    for i in range(n): S.box(P(-H/2+2.0+i*2.5,0),R,(.8,1.25,W/2-1.2),.2,STRIPE[i%4])
    w=F.w[1]; S.box(w+F.Rp@V(.6,0,0),F.Rp,(1.0,.8,3.4),.4,WOOD); S.cone(w,P(-H/2+2.0+n*2.5,pick*(W/2-2)),.35,.35,STRIPE[n%4])
def clothup(F,dz=0):
    a=F.w[1]; b=F.w[-1]; G=np.zeros((7,7,3))
    for i in range(7):
        for j in range(7): u=j/6; t=i/6; G[i,j]=a*(1-u)+b*u+V(0,.6-20*t,0)+F.Rp@V(1.2+math.sin(u*9+dz)*1.1*t,0,0)
    F.S.cloth(G,.7,C_(STRIPE[1],(lambda u,w:(np.floor(w*9)%3==0),STRIPE[0]),(lambda u,w:(np.floor(w*9)%3==2),STRIPE[2]),(lambda u,w:w>.92,STRIPE[3])),.3); rod_(F.S,a,b,1.0,WOODL)
def yarnball(S,c,r,m): S.ell(c,np.eye(3),(r,r,r),m); S.ring(c,frame(V(1,.6,0),V(0,.4,1)),r*.92,.45,THRD); S.ring(c,frame(V(.3,1,.2),V(1,-.3,.6)),r*.92,.45,THRD)
def tangle(F,k=0):
    S=F.S; b=F.b
    for i,(y,m) in enumerate(((b.tl*.75,STRIPE[0]),(b.tl*.35,STRIPE[2]),(1,STRIPE[3]))):
        S.ring(F.C(.5,y,0),frame(F.Rc[:,0],nrm(F.Rc@V(0,(.35,-.3,.22)[i],1))),b.sw+2.6+(k if i==1 else 0),.6,m)
    yarnball(S,G_(F,15+2*k,4.2,6),4.0,STRIPE[0]); S.chain([G_(F,15+2*k,4.2,6),G_(F,9,1,2),F.C(8,2,0)],[.5,.5,.5],STRIPE[0],.2)
def yarnbasket(F):
    S=F.S; c=G_(F,-14,4.6,10); drum(S,c-V(0,4.2,0),F.Rp,8,5.6,7.0,WOODL)
    for i,(dx,dz) in enumerate(((-2.6,-1.5),(2.6,-.5),(0,2.8))): yarnball(S,c+F.Rp@V(dx,5.4,dz),3.4,STRIPE[(0,2,3)[i]])
CAST['weaver']=person('Weaver','gran','pale',h_bun('part',4.4,(-8.4,5.0),tie=STRIPE[0]),'bdb5b0',title='one thread at a time, and she counts them',trunk=T_(WTEAL,(vneck(18.5,5,.8),THRD)),seat=PLM,colour=(150,104,30),browm=SILV2,
  legs=dict(kind='stocking',m=THRD,shoe='shoe',boot=LEA),arms=dict(kind='long',m=WTEAL,cuff=THRD),face=dict(nose='button',age=1,fat=.3,eye=(74,96,120),blush=1),
  extras=[sskirt(PLM,L=.84,flare=6,fold=10,depth=.14),sapron(C_(THRD,(lambda u,w:(w>.80)&(w<.86),STRIPE[0]),(lambda u,w:(w>.89)&(w<.93),STRIPE[2])),L=.64,w=52,flare=4.4,tie=STRIPE[0]),shawl(MUST,.9)])
WV=CAST['weaver']; wh=dict(hR=(.50,-.16,.06),eR=(-.3,-.8,1),gR='finger',hL=(.42,-.56,.0),eL=(-.4,-.6,1),held=(spindle,12)); WV['hold']=dict(wh); WV['stand']=dict(wh); WV['gait']=dict(step=.20,up=.08,sway=4,arm=.16,lean=5); WV['holdw']=lambda i,s:dict(hR=(.50,-.16+(0,.04,0,.04)[i],.06),held=(spindle,11,i*40))
wsit=lambda **k:P_(dict(yaw=50,bob=-10,sit=1,lean=4,hpitch=-12,mouth='flat',fR=(.44,0,.3),fL=(.38,0,.3),kR=(.6,1,.45),kL=(.6,1,.45),eR=(-.4,-.5,1),eL=(-.4,-.5,1),gL='open'),k)
WV['rows']=[('Works the loom',[wsit(hR=(.66,-.42,r[0]),hL=(.64,-.50,-.14),held=[(stool,13),(loom,n,19,22,20,15,r[1])]) for r,n in(((.14,.8),4),((-.18,0),4),((-.40,-.8),5))],'14 10 14'),
 ('Spins the wool',[P_(yaw=56,hpitch=-14,mouth='flat',hR=(.50,.10,.04),eR=(-.3,-.8,1),gR='finger',hL=(.42,-.36,.0),eL=(-.4,-.6,1),held=(spindle,L,a)) for L,a in((8,0),(14,45),(20,90))],'10 10 16'),
 ('Holds up the cloth',[P_(yaw=68,lean=-3,hpitch=4,eye='open',mouth='smile',hR=(.62,.02,.34),hL=(.62,.02,.34),eR=(-.1,-1,.6),eL=(-.1,-1,.6),held=(clothup,0)),P_(yaw=68,lean=-4,hpitch=8,eye='happy',mouth='smile',htilt=7,hR=(.62,.10,.34),hL=(.62,.04,.34),eR=(-.1,-1,.6),eL=(-.1,-1,.6),held=(clothup,1.6))],'36 44'),
 ('Lost the end',[P_(yaw=58,hpitch=-20,lean=14,eye='side',brow=2,mouth='wobble',hR=(.56,-.50,.02),hL=(.30,-.66,.16),gR='finger',held=(tangle,0)),P_(yaw=64,hpitch=8,lean=-4,eye='shut',brow=1,mouth='frown',hR=(.16,.20,.20),eR=(-.4,-.6,1),gR='open',hL=(.16,-.80,.16),held=(tangle,1.4))],'30 40'),
 ('Counts threads',[wsit(yaw=58,hpitch=-16,htilt=6,eye=e,mouth=m,hR=(.64,-.40,r),hL=(.58,-.52,-.10),gR='finger',held=[(stool,13),(loom,4,19,22,20,15,.6)]) for r,e,m in((.04,'squint','flat'),(-.14,'squint','talk'),(-.30,'open','flat'))],'18 18 30')]+FEEL()
# ================================================================ BARBER: a thin man, oiled hair, a moustache with its own opinions, striped waistcoat, towel over the arm
BWINE=M('7e2f3c'); BWINED=M('57202c'); BSHIRT=M('e9e0cc'); BTROU=M('3b3440'); BLADE=Mat('44485a 6b7286 9aa3b4 ccd3dc f4f8fa',gloss=.5,bias=.1)
def shears(F,o=1,h=1):
    S=F.S; w=F.w[h]+F.Rp@V(2.2,.6,0); D=nrm(F.Rp@V(1,.12,0))
    for k in(1,-1):
        u=nrm(D+F.Rp@V(0,.34*o*k+.03*k,0)); S.cone(w,w+u*10,1.0,.45,BLADE); q=w-u*3.0; S.ring(q,frame(F.Rp[:,0],F.Rp[:,1]),1.7,.6,BRASS)
def comb_(F,h=-1): S=F.S; c=F.w[h]+F.Rp@V(2.0,1.4,0); S.box(c,F.Rp,(4.4,.8,.7),.3,LEAD); [S.cone(c+F.Rp@V(-3.6+1.45*i,0,0),c+F.Rp@V(-3.6+1.45*i,-2.4,0),.4,.3,LEAD) for i in range(6)]
def towel(F,h=-1):
    a=F.w[h]-nrm(F.a[h])*3.4; D=nrm(F.a[h]); side=nrm(np.cross(D,V(0,1,0))); G=np.zeros((5,3,3))
    for i in range(5):
        for j in range(3): G[i,j]=a+D*(j-1)*3.2+V(0,2.2-(0,0,3,7,11)[i],0)+side*(2.0 if i else 0)*(1 if h>0 else -1)
    F.S.cloth(G,.9,C_(WHITE,(lambda u,w:(w>.74)&(w<.84),RED)),.3)
def razorwork(F,k=0.3):
    S=F.S; a=F.W(F.b.be[0]*.9,2.0,0); b=F.w[-1]; S.chain([a,b],[1.7,1.7],LEA,.2); D=nrm(b-a); q=a+(b-a)*k+F.Rp@V(0,1.6,0); S.box(q,frame(D,V(0,1,0)),(3.6,1.0,.6),.3,BLADE); S.cone(q+D*3.4,F.w[1],.8,.9,WOOD)
def lather(F,i=0):
    S=F.S; c=F.w[-1]+V(0,2.6,0); S.ell(c,F.Rp,(4.6,2.8,4.6),STEEL); puffs(F,c+V(0,2.8+i*.8,0),7+i*3,3.2+i*.7,1.5,WHITE,seed=3+i); a=i*2.1; w=F.w[1]; t=c+F.Rp@V(math.cos(a)*1.6,2.6,math.sin(a)*1.6); S.cone(w,t,.9,.9,WOOD); S.ell(t,F.Rp,(1.7,1.9,1.7),WHITE if i else LEA)
def mirror(F,h=1,glint=0):
    S=F.S; w=F.w[h]; c=w+V(0,9.0,0); S.cone(w-V(0,2.6,0),w+V(0,3.2,0),1.2,1.1,BRASS); R=F.Rp@ry(34); S.ell(c,R,(1.1,6.6,5.6),BRASS); S.ell(c+R@V(.9,0,0),R,(.6,5.3,4.4),BLADE); S.ell(c+R@V(1.5,2.2-glint*3,1.6-glint*2),R,(.35,1.6,.8),WHITE)
CAST['barber']=person('Barber','lean','olive',lambda F:(cap(F,1.0),F.S.ell(F.P(3.6,7.0,2.4),F.Rh@rz(24),V(3.6,2.0,3.2)*F.b.hs,F.hairm,1.0)),'1b1518',title='hears it all, repeats most of it',trunk=T_(BSHIRT,(lambda x,y,z:(np.abs(z)<9)&(y<18)&~((x>0)&(np.abs(z)<(y-9)*.55)),BWINE),(lambda x,y,z:(y<18)&(np.abs((z%2.6)-1.3)<.36)&~((x>0)&(np.abs(z)<(y-9)*.55)),BWINED),(lambda x,y,z:(x>0)&(np.abs(z)<.6)&(y<9)&((y%3.4)<1.0),GOLD),(lambda x,y,z:(x>0)&(np.abs(z)<1.3)&(y>16)&(y<19.6),BTROU)),seat=BTROU,colour=(126,47,60),
  legs=dict(m=BTROU,shoe='shoe',boot=LEAD),arms=dict(kind='rolled',m=BSHIRT,cuff=WHITE),beard=moustache(1.45,.1,curl=2.6),face=dict(nose='hook',eye=(62,46,34)),
  extras=[belt(BTROU,2.6,1.1,buckle=BRASS),pouch(LEA,1,.4,.6,.9)])
BB=CAST['barber']; bh=dict(hR=(.30,-.52,.18),eR=(-.6,-.4,1),hL=(.42,-.48,.02),eL=(-.5,-.4,1),held=[(shears,0),(towel,)]); BB['hold']=dict(held=(towel,),hL=(.42,-.48,.02),eL=(-.5,-.4,1)); BB['stand']=dict(bh); BB['gait']=dict(step=.29,up=.12,arm=.26,lean=1)
BB['holdw']=lambda i,s:dict(hL=(.42,-.48,.02),held=(towel,))
bs=lambda **k:P_(dict(yaw=36,fR=(-.12,0,.18),fL=(.16,0,.18),eR=(-.4,-.6,1),eL=(-.4,-.6,1)),k)
BB['rows']=[('Snips',[bs(lean=8,hpitch=-6,mouth='flat',hR=(.70,.04,-.04),hL=(.66,.16,-.10),gL='finger',eye=e,held=[(shears,o),(comb_,)]) for o,e in((1,'open'),(0,'squint'),(1,'open'))],'9 9 14'),
 ('Strops the razor',[bs(yaw=40,lean=10,hpitch=-18,mouth='flat',hR=(.50+d,-.30+d*.45,.02),hL=(.62,-.20,-.06),held=(razorwork,k)) for d,k in((-.10,.30),(.12,.72))],'8 8'),
 ('Whips the lather',[bs(yaw=54,hpitch=-8,eye='happy',mouth='o' if i==1 else 'smile',hR=(.54+.04*math.cos(i*2.1),-.12,-.14),hL=(.52,-.32,-.04),held=(lather,i)) for i in range(3)],'10 10 16'),
 ('Shows the mirror',[P_(yaw=62,lean=-4,hpitch=2,htilt=t,eye=e,brow=b,mouth=m,hR=(.34,-.14,.66),eR=(-.1,-1,.6),hL=(.16,-.62,.36),eL=(-.8,-.2,1),gL='palm',held=[(mirror,1,g),(towel,)]) for t,e,b,m,g in((0,'open',2,'smile',0),(-7,'happy',1,'grin',1))],'40 44'),
 ('Twirls the moustache',[P_(yaw=58,lean=-3,hpitch=6,eye=e,brow=b,mouth='smirk',hR=(.50,.20,-.20+d),eR=(-.1,-1,.8),gR='finger',hL=(-.02,-.66,.22),eL=(-.4,0,1),htilt=h) for d,e,b,h in((0,'side',2,0),(.12,'shut',1,8))],'24 40')]+FEEL()
# ================================================================ COOPER: round, red-bearded, leather apron, a mallet; the barrel is nearly his own shape
CGRN=M('4f6b3a'); CGRND=M('33482a'); HIDE=M('8f5a32'); HIDED=M('6a4022'); STAVE=Mat('5a3418 82522a a87442 c99a5e e4bd80',pat=lambda l,loc,n,info:l+.13*np.sin(np.arctan2(loc[:,2],loc[:,0])*14)); HOOP=Mat('1c1c22 383840 55545c 7a777c a8a4a2',gloss=.3); RBEARD='b4501f'
def barrel(F,c,R=None,H=24,r0=8.2,r1=10.4,hoops=4):
    """base at c, standing on its axis R[:,1]"""
    S=F.S; R=F.Rp if R is None else R; U=R[:,1]; drum(S,c,R,H/2,r0,r1,WOODL,3); drum(S,c+U*H/2,R,H/2,r1,r0,WOODL,3)
    for t in ((.08,.30,.70,.92) if hoops==4 else (.08,.30,.92)): r=r0+(r1-r0)*(1-abs(t-.5)*2); S.add(5,[*(c+U*H*t),*R[:,0],*R[:,2],r+.25,.95,1.0],c+U*H*t,r*1.5,HOOP)
    for i in range(10):
        a=i*math.pi/5+.2; q=lambda t,r:c+U*H*t+R[:,0]*math.cos(a)*r+R[:,2]*math.sin(a)*r; S.chain([q(.05,r0+.15),q(.5,r1+.15),q(.95,r0+.15)],[.32]*3,LEAD,.1)
    S.ell(c+U*(H+.2),R,(r0*.80,.6,r0*.80),WOOD)
def stand_barrel(x=25,z=2,H=29,hoops=4): return lambda F:barrel(F,G_(F,x,.6,z),H=H,r0=9.4,r1=11.8,hoops=hoops)
def mallet(F,h=1,d=(.3,1,0),L=10): w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*3,w+D*L,1.1,1.1,WOODL); t=w+D*(L+2); X=nrm(np.cross(D,F.Rp@V(0,0,1))); drum(S,t-X*4.4,frame(F.Rp[:,2],X),8.8,3.2,3.2,WOOD,3)
def driver(F,hit=0):
    S=F.S; a=F.w[-1]; t=G_(F,21,34.0,2); S.cone(a+F.Rp@V(-1,1.4,0),t,1.2,1.4,IRON)
    if hit: bits(F,t+V(0,1,0),7,6,SPARK,4,.8)
def lyingbarrel(F,turn=0):
    R=F.Rp@rx(90); c=G_(F,23,9.6,-11); barrel(F,c,R@ry(turn),H=22,r0=7.6,r1=9.4)
def keg(F): barrel(F,G_(F,-5,.6,0),H=18,r0=9.6,r1=12.0,hoops=3)
def tankard(F,h=1):
    S=F.S; c=F.w[h]+F.Rp@V(2.4,-1.0,0); drum(S,c,F.Rp,7.4,3.0,3.3,WOOD,3); [S.add(5,[*(c+V(0,y,0)),*F.Rp[:,0],*F.Rp[:,2],3.4,.55,1.0],c,6,HOOP) for y in(1.4,5.8)]; S.ell(c+V(0,8.0,0),F.Rp,(3.0,1.8,3.0),WHITE); S.ring(c+F.Rp@V(-3.4,3.6,0),frame(F.Rp[:,0],V(0,1,0)),2.2,.7,WOOD)
def hooproll(F,k=0):
    S=F.S; c=(F.w[1]+F.w[-1])/2+F.Rp@V(1,0,0); S.ring(c,frame(F.Rp@V(1,0,0),F.Rp@V(0,0,1)) if k else frame(F.Rp@V(0,0,1),V(0,1,0)),9.6,1.1,HOOP)
CAST['cooper']=person('Cooper','stout','rosy',h_under(4.2,az=(-118,118)),RBEARD,title='holding it all in is the whole job',trunk=T_(CGRN,(vneck(21,6,.8),M(SKINS['rosy']))),seat=M('6d5a44'),colour=(72,100,52),bodyx=dict(bust=0),
  legs=dict(m=M('6d5a44'),shoe='boot',boot=LEAD),arms=dict(kind='rolled',m=CGRN,cuff=M('6d8a52')),beard=beard(4.6,1.1,True),face=dict(nose='bulb',fat=1.0,eye=(78,120,84),blush=1),
  extras=[lambda F:None if F.p.get('sit') else sapron(C_(HIDE,(lambda u,w:w>.93,HIDED),(lambda u,w:patch(u,w,.66,.40,.13,.09),HIDED)),L=.66,w=58,flare=4.4,tie=HIDED)(F),belt(LEA,4.0,1.5,buckle=BRASS)])
CO=CAST['cooper']; co=dict(hR=(.10,-.80,.34),eR=(-.6,-.1,1),held=(mallet,1,(.62,-.76,.1),9)); CO['hold']=dict(co); CO['stand']=dict(co,hL=ONEHIP['hR'],eL=ONEHIP['eR']); CO['gait']=dict(step=.22,up=.09,bob=1.3,sway=4,arm=.24)
CO['holdw']=lambda i,s:dict(held=(mallet,1,(.62,-.76,.1),9))
cw=lambda **k:P_(dict(yaw=28,fR=(-.14,0,.2),fL=(.18,0,.2),eR=(-.3,-.5,1),eL=(-.3,-.5,1)),k)
CO['rows']=[('Drives the hoop',[cw(lean=-6,hpitch=0,mouth='flat',hR=(.20,.70,.20),hL=(.66,-.06,-.04),eR=(.0,-.3,1),held=[(stand_barrel(),),(driver,),(mallet,1,(-.55,.83,0),10)]),cw(lean=12,hpitch=-12,mouth='grin',brow=-1,hR=(.56,-.04,.0),hL=(.66,-.14,-.04),held=[(stand_barrel(),),(driver,),(mallet,1,(.93,-.36,0),10)]),cw(lean=16,hpitch=-14,bob=-1,eye='wince',mouth='flat',hR=(.58,-.12,.0),hL=(.66,-.16,-.04),held=[(stand_barrel(),),(driver,1),(mallet,1,(.84,-.54,0),10)])],'16 6 14'),
 ('Rolls a barrel',[P_(p,lean=20,hpitch=-6,mouth='flat',hR=(.70,-.52,.04),hL=(.70,-.52,.04),eR=(-.3,-.6,1),eL=(-.3,-.6,1),gR='open',gL='open',yaw=16,held=(lyingbarrel,i*27)) for i,p in enumerate(walk(16,CO))],'10 10 10 10'),
 ('Looks inside',[cw(lean=34,hpitch=-26,bob=-3,mouth='o',hR=(.64,-.60,.14),hL=(.64,-.60,.14),gR='open',gL='open',held=(stand_barrel(23,2,27),)),cw(lean=8,hpitch=4,eye='wince',brow=1,mouth='wobble',hR=(.62,-.58,.14),hL=(.20,-.40,.20),gR='open',gL='open',held=(stand_barrel(23,2,27),))],'40 36'),
 ('Sits and drinks',[P_(yaw=28,bob=-13,sit=1,lean=-4,hpitch=4,fR=(.40,0,.44),fL=(.36,0,.44),kR=(.6,1,.7),kL=(.6,1,.7),hR=(.50,-.30,.10),eR=(-.2,-1,.8),hL=(.30,-.56,.20),eL=(-.6,-.3,1),mouth='smile',eye='shut' if i else 'open',held=[(keg,),(tankard,)]) if i==0 else P_(yaw=28,bob=-13,sit=1,lean=-12,hpitch=20,fR=(.40,0,.44),fL=(.36,0,.44),kR=(.6,1,.7),kL=(.6,1,.7),hR=(.34,.14,-.20),eR=(.1,-1,.8),hL=(.30,-.56,.20),eL=(-.6,-.3,1),mouth='flat',eye='shut',held=[(keg,),(tankard,)]) for i in(0,1)],'36 44'),
 ('Tries the last hoop',[cw(yaw=48,lean=6,hpitch=-8,mouth=m,brow=b,eye=e,hR=(.66,y,.20),hL=(.66,y,.20),held=[(stand_barrel(23,4,27,3),),(hooproll,k)]) for y,m,b,e,k in((.0,'flat',0,'open',1),(-.20,'wobble',1,'wince',1),(-.30,'grin',-1,'happy',1))],'18 24 36')]+FEEL()
# ================================================================ ROPE MAKER: a tall young woman with forearms like hawsers, a coil over one shoulder, hemp at her hip
RUST=M('a8522c'); SEA=M('2c5a6e'); SEAD=M('1c3c4c'); HEMP=Mat('5c4420 85672f ad8b48 d0b06a ecd596',pat=lambda l,loc,n,info:l+.17*np.sin((loc[:,0]+loc[:,1]+loc[:,2])*3.2))
def coil(F):
    b,S=F.b,F.S; t=b.tl
    for k in range(3):
        P=[]
        for i in range(7):
            u=i/6; z=(b.sw*.86)-(b.sw+b.be[2]*.7)*u; y=t*(1.0-.86*u)+(k-1)*3.1; X=max(b.ch[0]*math.sqrt(max(.05,1-((y-t*.8)/b.ch[1])**2-(z/b.ch[2])**2*.7)),b.be[0]*math.sqrt(max(.05,1-((y-t*.36)/b.be[1])**2-(z/b.be[2])**2*.7)))+1.3+k*.35; P.append(F.C(X,y,z))
        back=[F.C(-b.be[0]*.9,t*.20+(k-1)*3.1,-b.be[2]*.7),F.C(-b.ch[0]-1.4,t*.62+(k-1)*3.1,.5),F.C(-b.ch[0]*.7,t*1.02+(k-1),b.sw*.7)]; S.chain([F.C(-1,t+2.6+k*.7,b.sw*.80+k*.6)]+P+back+[F.C(-1,t+2.6+k*.7,b.sw*.80+k*.6)],[1.4]*12,HEMP,.1)
def hemphank(F):
    S=F.S; q=F.W(1.5,.0,-(max(F.b.pz,F.b.be[2])+2.4)); [S.chain([q+F.Rp@V(k*.9,1,0),q+F.Rp@V(k*1.6,-7,-.6*abs(k)),q+F.Rp@V(k*2.3,-13,-1.0*abs(k))],[1.2,1.5,.6],M('e2c67c'),.3) for k in(-2,-1,0,1,2)]; S.ring(q+V(0,.6,0),frame(F.Rp[:,0],F.Rp[:,2]),2.2,.8,LEA)
def crankpost(F,a=0,x=31):
    S=F.S; post(F,x,-1,38,2.2); S.box(G_(F,x,1.2,0),F.Rp,(6,1.2,8),.4,WOOD); c=G_(F,x,38,2.4); Q=frame(F.Rp[:,0],V(0,1,0)); S.ring(c,Q,8.0,1.2,WOODL); S.ell(c,F.Rp,(2,2,2),IRON); P=lambda t,r:c+F.Rp@V(math.cos(t)*r,math.sin(t)*r,0)
    for i in range(4): S.cone(c,P(a+i*math.pi/2,8),.75,.75,WOODL)
    S.cone(P(a+.8,6),P(a+.8,6)+F.Rp@V(0,0,4.6),1.1,1.1,IRON); m=(F.w[1]+F.w[-1])/2
    for k in range(3):
        ph=a*3+k*2.094; e=P(a+2.6+k*.5,3.4); S.chain([e]+[e*(1-t)+m*t+F.Rp@V(0,math.sin(ph+t*11)*2.2*(1-t*.4),math.cos(ph+t*11)*2.2*(1-t*.4)) for t in(.2,.4,.6,.8)]+[m],[.75]*6,HEMP,.1)
def rope_(S,P,r=1.3): S.chain(P,[r]*len(P),HEMP,.1)
def taut(F,sag=0,x=30,h=34):
    S=F.S; post(F,x,0,h+4,2.4); S.ring(G_(F,x,h,0),frame(F.Rp[:,0],F.Rp[:,2]),3.0,1.3,HEMP); a=F.w[-1]; b=F.w[1]; e=G_(F,x-2,h,0); mid=(a+e)/2-V(0,sag,0); rope_(S,[e,mid,a,b,b+F.Rp@V(-5,-6,0),b+F.Rp@V(-6,-16,2)],1.3)
def skiprope(F,under=0):
    a=F.w[1]; c=F.w[-1]; top=(a[1]+c[1])/2; P=[]
    for i in range(11):
        u=i/10; q=a*(1-u)+c*u; h=math.sin(math.pi*u)**.55; P.append(q+V(0,(-(top-1.0) if under else 40)*h,0)+F.Rp@V(5*h,0,0))
    rope_(F.S,P,.9)
def knot_(F,k=0):
    S=F.S; a=F.w[1]; b=F.w[-1]; m=(a+b)/2+F.Rp@V(2.4,0,0)
    if k<2: S.ring(m+V(0,1.0,0),frame(F.Rp@V(.35,0,1),V(0,1,0)),5.4-2*k,1.2,HEMP)
    else: S.ell(m,F.Rp,(3.0,3.0,3.4),HEMP); S.ring(m,frame(F.Rp@V(0,0,1),V(.3,1,0)),3.0,.9,HEMP)
    rope_(S,[b+F.Rp@V(-2,-12,-1),b,m,a,a+F.Rp@V(-2,-12,1)])
def flatcoil(F,n=3,x=18,z=6):
    for i in range(n): F.S.ring(G_(F,x,1.6+i*2.3,z),frame(F.Rp[:,0],F.Rp[:,2]),8.6-i*.5,1.3,HEMP)
def coiling(F,n=1):
    S=F.S; a=F.w[-1]; [S.ring(a-V(0,6.4,0)+F.Rp@V(i*.9,-i*.7,0),frame(F.Rp@V(.25,0,1),V(0,1,0)),6.6,1.0,HEMP) for i in range(n)]; rope_(S,[a,F.w[1],F.w[1]+F.Rp@V(3,-14,2),G_(F,15,2,5)],1.0); flatcoil(F,4-n,15,6)
CAST['rope_maker']=person('Rope maker','woman','brown',h_braid('part',9,RUST,1),'241612',title='at the end of it more often than most',trunk=T_(RUST,(vneck(20,4,.9),M(SKINS['brown']))),seat=SEA,colour=(38,86,106),bodyx=dict(hip=39,tl=21,sw=8.4,limb=1.02,hand=1.08,ch=(5.4,7.2,7.4),ua=12,fa=11.6),
  legs=dict(m=SEA,baggy=1,tuck=1,shoe='boot',boot=LEA),arms=dict(kind='short',m=RUST,cuff=M('c9713f'),wrap=LEA),hat=bandana(M('d8a53a')),face=dict(nose='broad',eye=(60,40,28),lash=1,earring=BRASS,jaw=1.0),
  extras=[belt(SEAD,3.4,1.6,knot=True),hemphank,coil])
RM=CAST['rope_maker']; RM['stand']=dict(BEHIND); RM['gait']=dict(step=.28,up=.13,arm=.34,lean=3,sway=2); RM['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
rm=lambda **k:P_(dict(yaw=24,fR=(-.20,0,.2),fL=(.24,0,.2),eR=(-.4,-.6,1),eL=(-.4,-.6,1)),k)
RM['rows']=[('Twists the strands',[rm(lean=4+2*i,hpitch=-4,mouth='flat',hR=(.42,-.26+.03*math.sin(a),.04),hL=(.62,-.22+.03*math.sin(a),-.08),held=(crankpost,a)) for i,a in enumerate((0,.7,1.4))],'10 10 10'),
 ('Pulls it tight',[rm(lean=a,hpitch=p,bob=b,mouth=m,eye=e,brow=br,fR=(-.34,0,.2),fL=(.30,0,.2),hR=(.34,-.30,.10),hL=(.66,-.20,-.06),held=(taut,s)) for a,p,b,m,e,br,s in((6,-6,0,'flat','open',0,5),(-16,6,-4,'grin','wince',-1,0))],'24 34'),
 ('Ties a knot',[P_(yaw=56,lean=4,hpitch=-18 if i<2 else 2,eye='open' if i<2 else 'happy',mouth='flat' if i<2 else 'grin',hR=(.52,-.24,(-.02,-.14,.06)[i]),hL=(.52,-.24,(-.02,-.14,.06)[i]),eR=(-.3,-.6,1),eL=(-.3,-.6,1),held=(knot_,i)) for i in range(3)],'16 16 40'),
 ('Coils it up',[P_(yaw=48,lean=6,hpitch=-10,mouth='flat',hR=r,hL=(.50,-.16,.04),eR=(-.4,-.4,1),eL=(-.4,-.5,1),held=(coiling,n)) for r,n in(((.52,-.20,-.20),1),((.30,.06,.46),2),((.52,-.20,-.20),3))],'14 14 20'),
 ('Skips with the end',[P_(yaw=62,bob=b,hpitch=4,eye='happy',mouth='laugh',fR=(.02,f,.14),fL=(-.02,f,.14),hR=(.14,-.62,.62),hL=(.14,-.62,.62),eR=(-.5,-.3,1),eL=(-.5,-.3,1),held=(skiprope,i)) for i,(b,f) in enumerate(((3.2,.22),(-1.8,0)))],'14 14')]+FEEL()
