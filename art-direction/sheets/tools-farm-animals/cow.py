"""Village cow and her calf. Bony hips, deep belly, a bell. Red and white, black and white, dun, black. The calf has its own sheet."""
from critter import *
HOOF=Mat('1c1614 3a302a 5c4e42 84725e'); HORN=Mat('6a5a40 a8946c d8c496 f4e6c0',gloss=.25); TIP=Mat('1c1410 3a2a1c 5c4630 84684a')
PINK=Mat('7a3c40 b0626a d88a8e f2b0ac ffd2c8',bias=.04); LEATHER=fur('1c100a 362012 54341e 744c2c',.04); BRASS=Mat('4a3408 7a5a10 b08c20 e0bc40 fbe68a',gloss=.6); TONGUE=Mat('6a2030 a83c4c d86470 f0949a',bias=.1); TEETH=Mat('b0a080 e0d4b4 fbf4dc',bias=.2)
WHITE='8a7c72 b8aa9a dcd0be f4ecdc fffaf0'
COATS=dict(red=dict(base='2e0e0a 501a10 7a2a14 a44018 c85c24 e47c3a',patch=1),pied=dict(base='0c0a10 18151d 27232d 3a3541 524c59',patch=1),
  dun=dict(base='4a2e1a 744a2a a07040 c49658 e0b878 f4d8a0'),black=dict(base='0e0a0c 1c1618 2e2628 44393a 5e5050 7a6a68'))
