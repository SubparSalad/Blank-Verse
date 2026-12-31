"""Second versions of common townspeople, part 4: elder woman, elder man, boy, girl."""
import sys; sys.path[:0]=['scratch/w/folk','scratch/w/second']
from second3 import *
CAST={}
def who(key,name,*a,**k): CAST[key]=person(name,*a,folder=key,**k); return CAST[key]
def feel(h): return [('Laugh',[P_(p,h) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],h)],'40'),('Sad',[P_(sad()[0],h)],'60')]
# ================================================================ ELDER WOMAN 2: tall and straight, silver hair piled high, plum dress, saffron shawl. An ear trumpet, and a dance step when she thinks she is alone.
PLUM=M('7d4070'); PLUMD=M('552a4e'); SAFR=M('d98f2c'); SILV='ded8d6'
def piled(F):
    S=F.S; h=F.b.hs; cap(F,1.02); swept(F,(-3.4,10.4),5.8,2.4); g=S.grp()
    for q,r in(((-2.4,9.6,0),(5.6,3.8,5.4)),((-3.2,12.6,0),(4.0,3.4,3.9))): S.ell(F.P(*q),F.Rh,V(*r)*h,F.hairm,1.8,g)
    for i in range(7):
        a_=math.radians(i*51); S.chain([F.P(-2.2+math.cos(a_)*5.4,8.6,math.sin(a_)*5.2),F.P(-2.8+math.cos(a_+.9)*4.0,11.6,math.sin(a_+.9)*3.9),F.P(-3.2+math.cos(a_+1.8)*1.6,14.6,math.sin(a_+1.8)*1.6)],[1.0*h,1.1*h,.5*h],F.hairm,.35)
    S.cone(F.P(-8.4,13.4,5.4),F.P(1.6,11.4,-4.8),.6*h,.6*h,BRASS); S.ell(F.P(-8.8,13.5,5.7),F.Rh,V(1.5,1.5,1.5)*h,SAFR)
    lock(F,(4.6,4.6,4.8),(.1,-1,.4),4.6,.9); lock(F,(4.6,4.6,-4.8),(.1,-1,-.4),4.6,.9)
def trumpet_(F,h=1):
    S=F.S; e=F.P(-.4,-1.4,7.6*h); w=F.w[h]; d=nrm(w-e); b=w+d*6.5; S.cone(e,w,.9,1.5,BRASS); S.cone(w,b,1.5,4.4,BRASS); S.ell(b+d*.3,frame(d,V(0,1,.01)),(.5,3.4,3.4),LEAD)
def sparrow(F,x,z,up=0,dn=0):
    S=F.S; c=G_(F,x,4.6+up,z); br=M('6e4a34'); R=F.Rp@rz(-24*dn); S.ell(c,R,(3.3,2.6,2.6),br); S.ell(c+R@V(-.9,-1.0,0),R,(2.5,1.9,2.75),CREAM)
    hd=c+R@V(-3.0,2.5,0); S.ell(hd,R,(2.1,2.0,2.1),br); S.cone(hd+R@V(-1.6,-.2,0),hd+R@V(-4.0,-.7,0),.9,.3,GOLDB); S.ell(hd+R@V(-1.0,.5,1.8),R,(.5,.5,.5),LEAD)
    S.cone(c+R@V(2.4,.6,0),c+R@V(6.2,4.0,0),1.2,.55,br)
    if not up: [S.cone(c+R@V(.3,-2.0,1.1*k),G_(F,x+.3,.4,z+1.3*k),.45,.45,LEA) for k in(1,-1)]
    if up: [S.tri(c,c+R@V(1.0,5.4,5.6*k),c+R@V(3.6,.8,2.0*k),.45,br,.15) for k in(1,-1)]
GOLDB=M('d8a43a')
def birds(F,n=0):
    for i,(x,z) in enumerate(((27,-4),(34,4),(24,9))):
        dn=1 if (i+n)%3==0 else 0; sparrow(F,x,z,(4.0 if (n==2 and i==1) else 0),dn)
