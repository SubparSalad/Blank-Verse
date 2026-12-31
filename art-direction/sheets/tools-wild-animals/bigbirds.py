"""Shore gull, tawny owl, heron, street pigeon and dove, kingfisher."""
from birds import *; from small import SILV
W_='7c7886 b0acb4 dcd8d6 f6f2ea fffffa'
class Gull(Bird):
    """small shore gull: chocolate hood, coral bill and legs, pearl wings with a white leading edge. Round, light and polite, so nobody takes it for a Wreck Gull"""
    L=11; ry_=6.2; rz_=5.6; Y=16.2; PIT=5; HD=(12.4,8.4,0); nr=(4.8,4.0); tl=8.6; tw_=2.2; shin=(5.6,6.2); lr=.78; toe=4.4; web=1; span=1.5; chord=.95; zoom=.74; cell=(112,84); gp=(54,14); FT=(2.0,-1.0); fs=2.4; fing=7; hk=1.08
    def __init__(s):
        s.WH=fur(W_,.03,bias=.10); s.PE=fur('4e5668 78849a a2b0c2 c6d2de e8f0f4',.04,bias=.04); s.BODY=s.WH; s.COV=s.PE; s.SEC=s.PE.w(bias=.08); s.PRI=Mat('16161e 2a2a34 44444e'); s.PRB=s.WH; s.TAIL=s.WH; s.LEG=Mat('6a1c1a a8342c dc5c48 ff9478',bias=.1); s.BEAK=Mat('5a1416 98282a d04a3e ff8a70',gloss=.3,bias=.08); s.HOOD=Mat('1e100e 38201a 583428 7a4e3c 9a6a52',gain=.95)
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(4.9,4.6,4.3),s.WH.w(lambda l,p,n:(l,[((p[:,0]>-1.9-p[:,1]*.35),s.HOOD)])),.8,g); u=h.at((4.0,-.5,0),rz(q['jaw']*.4)); d=h.at((4.0,-1.1,0),rz(-q['jaw']*.6)); gb=h.grp(); u.cone((0,0,0),(4.6,-.1,0),1.4,.9,s.BEAK,.5,gb); u.cone((4.4,-.1,0),(6.0,-1.0,0),.9,.3,s.BEAK,.5,gb); d.cone((0,0,0),(4.8,-.1,0),1.1,.45,s.BEAK)
        K={'open':['ww','wk'],'wide':['ww','wk'],'shut':['..','ww'],'half':['..','wk'],'happy':['ww','..']}[q['eye']]; p,o=((2.4,1.4,3.2),(.5,.15,.85)) if not h.front else ((3.2,1.3,2.7),(1,.1,.35)); dot(h,p,o,K,{'w':'f4ece0','k':'0a0608'})
        if q.get('chip'): h.cone((8.6,-1.6,-2.4),(9.2,-1.2,3.2),.8,.8,Mat('9a6018 d89c30 f8d068',bias=.2))
class Pigeon(Bird):
    """street pigeon with a green and violet collar"""
    L=10; ry_=6.2; rz_=5.6; Y=13.6; PIT=16; HD=(9.8,9.8,0); nr=(4.8,3.1); tl=11; tw_=2.4; shin=(4.8,5.2); lr=.75; toe=3.2; span=1.15; chord=1.05; zoom=.70; cell=(96,76); gp=(46,12); FT=(1.8,-.8); fs=2.4
    def __init__(s,dove=0):
        s.dove=dove
        if dove: s.G=fur(W_,.03,bias=.10); s.BODY=s.G; s.COV=s.G; s.SEC=s.G.w(bias=.04); s.PRI=s.G.w(bias=.0); s.TAIL=s.G; s.HD_=s.G; s.EY=('241014','fff8f0')
        else:
            s.G=fur('2c3042 4a5268 6e7a92 98a4b8 c4ccd6',.05); GN=Mat('10322c 1c5a48 34886a 6cc09a',gloss=.4); VI=Mat('321a40 5c3068 8c5494 c08cc0',gloss=.4); s.BODY=s.G.w(lambda l,q,n:(l,[((q[:,0]>4.2)&(q[:,0]<8),VI)])); s.NMAT=GN; s.COV=s.G.w(lambda l,q,n:(l+.08,[(np.abs(q[:,0]+5.0)<.75,DARK),(np.abs(q[:,0]+1.8)<.6,DARK)])); s.SEC=s.G.w(bias=.05); s.PRI=Mat('16181f 2a2d3a 444858'); s.TAIL=s.G.w(bias=-.10); s.HD_=s.G.w(bias=-.05); s.EY=('180c08','ff9a3c')
        s.LEG=Mat('6a2222 a83e38 d86a5c',bias=.05); s.BEAK=Mat('2a2226 50444a 7c6e72'); s.CERE=Mat('a89c98 e0d8d0 fffcf4',bias=.2)
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(3.9,3.7,3.4),s.HD_,.8,g); u=h.at((3.2,-.5,0),rz(-q['jaw']*.2)); u.cone((0,0,0),(3.4,-.9,0),1.05,.4,s.BEAK); h.ell((3.7,.3,0),(1.1,.8,1.1),s.CERE); k,i=s.EY
        K={'open':['ik'],'wide':['ik','ii'],'shut':['kk'],'half':['kk'],'happy':['kk']}[q['eye']]; p,o=((1.8,.8,2.8),(.5,.15,.85)) if not h.front else ((2.4,.8,2.3),(1,.1,.4)); dot(h,p,o,K,{'i':i,'k':k})
        if q.get('crumb'): h.ell((6.6,-1.6,0),(1.4,1.2,1.3),Mat('8a5a24 c8944c f4cc84',bias=.2))
