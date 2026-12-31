"""Bat Garland: four little bats who will not let go of one another. The whole string sways like bunting, cracks like a whip and joins up into a wheel. When it is beaten they fall asleep where they land."""
from cave import *
def flat(lo,hi):
    return lambda l,q,n: np.clip(l,lo,hi)
FUR=Mat('140a14 2a1626 462436 64364a 8a5060',bias=.12,gloss=.3); RUFF=Mat('5a2008 9c4010 dc7018 ffa630 ffd470 fff0b0',bias=.06)
WA=Mat('2a0814 4e1020 7c1c2c aa3438 d45c4c f49474',pat=flat(.22,.66),bias=.04,gain=.8); WB=Mat('300c1c 58162c 8c2840 bc4858 e47470 fca890',pat=flat(.3,.74),bias=.1,gain=.8)
BONE=Mat('1c0a14 3a1826 5e2c3a 84444a',bias=.1); EAR=Mat('7a3048 b45064 e47c84 ffb0ac',bias=.2); SNOUT=Mat('3a1826 643040 94505a c87c74',bias=.12); EYE=Mat('8a6808 d8ac10 ffdc30 fff490 ffffff',bias=.34,gain=.55,gloss=.3); FANG=Mat('c8c0b4 ffffff',bias=.4)
SIZE=(1.9,1.72,1.62,1.42)
def bat(n,i,b):
    """b = (x, y, tilt, wing beat -1..1, eye, mouth open, wrapped, z)"""
    x,y,ang,beat,eye,mouth,wrap,zz=b; k=SIZE[i]; O=A(x,y,zz); Rm=rz(ang); B=BigN(n.at(O,Rm),k); T=n.at(O,Rm); W=WA if i%2==0 else WB
    def p(q): return A(*q)*k
    g=B.grp(); B.ell((-.5,0,0),(6.4,5.4,5.4),FUR,1,g); B.ell((3.0,.5,0),(3.6,5.6,5.8),RUFF,.8,g)
    h=B.grp(); B.ell((7.6,4.0,0),(5.9,5.6,6.2),FUR,1,h)
    for z in(1,-1):
        droop=.35 if eye=='shut' else 0
        B.cone((6,6.6,3*z),(3.4-droop*2.6,13.2-droop*3,5.6*z),2.5,.4,FUR,.5,h); B.cone((7.0,7.4,3.3*z),(4.8-droop*2.6,11.4-droop*3,5.0*z),1.2,.3,EAR,.2)
    B.ell((12.8,2.2,0),(2.0,1.8,2.7),SNOUT,.6,h)
    if mouth: B.ell((11.0,.2,0),(1.7,1.6,2.1),BONE); [B.cone((12.2,1.3,1.2*z),(12.4,-.9,1.2*z),.65,.2,FANG) for z in(1,-1)]
    for z in(1,-1):
        o=A(11.3,5.4,3.3*z); v=(.75,.1,.66*z)
        if eye!='shut': B.ell(o,2.5 if eye!='wide' else 2.8,EYE); B.stamp(o+A(1.8,0,1.7*z),v,{'open':['k','k'],'wide':['k'],'dizzy':['k.','.k'],'cross':['kk','.k']}[eye],{'k':'1a0c10'},tol=4)
        else: B.stamp(o+A(1.0,0,1.4*z),v,['kkk'],{'k':'ffd470'},tol=4)
    for z in(1,-1): B.cone((-4.6,-3,2*z),(-8.4,-5.2,2.4*z),1.2,.7,BONE,.2)
    if wrap:
        c=B.grp(); B.ell((-1.4,-.6,0),(7.0,6.0,6.6),W,1,c); B.cone((-1,-1,0),(-9,-6,0),4.6,.8,W,2,c)
        for z in(1,-1): B.cone((3.4,3.2,4.6*z),(-6,-5,3.4*z),.8,.5,BONE,.2)
        return
    th=30+beat*50   # from swept low to nearly straight up
    for z in(1,-1):
        u=nrm(A(-.18,sind(th),z*cosd(th))); back=A(-.72,0,0); S=p((1.0,1.6,4.6*z))
        def w(a,c): return S+(u*a+back*c)*k
        J=w(9.5,-2.6); Tp=w(21,3.2); N1=w(14.6,5.0); P1=w(15.6,12.6); N2=w(9.6,7.6); P2=w(7.0,13.0); H=p((-5.6,-1.6,3.8*z))
        for tri in((S,J,H),(J,Tp,N1),(J,N1,P1),(J,P1,N2),(J,N2,P2),(J,P2,H)): T.tri(*tri,.55,W,0)
        T.cone(S,J,1.3*k,1.0*k,BONE,.3); T.cone(J,Tp,.9*k,.35,BONE,.3); T.cone(J,P1,.55*k,.3,BONE,.2); T.cone(J,P2,.55*k,.3,BONE,.2)
def model(P):
    q=dict(P); n=N(); L=q['L']
    for i,b in enumerate(L):
        bat(n,i,b)
        if i and i not in q.get('cut',()) and i<len(L):
            a=L[i-1]; ka=SIZE[i-1]; kb=SIZE[i]; s=A(a[0],a[1],a[7])+rz(a[2])@A(-8.2,-5.0,0)*ka; e=A(b[0],b[1],b[7])+rz(b[2])@A(9.6,-.4,0)*kb
            if np.linalg.norm(e-s)<46: n.cone(s,e,.95,.95,BONE,.3)
    return n
