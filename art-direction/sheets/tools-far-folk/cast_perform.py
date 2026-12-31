"""Street performers for any town: juggler, puppeteer, storyteller, stilt walker, tumbler, conjuror, strongwoman, living statue. No music acts."""
from far import *; from cast4 import h_puffs
from cast_road import hangcoat, feet, footskin, bare_foot, empty_boot, steps
CAST={}
UP=V(0,1,0)
def fr(F,x,y,z): return F.Rp@V(x,y,z)
def ball(S,q,m,r=3.0): S.ell(q,np.eye(3),(r,r,r),m)
RBALL=M('c0392f',gloss=.4); YBALL=M('e3b226',gloss=.4); BBALL=M('2f6fb5',gloss=.4)
def rings(m,n=4,t0=.14,r=3.9,w=1.7,m2=None):
    """coloured bands round both shins"""
    def go(F):
        for k in(1,-1):
            a,kn=F.an[k],F.kn[k]; d=nrm(kn-a); l=F.b.limb
            for i in range(n): q=a+(kn-a)*(t0+i*(.86-t0)/n); F.S.cone(q-d*w*.5,q+d*w*.5,(r+.12*i)*l,(r+.14*i)*l,m2 if m2 and i%2 else m,.2)
    return go
# ================================================================ JUGGLER
JVEST=M('2f7f74'); JVESTD=M('1f544e'); JMUST=M('d8a531'); JPLUM=M('6a3f68'); JSTR=M('c0452f')
def jpockets(F):
    """a waistcoat of pockets with something in every one"""
    b,S=F.b,F.S
    def pocket(q,R,w,h): S.box(q,R,(.9,h,w),.5,JMUST); S.box(q+R@V(.5,h*.8,0),R,(.9,h*.28,w+.2),.3,JPLUM)
    for z,y,w,h in((-4.2,.66,2.2,2.3),(4.3,.62,2.1,2.2),(-4.6,.34,2.3,2.4),(4.6,.32,2.3,2.4)):
        q=F.C(max(b.ch[0],b.be[0])*.95+1.0,b.tl*y,z); pocket(q,F.Rc,w,h)
    q=F.C(b.ch[0]+1.6,b.tl*.66,-4.2); S.cone(q+UP*2,q+UP*7.2,.7,.7,STEEL); S.ell(q+UP*7.6,F.Rc,(1.0,1.6,1.4),STEEL)     # a spoon
    q=F.C(b.ch[0]+1.6,b.tl*.62,4.3); S.cone(q+UP*2,q+UP*5.6,.5,.5,GREENV); [S.ell(q+UP*7+fr(F,0,math.sin(a)*1.6,math.cos(a)*1.6),np.eye(3),(1.3,1.3,1.3),WHITE) for a in(0,1.57,3.14,4.71)]; S.ell(q+UP*7,np.eye(3),(1.1,1.1,1.1),YBALL)
    q=F.C(b.be[0]+2.0,b.tl*.34,-4.6); S.cone(q+UP*2,q+UP*6,1.5,.6,M('e07a1f')); S.cone(q+UP*6,q+UP*8.6,.5,.4,GREENV)          # carrot
    q=F.C(b.be[0]+2.0,b.tl*.32,4.6); ball(S,q+UP*3.6,BBALL,2.2)
def jballs(F,P): [ball(F.S,G_(F,x,y,z),m) for x,y,z,m in P]
def jplate(F,h=1,tilt=0,sp=0,dx=0,dy=0):
    """a plate spinning on a stick"""
    S=F.S; w=F.w[h]; t=w+V(dx,35+dy,0); S.cone(w-UP*3,t,.8,.7,WOODL); R=F.Rp@rz(tilt)@rx(sp); S.ell(t+UP*.6,R,(9.0,1.1,9.0),WHITE); S.add(5,[*(t+UP*1.2),*R[:,0],*R[:,2],7.0,.6,1.0],t,9,BBALL); S.ell(t+UP*1.4,R,(3.0,.8,3.0),JSTR)
def jhold(F,what,h=1,k=1.0):
    S=F.S; w=F.w[h]; q=w+UP*3.2+fr(F,1.6,0,0)
    if what=='boot': empty_boot_at(F,q,k)
    if what=='carrot': S.cone(q-UP*2,q+UP*7,1.8,.7,M('e07a1f')); S.cone(q+UP*7,q+UP*11,.7,.5,GREENV)
    if what=='egg': S.ell(q+UP*1,F.Rp,(2.4,3.0,2.4),CREAM)
def empty_boot_at(F,c,k=1.0):
    S=F.S; R=F.Rp; g=S.grp(); S.cone(c,c+R@V(0,8,0),3.8*k,4.3*k,LEA,1,g); S.ell(c+R@V(2.6,-.6,0)*k,R,V(6.0,3.4,3.8)*k,LEA,1.6,g); S.box(c+R@V(2.8,-3.6,0)*k,R,V(7.6,.9,3.8)*k,.7,SOLE)
CAST['juggler']=person('Juggler','woman','rosy',h_tail('fringe',13,(-7.6,6.0),JSTR),'a3451f',title='three balls, and a fourth she will not talk about',
  trunk=T_(CREAM,(lambda x,y,z:(y<19.5)&~((x>0)&(np.abs(z)<(y-9)*.42)),JVEST),(lambda x,y,z:(y<19.5)&(np.abs(np.abs(z)-1.0)<.7)&(x>0)&(y<9),JVESTD)),seat=JPLUM,colour=(34,110,100),
  legs=dict(kind='stocking',m=CREAM,shoe='shoe',boot=LEA),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),hat=flatcap(JMUST,JPLUM),face=dict(nose='button',eye=(52,104,92),lash=1,blush=1),
  extras=[rings(JSTR,7,.10,3.5,1.6,CREAM),belt(LEA,4.0,1.2,buckle=BRASS,grow=1.1),jpockets])
