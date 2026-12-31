"""Hill Goat: a shaggy, short-tempered goat with great ridged horns."""
from quad import *
R_='4a3a34 7d6a58 ad9878 d4c096 efe0b8 fffbe8'; W=fur(R_,.10,bias=.15); GR=fur('201a1c 3c3234 5e5150 857573 ab9c94',.08); HORN=Mat('241a18 463630 6e5a4a 9a8268 c8b08c',pat=lambda l,q,n:l)
HOOF=Mat('1a1416 322a2c 544a4a 7a6e6a')
def pw(l,q,n):
    l=l+(noise(q*[.35,.25,.6],1,3)-.5)*.24; return l,[((q[:,0]<-9+noise(q,.3,4)*6)&(q[:,1]>-6),GR)]
class Goat(Q):
    COAT=W.w(pw); LEGM=GR; H=33; HH=34; LEN=14.5; rch=(9.6,11,8.2); rhip=(8.8,9.4,7.6); waist=8.4; neck=(12,7.2,5.4); fl=(10,12,6); hl=(12,11.5,10); rf=(3.6,2.2,1.7,1.9); rh=(5.6,2.9,1.9,2.0); tail=[(0,3,0),(-3,7,0),(-6,9,0)]; tr=(2.4,1.2)
    def foot(s,n,p,f,g,q,front):
        for z in(.95,-.95): n.cone(p+A(-.4,2.9,z),p+A(1.6,.9,z*1.15),1.7,1.5,HOOF,.3)
    def head(s,h,q):
        g=h.grp(); h.ell((.6,.8,0),(5.2,5.2,4.4),W,1.5,g); h.cone((3.4,-.8,0),(10.6,-3.4,0),3.5,2.5,W,2,g); h.ell((11.4,-3.6,0),(2.0,2.1,2.2),Mat('4a3230 7a5650 a88078 cfa89a'),.8,g)
        j=h.at((5.0,-3.6,0),rz(-q['jaw'])); j.cone((0,0,0),(5.0,-1.8,0),2.0,1.5,W,.8)
        if q['jaw']>8: j.cone((1,1.4,0),(5.0,-.2,0),1.2,.8,MOUTH)
        jb=h.P((8.4,-5.6,0)); sw=q['beard'] if 'beard' in q else 0
        for k in range(5): h.chain([(7.6-k*.9,-5.4,(k%2-.5)*2.2),(7.2-k*1.0-sw,-9.5,(k%2-.5)*2.4),(6.4-k*1.1-sw*2.4,-12.5+abs(k-2)*1.2,(k%2-.5)*1.4)],[1.5,1.1,.25],W,.4)
        for z in(1,-1):
            pts=[(-.4,4.6,2.0*z),(-3.6,11.5,3.6*z),(-10.5,13.0,5.6*z),(-14.6,7.0,7.6*z),(-12.0,1.6,9.6*z)]; g=h.grp(); P=spline(pts,15)
            for i in range(len(P)-1): t=i/14; r=3.1*(1-t)**.75+.5; h.cone(P[i],P[i+1],r*(1.10 if i%2 else .92),r*(1.0 if i%2 else .9),HORN,.15,g)
            e=q['ear']; h.chain([(-1.6,2.0,4.0*z),(-3.4-e*2,1.0-e*1.5+q.get('flop',0),8.0*z),(-4.6-e*3,-1.6-e,10.4*z)],[1.7,1.9,.5],GR,.5)
        eye(h,(4.0,2.2,2.7),(.7,.15,.75),q['eye'],iris='e0a030',white='3a2418')
        locks(h,[((1.6,5.0,z),(1,.2,.1*z),4.6,1.6) for z in(-1.6,0,1.6)],W,4)
    def coat(s,B,q):
        L=[]; sw=q.get('sway',0)
        for z in(1,-1):
            for i in range(9): t=i/8; x=13-t*27; L.append(((x,-3.6-math.sin(t*3.14)*1.2,z*(6.4-abs(t-.45)*1.4)),(-.35-sw,-1,.12*z),8.8-abs(t-.4)*3,2.3))
            for i in range(6): t=i/5; L.append(((11-t*24,3.6,z*6.6),(-.8-sw,-.7,.25*z),5.5,2.0))
        for i in range(6): L.append(((12-i*5,6.6-(i>3)*.6,0),(-1,.12,(-1)**i*.3),5,2.0))
        for z in(-1,0,1): L.append(((17.2,-2.5,3.2*z),(.1-sw,-1,.1*z),8.5,2.3))
        locks(B,L,s.COAT,6)
        a,b=q['nb'],q['hd']; c=a*.45+b*.55; ax=nrm(b-a); B.ring(c,ax,6.2,1.0,LEATHER,1.0,x=(0,0,1)); bl=c+A(3.4,-6.2,1.0); o=B.at(bl,rz(-q['pitch']+sw*20)); o.cone((0,0,0),(0,-3.6,0),1.6,2.7,BRASS); o.ell((0,-4.5,0),1.0,DARK)
    def tailf(s,n,q): locks(n,[(q['T'][0],q['T'][-1]-q['T'][0]+A(0,0,k),7.5,2.3) for k in(-1.4,0,1.4)],W,7)