class Cow(Crit):
    H=46; HH=47; LEN=19.5; tk_=8; K=1.; trunk=[(-19.5,.8,11.5,13.2,11.2),(-7,-2.0,14,15.4,14.0),(6,-2.2,14,15.8,13.6),(18.5,.2,10.6,14.2,10.6)]
    sh=(-1,-7,6.4); hj=(0,-5,6.8); fl=(12.5,13.5,10); hl=(14,13,14); rf=(6.6,3.9,2.8,2.6); rh=(9.0,5.0,3.0,2.7); hk=12; sole=4.6
    nk=(4,3,14.5,9.6,7.0); ndeep=2.6; nup=.06
    tails=dict(up=[(0,0,0),(-3.4,.4,0),(-5,-8,0),(-5,-19,0),(-4,-29,0)],fly=[(0,0,0),(-6,4,0),(-14,4,0),(-23,-1,0),(-29,-8,0)],lie=[(0,0,0),(-5,0,0),(-9,-6,2),(-13,-10,7),(-12,-10.5,13)]); troot=(-10.6,9.4,0)
    cell=(200,144); gp=(92,20); st=dict(ne=18,hp=-34,tail='up',FN=(-2,0),FF=(3,0),HN=(-4,0),HF=(3,0)); stride=8; lift=5.5; bob=.8; SIDE=21; rx_=.60; gal=.8; ln=(3.6,2.0)
    bell=True; udder_=True; horns=True
    def dress(s,c):
        s.cn=c or 'red'; k=COATS[s.cn]; b=fur(k['base'],.05,bias=.03); W=fur(WHITE,.06); pt=k.get('patch')
        def p(l,q,n):
            l=l+(noise(q*[.2,.4,.4],1,3)-.5)*.11
            return l,([(fbm(q,.062,21)>.515,W)] if pt else [])
        s.COAT=Mat(k['base'],pat=p,bias=.03,gloss=.08); s.BASE=b; s.LOW=W if pt else s.COAT
        def hp(l,q,n):
            l=l+(noise(q,.3,4)-.5)*.10
            if not pt: return l,[]
            return l,[((np.abs(q[:,2])<2.4+np.clip(5-q[:,0]*.4,-1,2))&(q[:,1]>-1.5)&(q[:,0]>3),W)]          # a blaze down the face
        s.HEADM=Mat(k['base'],pat=hp,bias=.03); s.EARM=Mat(k['base'],bias=.02); s.HAIR=fur('0e0a0c 1c1618 30282a 4a3e3e',.14) if s.cn!='dun' else fur('3a2414 5e3c20 865a30 ac7c46',.14)
        s.MUZ=Mat('6a4244 9c6a68 c69490 e6bcb0',bias=.05) if s.cn in('red','dun') else Mat('2a2228 463c44 66585e 8a7a7e',bias=.08)
    def limb(s,n,j,k1,k2,up,r,m,g,front,q,k):
        n.cone(j,k1,r[0]*1.2,r[1]*1.14,s.COAT,3.0,g); n.cone(k1,k2,r[1]*1.1,r[2]*1.06,s.COAT,1.6,g); n.ell(k2,r[2]*1.2,s.LOW,1.0,g); n.cone(k2,up,r[2]*.96,r[3],s.LOW,.8,g)
    def paw(s,f,g,front,q,k): hoof(f,g,HOOF,3.3*s.K,s.sole,True,2.5*s.K,s.LOW)
    def head(s,h,q):
        K=s.k_h; E=lambda *a:tuple(x*K for x in a); g=h.grp(); M=s.HEADM; Z=s.MUZ
        h.ell(E(2.4,.2,0),E(8.2,7.8,6.8),M,2.2*K,g); h.cone(E(4,.8,0),E(15.5,-2.6,0),6.2*K,4.6*K,M,2.0*K,g); h.ell(E(17.2,-3.3,0),E(3.7,4.3,5.3),Z,1.3*K,g)
        j=h.at(E(5,-4.6,q.get('chew',0)*1.7),rz(-q['jaw'])); j.cone((0,0,0),E(11.4,-.6,0),3.6*K,2.7*K,M,1.8*K); j.ell(E(11.6,-.6,0),E(2.6,2.2,3.6),Z,1.0*K)
        if q['jaw']>8: j.cone(E(4,1.6,0),E(12.4,1.2,0),2.0*K,1.8*K,MOUTH); j.cone(E(11.6,1.7,0),E(13.0,1.7,0),1.6*K,1.5*K,TEETH)
        lk=q.get('lick',0)
        if lk: h.curve([E(15,-6.8,0),E(22.4,-7.0,lk*1.2),E(24.0,-3.0,lk*2.6),E(21.6,.6,lk*3.2)],2.4*K,1.5*K,TONGUE,9,.4)
        for z in(1,-1): h.stamp(A(*E(20.4,-2.0,3.0*z)),(.75,.2,.62*z),['nn','.n'] if K>.8 else ['n'],{'n':'1c1012'},3)
        for z,e in((1,q['e1']),(-1,q['e2'])):
            a=A(*E(-.6,3.0,6.0*z)); leaf(h,a,(-.32-e*.55,-.10+e*.42+q.get('flap',0),z),(.6,.55,.25*z),9.4*K,3.3*K,s.EARM,PINK,th=1.2)
            if s.horns:
                p0,p1,p2=A(*E(.4,6.4,3.8*z)),A(*E(-.2,9.4,7.8*z)),A(*E(2.6,12.6,8.6*z)); h.curve([p0,p1,p2],1.9*K,.9*K,HORN,8,.5); h.cone(p2,p2+A(*E(.9,1.3,-.2*z)),.95*K,.35*K,TIP,.3)
        if s.horns: [h.ell(E(1.2+x,7.6,z),1.7*K,s.HAIR,.6,g) for x,z in((0,-1.6),(1.6,.2),(0,1.8))]
        peep(h,E(7.8,2.6,5.9),(.44,.26,.86),q['eye'],iris='3a2416',white='fff4e0',lid='0c080a',big=1 if K>.8 else 0)
    k_h=1.
    def tailf(s,n,q):
        c=spline(q['T'],16); n.chain(c[:13],[2.2*s.K-.07*i for i in range(13)],s.COAT,.6); g=n.grp(); T=c[11:]
        for a in range(5):
            o=A(math.cos(a*1.26)*.7,0,math.sin(a*1.26))*1.5*s.K; n.chain([p+o*(1.6*math.sin(math.pi*min(.8,i/len(T)+.1))) for i,p in enumerate(T)]+[T[-1]+o+A(0,-4*s.K,0)],[(1.2+1.3*math.sin(math.pi*min(1,i/len(T)*.9)))*s.K for i in range(len(T))]+[.35],s.HAIR,.7,g if a%2 else n.grp())
    def coat(s,n,q):
        F=q['F']
        for z in(1,-1): F(-s.LEN+4).ell((-s.LEN+3,s.trunk[0][3]-3.2,z*s.trunk[0][4]*.62),(4.6*s.K,3.4*s.K,3.6*s.K),s.COAT,3.0*s.K,q['g'])      # hip bones
        if s.udder_ and q.get('udder',1) and q['dy']>-12 and q['root'] is None:
            u=-s.LEN*.55; f=F(u); y=-s.trunk[1][3]-1.0; g=n.grp(); f.ell((u,y,0),(7.0,4.8,6.6),PINK,1.5,g)
            for dx in(-2.6,2.8):
                for z in(1,-1): f.cone((u+dx,y-3.2,z*3.0),(u+dx*1.15,y-7.2,z*3.3),1.45,1.05,PINK,.6,g)
    def tack(s,n,q):
        if not s.bell: return
        a,b=A(*q['nb']),A(*q['hd']); d=nrm(b-a); p=a+(b-a)*.62; R=s.nk[3]*.38+s.nk[4]*.62; down=nrm(-A(0,1,0)+d*d[1]); side=np.cross(d,down)
        P=[p+(down*math.cos(t)*(R+s.ndeep*1.1+.6)+side*math.sin(t)*(R+.9)) for t in np.linspace(0,2*math.pi,18)]; n.chain(P,[1.15*s.K]*18,LEATHER,.3)
        sw=q.get('swing',0); top=P[0]+down*1.0; bot=top+nrm(-A(0,1,0)+side*sw)*6.4*s.K; ax=nrm(bot-top); n.cone(top+ax*1.0,bot-ax*1.6,1.7*s.K,2.7*s.K,BRASS,.5); n.disc(bot-ax*.4,ax,3.7*s.K,.8*s.K,BRASS,.35); n.ell(bot+ax*1.0,1.2*s.K,TIP,.2); n.ell(top+ax*.4,1.2*s.K,TIP,.2)
