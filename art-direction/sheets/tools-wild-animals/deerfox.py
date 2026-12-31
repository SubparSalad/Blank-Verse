"""Deer (doe, buck, fawn) and fox. Built on the farm animals' shared body so they walk like the dog and the horse."""
from wild import *; from beasts import Beast,cone_ear; from quad import quad; import copy
class Wild(Beast):
    """Beast with a camera of its own (`cam`), eyes that face us in the down rows, shorter legs when lying, and painted stockings"""
    socks=None; lfl=lhl=None; bend=()
    def D(s,yaw=20,cam=12,post=None,**k):
        k=dict(k); lying=k.pop('lying',0)
        if 60<yaw<90: k['hy']=k.get('hy',0)+90-yaw; k['fr']=1
        def f():
            t=s
            if lying and s.lfl: t=copy.copy(s); t.fl,t.hl=s.lfl,s.lhl
            n=quad(t,k); t.paint(n.S); im=render(n,yaw=yaw,pitch=cam,size=s.cell,foot=s.gp,zoom=s.zoom,flip=False,line=s.ln); return post(im) if post else im
        return f
    def paint(s,S):
        """each leg is three bones: thigh, shin, foot. socks = (Mat, share of the shin where it starts)"""
        if not s.socks: return
        L=[i for i,m in enumerate(S.m) if m is s.LEGM and S.p[i][0]==0]
        for j,i in enumerate(L):
            if j%3==2: S.m[i]=s.socks[0]
            elif j%3==1:
                a,b=np.array(S.p[i][3:6]),np.array(S.p[i][6:9]); d=(b-a)/np.dot(b-a,b-a); base=s.LEGM
                S.m[i]=base.w(lambda l,q,n,a=a,d=d:(l,[(((q-a)@d)>s.socks[1]+(noise(q,.7,3)-.5)*.3,s.socks[0])]))
    def lie(s,**k): return dict(s.st,**dict(dict(lying=1,dy=-s.low,FN=(3,0,-70),FF=(6,0,-66),HN=(9,0,40),HF=(12,0,40)),**k))
