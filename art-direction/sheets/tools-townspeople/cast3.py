"""Learning, rank and age, for any story: scholar, teacher, noble lady, noble gentleman, elder woman, elder man, merchant, traveller."""
from cast2 import *
CAST={}
# ---------------------------------------------------------------- more clothes and things
def cloak(m,L=.80,open_=62,flare=3.0,cape=None,clasp=BRASS,fold=6,rag=0,depth=.08):
    def go(F):
        b,S=F.b,F.S; y=b.tl*.96; o=F.C(-1.0,y,0); L_=(b.hip+y)*L; L_=min(L_,o[1]-1.2) if F.p.get('sit') else L_; tube(F,o,F.Rp@rz(-F.p.lean*.5-b.hunch*.3),b.ch[0]*1.22,b.sw+3.4*b.limb,L_,flare*F.p.flare,m,open_,360-open_,rows=6,cols=26,fold=fold,depth=depth,rag=rag,nk=1.0)
        c=cape or m; g=S.grp(); S.ell(F.C(-.6,b.tl*.94,0),F.Rc,(b.ch[0]*1.26,5.2,b.sw+3.8*b.limb),c,2.5,g,'shawl'); S.ell(F.C(-.6,b.tl*1.08,0),F.Rc,(b.ch[0]*1.0,3.4,b.sw*.8),c,2.5,g,'shawl')
        if clasp: S.ell(F.C(b.ch[0]*1.16,b.tl*.92,0),F.Rc,(1.0,1.5,1.5),clasp)
    return go
def robe(m,L=.88,open_=9,flare=4.0,fold=6,trim=None,depth=.07): return coat(m,L=L,open_=open_,flare=flare,fold=fold,depth=depth)
def cravat(m): 
    def go(F): b=F.b; S=F.S; S.ell(F.C(b.ch[0]*.80,b.tl*1.04,0),F.Rc,(1.8,1.7,2.4),m); S.chain([F.C(b.ch[0]*.96,b.tl*.98,0),F.C(b.ch[0]*1.06,b.tl*.80,.6),F.C(b.ch[0]*1.02,b.tl*.66,.2)],[1.5,2.3,1.5],m,.6)
    return go
def ruff(m,r=5.2):
    def go(F): F.S.add(5,[*(F.nb+F.Rc@V(.4,.6,0)),*F.Rc[:,0],*F.Rc[:,2],r*F.b.hs,1.5,1.0],F.nb,10,m)
    return go
PAPER=Mat('a8946c d0bd93 ecdcb4 f8eecf fffbe8',bias=.12)
def openbook(F,m=RED):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.6,2.2,0); book(F,c,F.Rp@rz(38),4.6,8.0,m,True)
def books(F,n=5):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.0,1.8,0); M_=[RED,M('3f5c7a'),M('5a6e3c'),OCH,M('6b4a6e'),TEALW]
    for i in range(n): R=F.Rp@ry((i*37%17)-8); q=c+V(0,2.6*i,0); F.S.box(q,R,(5.0-.2*(i%3),1.15,6.6-.4*(i%2)),.4,M_[i%6]); F.S.box(q+R@V(.5,0,0),R,(4.8-.2*(i%3),.7,6.2-.4*(i%2)),.2,PAPER)
def quill(F): q=F.P(-1.2,2.6,7.2); F.S.chain([q,q+F.Rh@V(-3.4,4.2,.8)*F.b.hs,q+F.Rh@V(-7.0,6.4,1.0)*F.b.hs],[.55,1.35,.3],WHITE,.3)
# ================================================================ SCHOLAR
VERD=M('3f6a5c'); VERDD=M('2a4a42'); GOLD=M('c49a3e')
CAST['scholar']=person('Scholar','lean','brown',h_curly(2.5,seed=5,vol=.98),'2a1c1c',title='it’s here somewhere, I had it in my hand',trunk=T_(VERD,(vneck(22.5,9,.42),CREAM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-(y-13)*.42)<.9)&(y>12),GOLD)),seat=VERD,colour=(44,96,80),
  legs=dict(m=LEAD,shoe='slipper',boot=RED),arms=dict(kind='long',wide=1,cuff=GOLD),face=dict(nose='long',eye=(84,56,36),glasses=BRASS),
  extras=[robe(C_(VERD,(lambda u,w:(w>.93)|(u<.035)|(u>.965),GOLD),(lambda u,w:patch(u,w,.2,.62,.03,.06),VERDD)),L=.88,open_=7,flare=4.4),belt(RED,4.0,1.3,knot=False),lambda F:F.S.chain([F.W(F.b.be[0]+.8,3.6,2),F.W(F.b.be[0]+2.0,-3.5,3),F.W(F.b.be[0]+2.8,-12,3.4)],[.9,1.2,1.5],RED,.4),quill])
SC=CAST['scholar']; SC['stand']=dict(hR=(.42,-.34,-.24),eR=(-.2,-.8,1),hL=(.44,-.50,-.34),eL=(-.3,-.5,1),htilt=4); SC['gait']=dict(step=.24,sway=1)
rd=dict(hR=(.52,-.34,.02),hL=(.52,-.34,.02),eR=(-.6,-.7,.7),eL=(-.6,-.7,.7),gR='palm',gL='palm',held=(openbook,),hpitch=-14)
SC['rows']=[('Reads',[P_(rd,yaw=60,mouth='flat'),P_(rd,yaw=60,hyaw=-6,mouth='smile'),P_(rd,yaw=60,hpitch=-8,hyaw=6,eye='wide',brow=2,mouth='oh')],'50 50 24'),('Reads as he walks',carry(SC,rd,20),'9 9 9 9'),
 ('Too many books',[P_(p,dict(hR=(.56,-.62,.0),hL=(.56,-.62,.0),eR=(-.6,-.2,.8),eL=(-.6,-.2,.8),held=(books,5+0*i),lean=-6,hpitch=4,eye='side' if i%2 else 'open',brow=1)) for i,p in enumerate(walk(24,SC))],'9 9 9 9'),
 ('Found it!',[P_(REST,yaw=60,lean=-3,hpitch=8,eye='wide',brow=2,mouth='grin',hL=(.42,.34,.34),eL=(-.2,-1,.6),gL='finger',hR=(.44,-.50,-.06),eR=(-.4,-.7,.9),held=(lambda F:book(F,F.w[1]+F.Rp@V(1.5,2.2,0),F.Rp@ry(20)@rz(12),3.8,5.0,RED),))],'50'),
 ('Cleans his glasses',[P_(yaw=64,hpitch=-10,eye='shut',hR=(.44,-.30,-.16),hL=(.46,-.34,-.20),eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(cloth_,-1,CREAM,6)),P_(yaw=64,hpitch=-10,eye='shut',hR=(.46,-.34,-.20),hL=(.46,-.26,-.18),eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(cloth_,-1,CREAM,6))],'12 12')]+FEEL()+[('Thinks',think(),'60')]
