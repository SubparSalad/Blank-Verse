"""Village dog: broad and shaggy, tan eyebrows, a red neckerchief somebody tied on once. Three coats."""
from critter import *
TONGUE=Mat('8a2c34 c85a5c ee8c86',bias=.2); STICK=Mat('2a1a12 4e3420 7a5636 a88458')
COATS=dict(magpie=dict(top='100e14 1e1b22 322d34 4c454a 6e6460',low='6a5648 a08a70 cdb894 ecdcb8 fff8e2',mark='4a2212 7e4220 b26c36 d89c5a',ker='4a1016 7e1c1e b02e28 d85a40',iris='6a3a1c'),
  fawn=dict(top='4a2814 7a4a24 aa7238 cf9c58 ecc888',low='6a4c34 a07a54 cfa878 ecd2a4 fff0cc',mark='1c1214 34221e 54382c 755242',ker='14323a 1f5058 34787c 62a8a0',iris='3a2014'),
  smoke=dict(top='26282e 40444c 5e646c 848a90 b0b4b4',low='6c6a70 9c9a9c c8c6c2 e8e6de fffef6',mark='6c6a70 9c9a9c c8c6c2 e8e6de',ker='4a3410 7c5a18 b48a28 e0bc50',iris='5a86a8'))
class Dog(Crit):
    H=29; HH=28; LEN=14.5; trunk=[(-14,-.2,7.4,7.6,6.2),(-6,-.2,8,7.0,6.0),(3,-.4,8,8.4,6.8),(12,-.2,7.4,9.6,7.2)]; tk_=4.5
    sh=(-1,-3,4.2); hj=(-1,-1.4,4.0); fl=(9.8,9.6,4.4); hl=(11.4,11,7.6); rf=(3.4,2.5,2.1,2.1); rh=(5.4,3.0,2.1,2.0); sole=1.8
    nk=(3,3.4,9.5,7.0,5.6); tails=dict(up=[(0,0,0),(-6,3,0),(-11,9,0),(-11,16,0),(-7,20,0)],low=[(0,0,0),(-6,-1,0),(-10,-8,0),(-13,-15,0)],back=[(0,0,0),(-7,2,0),(-14,2,0),(-20,5,0)]); tr=(2.5,1.2); troot=(-6,3.6,0)
    cell=(128,104); gp=(62,18); zoom=.96; st=dict(ne=50,hp=-10,tail='up',FN=(1,0),FF=(-3,0),HN=(-3,0),HF=(2,0)); stride=7.5; lift=5
    def dress(s,c):
        k=s.k=COATS[c or 'magpie']; TOP=s.TOP=fur(k['top'],.09); LOW=s.LOW=fur(k['low'],.06,bias=.06); MK=s.MK=fur(k['mark'],.06); s.KER=Mat(k['ker'],bias=.05)
        def p(l,q,n):
            w=(q[:,1]<-3.2+noise(q*[.4,.4,.8],1,5)*3.4)|((q[:,0]>14)&(q[:,1]<4.5)); sad=(fbm(q*[.6,.8,.8],.16,2)>.60)&(q[:,1]>-1); return l+(noise(q*[.4,.7,.9],1,3)-.5)*.22,([(sad,MK)] if c!='smoke' else [])+[(w,LOW)]
        s.COAT=Mat(k['top'],pat=p); s.LEGM=LOW
    def paw(s,f,g,front,q,k):
        f.ell((1.6,1.8,0),(3.7,2.1,2.9),s.LOW,.8,g); [f.cone((3.2,1.3,z),(4.8,.9,z*1.15),1.0,.6,s.LOW,.2,g) for z in(-1.5,0,1.5)]
    def head(s,h,q):
        g=h.grp(); h.ell((.6,1.4,0),(6.7,6.2,6.4),s.TOP,1.5,g); h.cone((4,-.6,0),(10.4,-1.7,0),3.9,2.9,s.LOW,1.6,g); h.cone((3.6,5.0,0),(8.4,1.4,0),1.5,1.4,s.LOW,.6,g); h.ell((12.4,-.5,0),(2.0,1.7,2.1),DARK)
        for z in(1,-1): h.ell((4.7,4.8,2.8*z),(1.2,1.0,1.2),s.MK,.2)
        j=h.at((3.6,-3.2,0),rz(-q['jaw'])); j.cone((0,0,0),(6.6,-.2,0),2.6,1.9,s.LOW,.8)
        if q['jaw']>8: j.cone((1,1.5,0),(6.4,1.2,0),1.7,1.2,MOUTH); q.get('pant') and j.chain([(3,2.0,.6),(7.6,1.4,1.0),(9.2,-1.8,1.6)],[1.4,1.4,1.0],TONGUE,.4)
        for z,e in((1,q['e1']),(-1,q['e2'])): a=A(-1.6,5.2,4.8*z); h.chain([a,a+A(-1.0-e*2,1.0-e*.5+max(0,-e)*3,3.0*z),a+A(-.4-e*5,-4.2+e*4,4.4*z),a+A(.2-e*7,-8.4+e*6.5,3.8*z)],[1.9,2.5,2.4,1.0],s.TOP,.6)
        peep(h,(5.4,2.6,3.2),(.82,.18,.58),q['eye'],iris=s.k['iris'],white='fff4dc')
        if q.get('stick'): h.chain([(9.4,-3.2,-13),(9.2,-3.0,0),(9.6,-3.4,13)],[1.0,1.3,.9],STICK,.3); h.cone((9.4,-3.2,7),(11.6,-1.4,10),.8,.4,STICK)
    def coat(s,n,q):
        C,H,M=q['C'],q['Hf'],q['F'](0); up=q.get('bristle',0)
        for z in(1,-1):
            locks(M,[((7-t*18,-5.2,z*5.4),(-.55,-.9,.1*z),4.6,2.0) for t in(0,.33,.66)],s.LOW,6); locks(C,[((15.5-t*6,-1-t*2.4,z*6.6),(-.5,-.8,.25*z),5.4,2.1) for t in(0,.5,1)],s.COAT,5); locks(H,[((-16-t*2,-4-t*2,z*4.4),(-.7,-.8,.1*z),4.6,1.8) for t in(0,1)],s.LOW,3)
        locks(C,[((14-i*6,7.2-i*.4+(i==0)*.6,0),(-1,.25+up,(-1)**i*.3),5+up*2,2.1) for i in range(3)],s.TOP,4); locks(H,[((-6-i*6,6.2,0),(-1,.2+up,(-1)**i*.3),5+up*2,2.0) for i in range(2)],s.TOP,8)
        c=q['nb']*.40+q['hd']*.60; ax=q['nd']; n.ring(c,ax,6.6,1.5,s.KER,1.0,x=(0,0,1)); f=c+nrm(np.cross(A(0,0,1),ax))*-6.6
        if ax[1]<-.2: f=c+nrm(np.cross(ax,A(0,0,1))*A(1,1,0))*6.6*(1 if np.cross(ax,A(0,0,1))[1]<0 else -1)
        sd=nrm(np.cross(ax,A(0,1,0)) if abs(ax[1])<.95 else A(0,0,1)); n.tri(f+A(0,.6,0)+sd*3.6,f+A(0,.6,0)-sd*3.6,f+A(1.4,-7.2,.4),.9,s.KER)
    def tailf(s,n,q): T=q['T']; n.curve(T,2.5,1.5,s.TOP,10,.8); k=len(T)-1; P=spline(T,8); locks(n,[(P[i],P[i+1]-P[i]+A(-1.2,-1.4,0),5.6,1.9) for i in(1,3,5)]+[(P[7],P[8]-P[7],4.4,1.7)],s.TOP,7); locks(n,[(P[8],nrm(P[8]-P[7]),3.6,1.5)],s.LOW,8)