def crumbs(F,n=0):
    w=F.w[1]
    for i in range(9):
        t=(i+.5)/9*min(1,.45*n); a=i*2.4; p=w+F.Rp@V(13*t+math.cos(a)*2.0*t,-(w[1]-1.5)*t*t/max(t,.001)*t*.0,math.sin(a)*4.5*t)+V(0,4.0*math.sin(t*3.1)-(w[1]-1.8)*t*t,0); F.S.ell(p,F.Rp,(.75,.75,.75),CRUST)
def bag(F):
    S=F.S; w=F.w[-1]+F.Rp@V(1.0,-3.0,0); S.ell(w,F.Rp,(3.6,4.0,3.6),M('3f7a6a')); S.ell(w+V(0,3.6,0),F.Rp,(2.2,1.4,2.2),M('3f7a6a')); S.ring(w+V(0,3.2,0),frame(F.Rp@V(1,0,0),F.Rp@V(0,0,1)),2.2,.7,SAFR)
def sweet(F):
    S=F.S; c=F.w[1]+F.Rp@V(1.6,2.0,0); red=M('d8473a',gloss=.4); S.ell(c,F.Rp,(2.2,2.0,2.2),red)
    for k in(1,-1): S.tri(c+F.Rp@V(0,0,1.6*k),c+F.Rp@V(1.6,1.6,4.6*k),c+F.Rp@V(-1.6,-1.6,4.6*k),.5,WHITE,.2)
EW2=who('elder-woman-2','Elder woman 2','woman','fair',piled,SILV,title='speak up, dear. No, not that loud',trunk=T_(PLUM,(vneck(17,5,.8),CREAM)),seat=PLUM,colour=(112,54,100),hairm=Mat('47424e 68626f 908b92 b9b4b4 dedad6',bias=-.02),browm=ASH,
  bodyx=dict(hip=40,tl=20.5,sw=6.8,hunch=0,neck=6.8,hs=1.08),legs=dict(kind='stocking',m=LEAD,shoe='shoe',boot=LEA),arms=dict(kind='long',cuff=CREAM),face=dict(nose='small',age=1,fat=0,eye=(70,58,60),chin=1.0,earring=BRASS),
  extras=[skirt(C_(PLUM,(lambda u,w:(w>.86)&(w<.90),SAFR),(lambda u,w:w>.93,PLUMD)),L=.90,flare=6.6,fold=9,depth=.12),shawl(SAFR,1.15,knot=SAFR,fringe=None),belt(PLUMD,2.6,1.1)])
ew=dict(FOLDED); EW2['stand']=ew; EW2['gait']=dict(step=.20,up=.08,sway=2,arm=.20,lean=0,bob=.7)
tp=dict(hR=(.30,.06,.40),eR=(-.1,-1,.6),gR='fist',hL=(.20,-.55,-.10),eL=(-.5,-.5,.7))
dn=lambda s,**k:P_(dict(yaw=58,bob=1.4,tilt=5*s,htilt=8*s,hR=(.20,-.46,.56),hL=(.20,-.46,.56),eR=(-.5,-.4,1),eL=(-.5,-.4,1),mouth='smile',eye='happy'),k)
fd=dict(yaw=36,lean=8,hpitch=-12,hL=(.30,-.52,-.10),eL=(-.5,-.4,.8),mouth='smile')
EW2['rows']=[('Pardon?',[P_(ew,yaw=54,eye='open',brow=2,mouth='flat'),P_(tp,yaw=54,lean=12,hyaw=8,htilt=7,eye='side',brow=3,mouth='flat',held=(trumpet_,1)),P_(tp,yaw=54,lean=15,htilt=9,eye='wide',brow=3,mouth='oh',held=(trumpet_,1))],'20 24 36'),
 ('A step when nobody’s looking',[P_(ew,yaw=62,hyaw=-26,eye='side',mouth='flat',brow=1),dn(1,fR=(.34,.16,.24),pR=-24),dn(-1,fL=(.34,.16,.24),pL=-24),dn(1,fR=(-.10,.08,.34),pR=-30),P_(ew,yaw=62,hyaw=22,eye='wide',mouth='flat',brow=2)],'30 12 12 12 30'),
 ('Have a sweet',[P_(ew,yaw=46,hpitch=-14,eye='shut',hR=(.42,-.56,-.06),eR=(-.5,-.4,.8),hL=(.42,-.56,-.06),eL=(-.5,-.4,.8),held=(bag,)),P_(yaw=40,lean=10,mouth='smile',eye='happy',hR=(.82,-.22,.06),eR=(-.3,-.9,.7),gR='palm',hL=(.30,-.60,-.06),eL=(-.5,-.4,.8),held=[(bag,),(sweet,)]),P_(yaw=40,lean=14,mouth='oh',eye='open',brow=3,hR=(.92,-.14,.06),eR=(-.3,-.9,.7),gR='palm',hL=(.30,-.60,-.06),eL=(-.5,-.4,.8),held=[(bag,),(sweet,)])],'30 30 24'),
 ('Looks you over',[P_(ew,yaw=50,hpitch=-14,eye='side',brow=3,mouth='flat'),P_(ew,yaw=50,hpitch=8,eye='shut',brow=3,mouth='smile')],'40 30')]+feel(ew)
