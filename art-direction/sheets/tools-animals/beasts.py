"""Harmless four-legged animals. Every species shares the same everyday rows; each brings its own body, coat, face and two or three habits of its own."""
from quad import *
def cone_ear(h,a,d,L,w,m,inner=None,flat=.5):
    """a pointed ear with a lit inside"""
    a,d=A(*a),nrm(A(*d)); h.chain([a,a+d*L*.55,a+d*L],[w,w*.72,.3],m,.3)
    if inner: f=nrm(A(.9,.1,.45*(1 if a[2]>0 else -1))); h.chain([a+f*w*.62+d*L*.1,a+f*w*.55+d*L*.6],[w*.5,.25],inner,.2)
def patches(base,items,f=.09,seed=0,amt=.10):
    """items: (threshold, seed, Mat): big soft patches"""
    def p(l,q,n): return l+(noise(q*[.5,.8,.8],1,seed+9)-.5)*2*amt,[(fbm(q,f,s)>t,m) for t,s,m in items]
    return base.w(p)
class Beast(Q):
    cell=(112,96); gp=(52,14); zoom=1.; low=19; sitp=34; sitd=5; graze=(-28,-58); up=6; gal=1.
    def D(s,yaw=20,pitch=12,post=None,**k):
        def f():
            im=render(quad(s,k),yaw=yaw,pitch=pitch,size=s.cell,foot=s.gp,zoom=s.zoom,flip=False,line=s.ln); return post(im) if post else im
        return f
    ln=(3.2,1.8); st={}
    # ---- shared rows
    def walk(s,yaw,**k):
        a=dict(s.st); n=a.get('neck',48); a.update(k)
        P=[dict(FN=(7,0),FF=(-6,0,10),HN=(-6,0,10),HF=(7,0),neck=n-3,dy=-.7,tail=a.get('tail',0)-4,twist=4),dict(FN=(1,0),FF=(1,5,42),HN=(-1,4.5,38),HF=(1,0),neck=n+2,dy=.6),dict(FN=(-6,0,10),FF=(7,0),HN=(7,0),HF=(-6,0,10),neck=n-3,dy=-.7,tail=a.get('tail',0)+4,twist=-4),dict(FN=(1,5,42),FF=(1,0),HN=(1,0),HF=(-1,4.5,38),neck=n+2,dy=.6)]
        return [s.D(yaw,**dict(a,**p)) for p in P]
    def run(s,yaw):
        n=s.st.get('neck',48); g=s.gal; t=s.st.get('tail',0)
        P=[dict(pitch=5,dy=2,FN=(13,4,-15),FF=(16,7,-25),HN=(-13,3,45),HF=(-10,1,38),arch=-1),dict(pitch=-5,dy=-1.5,FN=(1,0,0),FF=(6,0,-8),HN=(-9,9,75),HF=(-13,11,85)),dict(pitch=-7,dy=2,FN=(-12,5,70),FF=(-7,3,50),HN=(5,9,30),HF=(9,8,20),arch=3,hip=3),dict(pitch=6,dy=0,FN=(-3,12,85),FF=(2,10,75),HN=(9,1,-5),HF=(13,0,-8),arch=3.4,hip=4),dict(pitch=9,dy=2.6,FN=(9,12,40),FF=(13,14,30),HN=(-1,0,10),HF=(-5,0,25),arch=1)]
        return [s.D(yaw,**dict(s.st,**dict(p,neck=n-14,hp=s.st.get('hp',-14)+6,tail=t+s.runtail,ear=.7,pitch=p['pitch']*g,dy=p['dy']*g))) for p in P]
    runtail=-18
    def lie(s,**k): return dict(s.st,**dict(dict(dy=-s.low,FN=(12,0,-62),FF=(10,0,-60),HN=(8,0,-16),HF=(11,0,-16)),**k))
    def sit(s,**k): return dict(s.st,**dict(dict(pitch=s.sitp,dy=-s.sitd,FN=(-4,0),FF=(-6,0),HN=(9,0,-10),HF=(12,0,-10),neck=s.st.get('neck',48)+4,hp=s.st.get('hp',-14)-s.sitp*.25),**k))
    def base(s,sound='Calls',sitting=True):
        S=s.st; n,hp=S.get('neck',48),S.get('hp',-14); g,gh=s.graze; R=[]
        R+=[('Stand down',[s.D(80,**S),s.D(80,**dict(S,dy=-.6,ear=.2))],'34 34'),('Stand side',[s.D(18,**S),s.D(18,**dict(S,dy=-.7,tail=S.get('tail',0)+8,neck=n-1))],'34 34'),('Stand up',[s.D(-102,**S),s.D(-102,**dict(S,dy=-.6,tk=1.2))],'34 34')]
        R+=[('Walk down',s.walk(78),'8 8 8 8'),('Walk side',s.walk(16),'8 8 8 8'),('Walk up',s.walk(-102),'8 8 8 8'),('Run',s.run(16),'5 5 5 5 5')]
        R+=[(sound,[s.D(30,**dict(S,neck=n+4,hp=hp+10,jaw=8)),s.D(30,**dict(S,neck=n+10,hp=hp+18,jaw=24,ear=.35,dy=-.5))],'6 14')]
        R+=[('Looks round',[s.D(24,**dict(S,hy=-38)),s.D(24,**dict(S,hy=30,ear=-.1))],'30 30')]
        R+=[('Startled',[s.D(26,**dict(S,dy=-3,neck=n-18,ear=.9,eye='wide',wide=.3)),s.D(26,**dict(S,dy=s.up,dx=-5,pitch=8,FN=(9,s.up+2,20),FF=(6,s.up+3,25),HN=(-6,s.up-3,24),HF=(-2,s.up-1,18),neck=n+16,ear=1,eye='wide',jaw=10))],'5 9')]
        if sitting: R+=[('Sit',[s.D(26,**s.sit()),s.D(26,**s.sit(tk=1.6,tail=S.get('tail',0)+6,hy=14))],'34 34')]
        R+=[('Lie down',[s.D(26,**s.lie(neck=n+4)),s.D(26,**s.lie(neck=n+1,dy=-s.low-.6,tail=S.get('tail',0)+4))],'34 34'),('Sleep',[s.D(26,**s.lie(**s.nap)),s.D(26,**s.lie(**dict(s.nap,dy=-s.low-1.,neck=s.nap['neck']-3)))],'44 44')]
        return R
    nap=dict(neck=-20,hp=-6,eye='shut',ear=.4)
