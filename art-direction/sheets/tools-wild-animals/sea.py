"""Shore and sea: harbour seal and pup, bay dolphin, three fish, a button-sized crab, and the reed frog from the marsh."""
from wild import *
from small import SILV
def arc(S,cx,cy,ang,bend=0,sway=(0,0,0)):
    """backbone as a curve: stations S from tail to nose, heading `ang` at the middle, turning `bend` degrees over the whole length. sway = sideways offset at the tail, hips, middle"""
    L=S[-1]-S[0]; th=lambda t:math.radians(ang+bend*t/L); out=[]
    for i,t in enumerate(S):
        k=np.linspace(0,t,13); x=np.trapezoid(np.cos([th(a) for a in k]),k); y=np.trapezoid(np.sin([th(a) for a in k]),k); out.append((cx+x,cy+y,sway[i] if i<len(sway) else 0))
    return dict(sp=out[:-1],hd=out[-1],hp=ang+bend*S[-1]/L)
def flip(n,a,b,w,m,nor=(0,1,0),th=.9):
    """a flat flipper from a to b, `w` wide, its flat side facing `nor`"""
    a,b=A(*a),A(*b); L=np.linalg.norm(b-a); d=nrm(b-a); u=A(*nor); u=nrm(u-d*np.dot(u,d)); R=np.array([d,u,np.cross(d,u)]).T; g=n.grp()
    n.cone(a,a+d*L*.4,w*.75,w*.6,m,.8,g); n.ell(a+d*L*.52,(L*.42,th,w),m,.8,g,R); n.ell(a+d*L*.80,(L*.24,th*.8,w*.86),m,.8,g,R)
# ------------------------------------------------------------------ seal
SS=(-37,-26,-9,9,20,29)
class Seal(Crit):
    """harbour seal: a bolster with a face. Pewter coat with darker thumbprints, cream belly, eyes like wet pebbles"""
    rad=(2.8,6.6,10.6,10,7.4,6); spm=16; kk=2.4; zoom=.80; cell=(104,80); gp=(52,14); hk=1.12
    stand=dict(sp=[(-36,4),(-25,7.6),(-8,11),(9,11.4),(18.5,15)],hd=(26,21.5),FN=None,FF=None,HN=None,HF=None,fn=(11,1,17),hf=0,hs=.3)
    def __init__(s,pup=0):
        s.pup=pup
        if pup: s.S=fur('8c7c74 b8aaa0 ddd2c6 f6efe4 fffdf8',.10,bias=.08); s.V=s.S; s.K=s.S.w(bias=-.03); s.zoom=.60; s.hk=1.42; s.rad=(2.6,7,11.4,10.6,8,6); s.cell=(84,64); s.gp=(42,12)
        else: s.S=fur('1c1e28 363a46 585e6a 7c838c a2a8ac ccd0ce',.05,gloss=.14); s.K=Mat('14141c 24262f 3a3d48 555a64 737980'); s.V=fur('6a625c a09484 cdbfa8 ece1cc fffaee',.04,bias=.08)
        sp=lambda q:noise(q*[.5,.8,.8],1,4)
        s.mat=s.S.w(lambda l,q,n:(l+(noise(q*[.3,.5,.5],1,3)-.5)*.16,[((q[:,1]<-4.6),s.V)]+([] if pup else [((sp(q)>.63)&(q[:,1]>-3.8),s.K)])))
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(6.2,5.6,5.7),s.S.w(lambda l,p,n:(l,[] if s.pup else [((noise(p*.9,1,8)>.72)&(p[:,1]>1),s.K)])),1.4,g); up=s.S.w(bias=.12)
        j=q['jaw']
        if j: h.ell((3.6,-2.9,0),(3.2,2.4,2.9),MOUTH,.3); t=h.at((1.6,-2.8,0),rz(-j)); t.ell((2.8,-.7,0),(3.2,1.3,2.6),up,.5); t.ell((2.6,.5,0),(2.2,.7,1.6),Mat('8a3a44 c8646a f09a98'),.2)
        for z in(1,-1):
            h.ell((4.7,-1.3,1.75*z),(2.7,2.1,2.3),up,.8,g)
            pass
        h.ell((7.1,.1,0),(1.1,.95,1.5),DARK)
        p,o=((3.5,1.6,3.6),(.72,.2,.62)) if not h.front else ((4.4,1.5,2.7),(1,.1,.3)); k=q['eye']; dot(h,p,o,{'open':['wkk','kkk','kkk'],'big':['wkk','kkk','kkk'],'wide':['wkk','kkk','kkk'],'shut':['...','kkk'],'half':['...','kkk','kkk'],'happy':['kkk','k.k']}[k],{'w':'ffffff','k':'0c0a10'},4)
    def extra(s,n,sp,h,q):
        m=s.S.w(bias=-.12) if not s.pup else s.S.w(bias=-.07)
        for z,k in((1,'fn'),(-1,'fr')):
            a=sp.p(.70,(0,-.45,.72*z))
            if q.get('fb'): f=sp.at(.70,(0,-.45,.72*z)); b=q['fb'] if z>0 else q.get('fbr',q['fb']); b=f.P((b[0],b[1],b[2]*z)); nor=f.D((0,.8,.6*z))
            else: t=q.get(k) or q['fn']; b=n.inv(n.P((t[0],t[1],t[2]*(z if q.get(k) is None or k=='fn' else 1)))); nor=(0,1,.15*z)
            if q.get('fb'): a,b=n.inv(f.o),n.inv(b); nor=n.R.T@nor
            flip(n,a,b,3.5,m,nor)
            d=nrm(A(*b)-A(*a)); 
            if not s.pup: [n.cone(A(*b)-d*.6+nrm(np.cross(d,A(*nor)))*w*1.7,A(*b)+d*1.0+nrm(np.cross(d,A(*nor)))*w*2,.42,.25,DARK) for w in(-1,0,1)]
        f=sp.at(0)
        for z in(1,-1): d=rz(q['hf'])@A(-1,0,q['hs']*z); a=n.inv(f.P((1,0,.8*z))); b=n.inv(f.P(d*11)); flip(n,a,b,2.7,m,n.R.T@f.D((0,.45 if q.get('fb') else 1,.9*z if q.get('fb') else .2*z)),.8)