# ================================================================ ELDER MAN 2: short and round, bobble hat, big white moustache, zigzag jumper, slippers. Plays draughts against himself, and cheats.
JUMP=M('3f6684'); ZIG=M('d3a23c'); HATG=M('4f7a52'); HATD=M('37593c'); SLIP=M('a8453a'); CORD=M('6e5540')
EM2=who('elder-man-2','Elder man 2','stout','rosy',h_fringe(L=4.6),'e6e1da',title='it was THIS big. No, bigger',trunk=T_(JUMP,(lambda x,y,z:((y+np.abs((z%5.0)-2.5)*1.3)%7.0<2.2)&(y>4)&(y<19),ZIG),(lambda x,y,z:y<2.6,HATD)),seat=CORD,colour=(56,96,126),hairm=Mat('8a828c b8b0b4 dcd5d2 f3ede4 fffdf6',bias=.05),browm=SNOW,
  bodyx=dict(hip=26,tl=19.5,hunch=12,sw=8.8,be=(9.8,9.0,10.2),pz=8.8,hs=1.18),legs=dict(m=CORD,shoe='slipper',boot=SLIP),arms=dict(kind='long',cuff=HATD),hat=lambda F:None if F.p.get('hatoff') else knitcap(HATG,pom=SLIP,roll=HATD)(F),beard=moustache(1.7,.5),face=dict(nose='bulb',age=1,eye=(70,58,48),thick=1,ear=1.25,blush=1),extras=[collar(CREAM)])
def flyhat(F,dx,dy,tip):
    S=F.S; c=F.P(dx,6.0+dy,0); R=F.Rh@rz(tip); h=F.b.hs; S.ell(c,R,V(7.6,5.6,7.4)*h,HATG); S.ring(c+R@V(0,-3.2,0),frame(R@V(1,0,0),R@V(0,0,1)),6.6*h,1.5*h,HATD); S.ell(c+R@V(0,6.6,0)*h,R,V(2.2,2.1,2.2)*h,SLIP)
