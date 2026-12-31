"""Milk goat and her kid. Narrow head, beard, swept horns, short tail carried up, big udder. White, brown with a striped face, black and tan, pied. The kid has its own sheet."""
from critter import *
HOOF=Mat('1c1614 3a302a 5c4e42 84725e'); HORN=Mat('4a3c28 6e5c3e 9a8460 c6b08a e8d8b4',gloss=.2,pat=lambda l,q,n:l+np.where((np.floor(q[:,1]*.9)%2)==0,-.12,.04))
PINK=Mat('7a3c40 b0626a d88a8e f2b0ac ffd2c8',bias=.04); CLOTH=Mat('5a1c1a 8a2a24 b83c30 dc5c46 f4846a',bias=.08); CLOTHW=Mat('7a7268 a89e92 d0c8ba eee8da fffaf0',bias=.1)
WOOD=Mat('2a1a0c 463016 684a24 8c6834 b08a4a',pat=lambda l,q,n:(l+(noise(q*[.5,2.5,.5],1,7)-.5)*.3,[(((q[:,1]+.2)%4.6)<.7,Mat('1a1008 2a1a0c 3c2812 52381a'))])); NAIL=Mat('2a2620 4a453c 767062')
WHITE='8a7c72 b8aa9a dcd0be f4ecdc fffaf0 ffffff'
COATS=dict(white=dict(base=WHITE,hair=WHITE,muz='7a4244 a86a68 d09690 f0bcb0',ear=WHITE),
  brown=dict(base='2c140a 4c2410 743a1a 9a5426 bc7236 d8924e',hair='1c0c06 321608 50240e 6e3416',muz='3a2a26 584440 786460 9a8682',ear='2c140a 4c2410 743a1a 9a5426 bc7236',legs=WHITE,face=WHITE),
  tan=dict(base='0c0a0e 17141a 252028 372f3a 4c424c',hair='0a080c 141116 221e24',muz='2a2226 463a40 665860 867880',ear='0c0a0e 17141a 252028 372f3a',legs='3a1e0a 6a3a14 9a5c22 c48434 e0a850',face='3a1e0a 6a3a14 9a5c22 c48434 e0a850'),
  pied=dict(base=WHITE,hair=WHITE,muz='7a4244 a86a68 d09690 f0bcb0',ear='2c140a 4c2410 743a1a 9a5426 bc7236',patch='2c140a 4c2410 743a1a 9a5426 bc7236'))
