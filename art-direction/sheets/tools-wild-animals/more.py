"""Badger, butterflies and the mountain kite."""
from wild import *
from birds import Bird
class Badger(Crit):
    """brisk badger: silver-grey back, black legs, white face with two black stripes"""
    rad=(7.6,9,8,6); zoom=.82; cell=(96,68); gp=(48,13); fw,hw=4.6,5.6; hfoot=(5.6,1.9,2.2); ffoot=(4.4,1.9,2.1); thigh=(6,5.6,3.6); shn=(5.2,5.0); thn=(5.4,5.2); shr=(3.4,2.8,2.3); thr=(4,2.9,2.3); kk=1.8; spm=12; hk=1.6
    stand=dict(sp=[(-13,11),(-2,13),(9,11.6)],hd=(22,14),FN=(12,0),FF=(10,0),HN=(-13,0),HF=(-11,0),hp=-8)
    def __init__(s):
        s.G=fur('2c2a34 484650 6c6a74 98969c c8c4c4',.14,bias=.02); s.K=Mat('100c10 1e1a20 332e36 4c4650'); s.W=Mat('8a8486 c4bebc eeeae2 fffdf6',bias=.1)
        s.mat=s.G.w(lambda l,q,n:(l+(noise(q*[.35,.8,.8],1,3)-.5)*.2,[(q[:,1]<-3.2,s.K),(q[:,1]>5.6,s.G.w(bias=.1))])); s.leg=s.K; s.paw=s.K.w(bias=.1)
    def head(s,h,q):
        g=h.grp(); face=s.W.w(lambda l,p,n:(l,[((np.abs(np.abs(p[:,2])-2.5)<1.5)&(p[:,1]>-1.0)&(p[:,0]<9),s.K)])); h.ell((0,0,0),(5.6,5.0,5.0),face,1.4,g); h.cone((2,-.6,0),(9.6,-1.8+q.get('nose',0),0),3.8,1.5,face,1.6,g); h.ell((10.2,-1.6+q.get('nose',0),0),(1.3,1.2,1.5),DARK)
        for z in(1,-1): h.ell((-2.4,3.6,3.8*z),(1.3,1.8,1.6),s.K,.3); h.ell((-2.4,4.6,3.8*z),(.9,.7,1.1),s.W,.2)
        if q['jaw']: j=h.at((3.6,-3.2,0),rz(-q['jaw'])); j.ell((2.4,-.3,0),(3.2,1.0,2.4),s.K,.3); h.ell((4.8,-3.0,0),(2.4,1.0,1.8),MOUTH)
        eye2(h,(2.6,1.2,3.9),(.55,.2,.8),q['eye'],w='ffffff')
    def tailf(s,sp,q): p=sp.p(0,(-6,.2,0)); sp.n.ell(p,(4.4,3.2,3.4),s.W.w(bias=-.04))
