"""Village sheep: black face, cream wool in real curls. Also a black one, and one just shorn and embarrassed about it. The lamb has its own sheet."""
from critter import *
HOOF=Mat('1a1416 322a2c 544a4a 7a6e6a')
COATS=dict(cream=dict(wool='5e4c48 8e7a6c bfab92 e2d2b2 f8eed2 fffcee',face='161218 28222a 40383e 5c5254 7c706c'),black=dict(wool='141016 251f27 3b333b 554b51 746a6a 96897f',face='5a4a46 8c7868 bcaa90 e4d6b8 fbf2dc'),
  shorn=dict(wool='7e5e56 ae8a7c d6b6a2 efd8c2 fdf0de',face='161218 28222a 40383e 5c5254 7c706c'))
def curls(l,q,n): c=cracks(q,.26,4); return l+np.clip(c*.10,0,.22)-.13+(noise(q,.2,3)-.5)*.10
class Sheep(Crit):
    H=27; HH=27.5; LEN=12.5; tk_=4.5; ry_=1.
    sh=(0,-5,3.6); hj=(-.5,-4,3.6); fl=(7.4,8,4.6); hl=(8.8,8.4,6.8); rf=(2.6,1.9,1.5,1.5); rh=(3.8,2.2,1.5,1.5); hk=10; sole=3.2
    nk=(3,3.5,8.5,6.4,4.6); tails=dict(up=[(0,0,0),(-3,0,0),(-5,-3,0),(-5.6,-7.5,0)]); tr=(2.4,1.8); troot=(-7,3.4,0)
    cell=(120,96); gp=(58,16); zoom=1.; st=dict(ne=46,hp=-24,tail='up',FN=(0,0),FF=(-3,0),HN=(-2.5,0),HF=(2,0)); stride=5.5; lift=4; SIDE=22
    trunk=[(-12.5,0,8,9.6,8.6),(-4,.3,9,10.6,9.4),(4,.3,9,10.6,9.4),(12,.2,8,9.8,8.4)]
    def dress(s,c):
        s.cn=c or 'cream'; k=COATS[s.cn]; s.WOOL=Mat(k['wool'],pat=curls,bias=.06); s.FC=fur(k['face'],.05,bias=.04 if s.cn!='black' else 0); s.bare=s.cn=='shorn'
        if s.bare: s.WOOL=fur(k['wool'],.05,bias=.04); s.trunk=[(-12.5,0,6.4,7.4,5.8),(-4,-.6,8,7.6,6.2),(4,-.4,8,8.2,6.4),(12,0,6.4,8.0,5.8)]; s.nk=(3,3.2,9.5,4.6,3.6)
        s.COAT=s.WOOL; s.LEGM=s.FC; s.TAILM=s.WOOL
    def limb(s,n,j,k1,k2,up,r,m,g,front,q,k):
        w=.55 if front else .8; a=k1*.35+j*.65; n.cone(j,k1,r[0]*(1.0 if s.bare else 1.5),r[1]*(1.2 if s.bare else 1.6),s.WOOL,1.6,n.grp()); n.cone(k1,k2,r[1]*1.1,r[2],m,1.0,g); n.cone(k2,up,r[2]*1.05,r[3],m,.8,g)
    def paw(s,f,g,front,q,k): hoof(f,g,HOOF,2.1,s.sole,True,1.5,s.FC)
    def head(s,h,q):
        g=h.grp(); h.ell((1,.6,0),(4.8,4.6,3.9),s.FC,1.2,g); h.cone((3,-.2,0),(10.2,-1.6,0),3.6,2.5,s.FC,1.6,g); h.ell((10.8,-1.5,0),(1.9,2.0,2.1),s.FC,.8,g)
        ch=q.get('chew',0); j=h.at((4.6,-2.6,ch*.8),rz(-q['jaw'])); j.cone((0,0,0),(5.6,-.3,0),2.1,1.6,s.FC,.8)
        if q['jaw']>8: j.cone((1,1.2,0),(5.6,.9,0),1.3,1.0,MOUTH)
        for z,e in((1,q['e1']),(-1,q['e2'])): leaf(h,(-.8,2.6,3.4*z),(-.35-e*.7,-.28+e*.5+q.get('flap',0),z),(.55,.6,.2*z),7.0,2.3,s.FC,Mat('6a3c38 a06a60 cc988a',bias=.12),th=1.0)
        peep(h,(4.6,1.9,3.0),(.6,.25,.8),q['eye'],iris='d8a040',white='fff2d0',lid='0c0a0e' if s.cn!='black' else '2a1c1a')
        if not s.bare:
            r=np.random.default_rng(3); [h.ell(A(-.6,4.4,0)+A(r.uniform(-2.4,2.2),r.uniform(-.4,1.6),r.uniform(-2.6,2.6)),r.uniform(1.8,2.6),s.WOOL,.5) for _ in range(9)]
    def neck(s,n,q,P,r0,r1,g): Crit.neck(s,n,q,P,r0,r1,g); q['nP']=P
    def coat(s,n,q):
        if s.bare: return
        r=np.random.default_rng(11); 
        for i in range(74):          # curls standing proud of the outline
            u=r.uniform(-17,17); a=r.uniform(-1.9,1.9)+math.pi/2; F=q['F'](max(-12.5,min(12.5,u))); e=math.sqrt(max(.12,1-(max(0,abs(u)-10)/9.5)**2)); y,z=math.sin(a)*9.8*e,math.cos(a)*8.6*e; F.ell((u,y+.3,z),r.uniform(1.9,2.9),s.WOOL,1.0,q['g'])
        P=q['nP']
        for i in range(12): t=r.uniform(.15,.95); p=P[0]*(1-t)+P[2]*t+nrm(r.normal(0,1,3))*(5.4*(1-t)+4.2*t)*A(.8,1,1); n.ell(p,r.uniform(1.8,2.6),s.WOOL,.9,q['g'])
    def tailf(s,n,q): n.curve(q['T'],s.tr[0]*(.6 if s.bare else 1),s.tr[1]*(.6 if s.bare else 1),s.WOOL,6,.8)