# ================================================================ TEACHER
NAVY=M('3a4766'); SLATEB=Mat('17191f 262b33 39424b 55616a 7d8a90')
def slate(F,h=-1,write=0):
    c=F.w[h]+F.Rp@V(2.2,3.4,1.0*(1 if h>0 else -1)); R=F.Rp@ry(-24)@rz(-12); F.S.box(c,R,(.7,6.6,7.6),.4,WOODL); F.S.box(c+R@V(.45,0,0),R,(.6,5.6,6.6),.2,SLATEB)
    for i in range(1+write): F.S.cone(c+R@V(1.1,3.2-2.6*i,-4.4),c+R@V(1.1,3.2-2.6*i,4.4-1.6*i),.42,.42,WHITE)
pencil=lambda F:F.S.cone(F.P(-8.2,6.6,-5.2),F.P(-10.8,5.4,5.4),.6,.6,GOLD)
CAST['teacher']=person('Teacher','woman','fair',h_bun('part',4.0,(-9.0,5.6)),'8a3f26',title='eyes front. No, the other front',trunk=T_(NAVY,(lambda x,y,z:(x>0)&(np.abs(z)<1.0)&(y>2),CREAM)),seat=NAVY,colour=(52,68,110),bodyx=dict(sw=6.8,limb=.82),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEAD),arms=dict(kind='long',cuff=CREAM),face=dict(nose='small',eye=(70,110,80),lash=1),
  extras=[skirt(C_(NAVY,(lambda u,w:w>.94,CREAM)),L=.84,flare=5.4,fold=10,depth=.10),belt(M('8a3f3a'),4.4,1.3,buckle=BRASS),ruff(CREAM,4.4),lambda F:F.S.ell(F.C(F.b.ch[0]*1.12,F.b.tl*.94,0),F.Rc,(.9,1.3,1.1),GOLD),pencil,shawl(M('9a7d5c'),.55)])