def eyeq(h,pos,out,kind,**k): eye2(h,pos,out,{'angry':'half'}.get(kind,kind),**k)
# ------------------------------------------------------------------ deer
class Doe(Wild):
    """leaf-brown deer with cream freckles in rows, a dark line down the back and a tail that is white underneath"""
    C='33160f 5e2c1a 8f4a28 bd7040 dd9a62 f3c896'; HI=fur(C,.06,gain=.94); CRM=fur('86685a b89c84 dcc6a8 f2e4ca fffbec',.05,bias=.16); DK=fur('1c100e 38211a 5a3828 7e5640',.06); HOOF=Mat('120d10 2a2024 4a3a38 6c5a52'); NOSE=Mat('140e12 2c2228 5a4c50',gloss=.3); INN='8a5448 c48c78 ecc4a8'
    spots=1.; buck=0; young=0
    H=43; HH=44; LEN=15.5; rch=(9.2,9.8,6.6); rhip=(8.8,8.8,6.6); waist=6.6; neck=(17,6.2,3.9); fl=(14.5,16,5.5); hl=(15,15.5,12); rf=(3.0,1.7,1.15,1.35); rh=(5.6,2.4,1.25,1.35); sw=3.8; hw=3.9; lfl=(8.5,8.5,5.5); lhl=(9.5,10,11); tail=[(0,1,0),(-3,0,0),(-5,-4.5,0)]; tr=(2,1)
    zoom=1.; cell=(128,112); gp=(56,14); low=27.5; st=dict(neck=62,hp=-16); graze=(-46,-56); up=11; runtail=0; nap=dict(neck=-4,hp=-30,hy=0,eye='shut',ear=.4); ln=(3.0,1.6); hk=1.12
    def __init__(s):
        def p(l,q,n):
            x,y,z=q[:,0],q[:,1],np.abs(q[:,2]); bel=(y<-5.4+noise(q,.3,5)*1.6)&(n[:,1]<.1); ridge=(y>7.0)&(n[:,1]>.75); L=[(bel,s.CRM),(ridge,s.DK)]
            if s.spots:
                r=np.zeros(len(q),bool)
                for row,(h0,off) in enumerate(((6.0,0),(3.0,2.2),(-.2,.8))): u=(x+off)/4.4; c=np.abs(u-np.round(u))*4.4; r|=(np.hypot(c,(y-h0)*1.05)<1.02*s.spots)&(x<9)&(n[:,1]<.86)
                L.append((r,s.CRM))
            return l+(noise(q*[.4,.6,.7],1,3)-.5)*.14,L
        s.COAT=Mat(s.C,pat=p,gain=.88,bias=-.01); s.LEGM=Mat(s.C,gain=.92); s.PAW=s.HOOF; s.HI=s.HI.w(gain=.92,bias=.05); s.socks=(Mat(s.C,gain=.8,bias=-.03),.45)
    def foot(s,n,p,f,g,q,front):
        for z in(.8,-.8): n.cone(p+A(-.2,2.6,z),p+A(1.4,.8,z*1.2),1.25,1.1,s.HOOF,.3)
    def head(s,H,q):
        h=SN(H.S,H.o,H.R,s.hk); h.front=q['hy']>=8 and q.get('fr',0); g=h.grp(); h.ell((0,.4,0),(4.9,4.6,4.1),s.HI,1.3,g); h.cone((2.5,-.6,0),(9.4,-2.6,0),3.2,2.0,s.HI,1.8,g); h.ell((9.6,-3.2,0),(2.0,1.6,1.8),s.CRM,.7,g); h.ell((11.2,-2.0,0),(1.1,1.1,1.3),s.NOSE,.3); h.ell((2.2,-3.0,0),(3.0,1.8,2.6),s.CRM,.6,g); h.ell((2.6,3.8,0),(2.4,1.2,2.0),s.DK,.5,g)
        if q['jaw']>5: j=h.at((5.4,-3.4,0),rz(-q['jaw'])); j.cone((0,0,0),(3.8,-.6,0),1.5,1.1,s.CRM,.4)
        e=q['ear']
        for z in(1,-1): ez=q.get('earz',(e,e))[0 if z>0 else 1]; d=(-.45-ez*.9,.62-ez*.5,.85*z*(1-.35*ez)); ear(h,(-1.6,2.9,2.8*z),d,9.5,2.5,s.HI,Mat(s.INN,bias=.18),side=z)
        eye2(h,(3.0,1.2,3.4),(.5,.15,.85),{'angry':'open'}.get(q['eye'],q['eye']))
        if s.buck: s.antlers(h,q)
    def antlers(s,h,q):
        M=Mat('3a2a22 6a4e3a 9c7a58 cbaa80 f0dcb4',pat=lambda l,q,n:l+(noise(q,.6,2)-.5)*.2)
        for z in(1,-1):
            b=[(-1.2,4.2,1.9*z),(-4.6,10,4.6*z),(-5.8,17,6.8*z),(-1.6,23.5,7.4*z)]; g=h.grp(); h.curve(b,1.45,.55,M,10,.5,g); sp=spline(b,10); h.ell(b[0],(1.9,1.4,1.9),M,.4,g)
            for i,d in((2,(5.6,3.0,1.0*z)),(6,(5.2,4.2,.5*z)),(8,(-3.6,4.4,1.4*z))): a=sp[i]; h.curve([a,a+A(*d)*.6+A(0,-.4,0),a+A(*d)+A(0,.8,0)],.95,.3,M,4,.4,g)
    def coat(s,B,q):
        if s.buck:
            a,b=q['nb'],q['hd']; L=[]
            for z in(1,-1):
                for i in range(5): t=i/4; c=a*(1-t*.8)+b*t*.8; L.append(((c[0]+.5,c[1]-3,z*3.4),(-.25,-1,.14*z),6.5,1.9))
            locks(B,L,s.DK.w(bias=.05),6)
        a,b=q['nb'],q['hd']; ax=nrm(b-a); f=nrm(np.cross(ax,A(0,0,1))); c=a*.45+b*.55; B.chain([a*.75+b*.25+f*3.6,c+f*2.6,a*.12+b*.88+f*2.0],[2.2,2.0,1.6],s.CRM,.6)
    def tailf(s,n,q):
        T=q['T']; f=q.get('flag',0); d=nrm(T[-1]-T[0]); 
        if f: d=nrm(A(-.55,1,0)); e=T[0]+d*8.5; g=n.grp(); n.chain([T[0],T[0]+d*4.5,e],[2.2,3.2,1.4],s.CRM,.6,g); n.chain([T[0]+A(.8,.6,0),T[0]+d*7+A(1.4,.4,0)],[1.2,.9],s.DK,.3); n.ell(T[0]+A(-1.2,-1.6,0),(2.6,3.8,4.2),s.CRM,.6)
        else: g=n.grp(); n.chain([T[0],T[0]+d*4,T[0]+d*8],[1.9,2.1,.8],s.DK,.6,g); n.chain([T[0]+A(-.2,-1,0),T[0]+d*7+A(.9,0,0)],[1.7,1.0],s.CRM,.3)