JG=CAST['juggler']; JG['stand']=dict(HIPS,fR=(.04,0,.24),fL=(-.02,0,.18)); JG['gait']=dict(step=.29,up=.16,bob=1.4,arm=.42,sway=3); JG['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def jarm(rh,lh,**k): return dict(hR=rh,hL=lh,eR=(-.4,-1,.5),eL=(-.4,-1,.5),gR='open',gL='open',**k)
JG['rows']=[('Three balls',[
   P_(jarm((.66,-.42,.30),(.56,-.66,.34),yaw=78,bob=-1,hpitch=14,mouth='oh',eye='open',brow=2),held=(jballs,[(8,89,-9,RBALL),(16,56,17,YBALL),(16,48,-15,BBALL)],)),
   P_(jarm((.62,-.64,.36),(.66,-.36,.30),yaw=78,hpitch=18,mouth='grin',eye='open'),held=(jballs,[(8,91,9,YBALL),(12,73,-18,BBALL),(16,47,15,RBALL)],)),
   P_(jarm((.70,-.30,.36),(.58,-.58,.34),yaw=78,bob=1,hpitch=12,htilt=-6,mouth='oh',eye='open',brow=2),held=(jballs,[(8,87,-10,BBALL),(12,70,19,RBALL),(16,46,-15,YBALL)],)),
   P_(jarm((.60,-.56,.34),(.68,-.34,.34),yaw=78,hpitch=16,htilt=6,mouth='grin',eye='open'),held=(jballs,[(8,93,11,RBALL),(12,72,-19,YBALL),(16,48,17,BBALL)],))],'8 8 8 8'),
 ('Spinning a plate',[
   P_(jarm((.40,-.24,.66),(.20,-.20,.70),yaw=62,hpitch=14,mouth='smile',brow=1),held=(jplate,1,0,0)),
   P_(yaw=58,lean=-15,hpitch=22,eye='wide',brow=2,mouth='oh',hR=(.54,-.06,.62),eR=(-.4,-1,.6),hL=(.10,-.30,.82),eL=(-.4,-.6,.8),gL='open',fR=(.36,.0,.20),fL=(-.34,.0,.22),held=(jplate,1,24,0,8,-3)),
   P_(yaw=58,lean=16,bob=-6,hpitch=2,eye='wide',brow=2,mouth='grin',hR=(.64,.08,.72),eR=(-.3,-1,.5),hL=(-.42,-.10,.40),eL=(-.8,-.2,.6),gL='open',fR=(.60,.0,.20),fL=(-.50,.04,.22),pL=-30,held=(jplate,1,-26,0,13,-10))],'30 14 14'),
 ('Where did the fourth one go',[
   P_(yaw=68,bob=-1,lean=8,hpitch=-14,mouth='flat',brow=1,htilt=10,hR=(.34,-.72,.02),eR=(-.5,0,1),hL=(.30,-.76,.08),eL=(-.5,0,1),gR='open',gL='open'),
   P_(yaw=72,lean=-4,eye='happy',mouth='grin',htilt=-8,hR=(.44,-.34,.70),eR=(-.3,-1,.7),gR='fist',hL=HIPS['hL'],eL=HIPS['eL'],held=(jhold,'boot',1)),
   P_(yaw=68,eye='open',brow=2,mouth='smirk',htilt=12,hR=(.44,-.34,.66),eR=(-.3,-1,.7),held=(jhold,'carrot',1),hL=(.30,-.36,.52),eL=(-.5,-1,.3),gL='palm')],'18 26 40'),
 ('Bonk',[
   P_(yaw=70,hpitch=20,mouth='oh',eye='wide',brow=2,hR=(.62,-.30,.38),hL=(.60,-.32,.38),eR=(-.4,-1,.5),eL=(-.4,-1,.5),gR='palm',gL='palm',held=(jballs,[(4,92,0,RBALL)],)),
   P_(yaw=70,hpitch=-10,bob=-4,eye='wince',mouth='oh',hR=(.20,-.50,.50),hL=(.20,-.50,.50),eR=(-.4,0,1),eL=(-.4,0,1),gR='open',gL='open',fR=(.04,0,.30),fL=(.02,0,.26),held=(jballs,[(3,77,0,RBALL),(3,87,-7,YBALL)],)),
   P_(yaw=66,lean=4,htilt=-14,eye='wince',mouth='wobble',hR=(-.04,.44,.10),eR=(.0,.2,1),gR='open',hL=(.14,-.82,.22),eL=(-.8,0,1),held=(jballs,[(16,4,14,RBALL)],))],'20 16 50')]+FEEL()
# ================================================================ PUPPETEER
PPL=M('ad752e'); PPLD=M('7f5220'); PTRIM=M('5a2f22'); PGOLD=M('d7a53a'); PRED=M('b63d30'); PGRN=M('47834a'); PSKN=M('e9b285'); PSKN2=M('b6d27a')
def stripes3(a,b):
    m=Mat('000000 000000'); m.r,m.gloss,m.bias,m.gain=a.r,a.gloss,a.bias,a.gain
    m.pat=lambda l,loc,n,info:(l,[(np.abs(((loc[:,2]+40)%6.0)-3.0)<1.5,b)]); return m
def booth(F):
    """the folded theatre on his back: a striped case with a little valance on top"""
    if F.p.get('nobooth'): return
    b,S=F.b,F.S; c=F.C(-b.ch[0]-5.6,b.tl*.82,0); R=F.Rc; S.box(c,R,(2.6,15.0,9.6),.8,stripes3(PRED,CREAM)); S.box(c+R[:,1]*15.6,R,(3.4,1.6,10.4),.6,PGOLD)
    for i in range(5): z=-8+4*i; S.ell(c+R@V(0,18.4,z),R,(2.6,2.2,1.9),PRED if i%2 else PGOLD)
    for s in(1,-1): S.chain([F.C(-b.ch[0]-2,b.tl+3,b.sw*.6*s),F.C(b.ch[0]*.95,b.tl*.9,b.sw*.55*s),F.C(b.ch[0]*.95,b.tl*.4,b.sw*.8*s),F.C(-2,b.tl*.2,b.sw*.95*s)],[1.1]*4,LEA,.3)
def puppet(F,h,kind,face):
    S=F.S; w=F.w[h]; a=F.a[h]; R=F.Rp
    f={'front':R@V(1,0,0),'in':R@V(.35,0,-h),'up':nrm(F.hc-w+R@V(.6,0,0)*6),'side':R@V(0,0,h)}[face]; f=nrm(f); up=nrm(UP-f*np.dot(UP,f)); side=np.cross(f,up)
    cloth_m,head_m,hat_m=(PRED,PSKN,PGOLD) if kind=='king' else (PGRN,PSKN2,PRED)
    base=w-UP*1.0; top=w+UP*9.0; S.cone(base,top,4.4,2.4,cloth_m,.8); S.cone(base-UP*1.6,base,4.8,4.6,PGOLD,.3)
    for k in(1,-1): q=w+UP*5.5+side*k*2.2; S.cone(q,q+side*k*3.2+UP*1.0+f*1.4,1.5,1.2,cloth_m,.3); S.ell(q+side*k*3.6+UP*1.0+f*1.6,np.eye(3),(1.2,1.2,1.2),head_m)
    c=top+UP*3.6; S.ell(c,np.eye(3),(4.2,4.0,4.2),head_m)
    for k in(1,-1): q=c+f*3.6+side*k*1.6+up*.6; S.ell(q,np.eye(3),(1.1,1.4,1.1),WHITE); S.ell(q+f*.9,np.eye(3),(.65,.8,.65),INKD)
    S.ell(c+f*4.6-up*.6,frame(f,up),(1.6 if kind=='king' else 3.0,1.2,1.1),PRED if kind=='king' else M('e07a1f'))
    S.chain([c+f*3.2-up*2.2+side*1.4,c+f*3.8-up*2.8,c+f*3.2-up*2.2-side*1.4],[.45]*3,INKD,.2)
    if kind=='king':
        for k in range(5): a_=k*2*math.pi/5; q=c+UP*3.6+(side*math.cos(a_)+f*math.sin(a_))*2.8; S.cone(q,q+UP*2.8,1.2,.4,hat_m,.2)
        S.add(5,[*(c+UP*3.4),*R[:,0],*R[:,2],3.0,.9,1.0],c,6,hat_m)
    else: S.chain([c+UP*3.0,c+UP*6.4-side*1.6,c+UP*7.2-side*5.0],[3.2,1.7,.7],hat_m,.5); S.ell(c+UP*7.4-side*5.6,np.eye(3),(1.5,1.5,1.5),PGOLD)
def puppets(F):
    if F.p.get('nopup'): return
    pf=F.p.pf or ('front','front'); puppet(F,1,'king',pf[0]); puppet(F,-1,'duck',pf[1])
CAST['puppeteer']=person('Puppeteer','big','tan',h_curly(2.9,7,1.0),'241a1e',title='the little ones have opinions about him',
  trunk=T_(PPL,(lambda x,y,z:(x>0)&(np.abs(z)<(y-2)*.12+1.6),CREAM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-((y-2)*.12+2.6))<1.0),PTRIM)),seat=PPL,colour=(164,112,48),
  legs=dict(m=M('5a4a40'),shoe='boot',boot=LEA,cuff=LEAD),arms=dict(kind='long',m=PPL,wide=1,cuff=PTRIM),beard=beard(4.4,1.05,True,None,3),face=dict(nose='broad',eye=(70,50,40),thick=1,blush=1,fat=.6),
  bodyx=dict(hand=1.5),extras=[hangcoat(C_(PPL,(lambda u,w:w>.90,PTRIM),(lambda u,w:(u<.035)|(u>.965),PTRIM)),L=.62,open_=16,flare=4.0,fold=4,depth=.05),belt(LEA,5.0,1.4,buckle=BRASS,grow=1.4),booth,puppets])