class King(Bird):
    """kingfisher: a dagger with a bird behind it. Copper below, river blue above"""
    L=7.4; ry_=5.2; rz_=4.8; Y=11; PIT=46; HD=(8.2,3.2,0); nr=(4.4,4.0); tl=5.5; tw_=1.9; shin=(3,3.4); lr=.7; toe=2.6; span=1.05; chord=.95; zoom=.66; cell=(84,72); gp=(40,14); FT=(1.2,.2); fs=1.8; hk=1.18
    def __init__(s):
        s.BL=fur('0a2c4a 0f4f7c 1a7eb0 3cb4d8 98ecf4',.10,gloss=.2); s.CU=fur('4a1a0a 86340e c25a1c ee8a38 ffc27a',.05,bias=.04); s.WH=fur(W_,.03,bias=.1); s.BODY=s.CU.w(lambda l,q,n:(l,[(q[:,1]>1.2,s.BL.w(bias=.10))])); s.COV=fur('08243c 0e4468 186a96 3098c0 78d0e8',.16); s.SEC=s.COV.w(bias=-.04); s.PRI=Mat('061a2c 0c3450 14506e'); s.TAIL=s.BL; s.LEG=Mat('7a1c10 b83c20 ee7040',bias=.1); s.BEAK=Mat('100c12 262028 463e48',gloss=.4)
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(4.9,4.4,4.2),s.BL,.8,g); h.ell((2.0,-1.0,0),(3.0,2.1,3.7),s.CU,.4,g); h.ell((-.6,-3.0,0),(3.4,1.6,3.0),s.WH,.4,g); 
        for z in(1,-1): h.ell((-2.8,-.8,3.2*z),(1.6,1.3,1.0),s.WH,.3)
        u=h.at((4.0,-.2,0),rz(q['jaw']*.4)); d=h.at((4.0,-.7,0),rz(-q['jaw']*.6)); u.cone((0,0,0),(9.4,-.5,0),1.4,.35,s.BEAK); d.cone((0,0,0),(8.8,-.1,0),1.1,.3,s.BEAK if not q.get('she') else s.CU)
        K={'open':['wk','kk'],'wide':['wk','kk'],'shut':['..','kk'],'half':['..','kk'],'happy':['kk','..']}[q['eye']]; p,o=((2.4,.9,3.2),(.55,.15,.8)) if not h.front else ((3.1,.9,2.7),(1,.1,.35)); dot(h,p,o,K,{'w':'fffdf4','k':'0a080c'})
        if q.get('fish'): f=h.at((10.6,-1.0,0),ry(80)@rz(q.get('flap',0))); f.cone((-4.2,0,0),(3.0,0,0),1.9,.9,SILV); f.tri((2.8,0,0),(6.4,2.2,0),(6.4,-2.2,0),.4,SILV)
