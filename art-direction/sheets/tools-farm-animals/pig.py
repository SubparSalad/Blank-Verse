"""Village pig and piglet. Pink, spotted, saddleback, and one that has found the mud."""
from critter import *
HOOF=Mat('2a1a1c 4e3638 7a5a58 a08078'); MUD=fur('1a100c 32201a 4e3428 6c4c3a 866450',.08); NOSTRIL='5a2a30'
PINK='7a3c3e b06a66 dc988c f4bcac ffdccc fff0e4'
COATS=dict(pink=dict(base=PINK),spotted=dict(base='84565a b88a84 e2b8aa f6d8c8 ffeee0',spot='1c1418 34282c 50424a 6e5e64'),saddle=dict(base='16121a 28222a 3e363e 5a5058 766c70',band=PINK),muddy=dict(base=PINK,mud=1))
class Pig(Crit):
    H=21.5; HH=22.5; LEN=16; tk_=5; trunk=[(-16,0,9,10.2,9.0),(-6,-.4,10,11.4,10.4),(5,-.6,10,11.6,10.6),(15,-.2,9,10.6,9.4)]
    sh=(-1,-6,4.6); hj=(0,-5.6,4.6); fl=(5.4,5.8,3.2); hl=(7.4,6.4,4.2); rf=(4.2,2.9,2.1,2.0); rh=(5.6,3.3,2.2,2.0); hk=14; sole=2.8; nk=(4,.4,7.5,9.6,7.4); ndeep=0
    tails=dict(up=[(0,0,0),(-3.0,2.6,.4),(-6.4,3.4,1.2),(-8.2,.6,2),(-6.2,-1.6,2),(-3.8,.2,1.2),(-5.6,3.6,-.4),(-9.4,5.2,-1)]); tr=(1.15,.75); troot=(-8.2,3.6,0)
    cell=(120,88); gp=(56,16); st=dict(ne=8,hp=-20,tail='up',FN=(0,0),FF=(-3,0),HN=(-2.5,0),HF=(2,0)); stride=5; lift=3.2; bob=.5; SIDE=22
    k_=1.
    def dress(s,c):
        s.cn=c or 'pink'; k=COATS[s.cn]; b=fur(k['base'],.05,bias=.05); SP=fur(k['spot'],.05) if 'spot' in k else None; BD=fur(k['band'],.05,bias=.05) if 'band' in k else None
        def p(l,q,n):
            l=l+(noise(q*[.3,.6,.6],1,3)-.5)*.10; M=[]
            if SP: M.append((fbm(q,.15,5)>.57,SP))
            if BD: M.append((np.abs(q[:,0]-9*s.k_-q[:,1]*.15)<5.2*s.k_,BD))
            if s.cn=='muddy': M.append(((q[:,1]<-3.0*s.k_+noise(q,.3,8)*5)|(fbm(q,.2,9)>.66),MUD))
            return l,M
        s.COAT=Mat(k['base'],pat=p,bias=.05); s.SKIN=b; s.LEGM=MUD if s.cn=='muddy' else b; s.FORE=BD or s.LEGM; s.TAILM=b; s.SNOUT=Mat('7a3a3c b86a66 e49a90 fcc4b6',bias=.12) if s.cn!='saddle' else Mat('2a1e24 463840 685860 8c7c80',bias=.1); s.EARM=SP or b
        def hp(l,q,n): return l,([(fbm(q,.16,12)>.56,SP)] if SP else [])+([((q[:,1]<-1.5+noise(q,.4,3)*2),MUD)] if s.cn=='muddy' else [])
        s.HEADM=Mat(k['base'],pat=hp,bias=.05)
    def limb(s,n,j,k1,k2,up,r,m,g,front,q,k):
        m2=s.FORE if front else m; n.cone(j,k1,r[0]*1.2,r[1]*1.12,s.COAT if s.cn!='saddle' else m2,2.4,g); n.cone(k1,k2,r[1]*1.05,r[2],m2,1.3,g); n.cone(k2,up,r[2],r[3],m2,.8,g)
    def paw(s,f,g,front,q,k): hoof(f,g,HOOF,2.3*s.k_**.7,s.sole,True,1.9*s.k_**.7,s.FORE if front else s.LEGM)
    def head(s,h0,q):
        h=h0; K=s.k_h; E=lambda *a:tuple(x*K for x in a); g=h.grp(); h.ell(E(1,.6,0),E(7.6,7.4,7.2),s.HEADM,2,g); h.ell(E(2,-2.8,0),E(6.4,4.8,6.6),s.HEADM,2,g); h.cone(E(5,-.6,0),E(12.0,-1.6,0),4.6*K,3.5*K,s.HEADM,2,g)
        h.disc(E(13.0,-1.4,0),(1,.12,0),3.9*K,.9,s.SNOUT,.4); h.stamp(E(14.3,-1.2,1.5),(1,.1,.25),['n','n'],{'n':NOSTRIL if s.cn!='saddle' else '0e080a'},3); h.stamp(E(14.3,-1.2,-1.5),(1,.1,-.25),['n','n'],{'n':NOSTRIL if s.cn!='saddle' else '0e080a'},3)
        j=h.at(E(5.4,-4.0,0),rz(-q['jaw'])); j.cone((0,0,0),E(5.6,-.2,0),2.6*K,1.8*K,s.HEADM,1.2)
        if q['jaw']>8: j.cone(E(1,1.6,0),E(5.6,1.1,0),1.7*K,1.2*K,MOUTH)
        for z,e in((1,q['e1']),(-1,q['e2'])): 
            a=A(*E(-.6,6.0,4.4*z)); fl_=q.get('flap',0); leaf(h,a,(.62-e*1.3,.55+fl_-max(0,e)*.2,.72*z),(.6,-.5,.55*z) if e<.5 else (.3,.7,.5*z),8.6*K,3.4*K,s.EARM,Mat('8a4648 c07670 eaa69a',bias=.1),th=1.1)
        peep(h,E(6.2,2.6,4.4),(.72,.2,.66),q['eye'],iris='3a2020',white='fff0ea',lid='2a1216' if s.cn!='saddle' else '000000')
    k_h=1.
    def tailf(s,n,q): n.curve(q['T'],s.tr[0],s.tr[1],s.TAILM,14,.3)
