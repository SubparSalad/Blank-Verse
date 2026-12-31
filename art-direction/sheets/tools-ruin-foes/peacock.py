"""Tile Peacock: the bird from a floor mosaic, which has got up. Every feather is still made of little square stones."""
from ruin import *
from kit import _h
def mosaic(cols,step=3.0,seed=0,pick=None,grout=.42,miss=.0,cut=.26,smooth=False):
    """square stones with a grout line between. pick(q,h) gives an index per stone; smooth: the picture is cut finer than the stones"""
    def p(l,q,n):
        u=q/step+.37; c=np.floor(u); f=np.abs(u-np.round(u))*step; an=np.abs(n); f=np.where(an>.75,9,f); g=f.min(1)<grout; ctr=(c+.13)*step; h=_h(c,seed); i=pick(q if smooth else ctr,h) if pick else np.floor(h*len(cols)*.999).astype(int)
        r=l+(_h(c,seed+5)-.5)*.20; r=np.where(g,r-cut,r); L=[(i==k,m) for k,m in enumerate(cols)]
        if miss: L.append((_h(c,seed+9)<miss,PLAST))
        L2=[(a,m.w(None)) for a,m in L]; lev=r; return _tint(lev,L2,g,cut,h)
    return Mat('4a4a50 7a7a7c b0aca4 dcd6c8',pat=p)
class _T:
    pass
def _tint(r,L,g,cut,h):
    """kit.py lights a second material afresh, so give each stone and each grout line its own shade of the same ramp"""
    out=[]
    for a,m in L:
        for lo,hi,db in((0,.33,-.06),(.33,.7,.0),(.7,1.01,.08)): k=a&(h>=lo)&(h<hi); out.append((k&~g,shade_(m,db))); 
        out.append((a&g,shade_(m,-cut)))
    return r,out
_sm={}
def shade_(m,db):
    k=(m.ramp,round(db,2))
    if k not in _sm: _sm[k]=Mat(m.ramp,m.gloss if db>-.2 else 0,None,m.bias+db,m.gain,m.glow)
    return _sm[k]
GROUT=Mat('241c20 3a3034 5a4e4c'); PLAST=Mat('5a5048 8c8070 bcae94 e0d4b8')
LAP=Mat('0c1840 16307a 2450ac 4478d0 88b0ec',gloss=.35,bias=.06); TEAL=Mat('062c34 0c505a 167c80 38aca0 84dcc4',gloss=.35,bias=.06); GOLD=Mat('5a3410 96641a d09c30 f0cc60 fff0b0',gloss=.4,bias=.06); CRM=Mat('6a5c4c a49478 d8caa8 f8eed4',bias=.08); TERC=Mat('4c1a14 88301e c0522c e08850',bias=.06); NAVY=Mat('0a0c24 141a40 243060 3c4c88',gloss=.3)
BODY=mosaic([LAP,TEAL,GOLD],seed=2,pick=lambda c,h:np.where(h>.95,2,(c[:,1]+c[:,0]*.25<-1.5).astype(int))); BREAST=mosaic([LAP,TEAL,GOLD],2.8,seed=4,pick=lambda c,h:np.where(h>.94,2,0)); WING=mosaic([CRM,TERC,GOLD],2.8,seed=6,pick=lambda c,h:(np.floor((c[:,0]*.9+c[:,1]*.4)/5.2)%3).astype(int)); HEADM=mosaic([LAP],2.4,seed=8); LEGM=mosaic([TERC,GOLD],3.2,seed=3,pick=lambda c,h:(h>.8).astype(int))
def feather(L,w):
    """one tail feather lying in x (length) and z (width), an eye near the end"""
    def pick(c,h):
        x,z=c[:,0],c[:,2]; d=np.hypot((x-(L-w*1.0)),z*1.02); i=np.where(np.abs(z)<.75,2,4); i=np.where((x>L*.42)&(np.abs(z)>w*.62),1,i); i=np.where(d<w*.92,2,i); i=np.where(d<w*.66,1,i); return np.where(d<w*.40,0,i)
    return mosaic([NAVY,TEAL,GOLD,CRM,mosaicgreen],3.1,seed=12,pick=pick,smooth=True,cut=.13,grout=.36)