# ------------------------------------------------------------------ cat
class Cat(Beast):
    """harbour cat: ginger and white, one torn ear, tail like a question mark"""
    G='4a1c0c 8a3c14 c4682a e6984a f8c884'; WH=fur('7a6258 b09a88 dccab4 f6ead2 fffdf2',.05,bias=.08); GI=fur(G,.07); DKG=fur('3a140a 6a2a10 9a4a1c c07434',.06)
    def _p(l,q,n):
        st=(np.sin(q[:,0]*.95+noise(q,.25,4)*3+np.abs(q[:,2])*.35)>.45)&(q[:,1]>-2); bel=(q[:,1]<-3.2+noise(q,.3,5)*2)|((q[:,0]>8)&(q[:,1]<2.5)); return l+(noise(q*[.5,.9,.9],1,3)-.5)*.14,[(st,Cat.DKG),(bel,Cat.WH)]
    COAT=None; LEGM=None; H=24; HH=26; LEN=13; rch=(6.6,6.8,5.0); rhip=(6.6,6.8,5.0); waist=4.4; fl=(9,8.5,3.6); hl=(9.5,8.8,6.4); rf=(2.6,1.9,1.5,1.4); rh=(4.2,2.2,1.6,1.5); sw=3.2; hw=3.2; neck=(8.5,4.8,3.8); paw=(2.7,1.7,2.1)
    tail=[(0,0,0),(-6,1,0),(-10,8,0),(-10,17,0),(-6,21,0),(-3.4,18,0)]; tr=(1.7,1.3); zoom=.92; cell=(96,80); gp=(46,14); low=11.5; sitp=44; sitd=1.5; up=9; st=dict(neck=52,hp=-10); graze=(-30,-40); runtail=-46; nap=dict(neck=-14,hp=0,hy=30,eye='shut',ear=.2,tk=2)
    def head(s,h,q):
        g=h.grp(); h.ell((1.2,1.2,0),(5.6,5.2,5.9),s.GI,1.2,g); h.ell((2.6,-1.6,2.2),(3.0,2.5,2.6),s.WH,.8,g); h.ell((2.6,-1.6,-2.2),(3.0,2.5,2.6),s.WH,.8,g); h.ell((5.4,-1.0,0),(2.5,1.9,2.1),s.WH,.8,g); h.ell((7.3,-.2,0),(.9,.8,1.0),Mat('8a3a34 d07a6c f0a898',bias=.2))
        if q['jaw']>5: j=h.at((3.4,-2.6,0),rz(-q['jaw'])); j.cone((0,0,0),(3.4,-.2,0),1.6,1.1,s.WH,.4); j.cone((.6,1.0,0),(3.2,.7,0),1.2,.8,MOUTH)
        e=q['ear']
        for z in(1,-1): cone_ear(h,(-.2,4.6,3.2*z),(-.15-e*.9,1-e*.6,.34*z),6.6 if z<0 else 5.2,2.5,s.GI,Mat('a8564a dc9484 f4bca8',bias=.15))
        eye(h,(5.0,2.0,3.1),(.8,.15,.6),q['eye'],iris='5fae5a',white='f0ffd8')
    def coat(s,B,q): pass
    def tailf(s,n,q): n.curve(q['T'],1.8,1.5,s.GI,12,.5); T=q['T']; n.ell(T[-1],1.9,s.WH,.5)
