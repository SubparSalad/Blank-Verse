"""Harbour cat. Four coats, one nicked ear, a tail like a question mark."""
from critter import *
TOE=Mat('8a3a34 d07a6c f0a898',bias=.2); EARIN=Mat('a8564a dc9484 f4bca8',bias=.15)
COATS=dict(ginger=dict(base='4a1c0c 8a3c14 c4682a e6984a f8c884',mark='3a140a 6a2a10 9a4a1c c07434 d89048',white=1,iris='5fae5a',stripes=1),
  tabby=dict(base='241c1c 43383a 6a5c58 94846f bcab8c',mark='120e12 241e22 3a3234 544a46 6e625a',white=0,iris='d8a02c',stripes=1),
  black=dict(base='0c0a12 1a1822 2c2a36 444250 625f6c',mark='0c0a12 1a1822 2c2a36 444250 625f6c',white=2,iris='c8c03a',stripes=0),
  calico=dict(base='7a6258 b09a88 dccab4 f6ead2 fffdf2',mark='4a1c0c 8a3c14 c4682a e6984a f8c884',white=0,iris='c89a30',stripes=0,patch='16121a 28222c 403842 5c5058'))
class Cat(Crit):
    H=21.5; HH=22; LEN=12; trunk=[(-12.4,-.2,6.4,6.2,5.0),(-5,-.4,7,5.4,4.6),(3,-.2,7,5.7,4.8),(11,.1,6,6.4,5.0)]
    sh=(-1,-2,2.9); hj=(-.5,-1.2,2.9); fl=(8.0,7.6,3.3); hl=(9.4,9.2,6.2); rf=(2.5,1.9,1.6,1.6); rh=(4.3,2.3,1.6,1.5); nk=(2.4,2.6,7.2,4.6,3.9)
    tails=dict(up=[(0,0,0),(-6,1,0),(-10,8,0),(-9.6,16,0),(-6,19.6,0),(-3.6,17,0)],low=[(0,0,0),(-6,-2,0),(-11,-9,0),(-17,-11.5,0),(-22,-9,0)],back=[(0,0,0),(-7,2,0),(-14,2,0),(-20,4,0),(-24,8,0)],puff=[(0,0,0),(-5,4,0),(-7,11,0),(-5,18,0),(-6,24,0)]); tr=(1.7,1.4)
    cell=(96,84); gp=(48,16); zoom=.94; st=dict(ne=50,hp=-8,tail='up',FN=(1,0),FF=(-2.5,0),HN=(-2.5,0),HF=(1.5,0)); stride=5.5
    def dress(s,c):
        k=COATS[c or 'ginger']; WH=s.WH=fur('7a6258 b09a88 dccab4 f6ead2 fffdf2',.05,bias=.08); BA=s.BA=fur(k['base'],.07); MK=s.MK=fur(k['mark'],.06); s.k=k; PT=s.PT=fur(k['patch'],.06) if 'patch' in k else MK; w=k['white']; stp=k['stripes']
        def body(l,q,n):
            l=l+(noise(q*[.5,.9,.9],1,3)-.5)*.14; M=[]
            if stp: M.append(((np.sin(q[:,0]*.95+noise(q,.25,4)*3+np.abs(q[:,2])*.35)>.45)&(q[:,1]>-2),MK))
            if 'patch' in k: v=fbm(q,.13,11); u=fbm(q,.12,27); M+=[((v>.50)&(q[:,1]>-2.5),MK),((u>.55)&(q[:,1]>-1.5),PT)]
            if w==1: M.append(((q[:,1]<-3.0+noise(q,.3,5)*2)|((q[:,0]>9)&(q[:,1]<2.5)),WH))
            if w==2: M.append((((q[:,0]>9)&(q[:,1]<1.5)&(np.abs(q[:,2])<3.4)),WH))
            return l,M
        s.COAT=Mat(k['base'],pat=body,bias=.05 if c=='calico' else 0); s.LEGM=BA; s.SOCK=WH if w or 'patch' in k else BA
        s.TAILM=BA
        def hp(l,q,n):
            M=[]
            if stp: M=[((q[:,1]>3.2)&(np.abs(np.sin(q[:,2]*1.25))>.86),MK),((np.abs(q[:,1]-.4-np.abs(q[:,2])*.12)<.5)&(np.abs(q[:,2])>4.2),MK)]
            if 'patch' in k: M=[((q[:,2]>.6)&(q[:,1]>-.4),PT),((q[:,2]<-1.2)&(q[:,1]>.6),MK)]
            return l,M
        s.HEAD=Mat(k['base'],pat=hp,bias=.03); s.FACE=WH if w else fur(k['base'],.04,bias=.14)
        if 'patch' in k: s.TAILM=PT; s.FACE=WH
    def paw(s,f,g,front,q,k):
        f.ell((1.0,1.5,0),(2.7,1.6,2.0),s.SOCK,.7,g)
        if front: f.cone((-.4,2.2,0),(-.6,3.6,0),1.6,1.6,s.SOCK,.5,g)
    def head(s,h,q):
        g=h.grp(); h.ell((1.0,1.2,0),(5.7,5.4,6.3),s.HEAD,1.2,g)
        for z in(1,-1): h.ell((2.4,-1.4,2.6*z),(3.1,2.6,2.9),s.FACE,.9,g)
        h.ell((5.2,-.9,0),(2.5,1.9,2.2),s.FACE,.9,g); h.ell((7.2,-.1,0),(.9,.8,1.05),TOE)
        if q['jaw']>4: j=h.at((3.4,-2.4,0),rz(-q['jaw'])); j.cone((0,0,0),(3.4,-.2,0),1.7,1.2,s.FACE,.4); j.cone((.6,1.0,0),(3.2,.8,0),1.3,.9,MOUTH)
        for z,e in((1,q['e1']),(-1,q['e2'])): cone_ear(h,(-.4,4.6,3.5*z),(-.12-e*.9,1-e*.62,.36*z+e*.3*z),6.6 if z<0 else 5.4,2.7,s.BA if not(z>0 and 'patch' in s.k) else s.PT,EARIN)
        peep(h,(5.2,1.8,3.0),(.86,.1,.55),q['eye'],iris=s.k['iris'],white='f8ffe0')
    def tailf(s,n,q):
        f=1.7 if q.get('puff') else 1; T=q['T']; banded(n,T,1.8*f,1.5*f,[s.BA,s.MK] if s.k['stripes'] else [s.TAILM],14); n.ell(T[-1],1.9*f,s.WH if s.k['white'] else (s.MK if s.k['stripes'] else s.TAILM),.5)