TE=CAST['teacher']; TE['stand']=dict(BEHIND); TE['gait']=dict(step=.24,sway=1,arm=.24); TE['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
ptr=lambda F,d:rod(F,-1,d,24,4,WOODL,.8)
TE['rows']=[('Points at the board',[P_(yaw=48,lean=-3,mouth='talk',hyaw=14,hL=(.72,.40,.34),eL=(-.2,-1,.4),held=(ptr,(.62,.80,-.34)),hR=HIPS['hR'],eR=HIPS['eR']),P_(yaw=48,lean=-1,mouth='flat',hyaw=-16,brow=2,hL=(.76,.26,.34),eL=(-.2,-1,.4),held=(ptr,(.80,.60,-.34)),hR=HIPS['hR'],eR=HIPS['eR'])],'24 24'),
 ('Holds up the slate',[P_(yaw=66,mouth='talk',hL=(.52,-.12,.10),eL=(-.4,-1,.5),hR=(.58,-.06,-.06),eR=(-.3,-1,.6),gR='point',held=(slate,-1,0)),P_(yaw=66,mouth='smile',hL=(.52,-.12,.10),eL=(-.4,-1,.5),hR=(.58,-.18,-.10),eR=(-.3,-1,.6),gR='point',held=(slate,-1,1))],'24 24'),
 ('Claps for quiet',[P_(yaw=66,brow=2,hR=(.52,-.10,.06),hL=(.52,-.10,.06),eR=(-.4,-1,.6),eL=(-.4,-1,.6),gR='open',gL='open'),P_(yaw=66,brow=2,mouth='talk',hR=(.54,-.12,-.26),hL=(.54,-.12,-.26),eR=(-.3,-1,.7),eL=(-.3,-1,.7),gR='open',gL='open')],'8 8'),
 ('Shh',[P_(REST,yaw=62,lean=7,eye='side',brow=2,mouth='oh',hL=(.40,.16,-.22),eL=(.0,-1,.5),gL='finger',hR=HIPS['hR'],eR=HIPS['eR'])],'50'),('Proud',smile(hR=(.40,-.34,-.40),hL=(.42,-.40,-.42),eR=(-.1,-.7,1),eL=(-.1,-.7,1)),'60')]+FEEL()+[('Stern',[P_(REST,CROSSED,yaw=60,eye='glare',brow=3,mouth='flat')],'50')]
# ================================================================ NOBLE LADY
ROYAL=M('7a4a86'); ROYALD=M('523060'); PEARL=Mat('b9a9a4 dccfc6 f2e9dc fffaf0 ffffff',gloss=.3); TEALF=M('2f8a84')
def fan(F,h=-1,open_=1.0,tilt=0):
    w=F.w[h]; q=nrm(VIEWI@V(0,0,1)); u=nrm(np.cross(V(0,1,0),q)); v_=np.cross(q,u); n=7; R=frame(u,v_); a0,a1=math.radians(90-68*open_+tilt),math.radians(90+68*open_+tilt); S=F.S; r=11.5
    pts=[(math.cos(a0+(a1-a0)*i/n)*r,math.sin(a0+(a1-a0)*i/n)*r) for i in range(n+1)]+[(0,0)]; S.plate(w+q*1.8,R,pts,.35,.25,ROYALD); S.plate(w+q*2.3,R,[(x*.72,y*.72) for x,y in pts],.35,.2,PEARL)
    for i in range(1,n): a=a0+(a1-a0)*i/n; S.cone(w+q*2.7,w+q*2.7+(u*math.cos(a)+v_*math.sin(a))*r*.96,.38,.38,GOLD)
def parasol(F,h=1,m=None,m2=None,up=30,R_=17):
    m=m or ROYAL; m2=m2 or PEARL; w=F.w[h]; D=nrm(V(0,1,0)+F.Rp@V(-.16,0,0)); t=w+D*up; S=F.S; S.cone(w-D*5,t+D*3.4,.8,.7,WOODL); X=nrm(np.cross(D,V(0,0,1))); Z=np.cross(X,D); G=np.zeros((4,17,3))
    for i in range(4):
        k=i/3
        for j in range(17): a=2*math.pi*j/16; r=R_*math.sin(k*1.35)/math.sin(1.35)*(1-.07*(k>.9)*(j%2)); G[i,j]=t+(X*math.cos(a)+Z*math.sin(a))*r-D*(k**2*9.5-(1.2 if (k>.9 and j%2) else 0))
    S.cloth(G,.6,C_(m,(lambda u,w_:(u*8%1)<.5,m2),(lambda u,w_:w_>.93,GOLD)),.3)
CAST['noble_lady']=person('Noble lady','woman','brown',h_curly(2.6,seed=9,vol=1.0),'2c1a1e',title='one simply cannot be seen to hurry',trunk=T_(ROYAL,(lambda x,y,z:(x>0)&(np.abs(z)<.6+y*.17),PEARL),(lambda x,y,z:(x>0)&(np.abs(z)<.6+y*.17)&((y%4)<.9),GOLD),(vneck(20,6.5,1.0),M(SKINS['brown']))),seat=ROYAL,colour=(108,58,122),bodyx=dict(hip=38,be=(4.0,6.6,4.9)),
  legs=dict(kind='stocking',m=CREAM,shoe='slipper',boot=GOLD),arms=dict(kind='puff',cuff=PEARL,glove=PEARL),hat=widehat(ROYALD,GOLD,brim=11.5,crown=4.6,feather=TEALF),face=dict(nose='small',eye=(96,60,40),lash=1,earring=PEARL),
  extras=[skirt(C_(ROYAL,(lambda u,w:np.abs(u-.5)<.05+.07*w,PEARL),(lambda u,w:np.abs(np.abs(u-.5)-.055-.07*w)<.010,GOLD),(lambda u,w:(w>.92)&(np.abs(u-.5)>.06+.07*w),GOLD)),L=.87,flare=11.5,fold=9,depth=.12),lambda F:[F.S.ell(F.nb+F.Rc@V(math.cos(a)*3.9,-.8-abs(math.cos(a))*.9,math.sin(a)*4.0),F.Rc,(.8,.8,.8),PEARL) for a in np.linspace(-1.5,1.5,7)]])
NL=CAST['noble_lady']; NL['stand']=dict(FOLDED,htilt=-3,hpitch=3); NL['gait']=dict(step=.17,up=.06,bob=.5,arm=.12,lean=0); 
fn=dict(hR=(.30,-.62,-.02),eR=(-.6,-.3,1),hL=(.46,-.06,.06),eL=(-.3,-1,.5))
NL['rows']=[('Fans herself',[P_(fn,yaw=66,eye='shut',hpitch=5,held=(fan,-1,1,-14)),P_(fn,yaw=66,eye='shut',hpitch=5,hL=(.46,-.02,.02),held=(fan,-1,1,14))],'9 9'),('Behind the fan',[P_(fn,yaw=66,eye='side',brow=2,htilt=5,hL=(.46,-.04,-.16),held=(fan,-1,1,0)),P_(fn,yaw=66,eye='happy',brow=2,htilt=5,hL=(.46,-.06,-.16),held=(fan,-1,1,0))],'50 30'),
 ('Curtsies',[P_(yaw=70,bob=-2,hR=(.12,-.66,.56),hL=(.12,-.66,.56),eR=(-.4,0,1),eL=(-.4,0,1)),P_(yaw=70,bob=-7,lean=10,hpitch=-14,eye='shut',mouth='smile',flare=1.3,hR=(.10,-.56,.66),hL=(.10,-.56,.66),eR=(-.4,0,1),eL=(-.4,0,1),fR=(-.14,0,.12),fL=(.10,0,.12))],'10 44'),
 ('Under a parasol',carry(NL,dict(hR=(.32,-.34,.16),eR=(-.5,-.8,.7),held=(parasol,1)),20),'10 10 10 10'),
 ('How dreadful',[P_(REST,yaw=52,hpitch=10,lean=-6,eye='shut',brow=2,mouth='frown',hL=(.30,.30,.06),eL=(.0,-.6,1),gL='open',hR=HIPS['hR'],eR=HIPS['eR'])],'50')]+FEEL()
# ================================================================ NOBLE GENTLEMAN
MIDN=M('34405f'); CLAR=M('7d2f3a')
def hathand(F,h=1): c=F.w[h]+F.Rp@V(2.5,-3.0,0); R=F.Rp@rz(-50); S=F.S; S.ell(c,R,(9.2,.9,8.8),MIDN); g=S.grp(); [S.ell(c+R@V(0,2+2.2*i,0),R,(5.6,2.0,5.6),MIDN,1.2,g) for i in range(4)]; S.add(5,[*(c+R@V(0,2.0,0)),*R[:,0],*R[:,2],5.8,.9,1.0],c,9,CLAR)
def watch(F,h=1): w=F.w[h]; c=w+V(0,3.4,0); q=nrm(VIEWI@V(0,0,1)); F.S.ell(c,frame(nrm(np.cross(V(0,1,0),q)),V(0,1,0)),(2.6,2.6,.8),BRASS); F.S.ell(c+q*.7,frame(nrm(np.cross(V(0,1,0),q)),V(0,1,0)),(1.8,1.8,.5),WHITE); F.S.chain([w,w-V(0,3.5,0)-F.Rp@V(2,0,0),F.C(F.b.be[0]*.9,F.b.tl*.4,3)],[.45]*3,BRASS,.1)
monocle=lambda F:F.S.ring(F.P(7.0,.1,-2.95),frame(F.Rh[:,2],F.Rh[:,1]),2.2*F.b.hs,.42*F.b.hs,GOLD)
CAST['noble_gentleman']=person('Noble gentleman','lean','pale',h_under(4.4,az=(-100,100)),'6c6468',title='a small bow is still a bow',trunk=T_(MIDN,(lambda x,y,z:(x>0)&(np.abs(z)<4.0),CLAR),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-4.2)<.7),GOLD),(vneck(22,5,.8),WHITE)),seat=CREAM,colour=(52,66,108),bodyx=dict(ch=(5.2,7.6,7.4),sw=8.0),
  legs=dict(m=Mat('8f8168 b6a686 d6c8a6 ece0c0 faf3dc'),shoe='boot',boot=M('2f2a33',gloss=.25),cuff=LEA),arms=dict(kind='long',wide=1,cuff=CLAR,glove=WHITE),hat=tophat(MIDN,CLAR,H=12,brim=10.2,top=6.7),beard=goatee(2.6),face=dict(nose='hook',eye=(80,96,110)),
  extras=[coat(C_(MIDN,(lambda u,w:(u<.03)|(u>.97),GOLD),(lambda u,w:w>.95,GOLD)),L=.58,open_=44,flare=5.0,fold=4),lapels(CLAR),cravat(WHITE),buttons(BRASS,4,(-2.2,2.2),.2,.62),monocle])
