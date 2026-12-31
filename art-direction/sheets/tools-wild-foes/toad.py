"""Bellows Toad: a bog toad with a pleated throat like a blacksmith's bellows. It pumps, and the whole marsh leans."""
from wild import *
def pt(l,q,n):
    v=noise(q,.20,5); w=noise(q,.62,9); return l+(noise(q,.9,2)-.5)*.14+(w>.72)*.14-.14*((w>.64)&(w<=.72)),[((v>.66)&(n[:,1]>-.1),SPOT)]
SKIN=Mat('12180f 26321a 435426 687a34 949c4a c8c478',pat=pt,bias=.0); SPOT=Mat('241410 4c2a18 7c4a22 ae7430 dca652',bias=.0); BEL=Mat('4c4630 80784c b4a86c dcd294 f8f2c4',bias=.04,pat=lambda l,q,n:l+(noise(q,.8,3)-.5)*.16); LIP=Mat('34301a 6a5e2c a4923e d8c25e f4e694',bias=.02); PLE=Mat('3e1414 78261e b84a2c e8804a fcbc78 ffe8b0',bias=.03,gloss=.15); PLC=Mat('5a1c18 943220 cc5c34 f09458 ffcc88',bias=.16); PLD=Mat('200c10 401418 6a2420 98402e'); TON=Mat('5a1626 98304a d45a70 f49a9c ffd4c8',gloss=.3,bias=.05); GOLD=Mat('7a3c0c c47a18 f4b830 ffe676 fffac8',bias=.18,gloss=.3)
PAD=Mat('10281c 1c4a30 2e7044 549a56 94c470',bias=.04,pat=lambda l,q,n:l-.14*(np.abs(np.sin(np.arctan2(q[:,2],q[:,0])*4.5))<.13)); LOT=Mat('7a2e5c b85686 e890ac fcccd0 fff2ea',bias=.12); TOE=Mat('3a3a1a 6a6830 a0984c d0c47c')
P0=dict(x=0,y=19,pitch=8,jaw=0,sac=.35,fN=(17,0),fF=(19,0),hN=(-7,0),hF=(-5,0),eye='open',ton=None,roll=0,sqz=0,hy=0,crouch=0,ey=0,air=0,flat=0)
def toad(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),ry(-q['hy'])@rz(q['pitch'])@rx(q['roll'])); g=n.grp(); fl=q['flat']
    B.ell((-9,0,0),(17,13.4-fl*3,17+fl*3),SKIN,3,g); B.ell((3,2.4,0),(15,12-fl*3,17+fl*2),SKIN,4,g); B.ell((-3,-5.2,0),(17,9.4-fl*2,15.6+fl*3),BEL,2,n.grp())
    for z in(1,-1):
        for i in range(5): B.ell((-1-i*4.6,10.8-i*.9-abs(z)*.6,z*(5.6+math.sin(i*2.2)*1.6)),1.9-.12*i,SPOT if i%2 else SKIN,.6)
    # lily pad worn on the hips, with a bud
    pd=B.at((-13,13.2-fl*3,1.5),rz(16)@rx(6)); pd.plate((0,0,0),np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T,[(9.4*math.cos(t),9.4*math.sin(t)) for t in np.linspace(.35,2*math.pi-.35,15)]+[(1.4,0)],.35,.45,PAD); b=pd.at((-2.4,1.6,1),rz(-6))
    for i in range(6): t=i*math.pi/3; b.cone((0,0,0),(2.4*math.cos(t),4.6,2.4*math.sin(t)),1.5,.7,LOT,.3)
    b.cone((0,.6,0),(0,5.6,0),1.6,.6,LOT.w(None,bias=.3))
    # head: upper half and a hinged lower jaw
    H=B.at((9,3.6,0),rz(q['jaw']*.35)); g=n.grp(); H.ell((0,1.6,0),(13.6,7.4,15.4),SKIN,2,g); H.ell((7,-.4,0),(8.6,4.8,12.6),SKIN,2,g); H.cone((-2,-3.2,14.6),(12.2,-2.6,8.6),1.15,1.0,LIP,.4); H.cone((12.2,-2.6,8.6),(15.4,-2.4,0),1.0,1.0,LIP,.4); H.cone((12.2,-2.6,-8.6),(15.4,-2.4,0),1.0,1.0,LIP,.4)
    J=B.at((1,-.6,0),rz(-q['jaw']*.65)); g=n.grp(); J.ell((8,-3.0,0),(13.6,4.8,14.4),BEL,2,g); J.ell((14.4,-2.4,0),(7.4,3.8,10.4),BEL,2,g)
    if q['jaw']>6: B.ell((9,-.6,0),(12.4,3.6+q['jaw']*.09,12.6),MOUTH); J.ell((10,.8,0),(8.6,2.0,8.0),TON)
    for z in(1,-1): H.ell((14.8,2.0,2.3*z),(.8,.7,.8),DARK)
    # eyes on turrets
    for z in(1,-1):
        g=n.grp(); H.ell((-.6,7.0,8.8*z),(5.4,5.2,4.8),SKIN,1.5,g); e=A(1.2,8.8+q['ey'],10.0*z); op=q['eye']
        if op!='shut': H.ell(e,4.1,GOLD); H.stamp(e+A(1.7,.2,3.4*z),(.42,.12,.9*z),{'open':['.kkk.','.kkk.'],'wide':['.kk.','kkkk','.kk.'],'angry':['kkkk','.kkk']}[op],{'k':'14100e'},tol=3); H.ell(e+A(-1.2,2.0 if op=='open' else (3.2 if op=='wide' else 1.7),0),(4.6,3.0 if op!='wide' else 2.2,4.5),SKIN,.4)
        else: H.ell(e+A(-.2,.2,0),(4.7,4.3,4.6),SKIN,.4); H.stamp(e+A(1.7,-1.0,3.6*z),(.42,.12,.9*z),['k...k','.kkk.'],{'k':'14100e'},tol=3)
    # the bellows: pleats that open forward and down
    s=q['sac']; k=6; d=pol(-58+s*30,1); o=B.inv(J.P((11,-5.4,0))); c=A(*o); st=1.1+s*3.6; rr=5.2+s*7.2
    if s>.02:
        for i in range(k):
            t=(i+.5)/k; r=rr*math.sin(math.pi*(.20+.62*t))**.7; B.cone(c+d*(i*st-1.4),c+d*(i*st+1.4),max(r-1.6,.8),max(r-1.6,.8),PLD); B.ring(c+d*i*st,d,r,1.15+s*.55,PLE,1,x=(0,0,1))
        B.ell(c+d*((k-1)*st+.6),(1.8+s,rr*.62,rr*.62),PLC,0,None,basis(d,(0,0,1)))
    # tongue
    if q['ton']:
        T=[J.P((8,1.6,0))]+[A(a,b_,0) for a,b_ in q['ton']]; W=N(n.S); W.curve([n.inv(t) for t in T],2.5,1.9,TON,14,.5); e=T[-1]; W.ell(e,(4.4,3.2,3.8),TON,1.5)
    # legs
    for z,f in((1,q['fN']),(-1,q['fF'])):
        sh=B.P((6,-4,13.5*z)); b=f[2] if len(f)>2 else 0; ft=A(q['x']*.0+f[0],f[1]+2.0,(18.5+(f[3] if len(f)>3 else 0))*z); j,e=limb(n,sh,ft,10,10,(-.3,.2,1.0*z),(5.0,3.6,2.7),SKIN,1.6); F=n.at(e,rz(-b)); [F.cone((0,-.4,0),(math.cos(a)*7.2,-1.4,math.sin(a)*7.2+z*1),1.6,1.35,TOE,.6) for a in(-.7,0,.7)]
    for z,f in((1,q['hN']),(-1,q['hF'])):
        hp=B.P((-15,-3,11*z)); b=f[2] if len(f)>2 else 0; ft=A(f[0],f[1]+2.0,20.5*z); ext=f[3] if len(f)>3 else 0; g=n.grp(); j,e=ik(hp,ft,17,17.5,(.75-ext,.65,.55*z)); n.cone(hp,j,7.4,5.4,SKIN,2.2,g); n.cone(j,e,5.2,2.8,SKIN,1.6,n.grp()); F=n.at(e,rz(-b)); [F.cone((-1,0,0),(math.cos(a)*10.5,-1.3,math.sin(a)*8+z*1),1.9,1.3,TOE,.7) for a in(-.55,0,.55)]
    return n