SIT=dict(piv=-1,pitch=56,dy=-14.6,dx=3,flex=-14,FN=(1.5,0,2),FF=(0,0,2),HN=(7,0,64,None,1.4),HF=(7,0,64,None,1.4),ne=62,hp=-6,tail='low',tw=[(-14,2.4,3),(-15,1.9,9),(-6,1.7,12),(4,1.8,11),(9,2.0,8)])
LOAF=dict(dy=-15,flex=6,FN=('j',(-5,3,1.2),(3,2.2,1.4),(5.5,.2,.6)),FF=('j',(-5,3,1.2),(3,2.2,1.4),(5.5,.2,.6)),HN=(8,0,64,None,1.2),HF=(8,0,64,None,1.2),ne=58,hp=-8,tw=[(-20,2.2,4),(-16,1.8,10),(-6,1.7,11),(3,1.8,9)])
def rows(s):
    D=s.D; m=merge; W=s.SIDE; sit=lambda **k:m(SIT,k); loaf=lambda **k:m(LOAF,k)
    t2=[(-14,2.4,3),(-15,1.9,9),(-6,1.7,12),(4,2.4,11),(8,4.6,9)]
    cr=dict(dy=-7.5,pitch=-4,ne=12,hp=-4,FN=(3,0,14),FF=(-3,0,14),HN=(2,0,28),HF=(6,0,28),eye='wide',tail='back',ta=-14)
    R=[('Stand down',[D(76,hs=14),D(76,hs=14,dy=-.6,ear=.15,tk=.8),D(76,hs=14,eye='shut')],'40 40 6'),('Stand side',[D(W),D(W,dy=-.6,ta=5,ne=48),D(W,eye='shut')],'40 40 6'),('Stand up',[D(-104),D(-104,dy=-.6,tk=1.4)],'40 40'),
     ('Walk down',s.walk(76),'7 7 7 7'),('Walk side',s.walk(W),'7 7 7 7'),('Walk up',s.walk(-104),'7 7 7 7'),
     ('Run',s.run(W,tail='back',ne=28,hp=-2),'5 5 5 5 5'),
     ('Sits',[D(W,**sit()),D(W,**sit(tw=t2,ear=.1)),D(W,**sit(eye='half',ne=60)),D(W,**sit(eye='happy',ne=60))],'60 14 20 40'),
     ('Sits, facing us',[D(66,**sit(hs=66)),D(66,**sit(hs=80,hr=12,tw=t2)),D(66,**sit(hs=66,eye='shut'))],'60 40 8'),
     ('Watches the sea',[D(-104,**sit(tw=[(-14,2.2,-3),(-19,1.8,-9),(-24,1.8,-15),(-26,1.8,-21)])),D(-104,**sit(hs=-36,tw=[(-15,2.2,0),(-22,1.8,1),(-28,1.8,5),(-32,2.0,10)])),D(-104,**sit(hs=30,tw=[(-14,2.2,3),(-19,1.8,9),(-24,1.8,14),(-26,2.6,20)]))],'70 40 40'),
     ('Meows',[D(28,ne=54,hp=4,jaw=6),D(28,ne=60,hp=14,jaw=30,ear=.25,eye='happy')],'6 20'),
     ('Washes a paw',[D(34,**sit(FN=('j',(4,18,1.6),(9.5,23.5,2),(9.2,27.6,1),70),ne=58,hp=-26,hs=30,eye='shut',jaw=12)),D(34,**sit(FN=('j',(4,19,1.6),(10,25.5,2.4),(7.6,29.8,1.8),110),ne=56,hp=-30,hs=34,hr=10,eye='shut')),D(34,**sit(FN=('j',(4,20,2.4),(8.5,28,4.4),(4.6,33,4.6),150),ne=54,hp=-34,hs=36,hr=22,e1=.8,eye='shut')),D(34,**sit(FN=('j',(4,19,1.6),(9.5,24.5,2.2),(8.6,28.6,1.4),90),ne=57,hp=-28,hs=32,hr=5,eye='shut',jaw=14))],'9 9 11 9'),
     ('Stretches',[D(W,pitch=-27,piv=-1,dy=1,FN=(11,0,-52),FF=(8,0,-50),HN=(0,0),HF=(3,0),ne=26,hp=6,eye='shut',jaw=26,ear=.6,flex=-18,ta=6),D(W,pitch=-29,piv=-1,dy=1.5,FN=(13,0,-56),FF=(10,0,-54),HN=(-1,0),HF=(2,0),ne=16,hp=2,eye='shut',ear=.3,flex=-20,ta=12),D(W,dx=3,pitch=5,piv=1,dy=-1,FN=(-3,0,8),FF=(-6,0,14),HN=(-13,1.4,-44),HF=(1,0),ne=58,hp=12,eye='shut',flex=-10,tail='back')],'12 26 20'),
     ('Arches its back',[D(W,dy=4,flex=46,arch=5,FN=(-2,0,4),FF=(-5,0,6),HN=(4,0,-6),HF=(7,0,-6),ne=22,hp=2,ear=1,jaw=24,eye='angry',tail='puff',puff=1),D(W,dy=4.6,dx=-1.5,flex=52,arch=5.5,FN=(-1,0,2),FF=(-4,3,30),HN=(4,0,-6),HF=(7,0,-6),ne=18,hp=2,ear=1,jaw=32,eye='angry',tail='puff',puff=1,tk=1)],'7 7'),
     ('Creeps, then pounces',[D(W,**cr),D(W,**m(cr,dict(dx=1.5,FN=(-2,0,24),FF=(5,1,6),HN=(6,0,28),HF=(1,0,28),bend=6))),D(W,**m(cr,dict(dy=-8.4,dx=-1,pitch=-9,HN=(5,0,34),HF=(7,0,34),flex=18,ta=20))),D(W,dx=6,dy=9,pitch=14,FN=(13,17,-30),FF=(15,20,-34),HN=(-12,6,-44),HF=(-9,4,-40),ne=36,hp=-14,eye='wide',ear=.2,tail='back',ta=-10),D(W,dx=10,dy=-1,pitch=-24,FN=(8,0,-18),FF=(5,0,-14),HN=(0,7,-20),HF=(4,6,-10),ne=0,hp=-44,tail='back',ta=26,flex=14)],'16 16 12 8 18'),
     ('Bats at something',[D(26,**sit(FN=(6,7,40),ne=48,hp=-26,eye='wide')),D(26,**sit(FN=('j',(5,14,1),(10,17,1.5),(14,18.5,2),20),ne=50,hp=-20,eye='wide',ear=.1)),D(26,**sit(FN=('j',(5,10,1),(11,8,1.5),(15,5.5,2),-30),ne=44,hp=-34,eye='wide'))],'10 6 9'),
     ('Rubs against you',[D(24,ne=34,hp=6,hr=26,hs=14,roll=8,bend=14,eye='happy',ta=8),D(24,ne=40,hp=12,hr=-14,hs=-10,roll=-5,bend=-10,eye='happy',ta=2,tk=1.6,FN=(-3,0,6),FF=(3,0),HN=(2,0),HF=(-3,0))],'16 16'),
     ('Eats',[D(26,**loaf(dy=-9,pitch=-8,flex=8,FN=(2,0,10),FF=(-1,0,10),HN=(5,0,46),HF=(5,0,46),ne=-16,hp=-46,tw=[(-20,4,3),(-24,1.9,8),(-20,1.7,13)])),D(26,**loaf(dy=-9,pitch=-8,flex=8,FN=(2,0,10),FF=(-1,0,10),HN=(5,0,46),HF=(5,0,46),ne=-12,hp=-40,jaw=14,eye='shut',tw=[(-20,4,3),(-25,1.9,6),(-23,2.4,12)]))],'9 9'),
     ('Startled',[D(26,dy=-3,ne=30,ear=.9,eye='wide',wide=.4,tail='puff',puff=1),D(26,dy=12,flex=30,arch=2,FN=(4,14,20),FF=(-1,15,30),HN=(-3,11,-20),HF=(3,10,-10),ne=46,hp=10,ear=.8,eye='wide',jaw=14,tail='puff',puff=1)],'5 10'),
     ('Loafs',[D(24,**loaf()),D(24,**loaf(dy=-15.5,eye='half',ne=55)),D(24,**loaf(eye='happy',ne=54,hp=-12))],'50 50 60'),
     ('Belly up',[D(24,root=back(21.5,5.6,158),**BELLY),D(24,root=back(21.5,5.6,172),**m(BELLY,dict(FN=('j',(2,8,1.5),(5,3,1),(1,2.4,.6),160),HN=('j',(5,13,3),(-3,8,3),(1,4,3),160),hr=-40,hs=-50,tk=1.5)))],'18 18'),
     ('Asleep, tail over nose',[D(24,**RING),D(24,**m(RING,dict(dy=-14.4,flex=62))),D(24,**m(RING,dict(dy=-14.4,flex=62,e1=.8)))],'60 60 8'),
     ('Held in time',[HELD(D(W,dx=6,dy=9,pitch=14,FN=(13,17,-30),FF=(15,20,-34),HN=(-12,6,-44),HF=(-9,4,-40),ne=36,hp=-14,eye='wide',ear=.2,tail='back',ta=-10))],'hold')]
    return R
RING=dict(tl=.74,dy=-15,dx=-1,flex=58,arch=1.5,pitch=-4,FN=('j',(-3,2.6,1.5),(4,1.8,3.5),(7,.2,3.5)),FF=('j',(-3,2.6,1.2),(4,1.8,1.4),(6,.2,.6)),HN=(9,0,66,None,1.6),HF=(8,0,66,None,1.2),ne=-22,ns=34,nl=.9,hs=48,hp=-6,hr=8,eye='shut',ear=.15,tw=[(-16,2.6,4),(-15,2.0,10),(-6,1.9,13.5),(4,2.0,14),(10,2.4,12)])
BELLY=dict(FN=('j',(2,9,1.5),(6,5,1),(3,2.5,.6),150),FF=('j',(1,8,1.5),(5,3,1),(1,1.5,.6),160),HN=('j',(7,12,3),(-1,7,3),(4,3,3.4),150),HF=('j',(6,13,3),(-2,9,3),(2,4,3.4),150),ne=4,hp=12,hs=-44,hr=-24,eye='happy',tail='back',ta=-10)
if __name__=='__main__': main(__name__,'harbour-cat','Harbour Cat',Cat,rows,(176,88,30),('ginger','tabby','black','calico'))