def seal_rows(s):
    D=s.D; c=lambda y=0:cut(s.gp,y)
    ga=[dict(sp=[(-30,4.4),(-20,10),(-6,14.4),(8,11.6),(17,14.4)],hd=(24.5,20),fn=(15,1,12.5)),dict(sp=[(-35,4),(-23,7.4),(-6,12.4),(11,15.6),(20.5,20)],hd=(28,26),fn=(17,1,12.5),hf=8),dict(sp=[(-38,4),(-27,7.4),(-9,10.8),(9,10.4),(19.5,12.4)],hd=(28,17),fn=(6,1,16.5),hp=-6,hf=14)]
    ban=dict(sp=[(-34,14),(-25,8.6),(-9,10.8),(8,11.4),(17,17)],hd=(23,25),hf=-24,hs=.7)
    side=dict(roll=-62,dy=6.4,fn=(8,12,18)); bob=dict(sp=[(-6,-56),(-5,-44),(-3,-26),(0,-9),(2,0)],hd=(6.5,8),fb=(-9,-3,7))
    sw=lambda i,y=20,a=0,b=6:dict(arc(SS,0,y,a+[2,4,2,-2][i],b*[1,.3,-1,-.3][i],[(6,3,0),(0,1,0),(-6,-3,0),(0,-1,0)][i]),fb=(-12,-5+[0,2,0,-2][i],6+[0,2,0,-1][i]),hs=.15)
    top=lambda i:dict(sp=[(-35,-6,[5,0,-5,0][i]),(-25,-3.6),(-9,-3.6),(8,-1.6),(17,2)],hd=(24.5,8+[0,.6,0,-.6][i]),fb=(-10,-5,7),post=c())
    return [('Rest down',[D(DN),D(DN,eye='shut'),D(DN,hy=-34)],'60 5 40'),('Rest side',[D(SD),D(SD,eye='shut'),D(SD,hy=46)],'60 5 40'),('Rest up',[D(UP),D(UP,hy=50)],'60 40'),
     ('Shuffles down',[D(DN,**p) for p in ga],'9 7 11'),('Shuffles side',[D(SD,**p) for p in ga],'9 7 11'),('Shuffles up',[D(UP,**p) for p in ga],'9 7 11'),
     ('Bends like a banana',[D(SD,**ban),D(SD,**dict(ban,hd=(22,26.5),hy=40,eye='happy'))],'50 50'),
     ('Yawns',[D(TQ,hp=14,jaw=14,eye='half'),D(TQ,hp=34,jaw=46,eye='shut',hd=(24,23)),D(TQ,hp=4,jaw=6,eye='half')],'10 26 10'),
     ('Notices you',[D(TQ,sp=[(-36,4),(-25,7.6),(-8,11),(9,12.4),(16.5,19)],hd=(21,28),hy=30,eye='wide'),D(TQ,sp=[(-36,4),(-25,7.6),(-8,11),(9,12),(17.5,17.4)],hd=(24,24.5),hy=34,hr=16)],'26 30'),
     ('Scratches its belly',[D(TQ,**side,fr=(4,20,13)),D(TQ,**side,fr=(-2,19,14)),D(TQ,**dict(side,fn=(14,13,20)),fr=(4,20,13),eye='happy')],'8 8 16'),
     ('Claps the ground',[D(TQ,fn=(14,9,15)),D(TQ,fn=(13,1,16)),D(TQ,fn=(14,9,15),eye='happy',jaw=12)],'8 6 10'),
     ('Slips into the water',[D(SD,arcsp=1,**dict(arc(SS,2,8,-20,-10),fb=(-9,-4,7)),post=c(-2)),D(SD,**dict(arc(SS,6,-4,-42,-14),fb=(-9,-4,7)),post=c()),D(SD,**dict(arc(SS,10,-20,-62,-10),fb=(-9,-4,7),hs=.8),post=c())],'8 8 8'),
     ('Bobs in the water',[D(TQ,post=c(),**bob),D(TQ,post=c(),**dict(bob,hd=(6.5,9.4),hy=40)),D(TQ,post=c(),**dict(bob,hd=(6.5,7),eye='shut'))],'40 40 8'),
     ('Bobs, facing away',[D(UP,post=c(),**bob),D(UP,post=c(),**dict(bob,hd=(6.5,9.4),hy=50))],'40 40'),
     ('Swims on top, side',[D(SD,**top(i)) for i in range(4)],'9 9 9 9'),('Swims on top, down',[D(DN,**top(i)) for i in range(4)],'9 9 9 9'),('Swims on top, up',[D(UP,**top(i)) for i in range(4)],'9 9 9 9'),
     ('Swims under water',[D(SD,**sw(i)) for i in range(4)],'8 8 8 8'),('Rolls over under water',[D(SD,**sw(0),broll=60,hr=60),D(SD,**sw(1),broll=170,hr=170,eye='happy'),D(SD,**sw(2),broll=-70,hr=-70)],'9 16 9'),
     ('Sleep',[D(TQ,sp=[(-36,4),(-25,7.4),(-8,10.8),(9,10.4),(19,8.4)],hd=(28,6.4),eye='shut',fn=(4,1,16)),D(TQ,sp=[(-36,4),(-25,7.6),(-8,11.5),(9,11),(19,8.6)],hd=(28,6.4),eye='shut',fn=(4,1,16))],'60 60'),
     ('Held in time',[D(SD,post=held,**ga[1])],'hold')]
