"""Small furry neighbours: squirrel, hedgehog, marmot, otter."""
from wild import *
def brush(n,pts,r,m,tip=None,k=1.,nseg=9,share=.75):
    X=spline(pts,nseg); g=n.grp()
    for i in range(nseg): a,b=i/nseg,(i+1)/nseg; n.cone(X[i],X[i+1],r(a),r(b),tip if tip and b>share else m,k,g)
    return X
# ------------------------------------------------------------------ squirrel
class Squirrel(Crit):
    """rust-red squirrel with long ear tufts, a cream shirt front and a plume of a tail"""
    C='34100c 64200f 963818 c45c26 e6883c f8b868'; rad=(6.4,6.0,4.9,3.6); zoom=.80; cell=(88,72); gp=(44,12); fw,hw=2.6,4.0; hfoot=(6.6,1.35,1.2); ffoot=(2.4,1.2,1.0); thigh=(6.2,5.4,3.0); shn=(5.4,5.4); thn=(6.6,6.2); shr=(2.0,1.5,1.1); thr=(4,1.9,1.3); hk=1.05; kk=1.8
    stand=dict(sp=[(-9,8.2),(-2,10),(5,8.8)],hd=(11.5,14.5),FN=(8.5,0),FF=(6.5,0),HN=(-8,0),HF=(-6,0),hp=-6,tw=[(-14,9,0),(-20,16,0),(-19,25,0),(-25,30,0)])
    def __init__(s):
        s.F=fur(s.C,.08,gain=.92); s.W=fur('8a6a5c baa08c dcc8b0 f6ead4 fffdf2',.05,bias=.18); s.TF=Mat('200c0c 42180f 6e2a16 92421e'); s.mat=s.F.w(lambda l,q,n:(l+(noise(q*[.6,.6,.8],1,3)-.5)*.18,[((q[:,1]<-2.6+noise(q,.4,5)*1.2)&(np.abs(q[:,2])<3.9),s.W)])); s.leg=s.F; s.paw=s.F.w(bias=.02)
        s.T=Mat(s.C,gain=.95,pat=lambda l,q,n:l+(noise(q*.8,1,7)-.5)*.34)
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(4.9,4.4,4.2),s.F,1.2,g); h.cone((2.4,-.8,0),(5.6,-1.3,0),2.9,1.7,s.F,1.2,g); h.ell((3.6,-2.6,0),(2.8,1.6,2.6),s.W,.5,g); h.ell((7.2,-1.0+q.get('nose',0),0),(.8,.7,.8),DARK)
        e=q['ear']
        for z in(1,-1): a=A(-1.4,3.2,2.3*z); d=nrm(A(-.2-e,1-e*.5,.28*z)); h.chain([a,a+d*3,a+d*5.4],[1.7,1.4,.8],s.F,.4); h.chain([a+d*4,a+d*9.4+A(-.8,0,0)],[1.0,.35],s.TF,.3)
        eye2(h,(2.4,.9,3.6),(.5,.15,.85),q['eye'],w='fffdf0')
        if q.get('nutm'): h.ell((7.6,-2.6,0),(2.1,1.9,1.9),NUT)
    def tailf(s,sp,q):
        f=q['puff']; X=brush(sp.n,[sp.p(0,(-3,.1,0))]+[A(*t) if len(t)==3 else A(*t,0) for t in q['tw']],lambda t:1.4+(3.9+f)*math.sin(math.pi*min(1,t*.78+.05))**.8,s.T)
        if f: locks(sp.n,[(X[i],(-1,.35*(-1)**i,.3*(-1)**i),7+f,1.4) for i in range(3,9)],s.T,3)
    def extra(s,n,sp,h,q):
        if q.get('nut'): n.ell(A(*q['nut'],0),(2.0,2.3,2.0),NUT); n.ell(A(q['nut'][0],q['nut'][1]+1.7,0),(1.9,1.0,1.9),Mat('2a1a12 4e3420 7a5636'))