PU=CAST['puppeteer']; ph=dict(hR=(.34,-.54,.34),hL=(.34,-.54,.34),eR=(-.7,-.5,.8),eL=(-.7,-.5,.8)); PU['stand']=dict(ph,fR=(.04,0,.30),fL=(-.03,0,.28)); PU['near']=ph; PU['gait']=dict(step=.23,up=.10,bob=1.3,sway=4,arm=.14,out=.20); PU['holdw']=lambda i,s:dict(hR=(.30,-.56+(.06,0,-.02,0)[i],.34),hL=(.30,-.56+(-.02,0,.06,0)[i],.34),eR=(-.7,-.5,.8),eL=(-.7,-.5,.8))
def pp(hR,hL,a='front',b='front',yaw=68,**k): return P_(dict(yaw=yaw,pf=(a,b),hR=hR,hL=hL,eR=(-.4,-1,.6),eL=(-.4,-1,.6),gR='fist',gL='fist'),k)
PU['talk']=[pp((.60,-.10,.42),(.44,-.36,.36),mouth='talk'),pp((.44,-.30,.40),(.60,-.06,.44),mouth='smile',htilt=-6),pp((.56,-.20,.44),(.56,-.24,.44),mouth='talk',hpitch=6)]
PU['rows']=[('Showtime',[
   pp((.50,.02,.62),(.50,.02,.62),mouth='talk',eye='open',brow=2,hpitch=4),
   pp((.56,.22,.54),(.44,-.20,.56),'in','front',mouth='grin',htilt=-10,lean=-4),
   pp((.44,-.20,.56),(.56,.22,.54),'front','in',mouth='grin',htilt=10,lean=-4)],'30 14 14'),
 ('They argue',[
   pp((.60,-.10,.34),(.60,-.10,.34),'in','in',mouth='flat',eye='side',brow=1,hyaw=28),
   pp((.66,.08,.14),(.56,-.22,.38),'in','in',mouth='oh',brow=2,hyaw=-22),
   pp((.54,-.30,.40),(.66,.16,.02),'in','in',mouth='oh',brow=2,hyaw=24),
   pp((.62,.00,.20),(.62,.00,.20),'in','in',mouth='wobble',eye='wince',lean=6,hpitch=-8)],'24 14 14 40'),
 ('They turn on him',[
   pp((.56,.04,.30),(.56,.04,.30),'up','up',yaw=72,mouth='flat',eye='wide',brow=2,hpitch=-14),
   pp((.62,.20,.20),(.62,.20,.20),'up','up',yaw=72,mouth='frown',eye='sad',brow=1,hpitch=-22,lean=6),
   pp((.46,-.34,.46),(.46,-.34,.46),'front','front',yaw=72,mouth='laugh',eye='happy',hpitch=12,lean=-6)],'30 50 30'),
 ('Puts them to bed',[
   pp((.50,-.40,-.12),(.50,-.44,-.12),'up','up',yaw=60,eye='shut',mouth='smile',htilt=14,hpitch=-10,lean=5),
   pp((.62,-.30,-.02),(.30,-.04,-.18),'up','up',yaw=56,eye='shut',mouth='oh',htilt=6,hpitch=-6,gL='finger'),
   pp((.54,-.38,-.10),(.54,-.38,-.10),'up','up',yaw=60,eye='happy',mouth='smile',htilt=-12,hpitch=-12,lean=8,blush=1)],'40 30 60')]+FEEL()
# ================================================================ STORYTELLER
STIN=M('313a6b'); STIND=M('1f254a'); STGOLD=M('d9a53e'); LINE_=Mat('c9b487 e6d3a3 f5e8c2 fff6da fffbe8',bias=.10)
def picture(u,w):
    """the lining's painting: a sun, a mountain, waves, a ship, a red dragon"""
    return None
def painted(base):
    m=Mat('000000 000000'); m.r,m.gloss,m.bias,m.gain=base.r,base.gloss,base.bias,base.gain
    def pat(l,loc,n,info):
        u,w=loc[:,0],loc[:,1]
        sun=((u-.30)/.14)**2+((w-.16)/.11)**2<1
        mount=(np.abs(u-.66)<(w-.30)*.9)&(w<.62)&(w>.30)
        sea=(w>.62)&(np.abs(((w*9+np.sin(u*14))%1)-.5)<.20)
        ship=(np.abs(u-.36)<.17*(1-(w-.60)*3))&(w>.57)&(w<.70)
        sail_=(u>.30)&(u<.30+(w-.34)*.55)&(w>.34)&(w<.57)
        drag=(np.abs(w-.83-.06*np.sin(u*19))<.045)&(u>.10)&(u<.82)
        head=((u-.84)/.09)**2+((w-.79)/.07)**2<1
        border=(u<.05)|(u>.95)|(w>.95)|(w<.035)
        return (l,[(mount,M('6f8a4a')),(sea,M('3f86a8')),(sun,M('e8a52a')),(ship,M('7a4a2c')),(sail_,M('f4efe0')),(drag|head,M('bf3b2c')),(border,STGOLD)])
    m.pat=pat; return m
def lining(F,open_):
    """the coat held open in both hands: two wings of painted cloth from shoulder to hem"""
    if open_<=0: return
    b,S=F.b,F.S
    for k in(1,-1):
        sh=F.C(b.ch[0]*.55,b.tl*.95,b.sw*.75*k); hand=F.w[k]; hip=F.W(b.be[0]*.8+2,-b.hip*.62,(b.pz+1)*k); low=hip+(hand-sh)*.60*open_; low[1]=max(2.0,hip[1])
        G=np.zeros((7,6,3))
        for i in range(7):
            t=i/6; a=sh+(hip-sh)*t; c=hand+(low-hand)*t
            for j in range(6): s=j/5; G[i,j]=a+(c-a)*s+V(0,0,0)+F.Rp@V(math.sin(s*3.14)*1.2*(1-t*.3),0,0)
        if k<0: G=G[:,::-1]
        S.cloth(G,.55,painted(LINE_),.3)
def lan_op(F): lining(F,F.p.get('wide',0))
def stool_(F):
    S=F.S; c=G_(F,-3,12,0); S.box(c,F.Rp,(7.5,1.4,13.0),.7,WOODL); [S.cone(G_(F,-3+a*5,11,9*s),G_(F,-3+a*7.5,1,13.5*s),1.7,1.5,WOOD) for a in(1,-1) for s in(1,-1)]
def cup_(F,steam=1):
    S=F.S; q=F.w[1]+F.Rp@V(3.4,1.4,-2.0); S.cone(q-UP*3.0,q+UP*3.0,2.7,3.2,WHITE); S.add(5,[*(q+UP*3.0),*F.Rp[:,0],*F.Rp[:,2],3.2,.9,1.0],q,6,M('3f7fae'))
    if steam: [S.ell(q+UP*(6.0+2.6*i)+F.Rp@V(0,0,math.sin(i*2.2)*1.8),np.eye(3),(1.1,1.3,1.1),WHITE) for i in range(3)]
CAST['storyteller']=person('Storyteller','gran','brown',h_bun('part',4.4,(-8.4,5.8),STGOLD),'d8d2d8',title='the good bit is just after your bread burns',hairm=Mat('6d6875 9c95a0 c8c1c4 e9e3dc fffdf6',gain=1.1,bias=-.02),browm=SNOW,
  trunk=T_(M('8d3d52'),(lambda x,y,z:(x>0)&(np.abs(z)<.7),STGOLD),(vneck(18,5,.8),CREAM)),seat=M('8d3d52'),colour=(52,62,120),
  legs=dict(m=M('4a3a3a'),shoe='shoe',boot=LEA),arms=dict(kind='long',m=STIN,wide=1,cuff=STGOLD),face=dict(nose='long',age=1,eye=(70,48,36),blush=1,glasses=BRASS),
  extras=[hangcoat(C_(STIN,(lambda u,w:w>.92,STGOLD),(lambda u,w:(u<.025)|(u>.975),STGOLD)),L=.90,open_=10,flare=4.6,fold=5),collar(STIND),belt(STGOLD,6.0,1.3,knot=True,grow=1.2),lan_op])
