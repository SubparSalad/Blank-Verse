"""Amber Elk: a tall old elk that a Rest closed over. Amber hangs in its antlers like lit leaves, and pieces of its walk are missing."""
from quad import *
R_='1c1420 382838 5c4450 8a6c68 b89888 e2cab0'; E0=fur(R_,.08); PALE=fur('5c4c50 8e7c78 bcaa9c e2d6c2 fbf4e2',.07); DK=fur('0f0c14 201a26 382d3a 574652 7a6470',.08); ANT=Mat('2c2026 544038 86684e b8966c e2c898',pat=lambda l,q,n:l+(noise(q,.5,2)-.5)*.2); HOOF=Mat('120e14 28222a 463c42 6c5e60')
HOLE=Mat('3a1606 5a2408 7a340a',glow=1,bias=.2); LEAF=Mat('b0480c e07a14 ffae32 ffd668 fff4c0',bias=.3,gain=.7,glow=1)
def pe(l,q,n):
    l=l+(noise(q*[.25,.5,.5],1,3)-.5)*.2; c=cracks(q,.07,5); am=(c<.8)&(np.hypot(q[:,0]+3,(q[:,1]+2)*.9)<16); d=np.hypot(q[:,0]+2,q[:,1]+1)+noise(q,.3,1)*4; hole=(d<6.6); ed=hole&(d>4.8)
    return l,[((n[:,1]<-.4)|(q[:,0]<-20),PALE),(am,AMB_),(hole,HOLE),(ed,AMB_)]
class Elk(Q):
    COAT=Mat(R_,pat=pe); LEGM=DK; H=52; HH=50; LEN=20; rch=(12,13.5,9.4); rhip=(10,10.6,8.4); waist=8.8; neck=(22,9.4,6.2); fl=(18,18,6); hl=(18,17,14); rf=(4.6,2.6,1.9,2.1); rh=(6.8,3.4,2.1,2.1); sw=5.8; hw=5.4; tail=[(0,3,0),(-4,1,0),(-6,-4,0)]; tr=(2.6,1.4)
    def foot(s,n,p,f,g,q,front):
        n.cone(p+A(0,4.4,0),p+A(0,6.8,0),2.7,2.2,PALE,.5)
        for z in(1.1,-1.1): n.cone(p+A(-.5,3.2,z),p+A(2.0,1.0,z*1.2),2.0,1.7,HOOF,.3)
    def head(s,h,q):
        g=h.grp(); h.ell((1,.6,0),(6.6,6.0,5.2),E0,1.6,g); h.cone((4,-1,0),(15.6,-4.6,0),4.2,3.0,E0,2.2,g); h.ell((17.0,-5.0,0),(2.6,2.7,2.9),DK,1); h.ell((18.8,-4.4,0),(1.1,1.2,2.0),DARK)
        j=h.at((6,-4.4,0),rz(-q['jaw'])); j.cone((0,0,0),(8.4,-2.4,0),2.5,1.8,PALE,.8)
        if q['jaw']>8: j.cone((1,1.6,0),(7.6,-.6,0),1.4,.9,MOUTH)
        r=np.random.default_rng(4); lit=q['amb']
        for z in(1,-1):
            tw=.95 if z>0 else .85; g=h.grp(); b=[(-1,5,2.2*z),(-6,12,8*z),(-13,20,13*z),(-13,31,14*z),(-5,40,13*z)]; P=h.curve(b,2.7,1.2,ANT,12,.8,g)
            sp=spline(b,12); tines=[(1,(9,6,3*z),2.0),(3,(11,7,2*z),2.0),(6,(-9,7,3*z),1.8),(7,(10,9,-1*z),1.9),(9,(-9,9,0),1.7),(10,(9,8,-2*z),1.6),(12,(6,6,-2*z),1.2)]
            for i,d,w in tines:
                a=sp[i]; m=a+A(*d)*.55*tw+A(0,-1.0,0); e_=a+A(*d)*tw+A(0,2.5,0); h.curve([a,m,e_],w,.4,ANT,4,.6,g)
                if q.get('leaf',1) and i>1:
                    for k,(u,sz) in enumerate(((.55,3.6),(.98,2.9))):
                        p=a+(e_-a)*u+A(r.uniform(-1,1),-2.0-r.uniform(0,2.6),r.uniform(-1,1)); sw=q.get('sway',0); h.cone(p+A(0,2.4,0),p+A(sw*3,-sz*.7,0),.6,sz*.52,LEAF if lit>.3 else Mat('4a2a18 7a4a22 a8702e c89848'),.3)
            if lit>.3: h.glow((-9,26,12*z),24,.42*lit,AMBC)
            e=q['ear']; a=A(-2.4,3.4,4.2*z); h.chain([a,a+A(-2.5-e*2,2.2-e*2,4.6*z),a+A(-4-e*4,2.4-e*4,9*z)],[1.8,2.3,.4],E0 if z>0 else DK,.5)
        eye(h,(5.4,2.4,3.7),(.7,.15,.75),q['eye'],iris='ffb030',white='fff0b0')
    def coat(s,B,q):
        a,b=q['nb'],q['hd']; L=[]; sw=q.get('sway',0)
        for z in(1,-1):
            for i in range(6): t=i/5; c=a*(1-t*.9)+b*t*.9; L.append(((c[0]+1.5,c[1]-4.4+t*1.4,z*4.4),(-.15-sw*.5,-1,.16*z),10-3*abs(t-.4),2.5))
            for i in range(5): t=i/4; c=a*(1-t*.8)+b*t*.8; L.append(((c[0]-5,c[1]+1.6,z*5.6),(-.7-sw*.4,-.8,.25*z),7,2.3))
        for i in range(4): L.append(((a[0]+5-i,a[1]-4-i*3,(-1)**i*2.2),(.05-sw*.4,-1,0),11,2.6))
        locks(B,L,DK,6); locks(B,[((15-i*4,8.4-i*.7,(-1)**i*2.4),(-1,-.12,(-1)**i*.3),8.5,2.7) for i in range(5)],DK,3); locks(B,[((8-i*5,-10,3*(-1)**i),(-.5,-1,0),4,1.6) for i in range(5)],PALE,4)
        if q['amb']: B.glow((-2,-1,10),18,.6*q['amb'],AMBC)
    def tailf(s,n,q): T=q['T']; locks(n,[(T[0],T[-1]-T[0]+A(0,0,k),8,2.6) for k in(-1.4,0,1.4)],PALE,7)