NUT=Mat('3a1c0c 6e3a16 a8642a d8964a f6cc88',gloss=.3)
SIT=dict(sp=[(-5.5,7),(-4,13),(-.5,18)],hd=(4.5,23.2),FN=(7.6,16,30),FF=(7.6,16,30),HN=(-3,0),HF=(-1.5,0),hp=-6,tw=[(-13,4,0),(-16.5,14,0),(-11.5,25,0),(-17,33,0)])
def squirrel_rows(s):
    D=s.D
    def scur(y): return [D(y,sp=[(-7,9),(0,12.5),(6,9)],hd=(12,13),FN=(9,0),FF=(11,1),HN=(-1,0),HF=(1,0),tw=[(-13,11),(-20,17),(-27,15),(-33,20)]),D(y,dy=1,sp=[(-10,11),(-2,11.5),(6,12)],hd=(13,16),FN=(15,4,-10),FF=(13,5,-10),HN=(-12,1,-50),HF=(-10,1,-50),tw=[(-16,12),(-23,13),(-30,18),(-36,15)]),D(y,dy=3,sp=[(-11,10.5),(-2,10.5),(7,10)],hd=(14.5,13),FN=(18,3),FF=(16,4),HN=(-18,5,-70),HF=(-16,6,-70),hp=-2,ear=.4,tw=[(-17,11),(-24,15),(-31,13),(-37,17)]),D(y,sp=[(-9,12.5),(-1,11),(6,8)],hd=(12.5,11),FN=(11,0),FF=(9,0),HN=(-8,6,-30),HF=(-6,7,-30),ear=.2,tw=[(-15,15),(-22,20),(-29,18),(-35,23)])]
    def climb(R,y): e=dict(R=R,yaw=0) ; f=lambda **k:D(0,cam=0,R=R,dy=y,sp=[(-8,7),(0,7.6),(7,7)],hd=(14,8.6),hp=8,**k); w=1 if R is CLIMB else 1; return [f(FN=(17,1,0,7),FF=(7,1,0,-7),HN=(-12,1,-10,7),HF=(-3,1,-10,-8),tw=[(-14,8,1),(-21,9,3),(-28,9,0),(-34,9,-3)]),f(FN=(7,1,0,7),FF=(17,1,0,-7),HN=(-3,1,-10,8),HF=(-12,1,-10,-7),tw=[(-14,8,-1),(-21,9,-3),(-28,9,0),(-34,9,3)])]
    fl=[(-14,9),(-20,17),(-22,26),(-30,28)]
    return [('Stand down',[D(DN),D(DN,nose=.6,tw=[(-14,9,0),(-21,15,0),(-21,24,0),(-28,27,0)])],'30 8'),('Stand side',[D(SD),D(SD,nose=.6),D(SD,tw=[(-14,9,0),(-21,15,0),(-21,24,0),(-28,27,0)])],'26 6 10'),('Stand up',[D(UP),D(UP,tw=[(-14,9,0),(-21,15,0),(-21,24,2),(-28,27,3)])],'30 10'),
     ('Scurries down',scur(DN),'4 4 5 4'),('Scurries side',scur(SD),'4 4 5 4'),('Scurries up',scur(UP),'4 4 5 4'),
     ('Climbs up a trunk',climb(CLIMB,36),'5 5'),('Climbs down head first',climb(DOWN,20),'6 6'),
     ('Nibbles a nut',[D(TQ,**dict(SIT,nut=(9.5,18.5))),D(TQ,**dict(SIT,nut=(9.8,20),hp=-20,FN=(8,17.5,40),FF=(8,17.5,40),eye='half')),D(TQ,**dict(SIT,nut=(9.6,19.6),hp=-14,nose=.6,FN=(8,17,40),FF=(8,17,40)))],'16 6 6'),
     ('Notices you',[D(TQ,**dict(SIT,eye='wide',hy=24,FN=(5,14,-60),FF=(5,14,-60),ear=-.1))],'34'),
     ('Flicks its tail and scolds',[D(TQ,eye='wide',puff=1.2,tw=fl,hp=6,jaw=1),D(TQ,eye='wide',puff=1.2,tw=[(-14,9),(-22,14),(-29,20),(-33,28)],hp=0,sp=[(-9,8.8),(-2,11),(5,10)],hd=(11.5,16)),D(TQ,eye='wide',puff=1.2,tw=[(-13,10),(-17,19),(-15,28),(-21,34)],hp=6)],'5 5 5'),
     ('Leaps',[D(SD,sp=[(-7,7.5),(-1,11),(5,8)],hd=(11,11.5),FN=(8,0),FF=(6,0),HN=(-3,0),HF=(-1,0),tw=[(-12,6),(-19,6),(-25,10),(-31,9)],eye='wide'),D(SD,dy=13,rot=16,sp=[(-10,10),(-1,10.5),(8,10)],hd=(15,14),FN=(20,8,20),FF=(18,11,20),HN=(-18,2,-60),HF=(-16,4,-60),tw=[(-16,11),(-24,11),(-32,13),(-39,10)],eye='wide',ear=.3),D(SD,dy=5,rot=-18,sp=[(-10,12),(-1,11.5),(7,9)],hd=(14,11.5),FN=(17,1,-20),FF=(15,2,-20),HN=(-8,6,-10),HF=(-6,7,-10),tw=[(-15,17),(-20,25),(-27,28),(-32,35)],eye='wide',ear=.3)],'7 12 8'),
     ('Buries a nut',[D(SD,sp=[(-9,10),(-2,10.5),(5,6.8)],hd=(11.5,6.6),hp=-44,nutm=1,FN=(11,0,-20),FF=(9,0,-20)),D(SD,sp=[(-9,10),(-2,10.5),(5,7.4)],hd=(10.5,9),hp=-36,FN=(14,1,-30),FF=(8,0)),D(SD,sp=[(-9,10),(-2,10.5),(5,7.4)],hd=(10.5,9),hp=-36,FN=(9,0),FF=(14,1,-30))],'12 5 5'),
     ('Washes its face',[D(TQ,**dict(SIT,FN=(8.4,21,70),FF=(8.4,21,70),hp=-18,eye='shut')),D(TQ,**dict(SIT,FN=(7,25,90),FF=(8.4,22,70),hp=-24,eye='shut'))],'6 6'),
     ('Sleep in its tail',[D(TQ,sp=[(-7,6),(-1,8.4),(6,6)],hd=(10,5.6),hp=-20,eye='shut',FN=(9,0),FF=(8,0),HN=(-5,0),HF=(-3,0),ear=.95,tw=[(-14,4,6),(-7,3.4,12),(4,4,12.5),(12,7,9)]),D(TQ,sp=[(-7,6.4),(-1,9),(6,6.2)],hd=(10,5.6),hp=-20,eye='shut',FN=(9,0),FF=(8,0),HN=(-5,0),HF=(-3,0),ear=.95,tw=[(-14,4.2,6),(-7,3.8,12),(4,4.6,12.5),(12,7.6,9)])],'46 46'),
     ('Held in time',[D(SD,post=held,dy=13,rot=16,sp=[(-10,10),(-1,10.5),(8,10)],hd=(15,14),FN=(20,8,20),FF=(18,11,20),HN=(-18,2,-60),HF=(-16,4,-60),tw=[(-16,11),(-24,11),(-32,13),(-39,10)],eye='wide',ear=.3)],'hold')]