ST=CAST['storyteller']; ck=dict(hR=(.46,-.50,.10),eR=(-.7,-.4,.7),held=(cane,1,WOOD,'crook')); ST['hold']=ck; ST['stand']=ck; ST['gait']=dict(step=.15,up=.05,sway=4,arm=.14,lean=4,bob=.7); ST['holdw']=lambda i,s:dict(ck,hR=(.46+(.08,.02,-.02,.02)[i],-.50,.10))
OH=lambda h,e: dict(hR=h,hL=h,eR=e,eL=e,gR='fist',gL='fist')
def op(o,h,**k): return P_(dict(yaw=82,wide=o,mouth='talk',held=[]),dict(hR=h,hL=h,eR=(-.3,-.3,1),eL=(-.3,-.3,1),gR='fist',gL='fist'),k)
ST['rows']=[('Opens the coat',[
   op(0,(.34,-.62,.04),mouth='smile',eye='happy',htilt=8),
   op(.5,(.26,-.14,.62),mouth='oh',brow=2),
   op(1.0,(.14,.02,.96),mouth='grin',eye='open',brow=2,hpitch=6,lean=-4)],'30 14 70'),
 ('Once, long ago',[
   P_(yaw=52,lean=16,hpitch=-6,htilt=8,eye='side',brow=2,mouth='talk',hR=(.46,-.26,.44),eR=(-.4,-1,.6),gR='palm',hL=(.20,-.74,.20)),
   P_(yaw=48,lean=20,hpitch=2,eye='shut',mouth='oh',hR=(.24,.02,.36),eR=(-.4,-1,.5),gR='finger',hL=(.34,-.64,.12)),
   P_(yaw=66,lean=-6,hpitch=10,eye='wide',brow=2,mouth='talk',hR=(.34,.34,.52),hL=(.34,.34,.52),eR=(-.2,-.8,.8),eL=(-.2,-.8,.8),gR='open',gL='open')],'30 40 30'),
 ('The beast!',[
   P_(yaw=70,lean=-10,hpitch=12,eye='wide',brow=3,mouth='shout',hR=(.56,.20,.56),hL=(.56,.20,.56),eR=(-.3,-.8,1),eL=(-.3,-.8,1),gR='open',gL='open',fR=(.10,0,.30),fL=(-.08,0,.30)),
   P_(yaw=68,lean=26,bob=-3,hpitch=4,eye='glare',brow=-1,mouth='shout',hR=(.92,.04,.34),hL=(.92,.04,.34),eR=(-.3,-.6,1),eL=(-.3,-.6,1),gR='open',gL='open',fR=(.36,0,.24),fL=(-.20,0,.28)),
   P_(yaw=64,lean=4,hpitch=-6,eye='happy',mouth='laugh',hR=(.40,-.44,-.30),eR=(-.2,-.6,1),hL=(.38,-.52,-.28),eL=(-.2,-.6,1),blush=1)],'20 20 40'),
 ('And then, a pause for tea',[
   P_(SIT,yaw=54,sit=1,bob=-10,lean=8,hpitch=-6,mouth='flat',eye='shut',hR=(.56,-.20,.22),eR=(-.4,-.8,.8),hL=(.54,-.42,.16),eL=(-.3,-.6,.9),held=[(stool_,),(cup_,)]),
   P_(SIT,yaw=58,sit=1,bob=-10,lean=-4,hpitch=14,mouth='oh',eye='shut',hR=(.40,.0,.26),eR=(-.4,-1,.6),hL=(.30,-.66,.30),eL=(-.5,-.4,1),held=[(stool_,),(cup_,0)]),
   P_(SIT,yaw=64,sit=1,bob=-10,lean=6,hpitch=2,htilt=-10,eye='open',brow=2,mouth='smirk',hR=(.50,-.50,.20),eR=(-.4,-.3,1),hL=(.50,-.50,.20),eL=(-.4,-.3,1),held=[(stool_,)])],'40 24 60')]+FEEL()
# ================================================================ STILT WALKER
SGRN=M('2f7a4c'); SGRND=M('1f5236'); SRED=M('b73f31'); SCRM=M('efe0bd')
def band(F,c,d,rad,m,r=1.25):
    d=nrm(d); p=nrm(np.cross(d,V(.3,.2,1))); F.S.ring(c,frame(p,np.cross(d,p)),rad,r,m)
def stiltlegs(F):
    l=F.b.limb
    for k in(1,-1):
        hip=F.W(0,0,F.b.pz*.62*k); kn,an=F.kn[k],F.an[k]
        for i in range(4): t=.14+i*.20; band(F,hip+(kn-hip)*(t+.06),kn-hip,(5.2-.5*t)*l-.75,SRED)
        for i in range(4): t=.12+i*.21; band(F,kn+(an-kn)*t,an-kn,(4.6-.2*t)*l-.55,SRED)
def smallhat(F):
    S=F.S; h=F.b.hs; R=F.Rh@rz(9)@rx(-10); o=F.P(-1.0,6.8,1.4); S.ell(o,R,V(9.0,1.0,8.6)*h,SGRND); drum(S,o,R,8.6*h,5.6*h,5.0*h,SGRN,2); S.add(5,[*(o+R@V(0,2.4*h,0)),*R[:,0],*R[:,2],5.8*h,1.0*h,1.0],o,10*h,SRED); S.ell(o+R@V(5.6,3.6,0)*h,R,V(1.4,2.4,1.2)*h,YBALL)
def hatoff(F,h=1,up=0):
    S=F.S; w=F.w[h]+UP*(2+up); R=F.Rp@rz(30*h); S.ell(w,R,V(8.6,1.0,8.2),SGRND); drum(S,w,R,7.8,5.4,4.8,SGRN,2); S.add(5,[*(w+R@V(0,2.2,0)),*R[:,0],*R[:,2],5.6,1.0,1.0],w,10,SRED)
def bloom(F,h=1): w=F.w[h]; q=w+UP*8+F.Rp@V(1.6,0,0); F.S.chain([w-UP*3,q],[.8,.8],GREENV,.2); [F.S.ell(q+F.Rp@V(0,math.sin(a)*2.8,math.cos(a)*2.8),np.eye(3),(2.0,2.0,2.0),SRED) for a in(0,1.26,2.5,3.77,5.0)]; F.S.ell(q+F.Rp@V(1.6,0,0),np.eye(3),(1.5,1.5,1.5),YBALL)
def bird(F,at):
    S=F.S; q=at+UP*3; S.ell(q,F.Rp,(3.6,2.9,3.0),M('5b86c8')); S.ell(q+fr(F,2.4,2.4,0),F.Rp,(2.2,2.0,2.0),M('5b86c8')); S.cone(q+fr(F,4.0,2.4,0),q+fr(F,6.2,2.0,0),.9,.3,YBALL); S.cone(q-fr(F,2.0,-.8,0),q-fr(F,7.2,-2.4,0),1.6,.5,M('3f5f94'))
CAST['stilt_walker']=person('Stilt walker','lean','fair',h_wild(5.4,5,'mess'),'c99a4c',title='knows which upstairs windows have pie',
  trunk=T_(SGRN,(lambda x,y,z:(x>0)&(np.abs(z)<1.2),SCRM),(vneck(20,6,.8),SCRM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-(y*.1+1.8))<.8),SGRND)),seat=SCRM,colour=(36,110,74),
  legs=dict(m=SCRM,shoe='slipper',boot=WOOD),arms=dict(kind='long',m=SGRN,cuff=YBALL,glove=SCRM),hat=smallhat,face=dict(nose='long',eye=(86,126,120),blush=1),
  bodyx=dict(hip=60,tl=19,sw=7.4,limb=.78,hs=1.06,boot=.66),
  extras=[stiltlegs,hangcoat(C_(SGRN,(lambda u,w:w>.88,YBALL)),L=.19,open_=16,flare=3.0,fold=4,depth=.02),belt(SRED,3.4,1.3,buckle=BRASS,grow=1.0),scarf(SRED,1,8,1)])