class Buck(Doe):
    """the same deer with short three-point antlers and a dark ruff"""
    buck=1; C='2a120e 50261a 7e4228 a8643c cc8c5a e8bc8a'; H=46; HH=46; LEN=16.5; rch=(10,10.8,7.4); neck=(17,7.4,4.6); cell=(136,132); gp=(60,14); spots=.9; HI=fur(C,.06,gain=.94); low=29
class Fawn(Doe):
    """this year's fawn: all legs and ears"""
    young=1; spots=1.25; C='3c1a10 6c341c a05830 cc8048 e8aa70 f8d4a2'; HI=fur(C,.06,gain=.94); H=30; HH=30.5; LEN=9.6; rch=(6.2,6.4,4.8); rhip=(6.0,6.0,4.8); waist=4.8; neck=(9.5,4.2,3.2); fl=(10,11,4); hl=(10,10.6,8.6); rf=(2.2,1.35,1.05,1.2); rh=(3.9,1.75,1.1,1.2); lfl=(6,6,4); lhl=(6.5,7,7.6); sw=2.9; hw=2.9; tail=[(0,1,0),(-2,0,0),(-3,-3,0)]; low=19.5; cell=(96,84); gp=(42,12); up=9; hk=.98
def deer_rows(s):
    S=s.st; n,hp=S['neck'],S['hp']; D=s.D; R=[]; g=s.graze; yg=s.young
    def fr(F): return F
    run=lambda y:[s.D(y,**dict(S,flag=1,ear=.75,eye='wide',**p)) for p in(dict(pitch=9,dy=5,FN=(11,14,55),FF=(14,16,45),HN=(-12,2,30),HF=(-9,0,24),neck=n-10,hp=hp+6),dict(pitch=2,dy=11,FN=(16,13,30),FF=(20,16,10),HN=(-17,12,60),HF=(-14,13,52),neck=n-16,hp=hp+8,arch=-1.5),dict(pitch=-9,dy=2,FN=(5,0,-8),FF=(9,2,-14),HN=(-13,18,85),HF=(-15,20,88),neck=n-4,hp=hp+4),dict(pitch=-3,dy=-2,FN=(-9,3,50),FF=(-5,1,36),HN=(7,6,20),HF=(11,5,10),neck=n-8,hp=hp+4,arch=3,hip=4))]
    R+=[('Stand down',[D(80,**S,fr=1),D(80,**dict(S,earz=(.7,0)),fr=1)],'46 10'),('Stand side',[D(18,**S),D(18,**dict(S,earz=(.7,.1))),D(18,**dict(S,neck=n-2,dy=-.6))],'46 10 30'),('Stand up',[D(-102,**S),D(-102,**dict(S,earz=(.1,.6),tk=1))],'46 10')]
    R+=[('Walk down',[*s.walk(78,fr=1)],'9 9 9 9'),('Walk side',s.walk(16),'9 9 9 9'),('Walk up',s.walk(-102),'9 9 9 9')]
    R+=[('Bounds away down',run(78),'5 8 5 5'),('Bounds away side',run(16),'5 8 5 5'),('Bounds away up',run(-102),'5 8 5 5')]
    R+=[('Grazes',[D(20,**dict(S,neck=g[0],hp=g[1],nlen=1.5 if not yg else 1.75,FN=(6,0,-6),FF=(-3,0),pitch=-7,dy=-1.5)),D(20,**dict(S,neck=g[0]-3,hp=g[1]+7,nlen=1.45 if not yg else 1.7,FN=(6,0,-6),FF=(-3,0),pitch=-7,dy=-1.5,jaw=10,earz=(.6,0))),D(20,**dict(S,neck=8,hp=-20,FN=(6,0,-6),FF=(-3,0),pitch=-3,dy=-1,jaw=8))],'20 12 24')]
    R+=[('Notices you',[D(24,**dict(S,neck=n+10,hp=hp+6,ear=-.25,eye='wide',nlen=1.08,hy=30)),D(24,**dict(S,neck=n+10,hp=hp+6,ear=-.25,eye='wide',nlen=1.08,hy=30,FN=(4,8,58),dy=.4))],'40 10')]
    R+=[('Stamps',[D(20,**dict(S,neck=n+6,hp=hp-2,ear=-.1,FN=(5,11,62),dy=.5)),D(20,**dict(S,neck=n-2,hp=hp-8,ear=.2,FN=(5,0,-10),dy=-1))],'10 14')]
    R+=[('Turns and leaps',[D(20,**dict(S,dy=-7,pitch=-2,FN=(5,0),FF=(2,0),HN=(5,0,14),HF=(8,0,14),neck=n-16,hp=hp+4,ear=.6,eye='wide',hy=-24,flag=1)),D(10,**dict(S,dy=8,pitch=20,FN=(8,20,75),FF=(12,24,65),HN=(-9,0,34),HF=(-6,0,30),neck=n-4,hp=hp+14,ear=.6,eye='wide',flag=1)),run(12)[1]],'7 6 10')]
    if s.buck: R+=[('Rubs its antlers',[D(18,**dict(S,neck=30,hp=-52,hr=12,dy=-1)),D(18,**dict(S,neck=36,hp=-44,hr=-14,dy=0))],'12 12')]
    elif yg: R+=[('Skips about',[D(24,**dict(S,dy=10,pitch=12,FN=(4,16,70),FF=(8,18,60),HN=(-7,8,40),HF=(-3,10,30),neck=n+6,hp=hp+14,ear=.2,roll=8,flag=1)),D(24,**dict(S,dy=6,pitch=-20,FN=(3,0,0),FF=(7,2,-8),HN=(-13,18,70),HF=(-10,20,66),neck=n+10,hp=hp+12,ear=.5,flag=1))],'8 8'),('Wobbles',[D(20,**dict(S,wide=.7,dy=-3,FN=(6,0,-8),FF=(-4,0),HN=(-6,0),HF=(6,0),neck=n-14,ear=.5,roll=5)),D(20,**dict(S,wide=.7,dy=-4,FN=(6,0,-8),FF=(-4,0),HN=(-6,0),HF=(6,0),neck=n-20,ear=.6,roll=-5))],'14 14')]
    else: R+=[('Nuzzles its fawn',[D(20,**dict(S,neck=-2,hp=-22,nlen=1.1,hy=10,eye='half',earz=(.3,.3),dy=-1)),D(20,**dict(S,neck=-6,hp=-14,nlen=1.14,hy=16,eye='shut',earz=(.6,.4),dy=-1))],'18 18'),('Flicks off a fly',[D(20,**dict(S,neck=n-4,hy=-20,hr=10,earz=(.9,.1),tail=-40,twist=8)),D(20,**dict(S,neck=n-2,hy=14,hr=-8,earz=(.1,.9),tail=30,twist=-6))],'5 5')]
    R+=[('Drinks',[D(20,**dict(S,neck=g[0]-2,hp=g[1]+18,nlen=1.5 if not yg else 1.75,FN=(9,0,-12),FF=(-5,0),pitch=-9,dy=-3,wide=.3)),D(20,**dict(S,neck=g[0]-3,hp=g[1]+14,nlen=1.52 if not yg else 1.78,FN=(9,0,-12),FF=(-5,0),pitch=-9,dy=-3,wide=.3,earz=(.6,.1)))],'16 10')]
    R+=[('Lie down',[D(26,**s.lie(neck=n)),D(26,**s.lie(neck=n,earz=(.7,0),jaw=8,dy=-s.low-.5))],'40 14'),('Sleep',[D(26,**s.lie(**s.nap)),D(26,**s.lie(**dict(s.nap,dy=-s.low-.8,neck=s.nap['neck']-3)))],'44 44')]
    R+=[('Held in time',[D(16,post=held,**dict(S,flag=1,ear=.75,eye='wide',pitch=2,dy=11,FN=(16,13,30),FF=(20,16,10),HN=(-17,12,60),HF=(-14,13,52),neck=n-16,hp=hp+8,arch=-1.5))],'hold')]
    return R