# ------------------------------------------------------------------ hedgehog
class Hedgehog(Crit):
    """round hedgehog in a coat of cream-tipped spines, with a pale worried face"""
    rad=(8.4,10,8.6,4.6); zoom=.66; cell=(72,56); gp=(36,12); fw,hw=3.6,4.6; hfoot=(4.6,1.4,1.2); ffoot=(3.0,1.3,1.1); thigh=(4.5,4,2.8); shn=(4.4,4.4); thn=(4.6,4.6); shr=(1.9,1.5,1.2); thr=(2.8,1.7,1.3); hk=1.34; kk=1.0
    stand=dict(sp=[(-9,9),(-1,10.5),(7,9.6)],hd=(15.4,8.4),FN=(8.5,0),FF=(6.5,0),HN=(-7,0),HF=(-5,0),hp=-4)
    def __init__(s):
        s.B=fur('5a4238 966f54 c8a27c ead0a8 fcf0d4',.06,bias=.12); s.K=Mat('1c1214 32221f 4e382e 6c5040 8c6c54'); s.TIP=Mat('8c7660 c0a682 e6d2a8 fbf0cc',bias=.12); s.mat=s.K.w(lambda l,q,n:(l,[(q[:,1]<-3.4,s.B)])); s.leg=s.B.w(bias=-.12); s.paw=Mat('2c1c1a 543a32 805e4e a8846c')
        r=np.random.default_rng(5); s.jit=r.uniform(-1,1,(400,3))
    def head(s,h,q):
        if q.get('ball',0)>=1: return
        g=h.grp(); h.ell((-1,0,0),(4.6,4.3,4.2),s.B,1.2,g); h.cone((1.4,-.6,0),(7.0,-1.4+q.get('nose',0),0),3.0,1.2,s.B,1.4,g); h.ell((8.0,-1.4+q.get('nose',0),0),(1.25,1.1,1.2),DARK)
        for z in(1,-1): h.ell((-2.0,2.8,3.4*z),(1.0,1.6,1.4),s.K.w(bias=.15),.3)
        eye2(h,(2.2,.7,3.0),(.6,.15,.8),q['eye'])
    def extra(s,n,sp,h,q):
        up=q.get('bristle',0); b=q.get('ball',0); i=0; r,k=8,9
        if b>=1:
            c=A(q['spc'][0],q['spc'][1],0); R=q.get('br',10.5); g=n.grp(); a0=math.radians(q.get('spin',0))
            for j in range(9):
                t=math.pi*(j+.5)/9; m=max(1,int(round(15*math.sin(t))))
                for w in range(m): f=2*math.pi*w/m+j*.4; d=A(math.cos(f)*math.sin(t),math.sin(f)*math.sin(t),math.cos(t)); d=rz(q.get('spin',0))@d; o=c+d*(R-2); e=nrm(d+rz(90)@A(d[0],d[1],0)*.35+s.jit[i%400]*.12); i+=1; n.cone(o,o+e*4.2,1.1,.75,s.K); n.cone(o+e*3.6,o+e*6.8,.75,.3,s.TIP)
            return
        c0=sp.P(0,(0,0,0)) if hasattr(sp,'P') else A(*sp.at(0).P((0,0,0))); R0=s.rad[0]
        for c in range(26):
            t=c*2.4; v=math.sqrt((c+.5)/26); d=nrm(A(-math.sqrt(max(0,1-v*v*.94)),v*math.sin(t)*.97+.16,v*math.cos(t)*.97)); 
            if d[1]<-.62: continue
            o=c0+d*R0*.94; e=nrm(d+A(-.3,.25,0)+s.jit[300+c]*.16); n.cone(o,o+e*3.4,1.15,.85,s.K); n.cone(o+e*3,o+e*5.4,.8,.3,s.TIP)
        for a in range(r):
            u=.02+a/(r-1)*.76; w=5 if a in(0,) else 7
            for c in range(w):
                th=math.radians(-86+172*(c+(a%2)*.5)/(w-.5)) if w>1 else 0
                f=sp.at(u); d=A(0,math.cos(th),math.sin(th)); ry_,rz_=sp.Ra[int(round(u*sp.m))][0],sp.Ra[int(round(u*sp.m))][1]; o=d*A(0,ry_,rz_)*.99; e=nrm(d*(.95+up)+A(-.95+up*.7+(a>5)*.5*up,0,0)+s.jit[i%400]*.16); i+=1; L=5.4 if a<r-1 else 4.4
                f.cone(o,o+e*L*.62,1.15,.85,s.K); f.cone(o+e*L*.55,o+e*L*1.08,.8,.3,s.TIP)
