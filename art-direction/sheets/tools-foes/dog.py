"""Skip Dog: a gaunt yard hound with a rope collar. A Rest took bites out of it and left amber behind."""
from quad import *
R_='22130f 40261a 64402a 8a6040 b38a5e d8b98a'; CO0=fur(R_,.09); PALE=fur('5a4030 8a6a4c b8976c dcc297 f4e4c0',.06); DK=fur('140d10 2a1a18 44291f 63402c 85603f',.08)
def pc(l,q,n):
    l=l+(noise(q*[.25,.5,.5],1,3)-.5)*.2; br=(np.sin(q[:,0]*.75+noise(q,.2,8)*5+q[:,1]*.18)>.62)&(q[:,1]>-9)&(q[:,1]<8); be=(n[:,1]<-.45)&(np.abs(q[:,2])<7); c=cracks(q,.085,5); am=(c<1.0)&(np.hypot(q[:,0]+9,(q[:,1]+1)*.9)<9.5); hole=(np.hypot(q[:,0]+10,q[:,1]+1)+noise(q,.4,1)*2.5<5.2); ed=hole&(np.hypot(q[:,0]+10,q[:,1]+1)+noise(q,.4,1)*2.5>3.7)
    return l,[(br,DK),(be,PALE),(am,AMB_),(hole,HOLE),(ed,AMB_)]
HOLE=Mat('3a1606 5a2408 7a340a',glow=1,bias=.2); CO=Mat(R_,pat=pc)
class Dog(Q):
    COAT=CO; LEGM=CO0; PAW=PALE; H=33; HH=32; LEN=16; waist=4.6; rch=(8.8,10.2,6.8); rhip=(6.8,7.2,5.6); neck=(13,6.0,4.6); tail=[(0,0,0),(-6,1,0),(-11,-3,0),(-17,-2,0)]; tr=(1.9,.7); rf=(3.4,2.2,1.6,1.5); rh=(5.2,2.7,1.7,1.6)
    def head(s,h,q):
        g=h.grp(); h.ell((1.0,.6,0),(5.6,5.0,4.7),CO0,1.5,g); h.cone((4,-.6,0),(12.4,-1.6,0),3.2,1.9,CO0,1.6,g); h.ell((13.2,-.6,0),(1.6,1.4,1.5),DARK); h.cone((5,1.8,0),(10,.6,0),1.6,1.2,CO0,1,g)
        j=h.at((3.2,-3.0,0),rz(-q['jaw'])); g2=h.grp(); j.cone((0,0,0),(8.2,-.4,0),2.3,1.25,PALE,1,g2)
        if q['jaw']>8:
            j.cone((1,1.6,0),(7.6,1.0,0),1.5,.8,MOUTH)
            for x,z in((11.6,1.4),(9.6,1.7),(11.6,-1.4),(7.6,1.9)): h.cone((x,-2.6,z),(x+.1,-4.9,z*.95),.7,.25,BONE)
            for x,z in((7.4,1.0),(7.4,-1.0),(5.4,1.3)): j.cone((x,.9,z),(x+.2,2.6,z*.95),.6,.2,BONE)
        for z in(1,-1):
            e=q['ear']; a=A(-1.2,4.4,2.9*z); d=nrm(A(-.55-e*.9,1-e*.9,.42*z)); h.chain([a,a+d*4.4,a+d*(9 if z>0 else 6.4)+A(-1.2*(1+e),-.6 if z>0 else 0,0)],[2.0,1.6,.35],CO0 if z>0 else DK,.5)
        eye(h,(4.9,2.1,2.9),(.75,.2,.75),q['eye'],iris='ffb030',white='fff0b0')
        locks(h,[((-3,1.4,2.5*z),(-1,-.2,.4*z),5,1.7) for z in(-1,1)]+[((-3.4,3,0),(-1,.3,0),5,1.8),((-2,-2.4,3*z if (z:=1) else 0),(-.9,-.6,.3),4.6,1.5)],CO0,3)
    def coat(s,B,q):
        up=.5+q['ear']*0+.5*(q['jaw']>8); L=[]
        for i in range(9): t=i/8; x=17-t*31; L.append(((x,4.6-t*2.0+3.8*math.exp(-((x-12)/7)**2),0),(-.75,.55+.5*up,(-1)**i*.12),4.2+3.4*up*(1-t*.5),1.9))
        locks(B,L,DK,5); a=q['nb']; b=q['hd']; c=a*.42+b*.58; ax=nrm(b-a); B.ring(c,ax,5.6,1.05,ROPE,1.0,x=(0,0,1)); B.curve([c+A(1.2,-5.2,1.2),c+A(2.0,-9,1.6),c+A(1.0,-12.5,2.0)],.9,.7,ROPE,5); B.disc(c+A(2.6,-6.6,3.2),(.5,.1,1),2.3,.4,BRASS)
        if q['amb']: B.glow((-10,-1,8),15,.6*q['amb'],AMBC)
        locks(B,[((-7+k*2,-7.4,2*(-1)**k),(-.6,-1,0),3,1.2) for k in range(3)],PALE,2)
    def tailf(s,n,q): n.curve(q['T'],1.9,.9,CO0,8,.8); T=q['T']; locks(n,[(T[2]*(1-t)+T[3]*t,(T[3]-T[2])+A(0,-2,0),5,1.3) for t in(0,.5,1)],DK,7)