NG=CAST['noble_gentleman']; CNg=(cane,1,M('3a2c2c'),'knob'); NG['hold']=dict(hR=(.42,-.54,.24),eR=(-.7,-.4,.7),held=CNg); NG['stand']=dict(hR=(.42,-.54,.24),eR=(-.7,-.4,.7),held=CNg,hL=(-.30,-.60,-.10),eL=(-.8,0,1),hpitch=4); NG['gait']=dict(step=.25,bob=1.0,lean=-1); NG['holdw']=lambda i,s:dict(hR=(.42+(.10,.02,-.06,.02)[i],-.54+(0,.05,0,.03)[i],.24),hL=(-.30,-.60,-.10),eL=(-.8,0,1))
g_=dict(NG['hold'])
NG['rows']=[('Bows',[P_(yaw=62,bare=1,lean=6,hR=(.40,-.10,.30),eR=(-.4,-.8,.8),held=(hathand,1),hL=(-.30,-.60,-.10),eL=(-.8,0,1)),P_(yaw=62,bare=1,lean=38,hpitch=-10,eye='shut',mouth='smile',hR=(.62,-.40,.34),eR=(-.3,-.6,1),held=(hathand,1),hL=(-.30,-.62,-.10),eL=(-.6,-.5,1),fR=(.16,0,.14),fL=(-.10,0,.18))],'12 50'),
 ('Checks his watch',[P_(yaw=62,hpitch=-10,hR=(.48,-.20,-.06),eR=(-.4,-1,.6),hL=(-.30,-.60,-.10),eL=(-.8,0,1),held=(watch,1)),P_(yaw=62,hpitch=-8,brow=3,eye='side',mouth='frown',hR=(.48,-.20,-.06),eR=(-.4,-1,.6),hL=(-.30,-.60,-.10),eL=(-.8,0,1),held=(watch,1))],'40 40'),
 ('Points with the cane',[P_(yaw=36,lean=-2,mouth='talk',brow=2,hL=(.84,.08,.10),eL=(-.2,-1,.4),held=(rod,-1,(1,.16,0),24,5,M('3a2c2c')),hR=HIPS['hR'],eR=HIPS['eR'])],'50'),
 ('Strokes his beard',[P_(g_,yaw=64,eye='side',brow=3,htilt=5,hL=(.42,.06,-.26),eL=(.0,-1,.5)),P_(g_,yaw=64,eye='shut',brow=2,htilt=5,hL=(.44,-.06,-.24),eL=(.0,-1,.5))],'30 30')]+[('Laugh',[P_(p,g_) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],g_)],'40'),('Sad',[P_(sad()[0],g_)],'60'),('Outraged',[P_(yaw=54,lean=8,eye='glare',brow=-1,mouth='shout',hL=(.10,.52,.42),eL=(-.2,-.2,1),held=(rod,-1,(.5,.9,.1),20,8,M('3a2c2c')),hR=(-.02,-.80,.30))],'40')]
# ================================================================ ELDER WOMAN
HEATH=M('5a6a8c'); ROSEW=M('9c5f74'); SNOW=Mat('8a828c b8b0b4 dcd5d2 f3ede4 fffdf6',bias=.05)
def chair(F,H=15,back=30,x=-2,m=WOOD,X=8,Z=9):
    S=F.S; S.box(G_(F,x,H,0),F.Rp,(X,1.1,Z),.5,WOODL)
    for a in(1,-1):
        for b in(1,-1): S.cone(G_(F,x+(X-1)*a,H,(Z-1)*b),G_(F,x+(X-.4)*a,1,(Z-.4)*b),1.2,1.0,m)
        S.cone(G_(F,x-X+.6,H,(Z-1)*a),G_(F,x-X-2.4,H+back,(Z-1)*a),1.25,1.1,m); S.ell(G_(F,x-X-2.5,H+back+.6,(Z-1)*a),F.Rp,(1.6,1.6,1.6),m)
    for k in(.45,.72,.95): S.cone(G_(F,x-X-.4-1.8*k,H+back*k,Z-1),G_(F,x-X-.4-1.8*k,H+back*k,-Z+1),1.1,1.1,WOODL)