# ------------------------------------------------------------------ dolphin
DS=(-41,-30,-10,9,21,30)
class Dolphin(Crit):
    """bay dolphin: deep teal cloak, a swept panel of warm sand on the flank, cream belly"""
    rad=(1.7,3.4,8.6,9.4,7.6,5.8); spm=18; kk=2.4; zoom=.92; cell=(116,116); gp=(58,24); hk=1.05
    stand=dict(FN=None,FF=None,HN=None,HF=None,fk=0,fb=(-7,-6,6))
    def __init__(s):
        s.T=Mat('081e2a 113c4c 1f6070 3c8c98 74bcc0 bce6e2',gloss=.45,pat=lambda l,q,n:l+(noise(q*[.2,.6,.6],1,2)-.5)*.08); s.SA=Mat('6a4c30 a88050 d8b47c f4dcae fff4d8',gloss=.2); s.CR=Mat('5c6a76 8e9aa0 bcc6c4 dfe2d8 f6f4ea',gloss=.12)
        def pt(l,q,n):
            x,y=q[:,0],q[:,1]; e=-2.6+np.abs(x-37)*.10*(x>37)-(x<30)*(30-x)*.10
            return l,[((y<1.6-np.abs(x-30)*.05)&(x<56)&(x>14),s.SA),(y<e,s.CR)]
        s.mat=s.T.w(pt)
    def head(s,h,q):
        g=h.grp(); h.ell((0,.4,0),(6.0,5.3,5.4),s.T.w(lambda l,p,n:(l,[(p[:,1]<-1.6,s.CR)])),1.6,g); j=q['jaw']; u=h.at((3.6,-1.2,0),rz(j*.25)); d=h.at((3.0,-2.6,0),rz(-j*.75)); u.cone((0,0,0),(8.8,-.7,0),2.3,1.15,s.T,1.0,g); d.cone((0,0,0),(8.8,.4,0),1.8,1.0,s.CR,.5,g)
        if j>6: h.ell((5.4,-2.2,0),(2.6,1.0,1.4),MOUTH)
        else: [h.cone((4.2,-2.6,2.0*z),(1.4,-1.5,4.3*z),.32,.28,DARK) for z in(1,-1)]
        K={'open':['wk','kk'],'wide':['wk','kk'],'shut':['..','kk'],'half':['..','kk'],'happy':['kk','..']}[q['eye']]; p,o=((1.4,.2,4.7),(.3,.1,.9)) if not h.front else ((2.4,.2,3.9),(.8,.1,.7)); dot(h,p,o,K,{'w':'ffffff','k':'0a1016'})
    def extra(s,n,sp,h,q):
        m=s.T.w(bias=-.05); f=sp.at(.50,(0,.86,0)); g=n.grp(); f.tri((-4,0,0),(6,-.6,0),(-3.4,7.4,0),.75,m,.5,g); f.tri((-4,0,0),(-3.4,7.4,0),(-7.4,8.6,0),.6,m,.5,g); f.cone((5,-.4,0),(-6.8,8.4,0),1.0,.5,m,.5,g)
        t=sp.at(0); t=t.at((0,0,0),rz(q['fk']))
        for z in(1,-1):
            g=n.grp(); t.tri((2,0,0),(-3.6,0,0),(-7.8,0,11.4*z),.7,m,.4,g); t.tri((2,0,0),(-1.6,0,6*z),(-7.8,0,11.4*z),.7,m,.4,g); t.cone((1,0,.6*z),(-7.4,0,11.2*z),.95,.45,m,.4,g)
            e=sp.at(.68,(0,-.55,.78*z)); b=q['fb'] if z>0 else q.get('fbr',q['fb']); flip(n,n.inv(e.o),n.inv(e.P((b[0],b[1],b[2]*z))),2.5,m,n.R.T@e.D((0,.8,.6*z)),.8)