SIT=dict(piv=-1,pitch=45,dy=-19.6,dx=3,flex=-8,FN=(1.5,0,2),FF=(-.5,0,2),HN=(9.5,0,64,None,2.4),HF=(9.5,0,64,None,2.4),ne=64,hp=-8,tail='low',tw=[(-20,3,2),(-27,2.4,5),(-31,3.4,8)])
LIE=dict(dy=-19,FN=('j',(-6,4,1.6),(4,2.6,2),(8,.2,1.6)),FF=('j',(-6,4,1.6),(4,2.6,2),(8,.2,1.6)),HN=(10,0,66,None,2),HF=(10,0,66,None,2),ne=52,hp=-8,tw=[(-24,4,3),(-31,2.4,6),(-36,2.2,11)])
def rows(s):
    D=s.D; m=merge; W=s.SIDE; sit=lambda **k:m(SIT,k); lie=lambda **k:m(LIE,k); P=dict(jaw=16,pant=1)
    bow=dict(pitch=-29,piv=-1,dy=-1,FN=('j',(-2,4,1),(7,2.4,1.4),(11,.2,1.4)),FF=('j',(-2,4,1),(7,2.4,1.4),(11,.2,1.4)),HN=(-1,0),HF=(2,0),flex=-8,ne=34,hp=8,tail='up')
    dig=dict(pitch=-20,piv=-1,dy=-2,HN=(-2,0),HF=(3,0),ne=-16,hp=-40,tail='up',ta=10,flex=4)
    slab=dict(root=side(6.6,28,2,-80),FN=(15,7,-10),FF=(7,5,50),HN=(15,7,0),HF=(5,5,-14),ne=2,hp=2,ns=-14,hs=-10,eye='shut',ear=.1,tail='low',ta=-40)
    R=town(s,run=dict(tail='back',ne=30,hp=-2,ear=.75,jaw=14,pant=1),walk=dict(jaw=8))
    R+=[('Sits',[D(W+4,**sit(**P)),D(W+4,**sit(jaw=20,pant=1,ne=62,dx=3.2,tw=[(-20,3,2),(-27,3,-1),(-30,6,-4)])),D(W+4,**sit(e1=-.4,hs=20,ne=66))],'14 14 40'),
     ('Sits, facing us',[D(66,**sit(hs=24,**P)),D(66,**sit(hs=24,jaw=20,pant=1,ne=62)),D(66,**sit(hs=24,hr=20,e1=-.3,ne=66))],'14 14 50'),
     ('Barks',[D(28,ne=52,hp=2,jaw=4,ear=.2),D(28,ne=60,hp=14,jaw=30,ear=.5,dy=.8,FN=(1,1.4,8),FF=(-3,1,8),bristle=.5)],'7 9'),
     ('Wags its tail',[D(28,tk=2.2,ne=56,hp=0,bend=10,**P),D(28,ne=57,hp=1,jaw=18,pant=1),D(28,tk=-2.2,ne=56,hp=0,bend=-10,**P)],'5 4 5'),
     ('Jumps for joy',[D(28,dy=-4,pitch=6,ne=60,hp=4,HN=(2,0,20),HF=(6,0,20),tk=1,**P),D(28,dy=8,pitch=38,piv=-1,FN=(6,24,60),FF=(3,20,70),HN=(-4,7,-40),HF=(0,8,-36),ne=74,hp=16,ear=-.5,jaw=26,pant=1,tk=-1),D(28,dy=3,pitch=6,piv=-1,FN=(4,8,40),FF=(8,6,20),HN=(4,0,10),HF=(8,0,10),ne=58,hp=2,ear=-.6,jaw=20,pant=1,tk=1.6)],'6 12 7'),
     ('Wants to play',[D(W,**m(bow,P,dict(tk=1.6))),D(W,**m(bow,dict(jaw=22,pant=1,tk=-1.6,ne=40,dy=0,e1=-.4)))],'8 8'),
     ('Sniffs along',[D(W,pitch=-7,dy=-2,ne=-30,hp=-32,tail='back',ta=8,FN=(5,0,-4),HN=(-5,0,-8),FF=(-4,0,14),HF=(4,0)),D(W,pitch=-7,dy=-2.4,ne=-34,hp=-28,tail='back',ta=14,FN=(1,0),HN=(-1,3,-20),FF=(0,3,40),HF=(1,0)),D(W,pitch=-7,dy=-2,dx=1,ne=-31,hp=-34,hs=20,tail='back',ta=8,FN=(-4,0,14),HN=(4,0),FF=(5,0,-4),HF=(-5,0,-8))],'8 8 8'),
     ('Digs',[D(W,**m(dig,dict(FN=(8,0,-10),FF=(4,6,60)))),D(W,**m(dig,dict(FN=(1,1,40),FF=(9,4,0),dy=-2.8))),D(W,**m(dig,dict(FN=(4,6,60),FF=(8,0,-10)))),D(W,**m(dig,dict(FN=(9,4,0),FF=(1,1,40),dy=-2.8)))],'4 4 4 4'),
     ('Gives a paw',[D(30,**sit(FN=(8,13,20,20),**P)),D(30,**sit(FN=(12,20,-30,30),jaw=18,pant=1,ne=68)),D(30,**sit(FN=(12,17,-20,20),hr=14,ne=66))],'8 30 20'),
     ('Scratches an ear',[D(36,**sit(roll=-10,HN=('j',(10,17,10),(13,26,15),(20,32,13),40),ne=56,ns=16,hr=34,hp=-10,eye='shut',e1=.4)),D(36,**sit(roll=-10,HN=('j',(11,15.5,10),(13.5,23.5,15),(20,28,13.6),20),ne=54,ns=16,hr=30,hp=-12,eye='shut',e1=.1))],'4 4'),
     ('Shakes itself',[D(26,roll=13,bend=-10,hr=24,wide=.3,dy=-2,ne=30,e1=-.5,e2=.7,eye='shut',tk=-1),D(26,roll=0,wide=.3,dy=-2,ne=32,ear=.5,eye='shut'),D(26,roll=-13,bend=10,hr=-24,wide=.3,dy=-2,ne=30,e1=.7,e2=-.5,eye='shut',tk=1)],'4 3 4'),
     ('Howls',[D(W+4,**sit(ne=74,hp=26,jaw=4,ear=.3)),D(W+4,**sit(ne=84,hp=62,jaw=16,ear=.6,eye='shut')),D(W+4,**sit(ne=86,hp=66,jaw=20,ear=.65,eye='shut'))],'10 26 26'),
     ('Brings a stick',[D(48,stick=1,ne=60,hp=-2,hs=16,jaw=8,tk=1.6),D(48,stick=1,ne=62,hp=2,hs=16,jaw=8,tk=-1.6,dy=-.6)],'7 7'),
     ('Drops it, waits',[D(24,**m(bow,dict(stick=1,ne=0,hp=-30,jaw=20,tk=1))),D(24,**m(bow,dict(ne=44,hp=6,hs=24,hr=12,e1=-.4,tk=-1)))],'10 40'),
     ('Eats',[D(24,pitch=-14,piv=-1,dy=-1,FN=(2,0,10),FF=(-2,0,10),ne=-24,hp=-44,tail='up',tk=.8),D(24,pitch=-14,piv=-1,dy=-1,FN=(2,0,10),FF=(-2,0,10),ne=-20,hp=-38,jaw=16,tail='up',tk=-.8)],'7 7'),
     ('Startled',[D(26,dy=-4,ne=28,ear=.9,eye='wide',wide=.4,tail='low',bristle=.4),D(26,dy=8,dx=-4,pitch=12,FN=(7,12,10),FF=(3,14,20),HN=(-5,5,-30),HF=(-1,7,-20),ne=58,hp=6,ear=1,eye='wide',jaw=16,tail='low',bristle=.8)],'5 10'),
     ('Lies down',[D(24,**lie()),D(24,**lie(ne=50,dy=-19.5,hs=24)),D(24,**lie(ne=54,jaw=14,pant=1))],'50 40 30'),
     ('Chin on its paws',[D(24,**lie(ne=-26,nl=.9,hp=2,eye='up',dy=-19.4)),D(24,**lie(ne=-26,nl=.9,hp=2,eye='half',dy=-19.8)),D(24,**lie(ne=-26,nl=.9,hp=2,eye='shut',dy=-19.8))],'60 20 60'),
     ('Rolls over',[D(24,root=back(27,8,150),**ROLL),D(24,root=back(27,8,174),**m(ROLL,dict(FN=('j',(2,10,2),(6,5,1.6),(2,3,1),150),HN=('j',(8,15,4),(-2,10,4),(3,5,4),140),HF=('j',(6,14,4),(-2,8,4),(2,2,4.6),150),tk=1.5)))],'9 9'),
     ('Asleep, dreaming',[D(24,**slab),D(24,**m(slab,dict(root=side(7.2,28,2,-80)))),D(24,**m(slab,dict(FN=(9,8,40),FF=(13,4,10),HN=(8,8,-24),HF=(12,4,8))))],'50 50 6'),
     ('Held in time',[HELD(D(28,dy=8,pitch=38,piv=-1,FN=(6,24,60),FF=(3,20,70),HN=(-4,7,-40),HF=(0,8,-36),ne=74,hp=16,ear=-.5,jaw=26,pant=1,tk=-1))],'hold')]
    return R
ROLL=dict(FN=('j',(2,11,2),(7,6,1.6),(3,2.6,1),150),FF=('j',(1,10,2),(6,4,1.6),(1,1.5,1),160),HN=('j',(8,16,4),(-1,9,4),(4,4,4.4),150),HF=('j',(7,15,4),(-2,11,4),(3,5,4.4),150),ne=2,hp=12,hs=-40,hr=-20,eye='happy',jaw=18,pant=1,tail='back',ta=-10)
if __name__=='__main__': main(__name__,'village-dog','Village Dog',Dog,rows,(150,46,38),('magpie','fawn','smoke'))
