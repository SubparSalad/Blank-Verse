"""Stone Wolf: a hill wolf of Karstholm whose winter coat has filled with slate. Lean legs, a mantle of loose stone plates, pale eyes."""
from quad import *
R_='1e2028 363a46 565c68 7c838c a9aeb0 dcdcd4'; W0=fur(R_,.10); PALE=fur('5a565a 8c8686 b9b1a8 ddd5c6 f8f2e2',.07); DK=fur('101218 1e212a 333845 505763 757d86',.08)
SLATE=Mat('141a26 28323f 435160 667680 93a19f c9d0c4',gloss=.1,bias=-.12,gain=.86,pat=lambda l,q,n:l+(fbm(q,.4,3)-.5)*.34); MOSS=Mat('1a2614 34441f 57682c 84923c b4b85a')
def pw(l,q,n):
    l=l+(noise(q*[.25,.5,.5],1,3)-.5)*.22; return l,[((q[:,1]>3.5+noise(q,.3,4)*4)&(q[:,0]>-16),DK),((n[:,1]<-.4)&(np.abs(q[:,2])<7),PALE)]
class Wolf(Q):
    COAT=Mat(R_,pat=pw); LEGM=W0; PAW=PALE; H=36; HH=34; LEN=17.5; rch=(10.6,11.4,8.0); rhip=(7.6,8.0,6.4); waist=5.4; neck=(13,8.4,6.0); fl=(12,13,5.5); hl=(12.5,12.5,10); rf=(3.9,2.5,1.8,1.7); rh=(5.8,3.0,1.9,1.8); tail=[(0,0,0),(-6,0,0),(-12,-6,0),(-15,-14,0)]; tr=(2.6,1.6)
    def head(s,h,q):
        g=h.grp(); h.ell((1.0,.8,0),(6.4,5.6,5.6),W0,1.5,g); h.cone((4.4,-.8,0),(13.4,-2.4,0),3.6,2.1,W0,1.8,g); h.cone((5,-2.6,0),(12.6,-3.4,0),2.5,1.6,PALE,1); h.ell((14.6,-1.5,0),(1.7,1.5,1.7),DARK)
        j=h.at((3.6,-3.8,0),rz(-q['jaw'])); g2=h.grp(); j.cone((0,0,0),(9.0,-.6,0),2.4,1.35,PALE,1,g2)
        if q['jaw']>8:
            j.cone((1,1.7,0),(8.2,1.0,0),1.7,.9,MOUTH)
            for x,z in((12.8,1.5),(10.6,1.9),(12.8,-1.5),(8.4,2.1)): h.cone((x,-3.4,z),(x+.1,-6.2,z*.95),.8,.25,BONE)
            for x,z in((8.2,1.1),(8.2,-1.1),(6.0,1.4)): j.cone((x,.9,z),(x+.2,3.0,z*.95),.65,.2,BONE)
        for z in(1,-1):
            e=q['ear']; a=A(-1.4,4.6,3.3*z); d=nrm(A(-.35-e*1.1,1-e*.8,.34*z)); m=W0 if z>0 else DK; h.chain([a,a+d*4,a+d*9.4],[2.5,2.0,.3],m,.5); 
            if z>0: h.chain([a+A(.9,.6,.9),a+d*6+A(.8,0,.6)],[1.2,.4],PALE,.3)
            locks(h,[((-1,-1+k*-1.6,4.6*z),(-.9,-.5-.2*k,.35*z),6.5,2.2) for k in range(3)],PALE if z>0 else W0,3)
        eye(h,(5.4,2.4,3.4),(.75,.2,.75),q['eye'],iris='58d0c8',white='e8fff4',size=2)
    def coat(s,B,q):
        up=.35+.5*(q['jaw']>8); a,b=q['nb'],q['hd']; ax=nrm(b-a); L=[]
        for z in(1,-1):
            for i in range(6): t=i/5; c=a*(1-t*.8)+b*t*.8; L.append(((c[0]-1,c[1]-3.5,z*6.2),(-.7,-.75,.3*z),7,2.3))
        for i in range(4): L.append(((q['nb'][0]+3-i*1.2,q['nb'][1]-8-i*1.6,(-1)**i*2),(.1,-1,0),6.5,2.2))
        locks(B,L,PALE,8); locks(B,[((-8+k*2.2,-8,2.2*(-1)**k),(-.6,-1,0),3.4,1.3) for k in range(4)],PALE,2)
        # slate mantle, overlapping back to front
        r=np.random.default_rng(12)
        for i in range(6):
            for z in(-1,1,0):
                x=16.5-i*5.9-(3 if z==0 else 0)+r.uniform(-.6,.6); hump=3.2*math.exp(-((x-11)/9)**2); an=math.radians(z*54); Nn_=A(0,math.cos(an),math.sin(an)); lift=math.radians(9+up*22+r.uniform(-3,7)); T=nrm(A(-math.cos(lift),0,0)+Nn_*math.sin(lift)); Sd=nrm(np.cross(Nn_,T)); R=np.array([T,Sd,np.cross(T,Sd)]).T
                rad=(8.6+hump)*(1 if z==0 else .82); c=A(x,-.6,0)+Nn_*(rad-.4); w=r.uniform(4.6,5.6)*(1.1-i*.05); l=r.uniform(9.5,11.5)*(1.05-i*.06)
                B.plate(c,R,[(-1,-w*.62),(l*.5,-w*.8),(l*.92,-w*.32),(l,w*.16),(l*.62,w*.74),(-1,w*.6)],.7,.45,SLATE)
        for x,z in((3,3),(-9,4.4),(9,5.4)): B.ell((x,9.8-abs(z)*.6,z),(2.6,1.2,2.2),MOSS)
    def tailf(s,n,q): g=n.curve(q['T'],2.6,1.8,W0,8,.8); T=q['T']; locks(n,[(T[1]*(1-t)+T[3]*t,(T[3]-T[1])+A(0,0,(-1)**i*4),7.5,2.8) for i,t in enumerate((0,.25,.5,.75,1))],W0,7); locks(n,[(T[3],T[3]-T[2],7,2.2)],PALE,3)
