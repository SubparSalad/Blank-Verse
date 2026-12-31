"""Steambather: a snow monkey that found the only warm tub on the mountain and now wears it everywhere. Folded towel on its head, long ladle in its hands, hot water to spare."""
from snow import *
from man import *
FR=fur('3e3038 6a5654 9c8676 c8b498 e8dabc fbf4e0',.13,bias=.04); FACE=Mat('6a1e24 a03c38 d0685a ee9a82 ffc8b0',bias=.10); PALM=Mat('5a2a2c 8c4a46 b87468 dca090',bias=.06)
def pstv(l,q,n): a=np.arctan2(q[:,2],q[:,0])/(2*math.pi)*18; h=(np.sin(np.floor(a)*78.2)*43758.5)%1; return l+(h-.5)*.20-.26*(np.abs((a%1)-.5)>.42)+(noise(q*[1,.15,1],1.2,3)-.5)*.14,[]
TUB=Mat('2e1a14 54301c 804e2a ac743c d4a05c f2cc8c',pat=pstv,bias=.02); TUBI=Mat('2a1812 4a2c1c 6e4628 946436'); HOOP=Mat('16242c 2c4450 4c6c76 7c9ca0 b8d0c8',gloss=.35,bias=.03); WAT=Mat('1c6a7a 34a0a4 70d0c4 b8f0dc ffffff',bias=.0,pat=lambda l,q,n:.44+.34*(np.sin(q[:,0]*.8+np.sin(q[:,2]*.6)*1.7)>.74)-.12*(np.hypot(q[:,0],q[:,2])>14)); TOW=Mat('8a8494 bcb8c0 e6e2e0 fdfaf4 ffffff',bias=.08,pat=lambda l,q,n:(l,[((np.abs(np.abs(q[:,2])-3.6)<.9),STR)])); STR=Mat('1c2c6a 34509c 5c80c8 a0bce8',bias=.08); LAD=Mat('4a2c18 7a4c28 a87840 d4a868 f4d8a0',bias=.04)
class Bather(Man):
    hipw=7.0; hipy=-6; shw=11.5; shy=21; thigh=11; shin=11.5; ua=13; fa=14; neck=(5.0,28.5,0); faces=False; base=dict(yaw=36,pel=(0,30,0),lean=6,fR=(0,3.4,9),fL=(4,3.4,-9),hR=(22,44,14),hL=(30,50,-4),eR=(-.6,-.8,.5),eL=(-.5,-.8,-.5),tub=0,water=1.,wt=0,eye='open',jaw=0,puff=0,towel=(0,0),tl=0,cold=0,lad=1,seat=0,off=None)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        if q['seat']: return
        g=n.grp(); n.cone(hip,kn,5.8,4.6,FR,1.6,g); n.cone(kn,ank,4.6,3.4,FR,1.6,g); F=footframe(n,ank,toe,pitch); g=n.grp(); F.ell((2.6,-1.6,0),(5.6,2.4,3.8),PALM,1,g); [F.cone((6,-1.6,k*1.9),(9.6-abs(k)*.8,-2.2,k*2.5),1.5,1.2,PALM,.6,g) for k in(-1,0,1)]; F.cone((1.4,-1.6,-3*side),(4.4,-2.2,-6.0*side),1.4,1.1,PALM,.6,g)
    def torso(s,B,W,q):
        g=B.grp(); B.ell((0,12,0),(12,13,13),FR,3,g); B.ell((1,20,0),(11,7.5,13.5),FR,3,g)
        T=W.at((0,q['tub'],0),rz(q['tl'])) if q['off'] is None else N(B.S).at((q['off'][0],q['off'][1],q['off'][2]),rz(q['tl'])); q['T']=T; g=T.grp()
        for i in range(24):
            a=2*math.pi*i/24; c,s_=math.cos(a),math.sin(a); T.plate((0,0,0),np.array([[0,c*.13,0],[1,0,0],[0,s_*.13,0]]).T if 0 else I3,[(0,0),(1,0),(0,1)],.1,.1,TUB) if 0 else None
        # hull of staves: outer wall as a ring of boxes, open at the top
        r0,r1,h=16.4,20.6,14.5
        for i in range(18):
            a=2*math.pi*(i+.5)/18; d=A(math.cos(a),0,math.sin(a)); lo=d*r0+A(0,-h,0); hi=d*r1+A(0,h,0); y=nrm(hi-lo); R=np.array([np.cross(y,A(-d[2],0,d[0])),y,A(-d[2],0,d[0])]).T; T.box((lo+hi)/2,(1.5,h+(1.4 if i%3==0 else .5),3.7),.5,TUB,.35,g)
        T.disc((0,-h+1,0),(0,1,0),15.8,1.2,TUBI)
        for y,r in((-8.5,19.7),(6.5,21.5)): T.ring((0,y,0),(0,1,0),r,1.35,HOOP,1)
        if q['water']>0: tl=T.at((0,h-3.2-(1-q['water'])*14,0),rz(q['wt']-q['tl'])); tl.disc((0,0,0),(0,1,0),r1-2.2-(1-q['water'])*2,.6,WAT)
        # rope braces
        for z in((1,-1) if q['off'] is None else ()):
            a=T.P((14,h+.4,13*z)); b=T.P((-15,h+.4,12*z)); m=B.P((-1,27.6,9.6*z)); n=N(B.S); n.curve([a,lerp(a,m,.55)+B.D((2.2,1.2,0)),m,lerp(b,m,.55)+B.D((-2,1.5,0)),b],1.35,1.35,ROPE,10,.4)
    def head(s,H,q):
        g=H.grp(); pf=q['puff']; H.ell((-1,1,0),(9.4,9.0,9.6),FR,2,g); H.ell((-3,-4,0),(7,6,9.6),FR,3,g)
        g=H.grp(); H.ell((5.0,.6,0),(5.4,6.0,6.6),FACE,1.5,g); H.ell((8.0,-3.8,0),(4.6+pf*.6,3.6+pf*.4,4.8+pf),FACE,2,g); H.cone((7.2,4.2,-4.4),(7.2,4.2,4.4),1.6,1.6,FR,1)
        H.stamp((12.4,-1.8,0),(1,.1,0),['k.k'],{'k':'5a1a20'})
        if q['jaw']: H.ell((11.4,-6.0,0),(2.0,.8+q['jaw'],3.2),MOUTH); H.box((12.0,-4.8,0),(.8,.5,2.4),.3,BONE)
        elif not pf: H.stamp((12.0,-5.6,.4),(1,-.1,.1),['kkkk'],{'k':'6a2024'})
        else: H.stamp((12.6,-4.6,.4),(1,-.1,.1),['kk','kk'],{'k':'6a2024'})
        E={'open':['kkk','wkk'],'shut':['...','kkk'],'angry':['kk.','wkk'],'wide':['www','wkw','www'],'happy':['.k.','k.k'],'cold':['k.k','.k.']}[q['eye']]
        for z in(1,-1): H.stamp((9.6,1.8,3.6*z),(.86,.1,.45*z),E,{'k':'1c0e14','w':'fff2dc'},tol=3.5)
        for z in(1,-1): H.ell((-1.6,1.4,9.6*z),(1.6,3.2,2.4),PALM if z>0 else FR); locks(H,[((1-i*1.8,-1.6-i*1.6,8.4*z),(-.35,-.55,.72*z),8.0,3.0) for i in range(4)],FR,3+(z>0))
        tx,tt=q['towel']; t=H.at((-1+tx,9.6,0),rz(tt)); g=H.grp(); t.box((0,.6,0),(6.6,1.5,7.2),1.2,TOW); t.box((.4,3.6,0),(6.0,1.3,6.7),1.1,TOW)
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); n.cone(sh,el,5.6,4.4,FR,2,g); n.cone(el,w,4.6,3.6,FR,2,g); d=nrm(w-el); locks(n,[(el+d*2+A(0,-3,0),(d[0]*-.4,-1,.1*side),6.5,2.6)],FR,2); hand(n,w+d*2.4,d,PALM,3.2)
    def weapon(s,n,q,grip,d,up):
        f=frame(d,up); L=n.at(grip,f); L.cone((-20,0,0),(38,0,0),1.45,1.3,LAD); c=L.at((40,0,0)); g=n.grp(); c.disc((0,0,0),(0,1,0),6.0,4.6,LAD,.5,0,g); c.ring((0,-.6,0),(0,1,0),6.3,.8,HOOP); c.disc((0,5.0,0),(0,1,0),4.7,.5,WAT if q['lad']>.5 else TUBI); q['cup']=c.P((0,5,0))