EM2['stand']=dict(BEHIND); EM2['gait']=dict(step=.19,up=.07,sway=6,arm=.22,lean=2,bob=.9)
up_=dict(hR=(.16,.62,.50),hL=(.16,.62,.50),eR=(-.1,-.3,1),eL=(-.1,-.3,1))
span=lambda w,**k:P_(dict(yaw=62,hR=(.52,-.24,w),hL=(.52,-.24,w),eR=(-.4,-.6,1),eL=(-.4,-.6,1),gR='palm',gL='palm'),k)
EM2['rows']=[('The one that got away',[span(-.14,mouth='talk',eye='open',brow=1),span(.22,mouth='oh',eye='wide',brow=2),span(.62,mouth='laugh',eye='wide',brow=3,lean=-4),span(.90,mouth='shout',eye='shut',brow=3,lean=-8,bob=.8)],'20 16 16 36'),
 ('A mighty sneeze',[P_(yaw=30,lean=-12,hpitch=20,mouth='oh',eye='shut',brow=3,hR=(.34,-.06,-.10),eR=(-.3,-1,.6),gR='open',hL=HIPS['hL'],eL=HIPS['eL']),P_(yaw=30,lean=30,hpitch=-18,bob=-3,mouth='shout',eye='wince',brow=-1,hR=(.20,-.50,.40),hL=(.20,-.50,.40),fR=(.18,0,.2),fL=(-.14,0,.2),hatoff=1,held=(flyhat,-6,15,35)),P_(yaw=30,lean=8,mouth='flat',eye='wide',brow=2,hR=(.20,-.70,.30),hL=(.20,-.70,.30),hatoff=1,held=(flyhat,13,6,-28)),P_(yaw=30,mouth='smile',eye='happy',hR=(.14,.50,.22),eR=(-.1,-.2,1),hL=HIPS['hL'],eL=HIPS['eL'])],'30 10 24 30'),
 ('Hurrah!',[P_(yaw=58,mouth='laugh',eye='happy',bob=1.0,**up_),P_(yaw=58,mouth='laugh',eye='happy',bob=-1.6,fR=(.18,.14,.22),**up_)],'10 10'),
 ('Settles his hat',[P_(yaw=58,hR=(.12,.58,.20),eR=(-.1,-.2,1),hL=(.10,.58,.20),eL=(-.1,-.2,1),eye='shut',hpitch=-6),P_(yaw=58,hR=(.12,.46,.20),eR=(-.1,-.2,1),hL=(.10,.46,.20),eL=(-.1,-.2,1),eye='happy',mouth='smile')],'14 30')]+FEEL()
# ================================================================ BOY 2: freckled, ginger and round, bowl haircut, patched green jumper, a scarf far too long. There is a frog in his pocket.
GING='a9471c'; GRN=M('5a7e3c'); GRND=M('3f5c2a'); PATCH=M('a9b060'); SCR=M('b8432f'); SHO=M('5c4a6a'); FRG=M('7fb13a',gloss=.3); FRGB=M('d8d67a'); FRECK=M('a4542c')
def bowlcut(F):
    S=F.S; h=F.b.hs; h_bob(4.6,b='fringe',flip=.06,seed=9)(F)
    for z in(-2.9,2.9): [S.ell(F.P(6.5+a,-1.3+b,z+c),F.Rh,V(.5,.5,.5)*h,FRECK) for a,b,c in((0,0,0),(-.3,-1.1,.9*np.sign(z)))]
def longscarf(m,n,sw=0):
    def go(F):
        S=F.S; b=F.b; o=F.nb+F.Rc@V(.4,.8,0); g=S.grp(); S.add(5,[*o,*F.Rc[:,0],*F.Rc[:,2],4.2*b.hs,1.9,1.0],o,8,m); q=o+F.Rc@V(3.8,-.6,2.2)
        for k,(dz,L) in enumerate(((3.8,7),(-3.0,6))):
            st=o+F.Rc@V(3.6 if k==0 else -3.6,-1.0,dz); sgn=1 if k==0 else -1; pts=[st]; c=st
            for i in range(L): c=c+F.Rc@V(.55*sgn+math.sin(i*1.7+sw)*.7,-3.9,dz*.14); c=V(c[0],max(c[1],2.0),c[2]); pts.append(c)
            for i in range(L): S.cone(pts[i],pts[i+1],1.6,1.6,(m if i%2 else CREAM))
    return go
def frog(F,c,leap=0):
    S=F.S; R=F.Rp@rz(18 if leap else 0); S.ell(c,R,(3.4,2.6,3.0),FRG); S.ell(c+R@V(.8,-1.0,0),R,(2.6,1.6,2.6),FRGB)
    for k in(1,-1):
        e=c+R@V(2.0,2.5,1.6*k); S.ell(e,R,(1.35,1.35,1.35),FRG); S.ell(e+R@V(1.0,.2,.3*k),R,(.65,.8,.65),WHITE); S.ell(e+R@V(1.6,.2,.4*k),R,(.4,.45,.4),LEAD)
        if leap: S.chain([c+R@V(-2.0,-.6,2.2*k),c+R@V(-5.6,-1.0,3.4*k),c+R@V(-8.8,-3.4,3.0*k)],[1.2,.9,.5],FRG,.3)
        else: S.ell(c+R@V(-1.0,-1.4,2.8*k),R,(2.2,1.3,1.1),FRG); S.ell(c+R@V(2.6,-2.0,2.0*k),R,(1.4,.6,.9),FRG)