LIE=dict(dy=-16.5,**folds(27))
def rows(s):
    D=s.D; m=merge; W=s.SIDE; lie=lambda **k:m(LIE,k); gz=dict(ne=-50,hp=-58,nl=1.22,pitch=-4,FN=(5,0,-6),FF=(-4,0,8)); g=lambda **k:m(gz,k)
    R=town(s,run=dict(ne=34,hp=-16,ear=.5))
    R+=[('Chews',[D(W+4,ne=48,hp=-22,jaw=0,chew=0),D(W+4,ne=48,hp=-22,jaw=9,chew=1),D(W+4,ne=48,hp=-22,jaw=5,chew=-1)],'9 9 9'),
     ('Grazes',[D(W,**g()),D(W,**g(jaw=10,ne=-53)),D(W,**g(ne=-46,hp=-50,chew=1,dx=.6)),D(W,**g(jaw=10,ne=-52,hs=18))],'10 8 10 8'),
     ('Bleats',[D(28,ne=52,hp=-10,jaw=6,e1=.1),D(28,ne=58,hp=0,jaw=30,ear=.3),D(28,ne=57,hp=-2,jaw=22,ear=.3)],'6 14 8'),
     ('Turns to look',[D(W,ns=20,hs=52,ne=50),D(W,ns=20,hs=52,ne=50,flap=.5),D(W,ns=20,hs=52,ne=50,eye='shut')],'50 6 6'),
     ('Stamps a foot',[D(W,ne=54,hp=-26,FN=(3,7,50)),D(W,ne=46,hp=-34,FN=(2.4,0,0),dy=-.6,ear=.4)],'14 18'),
     ('Leaps',[D(W,dy=-4,pitch=6,ne=50,hp=-16,HN=(2,0,18),HF=(6,0,18)),D(W,dy=12,pitch=16,FN=(7,17,70),FF=(10,19,60),HN=(-9,8,-60),HF=(-6,6,-50),ne=48,hp=-14,ear=-.4,flap=.6),D(W,dy=14,pitch=-6,FN=(8,14,10),FF=(11,16,0),HN=(-6,18,-70),HF=(-3,17,-60),ne=40,hp=-14,ear=-.4,flap=.6),D(W,dy=-1,pitch=-14,FN=(4,0,-6),FF=(1,0,0),HN=(-1,9,-40),HF=(3,8,-30),ne=44,hp=-20,ear=.6)],'7 8 8 9'),
     ('Shakes its wool' if not s.bare else 'Shivers',[D(W+6,roll=11,bend=-8,hr=20,ne=36,e1=-.3,e2=.8,eye='shut',flap=.3),D(W+6,roll=-11,bend=8,hr=-20,ne=36,e1=.8,e2=-.3,eye='shut',flap=-.3)],'4 4'),
     ('Scratches',[D(W+6,bend=26,roll=-5,ns=36,ne=20,hs=70,hp=-20,eye='shut',HN=('j',(8,16,3),(9,8,5),(15,13,5),30)),D(W+6,bend=26,roll=-5,ns=36,ne=20,hs=70,hp=-20,eye='shut',HN=('j',(8,14.5,3),(8,6.4,5),(14,10.5,5),14))],'5 5'),
     ('Startled',[D(W+6,dy=-3,ne=60,hp=-12,eye='wide',ear=-.4,wide=.4),D(W+6,dy=7,dx=-4,pitch=10,FN=(6,9,20),FF=(3,11,30),HN=(-4,6,-30),HF=(0,8,-20),ne=62,hp=-6,eye='wide',ear=-.6,jaw=18)],'6 10'),
     ('Lies down',[D(W+2,**lie()),D(W+2,**lie(jaw=8,chew=1)),D(W+2,**lie(jaw=4,chew=-1)),D(W+2,**lie(hs=34,ns=10))],'9 9 9 40'),
     ('Asleep',[D(W+2,**lie(ne=-20,hp=-20,nl=.95,eye='shut',dy=-16.8)),D(W+2,**lie(ne=-22,hp=-18,nl=.95,eye='shut',dy=-17.2)),D(W+2,**lie(ne=-22,hp=-18,nl=.95,eye='shut',dy=-17.2,flap=.5))],'56 56 6'),
     ('Held in time',[HELD(D(W,dy=14,pitch=-2,FN=(8,17,20),FF=(11,19,10),HN=(-9,12,-66),HF=(-6,11,-56),ne=46,hp=-14,ear=-.4,flap=.6))],'hold')]
    return R