Cat.COAT=Mat(Cat.G,pat=Cat._p); Cat.LEGM=Cat.GI; Cat.PAW=Cat.WH
def cat_rows(s):
    S=s.st; R=s.base('Meows'); si=s.sit
    R+=[('Washes a paw',[s.D(30,**si(FN=(3,17,30),neck=40,hp=-34,eye='shut')),s.D(30,**si(FN=(4,20,30),neck=44,hp=-26,hy=16,eye='shut',jaw=6)),s.D(30,**si(FN=(2,22,34),neck=36,hp=-40,hy=26,eye='shut'))],'10 10 10'),
     ('Arches its back',[s.D(18,**dict(S,arch=6,dy=2.5,pitch=-2,FN=(-4,0),FF=(-6,0),HN=(5,0),HF=(7,0),neck=26,hp=4,ear=1,jaw=20,eye='angry',tail=-32)),s.D(18,**dict(S,arch=7,dy=3,dx=-1,FN=(-4,0),FF=(-6,0),HN=(5,0),HF=(7,0),neck=24,hp=4,ear=1,jaw=26,eye='angry',tail=-36))],'6 6'),
     ('Creeps, then pounces',[s.D(18,**dict(S,dy=-8,pitch=-5,neck=8,hp=2,FN=(5,0,20),FF=(-2,0,20),HN=(3,0),HF=(6,0),ear=.1,eye='wide',tail=-60)),s.D(18,**dict(S,dy=-8.5,pitch=-7,dx=1,neck=6,hp=4,FN=(1,0,20),FF=(4,0,20),HN=(5,0),HF=(3,0),ear=.1,eye='wide',tail=-54,twist=6)),s.D(18,**dict(S,dy=8,dx=5,pitch=10,FN=(13,16,-10),FF=(15,18,-20),HN=(-13,7,55),HF=(-10,6,50),neck=30,hp=-10,ear=.3,eye='wide',tail=-60)),s.D(18,**dict(S,dy=-3,dx=9,pitch=-18,FN=(11,0,-10),FF=(8,0,-6),HN=(-3,3,30),HF=(0,2,30),neck=0,hp=-30,tail=-10,ear=.2))],'14 14 8 12'),
     ('Rubs against you',[s.D(20,**dict(S,neck=30,hp=-6,hr=24,roll=8,eye='shut',tail=10,twist=8)),s.D(20,**dict(S,neck=34,hp=0,hr=-10,roll=-4,eye='shut',tail=16,twist=-8))],'14 14')]
    return R