def pig_common(s,K):
    D=s.D; m=merge; W=s.SIDE; k=K; L=dict(dy=-(s.HH-s.trunk[1][3]-.2),**folds(s.H,5*k,8*k,1.6*k,False,.8*k)); lie=lambda **a:m(L,a); rt=dict(ne=-30,hp=-22,pitch=-7,dy=-1,FN=(4*k,0,-4),FF=(-3*k,0,12)); root_=lambda **a:m(rt,a)
    sit=dict(piv=-1,pitch=34,dy=-(s.HH-s.trunk[0][3]-1),dx=2,FN=(1.5*k,0,0),FF=(-1*k,0,0),HN=(9*k,0,70,None,2),HF=(9*k,0,70,None,2),ne=26,hp=-6); slab=dict(root=side(s.trunk[1][4]*.96,s.H,3,-80),FN=(9*k,5*k,-10),FF=(4*k,3*k,30),HN=(7*k,4*k,0),HF=(2*k,3*k,-20),ne=2,hp=-10,ns=-4,eye='shut',ear=.2)
    return D,m,W,lie,root_,lambda **a:m(sit,a),lambda **a:m(slab,a)
def rows(s):
    D,m,W,lie,rt,sit,slab=pig_common(s,1.)
    R=town(s,walk=dict(flap=.1),run=dict(ear=.5,flap=.3,ne=12,hp=-12),idle=dict(flap=.25))
    R+=[('Roots about',[D(W,**rt()),D(W,**rt(dx=2,ne=-26,hp=-8,flap=.3)),D(W,**rt(dx=3,ne=-24,hp=4,jaw=10,flap=.1)),D(W,**rt(dx=1,ne=-32,hp=-26))],'9 9 9 7'),
     ('Sniffs the air',[D(W+6,ne=24,hp=8),D(W+6,ne=27,hp=14,flap=.2),D(W+6,ne=24,hp=6,hs=22)],'10 10 24'),
     ('Squeals',[D(28,ne=14,hp=-8,jaw=10),D(28,ne=26,hp=14,jaw=38,ear=.4,eye='shut',dy=.6),D(28,ne=24,hp=10,jaw=28,ear=.4,eye='shut')],'5 14 6'),
     ('Eats, noisily',[D(26,**rt(hp=-34,jaw=18)),D(26,**rt(hp=-28,jaw=0,flap=.3)),D(26,**rt(ne=-22,hp=-20,jaw=12,eye='happy'))],'7 7 9'),
     ('Flaps its ears',[D(30,hr=12,ne=12,flap=.7,eye='shut'),D(30,hr=-12,ne=12,flap=-.4,eye='shut')],'4 4'),
     ('Trots, pleased',[D(W,dy=2,pitch=3,FN=(5,4,50),FF=(-4,2,30),HN=(-5,2,-30),HF=(4,3,-10),ne=22,hp=0,ear=-.2,flap=.5,eye='happy'),D(W,dy=0,FN=(4,0,-6),FF=(-5,1,30),HN=(-5,1,-20),HF=(4,0,0),ne=18,hp=-4,eye='happy'),D(W,dy=2,pitch=3,FF=(5,4,50),FN=(-4,2,30),HF=(-5,2,-30),HN=(4,3,-10),ne=22,hp=0,ear=-.2,flap=.5,eye='happy'),D(W,dy=0,FF=(4,0,-6),FN=(-5,1,30),HF=(-5,1,-20),HN=(4,0,0),ne=18,hp=-4,eye='happy')],'6 5 6 5'),
     ('Sits',[D(W+4,**sit()),D(W+4,**sit(flap=.3,hs=22)),D(W+4,**sit(eye='shut'))],'50 40 6'),
     ('Wallows',[D(W+4,root=back(21.5,10,150),**WAL),D(W+4,root=back(21.5,10,176),**m(WAL,dict(FN=('j',(3,8,2),(6,4.5,2),(3,2,2),160),HN=('j',(5,9,3),(0,6,3),(4,3.4,3),150),hr=-20,tk=1))),D(W+4,root=back(21.5,10,200),**m(WAL,dict(FF=('j',(3,8,2),(6,4.5,2),(3,2,2),160),HF=('j',(5,9,3),(0,6,3),(4,3.4,3),150),hs=-36)))],'10 10 10'),
     ('Startled',[D(W+6,dy=-1,ne=20,eye='wide',ear=.8,wide=.4),D(W+6,dy=6,dx=-4,pitch=10,FN=(6,8,20),FF=(3,10,30),HN=(-3,5,-20),HF=(1,6,-10),ne=30,hp=4,eye='wide',ear=.8,jaw=22)],'5 10'),
     ('Lies down',[D(W+4,**lie()),D(W+4,**lie(flap=.35,hs=20)),D(W+4,**lie(eye='half',ne=2))],'50 14 40'),
     ('Asleep, snoring',[D(W,**slab()),D(W,**slab(root=side(s.trunk[1][4]*1.03,s.H,3,-80),jaw=12)),D(W,**slab(root=side(s.trunk[1][4]*1.0,s.H,3,-80),jaw=5,flap=.3,HN=(9,3,-10)))],'40 40 10'),
     ('Held in time',[HELD(D(W,dy=2,pitch=3,FN=(5,4,50),FF=(-4,2,30),HN=(-5,2,-30),HF=(4,3,-10),ne=22,hp=0,ear=-.2,flap=.5,eye='happy'))],'hold')]
    return R