# ------------------------------------------------------------------ fox
class Fox(Wild):
    """bracken fox: hot orange, cream bib, soot stockings, a brush as long as its body with a cream tip"""
    C='4a160a 862a0e c04a14 e8741e fa9e3c ffcf7a'; OR=fur(C,.07,gain=.95); CRM=fur('86685e b8a08e dccab2 f4e8d2 fffdf0',.05,bias=.16); SOOT=fur('120c0e 281a1c 42302e 64504a',.06); NOSE=Mat('100c10 281f26 5a4c54',gloss=.3)
    H=24; HH=24.5; LEN=11.8; rch=(6.8,7.0,5.2); rhip=(6.0,6.2,5.0); waist=4.9; lfl=(6,6,3.6); lhl=(6.5,6.5,6); neck=(8.5,5.4,4.2); fl=(8.5,9,3.6); hl=(9,8.6,6.6); rf=(2.5,1.8,1.4,1.4); rh=(4.2,2.2,1.5,1.4); sw=3.2; hw=3.2; paw=(2.7,1.6,2.0)
    tail=[(0,0,0),(-6,-3.4,0),(-13,-8,0),(-21,-9.4,0)]; tr=(2,4); zoom=1.02; cell=(120,92); gp=(64,14); low=11.8; sitp=44; sitd=1.2; up=10; st=dict(neck=46,hp=-12,dy=1.6,FN=(-1.5,0),FF=(-5,0),HN=(-5,0),HF=(0,0)); graze=(-30,-46); runtail=-30; nap=dict(neck=-24,hp=-8,hy=40,eye='shut',ear=.3); hk=1.12; ln=(3.0,1.6)
    def __init__(s):
        s.COAT=Mat(s.C,gain=.9,bias=-.02,pat=lambda l,q,n:(l+(noise(q*[.4,.7,.8],1,3)-.5)*.16,[((q[:,1]<-4.0+noise(q,.3,5)*1.8)|((q[:,0]>9)&(q[:,1]<.5)),s.CRM)])); s.LEGM=Mat(s.C,gain=.9); s.PAW=s.SOOT; s.socks=(s.SOOT,.10)
    def head(s,H,q):
        h=SN(H.S,H.o,H.R,s.hk); h.front=q.get('fr',0) and q['hy']>=8; g=h.grp(); h.ell((0,.6,0),(4.8,4.3,4.7),s.OR,1.2,g); h.cone((2.2,-.5,0),(9.2,-1.7,0),2.9,1.25,s.OR,1.6,g); h.ell((10.3,-1.3,0),(1.1,1.0,1.1),s.NOSE,.2)
        for z in(1,-1): h.ell((1.6,-2.2,2.8*z),(3.2,2.0,2.0),s.CRM,.6,g); h.chain([(.4,-2.0,3.6*z),(-3.4,-3.2,5.6*z)],[1.9,.4],s.CRM,.5,g)
        h.cone((3,-2.0,0),(8.6,-2.6,0),1.9,1.0,s.CRM,.6,g)
        if q.get('mouse'): h.ell((8.6,-4.6,0),(1.7,1.3,1.5),Mat('3a2a2a 6a4e48 9a7a6c c8a894')); h.chain([(7.6,-5.2,.4),(6.4,-8.4,.8),(7.4,-10.6,1)],[.5,.45,.4],Mat('8a4a44 c88478'),.2)
        if q['jaw']>5: j=h.at((3.6,-2.6,0),rz(-q['jaw'])); j.cone((0,0,0),(4.6,-.3,0),1.4,.8,s.CRM,.3); j.cone((.6,.9,0),(4.2,.6,0),1.1,.6,MOUTH)
        e=q['ear']; E=q.get('earz') or (e,e)
        for z in(1,-1):
            e=E[0 if z>0 else 1]; a=A(-1.2,3.2,2.9*z); d=nrm(A(-.2-e*1.1,1-e*.7,.38*z)); g2=h.grp(); h.chain([a,a+d*4.4,a+d*8.2],[2.5,1.9,.3],s.OR,.4,g2); h.chain([a+d*5.6,a+d*8.4],[1.7,.3],s.SOOT,.2); f=nrm(A(.9,.1,.5*z)); h.chain([a+f*1.5+d*1.2,a+f*1.1+d*5],[1.3,.3],s.CRM,.2)
        k=q['eye']; eye2(h,(3.4,1.1,3.2),(.6,.15,.75),{'angry':'half'}.get(k,k),lid='862a0e')
    def coat(s,B,q): locks(B,[((12-i*1.5,-4-i*1.2,(-1)**i*2.2),(.0,-1,(-1)**i*.1),4.2,1.8) for i in range(4)],s.CRM,3)
    def tailf(s,n,q):
        T=[A(*t)+A(q['dx'],0,0) for t in q['tw']] if q.get('tw') else q['T']; g=n.grp(); X=spline([q['T'][0]]+T if q.get('tw') else T,8); r=lambda t:1.7+3.4*math.sin(math.pi*min(1,t*.72+.06))**1.3; k=[i/8 for i in range(9)]
        for i in range(8): m=s.CRM if i>=6 else (s.SOOT if i==5 else s.OR); n.cone(X[i],X[i+1],r(k[i]),r(k[i+1])*(1 if i<7 else .32),m,1.0,g)
