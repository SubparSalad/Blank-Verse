"""Village donkey. Long ears, pale nose and belly, a dark cross over the shoulders, opinions. Bare: tack() is empty for whoever needs baskets or a saddle."""
from equine import *
COATS=dict(grey=dict(base='2e2a30 4c4850 706c72 95908f b8b2aa d6d0c2',cross='17141a 28242c 3e3942 57525a',hair='14121a 26222c 3c3742 565058'),
 brown=dict(base='22140f 3c251a 5c3b29 7d553b a07452 c09670',cross='120a08 22140f 36231a 4c3426',hair='0e0a0c 1e1614 322622 4a3a32'),
 dun=dict(base='4a3626 745638 a07c50 c6a270 e2c494 f6e2ba',cross='34221a 54382a 76523e 967052',hair='2e1e18 4a3226 6a4a38 8a664c'))
PALE=fur('7c7066 a89c8c cec4b0 ebe3d0 faf6e8',.06)
class Donkey(Equine):
    K=.78; H=42; HH=42.4; LEN=16.5; tk_=7; trunk=[(-16.5,.3,10.6,11.2,9.6),(-5.5,-1.0,12,11.6,10.2),(5.5,-.9,12,11.8,10.0),(15.5,.2,9.6,11.6,8.6)]
    sh=(0,-3.4,4.6); hj=(-1,-1,4.8); fl=(11,13,11); hl=(13,12.6,13.2); rf=(5.2,3.2,2.3,2.0); rh=(7.6,4.0,2.5,2.1); hk=9; sole=5.0; hooft=.86
    nk=(3,5.4,17,7.6,5.2); ndeep=3.0; tails=dict(up=[(0,0,0),(-4,.8,0),(-6.4,-7,0),(-6.8,-17,0),(-6.2,-25,0)],fly=[(0,0,0),(-6,3,0),(-14,2,0),(-22,-4,0),(-28,-10,0)],lie=[(0,0,0),(-5,0,0),(-9,-6,1),(-15,-9,3),(-21,-9.4,4)]); troot=(-9.6,5,0)
    cell=(176,136); gp=(80,18); st=dict(ne=42,hp=-46,tail='up',FN=(-2,0),FF=(3,0),HN=(-4,0),HF=(3,0)); stride=7.5; lift=5; bob=.8; SIDE=21; rx_=.62; reach=1.44; ln=(3.4,1.9)
    hd_=(1.20,1.0); earL=18.5; earW=3.5; iris='4a2c1a'; hy_=1
    def dress(s,c):
        s.cn=c or 'grey'; k=COATS[s.cn]; b=k['base']; X=Mat(k['cross'],pat=lambda l,q,n:l+(noise(q,.5,4)-.5)*.2); s.HAIR=Mat(k['hair'],pat=lambda l,q,n:l+(noise(q*[.6,.2,.6],1,9)-.5)*.24,bias=.04)
        def p(l,q,n):
            l=l+(noise(q*[.25,.6,.6],1,3)-.5)*.14; w=noise(q,.3,6)*1.4
            return l,[(q[:,1]<-6.6+w,PALE),(((np.abs(q[:,2])<1.5)&(q[:,1]>4))|((np.abs(q[:,0]-11.5+q[:,1]*.10)<1.35)&(q[:,1]>1.0+w*.6)),X)]
        s.COAT=Mat(b,pat=p,bias=.02); s.LEGM=Mat(b,pat=lambda l,q,n:l+(noise(q*[.4,.4,.4],1,2)-.5)*.12,bias=.02); e=A(8.0,3.3,4.7)*.936
        s.HEADM=Mat(b,pat=lambda l,q,n:(l+(noise(q,.35,3)-.5)*.12,[(np.linalg.norm((q-A(0,0,0))*A(1,1,1)-np.stack([np.full(len(q),e[0]),np.full(len(q),e[1]),np.sign(q[:,2])*e[2]],-1),axis=1)<3.1,PALE)]),bias=.03)
        s.MUZ=PALE; s.EARM=Mat(b,bias=.02); s.EARIN=PALE.w(bias=-.05) if s.cn!='brown' else Mat('5a4234 8a6c56 b89a80 dcc4a8',bias=.05); s.HOOF=Mat('1a1614 342c28 54483e 766656')
    def forelock(s,h,q,K):
        g=h.grp(); [h.chain([(-2.2,5.6,z),(.6,8.4,z*1.2),(2.6,8.6,z*1.4)],[1.8,1.5,.4],s.HAIR,.6,g) for z in(-1.1,0,1.1)]
    def coat(s,n,q):
        """a stiff brush along the neck that never falls over"""
        P=spline(q['crest'],16); up,d=q['nup'],q['nd']; g=n.grp(); r=np.random.default_rng(2)
        for i in range(17): p=P[i]-up*.9; l=(2.4+2.4*math.sin(math.pi*min(1,i/16+.1)))*r.uniform(.85,1.1); n.chain([p,p+up*l*.6-d*.3,p+up*l-d*.9],[1.7,1.3,.35],s.HAIR,.7,g)
    def tailf(s,n,q):
        c=spline(q['T'],14); n.chain(c[:10],[1.9-.07*i for i in range(10)],s.LEGM,.6); g=n.grp(); T=c[8:]
        for a in range(5): o=A(math.cos(a*1.26)*.6,0,math.sin(a*1.26))*1.3; n.chain([p+o*(1.5*math.sin(math.pi*min(.8,i/len(T)+.1))) for i,p in enumerate(T)],[1.0+1.0*math.sin(math.pi*min(1,i/(len(T)-1)*.9)) if i<len(T)-1 else .35 for i in range(len(T))],s.HAIR,.7,g if a%2 else n.grp())
def rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze,flat,rear,buck,trot=rest(s); Y=lambda **a:D(W,**a)
    R=town(s,run=dict(ne=30,hp=-24,tail='fly',ear=.6),idle=dict(tk=1.3,e1=.5),T=('44 44 6','44 44 6','44 44','8 8 8 8','5 5 5 5 5'))
    no=dict(pitch=5,dx=-6,dy=-4,FN=(13,0,-20),FF=(17,0,-24),HN=(6,0,12),HF=(12,0,16),ne=28,hp=-18,ear=.95,eye='angry'); doz=dict(ne=14,hp=-54,eye='half',e1=.5,e2=.15,flap=.5,HN=(-2,1.6,-30,-34),HF=(2.5,0),dy=-.8,roll=-2)
    R+=[('Trots',trot(W,ne=46,hp=-42,ta=-14,ear=.15),'6 6 6 6'),
     ('Brays',[D(26,ne=52,hp=-28,jaw=8,ear=.2),D(26,ne=44,hp=6,nl=1.12,jaw=34,ear=.7,eye='shut',dy=.6),D(26,ne=36,hp=-6,nl=1.18,jaw=14,ear=.7,eye='shut'),D(26,ne=46,hp=10,nl=1.12,jaw=36,ear=.8,eye='shut',dy=.6,ta=18)],'10 14 10 20'),
     ('Will not move',[Y(**no),Y(**m(no,dict(dx=-8,ne=34,hp=-10,FN=(15,0,-24),FF=(19,0,-28),pitch=8,eye='shut'))),Y(**m(no,dict(hs=42,ns=10,eye='side',ear=.9)))],'14 12 40'),
     ('Turns its ears',[Y(e1=-.35,e2=.8),Y(e1=.8,e2=-.35),Y(e1=.45,e2=.45,flap=.9,ne=40,hs=14)],'10 10 24'),
     ('Kicks out',[Y(piv=1,pitch=-6,dy=-3,ne=24,hp=-50,ear=.9,eye='angry',HN=(5,0,16),HF=(8,0,16)),Y(**buck()),Y(**buck(pitch=-30,HN=(-39*f,30*f,-100),HF=(-37*f,36*f,-104),jaw=10)),Y(piv=1,pitch=-8,dy=-2,ne=26,hp=-46,ear=.8,HN=(2,4,-20),HF=(6,2,-10))],'8 5 10 7'),
     ('Grazes',[Y(**graze()),Y(**graze(jaw=12,dx=1,hp=-62)),Y(**graze(chew=1,ne=-52,hp=-64,e1=.6)),Y(**graze(chew=-1,hs=16,ne=-52,tk=-1.4))],'20 9 9 14'),
     ('Chews, thinking',[Y(chew=1,ne=36,e1=.4),Y(chew=0,ne=36,jaw=6,e1=.4),Y(chew=-1,ne=36,eye='half',e2=.4)],'10 10 10'),
     ('Curls its lip',[D(28,ne=50,hp=-6),D(28,ne=60,hp=26,jaw=13,eye='happy',ear=.5),D(28,ne=60,hp=30,jaw=16,eye='shut',ear=.55,hr=6)],'8 16 24'),
     ('Swishes at flies',[Y(tk=3,ta=24,ear=.3),Y(tk=-3,ta=12,e1=-.2,e2=.6,eye='shut'),Y(tk=2,ta=28,HN=(-1,7,-34),ear=.5),Y(tk=-2,ns=38,hs=66,ne=26,hp=-34,ear=.4)],'8 8 8 16'),
     ('Turns to look',[Y(ns=16,hs=34),Y(ns=24,hs=60,ne=46,hp=-36),Y(ns=24,hs=60,ne=46,hp=-36,eye='shut',e1=.6)],'10 50 6'),
     ('Leans in for a scratch',[D(30,ne=26,hp=-40,eye='soft',flap=.4),D(30,ne=22,hp=-28,dx=2,eye='shut',ear=.4,flap=.7,roll=4),D(30,ne=26,hp=-28,dx=2,hr=16,eye='happy',ear=.4,flap=.7,roll=4)],'14 20 20'),
     ('Startled',[Y(dy=-2,ne=58,hp=-24,eye='wide',ear=-.15,HN=(-1,0),HF=(6,0),wide=.3),D(W+8,dy=-3,dx=-5,pitch=7,ne=66,hp=-22,eye='wide',ear=.1,FN=(9,0,-22),FF=(12,0,-26),HN=(3,0,10),HF=(8,0,14),ta=24,wide=.4)],'6 20'),
     ('Shakes itself',[D(26,roll=9,ne=26,hp=-50,hr=24,e1=.9,e2=-.2,flap=.8,eye='shut',wide=.4),D(26,roll=-9,ne=26,hp=-50,hr=-24,e1=-.2,e2=.9,flap=.8,eye='shut',wide=.4)],'5 5'),
     ('Dozes on its feet',[Y(**doz),Y(**m(doz,dict(eye='shut',ne=11))),Y(**m(doz,dict(eye='shut',ne=12,e2=.6)))],'60 60 10'),
     ('Lies down',[D(W+2,**lie(tail='lie')),D(W+2,**lie(tail='lie',e1=.6,ns=14,hs=26)),D(W+2,**lie(tail='lie',eye='shut',ne=44,flap=.4))],'56 40 6'),
     ('Asleep',[D(W+2,**flat()),D(W+2,**flat(root=side(s.trunk[1][4]*1.04,s.H,2,-80),e1=0))],'56 56'),
     ('Rolls in the dust',[D(W+2,root=back(s.H,13,150),**rollpose(s,f)),D(W+2,root=back(s.H,13.4,178),**m(rollpose(s,f,4),dict(hs=14))),D(W+2,root=back(s.H,13,206),**m(rollpose(s,f,-3),dict(hs=-24)))],'10 10 10'),
     ('Held in time',[HELD(Y(**buck(pitch=-30,HN=(-39*f,30*f,-100),HF=(-37*f,36*f,-104),jaw=10)))],'hold')]
    return R