WAL=dict(FN=('j',(2,10,2),(7,6,2),(5,3,2),140),FF=('j',(1,9,2),(6,5,2),(3,2,2),150),HN=('j',(7,10,3),(2,6,3),(6,3,3),140),HF=('j',(6,9,3),(1,7,3),(4,3,3),150),ne=0,hp=6,hs=-20,eye='happy',jaw=12,tail='up',flap=-1.1,ear=-.3)
# ------------------------------------------------------------------ piglet
class Piglet(Pig):
    k_=.52; k_h=.66; H=13; HH=13.6; LEN=8; tk_=3; trunk=[(-8,0,5,5.6,4.9),(-2,-.1,5.4,6.0,5.4),(7.4,0,5,5.8,5.0)]; sh=(-.4,-3,2.5); hj=(0,-3,2.5); fl=(3.4,3.6,2.4); hl=(4.4,4,3); rf=(2.4,1.8,1.5,1.4); rh=(3.1,2.0,1.5,1.4); sole=2.0; nk=(2,.6,4.6,5.2,4.8)
    tails=dict(up=[(0,0,0),(-2.2,1.2,0),(-3.4,-.6,1.2),(-2.2,-1.4,1.8),(-1.8,.4,.8),(-4.2,1,-.4)]); tr=(1.0,.7); troot=(-4.6,2,0); cell=(80,64); gp=(38,14); st=dict(ne=14,hp=-14,tail='up',FN=(0,0),FF=(-2,0),HN=(-2,0),HF=(1.4,0)); stride=3.6; lift=2.4