SW=CAST['stilt_walker']; SW['stand']=dict(HIPS,fR=(.02,0,.14),fL=(-.01,0,.12)); SW['gait']=dict(step=.20,up=.10,bob=1.2,arm=.55,sway=5); SW['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
SW['rows']=[('Good morning, upstairs',[
   P_(yaw=58,lean=-4,tilt=-9,htilt=12,hpitch=14,eye='happy',mouth='grin',hR=(.14,.66,.62),eR=(-.3,-.4,1),gR='open',hL=HIPS['hL'],eL=HIPS['eL']),
   P_(yaw=40,lean=12,hpitch=8,mouth='talk',brow=2,hR=(.92,.22,.10),eR=(-.4,-.6,1),gR='point',hL=(.30,-.60,.34),eL=(-.5,-.4,1),gL='open',fR=(.06,0,.14),fL=(-.10,0,.12)),
   P_(yaw=66,lean=2,htilt=-10,hpitch=6,eye='happy',mouth='laugh',bare=1,hR=(.20,.42,.64),eR=(-.3,-.6,1),held=(hatoff,1,0),hL=HIPS['hL'],eL=HIPS['eL'])],'30 24 40'),
 ('A sudden gust',[
   P_(yaw=62,tilt=17,htilt=-12,eye='wide',brow=2,mouth='oh',hR=(.16,.30,.92),hL=(.10,-.20,.92),eR=(-.2,-.2,1),eL=(-.2,-.2,1),gR='open',gL='open',fR=(.02,.0,.10),fL=(-.02,.14,.34),pL=-20,wind=(0,0,7)),
   P_(yaw=62,tilt=-20,htilt=14,eye='wide',brow=2,mouth='shout',hR=(.10,-.20,.92),hL=(.16,.36,.90),eR=(-.2,-.2,1),eL=(-.2,-.2,1),gR='open',gL='open',fR=(.0,.18,.36),pR=-20,fL=(.02,.0,.10),wind=(0,0,-7)),
   P_(yaw=62,lean=26,bob=-8,hpitch=10,eye='wide',brow=2,mouth='wobble',hR=(.70,.30,.60),hL=(.70,.30,.60),eR=(-.3,-.6,1),eL=(-.3,-.6,1),gR='open',gL='open',fR=(.24,0,.30),fL=(-.20,0,.34)),
   P_(yaw=64,lean=-4,eye='shut',mouth='smile',hR=(.46,-.30,.02),hL=(.46,-.34,-.06),eR=(-.4,-.6,1),eL=(-.4,-.6,1))],'12 12 20 40'),
 ('A flower from on high',[
   P_(yaw=30,lean=4,hpitch=-18,mouth='smile',hR=(.34,-.54,.20),eR=(-.7,-.3,.8),held=(bloom,1),hL=(.14,-.82,.24),eL=(-.9,-.1,.5)),
   P_(yaw=28,lean=42,bob=-10,hpitch=-4,mouth='smile',eye='happy',hR=(.90,-.46,.18),eR=(-.3,-.4,1),gR='fist',held=(bloom,1),hL=(-.50,-.12,.26),eL=(-.8,0,1),gL='open',fR=(.18,0,.14),fL=(-.16,0,.16),kR=(1,.6,.2),kL=(1,.6,.2)),
   P_(yaw=60,lean=-8,hpitch=10,eye='happy',mouth='laugh',blush=1,htilt=10,hR=(.36,-.52,-.28),eR=(-.2,-.6,1),hL=(.40,-.56,-.26),eL=(-.2,-.6,1))],'24 40 40'),
 ('Stepping over',[
   P_(yaw=20,lean=-6,hpitch=-18,mouth='flat',brow=1,eye='side',skL=.06,hR=(.10,-.20,.70),hL=(.20,.10,.60),eR=(-.6,-.2,1),eL=(-.6,-.2,1),gR='open',gL='open',fR=(.34,.30,.14),kR=(1,.4,.2),pR=16,fL=(-.04,0,.14)),
   P_(yaw=20,lean=10,hpitch=-10,mouth='oh',hR=(.30,.20,.60),hL=(-.40,.10,.60),eR=(-.6,-.2,1),eL=(-.6,-.2,1),gR='open',gL='open',fR=(.56,.04,.14),fL=(-.56,.22,.14),kR=(1,.3,.2),kL=(1,-.2,.2),pL=-30),
   P_(yaw=58,hpitch=8,eye='happy',mouth='grin',bird=1,hR=(.10,-.74,.40),eR=(-.6,0,1),hL=HIPS['hL'],eL=HIPS['eL'])],'24 16 50')]+FEEL()
def birdie(F):
    if F.p.get('bird'): bird(F,F.P(-1,15.5,0))
SW['extras'].append(birdie)
# ================================================================ spinning a whole drawing (cartwheels and handstands)
def spin(F,deg,dx=0,floor=1.0):
    """turn the finished figure in the plane of the screen, then set its lowest point on the floor"""
    S=F.S; R=rz(deg); cy=F.b.hip*1.0
    def pt(v): return R@(np.array(v,float)-V(0,cy,0))+V(0,cy,0)
    for q in S.p:
        t=int(q[0]); 
        pts={0:(3,6),3:(3,6,9)}.get(t,(3,)); dirs={1:(6,9),2:(6,9),4:(6,9),5:(6,9)}.get(t,())
        for i in pts: q[i:i+3]=list(pt(q[i:i+3]))
        for i in dirs: q[i:i+3]=list(R@np.array(q[i:i+3],float))
        q[19:22]=list(pt(q[19:22]))
    F.hc=pt(F.hc); F.Rh=R@F.Rh; F.w={k:pt(v) for k,v in F.w.items()}
    low=1e9
    for q in S.p:
        t=int(q[0])
        if t==0: low=min(low,q[4]-q[9],q[7]-q[10])
        elif t==1: low=min(low,q[4]-max(q[12:15]))
    sh=floor-low
    for q in S.p:
        t=int(q[0]); pts={0:(3,6),3:(3,6,9)}.get(t,(3,))
        for i in pts: q[i+1]+=sh; q[i]+=dx
        q[20]+=sh; q[19]+=dx
    F.hc=F.hc+V(dx,sh,0); F.w={k:v+V(dx,sh,0) for k,v in F.w.items()}
def spinner(F):
    if F.p.get('spin') is not None: spin(F,F.p.spin,F.p.get('sdx',0),F.p.get('floor',1.0))
# ================================================================ TUMBLER
TCOR=M('e2634a'); TTEAL=M('2e8f88'); TTEALD=M('1f6963'); TGOLD=M('e8b53a')
CAST['tumbler']=person('Tumbler','child','deep',h_puffs(4.6,'fringe',TGOLD),'2a1c1c',title='that was on purpose, every time',
  trunk=T_(TCOR,(lambda x,y,z:(np.abs(((y+40)%4.6)-2.3)<.9),CREAM),(lambda x,y,z:y<2.6,TGOLD)),seat=TTEAL,colour=(214,90,66),
  legs=dict(m=TTEAL,shoe='slipper',boot=M('8c4a32'),tuck=1,baggy=1,sock=TGOLD),arms=dict(kind='short',m=TCOR,cuff=TGOLD),hat=headband(TGOLD,y=3.4,w=1.6),face=dict(nose='button',eye=(60,36,28),blush=1),
  extras=[belt(TGOLD,2.4,1.5,grow=.8),spinner])
TU=CAST['tumbler']; TU['stand']=dict(HIPS,fR=(.04,0,.34),fL=(-.02,0,.30)); TU['gait']=dict(step=.33,up=.20,bob=1.6,arm=.46); TU['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
STAR=dict(hR=(.02,.90,.40),hL=(.02,.90,.40),eR=(-.3,.0,1),eL=(-.3,.0,1),gR='open',gL='open',fR=(.0,0,.62),fL=(.0,0,.62))
def cw(a,dx,**k): return P_(dict(STAR,yaw=90,spin=a,sdx=dx,eye='happy',mouth='grin'),k)
def hs(a,**k): return P_(dict(STAR,yaw=90,spin=a,mouth='grin',eye='happy'),k)
TA=dict(hR=(.14,.70,.60),hL=(.14,.70,.60),eR=(-.2,-.2,1),eL=(-.2,-.2,1),gR='open',gL='open')
TU['rows']=[('Cartwheel',[cw(0,-22,mouth='oh',eye='open',brow=2),cw(-55,-12),cw(-135,-2),cw(-225,10),cw(-305,20)],'8 6 6 6 6'),
 ('Headstand',[hs(180,hR=(.30,.34,.86),hL=(.30,.34,.86),fR=(0,0,.16),fL=(0,0,.16),mouth='flat',eye='shut'),hs(168,hR=(.30,.34,.86),hL=(.30,.34,.86),fR=(.2,.28,.14),fL=(-.2,.0,.14),kR=(1,.6,.2),mouth='wobble',eye='shut'),hs(192,hR=(.30,.34,.86),hL=(.30,.34,.86),fR=(.0,0,.85),fL=(.0,0,.85),mouth='grin')],'20 20 40'),
 ('Meant to do that',[
   P_(yaw=40,lean=36,bob=-3,hpitch=6,eye='wide',brow=2,mouth='oh',hR=(.80,.20,.40),hL=(.60,.50,.40),eR=(-.3,-.6,1),eL=(-.3,-.6,1),gR='open',gL='open',fR=(.55,.20,.20),fL=(-.34,.0,.2),pR=-20),
   P_(SIT,yaw=62,bob=-16,lean=-16,hpitch=-4,eye='wince',mouth='oh',hR=(-.42,-.72,.40),hL=(-.42,-.72,.40),eR=(-.8,.2,.8),eL=(-.8,.2,.8),gR='open',gL='open',fR=(.95,.04,.34),fL=(.92,.04,.30),kR=(.4,1,.2),kL=(.4,1,.2)),
   P_(SIT,yaw=68,bob=-15,lean=-6,htilt=10,eye='happy',mouth='grin',blush=1,hR=(.52,-.12,.36),eR=(-.3,-1,.5),gR='finger',hL=(-.30,-.74,.42),eL=(-.8,.2,.8),gL='open',fR=(.85,.02,.34),fL=(.85,.02,.30),kR=(.3,1,.2),kL=(.3,1,.2)),
   P_(TA,yaw=70,lean=-6,hpitch=10,eye='happy',mouth='laugh',fR=(.04,0,.40),fL=(-.04,0,.36),bob=1)],'8 40 40 40'),
 ('Takes a bow',[P_(yaw=64,lean=30,hpitch=-20,eye='shut',mouth='smile',hR=(.52,-.50,-.30),eR=(-.2,-.5,1),hL=(.14,.34,.90),eL=(-.4,-.2,1),gL='open',fR=(.14,0,.2),fL=(-.14,0,.2)),
   P_(TA,yaw=72,lean=-12,hpitch=18,eye='happy',mouth='grin',bob=.8,fR=(.0,0,.45),fL=(.0,0,.45))],'30 40')]+FEEL()
# ================================================================ CONJUROR
CPL=M('4a2f6b'); CPLD=M('331f4a'); CGOLD=M('d29b31'); CRED=M('9a2f3c'); LEM=M('e9d13a',gloss=.3); CSIL=M('3a2b30')
def chat(F):
    """a tall flat-topped hat with a card in the band"""
    S=F.S; h=F.b.hs; R=F.Rh@rz(-7); o=F.P(-.8,6.0,0); S.ell(o,R,V(10.6,.9,10.2)*h,CPLD); drum(S,o,R,14.0*h,6.6*h,5.8*h,CPL,3); S.add(5,[*(o+R@V(0,3.2,0)*h),*R[:,0],*R[:,2],6.8*h,1.4*h,1.0],o,10*h,CGOLD)
    S.box(o+R@V(6.0,8.6,3.6)*h,R@ry(30)@rz(10),(.3,3.6,2.6),.3,WHITE); S.ell(o+R@V(6.6,8.6,3.7)*h,R,V(.6,1.2,1.2),CRED)
def lifted(F,x,z,up=0,H=31,m=CPL,lemon=0,show=True):
    S=F.S; base=G_(F,x,H+1.6,z); c=base+UP*up
    if lemon: S.ell(base+UP*2.6,F.Rp,(3.4,2.8,2.8),LEM)
    if show: drum(S,c,F.Rp,7.6,4.6,3.2,CRED,2); S.add(5,[*(c+UP*5.6),*F.Rp[:,0],*F.Rp[:,2],3.6,.7,1.0],c,6,CGOLD)
def three(F,a=0,b=0,c=0,lemon=None):
    table(F,19,30,8,17,WOODL)
    S=F.S; S.box(G_(F,19,26.2,0),F.Rp,(8.8,4.0,17.6),.5,CPL); S.box(G_(F,19,22.4,0),F.Rp,(9.0,.8,17.8),.4,CGOLD)
    for i,(z,u) in enumerate(((-11,a),(0,b),(11,c))): lifted(F,19,z,u,30.8,lemon=(lemon==i))
def scarfs(F,n=4,h=1):
    S=F.S; w=F.w[h]; q,u,v=face_cam(); cols=(CRED,YBALL,M('2f8f88'),M('3f7fae'),M('7a9a3a'),CREAM); p=w+q*3
    for i in range(n):
        x=u*(math.sin(i*1.3)*3.0+(i*1.6)*h)-UP*(4.6*i+4); R=frame(u*math.cos(i*.7)+v*math.sin(i*.7),q); S.box(p+x,R,(3.1,.7,3.1),.3,cols[i%len(cols)])
        S.cone(p+x+UP*3.2,p+x+UP*4.8,.45,.45,LEAD)
def dove(F,c,flap=0):
    S=F.S; R=F.Rp; k=1.28
    R=F.Rp@ry(-78)
    def P(x,y,z): return c+R@V(x*k,y*k,z*k)
    S.ell(c,R,(3.6*k,2.8*k,3.0*k),WHITE); S.ell(P(2.6,2.2,0),R,(2.3,2.3,2.3),WHITE); S.cone(P(4.0,2.2,0),P(6.4,1.7,0),.95,.3,YBALL); S.ell(P(3.8,2.9,1.4),R,(.6,.6,.6),INKD)
    if flap:
        for s in(1,-1):
            S.tri(P(1.4,1.0,s*1.6),P(-1.0,8.6,s*6.4),P(-3.8,6.6,s*5.6),.8,WHITE); S.tri(P(1.4,1.0,s*1.6),P(-3.8,6.6,s*5.6),P(-3.4,.4,s*2.2),.8,CREAM)
    S.cone(P(-2.6,.4,0),P(-6.6,2.4,0),1.9,1.0,WHITE)
def hatbrimup(F,h=-1,dv=0):
    S=F.S; w=F.w[h]+UP*3; R=F.Rp@rz(180); S.ell(w+UP*8.0,R,(9.6,.9,9.2),CPLD); drum(S,w+UP*7.6,R,13.0,6.4,5.6,CPL,3); S.add(5,[*(w+UP*4.4),*R[:,0],*R[:,2],6.6,1.2,1.0],w,8,CGOLD)
    if dv==1: dove(F,w+UP*11,0)
    if dv==2: dove(F,w+UP*19+face_cam()[1]*6,1)
def wand(F,h=1,d=(.6,.5,0)): w=F.w[h]; D=nrm(F.Rp@V(*d)); F.S.cone(w-D*2,w+D*11,.9,.9,CSIL); F.S.ell(w+D*11.6,np.eye(3),(1.3,1.3,1.3),WHITE)
def cards(F,h=1,n=5,pick=0):
    S=F.S; w=F.w[h]; q,u,v=face_cam(); w=w+q*2.6+UP*2
    for i in range(n):
        a=math.radians(-48+96*i/max(1,n-1)); d=u*math.sin(a)+v*math.cos(a); c=w+d*6.6+q*(.9*i); R=frame(np.cross(d,q),d); S.box(c,R,(2.0,3.6,.35),.25,WHITE if i%2==0 else CREAM); S.ell(c+q*.5,R,(.9,1.1,.3),CRED if i%2 else INKD)
def dovehead(F):
    if F.p.get('dh'): dove(F,F.P(0,12.4,0),0)
CAST['conjuror']=person('Conjuror','lean','olive',h_short('part',5.0,seed=8),'4a4350',title='the lemon was never under that cup',
  trunk=T_(CPL,(lambda x,y,z:(x>0)&(np.abs(z)<1.3),CREAM),(vneck(20,6,.9),CREAM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-(y*.11+2.0))<.9),CGOLD)),seat=CPL,colour=(92,52,128),
  legs=dict(m=CPLD,shoe='shoe',boot=LEA),arms=dict(kind='long',m=CPL,wide=1,cuff=CGOLD),hat=chat,beard=goatee(3.2),face=dict(nose='hook',eye=(72,50,66),thick=1,age=1),
  bodyx=dict(hip=36,hunch=2),extras=[hangcoat(C_(CPL,(lambda u,w:w>.90,CGOLD),(lambda u,w:(u<.04)|(u>.96),CGOLD)),L=.66,open_=20,flare=4.6,fold=6),cloak(CPLD,.66,80,4.0,None,BRASS,5,0,.07),belt(CRED,4.0,1.4,buckle=CGOLD,grow=1.2),collar(CGOLD),dovehead])
