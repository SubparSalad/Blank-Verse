"""Wild birds. One body: egg-shaped trunk, neck, head, wings that fold or open feather by feather, a fan of a tail, legs that find the ground."""
from wild import *
P1=dict(y=None,dx=0,dz=0,pitch=None,roll=0,wing=1,up=30,up2=None,sweep=8,fold=0,curl=0,hd=None,neck=None,hp=0,hy=0,hr=0,eye='open',jaw=0,ta=0,fan=0,legs='stand',FN=None,FF=None,puff=0,face=0,R=None,hop=0)
class Bird(Crit):
    L=8.; ry_=5.4; rz_=4.9; Y=12.; PIT=18; HD=(8.4,6.4,0); NECK=None; nr=(4.2,3.4); tl=9; tw_=2.0; tn=5; hipx=-.5; shin=(5,5.4); lr=.62; toe=3.0; web=0; span=1.; chord=1.; gp=(36,12); cell=(72,60); zoom=.56; ln=(2.4,1.3); pitch=10; hk=1.; FT=(1.4,-.8); fs=2.0
    BODY=COV=SEC=PRI=TAIL=LEG=BEAK=None
    def head(s,h,q): pass
    def deco(s,n,B,h,q): pass
    def build(s,p):
        q=dict(P1); q.update(p); y=s.Y if q['y'] is None else q['y']; pt=s.PIT if q['pitch'] is None else q['pitch']; y+=q['hop']; n=N(); n=n.at((0,0,0),q['R']) if q['R'] is not None else n; S=n.S; B=n.at((q['dx'],y,q['dz']),rz(pt)@rx(q['roll'])); L,r1,r2=s.L,s.ry_+q['puff'],s.rz_+q['puff']; g=S.grp(); q['B']=B
        B.ell((0,0,0),(L,r1,r2),s.BODY,2.0,g); B.ell((-L*.55,r1*.12,0),(L*.72,r1*.68,r2*.72),s.BODY,2.0,g); B.ell((L*.35,-r1*.05,0),(L*.62,r1*.92,r2*.92),s.BODY,2.0,g)
        hd=A(*(q['hd'] or s.HD)); hw=B.P(hd); nk=q['neck'] or s.NECK
        if nk: B.curve([(L*.45,r1*.2,0)]+[A(*(t if len(t)==3 else (*t,0))) for t in nk]+[hd],s.nr[0],s.nr[1],s.NMAT if hasattr(s,'NMAT') else s.BODY,10,1.2,g)
        else: B.cone((L*.45,r1*.25,0),hd,s.nr[0]+q['puff']*.8,s.nr[1]+q['puff']*.5,s.BODY,2.2,g)
        H=n.at((0,0,0)); h=SN(S,hw,n.R@ry(-q['hy']-q['face'])@rz(q['hp'])@rx(q['hr']),s.hk); h.front=q['face']>0; q['h']=h; s.head(h,q)
        # tail
        base=A(-L*1.05,r1*.18,0); a=math.radians(180-q['ta']); d0=A(math.cos(a),math.sin(a),0); w=q['fan']; m=s.tn
        for i in range(m): u=(i-(m-1)/2)/max(1,(m-1)/2); d=nrm(d0+A(0,0,u*(.10+.75*w))); B.chain([base+A(1.5,0,u*1.2),base+d*s.tl*.55,base+d*s.tl*(1-.10*abs(u)*(1+w))],[s.tw_*.85,s.tw_*.9,s.tw_*.55],s.TAIL if abs(u)<.99 or not hasattr(s,'TEDGE') else s.TEDGE,.3)
        if q['wing']==1: [s.folded(B,z,q) for z in(-1,1)]
        else: [s.open(B,z,q) for z in(-1,1)]
        s.legsf(n,B,q); s.deco(n,B,h,q); return n
    def folded(s,B,z,q):
        L,r1,r2=s.L,s.ry_+q['puff'],s.rz_+q['puff']; dr=q.get('droop',0); g=B.S.grp(); R=rz(-3-dr*14); f=B.at((-L*.02,r1*.16-dr*1.5,z*r2*.70),ry(z*6)@R)
        f.ell((0,0,0),(L*.74,r1*.66,r2*.42),s.COV,.8,g); g2=B.S.grp()
        for i in range(3): f.cone((-L*.30,r1*(.10-.26*i),z*.3),(-L*(1.02-.10*i),r1*(.10-.22*i),-z*.3),1.55*s.L/8,1.0*s.L/8,s.SEC,.4,g2)
        g3=B.S.grp()
        for i in range(3): f.cone((-L*.8,r1*(.22-.14*i),-z*.4),(-L*(1.62-.16*i),r1*(.20-.10*i),-z*1.3),1.2*s.L/8,.5*s.L/8,s.PRI,.3,g3)
    def open(s,B,z,q):
        """arm in two bones, then real feathers: small ones in front, long ones behind, fingers at the tip"""
        S=B.S; sp,ch=s.span*s.L/8,s.chord*s.L/8; up=q['up'] if z>0 or q['up2'] is None else q['up2']; fo,sw,cu=q['fold'],q['sweep'],q['curl']; a=math.radians(up); D1=nrm(A(-math.sin(math.radians(sw))*.7,math.sin(a),math.cos(a)*z)); b2=math.radians(up*.55-fo*40+cu); D2=nrm(A(-math.sin(math.radians(sw+10+fo*60)),math.sin(b2),math.cos(b2)*z*(1-fo*.8))); sh=A(s.L*.30,s.ry_*.55,s.rz_*.72*z); el=sh+D1*8*sp; wr=el+D2*8.4*sp; g=S.grp(); B.cone(sh,el,2.0*ch,1.6*ch,s.COV,.7,g); B.cone(el,wr,1.6*ch,1.1*ch,s.COV,.7,g); back=nrm(A(-1,-.12,z*.10))
        for i in range(7):
            t=i/6; p=(sh*(1-t*2)+el*t*2) if t<.5 else (el*(2-2*t)+wr*(2*t-1)); d=nrm(back*(1-.2*t)+D2*.25*t+A(0,-.1,0)); l=(7.4+1.4*t)*ch; B.cone(p,p+d*l*.5,1.6*ch,1.4*ch,s.COV,.5,g); B.cone(p+d*2,p+d*l*1.2,1.45*ch,.7*ch,s.SEC,.2)
        k=s.fing if hasattr(s,'fing') else 6
        for i in range(k):
            t=i/(k-1); d=nrm(D2*(.35+t*.9)+back*(1.05-t*.75)+A(0,-.05,0)); l=(10+4*t-2*(t>.9))*sp; g3=S.grp(); B.cone(wr-D2*(1-t)*3,wr+d*l*.6,1.3*ch,1.1*ch,s.SEC if not hasattr(s,'PRB') else s.PRB,.3,g3); B.cone(wr+d*l*.55,wr+d*l,1.1*ch,.35*ch,s.PRI,.3,g3)
    def legsf(s,n,B,q):
        m=s.LEG; k=q['legs']; 
        for j,z in enumerate((1,-1)):
            hip=B.P(A(s.L*s.hipx*.3,-s.ry_*.72,s.rz_*.42*z))
            if k=='tuck':
                f=hip+B.D(A(-1,-.28,0))*s.shin[1]*.9; n.cone(hip,f,s.lr*1.2,s.lr,m); [n.cone(f,f+B.D(nrm(A(-1,-.1,w*.3)))*s.toe,s.lr*.9,s.lr*.6,m) for w in(-1,0,1)]; continue
            if k=='reach':
                kn=hip+B.D(A(.2,-.9,0))*s.shin[0]*.6; f=kn+A(.75,-.65,0)*s.shin[1]; n.chain([hip,kn,f],[s.lr*1.4,s.lr,s.lr],m,.2); [n.cone(f,f+nrm(A(.8,.25,w*.6))*s.toe,s.lr*.9,s.lr*.6,m) for w in(-1,0,1)]; continue
            if k=='none': continue
            F=q['FN' if z>0 else 'FF'] or (s.FT[j],0); x0=q['dx']+F[0]; f=A(x0,F[1]+s.lr,(F[2] if len(F)>2 else s.fs*z)+q['dz']); ti=hip+A(0,-.6,0)
            n.cone(hip+A(0,1.2,0),hip+(f-hip)*.22,s.lr*2.8,s.lr*1.6,s.THIGH if hasattr(s,'THIGH') else s.BODY,.6)
            kn,f=ik(hip,f,*s.shin,(-1,.1,0)); g=n.S.grp(); n.chain([hip,kn,f],[s.lr*1.3,s.lr*1.1,s.lr],m,.2,g); lift=F[1]>.4
            ds=[nrm(A(1,(-.7 if lift else 0),w*.55)) for w in(-1,0,1)]
            for d in ds: n.cone(f,f+d*s.toe,s.lr,s.lr*.7,m,.2,g)
            if s.web: n.sheet([[f+ds[0]*s.toe*.9,f+ds[1]*s.toe*.9],[f+ds[1]*s.toe*.9,f+ds[2]*s.toe*.9]],.3,m); n.tri(f,f+ds[0]*s.toe*.9,f+ds[2]*s.toe*.9,.3,m)
            else: n.cone(f,f+A(-1,0,0)*s.toe*.6,s.lr*.9,s.lr*.6,m,.2,g)
    # shared wing beats: (up, curl, sweep, fold, rise)
    BEAT=((56,18,6,0,-1.2),(16,12,2,0,.4),(-30,-24,-4,0,1.6),(-2,-46,20,.35,.4))
    def beat(s,yaw,**k): b=dict(wing=0,legs='tuck',pitch=4,y=k.pop('y',s.Y+10)); b.update(k); return [s.D(yaw,**dict(b,up=u,curl=c,sweep=w,fold=f,y=b['y']+r)) for u,c,w,f,r in s.BEAT]