def cow_rest(s):
    f=s.H/56; m=merge; top=s.trunk[1][3]; L=dict(dy=-(s.HH-top-2.4*f),ne=30,hp=-34,udder=0,tail='lie',**folds(s.H,17*f,19*f,3.4*f,True,1.95*f))
    lie=lambda **a:m(L,a)
    graze=lambda **a:m(dict(ne=-50,hp=-62,nl=s.reach,pitch=-5,dy=-2.4*f,FN=(9*f,0,-8),FF=(-7*f,0,12),HN=(-3*f,0),HF=(4*f,0)),a)
    flat=lambda **a:m(dict(root=side(s.trunk[1][4]*.99,s.H,3*f,-80),FN=(16*f,7*f,10),FF=(6*f,3*f,46),HN=(12*f,6*f,10),HF=(-3*f,3*f,-20),ne=4,hp=-10,ns=-4,eye='shut',ear=.3,udder=0),a)
    def trot(yaw,**a):
        e,l=11*f,9*f; P=[dict(FN=(e*.7,l,56),HF=(e*.7,l*.7,-20),FF=(-e,l*.35,40),HN=(-e,l*.4,-40),dy=2.6*f,pitch=1),dict(FN=(e*.75,0,-10),HF=(e*.6,0,2),FF=(-e*.2,l,80),HN=(-e*.1,l*.8,-44),dy=-1*f)]
        P+=[{dict(FN='FF',FF='FN',HN='HF',HF='HN').get(k,k):v for k,v in p.items()} for p in P]; return [s.D(yaw,**dict(m(s.st,a),**p)) for p in P]
    return f,m,lie,graze,flat,trot