CO=CAST['conjuror']; CO['stand']=dict(ONEHIP,hpitch=5,lean=-3); CO['gait']=dict(step=.25,up=.10,bob=1.0,arm=.34,lean=2); CO['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def sh_(hR,hL,**k): return P_(dict(yaw=80,hR=hR,hL=hL,eR=(-.4,-.6,1),eL=(-.4,-.6,1),gR='fist',gL='fist'),k)
CO['rows']=[('Three cups',[
   sh_((.66,-.62,.16),(.66,-.62,.16),mouth='smirk',eye='side',brow=2,held=(three,0,0,0,None)),
   sh_((.66,-.34,.38),(.66,-.62,.16),mouth='flat',brow=1,hpitch=-8,held=(three,0,0,13,1)),
   sh_((.66,-.62,.16),(.66,-.30,.38),mouth='oh',eye='wide',brow=2,hpitch=-10,held=(three,14,0,0,1)),
   sh_((.44,-.20,.52),(.44,-.20,.52),gR='palm',gL='palm',mouth='grin',eye='happy',held=(three,0,15,0,1))],'30 24 24 50'),
 ('Scarves without end',[
   P_(yaw=72,mouth='smile',hR=(.42,-.22,.50),eR=(-.4,-1,.6),held=(scarfs,1,1),hL=(.44,-.34,.30),eL=(-.4,-1,.6),gL='palm'),
   P_(yaw=68,mouth='oh',brow=2,hR=(.34,.18,.62),eR=(-.4,-.7,1),held=(scarfs,3,1),hL=(.44,-.44,.30),eL=(-.4,-1,.6)),
   P_(yaw=70,lean=-6,mouth='laugh',eye='happy',hR=(.20,.60,.70),eR=(-.2,-.6,1),held=(scarfs,6,1),hL=(.36,-.50,.44),eL=(-.4,-1,.6),gL='palm')],'20 16 50'),
 ('The dove',[
   sh_((.62,-.30,.20),(.48,-.44,.30),bare=1,mouth='flat',brow=1,hpitch=-12,held=[(hatbrimup,-1,0),(wand,1,(.3,-.6,-.6))]),
   sh_((.50,-.12,.52),(.48,-.42,.30),bare=1,mouth='shout',eye='wide',brow=2,held=[(hatbrimup,-1,2),(wand,1,(.6,.8,.3))]),
   sh_((.20,-.60,.45),(.48,-.44,.30),bare=1,dh=1,mouth='wobble',eye='side',brow=3,htilt=10,held=(hatbrimup,-1,0))],'24 24 60'),
 ('Pick a card',[
   P_(yaw=72,mouth='talk',brow=2,hR=(.56,-.20,.44),eR=(-.4,-1,.6),held=(cards,1,5,0),hL=(.20,-.72,.22),eL=(-.8,0,1)),
   P_(yaw=68,mouth='smirk',eye='shut',htilt=-10,hR=(.40,-.26,.52),eR=(-.4,-1,.6),held=(cards,1,5,0),hL=(.54,.02,.20),eL=(-.4,-1,.5),gL='point')],'30 50')]+FEEL()
# ================================================================ STRONGWOMAN
NAVY=M('33527e'); SWBELT=M('7a4a28'); SWTR=M('8c3446')
def barbell(F):
    S=F.S; a,b=F.w[1],F.w[-1]; d=nrm(a-b); e1=a+d*9; e2=b-d*9; S.cone(e1,e2,1.1,1.1,STEEL)
    for e,s in((e1,1),(e2,-1)):
        S.ell(e+d*s*4.6,np.eye(3),(6.8,6.8,6.8),IRON); S.ring(e-d*s*1.0,frame(np.cross(d,UP),UP),3.6,1.2,STEEL)
def ironbar(F,kind):
    S=F.S; q,u,v=face_cam(); a,b=F.w[1],F.w[-1]; mid=(a+b)/2
    if kind=='straight':
        d=nrm(a-b); S.cone(a+d*7+q*2,b-d*7+q*2,1.3,1.3,STEEL)
    elif kind=='bent':
        d=nrm(a-b); e1=a+d*5+q*2.5+v*7; e2=b-d*5+q*2.5+v*7; S.chain([e1,a+d*2+q*3,mid+q*3.4-v*4,b-d*2+q*3,e2],[1.3]*5,STEEL,.3)
    else:
        c=mid+q*4+v*11; pts=[]
        for i in range(21):
            t=2*math.pi*i/20; x=16*math.sin(t)**3; y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t); pts.append(c+u*x*.66+v*y*.66)
        S.chain(pts,[1.35]*len(pts),STEEL,.3)