# ------------------------------------------------------------------ with baskets, for market days
WICK='3a2414 5e3d20 85592c aa7a3e cc9c58 e6bf7c'
def weave(l,q,n): a=np.arctan2(q[:,2],q[:,0]); k=(np.floor(q[:,1]*.75)+np.floor(a*3.4))%2; return l+np.where(k>0,.13,-.12)+(noise(q,.5,3)-.5)*.08
CLOTH=Mat('2a1420 4e2030 7a2e38 a84a44 ce6e58',pat=lambda l,q,n:l+(noise(q,.5,7)-.5)*.1,bias=.04); TRIM=fur('6a4a18 9c7a2c c8a448 ecd078',.05); STRAP=fur('1c100a 362012 54341e 744c2c',.04)
APPLE=Mat('4a0c10 80161c b42a24 dc4a34 f47850',gloss=.5); APPLE2=Mat('5a5410 8a8620 b8b434 dcd858',gloss=.4)
BARK=Mat('32200f 54381f 7a5a36 9c7c54',pat=lambda l,q,n:l+(noise(q*[.3,1.4,1.4],1,5)-.5)*.35); CUT=fur('a8865a d0ae80 efd6a8 fff0d0',.05)
LOAF=Mat('32160a 562a0e 7e4214 a2601e c48434',gloss=.12); LINEN=fur('8a8478 b8b2a4 e0dccc fbf7ea',.06); CLAY=Mat('4a2014 743420 a0502c c67242 e09a66',gloss=.3)
class Loaded(Donkey):
    LOAD='apples'
    def dress(s,c):
        base,_,load=(c or 'grey-apples').partition('-'); s.LOAD=load or 'apples'; Donkey.dress(s,base)
    def tack(s,n,q):
        F=q['F']; r=np.random.default_rng(12)
        for u,dy,ry_,rz_ in((-6.5,-1.0,11.6,10.2),(0,-1.0,11.8,10.1),(4.5,-.9,11.8,10.0)):     # saddle cloth with a yellow edge
            M=Mat(CLOTH.ramp,pat=lambda l,p,nn,u=u,dy=dy:(l+(noise(p,.5,7)-.5)*.1,[(p[:,1]<dy-1.0,s.COAT),((p[:,1]>=dy-1.0)&(p[:,1]<dy+.6),TRIM),(np.abs(p[:,0]+2.0)<1.0,STRAP)]),bias=.04)
            F(u).ell((u,dy,0),(6.2,ry_+.8,rz_+.8),M,2.0,q.setdefault('bg',n.grp()))
        u=-2.0
        for z in(1,-1):
            f=F(u); Z=z*14.8; g=n.grp(); W=Mat(WICK,pat=weave,bias=.03)
            f.cone((u,-11.0,Z),(u,.4,Z*1.03),5.0,6.9,W,.3,g); f.ring((u,1.0,Z*1.03),(0,1,0),6.9,1.1,Mat(WICK,bias=.16),g=g)
            f.curve([(u,1.4,Z*.96),(u,9.4,z*9.4),(u,12.0,z*3.0),(u,12.3,0)],.95,.95,STRAP,8,.4)
            top=lambda a,rad,h:(u+math.cos(a)*rad,1.6+h,Z*1.03+math.sin(a)*rad)
            if s.LOAD=='apples':
                for i in range(13):
                    a=i*2.4; rad=0 if i==0 else (2.3 if i<5 else 4.8); f.ell(top(a,rad,3.2-rad*.45),2.5,APPLE2 if i in(3,8,11) else APPLE,.0,n.grp())
            elif s.LOAD=='wood':
                for i in range(12):
                    dx=r.uniform(-4.4,4.4); dz=r.uniform(-3.6,3.6); h=r.uniform(9,15)-abs(dx)*.6; lean=r.uniform(-.3,.3); a=(u+dx,-4,Z+dz); b=(u+dx+lean*h,1.0+h,Z+dz+lean*2)
                    g2=n.grp(); f.cone(a,b,1.45,1.3,BARK,.2,g2); f.ell(b,1.3,CUT,.0,g2)
            else:
                f.ell((u,1.4,Z*1.03),(6.4,1.8,6.4),LINEN,.0,n.grp())
                for i,(dx,h,dz,a) in enumerate(((-2.6,2.8,.8,30),(2.4,3.4,-.4,-25),(-.2,5.6,0,8),(1.6,2.4,3.0,-60))):
                    f.ell((u+dx,1.6+h,Z*1.03+dz*z),(4.6,2.4,2.5),LOAF,.0,n.grp(),rz(a))
                f.ell((u-4.2,4.4,Z*1.0),(2.4,3.6,2.4),CLAY,.0,n.grp()); f.cone((u-4.2,7.4,Z),(u-4.2,9.4,Z),1.0,1.4,CLAY,.3,n.grp())