WF=Wolf(); C=dict(yaw=34,pitch=10,size=(190,136),foot=(88,18),zoom=1.14)
D=lambda **k:render(quad(WF,k),**C)
def rows(D=D):
    idle=[D(neck=40,hp=-18,tail=0),D(neck=39,hp=-19,dy=-.7,tail=3),D(neck=38,hp=-20,dy=-1.1,tail=5,ear=.1),D(neck=39,hp=-18,dy=-.6,tail=2,hy=10)]
    run=[D(pitch=4,dy=1,FN=(14,3,-15),FF=(18,6,-25),HN=(-15,2,45),HF=(-11,1,38),neck=20,hp=-6,tail=-52,arch=-1,ear=.8),D(pitch=-5,dy=-2,FN=(1,0,0),FF=(6,0,-8),HN=(-10,10,75),HF=(-14,12,85),neck=24,hp=-6,tail=-60,ear=.6),D(pitch=-7,dy=1.5,FN=(-13,5,70),FF=(-7,2,50),HN=(4,10,30),HF=(9,9,20),neck=28,hp=-8,tail=-54,arch=3.5,hip=4,ear=.5),D(pitch=6,dy=0,FN=(-3,13,85),FF=(2,11,75),HN=(10,1,-5),HF=(14,0,-8),neck=30,hp=-14,tail=-40,arch=4,hip=5,ear=.7),D(pitch=9,dy=2,FN=(9,13,40),FF=(14,15,30),HN=(-1,0,10),HF=(-5,0,25),neck=26,hp=-14,tail=-46,arch=1,ear=.9)]
    warn=[D(neck=16,hp=-2,dy=-3,pitch=-6,tail=-40,ear=.7,jaw=10,eye='angry'),D(neck=8,hp=6,dy=-6.5,pitch=-9,FN=(7,0),FF=(2,0),hip=1,tail=-58,ear=1,jaw=20,eye='angry'),D(neck=6,hp=8,dy=-7.2,dx=-2,pitch=-9,FN=(9,0),FF=(4,0),hip=1,tail=-62,ear=1,jaw=24,eye='angry')]
    bite=[D(dx=8,dy=4,pitch=12,FN=(13,15,20),FF=(10,12,35),HN=(-9,0,32),HF=(-5,0,26),neck=26,hp=10,jaw=46,ear=1,tail=-46,eye='angry'),D(dx=18,dy=1,pitch=2,FN=(12,4,-10),FF=(8,9,20),HN=(-18,1,50),HF=(-14,0,42),neck=6,hp=-10,nlen=1.25,jaw=38,ear=1,tail=-50,eye='angry'),D(dx=19,dy=-2,pitch=-3,FN=(6,0,-6),FF=(2,0),HN=(-16,2,50),HF=(-11,0,36),neck=2,hp=-20,nlen=1.25,jaw=3,ear=1,tail=-40,eye='angry'),D(dx=16,dy=-3,pitch=-5,FN=(8,0,-10),FF=(3,0),HN=(-12,0,30),HF=(-8,0,20),neck=12,hp=-12,hy=26,nlen=1.1,jaw=4,ear=1,tail=-30,eye='angry'),D(dx=8,dy=-2,pitch=-4,FN=(4,0),FF=(0,0),HN=(-7,0),HF=(-1,0),neck=22,hp=-12,jaw=2,ear=.5,tail=-16)]
    rush=[D(dx=-5,dy=-8.5,pitch=-3,FN=(6,0),FF=(2,0),HN=(7,0),HF=(12,0),arch=3,neck=14,hp=2,tail=-64,ear=1,jaw=14,eye='angry'),run[0],D(pitch=2,dy=6,FN=(19,13,-10),FF=(23,15,-20),HN=(-19,9,60),HF=(-15,7,55),neck=12,hp=0,tail=-50,arch=-1,ear=1,jaw=36,nlen=1.15,eye='angry'),D(pitch=-12,dy=-1,FN=(9,0,-10),FF=(13,0,-14),HN=(-8,13,80),HF=(-12,14,80),neck=14,hp=-14,tail=-62,ear=1,jaw=28,nlen=1.1,eye='angry'),D(dx=4,pitch=-14,dy=-5,FN=(13,0,-18),FF=(8,0,-14),HN=(5,3,20),HF=(10,0,5),neck=40,hp=-26,tail=-20,ear=.5,arch=2)]
    howl=[D(neck=30,hp=-10,dy=-1,ear=.4,tail=-6),D(neck=60,hp=18,dy=-.4,pitch=3,ear=.9,jaw=6,eye='shut',tail=-14),D(neck=62,hp=40,dy=0,pitch=5,ear=1.1,jaw=17,eye='shut',tail=-20),D(neck=61,hp=42,dy=-.4,pitch=5,ear=1.1,jaw=13,eye='shut',tail=-16)]
    hit=[D(dx=-8,pitch=14,dy=1,FN=(6,10,30),FF=(13,14,15),HN=(2,0),HF=(8,0),neck=70,hp=30,hy=14,jaw=26,ear=1,eye='shut',tail=20,roll=8)]
    st=[D(dy=-6,pitch=-4,FN=(5,0),FF=(-3,0),HN=(-5,0),HF=(6,0),wide=.45,neck=0,hp=-36,jaw=16,ear=.9,eye='shut',tail=10,roll=5),D(dy=-7,pitch=-3,FN=(5,0),FF=(-3,0),HN=(-5,0),HF=(6,0),wide=.45,neck=-8,hp=-30,hy=16,jaw=20,ear=.8,eye='shut',tail=6,roll=-4)]
    de=[D(dy=-10,pitch=-14,FN=(10,0,-30),FF=(4,0,-20),neck=10,hp=-28,ear=1,eye='shut',tail=0),D(dy=-21,pitch=-3,FN=(19,0,-70),FF=(15,0,-70),HN=(9,0,-20),HF=(13,0,-20),neck=8,hp=-18,ear=1,eye='shut',tail=-22),D(dy=-22.5,pitch=-2,FN=(20,0,-75),FF=(16,0,-75),HN=(10,0,-24),HF=(14,0,-24),neck=-10,hp=4,ear=.8,eye='shut',tail=-26)]
    return [('Idle','',idle,'12 12 12 12'),('Run','',run,'5 5 5 5 5'),('Howl','calls the pack',howl,'8 8 24 14'),('Warning','stones rise along its back',warn,'6 8 10'),('Attack 1','bite and shake',bite,'4 4 12 8 6'),('Attack 2','rush, warning included',rush,'20 5 12 6 14'),('Hit','',hit,'28'),('Held in time','',[held(bite[0])],'hold'),('Staggered','',st,'14 14'),('Defeated','lies down and gives up',de,'6 8 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(neck=40,hp=-18),D(dx=8,dy=4,pitch=12,FN=(13,15,20),FF=(10,12,35),HN=(-9,0,32),HF=(-5,0,26),neck=26,hp=10,jaw=46,ear=1,tail=-46,eye='angry'),D(neck=62,hp=40,dy=0,pitch=5,ear=1.1,jaw=17,eye='shut',tail=-20),D(dy=-22.5,pitch=-2,FN=(20,0,-75),FF=(16,0,-75),HN=(10,0,-24),HF=(14,0,-24),neck=-10,hp=4,ear=.8,eye='shut',tail=-26)],z=4,cols=4)
    else: import sheet; sheet.go('stone-wolf','Stone Wolf','Chapter 2 foe. First pass, free method. # drawings.',rows(),C,rough='the stone plates shift a little between drawings.',move=-3.2,fx=480)