def saucer(F): S=F.S; q=F.w[-1]+UP*3.0+F.Rp@V(2.4,0,1.0); S.ell(q,F.Rp,(4.6,.8,4.6),WHITE); S.add(5,[*(q+UP*.3),*F.Rp[:,0],*F.Rp[:,2],4.0,.55,1.0],q,6,M('3f7fae'))
def biceps(F):
    if not F.p.get('flex'): return
    for k in(1,-1):
        sh=F.S.p and F.C(0,F.b.tl,F.b.sw*k); el=F.el[k]; F.S.ell(sh+(el-sh)*.55+UP*2.6,np.eye(3),(5.0,4.4,4.6),F.skin)
CAST['strongwoman']=person('Strongwoman','big','tan',h_bun('fringe',5.4,(-7.0,8.6),RED),'7a3420',title='carries the cart and the horse says thank you',
  trunk=T_(CREAM,(lambda x,y,z:((y+40)%6.0)<2.9,NAVY),(vneck(25,4,1.2),CREAM)),seat=SWTR,colour=(51,82,126),
  legs=dict(m=SWTR,shoe='boot',boot=LEA,baggy=1),arms=dict(kind='none',wrap=SWBELT),face=dict(eye=(60,38,28),thick=1,blush=1),
  bodyx=dict(bust=1.15,hip=36,sw=10.6,hand=1.15),extras=[belt(SWBELT,3.4,2.3,buckle=BRASS,grow=1.5),biceps])