def held_frog(F,up=2.2): c=(F.w[1]+F.w[-1])/2+F.Rp@V(1.4,up,0); frog(F,c)
def frog_at(F,x,y,z,leap=1): frog(F,G_(F,x,y,z),leap)
def pocketfrog(F): frog(F,F.W(F.b.be[0]*.80,1.0,F.b.pz*.72))
def headfrog(F): frog(F,F.P(-.6,13.2,0))
BO2=who('boy-2','Boy 2','child','pale',bowlcut,GING,title='he followed me home. In my pocket',trunk=T_(GRN,(lambda x,y,z:(x>0)&(np.abs(y-8.6)<2.2)&(np.abs(z-2.0)<2.2),PATCH),(lambda x,y,z:(x<0)&(np.abs(y-6.0)<2.0)&(np.abs(z+1.6)<2.0),PATCH),(lambda x,y,z:y<2.0,GRND)),seat=SHO,colour=(84,118,56),
  bodyx=dict(hip=21,tl=14.4,ch=(5.0,5.8,5.8),be=(6.0,6.0,6.2),pz=6.0,limb=.84,hs=1.12),legs=dict(kind='shorts',m=SHO,shoe='boot',boot=LEA,sock=CREAM),arms=dict(kind='long',m=GRN,cuff=GRND),face=dict(nose='button',eye=(56,92,60),blush=1,gap=1,ez=3.0,ear=1.2),extras=[longscarf(SCR,0)])
bs=dict(POCKET,htilt=4); BO2['stand']=bs; BO2['gait']=dict(step=.28,up=.15,sway=5,bob=1.5,arm=.38)
two=lambda y,x=.62,**k:P_(dict(yaw=42,hR=(x,y,-.06),hL=(x,y,-.06),eR=(-.5,-.6,1),eL=(-.5,-.6,1),gR='palm',gL='palm'),k)
lunge=lambda y,**k:P_(dict(yaw=26,lean=28,bob=-4,hR=(.86,y,.10),hL=(.86,y,.10),eR=(-.3,-.4,1),eL=(-.3,-.4,1),gR='open',gL='open',fR=(.34,.02,.2),fL=(-.30,.08,.2),mouth='shout',eye='wide',brow=2),k)
inno=dict(yaw=62,hR=BEHIND['hR'],eR=BEHIND['eR'],hL=BEHIND['hL'],eL=BEHIND['eL'])
BO2['rows']=[('Shows you his frog',[P_(bs,yaw=46,eye='side',mouth='smirk',held=(pocketfrog,)),two(-.36,mouth='smile',eye='open',held=(held_frog,)),two(-.14,.78,mouth='grin',eye='happy',lean=6,held=(held_frog,))],'24 16 44'),
 ('It gets away!',[two(-.34,.66,mouth='oh',eye='wide',brow=2,held=[(frog_at,19,21,0,1)]),lunge(-.30,held=[(frog_at,26,17,0,1)]),lunge(-.62,lean=40,bob=-7,held=[(frog_at,29,3.2,0,0)]),lunge(-.54,lean=34,held=[(frog_at,36,14,0,1)])],'10 8 14 8'),
 ('After it',[P_(p,held=[(frog_at,30,(14,3,12,3)[i],0,(1,0,1,0)[i])]) for i,p in enumerate(RUN(14))],'6 6 6 6'),
 ('What frog?',[P_(inno,eye='side',mouth='smirk',htilt=8,held=(pocketfrog,)),P_(inno,eye='happy',mouth='oh',hpitch=8,held=(headfrog,)),P_(inno,eye='wide',mouth='flat',brow=3,held=(headfrog,))],'30 30 36')]+FEEL()
