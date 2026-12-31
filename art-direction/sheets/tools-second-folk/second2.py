"""Second versions of common townspeople, part 2: guard, merchant, scholar, traveller."""
import sys; sys.path[:0]=['scratch/w/folk','scratch/w/second']
from second1 import *
CAST={}
def who(key,name,*a,**k): CAST[key]=person(name,*a,folder=key,**k); return CAST[key]
def pocketm(m,md,trim,P): return C_(m,*[r for u0,w0,du,dw in P for r in((lambda u,w,a=u0,b=w0,c=du,d=dw:(abs(u-a)<c)&(abs(w-b)<d),md),(lambda u,w,a=u0,b=w0,c=du,d=dw:(abs(u-a)<c*1.15)&(abs(w-b+d)<.018),trim))],(lambda u,w:(w>.95)|(u<.02)|(u>.98),trim))
withh=lambda P,h,**k:[P_(p,h,k) for p in P]
FEELH=lambda h:[('Laugh',withh(laugh(),h),'8 8'),('Surprise',withh(shock(),h),'40'),('Sad',withh(sad(),h),'60')]
# ================================================================ GUARD 2: tall, lean, young, far too keen. Same livery and badge as the first; open helmet, spear, round shield on her back. Salutes everyone.
SHD=Mat('000000 000000'); SHD.r,SHD.gloss,SHD.bias,SHD.gain=CREAM.r,0,.02,CREAM.gain
SHD.pat=lambda l,loc,n,info:(l,[(((loc[:,1]>0)&(loc[:,2]>0))|((loc[:,1]<=0)&(loc[:,2]<=0)),WINE),(np.hypot(loc[:,1],loc[:,2])>8.4,IRON)])
HELM2=Mat('1d1d27 34363f 50535d 71747b 9c9c9b d8d4c8',gloss=.3)
def shield(F,c,X,Y=None,r=10.2): R=frame(nrm(X),V(0,1,0) if Y is None else Y); F.S.ell(c,R,(2.0,r,r),SHD); F.S.ell(c+R[:,0]*1.6,R,(1.9,2.8,2.8),HELM2)
def backshield(F):
    if F.p.get('arm'): c=F.w[-1]+F.Rp@V(3.2,0,0); shield(F,c,F.Rp@V(1,.05,-.25))
    else: b=F.b; shield(F,F.C(-b.ch[0]-3.4,b.tl*.60,0),-F.Rc[:,0],F.Rc[:,1]); [F.S.chain([F.C(-b.ch[0]-.6,b.tl*.9,5.6*k),F.C(0,b.tl+2.8,6.0*k),F.C(b.ch[0]*.9,b.tl*.78,6.2*k),F.C(b.ch[0]*.5,b.tl*.5,8.0*k)],[.9]*4,LEA,.3) for k in(1,-1)]
def spear(F,h=1,d=None,top=30,back=12,pen=1):
    w=F.w[h]; S=F.S
    if d is None: f=V(w[0],1,w[2]); D=V(0,1,0)
    else: D=nrm(F.Rp@A(*d)); f=w-D*back
    pike(F,f,w+D*top,D,pen)
def pike(F,f,t,D,pen=1):
    S=F.S; S.cone(f,t,1.15,1.1,WOODL); q=nrm(VIEWI@V(0,0,1)); X=nrm(np.cross(D,q)); S.cone(t-D*2.5,t+D*1,1.6,1.7,BRASS); S.plate(t,frame(X,D),[(-1.0,0),(-2.7,3.6),(0,12),(2.7,3.6),(1.0,0)],.6,.4,STEEL)
    if pen: a=t-D*3.0; b=t-D*8.5; e=(a+b)/2+(F.Rp@V(1,0,0)*7.0+F.Rp@V(0,0,4))*(1 if pen==1 else 0)+(V(7,-3,0) if pen==2 else V(0,-1.5,0)); S.tri(a,b,e,.5,WINE,.1)
def sallet(F):
    S=F.S; h=F.b.hs; R=F.Rh@rz(-4+F.p.get('tip',0)); g=S.grp(); o=F.P(-1.0+.10*F.p.get('tip',0)*-1,4.2-.09*abs(F.p.get('tip',0)),0); S.ell(o,R,V(8.1,7.4,7.9)*h,HELM2,1.0,g); S.ell(o+R@V(-5.4,-4.6,0)*h,R@rz(24),V(4.6,1.6,7.0)*h,HELM2,1.6,g)
    S.add(5,[*(o+R@V(.3,-.6,0)*h),*R[:,0],*R[:,2],7.9*h,1.0*h,1.02],o,10*h,BRASS); S.ell(o+R@V(0,7.0,0)*h,R,V(3.4,1.2,.9)*h,BRASS)
    for k in(1,-1): S.chain([F.P(.4,1.6,7.0*k),F.P(1.4,-4.6,5.9*k),F.P(3.2,-8.0,1.0*k)],[.75]*3,LEA,.2)