def dolphin_rows(s):
    D=s.D; c=lambda y=0:cut(s.gp,y); a=lambda *k,**e:dict(arc(DS,*k),**e)
    sw=[a(0,26,3,16,fk=20),a(0,27,0,-4,fk=0),a(0,26,-3,-18,fk=-22),a(0,25,0,2,fk=4)]
    fin=[a(-2,-3.4,14,-16,post=c()),a(0,.4,0,-26,post=c()),a(2,-2.2,-16,-24,post=c()),a(4,-12,-34,-20,fk=-10,post=c())]
    lp=[a(-8,6,66,-14,post=c()),a(-4,38,42,-26,fk=14,post=c()),a(0,54,2,-46,fk=0),a(4,38,-42,-34,fk=-14,post=c()),a(8,8,-66,-14,post=c()),a(8,-18,-84,-6,fk=0,post=c())]
    hopy=a(-4,-13,84,6,fb=(-4,-3,8))
    return [('Swims under water',[D(SD,**p) for p in sw],'8 7 8 7'),('Swims under water, down',[D(DN,**p) for p in sw],'8 7 8 7'),('Swims under water, up',[D(UP,**p) for p in sw],'8 7 8 7'),
     ('Back cuts the water, side',[D(SD,**p) for p in fin],'9 9 9 9'),('Back cuts the water, down',[D(DN,**p) for p in fin],'9 9 9 9'),('Back cuts the water, up',[D(UP,**p) for p in fin],'9 9 9 9'),
     ('Leaps, side',[D(SD,**p) for p in lp],'5 6 10 6 5 6'),('Leaps, down',[D(DN,**p) for p in lp],'5 6 10 6 5 6'),('Leaps, up',[D(UP,**p) for p in lp],'5 6 10 6 5 6'),
     ('Leaps and spins',[D(SD,**a(0,52,20,-20),broll=70,hr=70),D(SD,**a(0,54,0,-24),broll=180,hr=180),D(SD,**a(0,52,-20,-20),broll=-70,hr=-70)],'5 5 5'),
     ('Looks out at you',[D(TQ,post=c(),**dict(hopy,hp=62,hy=20)),D(TQ,post=c(),**dict(hopy,hp=40,hy=30))],'24 40'),
     ('Chatters',[D(TQ,post=c(),**dict(hopy,hp=36,hy=30,jaw=30,eye='happy')),D(TQ,post=c(),**dict(hopy,hp=44,hy=24,jaw=8))],'6 6'),
     ('Dances on its tail',[D(SD,**a(-2,30,80,16,fk=40,fb=(-3,-3,10)),post=c()),D(SD,**a(2,31,92,-14,fk=-20,fb=(-3,-6,6),jaw=20,eye='happy'),post=c())],'7 7'),
     ('Waves a flipper',[D(SD,**a(0,-1,2,-6),broll=-84,hr=-84,fbr=(-2,-3,12),post=c()),D(SD,**a(0,-1,2,-6),broll=-84,hr=-84,fbr=(4,-3,12),eye='happy',post=c())],'12 12'),
     ('Slaps its tail',[D(SD,**a(10,-3,-40,-34,fk=-34),post=c()),D(SD,**a(8,-7,-20,-8,fk=16),post=c())],'10 8'),
     ('Rests at the surface',[D(SD,**a(0,-3.6,2,-8),eye='half',post=c()),D(SD,**a(0,-4.6,2,-6),eye='shut',post=c())],'60 60'),
     ('Held in time',[D(SD,post=held,**lp[2])],'hold')]
# ------------------------------------------------------------------ fish
class Fish(Crit):
    """three shapes from one body: river carp, striped perch, coral wrasse"""
    spm=11; kk=1.4; zoom=.62; cell=(64,64); gp=(32,16); stand=dict(FN=None,FF=None,HN=None,HF=None,up='y',pf=20)
    KIND=dict(
     carp=dict(rad=((2.4,1.5),(5.0,3.2),(7.2,4.8),(6.6,4.6),(5,3.8)),hi='4a1408 8c2c10 cc5420 f08c40 ffc888',lo='8c7460 c8b49a ecdfc8 fff8ea ffffff',fin='7a2a14 b85028 e88850 ffc08c',patch='e8dccc fffaf0',barbel=1),
     perch=dict(rad=((2.2,1.4),(6.0,2.6),(9.0,3.8),(7.6,3.8),(4.8,3.2)),hi='14283c 2a506c 5088a0 8cc0cc d0ecec',lo='6c7c8c a8b8c0 d8e2e2 f8fcf8 ffffff',fin='8a5a10 c8921c f4c840 ffec98',bars=1),
     wrasse=dict(rad=((2.2,1.4),(4.4,2.6),(6.2,3.6),(5.8,3.6),(4.4,3.2)),hi='5a1034 981c4c d44468 f88890 ffc8c0',lo='6a1c4c b03c68 e87c8c ffb8ac ffe4d4',fin='0c3c50 147084 30a8b0 80e0d4',line=1,long=1))
    def __init__(s,kind):
        k=s.k=s.KIND[kind]; s.kind=kind; s.rad=k['rad']; s.H=Mat(k['hi'],gloss=.4); s.LO=Mat(k['lo'],gloss=.3,bias=.05); s.F=Mat(k['fin'],bias=.08); s.PA=Mat(k['lo'],bias=.1); DK=Mat('0c1826 1c3044 34506a')
        def pt(l,q,n):
            x,y=q[:,0],q[:,1]; o=[(y<-1.6,s.LO)]; l=l+((np.sin(x*2.2+np.round(y*.8)*3.1)*np.sin(y*2.6))>.45)*.08
            if kind=='carp': o.append(((noise(q*.24,1,12)>.60)&(y>-2.4),s.PA))
            if kind=='perch': o.append(((np.sin(x*.95+.8)>.45)&(y>-3.6+np.sin(x)*1.2),DK))
            if kind=='wrasse': o.append(((np.abs(y-.4)<1.0),s.F.w(bias=.16)))
            return l,o
        s.mat=s.H.w(pt)
    def head(s,h,q):
        g=h.grp(); w=s.rad[4][1]/3.4; h.ell((0,0,0),(5.0,s.rad[4][0]*.9,3.1*w),s.H.w(lambda l,p,n:(l,[(p[:,1]<-1.2,s.LO)])),1.4,g); j=q['jaw']; h.cone((2.6,-.3,0),(5.6,-.4,0),2.3,1.3,s.H,.8,g)
        if j: h.ring((6.4,-.5,0),(1,0,0),1.5,.6,s.LO); h.ell((6.0,-.5,0),(.7,1.1,1.1),MOUTH)
        else: h.cone((3.2,-1.6,0),(5.9,-1.1,0),1.4,.8,s.LO,.3)
        if s.k.get('barbel'): [h.cone((5.0,-1.4,1.2*z),(5.6,-4.2,2.2*z),.4,.2,s.F) for z in(1,-1)]
        for z in(1,-1): h.ell((-2.4,-.4,2.9*w*z),(1.0,2.8,.7),s.H.w(bias=-.14),.3)
        K={'open':['wk','kk'],'wide':['www','wkw','www'],'shut':['kk'],'half':['..','kk'],'happy':['wk','kk']}[q['eye']]; dot(h,(2.2,1.0,2.9*w) if not h.front else (3,1,2.4*w),(.3,.1,.9) if not h.front else (.8,.1,.7),K,{'w':'fffbe6','k':'0c0a10'})
    def extra(s,n,sp,h,q):
        m=s.F; t=sp.at(0); a=q.get('tz',0); g=n.grp(); t=t.at((0,0,0),ry(a)); b=6.4+1.6*bool(s.k.get('long'))
        for y in(1,-1): t.tri((1.5,0,0),(-2.4,0,0),(-b,5.2*y,0),.5,m,.3,g); t.tri((1.5,.6*y,0),(-3.0,3.2*y,0),(-b,5.2*y,0),.5,m,.3,g)
        u=sp.at(.52,(0,.9,0)); L=5 if not s.k.get('long') else 7; g=n.grp(); hgt=q.get('df',1.); u.tri((-L,0,0),(L,0,0),(-L*.7,3.6*hgt,0),.5,m,.3,g); u.tri((L,0,0),(-L*.7,3.6*hgt,0),(L*.4,4.6*hgt,0),.5,m,.3,g)
        v=sp.at(.30,(0,-.9,0)); v.tri((-2,0,0),(2.4,0,0),(-3,-3.4,0),.5,m,.3)
        for z in(1,-1): e=sp.at(.74,(0,-.45,.9*z)); p=math.radians(q['pf']); e.tri((1,.6,0),(1,-.8,0),(-4.4*math.cos(p),-1.6,5.4*math.sin(p)*z+1.0*z),.45,m,.2)