mosaicgreen=Mat('0c2a20 16503a 2a7c4c 58a85c a8d484',gloss=.2,bias=.02)
FEA=[feather(50,5.6),feather(33,4.8)]
def bird(p):
    """fan 0 trailing to 1 full wheel; sw swings the whole wheel forward over the back; nk neck control; bk beak"""
    q=dict(x=0,y=0,pitch=0,roll=0,yaw=0,fan=0.,sw=0,twist=0,neck=(12,30,0),hp=0,hy=0,bk=2,fR=(2,0),fL=(-4,0),wing=0,eye='open',gone=0); q.update(p); n=N(); B=n.at((q['x'],32+q['y'],0),ry(-q['yaw'])@rz(q['pitch'])@rx(q['roll']))
    g=B.grp(); B.ell((2,0,0),(13.5,10,8.8),BODY,3,g,rz(14)); B.ell((9.5,3.6,0),(7.4,8.4,7.4),BREAST,3,g); B.ell((-10,-.6,0),(7,6.4,6.2),BODY,3,g)
    # legs
    for z,f in((4.4,q['fR']),(-4.4,q['fL'])):
        h=B.P((0,-6.5,z)); ft=A(q['x']+f[0],f[1]+1.0,z*1.25); kn,an=ik(h,ft+A(0,1.2,0),13,14.4,(-1,.15,0)); n.cone(h,kn,3.6,2.1,BODY,1); n.cone(kn,an,1.5,1.4,LEGM); n.ell(kn,(2.0,1.8,1.9),GOLD)
        for a in(-26,0,26): v=A(math.cos(math.radians(a)),(-.15 if f[1]<1 else -.5),math.sin(math.radians(a))); n.cone(ft+A(0,.6,0),ft+v*6.4,1.25,.7,LEGM)
        n.cone(ft+A(0,.6,0),ft+A(-4,0,0),1.1,.6,LEGM)
    # tail wheel: flat feathers on a hub over the rump
    hub=A(-13.5,4.2,0); F=q['fan']; N_=11; Fr=B.at(hub,rz(-q['sw']))
    for ring_,(cnt,L0,w,off) in enumerate(((N_,50,5.6,0),(N_-1,33,4.8,1.4))):
        for i in range(cnt):
            if (ring_,i) in ((0,8),(1,2)) and q['gone']==0: pass
            t=(i/(cnt-1)-.5)*2; a=math.radians(t*(94*F+5)); L=L0
            up=A(-.20-.10*F,1,0) if F>.02 else A(-1,0,0); wheel=nrm(A(-.26,math.cos(a),math.sin(a))); trail=nrm(A(-1,-.22-.03*ring_-.02*abs(t),t*.22)); d=nrm(trail*(1-F)+wheel*F) if F<1 else wheel
            nr=nrm(np.cross(np.cross(d,A(1,0,.001)),d)) if F>.35 else nrm(A(.15,1,0)-d*np.dot(A(.15,1,0),d)); s=np.cross(d,nr); R=np.array([d,nr,s]).T
            if q['gone'] and ((i*7+ring_*3)%10)/10.<q['gone']: L=L0*.45
            O=d*3+nr*(off+.35*abs(i%2)); P=Fr.at(O,R); k=np.linspace(-math.pi/2,math.pi/2,7); poly=[(0,-1.2),(L-w,-w*.72)]+[(L-w+w*math.cos(u)*.95,w*math.sin(u)) for u in k]+[(L-w,w*.72),(0,1.2)]
            P.plate((0,0,0),np.array([[1,0,0],[0,0,-1],[0,1,0]]).T,[(x,-y) for x,y in poly],.8,.35,FEA[ring_])
    # folded or lifted wings
    for z in(1,-1):
        W=B.at((5,3.4,7.4*z),ry(-8*z)@rx(-q['wing']*z)); g=W.grp(); W.ell((-7,-2.5,.6*z),(11.5,6.2,2.2),WING,1,g,rz(12)); W.ell((-16,-5.2,.4*z),(6.5,3.4,1.7),WING,1,g,rz(14))
    # neck and head
    nk=q['neck']; nb=A(12.5,8,0); hd=nb+A(*nk); B.curve([nb+A(-3,-4,0),nb+A(4.5,nk[1]*.22,nk[2]*.2),nb+A(nk[0]*.32-2.5,nk[1]*.66,nk[2]*.6),hd],6.4,3.5,BREAST,10,1.2); [B.ring(nb+(hd-nb)*.0+A(1.5,2.0,0),nrm((.4,1,0)),6.2,1.1,GOLD) for _ in(0,)]
    H=B.at(hd,ry(-q['hy'])@rz(q['hp']-q['pitch'])); g=H.grp(); H.ell((1.6,1.0,0),(5.2,4.5,4.2),HEADM,1.4,g); H.cone((-.6,.6,0),(2.4,-.2,0),3.4,3.2,HEADM,1.4,g)
    u=H.at((5.6,.6,0),rz(q['bk']*.4)); u.chain([(0,0,0),(4.4,-.2,0),(8.0,-1.8,0)],[2.4,1.7,.4],GOLD,.6); u=H.at((5.4,-1.0,0),rz(-q['bk']*.6)); u.chain([(0,0,0),(5.4,-.4,0)],[1.7,.4],GOLD,.6)
    E={'open':['kkk','wkw','.w.'],'angry':['kk.','wkk','.wk'],'shut':['...','kkk','...'],'wide':['www','wkw','www']}[q['eye']]
    for z in(1,-1): H.ell((3.4,1.6,3.2*z),(2.1,2.1,1.3),CRM); H.stamp((3.8,1.7,4.3*z),(.35,.1,.93*z),E,{'k':'0c0c1c','w':'fff6da'},tol=4)
    for i in range(4): a=math.radians(72+i*22); e=A(-.6+13*math.cos(a),4.4+11*math.sin(a),(i-1.5)*1.0); H.cone((-.6,4.4,0),e,.55,.55,GOLD); H.ell(e,(1.9,1.9,1.5),(TERC,GOLD,TEAL,GOLD)[i])
    return n
