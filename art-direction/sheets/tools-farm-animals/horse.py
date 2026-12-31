"""Cart horse. Deep chest, feathered feet, patient. Bay, chestnut with a pale mane, dapple grey, black with white feet. Bare: tack() is empty for whoever needs a saddle or harness."""
from equine import *
COATS=dict(bay=dict(base='2a1210 4c2016 74331e 9a4a28 bc6838 d89054',hair='0c090c 1c161a 30272a 4a3e3e 685856',leg='100b0d 21191b 382b2b 524241',blaze=.9),
 chestnut=dict(base='3c160e 68280f 943f16 bc5c22 dc8238 f4ac60',hair='6a4a2c 9c7646 cca468 ecd094 fff0c4',leg=None,sock=1,blaze=1.6),
 dapple=dict(base='35363f 565964 7e828c a8acb2 cdd0d0 eeeee8',hair='22222a 3c3d48 5e606c 8a8d96 b6b9bc',leg='1e1e26 34353f 50525e 727580',dap=1),
 black=dict(base='0e0c12 1c1922 2e2a35 45404c 625c68 847e88',hair='08070a 151219 26222c 3c3742 57515c',leg=None,sock=1,blaze=1.1))
WHITE=fur('8a7c72 b8aa9a dcd0be f4ecdc fffaf0',.06)
class Horse(Equine):
    H=55; HH=55.5; LEN=21; tk_=9; trunk=[(-21,.6,14,15.2,13.4),(-7,-1.2,16,14.8,13.6),(7,-1.0,15,15.6,13.4),(20,.6,12.5,16,11.8)]
    sh=(0,-4,6.2); hj=(-1.5,-1,6.4); fl=(14.5,17,14.5); hl=(17,16.5,17.5); rf=(7.4,4.5,3.2,2.9); rh=(10.4,5.6,3.5,3.0); hk=9; sole=6.6; hooft=1.12
    nk=(4,8,25,10.6,6.6); ndeep=4.6; nup=.10; tails=dict(up=[(0,0,0),(-6,1.6,0),(-10,-8,0),(-10.5,-22,0),(-9,-33,0)],fly=[(0,0,0),(-8,5,0),(-19,5,0),(-31,-1,0),(-41,-9,0)],lie=[(0,0,0),(-7,0,0),(-12,-9,1),(-20,-13,3),(-28,-13.5,5)]); troot=(-13,6.6,0)
    cell=(216,168); gp=(98,18); st=dict(ne=50,hp=-46,tail='up',FN=(-3,0),FF=(4,0),HN=(-6,0),HF=(3,0)); stride=11; lift=7; bob=1.1; SIDE=20; rx_=.62; gal=1.1; reach=1.50; mane=(12.5,2.3); feather=1; ln=(3.6,2.0)
    def dress(s,c):
        s.cn=c or 'bay'; k=COATS[s.cn]; dp=k.get('dap')
        def p(l,q,n):
            l=l+(noise(q*[.12,.25,.25],1,3)-.5)*.10
            if dp: c_=cracks(q+(noise(q,.2,5)[:,None]-.5)*3,.15,8); l=l*.86+np.clip(c_*.10,0,.26)-.20+np.clip(q[:,1]*.004,-.10,.06)
            return l
        b=k['base']; s.COAT=Mat(b,pat=p,bias=.02,gloss=.16); s.HAIR=fur(k['hair'],.12,scale=(.3,.3,.3)) if 0 else Mat(k['hair'],pat=lambda l,q,n:l+(noise(q*[.5,.1,.5],1,9)-.5)*.22,bias=.03)
        s.LEGM=Mat(k['leg'],bias=.04) if k.get('leg') else s.COAT; s.SOCK=(WHITE,WHITE) if k.get('sock') else (None,None); s.sockh=.5; bl=k.get('blaze',0); fc=blaze(1.,3.0,bl*1.25) if bl else None
        s.HEADM=Mat(b,pat=lambda l,q,n:(l+(noise(q,.3,3)-.5)*.08,[(fc(q),WHITE)] if fc else []),bias=.03,gloss=.1); s.MUZ={'bay':Mat('150f11 2a1e1e 463432 66504a'),'dapple':Mat('26252c 44434c 66656e 8c8b92'),'black':Mat('100e14 221e27 3a3540 5a5460'),'chestnut':Mat('6e4a40 9c7264 c69c88 e8c4ac')}[s.cn]
        s.EARM=Mat(b,bias=.02); s.EARIN=Mat('3a2422 6a4840 9a7466',bias=.05); s.iris='7a4420'; s.HOOF=Mat('4a3c30 7a6650 a89272 cdb994') if k.get('sock') else Equine.HOOF
    def forelock(s,h,q,K):
        g=h.grp(); w=q.get('wind',0)
        for z,l in((-1.6,8),(0,10.5),(1.6,8.5)): h.chain([(-2.4,6.2,z*.6),(1.4,7.4+w*1.5,z),(l*(1-w*1.4),5.6+w*4,z*1.3),(l*1.25*(1-w*1.6),4.2+w*5,z*1.5)],[1.9,1.9,1.4,.4],s.HAIR,.7,g)
    def coat(s,n,q): s.crest(n,q)
    def tailf(s,n,q): s.tailhair(n,q)
