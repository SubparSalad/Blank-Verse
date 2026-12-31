"""Pottle: a knee-high brass walker built to carry a cooking pot. Dark iron pot, dome lid with a red knob, two teal lenses, three thin legs, a ladle for a tail.
The lid is its eyebrow, the ladle is its tail: those two carry every mood."""
from pal import *
IR=weather(Mat('17151d 2a2731 413d49 5e5965 857f88',gloss=.35,bias=.03),.35,.10,4); BR=weather(BRASS,.4,.10,3); LID=Mat('3a1f10 6d4316 a06d22 cf9a36 efc65c fff0b4',gloss=.42,gain=.74,bias=.02).w(lambda l,q,n:(l+(fbm(q,.3,7)-.5)*.2-.22*(np.abs(q[:,1]-3.4)<.45)-.3*(cracks(q,.07,3)<.5)*(q[:,0]<-2))); COP=weather(COPPER,.3,.1)
RED=Mat('5a1410 9c2a1c dc4a32 ff9a78',bias=.15,gloss=.4); SOUP=Mat('6a2c10 a4501a d9822a f4b450 ffe08a',bias=.2,pat=lambda l,q,n:l+(noise(q,.7,3)-.5)*.6); INSIDE=Mat('0c0a10 17141c 24202a'); TWINE=Mat('6a4a34 b09468 e6d4a4 fff6d8',bias=.25,gain=.75); STEAM=Mat('b8b4b0 dcd8d0 f4f0e6 fffdf6',bias=.35,gain=.5); SPOON=WOOD
EYES=dict(open=['.tt.','twtt','tttd','.td.'],shut=['....','....','tttt','....'],happy=['.tt.','t..t','t..t','....'],angry=['....','tt..','wttt','.tt.'],wide=['wwtt','wttt','tttt','tttd'],sad=['...t','.ttt','twtt','.tt.'],down=['....','dddd','twtt','.tt.'],up=['twt.','tttt','dddd','....'],dim=['....','.dd.','....','....'],side=['..tt','..wt','..tt','..td'])
PE=dict(w='f4fffb',t='6fe0cc',d='1f6f6c',k='2c4a4c')
P0=dict(y=15,dx=0,tilt=0,roll=0,yaw=0,lid=0,lt=0,lx=0,eye='open',L=None,F=((6,0,6),(6,0,-6),(-8,0,0)),tail=0,wag=0,hang=0,steam=0,soup=0,tie=0,off=None,glow=1,dish=0,ladle=None)
def pottle(p):
    q=dict(P0); q.update(p); n=N(); S=n.S; B=n.at((q['dx'],q['y'],0),ry(-q['yaw'])@rz(q['tilt'])@rx(q['roll']))
    # three legs, two in front, one behind; knees ride high like a cricket's
    for i,(a,f) in enumerate(zip((52,-52,180),q['F'])):
        t=math.radians(a); d=A(math.cos(t),0,math.sin(t)); hip=B.P(d*6.6+A(0,-1.6,0)); f=A(*f)+A(q['dx'],0,0); od=ry(-q['yaw'])@d; kn,ft=ik(hip,f+A(0,2.2,0),8.6,10.5,od*1.0+A(0,.75,0)); g=S.grp()
        n.ell(hip,2.5,BR); n.cone(hip,kn,1.5,1.25,BR); n.ell(kn,1.9,COP); n.cone(kn,ft,1.25,1.0,BR); u=nrm(ft-kn); n.cone(ft-u*2.6,ft+A(0,-.5,0),1.3,2.1,COP,.5); n.ell(f+A(0,1.1,0)+od*.9,(2.5,1.25,2.2),COP,.6)
    # pot in its cradle
    g=S.grp(); B.ell((0,-.6,0),(9.6,7.4,9.6),IR,1,g); B.disc((0,3.4,0),(0,1,0),9.4,3.4,IR,.5,.6,g,n=20); B.ring((0,-2.2,0),(0,1,0),8.9,.95,BR); B.ring((0,7.4,0),(0,1,0),9.5,1.35,BR)
    for a in(52,-52,180): t=math.radians(a); d=A(math.cos(t),0,math.sin(t)); B.chain([d*8.6+A(0,-2.4,0),d*10.1+A(0,1.5,0),d*9.9+A(0,6.6,0)],[1.1,1.0,1.1],BR)
    for z in(1,-1): B.ring((-1.2,3.6+q['hang']*.0,10.9*z),nrm(A(.25,.2+q['hang'],0)),2.7,.75,IR,1.1); B.ell((-1.2,4.6,9.6*z),1.3,BR)
    if q['soup'] or q['lid']>2 or abs(q['lt'])>14 or q['off']: B.disc((0,6.9,0),(0,1,0),8.5,.4,SOUP if q['soup'] else INSIDE)
    # face: two lenses under the rim
    for z in(1,-1):
        o=nrm(A(1,.10,.42*z)); c=A(0,2.6,0)+o*9.3; B.disc(c,o,3.3,.7,DARK); B.ring(c+o*.7,o,3.4,.72,BRASS); B.stamp(c+o*1.2,o,EYES[q['eye']],PE,4)
    if q['glow'] and q['eye'] not in('shut','dim','happy'): B.glow(A(13,2.6,0),9,.30*q['glow'],(110,225,205))
    # lid, hinged at the back
    if q['off']: H=N(S,A(*q['off'][0]),rz(q['off'][1])@rx(q['off'][2]))
    else: H=B.at((-8.6,8.6+q['lid'],0),rz(q['lt'])@rx(q['lx'])).at((8.6,0,0))
    g=S.grp(); H.ring((0,.2,0),(0,1,0),9.7,1.15,LID,k=.5,g=g); H.ell((0,.1,0),(9.4,6.6,9.4),LID,.5,g); H.cone((0,6.2,0),(0,7.8,0),1.5,1.0,BR); H.ell((0,9.0,0),2.1,RED)
    if q['tie']:
        for a in(20,110): t=math.radians(a); d=A(math.cos(t),0,math.sin(t)); H.chain([d*10.6+A(0,-9,0),d*11.0+A(0,-1,0),d*8.2+A(0,5,0),A(0,7.4,0),-d*8.2+A(0,5,0),-d*11.0+A(0,-1,0),-d*10.6+A(0,-9,0)],[1.15]*7,TWINE)
        H.ell((8.5,5.6,1.6),1.7,TWINE); H.ell((8.0,5.2,4.6),1.7,TWINE)
    # ladle tail
    if q['ladle'] is None:
        a,w=math.radians(128-q['tail']),math.radians(q['wag']); d=A(math.cos(a),math.sin(a),math.sin(w)); d=nrm(d); b=A(-9.6,4.6,0); e=b+d*11.5; B.ell(b,1.6,BR); B.chain([b,b+d*6,e],[.95,.85,.8],SPOON); u=nrm(A(.75,.55,.35)); B.ell(e+d*1.8,(3.3,3.3,3.3),COP); B.disc(e+d*1.8+u*1.9,u,2.9,1.0,COP); B.disc(e+d*1.8+u*3.1,u,2.2,.25,DARK)
    else: b=B.P(A(*q['ladle'][0])); e=B.P(A(*q['ladle'][1])); n.chain([b,(b+e)/2,e],[.85,.9,.95],SPOON); n.ell(b,(3.2,2.3,3.2),COP)
    if q['steam']:
        for k in range(4): v=(q['steam']+k*.25)%1; n.ell(A(q['dx']-1+math.sin(v*7+k)*3.2,q['y']+11+v*20,math.cos(k*2.)*2),2.9*math.sin(math.pi*min(1,v*.9+.12))**.7,STEAM)
    return n