def badger_rows(s):
    D=s.D
    walk=[dict(FN=(17,0),FF=(5,1.4),HN=(-17,0),HF=(-7,1.4)),dict(FN=(12,0),FF=(10,4),HN=(-12,0),HF=(-10,4),dy=.8),dict(FN=(7,1.4),FF=(15,0),HN=(-7,1.4),HF=(-17,0)),dict(FN=(12,4),FF=(10,0),HN=(-12,4),HF=(-10,0),dy=.8)]
    trot=[dict(FN=(19,3),FF=(6,1),HN=(-19,2),HF=(-4,1),dy=2,hp=-2),dict(FN=(13,1),FF=(9,6),HN=(-13,1),HF=(-9,6),dy=0),dict(FN=(6,1),FF=(19,3),HN=(-4,1),HF=(-19,2),dy=2,hp=-2),dict(FN=(9,6),FF=(13,1),HN=(-9,6),HF=(-13,1),dy=0)]
    sit=dict(sp=[(-8,9),(-3,16),(1,23)],hd=(8,31),FN=(8,16,-60),FF=(7,18,-60),HN=(-3,0),HF=(-1,0),hp=-6)
    lie=dict(sp=[(-12,9),(-2,11),(9,8.5)],hd=(21,8),FN=(19,0),FF=(17,0),HN=(-10,0),HF=(-8,0),hp=-8)
    return [('Stand down',[D(DN),D(DN,nose=.7)],'40 10'),('Stand side',[D(SD),D(SD,nose=.7,hd=(22,13.4))],'40 10'),('Stand up',[D(UP),D(UP,hy=14)],'40 12'),
     ('Trundles down',[D(DN,**p) for p in walk],'7 7 7 7'),('Trundles side',[D(SD,**p) for p in walk],'7 7 7 7'),('Trundles up',[D(UP,**p) for p in walk],'7 7 7 7'),
     ('Trots off down',[D(DN,**p) for p in trot],'5 5 5 5'),('Trots off side',[D(SD,**p) for p in trot],'5 5 5 5'),('Trots off up',[D(UP,**p) for p in trot],'5 5 5 5'),
     ('Sniffs the ground',[D(TQ,hd=(23,9),hp=-30),D(TQ,hd=(24,8.4),hp=-34,nose=.9),D(TQ,hd=(23,8.8),hp=-26,nose=-.4)],'10 8 10'),
     ('Digs for grubs',[D(SD,hd=(22,9),hp=-36,FN=(19,6),FF=(10,0)),D(SD,hd=(22,9),hp=-36,FN=(10,0),FF=(19,6)),D(SD,hd=(22,11),hp=-20,jaw=14,eye='happy')],'6 6 18'),
     ('Notices you',[D(TQ,hd=(20,19),hp=4,eye='wide',hy=20),D(TQ,**dict(sit,eye='wide',hy=16))],'16 40'),
     ('Backs off grumbling',[D(TQ,hd=(20,10),hp=-12,jaw=18,dx=-2,**walk[0]),D(TQ,hd=(20,11),hp=-6,jaw=4,dx=-4,**walk[1])],'10 10'),
     ('Scratches',[D(TQ,**dict(sit,FN=(5,25,100),eye='shut',hp=-18)),D(TQ,**dict(sit,FN=(7,21,80),eye='happy',hp=-22,hr=10))],'6 6'),
     ('Yawns',[D(TQ,jaw=12,eye='half',hp=6),D(TQ,jaw=40,eye='shut',hp=22,hd=(21,18)),D(TQ,jaw=8,eye='half')],'10 24 10'),
     ('Sleep',[D(TQ,**dict(lie,eye='shut')),D(TQ,**dict(lie,eye='shut',sp=[(-12,9.4),(-2,11.8),(9,8.8)]))],'56 56'),('Held in time',[D(SD,post=held,**trot[0])],'hold')]
class Kite(Bird):
    """mountain kite: rust and cream, a forked tail, long fingered wings"""
    L=11; ry_=5.6; rz_=5.2; Y=17; PIT=34; HD=(10.6,7.6,0); nr=(4.6,3.6); tl=14; tw_=2.1; tn=6; shin=(5,5.2); lr=.8; toe=3.4; span=1.75; chord=1.15; zoom=.78; cell=(168,124); gp=(84,20); FT=(2.0,-1.0); fs=2.6; fing=7
    BEAT=((48,14,6,0,-1.4),(14,10,2,0,.4),(-28,-20,-4,0,1.8),(-4,-36,18,.3,.4))
    def __init__(s):
        s.R=fur('2c1008 561f0e 8a3814 bc5a1e e88c3c ffc070',.10,bias=.02); s.CR=fur('6e5444 a4886c d2b892 f2e0bc fffaea',.06,bias=.05); s.DK=fur('140c0c 2a1c1a 46302a 66483a',.08)
        s.BODY=s.R.w(lambda l,q,n:(l,[((q[:,1]<0)&(q[:,0]>-4),s.CR)])); s.COV=s.R; s.SEC=s.DK; s.PRI=s.DK.w(bias=-.08); s.PRB=s.CR.w(bias=-.06); s.TAIL=s.R; s.LEG=Mat('6a4a10 b08818 f0c838',bias=.08); s.BEAK=Mat('1a1410 3a2c1c 6a5436',gloss=.4); s.THIGH=s.R
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(4.6,4.1,3.9),s.CR,.8,g); u=h.at((3.6,-.2,0),rz(q['jaw']*.4)); d=h.at((3.4,-1.2,0),rz(-q['jaw']*.6)); u.cone((0,0,0),(3.4,-.6,0),1.7,1.1,s.LEG,.4); u.cone((3.0,-.4,0),(4.4,-2.6,0),1.1,.3,s.BEAK,.3); d.cone((0,0,0),(2.6,-.3,0),1.1,.5,s.BEAK)
        K={'open':['ak','kk'],'wide':['aka','kkk'],'shut':['..','kk'],'half':['..','ak'],'happy':['kk','..']}[q['eye']]; p,o=((2.0,1.0,3.0),(.5,.15,.85)) if not h.front else ((2.8,1.0,2.4),(1,.1,.4)); dot(h,p,o,K,{'a':'f8b820','k':'120c10'})