def hedgehog_rows(s):
    D=s.D
    def tod(y): return [D(y,FN=(11,0),FF=(4,1),HN=(-9,0),HF=(-2,1.5),dy=0),D(y,FN=(8,0),FF=(8,1.8),HN=(-6,1.6),HF=(-6,0),dy=.8,nose=.5),D(y,FN=(4,1),FF=(11,0),HN=(-2,1.5),HF=(-9,0),dy=0),D(y,FN=(8,1.8),FF=(8,0),HN=(-6,0),HF=(-6,1.6),dy=.8,nose=.5)]
    ball=lambda y=10.6,sp=0,**k:dict(dict(ball=1,spc=(0,y),spin=sp,sp=[(-3,y-1),(0,y+1),(3,y)],hd=(3,y-1),rad=(8,8.5,8,7)),**k)
    B=lambda y=10.6,spin=0,**k:D(TQ,ball=1,spc=(0,y),spin=spin,sp=[(-3,y-1),(0,y),(3,y-1)],hd=(4,y-1),rad=(7.4,8.4,8,7),FN=None,FF=None,HN=None,HF=None,**k)
    return [('Stand down',[D(DN),D(DN,nose=.9)],'30 8'),('Stand side',[D(SD),D(SD,nose=.9)],'30 8'),('Stand up',[D(UP),D(UP,dy=-.4)],'34 10'),
     ('Toddles down',tod(DN),'7 7 7 7'),('Toddles side',tod(SD),'7 7 7 7'),('Toddles up',tod(UP),'7 7 7 7'),
     ('Sniffs',[D(SD,hd=(15,5.6),hp=-22,nose=.3),D(SD,hd=(15.4,5.4),hp=-14,nose=-.6),D(SD,hd=(15,13),hp=26,sp=[(-9,8.6),(-1,10.8),(7,11)])],'9 9 24'),
     ('Freezes and bristles',[D(TQ,bristle=.55,eye='wide',sp=[(-9,8),(-1,9.6),(6.6,8.4)],hd=(12.6,6.8))],'30'),
     ('Curls up',[D(TQ,bristle=.7,eye='wide',sp=[(-7,8),(0,11),(6,8.6)],hd=(9.4,8.8),hp=-30),D(TQ,bristle=.8,eye='shut',sp=[(-5,8),(0,11.4),(5,8.4)],hd=(5.8,9.8),hp=-44,FN=None,FF=None),B()],'5 5 40'),
     ('Peeks out',[D(TQ,bristle=.8,eye='shut',sp=[(-5,8),(0,11.4),(5,8.4)],hd=(6.8,9.4),hp=-38,FN=None,FF=None),D(TQ,bristle=.6,eye='open',sp=[(-6,8),(0,11),(5.6,8.6)],hd=(11,5.8),hp=-26),D(TQ,bristle=.5,eye='open',sp=[(-6,8),(0,11),(5.6,8.6)],hd=(11,5.8),hp=-22,hy=26,nose=.8)],'10 26 14'),
     ('Rolls away',[B(10.6,0),B(10.6,-90),B(10.6,-180),B(10.6,-270)],'4 4 4 4'),
     ('Eats',[D(TQ,hd=(15,5),hp=-26,crumb=1),D(TQ,hd=(15,5.8),hp=-14,nose=.8)],'8 8'),
     ('Scratches',[D(SD,sp=[(-9,8),(-1,10.4),(7,10)],HN=(1,6,40),roll=6,eye='shut'),D(SD,sp=[(-9,8),(-1,10.4),(7,10)],HN=(2,9,50),roll=6,eye='shut')],'4 4'),
     ('Sleep',[B(10.2),B(10.6,3)],'46 46'),('Held in time',[B(10.6,-90,post=held)],'hold')]