class Owl(Bird):
    """tawny owl: bark-brown and cream, a heart of a face, two leaf-shaped tufts, eyes like lamps"""
    L=9.4; ry_=7.4; rz_=7.4; Y=14.6; PIT=76; HD=(11.2,-1.6,0); nr=(7.0,6.2); tl=9; tw_=2.6; tn=5; shin=(3.4,3.6); lr=1.05; toe=2.8; span=1.55; chord=1.45; zoom=.92; cell=(120,96); gp=(58,14); FT=(2.4,2.0); fs=2.8; fing=6; hipx=-1.6; hk=1.08
    BEAT=((52,14,6,0,-1.4),(14,10,2,0,.4),(-34,-22,-4,0,1.8),(-6,-40,18,.3,.4))
    def __init__(s):
        s.BK=fur('1e120e 3c261a 624229 8c643e b48c5c d8b484',.16,(.7,.9,.9)); s.CR=fur('6e5444 a4886c d2b892 f2e0bc fffaea',.05,bias=.08); s.BODY=s.BK.w(lambda l,q,n:(l,[((q[:,1]<.4)&~((noise(q*[.34,1.1,1.1],1,4)>.66)),s.CR)])); s.COV=s.BK.w(lambda l,q,n:(l+(noise(q*[.7,.9,.9],1,3)-.5)*.3,[((np.abs(q[:,0]+1.2-np.round((q[:,0]+1.2)/4.4)*4.4)<.62)&(q[:,1]>.6),s.CR.w(bias=-.06))])); BAR=lambda b:s.BK.w(lambda l,q,n:(l+b,[(np.abs((q[:,0]+q[:,1]*.5)-np.round((q[:,0]+q[:,1]*.5)/4.2)*4.2)<.7,s.CR.w(bias=-.10))])); s.SEC=BAR(-.02); s.PRI=BAR(-.08); s.TAIL=BAR(0); s.LEG=s.CR.w(bias=-.02); s.BEAK=Mat('4a3a20 8a7038 c8a858 f0dc98',bias=.1); s.RIM=Mat('2a140c 54281464 7a3e20'.replace('54281464','542814')); s.THIGH=s.CR
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(6.0,5.9,7.0),s.BK,1.2,g)
        for z in(1,-1):
            o=nrm(A(1,.02,.34*z)); c=A(4.2,-.4,2.8*z); h.disc(c,o,3.9,.9,s.RIM,.5); h.disc(c+o*.7+A(0,-.1,-.1*z),o,3.2,.9,s.CR.w(bias=.12),.4); h.chain([(4.6,3.6,2.6*z),(3.0,7.6-abs(q['ear']) if 'ear' in q else 7.6,5.0*z)],[1.6,.4],s.BK,.4)
            K={'open':['kkk','kwk','kkk'],'wide':['akka','kwkk','kkkk','akka'],'half':['...','kkk','akk'],'shut':['...','bbb','...'],'happy':['...','bbb','...']}[q['eye']]; h.stamp(A(6.2,.5,2.7*z),nrm(A(1,.05,.3*z)),K,{'k':'160c0c','w':'fff6d8','a':'e8962c','b':'6a4430'},4)
        h.cone((5.4,.4,0),(7.0,-1.2,0),1.0,.8,s.BEAK); h.cone((7.0,-1.2,0),(6.8,-2.8-q['jaw']*.05,0),.8,.3,s.BEAK)
        if q['jaw']>10: h.ell((6.2,-3.0,0),(.9,1.0,1.1),MOUTH)
