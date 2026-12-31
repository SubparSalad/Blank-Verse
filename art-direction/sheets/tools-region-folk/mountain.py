"""People of the high mountains: roofs. Gable hats and slate capes like the far-folk mountain, contour-line stitching, wound leg bands."""
import sys; sys.path.append('scratch/w/far')
from region import *
import far, cast_peak as PK
from far import contour, tcontour, FELT, MOSSG, MOSSD, RUSTY, LICH, felt, legwraps, band
CAST={}
HEATH=M('8a6a9a'); HEATHD=M('5d4a72'); BUTTER=M('e0b544'); SLATB=M('5d7a9c'); SLATBD=M('3c526e'); RUSTD=M('7a3a22')
# ================================================================ TERRACE FARMER
CAST['terrace_farmer']=person('Terrace farmer','woman','olive',h_braid('part',8,RUSTY,shoulder=0),'2e1e16',title='every step of the hill has a name',trunk=T_(RUSTY,(tcontour(4.4,.14),BUTTER)),seat=MOSSG,colour=(160,86,44),
  legs=dict(m=MOSSD,shoe='boot',boot=LEA,cuff=RUSTY,tuck=1),arms=dict(kind='rolled',m=CREAM,cuff=CREAM),hat=PK.house(MOSSG,RUSTY,H=6.6,W_=11.4,L=7.4,line=felt(MOSSG,LICH,n=1.6,t=.15),y=4.0),face=dict(nose='small',lash=1,eye=(70,100,60),blush=1),
  extras=[PK.gown24(C_(RUSTY,(contour(3.0,.16),BUTTER),(band(.88,1.1),MOSSD)),L=.56,flare=5.0,fold=5,depth=.06),legwraps(LICH,CREAM,3),PK.cape(rows=2,n=9,L=7.0,k=.92,rim=MOSSG,up=1.4),belt(LEA,3.2,1.4,buckle=IRON)])
# ================================================================ CHEESE CARRIER
CHEESE=M('e2b23a',gloss=.15); CHEESED=M('b87d22')
CAST['cheese_carrier']=person('Cheese carrier','stout','rosy',h_under(5.2,seed=9,az=(-110,110)),'8a4a22',title='ask before the wheel gets away',trunk=T_(BUTTER,(lambda x,y,z:(x>0)&(np.abs(z)<1.3),RUSTY)),seat=MOSSD,colour=(178,134,36),bodyx=dict(hip=32,be=(9.4,8.8,10.0),pz=9.6),
  legs=dict(m=MOSSD,shoe='boot',boot=LEA,cuff=BUTTER),arms=dict(kind='rolled',m=BUTTER,cuff=CREAM),hat=headband(RUSTY,y=2.6,w=1.5),beard=beard(3.0,.9),face=dict(nose='bulb',fat=.8,blush=1,eye=(70,90,110),thick=1),
  extras=[PK.gown24(PK.KILT,L=.56,flare=3.0,fold=4,depth=.05),legwraps(RUSTY,LICH,3),PK.cape(rows=2,n=10,L=7.2,k=.98,rim=RUSTY,up=1.2),belt(LEA,3.0,1.6,buckle=BRASS)])
# ================================================================ BRIDGE MENDER
CAST['bridge_mender']=person('Bridge mender','lean','tan',h_under(3.2,az=(-108,108)),'2a1c16',title='tested twice, crossed once',trunk=T_(SLATB,(tcontour(5.0,.13),SLATBD)),seat=SLATBD,colour=(70,100,130),bodyx=dict(hip=40,tl=21.0),
  legs=dict(m=SLATBD,shoe='boot',boot=LEA,cuff=RUSTY,tuck=1),arms=dict(kind='rolled',m=SLATB,cuff=LICH),hat=PK.house(RUSTY,SLATBD,H=11.0,W_=7.6,L=6.6,line=felt(RUSTY,CREAM,n=1.5,t=.14),y=4.2),beard=moustache(.62,.22),face=dict(nose='long',eye=(80,100,110),thick=1),
  extras=[PK.tunic(C_(SLATB,(contour(2.0,.18),SLATBD),(band(.86,1.1),RUSTY)),L=.34),belt(LEA,3.2,1.6,buckle=IRON),legwraps(RUSTY,CREAM,4),PK.coil])
# ================================================================ WEATHER WATCHER
SNOWB=Mat('8a828c b8b0b4 dcd5d2 f3ede4 fffdf6',bias=.05)
def longbeard(L=11):
    def go(F):
        beard(3.4,1.0,True,SNOWB)(F); h=F.b.hs; S=F.S; g=S.grp()
        for i in range(4): t=i/3; S.ell(F.P(5.6-1.2*t,-6.0-L*t,0),F.Rh,V(2.6-1.4*t,3.2,3.8-2.4*t)*h,SNOWB,1.2,g)
    return go
CAST['weather_watcher']=person('Weather watcher','lean','fair',h_under(4.6,az=(-104,104)),'e6e0d8',title='it will rain. Or it will not',trunk=T_(HEATH,(tcontour(4.6,.13),HEATHD)),seat=HEATHD,colour=(122,92,148),hairm=SNOWB,browm=SNOWB,bodyx=dict(hunch=12,hip=36,tl=21.0,hs=1.12),
  legs=dict(m=HEATHD,shoe='boot',boot=LEA,cuff=LICH),arms=dict(kind='long',m=HEATH,cuff=LICH),hat=PK.house(HEATHD,LICH,H=13.5,W_=8.6,L=6.8,line=felt(HEATHD,HEATH,n=1.6,t=.15),y=3.6),beard=longbeard(),face=dict(nose='hook',age=1,eye=(90,110,130),thick=1),
  extras=[PK.gown24(C_(HEATH,(contour(3.0,.16),HEATHD),(band(.85,1.1),LICH)),L=.84,flare=5.4,fold=6,depth=.07),PK.cape(rows=3,n=10,L=7.8,k=1.0,rim=LICH,up=1.4),belt(LEA,3.4,1.4)])