G2=who('guard-2','Guard 2','woman','brown',h_braid('wisps',8,BRASS,shoulder=-1),'1f171c',title='all clear! Still all clear!',trunk=T_(WINE,(lambda x,y,z:(x>0)&(np.abs(z)<4.3)&(y>7.6)&(y<17.4),WINED),(badge,CREAM),(lambda x,y,z:badge(x,y,z)&(((z>0)&(y>12.5))|((z<=0)&(y<=12.5))),RED)),seat=WINED,colour=(112,44,66),
  bodyx=dict(hip=42.5,tl=21.5,sw=7.6,limb=.90,bust=.7,hs=1.04,ua=12.2,fa=12),legs=dict(m=M('3b3640'),shoe='wader',boot=LEA,strap=LEAD),arms=dict(kind='long',m=MAIL,glove=LEA),hat=sallet,face=dict(nose='small',eye=(84,56,36),lash=1,browy=0),base=dict(brow=2),
  extras=[lambda F:F.S.add(5,[*(F.nb+F.Rc@V(.4,.2,0)),*F.Rc[:,0],*F.Rc[:,2],4.7,1.9,1.0],F.nb,9,MAIL),skirt(C_(WINE,(lambda u,w:w>.90,CREAM)),L=.44,flare=3.6,fold=5),belt(LEA,5.0,1.3,buckle=BRASS),backshield])
sh=dict(hR=(.28,-.34,.52),eR=(-.5,-.6,.8),held=(spear,)); G2['hold']=sh; G2['stand']=dict(sh,hL=(-.02,-.92,.12),eL=(-1,0,.3),lean=-3,tilt=0,fR=(0,0,.13),fL=(0,0,.13)); G2['sidex']=.56; G2['gait']=dict(step=.27,up=.20,sway=0,lean=-2,bob=1.3,arm=.40)
G2['holdw']=lambda i,s:dict(hR=(.28+(.04,.0,-.04,.0)[i],-.34+(0,.03,0,.02)[i],.52))
SAL=dict(hL=(.26,.36,.22),eL=(.1,-.3,1),gL='open'); ATT=dict(fR=(0,0,.10),fL=(0,0,.10),tR=22,tL=22)
def dropped(F,x=20): f=G_(F,x-34,1.8,14); t=G_(F,x+30,1.8,20); pike(F,f,t,nrm(t-f),0)
fence=dict(yaw=26,arm=1,eye='glare',brow=-1,hL=(.58,-.30,.10),eL=(-.4,-.6,.9),fR=(-.30,0,.16),fL=(.30,0,.16))
G2['rows']=[('Salutes everyone',[P_(sh,ATT,yaw=62,lean=-4,hpitch=4,eye='wide',mouth='flat',hL=(.60,.10,.60),eL=(0,-.6,1),gL='open'),P_(sh,ATT,SAL,yaw=62,lean=-6,hpitch=6,eye='open',mouth='flat',bob=1),P_(sh,ATT,SAL,yaw=62,lean=-6,hpitch=6,eye='shut',mouth='grin',tip=-16)],'8 40 30'),
 ('Practises alone',[P_(fence,lean=2,bob=-5,hR=(.10,-.36,.16),eR=(-1,.1,.6),held=(spear,1,(1,.12,-.06),30,20)),P_(fence,lean=16,bob=-8,mouth='shout',fR=(-.42,0,.16),fL=(.40,0,.16),hR=(.86,-.16,.04),eR=(-.4,-.6,.8),held=(spear,1,(1,.04,-.04),26,24)),P_(fence,lean=4,bob=-5,mouth='flat',hR=(.34,-.34,.12),eR=(-.8,-.2,.7),held=(spear,1,(1,.30,-.06),28,22))],'16 10 12'),
 ('Drops it',[P_(ATT,yaw=58,bob=1,lean=-6,eye='wide',mouth='oh',hR=(.50,.10,.40),hL=(.50,.06,.36),eR=(-.2,-1,.5),eL=(-.2,-1,.5),gR='open',gL='open',held=(lambda F:pike(F,F.w[1]+V(-26,-18,6),F.w[1]+V(34,-8,8),nrm(V(60,10,2)),2),)),P_(ATT,yaw=58,hpitch=-14,eye='wide',mouth='flat',hR=(.30,-.60,.50),hL=(.30,-.60,.50),gR='open',gL='open',held=(dropped,)),P_(ATT,BEHIND,yaw=58,hyaw=24,hpitch=6,eye='side',mouth='oh',lean=-3,held=(dropped,))],'10 34 50'),
 ('Who goes there?',[P_(sh,yaw=40,lean=8,bob=-3,eye='glare',brow=-1,mouth='shout',hR=(.40,-.52,.06),eR=(-.6,.1,1),hL=(.62,-.06,.06),eL=(-.3,-.8,1),fR=(-.20,0,.2),fL=(.20,0,.2),held=(spear,1,(.52,.95,.10),40,22))],'50'),
 ('It’s only the cat',[P_(sh,yaw=54,hpitch=-14,lean=6,brow=1,eye='happy',mouth='smile',hL=(.40,-.58,.20),gL='open',eL=(-.5,-.6,.8))],'50')]+FEELH(sh)
