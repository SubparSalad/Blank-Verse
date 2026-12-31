"""One More Turn: a carousel horse that would not stop when the fair closed. It still rides its brass pole, and nobody gets off."""
from ruin import *
CRM=Mat('5a4650 8c7880 c0b0ac e6dccc fffaec',gloss=.45,bias=.08); TEAL=Mat('062228 0c3c44 186468 2c9490 6cc8b4 b8f0d8',gloss=.45,bias=.04); CRIM=Mat('3c0814 701420 ac2c30 e05840 ff9c70',gloss=.4,bias=.04); RAWW=Mat('3a1c0c 62341a 8c5428 b87c3c dca85c',bias=.04); BLUE=Mat('101848 1c2c74 3450a8 5a80d4 98c0f0',gloss=.4)
def paint(l,q,n):
    v=fbm(q,.20,12); r=l+(noise(q,.8,3)-.5)*.05; chip=v>.685; rim=(v>.66)&~chip; r=np.where(rim,r-.18,r); return r,[(chip,RAWW)]
BODY=CRM.w(paint)
def twist(l,q,n): a=np.arctan2(q[:,2],q[:,0]); return l+np.where(((a/(2*math.pi)*2+q[:,1]*.11)%1)<.45,.14,-.12)
def ride(p):
    """hoof targets (forward, height) in the horse's own frame; rear: nose up; yaw: swung round the pole; slide: height on the pole; lay: whole thing tipped over"""
    q=dict(x=0,slide=0,rear=8,yaw=0,roll=0,neck=0,head=0,jaw=4,eye='open',FN=(27,17),FF=(21,6),HN=(-19,0),HF=(-27,9),mane=0,pole=0,lance=0,lay=0,lift=0,bend=0,z=0,drop=0,plume=0); q.update(p); n=N()
    O=n.at((q['x'],q['lift'],0),rz(-q['lay']))
    H=O.at((0,34+q['slide'],q['z']),ry(-q['yaw'])@rz(q['rear'])@rx(q['roll']))   # the horse, origin at the pole
    # the pole
    if not q['lance']:
        P=O.at((0,0,q['z']),rz(q['pole'])); g=P.grp(); top=104
        if q['bend']: P.curve([(0,0,0),(0,30,0),(q['bend']*.5,62,0),(q['bend']*1.6,88,0)],2.4,2.4,BRASS.w(twist),10,.4,g); P.ell((q['bend']*1.7,91,0),(4.6,4.6,4.6),BRASS)
        else: P.cone((0,2,0),(0,top,0),2.4,2.4,BRASS.w(twist),.4,g); P.ell((0,top+3,0),(4.6,4.6,4.6),BRASS); P.ring((0,top-1,0),(0,1,0),3.8,1.2,CRIM)
        P.disc((0,1.2,0),(0,1,0),6.0,1.2,IRON,.6)
    else:
        P=H.at((0,6,0),I3); P.cone((-34,0,0),(46,0,0),2.4,2.4,BRASS.w(lambda l,qq,nn:l+np.where(((np.arctan2(qq[:,2],qq[:,1])/(2*math.pi)*2+qq[:,0]*.11)%1)<.45,.14,-.12)),.4); P.cone((46,0,0),(58,0,0),3.4,.2,STEEL,.3); P.ring((45,0,0),(1,0,0),3.6,1.3,CRIM); P.ell((-37,0,0),(4.6,4.6,4.6),BRASS)
    B=H
    # legs, jointed with carved knobs
    for k,sx,sz,l1,l2 in(('FN',1,1,12,13),('FF',1,-1,12,13),('HN',-1,1,13,14),('HF',-1,-1,13,14)):
        root=B.P((sx*13,-2,sz*7)); fx,fy=q[k]; ft=B.P((fx,-30+fy,sz*7.5)); kn,ft=ik(root,ft,l1,l2,B.D((sx*(1 if sx>0 else 1),.2,sz*.1)))
        g=n.grp(); m=BODY if sz>0 else CRM.w(paint,bias=-.04); n.cone(root,kn,5.2 if sx<0 else 4.4,3.0,m,1.5,g); n.cone(kn,ft,2.8,2.0,m,1.0,g); n.ell(kn,(3.3,3.3,3.3),m,1,g)
        d=nrm(ft-kn); n.ring(ft-d*3.4,d,2.6,.9,BRASS); n.cone(ft-d*2.4,ft+d*2.4,2.6,3.5,DARK.w(None,gloss=.5),.4)
    # barrel, chest, rump
    g=B.grp(); B.ell((0,0,0),(17,10.4,9.4),BODY,0,g); B.ell((11,1,0),(10,11,9.0),BODY,4,g); B.ell((-11,1.4,0),(10.4,11,9.2),BODY,4,g)
    # saddle cloth, saddle and straps
    B.ell((-1,1.0,0),(9.4,11.2,10.2),CRIM.w(lambda l,qq,nn:(l,[((qq[:,1]<-3.4)&(qq[:,1]>-6.0),BRASS),((qq[:,1]<=-6.0),CRM.w(None))])),0)
    B.ell((-1,10.6,0),(8.0,3.6,7.0),BLUE,.8); B.ell((6,12.6,0),(2.6,3.4,3.6),BLUE,1); B.ell((-8,12.0,0),(2.4,2.8,5.0),BLUE,1); B.ring((5.6,13.6,0),(1,.2,0),3.4,.9,BRASS)
    B.ring((12,.5,0),(1,-.5,0),11.0,1.1,CRIM); [B.ell((17.6,-3.6+i*4.6,7.0-i*1.6),(1.6,1.6,1.2),BRASS,.3) for i in range(3)]; B.ell((18.8,4,7.0),(3.0,3.4,1.6),BRASS,.3); B.ell((19.8,4,7.8),(1.4,1.7,1.0),CRIM,.3)
    # neck and head
    nk=B.at((15,5,0),rz(q['neck'])); g2=nk.grp(); nk.curve([(-2,-1,0),(4,8,0),(8,15,0),(9,21,0)],7.6,4.8,BODY,10,2.4,g2)
    h=nk.at((10.5,22,0),ry(-16)@rz(-22+q['head'])); g3=h.grp(); h.ell((0,0,0),(6.0,5.8,5.2),BODY,0,g3); h.cone((2,-1,0),(12,-5.6,0),4.6,3.0,BODY,3,g3)
    h.ell((12.4,-4.6,3.0),(1.1,1.2,.7),VOID); h.ell((10.4,-6.8,0),(3.6,1.2,3.4),VOID)
    j=h.at((3,-4,0),rz(-q['jaw'])); j.cone((0,-.6,0),(8.6,-4.6,0),2.6,1.8,BODY,.8); [h.box((x,-5.0-(x-7)*.42,0),(.7,1.3,2.6),.2,WHITE) for x in(7.2,9.0,10.8)]
    h.curve([(10,-6,4.2),(6,-5,5.4),(-1,-1,5.6),(-4,3,4.4)],.8,.8,CRIM,8,.2); h.ring((9.2,-5.6,4.4),(0,0,1),2.0,.7,BRASS)
    for s in(1,-1):
        h.cone((-2.4,4.0,3.0*s),(-4.4,11.2,4.2*s),2.1,.4,BODY,.6); h.cone((-2.1,4.8,3.4*s),(-3.8,9.6,4.6*s),1.0,.3,CRIM,.3)
        e=h.at((2.6,1.6,4.8*s),ry(-10*s))
        e.ell((0,0,0),(2.6,2.4,1.1),BRASS)
        if q['eye']=='shut': e.box((0,0,1.2),(2.0,.45,.3),.2,VOID)
        else:
            e.ell((.1,0,.7),(1.9,1.8 if q['eye']!='wide' else 2.2,.9),AMB_ if q['eye']=='angry' else WHITE); e.ell((.6,0,1.5),(1.0,1.2 if q['eye']!='wide' else .8,.6),VOID)
            if q['eye']=='angry': e.at((0,2.4,1.4),rz(-24)).box((0,0,0),(2.8,.8,.5),.3,TEAL)
    h.ell((1,6.6+q['plume']*.2,0),(2.4,2.2,2.4),BRASS); [h.curve([(1,7.4,0),(2+i*2.6,14+q['plume']-abs(i)*2,i*2.6),(-4+i*4+q['mane']*.4,16-abs(i)*3+q['plume'],i*4.6),(-10+i*3+q['mane']*.6,11-abs(i)*2+q['plume']*.6,i*5)],1.5,.4,(CRIM,BRASS,CRIM)[i+1],10,.5) for i in(-1,0,1)]
    # carved mane and tail in teal curls
    m=q['mane']
    for i,(x,y) in enumerate(((10,24),(7.4,20),(4.6,16),(1.8,12),(-1,9))):
        base=nk.P((x,y,0)); s=nk; s.curve([(x,y,0),(x-5-m*.3,y+2+m*.2,1.5-(i%2)*3),(x-10-m,y-3+m*.6,0),(x-9-m+(i%2),y-8+m*.6,(i%2)*2-1),(x-5-m+(i%2)*2,y-7+m*.6,0)],3.1,.6,TEAL,11,.9)
    B.curve([(-18,5,0),(-27-m*.3,9+m*.4,0),(-33-m,0+m*1.2,2),(-30-m,-12+m*1.5,0),(-34-m,-18+m*1.8,0)],4.6,.8,TEAL,12,.9); B.curve([(-19,5,0),(-27-m*.3,3+m*.5,-3),(-27-m,-10+m*1.4,-3),(-23-m,-13+m*1.6,-2)],3.4,.7,TEAL,10,.9); B.ring((-20.5,5.6,0),(-1,.45,0),4.4,1.3,BRASS)
    return n