# ------------------------------------------------------------------ marmot
class Marmot(Crit):
    """stout mountain marmot: honey and slate fur, a dark cap, two proud front teeth. The watchman of the high meadow"""
    rad=(10.5,11,8.8,6.0); zoom=.80; cell=(96,80); gp=(46,12); fw,hw=4.2,6.2; hfoot=(7.4,1.9,1.6); ffoot=(4.0,1.8,1.5); thigh=(8.6,7.6,4.4); shn=(7,6.6); thn=(8,7); shr=(3.2,2.4,1.9); thr=(5,2.8,2.0); hk=1.08; kk=2.6
    stand=dict(sp=[(-12,12.2),(-2,14.8),(8,12.8)],hd=(17.5,18.2),FN=(12.5,0),FF=(10,0),HN=(-11,0),HF=(-8,0),hp=-6,tw=[(-24,8),(-31,6),(-37,8)])
    def __init__(s):
        s.F=fur('2e1a16 5c3824 925f36 c48a48 e8b868 fbdda0',.10,gain=.92); s.G=fur('201a20 3e3438 66565a 8e7c78 b6a498',.09); s.K=fur('141014 2a2226 463a3a 665650',.06); s.CR=fur('7c6658 b09880 dcc8a4 f6ead0',.05,bias=.14)
        s.mat=s.F.w(lambda l,q,n:(l+(noise(q*[.4,.6,.8],1,3)-.5)*.22,[((q[:,1]>4.6+noise(q,.3,4)*3)&(q[:,0]<30),s.G)])); s.leg=s.F; s.paw=s.K
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(6.0,5.4,5.6),s.F,1.4,g); h.cone((2.4,-.8,0),(6.8,-1.4,0),4.1,2.9,s.F,1.6,g); h.ell((-.4,3.0,0),(4.8,3.0,4.6),s.K,.6,g); h.ell((5.6,-2.8,0),(3.4,2.2,3.4),s.CR,.7,g); h.ell((9.4,-.4,0),(1.3,1.1,1.5),DARK)
        for z in(1,-1): h.ell((-2.6,3.4,4.8*z),(1.4,2.0,1.4),s.G,.4)
        if q['jaw']: j=h.at((5.4,-4.0,0),rz(-q['jaw'])); j.ell((1.6,-.4,0),(2.6,1.3,2.3),s.CR,.4); h.ell((7.2,-4.2,0),(1.8,1.3,1.7),MOUTH)
        h.box((8.6,-4.0,0),(.5,1.3,1.0),.2,Mat('b0a080 e8dcc0 fffaec',bias=.3))
        eye2(h,(3.8,1.0,4.6),(.55,.15,.85),q['eye'])
        if q.get('sprig'): h.chain([(8.6,-4.0,1.4),(12,-2.6,2.2),(14.4,.4,2.6)],[.7,.6,.5],WEED.w(bias=.2),.2); [h.ell(c,(1.6,.9,1.5),WEED.w(bias=.3)) for c in((14.6,1.6,2.6),(12.8,-1.0,4.0),(13.6,-3.2,1.4))]
    def tailf(s,sp,q): X=brush(sp.n,[sp.p(0,(-6,.1,0))]+[A(*t) if len(t)==3 else A(*t,0) for t in q['tw']],lambda t:2.4+1.5*math.sin(math.pi*min(1,t*.9)),s.F,s.K,share=.7,nseg=7)