# ------------------------------------------------------------------ songbirds
def coat(crown,cheek,breast,belly,back,wing,flight,tail,bar=None,leg='38221e 5c3a30 865a48',beak='241c22 443840 70606a',mask=None):
    f=lambda r,b=.02:fur(r,.05,bias=b); d=dict(cr=f(crown),ck=f(cheek,.06),br=f(breast,.05),be=f(belly,.12),bk=f(back),wg=f(wing),fl=Mat(flight),tl=Mat(tail),bar=f(bar,.15) if bar else None,LEG=Mat(leg,bias=.1),BEAK=Mat(beak,gloss=.3,bias=.05),mask=Mat(mask) if mask else None); return d
SKY=dict(
 robin=coat('2a1c18 4a3428 70523c 96724e b8946a','5a1e10 a03a18 d85e24 f48a40 ffb870','5a1e10 a03a18 d85e24 f48a40 ffb870','6e6a70 a09c9c ccc6be ece6da fffdf4','2a1c18 4a3428 70523c 96724e b8946a','2a1c18 4a3428 70523c 96724e b8946a','18100e 30221c 4e3a2e 6e5442','22160f 3c2a20 5a4232 7a5c46'),
 bluecap=coat('10244a 1c4484 2e6cb8 5498dc 98c8f0','7a7e88 b0b4b8 d8dad8 f4f2ea fffef8','6e5410 a88418 dcb42c f6d858 fff0a0','7e6420 b89030 e4c050 f8e07c fff6c0','20382c 38583c 587e50 80a468 aac888','142c50 24508a 3c7cb8 6ca8d8 a8d0f0','10182c 1e3050 34507c 5478a4','142450 24448a 3c6cb4 6098d4',bar='8a8e98 c0c4c8 ecece8 fffef8',mask='0c1424 182440 2a3c60'),
 thistle=coat('100e14 201c24 38323c 564e58','7a7078 b0a6a4 dcd2c8 f6eee0 fffdf6','4a2a20 7c4c34 ac7650 d4a27a f0cca4','7a7078 b0a6a4 dcd2c8 f6eee0 fffdf6','3c2418 64402a 906444 b88c64 dcb890','0e0c12 1c1a20 322e36 4e4852','0c0a10 1a181e 2e2a32 48424c','0e0c12 1e1a22 343038 504a54',bar='7a5a08 c0941c f4cc34 ffe878 fff8c8',leg='5a3a32 8c6250 b88a72',beak='7a6458 b89c88 e8d4bc',mask='5a0c10 a01c1c dc3a2c ff7050'))