C=dict(yaw=44,pitch=9,size=(216,160),foot=(106,20),zoom=1.06)
def rows():
    D=drawer(bird,C)
    idle=[D(),D(neck=(11,31,1),hy=8,y=.4),D(neck=(12,30,2),hy=22),D(neck=(13,29,1),hy=10,y=-.5)]
    mv=[D(fR=(12,0),fL=(-12,2),neck=(15,28,0),y=-1),D(fR=(4,0),fL=(-3,7),neck=(10,31,0),y=1),D(fR=(-5,0),fL=(8,6),neck=(13,30,0),y=1.4),D(fR=(-12,2),fL=(12,0),neck=(15,28,0),y=-1),D(fR=(-3,7),fL=(4,0),neck=(10,31,0),y=1),D(fR=(8,6),fL=(-5,0),neck=(13,30,0),y=1.4)]
    w1=[D(fan=.45,pitch=6,neck=(8,30,0),eye='angry'),D(fan=.85,pitch=10,neck=(3,31,0),eye='angry',hp=-4,wing=24),D(fan=1,pitch=12,neck=(1,31,0),eye='angry',hp=-6,wing=34,y=1,sw=-6),D(fan=1,pitch=12,neck=(1,31,2),eye='angry',hp=-6,wing=38,y=1,sw=-10,twist=1,roll=2)]
    a1=[D(fan=1,pitch=-4,neck=(17,24,0),eye='angry',sw=16,x=4,wing=44,fL=(-10,0),fR=(9,0),bk=16),D(fan=1,pitch=-13,neck=(23,15,0),eye='angry',sw=44,x=8,y=-4,wing=60,fL=(-14,0),fR=(12,0),bk=28,gone=.35),D(fan=1,pitch=-11,neck=(22,17,0),eye='angry',sw=38,x=8,y=-3,wing=46,fL=(-14,0),fR=(12,0),bk=20,gone=.35),D(fan=.5,pitch=0,neck=(14,28,0),x=3,wing=10,gone=.2)]
    w2=[D(neck=(6,27,0),pitch=4,eye='angry',fan=.12),D(neck=(-4,25,2),pitch=9,eye='angry',hp=-14,fan=.2,y=-1,bk=8,wing=16),D(neck=(-7,24,2),pitch=11,eye='angry',hp=-18,fan=.25,y=-1.5,bk=14,wing=20)]
    a2=[D(neck=(22,18,0),pitch=-6,eye='angry',hp=-8,x=4,fR=(12,0),fL=(-10,0),bk=20,wing=20),D(neck=(33,3,0),pitch=-16,eye='angry',hp=-26,x=9,y=-5,fR=(15,0),fL=(-13,0),bk=2,wing=36,fan=.2),D(neck=(32,5,0),pitch=-14,eye='angry',hp=-22,x=9,y=-4,fR=(15,0),fL=(-13,0),bk=10,wing=26,fan=.12),D(neck=(18,25,0),pitch=-3,x=4,fR=(8,0),fL=(-6,0))]
    hit=[D(neck=(-9,25,-5),pitch=24,eye='wide',hp=30,bk=34,x=-6,wing=70,fan=.7,fR=(14,8),fL=(-4,0),gone=.3)]
    sg=[D(neck=(21,-1,3),pitch=-10,eye='shut',hp=-40,y=-7,fan=.35,fR=(9,0),fL=(-9,0),wing=30,gone=.25,bk=10),D(neck=(20,-4,-2),pitch=-12,eye='shut',hp=-46,y=-8,fan=.42,fR=(9,0),fL=(-9,0),wing=36,gone=.25,bk=14)]
    de=[D(neck=(18,10,4),pitch=-16,eye='wide',hp=-10,y=-9,fan=.6,fR=(12,0),fL=(-12,0),wing=40,gone=.4,bk=20),D(neck=(19,-9,4),pitch=-4,eye='shut',hp=-22,y=-21,fan=.9,sw=-66,fR=(12,0),fL=(-10,0),wing=50,gone=.4,bk=8),D(neck=(18,-13,4),pitch=0,eye='shut',hp=-14,y=-23.5,fan=1,sw=-78,fR=(12,0),fL=(-10,0),wing=62,gone=.4,bk=2)]
    return [('Idle','',idle,'16 12 20 12'),('Move','struts',mv,'7 7 7 7 7 7'),('Warning 1','opens its wheel and rattles it',w1,'8 8 10 8'),('Attack 1','flings a wheel of loose tiles (the tiles are a separate effect)',a1,'4 14 8 10'),('Warning 2','draws back its neck',w2,'7 9 12'),('Attack 2','stabs',a2,'4 14 6 8'),('Hit','',hit,'28'),('Held in time','',[H(w1[2])],'hold'),('Staggered','tiles dropping out',sg,'14 14'),('Defeated','lies down flat and is a floor again',de,'8 10 hold')]
if __name__=='__main__': run('tile-peacock','Tile Peacock','Ruin foe',rows,C,move=-1.8,fx=470,
    fight='Fights from a distance. The open wheel is the warning: get close and it can only stab, stay far and the tiles fan out high, middle and low. After it has thrown, its tail is gappy and the next throw is weaker, until it stands still for a while and picks tiles up again.',
    effects='- nine square tiles flying out in a fan (Attack 1, drawing 2)\n- a glint running round the wheel (Warning 1, drawings 3 and 4)\n- loose tiles skittering for Hit and Staggered')