G=Goat(); C=dict(yaw=33,pitch=10,size=(168,136),foot=(76,16),zoom=1.12)
D=lambda **k:render(quad(G,k),**C)
def rows():
    idle=[D(neck=62,hp=-16),D(neck=60,hp=-17,dy=-.6),D(neck=58,hp=-19,dy=-.9,jaw=9,ear=.2),D(neck=59,hp=-18,dy=-.6,jaw=3)]
    walk=[D(FN=(8,0),FF=(-7,0,10),HN=(-7,0,10),HF=(8,0),neck=56,hp=-16,dy=-.6),D(FN=(2,0),FF=(1,6,45),HN=(-1,5,40),HF=(2,0),neck=60,hp=-18,dy=.6,sway=.12),D(FN=(-7,0,10),FF=(8,0),HN=(8,0),HF=(-7,0,10),neck=56,hp=-16,dy=-.6),D(FN=(1,6,45),FF=(2,0),HN=(2,0),HF=(-1,5,40),neck=60,hp=-18,dy=.6,sway=-.08)]
    warn=[D(neck=34,hp=-34,dy=-1.5,pitch=-4,FN=(4,6,50),ear=.8,eye='angry'),D(neck=20,hp=-52,dy=-2.5,pitch=-6,FN=(1,0,0),ear=1,eye='angry',sway=.2),D(neck=18,hp=-54,dy=-2.6,pitch=-6,FN=(-3,1.5,30),ear=1,eye='angry',sway=.25)]
    horn=[D(dx=5,dy=2,pitch=-6,FN=(12,9,20),FF=(8,7,30),HN=(-9,0,34),HF=(-6,0,28),neck=16,hp=-58,ear=1,eye='angry',sway=.5),
          D(dx=16,dy=-2,pitch=-10,FN=(9,0,-8),FF=(4,0),HN=(-16,2,50),HF=(-12,0,42),neck=4,hp=-62,nlen=1.12,ear=1,eye='angry',sway=.7),
          D(dx=17,dy=1,pitch=8,FN=(7,0),FF=(2,0),HN=(-15,0,42),HF=(-9,0,30),neck=62,hp=22,nlen=1.15,ear=.8,jaw=14,eye='angry',sway=.3),
          D(dx=9,dy=-.6,pitch=2,FN=(4,0),FF=(-1,0),HN=(-8,0,12),HF=(-3,0),neck=58,hp=-6,ear=.5,eye='angry')]
    rush=[D(dx=-5,dy=-4,pitch=-4,FN=(6,0),FF=(1,0),HN=(5,0),HF=(9,0),arch=1.5,neck=20,hp=-50,ear=1,eye='angry'),
          D(dy=2,pitch=3,FN=(15,8,-10),FF=(19,10,-18),HN=(-14,3,50),HF=(-11,1,44),neck=14,hp=-56,ear=1,eye='angry',sway=.7),
          D(dy=-1,pitch=-6,FN=(2,0,0),FF=(7,0,-8),HN=(-9,10,75),HF=(-13,11,80),neck=12,hp=-56,ear=1,eye='angry',sway=.6),
          D(dy=0,pitch=3,FN=(-4,11,80),FF=(1,9,70),HN=(9,1),HF=(13,0),arch=2.5,hip=3,neck=14,hp=-56,ear=1,eye='angry',sway=.5),
          D(dx=5,dy=-3,pitch=-10,FN=(12,0,-18),FF=(8,0,-14),HN=(5,2,14),HF=(9,0),neck=50,hp=-22,ear=.5,sway=-.5)]
    hit=[D(dx=-7,dy=2,pitch=15,FN=(8,11,30),FF=(13,15,20),HN=(2,0),HF=(7,0),neck=84,hp=26,hy=14,jaw=24,ear=.2,eye='shut',roll=6,sway=-.5)]
    st=[D(dy=-3,pitch=-3,wide=.5,FN=(5,0),FF=(-2,0),HN=(-4,0),HF=(5,0),neck=20,hp=-44,hy=16,jaw=12,ear=.9,eye='shut',roll=5,sway=.1),D(dy=-3.6,pitch=-3,wide=.5,FN=(5,0),FF=(-2,0),HN=(-4,0),HF=(5,0),neck=16,hp=-38,hy=-10,jaw=14,ear=.8,eye='shut',roll=-4,sway=-.1)]
    de=[D(dy=-9,pitch=-13,FN=(4,0,60),FF=(8,0,55),neck=40,hp=-20,ear=.6,eye='shut'),D(dy=-18,pitch=-2,FN=(12,0,-60),FF=(10,0,-60),HN=(8,0,-16),HF=(11,0,-16),neck=52,hp=-22,ear=.6,eye='shut'),D(dy=-19,pitch=-1,FN=(13,0,-64),FF=(11,0,-64),HN=(9,0,-18),HF=(12,0,-18),neck=64,hp=-4,hy=-20,ear=.3,eye='open')]
    return [('Idle','chewing',idle,'14 14 10 10'),('Walk','',walk,'8 8 8 8'),('Warning','paws the ground',warn,'10 10 10'),('Attack 1','horn toss',horn,'4 5 16 8'),('Attack 2','charge, warning included',rush,'20 5 5 5 14'),('Hit','',hit,'28'),('Held in time','',[held(horn[1])],'hold'),('Staggered','',st,'14 14'),('Defeated','sits down and sulks',de,'6 8 hold')]
if __name__=='__main__':
    import sheet; sheet.go('hill-goat','Hill Goat','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='the horn ridges soften at game size.',move=-1.4,fx=470)