FS=[(-13,0),(-7,0),(1,0),(8,0)]
def fish_rows(s):
    D=s.D; c=lambda y=0:cut(s.gp,y); Y=14
    def b(k,y=Y,**e): return dict(dict(sp=[(-13,y,5.2*k),(-7,y,2.2*k),(1,y,-.6*k),(7,y,-.2*k)],hd=(12.4,y,.8*k),hy=-7*k,tz=-38*k),**e)
    sw=[b(1,pf=30),b(.1,pf=16),b(-1,pf=30),b(-.1,pf=16)]
    rt=lambda r,y,k,**e:dict(b(k,0),rot=r,dy=y,**e)
    fl=lambda k,y,rl,**e:dict(b(k,0),roll=rl,dy=y,**e)
    cu=dict(sp=[(-10,0,9),(-6,0,3),(1,0,-1),(7,0,2)],hd=(11,0,6.4),hy=-40,tz=-50)
    return [('Swims side',[D(SD,**p) for p in sw],'8 8 8 8'),('Swims down',[D(DN,**p) for p in sw],'8 8 8 8'),('Swims up',[D(UP,**p) for p in sw],'8 8 8 8'),
     ('Hangs still',[D(SD,**b(.3,pf=50)),D(SD,**b(-.2,Y+.8,pf=10))],'20 20'),('Nibbles the bottom',[D(SD,**rt(-38,11,.5,jaw=1)),D(SD,**rt(-44,10.4,-.5))],'8 8'),
     ('Notices you',[D(TQ,**b(.1),eye='wide',df=1.5,pf=80)],'24'),('Darts away',[D(TQ,**dict(cu,dy=Y)),D(SD,**b(-.5),pf=2,df=.5),D(SD,**b(.5),pf=2,df=.5)],'4 5 5'),
     ('Leaps out',[D(SD,**rt(62,8,.6),post=c()),D(SD,**rt(28,30,-.8),pf=70),D(SD,**rt(-26,31,.8),pf=70,df=1.5),D(SD,**rt(-62,9,-.5),post=c()),D(SD,**rt(-80,-4,.5),post=c())],'5 6 7 5 5'),
     ('Gulps at the surface',[D(SD,**rt(34,-2,.3,jaw=1),post=c()),D(SD,**rt(28,-4,-.3),post=c())],'10 12'),('Fin at the surface',[D(SD,**b(.8,-5.4),post=c()),D(SD,**b(-.8,-5.4),post=c())],'10 10'),
     ('Flaps on the boards',[D(TQ,**fl(-1.5,4.4,-80)),D(TQ,**fl(1.6,11,-60),jaw=1),D(TQ,**fl(-.4,3.8,-82),jaw=1),D(TQ,**fl(0,3.8,-84),eye='wide')],'5 6 5 16'),
     ('Hangs from a line',[D(SD,**rt(86,13,.6,jaw=1)),D(SD,**rt(94,13,-.6,jaw=1))],'7 7'),('Held in time',[D(SD,post=held,**rt(28,30,-.8),pf=70)],'hold')]