def knit(F,s=0):
    a,b=F.w[1],F.w[-1]; S=F.S; c=(a+b)/2; S.cone(a-F.Rp@V(3,1,-2),b+F.Rp@V(5,3+s,1),.6,.5,WOODL); S.cone(b-F.Rp@V(3,1,2),a+F.Rp@V(5,3-s,-1),.6,.5,WOODL)
    G=np.zeros((4,6,3)); 
    for i in range(4):
        for j in range(6): G[i,j]=c+F.Rp@V(2.4+1.2*math.sin(i*1.2),0,(j/5-.5)*9)+V(0,-i*3.6,0)
    S.cloth(G,.7,C_(ROSEW,(lambda u,w:(w*5%1)<.4,CREAM)),.4); q=G_(F,14,2.6,9); S.ell(q,F.Rp,(3,3,3),ROSEW); S.chain([q+V(0,2,0),q+V(0,8,0)-F.Rp@V(3,0,4),c-V(0,11,0)+F.Rp@V(3,0,0)],[.4]*3,ROSEW,.1)
CAST['elder_woman']=person('Elder woman','gran','deep',h_bun('part',3.6,(-9.2,3.6)),'d9d2ce',title='sit down, you’re making the place look untidy',trunk=T_(HEATH,(vneck(18,5,.8),CREAM)),seat=HEATH,colour=(78,92,136),hairm=SNOW,bodyx=dict(hip=26,hunch=16),
  legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEA),arms=dict(kind='long',cuff=CREAM),face=dict(nose='broad',fat=.4,age=1,eye=(70,50,40),glasses=IRON),browm=SNOW,
  extras=[skirt(C_(HEATH,(lambda u,w:(w>.80)&(w<.86),CREAM)),L=.84,flare=5.6,fold=8),shawl(ROSEW,1.0)])
EW=CAST['elder_woman']; ck=dict(hR=(.46,-.50,.10),eR=(-.7,-.4,.7),held=(cane,1,WOOD,'crook')); EW['hold']=ck; EW['stand']=ck; EW['gait']=dict(step=.15,up=.05,sway=4,arm=.14,lean=4,bob=.7); EW['holdw']=lambda i,s:dict(hR=(.46+(.10,.02,-.04,.02)[i],-.50+(0,.04,0,0)[i],.10))
sit=lambda b=-4,**k:P_(dict(yaw=56,bob=b,fR=(.50,0,.20),fL=(.50,0,.20),kR=(.6,1,.3),kL=(.6,1,.3),lean=-4),k)
kh=lambda d:dict(hR=(.50,-.46+d,-.16),hL=(.50,-.46-d,-.16),eR=(-.5,-.4,1),eL=(-.5,-.4,1))
EW['rows']=[('Knits',[sit(hpitch=-6,**kh(.03),held=[(chair,),(knit,.8)]),sit(hpitch=-6,**kh(-.03),held=[(chair,),(knit,-.8)]),sit(hpitch=-6,mouth='smile',**kh(.03),held=[(chair,),(knit,.8)]),sit(hpitch=4,eye='side',mouth='talk',**kh(-.03),held=[(chair,),(knit,-.8)])],'12 12 12 12'),
 ('Nods off',[sit(hpitch=-14,eye='shut',hR=(.36,-.62,-.24),hL=(.36,-.62,-.24),eR=(-.4,0,1),eL=(-.4,0,1),held=(chair,)),sit(hpitch=-20,bob=-4.6,eye='shut',mouth='oh',hR=(.36,-.62,-.24),hL=(.36,-.62,-.24),eR=(-.4,0,1),eL=(-.4,0,1),held=(chair,))],'50 50'),
 ('Pats your hand',[P_(ck,yaw=58,lean=8,eye='happy',mouth='smile',hL=(.72,-.30,.04),eL=(-.4,-1,.5),gL='open'),P_(ck,yaw=58,lean=8,eye='happy',mouth='smile',hL=(.72,-.38,.04),eL=(-.4,-1,.5),gL='open')],'10 14')]+[('Laugh',[P_(p,ck) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],ck)],'40'),('Sad',[P_(sad()[0],ck)],'60'),('I heard that',[P_(ck,yaw=48,eye='glare',brow=3,mouth='flat',lean=8,hL=(.80,.10,.10),eL=(-.2,-1,.4),gL='point')],'50')]
# ================================================================ ELDER MAN
SAFF=M('b07a32'); UMB=M('5c4030'); SAND=M('c6b48c')
def staff(F,h=1): w=F.w[h]; f=V(w[0],1,w[2])+F.Rp@V(1.5,0,0); D=nrm(w-f); S=F.S; t=w+D*22; S.chain([f,w,t],[1.3,1.4,1.5],WOOD,.1); S.chain([t,t+D*4+F.Rp@V(1.5,0,0),t+D*6.5+F.Rp@V(-1.4,0,0),t+D*4+F.Rp@V(-3.0,0,0)],[1.6,1.6,1.4,1.0],WOOD,.5); S.cone(w+D*15,w+D*13,1.8,1.8,RED)
def pipe(F,smoke=0):
    q=F.P(7.6,-4.4,1.0); e=F.P(12.6,-6.6,1.6); S=F.S; S.cone(q,e,.6,.7,WOOD); S.cone(e-V(0,.6,0),e+V(0,2.4,0),1.5,1.7,WOOD); S.ell(e+V(0,3.4,0),F.Rp,(1.2,.6,1.2),HOT)
    for i in range(smoke): S.ell(e+V(0,7+4.6*i,0)+F.Rp@V(2.5+2.4*i+1.0*math.sin(i*1.9),0,1.2*math.cos(i*1.7)),F.Rp,V(1,1,1)*(1.5+.55*i),SNOW)