def marmot_rows(s):
    D=s.D; UPR=dict(sp=[(-6,11.5),(-5,21),(-2,30)],hd=(1.5,40),FN=(8,22,-70),FF=(7,22,-70),HN=(-5,0),HF=(-3,0),hp=4,tw=[(-16,4),(-24,3),(-30,5)])
    def wad(y): return [D(y,FN=(16,0),FF=(5,1,-20),HN=(-14,0),HF=(-3,2)),D(y,dy=1,FN=(11,0),FF=(11,3,-20),HN=(-9,2.4),HF=(-9,0),tw=[(-24,9),(-31,9),(-37,12)]),D(y,FN=(5,1,-20),FF=(16,0),HN=(-3,2),HF=(-14,0)),D(y,dy=1,FN=(11,3,-20),FF=(11,0),HN=(-9,0),HF=(-9,2.4),tw=[(-24,9),(-31,9),(-37,12)])]
    def gal(y): e=dict(eye='wide'); return [D(y,dy=3,sp=[(-13,13),(-2,13.4),(9,13.4)],hd=(19,17),FN=(22,4),FF=(19,5),HN=(-20,4,-60),HF=(-17,5,-60),tw=[(-25,14),(-32,15),(-38,18)],**e),D(y,sp=[(-12,15),(-2,14.4),(8,10.6)],hd=(18,13.6),FN=(14,0),FF=(11,0),HN=(-13,9,-40),HF=(-10,10,-40),tw=[(-24,18),(-31,21),(-37,24)],**e),D(y,dy=1,sp=[(-8,12),(1,16),(8,11.4)],hd=(17,15),FN=(4,2,-50),FF=(6,2,-50),HN=(6,2),HF=(8,3),tw=[(-20,10),(-27,9),(-33,11)],**e),D(y,sp=[(-10,10.6),(-1,14.4),(8,14.4)],hd=(18,19),FN=(14,7,-20),FF=(11,8,-20),HN=(-5,0),HF=(-3,0),tw=[(-22,8),(-29,9),(-35,8)],**e)]
    FL=dict(sp=[(-13,7),(-2,8),(9,7)],hd=(18.5,7.4),FN=(20,0,0,8),FF=(20,0,0,-8),HN=(-20,1.5,-8,8),HF=(-20,1.5,-8,-8),tw=[(-25,3),(-32,3),(-38,3)],hp=0)
    return [('Stand down',[D(DN),D(DN,sp=[(-12,11),(-2,13),(8,11)])],'36 14'),('Stand side',[D(SD),D(SD,tw=[(-24,10),(-31,11),(-37,15)])],'36 10'),('Stand up',[D(UP),D(UP,tw=[(-24,10),(-31,11),(-37,15)])],'36 10'),
     ('Waddles down',wad(DN),'7 7 7 7'),('Waddles side',wad(SD),'7 7 7 7'),('Waddles up',wad(UP),'7 7 7 7'),
     ('Gallops off down',gal(DN),'4 4 4 4'),('Gallops off side',gal(SD),'4 4 4 4'),('Gallops off up',gal(UP),'4 4 4 4'),
     ('Stands watch',[D(TQ,**UPR),D(TQ,**dict(UPR,hy=40)),D(TQ,**dict(UPR,hy=-34))],'40 30 30'),
     ('Whistles a warning',[D(TQ,**dict(UPR,hp=14,eye='wide',hy=16)),D(TQ,**dict(UPR,hp=24,jaw=26,eye='shut',sp=[(-6,11.5),(-6,21),(-3.6,30.6)],hd=(-.5,41),tw=[(-15,8),(-21,14),(-24,21)]))],'8 14'),
     ('Munches clover',[D(TQ,**dict(UPR,FN=(9,34,40),FF=(9,34,40),hp=-16,sprig=1)),D(TQ,**dict(UPR,FN=(9,34.6,40),FF=(9,34.6,40),hp=-20,jaw=6,eye='half',sprig=1))],'8 8'),
     ('Suns itself',[D(TQ,**dict(FL,eye='half')),D(TQ,**dict(FL,eye='shut',sp=[(-13,7.6),(-2,8.8),(9,7.4)]))],'44 44'),
     ('Two hands on hips',[D(60,**dict(UPR,FN=(0,20,-20,10),FF=(0,20,-20,-10),hp=-6)),D(60,**dict(UPR,FN=(0,20,-20,10),FF=(0,20,-20,-10),hp=-2,eye='half',sp=[(-6,11.5),(-5.6,21.6),(-2.6,30.8)],hd=(1,40.6)))],'30 20'),
     ('Dives into its hole',[D(SD,post=cut(s.gp),rot=-34,dy=2,sp=[(-13,15),(-2,14.4),(8,8.6)],hd=(16,5),hp=-30,FN=(17,-2),FF=(15,-2),HN=(-13,8,-40),HF=(-10,9,-40),tw=[(-24,20),(-31,23),(-37,27)]),D(SD,post=cut(s.gp),rot=-62,dy=-10,sp=[(-13,13),(-2,12.4),(8,10)],hd=(16,8),FN=(17,2),FF=(15,2),HN=(-22,8,-60),HF=(-19,9,-60),tw=[(-24,14),(-31,15),(-37,18)]),D(SD,post=cut(s.gp),rot=-78,dy=-26,sp=[(-13,13),(-2,12.4),(8,10)],hd=(16,8),FN=None,FF=None,HN=(-24,8,-60),HF=(-21,9,-60),tw=[(-24,14),(-31,13),(-37,16)])],'5 5 6'),
     ('Peeks out of its hole',[D(TQ,post=cut(s.gp),**dict(UPR,dy=-34,FN=None,FF=None)),D(TQ,post=cut(s.gp),**dict(UPR,dy=-25,FN=(9,26,0),FF=(9,26,0),hy=30,eye='wide'))],'12 30'),
     ('Sleep',[D(TQ,sp=[(-9,9),(0,12),(8,8)],hd=(12.5,6.6),hp=-34,eye='shut',FN=(12,0),FF=(10,0),HN=(-5,0),HF=(-3,0),tw=[(-17,4,7),(-9,3,13),(1,3,14)]),D(TQ,sp=[(-9,9.4),(0,12.8),(8,8.2)],hd=(12.5,6.6),hp=-34,eye='shut',FN=(12,0),FF=(10,0),HN=(-5,0),HF=(-3,0),tw=[(-17,4,7),(-9,3,13),(1,3,14)])],'46 46'),
     ('Held in time',[D(TQ,post=held,**dict(UPR,hp=24,jaw=26,eye='shut'))],'hold')]