C=dict(yaw=24,pitch=8,size=(236,176),foot=(108,20),zoom=1.0)
def rows():
    D=drawer(ride,C)
    idle=[D(slide=0),D(slide=5,rear=12,mane=2,FN=(26,18),FF=(22,8),head=-4),D(slide=9,rear=10,mane=3),D(slide=4,rear=5,mane=1,head=3,HF=(-26,7))]
    mv=[D(slide=2,rear=12,mane=4,FN=(30,13),FF=(26,9),HN=(-16,0),HF=(-21,1),pole=-4),D(slide=10,rear=3,mane=7,FN=(24,4),FF=(16,1),HN=(-24,6),HF=(-29,10),pole=-7),D(slide=6,rear=-8,mane=8,FN=(14,6),FF=(9,10),HN=(-27,12),HF=(-29,15),pole=-5),D(slide=1,rear=2,mane=5,FN=(22,14),FF=(14,16),HN=(-10,5),HF=(-13,7),pole=-5)]
    w1=[D(eye='angry',rear=14,x=-3,neck=10,head=-10,slide=2,pole=4),D(eye='angry',rear=30,x=-7,slide=10,neck=14,head=-16,FN=(21,22),FF=(17,18),HN=(-9,0),HF=(-13,2),pole=8,jaw=16),D(eye='angry',rear=36,x=-9,slide=12,neck=16,head=-18,FN=(19,19),FF=(20,23),HN=(-7,0),HF=(-11,1),pole=10,jaw=20,mane=-2)]
    a1=[D(lance=1,eye='angry',rear=-6,slide=6,neck=-20,head=8,x=2,FN=(26,14),FF=(21,18),HN=(-25,8),HF=(-28,12),mane=7),D(lance=1,eye='angry',rear=-10,slide=2,neck=-30,head=14,x=26,FN=(31,11),FF=(29,15),HN=(-30,12),HF=(-32,16),mane=11,jaw=18),D(lance=1,eye='angry',rear=-10,slide=2,neck=-28,head=12,x=28,FN=(14,4),FF=(9,8),HN=(-14,7),HF=(-18,10),mane=9,jaw=16),D(rear=10,x=10,slide=4,pole=-9,FN=(24,8),FF=(17,4),mane=4)]
    w2=[D(eye='angry',yaw=-28,slide=8,rear=8),D(eye='angry',yaw=-58,slide=14,rear=12,mane=-4,roll=6),D(eye='angry',yaw=-80,slide=18,rear=14,mane=-7,roll=8,FN=(20,22),FF=(16,20),HN=(-10,6),HF=(-14,8))]
    a2=[D(eye='angry',yaw=30,slide=12,rear=4,mane=10,roll=-8,HN=(-28,14),HF=(-30,18),FN=(29,12),FF=(27,16)),D(eye='angry',yaw=130,slide=10,rear=-4,mane=12,roll=-10,HN=(-29,18),HF=(-31,22),FN=(28,10),FF=(26,14),jaw=18),D(eye='angry',yaw=232,slide=9,rear=-4,mane=12,roll=-10,HN=(-29,18),HF=(-31,22),FN=(28,10),FF=(26,14),jaw=18),D(yaw=330,slide=4,rear=8,mane=5)]
    hit=[D(x=-8,pole=14,rear=22,slide=12,eye='wide',neck=22,head=14,jaw=24,FN=(29,24),FF=(12,21),HN=(-6,1),HF=(-30,4),mane=-6,roll=10)]
    sg=[D(eye='shut',slide=-9,rear=-12,neck=-34,head=-18,jaw=10,FN=(19,6),FF=(12,4),HN=(-12,4),HF=(-18,6),pole=-6,mane=-1,plume=-5),D(eye='shut',slide=-11,rear=-14,neck=-38,head=-22,jaw=12,FN=(20,7),FF=(13,4),HN=(-11,4),HF=(-17,6),pole=5,mane=1,roll=7,plume=-5)]
    de=[D(eye='wide',bend=14,slide=-7,rear=-8,neck=-20,FN=(22,10),FF=(14,8),HN=(-16,6),HF=(-22,8),jaw=20,mane=4),D(eye='shut',lay=44,lift=10,x=-6,slide=-12,neck=-22,head=-12,plume=-4,roll=10),D(eye='shut',pole=84,slide=-23,roll=70,rear=-4,x=-2,neck=-46,head=-24,jaw=14,plume=-6,FN=(19,8),FF=(13,10),HN=(-13,8),HF=(-19,10),mane=3)]
    return [('Idle','rides up and down, going nowhere',idle,'14 11 14 11'),('Move','',mv,'6 6 6 6'),('Warning 1','rears',w1,'8 9 15'),('Attack 1','takes the pole for a lance and charges',a1,'4 14 7 9'),('Warning 2','winds round its pole',w2,'8 10 14'),('Attack 2','whirls all the way round, hooves out',a2,'5 6 6 8'),('Hit','',hit,'28'),('Held in time','',[H(a2[1])],'hold'),('Staggered','the music has run down',sg,'16 16'),('Defeated','the pole gives way',de,'9 11 hold')]
if __name__=='__main__': run('one-more-turn','One More Turn','Haunted foe',rows,C,move=-1.8,fx=505,
    fight='It can strike in front (the lance charge) and all round (the whirl), so standing behind it is no help. Jump the lance or Line Break past it; step back from the whirl. Its pole is the weak point: enough hits on a Held horse bend it, and it staggers.',
    effects='- painted confetti and dust trail on the charge\n- a ring of blur round the whirl (Attack 2)\n- wooden chips and paint flakes when hit')