CAST['elder_man']=person('Elder man','lean','tan',h_fringe(L=5.6),'e2dcd4',title='I remember when all this was sky',trunk=T_(SAFF,(front(3.6,2),SAND)),seat=UMB,colour=(140,92,36),hairm=SNOW,browm=SNOW,bodyx=dict(hunch=16,hip=36,tl=21),
  legs=dict(m=UMB,shoe='slipper',boot=LEA),arms=dict(kind='long',wide=1,cuff=UMB),beard=beard(10,.95),face=dict(nose='bulb',age=1,eye=(70,58,48),thick=1,ear=1.2),
  extras=[robe(C_(SAFF,(lambda u,w:(w>.90),UMB),(lambda u,w:(w>.80)&(w<.84),SAND)),L=.84,open_=14,flare=4.6),lapels(UMB),belt(UMB,4.4,1.4)])
EM=CAST['elder_man']; sf=dict(hR=(.54,-.24,.30),eR=(-.5,-.7,.7),held=(staff,1)); EM['hold']=sf; EM['stand']=sf; EM['gait']=dict(step=.17,up=.06,sway=2,arm=.16,lean=3,bob=.7); EM['holdw']=lambda i,s:dict(hR=(.54+(.08,.02,-.04,.02)[i],-.24+(0,.04,0,0)[i],.30))
stool=lambda F:chair(F,16,0,-1) if 0 else drum(F.S,G_(F,-1,.5,0),F.Rp,16,7.4,7.8,WOOD)
sitm=lambda **k:P_(dict(yaw=40,bob=-15,sit=1,open=4,fR=(.44,0,.22),fL=(.40,0,.22),kR=(.6,1,.3),kL=(.6,1,.3)),k)
EM['rows']=[('Smokes his pipe',[sitm(hpitch=2,hR=(.50,-.10,-.10),eR=(-.2,-.8,1),hL=(.40,-.72,.02),eL=(-.4,0,1),held=[(stool,),(pipe,1)]),sitm(hpitch=6,eye='shut',hR=(.50,-.10,-.10),eR=(-.2,-.8,1),hL=(.40,-.72,.02),eL=(-.4,0,1),held=[(stool,),(pipe,2)]),sitm(hpitch=2,eye='side',hR=(.50,-.10,-.10),eR=(-.2,-.8,1),hL=(.40,-.72,.02),eL=(-.4,0,1),held=[(stool,),(pipe,3)])],'40 40 40'),
 ('Tells the old story',[P_(sf,yaw=58,mouth='talk',brow=2,hL=(.46,.24,.44),eL=(-.3,-1,.5),gL='open'),P_(sf,yaw=58,mouth='oh',eye='wide',brow=2,lean=8,hL=(.80,-.06,.26),eL=(-.3,-1,.5),gL='open'),P_(sf,yaw=58,mouth='talk',eye='shut',brow=1,hL=(.40,-.36,-.30),eL=(-.2,-.8,1))],'24 24 30'),
 ('Shakes his staff',[P_(yaw=52,lean=6,eye='glare',brow=-1,mouth='shout',hR=(.52,-.02,.30),eR=(-.3,-.5,1),held=(staff,1),hL=(-.02,-.80,.30)),P_(yaw=52,lean=2,eye='glare',brow=-1,mouth='shout',hR=(.52,.08,.30),eR=(-.3,-.5,1),held=(lambda F:rod(F,1,(.25,1,.1),24,40,WOOD,1.4),),hL=(-.02,-.80,.30))],'8 8')]+[('Laugh',[P_(p,sf) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],sf)],'40'),('Sad',[P_(sad()[0],sf)],'60'),('Blessing',[P_(sf,yaw=66,eye='shut',mouth='smile',hL=(.66,.12,.10),eL=(-.3,-1,.4),gL='open')],'60')]
# ================================================================ MERCHANT
MUSTD=M('b5812c'); LEAF=M('5d7a3a'); BURG=M('7a3440')
def pack(F):
    b,S=F.b,F.S; x=-b.ch[0]-6.6; c=F.C(x,b.tl*.52,0); R=F.Rc; g=S.grp(); S.box(c,R,(5.0,11,9.4),2.2,LEA,1,g); S.box(c+R@V(-.4,8.6,0),R,(5.8,3.4,9.8),1.8,LEAD); S.cone(c+R@V(.4,14.6,10.5),c+R@V(.4,14.6,-10.5),3.7,3.7,BURG); [S.ring(c+R@V(.4,14.6,6*k),frame(R[:,0],R[:,1]),3.6,.7,LEAD) for k in(1,-1)]
    for k in(1,-1): S.box(c+R@V(-1.2,-4.6,10.2*k),R,(3.2,4.0,2.0),.9,LEAD); S.box(c+R@V(-5.4,1.0,4.6*k),R,(.6,9,.9),.3,BRASS)
    q=c+R@V(-1,2.4,-12.0); S.ell(q,R,(4.2,4.2,1.1),STEEL); S.cone(q+R@V(0,4,0),q+R@V(0,8.4,0),.7,.7,IRON); q=c+R@V(1,2.0,11.6); S.box(q,F.Rp,(1.8,2.5,1.8),.5,FIREC); S.cone(q+V(0,2.8,0),q+V(0,4.2,0),2.2,.8,IRON); S.box(q-V(0,2.8,0),F.Rp,(2.1,.5,2.1),.3,IRON)
    for k in(1,-1): S.chain([c+R@V(5,8.6,5.6*k),F.C(-1,b.tl+3.0,6.0*k),F.C(b.ch[0]*.92,b.tl*.82,6.4*k),F.C(b.ch[0]*.7,b.tl*.40,8.4*k)],[1.1]*4,LEAD,.3)
