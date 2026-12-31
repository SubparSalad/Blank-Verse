"""Skip Crab: a shore crab that grew up under a hull plate and wears it. Damaged by a Rest, so amber shows through the cracks."""
from pal import *
SHELL=Mat('2c0f12 541a1a 87301f b54a2a dc7440 f6a868',gloss=.15); BELLY=Mat('6a4030 a06a48 d29a6a f0c896',bias=.05)
def pcrack(l,q,n): c=cracks(q,.10,4); m=(c<.9)&(noise(q,.09,9)>.62); return l+(fbm(q,.4,2)-.5)*.2,[(m,AMB_)]
SH2=SHELL.w(pcrack)
def pplate(l,q,n):
    v=fbm(q,.15,3); r=l+(noise(q,.7,5)-.5)*.10; g=groove(q[:,0],(-7,6),.5)|groove(q[:,2],(-5.5,8),.45); r=np.where(g,r-.28,r); st=np.abs(((q[:,0]+q[:,2]*.8)%9)-4.5)<2.1; st&=(q[:,0]>6)
    c=cracks(q,.075,11); am=(c<1.0)&(noise(q,.07,4)>.45); return r,[(st&(v<.55),STRIPE),(v>.55,RUST),(g&(v>.55),DARK),(am,AMB_)]
STRIPE=Mat('3a1410 6a2016 9c3420 c85a34',bias=.02); PLATE=ENAM.w(pplate)
EYE=Mat('fffef0'); PUP={'k':'1a0e14','w':'fffef0','a':'ffb040','r':'8a2a1a'}
def crab(p):
    q=dict(y=11,tilt=0,roll=0,dx=0,phase=None,legs=None,R=(21,7.5,15),L=(18,12,-13),Rd=(1,.22,.05),Ld=(1,.5,.1),open=22,openL=16,look=(1,0),eye=9.5,amb=1.,shut=False,flat=0); q.update(p)
    n=N(); S=n.S; b=n.at((q['dx'],q['y'],0),rz(q['tilt'])@rx(q['roll']))
    # legs: three a side, tips on the sand
    for s in(1,-1):
        for i,a in enumerate((38,2,-36)):
            ph=q['phase']; lift=0; sx=0
            if ph is not None: w=(ph+(i%2)*.5+(0 if s>0 else .5))%1; sx=math.cos(w*2*math.pi)*4.5; lift=max(0,math.sin(w*2*math.pi))*5
            hip=b.P((math.sin(math.radians(a))*8,-1,s*8)); f=A(math.sin(math.radians(a))*22+sx+q['dx']*.5,lift+.8,s*(19+2*(i==1))); 
            if q['legs']: f=f+A(*q['legs'])
            kn,f=ik(hip,f,11.5,13,A(0,1,s*.35)); g=S.grp(); d=nrm(f-kn); n.cone(hip,kn,2.3,1.9,SH2,.6,g); n.cone(kn,kn+d*6,2.2,1.7,SHELL,.6,g); n.cone(kn+d*6,f,1.6,.45,BELLY if i==9 else SHELL,.4,g)
    # body and the borrowed plate
    g=S.grp(); b.ell((0,.5,0),(11.5,6.2,12.5),SH2,2,g); b.ell((7.5,.2,0),(5,4.2,9),SH2,2,g); b.ell((3,-3,0),(9,3.5,9.5),BELLY,1.5,g)
    pl=b.at((-3.5,6.5,-.5),rz(9)@rx(-6)); g=S.grp(); pl.ell((0,-3.5,0),(14.5,9.5,15.5),PLATE,1,g); pl.box((0,-3.6,0),(13.6,.8,14.2),1.2,PLATE,1.2,g)
    for x,z in((-11,-9),(-11,9),(-3.4,13),(-3.4,-13),(10,8.5),(10,-8.5),(2,13.6),(12.4,0)): pl.ell((x,-2.2 if abs(z)<14 else -3,z*1.0),(1.15,1.0,1.15),BRASS)
    for x,y,z,r in((-6,3.6,7,2.6),(-9.5,2.2,4,1.9),(-2.6,3.4,10,1.8)): pl.cone((x,y-1,z),(x*1.03,y+r*.35,z*1.05),r,r*.66,BONE); pl.ell((x*1.03,y+r*.9,z*1.05),(r*.42,.6,r*.42),DARK)
    for k in range(4): x,z=-12+k*3.0,14.2-k*.4; pl.curve([(x,-3.2,z),(x-.8,-7,z+1.4),(x+.4,-10-k%2*2.5,z+.8)],.75,.3,WEED,5)
    # eyes on stalks
    for s in(1,-1):
        o=b.P((10.5,2.4,3.4*s)); t=o+b.D(A(1.6+q['look'][0],q['eye'],1.2*s)*1.0); n.cone(o,t,1.05,1.0,SHELL); g=S.grp(); n.ell(t+A(0,.9,0),2.35,EYE.w(bias=.4) if 0 else BONE.w(bias=.35)); 
        e=t+A(0,.9,0); 
        if q['shut']: n.stamp(e+A(2.2,0,1.4),(1,0,1),['kkk'],PUP)
        else: n.stamp(e+A(2.0,.0,1.6),(1,0,.9),['kk','kk'],PUP)
    # mouth
    b.stamp((12.6,-.6,0),(1,0,0),['k.k.k','.k.k.'],{'k':'2c0f12'})
    # claws: one great one and one for eating
    for s,h,big,op,cd in((1,q['R'],1.42,q['open'],q['Rd']),(-1,q['L'],.92,q['openL'],q['Ld'])):
        sh=b.P((7.5,.5,9*s)); w=A(*h)+A(q['dx'],0,0); el,w=ik(sh,w,9.5*(1 if s>0 else .9),10,A(-.2,.5,s)); g=S.grp(); n.cone(sh,el,2.6,2.9,SH2,.8,g); n.cone(el,w,2.7,3.0,SHELL,.8,g); n.ell(el,3.1,SHELL,.8,g)
        d=nrm(A(*cd)); c=n.at(w,frame(d,A(0,1,.15*s))); g=S.grp()
        c.ell((4.0*big,0,0),(5.4*big,4.3*big,3.3*big),SH2,1.2,g); c.ell((3.0*big,1.2*big,0),(3.6*big,3.4*big,3.0*big),SHELL,1.4,g)
        c.cone((6.5*big,-1.6*big,0),(12.6*big,-1.3*big,0),2.5*big,.7*big,SHELL,1.2,g)
        for k in(0,1,2): c.ell(((8.0+k*1.5)*big,-.2*big+k*.12,0),.62*big,BONE)
        u=c.at((6.0*big,1.7*big,0),rz(op)); g=S.grp(); u.cone((0,0,0),(4.4*big,1.4*big,0),2.2*big,1.8*big,SHELL,1,g); u.cone((4.4*big,1.4*big,0),(8.2*big,-.2*big,0),1.8*big,.55*big,SHELL,1,g)
        for k in(0,1): u.ell(((3.4+k*2.0)*big,-.35*big+k*.3,0),.6*big,BONE)
    if q['amb']: b.glow((-2,7,8),17,.55*q['amb'],AMBC)
    return n