# ------------------------------------------------------------------ village dog
class Hound(Beast):
    """village dog: broad, shaggy, black and cream with tan eyebrows and a red neckerchief"""
    BL=fur('100e14 1e1b22 322d34 4c454a 6e6460',.09); CR=fur('6a5648 a08a70 cdb894 ecdcb8 fff8e2',.06,bias=.06); TAN=fur('4a2212 7e4220 b26c36 d89c5a',.06); KER=Mat('4a1016 7e1c1e b02e28 d85a40',bias=.05)
    def _p(l,q,n):
        w=(q[:,1]<-3.4+noise(q*[.4,.4,.8],1,5)*3.4)|((q[:,0]>12)&(q[:,1]<5)); sad=fbm(q*[.6,.8,.8],.16,2)>.60; return l+(noise(q*[.4,.7,.9],1,3)-.5)*.22,[(sad&(q[:,1]>-1),Hound.TAN),(w,Hound.CR)]
    H=31; HH=30; LEN=15.5; rch=(9.6,10.2,7.8); rhip=(7.8,8.2,6.6); waist=7.0; fl=(10.5,11,5); hl=(11,10.8,8.6); rf=(3.5,2.5,2.0,2.0); rh=(5.4,2.9,2.0,2.0); neck=(11,7.0,5.6); paw=(3.8,2.3,3.0)
    tail=[(0,0,0),(-7,3,0),(-12,9,0),(-12,16,0)]; tr=(2.4,1.0); zoom=.98; cell=(120,96); gp=(56,14); low=16.5; sitp=38; sitd=2.5; st=dict(neck=50,hp=-14); graze=(-26,-52); runtail=-30; nap=dict(neck=-22,hp=6,eye='shut',ear=.5,tail=30)
    def head(s,h,q):
        g=h.grp(); h.ell((.6,1.2,0),(6.6,6.0,6.2),s.BL,1.5,g); h.cone((4,-.8,0),(10.6,-1.8,0),3.9,2.8,s.CR,1.6,g); h.cone((3.6,4.8,0),(8.6,1.2,0),1.5,1.4,s.CR,.6,g); h.ell((12.6,-.6,0),(2.0,1.7,2.0),DARK)
        for z in(1,-1): h.ell((4.7,4.5,2.7*z),(1.2,1.0,1.2),s.TAN,.2)
        j=h.at((3.6,-3.4,0),rz(-q['jaw'])); j.cone((0,0,0),(6.6,-.2,0),2.6,1.9,s.CR,.8)
        if q['jaw']>8: j.cone((1,1.5,0),(6.4,1.2,0),1.7,1.2,MOUTH); q.get('pant') and j.chain([(3,2.0,.6),(7.6,1.4,1.0),(9.2,-1.8,1.6)],[1.4,1.4,1.0],Mat('8a2c34 c85a5c ee8c86',bias=.2),.4)
        e=q['ear']
        for z in(1,-1): a=A(-1.6,5.0,4.6*z); h.chain([a,a+A(-1.0-e*2,1.0-e*.5,3.0*z),a+A(-.4-e*5,-4.2+e*4,4.4*z),a+A(.2-e*7,-8.4+e*6.5,3.8*z)],[1.9,2.5,2.4,1.0],s.BL,.6)
        eye(h,(5.6,2.4,3.2),(.8,.2,.6),q['eye'],iris='6a3a1c',white='fff4dc')
    def coat(s,B,q):
        L=[]
        for z in(1,-1):
            for i in range(6): t=i/5; L.append(((11-t*22,-5.0,z*5.6),(-.55,-.9,.1*z),5.2,2.0))
            for i in range(5): t=i/4; L.append(((14-t*8,-1-t*2,z*6.8),(-.5,-.8,.25*z),5.4,2.1))
        locks(B,L,s.COAT,6); locks(B,[((12-i*6,6.8-i*.5,0),(-1,.25,(-1)**i*.3),5,2.1) for i in range(5)],s.BL,4)
        a,b=q['nb'],q['hd']; c=a*.42+b*.58; ax=nrm(b-a); B.ring(c,ax,6.6,1.5,s.KER,1.0,x=(0,0,1)); f=c+nrm(np.cross(A(0,0,1),ax))*-6.6; B.tri(f+A(0,.5,3.6),f+A(0,.5,-3.6),f+A(1.6,-7.5,.4),.9,s.KER)
    def tailf(s,n,q): n.curve(q['T'],2.4,1.4,s.BL,8,.8); T=q['T']; locks(n,[(T[1]*(1-t)+T[3]*t,(T[3]-T[1])*.5+A(-4,-3,0),6,1.9) for t in(0,.35,.7)]+[(T[3],T[3]-T[2]+A(0,1,0),4,1.6)],s.BL,7); locks(n,[(T[3],T[3]-T[2]+A(1,1,0),4,1.4)],s.CR,8)