EL=Elk(); C=dict(yaw=32,pitch=10,size=(228,196),foot=(100,20),zoom=1.06)
D=lambda **k:render(quad(EL,k),**C)
AR=dict(D=D)
def rows():
    idle=[D(neck=58,hp=-16),D(neck=57,hp=-17,dy=-.7,sway=.1),D(neck=56,hp=-18,dy=-1.1,ear=.25,sway=.16),D(neck=57,hp=-17,dy=-.6,sway=.06)]
    walk=[D(FN=(13,0),FF=(-11,0,10),HN=(-11,0,10),HF=(13,0),neck=54,hp=-16,dy=-1,sway=.1),D(FN=(4,0),FF=(0,10,60),HN=(-3,8,45),HF=(4,0),neck=58,hp=-18,dy=.8,sway=.16),D(FN=(-11,0,10),FF=(13,0),HN=(13,0),HF=(-11,0,10),neck=54,hp=-16,dy=-1,sway=.05),D(FN=(0,10,60),FF=(4,0),HN=(4,0),HF=(-3,8,45),neck=58,hp=-18,dy=.8,sway=.1)]
    warn=[D(neck=36,hp=-30,dy=-1.5,pitch=-3,FN=(6,12,60),ear=.7,eye='angry',sway=.1),D(neck=14,hp=-50,dy=-4,pitch=-7,FN=(3,0),ear=1,eye='angry',sway=.3,amb=1.4),D(neck=11,hp=-54,dy=-4.6,pitch=-7,FN=(-5,2,30),ear=1,eye='angry',sway=.4,amb=1.8,dx=-2)]
    horn=[D(dx=8,dy=0,pitch=-8,FN=(15,9,15),FF=(10,7,25),HN=(-12,0,34),HF=(-7,0,28),neck=4,hp=-58,ear=1,eye='angry',sway=.5),D(dx=20,dy=-6,pitch=-11,FN=(12,0,-12),FF=(5,0),HN=(-20,3,50),HF=(-14,0,42),neck=-6,hp=-58,nlen=1.12,ear=1,eye='angry',sway=.7,amb=1.5),D(dx=21,dy=0,pitch=9,FN=(8,0),FF=(2,0),HN=(-18,0,42),HF=(-10,0,30),neck=58,hp=14,nlen=1.12,ear=.8,jaw=14,eye='angry',sway=-.3,amb=1.3),D(dx=20,dy=-1,pitch=6,FN=(8,0),FF=(2,0),HN=(-17,0,40),HF=(-10,0,28),neck=52,hp=4,hy=14,nlen=1.1,ear=.7,eye='angry',sway=.2),D(dx=10,dy=-1,pitch=1,FN=(5,0),FF=(-1,0),HN=(-9,0,12),HF=(-3,0),neck=54,hp=-12,ear=.4,sway=.1)]
    rush=[D(dx=-7,dy=-7,pitch=-5,FN=(9,0),FF=(3,0),HN=(7,0),HF=(12,0),arch=2,neck=12,hp=-50,ear=1.1,eye='angry',amb=1.5),D(dy=3,pitch=4,FN=(21,12,-10),FF=(27,14,-18),HN=(-20,4,50),HF=(-15,2,44),neck=8,hp=-50,ear=1,eye='angry',sway=.7),D(dy=-2,pitch=-7,FN=(3,0,0),FF=(10,0,-8),HN=(-13,15,75),HF=(-18,16,80),neck=8,hp=-50,ear=1,eye='angry',sway=.6),D(dy=0,pitch=3,FN=(-6,17,80),FF=(1,14,70),HN=(12,2),HF=(18,0),arch=3.5,hip=4,neck=8,hp=-52,ear=1,eye='angry',sway=.5),D(dx=8,dy=-5,pitch=-10,FN=(17,0,-18),FF=(11,0,-14),HN=(7,3,14),HF=(12,0),neck=48,hp=-20,ear=.5,sway=-.5)]
    hit=[D(dx=-9,dy=2,pitch=12,FN=(11,17,30),FF=(18,21,20),HN=(3,0),HF=(9,0),neck=74,hp=18,hy=12,jaw=22,ear=.4,eye='shut',roll=6,sway=-.6,amb=.8)]
    st=[D(dy=-5,pitch=-4,wide=.6,FN=(7,0),FF=(-3,0),HN=(-6,0),HF=(7,0),neck=12,hp=-34,hy=14,jaw=12,ear=.9,eye='shut',roll=5,amb=.5),D(dy=-6,pitch=-4,wide=.6,FN=(7,0),FF=(-3,0),HN=(-6,0),HF=(7,0),neck=8,hp=-28,hy=-10,jaw=14,ear=.8,eye='shut',roll=-4,amb=.8)]
    de=[D(dy=-15,pitch=-15,FN=(3,2,85),FF=(9,2,80),neck=40,hp=-22,ear=.6,eye='shut',amb=.7),D(dy=-32,pitch=-2,FN=(27,1,-80),FF=(22,1,-80),HN=(12,0,-18),HF=(16,0,-18),neck=44,hp=-24,ear=.6,eye='shut',amb=.4),D(dy=-33.5,pitch=-1,FN=(28,1,-82),FF=(23,1,-82),HN=(13,0,-20),HF=(17,0,-20),neck=20,hp=-14,ear=.3,eye='shut',amb=.32)]
    sk=[skip(walk[0],[(0,.3,0),(.3,.62,-16),(.62,1,7)]),skip(walk[2],[(0,.34,-12),(.34,.6,None),(.6,1,-5)]),skip(rush[1],[(0,.5,-20),(.5,1,-4)])]
    return [('Idle','amber leaves sway',idle,'14 14 14 14'),('Walk','',walk,'9 9 9 9'),('Skip step','the missing moments',sk,'4 4 4'),('Warning','antlers down and lit',warn,'10 10 14'),('Attack 1','antler sweep',horn,'5 4 16 8 8'),('Attack 2','charge, warning included',rush,'22 5 5 5 14'),('Hit','',hit,'28'),('Held in time','',[held(horn[1])],'hold'),('Staggered','',st,'14 14'),('Defeated','lies down, the leaves dim',de,'8 10 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(neck=58,hp=-16),D(dx=20,dy=-6,pitch=-11,FN=(12,0,-12),FF=(5,0),HN=(-20,3,50),HF=(-14,0,42),neck=-6,hp=-58,nlen=1.12,ear=1,eye='angry',sway=.7,amb=1.5),D(dy=3,pitch=4,FN=(21,12,-10),FF=(27,14,-18),HN=(-20,4,50),HF=(-15,2,44),neck=8,hp=-50,ear=1,eye='angry',sway=.7),D(dy=-33.5,pitch=-1,FN=(28,1,-82),FF=(23,1,-82),HN=(13,0,-20),HF=(17,0,-20),neck=20,hp=-14,ear=.3,eye='shut',amb=.32)],z=4,cols=4)
    else: import sheet; sheet.go('amber-elk','Amber Elk','Chapter 5 foe. First pass, free method. # drawings.',rows(),C,spoiler='SPOILER: chapter 5',rough='the antlers cross the body when the head is down.',move=-2.6,fx=470)
