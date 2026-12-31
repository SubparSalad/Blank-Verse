"""People of the desert: shade you wear. Bone cloth, clay and mint like the far-folk desert, plus smoked-glass visors and pleated reed shade collars."""
import sys; sys.path.append('scratch/w/far')
from region import *
import far, cast_sand as CS
from far import BONE, CLAY, CLAYD, MINT, MINTD, ty
CAST={}
def visor2(band=None,y=5.2,X=8.4,Z=8.2,tip=-27,glass=None):
    """a half moon of amber smoked glass, big enough to read"""
    def go(F):
        S=F.S; h=F.b.hs; ring_h(F,y-.2,7.4,7.3,1.0,band or LEA,tip=6,x=-.9); n=12; R=F.Rh@rz(tip); Q=frame(R[:,0],R[:,2]); o=F.P(2.6,y,0); pts=[(math.cos(a)*X*h,math.sin(a)*Z*h) for a in np.radians(np.linspace(-90,90,n))]
        S.plate(o,Q,pts,.55,.3,glass or AMBERG); S.chain([o+Q@V(p[0],p[1],0) for p in pts],[.34*h]*n,band or LEA,.2)
    return go
MINTL=M('8cc0a8'); SUNC=M('dd9a3c'); CINN=M('a85a34'); TURQ=M('3c9c98'); BONE2=M('d8c8a8')
GL1=Mat('1f4a44 2f7a68 55b096 9fe0c4 e8fff2',gloss=.5,bias=.05); GL2=Mat('6b2f10 a8541a dd8a28 f8bd58 fff0b8',gloss=.5,bias=.1)
slip=lambda m=LEA:dict(shoe='slipper',boot=m)
def short_(m,F_=None): return dict(kind='short',m=m)
# ================================================================ WELL KEEPER
CAST['well_keeper']=person('Well keeper','lean','deep',h_under(3.0,az=(-104,104)),'e4ded6',title='one cup is one cup',trunk=T_(BONE,(lambda x,y,z:(x>0)&(np.abs(z)<1.4)&(y>3),CINN)),seat=BONE,colour=(150,82,48),bodyx=dict(hunch=5,hip=40,tl=21.0),
  legs=dict(m=CINN,baggy=1,tuck=1,**slip()),arms=dict(kind='rolled',m=BONE,cuff=TURQ),beard=beard(3.6,.9),face=dict(nose='long',age=1,thick=1,eye=(70,48,34)),
  extras=[panels(C_(BONE,(lambda u,w:w>.86,CINN)),L=.66,flare=3.4),CS.shintie(TURQ),far.sash(TURQ,3.4,2.8,tail=12),far.furled(C_(BONE,(lambda u,w:((u*4)%1)<.4,CINN)),edge=TURQ,L=28),beads([GL1,GL2],n=9),visor2()])
# ================================================================ SUN COOK
CAST['sun_cook']=person('Sun cook','woman','brown',h_braid('part',9,CINN,shoulder=0),'2a1a1a',title='dinner is served when the sun says',trunk=T_(TURQ,(ty(-9,6),BONE)),seat=BONE,colour=(40,116,112),
  legs=dict(m=CINN,baggy=1,tuck=1,**slip()),arms=dict(kind='short',m=TURQ,wrap=BONE),face=dict(nose='small',eye=(66,42,30),lash=1,earring=GL2,blush=1),
  extras=[CS.gownc(C_(BONE,(lambda u,w:(w>.78)&(w<.92),TURQ),(lambda u,w:(w>.60)&(w<.68),CINN)),L=.66,flare=5,fold=7,depth=.11),far.sash(CINN,3.4,2.8,tail=10,side=-1),CS.shintie(TURQ),shadecollar(BONE,TURQ,side=16.5,back=18,frnt=9,drop=2.0,rim=CINN,tilt=4),visor2()])
# ================================================================ SHADE SELLER
CAST['shade_seller']=person('Shade seller','stout','tan',h_under(3.4,az=(-100,100)),'3a241a',title='cool by the hour, very cheap after noon',trunk=T_(BONE,(lambda x,y,z:((np.abs(z)>3.0)&(((z+40)%5)<2.4)),CINN)),seat=CINN,colour=(158,84,46),bodyx=dict(be=(9.4,8.8,10.0),pz=9.8),
  legs=dict(m=MINTD,baggy=1,tuck=1,**slip()),arms=dict(kind='rolled',m=BONE,cuff=CINN),beard=moustache(.9,.25),face=dict(nose='broad',fat=.8,eye=(72,50,34),blush=1),
  extras=[panels(C_(TURQ,(lambda u,w:w>.86,BONE)),L=.54,flare=3.0,w=36,back=False),far.sash(SUNC,4.0,3.2,tail=10),beads([GL2,GL1,GL1],n=11,dip=6.6),shadecollar(CINN,BONE,side=17.5,back=16,frnt=8,drop=1.8,rim=TURQ),visor2(band=CINN)])
# ================================================================ DOORSTEP CHILD
CAST['doorstep_child']=person('Doorstep child','child','olive',h_bob(6.0,'fringe',seed=8),'3a2014',title='the sand comes back. So do I',trunk=T_(SUNC,(ty(8.0,10.0),BONE)),seat=BONE,colour=(176,116,32),bodyx=dict(hip=22,tl=14.0),
  legs=dict(m=BONE,baggy=1,tuck=1,**slip()),arms=dict(kind='short',m=SUNC),face=dict(nose='button',eye=(86,58,34),ez=3.0),
  extras=[panels(C_(TURQ,(lambda u,w:w>.82,BONE)),L=.56,flare=2.6,w=36),far.sash(CINN,1.8,2.0),shadecollar(BONE,SUNC,R0=4.4,side=12.5,back=13,frnt=7,drop=1.6,n=18,rim=TURQ),visor2(band=TURQ,y=4.0,X=10.4,Z=10.0,tip=-36)])