# ------------------------------------------------------------------ crab
class Crab(Crit):
    """button crab, no bigger than a boot buckle: plum-rose shell with a pale crescent, cream legs, one claw it is proud of"""
    zoom=.8; cell=(76,60); gp=(38,16); pitch=20; ln=(2.2,1.2)
    def __init__(s): s.SH=Mat('4a1c48 7c3468 ac5488 d880a4 f8b4c4 ffe4e4',gloss=.35,bias=.10,pat=lambda l,q,n:(l+(noise(q*.7,1,3)-.5)*.05,[((np.abs(q[:,0]+1.2-np.abs(q[:,2])*.26)<.8)&(q[:,1]>1),Mat('b87c9c f0c4cc fff0ec',bias=.1))])); s.CR=Mat('7a5e54 b89c84 e4d0b0 fff4dc ffffff',bias=.04); s.TI=Mat(s.SH.ramp,gloss=.35)
    def build(s,p):
        q=dict(dx=0,y=5.2,dz=0,yw=0,tilt=0,nod=0,R=None,L=[0]*6,lift=[0]*6,cn=(8.4,.6,8.4),cf=(7.8,.2,-7.6),on=20,of=20,eye='open',ey=1.,legs=1,sway=0); q.update(p); n=N().at((q['dx'],q['y'],q['dz']),q['R'] if q['R'] is not None else ry(q['yw'])@rx(q['tilt'])@rz(q['nod'])); g=n.grp()
        n.ell((0,0,0),(5.2,3.0,7.6),s.SH,1.0,g); n.ell((1.6,.3,0),(4.4,2.6,6.6),s.SH,1.0,g); n.ell((.6,-1.3,0),(4.6,2.2,6.4),s.CR,.4)
        for z in(1,-1): n.cone((4.6,.8,4.6*z),(6.2,1.8,5.6*z),1.0,.4,s.SH,.4,g)
        if q['ey']>0:
            for z in(1,-1): a=A(4.4,2.0,2.5*z); b=a+A(1.2,4.0*q['ey'],.7*z); n.cone(a,b,.65,.6,s.CR); n.ell(b,(1.5,1.7,1.5),DARK if q['eye']!='shut' else s.CR); (n.stamp(b+A(.8,.5,.3*z),A(.9,.3,.2*z),['w'],{'w':'ffffff'},3) if q['eye']!='shut' else None)
        for i in range(6):
            z=1 if i<3 else -1; j=i%3; x=(2.4,-.6,-3.4)[j]; sp=q['L'][i]; h=q['lift'][i]; a=A(x,-.6,6.0*z); f=A(x*1.7+(.0),0,(12.6-abs(j-1)*.8)*z)+A(0,0,sp)
            if q['legs']: ft=n.inv(A(q['dx'],0,q['dz'])+ry(q['yw'])@(f+A(0,.6+h,0)))
            else: ft=A(x*1.3,q.get('ly',3),(8.8+(i%2))*z)+A(0,h,sp)
            k=(a+ft)/2+A(0,3.0 if q['legs'] else 1.6,1.0*z); g=n.grp(); n.cone(a,k,1.0,.95,s.CR,.4,g); n.cone(k,ft,.95,.35,s.CR,.4,g)
        for c,o,z,K in((q['cn'],q['on'],1,1.35),(q['cf'],q['of'],-1,.95)):
            a=A(3.8,-.4,5.4*z); c=A(*c); e=(a+c)/2+A(-.4,.6,2.6*z); n.cone(a,e,1.1,1.0,s.CR); n.cone(e,c,1.0,1.1,s.CR); d=nrm(c-e+A(1.4,.8,-1.4*z)); u=nrm(A(0,1,0)-d*d[1]); g=n.grp(); n.ell(c+d*1.4*K,(2.0*K,1.7*K,1.5*K),s.TI,.6,g,np.array([d,u,np.cross(d,u)]).T); t=c+d*2.2*K; r=math.radians(o); d1=nrm(d*math.cos(r)+u*math.sin(r)); d2=nrm(d*math.cos(r*.3)-u*math.sin(r*.3)); n.chain([t+u*.5*K,t+u*.6*K+d1*2.0*K,t+d1*3.6*K+d*.3],[1.0*K,.85*K,.3],s.TI,.3,g); n.cone(t-u*.5*K,t+d2*3.3*K,.85*K,.3,s.CR,.3)
        return n
