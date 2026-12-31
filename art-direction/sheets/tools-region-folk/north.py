"""People of a cold north. Rolls and coils: tubes stuffed with down, hats wound from one long rope of felt. In snow you dress to be found, so the colours are loud."""
from region import *
CAST={}
def poker(F): q=F.W(2,2.0,-(F.b.pz+2.6)); D=nrm(V(0,-1,0)+F.Rp@V(-.12,0,-.10)); F.S.cone(q-D*4,q+D*15,.75,.7,IRON); F.S.ring(q-D*5.4,frame(F.Rp@V(1,0,0),V(0,1,0)),1.7,.6,IRON); F.S.chain([q+D*15,q+D*16.5+F.Rp@V(2.4,0,0)],[.7,.6],IRON,.2)
EMB=M('cf6a2c'); EMBD=M('96441f'); SMOKE=M('5c5a68'); SMOKED=M('403e4c'); ICE=M('86a6b8'); SAFF=M('d6a035'); MADD=M('a5382f'); MADDD=M('74262a'); FELT=M('b9a893'); FELTD=M('8b7a68'); DEEPB=M('35507a'); DEEPD=M('253755'); SNOWC=Mat('8b8799 b9b8c4 dfdfe2 f6f4ee fffef8',bias=.1)
fboot=lambda m,c:dict(shoe='boot',boot=m,cuff=c)
# ================================================================ STOVE KEEPER
CAST['stove_keeper']=person('Stove keeper','matron','deep',h_under(4.0,az=(-100,100)),'2a1c1c',title='one fire, forty families, never once gone out',trunk=EMB,seat=SMOKED,colour=(160,74,30),bodyx=dict(boot=1.12,hand=1.15),
  legs=dict(m=SMOKED,**fboot(FELT,EMB)),arms=dict(kind='long',m=EMB,glove=LEA),hat=coilhat(SMOKE,EMB,n=4,r0=7.8,taper=1.55,alt=3),face=dict(nose='broad',fat=.6,eye=(70,42,28),blush=1),
  extras=[skirt(rollpat(EMB,5,trim=SMOKE,tw=.2),L=.62,flare=5.2,fold=3,depth=.02),rolls(EMB,SMOKE,1.5,None,6,2.0,alt=3),rollarms(EMB,None,4.1,cuff=SMOKE),chimney(EMB,SMOKE),apron(C_(LEA,(lambda u,w:patch(u,w,.62,.5,.14,.13),LEAD),(lambda u,w:w>.92,LEAD)),L=.50,w=38,flare=4.6,fold=2,tie=LEAD),poker])
# ================================================================ ICE-BOAT BUILDER
CAST['ice_boat_builder']=person('Ice boat builder','big','fair',h_under(5.4,seed=6,az=(-108,108)),'b98a4a',title='it floats, it slides, it does not stop',trunk=DEEPB,seat=SMOKED,colour=(48,76,120),bodyx=dict(hunch=3,boot=1.2),
  legs=dict(m=SMOKED,**fboot(FELTD,SAFF)),arms=dict(kind='long',m=DEEPB,glove=SAFF),hat=rollbrim(MADD,SAFF,2.7,crown=SMOKED),beard=beard(6.5,1.1),face=dict(nose='bulb',thick=1,eye=(70,110,130),blush=1),
  extras=[rolls(DEEPB,ICE,-1.0,None,7,2.3,alt=3),rollarms(DEEPB,ICE,4.4,cuff=ICE),chimney(DEEPB,ICE,2,6.8),toggles(CREAM,3,.24,.8,2.4),belt(LEA,3.0,1.3,buckle=BRASS),rolllegs(SMOKED,None,6,a=.20,r=6.0)])
# ================================================================ NET KNITTER
CAST['net_knitter']=person('Net knitter','gran','pale',h_under(4.6,b='wisps',az=(-104,104)),'d9d4cc',title='the needle is older than the town',trunk=MADD,seat=MADDD,colour=(150,50,42),bodyx=dict(boot=1.2),
  legs=dict(kind='stocking',m=FELTD,**fboot(FELTD,MADD)),arms=dict(kind='long',m=MADD),hat=coilhat(FELT,MADD,n=3,r0=9.8,taper=2.7,r=1.75,y=4.6,alt=2,tip=4),face=dict(nose='hook',age=1,fat=.4,eye=(90,110,120),blush=1),
  extras=[seatskirt(rollpat(MADDD,4,trim=FELT,tw=.12),L=.80,flare=5.0,fold=3,depth=.02),rolls(MADD,None,1.5,None,5,1.9),rollarms(MADD,None,4.0,cuff=FELT,n=2),shawl(M('7f9fae'),.9,knot=ICE),chimney(FELT,None,1,6.0)])
# ================================================================ SLEDGE CHILD
CAST['sledge_child']=person('Sledge child','child','brown',h_under(3.4,b='fringe'),'2b1d1d',title='down is fast, up is somebody’s turn',trunk=SAFF,seat=SAFF,colour=(156,108,24),bodyx=dict(boot=1.05,hand=1.0,limb=.82),
  legs=dict(m=SAFF,baggy=1,**fboot(ICE,SNOWC)),arms=dict(kind='long',m=SAFF,glove=MADD),hat=coilhat(MADD,SNOWC,n=3,r0=7.6,taper=2.1,r=1.6,alt=2,knob=SAFF),face=dict(nose='button',eye=(60,40,34),blush=1,gap=1,ez=3.0),
  extras=[rolls(SAFF,SNOWC,-1.5,None,6,1.9,alt=3),rollarms(SAFF,None,3.9,cuff=MADD,n=2),chimney(SAFF,SNOWC,2,5.9),rolllegs(SAFF,None,5,r=6.9)])
