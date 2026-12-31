"""Tide Crab: carries its own rock pool on its back, anemone, limpets, small fish and all. Spits the water out of it."""
from pal import *
import sys
BLU=Mat('0e1c30 17344e 24566e 3f8290 76b2ac c0e0cc',gloss=.25); BLD=BLU.w(lambda l,q,n:l+(fbm(q,.5,2)-.5)*.26+np.where(noise(q,.55,8)>.72,.18,0)); CREAM=Mat('6a4a38 a8805c dcb888 f8e4bc',bias=.08); TIPW=Mat('7a3a2a b8623c e89a5c ffd49a',bias=.1)
def prock(l,q,n): v=fbm(q,.22,4); r=l+(v-.5)*.5+(noise(q,.9,3)-.5)*.16; return r,[((q[:,1]>1.2)&(v>.52),MOSS),((noise(q,.5,12)>.79),LIMP)]
ROCKM=Mat('241c22 41363a 645552 8c7a6e b6a48e dccdb0',pat=prock,bias=.02); MOSS=Mat('1c2a18 33481f 55702c 84983f b8bc64'); LIMP=Mat('8a7a68 c4b496 f0e6c8',bias=.1)
WATER=Mat('14607a 2492a4 58c4c0 b0ecdc ffffff',pat=lambda l,q,n:.46+.30*(np.sin(q[:,0]*.9+np.sin(q[:,2]*.7)*1.6)>.72)-.16*(np.hypot(q[:,0],q[:,2])>9.4),bias=0); ANEM=Mat('5a1438 962650 d44c6c f48c90 ffd0b8',bias=.1); LIMC=Mat('5c5048 948470 ccbc9c f4ead0',bias=.05); FISH=Mat('a83c10 e87020 ffb040 ffe89a',bias=.15); KELP=Mat('1c2410 3a4418 62682a 8c8a3c')
def crab(p):
    q=dict(y=13,tilt=0,roll=0,dx=0,phase=None,legs=None,R=(23,9,17),L=(22,10,-15),Rd=(1,.35,-.1),Ld=(1,.35,.1),open=18,openL=18,look=(1,0),eye=8,shut=False,water=1.,wt=0,fish=(4,2.4,3,20),cheek=0,anem=0,jaw=0); q.update(p)
    n=N(); S=n.S; b=n.at((q['dx'],q['y'],0),rz(q['tilt'])@rx(q['roll']))
    for s in(1,-1):
        for i,a in enumerate((44,14,-16,-44)):
            ph=q['phase']; lift=0; sx=0
            if ph is not None: w=(ph+(i%2)*.5+(0 if s>0 else .5))%1; sx=math.cos(w*2*math.pi)*4.5; lift=max(0,math.sin(w*2*math.pi))*5.5
            hip=b.P((math.sin(math.radians(a))*10,-1,s*9.5)); f=A(math.sin(math.radians(a))*28+sx+q['dx']*.5,lift+.8,s*(21+2.4*(i in(1,2))))
            if q['legs']: f=f+A(*q['legs'])*A(1,1,s)
            kn,f=ik(hip,f,13,15,A(0,1,s*.35)); d=nrm(f-kn); g=S.grp(); n.cone(hip,kn,2.7,2.2,BLD,.6,g); n.cone(kn,kn+d*7.5,2.5,1.9,BLU,.6,g); n.cone(kn+d*7.5,f,1.8,.45,TIPW,.4,g)
    # body
    g=S.grp(); b.ell((1,0,0),(14,6.6,14.6),BLD,2,g); b.ell((9,-.6,0),(6.4,5.2,10.4),BLD,2,g); b.ell((5,-3.8,0),(10.6,4.0,11),CREAM,1.5,g)
    for z in(-7,-3.5,0,3.5,7): b.cone((13.6-abs(z)*.32,2.2,z),(16.2-abs(z)*.4,3.2,z*1.06),1.25,.4,TIPW)
    # the pool: a ring of rock with water in it
    pl=b.at((-3.5,7.5,0),rz(4)); g=S.grp(); r=np.random.default_rng(6); pl.ell((0,-2.5,0),(15.5,7.0,16),ROCKM,2,g)
    for i in range(12):
        a=2*math.pi*i/12; k=r.uniform(.86,1.16); pl.ell((14*math.cos(a),2.8+r.uniform(-.9,1.6),14.4*math.sin(a)),(4.4*k,4.6*k,4.2*k),ROCKM,1.6,g)
    if q['water']>.15: tl=pl.at((0,1.2+q['water']*2.8,0),rz(q['wt'])); tl.disc((0,0,0),(0,1,0),12.4,.6,WATER)
    else: pl.disc((0,.4,0),(0,1,0),11.6,.4,DARK)
    # anemone, limpets, weed over the edge, one small fish
    an=pl.at((-12.5,6.4,8.5),rz(8)); an.cone((0,-2,0),(0,2.6,0),3.0,2.5,ANEM.w(bias=-.05),.5); cl=q['anem']
    for i in range(9): a=2*math.pi*i/9; an.curve([(1.6*math.cos(a),2.4,1.6*math.sin(a)),((3.6-2.2*cl)*math.cos(a),5.0+cl,(3.6-2.2*cl)*math.sin(a)),((4.8-4.2*cl)*math.cos(a),6.6-1.2*cl,(4.8-4.2*cl)*math.sin(a))],1.0,.8,ANEM,4)
    for x,y,z,k in((4,2.2,17.4,2.4),(-3.6,.4,18.2,1.9),(10.4,1.2,14,1.7)): e=nrm(A(x*.4,1.2,z)); pl.cone((x,y,z),A(x,y,z)+e*k*.8,k,k*.35,LIMC,.3)
    for x,L in((-15.5,1),(-12.5,.7),(12.0,.8)): z=9 if x<0 else 11; pl.curve([(x*.8,5,z*.9),(x*1.06,3,z*1.25),(x*1.12,-3,z*1.4),(x*1.06,-3-6*L,z*1.38)],1.5,.7,KELP,7)
    if q['fish'] and q['water']>.15:
        x,y,z,a=q['fish']; F=pl.at((x,1.2+q['water']*2.8+y,z),rz(a)); F.ell((0,0,0),(3.2,1.9,1.3),FISH); F.cone((-2.6,0,0),(-4.6,1.4,0),.8,.6,FISH); F.cone((-2.6,0,0),(-4.6,-1.4,0),.8,.6,FISH); F.stamp((1.6,.5,1.1),(.2,.2,1),['k'],{'k':'1a0e14'})
    # eyes, cheeks and mouth plates
    for s in(1,-1):
        o=b.P((13.4,3.2,4.4*s)); t=o+b.D(A(2+q['look'][0],q['eye'],1.3*s)); n.cone(o,t,1.35,1.3,BLU); e=t+A(0,1.0,0); n.ell(e,2.9,BONE.w(bias=.35)); n.ell(e+A(-.7,1.0,0),(2.9,2.4,3.1),BLU,0) if not q['shut'] else n.ell(e,(3.1,3.1,3.1),BLU)
        n.stamp(e+A(2.6,-.3,1.8),(1,0,.8),['kkk'] if q['shut'] else ['kk','kk'],{'k':'120a14'})
        if q['cheek']: b.ell((13,-1.6,5.4*s),(3+q['cheek']*2.4,2.6+q['cheek']*1.8,3+q['cheek']*2.0),CREAM,1)
    if q['jaw']: b.ell((15.2,-1.2,0),(1.8,2.6,3.0),MOUTH); b.ell((16.2,-1.2,0),(1.2,1.6,1.9),DARK)
    else: b.stamp((15.6,-.9,0),(1,0,0),['k.kk.k','.k..k.'],{'k':'2c1a1a'})
    # two matched, broad claws like shovels
    for s,h,op,cd in((1,q['R'],q['open'],q['Rd']),(-1,q['L'],q['openL'],q['Ld'])):
        k=1.34 if s>0 else 1.16; sh=b.P((10,.5,10.5*s)); w=A(*h)+A(q['dx'],0,0); el,w=ik(sh,w,10.5,11,A(-.2,.5,s)); g=S.grp(); n.cone(sh,el,3.0,3.2,BLD,.8,g); n.cone(el,w,3.2,3.4,BLU,.8,g); n.ell(el,3.6,BLU,.8,g); c=n.at(w,frame(nrm(A(*cd)),A(0,1,.15*s))); g=S.grp()
        c.ell((4.2*k,0,0),(5.6*k,5.2*k,3.6*k),BLD,1.2,g); [c.ell(((1.6+i*2.4)*k,4.6*k-i*.5,0),1.0*k,TIPW) for i in range(3)]
        c.cone((7.0*k,-2.2*k,0),(12.4*k,-1.6*k,0),2.8*k,1.2*k,BLU,1.2,g); c.cone((12.2*k,-1.6*k,0),(14.0*k,-.6*k,0),1.2*k,.5*k,TIPW,.4,g); [c.ell(((8.4+i*1.8)*k,-.2*k+i*.1,0),.75*k,BONE) for i in range(3)]
        u=c.at((6.2*k,2.2*k,0),rz(op)); g=S.grp(); u.cone((0,0,0),(4.6*k,1.2*k,0),2.8*k,2.3*k,BLU,1,g); u.cone((4.6*k,1.2*k,0),(7.8*k,-.6*k,0),2.2*k,.6*k,TIPW,1,g); [u.ell(((2.6+i*1.9)*k,-1.1*k+i*.2,0),.7*k,BONE) for i in range(3)]
    return n