def coins(F,n=3): c=F.w[-1]+V(0,2.0,0); [F.S.ell(c+F.Rp@V(2.6+1.8*(i%2),.5*i,(i-1)*1.8),F.Rp,(1.3,.6,1.3),BRASS) for i in range(n)]
def bottle(F,h=-1,m=None): c=F.w[h]+V(0,2.8,0); S=F.S; S.ell(c+V(0,1.6,0),F.Rp,(2.6,3.0,2.6),m or M('4f7fae',gloss=.4)); S.cone(c+V(0,4.4,0),c+V(0,6.6,0),1.0,.9,m or M('4f7fae',gloss=.4)); S.cone(c+V(0,7.2,0),c+V(0,8.2,0),.9,.9,WOODL)
def wares(F):
    S=F.S; S.box(G_(F,31,.8,0),F.Rp,(10,.5,19),.3,BURG); S.box(G_(F,31,.9,0),F.Rp,(10.6,.35,19.6),.2,GOLD)
    for x,z,f in((28,-13,'b'),(34,-7,'c'),(27,-3,'p'),(35,3,'b'),(28,8,'c'),(35,13,'p')):
        q=G_(F,x,1.6,z)
        if f=='b': S.ell(q+V(0,2.6,0),F.Rp,(2.6,2.9,2.6),M('4f7fae')); S.cone(q+V(0,5.4,0),q+V(0,7.4,0),1.0,.9,WOODL)
        if f=='c': drum(S,q,F.Rp,4.4,1.9,2.9,BRASS,2)
        if f=='p': S.ell(q+V(0,1.4,0),F.Rp,(3.4,1.2,3.4),TEALW); S.ell(q+V(0,2.4,0),F.Rp,(2.3,.9,2.3),CREAM)
CAST['merchant']=person('Merchant','stout','rosy',h_braid('wisps',7,LEAF,shoulder=-1),'b5562a',title='everything’s for sale but the pack',trunk=T_(LEAF,(lambda x,y,z:(x>0)&(np.abs(z)<1.2),BRASS),(vneck(21.5,6,.7),CREAM)),seat=UMB,colour=(152,104,30),bodyx=dict(bust=1.3,sw=8.8,be=(8.4,8.2,9.0),pz=8.8,ch=(6.6,7.6,8.4),limb=1.06),
  legs=dict(m=UMB,shoe='boot',boot=LEA,baggy=1,tuck=1),arms=dict(kind='rolled',m=CREAM,cuff=MUSTD),hat=widehat(MUSTD,BURG,brim=11.4,crown=5.0,feather=RED),face=dict(nose='bulb',fat=.7,eye=(64,104,70),lash=1,blush=1,earring=BRASS),
  extras=[coat(C_(MUSTD,(lambda u,w:w>.92,BURG)),L=.46,open_=34,flare=4.6,fold=5),belt(LEAD,4.6,1.5,buckle=BRASS),pouch(LEA,-1,1.2),pack])
ME=CAST['merchant']; ME['stand']=dict(STRAPS,lean=6); ME['gait']=dict(step=.24,up=.10,lean=9,sway=3,bob=1.2); ME['holdw']=lambda i,s:dict(STRAPS)
ME['talk']=[P_(REST,yaw=62,lean=5,mouth='talk',hR=STRAPS['hR'],eR=STRAPS['eR'],hL=(.62,-.30,.30),eL=(-.5,-1,.35),gL='palm'),P_(REST,yaw=62,lean=5,mouth='smile',htilt=5,hR=STRAPS['hR'],eR=STRAPS['eR'],hL=(.60,-.18,.42),eL=(-.5,-1,.35),gL='palm'),P_(REST,yaw=62,lean=5,mouth='talk',hR=STRAPS['hR'],eR=STRAPS['eR'],hL=(.56,-.44,.20),eL=(-.5,-1,.35))]
ME['rows']=[('Sets out her wares',[P_(yaw=40,bob=-15,open=58,lean=14,hpitch=-6,fR=(.10,0,.30),fL=(.10,0,.30),hR=(.70,-.52,.12),hL=(.62,-.60,.10),eR=(-.4,-.2,1),eL=(-.4,-.2,1),held=(wares,)),P_(yaw=40,bob=-15,open=58,lean=8,hpitch=6,mouth='talk',fR=(.10,0,.30),fL=(.10,0,.30),hR=(.66,-.14,.24),hL=(.30,-.66,.10),eR=(-.4,-1,.6),eL=(-.4,-.2,1),gR='palm',held=(wares,))],'30 40'),
 ('This one’s special',[P_(yaw=58,lean=6,mouth='smirk',eye='side',brow=2,hL=(.62,-.02,.10),eL=(-.4,-1,.5),hR=(.54,.02,-.20),eR=(-.1,-1,.6),gR='open',held=(bottle,-1)),P_(yaw=58,lean=9,mouth='smile',eye='happy',hL=(.86,-.06,.10),eL=(-.4,-1,.5),hR=(.40,-.40,.10),eR=(-.3,-.8,.8),held=(bottle,-1))],'40 40'),
 ('Counts the coins',[P_(yaw=62,hpitch=-12,hL=(.50,-.42,-.10),eL=(-.4,-.8,.8),gL='palm',hR=(.56,-.30,-.16),eR=(-.2,-1,.6),gR='point',held=(coins,2)),P_(yaw=62,hpitch=-12,mouth='smile',hL=(.50,-.42,-.10),eL=(-.4,-.8,.8),gL='palm',hR=(.56,-.22,-.10),eR=(-.2,-1,.6),gR='point',held=(coins,4))],'12 12'),
 ('Deal!',[P_(yaw=52,lean=10,eye='happy',mouth='laugh',hL=(.92,-.24,.06),eL=(-.4,-1,.5),gL='open',hR=STRAPS['hR'],eR=STRAPS['eR'])],'50')]+FEEL()+[('Suspicious',[P_(REST,yaw=52,lean=10,htilt=6,eye='glare',brow=3,mouth='flat',hR=(.40,.10,-.26),eR=(.1,-1,.5),hL=HIPS['hL'],eL=HIPS['eL'])],'50')]