C=dict(yaw=32,pitch=12,size=(144,104),foot=(62,16),zoom=1.4)

D=lambda **k:render(crab(k),**C)
up=dict(R=(9,31,16),Rd=(.3,1,0))
def rows():
    idle=[D(),D(y=10.2,R=(21,6.8,15),L=(18,11,-13),eye=9),D(y=10.2,look=(.4,.6),R=(21,6.8,15),L=(18,11,-13),openL=30,eye=9),D(openL=4)]
    move=[D(phase=i/4,y=11+(i%2)*.8,tilt=(-2,2)[i%2]) for i in range(4)]
    warn=[D(R=(17,21,17),Rd=(.7,.8,0),open=34,tilt=5,y=11.5),D(**up,open=46,tilt=12,y=13,dx=-3,look=(1.5,.4)),D(**up,open=52,tilt=13,y=13.4,dx=-3.5,look=(1.5,.4))]
    atk=[D(R=(26,24,14),Rd=(.95,.4,0),open=40,tilt=-2,dx=4,y=12),D(R=(33,7,13),Rd=(1,-.28,0),open=30,tilt=-9,dx=8,y=9.5),D(R=(33,6,13),Rd=(1,-.2,0),open=1,tilt=-9,dx=8,y=9),D(R=(27,7,14),Rd=(1,.05,0),open=10,tilt=-3,dx=3,y=10)]
    hit=[D(R=(2,25,20),Rd=(-.3,1,.2),open=50,L=(8,24,-14),Ld=(.1,1,0),tilt=20,y=13,dx=-6,eye=6,shut=True)]
    ims=dict(a=idle[0],b=move[1]); st=[D(y=7.5,R=(19,3.5,18),Rd=(.9,-.1,.4),L=(17,4,-14),Ld=(.9,-.1,-.4),open=8,eye=5.5,look=(-1,2),roll=5,tilt=-4,legs=(0,0,4)),D(y=7,R=(19,3.2,18),Rd=(.9,-.1,.4),L=(17,4,-14),Ld=(.9,-.1,-.4),open=14,eye=5,look=(1.4,-2),roll=-4,tilt=-3,legs=(0,0,4))]
    de=[D(y=9,tilt=-8,R=(15,6,14),L=(14,7,-11),eye=4,shut=True,open=4),D(y=4.2,tilt=0,R=(11,3.2,10),L=(11,3.6,-8),Rd=(.8,0,-.5),eye=2.4,shut=True,open=2,legs=(-3,0,-6)),D(y=3.0,tilt=0,R=(10,2.6,8),L=(9,3,-7),Rd=(.8,0,-.6),eye=2.6,open=1,legs=(-5,0,-8),amb=.6)]
    sk=[skip(move[1],[(0,.45,0),(.45,.7,-9),(.7,1,4)]),skip(move[2],[(0,.3,-7),(.3,.62,None),(.62,1,-7)]),skip(move[3],[(0,.5,-3),(.5,1,-12)])]
    return [('Idle','',idle,'12 12 12 12'),('Move','',move,'7 7 7 7'),('Skip step','the missing moments',sk,'5 5 5'),('Warning','great claw goes up',warn,'6 10 10'),('Attack','claw slam',atk,'3 4 16 7'),('Hit','',hit,'28'),('Held in time','',[held(atk[0])],'hold'),('Staggered','',st,'12 12'),('Defeated','hides under its plate',de,'6 8 hold')]
if __name__=='__main__':
    import sheet; sheet.go('skip-crab','Skip Crab','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='the plate pattern crawls slightly when the crab tilts.',move=-2.2,fx=480)