# ================================================================ MERCHANT 2: a lean man with a black topknot and an indigo coat that is all pockets. Opens it to show the goods. Weighs everything twice.
INDG=M('3f4a86'); INDD=M('2a3060'); SAFR=M('d09a38'); CLAY=M('9a5a3c'); JET='1d181e'
PK=[(.07,.26,.045,.085),(.07,.56,.045,.10),(.18,.42,.04,.085),(.30,.62,.045,.10),(.50,.50,.05,.10),(.70,.62,.045,.10),(.82,.42,.04,.085),(.93,.26,.045,.085),(.93,.56,.045,.10)]
def topknot(F):
    S=F.S; h=F.b.hs; cap(F,1.0); swept(F,(-3.0,8.6),6.0,2.3); g=S.grp(); S.ell(F.P(-3.0,10.6,0),F.Rh,V(3.0,3.4,3.0)*h,F.hairm,.6,g); S.ell(F.P(-3.6,13.2,0),F.Rh,V(2.0,2.0,2.0)*h,F.hairm,.8,g); S.ell(F.P(-3.0,8.4,0),F.Rh,V(2.7,1.0,2.7)*h,SAFR)
    for k in(1,-1): lock(F,(1.2,2.6,6.2*k),(-.1,-1,.1*k),5.0,1.1)
def scales(F,t=0,h=1,idle=0):
    S=F.S; q,u,v=facing(); w=F.w[h]; c=w-V(0,4.0,0)+q*2.0; a=math.radians(t); X=u*math.cos(a)+v*math.sin(a); S.cone(w,c,.55,.55,BRASS); S.cone(c-X*9.5,c+X*9.5,.75,.75,BRASS); S.ell(c,frame(u,v),(1.3,1.3,1.0),BRASS)
    for k in(1,-1): e=c+X*9.2*k; p=e-V(0,8.5,0); [S.cone(e,p+u*2.9*z,.36,.36,LINE) for z in(1,-1)]; S.ell(p,np.eye(3),(3.7,1.2,3.7),BRASS); (S.ell(p+V(0,1.9,0),np.eye(3),(1.8,1.8,1.8),M('4f9a8c',gloss=.6)) if k>0 else S.box(p+V(0,2.0,0),np.eye(3),(1.5,1.6,1.5),.3,IRON))
def opencoat(F):
    S=F.S; b=F.b; q=nrm(VIEWI@V(0,0,1)); LIN_=C_(SAFR,(lambda u,w:(u>.90)|(w>.95)|(w<.05),INDG),(lambda u,w:(np.abs(w-.42)<.018)|(np.abs(w-.74)<.018),CLAY))
    for k in(1,-1):
        a=F.C(b.ch[0]*.72,b.tl*.98,4.6*k); e=F.w[k]+F.Rp@V(1.0,0,1.6*k); L_=a[1]-20; G=np.zeros((6,6,3))
        for i in range(6):
            for j in range(6): s=j/5; t=i/5; p=a*(1-s)+e*s; G[i,j]=V(p[0],p[1],p[2])+V(0,-L_*t*(1-.10*s),0)+F.Rp@V(-1.0*t+.8*math.sin(j*1.9),0,(2.2*t*s+.5*math.sin(i))*k)
        S.cloth(G,.7,LIN_,.3)
        at=lambda t,s:(lambda i,j,fi,fj:G[i,j]*(1-fi)*(1-fj)+G[i+1,j]*fi*(1-fj)+G[i,j+1]*(1-fi)*fj+G[i+1,j+1]*fi*fj)(min(4,int(t*5)),min(4,int(s*5)),t*5-min(4,int(t*5)),s*5-min(4,int(s*5)))+q*1.3
        c=at(.24,.42); S.ell(c,np.eye(3),(2.3,2.3,.9),BRASS if k>0 else STEEL); S.ell(c+q*.7,np.eye(3),(1.5,1.5,.5),WHITE if k>0 else M('b8362c',gloss=.5))
        c=at(.24,.76); S.cone(c+V(0,2.2,0),c-V(0,2.6,0),.6,.6,STEEL); S.ell(c-V(0,3.4,0),np.eye(3),(1.4,1.8,.7),STEEL)
        c=at(.56,.34); m=M('4f9a8c',gloss=.4) if k>0 else M('8a4f8c',gloss=.4); S.ell(c,np.eye(3),(1.9,2.3,1.2),m); S.cone(c+V(0,2.2,0),c+V(0,3.8,0),.8,.8,WOODL)
        c=at(.56,.70); S.ring(c+V(0,1.4,0),np.eye(3),1.3,.5,BRASS); S.cone(c,c-V(0,3.4,0),.55,.55,BRASS); S.cone(c-V(0,3.0,0),c-V(0,3.0,0)+V(1.5,0,0),.5,.5,BRASS)
        c=at(.86,.50); [S.cone(c+V(-3+2*z,1.6,0),c+V(-3+2*z,-1.8,0),.8,.6,[RED,M('4f7fae'),GREENV,PEARL][z]) for z in range(4)]
