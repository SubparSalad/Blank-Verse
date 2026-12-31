"""Gargle: a rainspout beast that fell off the roof with half its drainpipe. It still fills up when it rains, and it has to put the water somewhere."""
from ruin import *
GST=Mat('201e2a 38364a 565468 7a7888 a4a2ac d0ccc8'); LEADP=Mat('202a38 344658 4e6678 718c9c a4bcc4',gloss=.45,bias=.05); WAT=Mat('0c3448 1c687c 34a4b0 70dcd4 e0fff4',gloss=.6,bias=.22,glow=1); EYE_=Mat('c87408 ffae20 ffe060 fffbd0',bias=.4,gain=.6,glow=1)
def stone(seed=0,moss=.35):
    def p(l,q,n):
        r=l+(fbm(q,.28,seed)-.5)*.30; r=np.where(noise(q,.9,seed+4)>.85,r-.15,r); r=np.where(cracks(q,.085,seed+2)<.28,r-.24,r); return r,[((n[:,1]*.55+fbm(q,.2,seed+9))>1.14-moss*.4,MOSS)]
    return GST.w(p)
S0,S1=stone(1),stone(5,.55)
def gargle(p):
    """crouch: body height; head: nod; jaw; puff: cheeks and belly full of water; paws as (forward, lift); wing and tail"""
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,H=17,neck=0,head=0,jaw=18,puff=0,eye='open',FN=(0,0),FF=(0,0),HN=(0,0),HF=(0,0),wing=0,flap=0,tail=0,drip=1,jet=0,break_=0); q.update(p); n=N()
    B=n.at((q['x'],q['H']+q['y'],0),ry(-q['yaw'])@rz(q['lean'])@rx(q['roll'])); pf=q['puff']
    def W_(x,y,z): return ry(-q['yaw'])@A(x,y,z)+A(q['x'],0,0)
    # haunches and forelegs
    for k,sz in(('HN',1),('HF',-1)):
        hip=B.P((-11,0,sz*10)); fx,fy=q[k]; ft=W_(-6+fx,4+fy,sz*15); kn=(hip+ft)/2+A(-6,4,sz*4); g=n.grp(); m=S0 if sz>0 else S0.w(None,bias=-.06)
        n.ell(hip,(9.4,9.8,6.6),m,3,g); n.cone(hip,kn,6.0,4.2,m,3,g); n.cone(kn,ft,4.2,3.2,m,1.5,g); n.ell(ft+A(3.6,-1,0),(7.0,3.4,5.0),m,1.5,g); [n.cone(ft+A(8,-1.5,o),ft+A(13,-3.2,o*1.4),1.6,.3,BONE,.3) for o in(-2.6,0,2.6)]
    for k,sz in(('FN',1),('FF',-1)):
        sh=B.P((9,0,sz*9)); fx,fy=q[k]; ft=W_(17+fx,4+fy,sz*12); el,ft=ik(sh,ft,11,11,A(-1,.1,sz*.6)); g=n.grp(); m=S1 if sz>0 else S1.w(None,bias=-.06)
        n.cone(sh,el,6.4,4.6,m,2,g); n.cone(el,ft,4.6,3.8,m,2,g); n.ell(ft+A(2.4,-.8,0),(6.4,3.4,4.8),m,1.5,g); [n.cone(ft+A(6.5,-1.2,o),ft+A(11.5,-3.0,o*1.4),1.5,.3,BONE,.3) for o in(-2.4,0,2.4)]
    # body
    g=B.grp(); B.ell((-6,4,0),(14+pf*.5,11+pf,10.4+pf*.6),S0,0,g); B.ell((6,6+pf*.3,0),(12+pf*.5,12+pf,11+pf*.5),S0,5,g)
    B.ell((8,1.5,0),(9+pf*.6,8+pf,9.6+pf*.4),stone(8,0).w(None,bias=.09),3)
    [B.cone((-14+i*5.6,13+pf*.8-(i-2)**2*.5,0),(-18+i*5.6,19+pf*.8-(i-2)**2*.7,0),2.6,.4,S1,.8) for i in range(5)]
    # drainpipe tail with its brackets
    t=q['tail']; pts=[(-18,5,0),(-28,3+t*.2,1),(-33-t*.2,12+t,3),(-28-t*.5,22+t*1.4,4)]
    if q['break_']: pts=[(-18,0,0),(-28,-8,2),(-36,-12,8),(-42,-13,13)]
    B.curve(pts,4.2,4.2,LEADP,12,.6); P=spline(pts,12); [B.ring(P[i],nrm(P[i+1]-P[i-1]),4.6,1.1,BRONZE) for i in(3,8)]; d=nrm(P[-1]-P[-2]); B.ring(P[-1],d,4.0,1.6,LEADP); B.disc(P[-1]+d*.8,d,3.2,.6,DARK)
    # stubby wings that never flew
    for s in(1,-1):
        Wg=B.at((0,12+pf*.8,s*(9+pf*.4)),rz(q['wing'])@rx(-s*q['flap'])); g=Wg.grp(); bones=[(-3,14,s*3),(-13,17,s*5),(-20,10,s*6),(-19,1,s*5)]; root=A(0,0,0)
        for i,b in enumerate(bones): Wg.cone(root,b,2.4,.8,S0,.8,g); Wg.ell(b,(1.2,1.2,1.2),BONE,.3)
        for i in range(3): a,b=A(*bones[i]),A(*bones[i+1]); mid=(a+b)*.5*.82; Wg.tri(root,a,mid,.8,S1,.4,g); Wg.tri(root,mid,b,.8,S1,.4,g)
    # head on a short thick neck
    nk=B.at((13,12+pf*.3,0),rz(q['neck'])); nk.cone((-2,-2,0),(7,6,0),9.6,8.6,S0,4)
    h=nk.at((10,10,0),ry(-24)@rz(q['head'])); g=h.grp(); j=q['jaw']
    h.ell((0,2,0),(11,9,10),S1,0,g); h.ell((8.5,.4,0),(8.4,4.4,8.4),S1,2.5,g)
    for s in(1,-1):
        h.ell((-1,-1,7.6*s),(6+pf*.5,5.4+pf*.5,3.6+pf*.3),S0,2,g)
        h.cone((-4,8,6*s),(-12,17,10*s),3.0,.4,S0,1); h.cone((-7,6,7.6*s),(-15,8,11*s),2.0,.3,S0,.8)
        h.curve([(2,9,4.6*s),(-1,14,7*s),(-7,14,8*s),(-9,10,8.6*s)],2.4,.6,BONE,10,.6)
        e=h.at((8.6,6.6,6.6*s),ry(38*s)); F=lambda x,y,z:(x,y,z*s)
        e.ell((0,0,0),(4.2,4.0,3.0),S0)
        if q['eye']=='shut': e.box(F(.3,-.2,3.0),(3.0,.6,.4),.2,VOID)
        else:
            w=q['eye']=='wide'; e.ell(F(.2,0,2.0),(3.5 if w else 3.1,3.4 if w else 2.9,1.6),EYE_); e.ell(F(.9,-.1,3.5),(1.0,2.0 if q['eye']!='angry' else 1.5,.7),VOID)
        e.at(F(0,3.6,2.6),rz(-24 if q['eye']=='angry' else -6)).box((0,0,0),(4.6,1.3,1.6),.7,S0)
        h.ell((16.0,1.8,2.6*s),(1.1,1.0,.9),VOID)
    # the lead spout it was built round, sticking out of its mouth
    h.cone((8,-3.2,0),(26,-3.8,0),2.5,2.5,LEADP,.3); h.ring((19,-3.6,0),(1,0,0),2.9,.9,BRONZE); h.ring((26,-3.8,0),(1,0,0),2.9,1.0,LEADP); h.disc((26.6,-3.8,0),(1,0,0),2.0,.5,DARK)
    lj=h.at((0,-5,0),rz(-j)); g2=lj.grp(); lj.ell((8,-1,0),(9.4,2.8,8.0),S0,0,g2); lj.ell((15,0,0),(3.0,2.2,5.6),S0,2,g2)
    if j>12:
        h.ell((6,-3.4,0),(7.6,2.6,6.8),VOID)
        for z in(-5.4,-2,2,5.4): lj.cone((15.6-abs(z)*.5,1.0,z),(16.2-abs(z)*.5,4.8,z),1.4,.3,BONE,.3); h.cone((14.4-abs(z)*.6,-3.6,z*1.05),(14.8-abs(z)*.6,-7,z*1.05),1.3,.3,BONE,.3)
        lj.ell((8,1.4,0),(7.4,1.2,4.4),MOUTH)
    if q['drip'] and not q['jet']: d=q['drip']; h.curve([(26.5,-5,0),(27.6,-6.8,0),(27.8,-9.4-d*2.4,0)],1.5,.5,WAT,8,.6); h.ell((27.8,-13.4-d*3.4,0),(1.3,1.7,1.3),WAT) if d>1 else None
    if q['jet']:
        L=q['jet']; h.curve([(26,-3.8,0),(31,-4,0),(31+L*.5,-5.4,0),(31+L,-10.4,0)],2.6,4.6+L*.04,WAT,12,1); [h.ell((33+L+i*2.6,-10-i*1.8+(i%2)*4,(-1)**i*4),(2.4-i*.3,2.4-i*.3,2.4-i*.3),WAT) for i in range(4)]
    return n