Cow.reach=1.55
def rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze,flat,trot=cow_rest(s); Y=lambda **a:D(W,**a)
    R=town(s,run=dict(ne=10,hp=-30,tail='fly',ear=.5,swing=.5),idle=dict(tk=1.4,e1=.45),T=('46 46 6','46 46 6','46 46','9 9 9 9','6 6 6 6 6'))
    back_=dict(ns=128,hs=160,ne=6,hp=-30,nl=1.0)
    R+=[('Trots',trot(W,ne=20,hp=-32,swing=.3),'7 7 7 7'),
     ('Chews the cud',[Y(chew=1,hp=-30),Y(chew=0,hp=-30,jaw=7),Y(chew=-1,hp=-30),Y(chew=0,hp=-30,jaw=6,eye='half')],'10 10 10 10'),
     ('Grazes',[Y(**graze()),Y(**graze(jaw=11,dx=1.4,hp=-56)),Y(**graze(chew=1,ne=-46,hp=-58)),Y(**graze(chew=-1,hs=14,ne=-46,tk=-1.4))],'20 9 9 14'),
     ('Moos',[D(28,ne=20,hp=-20,jaw=6),D(28,ne=28,hp=0,nl=1.14,jaw=30,ear=.35,eye='soft',dy=.4),D(28,ne=34,hp=8,nl=1.16,jaw=34,ear=.45,eye='shut',dy=.5,ta=14),D(28,ne=22,hp=-24,jaw=4)],'8 16 22 10'),
     ('Licks her nose',[D(34,hp=-18,lick=.2,jaw=8),D(34,hp=-10,lick=1.0,jaw=8),D(34,hp=-18,lick=-.7,jaw=10,eye='half')],'7 10 8'),
     ('Swishes at flies',[Y(tk=3,ta=30,ear=.25),Y(tk=-3,ta=12,e1=-.3,e2=.5,eye='shut'),Y(tk=2,ta=34,HN=(3,9,-30),ear=.4),Y(tk=-4,ta=26,ear=.4)],'8 8 8 8'),
     ('Scratches her flank',[Y(**back_),Y(**m(back_,dict(ns=136,ne=-2,hp=-48,eye='shut',ta=16)))],'9 9'),
     ('Turns to look',[Y(ns=20,hs=40),Y(ns=34,hs=70,ne=24,hp=-30),Y(ns=34,hs=70,ne=24,hp=-30,eye='shut',flap=.2)],'10 60 6'),
     ('Shakes her bell',[D(30,hs=34,hr=14,swing=1.0,ear=.4,eye='shut',ne=20),D(30,hs=0,swing=0,ne=20,eye='shut',dy=.3),D(30,hs=-34,hr=-14,swing=-1.0,ear=.4,eye='shut',ne=20)],'5 4 5'),
     ('Stamps',[Y(FN=(3,10,62),ne=12),Y(FN=(1,0,0),ne=10,eye='angry',dy=-.8)],'12 16'),
     ('Startled',[Y(dy=-2,ne=34,hp=-20,eye='wide',ear=-.1,wide=.3,HN=(-1,0),HF=(6,0)),D(W+8,dy=-2,dx=-5,pitch=6,ne=42,hp=-22,eye='wide',ear=.1,FN=(8,0,-20),FF=(11,0,-24),HN=(3,0,10),HF=(8,0,14),wide=.5,ta=30,tail='up',swing=.8)],'6 20'),
     ('Lies down',[D(W+4,**lie()),D(W+4,**lie(ne=32,hs=24,ns=12,e1=.5)),D(W+4,**lie(eye='shut'))],'56 40 6'),
     ('Chews, lying',[D(W+4,**lie(chew=1)),D(W+4,**lie(chew=0,jaw=7)),D(W+4,**lie(chew=-1,eye='half'))],'11 11 11'),
     ('Asleep, curled',[D(W+4,**lie(**m(back_,dict(ne=-20,hp=-30,eye='shut')))),D(W+4,**lie(**m(back_,dict(ne=-22,hp=-33,eye='shut',dy=-(s.HH-s.trunk[1][3]-3.2*f)))))],'60 60'),
     ('Gets up, rear first',[D(W+2,piv=1,pitch=-14,dy=lie()['dy'],ne=30,hp=-30,FN=lie()['FN'],FF=lie()['FN'],HN=(-2,0,26),HF=(6,0,30),ta=10),D(W+2,piv=1,pitch=-24,dy=-19,ne=34,hp=-30,FN=lie()['FN'],FF=(14,0,-20),HN=(-3,0,6),HF=(5,0,8),ta=18,swing=.5)],'14 10'),
     ('Held in time',[HELD(D(28,ne=34,hp=8,nl=1.16,jaw=34,ear=.45,eye='shut',dy=.5,ta=14))],'hold')]
    return R
