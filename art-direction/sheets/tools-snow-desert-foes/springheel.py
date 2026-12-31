"""Springheel: a little desert jumper with its tail wound into a spring. It sits on the coil, winds down, and is gone. It hunts in threes and lands feet first."""
from snow import *
FUR_=fur('4a2a18 7c4822 ae702e d89c48 f0c476 ffe8ac',.09,bias=.05); BEL=fur('7a6658 a8968a d4c6b4 f4ecdc fffdf4',.06,bias=.10); SKN=Mat('5a2a26 8e4a3e bc7460 e4a48a ffd0b8',bias=.04); NOSE=Mat('3a1420 6a2834 a4485a'); FUR2=Mat('2a140a 4a2812 6e421c 8e5a28 aa7438 c8924c',bias=-.02); TUFT=Mat('0c0a10 1c1820 34303c 54505c'); TUFW=Mat('8a8c9c c4c6d0 eef0f4 ffffff',bias=.12); EYE_=Mat('08060c 14101c 2a2436 9890b0 ffffff',gloss=.9)
P0=dict(x=0,y=30,pitch=18,roll=0,hp=0,hy=0,ear=0,eye='open',coil=1.,cx=-4,th=0,tail=None,FN=(8,0),FF=(3,0),arm=(0,0),jaw=0,sq=1.,air=0,spin=0)
def jerboa(p):
    q=dict(P0); q.update(p); n=N(); x=q['x']; B=n.at((x,q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=n.grp(); sq=q['sq']
    B.ell((0,0,0),(10.4,9.2*sq,8.6/sq**.3),FUR_,2,g); B.ell((3.4,4.6*sq,0),(8.2,7.4*sq,7.4),FUR_,3,g); B.ell((3.6,-1.6,0),(8.0,7.0*sq,7.0),BEL,1.4)
    H=B.at((8.6,10.6*sq,0),rz(q['hp']-q['pitch']*.8)@ry(-q['hy'])); g=n.grp(); H.ell((0,0,0),(7.4,6.8,7.0),FUR_,1.5,g); H.cone((3,-1,0),(10.4,-2.8,0),4.6,2.0,FUR_,2,g); H.ell((4.8,-3.4,0),(4.0,2.8,4.6),BEL,1.2); H.ell((11.6,-2.4,0),(1.5,1.3,1.6),NOSE)
    if q['jaw']: H.ell((7.6,-6.0,0),(1.6,1.2,2.0),MOUTH)
    else: H.cone((8.6,-5.2,.8),(8.6,-6.8,.8),.75,.55,WHITE)
    for z in(1,-1):
        for k,a in enumerate((-12,10,30)): r=math.radians(a); o=A(9.4,-3.0,2.0*z); H.cone(o,o+A(4.6*math.cos(r),4.6*math.sin(r)-2,(4+k)*z),.45,.3,BEL,.1)
    E=q['eye']
    for z in(1,-1):
        if E=='shut': H.stamp((6.4,1.2,4.4*z),(.7,.1,.7*z),['kkk'],{'k':'2a1408'},tol=4)
        else: H.ell((4.6,1.2,4.6*z),(2.4,2.8 if E!='angry' else 1.9,2.0),EYE_); H.stamp((6.8,2.0,5.0*z),(.7,.1,.7*z),['w'],{'w':'ffffff'},tol=4); H.cone((3.4,4.8 if E!='angry' else 3.8,5.8*z),(7.2,4.8 if E!='angry' else 2.4,3.8*z),.9,.8,FUR_,.3)
        e=q['ear']; b=A(-1.6,5.2,3.6*z); d=nrm(A(-.35-e*.9,1-e*.7,.42*z)); u=nrm(np.cross(d,A(1,0,.1*z))*z); f=np.cross(u,d); f=f if f[0]>0 else -f; R=np.array([u,d,np.cross(u,d)]).T
        poly=[(-2.0,0),(-3.4,5),(-3.0,10),(-.8,13.6),(1.6,11.4),(3.0,6),(2.2,0)]; H.plate(b,R,poly,.6,.6,FUR_); H.plate(b+f*1.0+d*1.0,R,[(a*.62,c*.82) for a,c in poly],.4,.4,SKN)
    # little hands
    ax,ay=q['arm']
    for z in(1,-1):
        s=B.P((7,1,4.6*z)); h=B.P((13+ax,-3+ay,3.4*z)); j,e=ik(s,h,4.6,4.8,(-.5,-1,.3*z)); n.cone(s,j,2.4,1.8,FUR_,.8); n.cone(j,e,1.6,1.2,BEL,.6); [n.cone(e,e+A(2.4,-.6,k*1.1),.75,.3,SKN,.2) for k in(-1,0,1)]
    # great long feet
    for z,f in((1,q['FN']),(-1,q['FF'])):
        hip=B.P((-2,-2.6,6.4*z)); toe=A(x+f[0],f[1]+1.8,8.4*z); bend=f[2] if len(f)>2 else 0; a=math.radians(bend); heel=toe+A(-math.cos(a)*12,math.sin(a)*12+2.0,0); g=n.grp()
        k,h_=ik(hip,heel,10.5,11,(1,.2,.3*z)); n.ell(hip,(5.6,5.2,4.0),FUR_,2,g); n.cone(hip,k,4.8,2.8,FUR_,2,g); n.cone(k,h_,2.6,1.6,FUR_,1.4,g); off=h_-heel; t2=toe+off; n.cone(h_,t2,1.9,1.7,SKN,.8,g); [n.cone(t2,t2+A(4.2-abs(c)*.8,-.7,c*2.2),1.25,.5,SKN,.3) for c in(-1,0,1)]
    # the tail: down from the rump into a coil on the ground, then up to a flag of a tuft
    rump=B.P((-7,-4,0)); ct=q['coil']; COIL2=FUR2
    if q['tail'] is None:
        cx=x+q['cx']; turns=2.5; rad=10.5; hh=max(5.,(rump[1]-6)*ct*.95); N_=int(turns*16); P=[rump]
        for i in range(N_+1):
            t=i/N_; a=math.pi+t*turns*2*math.pi; P.append(A(cx+math.cos(a)*rad,2.2+hh*(1-t),math.sin(a)*rad*.95))
        for i in range(len(P)-1): n.cone(P[i],P[i+1],1.7,1.7,FUR_ if (P[i][2]+P[i+1][2])>-4 else COIL2,.4,None if i%4==0 else n.S.g)
        end=A(cx-rad-7,9+math.sin(math.radians(q['th']))*8,-2); n.curve([P[-1],A(cx-rad,2.6,-rad*.6),end],1.7,1.7,FUR_,8,.4)
        P=[A(cx-rad,2.6,-rad*.6),end]
    else:
        P=[rump]+[A(x+a,b,0) for a,b in q['tail']]; end=P[-1]; n.chain(spline(P,14),[1.8]*15,FUR_,.4)
    d=nrm(P[-1]-P[-2]); u=nrm(np.cross(d,A(0,0,1))); g=n.grp(); tip=end+d*10
    n.ell(end+d*3.0,(3.4,3.4,2.6),TUFT,1,g); n.cone(end+d*3,end+d*7,3.6,3.2,TUFT,1.4,g); g=n.grp(); n.cone(end+d*7,tip,3.2,.8,TUFW,.6,g); n.ell(end+d*8,(2.9,2.9,2.4),TUFW,1.6,g)
    for s in(1,-1): n.cone(end+d*2,end+d*6+u*s*5.0,2.4,.4,TUFT,.6)
    return n
C=dict(yaw=36,pitch=14,size=(176,160),foot=(92,18),zoom=1.12)
D=lambda yaw=36,**k:render(jerboa(k),**{**C,'yaw':yaw})
def rows():
    T1=[(-14,42),(-20,32),(-14,24),(-22,16),(-18,6)]; T2=[(-20,36),(-26,48),(-22,62),(-14,70)]
    idle=[D(th=0),D(th=30,y=29.3,ear=.08,hp=2),D(th=55,y=28.8,hp=3),D(th=20,y=29.4,ear=-.15,eye='shut')]
    hop=[D(y=19,coil=.45,cx=-11,sq=.82,pitch=8,ear=.3),D(y=44,pitch=30,coil=1,FN=(-4,18,30),FF=(-10,14,30),tail=[(-13,30),(-17,22),(-11,14),(-17,7),(-14,3)],ear=.5),D(y=56,pitch=6,FN=(12,30,0),FF=(8,26,0),tail=[(-20,48),(-30,44),(-38,34),(-44,22)],ear=.7),D(y=26,pitch=0,FN=(14,4),FF=(9,3),tail=[(-18,30),(-28,34),(-34,46),(-32,58)],ear=.2)]
    w1=[D(y=22,coil=.6,cx=-9,pitch=12,sq=.9,eye='angry',ear=.4),D(y=17,coil=.32,cx=-12,pitch=22,sq=.8,eye='angry',ear=.9,arm=(-2,-1))]
    a1=[D(y=46,x=2,pitch=26,coil=2,FN=(0,24,30),FF=(-6,20,30),tail=[(-13,32),(-18,24),(-12,16),(-19,9),(-16,3)],eye='angry',ear=.8),D(y=42,x=8,pitch=-22,FN=(26,24,0),FF=(23,21,0),tail=T2,eye='angry',ear=1,arm=(-3,5),jaw=1),D(y=34,x=14,pitch=-30,FN=(30,14,0),FF=(27,12,0),tail=[(-14,42),(-20,56),(-14,68),(-4,70)],eye='angry',ear=1,arm=(-3,5),jaw=1),D(y=22,x=4,pitch=6,sq=.85,coil=.5,cx=-11,ear=.3)]
    w2=[D(y=21,coil=.5,cx=-10,pitch=24,hp=30,eye='wide' if False else 'open',ear=-.3,sq=.9),D(y=15,coil=.28,cx=-12,pitch=28,hp=36,eye='angry',ear=.9,sq=.74)]
    a2=[D(y=72,pitch=62,FN=(-6,36,60),FF=(-12,32,60),tail=[(-10,56),(-6,44),(-13,32),(-7,20),(-12,8)],eye='angry',ear=1,hp=10),D(y=62,pitch=38,FN=(4,30,-20),FF=(0,28,-20),tail=[(-12,76),(-4,86),(6,90)],eye='angry',ear=-.4,arm=(-3,6),jaw=1),D(y=13,pitch=-6,sq=.72,coil=.2,FN=(14,0),FF=(9,0),eye='angry',ear=1,jaw=1),D(y=27,coil=.9,pitch=16)]
    hit=[D(y=33,x=-8,pitch=48,roll=12,FN=(16,22,20),FF=(10,14,20),tail=[(-22,24),(-30,30),(-28,44),(-36,50)],eye='shut',ear=-.5,hp=18,jaw=1,arm=(-4,7))]
    spr=[(-17,6),(-26,18),(-36,8),(-34,24),(-44,18)]
    st=[D(y=14,pitch=10,roll=8,tail=spr,eye='shut',ear=.9,FN=(14,0),FF=(10,0),hp=-6,hy=20,arm=(-3,-2),jaw=1),D(y=14,pitch=14,roll=-8,tail=[(a_,b_+3) for a_,b_ in spr],eye='shut',ear=1,FN=(14,0),FF=(10,0),hp=8,hy=-20,arm=(-3,-2))]
    de=[D(y=18,coil=.45,pitch=2,ear=.6,eye='open',hp=-12),D(y=13,coil=.3,pitch=-12,ear=1,eye='shut',hp=-22,sq=.9),D(y=12,coil=.28,pitch=-20,ear=1.2,eye='shut',hp=-34,sq=.86,arm=(-4,-1),th=-30)]
    return [('Idle','sits on its wound tail',idle,'14 14 14 14'),('Hop','one bound',hop,'6 6 10 6'),('Warning 1','winds the spring down',w1,'10 20'),('Attack 1','springs, feet first',a1,'5 6 12 10'),('Warning 2','looks straight up',w2,'10 24'),('Attack 2','leaps out of sight and drops',a2,'10 8 18 12'),
        ('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','spring sprung',st,'14 14'),('Defeated','curls up in its tail',de,'10 12 hold')]
NOTE="""## How it fights
- A small jumper that comes in threes. It sits on its own coiled tail and waits.
- **Kick (Attack 1):** the coil winds down, then it springs in feet first.
- **Drop (Attack 2):** looks straight up, then leaps off the top of the screen. After the first drawing of `Attack 2` the game moves it out of sight, shows a mark where it will land, and brings it down on the second drawing.
- **The opening:** hit it while the spring is wound or right after it lands. Staggered, the spring has sprung and it cannot jump.
- Holding one in time breaks the rhythm of the three.

## Effects it needs, on their own layer (for "Draw battle effects")
- A puff of sand when it takes off and a bigger one when it lands.
- A shadow or ring marking where it will come down.
- Speed lines on the kick.
"""
SEQ=[('Idle',0,None),('Hop',-1.0,None),('Hop',-1.0,None),('Idle',0,None),('Warning 1',0,None),('Attack 1',-2.2,'hit',8),('Idle',1.6,None),('Warning 2',0,None),('Attack 2',-.6,'guard',10),('Idle',.5,None),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('springheel','Springheel','Desert foe. A jumper with a spring for a tail. They come in threes. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(1.10,1.0,.84),.85),seq=SEQ,fx=440)