class Song(Bird):
    """hand-sized songbird, round as a plum"""
    def __init__(s,kind):
        c=s.c=SKY[kind]; s.kind=kind; bk,br,be=c['bk'],c['br'],c['be']
        s.BODY=bk.w(lambda l,q,n:(l+(noise(q*.7,1,3)-.5)*.10,[((q[:,1]<.9+noise(q,.5,2)*.8),be),((q[:,1]<1.4)&(q[:,0]>1.2),br)])); s.COV=c['wg'] if not c['bar'] else c['wg'].w(lambda l,q,n:(l,[(np.abs(q[:,0]+3.4)<1.0,c['bar'])])); s.SEC=c['fl'] if kind!='thistle' else c['bar']; s.PRI=c['fl']; s.TAIL=c['tl']; s.LEG=c['LEG']; s.BEAK=c['BEAK']; s.hk=1.12
    def head(s,h,q):
        c=s.c; g=h.grp(); h.ell((0,0,0),(4.7,4.5,4.4),c['cr'].w(lambda l,q_,n:(l,[((q_[:,1]<1.3)&(q_[:,0]>-2.6),c['ck'])])),.8,g)
        if s.kind=='bluecap': h.ring((.2,1.2,0),(0,1,.0),4.15,.62,c['mask'],.98)
        if s.kind=='thistle': h.ell((2.6,-.2,0),(2.5,3.1,3.2),c['mask'],.6,g)
        u=h.at((4.0,-.3,0),rz(q['jaw']*.4)); d=h.at((4.0,-.8,0),rz(-q['jaw']*.6)); u.cone((0,0,0),(3.0,-.4,0),1.25,.3,s.BEAK); d.cone((0,0,0),(2.5,.1,0),1.0,.3,s.BEAK)
        K={'open':['wk','kk'],'wide':['wk','kk'],'shut':['..','kk'],'half':['..','kk'],'happy':['kk','..']}[q['eye']]; p,o=((2.6,1.2,3.3),(.6,.15,.8)) if not h.front else ((3.2,1.2,2.7),(1,.1,.35)); dot(h,p,o,K,{'w':'fffdf4','k':'0e0a10'})
    def deco(s,n,B,h,q):
        if q.get('twig'): t=h.at((6.4,-1.0,0)); t.cone((0,0,-4.4),(.6,.4,5.0),.5,.4,WOOD.w(bias=.2))
        if q.get('crumb'): h.ell((7.4,-1.2,0),(1.3,1.1,1.2),Mat('8a5a24 c8944c f4cc84',bias=.2))