def coinbite(F,k=0): c=F.P(9.0,-4.4,0) if k==0 else F.w[1]+V(0,3.0,0); F.S.ell(c,frame(F.Rp[:,2],V(0,1,0)),(2.0,2.0,.6),BRASS)
M2=who('merchant-2','Merchant 2','lean','fair',topknot,JET,title='for you, and only today',trunk=T_(INDG,(lambda x,y,z:(x>0)&(np.abs(z)<4.6),CREAM),(lambda x,y,z:(x>0)&(np.abs(z)<4.6)&(y<14),CLAY),(lambda x,y,z:(x>0)&(np.abs(z)<.6)&(y<14),BRASS)),seat=INDD,colour=(62,70,134),
  bodyx=dict(hip=40,tl=22.5,sw=8.0,hunch=2),legs=dict(m=M('8a7a5a'),shoe='shoe',boot=LEAD,baggy=1),arms=dict(kind='long',wide=1,m=INDG,cuff=SAFR),beard=moustache(1.25,-.5,curl=.6),face=dict(nose='long',eye=(70,60,40),earring=BRASS,jaw=.94),base=dict(brow=2),
  extras=[lambda F:None if F.p.get('wing') else coat(pocketm(INDG,INDD,SAFR,PK),L=.66,open_=20,flare=5.0,fold=5,depth=.05)(F),lambda F:coat(INDG,L=.66,open_=70,flare=5.0,fold=5)(F) if F.p.get('wing') else None,lapels(INDD,y0=.3,w=3.4),scarf(SAFR,1,7,1),belt(LEAD,4.4,1.2,buckle=BRASS),pouch(LEA,1,-.5,.7,.9)])
M2['stand']=dict(hR=(.44,-.40,-.14),eR=(-.3,-.5,1),hL=(.42,-.46,-.18),eL=(-.3,-.5,1),lean=3,htilt=4); M2['gait']=dict(step=.28,up=.10,sway=3,lean=5,bob=1.0,arm=.30); M2['near']=dict(hR=(.10,-.72,.10),eR=(-.8,0,1))
wing=dict(wing=1,yaw=78,hR=(.18,-.10,.86),hL=(.18,-.10,.86),eR=(-.4,-.8,.4),eL=(-.4,-.8,.4),held=(opencoat,)); wg=lambda t,**k:P_(dict(yaw=64,hR=(.56,.02,.30),eR=(-.3,-1,.6),held=(scales,t)),k)
M2['rows']=[('Opens his coat',[P_(yaw=70,hyaw=20,eye='side',brow=2,mouth='flat',lean=4,hR=(.40,-.20,-.10),hL=(.40,-.24,-.10),eR=(-.3,-.8,1),eL=(-.3,-.8,1)),P_(wing,mouth='smile'),P_(wing,mouth='grin',eye='happy',htilt=6,lean=4)],'30 14 50'),
 ('Weighs it',[wg(-14,hL=(.10,-.80,.24),hpitch=-4,mouth='flat'),wg(12,hL=(.10,-.80,.24),hpitch=-4,mouth='flat'),wg(0,hL=(.70,-.34,.0),eL=(-.3,-1,.5),gL='finger',eye='side',mouth='smirk')],'14 14 40'),
 ('Bites the coin',[P_(yaw=60,hyaw=-4,eye='wince',mouth='flat',hR=(.46,.02,-.18),eR=(-.1,-1,.6),held=(coinbite,0),hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=60,eye='happy',mouth='grin',hR=(.52,.02,.16),eR=(-.1,-1,.6),held=(coinbite,1),hL=HIPS['hL'],eL=HIPS['eL'])],'20 40'),
 ('Psst',[P_(yaw=54,lean=12,hpitch=-2,htilt=6,eye='side',brow=2,mouth='talk',hL=(.50,.06,.10),eL=(-.2,-1,.6),gL='open',hR=(.20,-.70,.10)),P_(yaw=54,lean=8,eye='open',brow=2,mouth='smirk',hL=(.70,-.26,.10),eL=(-.2,-1,.6),gL='finger',hR=(.20,-.70,.10))],'30 30'),
 ('Bows you off',[P_(yaw=48,lean=30,hpitch=-6,eye='shut',mouth='smile',hR=(.30,-.44,-.30),eR=(-.2,-.4,1),hL=(.30,-.30,.80),eL=(-.4,-.6,.6),gL='palm',fR=(-.14,0,.14),fL=(.14,0,.14))],'44')]+FEEL()