C=dict(yaw=30,pitch=11,size=(330,232),foot=(150,22),zoom=1.0)
def fill(v,n=4): return list(v)[:n] if isinstance(v,(list,tuple)) else [v]*n
def pose(pts,beat,tilt=None,eye='open',mouth=0,wrap=0,z=0,**kw):
    """pts front to back; a missing tilt follows the line of the string"""
    n=len(pts)
    if tilt is None:
        tilt=[]
        for i in range(n):
            a=pts[max(i-1,0)]; b=pts[min(i+1,n-1)]; t=math.degrees(math.atan2(a[1]-b[1],a[0]-b[0])); tilt.append(t*.8)
    return dict(L=list(zip([p[0] for p in pts],[p[1] for p in pts],fill(tilt),fill(beat),fill(eye),fill(mouth),fill(wrap),fill(z))),**kw)
def wave(ph,amp,y=52,x0=58,dx=-39): return [(x0+i*dx,y+amp*math.sin(math.radians(ph+i*92))) for i in range(4)]
def beat(ph,step=150): return [math.sin(math.radians(ph+i*step)) for i in range(4)]
def ring(cx,cy,r,rot):
    pts=[(cx+cosd(rot+i*90)*r,cy+sind(rot+i*90)*r) for i in range(4)]; tilt=[rot+i*90-90 for i in range(4)]; return pts,tilt
def R_(cx,cy,r,rot,bt,**kw):
    pts,t=ring(cx,cy,r,rot); return pose(pts,bt,tilt=t,cut=(),**kw)
heap=[(58,13),(20,12),(-18,13),(-54,11)]
lash=pose([(104,36),(69,48),(34,61),(-1,73)],[-.2,.5,-.5,.6],tilt=[-17,-19,-20,-20],eye='cross',mouth=[1,1,0,0])
ROWS=[('Idle','sways in a lazy string',[pose(wave(a,8),beat(a)) for a in(0,90,180,270)],'9 9 9 9'),
 ('Move','flaps along like a ribbon',[pose(wave(a,15),beat(a,180)) for a in(0,90,180,270)],'6 6 6 6'),
 ('Warning 1','draws itself back to crack',[pose([(28,62),(-4,82),(-36,66),(-68,50)],beat(40),eye='cross'),
    pose([(2,78),(-34,98),(-58,70),(-72,36)],[.9,.2,.8,.1],tilt=[4,-12,46,10],eye='cross'),
    pose([(-4,94),(-42,112),(-70,84),(-66,46)],[1,.5,.9,.4],tilt=[0,-14,56,-16],eye='cross',mouth=1)],'8 9 15'),
 ('Attack 1','cracks like a whip',[pose([(28,74),(-6,96),(-40,76),(-66,48)],beat(160),tilt=[-24,0,44,30],eye='cross'),
    pose([(68,56),(30,50),(0,76),(-36,80)],beat(220),eye='cross',mouth=1),lash,
    pose(wave(120,17,x0=52),beat(300))],'3 4 16 10'),
 ('Warning 2','joins up into a ring',[pose([(32,94),(-6,100),(-38,74),(-30,40)],beat(90),tilt=[-2,14,52,108]),
    R_(-4,66,31,62,[.8]*4,mouth=1)],'10 16'),
 ('Attack 2','rolls at you as a wheel',[R_(14,58,31,134,[-.1]*4,eye='cross'),R_(52,54,32,44,[.7]*4,eye='cross',mouth=1),R_(28,58,31,-46,[-.3]*4)],'6 14 9'),
 ('Guard','bunches into one furry ball',[pose([(20,64),(-10,82),(-22,50),(10,36)],[0]*4,tilt=[0,-14,10,-6],wrap=1,eye='wide',z=[6,-4,8,-2]),
    pose([(15,62),(-9,76),(-18,50),(7,39)],[0]*4,tilt=[-12,-12,18,-8],wrap=1,eye='shut',z=[6,-4,8,-2])],'5 hold'),
 ('Hit','the string snaps in two',[pose([(40,72),(6,94),(-44,50),(-72,78)],[1,-.5,.9,-.7],tilt=[36,-24,40,-30],eye='wide',mouth=1,cut=(2,))],'28'),
 ('Held in time','',[HELD(lash)],'hold'),
 ('Staggered','all in a tangle',[pose([(30,36),(-4,62),(-24,26),(-54,48)],[.2,-.8,.7,-.4],tilt=[-18,28,-42,34],eye='dizzy',z=[6,-4,8,-2]),
    pose([(32,30),(0,54),(-28,34),(-48,58)],[-.7,.5,-.3,.8],tilt=[16,-32,24,-30],eye='dizzy',z=[6,-4,8,-2])],'12 12'),
 ('Defeated','they drop off to sleep in a row',[pose([(36,26),(8,50),(-28,56),(-54,28)],[.9,.8,.9,.8],tilt=[-32,-8,12,34],eye='wide',mouth=1),
    pose([(46,15),(14,28),(-20,36),(-48,14)],[-.6,-.4,.3,-.5],tilt=[6,-16,-6,12],eye=['shut','shut','open','shut']),
    pose(heap,[0]*4,tilt=[-10,12,-14,10],wrap=1,eye='shut',cut=(1,2,3))],'10 12 hold')]
if __name__=='__main__': main('bat-garland','Bat Garland','Cave foe. Four little bats holding on to one another. Whips, wheels and dozes. # drawings.',model,C,ROWS,rough='sound rings and wind are separate effects.',move=-1.2,fx=450,effects=[
    'A sharp crack at the tip of the string: Attack 1, drawing 3.',
    'Wind streaks behind the lash and behind the rolling wheel: Attack 1 and Attack 2.',
    'Little squeak marks over the ring: Warning 2, drawing 2.',
    'A small snap where the string breaks: Hit.',
    'Dizzy sparks over the tangle: Staggered.',
    'Sleep marks over the sleeping row: Defeated, drawing 3.'])