# ------------------------------------------------------------------ lamb
class Lamb(Sheep):
    H=19; HH=19.5; LEN=7.6; tk_=3; sh=(0,-3,2.4); hj=(-.5,-2.6,2.4); fl=(5.4,5.8,3.6); hl=(6.4,6.2,5.0); rf=(2.0,1.6,1.4,1.4); rh=(2.9,1.8,1.4,1.4); sole=2.4; nk=(1.6,2.4,7.0,3.9,3.4)
    trunk=[(-7.6,0,5.2,6.0,5.2),(-1,.2,6,6.2,5.4),(7,.1,5.2,6.1,5.2)]; tails=dict(up=[(0,0,0),(-2.6,1,0),(-4.6,-2,0),(-5.4,-6.5,0)]); tr=(1.9,1.7); troot=(-4.4,2.4,0); cell=(88,76); gp=(42,14); st=dict(ne=52,hp=-18,tail='up',FN=(0,0),FF=(-2,0),HN=(-2,0),HF=(1.5,0)); stride=4.4; lift=3.6
    def dress(s,c):
        s.cn=c or 'cream'; k=dict(cream=dict(wool='6a5850 9c8878 cbb8a0 ecdec2 fcf4dc fffef4',face='241c20 40363a 60545a 80747a a09498'),black=COATS['black'],pied=dict(wool='6a5850 9c8878 cbb8a0 ecdec2 fcf4dc fffef4',face='6a5850 a89480 dccab0 f6ead0 fffdf0'))[s.cn]; s.bare=False
        sp=fur('1a161a 2e282c 463e42 625a5c',.05); w=lambda l,q,n:(curls(l,q,n),[(fbm(q,.15,6)>.56,sp)]) if s.cn=='pied' else curls(l,q,n)
        s.WOOL=Mat(k['wool'],pat=w,bias=.06); s.FC=fur(k['face'],.05,bias=.04); s.COAT=s.WOOL; s.LEGM=s.FC
    def paw(s,f,g,front,q,k): hoof(f,g,HOOF,1.6,s.sole,True,1.3,s.FC)
    def head(s,h,q):
        g=h.grp(); h.ell((.8,.8,0),(4.7,4.6,4.2),s.FC,1.2,g); h.cone((3,0,0),(7.4,-1.0,0),3.2,2.4,s.FC,1.4,g); h.ell((8.6,-.6,0),(.9,.9,1.2),Mat('5a3234 8e5a58 c08a80',bias=.15))
        j=h.at((3.6,-2.2,0),rz(-q['jaw'])); j.cone((0,0,0),(3.8,-.2,0),1.8,1.4,s.FC,.8)
        if q['jaw']>8: j.cone((1,1.0,0),(3.8,.8,0),1.1,.8,MOUTH)
        for z,e in((1,q['e1']),(-1,q['e2'])): leaf(h,(-.8,2.4,3.6*z),(-.35-e*.7,-.40+e*.5+q.get('flap',0),z),(.55,.6,.2*z),6.6,2.1,s.FC,Mat('7a4644 b0706a dca49a',bias=.12),th=.9)
        peep(h,(4.2,1.8,3.0),(.75,.15,.66),q['eye'],iris='8a6a3a',white='fffaf0',lid='0c0a0e' if s.cn=='cream' else '2a1c1a')
        r=np.random.default_rng(3); [h.ell(A(-.8,4.6,0)+A(r.uniform(-1.8,1.8),r.uniform(-.4,1.0),r.uniform(-2,2)),r.uniform(1.4,2.0),s.WOOL,.5) for _ in range(6)]
    def coat(s,n,q):
        r=np.random.default_rng(11)
        for i in range(44):
            u=r.uniform(-11,11); a=r.uniform(-1.9,1.9)+math.pi/2; F=q['F'](max(-7.6,min(7.6,u))); e=math.sqrt(max(.12,1-(max(0,abs(u)-6)/6.2)**2)); F.ell((u,math.sin(a)*5.7*e+.2,math.cos(a)*4.9*e),r.uniform(1.3,2.0),s.WOOL,.8,q['g'])