Hound.COAT=Mat('100e14 1e1b22 322d34 4c454a 6e6460',pat=Hound._p); Hound.LEGM=Hound.CR; Hound.PAW=Hound.CR
def hound_rows(s):
    S=s.st; R=s.base('Barks')
    R+=[('Wags its tail',[s.D(26,**dict(S,tk=4,tail=6,jaw=16,pant=1,neck=56,hp=-6,twist=8)),s.D(26,**dict(S,tk=-4,tail=6,jaw=18,pant=1,neck=56,hp=-6,twist=-8))],'5 5'),
     ('Wants to play',[s.D(18,**dict(S,pitch=-24,dy=-6,FN=(12,0,-40),FF=(9,0,-38),HN=(1,0),HF=(4,0),neck=52,hp=12,tail=-10,tk=3,jaw=18,pant=1)),s.D(18,**dict(S,pitch=-22,dy=-5,FN=(12,0,-40),FF=(9,0,-38),HN=(1,0),HF=(4,0),neck=58,hp=14,tail=-10,tk=-3,jaw=22,pant=1))],'7 7'),
     ('Sniffs',[s.D(18,**dict(S,neck=-18,hp=-26,dy=-1.5,pitch=-6,tail=-6)),s.D(18,**dict(S,neck=-22,hp=-22,dy=-1.8,dx=1.5,pitch=-6,FN=(5,0),HN=(-5,0),tail=2,tk=1.5))],'9 9'),
     ('Gives a paw',[s.D(30,**s.sit(FN=(12,15,-20),jaw=12,pant=1)),s.D(30,**s.sit(FN=(13,18,-20),jaw=16,pant=1,hy=14,tk=2))],'14 20'),
     ('Shakes off water',[s.D(24,**dict(S,roll=14,hr=26,wide=.35,dy=-2,neck=30,ear=.6,eye='shut',twist=-12)),s.D(24,**dict(S,roll=-14,hr=-26,wide=.35,dy=-2,neck=30,ear=.6,eye='shut',twist=12))],'4 4')]
    return R
ALL={}
def reg(key,title,cls,rows,col): ALL[key]=(title,cls,rows,col)
reg('harbour-cat','Harbour Cat',Cat,cat_rows,(176,88,30)); reg('village-dog','Village Dog',Hound,hound_rows,(150,46,38))
def main(ALL,OUT='scratch/w/pets/out/'):
    import sys,lay
    a=sys.argv[1:]; look='x' in a; ks=[k for k in a if k!='x'] or list(ALL)
    for k in ks:
        t,c,r,col=ALL[k]; s=c(); R=r(s)
        if look: show(lay.pool([f for n,P,_ in R for f in P[:1]]),f'scratch/{k}.png',z=4,cols=6)
        else: lay.make(R,OUT+k,t,col,s.cell,s.gp)
if __name__=='__main__': main(ALL)