def piglet_rows(s):
    D,m,W,lie,rt,sit,slab=pig_common(s,.55)
    R=town(s,run=dict(ear=.5,flap=.4,ne=18,hp=-6),idle=dict(flap=.3),T=('40 40 6','40 40 6','40 40','5 5 5 5','4 4 4 4 4'))
    R+=[('Squeals',[D(30,ne=20,hp=-2,jaw=10),D(30,ne=34,hp=20,jaw=40,ear=.4,eye='shut',dy=.6)],'5 14'),
     ('Skips',[D(W,dy=-1.6,pitch=8,ne=24,HN=(2,0,20),HF=(4,0,20),FN=(3,2,40),FF=(1,2,40)),D(W,dy=8,pitch=16,FN=(3,10,60),FF=(5,11,50),HN=(-5,6,-50),HF=(-3,7,-40),ne=28,hp=2,flap=.8,eye='happy'),D(W,dy=6,pitch=-14,bend=20,FN=(5,4,-10),FF=(7,6,-10),HN=(-4,10,-60),HF=(-2,11,-50),ne=16,hp=-6,flap=.8,eye='happy')],'5 7 7'),
     ('Roots about',[D(W,**rt()),D(W,**rt(dx=1.4,ne=-24,hp=-4,flap=.4)),D(W,**rt(ne=-32,hp=-26,jaw=14))],'7 7 7'),
     ('Drinks, tail going',[D(W,ne=18,hp=20,jaw=10,pitch=-3,tk=1,HN=(-3,0),HF=(3,0)),D(W,ne=22,hp=24,jaw=6,pitch=-3,tk=-1,dx=.8,HN=(-3,0),HF=(3,0),eye='shut')],'5 5'),
     ('Sits',[D(W+4,**sit()),D(W+4,**sit(hs=40,hr=16,flap=.4))],'50 40'),
     ('Startled',[D(W+6,dy=-1,ne=26,eye='wide',ear=.8,wide=.4),D(W+6,dy=6,dx=-3,pitch=12,FN=(4,8,20),FF=(2,9,30),HN=(-2,5,-20),HF=(1,6,-10),ne=36,hp=8,eye='wide',ear=.8,jaw=26)],'4 9'),
     ('Asleep',[D(W,**slab()),D(W,**slab(root=side(s.trunk[1][4]*1.06,s.H,2,-80),jaw=8)),D(W,**slab(HN=(5,2,-10),FN=(3,4,30),flap=.3))],'44 44 6'),
     ('Held in time',[HELD(D(W,dy=8,pitch=16,FN=(3,10,60),FF=(5,11,50),HN=(-5,6,-50),HF=(-3,7,-40),ne=28,hp=2,flap=.8,eye='happy'))],'hold')]
    return R
if __name__=='__main__':
    import sys
    if 'piglet' in sys.argv: main(__name__,'piglet','Piglet',Piglet,piglet_rows,(190,96,92),('pink','spotted','saddle','muddy'))
    else: main(__name__,'pig','Pig',Pig,rows,(170,84,80),('pink','spotted','saddle','muddy'))