def kite_rows(s):
    D=s.D; FY=44; fly=lambda y,**k:s.beat(y,y=FY,**k); gl=lambda y,yaw=SD,**k:D(yaw,**dict(dict(wing=0,y=y,legs='tuck',pitch=4),**k))
    return [('Perched down',[D(DN),D(DN,hy=-44)],'50 24'),('Perched side',[D(SD),D(SD,hy=46)],'50 30'),('Perched up',[D(UP),D(UP,hy=160)],'50 24'),
     ('Notices you',[D(TQ,y=18.4,pitch=46,hy=30,eye='wide'),D(TQ,pitch=40,hy=24,eye='wide')],'20 30'),
     ('Calls',[D(TQ,hp=26,jaw=24),D(TQ,hp=46,jaw=44,eye='shut',pitch=42)],'10 26'),
     ('Spreads and takes off',[D(SD,wing=0,y=19,pitch=30,up=60,curl=14,legs='stand'),D(SD,wing=0,y=28,dx=3,pitch=24,up=-30,curl=-20,legs='reach'),D(SD,wing=0,y=40,dx=6,pitch=12,up=52,curl=14,legs='tuck')],'7 6 6'),
     ('Flies side',fly(SD),'8 8 8 8'),('Flies down',fly(DN),'8 8 8 8'),('Flies up',fly(UP),'8 8 8 8'),
     ('Soars',[gl(FY,up=14,curl=14,fan=.6),gl(FY+1,up=10,curl=18,fan=.8)],'40 40'),
     ('Circles',[gl(FY,up=14,curl=10,roll=24,fan=.6),gl(FY,DN,up=14,curl=10,roll=-28),gl(FY,UP,up=14,curl=10,roll=28,pitch=8)],'18 18 18'),
     ('Stoops',[D(SD,wing=0,y=34,pitch=-30,up=40,curl=-10,fold=.7,sweep=30,legs='tuck'),D(SD,wing=0,y=22,pitch=-50,up=26,fold=.85,sweep=36,legs='reach',eye='wide')],'8 8'),
     ('Lands',[D(SD,wing=0,y=28,pitch=48,up=54,curl=22,sweep=-14,fan=1,legs='reach'),D(SD,wing=0,y=20,pitch=40,up=40,curl=26,fan=.6,FN=(3,0),FF=(1,0))],'7 7'),
     ('Preens',[D(TQ,hy=126,hp=-30,hd=(9,8,1),puff=.4),D(TQ,hy=132,hp=-44,hd=(8.6,7,1.6),puff=.5,eye='shut')],'12 12'),
     ('Sleep',[D(TQ,y=15,puff=1,hd=(8,6.4,0),eye='shut'),D(TQ,y=15.2,puff=1.3,hd=(7.8,6.2,0),eye='shut')],'56 56'),
     ('Held in time',[D(SD,post=held,wing=0,y=FY,up=48,curl=14,legs='tuck',pitch=4)],'hold')]