class Goat(Crit):
    H=30; HH=30.6; LEN=11; tk_=4.2; K=1.; hk_=1.
    trunk=[(-11,.2,6.4,7.4,6.0),(-4,-1.2,8,9.0,7.6),(3.6,-1.0,8,9.0,7.2),(10.2,.6,6.0,8.0,6.0)]
    sh=(-.8,-4,3.4); hj=(-.4,-3.4,3.4); fl=(8.6,9.6,6.4); hl=(10,9.6,8.4); rf=(2.8,1.7,1.35,1.35); rh=(4.2,2.2,1.35,1.35); hk=18; sole=3.2
    nk=(2.4,3.0,12,4.7,3.0); ndeep=.7; tails=dict(up=[(0,0,0),(-1.8,1.6,0),(-2.6,4.2,0),(-2.4,6.8,0)],down=[(0,0,0),(-2.4,0,0),(-3.6,-2.2,0),(-3.8,-5,0)]); tr=(2.1,1.2); troot=(-5.6,4.4,0)
    cell=(128,112); gp=(60,16); st=dict(ne=52,hp=-24,tail='up',FN=(0,0),FF=(-2.4,0),HN=(-2.6,0),HF=(1.8,0)); stride=5.8; lift=4.6; SIDE=22
    horns=True; beard=True; udder_=True
    def dress(s,c):
        s.cn=c or 'white'; k=COATS[s.cn]; b=fur(k['base'],.05,bias=.04); s.COAT=b; s.FC=b; s.LOW=fur(k['legs'],.05,bias=.04) if 'legs' in k else b
        if 'patch' in k:
            P=fur(k['patch'],.05,bias=.02); s.COAT=Mat(k['base'],pat=lambda l,q,n:(l+(noise(q,.5,3)-.5)*.1,[(fbm(q,.1,31)>.53,P)]),bias=.04); s.FC=s.COAT
        if 'face' in k:                                        # two pale stripes from the eyes to the nose, pale chin
            F=fur(k['face'],.05,bias=.04); s.FC=Mat(k['base'],pat=lambda l,q,n:(l+(noise(q,.5,3)-.5)*.1,[(((np.abs(np.abs(q[:,2])-1.9)<1.0)&(q[:,0]>2.2)&(q[:,1]>-.6))|((q[:,0]>8.4*s.K)&(q[:,1]<-.8)),F)]),bias=.04)
        s.EARM=fur(k['ear'],.05,bias=.03); s.HAIR=fur(k['hair'],.12,bias=.04); s.MUZ=Mat(k['muz'],bias=.06); s.LEGM=s.LOW
    def limb(s,n,j,k1,k2,up,r,m,g,front,q,k):
        n.cone(j,k1,r[0]*1.25,r[1]*1.2,s.COAT,2.4,g); n.cone(k1,k2,r[1]*1.12,r[2],s.COAT if front else s.COAT,1.2,g); n.ell(k2,r[2]*1.22,s.LOW,.7,g); n.cone(k2,up,r[2]*1.0,r[3],s.LOW,.6,g)
    def paw(s,f,g,front,q,k): hoof(f,g,HOOF,2.0*s.hk_,s.sole,True,1.4*s.hk_,s.LOW)
    def head(s,h,q):
        K=s.K; E=lambda *a:tuple(x*K for x in a); g=h.grp(); M=s.FC
        h.ell(E(1.0,.5,0),E(4.6,4.4,3.6),M,1.2*K,g); h.cone(E(2.6,.2,0),E(10.0,-1.7,0),3.3*K,1.95*K,M,1.5*K,g); h.ell(E(10.4,-1.7,0),E(1.7,2.0,2.1),s.MUZ,.7*K,g)
        ch=q.get('chew',0); j=h.at(E(4.2,-2.4,ch*.8),rz(-q['jaw'])); j.cone((0,0,0),E(5.6,-.2,0),1.8*K,1.35*K,M,.8*K)
        if q['jaw']>8: j.cone(E(1,1.1,0),E(5.6,.8,0),1.2*K,.9*K,MOUTH)
        if s.beard: h.chain([A(*E(7.0,-3.6,0)),A(*E(6.4,-6.4,0)),A(*E(5.0,-9.4,0))],[1.35*K,1.0*K,.3],s.HAIR,.5,h.grp())
        for z,e in((1,q['e1']),(-1,q['e2'])):
            a=A(*E(-1.2,2.0,3.0*z)); leaf(h,a,(-.30-e*.6,-.12+e*.55+q.get('flap',0),z),(.55,.6,.25*z),s.earL*K,2.1*K,s.EARM,PINK,th=1.0)
            if s.horns:
                p=[A(*E(.6,4.0,1.5*z)),A(*E(-.8,8.6,2.2*z)),A(*E(-4.4,10.6,3.4*z)),A(*E(-7.8,9.2,4.2*z))]; h.curve(p,1.35*K,.45*K,HORN,10,.4,h.grp())
            else: h.cone(E(.6,4.2,1.6*z),E(0,5.8,1.9*z),.95*K,.5*K,HORN,.3)
        peep(h,E(4.6,1.7,3.0),(.6,.25,.8),q['eye'],iris='e0aa30',white='fff2d0',lid='0c0a0c' if s.cn!='tan' else '1a1210')
        for z in(1,-1): h.stamp(A(*E(11.6,-.8,1.2*z)),(.8,.3,.5*z),['n'],{'n':'3a1c1e'},3)
        it=q.get('cloth',0)
        if it:                                                  # somebody's washing, hanging from the corner of the mouth
            d=h.R.T@A(0,-1,0); sw=q.get('swing',0); root=A(*E(8.6,-3.0,0)); side_=nrm(np.cross(d,A(0,0,1))); front=nrm(np.cross(side_,d))
            G=[[root+d*(i*4.2*K)+side_*(j*(1.2+i*.8)*K+sw*i*1.6)+front*(1.6+math.sin(j*2.2+i*1.1)*.9) for j in(-2,-1,0,1,2)] for i in range(5)]; G=np.array(G)
            h.sheet(G[:3],.55,CLOTH,.4); h.sheet(G[2:4],.55,CLOTHW,.4); h.sheet(G[3:],.55,CLOTH,.4)
    earL=7.4
    def tailf(s,n,q): n.curve(q['T'],s.tr[0],s.tr[1],s.COAT,6,.8)
    def coat(s,n,q):
        if s.udder_ and q.get('udder',1) and q['root'] is None and q['dy']>-9 and q['pitch']<30:
            u=-s.LEN*.52; f=q['F'](u); y=-s.trunk[1][3]-.8; g=n.grp(); f.ell((u,y,0),(4.4,3.6,4.2),PINK,1.0,g)
            for z in(1,-1): f.cone((u+.8,y-2.2,z*2.4),(u+1.4,y-5.4,z*2.8),1.15,.8,PINK,.5,g)
        r=np.random.default_rng(5)
        for i in range(10):                                     # a ridge of rougher hair along the spine
            u=r.uniform(-s.LEN*.8,s.LEN*.9); F=q['F'](u); F.cone((u,s.trunk[1][3]-2.2,0),(u-1.6,s.trunk[1][3]-.2,0),1.2*s.K,.3,s.HAIR,.8,q['g'])
    def tack(s,n,q):
        if not q.get('crate'): return
        ft=[q['fFN'],q['fFF']]; top=min(ft[0][1],ft[1][1]); x=(ft[0][0]+ft[1][0])/2+1.4; w=8.2; d=7.0; g=n.grp()
        if q['crate']==2: xs=[q['f'+k][0] for k in('FN','FF','HN','HF')]; x=(max(xs)+min(xs))/2+.6; w=(max(xs)-min(xs))/2+2.6
        n.plate(A(x,top/2,0),I3,[(-w,-top/2),(w,-top/2),(w,top/2-.4),(-w,top/2-.4)],d,.4,WOOD,0,g)
        for sx in(-1,1): n.plate(A(x+sx*(w-1.3),top/2,d+.5),I3,[(-1.2,-top/2),(1.2,-top/2),(1.2,top/2-.4),(-1.2,top/2-.4)],.5,.3,WOOD,0,n.grp())
        for sx in(-1,1):
            for yy in(2.4,top-2.6): n.stamp(A(x+sx*(w-1.3),yy,d+1.2),(0,0,1),['n'],{'n':'3a342c'},3)