# ================================================================ SCHOLAR 2: short, round, old. White hair like an explosion with pencils stuck in it. Violet gown, old gold, and notes all down her own sleeve.
VIOL=M('6a4a86'); VIOD=M('463060'); OGLD=M('b8923e'); INKB=M('2c3560')
def nest(F):
    cap(F,1.04); around(F,[(82,4,4.6,2.9),(58,7,5.6,2.9),(32,8,6.0,2.9),(6,8,5.6,2.8),(-16,6,4.2,2.4)],lambda q,r:q*1.0+V(-.35,.30,0)+V(*r.uniform(-.35,.35,3)),11,droop=.08,az=(-126,126)); bangs(F,'back',.9)
    S=F.S; h=F.b.hs
    def pencil_(a,b,m): d=nrm(b-a); S.cone(a,b,.9,.9,m); S.cone(b,b+d*2.4,.9,.25,CREAM); S.ell(b+d*2.4,F.Rh,(.5,.5,.5),IRON); S.ell(a-d*.6,F.Rh,(1.2,1.2,1.2),PEARL)
    pencil_(F.P(-3.5,5.0,-13.5),F.P(-2.0,14.0,11.5),SUNY); pencil_(F.P(-4.5,13.5,-9.5),F.P(-3.0,6.5,13.0),RED)
def notes(F):
    """ink on her own left sleeve"""
    a,b=F.el[-1],F.w[-1]; f=nrm(b-a); q=nrm(VIEWI@V(0,0,1)); s=nrm(np.cross(f,q)); R_=3.7*F.b.limb; o=nrm(q-f*np.dot(q,f))
    for i,(t,l) in enumerate(((.18,1.7),(.34,1.2),(.50,1.8),(.66,1.4))): c=a+(b-a)*t+o*(R_*.86); F.S.cone(c-s*l,c+s*l*(.8 if i%2 else 1),.55,.45,INKB)
def lens(F,k=1.0,dx=0):
    S=F.S; q,u,v=facing(); w=F.w[1]; e=F.P(7.2,.2,2.95)+q*4.0+u*dx; r=4.8*k; Q=frame(u,v); S.ell(e,Q,(r,r,.5),GLS2); S.ring(e+q*.3,Q,r,.95,BRASS); S.ell(e+q*.9,Q,(r*.74,r*.62,.5),WHITE); S.ell(e+q*1.4+u*.5,Q,(r*.42,r*.46,.5),M('6a8a5a')); S.ell(e+q*1.9+u*.6,Q,(r*.20,r*.24,.4),Mat('100c14 1a141c 241c26')); S.ell(e+q*2.1-u*r*.12+v*r*.20,Q,(.8,.8,.3),WHITE)
    S.cone(e+(w-e)/np.linalg.norm(w-e)*r,w,1.0,1.2,WOOD)
GLS2=Mat('5c8a90 8ab4b6 b8d8d4 dcf0e8 ffffff',gloss=.5,bias=.2)
def penc(F,h=1,d=(.5,-.8,-.4)): w=F.w[h]; D=nrm(F.Rp@A(*d)); F.S.cone(w-D*4,w+D*3.2,.9,.9,SUNY); F.S.cone(w+D*3.2,w+D*5.2,.9,.25,CREAM)
def snail(F): S=F.S; c=G_(F,25,2.0,-2); S.ell(c,F.Rp,(4.6,1.5,2.0),M('b98a5a')); S.ell(c+V(-.6,3.0,0),F.Rp,(2.9,2.9,1.9),RUST); S.ell(c+V(-.6,3.0,0)+F.Rp@V(0,0,1.6),F.Rp,(1.5,1.5,.9),CREAM); [S.cone(c+F.Rp@V(-4,.6,z),c+F.Rp@V(-5.6,3.6,z*1.6),.5,.45,M('b98a5a')) for z in(-.8,.8)]
O2=who('scholar-2','Scholar 2','gran','pale',nest,'d9d2ce',title='don’t wash that sleeve, it’s chapter nine',trunk=T_(VIOL,(vneck(21,8,.7),CREAM),(lambda x,y,z:(x>0)&(np.abs(np.abs(z)-(y-12)*.60)<1.0)&(y>12.5),OGLD)),seat=VIOL,colour=(98,66,130),hairm=SNOW,browm=ASH,
  bodyx=dict(hip=28,tl=19.5,hunch=6,hs=1.22,sw=8.4),legs=dict(m=LEAD,shoe='boot',boot=M('5a3a2a')),arms=dict(kind='long',wide=1,m=CREAM,cuff=OGLD),face=dict(nose='button',age=1,fat=.8,blush=1,eye=(90,120,80),glasses=None),
  extras=[robe(C_(VIOL,(lambda u,w:(w>.92)|(u<.04)|(u>.96),OGLD)),L=.88,open_=8,flare=5.0),belt(OGLD,4.6,1.2),notes])