CELL,FOOT=(80,80),(38,14)
def D(yaw=34,pitch=12,post=None,**k):
    def f(): im=render(pottle(k),yaw=yaw,pitch=pitch,size=CELL,foot=FOOT,flip=False); return post(im) if post else im
    return f
DN,SD,UP=80,18,-100       # facing us, to the right, away
ST=((6,0,6),(6,0,-6),(-8,0,0))
def gait(yaw):
    """tripod trot: the two front legs swap, the back one pushes twice"""
    P=[dict(F=((10,0,6),(2,3.5,-6),(-5,0,0)),y=14.4,tilt=-3,roll=4,tail=-6,lt=0),dict(F=((6,0,6),(9,4.5,-6),(-10,0,0)),y=16.2,tilt=2,roll=0,tail=8,lid=.8,lt=3),dict(F=((2,3.5,6),(10,0,-6),(-5,0,0)),y=14.4,tilt=-3,roll=-4,tail=-6,lt=0),dict(F=((9,4.5,6),(6,0,-6),(-10,0,0)),y=16.2,tilt=2,roll=0,tail=8,lid=.8,lt=3)]
    return [D(yaw,**p) for p in P]
def rows():
    run=[D(SD+8,F=((14,2,6),(12,4,-6),(-13,1,0)),y=16,tilt=-10,tail=-34,lid=1.4,lt=9,eye='wide'),D(SD+8,F=((4,0,6),(8,1,-6),(-4,5,0)),y=13.4,tilt=-6,tail=-20,lt=2),D(SD+8,F=((-4,3,6),(-2,1,-6),(2,2,0)),y=17,tilt=4,tail=-4,lid=1.0,lt=6),D(SD+8,F=((6,6,6),(8,7,-6),(-9,0,0)),y=18.6,tilt=6,tail=-26,lid=2.2,lt=12,eye='wide')]
    trot=gait(SD+6)
    def sk(c): return lambda im:skip(im,c)
    skp=[D(SD+8,eye='wide',lt=6,post=sk([(0,.4,0),(.4,.68,12),(.68,1,-4)])),D(SD+8,eye='wide',lt=10,F=((10,0,6),(2,3,-6),(-5,0,0)),post=sk([(0,.3,14),(.3,.6,None),(.6,1,3)])),D(SD+8,eye='shut',lt=2,lid=1,y=16,post=sk([(0,.55,-9),(.55,1,4)]))]
    sit=dict(y=8.6,F=((12,0,8),(12,0,-8),(-13,0,0)))
    camp=dict(sit,off=((-15,3.4,13),-62,24),soup=1)
    town=[('Stand down',[D(DN),D(DN,y=14.3,tail=8,lt=1)],'30 30'),('Stand side',[D(SD+10),D(SD+10,y=14.3,tail=8)],'30 30'),('Stand up',[D(UP),D(UP,y=14.3,wag=24)],'30 30'),
     ('Walk down',gait(DN-6),'7 7 7 7'),('Walk side',trot,'7 7 7 7'),('Walk up',gait(UP),'7 7 7 7'),('Run',run,'5 5 5 5'),
     ('A skip, suddenly to one side',skp,'4 4 4'),
     ('Lid rattles, trouble near',[D(DN-26,eye='wide',lid=2.4,lt=9,lx=8,y=15.8,tail=-10),D(DN-26,eye='angry',lt=-1,y=13.8,tail=14),D(DN-26,eye='wide',lid=2.6,lt=4,lx=-12,y=15.6,tail=-10),D(DN-26,eye='angry',lt=0,y=13.8,tail=14)],'4 4 4 4'),
     ('Happy hop',[D(DN-20,eye='happy',y=11.5,F=((8,0,7),(8,0,-7),(-9,0,0)),tail=-6),D(DN-20,eye='happy',y=22,F=((7,8,6),(7,7,-6),(-7,8,0)),lid=2.6,lt=8,wag=34,tail=20),D(DN-20,eye='happy',y=21,F=((8,6,7),(8,7,-7),(-8,6,0)),lid=1.6,lt=4,wag=-34,tail=20),D(DN-20,eye='happy',y=11,F=((8,0,7),(8,0,-7),(-9,0,0)),wag=30)],'5 8 8 6'),
     ('Wags its ladle',[D(DN-30,wag=48,tail=6,eye='happy',roll=4),D(DN-30,wag=-48,tail=6,eye='happy',roll=-4)],'6 6'),
     ('Curious',[D(SD+22,tilt=14,eye='up',lt=8,F=((8,0,6),(8,0,-6),(-7,0,0))),D(SD+22,tilt=12,roll=14,eye='up',lt=10,F=((8,0,6),(8,0,-6),(-7,0,0)))],'24 30'),
     ('Sniffs the ground',[D(SD+14,tilt=-26,y=12.5,dx=2,eye='down',tail=-24,F=((8,0,7),(8,0,-7),(-8,0,0))),D(SD+14,tilt=-30,y=12,dx=3,eye='down',tail=-30,wag=20,F=((8,0,7),(8,0,-7),(-8,0,0)))],'10 10'),
     ('Frightened, hides',[D(DN-24,y=11,eye='wide',lid=1.8,lt=5,tail=50,F=((7,0,6),(7,0,-6),(-8,0,0))),D(DN-24,y=7.6,eye='dim',lt=0,lid=-1.4,tail=70,glow=0,F=((9,0,8),(9,0,-8),(-10,0,0))),D(DN-24,y=7.6,dx=.8,eye='dim',lid=-1.4,tail=74,glow=0,F=((9,0,8),(9,0,-8),(-10,0,0)))],'5 4 4'),
     ('Sad',[D(DN-20,y=12.4,tilt=-9,eye='sad',lt=-2,tail=78,F=((6,0,5),(6,0,-5),(-7,0,0))),D(DN-20,y=11.6,tilt=-11,eye='down',lt=-2,tail=84,F=((6,0,5),(6,0,-5),(-7,0,0)))],'40 40'),
     ('Cross, stamps a foot',[D(DN-34,tilt=-5,eye='angry',lt=-2,F=((9,6,6),(6,0,-6),(-8,0,0)),y=15.6,tail=-20),D(DN-34,tilt=-8,eye='angry',lid=1.6,lt=5,F=((8,0,6),(6,0,-6),(-8,0,0)),y=13.8,tail=-10)],'8 8'),
     ('Shakes itself',[D(DN-24,roll=16,wag=40,hang=.3,lx=-10,lid=1,eye='shut'),D(DN-24,roll=-16,wag=-40,hang=-.3,lx=10,lid=1,eye='shut')],'4 4'),
     ('Falls on its back',[D(SD+16,y=13,tilt=52,eye='wide',lid=2,lt=10,F=((14,16,6),(12,18,-6),(-3,0,0)),tail=20),D(SD+16,y=10.5,tilt=100,dx=-4,eye='wide',F=((10,25,7),(4,28,-7),(-6,24,0)),off=((-23,2.0,8),0,0),tail=60),D(SD+16,y=10.5,tilt=100,dx=-4,eye='angry',F=((2,28,7),(9,24,-7),(-10,27,0)),off=((-23,2.0,8),0,0),tail=60)],'6 8 8'),
     ('Sit',[D(DN-26,**sit),D(DN-26,**dict(sit,y=8.1,tail=8))],'30 30'),('Sleep',[D(DN-26,**dict(sit,y=7.6,tail=60,eye='shut',lt=-1)),D(DN-26,**dict(sit,y=8.0,tail=58,eye='shut',lid=.9,lt=3))],'40 40'),
     ('Cooking',[D(DN-22,**dict(camp,steam=v,eye=e,ladle=(l,m))) for v,e,l,m in((.02,'open',(3,8,2),(8,19,5)),(.27,'happy',(-1,8,4),(3,20,7)),(.52,'open',(-4,8,0),(-7,20,3)),(.77,'happy',(0,8,-3),(1,20,-4)))],'9 9 9 9'),
     ('Dinner is ready',[D(DN-22,**dict(camp,steam=.3,eye='happy',ladle=((2,20,6),(8,10,6)),tilt=4)),D(DN-22,**dict(camp,steam=.6,eye='happy',ladle=((-1,22,6),(6,12,6)),tilt=6,y=9.6))],'10 10'),
     ('Lid tied down',[D(DN-24,tie=1,eye='side'),D(DN-24,tie=1,eye='sad',y=14.3)],'30 30'),
     ('Held in time',[D(SD+10,F=((9,7,6),(6,0,-6),(-8,0,0)),y=16,lt=6,lid=1,post=held)],'hold')]
    return town
if __name__=='__main__':
    import sys,lay
    if len(sys.argv)>1: show(lay.pool([D(DN),D(DN-30),D(SD+10),D(UP),gait(SD+6)[0],gait(SD+6)[1],D(DN-20,eye='happy',y=22,F=((7,8,6),(7,7,-6),(-7,8,0)),lid=2.6,lt=8,wag=34,tail=20),D(DN-22,y=8.6,F=((12,0,8),(12,0,-8),(-13,0,0)),off=((-15,3.4,13),-62,24),soup=1,steam=.3,ladle=((3,8,2),(8,19,5)))]),z=6,cols=4)
    else: lay.make(rows(),'scratch/w/pets/out/pottle','Pottle',(160,96,24),CELL,FOOT,note='')
