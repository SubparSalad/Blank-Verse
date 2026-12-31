"""Shared poses. World axes: x to the enemy (screen right), y up, z to the viewer. Town poses face the viewer at yaw 90, so the figure's right hand is on screen left."""
from core import *
def turn(p,yaw):
    """turn a town pose made at yaw 90 to another facing"""
    r=lambda v_:tuple(ry(90-yaw)@A(*v_)); q=dict(p); q['yaw']=yaw+(p.get('yaw',90)-90)
    for k in('fR','fL','hR','hL','eR','eL','wind','pel','kR','kL'):
        if q.get(k) is not None: q[k]=r(q[k])
    return q
T0=dict(yaw=90,lean=0,pel=(0,41.5,0),fR=(-8.5,6.2,0),fL=(8.5,6.2,0),tR=26,tL=-26,hR=(-13,40,3),hL=(13,40,3),eR=(-.8,0,-.7),eL=(.8,0,-.7),wind=(0,0,0),flare=1.35,face='shut')
def t(**k): return dict(T0,**k)
HIPS=dict(hR=(-10,46,3),hL=(10,46,3),eR=(-1,0,-.3),eL=(1,0,-.3))
def walk(yaw,arm=8,step=9.5):
    F=[]
    for i,(s,bob) in enumerate(((1,-1.2),(0,.7),(-1,-1.2),(0,.7))):
        z=step*s; pr=(i==3)  # right foot passes on the last drawing, left on the second
        p=t(pel=(0,41+bob,0),lean=4,fR=(-5,6+(5 if pr else 0)+(1.8 if s<0 else 0),z+(1 if pr else 0)),fL=(5,6+(5 if i==1 else 0)+(1.8 if s>0 else 0),-z+(1 if i==1 else 0)),tR=8,tL=-8,pR=12 if s>0 else (-28 if s<0 else (-14 if pr else 0)),pL=12 if s<0 else (-28 if s>0 else (-14 if i==1 else 0)),
            hR=(-13,41+abs(s)*1.2,-arm*s+2),hL=(13,41+abs(s)*1.2,arm*s+2),eR=(-.5,0,-1),eL=(.5,0,-1),twist=5*s,wind=(1.2*s,0,-4-1.5*abs(s)),flare=1.2)
        F.append(turn(p,yaw))
    return F
def town(sig=None):
    """rows every townsperson and hero shares: (name, poses, times)"""
    R=[('Stand down',[t(),t(pel=(0,40.9,0),hR=(-13,39.4,3),hL=(13,39.4,3))],'30 30'),('Stand side',[turn(t(),12),turn(t(pel=(0,40.9,0)),12)],'30 30'),('Stand up',[turn(t(),-90),turn(t(pel=(0,40.9,0)),-90)],'30 30'),
     ('Walk down',walk(90),'8 8 8 8'),('Walk side',walk(12),'8 8 8 8'),('Walk up',walk(-90),'8 8 8 8'),
     ('Talk',[t(face='talk',hR=(-14,50,12),eR=(-1,-.4,-.2),open='R'),t(face='shut',hR=(-17,54,11),eR=(-1,-.5,-.2),open='R',htilt=4),t(face='talk',hR=(-14,50,12),hL=(15,52,11),eR=(-1,-.4,-.2),eL=(1,-.4,-.2),open='RL')],'10 10 10'),
     ('Surprise',[t(face='shock',pel=(0,42.5,-2),lean=-10,hR=(-16,62,8),hL=(16,62,8),eR=(-1,-.5,0),eL=(1,-.5,0),open='RL',fR=(-7,6,2),fL=(8,6,-3),wind=(0,3,-3))],'40'),
     ('Laugh',[t(face='happy',lean=-9,hpitch=14,**HIPS),t(face='happy',lean=-5,hpitch=8,pel=(0,40.3,0),**HIPS)],'7 7'),
     ('Sad',[t(face='sad',lean=9,hpitch=-20,hR=(-9,37,7),hL=(9,37,7),pel=(0,40.6,0)),t(face='sad',lean=10,hpitch=-23,hR=(-9,36.4,7),hL=(9,36.4,7),pel=(0,40.2,0))],'40 40'),
     ('Angry',[t(face='angry',lean=10,hR=(-14,46,9),hL=(14,46,9),eR=(-1,.2,-.4),eL=(1,.2,-.4),fR=(-10,6,2),fL=(10,6,-1)),t(face='angry',lean=13,hR=(-15,42,8),hL=(15,42,8),eR=(-1,.2,-.4),eL=(1,.2,-.4),fR=(-10,6,2),fL=(10,6,-1),pel=(0,40.4,0))],'8 8'),
     ('Think',[t(face='shut',htilt=8,hpitch=-6,hR=(-4,66,10.5),hL=(-2,50,10),eR=(-.8,-1,.3),eL=(1,-.5,.2),yaw=82)],'60'),
     ('Nod',[t(face='shut'),t(face='calm',hpitch=-20)],'8 10'),
     ('Sit',[t(pel=(0,17,-6),lean=6,fR=(-9,6,13),fL=(9,6,13),kR=(-.4,1,.3),kL=(.4,1,.3),hR=(-10,24,8),hL=(10,24,8),wind=(0,0,-3))],'hold'),
     ('Sleep',[t(pel=(0,15,-6),lean=16,htilt=14,hpitch=-24,fR=(-9,6,14),fL=(9,6,14),kR=(-.4,1,.3),kL=(.4,1,.3),hR=(-6,20,8),hL=(6,20,8),face='sleep'),t(pel=(0,15,-6),lean=18.5,htilt=15,hpitch=-26,fR=(-9,6,14),fL=(9,6,14),kR=(-.4,1,.3),kL=(.4,1,.3),hR=(-6,20,8),hL=(6,20,8),face='sleep')],'50 50')]
    return R+(sig or [])