# ------------------------------------------------------------------ otter
class Otter(Crit):
    """river otter, long as a scarf, wet chocolate fur, silver throat and whiskered muzzle"""
    rad=(6.4,7.2,6.8,5.0); zoom=.92; cell=(108,72); gp=(56,14); fw,hw=3.4,3.9; hfoot=(5.6,1.6,1.8); ffoot=(3.6,1.5,1.7); thigh=(5.6,4.8,3.0); shn=(5.2,5.0); thn=(5.6,5.2); shr=(2.6,2.1,1.7); thr=(3.4,2.2,1.7); hk=1.16; kk=1.8; spm=13
    stand=dict(sp=[(-15,10),(-3,12.8),(9,11.2)],hd=(18.5,17),FN=(12,0),FF=(9.5,0),HN=(-15,0),HF=(-12,0),hp=-4,tw=[(-26,6),(-35,3),(-44,3)])
    def __init__(s):
        s.F=Mat('180c0a 311a14 522f20 774a30 a06f48 d4a878',gloss=.34,gain=.74,pat=lambda l,q,n:l+(noise(q*[.35,.9,.9],1,3)-.5)*.2); s.S=fur('6a5a54 9c8a7e ccbaa6 ece0ca fffcf0',.05,bias=.12)
        s.mat=s.F.w(lambda l,q,n:(l+(noise(q*[.35,.9,.9],1,3)-.5)*.2,[((q[:,1]<-2.4+noise(q,.3,5)*1.2)&(q[:,0]>17),s.S),(q[:,1]<-4.6,s.S.w(bias=-.06))])); s.leg=s.F; s.paw=s.F.w(bias=-.06)
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(5.4,4.2,4.8),s.F,1.2,g); h.ell((4.4,-1.2,0),(3.4,2.6,3.6),s.S,1.2,g); h.ell((2.0,-2.6,0),(4.2,2.2,3.8),s.S,.8,g); h.ell((7.4,-.1,0),(1.3,1.0,1.6),DARK)
        for z in(1,-1): h.ell((-2.6,2.6,3.9*z),(1.0,1.4,1.1),s.F.w(bias=-.1),.3)
        if q['jaw']: j=h.at((4.4,-3.0,0),rz(-q['jaw'])); j.ell((1.8,-.3,0),(2.6,1.0,2.4),s.S,.3); h.ell((5.6,-3.2,0),(1.9,1.0,1.9),MOUTH)
        eye2(h,(3.0,1.2,3.7),(.6,.2,.8),q['eye'])
    def tailf(s,sp,q): X=brush(sp.n,[sp.p(0,(-2,.05,0))]+[A(*t) if len(t)==3 else A(*t,0) for t in q['tw']],lambda t:4.6*(1-t)**.8+.7,s.F,nseg=9)
    def extra(s,n,sp,h,q):
        if q.get('clam'): c=A(*q['clam']); n.ell(c,(2.9,1.7,2.6),Mat('4a4654 7c7688 b4acb8 e8e0dc',bias=.1)); n.ell(c+A(0,1.2,0),(2.5,1.0,2.2),Mat('6a6474 a29aa8 d8d0d4 fffaf4',bias=.1))
        if q.get('fish'): f=h.at((8.2,-2.2,0),ry(70)); f.cone((-4.4,0,0),(3.6,.2,0),2.0,1.0,SILV); f.tri((3.4,.2,0),(7.4,2.6,0),(7.4,-2.4,0),.4,SILV)
