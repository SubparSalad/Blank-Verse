"""People of the islands: things that float. Net collars with glass floats like the far-folk islands, small hull-shaped hats for two trades, bare feet."""
import sys; sys.path.append('scratch/w/far')
from region import *
import far, cast_isle as CI
from far import CORAL, CORALD, LAGO, LAGOD, FOAM, CORD, GLASS, GLASSB, barefeet, anklets, twave, below, wave, band, sash
CAST={}
SUNY=M('e0a93a'); SEAG=CI.SEAG; BOATW=M('9c6b3a'); BOATD=M('6b4524')
bare=lambda skin,**k:dict(shoe='slipper',boot=barefeet(skin),**k)
GLASSG=Mat('1f3f5a 2f6a90 5a9fc4 a4d6ea eefcff',gloss=.55,bias=.12)
def goggles(F):
    """glass divers' rings on a cord, pushed up to the brow; pose key gog=1 pulls them down over the eyes, gog=2 takes them off"""
    g=F.p.get('gog',0)
    if g==2: return
    h=F.b.hs; y=-.2 if g else 4.6; x=7.3 if g else 6.2
    ring_h(F,y+.3,7.4,7.3,.8,BOATD,tip=(2 if g else 12),x=-.9)
    for k in(1,-1):
        c=F.P(x,y,2.8*k); R=frame(F.Rh[:,0],F.Rh[:,1]); F.S.ell(c,R,V(1.0,2.3,2.4)*h,GLASSG); F.S.ring(c+R[:,0]*.5*h,R,2.5*h,.6*h,BOATD)
def cheeks(F):
    """puffed out, holding a breath"""
    if F.p.get('puff'): [F.S.ell(F.P(5.4,-3.4,4.4*k),F.Rh,V(2.7,2.5,2.4)*F.b.hs,F.ch['facem']) for k in(1,-1)]
def hem(m,t=.70):
    """a band round the leg of the shorts"""
    def go(F):
        for k in(1,-1):
            h=F.W(0,0,F.b.pz*.62*k); d=nrm(F.kn[k]-h); x=nrm(np.cross(d,V(0,0,1))); F.S.ring(h+(F.kn[k]-h)*t,frame(x,np.cross(d,x)),5.7*F.b.limb,1.15,m)
    return go
# ================================================================ REEF DIVER
CAST['reef_diver']=person('Reef diver','woman','deep',h_under(4.6,az=(-112,112)),'1d1826',title='down for a pearl, up with the whole story',trunk=T_(LAGO,(twave(9.0,1.2,.9),FOAM),(twave(5.4,1.1,1.0),CORAL)),seat=LAGOD,colour=(36,120,118),bodyx=dict(hip=38,tl=21.0,limb=1.0),
  legs=dict(kind='shorts',m=LAGOD,**bare('deep')),arms=dict(kind='none'),face=dict(nose='broad',eye=(64,44,34),lash=1,earring=GLASS),
  extras=[CI.netc(n=9,L=4.6,k=.8,rf=1.8),sash(CORAL,3.2,2.4),CI.knot(CORAL,-1),hem(CORAL),anklets(CORD,CORAL),CI.armband(CORD),goggles,cheeks])
# ================================================================ FISH GRILLER
CAST['fish_griller']=person('Fish griller','stout','brown',h_under(3.2,az=(-106,106)),'2a1a14',title='smell that? That is Tuesday',trunk=T_(SUNY,(lambda x,y,z:(x>0)&(np.abs(z)<2.0),FOAM),(twave(3.6,1.0,1.1),CORAL)),seat=LAGOD,colour=(182,130,34),bodyx=dict(be=(9.6,8.8,10.2),pz=10.0),
  legs=dict(kind='shorts',m=LAGOD,**bare('brown')),arms=dict(kind='short',m=SUNY),hat=boathat(SUNY,CORAL,X=12.0,H=5.2,Z=8.2,y=4.6),beard=moustache(.95,.26),face=dict(nose='broad',fat=.9,eye=(66,46,30),blush=1),
  extras=[CI.netc(n=10,L=6.4,k=.9),sash(CORAL,3.6,3.0),CI.tail(CORAL,-34,12,.38,bandm=FOAM),hem(FOAM)])
# ================================================================ HULL CARVER
SNOWH=Mat('8a828c b8b0b4 dcd5d2 f3ede4 fffdf6',bias=.05)
CAST['hull_carver']=person('Hull carver','oldm','tan',h_under(3.8,az=(-108,108)),'e6e0d8',title='a boat is mostly the part you take away',trunk=T_(CORAL,(twave(6.0,1.2,.8),CORALD),(twave(2.8,1.0,1.0),FOAM)),seat=CORALD,colour=(186,86,62),hairm=SNOWH,browm=SNOWH,bodyx=dict(hunch=11,hip=34,limb=1.0),
  legs=dict(kind='bare',**bare('tan')),arms=dict(kind='short',m=CORAL),hat=boathat(BOATW,FOAM,X=13.4,H=5.6,Z=8.6,y=4.2),beard=beard(5.0,.95,True,SNOWH),face=dict(nose='long',age=1,thick=1,eye=(80,60,40)),
  extras=[CI.gownc(C_(LAGO,(below(.80,.035,8),FOAM),(wave(.56,.045,7,.05),LAGOD)),L=.56,flare=4.0,fold=5,depth=.07),sash(FOAM,3.4,2.4),CI.netc(n=10,L=5.6,k=.85,fl=(GLASS,GLASSB,GLASS))])
# ================================================================ TIDE CHILD
def shellbag(F):
    q=F.W(1.0,1.0,-(F.b.pz+2.6)); F.S.ell(q-V(0,3.0,0),F.Rp,(3.2,3.8,3.2),CORD); [F.S.ell(q+F.Rp@V(a,b,0),F.Rp,(1.5,1.3,1.2),m) for a,b,m in((-1.4,.6,CORAL),(1.0,1.0,FOAM),(0,1.6,CORALD))]
CAST['tide_child']=person('Tide child','child','tan',h_bob(5.6,'mess',seed=12,flip=.6),'5a2c1a',title='found forty. Kept fifty',trunk=T_(FOAM,(lambda x,y,z:((y+1.5)%4.6)<2.0,SEAG)),seat=CORAL,colour=(60,130,110),bodyx=dict(hip=21,tl=13.4),
  legs=dict(kind='shorts',m=CORAL,**bare('tan')),arms=dict(kind='none'),face=dict(nose='button',eye=(70,110,100),ez=3.2,gap=1),
  extras=[hem(FOAM),CI.netc(n=8,L=3.6,k=.7,rf=1.8,rc=.6),belt(CORD,1.6,1.0),shellbag])