class Heron(Bird):
    """grey heron: patience on stilts. Slate cloak, ink eyebrow with two loose plumes, straw-coloured dagger"""
    L=12.5; ry_=6.4; rz_=5.4; Y=33; PIT=16; HD=(13.0,28,0); NECK=[(13.5,3.5),(17.0,10.5),(12.4,18)]; nr=(4.4,1.8); tl=8; tw_=2.4; shin=(15.5,16.5); lr=.95; toe=5.4; span=1.5; chord=1.15; zoom=.92; cell=(148,116); gp=(68,14); FT=(2.6,-2.4); fs=2.6; fing=7; hipx=-.3
    BEAT=((50,14,6,0,-1.6),(12,14,2,0,.4),(-30,-20,-4,0,2.0),(-4,-40,18,.3,.4)); TK=dict(neck=[(13,3),(16,7.5),(10,10.5)],hd=(15.5,12.5,0))
    def __init__(s):
        s.SL=fur('262c3c 424c62 64728a 8c9cb0 b8c6d0',.06); s.WH=fur(W_,.03,bias=.08); INK=Mat('0e1018 1c202c 343a48',gloss=.2); s.INK=INK; s.BODY=s.SL.w(lambda l,q,n:(l,[(q[:,1]<-2.8,s.WH)])); s.COV=s.SL; s.SEC=s.SL.w(bias=-.10); s.PRI=INK; s.TAIL=s.SL.w(bias=-.06); s.LEG=Mat('3c3018 6e5a2c a08a48 ccb870'); s.BEAK=Mat('6a4210 aa741c e0a83c ffdc84',gloss=.25,bias=.08); s.NMAT=s.WH.w(lambda l,q,n:(l,[((np.abs(q[:,2])<.8)&(n[:,0]>.55)&(np.sin(q[:,1]*1.5)>-.2),INK)]))
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(3.6,2.7,2.6),s.WH,.8,g); u=h.at((3.0,-.2,0),rz(q['jaw']*.4)); d=h.at((3.0,-.8,0),rz(-q['jaw']*.6)); u.cone((0,0,0),(11.0,-.4,0),1.35,.35,s.BEAK); d.cone((0,0,0),(10.4,.0,0),1.05,.3,s.BEAK); pl=q.get('crest',0)
        for z in(1,-1): h.chain([(1.6,1.9,1.5*z),(-2.4,1.9,1.9*z),(-7.4,.6+pl*3,1.6*z),(-12.4,-1.6+pl*6,1.2*z)],[.9,1.1,.75,.3],s.INK,.3)
        K={'open':['ak'],'wide':['ak','aa'],'shut':['kk'],'half':['kk'],'happy':['kk']}[q['eye']]; p,o=((1.9,.6,2.2),(.5,.15,.85)) if not h.front else ((2.2,.7,1.9),(1,.1,.5)); dot(h,p,o,K,{'a':'f0b428','k':'120c10'})
        if q.get('fish'): f=h.at((9.6,-1.0,0),ry(78)@rz(q.get('flap',0))); f.cone((-4.8,0,0),(3.6,0,0),2.2,1.0,SILV); f.tri((3.4,0,0),(7.4,2.6,0),(7.4,-2.6,0),.4,SILV)
    def deco(s,n,B,h,q):
        if q['wing']==1: locks(B,[((8.4-i*.8,-2.6-i*.8,(-1)**i*1.8),(-.1,-1,0),6.5,1.2) for i in range(4)],s.WH,3)
# ---------------------------------------------------------------- rows
def walkf(s,a=3.4,l=3.,bob=1.2):
    """two-legged walk: contact, pass, contact, pass"""
    y=s.Y; h=s.HD; f=lambda d:(h[0]+d,h[1],0)
    return [dict(FN=(a+.6,0),FF=(-a+.6,.6),y=y-.5,hd=f(bob)),dict(FN=(.6,0),FF=(1.4,l),y=y+.4,hd=f(-bob*.4)),dict(FN=(-a+.6,.6),FF=(a+.6,0),y=y-.5,hd=f(bob)),dict(FN=(1.4,l),FF=(.6,0),y=y+.4,hd=f(-bob*.4))]