O2['stand']=dict(hR=(.40,-.44,-.18),eR=(-.3,-.4,1),hL=(.46,-.40,-.24),eL=(-.3,-.4,1),htilt=6); O2['gait']=dict(step=.24,up=.10,sway=5,bob=1.2,arm=.26,lean=6); O2['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
sleeve=dict(yaw=58,hL=(.50,-.30,-.46),eL=(-.2,-.5,1)); wr=lambda x,y,**k:P_(sleeve,dict(hR=(.50+x,-.12+y,-.02),eR=(-.1,-.4,1),held=(penc,1),hpitch=-10),k)
hunt=dict(yaw=44,lean=22,bob=-5,fR=(-.12,0,.2),fL=(.16,0,.2))
O2['rows']=[('Writes on her sleeve',[wr(0,0,mouth='flat'),wr(.04,-.06,mouth='flat'),wr(.0,-.12,mouth='smile'),wr(.02,.16,hpitch=6,eye='side',brow=2,mouth='oh')],'10 10 10 40'),
 ('Looks closer',[P_(yaw=64,hR=(.52,-.06,.02),eR=(-.1,-.6,1),held=(lens,1.0),hL=(-.30,-.60,-.06),eL=(-.8,0,1),mouth='flat',brow=2),P_(yaw=64,lean=8,hpitch=-2,hR=(.52,-.04,.02),eR=(-.1,-.6,1),held=(lens,1.35),hL=(-.30,-.60,-.06),eL=(-.8,0,1),mouth='oh',brow=2)],'40 50'),
 ('Follows a snail',[P_(hunt,hpitch=-14,hR=(.60,-.24,.06),eR=(-.2,-.4,1),held=[(lens,1.0),(snail,)],hL=(-.30,-.60,-.06),eL=(-.8,0,1)),P_(hunt,hpitch=8,eye='wide',mouth='laugh',hR=(.76,-.44,.06),eR=(-.2,-.4,1),gR='point',held=(snail,),hL=(.30,.10,.40),eL=(-.2,-1,.5),gL='open')],'50 30'),
 ('Where’s my pencil?',[P_(yaw=66,eye='side',brow=1,mouth='frown',hR=(.16,-.70,.12),hL=(.16,-.70,.12),gR='open',gL='open',hyaw=-14),P_(yaw=66,eye='shut',brow=1,mouth='flat',hR=(-.06,.42,.36),eR=(-.2,0,1),hL=(.10,-.80,.20)),P_(yaw=66,eye='happy',mouth='grin',hR=(.46,.04,.30),eR=(-.3,-1,.6),held=(penc,1,(-.3,1,.2)),hL=HIPS['hL'],eL=HIPS['eL'])],'30 24 40'),
 ('Of course!',[P_(yaw=62,lean=-6,bob=1.5,hpitch=8,eye='wide',brow=2,mouth='laugh',hR=(.20,.50,.40),eR=(-.1,-.6,1),gR='finger',hL=(.20,.40,.50),eL=(-.1,-.6,1),gL='open',fR=(-.05,.10,.18),fL=(.04,0,.16))],'44')]+FEEL()
# ================================================================ TRAVELLER 2: a sturdy woman, hair tied up in a tall bundle, striped poncho, bedroll across her back. There is always a stone in her boot.
PONR=M('a8483a'); PONT=M('3f7470'); PONC=M('d9c08e'); ROLLM=M('6f7f5a'); BRWN='4a2c22'
PST=C_(PONR,(lambda u,w:(w>.14)&(w<.20),PONC),(lambda u,w:(w>.30)&(w<.46),PONT),(lambda u,w:(w>.36)&(w<.40),PONC),(lambda u,w:(w>.56)&(w<.62),PONC),(lambda u,w:(w>.74)&(w<.90),PONT),(lambda u,w:(w>.80)&(w<.84)&((u*30)%1<.5),PONC),(lambda u,w:w>.95,PONC))
def poncho(m,mt,L=.50,flare=6.0):
    def go(F):
        b,S=F.b,F.S; o=F.C(-.3,b.tl*.99,0); tube(F,o,F.Rp@rz(-F.p.lean*.6),b.ch[0]*1.10,b.sw+2.6*b.limb,(b.hip+b.tl)*L*F.p.get('pl',1),flare,m,-180,180,rows=7,cols=33,fold=5,depth=.06,cover=False)
        g=S.grp(); S.ell(F.C(-.3,b.tl*.98,0),F.Rc,(b.ch[0]*1.16,4.4,b.sw+3.0*b.limb),mt,2.5,g,'shawl'); S.ell(F.C(-.3,b.tl*1.10,0),F.Rc,(b.ch[0]*.95,3.2,b.sw*.78),mt,2.5,g,'shawl')
    return go
def bundle(F):
    S=F.S; h=F.b.hs; cap(F,1.0); swept(F,(-3.4,8.4),6.0,2.3); bangs(F,'wisps',.8); g=S.grp(); r=np.random.default_rng(5)
    for i in range(4): S.ell(F.P(-3.4-.5*i,10.0+2.7*i,0),F.Rh,V(3.3+.25*i,2.4,3.3+.25*i)*h,F.hairm,1.0,g)
    for i in range(7): a=i*.9; lock(F,(-4.6+1.6*math.cos(a),18.4,1.8*math.sin(a)),(math.cos(a)*.8,.7,math.sin(a)*.8),4.6*r.uniform(.8,1.1),1.7,.5)
    for y in(8.8,13.0): S.ell(F.P(-3.6-(y-8.8)*.14,y,0),F.Rh,V(3.7,1.0,3.7)*h,PONT)
def bedroll(F):
    b,S=F.b,F.S; c=F.C(-b.ch[0]-6.4,b.tl*.66,0); z=F.Rc[:,2]; S.cone(c-z*12.5,c+z*12.5,4.7,4.7,ROLLM,.4); [S.ring(c+z*7*k,frame(F.Rc[:,0],F.Rc[:,1]),4.7,.8,LEAD) for k in(1,-1)]; [S.ell(c+z*12.6*k,F.Rc,(3.2,3.2,.9),PONC) for k in(1,-1)]
    q=c-V(0,9.5,0)+z*8.5; S.ell(q,F.Rp,(3.6,3.3,3.6),IRON); S.ring(q+V(0,3.4,0),frame(z,V(0,1,0)),2.4,.5,IRON)
def sock(F,k=-1,full=1):
    an,kn=F.an[k],F.kn[k]; toe=nrm(ry(-(F.p.yaw))[:,0]); pt=math.radians(F.p.pL if k<0 else F.p.pR); f=nrm(toe*math.cos(pt)+V(0,math.sin(pt),0)); up=nrm(V(0,1,0)-f*f[1]); R=frame(f,up); g=F.S.grp(); F.S.ell(an+R@V(2.8,-2.4,0),R,(8.2,4.7,4.7),CREAM,1.5,g); F.S.ell(an+R@V(8.6,-2.6,0),R,(3.4,3.9,4.2),RED); F.S.cone(an,an+(kn-an)*.46,5.6*F.b.limb,5.4*F.b.limb,CREAM,1.0,g)
def boothand(F,h=1,tilt=0,stone=0):
    w=F.w[h]; R=F.Rp@rz(tilt); S=F.S; g=S.grp(); c=w-R[:,1]*3.5; S.cone(c+R[:,1]*4,c-R[:,1]*4,4.2,3.8,LEA,1,g); S.ell(c+R@V(3.2,-5.6,0),R,(6.2,3.2,3.8),LEA,1.4,g); S.box(c+R@V(2.8,-8.2,0),R,(7.2,.9,3.7),.7,SOLE); S.ell(c+R[:,1]*4.4,R,(3.4,.9,3.4),LEAD)
    if stone: q=c+R[:,1]*5; S.ell(V(q[0],q[1]-stone,q[2])+F.Rp@V(1.5,0,2),F.Rp,(1.7,1.4,1.6),M('a8a294'))
def campfire(F,s=0,x=24):
    S=F.S; [S.cone(G_(F,x+math.cos(a)*7,1.6,math.sin(a)*7),G_(F,x-math.cos(a)*2,3.2,-math.sin(a)*2),1.5,1.3,WOOD) for a in(.3,1.4,2.6,3.9,5.2)]; [flame(S,G_(F,x+2.4*math.cos(i*2.1+s),3.0,2.4*math.sin(i*2.1+s)),1.15+.3*((i+s)%2)) for i in range(3)]
    k=G_(F,x,17,0); [S.cone(G_(F,x+z*.4,33,0),G_(F,x+11*math.cos(z),1,11*math.sin(z)),.8,.8,WOODL) for z in(.4,2.5,4.6)]; S.cone(k+V(0,5,0),G_(F,x,32,0),.4,.4,IRON); S.ell(k,F.Rp,(4.6,4.0,4.6),IRON); S.ell(k+V(0,3.6,0),F.Rp,(2.6,1.1,2.6),IRON); S.cone(k+F.Rp@V(-3.6,.6,0),k+F.Rp@V(-6.6,3.0,0),1.0,.7,IRON); steam(F,k+F.Rp@V(-7.5,6,0),3,.6+.06*s)
T2=who('traveller-2','Traveller 2','woman','tan',bundle,BRWN,title='if it isn’t the left boot, it’s the right one',trunk=T_(SAND),seat=M('5a4a3c'),colour=(150,62,48),
  bodyx=dict(hip=35,tl=20.5,sw=8.0,limb=1.06,be=(5.8,7,6.8),ch=(5.8,7.2,7.2),pz=7.6,hs=1.12,boot=1.08,hand=1.02),legs=dict(m=M('5a4a3c'),shoe='boot',boot=LEA,cuff=CREAM,tuck=1,lace=PONC),arms=dict(kind='long',m=SAND,cuff=LEA),face=dict(nose='broad',fat=.4,eye=(76,92,60),lash=1,ear=1.1,blush=1),
  extras=[poncho(PST,PONR),lambda F:bedroll(F) if not F.p.get('noroll') else None])
T2['stand']=dict(ONEHIP,hR=(.22,-.80,.24),eR=(-.8,-.1,.6),hL=(.12,-.86,.24)); T2['gait']=dict(step=.29,up=.13,lean=6,sway=3,bob=1.3,arm=.40); T2['near']=dict(hR=(.12,-.86,.24))
hop=dict(yaw=50,lean=10,fR=(0,0,.10),fL=(.18,.72,.20),kL=(.9,.6,.7),pL=0)
T2['rows']=[('A stone in her boot',[P_(yaw=34,lean=8,bob=-1,eye='wince',mouth='frown',brow=1,fR=(.10,0,.14),fL=(-.16,.10,.14),pL=-20,hR=(.20,-.70,.36),hL=(.20,-.70,.36)),P_(hop,bob=1.5,eye='wince',mouth='grin',brow=-1,hR=(.52,-.66,-.24),hL=(.50,-.74,.10),eR=(-.3,-.2,1),eL=(-.3,-.2,1)),P_(hop,lean=0,hpitch=-8,eye='open',mouth='flat',hR=(.86,-.60,.30),eR=(-.4,-.8,.8),hL=(.30,-.50,.56),gL='open',held=[(sock,-1),(boothand,1,155,9)]),P_(hop,lean=-2,hpitch=2,eye='glare',brow=1,mouth='flat',hR=(.20,-.78,.36),eR=(-.8,-.1,.6),hL=(.58,-.10,.06),eL=(-.2,-1,.6),gL='palm',held=[(sock,-1),(boothand,1,0,0),(lambda F:F.S.ell(F.w[-1]+F.Rp@V(2.6,2.0,0),F.Rp,(1.7,1.4,1.6),M('a8a294')),)])],'20 12 24 50'),
 ('Boils her tea',[sitm(yaw=36,noroll=1,pl=.8,lean=10,hpitch=-6,hR=(.60,-.40,.02),hL=(.56,-.46,.06),eR=(-.4,-.4,1),eL=(-.4,-.4,1),gR='open',gL='open',held=[(lambda F:F.S.cone(G_(F,-2,8,-12),G_(F,-2,8,12),7.0,7.0,ROLLM,.4),),(campfire,0)]),sitm(yaw=36,noroll=1,pl=.8,lean=10,hpitch=-6,mouth='smile',hR=(.62,-.36,.02),hL=(.58,-.42,.06),eR=(-.4,-.4,1),eL=(-.4,-.4,1),gR='open',gL='open',held=[(lambda F:F.S.cone(G_(F,-2,8,-12),G_(F,-2,8,12),7.0,7.0,ROLLM,.4),),(campfire,1)])],'12 12'),
 ('That way. No, that way',[P_(yaw=70,hyaw=-20,mouth='talk',hL=(.50,.06,.80),eL=(-.2,-1,.3),gL='point',hR=(.12,-.86,.24)),P_(yaw=70,hyaw=20,mouth='talk',eye='side',brow=1,hR=(.50,.06,.80),eR=(-.2,-1,.3),gR='point',hL=(.12,-.86,.24)),P_(yaw=70,htilt=8,mouth='grin',eye='happy',hR=(.44,-.20,.56),hL=(.44,-.20,.56),eR=(-.5,-1,.3),eL=(-.5,-1,.3),gR='palm',gL='palm')],'24 24 36'),
 ('Stretches',[P_(yaw=64,lean=-8,hpitch=12,bob=1,eye='shut',mouth='oh',hR=(-.10,.76,.34),hL=(-.10,.70,.40),eR=(-.3,0,1),eL=(-.3,0,1))],'50'),
 ('Waves',[P_(yaw=66,mouth='smile',eye='happy',hL=(.16,.60,.50),eL=(-.2,-1,.5),gL='open',hR=(.12,-.86,.24)),P_(yaw=66,mouth='smile',eye='happy',hL=(.16,.66,.28),eL=(-.2,-1,.5),gL='open',hR=(.12,-.86,.24))],'9 9')]+FEEL()
for k,v in {'guard-2':'the shield is hard to make out from the side','merchant-2':'the goods inside his coat are only a few pixels each','scholar-2':'the ink on her sleeve hardly shows at this size','traveller-2':'the little campfire is crowded against her legs'}.items(): CAST[k]['rough']=v
