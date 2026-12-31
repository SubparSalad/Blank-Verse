"""Tusker: a great bristled boar of the Karstholm woods. One tusk is broken and somebody, once, bound it in brass."""
from quad import *
R_='1e1210 38211a 5a3726 805236 aa7650 d2a478'; B0=fur(R_,.12); DK=fur('0f0a0c 1f1516 33231f 4e3528 6e4e38',.10); PALE=fur('4a3228 74523c a07a58 c8a47c e6cca4',.08); SNT=Mat('4a2626 7a4440 a96a5e d2988a eec4b2',bias=.06); HOOF=Mat('120e10 28201f 453836 6a5852'); MOSS=Mat('1a2614 34441f 57682c 84923c')
IV=Mat('6a5236 a08455 d2b884 f2e2b6 fffbe4',gloss=.3,bias=.08)
def pb(l,q,n):
    l=l+(noise(q*[.3,.5,.5],1,3)-.5)*.30; return l,[((q[:,1]>4.5+noise(q,.3,4)*4),DK),((n[:,1]<-.45),PALE)]
class Boar(Q):
    COAT=Mat(R_,pat=pb); LEGM=DK; H=33; HH=28; LEN=18; rch=(13,14,10.4); rhip=(10,10.4,8.6); waist=9.6; neck=(8,11.5,9.0); fl=(9.5,9.5,4.5); hl=(10,9,7.5); rf=(4.6,2.8,2.0,2.1); rh=(6.6,3.4,2.1,2.1); sw=6.0; hw=5.6; tail=[(0,2,0),(-5,1,0),(-7,-3,0),(-6,-7,0)]; tr=(1.4,.8)
    def foot(s,n,p,f,g,q,front):
        for z in(1.1,-1.1): n.cone(p+A(-.4,2.6,z),p+A(1.7,.9,z*1.15),1.8,1.5,HOOF,.3)
    def head(s,h,q):
        g=h.grp(); h.ell((1.5,.4,0),(8.4,8.0,7.6),B0,2,g); h.cone((6,-1.6,0),(16.6,-5.6,0),5.6,3.7,B0,2.5,g); h.disc((19.2,-6.4,0),nrm((1,-.32,0)),4.2,1.3,SNT,.8); [h.ell((20.4,-6.6,z),(.7,1.1,.9),DARK) for z in(1.6,-1.6)]
        j=h.at((8,-6.0,0),rz(-q['jaw']-14)); g2=h.grp(); j.cone((-1,0,0),(9.0,.4,0),3.4,2.2,PALE,1.2,g2)
        if q['jaw']>8: j.cone((1,2.4,0),(8.0,1.7,0),1.8,1.1,MOUTH)
        # tusks: far one whole, near one broken and capped
        j.curve([(5.4,1.4,-3.2),(8.0,3.0,-6.0),(9.0,8.0,-7.0),(6.6,12.6,-6.6)],1.8,.35,IV,8); j.curve([(5.4,1.4,3.2),(8.4,2.8,6.2),(9.6,7.4,7.2)],2.0,1.55,IV,6); j.cone((9.2,5.4,7.0),(9.7,8.0,7.3),2.15,2.1,BRASS); j.cone((7.6,2.6,5.6),(8.6,3.4,6.4),2.25,2.2,BRASS)
        for z in(1,-1): h.curve([(9.6,-4.4,3.6*z),(11.6,-3.8,5.6*z),(12.4,-.6,6.0*z)],1.3,.4,IV,5)
        for z in(1,-1):
            e=q['ear']; a=A(-2.2,6.4,5.0*z); d=nrm(A(-.5-e*.9,1-e*.8,.6*z)); m=B0 if z>0 else DK; h.chain([a,a+d*5,a+d*(10 if z>0 else 9)+A(1.4*(1-e),-1.4*(1-e),0)],[3.0,2.4,.4],m,.6); 
            if z>0: h.chain([a+A(1,.6,1.2),a+d*6+A(.9,0,.9)],[1.4,.5],SNT,.3)
        eye(h,(7.4,2.6,5.2),(.6,.25,.8),q['eye'],iris='f0a030',white='fff2c8')
        up=.5*(q['jaw']>8)+q['ear']*.5; locks(h,[((-2+i*2.4,7.8-i*.7,0),(-.7+up*.3,1,.1*(-1)**i),5.4+3.5*up,1.7) for i in range(4)],DK,3)
    def coat(s,B,q):
        up=.3+.6*q['ear']; L=[]
        for i in range(14):
            t=i/13; x=20-t*42; y=(8.6+4.4*math.exp(-((x-13)/10)**2)-t*2.6); L.append(((x,y,0),(-.85+.3*up,.55+.6*up,(-1)**i*.16),7+5*up*(1-t*.6),2.2))
        locks(B,L,DK,5,jit=.12)
        for z in(1,-1): locks(B,[((15-i*4.6,3.5-(i%2)*4,z*(9.6-abs(i-2)*.5)),(-1,-.45,.18*z),6.6,2.3) for i in range(8)],B0,8); locks(B,[((14-i*5,-9.4+(i>3)*2,z*4),(-.5,-1,0),5,2.0) for i in range(7)],PALE if z>0 else B0,4)
        for x,z,r in((8,5.5,3.6),(3,8.2,2.2),(-9,6.6,2.8)): B.ell((x,9.2-abs(z)*.35,z),(r,1.3,r*.8),MOSS)
    def tailf(s,n,q): n.curve(q['T'],1.4,.8,DK,8,.8); T=q['T']; locks(n,[(T[3],T[3]-T[2],5,1.5),(T[3],T[3]-T[2]+A(-1,0,0),4,1.3)],DK,7)