def gull_rows(s):
    D=s.D; w=walkf(s); FY=36
    fl=lambda yaw:s.beat(yaw,y=FY)
    return [('Stand down',[D(DN),D(DN,hy=-36)],'40 20'),('Stand side',[D(SD),D(SD,hy=50),D(SD,ta=6,y=15.8)],'40 20 14'),('Stand up',[D(UP),D(UP,hy=30)],'40 20'),
     ('Walks down',[D(DN,**p) for p in w],'6 6 6 6'),('Walks side',[D(SD,**p) for p in w],'6 6 6 6'),('Walks up',[D(UP,**p) for p in w],'6 6 6 6'),
     ('Paddles for worms',[D(TQ,FN=(2,0),FF=(1,2.2),hp=-34,hd=(12.4,7,0)),D(TQ,FN=(2,2.2),FF=(1,0),hp=-34,hd=(12.4,7,0)),D(TQ,pitch=-22,hp=-58,hd=(13,4,0),y=15.4)],'5 5 12'),
     ('Laughs',[D(TQ,pitch=-4,hd=(15,5,0),hp=-10,jaw=30),D(TQ,pitch=22,hd=(12,13,0),hp=48,jaw=44,eye='shut'),D(TQ,pitch=16,hd=(13,12,0),hp=30,jaw=24,eye='happy')],'8 14 8'),
     ('Notices you',[D(TQ,pitch=14,hd=(11,13,0),hy=34,eye='wide',y=17),D(TQ,pitch=8,hd=(12.6,8,0),hy=34,FN=(4,0),FF=(0,1.8),eye='wide')],'20 8'),
     ('Snatches a snack',[D(SD,pitch=-26,hp=-30,hd=(15,3,0),wing=0,fold=.5,up=40,jaw=20,FN=(3,0),FF=(-3,0)),D(SD,pitch=12,hp=6,chip=1,wing=0,fold=.45,up=46,curl=10),D(SD,chip=1,hy=60)],'6 8 20'),
     ('Takes off',[D(SD,wing=0,y=17,pitch=26,up=62,curl=20),D(SD,wing=0,y=30,dx=3,pitch=30,up=-30,curl=-20,legs='reach'),D(SD,wing=0,y=36,dx=6,pitch=20,up=56,curl=16,legs='tuck')],'5 5 5'),
     ('Flies side',fl(SD),'6 6 6 7'),('Flies down',fl(DN),'6 6 6 7'),('Flies up',fl(UP),'6 6 6 7'),
     ('Glides',[D(SD,wing=0,y=FY,pitch=3,up=20,curl=-4,sweep=6,legs='tuck'),D(SD,wing=0,y=FY+1,pitch=3,up=14,curl=2,sweep=6,legs='tuck',hy=40)],'30 30'),('Banks',[D(SD,wing=0,y=FY,pitch=8,roll=34,up=16,curl=0,legs='tuck',hy=20),D(DN,wing=0,y=FY,pitch=8,roll=-30,up=16,curl=0,legs='tuck')],'16 16'),
     ('Lands',[D(SD,wing=0,y=27,pitch=34,up=44,curl=22,sweep=-14,fan=.9,ta=-16,legs='reach'),D(SD,wing=0,y=17,pitch=18,up=60,curl=24,sweep=-4,fan=.5,FN=(3,0),FF=(1,0))],'8 7'),
     ('Floats on the water',[D(SD,y=4.6,pitch=4,legs='none',post=cut(s.gp)),D(SD,y=5.4,pitch=8,legs='none',post=cut(s.gp),hy=30)],'22 22'),
     ('Stands on one leg',[D(TQ,FN=(.6,0,.4),FF=(-2,5),hd=(10,7.4,0)),D(TQ,FN=(.6,0,.4),FF=(-2,5),hd=(9.6,7,0),eye='shut',puff=.5)],'50 50'),
     ('Preens',[D(TQ,hy=124,hp=-24,hd=(9.6,8,1),puff=.5),D(TQ,hy=132,hp=-38,hd=(9,7,1.6),puff=.6,eye='shut')],'10 10'),
     ('Sits, head tucked',[D(TQ,y=6.4,legs='none',puff=.8,hd=(8.6,7,0),eye='half'),D(TQ,y=6.4,legs='none',puff=1,hd=(7,6.4,1.4),hy=140,hp=-20,eye='shut')],'40 60'),
     ('Held in time',[D(SD,post=held,wing=0,y=FY,pitch=4,up=56,curl=18,legs='tuck')],'hold')]
def pigeon_rows(s):
    D=s.D; w=walkf(s,2.8,2.2,2.0); FY=32
    return [('Stand down',[D(DN),D(DN,hy=-40)],'36 16'),('Stand side',[D(SD),D(SD,hy=46)],'36 16'),('Stand up',[D(UP),D(UP,ta=8)],'36 16'),
     ('Struts down',[D(DN,**p) for p in w],'6 6 6 6'),('Struts side',[D(SD,**p) for p in w],'6 6 6 6'),('Struts up',[D(UP,**p) for p in w],'6 6 6 6'),
     ('Pecks at crumbs',[D(SD,pitch=-24,hd=(12.5,3,0),hp=-50,FN=(2,0),FF=(0,0)),D(SD,pitch=-32,hd=(13,2,0),hp=-60,FN=(2,0),FF=(0,0)),D(SD,crumb=1,hp=6)],'5 5 16'),
     ('Bows and coos',[D(TQ,pitch=34,puff=1.1,hd=(9,9,0),fan=.4,ta=-10),D(TQ,pitch=-12,puff=1.5,hd=(11,6,0),hp=-34,fan=1,ta=-14,eye='happy'),D(-150,pitch=20,puff=1.3,fan=.8,ta=-10)],'10 14 10'),
     ('Notices you',[D(TQ,pitch=26,hd=(9,13,0),hy=30,eye='wide'),D(TQ,pitch=10,hd=(11,9.6,0),hy=30,FN=(4,0),FF=(-2,1.4),eye='wide')],'16 8'),
     ('Bursts up',[D(SD,wing=0,y=15,pitch=40,up=70,curl=20,fan=.7),D(SD,wing=0,y=27,dx=2,pitch=46,up=-36,curl=-24,fan=.8,legs='tuck'),D(SD,wing=0,y=33,dx=5,pitch=30,up=62,curl=16,fan=.5,legs='tuck')],'4 4 4'),
     ('Flies side',s.beat(SD,y=FY),'4 4 4 4'),('Flies down',s.beat(DN,y=FY),'4 4 4 4'),('Flies up',s.beat(UP,y=FY,pitch=12),'4 4 4 4'),
     ('Lands',[D(SD,wing=0,y=24,pitch=46,up=48,curl=22,sweep=-14,fan=1,ta=-20,legs='reach'),D(SD,wing=0,y=15,pitch=28,up=62,curl=24,fan=.6,FN=(3,0),FF=(1,0))],'6 6'),
     ('Preens',[D(TQ,hy=120,hp=-30,hd=(8.6,8.6,1),puff=.5),D(TQ,hy=128,hp=-44,hd=(8,7.4,1.6),puff=.6,eye='shut')],'10 10'),
     ('Huddles',[D(TQ,y=6.6,legs='none',puff=1.2,hd=(7.6,7.6,0)),D(TQ,y=6.6,legs='none',puff=1.4,hd=(7.2,7,0),eye='shut')],'40 60'),
     ('Held in time',[D(SD,post=held,wing=0,y=27,dx=2,pitch=46,up=-36,curl=-24,fan=.8,legs='tuck')],'hold')]