def rows(s):
    D=s.D; W=s.SIDE; f,m,lie,graze,flat,rear,buck,trot=rest(s); Y=lambda **a:D(W,**a)
    R=town(s,run=dict(ne=34,hp=-26,tail='fly',wind=.9,ear=.25),idle=dict(tk=1.6),T=('44 44 6','44 44 6','44 44','8 8 8 8','5 5 5 5 5'))
    doz=dict(ne=18,hp=-52,eye='half',ear=.35,HN=(-2*f,2.2*f,-30,-34),HF=(3*f,0),dy=-1,roll=-2); pull=lambda **a:m(dict(ne=26,hp=-56,pitch=-7,dy=-3,ear=.3),a)
    pw=[dict(FN=(11,0,-16),FF=(-1,0),HN=(-13,1,-18),HF=(3,0)),dict(FN=(3,0),FF=(3,8,58),HN=(-4,6,-30),HF=(-6,0,-4)),dict(FF=(11,0,-16),FN=(-1,0),HF=(-13,1,-18),HN=(3,0)),dict(FF=(3,0),FN=(3,8,58),HF=(-4,6,-30),HN=(-6,0,-4))]
    R+=[('Trot',trot(W,ne=54,hp=-42,ta=-16,wind=.25,ear=.05),'6 6 6 6'),
     ('Pulls a load',[Y(**pull(**p)) for p in pw],'11 9 11 9'),
     ('Grazes',[Y(**graze()),Y(**graze(jaw=12,dx=1,hp=-64)),Y(**graze(chew=1,ne=-54,hp=-66,e1=.4)),Y(**graze(chew=-1,hs=14,ne=-54,tk=-1.6))],'20 9 9 14'),
     ('Drinks',[Y(ne=-26,hp=-54,nl=1.2,pitch=-2,FN=(4,0),FF=(-4,0)),Y(ne=-29,hp=-50,nl=1.2,pitch=-2,FN=(4,0),FF=(-4,0),jaw=6,ear=.3)],'14 14'),
     ('Whinnies',[D(26,ne=56,hp=-30,jaw=6,ear=0),D(26,ne=66,hp=-4,jaw=24,ear=.35,wind=.2,dy=.5),D(26,ne=68,hp=2,jaw=17,ear=.35,hs=6,wind=.3),D(26,ne=58,hp=-24,jaw=5)],'7 12 12 9'),
     ('Tosses its head',[Y(ne=34,hp=-62,ear=.4),Y(ne=66,hp=-8,wind=.6,ear=.4,hr=8),Y(ne=54,hp=-38,wind=.25,hr=-8)],'7 9 8'),
     ('Paws the ground',[Y(FN=(12,13,46),ne=44,hp=-60),Y(FN=(16,4,-14),ne=40,hp=-62),Y(FN=(5,0,14),ne=38,hp=-64),Y(FN=(-10,2,44),ne=40,hp=-62)],'7 6 6 7'),
     ('Swishes at flies',[Y(tk=3,ta=22,tail='up',ear=.3),Y(tk=-3,ta=10,ear=-.1,eye='shut'),Y(tk=2,ta=26,HN=(-1,9,-34),ear=.4),Y(tk=-2,ns=38,hs=66,ne=30,hp=-34,ear=.3)],'8 8 8 16'),
     ('Turns to look',[Y(ns=16,hs=34,ne=54),Y(ns=24,hs=58,ne=56,hp=-38),Y(ns=24,hs=58,ne=56,hp=-38,eye='shut')],'10 50 6'),
     ('Nuzzles',[D(30,ne=30,hp=-44,eye='soft'),D(30,ne=26,hp=-32,dx=2,eye='shut',ear=.25,jaw=3),D(30,ne=32,hp=-30,dx=2,hr=12,eye='shut',ear=.25)],'14 16 16'),
     ('Rears',[Y(pitch=9,piv=-1,dy=-6,HN=(3,0,14),HF=(9,0,14),FN=(3,4,40),FF=(0,2,20),ne=48,ear=.4),Y(**rear()),Y(**rear(pitch=54,ne=86,hp=-10,jaw=20,FN=(26,43,66),FF=(20,33,100),wind=.5,eye='wide')),Y(pitch=20,piv=-1,dy=-4,HN=(1,0,8),HF=(8,0,8),FN=(15,18,46),FF=(18,22,30),ne=58,hp=-36,ear=.3,wind=.4)],'7 8 16 7'),
     ('Startled',[Y(dy=-3,ne=66,hp=-22,eye='wide',ear=-.1,HN=(-1,0),HF=(8,0),wide=.3),D(W+8,dy=-4,dx=-6,pitch=7,ne=74,hp=-22,eye='wide',ear=.1,FN=(12,0,-22),FF=(16,0,-26),HN=(4,0,10),HF=(11,0,14),wind=.3,ta=26,wide=.4)],'6 20'),
     ('Shakes itself',[D(26,roll=9,ne=30,hp=-52,hr=22,ear=.5,wind=.35,eye='shut',wide=.4),D(26,roll=-9,ne=30,hp=-52,hr=-22,ear=.1,wind=.35,eye='shut',wide=.4)],'5 5'),
     ('Dozes on its feet',[Y(**doz),Y(**m(doz,dict(eye='shut',ne=15))),Y(**m(doz,dict(eye='shut',ne=16,e1=-.1,tk=1.2)))],'60 60 12'),
     ('Lies down',[D(W+2,**lie(tail='lie')),D(W+2,**lie(tail='lie',ear=.25,ns=14,hs=26)),D(W+2,**lie(tail='lie',eye='shut',ne=48))],'56 40 6'),
     ('Asleep',[D(W+2,**flat()),D(W+2,**flat(root=side(s.trunk[1][4]*1.03,s.H,3,-80),e1=0))],'56 56'),
     ('Rolls',[D(W+2,root=back(s.H,17,150),**rollpose(s,f)),D(W+2,root=back(s.H,17.5,178),**m(rollpose(s,f,4),dict(hs=14))),D(W+2,root=back(s.H,17,206),**m(rollpose(s,f,-3),dict(hs=-24)))],'10 10 10'),
     ('Gets up',[D(W+2,piv=-1,pitch=26,dy=-32,ne=58,hp=-40,FN=(16,0,-22),FF=(8,0,-10),HN=folds(s.H,17,19,3,True,1.95)['HN'],HF=folds(s.H,17,19,3,True,1.95)['HF'],tail='lie'),D(W+2,pitch=12,dy=-13,ne=44,hp=-50,FN=(10,0,-14),FF=(4,0,-4),HN=(8,0,20),HF=(12,0,26),ta=10)],'10 8'),
     ('Held in time',[HELD(Y(**rear(pitch=54,ne=86,hp=-10,jaw=20,FN=(26,43,66),FF=(20,33,100),wind=.5,eye='wide')))],'hold')]
    return R
if __name__=='__main__': main(__name__,'cart-horse','Cart horse',Horse,rows,(132,66,34),('bay','chestnut','dapple','black'),k=2)