BA=Bather(); C=dict(pitch=11,size=(232,168),foot=(104,20),zoom=1.0)
RD=dict(wpn=('R',(.86,.50,0),(-.5,.86,0)))
D=lambda **k:BA.shot({**RD,**k},**C)
def L_(dx,dy,dz=0): d=nrm(A(dx,dy,dz)); return ('R',tuple(d),tuple(nrm(A(-d[1],d[0],0))))
def rows():
    idle=[D(),D(pel=(0,29.2,0),tub=.5,hR=(22,43,14),hL=(30,49,-4)),D(pel=(0,28.4,0),tub=.8,towel=(.6,5),puff=1,hR=(22,42,14),hL=(30,48,-4),wt=4),D(pel=(0,29.2,0),tub=.5,towel=(.3,2),eye='shut')]
    wk=[D(fR=(9,3.4,9),fL=(-6,3.4,-9),tl=4,tub=-1,wt=-6),D(fR=(3,3.4,9),fL=(0,10,-9),tub=1.6,pel=(0,31,0),towel=(0,-3)),D(fR=(-6,3.4,9),fL=(11,3.4,-9),tl=-4,tub=-1,wt=6),D(fR=(0,10,9),fL=(4,3.4,-9),tub=1.6,pel=(0,31,0),towel=(0,3))]
    w1=[D(hR=(14,47,14),hL=(20,54,-2),wpn=L_(-.3,-.95),lean=16,eye='shut'),D(hR=(6,66,12),hL=(14,66,-2),wpn=L_(-.62,.78),eye='angry',lean=2),D(yaw=66,hR=(-14,80,10),hL=(-4,78,-4),wpn=L_(-.86,.5,.1),eye='angry',jaw=1.5,lean=-10,pel=(-3,31,0),fR=(-8,3.4,9),fL=(7,3.4,-9))]
    a1=[D(hR=(12,76,10),hL=(18,72,-6),wpn=L_(.25,.97),lean=4,eye='angry',jaw=1.5,pel=(2,31,0),fR=(-12,3.4,9),fL=(10,3.4,-9)),D(hR=(34,52,8),hL=(28,52,-6),wpn=L_(.98,.14),lean=18,lad=0,jaw=2.5,eye='angry',pel=(7,29,0),fR=(-12,3.4,9),fL=(18,3.4,-9),tl=8,wt=14),D(hR=(30,36,8),hL=(24,42,-6),wpn=L_(.82,-.57),lean=24,lad=0,jaw=1.5,eye='happy',pel=(8,28,0),fR=(-12,3.4,9),fL=(18,3.4,-9),tl=6,wt=6)]
    w2=[D(pel=(0,24,0),puff=1,fR=(-2,3.4,11),fL=(8,3.4,-11),tub=-2,eye='shut',wt=-3),D(pel=(0,19,0),puff=2.2,fR=(-4,3.4,13),fL=(10,3.4,-13),tub=-3,eye='angry',lean=10,hR=(18,34,14),hL=(26,36,-4))]
    a2=[D(pel=(4,54,0),fR=(-2,32,11),fL=(10,34,-11),tub=2,eye='happy',jaw=2,hR=(12,80,16),hL=(22,86,-6),wpn=L_(.2,.98),wt=8,tl=-10,towel=(-3,14)),D(pel=(12,45,0),fR=(8,22,11),fL=(18,24,-11),tub=5,tl=12,wt=-14,eye='happy',jaw=2.5,hR=(24,72,14),hL=(30,74,-6),wpn=L_(.6,.8),towel=(-5,22)),D(pel=(17,20,0),fR=(14,3.4,13),fL=(28,3.4,-13),tub=-3,lean=16,eye='angry',jaw=2,water=.55,wt=10,hR=(34,30,14),hL=(40,36,-6),wpn=L_(.92,-.38),towel=(3,-12))]
    gd=[D(pel=(0,9,0),tub=6,seat=1,lean=0,hR=(12,22,8),hL=(14,22,-8),wpn=None,eye='open',towel=(1,-6)),D(pel=(0,2,0),tub=13,seat=1,lean=0,hR=(10,18,6),hL=(12,18,-6),wpn=None,eye='shut',towel=(2,-10),wt=-4)]
    hit=[D(pel=(-5,31,0),lean=-16,hR=(2,66,20),hL=(-6,62,-16),eye='wide',jaw=2.5,tl=-10,towel=(-4,18),wpn=L_(-.45,.89,.1),water=.8,wt=-14,fR=(4,9,9),fL=(-6,3.4,-9))]
    cold=dict(water=0,eye='cold',wpn=None,towel=(4,-18),jaw=1.2)
    out=dict(off=(-46,22,-8),tl=88)
    st=[D(**cold,**out,pel=(8,26,0),lean=20,hR=(24,44,-8),hL=(27,49,8),fR=(8,3.4,7),fL=(14,3.4,-7),x=-1),D(**cold,**out,pel=(8,25,0),lean=24,hR=(23,47,-9),hL=(27,44,9),fR=(8,3.4,7),fL=(14,3.4,-7),x=1)]
    de=[D(**{**cold,'jaw':0},pel=(0,15,0),tub=0,seat=1,lean=4,hR=(18,32,-4),hL=(20,36,4)),D(pel=(0,15,0),tub=0,seat=1,lean=-4,water=1,eye='open',wpn=None,hR=(14,28,16),hL=(16,28,-14),towel=(1,-8)),D(pel=(0,14,0),tub=1,seat=1,lean=-12,water=1,eye='happy',wpn=None,hR=(10,28,20),hL=(12,28,-18),towel=(-2,6),wt=3)]
    return [('Idle','steaming quietly in its tub',idle,'16 12 16 12'),('Walk','waddles, tub and all',wk,'9 9 9 9'),('Warning 1','scoops and winds up the ladle',w1,'10 10 24'),('Attack 1','flings scalding water',a1,'4 8 18'),('Warning 2','crouches with its cheeks full',w2,'12 26'),('Attack 2','hops and drops the tub on you',a2,'10 8 24'),
        ('Ducks','hides in the water, guarding',gd,'8 hold'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','water spilled, shivering',st,'6 6'),('Defeated','gives up and has a soak',de,'30 20 hold')]
NOTE="""## How it fights
- A snow monkey wearing the tub it bathes in. It guards by ducking under the water.
- **Ladle (Attack 1):** scoops and winds up, then flings scalding water a long way. The wind-up is long.
- **Tub drop (Attack 2):** fills its cheeks, hops and lands with the tub on top of the target.
- **The opening:** spill the water (break the tub or hit it in mid hop). Out of the water it shivers and cannot throw until it refills.
- Beaten, not killed: it sits back down and has a soak.

## Effects it needs, on their own layer (for "Draw battle effects")
- Steam rising from the tub at all times, and more when it ducks.
- A thrown arc of hot water from the ladle, and the splash where it lands.
- A big splash and ring of water when the tub drops.
- Cold breath and shiver marks while staggered.
"""
SEQ=[('Idle',0,None),('Walk',-.5,None),('Walk',-.5,None),('Idle',0,None),('Warning 1',0,None),('Attack 1',0,'guard',4),('Idle',0,None),('Warning 2',0,None),('Attack 2',-1.4,'hit',14),('Idle',1.1,None),('Ducks',0,'chop'),('Ducks',0,None),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Staggered',0,None),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('steambather','Steambather','Snow foe. A monkey that found the only warm tub on the mountain and now wears it. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(.88,.96,1.12),.6),seq=SEQ,fx=440)