def king_rows(s):
    D=s.D; FY=30
    return [('Perched down',[D(DN),D(DN,hy=-40)],'40 20'),('Perched side',[D(SD),D(SD,hy=50),D(SD,hp=-24)],'40 20 24'),('Perched up',[D(UP),D(UP,hy=50)],'40 20'),
     ('Bobs its head',[D(SD,hd=(9.4,4.4,0),y=11.6),D(SD,hd=(7.2,2.6,0),y=10.4,ta=14)],'7 7'),
     ('Hovers',[D(SD,wing=0,y=FY,pitch=52,up=52,curl=16,sweep=-8,fan=.8,hp=-40,legs='tuck'),D(SD,wing=0,y=FY+.6,pitch=52,up=-10,curl=-10,sweep=-8,fan=.8,hp=-40,legs='tuck')],'3 3'),
     ('Dives',[D(SD,y=FY+4,pitch=-50,hp=-56,wing=0,fold=.9,up=30,legs='tuck',hd=(9.6,1,0)),D(SD,y=21,pitch=-70,hp=-74,legs='tuck',hd=(9.8,.6,0)),D(SD,y=1,pitch=-76,hp=-80,legs='none',hd=(9.8,.6,0),post=cut(s.gp))],'5 5 4'),
     ('Bursts out with a fish',[D(SD,y=3,pitch=66,hp=30,wing=0,up=60,curl=14,fish=1,legs='none',post=cut(s.gp)),D(SD,y=18,dx=2,pitch=54,hp=16,wing=0,up=-30,curl=-20,fish=1,legs='tuck')],'5 5'),
     ('Knocks the fish on its branch',[D(SD,hp=26,fish=1,hy=10,pitch=54),D(SD,hp=-44,fish=1,pitch=26,flap=16),],'6 6'),('Swallows',[D(SD,hp=62,jaw=26,fish=1,pitch=56),D(SD,hp=20,eye='happy',pitch=50,puff=.6)],'14 20'),
     ('Notices you',[D(TQ,pitch=60,y=12,hy=34,eye='wide')],'20'),
     ('Flies side',s.beat(SD,y=FY),'3 3 3 3'),('Flies down',s.beat(DN,y=FY),'3 3 3 3'),('Flies up',s.beat(UP,y=FY,pitch=12),'3 3 3 3'),
     ('Lands',[D(SD,wing=0,y=18,pitch=62,up=50,curl=20,sweep=-14,fan=1,legs='reach'),D(SD,wing=0,y=12,pitch=48,up=60,curl=20,fan=.6)],'6 6'),
     ('Shakes off the water',[D(TQ,puff=1.2,roll=14,hr=24,eye='shut'),D(TQ,puff=1.2,roll=-14,hr=-24,eye='shut')],'4 4'),
     ('Sleep',[D(TQ,puff=.9,hd=(7,2.8,0),hp=-16,eye='shut'),D(TQ,puff=1.1,hd=(6.8,2.8,0),hp=-16,eye='shut')],'46 46'),
     ('Held in time',[D(SD,post=held,y=24,pitch=-70,hp=-74,legs='tuck',hd=(9.8,.6,0))],'hold')]