DG=Dog(); C=dict(yaw=34,pitch=10,size=(168,120),foot=(78,16),zoom=1.12)
D=lambda **k:render(quad(DG,k),**C)
def rows():
    idle=[D(neck=34,hp=-20,tail=0),D(neck=33,hp=-21,dy=-.7,tail=6),D(neck=32,hp=-22,dy=-1.1,tail=9,ear=.15),D(neck=33,hp=-20,dy=-.6,tail=4)]
    run=[D(pitch=4,dy=1,FN=(13,3,-15),FF=(16,6,-25),HN=(-13,2,45),HF=(-10,1,38),neck=22,hp=-8,tail=-28,arch=-1,ear=.8),
         D(pitch=-5,dy=-2,FN=(1,0,0),FF=(6,0,-8),HN=(-9,9,75),HF=(-13,11,85),neck=26,hp=-6,tail=-36,ear=.6),
         D(pitch=-7,dy=1,FN=(-12,5,70),FF=(-7,2,50),HN=(4,9,30),HF=(8,8,20),neck=30,hp=-8,tail=-30,arch=3.5,hip=4,ear=.5),
         D(pitch=6,dy=0,FN=(-3,12,85),FF=(2,10,75),HN=(9,1,-5),HF=(13,0,-8),neck=32,hp=-14,tail=-14,arch=4,hip=5,ear=.7),
         D(pitch=9,dy=2,FN=(9,12,40),FF=(13,14,30),HN=(-1,0,10),HF=(-5,0,25),neck=28,hp=-14,tail=-20,arch=1,ear=.9)]
    warn=[D(neck=14,hp=-2,dy=-4,pitch=-8,tail=-30,ear=.7,jaw=10,eye='angry'),D(neck=8,hp=4,dy=-6.5,pitch=-10,FN=(7,0),FF=(3,0),hip=1,tail=-42,ear=1,jaw=16,eye='angry'),D(neck=7,hp=5,dy=-7,dx=-1.5,pitch=-10,FN=(8.5,0),FF=(4.5,0),hip=1,tail=-46,ear=1,jaw=18,eye='angry')]
    bite=[D(dx=7,dy=3,pitch=10,FN=(12,13,20),FF=(9,11,35),HN=(-8,0,30),HF=(-5,0,24),neck=26,hp=8,jaw=44,ear=1,tail=-30,eye='angry'),
          D(dx=16,dy=1,pitch=2,FN=(11,4,-10),FF=(7,8,20),HN=(-17,1,50),HF=(-13,0,40),neck=6,hp=-12,nlen=1.25,jaw=36,ear=1,tail=-34,eye='angry'),
          D(dx=17,dy=-2,pitch=-3,FN=(6,0,-6),FF=(2,0,0),HN=(-15,2,50),HF=(-10,0,36),neck=0,hp=-20,nlen=1.25,jaw=3,ear=1,tail=-24,eye='angry'),
          D(dx=9,dy=-3,pitch=-6,FN=(5,0),FF=(1,0),HN=(-8,0),HF=(-2,0),neck=16,hp=-10,jaw=2,ear=.6,tail=-10)]
    rush=[D(dx=-4,dy=-8,pitch=-3,FN=(6,0),FF=(2,0),HN=(7,0),HF=(11,0),arch=3,neck=16,hp=0,tail=-44,ear=1,jaw=12,eye='angry'),run[0],
          D(pitch=2,dy=5,FN=(17,12,-10),FF=(21,14,-20),HN=(-17,8,60),HF=(-14,6,55),neck=12,hp=0,tail=-30,arch=-1,ear=1,jaw=34,nlen=1.15,eye='angry'),
          D(pitch=-12,dy=-1,FN=(8,0,-10),FF=(12,0,-14),HN=(-7,12,80),HF=(-11,13,80),neck=14,hp=-14,tail=-40,ear=1,jaw=28,nlen=1.1,eye='angry'),
          D(dx=4,pitch=-14,dy=-5,FN=(12,0,-18),FF=(8,0,-14),HN=(4,3,20),HF=(9,0,5),neck=40,hp=-26,tail=-10,ear=.5,arch=2)]
    hit=[D(dx=-7,pitch=14,dy=1,FN=(6,9,30),FF=(12,13,15),HN=(2,0),HF=(7,0),neck=80,hp=34,hy=20,jaw=26,ear=1,eye='shut',tail=30,roll=8)]
    st=[D(dy=-6,pitch=-4,FN=(5,0),FF=(-3,0),HN=(-5,0),HF=(6,0),wide=.45,neck=-8,hp=-42,jaw=16,ear=.9,eye='shut',tail=26,roll=5),D(dy=-7,pitch=-3,FN=(5,0),FF=(-3,0),HN=(-5,0),HF=(6,0),wide=.45,neck=-14,hp=-36,hy=16,jaw=20,ear=.8,eye='shut',tail=22,roll=-4)]
    de=[D(dy=-10,pitch=-14,FN=(10,0,-30),FF=(4,0,-20),neck=6,hp=-28,ear=1,eye='shut',tail=20),D(dy=-19,pitch=-3,FN=(17,0,-70),FF=(14,0,-70),HN=(9,0,-20),HF=(12,0,-20),neck=0,hp=-14,ear=1,eye='shut',tail=24,amb=.6),D(dy=-20.5,pitch=-2,FN=(18,0,-75),FF=(15,0,-75),HN=(10,0,-24),HF=(13,0,-24),neck=-14,hp=0,ear=.8,eye='shut',tail=30,amb=.35)]
    sk=[skip(run[0],[(0,.4,0),(.4,.66,-12),(.66,1,5)]),skip(run[2],[(0,.35,-9),(.35,.6,None),(.6,1,-4)]),skip(run[4],[(0,.55,-14),(.55,1,-3)])]
    return [('Idle','',idle,'11 11 11 11'),('Run','',run,'5 5 5 5 5'),('Skip step','the missing moments',sk,'4 4 4'),('Warning','ears back, low growl',warn,'6 8 8'),('Attack 1','bite',bite,'4 4 16 6'),('Attack 2','rush, warning included',rush,'20 5 12 6 14'),('Hit','',hit,'28'),('Held in time','',[held(bite[0])],'hold'),('Staggered','',st,'14 14'),('Defeated','lies down and gives up',de,'6 8 hold')]
if __name__=='__main__':
    import sheet; sheet.go('skip-dog','Skip Dog','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='the hit pose hides the face; the fur could use hand-placed strokes.',move=-3.4,fx=480)