C=dict(yaw=34,pitch=15,size=(176,128),foot=(78,20),zoom=1.32); D=lambda **k:render(crab(k),**C)
def rows():
    idle=[D(wt=2),D(y=12.2,R=(23,8.2,17),L=(22,9.2,-15),eye=7.4,wt=-1,fish=(5,1.2,3,-20),anem=.15),D(y=12,wt=-3,eye=7.4,look=(.4,.6),R=(23,8.2,17),L=(22,9.2,-15),openL=28,fish=None,anem=.3),D(wt=0,fish=(1,1.4,3,34),open=6)]
    mv=[D(phase=i/4,y=13+(i%2)*1.2,tilt=(-2,2)[i%2],wt=(5,-5)[i%2],fish=None if i%2 else (4,2.6,3,20)) for i in range(4)]
    w1=[D(R=(18,22,19),L=(18,22,-17),Rd=(.6,.8,-.2),Ld=(.6,.8,.2),open=30,openL=30,tilt=4,wt=-4),D(R=(10,34,19),L=(12,34,-17),Rd=(.35,1,-.2),Ld=(.35,1,.2),open=44,openL=44,tilt=10,y=15,dx=-3,look=(1.5,.3),wt=-9,fish=(-3,3,3,40)),D(R=(9,35,19),L=(11,35,-17),Rd=(.3,1,-.2),Ld=(.3,1,.2),open=50,openL=50,tilt=11,y=15.4,dx=-4,look=(1.5,.3),wt=-10,fish=(-3,3.6,3,48))]
    a1=[D(R=(28,26,14),L=(28,24,-12),Rd=(1,.3,-.3),Ld=(1,.3,.3),open=36,openL=36,tilt=-3,dx=4,y=13.5,wt=6),D(R=(36,8,9),L=(35,8,-8),Rd=(1,-.2,-.3),Ld=(1,-.2,.3),open=24,openL=24,tilt=-9,dx=9,y=11,wt=12,fish=(8,3.4,3,-30)),D(R=(36,7,8),L=(35,7,-7),Rd=(1,-.12,-.35),Ld=(1,-.12,.35),open=0,openL=0,tilt=-9,dx=9,y=10.6,wt=10,fish=None),D(R=(29,8,14),L=(28,8,-12),open=8,openL=8,tilt=-3,dx=3,y=12,wt=-2)]
    w2=[D(cheek=.5,tilt=4,wt=-4,water=.8,R=(17,9,20),L=(16,9,-18),anem=.5),D(cheek=1.2,tilt=9,y=14,dx=-3,wt=-9,water=.5,R=(15,10,20),L=(14,10,-18),anem=.8,fish=(0,2,3,10),look=(1.4,0)),D(cheek=1.5,tilt=11,y=14.4,dx=-4,wt=-11,water=.4,R=(14,10,20),L=(13,10,-18),anem=1,fish=(0,2,3,-10),look=(1.4,0))]
    a2=[D(cheek=.4,jaw=1,tilt=-8,y=12.6,dx=4,wt=6,water=.25,R=(12,8,22),L=(12,8,-20),anem=1,fish=None,look=(2,0)),D(cheek=0,jaw=1,tilt=-3,y=12.4,dx=0,water=.25,R=(14,8,21),L=(14,8,-19),anem=.8,fish=None),D(water=.7,anem=.4,wt=2)]
    hit=[D(R=(4,27,23),Rd=(-.3,1,.2),L=(8,28,-20),Ld=(-.1,1,-.2),open=50,openL=50,tilt=20,y=15,dx=-7,eye=5,shut=True,wt=-20,fish=(2,9,3,80),anem=1)]
    sg=[D(y=8.6,R=(21,3.8,20),Rd=(.9,-.1,.3),L=(20,4,-18),Ld=(.9,-.1,-.3),open=8,openL=8,eye=4.6,look=(-1,2),roll=5,tilt=-4,wt=4,legs=(0,0,5),water=.7,fish=(3,.6,3,0),anem=.6),D(y=8,R=(21,3.6,20),Rd=(.9,-.1,.3),L=(20,4,-18),Ld=(.9,-.1,-.3),open=14,openL=4,eye=4.2,look=(1.4,-2),roll=-4,tilt=-3,wt=-4,legs=(0,0,5),water=.7,fish=None,anem=.6)]
    de=[D(y=9,tilt=-8,R=(18,7,16),L=(18,8,-13),eye=4,shut=True,open=4,openL=4,wt=8,anem=1),D(y=5,R=(15,3.6,13),L=(15,4,-11),Rd=(.8,0,-.6),Ld=(.8,0,.6),eye=1.6,shut=True,open=2,openL=2,legs=(-3,0,-6),anem=.8,fish=None),D(y=4,R=(14,3.2,11),L=(14,3.4,-9),Rd=(.8,0,-.7),Ld=(.8,0,.7),eye=2.4,open=1,openL=1,legs=(-5,0,-8),anem=0,fish=(4,2.4,3,20))]
    return [('Idle','',idle,'13 13 13 13'),('Move','the pool slops',mv,'7 7 7 7'),('Warning 1','both claws go up',w1,'6 10 12'),('Attack 1','claps shut',a1,'3 5 16 7'),('Warning 2','drinks its own pool',w2,'8 10 12'),('Attack 2','spits (the water is a separate effect)',a2,'8 12 10'),('Hit','',hit,'28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','',sg,'14 14'),('Defeated','pretends to be a rock pool',de,'7 9 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][0],R[6][2][0],R[8][2][0],R[9][2][2]],z=3,cols=4)
    else: import sheet; sheet.go('tide-crab','Tide Crab','Chapter 3 foe. First pass, free method. # drawings.',rows(),C,rough='water spit still to draw as an effect.',move=-1.8,fx=470)