def owl_rows(s):
    D=s.D; FY=46; pf=dict(pitch=10,hd=(12.2,3.4,0))
    fly=lambda y,**k:s.beat(y,y=FY,**dict(pf,**k)); OF=TQ+14
    st=lambda a,b,l:[D(SD+10,FN=(5,0),FF=(-1,.5),pitch=64,roll=4),D(SD+10,FN=(2.4,0),FF=(2.4,3),pitch=68,y=15.2),D(SD+10,FN=(-1,.5),FF=(5,0),pitch=64,roll=-4),D(SD+10,FN=(2.4,3),FF=(2.4,0),pitch=68,y=15.2)]
    return [('Perched down',[D(DN),D(DN,eye='half'),D(DN,eye='shut')],'60 4 6'),('Perched side',[D(SD+8),D(SD+8,hy=50)],'50 30'),('Perched up',[D(UP),D(UP,hy=172)],'50 30'),
     ('Turns its head right round',[D(OF,hy=0),D(OF,hy=70),D(OF,hy=130),D(OF,hy=-60),D(OF,hy=-130)],'20 6 24 6 24'),
     ('Tilts its head',[D(DN-10,hr=26),D(DN-10,hr=-32,hy=-8),D(DN-10,hr=52,eye='wide')],'20 20 24'),
     ('Notices you',[D(DN-14,puff=-1.5,y=16.4,hd=(13.4,-1.2,0),eye='wide'),D(DN-14,puff=-1.7,y=16.6,hd=(13.8,-1.2,0),eye='half')],'20 40'),
     ('Hoots',[D(DN-20,puff=1,hd=(11,-2.8,0),hp=-10,eye='half',jaw=0),D(DN-20,puff=1.8,hd=(11.6,-2.6,0),hp=8,eye='shut',jaw=20)],'10 24'),
     ('Fluffs up',[D(DN-20,puff=1.8,eye='half'),D(DN-20,puff=1.8,roll=8,hr=-10,eye='shut')],'16 6'),
     ('Drops from its perch',[D(SD+6,pitch=40,y=14,hd=(12,1,0),hp=-18,wing=0,fold=.6,up=54,curl=10),D(SD+6,pitch=-10,y=22,dx=4,hd=(12.2,2.6,0),wing=0,up=66,curl=16,legs='tuck'),D(SD+6,pitch=0,y=32,dx=8,hd=(12.2,3.4,0),wing=0,up=6,curl=8,legs='tuck')],'8 6 6'),
     ('Flies side',fly(SD),'9 9 9 9'),('Flies down',fly(DN),'9 9 9 9'),('Flies up',fly(UP),'9 9 9 9'),('Glides without a sound',[D(SD,wing=0,y=FY,up=18,curl=-2,legs='tuck',**pf),D(SD,wing=0,y=FY+1,up=12,curl=4,legs='tuck',hy=50,**pf)],'30 30'),
     ('Swoops, feet first',[D(SD,wing=0,y=36,pitch=42,hd=(12,.6,0),hp=-20,up=60,curl=18,sweep=-10,fan=.9,legs='reach',eye='wide'),D(SD,wing=0,y=24,pitch=56,hd=(12,0,0),hp=-34,up=44,curl=26,sweep=-16,fan=1,legs='reach',eye='wide')],'8 10'),
     ('Lands',[D(SD+10,wing=0,y=24,pitch=64,hd=(11.6,-.6,0),up=36,curl=20,sweep=-16,fan=1,legs='reach'),D(SD+10,wing=0,y=15,pitch=70,up=66,curl=20,fold=.3,fan=.4)],'8 8'),
     ('Stomps along the ground',st(0,0,0),'8 8 8 8'),
     ('Preens',[D(OF,hy=70,hp=-46,hd=(10.6,-2.6,1),eye='shut',puff=.6),D(OF,hy=84,hp=-54,hd=(10,-2.4,2),eye='shut',puff=.8)],'12 12'),
     ('Sleeps through the day',[D(DN-18,eye='shut',puff=1.1,hd=(10.6,-1.8,0),hp=-8),D(DN-18,eye='shut',puff=1.5,hd=(10.6,-1.8,0),hp=-8),D(DN-18,eye='half',puff=1.1,hd=(10.6,-1.8,0),hp=-6)],'60 60 20'),
     ('Held in time',[D(SD,post=held,wing=0,y=36,pitch=42,hd=(12,.6,0),hp=-20,up=60,curl=18,sweep=-10,fan=.9,legs='reach',eye='wide')],'hold')]