def crab_rows(s):
    D=s.D; c=lambda y=0:cut(s.gp,y)
    w=[dict(L=[2.2,-1.6,1.6,1.6,-2.2,2.2],lift=[0,2,0,2,0,2],y=5.4,tilt=3),dict(L=[0,1,0,1,0,1],lift=[2,0,1,0,2,0],y=6),dict(L=[-1.6,2.2,-2.2,-2.2,1.6,-1.6],lift=[2,0,2,0,2,0],y=5.4,tilt=-3),dict(L=[0,-1,0,-1,0,-1],lift=[0,2,0,1,0,2],y=6)]
    ST=dict(cn=(9,1.5,6),cf=(8.4,1,-5.4)); up=dict(cn=(7.4,9.5,9),cf=(7,8.4,-8.4),on=46,of=46); tk=dict(cn=(7,0,3.6),cf=(6.6,0,-3.4),on=4,of=4)
    return [('Stand down',[D(DN),D(DN,ey=.6),D(DN,on=44)],'40 6 14'),('Stand side',[D(SD),D(SD,on=44)],'40 14'),('Stand up',[D(UP),D(UP,y=5.8)],'40 14'),
     ('Scuttles sideways, facing us',[D(DN,**p) for p in w],'4 4 4 4'),('Scuttles sideways, facing away',[D(UP,**p) for p in w],'4 4 4 4'),('Scuttles down and up the beach',[D(SD,**p) for p in w],'4 4 4 4'),
     ('Waves its good claw',[D(DN+4,cn=(7,4,10),on=30),D(DN+4,cn=(6,10,11),on=50,tilt=-4),D(DN+4,cn=(7,11,6),on=20,tilt=-2),D(DN+4,cn=(6,10,11),on=50,tilt=-4)],'8 8 8 8'),
     ('Notices you',[D(DN,**up,ey=1.4,y=6.4,nod=14),D(DN,**dict(up,on=8,of=8),ey=1.4,y=6.4,nod=14)],'8 8'),('Backs away',[D(DN,**up,**w[0],nod=10),D(DN,**up,**w[2],nod=10)],'5 5'),
     ('Eats',[D(DN,cn=(7.4,1.4,1.6),on=8,cf=(8.4,-1.4,-6)),D(DN,cn=(9,-1.6,6),cf=(7.2,1.6,-1.4),of=8)],'9 9'),
     ('Digs itself in',[D(DN,y=3.4,tilt=6,**tk,post=c()),D(DN,y=1,tilt=-6,**tk,post=c()),D(DN,y=-1.6,**tk,ey=1.2,post=c())],'7 7 9'),('Peeks out of the sand',[D(DN,y=-3.4,**tk,ey=1.3,post=c()),D(DN,y=-3.4,**tk,ey=.4,post=c())],'50 8'),
     ('Rolled on its back',[D(DN,R=rx(180),y=4,legs=0,ly=-7,lift=[0,-1,1,0,1,-1],cn=(8,-4,7),cf=(8,-4,-6),on=40,of=40),D(DN,R=rx(180),y=4,legs=0,ly=-6,lift=[1,0,-1,-1,0,1],cn=(8,-3,8),cf=(8,-5,-5)),D(DN,R=rx(100),y=7.4,legs=0,ly=-3)],'7 7 7'),
     ('Tucks in to sleep',[D(TQ,y=3.6,**tk,ey=.1,eye='shut'),D(TQ,y=3.9,**tk,ey=.1,eye='shut')],'50 50'),('Held in time',[D(DN,post=held,**up,ey=1.4,y=6.4,nod=14)],'hold')]
# ------------------------------------------------------------------ frog
class Frog(Crit):
    """reed frog: moss green with a gold seam down each side and a throat it can blow up like a bubble"""
    zoom=.60; cell=(64,56); gp=(32,14); pitch=16; ln=(2.3,1.3)
    def __init__(s): s.G=Mat('10260e 23481a 3f7426 68a436 a4d458 e0f49c',gloss=.4,pat=lambda l,q,n:(l,[(noise(q*.6,1,5)>.70,Mat('1a3412 2c5420 4a7c34'))])); s.PL=Mat('10260e 23481a 3f7426 68a436 a4d458 e0f49c',gloss=.4); s.CR=Mat('8a8450 c4bc84 ece6bc fffce8 ffffff',bias=.08); s.GO=Mat('8a5c10 cc941c f8cc48 fff0a0',bias=.15)
    def build(s,p):
        q=dict(dx=0,y=5.6,dz=0,rot=24,R=None,hp=0,hy=0,eye='open',th=0,jaw=0,tg=0,hl=None,fl=None,sq=1.,face=0); q.update(p); n=N(); B=n.at((q['dx'],q['y'],q['dz']),q['R'] if q['R'] is not None else rz(q['rot'])); g=n.grp(); k=q['sq']
        B.ell((-1.6,0,0),(6.4,4.3*k,5.0),s.G,1.6,g); B.ell((3.0,.3,0),(4.4,3.8*k,4.8),s.G,1.6,g); B.ell((.6,-1.6,0),(6.4,3.1*k,4.6),s.CR,.5)
        for z in(1,-1): B.chain([(4.4,2.2*k,3.5*z),(0,3.0*k,3.5*z),(-6,1.6*k,2.4*z)],[.6,.75,.4],s.GO,.2)
        h=B.at((5.4,1.0,0),rz(-q['rot']*.8+q['hp'])@ry(-q['hy']-q['face'])); g=n.grp(); h.ell((1.0,0,0),(4.6,3.0,5.0),s.PL,1.2,g); d=h.at((-.6,-1.3,0),rz(-q['jaw'])); d.ell((1.8,-.3,0),(4.2,1.6,4.5),s.CR,.5)
        if q['jaw']: h.ell((1.6,-1.0,0),(3.6,1.3,3.8),MOUTH)
        if q['tg']: h.curve([(4,-1,0),(4+q['tg']*.5,.4,0),(4+q['tg'],0,0)],1.0,1.0,Mat('a83c48 e87078 ffb0a8',bias=.15)); h.ell((4+q['tg'],0,0),(1.5,1.4,1.4),Mat('a83c48 e87078 ffb0a8',bias=.15))
        if q['th']: h.ell((1.6,-3.0-q['th']*.45,0),(3.0+q['th']*.5,2.0+q['th']*.6,3.6+q['th']*.5),s.CR.w(bias=.12),.6)
        for z in(1,-1):
            h.ell((.6,2.6,3.2*z),(2.1,2.0,1.8),s.PL,.6,g)
            K={'open':['gkg','gkk'],'wide':['ggg','gkg','ggg'],'shut':['kkk'],'half':['...','gkk'],'happy':['kkk']}[q['eye']]; o=A(.45,.2,.85*z) if not q['face'] else A(1,.1,.45*z); h.stamp(A(.6,2.8,3.2*z)+o*1.8,o,K,{'g':'f8c838','k':'140e0c'},4)
        hl=q['hl'] or [(-4,0,8.4,0)]*2; fl=q['fl'] or [(6,0,5.6)]*2
        for z,H,F in((1,hl[0],fl[0]),(-1,hl[1],fl[1])):
            hip=B.P((-5.4,-.4,3.2*z)); a=A(q['dx']+H[0],H[1]+.9,H[2]*z+q['dz']); e=H[3] if len(H)>3 else 0
            kn,a=ik(hip,a,7.6,7.4,(.9,.55,.55*z)); g=n.grp(); n.cone(hip,kn,2.9,1.9,s.G,1,g); n.cone(kn,a,1.8,1.1,s.G,.8,g); f=nrm(A(math.cos(math.radians(e)),math.sin(math.radians(e)),.35*z)); 
            for w in(-.45,0,.45): n.cone(a,a+nrm(f+A(0,0,w))*5.0,.85,.6,s.PL,.2,g)
            sh=B.P((3.6,-1.2,3.9*z)); b=A(q['dx']+F[0],F[1]+.8,F[2]*z+q['dz']); el,b=ik(sh,b,3.9,3.9,(-.8,.1,.7*z)); g=n.grp(); n.cone(sh,el,1.5,1.2,s.G,.6,g); n.cone(el,b,1.2,.9,s.G,.6,g); [n.cone(b,b+nrm(A(.8,-.05,w*.7+.2*z))*2.3,.7,.5,s.PL,.2,g) for w in(-1,0,1)]
        return n