# ================================================================ GIRL 2: chestnut hair in one sprout on top, striped shirt, red dungarees. Rides a hobby horse everywhere.
CHES='74381e'; DUN=M('c0473a'); DUND=M('8a2f28'); STR=M('4d78a8'); HORSE=M('4d3b46'); MANE=M('e3d3b4')
def sprout(F):
    S=F.S; h=F.b.hs; cap(F,1.0); bangs(F,'fringe'); [lock(F,(x,3.6,z),(dx,-1,z*.05),4.4,1.3) for x,z,dx in((-4.6,4.6,-.2),(-4.6,-4.6,-.2),(-6.4,0,-.5),(-2.0,6.0,0),(-2.0,-6.0,0))]
    b0=F.P(-.4,8.0,0); S.ring(F.P(-.4,9.6,0),F.Rh,1.6*h,1.0*h,DUN)
    for dx,dz,L in((-3.4,0,15.0),(1.6,1.8,13.6),(-.8,-2.2,14.0)): S.chain([b0,F.P(-.4+dx*.25,12.4,dz*.4),F.P(-.4+dx,L+.6,dz),F.P(-.4+dx*1.9,L-1.2,dz*1.7)],[1.7*h,1.6*h,1.2*h,.35*h],F.hairm,.35)
def horsehead(F,top,R,lift=0,nod=0):
    S=F.S
    n=top+R@V(1.8,5.4,0); S.cone(top,n,2.6,3.6,HORSE); hd=n+R@V(1.6,3.0,0); S.ell(hd,R,(4.6,4.3,3.6),HORSE); m=hd+R@V(8.0,-4.4-nod,0); S.cone(hd,m,4.0,2.6,HORSE); S.ell(m+R@V(.5,-.2,0),R,(2.6,2.5,2.7),CREAM)
    S.chain([hd+R@V(1.2,4.0,0),hd+R@V(4.6,1.8,0),m+R@V(-.6,2.0,0)],[1.1,1.3,1.0],WHITE,.3)
    for k in(1,-1):
        S.cone(hd+R@V(-1.6,3.0,2.2*k),hd+R@V(-2.2,7.2,3.2*k),1.7,.3,HORSE); S.ell(hd+R@V(2.2,1.2,3.4*k),R,(1.3,1.5,.8),LEAD); S.ell(m+R@V(1.8,.2,1.8*k),R,(.6,.7,.6),LEAD)
    for i in range(6):
        q=top+R@V(-1.2+i*.2,.6+i*2.2,0); S.chain([q,q+R@V(-3.8,.6,0)+V(0,math.sin(i+lift)*.6,0),q+R@V(-6.4,-2.0,0)],[1.5,1.3,.4],MANE,.4)
    S.ring(m+R@V(-2.6,1.1,0),frame(R@V(0,0,1),R@V(.55,.83,0)),3.6,.8,DUN)
    return m
def hobby(F,lift=0,pitch=0,nod=0):
    S=F.S; a=G_(F,-17,2.6+lift*.3,0); top=F.W(18.0,.4+lift,3.6); S.cone(a,top,.95,1.05,WOODL); S.add(5,[*a,*F.Rp[:,0],*F.Rp[:,1],2.4,1.1,1.0],a,6,LEA)
    R=F.Rp@ry(-58)@rz(pitch); m=horsehead(F,top,R,lift,nod)
    for h in(1,-1): S.chain([m+R@V(-2.6,-.6,2.4*h),(m+F.w[h])/2+V(0,-3.0,0),F.w[h]],[.55,.55,.55],DUN,.1)
def beside(F):
    S=F.S; prof=abs(F.p.yaw)<40; x,z,ang=(13,10,-12) if prof else (3,12.5,-80); a=G_(F,x,2.6,z); top=G_(F,x,17.5,z); S.cone(a,top,.95,1.05,WOODL); S.add(5,[*a,*F.Rp[:,0],*F.Rp[:,1],2.4,1.1,1.0],a,6,LEA)
    horsehead(F,top,F.Rp@ry(ang))