# ------------------------------------------------------------------ calf
class Calf(Cow):
    K=.58; k_h=.66; H=26; HH=27.4; LEN=9.6; tk_=4.5; trunk=[(-9.6,.4,6.0,7.2,5.8),(-3.4,-.8,7,7.8,6.8),(3,-1,7,8,6.6),(9,.3,5.6,7.6,5.6)]
    sh=(-.6,-3.6,3.6); hj=(0,-3,3.8); fl=(7.6,8.4,6.8); hl=(8.4,8.2,8.6); rf=(3.6,2.3,1.8,1.7); rh=(4.8,2.8,1.9,1.8); hk=14; sole=3.0; nk=(2.4,2,8.4,4.8,3.9); ndeep=1.0
    tails=dict(up=[(0,0,0),(-2.2,.4,0),(-3.4,-4,0),(-3.6,-9,0),(-3,-14,0)],fly=[(0,0,0),(-3,4,0),(-7,7,0),(-11,6,0),(-14,3,0)],lie=[(0,0,0),(-3,0,0),(-5,-3,1),(-7,-4.6,3.4),(-6,-5,6.4)]); troot=(-5.4,4.6,0)
    cell=(112,96); gp=(52,16); st=dict(ne=42,hp=-36,tail='up',FN=(-1,0),FF=(2,0),HN=(-2,0),HF=(2,0)); stride=5.4; lift=4.4; bob=.8; bell=False; udder_=False; horns=False; reach=1.6
def calf_rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze,flat,trot=cow_rest(s); Y=lambda **a:D(W,**a)
    R=town(s,run=dict(ne=34,hp=-26,tail='fly',ear=.5),idle=dict(tk=1.6,e1=.45),T=('40 40 6','40 40 6','40 40','7 7 7 7','5 5 5 5 5'))
    R+=[('Kicks up its heels',[Y(dy=-2,pitch=6,ne=40,HN=(3,0,20),HF=(5,0,20)),Y(piv=1,pitch=-30,dy=4,FN=(3,2,20),FF=(1,6,30),HN=(-13,13,-100),HF=(-11,16,-104),ne=30,hp=-24,tail='fly',eye='happy',ear=.6),Y(dy=7,pitch=6,FN=(4,8,50),FF=(6,9,40),HN=(-4,7,-40),HF=(-2,9,-30),ne=46,hp=-24,tail='fly',eye='happy',ear=.6,flap=.3)],'6 8 8'),
     ('Bawls',[D(28,ne=50,hp=-16,jaw=10),D(28,ne=56,hp=4,jaw=34,ear=.4,eye='shut',dy=.5)],'7 18'),
     ('Drinks, tail going',[Y(ne=30,hp=16,jaw=10,pitch=-4,tk=2.6,ta=24,HN=(-3,0),HF=(3,0)),Y(ne=36,hp=22,jaw=5,pitch=-4,tk=-2.6,ta=30,dx=1.2,HN=(-3,0),HF=(3,0),eye='shut'),Y(ne=32,hp=18,jaw=8,pitch=-4,tk=.4,ta=40,dx=.4,HN=(-3,0),HF=(3,0),eye='shut')],'5 5 5'),
     ('Nibbles grass',[Y(**graze()),Y(**graze(jaw=10,hp=-58))],'10 10'),
     ('Licks its nose',[D(34,hp=-18,lick=.3,jaw=8),D(34,hp=-8,lick=1.2,jaw=9,eye='shut')],'8 12'),
     ('Looks up at you',[D(58,ne=58,hp=4,hs=32),D(58,ne=58,hp=4,hs=32,hr=18,e1=.6),D(58,ne=58,hp=4,hs=32,eye='shut')],'40 40 6'),
     ('Scratches its ear',[D(W+6,bend=26,ns=40,ne=8,hp=-36,hs=70,hr=30,HN=(14,15,60,None,3),eye='shut'),D(W+6,bend=26,ns=40,ne=8,hp=-32,hs=70,hr=24,HN=(11,18,40,None,3),eye='shut',e1=.6)],'5 5'),
     ('Lies down',[D(W+4,**lie()),D(W+4,**lie(hs=34,ns=12,hp=-24))],'50 40'),
     ('Asleep',[D(W+4,**flat()),D(W+4,**flat(root=side(s.trunk[1][4]*1.06,s.H,2,-80),e1=0))],'56 56'),
     ('Held in time',[HELD(Y(dy=7,pitch=6,FN=(4,8,50),FF=(6,9,40),HN=(-4,7,-40),HF=(-2,9,-30),ne=46,hp=-24,tail='fly',eye='happy',ear=.6,flap=.3))],'hold')]
    return R
if __name__=='__main__':
    import sys
    if 'calf' in sys.argv: main(__name__,'calf','Calf',Calf,calf_rows,(150,78,44),('red','pied','dun','black'),k=3)
    else: main(__name__,'cow','Cow',Cow,rows,(140,66,36),('red','pied','dun','black'),k=2)