SILV=Mat('2c3a52 54708c 8cacc0 c8dce0 fbffff',gloss=.5,bias=.05)
def otter_rows(s):
    D=s.D
    def lope(y): return [D(y,sp=[(-10,9.6),(0,15),(9,9.4)],hd=(18,12.5),FN=(11,0),FF=(13,0),HN=(-5,0),HF=(-3,0),tw=[(-21,9),(-30,6),(-39,4)]),D(y,dy=1,sp=[(-14,12),(-2,13),(9,13)],hd=(18.5,17.5),FN=(16,5),FF=(14,6),HN=(-15,1,-40),HF=(-13,1,-40),tw=[(-25,11),(-34,9),(-43,11)]),D(y,dy=2,sp=[(-16,11),(-3,9.6),(10,11)],hd=(20,14.5),FN=(22,2),FF=(20,3),HN=(-22,4,-60),HF=(-20,5,-60),tw=[(-27,12),(-36,14),(-45,13)]),D(y,sp=[(-13,13),(-2,13),(9,9)],hd=(18.5,11),FN=(13,0),FF=(11,0),HN=(-11,5,-30),HF=(-9,6,-30),tw=[(-24,15),(-33,17),(-42,21)])]
    UPR=dict(sp=[(-7,8),(-6,19),(-3,30)],hd=(1,38),FN=(6,22,-60),FF=(5,23,-60),HN=(-6,0),HF=(-4,0),hp=0,tw=[(-16,3),(-25,2.4),(-34,3)])
    w=s.gp
    swim=lambda y,t,**k:D(y,post=cut(w,0),dy=-7.6,sp=[(-15,5.6),(-3,7.6),(9,7)],hd=(18.5,12.4),FN=(12,-3),FF=(9,-3),HN=(-16,-2),HF=(-13,-2),tw=[(-26,5+t,0),(-35,5-t,2*t),(-44,6+t,3*t)],**k)
    bk=lambda t,**k:D(TQ,post=cut(w,0),dy=-3.6,**dict(dict(up='back',R=rx(180)@rz(0),),**k))
    # floating on its back: the spine runs the same way, belly up
    fl=lambda t,**k:D(TQ,post=cut(w,0),**dict(dict(dy=3.4,roll=180,sp=[(-15,1),(-3,2),(9,1)],hd=(18.5,-1.6),hr=180,hp=8,FN=(9,-8.5,20,2),FF=(9,-8.5,20,-2),HN=(-20,-7,30),HF=(-20,-7,30),tw=[(-26,1,t*2),(-35,0,t*4),(-44,-1,t*3)]),**k))
    return [('Stand down',[D(DN),D(DN,hy=-20)],'36 20'),('Stand side',[D(SD),D(SD,tw=[(-26,7),(-35,6),(-44,9)])],'36 12'),('Stand up',[D(UP),D(UP,tw=[(-26,6,0),(-35,3,4),(-44,3,7)])],'36 12'),
     ('Lopes down',lope(DN),'5 5 6 5'),('Lopes side',lope(SD),'5 5 6 5'),('Lopes up',lope(UP),'5 5 6 5'),
     ('Notices you',[D(TQ,**dict(UPR,eye='wide',hy=20)),D(TQ,**dict(UPR,eye='open',hy=20,hr=12))],'30 20'),
     ('Slides on its belly',[D(SD,sp=[(-15,6.6),(-3,7),(9,7)],hd=(19,9.5),FN=(3,3,190),FF=(3,3,190),HN=(-23,3,-10),HF=(-23,3,-10),tw=[(-26,5),(-35,4),(-44,6)],eye='happy'),D(SD,rot=-14,dy=2,sp=[(-15,6.6),(-3,7),(9,7)],hd=(19,9.5),FN=(3,3,190),FF=(3,3,190),HN=(-23,3,-10),HF=(-23,3,-10),tw=[(-26,7),(-35,9),(-44,13)],eye='happy',jaw=10)],'10 10'),
     ('Shakes off water',[D(TQ,roll=12,hr=22,eye='shut',sp=[(-15,9,0),(-3,11.6,1.6),(9,10,-1.6)],tw=[(-26,6,4),(-35,3,8),(-44,3,6)]),D(TQ,roll=-12,hr=-22,eye='shut',sp=[(-15,9,0),(-3,11.6,-1.6),(9,10,1.6)],tw=[(-26,6,-4),(-35,3,-8),(-44,3,-6)])],'4 4'),
     ('Rolls in the grass',[D(TQ,dy=17,roll=150,FN=(12,-2,40),FF=(9,0,40),HN=(-14,-1,40),HF=(-11,2,40),eye='happy',hr=30),D(TQ,dy=17,roll=205,FN=(12,0,40),FF=(9,-2,40),HN=(-14,2,40),HF=(-11,-1,40),eye='happy',hr=-20,jaw=10)],'10 10'),
     ('Swims side',[swim(SD,1),swim(SD,-1),],'10 10'),('Swims down',[swim(DN,1),swim(DN,-1)],'10 10'),('Swims up',[swim(UP,1),swim(UP,-1)],'10 10'),
     ('Dives',[D(SD,post=cut(w),dy=-7,sp=[(-14,7),(-2,13),(9,8)],hd=(17,1),hp=-60,FN=(10,-4),FF=(8,-4),HN=(-16,-2),HF=(-13,-2),tw=[(-24,4),(-32,3),(-40,5)]),D(SD,post=cut(w),rot=-64,dy=-6,sp=[(-15,9),(-3,10),(9,9)],hd=(18,8),FN=None,FF=None,HN=(-22,6,-60),HF=(-20,7,-60),tw=[(-26,9),(-35,8),(-44,11)]),D(SD,post=cut(w),rot=-74,dy=-24,sp=[(-15,9),(-3,10),(9,9)],hd=(18,8),FN=None,FF=None,HN=None,HF=None,tw=[(-26,9),(-35,8),(-44,12)])],'6 6 7'),
     ('Floats on its back',[fl(1,eye='happy'),fl(-1,eye='happy',dy=2.8)],'26 26'),
     ('Cracks a clam',[fl(0,FN=(10,-14,60,2),FF=(10,-14,60,-2),clam=(12.5,-13.5,0)),fl(0,FN=(9,-9.5,10,2),FF=(9,-9.5,10,-2),clam=(11,-8.4,0),eye='shut')],'7 7'),
     ('Eats a fish',[D(TQ,**dict(UPR,FN=(8,33,60),FF=(8,33,60),fish=1,hp=-6)),D(TQ,**dict(UPR,FN=(8,33,60),FF=(8,33,60),fish=1,hp=-14,eye='half',jaw=6))],'9 9'),
     ('Sleep',[D(TQ,sp=[(-12,7.6,2),(-1,8.4,-3),(10,7,1)],hd=(15,6,8),hp=-14,hy=50,eye='shut',up='world',FN=(13,0,0,6),FF=(11,0),HN=(-10,0,0,8),HF=(-10,0),tw=[(-20,4,6),(-14,3.4,13),(-3,3,15)]),D(TQ,sp=[(-12,8,2),(-1,9,-3),(10,7.2,1)],hd=(15,6,8),hp=-14,hy=50,eye='shut',up='world',FN=(13,0,0,6),FF=(11,0),HN=(-10,0,0,8),HF=(-10,0),tw=[(-20,4,6),(-14,3.4,13),(-3,3,15)])],'46 46'),
     ('Held in time',[D(SD,post=held,dy=2,sp=[(-16,11),(-3,9.6),(10,11)],hd=(20,14.5),FN=(22,2),FF=(20,3),HN=(-22,4,-60),HF=(-20,5,-60),tw=[(-27,12),(-36,14),(-45,13)])],'hold')]
if __name__=='__main__':
    go('red-squirrel','Red Squirrel',Squirrel(),squirrel_rows,(176,72,28)); go('hedgehog','Hedgehog',Hedgehog(),hedgehog_rows,(120,84,56)); go('meadow-marmot','Meadow Marmot',Marmot(),marmot_rows,(140,104,56)); go('river-otter','River Otter',Otter(),otter_rows,(108,66,42))