SW=CAST['strongwoman']; SW['stand']=dict(HIPS,fR=(.02,0,.32),fL=(-.02,0,.30)); SW['gait']=dict(step=.27,up=.10,bob=1.3,arm=.34); SW['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def bb(h,**k): return P_(dict(yaw=80,hR=h,hL=h,eR=(-.2,-.5,1),eL=(-.2,-.5,1),gR='fist',gL='fist',fR=(.0,0,.44),fL=(.0,0,.44),held=(barbell,)),k)
SW['rows']=[('Lifts the barbell',[
   bb((.44,-.86,.40),lean=34,bob=-11,hpitch=10,mouth='flat',brow=1),
   bb((.46,-.04,.42),lean=-4,bob=-6,mouth='wobble',eye='wince',brow=3),
   bb((.04,.92,.46),eR=(-.3,0,1),eL=(-.3,0,1),mouth='shout',eye='shut',brow=3,bob=-2),
   bb((.04,.98,.46),eR=(-.3,0,1),eL=(-.3,0,1),mouth='grin',eye='happy')],'30 30 24 60'),
 ('Ties a heart in iron',[
   P_(yaw=80,hR=(.58,-.24,.46),hL=(.58,-.24,.46),eR=(-.4,-.6,1),eL=(-.4,-.6,1),mouth='smirk',brow=2,held=(ironbar,'straight'),fR=(0,0,.36),fL=(0,0,.36)),
   P_(yaw=80,hR=(.56,-.28,.18),hL=(.56,-.28,.18),eR=(-.2,-.2,1),eL=(-.2,-.2,1),mouth='wobble',eye='wince',brow=3,bob=-2,held=(ironbar,'bent'),fR=(0,0,.40),fL=(0,0,.40)),
   P_(yaw=72,hR=(.56,-.62,.07),hL=(.56,-.62,.07),eR=(-.4,-.8,1),eL=(-.4,-.8,1),mouth='grin',eye='happy',htilt=8,blush=1,held=(ironbar,'heart'),fR=(.04,0,.26),fL=(-.04,0,.26))],'30 40 70'),
 ('A dainty cup of tea',[
   P_(yaw=72,hR=(.54,-.30,.10),hL=(.44,-.56,.14),eR=(-.4,-1,.6),eL=(-.4,-1,.6),gL='palm',mouth='smile',held=[(cup_,1),(saucer,)]),
   P_(yaw=68,hR=(.44,.08,-.08),hL=(.44,-.56,.14),eR=(-.3,-1,.8),eL=(-.4,-1,.6),gL='palm',eye='shut',mouth='flat',hpitch=6,held=[(cup_,0),(saucer,)]),
   P_(yaw=72,hR=(.54,-.30,.10),hL=(.44,-.56,.14),eR=(-.4,-1,.6),eL=(-.4,-1,.6),gL='palm',eye='happy',mouth='smile',htilt=-10,blush=1,held=[(cup_,1),(saucer,)])],'40 40 50'),
 ('Shows her arm',[
   P_(yaw=82,hR=(.02,.22,.80),hL=(.02,.22,.80),eR=(.0,-1,.5),eL=(.0,-1,.5),mouth='grin',flex=1,fR=(0,0,.36),fL=(0,0,.36)),
   P_(yaw=72,lean=-5,hR=(.06,.34,.70),hL=(.06,.34,.70),eR=(.0,-1,.4),eL=(.0,-1,.4),mouth='laugh',eye='happy',flex=1,bob=-1.2,fR=(0,0,.36),fL=(0,0,.36))],'30 40')]+FEEL()
# ================================================================ LIVING STATUE
STSK='a7a5ad'; STRB=M('93919c'); STRD=M('6f6d7c'); STRL=M('b4b1b8'); SAND=M('a1886c'); SANDD=M('7d6752'); LEAFG=M('77885c')
PLH=17
def laurel(F):
    S=F.S; R=F.Rh; h=F.b.hs
    for a in range(18,343,27):
        t=math.radians(a); p=F.P(math.cos(t)*8.0,3.6,math.sin(t)*8.4)
        d=nrm(R@V(-math.sin(t),.35,math.cos(t))); S.cone(p-d*1.4,p+d*1.9,1.25,.35,LEAFG)
def unless_sit(f): return lambda F: None if F.p.get('plinth')=='sit' else f(F)
def statue_floor(F):
    """stand on the block, or sit on its edge"""
    S=F.S; mode=F.p.get('plinth')
    if not mode: return
    if mode=='stand': spin(F,0,floor=PLH+1.0)
    R=F.Rp; S.box(G_(F,0,PLH/2,0),R,(9.6,PLH/2-1.6,9.6),.5,SAND); S.box(G_(F,0,PLH-1.4,0),R,(11.4,1.4,11.4),.6,SAND); S.box(G_(F,0,1.6,0),R,(11.4,1.6,11.4),.6,SANDD)
def coinbowl(F,fall=None):
    S=F.S; c=G_(F,9,2.6,22); S.ell(c,F.Rp,(5.2,2.6,5.2),SWBELT); S.add(5,[*(c+UP*2.2),*F.Rp[:,0],*F.Rp[:,2],5.0,.9,1.0],c,8,LEA)
    for d in(-1.8,.4,2.0): S.ell(c+UP*2.6+F.Rp@V(d*.6,0,d),F.Rp,(1.5,.7,1.5),BRASS)
    if fall is not None: q,u,v=face_cam(); S.ell(c+UP*fall,frame(u,v),(2.3,2.3,.8),BRASS)
def dust(F,n):
    S=F.S; q,u,v=face_cam(); c=F.P(8,-6,0)+q*4
    for i in range(n):
        a=i*2.4; r=4+i*1.5; S.ell(c+u*math.cos(a)*r*1.3+v*(math.sin(a)*r*.7-i*.6)+q*i*.2,np.eye(3),(1.9-.09*i,)*3,STRL)
CAST['living_statue']=person('Living statue','man',STSK,h_curly(2.6,4,1.0),'7f7d89',title='has not moved since breakfast, mostly',browm=STRD,
  trunk=T_(STRB,(lambda x,y,z:np.abs(y-13-z*.9)<1.6,STRD),(vneck(21,4,1.0),STRL)),seat=STRB,colour=(150,148,160),
  legs=dict(m=STRD,shoe='slipper',boot=STRD),arms=dict(kind='short',m=STRB,cuff=STRD),face=dict(nose='long',eye=(62,56,70)),
  bodyx=dict(limb=.92,sw=7.8),extras=[unless_sit(hangcoat(C_(STRB,(lambda u,w:w>.90,STRD),(lambda u,w:((u*11)%1.0)<.30,STRL)),L=.66,open_=4,flare=5.0,fold=7)),belt(STRD,4.4,1.3,knot=True,grow=1.2),unless_sit(cloak(STRD,.74,92,3.4,None,STRL,6,0,.08)),laurel,statue_floor])
LS=CAST['living_statue']; LS['stand']=dict(yaw=62,hR=(.20,-.60,.04),eR=(-.6,-.4,.8),gR='open',lean=-2,hpitch=4); LS['gait']=dict(step=.21,up=.08,bob=.8,arm=.22); LS['near']=dict(hR=(.20,-.60,.04),eR=(-.6,-.4,.8),gR='open')
def still(**k): return P_(dict(yaw=68,plinth='stand',mouth='flat',fR=(.06,0,.16),fL=(-.04,0,.16),held=(coinbowl,)),k)
A_=dict(hR=(.20,.78,.62),eR=(-.3,0,1),gR='open',hL=(.42,-.30,-.22),eL=(-.5,-.5,.8),gL='open')
B_=dict(hR=(.42,.14,-.20),eR=(.2,-1,.3),gR='fist',hL=(.46,-.46,-.34),eL=(-.4,-.8,.8),gL='open')
C__=dict(hR=(.22,.16,.96),eR=(-.3,-.6,1),gR='point',hL=(.10,-.66,.26),eL=(-.9,.1,1),gL='fist')
LS['rows']=[('Holds very still',[still(**A_,hpitch=16),still(**B_,hpitch=-12,lean=8,eye='shut'),still(**C__,yaw=60,hpitch=6,eye='side')],'90 90 90'),
 ('A coin in the bowl',[
   still(**A_,hpitch=16,held=(coinbowl,30)),
   still(**A_,hpitch=-6,eye='side',mouth='oh',brow=2,held=(coinbowl,8)),
   still(yaw=68,lean=30,hpitch=-6,eye='happy',mouth='grin',hR=(.52,-.46,-.26),eR=(-.2,-.5,1),hL=(.16,-.20,.86),eL=(-.4,-.2,1),gL='open'),
   still(yaw=78,eye='shut',mouth='smirk',htilt=14,hR=(.40,.06,.34),eR=(-.3,-1,.6),gR='finger',hL=(.12,-.80,.18))],'40 24 40 40'),
 ('Ah-choo',[
   still(**C__,yaw=60,eye='wince',mouth='oh',brow=2,hpitch=22,lean=-10),
   still(yaw=64,lean=28,hpitch=-24,eye='shut',mouth='shout',brow=3,hR=(.50,-.10,.24),hL=(.50,-.30,.24),gR='open',gL='open',held=[(coinbowl,),(dust,9)]),
   still(yaw=72,eye='wide',mouth='wobble',brow=2,blush=1,htilt=-12,hR=(.40,.04,.02),eR=(-.3,-1,.6),gR='finger',held=[(coinbowl,),(dust,4)])],'30 20 60'),
 ('Tea break',[
   P_(SIT,yaw=62,plinth='sit',bob=-15,hR=(.56,-.22,.14),eR=(-.4,-1,.6),hL=(.36,-.66,.20),eye='open',mouth='smile',fR=(.62,0,.24),fL=(.56,0,.24),held=[(cup_,1)]),
   P_(SIT,yaw=56,plinth='sit',bob=-15,lean=-4,hpitch=10,hR=(.44,.06,-.06),eR=(-.3,-1,.8),hL=(.36,-.66,.20),eye='shut',mouth='flat',fR=(.62,0,.24),fL=(.56,0,.24),held=[(cup_,0)])],'50 40')]+FEEL()