def frog_rows(s):
    D=s.D; c=lambda y=0:cut(s.gp,y)
    lp=dict(y=17,rot=22,hl=[(-17,8,4,200)]*2,fl=[(13,15,5)]*2); hop=lambda y:[D(y,y=4.6,rot=12),D(y,**lp),D(y,y=8,rot=-16,hl=[(-3,4,8,-20)]*2,fl=[(10,0,5)]*2)]
    return [('Sit down',[D(DN),D(DN,eye='shut'),D(DN,th=1.2)],'50 6 12'),('Sit side',[D(SD),D(SD,eye='shut'),D(SD,th=1.2)],'50 6 12'),('Sit up',[D(UP),D(UP,y=5.9)],'50 14'),
     ('Hops down',hop(DN),'5 7 6'),('Hops side',hop(SD),'5 7 6'),('Hops up',hop(UP),'5 7 6'),
     ('Croaks',[D(TQ,rot=30,th=2),D(TQ,rot=32,th=5,eye='happy'),D(TQ,rot=30,th=3)],'6 16 6'),('Snaps at a fly',[D(TQ,rot=20,hp=10,eye='wide'),D(TQ,rot=26,hp=16,jaw=30,tg=13),D(TQ,rot=22,eye='shut',th=1.4)],'16 5 14'),
     ('Notices you',[D(TQ,y=3.8,rot=4,sq=.86,eye='wide')],'30'),('Dives in',[D(SD,**lp),D(SD,y=11,rot=-34,hl=[(-14,20,4,140)]*2,fl=[(12,3,4)]*2),D(SD,y=1,rot=-46,hl=[(-9,13,4,130)]*2,fl=[(10,-6,4)]*2,post=c())],'6 5 5'),
     ('Eyes above the water',[D(TQ,y=-3.4,rot=8,post=c()),D(TQ,y=-4.2,rot=8,eye='half',post=c())],'60 8'),('Swims',[D(SD,y=1.6,rot=4,hl=[(-6,-1,9,170)]*2,fl=[(7,-2,7)]*2,post=c()),D(SD,y=1.8,rot=4,hl=[(-19,0,4,180)]*2,fl=[(3,-2,6)]*2,post=c())],'10 14'),
     ('Clings to a reed',[D(-90,R=np.array([[0,0,1.],[1,0,0],[0,1,0]]),y=14,hl=[(0,4,7,60)]*2,fl=[(0,21,4)]*2,cam=6),D(-90,R=np.array([[0,0,1.],[1,0,0],[0,1,0]]),y=14,hl=[(0,4,7,60)]*2,fl=[(0,21,4)]*2,cam=6,th=0,eye='half')],'50 50'),
     ('Sleep',[D(TQ,y=4.2,rot=8,eye='shut',fl=[(5,0,3)]*2),D(TQ,y=4.5,rot=9,eye='shut',th=.8,fl=[(5,0,3)]*2)],'50 50'),('Held in time',[D(SD,post=held,**lp)],'hold')]
if __name__=='__main__':
    go('harbour-seal','Harbour Seal',Seal(),seal_rows,(84,92,104)); go('seal-pup','Seal Pup',Seal(1),seal_rows,(150,132,116)); go('bay-dolphin','Bay Dolphin',Dolphin(),dolphin_rows,(24,92,108))
    for k,t,c in(('carp','River Carp',(176,76,32)),('perch','Striped Perch',(48,104,132)),('wrasse','Coral Wrasse',(176,56,92))): go({'carp':'river-carp','perch':'striped-perch','wrasse':'coral-wrasse'}[k],t,Fish(k),fish_rows,c)
    go('button-crab','Button Crab',Crab(),crab_rows,(120,52,104)); go('reed-frog','Reed Frog',Frog(),frog_rows,(60,112,36))