class Kid(Goat):
    K=.8; hk_=.72; H=19.5; HH=20; LEN=7; tk_=3.0; trunk=[(-7,.2,4.6,5.2,4.4),(-1,-.4,5.6,5.8,5.0),(6.2,.2,4.6,5.6,4.6)]
    sh=(-.4,-2.6,2.4); hj=(-.4,-2.2,2.4); fl=(5.6,6.2,3.8); hl=(6.6,6.4,5.2); rf=(2.0,1.45,1.25,1.25); rh=(2.9,1.7,1.25,1.25); sole=2.4; nk=(1.4,2.0,7.4,3.4,2.8); ndeep=0
    tails=dict(up=[(0,0,0),(-1.2,1.4,0),(-1.8,3.4,0),(-1.6,5,0)],down=[(0,0,0),(-1.6,0,0),(-2.4,-1.6,0),(-2.5,-3.6,0)]); tr=(1.6,1.0); troot=(-3.8,2.6,0); cell=(88,80); gp=(42,14)
    st=dict(ne=56,hp=-18,tail='up',FN=(0,0),FF=(-1.8,0),HN=(-1.8,0),HF=(1.4,0)); stride=4.4; lift=3.8; horns=False; beard=False; udder_=False; earL=8.0
def rest_goat(s):
    f=s.H/30; m=merge; top=s.trunk[1][3]; L=dict(dy=-(s.HH-top-2.4*f),ne=48,hp=-24,udder=0,tail='down',**folds(s.H,9.6*f,10.4*f,2.0*f,True,1.05*f)); lie=lambda **a:m(L,a)
    graze=lambda **a:m(dict(ne=-50,hp=-58,nl=1.2,pitch=-4,FN=(4.6*f,0,-6),FF=(-4*f,0,8)),a); return f,m,lie,graze
def rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze=rest_goat(s); Y=lambda **a:D(W,**a)
    R=town(s,run=dict(ne=36,hp=-18,ear=.4,tk=.6),idle=dict(tk=1.4,e1=.4))
    up=dict(piv=-1,dy=-2,dx=-4,HN=(-1,0,14),HF=(5,0,14))
    on=dict(crate=1,piv=-1,pitch=24,dy=-1,dx=-6,FN=(9.6,11,40),FF=(11.4,11,30),HN=(-1,0,8),HF=(4,0,8),udder=1)
    wash=dict(cloth=1,ne=48,hp=-24)
    butt=dict(ne=-4,hp=-76,pitch=-6,FN=(4,0,-6),FF=(0,0,4),HN=(-3,0),HF=(3,0),e1=-.2,e2=-.2)
    sc=dict(bend=26,roll=-5,ns=38,ne=26,hs=72,hp=-20,eye='shut')
    R+=[('Trots',[D(W,ne=56,hp=-20,dy=1.6,FN=(4.6,4.6,56),HF=(4.6,3.4,-20),FF=(-6,2,40),HN=(-6,2,-30)),D(W,ne=54,hp=-22,dy=-.6,FN=(5,0,-10),HF=(4,0),FF=(-1,4.6,80),HN=(-1,3.6,-30)),
                 D(W,ne=56,hp=-20,dy=1.6,FF=(4.6,4.6,56),HN=(4.6,3.4,-20),FN=(-6,2,40),HF=(-6,2,-30)),D(W,ne=54,hp=-22,dy=-.6,FF=(5,0,-10),HN=(4,0),FN=(-1,4.6,80),HF=(-1,3.6,-30))],'6 6 6 6'),
     ('Bleats',[D(28,ne=56,hp=-6,jaw=6,e1=.2),D(28,ne=62,hp=8,jaw=30,ear=.35,eye='shut',dy=.4),D(28,ne=60,hp=4,jaw=24,ear=.35,eye='shut')],'7 16 10'),
     ('Chews the cud',[D(W+4,chew=0),D(W+4,chew=1,jaw=8),D(W+4,chew=-1,jaw=5,eye='half')],'9 9 9'),
     ('Browses',[Y(**graze()),Y(**graze(jaw=11,hp=-54)),Y(**graze(chew=1,ne=-44,hp=-52,dx=.8)),Y(**graze(chew=-1,ne=-48,hs=18,tk=1.4))],'12 9 9 10'),
     ('Rears up to reach',[D(W,piv=-1,pitch=16,dy=-3,dx=-2,FN=(7,6,60),FF=(9,5,50),HN=(-1,0,14),HF=(5,0,14),ne=60,hp=-14),D(W,**m(up,dict(pitch=46,FN=(14,20,84),FF=(17,25,66),ne=76,hp=-6,udder=0))),D(W,**m(up,dict(pitch=50,FN=(14,23,92),FF=(17,28,74),ne=84,hp=12,jaw=14,nl=1.1,udder=0))),D(W,**m(up,dict(pitch=48,FN=(14,22,88),FF=(17,26,70),ne=80,hp=2,chew=1,udder=0)))],'8 14 14 16'),
     ('Climbs up on a crate',[D(W,**on,ne=56,hp=-22),D(W,**on,ne=62,hp=-14,hs=34),D(W,**on,ne=58,hp=-8,jaw=22,eye='shut')],'30 30 14'),
     ('Eats the washing',[D(W+6,**wash,chew=1,jaw=4),D(W+6,**m(wash,dict(ne=52,hp=-18,chew=-1,jaw=7,swing=.8))),D(W+6,**m(wash,dict(ne=44,hp=-28,chew=1,jaw=3,swing=-.8,eye='half'))),D(W+6,**m(wash,dict(ne=54,hp=-10,hs=30,jaw=5,eye='happy')))],'10 10 10 24'),
     ('Lowers its horns',[D(W,**butt),D(W,**m(butt,dict(dx=-1.6,FN=(4,6,50),ne=-8))),D(W,**m(butt,dict(dx=3,pitch=-9,HN=(-6,1,-20),HF=(0,0),ne=-12,tk=1)))],'14 10 8'),
     ('Scratches',[D(W+6,**sc,HN=('j',(9,17,3),(10,9,5),(17,15,5),30)),D(W+6,**sc,HN=('j',(9,15.5,3),(9,7,5),(16,12,5),14))],'5 5'),
     ('Flicks its tail',[Y(tk=2.4,ta=14,ear=.2),Y(tk=-2.4,ta=14,e2=.5),Y(tk=1.2,ta=6,e1=-.4)],'5 5 5'),
     ('Turns to look',[D(W,ns=20,hs=50,ne=58),D(W,ns=20,hs=50,ne=58,hr=16,e1=.4),D(W,ns=20,hs=50,ne=58,eye='shut')],'40 30 6'),
     ('Shakes itself',[D(W+6,roll=11,bend=-8,hr=22,ne=34,e1=-.3,e2=.8,eye='shut',flap=.3,swing=1),D(W+6,roll=-11,bend=8,hr=-22,ne=34,e1=.8,e2=-.3,eye='shut',flap=-.3,swing=-1)],'4 4'),
     ('Startled',[D(W+6,dy=-3,ne=62,hp=-12,eye='wide',ear=-.2,wide=.4),D(W+6,dy=8,dx=-4,pitch=10,FN=(6,9,20),FF=(3,11,30),HN=(-4,6,-30),HF=(0,8,-20),ne=64,hp=-6,eye='wide',ear=-.4,jaw=18)],'6 12'),
     ('Lies down',[D(W+4,**lie()),D(W+4,**lie(chew=1,jaw=8)),D(W+4,**lie(chew=-1,jaw=4,eye='half')),D(W+4,**lie(hs=36,ns=12))],'10 10 10 40'),
     ('Asleep',[D(W+4,**lie(ne=-16,hp=-24,nl=.95,eye='shut',dy=lie()['dy']-.4)),D(W+4,**lie(ne=-18,hp=-22,nl=.95,eye='shut',dy=lie()['dy']-.9))],'56 56'),
     ('Held in time',[HELD(D(W+6,**m(wash,dict(ne=54,hp=-10,hs=30,jaw=5,eye='happy'))))],'hold')]
    return R