def song_rows(s):
    D=s.D
    hop=lambda y:[D(y,y=10.4,pitch=10,FN=(2.4,0),FF=(1.6,0)),D(y,hop=5.4,pitch=26,FN=(1.4,3.4),FF=(.4,3),ta=8,droop=.1),D(y,hop=1.2,pitch=14,FN=(3.2,.3),FF=(2.4,.3))]
    sleep=dict(y=9.6,pitch=10,puff=1.5,hd=(5.6,5.6,0),eye='shut',hp=-14)
    return [('Stand down',[D(DN),D(DN,hy=-34),D(DN,hy=24)],'40 16 16'),('Stand side',[D(SD),D(SD,hy=44,hp=6),D(SD,hp=-12,ta=10)],'40 16 14'),('Stand up',[D(UP),D(UP,ta=12)],'40 10'),
     ('Hops down',hop(DN),'5 6 5'),('Hops side',hop(SD),'5 6 5'),('Hops up',hop(UP),'5 6 5'),
     ('Pecks',[D(SD,pitch=-24,hp=-46,y=11.4,ta=-8,FN=(1,0),FF=(-.6,0)),D(SD,pitch=-38,hp=-62,y=11.2,ta=-10,FN=(1,0),FF=(-.6,0)),D(SD,pitch=16,hp=6,crumb=1)],'6 5 16'),
     ('Sings',[D(TQ,pitch=34,hp=14,jaw=14,ta=-10),D(TQ,pitch=42,hp=30,jaw=50,ta=-20,puff=.7,eye='shut',droop=.2),D(TQ,pitch=38,hp=22,jaw=30,ta=-14,puff=.5,eye='happy')],'8 14 10'),
     ('Notices you',[D(TQ,pitch=34,y=13,hy=30,eye='wide',ta=6),D(TQ,y=10,pitch=8,hy=26,eye='wide',droop=.6,ta=14)],'16 7'),
     ('Bursts into the air',[D(SD,wing=0,y=15,pitch=40,up=64,curl=16,sweep=2,fan=.8,FN=(1,0),FF=(-.6,0)),D(SD,wing=0,y=24,dx=2,pitch=48,up=-34,curl=-22,fan=.7,legs='tuck'),D(SD,wing=0,y=33,dx=6,pitch=34,up=58,curl=14,fan=.4,legs='tuck')],'4 4 4'),
     ('Flies side',s.beat(SD,y=26),'3 3 3 3'),('Flies down',s.beat(DN,y=26),'3 3 3 3'),('Flies up',s.beat(UP,y=26,pitch=14),'3 3 3 3'),('Dips with wings shut',[D(SD,y=25,pitch=-4,legs='tuck',hd=(8.4,5,0))],'10'),
     ('Lands',[D(SD,wing=0,y=22,pitch=52,up=50,curl=20,sweep=-14,fan=1,ta=-20,legs='reach'),D(SD,wing=0,y=14,pitch=38,up=20,curl=30,sweep=-6,fan=.9,ta=-14,FN=(2.4,0),FF=(1.2,0))],'6 6'),
     ('Preens',[D(TQ,hy=118,hp=-30,puff=.7,droop=.5,eye='half',hd=(6.4,6.2,1)),D(TQ,hy=126,hp=-44,puff=.8,droop=.7,eye='shut',hd=(6,5.6,1.4))],'10 8'),
     ('Bathes',[D(SD,y=8.4,pitch=6,wing=0,fold=.5,up=30,curl=10,puff=1,eye='shut',legs='none',hp=-10,post=cut(s.gp,1)),D(SD,y=7.8,pitch=-4,wing=0,fold=.4,up=-4,curl=-10,puff=1.2,roll=16,eye='shut',legs='none',hp=-30,post=cut(s.gp,1)),D(SD,y=8.4,pitch=10,wing=0,fold=.4,up=44,curl=24,puff=1.2,roll=-16,eye='happy',legs='none',hp=16,post=cut(s.gp,1))],'4 4 4'),
     ('Carries a twig',[D(TQ,twig=1),D(TQ,twig=1,hy=26,hp=6)],'20 14'),
     ('Fluffs up',[D(TQ,puff=1.7,y=10.6,pitch=20,hd=(6.4,6.6,0)),D(TQ,puff=1.9,y=10.4,pitch=20,hd=(6.2,6.6,0),hy=20,eye='half')],'30 30'),('Sleep',[D(TQ,**sleep),D(TQ,**dict(sleep,puff=1.7))],'46 46'),
     ('Held in time',[D(SD,post=held,wing=0,y=24,dx=2,pitch=48,up=-34,curl=-22,fan=.7,legs='tuck')],'hold')]
if __name__=='__main__':
    for k,t,c in(('robin','Robin',(196,84,32)),('bluecap','Bluecap',(40,96,164)),('thistle','Thistle Finch',(168,36,32))): go(k if k!='thistle' else 'thistle-finch',t,Song(k),song_rows,c)