C=dict(yaw=36,pitch=13,size=(256,124),foot=(104,20),zoom=1.0)
D=lambda yaw=36,**k:render(toad(k),**{**C,'yaw':yaw})
def rows():
    idle=[D(sac=.30),D(sac=.42,y=19.4,pitch=9),D(sac=.54,y=19.8,pitch=10,eye='open'),D(sac=.40,y=19.2,pitch=9,eye='shut')]
    hop=[D(sac=.2,y=15,pitch=2,ey=-1),D(sac=.05,y=30,pitch=26,x=4,fN=(18,10,-10),fF=(20,11,-10),hN=(-22,1,40,.9),hF=(-20,2,40,.9)),D(sac=.05,y=40,pitch=6,x=6,fN=(24,24,-20),fF=(26,25,-20),hN=(-28,18,60,1.0),hF=(-26,19,60,1.0)),D(sac=.1,y=25,pitch=-14,x=6,fN=(24,0,-6),fF=(26,0,-6),hN=(-6,14,20),hF=(-4,15,20)),D(sac=.45,y=16,pitch=6,ey=-1)]
    w1=[D(sac=.15,y=18,pitch=2,eye='angry'),D(sac=.05,y=17,x=-4,pitch=10,eye='angry',jaw=4),D(sac=0,y=16.6,x=-6,pitch=13,eye='angry',jaw=8,ey=-.6)]
    a1=[D(sac=0,jaw=26,x=3,pitch=2,eye='wide',ton=[(28,25),(44,26),(58,23)]),D(sac=0,jaw=36,x=6,pitch=-2,eye='angry',ton=[(38,24),(66,25),(98,17)],y=18),D(sac=0,jaw=34,x=5,pitch=0,eye='angry',ton=[(34,20),(54,28),(72,18),(80,24)],y=18),D(sac=.0,jaw=12,x=0,pitch=6,eye='shut',ton=[(24,20),(32,17)]),D(sac=.25,pitch=8,eye='shut',ey=-1)]
    w2=[D(sac=.55,pitch=10,eye='wide'),D(sac=.85,pitch=16,y=21,eye='wide',x=-2),D(sac=1.12,pitch=20,y=22,eye='wide',x=-4,ey=.8)]
    a2=[D(sac=.12,jaw=74,pitch=2,x=5,y=17.4,eye='shut',fN=(20,0),fF=(22,0)),D(sac=.05,jaw=82,pitch=0,x=6,y=17,eye='shut',fN=(20,0),fF=(22,0),hy=8),D(sac=.1,jaw=20,pitch=5,x=2,y=17.4,eye='open')]
    w3=[D(sac=.2,y=13,pitch=-4,eye='angry',ey=-1),D(sac=.2,y=12,x=-4,pitch=8,eye='angry',ey=-1.4)]
    a3=[D(sac=.05,y=50,pitch=30,x=2,fN=(22,34,-30),fF=(24,35,-30),hN=(-20,18,60,1.),hF=(-18,20,60,1.),eye='wide',jaw=8),D(sac=.05,y=56,pitch=-8,x=8,fN=(30,46,-30),fF=(32,47,-30),hN=(-26,44,60,1.),hF=(-24,45,60,1.),eye='angry'),D(sac=.02,y=12,pitch=3,x=8,flat=1.2,jaw=8,fN=(31,0,0,7),fF=(33,0,0,7),hN=(-14,0,0,.75),hF=(-12,0,0,.75),eye='shut'),D(sac=.3,y=15,pitch=4,x=2,flat=.4,eye='open')]
    hit=[D(sac=.75,y=25,pitch=32,x=-9,roll=6,jaw=30,eye='shut',fN=(14,16,-30),fF=(18,19,-30),hN=(-9,0),hF=(-7,0))]
    st=[D(sac=.25,y=14.6,pitch=-2,roll=6,eye='shut',jaw=10,flat=.5,ton=[(24,10),(31,4)],fN=(20,0,0,3),fF=(20,0,0,3)),D(sac=.12,y=14,pitch=-3,roll=-6,eye='shut',jaw=12,flat=.5,ton=[(24,9),(32,3.4)],fN=(20,0,0,3),fF=(20,0,0,3))]
    de=[D(sac=.9,y=17,pitch=14,eye='wide',jaw=10),D(sac=.15,y=12,pitch=2,flat=.8,eye='shut',jaw=6,fN=(24,0,0,5),fF=(26,0,0,5)),D(sac=.04,y=9.4,pitch=0,flat=1.3,eye='open',ey=-1.6,fN=(27,0,0,7),fF=(29,0,0,7))]
    return [('Idle','the bellows breathe',idle,'12 12 14 12'),('Hop','',hop,'6 4 7 5 8'),('Warning 1','swallows and leans back',w1,'6 8 12'),('Attack 1','tongue, very long reach',a1,'3 10 8 5 10'),('Warning 2','pumps the bellows full',w2,'10 10 16'),('Attack 2','one enormous croak (rings are separate)',a2,'8 18 8'),('Warning 3','squats',w3,'8 12'),('Attack 3','belly flop',a3,'6 8 18 8'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','forgets its tongue',st,'14 14'),('Defeated','lets all the air out and goes flat',de,'8 10 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=6)
    else: sheet.go('bellows-toad','Bellows Toad','Swamp foe. Pulls you in with its tongue, blows you back with its croak. # drawings.',rows(),C,rough='',move=-2.2,fx=470,bg=('bgstrand',(.78,.92,.80),.7))