# ================================================================ TRAVELLER
DUST=M('55708a'); DUSTD=M('38506a'); 
def satchel(F): b=F.b; S=F.S; S.chain([F.C(-2,b.tl+2.4,-4.5),F.C(b.ch[0]*1.06,b.tl*.62,1),F.W(1.0,3.0,b.pz+1.8)],[.9]*3,LEA,.3); q=F.W(1.0,-1.6,b.pz+2.6); S.box(q,F.Rp,(4.4,4.0,1.8),.8,LEA); S.box(q+V(0,1.7,0)+F.Rp@V(0,0,.6),F.Rp,(4.6,2.0,1.7),.6,LEAD); S.ell(q+F.Rp@V(0,-.2,2.4),F.Rp,(.8,.8,.6),BRASS)
MAPM=Mat('b39a68 d9c394 f0e0b6 faf0d2 fffbe8',bias=.12); MAPM.pat=lambda l,loc,n,info:(l,[(np.abs(loc[:,1]-2.2*np.sin(loc[:,2]*.6)-.5)<.5,M('5d86a0')),(((loc[:,1]+3.2)**2+(loc[:,2]-4)**2)<1.6,RED),((np.abs(loc[:,2])<.3),M('b89c68'))])
def map_(F): c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.2,3.4,0); F.S.box(c,F.Rp@rz(18),(.45,6.8,10.4),.2,MAPM)
CAST['traveller']=person('Traveller','lean','olive',h_under(5.0,b='wisps'),'3e2c26',title='a long way from somewhere',trunk=T_(SAND,(lambda x,y,z:(x>0)&(np.abs(z)<.7),LEAD)),seat=UMB,colour=(58,88,120),bodyx=dict(sw=7.2,hs=1.10),
  legs=dict(m=UMB,shoe='boot',boot=LEA,tuck=1,strap=LEAD,cuff=LEAD),arms=dict(kind='long',m=SAND,cuff=LEA,wrap=LEA),hat=widehat(M('7d6244'),LEAD,brim=12.2,crown=5.2,droop=.6),face=dict(nose='small',eye=(74,96,104)),
  extras=[cloak(C_(DUST,(lambda u,w:w>.93,DUSTD),(lambda u,w:patch(u,w,.62,.70,.05,.08),SAND)),L=.70,cape=DUSTD,open_=66,rag=.04),scarf(M('b5563c'),1,13,-1),satchel])
TR=CAST['traveller']; ts=(lambda F:rod(F,1,(0,1,0),16,1,WOOD,1.2) if 0 else cane(F,1,WOOD,'knob'),); wk=dict(hR=(.52,-.26,.28),eR=(-.5,-.7,.7),held=(lambda F:(F.S.cone(V(F.w[1][0],1,F.w[1][2])+F.Rp@V(2,0,0),F.w[1]+V(0,16,0)-F.Rp@V(.8,0,0),1.2,1.3,WOOD)),)); TR['hold']=wk; TR['stand']=wk; TR['gait']=dict(step=.29,up=.12,lean=5); TR['holdw']=lambda i,s:dict(hR=(.52+(.12,.02,-.06,.02)[i],-.26+(0,.05,0,0)[i],.28))
mp=dict(hR=(.56,-.30,.12),hL=(.56,-.30,.12),eR=(-.5,-.8,.7),eL=(-.5,-.8,.7),held=(map_,))
TR['rows']=[('Reads the map',[P_(mp,yaw=60,hpitch=-6,brow=1),P_(mp,yaw=60,hpitch=4,hyaw=22,eye='side',brow=3,mouth='smirk'),P_(mp,yaw=60,hpitch=-6,htilt=14,brow=1,mouth='frown')],'44 30 40'),
 ('Looks ahead',[P_(yaw=46,lean=-3,hpitch=5,hL=(.36,.52,-.04),eL=(-.1,-.1,1),gL='open',hR=HIPS['hR'],eR=HIPS['eR'])],'60'),
 ('Sits and rests',[sitm(yaw=58,lean=8,hpitch=-4,fL=(.72,0,.22),hR=(.46,-.62,.0),hL=(.40,-.70,.04),eR=(-.4,-.2,1),eL=(-.4,-.2,1),held=(lambda F:drum(F.S,G_(F,-1,.5,0),F.Rp,16,7.6,7.2,WOOD),)),sitm(yaw=58,lean=-6,hpitch=12,eye='shut',mouth='oh',fL=(.72,0,.22),hR=(-.10,-.76,.20),hL=(.40,-.70,.04),eR=(-.8,-.2,1),eL=(-.4,-.2,1),held=(lambda F:drum(F.S,G_(F,-1,.5,0),F.Rp,16,7.6,7.2,WOOD),))],'50 40'),
 ('Waves',[P_(wk,yaw=66,mouth='smile',hL=(.16,.60,.50),eL=(-.2,-1,.5),gL='open'),P_(wk,yaw=66,mouth='smile',hL=(.16,.66,.30),eL=(-.2,-1,.5),gL='open')],'9 9')]+[('Laugh',[P_(p,wk) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],wk)],'40'),('Sad',[P_(sad()[0],wk)],'60')]

EM['sidex']=.32; TR['sidex']=.28
SC['rough']='The writing on open pages is only a hint.'; TE['rough']='Chalk marks are plain lines for now.'; NL['rough']='The skirt could sway more when she walks.'; NG['rough']='The cane hides against the coat from behind.'; EW['rough']='The knitting needles are thin at this size.'; EM['rough']='The pipe is half hidden by his beard.'; ME['rough']='The goods on her cloth are small.'; TR['rough']='The cloak hangs a little stiffly.'