def heron_rows(s):
    D=s.D; FY=56; T=s.TK; up=dict(neck=[(12,4),(14,13),(14,23)],hd=(13,34,0)); low=dict(neck=[(16,2),(21,4),(23,-3)],hd=(27,-7,0))
    w=[dict(FN=(7,0),FF=(-7,1.5)),dict(FN=(1,0),FF=(3,9),y=33.6),dict(FN=(-7,1.5),FF=(7,0)),dict(FN=(3,9),FF=(1,0),y=33.6)]
    fly=lambda y,**k:s.beat(y,y=FY,**dict(dict(T,pitch=4),**k))
    return [('Stand down',[D(DN),D(DN,hy=-50)],'50 30'),('Stand side',[D(SD),D(SD,hy=40),D(SD,hp=-14)],'50 30 30'),('Stand up',[D(UP),D(UP,hy=50)],'50 30'),
     ('Stalks down',[D(DN,**p) for p in w],'12 12 12 12'),('Stalks side',[D(SD,**p) for p in w],'12 12 12 12'),('Stalks up',[D(UP,**p) for p in w],'12 12 12 12'),
     ('Fishes',[D(SD,pitch=2,neck=[(15,3),(20,6),(17,11)],hd=(22,12,0),hp=-38),D(SD,pitch=-4,neck=[(14,4),(16,9),(10,10)],hd=(16,12,0),hp=-44),D(SD,pitch=-16,**dict(low,hd=(28,-13,0)),hp=-62),D(SD,pitch=6,neck=[(15,3),(20,8),(18,14)],hd=(22,18,0),hp=-6,fish=1),D(SD,hp=52,fish=1,jaw=10,neck=[(13,4),(15,12),(13,20)],hd=(14,28,0)),D(SD,hp=20,eye='happy',neck=[(13.5,3.5),(16,11),(13,19)])],'60 12 8 16 14 16'),
     ('Notices you',[D(TQ,**up,eye='wide',hy=20),D(TQ,**up,eye='wide',hy=20,crest=1)],'24 24'),
     ('Croaks',[D(SD,neck=[(14,3),(19,9),(18,16)],hd=(22,21,0),hp=10,jaw=26,crest=1)],'18'),
     ('Takes off',[D(SD,wing=0,y=31,pitch=26,up=60,curl=18,**T,FN=(3,0),FF=(-3,0)),D(SD,wing=0,y=49,dx=2,pitch=30,up=-26,curl=-18,**T,legs='reach'),D(SD,wing=0,y=55,dx=5,pitch=18,up=52,curl=14,**T,legs='tuck')],'8 8 8'),
     ('Flies side',fly(SD),'10 10 10 10'),('Flies down',fly(DN),'10 10 10 10'),('Flies up',fly(UP),'10 10 10 10'),('Glides',[D(SD,wing=0,y=FY,up=14,curl=-10,legs='tuck',pitch=4,**T)],'40'),
     ('Lands',[D(SD,wing=0,y=48,pitch=30,up=42,curl=20,sweep=-12,fan=.8,legs='reach',**T),D(SD,wing=0,y=33,pitch=22,up=58,curl=20,FN=(4,0),FF=(0,0))],'9 9'),
     ('Stands on one leg',[D(TQ,neck=[(13,3),(16,6),(9,8.5)],hd=(13.5,11,0),FN=(1,0,.4),FF=(-1,16),puff=.4),D(TQ,neck=[(13,3),(16,6),(9,8.5)],hd=(13.5,10.6,0),FN=(1,0,.4),FF=(-1,16),puff=.8,eye='shut')],'60 60'),
     ('Dries its wings',[D(TQ,wing=0,up=-34,curl=30,fold=.25,sweep=-20,pitch=36,neck=[(12,4),(14,10),(9,14)],hd=(12,20,0)),D(TQ,wing=0,up=-30,curl=30,fold=.25,sweep=-20,pitch=36,neck=[(12,4),(14,10),(9,14)],hd=(12,20,0),hy=40)],'50 30'),
     ('Preens',[D(TQ,neck=[(14,5),(17,13),(10,17)],hd=(4,13,3),hy=160,hp=-40),D(TQ,neck=[(14,5),(17,12),(9,15)],hd=(3,10,4),hy=160,hp=-54,eye='shut')],'14 14'),
     ('Held in time',[D(SD,post=held,wing=0,y=FY,up=50,curl=14,legs='tuck',pitch=4,**T)],'hold')]
if __name__=='__main__':
    go('shore-gull','Shore Gull',Gull(),gull_rows,(176,64,54)); go('tawny-owl','Tawny Owl',Owl(),owl_rows,(122,80,44)); go('grey-heron','Grey Heron',Heron(),heron_rows,(64,84,112)); go('street-pigeon','Street Pigeon',Pigeon(),pigeon_rows,(78,88,112)); go('white-dove','White Dove',Pigeon(1),pigeon_rows,(150,110,96)); go('kingfisher','Kingfisher',King(),king_rows,(20,112,156))