class Fly(Crit):
    """butterfly: a thread of a body and two pairs of painted wings"""
    zoom=.8; cell=(56,56); gp=(28,10); pitch=34; ln=(1.6,1.0)
    KIND=dict(brimstone=('8a7410 c8ac18 f4dc34 fff080 fffbd0','a85c10 e89018 ffc040'),azure=('10245c 1c44a0 2c74d4 58a8f0 a8d8ff','0c1430 1c2850 34406c'),ember=('5c1408 98280c d44c14 f47c24 ffb058','1c0c0c 34181a 503030'))
    def __init__(s,kind):
        a,b=s.KIND[kind]; s.W=Mat(a,bias=.14,pat=lambda l,q,n:l+(noise(q*.5,1,7)-.5)*.14); s.E=Mat(b,bias=.05); s.K=Mat('161018 2c2430 4c4250')
    def build(s,p):
        q=dict(y=14,up=20,yaw_=0,dx=0,pitch=0,roll=0); q.update(p); n=N().at((q['dx'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=n.grp()
        n.ell((-1.6,0,0),(3.6,1.1,1.1),s.K,.3,g); n.ell((2.0,.4,0),(1.6,1.4,1.4),s.K,.3,g); n.ell((4.0,.9,0),(1.3,1.3,1.3),s.K)
        for z in(1,-1): n.chain([(4.4,1.8,.6*z),(7.0,5.0,2.2*z),(8.0,5.6,2.6*z)],[.35,.3,.55],s.K,.1)
        a=math.radians(q['up'])
        for z in(1,-1):
            v=A(0,math.sin(a),math.cos(a)*z); P=lambda x,r:A(x,0,.6*z)+v*r
            for pts,mt in(([(2.4,.4),(5.4,7),(6.6,12),(5.2,14.8),(2.2,15.2),(-.4,13),(-1.4,8),(-1.2,.4)],s.W),([(-1.4,.4),(-3.6,8.6),(-6.6,10.6),(-9.4,9),(-9.8,5.6),(-7.6,2.2),(-4,.4)],s.W)):
                Q=[P(x,r) for x,r in pts]; c=sum(Q)/len(Q); h=n.grp()
                for i in range(len(Q)): n.tri(c,Q[i],Q[(i+1)%len(Q)],.55,mt,.3,h)
                for i in range(1,len(Q)-2): n.cone(Q[i],Q[i+1],.55,.55,s.E,.1,h)
            n.ell(P(1.6,9.4),(1.1,1.1,1.1),s.E); n.ell(P(-4.6,6.4),(.9,.9,.9),s.E)
        return n
def fly_rows(s):
    D=s.D
    def flap(yaw,y=14): return [D(yaw,up=u,y=y+r) for u,r in((72,-1.6),(30,0),(-28,1.8),(14,.6))]
    return [('Flutters side',flap(SD),'4 3 4 3'),('Flutters down',flap(DN),'4 3 4 3'),('Flutters up',flap(UP),'4 3 4 3'),
     ('Dances about',[D(SD,up=64,y=18,pitch=24,dx=2),D(TQ,up=-20,y=12,pitch=-14,roll=18),D(DN,up=60,y=16,roll=-22),D(SD,up=-24,y=13,pitch=12,dx=-2)],'5 5 5 5'),
     ('Settles on a flower',[D(TQ,up=40,y=10,pitch=20),D(TQ,up=10,y=6,pitch=10)],'7 7'),
     ('Opens and closes at rest',[D(TQ,up=12,y=6),D(TQ,up=52,y=6),D(TQ,up=86,y=6)],'26 8 20'),
     ('Sleeps, wings shut',[D(SD,up=88,y=6),D(SD,up=85,y=6)],'60 60'),('Held in time',[D(TQ,post=held,up=20,y=14)],'hold')]
if __name__=='__main__':
    go('brock-badger','Brock Badger',Badger(),badger_rows,(70,66,80)); go('mountain-kite','Mountain Kite',Kite(),kite_rows,(138,56,20))
    for k,t,c in(('brimstone','Brimstone Butterfly',(160,124,12)),('azure','Azure Butterfly',(32,80,160)),('ember','Ember Butterfly',(168,60,16))): go(k+'-butterfly',t,Fly(k),fly_rows,c)