C=dict(yaw=30,pitch=10,size=(248,160),foot=(92,22),zoom=1.0)
def rows():
    D=drawer(gargle,C)
    idle=[D(drip=1),D(y=-.5,puff=1,drip=2,head=-2,tail=2),D(y=-1,puff=2,drip=3,head=-3,tail=4,jaw=21),D(y=-.5,puff=1,drip=1,tail=2)]
    mv=[D(H=14,lean=-4,FN=(4,0),FF=(4,0),HN=(-2,0),HF=(-2,0),tail=-2),D(H=23,y=5,lean=13,FN=(9,8),FF=(9,8),HN=(-9,0),HF=(-9,0),wing=10,flap=30,tail=4),D(H=23,y=9,lean=-2,FN=(7,8),FF=(7,8),HN=(4,11),HF=(4,11),wing=-4,flap=12,tail=8),D(H=14,y=0,lean=-10,FN=(4,0),FF=(4,0),HN=(3,0),HF=(3,0),head=8,tail=3)]
    w1=[D(eye='angry',H=13,lean=-6,HN=(2,0),HF=(2,0),head=8),D(eye='angry',H=12,lean=-10,x=-5,wing=18,flap=44,head=14,jaw=28,tail=10,HN=(4,0),HF=(4,0)),D(eye='angry',H=11,lean=-12,x=-7,wing=26,flap=60,head=16,jaw=32,tail=14,HN=(5,0),HF=(5,0))]
    a1=[D(eye='angry',H=24,y=16,lean=20,x=4,FN=(10,20),FF=(10,20),HN=(-10,8),HF=(-10,8),wing=14,flap=40,jaw=36,drip=0),D(eye='angry',H=15,x=28,y=0,lean=-17,FN=(8,0),FF=(8,0),HN=(-10,12),HF=(-10,12),head=10,jaw=40,drip=0,tail=18,wing=-6,flap=6),D(eye='angry',H=14,x=28,lean=-9,FN=(7,0),FF=(7,0),HN=(-4,0),HF=(-4,0),jaw=24,head=6,tail=8),D(H=17,x=10,lean=-2,FN=(2,0),FF=(2,0))]
    w2=[D(eye='open',puff=4,jaw=4,neck=8,head=6,drip=2),D(eye='angry',puff=8,jaw=0,neck=20,head=12,lean=8,x=-3,drip=3,tail=8),D(eye='wide',puff=11,jaw=0,neck=28,head=16,lean=11,x=-5,drip=0,tail=12,wing=14,flap=34)]
    a2=[D(eye='angry',puff=8,jaw=42,neck=-4,head=-2,lean=-6,x=-2,jet=12,drip=0),D(eye='angry',puff=4,jaw=46,neck=-12,head=2,lean=-9,x=-6,jet=34,drip=0,tail=-6,FN=(3,0),FF=(3,0)),D(eye='angry',puff=1,jaw=40,neck=-10,head=0,lean=-7,x=-5,jet=22,drip=0),D(eye='shut',jaw=26,drip=3,head=-8,neck=-6)]
    hit=[D(x=-9,y=3,H=18,lean=22,eye='wide',head=24,neck=16,jaw=44,puff=3,FN=(8,14),FF=(2,10),wing=24,flap=66,tail=-6,drip=3)]
    sg=[D(eye='shut',H=10,roll=7,lean=-3,head=-16,neck=-14,jaw=34,drip=3,wing=-16,tail=-4),D(eye='shut',H=9,roll=-7,lean=-4,head=-20,neck=-16,jaw=36,drip=2,wing=-18,tail=-6)]
    de=[D(eye='wide',H=12,lean=10,x=-4,head=14,jaw=44,wing=-10,flap=20,FN=(10,6),FF=(6,2),drip=3),D(eye='shut',H=8,roll=26,head=-24,neck=-24,jaw=30,wing=-24,break_=1,FN=(12,0),FF=(8,0),HN=(-6,0),HF=(-4,0)),D(eye='shut',H=5,roll=8,head=-30,neck=-38,jaw=14,wing=-34,break_=1,drip=2,FN=(14,0),FF=(10,0),HN=(-8,0),HF=(-6,0),tail=-8)]
    return [('Idle','drips',idle,'16 12 16 12'),('Hop','',mv,'6 7 9 7'),('Warning 1','crouches to spring',w1,'9 9 14'),('Attack 1','a belly-first leap',a1,'8 15 8 9'),('Warning 2','swells up with water',w2,'10 10 16'),('Attack 2','spouts',a2,'5 16 8 14'),('Hit','',hit,'28'),('Held in time','',[H(a2[1])],'hold'),('Staggered','water on the brain',sg,'16 16'),('Defeated','loses its drainpipe',de,'9 11 hold')]
if __name__=='__main__': run('gargle','Gargle','Ruin foe',rows,C,move=-1.6,fx=490,
    fight='It leaps a long way (Attack 1), so stepping back does not help: step off the line. While it swells (Warning 2) a hard hit pops the water out early and soaks itself. After a spout it is empty and dry for a moment, and takes double from lightning while wet.',
    effects='- the splash at the far end of the spout (Attack 2, drawing 2)\n- a puddle and stone dust where it lands (Attack 1, drawing 2)\n- stone chips when hit')