def carrot(F,h=-1):
    w=F.w[h]; d=nrm(F.Rp@V(1,.25,0)); F.S.cone(w,w+d*6.4,1.5,.35,M('e07a28')); [F.S.cone(w,w-d*3.0+V(0,1.4*k,0),.6,.25,GREENV) for k in(0,1,-1)]
GI2=who('girl-2','Girl 2','small','tan',sprout,CHES,title='he says we’re not tired',trunk=T_(CREAM,(lambda x,y,z:((y%3.2)<1.4)&(y>6.4),STR),(lambda x,y,z:y<6.4,DUN),(front(3.0,-9,9.4),DUN),(lambda x,y,z:(np.abs(np.abs(z)-2.6)<.75)&(y>8),DUN)),seat=DUN,colour=(152,56,46),
  bodyx=dict(hip=19,tl=12.8,hs=1.10),legs=dict(m=DUN,shoe='boot',boot=LEA,cuff=DUND),arms=dict(kind='long',m=CREAM,cuff=STR),face=dict(nose='button',eye=(72,46,28),blush=1,gap=1,ez=3.0),extras=[buttons(BRASS,2,(-2.0,2.0),.55,.6)])
rd=dict(hR=(.66,-.52,-.04),hL=(.66,-.52,-.04),eR=(-.6,-.4,1),eL=(-.6,-.4,1),mouth='smile',held=(hobby,),fR=(0,0,.24),fL=(0,0,.24))
GI2['hold']=rd; GI2['stand']=dict(hR=(.30,-.52,.54),eR=(-.6,-.3,1),hL=(.06,-.92,.18),htilt=5,mouth='smile',held=(beside,)); GI2['gait']=dict(step=.30,up=.18,bob=1.5,arm=0.0); GI2['holdw']=lambda i,s:dict(hR=(.66,-.52+(0,.05,0,.05)[i],-.04),hL=(.66,-.52+(0,.05,0,.05)[i],-.04))
def gal(i,p): return P_(p,hR=rd['hR'],hL=rd['hL'],eR=rd['eR'],eL=rd['eL'],held=(hobby,(0,2.6,0,2.6)[i],(6,-4,8,-4)[i]))
GI2['rows']=[('Gallops',[gal(i,p) for i,p in enumerate(RUN(14))],'6 6 6 6'),
 ('Whoa!',[P_(rd,yaw=24,lean=-14,mouth='shout',eye='wince',hR=(.40,-.28,.04),hL=(.40,-.28,.04),held=(hobby,5.0,30),fR=(.34,0,.2),fL=(-.10,0,.2)),P_(rd,yaw=24,lean=-6,mouth='grin',held=(hobby,1.0,8))],'14 30'),
 ('Gives him a carrot',[P_(rd,yaw=34,hL=(.20,-.66,.20),held=[(hobby,0,0),(carrot,)]),P_(rd,yaw=34,hL=(.96,-.10,.02),eL=(-.3,-.8,.8),mouth='smile',held=[(hobby,0,-6),(carrot,)]),P_(rd,yaw=34,hL=(.92,-.14,.02),eL=(-.3,-.8,.8),eye='happy',mouth='grin',held=(hobby,0,-12,1.4))],'20 24 30'),
 ('Tells him a secret',[P_(rd,yaw=40,lean=16,htilt=6,eye='side',mouth='oh',hL=(.62,.06,-.20),eL=(-.2,-1,.4),gL='open',held=(hobby,1.0,14)),P_(rd,yaw=40,lean=16,htilt=6,eye='happy',mouth='smile',hL=(.62,.06,-.20),eL=(-.2,-1,.4),gL='open',held=(hobby,1.0,20))],'30 30')]+feel(rd)
for k,v in {'elder-woman-2':'the sweet is only a few pixels','elder-man-2':'the flying hat is drawn a little simpler than the worn one','boy-2':'his freckles barely show at this size','girl-2':'walking toward you, the horse is mostly a dark shape'}.items(): CAST[k]['rough']=v