BO=Boar(); C=dict(yaw=34,pitch=10,size=(190,132),foot=(84,18),zoom=1.12)
D=lambda **k:render(quad(BO,k),**C)
def rows():
    idle=[D(neck=4,hp=-14),D(neck=2,hp=-16,dy=-.7,tail=10),D(neck=0,hp=-19,dy=-1.1,jaw=5,ear=.15),D(neck=2,hp=-16,dy=-.6,tail=-8)]
    walk=[D(FN=(9,0),FF=(-8,0,10),HN=(-8,0,10),HF=(9,0),neck=2,hp=-16,dy=-.8,ear=.2),D(FN=(2,0),FF=(1,6,45),HN=(-1,5,40),HF=(2,0),neck=5,hp=-14,dy=.7,ear=.35),D(FN=(-8,0,10),FF=(9,0),HN=(9,0),HF=(-8,0,10),neck=2,hp=-16,dy=-.8,ear=.2),D(FN=(1,6,45),FF=(2,0),HN=(2,0),HF=(-1,5,40),neck=5,hp=-14,dy=.7,ear=.35)]
    warn=[D(neck=-12,hp=-30,dy=-1.5,pitch=-3,FN=(5,6,50),ear=.7,eye='angry',jaw=6),D(neck=-20,hp=-38,dy=-2.6,pitch=-6,FN=(1,0),ear=1,eye='angry',jaw=12),D(neck=-22,hp=-40,dy=-3,pitch=-6,FN=(-4,1.5,30),ear=1.1,eye='angry',jaw=14,dx=-2)]
    horn=[D(dx=8,dy=-1,pitch=-8,FN=(12,5,10),FF=(8,3,20),HN=(-10,0,34),HF=(-6,0,28),neck=-26,hp=-44,ear=1,eye='angry',jaw=8),D(dx=18,dy=-3,pitch=-9,FN=(8,0,-8),FF=(4,0),HN=(-17,2,50),HF=(-12,0,42),neck=-24,hp=-40,nlen=1.2,ear=1,eye='angry',jaw=8),D(dx=19,dy=2,pitch=12,FN=(6,2,10),FF=(2,0),HN=(-15,0,42),HF=(-9,0,30),neck=40,hp=34,nlen=1.25,ear=.9,jaw=20,eye='angry'),D(dx=19,dy=1,pitch=9,FN=(6,0),FF=(2,0),HN=(-15,0,40),HF=(-9,0,28),neck=36,hp=24,hy=16,nlen=1.2,ear=.8,jaw=14,eye='angry'),D(dx=10,dy=-1,pitch=2,FN=(4,0),FF=(-1,0),HN=(-8,0,12),HF=(-3,0),neck=6,hp=-12,ear=.5,eye='angry')]
    rush=[D(dx=-7,dy=-5,pitch=-5,FN=(8,0),FF=(3,0),HN=(5,0),HF=(9,0),arch=1.5,neck=-22,hp=-36,ear=1.1,eye='angry',jaw=10),D(dy=2,pitch=4,FN=(15,8,-10),FF=(19,10,-18),HN=(-14,3,50),HF=(-11,1,44),neck=-16,hp=-30,ear=1,eye='angry',jaw=8),D(dy=-1,pitch=-7,FN=(2,0,0),FF=(7,0,-8),HN=(-9,9,75),HF=(-13,10,80),neck=-18,hp=-30,ear=1,eye='angry',jaw=8),D(dy=0,pitch=3,FN=(-4,9,80),FF=(1,8,70),HN=(9,1),HF=(13,0),arch=2.5,hip=3,neck=-16,hp=-32,ear=1,eye='angry',jaw=8),D(dx=6,dy=-3,pitch=-10,FN=(13,0,-18),FF=(9,0,-14),HN=(5,2,14),HF=(9,0),neck=10,hp=-6,ear=.5)]
    hit=[D(dx=-7,dy=2,pitch=13,FN=(8,10,30),FF=(13,13,20),HN=(2,0),HF=(7,0),neck=46,hp=24,hy=14,jaw=26,ear=.8,eye='shut',roll=7)]
    st=[D(dy=-3,pitch=-4,wide=.5,FN=(5,0),FF=(-2,0),HN=(-4,0),HF=(5,0),neck=-30,hp=-30,hy=14,jaw=14,ear=.8,eye='shut',roll=6),D(dy=-3.8,pitch=-4,wide=.5,FN=(5,0),FF=(-2,0),HN=(-4,0),HF=(5,0),neck=-34,hp=-24,hy=-10,jaw=18,ear=.7,eye='shut',roll=-5)]
    de=[D(dy=-8,pitch=-12,FN=(5,0,60),FF=(9,0,55),neck=-6,hp=-20,ear=.6,eye='shut',jaw=6),D(dy=-13,pitch=-2,FN=(13,0,-60),FF=(11,0,-60),HN=(8,0,-16),HF=(11,0,-16),neck=-18,hp=-14,ear=.6,eye='shut'),D(dy=-14,pitch=-1,FN=(14,0,-64),FF=(12,0,-64),HN=(9,0,-18),HF=(12,0,-18),neck=-26,hp=8,ear=.3,eye='shut',jaw=8)]
    return [('Idle','snuffles',idle,'14 14 12 12'),('Walk','trot',walk,'7 7 7 7'),('Warning','paws, bristles go up',warn,'10 10 12'),('Attack 1','tusk toss',horn,'5 4 14 8 8'),('Attack 2','charge, warning included',rush,'24 5 5 5 14'),('Hit','',hit,'28'),('Held in time','',[held(horn[2])],'hold'),('Staggered','',st,'14 14'),('Defeated','flops down in a sulk',de,'6 8 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(neck=4,hp=-14),D(neck=-20,hp=-38,dy=-2.6,pitch=-6,FN=(1,0),ear=1,eye='angry',jaw=12),D(dx=19,dy=2,pitch=12,FN=(6,2,10),FF=(2,0),HN=(-15,0,42),HF=(-9,0,30),neck=40,hp=34,nlen=1.25,ear=.9,jaw=20,eye='angry'),D(dy=-14,pitch=-1,FN=(14,0,-64),FF=(12,0,-64),HN=(9,0,-18),HF=(12,0,-18),neck=-26,hp=8,ear=.3,eye='shut',jaw=8)],z=4,cols=4)
    else: import sheet; sheet.go('tusker','Tusker','Chapter 2 foe. First pass, free method. # drawings.',rows(),C,rough='the bristles could use hand-placed strokes.',move=-2.2,fx=470)