def lamb_rows(s):
    D=s.D; m=merge; W=s.SIDE; L=dict(dy=-13,**folds(19,5,5.6,1.2,True,.66)); lie=lambda **k:m(L,k); sk=dict(ne=26,hp=16,pitch=-4,dy=-1.5,FN=(2,0,0),FF=(-3,0,10),HN=(-3,0),HF=(3,0),jaw=8)
    R=town(s,run=dict(ne=42,hp=-10,ear=.5,tk=1))
    R+=[('Springs straight up',[D(W+4,dy=-4,ne=48,HN=(2,0,20),HF=(4,0,20),FN=(2,0,30),FF=(0,0,30)),D(W+4,dy=11,pitch=8,FN=(-1,13,30),FF=(-3,12,40),HN=(-1,9,-20),HF=(3,9,-10),ne=60,hp=-4,ear=-.5,flap=.7,ta=-40),D(W+4,dy=14,pitch=-8,bend=24,FN=(1,17,10),FF=(-2,16,20),HN=(-6,14,-60),HF=(-3,15,-50),ne=54,hp=-6,hr=14,ear=-.5,flap=.8,ta=-60),D(W+4,dy=-3,ne=46,FN=(3,0,26),FF=(-2,0,26),HN=(2,0,16),HF=(5,0,16),ear=.5)],'6 7 8 7'),
     ('Bleats',[D(28,ne=58,hp=-4,jaw=6),D(28,ne=66,hp=12,jaw=32,ear=.35,ta=-20)],'6 16'),
     ('Drinks, tail going',[D(W+4,**m(sk,dict(tk=2.4,ta=-50))),D(W+4,**m(sk,dict(ne=30,hp=22,dy=-.8,tk=0,ta=-60))),D(W+4,**m(sk,dict(tk=-2.4,ta=-50)))],'4 4 4'),
     ('Nibbles',[D(W,ne=-46,hp=-56,nl=1.3,pitch=-5,FN=(5,0,-8),FF=(-4,0,10)),D(W,ne=-48,hp=-50,nl=1.3,pitch=-5,FN=(5,0,-8),FF=(-4,0,10),jaw=14)],'9 9'),
     ('Looks up at you',[D(58,ne=64,hp=14,hs=32),D(58,ne=64,hp=14,hs=32,hr=18,e1=-.4),D(58,ne=64,hp=14,hs=32,eye='shut')],'40 40 6'),
     ('Lies down',[D(W+4,**lie()),D(W+4,**lie(hs=36,ns=10,flap=.4))],'50 30'),('Asleep',[D(W+4,**lie(ne=-18,hp=-14,eye='shut',dy=-13)),D(W+4,**lie(ne=-20,hp=-12,eye='shut',dy=-13.5))],'56 56'),
     ('Held in time',[HELD(D(W+4,dy=14,pitch=-8,bend=24,FN=(1,17,10),FF=(-2,16,20),HN=(-6,14,-60),HF=(-3,15,-50),ne=54,hp=-6,hr=14,ear=-.5,flap=.8,ta=-60))],'hold')]
    return R
if __name__=='__main__':
    import sys
    if 'lamb' in sys.argv: main(__name__,'lamb','Lamb',Lamb,lamb_rows,(150,110,84),('cream','black','pied'))
    else: main(__name__,'sheep','Sheep',Sheep,rows,(96,84,70),('cream','black','shorn'))