def loaded_rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze,flat,rear,buck,trot=rest(s); Y=lambda **a:D(W,**a)
    R=town(s,run=None,idle=dict(tk=1.3,e1=.5),T=('44 44 6','44 44 6','44 44','9 9 9 9'))
    no=dict(pitch=5,dx=-6,dy=-4,FN=(13,0,-20),FF=(17,0,-24),HN=(6,0,12),HF=(12,0,16),ne=28,hp=-18,ear=.95,eye='angry'); doz=dict(ne=14,hp=-54,eye='half',e1=.5,e2=.15,flap=.5,HN=(-2,1.6,-30,-34),HF=(2.5,0),dy=-.8,roll=-2)
    R+=[('Trots',trot(W,ne=46,hp=-42,ta=-14,ear=.15),'7 7 7 7'),
     ('Brays',[D(26,ne=52,hp=-28,jaw=8,ear=.2),D(26,ne=44,hp=6,nl=1.12,jaw=34,ear=.7,eye='shut',dy=.6),D(26,ne=46,hp=10,nl=1.12,jaw=36,ear=.8,eye='shut',dy=.6,ta=18)],'10 14 20'),
     ('Will not move',[Y(**no),Y(**m(no,dict(dx=-8,ne=34,hp=-10,FN=(15,0,-24),FF=(19,0,-28),pitch=8,eye='shut'))),Y(**m(no,dict(hs=42,ns=10,eye='side',ear=.9)))],'14 12 40'),
     ('Grazes',[Y(**graze()),Y(**graze(jaw=12,dx=1,hp=-62)),Y(**graze(chew=1,ne=-52,hp=-64,e1=.6))],'20 9 9'),
     ('Chews, thinking',[Y(chew=1,ne=36,e1=.4),Y(chew=0,ne=36,jaw=6,e1=.4),Y(chew=-1,ne=36,eye='half',e2=.4)],'10 10 10'),
     ('Swishes at flies',[Y(tk=3,ta=24,ear=.3),Y(tk=-3,ta=12,e1=-.2,e2=.6,eye='shut'),Y(tk=2,ta=28,HN=(-1,7,-34),ear=.5)],'8 8 8'),
     ('Turns to look',[Y(ns=16,hs=34),Y(ns=24,hs=60,ne=46,hp=-36),Y(ns=24,hs=60,ne=46,hp=-36,eye='shut',e1=.6)],'10 50 6'),
     ('Dozes on its feet',[Y(**doz),Y(**m(doz,dict(eye='shut',ne=11))),Y(**m(doz,dict(eye='shut',ne=12,e2=.6)))],'60 60 10'),
     ('Held in time',[HELD(Y(**no))],'hold')]
    return R
if __name__=='__main__':
    import sys
    if 'load' in sys.argv: main(__name__,'donkey-baskets','Donkey with baskets',Loaded,loaded_rows,(92,84,96),('grey-apples','brown-wood','dun-bread'),k=2)
    else: main(__name__,'donkey','Donkey',Donkey,rows,(92,84,96),('grey','brown','dun'),k=2)