def kid_rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze=rest_goat(s); Y=lambda **a:D(W,**a)
    R=town(s,run=dict(ne=44,hp=-10,ear=.5,tk=1),idle=dict(tk=1.4,e1=.45))
    on=dict(crate=2,FN=(2,8,0),FF=(0,8,0),HN=('j',(3.2,19.6,2.8),(-2.2,16,2.8),(-.2,8,2.8),0),HF=('j',(4.2,19.6,2.8),(-1.2,16,2.8),(.8,8,2.8),0),dy=8.4)
    R+=[('Bounces stiff-legged',[Y(dy=-2.4,ne=56,FN=(1,0,0),HN=(0,0)),Y(dy=7,FN=(3,9,0),FF=(1,9,0),HN=(-1,9,0),HF=(1,9,0),ne=64,hp=-10,ear=-.3,flap=.6,eye='happy'),Y(dy=10,bend=16,FN=(4,12,10),FF=(2,12,10),HN=(-3,12,-10),HF=(0,12,-10),ne=60,hp=-12,ear=-.3,flap=.8,eye='happy'),Y(dy=-1,ne=50,pitch=-4,FN=(2,0,0),HN=(-2,0),ear=.4)],'6 7 8 6'),
     ('Leaps sideways',[D(W+14,dy=-3,ne=50,bend=20,hs=24),D(W+14,dy=9,roll=18,bend=26,pitch=10,FN=(3,10,30),FF=(1,11,40),HN=(-5,10,-50),HF=(-2,11,-40),ne=60,hs=30,hp=-6,flap=.8,eye='happy'),D(W+14,dy=11,roll=-20,bend=-22,pitch=-6,FN=(5,12,0),FF=(3,11,10),HN=(-6,13,-70),HF=(-3,12,-60),ne=52,hs=-20,flap=.8,eye='happy'),D(W+14,dy=-2,pitch=-8,FN=(2.6,0,-6),HN=(-1,5,-30),ne=46,ear=.5)],'7 8 8 8'),
     ('Bleats',[D(28,ne=62,hp=-2,jaw=6),D(28,ne=70,hp=14,jaw=32,ear=.35,eye='shut')],'6 16'),
     ('Drinks, tail going',[D(W+4,ne=28,hp=16,pitch=-4,dy=-1.2,jaw=8,tk=2.4,ta=20),D(W+4,ne=32,hp=22,pitch=-4,dy=-.6,jaw=4,tk=-2.4,ta=26,eye='shut'),D(W+4,ne=30,hp=18,pitch=-4,dy=-1.2,jaw=8,tk=0,ta=30,eye='shut')],'4 4 4'),
     ('Nibbles',[Y(**graze()),Y(**graze(jaw=14,hp=-52))],'9 9'),
     ('King of the crate',[D(W,**on,ne=60,hp=-18),D(W,**on,ne=66,hp=-6,hs=40),D(W,**on,ne=70,hp=8,jaw=30,eye='shut')],'30 30 14'),
     ('Butts at nothing',[D(W,ne=6,hp=-64,pitch=-8,FN=(3,0),HN=(-2,0),HF=(2,0),dx=-1.4),D(W,ne=18,hp=-52,pitch=6,dy=4,dx=3,FN=(5,5,30),FF=(4,6,30),HN=(-6,1,-20),eye='happy')],'14 10'),
     ('Looks up at you',[D(58,ne=68,hp=14,hs=32),D(58,ne=68,hp=14,hs=32,hr=20,e1=-.4),D(58,ne=68,hp=14,hs=32,eye='shut')],'40 40 6'),
     ('Lies down',[D(W+4,**lie()),D(W+4,**lie(hs=36,ns=10,flap=.4))],'50 30'),
     ('Asleep',[D(W+4,**lie(ne=-14,hp=-16,eye='shut')),D(W+4,**lie(ne=-16,hp=-14,eye='shut',dy=lie()['dy']-.5))],'56 56'),
     ('Held in time',[HELD(D(W+4,dy=10,bend=16,FN=(4,12,10),FF=(2,12,10),HN=(-3,12,-10),HF=(0,12,-10),ne=60,hp=-12,ear=-.3,flap=.8,eye='happy'))],'hold')]
    return R
if __name__=='__main__':
    import sys
    if 'kid' in sys.argv: main(__name__,'goat-kid','Goat kid',Kid,kid_rows,(150,110,84),('white','brown','tan','pied'),k=3)
    else: main(__name__,'milk-goat','Milk goat',Goat,rows,(130,84,48),('white','brown','tan','pied'),k=2)