WRAP=((-17,3.4,6),(-9,3,11.5),(1,2.8,12.5),(9,2.6,10)); CURL=((-19,4,6),(-10,3.6,12),(3,3.6,13.5),(13,4.4,11))
def fox_rows(s):
    S=s.st; D=s.D; n,hp=S['neck'],S['hp']; R=[]; si=s.sit
    R+=[('Stand down',[D(80,**S,fr=1),D(80,**dict(S,earz=(.5,0),tk=.8),fr=1)],'40 10'),('Stand side',[D(18,**S),D(18,**dict(S,earz=(.5,.0))),D(18,**dict(S,dy=-.6,neck=n-2,tail=4))],'40 10 26'),('Stand up',[D(-102,**S),D(-102,**dict(S,tk=1.2,earz=(0,.5)))],'40 10')]
    R+=[('Trot down',s.walk(78,fr=1),'7 7 7 7'),('Trot side',s.walk(16),'7 7 7 7'),('Trot up',s.walk(-102),'7 7 7 7')]
    R+=[('Runs down',s.run(78),'5 5 5 5 5'),('Runs side',s.run(16),'5 5 5 5 5'),('Runs up',s.run(-102),'5 5 5 5 5')]
    R+=[('Notices you',[D(26,**dict(S,FN=(4,7,60),neck=n+6,hy=34,ear=-.05,eye='wide')),D(26,**dict(S,FN=(4,7,60),neck=n+6,hy=34,earz=(.4,-.05),eye='open'))],'34 8')]
    R+=[('Looks back once',[D(-38,**dict(S,neck=n+6,hy=104,hp=-4,FN=(5,0),FF=(-4,0),HN=(-5,0),HF=(5,0),tail=-6)),D(-38,**dict(S,neck=n+6,hy=104,hp=-4,FN=(5,0),FF=(-4,0),HN=(-5,0),HF=(5,0),tail=4,tk=1,earz=(0,.5)))],'40 8')]
    R+=[('Listens, then dives for a mouse',[D(18,**dict(S,dy=-3,neck=6,hp=-26,ear=-.15,eye='wide',tail=8)),D(18,**dict(S,dy=-7,pitch=8,HN=(4,0),HF=(7,0),FN=(4,0),neck=12,hp=-30,ear=-.1,eye='wide',tail=-4)),D(18,**dict(S,dy=17,pitch=6,FN=(5,24,75),FF=(8,26,70),HN=(-9,14,40),HF=(-6,15,34),arch=2,neck=-6,hp=-52,ear=.1,eye='wide',tail=-20)),D(18,**dict(S,dy=8,dx=8,pitch=-54,FN=(2,3,-20),FF=(5,3,-20),HN=(-2,28,70),HF=(2,30,60),neck=-20,hp=-20,ear=.9,tail=-40)),D(18,**dict(S,dx=6,dy=-1,neck=30,hp=-14,jaw=0,mouse=1,tail=-6,ear=.1))],'24 10 9 10 24')]
    R+=[('Sniffs a trail',[D(18,**dict(S,neck=-26,hp=-30,dy=-2,pitch=-5,tail=2)),D(18,**dict(S,neck=-30,hp=-26,dy=-2.2,dx=1,pitch=-5,FN=(5,0),HN=(-5,0),tail=8,tk=1))],'9 9')]
    R+=[('Shakes its coat',[D(24,**dict(S,roll=13,hr=26,wide=.3,dy=-1.5,neck=26,ear=.7,eye='shut',twist=-12,tk=-3)),D(24,**dict(S,roll=-13,hr=-26,wide=.3,dy=-1.5,neck=26,ear=.7,eye='shut',twist=12,tk=3))],'4 4')]
    R+=[('Yips',[D(28,**dict(S,neck=n+8,hp=14,jaw=12,ear=.3)),D(28,**dict(S,neck=n+14,hp=26,jaw=32,ear=.5,eye='shut',dy=-.5))],'6 12')]
    R+=[('Sit',[D(26,**si(tw=WRAP)),D(26,**si(tw=WRAP,earz=(.5,0),hy=16))],'40 14'),('Yawns',[D(26,**si(tw=WRAP,hp=0,jaw=30,ear=.5,eye='shut')),D(26,**si(tw=WRAP,hp=10,jaw=44,ear=.7,eye='shut'))],'10 20')]
    R+=[('Sleep, nose under tail',[D(26,**s.lie(**s.nap,tw=CURL)),D(26,**s.lie(**dict(s.nap,dy=-s.low-.7),tw=CURL))],'44 44')]
    R+=[('Held in time',[D(18,post=held,**dict(S,dy=17,pitch=6,FN=(5,24,75),FF=(8,26,70),HN=(-9,14,40),HF=(-6,15,34),arch=2,neck=-6,hp=-52,ear=.1,eye='wide',tail=-20))],'hold')]
    return R
if __name__=='__main__':
    go('birch-doe','Birch Deer, doe',Doe(),deer_rows,(158,84,40)); go('birch-buck','Birch Deer, buck',Buck(),deer_rows,(126,62,36)); go('birch-fawn','Birch Deer, fawn',Fawn(),deer_rows,(176,100,48)); go('bracken-fox','Bracken Fox',Fox(),fox_rows,(200,84,24))
