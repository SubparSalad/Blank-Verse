"""New fighters who could be an ally, a rival or a villain. Six bodies, six weapons, working titles only.
tailor (shears), anchor (ship's anchor on a chain), falconer (hawk and lure), fans (two war fans), standard (banner greatsword), harvester (scythe)."""
from figs import *
import sys
# ================= shared parts
def ring_(S,a,d,r,t,m): F=frame(d,A(.13,.2,.97)); S.ring(a,np.array([F[:,1],F[:,2],F[:,0]]).T,r,t,m)
def leg_(S,j,s,q,pant,boot,sole,cuff=None,r=(5.0,4.1,3.7),bh=13.5,br=(4.1,3.1),k=1.0,up=None,toe=None):
    """thigh and shin in one cloth, boot to height bh with a band at the top; k scales the foot"""
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; g=S.grp(); d=nrm(kn-ank); S.cone(hip,kn,r[0],r[1],pant,2,g); S.cone(kn,ank+d*bh,r[1]*1.02,r[2],pant,2,g); b=S.grp()
    S.cone(ank+d*bh,ank,br[0],br[1],boot,1.6,b)
    if cuff is not None: S.cone(ank+d*(bh+.6),ank+d*(bh-1.6),br[0]+.5,br[0]+.4,cuff)
    pt=q['p'+('R' if s>0 else 'L')]; f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); u=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,u); P=lambda *v_:ank+F@(A(*v_)*k)
    S.ell(P(1.8,-2.0,0),F,(5.8*k,3.6*k,3.3*k),boot if up is None else up,1.8,b); S.ell(P(6.4,-2.9,0),F,(4.6*k,2.8*k,3.1*k),toe or up or boot,1.4,b); S.box(P(3.4,-5.2,0),F,(7.4*k,.8*k,3.1*k),.6,sole); S.box(P(-2.8,-4.7,0),F,(2.0*k,1.6*k,2.7*k),.5,sole)
    return F,P
def arm_(S,j,s,q,sl,fore,hnd,cuff=None,r=(4.0,3.5,3.0,2.4),end=3.2,cw=1.8,hs=1.0):
    """sleeve to `end` short of the wrist, then the forearm's own cloth or skin; cuff is the band at the sleeve's end"""
    k='R' if s>0 else 'L'; sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); L=np.linalg.norm(w-el); g=S.grp()
    S.ell(sh+j.Rc@A(0,-.6,-.8*s),j.Rc,(r[0],r[0]*1.06,r[0]*.92),sl,2,g); S.cone(sh,el,r[0]*.9,r[1]*.9,sl,2,g)
    e=el+a*max(0,L-end); fr=r[2]+(r[3]-r[2])*(1-end/L)
    if end<L-1: S.cone(el,e,r[1]*.9,fr+.3,sl,1.6,g)
    S.cone(e if end<L-1 else el,w-a*.6,fr if end<L-1 else r[2],r[3]*.86,fore,1.4)
    if cuff is not None: S.cone(e-a*cw*.6,e+a*cw*.4,fr+.9,fr+.95,cuff)
    hand(S,w,j.ad[s],hnd,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
def torso_(S,j,B,m,w=7.4,d=5.6,waist=.78,k=3,hipm=None):
    H=B.sh[1]; C=j.C; g=S.grp(); S.ell(C(-.2,H*.77,0),j.Rc,(d,H*.32,w),m,k,g); S.ell(C(0,H*.40,0),j.Rc,(d*.88,H*.30,w*waist),m,k,g); S.ell(C(-.2,H*.15,0),j.Rc,(d*.92,H*.15,w*.82),m,2,g)
    S.ell(j.W(0,.8,0),j.Rp,(d*.95,5.2,w*.84),hipm or m,2); return g
def belt_(S,j,y,d,w,m,r=1.25,buckle=None):
    C=j.C; S.chain([C(d,y,w*.55),C(d+.4,y-.2,0),C(d,y,-w*.55),C(0,y+.2,-w),C(-d,y+.3,-w*.55),C(-d-.3,y+.3,0),C(-d,y+.3,w*.55),C(0,y+.2,w),C(d,y,w*.55)],[r]*9,m,.3)
    if buckle is not None: S.box(C(d+1.2,y-.1,0),j.Rc,(.7,r+.6,2.0),.4,buckle)
def skull_(S,c,R,face,skin,jaw=(4.6,4.6,3.9),jx=1.8,nose=1.0,sz=(6.3,7.2,5.6),ear=1):
    P=lambda *v_:c+R@A(*v_); g=S.grp(); S.ell(c,R,sz,face,2,g); S.ell(P(jx,-4.8,0),R,jaw,face,2.4,g); S.cone(P(6.0,.2,0),P(7.3+.7*nose,-2.0-.2*nose,0),.55,.6+.4*nose,face,.8,g)
    if ear:
        for s in(1,-1): S.ell(P(-.6,-1.2,sz[2]*s),R,(1.6,2.3,1.0),skin)
    return P,g
def held(j,s,f=1.0): return j.wr[s]+j.ad[s]*f
def plan(w,j):
    """hand name or world point"""
    return held(j,{'R':1,'L':-1}[w]) if isinstance(w,str) else A(*w)
AMB=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.25,gloss=.3)
STEEL=Mat('2b3044 515c78 8593ab bfc9d4 f0f6f8',gloss=.45,gain=.9,bias=.03); BLADE=Mat('3a4258 69758f a3b0c1 d7e0e6 fcffff',gloss=.45,gain=.8,bias=.12); IRON=Mat('16181f 2b2f3a 474d5a 6e7580 a7adb0',gloss=.35,bias=.03); GOLD=Mat('5a3410 9a6420 d89a34 f6cf68 fff3b8',gloss=.35,bias=.08)
# ================= 1. the Tailor
class T_: pass
T_.B=Bones(l1=23.2,l2=22.6,hip=4.0,sh=(-.3,26.6,7.9),u=16.0,f=15.6,head=(1.8,41.6,0),stand=51.4)
T_.SK=Mat('6a3d3a a26a58 d49f82 f2ccac fdeedb',bias=.08); T_.FC=Mat('8e5a4e bd8a72 e2b696 f7d9bd fff0df',bias=.26,gain=.78)
T_.H=Mat('0f0d16 1d1a29 322e44 565271 8d8ba8',bias=.0,gloss=.35); T_.COAT=Mat('07282f 0d454b 15686a 2b908b 6cc0b0',bias=.05); T_.LIN=Mat('7a2c12 b84e1a e67f2c f8b45c',bias=.12); T_.EDGE=Mat('15686a 2b908b 6cc0b0 a8dfcb',bias=.08)
T_.VEST=Mat('2a1a34 45304f 675073 927a9c',bias=.06); T_.SHIRT=Mat('7d8094 b4b8c4 e4e5e4 fffdf4',bias=.14); T_.PANT=Mat('1c1c27 31323f 4c4e5d 71747f',bias=.05); T_.SHOE=Mat('0e0b10 1c181e 36303a 6d6672',gloss=.5,bias=.02); T_.SOLE=Mat('0c0a0c 1b161b 2a232a'); T_.SPAT=Mat('80788a b3aeb6 dedad8 fbf8f0',bias=.12)
T_.TAPE=Mat('a07c40 d4b468 f0dc96 fff6cc',bias=.38,gain=.7); T_.TICK=Mat('3a2420 5c3c30',bias=.4); T_.PIN=Mat('6e1424 a8243a dc4a50 f88a78',bias=.08)
def pt(l,loc,n,info):
    if info is None: return l
    return (l,[((np.abs((loc[:,1]*6)%1-.5)<.16)&(loc[:,0]<.66),T_.TICK)])
T_.TAPE.pat=pt
def pstripe(l,loc,n,info): return l+.13*(np.abs((np.arctan2(loc[:,2],loc[:,1])*5)%1-.5)<.14) if info is None else l
T_.PANT.pat=pstripe
def pcoat(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((w>.96)|(u<.05)|(u>.95),T_.EDGE)])
T_.COAT.lin=T_.LIN; T_.COAT.pat=pcoat
def shear(S,c,d,n,L=40,flip=1):
    """one half of the great shears: finger ring round the hand, shank, pivot stud, one-edged blade. d: the way it points, n: flat side's normal"""
    l0=S.layer; S.layer='weapon'; d=nrm(d); F=frame(d,np.cross(A(*n),d)*flip); P=lambda x,y,z=0:c+F@A(x,y,z)
    S.ring(P(-.6,.6),F,4.0,1.0,IRON,1.25); S.chain([P(4.2,.6),P(7,-.8),P(12,-.4)],[1.5,1.6,1.9],IRON,.5); S.cone(P(12,0,-1.3),P(12,0,1.3),2.0,2.0,GOLD)
    S.plate(P(12,0),F,[(-1,-1.9),(L*.6,-1.7),(L*.9,-.9),(L,.6),(L*.72,2.2),(L*.3,2.9),(-1,2.4)],.45,.4,BLADE); S.layer=l0
A_LEA=Mat('1f1210 41261c 6b432f 9a6a4a',bias=.04)
def half(S,c,d,n,t,fl):
    """one half of the shut shears round the pivot c: handle bent outward, blade straight"""
    l0=S.layer; S.layer='weapon'; F=frame(d,np.cross(n,d)*fl); P=lambda x,y,z=0:c+F@A(x,y,z); S.ring(P(-12.4,-4.4),F,3.8,1.0,IRON,1.2); S.chain([P(-7.8,-3.6),P(-4.6,-2.0),P(0,0)],[1.4,1.5,1.9],IRON,.5); S.cone(P(0,0,-1.3),P(0,0,1.3),2.0,2.0,GOLD); S.plate(P(0,0,.35*fl),F,[(-1,-1.9),(24,-1.7),(36,-.9),(40,.6),(28.8,2.2),(12,2.9),(-1,2.4)],.3,.35,BLADE); S.layer=l0
def tailor(p):
    B=T_.B; S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind']); M=T_
    for s in(1,-1):
        F,P=leg_(S,j,s,q,M.PANT,M.SPAT,M.SOLE,None,r=(4.2,3.4,2.9),bh=9,br=(3.2,2.8),k=1.0,up=M.SHOE); S.ell(P(6.6,-3.0,0),F,(5.2,2.5,2.8),M.SHOE); S.cone(P(10,-3.2,0),P(13.0,-2.2,0),1.8,.9,M.SHOE,1)
        for k in(0,1): S.ell(P(-.4,2.0-3.0*k,3.0),F,(.7,.7,.6),IRON)
    torso_(S,j,B,M.COAT,w=6.8,d=5.0,waist=.72,hipm=M.PANT)
    # waistcoat, shirt front, points of the waistcoat
    S.ell(C(1.9,14.0,0),j.Rc,(4.0,8.6,4.0),M.VEST,.8); S.ell(C(3.0,22.6,0),j.Rc,(2.9,3.8,3.0),M.SHIRT,.8); S.cone(C(.4,27,0),C(1.3,34.6,0),2.7,2.5,M.SK); S.cone(C(.9,27.4,0),C(1.3,31.6,0),3.3,3.2,M.SHIRT)
    for k in range(3): S.ell(C(6.0-.1*k,17.6-3.4*k,0),j.Rc,(.75,.75,.75),GOLD)
    for s in(1,-1): S.chain([C(3.2,27.4,4.2*s),C(5.6,22.4,4.2*s),C(5.4,14.4,2.6*s),C(4.8,9.2,3.6*s)],[1.5,1.9,1.4,.9],M.EDGE,.8)
    # cut-away tails: two long blades of cloth, orange inside
    o=C(-.4,6.6,0)
    for a,b,n in((104,176,6),(184,256,6)):
        cs=np.linspace(a,b,n); t=1-.42*np.clip(np.abs(cs-180)-6,0,90)/84; skirt(S,j,o,j.Rc,46,9,cs,M.COAT,rad=(4.8,5.8),flare=9,side=3.0,wind=wd,tip=t,fold=1.2,nf=5.0,margin=.8,legr=(4.2,3.8,3.4),floor=3)
    for s in(1,-1): arm_(S,j,s,q,M.COAT,M.SHIRT,M.SK,M.LIN,r=(3.6,3.1,2.7,2.2),end=2.8,cw=2.4)
    # pincushion on the left wrist
    a=nrm(j.wr[-1]-j.el[-1]); up=nrm(np.cross(np.cross(a,A(0,1,.4)),a)); c=j.wr[-1]-a*5.4+up*2.6; S.ell(c,frame(a,up),(3.0,2.3,3.0),M.PIN)
    for k in range(4): e=c+frame(a,up)@A(1.6*math.cos(k*1.7),2.0,1.6*math.sin(k*1.7)); S.cone(e,e+up*2.2+a*(k-1.5)*.4,.35,.5,STEEL)
    # tape measure worn as a scarf, both ends loose
    S.chain([C(-2.6,29.2,2.6),C(.4,28.8,4.0),C(4.0,26.4,2.4),C(4.6,25.0,-.6),C(3.2,27.0,-3.4),C(-.6,29.0,-3.8),C(-2.8,29.2,0),C(-2.6,29.2,2.6)],[1.4,1.5,1.5,1.5,1.5,1.4,1.4,1.4],M.TAPE,.4)
    sd=j.Rc[:,2]
    for z,n,L_o in((2.6,9,3.6),(-2.2,7,3.6)): strip(S,C(-2.2,28.8,z),trail(C(-2.2,28.8,z),n,L_o,wd*1.2+j.Rc@A(-2.0,0,0),1.3,q['ph']+z,.7),nrm(sd+A(0,.6,0))*2.3,M.TAPE)
    # head: long, sharp, oiled hair with a widow's peak
    c,R=j.hc,j.Rh; P,g=skull_(S,c,R,M.FC,M.SK,jaw=(4.0,5.4,3.3),jx=2.0,nose=1.6,sz=(6.0,7.4,5.2)); h=S.grp(); S.ell(P(-1.9,1.8,0),R,(6.3,7.1,5.9),M.H,1.2,h)
    for z in(-3.6,-1.8,0,1.8,3.6): S.chain([P(5.4-abs(z)*.55,4.2+abs(z)*.35-(1.6 if z==0 else 0),z),P(3.0,8.2-abs(z)*.2,z*1.05),P(-3.0,8.6-abs(z)*.3,z*1.1),P(-7.6,4.2,z*.9),P(-9.6,1.4-abs(z)*.2,z*.6)],[.4,1.2,1.4,1.2,.4],M.H,1.0,h)
    for s in(1,-1): S.chain([P(2.4,4.2,5.0*s),P(-1.0,1.6,5.6*s),P(-5.6,-1.4,4.4*s),P(-7.8,-3.0,2.0*s)],[.7,1.4,1.5,.6],M.H,1.0,h); S.chain([P(1.8,2.0,5.3*s),P(2.2,-2.6,5.0*s)],[.9,.3],M.H,.5,h); S.chain([P(7.0,-3.4,.5*s),P(6.6,-3.7,2.4*s),P(5.4,-2.6,4.4*s)],[.75,.65,.25],M.H,.3)
    S.cone(P(6.2,-8.4,0),P(6.8,-11.6,0),1.1,.25,M.H)
    for e in(q['wpn'] or ()): shear(S,plan(e[0],j),A(*e[1]),A(*e[2]),flip=e[3] if len(e)>3 else 1)
    if q.get('slung'):   # both halves shut and hung at the left hip
        d=nrm(j.Rp@A(-.50,-.86,-.06)); n=j.Rp[:,2]; c=W(-1.6,3.4,-8.6); d2=lambda t:nrm(d*math.cos(math.radians(t))+np.cross(n,d)*math.sin(math.radians(t)))
        for t_,fl in((13,1),(-13,-1)): e=d2(t_); shear(S,c-e*11.5,e*.0+d2(t_*.12) if 0 else e,n,flip=fl) if 0 else half(S,c,d,n,t_,fl)
        S.layer='weapon'; F=frame(d,n); S.box(c+d*9,F,(2.4,1.4,3.6),.5,A_LEA); S.chain([c+d*8,W(-.4,6.4,-7.0)],[1.0,1.0],A_LEA); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
tailor.face=Face(eye=(44,120,108),lash=(26,16,26),white=(250,246,238),brow=(24,20,34),mouth=(122,52,54),shade=(196,140,116),x=6.1,z=2.7,y=.5,my=-5.6)
tailor.B_=T_.B
tailor.ready=dict(yaw=40,pel=(-4,47,0),lean=-3,twist=6,hyaw=0,fR=(-17,6.2,7),fL=(13,6.2,-5),tR=28,tL=-6,hR=(17,72,15),hL=(-19,92,-10),eR=(-.6,-1,.5),eL=(-1,-.1,-.6),wind=(-7,1,0),eyes='half',brow='up',mouth='smile',wpn=(('R',(.95,.12,.05),(0,0,1)),('L',(-.05,1,.0),(0,0,1))),aR=(.95,.15,.1),aL=(.2,1,0))
# ================= 2. the Anchor
class A_: pass
A_.B=Bones(l1=20.0,l2=19.0,hip=6.8,sh=(-.2,27.4,13.4),u=15.6,f=14.6,head=(1.8,39.8,0),stand=44.6)
A_.SK=Mat('3e1f1c 6e3a2a a0603f cf8e5e efbd87',bias=.05); A_.FC=Mat('5c3024 8a4e36 b87650 dba071 f2c797',bias=.22,gain=.8); A_.H=Mat('120a12 24141c 40262c 6a4240 9a6a58',bias=.03,gloss=.15)
A_.COAT=Mat('5a1f0c 97390f d3621c f39238 ffc774',bias=.02); A_.LIN=Mat('4c3a30 7c6250 b09678 dcc8a2',bias=.1); A_.COAT.lin=A_.LIN; A_.SHIRT=Mat('6a6a80 a8a9b4 dfdcd2 fbf6e6',bias=.10); A_.NAVY=Mat('161a30 262c4a 3c456a 5c688c',bias=.06)
A_.PANT=Mat('17202c 293646 435366 677a8a',bias=.04); A_.BOOT=Mat('0f0d10 1f1b1d 39322f 675a50',gloss=.35,bias=.02); A_.CUFF=Mat('7a6248 b09470 dcc49a f6e8c8',bias=.1); A_.SOLE=Mat('0c0a0c 1b161b 2a232a'); A_.ROPE=Mat('6a4a2a a07a48 d0ac70 f2d8a0',bias=.12)
def pband(l,loc,n,info):
    if info is not None: return l
    return (l,[((np.abs((loc[:,1]/4.4)%1-.5)<.24),A_.NAVY)])
A_.SHIRT.pat=pband
def prope(l,loc,n,info): return l-.16*(((loc[:,0]*1.1+np.arctan2(loc[:,2],loc[:,1])*.6)%1)<.35) if info is None else l
A_.ROPE.pat=prope; A_.WRAP=Mat('8d8a86 c4beb2 ece6d6 fffaf0',bias=.1); A_.SKIRT=Mat('5a1f0c 97390f d3621c f39238 ffc774',bias=-.12); A_.SKIRT.lin=A_.LIN
def pout(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return l+.16*((w>.93)|(u<.05)|(u>.95))-.06*(np.abs(w-.86)<.02)
A_.COAT.pat=pout; A_.SKIRT.pat=pout
def chainlinks(S,P,m=IRON,r=1.75,t=.62,step=3.3):
    """iron links along a line of points"""
    P=[np.asarray(p,float) for p in P]; seg=[np.linalg.norm(b-a) for a,b in zip(P,P[1:])]; T=np.r_[0,np.cumsum(seg)]; n=max(2,int(T[-1]/step)); at=lambda x:np.array([np.interp(x,T,[p[i] for p in P]) for i in range(3)])
    for i in range(n):
        x=(i+.5)*T[-1]/n; c=at(x); d=nrm(at(min(T[-1],x+.6))-at(max(0,x-.6))); F=frame(d,A(0,.3,1) if i%2 else A(.1,1,.2)); S.ring(c,F,r*.72,t,m,1.5)
def sag(a,b,L,n=9,side=(0,0,0)):
    """a hanging chain of length L between two points"""
    a,b=A(*a),A(*b); D=np.linalg.norm(b-a); h=math.sqrt(max(0,(L*L-D*D)*3/16*2)); out=[]
    for i in range(n): t=i/(n-1); p=a*(1-t)+b*t+(A(0,-h,0)+A(*side))*(4*t*(1-t)); p[1]=max(p[1],1.6); out.append(p)
    return out
H_WOOD=Mat('38241a 684630 9c6e48 cc9e6c',bias=.04)
def anchor(S,c,d,up,k=1.0):
    """c: the ring end; d: along the shank to the crown; up: the way one arm points"""
    l0=S.layer; S.layer='weapon'; d=nrm(d); F=frame(d,A(*up)); P=lambda x,y,z=0:c+F@(A(x,y,z)*k)
    S.ring(P(-2.4,0),F,2.6*k,.85*k,IRON); g=S.cone(P(0,0),P(38,0),1.7*k,2.6*k,IRON,.8); S.cone(P(6,0,-9),P(6,0,9),1.35*k,1.35*k,H_WOOD)
    for s in(1,-1):
        S.ell(P(6,0,9.4*s),F,(1.9*k,1.9*k,1.9*k),IRON); S.chain([P(38,0),P(38.6,6*s),P(35.4,13*s),P(29.6,18.4*s)],[2.9*k,2.5*k,2.1*k,1.0*k],IRON,1.2,g)
        a=nrm(A(-.62,.6*s,0)); Q=F@np.array([a,np.array([-a[1],a[0],0])*s,[0,0,1]]).T; S.plate(P(33.0,15.2*s),Q,[(-5.4,-3.6),(-1,-4.4),(6.8,0),(-1,3.6),(-5.4,2.0)],.9*k,.5*k,STEEL)
    S.cone(P(37,0),P(42.4,0),3.0*k,.9*k,IRON,1,g); S.layer=l0
def anchorwoman(p):
    B=A_.B; S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind']); M=A_
    for s in(1,-1): leg_(S,j,s,q,M.PANT,M.BOOT,M.SOLE,M.CUFF,r=(7.0,5.4,4.8),bh=13.0,br=(5.4,4.0),k=1.22)
    torso_(S,j,B,M.SHIRT,w=11.0,d=8.2,waist=.90,hipm=M.PANT); S.ell(C(3.6,20.6,0),j.Rc,(5.4,5.2,8.2),M.SHIRT,3)
    S.cone(C(.2,28,0),C(1.0,35,0),4.3,3.9,M.SK); S.ell(C(2.8,28.6,0),j.Rc,(3.4,2.2,4.2),M.SK,.6)
    belt_(S,j,6.8,8.0,10.2,M.ROPE,r=1.8); S.chain([C(9.2,6.6,1.6),C(10.0,2.0,2.6),C(9.6,-4.0,3.2)],[1.4,1.2,1.4],M.ROPE,.4); S.ell(C(9.4,6.6,1.4),j.Rc,(1.8,2.2,2.2),M.ROPE)
    # oilskin: no sleeves, wide shoulders, open front, skirts to the knee
    g=S.grp()
    for s in(1,-1):
        S.ell(C(-.4,27.0,11.6*s),j.Rc,(6.0,3.6,5.4),M.COAT,2,g); S.chain([C(-3.2,31.0,3.4*s),C(1.4,31.0,6.4*s),C(6.8,26.0,8.0*s),C(8.6,19.4,8.8*s),C(7.6,10.0,9.2*s)],[2.0,2.1,1.9,1.7,1.6],M.COAT,1.6,g); S.ell(C(-.6,17.8,9.2*s),j.Rc,(6.6,10.4,3.2),M.COAT,2,g)
        S.cone(C(7.9,17.6,9.4*s),C(8.3,17.6,9.2*s),1.2,1.2,GOLD); S.cone(C(7.6,13.0,9.6*s),C(8.0,13.0,9.4*s),1.2,1.2,GOLD)
    S.ell(C(-4.4,18.8,0),j.Rc,(5.0,11.6,9.6),M.COAT,2,g); S.chain([C(-3.2,31.0,3.4),C(-4.4,31.6,0),C(-3.2,31.0,-3.4)],[2.0,2.2,2.0],M.COAT,1,g)
    cs=np.linspace(44,316,15); skirt(S,j,C(-.4,9.6,0),j.Rc,29,7,cs,M.SKIRT,rad=(8.2,10.2),flare=6.0,side=3.4,wind=wd,tip=1+.05*np.sin(cs*.11),fold=1.3,nf=5.2,margin=1.2,legr=(7.2,6.4,5.6))
    for s in(1,-1):
        arm_(S,j,s,q,M.SHIRT,M.SK,M.SK,M.SHIRT,r=(5.6,5.0,4.5,3.4),end=12.6,cw=3.2)
        a=nrm(j.wr[s]-j.el[s])
        for k in range(3): ring_(S,j.wr[s]-a*(1.2+1.9*k),a,3.1+.16*k,1.0,M.WRAP)
        S.ell(j.wr[s]+j.ad[s]*.8,frame(j.ad[s],A(.1,1,.2)),(3.7,3.2,3.4),M.SK,1)
    # head: broad, freckled by the sea, hair pulled into one thick braid
    c,R=j.hc,j.Rh; P,g=skull_(S,c,R,M.FC,M.SK,jaw=(4.9,4.6,4.7),jx=1.6,nose=.9,sz=(6.5,7.1,6.1)); h=S.grp(); S.ell(P(-2.0,1.6,0),R,(6.7,7.2,6.7),M.H,1.2,h)
    for z in(-4.4,-2.2,0,2.2,4.4): S.chain([P(5.8-abs(z)*.4,4.6+abs(z)*.05,z),P(3.0,8.0-abs(z)*.25,z*1.1),P(-3.4,8.0-abs(z)*.3,z*1.15),P(-8.0,2.6,z*.8)],[.6,1.5,1.7,1.5],M.H,1.0,h)
    for s in(1,-1): S.chain([P(2.6,3.4,5.6*s),P(-1.6,1.0,6.2*s),P(-7.4,-1.8,3.0*s)],[1.1,1.8,1.7],M.H,1.0,h); S.chain([P(3.4,3.6,5.3*s),P(3.8,-1.0,5.5*s),P(3.0,-4.2,5.7*s)],[.8,.8,.3],M.H,.3); S.ell(P(-.4,-4.2,6.4*s),R,(1.0,1.4,1.0),GOLD)
    k=P(-8.2,-2.4,0); pts=[k]; 
    for d in trail(k,8,3.9,wd*.7+j.Rc@A(-1.6,0,0),.8,q['ph'],1.5): pts.append(pts[-1]+d)
    for i,x in enumerate(pts[1:-1]): S.ell(x,frame(nrm(pts[i+2]-pts[i]),A(.2,.1,1)),(2.7,2.8-.12*i,3.1-.12*i),M.H,.35)
    ring_(S,pts[-1],nrm(pts[-1]-pts[-2]),1.7,.9,M.ROPE); S.cone(pts[-1],pts[-1]+nrm(pts[-1]-pts[-2])*4.6,1.7,.5,M.H)
    if q['wpn']:
        w,d,u=q['wpn'][:3]; off=q['wpn'][3] if len(q['wpn'])>3 else 0; kk=q['wpn'][4] if len(q['wpn'])>4 else 1.22; d=nrm(A(*d)); c0=plan(w,j)-d*off; anchor(S,c0,d,A(*u),kk); S.layer='weapon'
        ch=q.get('chain')
        if ch: pts=ch(j,c0-d*4.6); chainlinks(S,pts)
        S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
anchorwoman.face=Face(eye=(60,40,30),lash=(26,12,16),white=(250,244,232),brow=(34,18,22),mouth=(110,40,38),shade=(150,92,62),x=6.7,z=3.1,y=.4,my=-5.0)
def loose(L=44,side=(0,0,2)):
    def f(j,ringp): e=held(j,-1); return sag(ringp,e,L,11,side)+[e+A(1.6,-3,1.5),e+A(.4,-8.5,2),e+A(.8,-14,2)]
    return f
anchorwoman.ready=dict(yaw=50,pel=(0,38,0),lean=7,twist=-6,hyaw=-4,fR=(-21,7.4,8),fL=(21,7.4,-6),tR=30,tL=-8,hR=(6,56,23),hL=(35,46,-1),eR=(-.8,-1,.3),eL=(-.2,-1,-.4),wind=(-5,0,0),brow='angry',mouth='grin',wpn=('R',(-.86,.50,-.06),(.50,.86,.0),7,1.28),chain=loose(56,(0,0,3)))
# ================= 3. the Falconer
class F_: pass
F_.B=Bones(l1=20.4,l2=19.8,hip=4.6,sh=(-.4,24.8,8.6),u=14.0,f=13.6,head=(1.2,38.4,0),stand=46.4)
F_.SK=Mat('5c3428 94604a c48f6c e6ba94 f8dfc0',bias=.05); F_.FC=Mat('7c5040 ab7860 d2a482 eec8a6 fae4cc',bias=.25,gain=.8); F_.H=Mat('3e4056 666b80 979eae c6cdd4 f2f5f2',bias=-.10); F_.HC=Mat('3e4056 666b80 979eae c6cdd4',bias=-.10)
F_.CAPE=Mat('6e5a50 a48c78 d2bf9f f0e4c6 fffbea',bias=.06); F_.LIN=Mat('4a1420 7c2230 a83a40 cc6458',bias=.06); F_.CAPE.lin=F_.LIN; F_.FEA=Mat('3c2a26 6a4c3c a07a58 d0ac80',bias=.1)
F_.COAT=Mat('2a1712 4e2c1f 7c4a30 a87048 d2a070',bias=.03); F_.PANT=Mat('3a3a34 5c5c50 868472 aeab94',bias=.03); F_.BOOT=Mat('1a0f0e 351f1a 593628 855640 b4886a',bias=.03,gloss=.2); F_.SOLE=Mat('0e0a0a 1f1614 30231e'); F_.GAUNT=Mat('30170f 5c301c 8f5230 bf7e4c e6b47e',bias=.05)
F_.RED=Mat('5e0f18 a01e26 d8402e f5795a',bias=.1); F_.SHIRT=Mat('6f7566 a0a592 d0d2be f2f1de',bias=.1)
HB=Mat('1f1514 3c2822 62443a 8d6850 b8946c',bias=.06); HD=Mat('1c1314 38272a 5e463c 876752 b08c6c',bias=.10); HU=Mat('6a5444 9c8268 ccb494 efe0c2',bias=.16); HW=Mat('8c7c70 c0b09a e8dcc4 fffaea',bias=.14); BEAK=Mat('4a3a10 b88a1c f2c63a fff0a0',bias=.12); TAL=Mat('2a2a30 5a5a62 9a9aa0',bias=.1)
def pbar2(l,loc,n,info): return (l,[((np.abs((loc[:,0]/2.6)%1-.5)<.17),HD)])
HU.pat=pbar2
def pbarr(l,loc,n,info):
    if info is not None: return l
    return (l,[((np.abs((loc[:,0]/1.9)%1-.5)<.20)&(loc[:,1]<1.6),HB)])
HW.pat=pbarr
def pfeath(l,loc,n,info): return l-.20*(((loc[:,0]/2.1+np.abs(loc[:,1])*.10)%1)<.28)
HB.pat=pfeath
def phem(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; e=.80+.07*np.abs(np.sin(u*22)); return (l+.05*np.sin(u*30),[(w>e,F_.FEA),((w>e-.07)&(w<=e),F_.RED)])
F_.CAPE.pat=phem
def hawk(S,c,f,up,wing=0,flap=20,head=0,tail=0,legs=1,k=1.0,sweep=0):
    """c: where the feet grip; f: the way the body axis leans (toward the head); up: its back's side; wing 0 folded to 1 spread; flap: wing angle above level"""
    l0=S.layer; S.layer='weapon'; f=nrm(A(*f)); F=frame(f,A(*up)); b=c+(F@A(1.0,5.6,0))*k if legs else c; P=lambda x,y,z=0:b+F@(A(x,y,z)*k); g=S.grp()
    S.ell(P(0,0,0),F,(7.4*k,3.9*k,4.0*k),HB,1.6,g); S.ell(P(1.6,-1.3,0),F,(5.6*k,3.2*k,3.3*k),HW,.6)
    Hh=F@ry(-head); h=P(7.6,1.8,0); S.ell(h,F,(3.5*k,3.3*k,3.2*k),HD,1.4,g); hf=nrm(Hh@A(math.cos(math.radians(35)),-math.sin(math.radians(35))*np.sign(1),0)); S.ell(h+hf*1.0*k-F[:,1]*.9*k,F,(2.5*k,2.0*k,2.6*k),HW,.4); S.cone(h+hf*2.6*k,h+hf*4.6*k-F[:,1]*.9*k,1.25*k,.5*k,BEAK,.3)
    S.hawkeye=[h+Hh@(A(1.7,.5,2.9*s)*k) for s in(1,-1)]
    for e in S.hawkeye: S.ell(e,F,(.85*k,.85*k,.6*k),BEAK)
    T=F@rz(tail); S.plate(P(-6.0,0,0),np.array([T[:,0],T[:,2],-T[:,1]]).T,[(1,-1.8),(-10,-3.4 if wing<.5 else -6.4),(-11,0),(-10,3.4 if wing<.5 else 6.4),(1,1.8)],.35*k,.3,HB)
    if legs:
        for s in(1,-1): S.cone(P(-1.0,-2.0,1.7*s),c+F@A(0,0,1.8*s)*k+A(0,.6,0),1.7*k,.9*k,HW); S.ell(c+F@A(0,0,1.8*s)*k+A(0,.2,0),np.eye(3),(1.9*k,1.0*k,1.3*k),BEAK)
    for s in(1,-1):
        if wing<.25: S.ell(P(-2.0,1.0,3.5*s),F@rz(-4)@ry(5*s),(8.6*k,3.4*k,1.3*k),HB,.5); S.cone(P(-6.0,.8,3.0*s),P(-13.0,.0,1.0*s),1.7*k,.5*k,HD,.8)
        else:
            sp=math.radians(flap); o=nrm(F[:,1]*math.sin(sp)+F[:,2]*s*math.cos(sp)); x=nrm(F[:,0]-o*sweep); W1=np.array([o,x,np.cross(o,x)]).T; L=wing*k
            S.plate(P(1.2,1.8,2.2*s),W1,[(0,3.6*k),(11*L,5.4*k),(12*L,-7.0*k),(0,-5.6*k)],.5*k,.45,HB); S.plate(P(1.2,1.8,2.2*s)-W1[:,2]*np.sign(W1[:,2]@F[:,1])*.75*k,W1,[(1,2.0*k),(11*L,3.4*k),(12*L,-6.2*k),(1,-4.8*k)],.2*k,.3,HU)
            sp2=math.radians(flap*.35-8*(flap<0)); o2=nrm(F[:,1]*math.sin(sp2)+F[:,2]*s*math.cos(sp2)-F[:,0]*.18); x2=nrm(F[:,0]-o2*(F[:,0]@o2)); W2=np.array([o2,x2,np.cross(o2,x2)]).T; q0=P(1.2,1.8,2.2*s)+W1@A(11*L,0,0)
            S.plate(q0,W2,[(-.5,5.4*k),(8*L,5.8*k),(18*L,3.0*k),(13.4*L,2.0*k),(18.6*L,-.6*k),(13*L,-.8*k),(17*L,-4.2*k),(11.4*L,-3.2*k),(13*L,-7.2*k),(6*L,-6.0*k),(-.5,-7.0*k)],.42*k,.4,HD); S.plate(q0-W2[:,2]*np.sign(W2[:,2]@F[:,1])*.75*k,W2,[(-.5,3.4*k),(7*L,3.8*k),(12*L,1.0*k),(9*L,-4.8*k),(-.5,-6.2*k)],.2*k,.3,HU)
    S.layer=l0
def lure(S,a,P,k=1.0):
    """a feathered lure on a cord: from the hand through a list of points"""
    l0=S.layer; S.layer='weapon'; pts=[a]+[np.asarray(p,float) for p in P]; S.chain(pts,[.55]*len(pts),F_.GAUNT,.2); d=nrm(pts[-1]-pts[-2]); c=pts[-1]; F=frame(d,A(.1,.2,1))
    S.ell(c+d*3*k,F,(3.8*k,2.6*k,2.6*k),F_.RED); S.cone(c-d*.6,c+d*.6,1.3,1.3,GOLD)
    for s in(1,-1): S.plate(c+d*5.6*k,F@rz(20*s),[(0,-1.4),(7*k,-1.0),(9*k,.4),(6.4*k,1.6),(0,1.4)],.3,.3,F_.RED if s>0 else HB)
    S.layer=l0
def arc(c,r,a0,a1,n=7,tilt=(1,0,0),up=(0,1,0)):
    x,y=nrm(A(*tilt)),A(*up); return [c+(x*math.cos(math.radians(t))+y*math.sin(math.radians(t)))*(r if not callable(r) else r(i/(n-1))) for i,t in enumerate(np.linspace(a0,a1,n))]
def falconer(p):
    B=F_.B; S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind']); M=F_
    for s in(1,-1): leg_(S,j,s,q,M.PANT,M.BOOT,M.SOLE,M.GAUNT,r=(4.8,3.9,3.3),bh=16.5,br=(3.9,3.0),k=.98)
    torso_(S,j,B,M.COAT,w=7.0,d=5.2,waist=.74); S.cone(C(.2,25,0),C(1.0,32,0),2.9,2.6,M.SK); S.cone(C(1.0,25.2,0),C(1.6,29.4,0),3.8,3.5,M.SHIRT); S.ell(C(3.0,22,0),j.Rc,(2.6,4.6,3.0),M.SHIRT,.6)
    for k in range(3): S.cone(C(5.6,19.6-3.2*k,-1.6),C(5.6,19.6-3.2*k,1.6),.55,.55,GOLD)
    belt_(S,j,6.2,5.4,6.6,M.BOOT,r=1.4,buckle=GOLD); S.ell(W(1.6,-1.4,6.4),j.Rp,(3.0,3.4,2.2),M.GAUNT); S.ell(W(1.6,.6,7.0),j.Rp,(3.2,1.6,2.2),M.BOOT,.6)
    cs=np.linspace(34,326,14); skirt(S,j,C(-.2,5.8,0),j.Rc,13,5,cs,M.COAT,rad=(5.0,6.2),flare=4.0,side=2.0,wind=wd*.4,fold=.6,nf=5.0,legr=(4.8,4.4,4))
    for s in(1,-1):
        if s>0: arm_(S,j,s,q,M.SHIRT,M.SK,M.BOOT,M.COAT,r=(3.7,3.2,2.8,2.2),end=2.6,cw=3.0)
        else:
            arm_(S,j,s,q,M.SHIRT,M.GAUNT,M.GAUNT,None,r=(3.7,3.2,3.4,3.0),end=9.0); a=nrm(j.wr[s]-j.el[s]); S.cone(j.wr[s]-a*9.6,j.wr[s]-a*7.6,4.4,4.0,M.GAUNT); ring_(S,j.wr[s]-a*2.4,a,3.0,.8,GOLD); S.ell(j.wr[s]+j.ad[s]*.6,frame(j.ad[s],A(.1,1,.2)),(3.4,3.0,3.1),M.GAUNT,1)
            for r_ in(-1,1): S.cone(j.wr[s]-a*8.6+j.Rc[:,2]*2*r_,j.wr[s]-a*8.8+A(0,-6.5,0)+j.Rc[:,2]*2.4*r_+wd*.2,.6,.3,M.RED)
    # half cape over the far shoulder, hem of real feathers
    o=C(-1.0,27.6,1.4); cs=np.linspace(52,262,14); t=.80+.24*np.clip((cs-52)/110,0,1); skirt(S,j,o,j.Rc,40,8,cs,M.CAPE,rad=(5.2,8.6),flare=9,side=3.0,wind=wd*.8,tip=t,fold=1.5,nf=4.6,push=False,floor=6)
    g=S.grp(); S.chain([C(3.4,27.2,4.4),C(.2,28.6,5.2),C(-3.6,29.2,2.6),C(-4.2,29.2,-1.6),C(-1.6,28.8,-5.4),C(2.6,27.0,-5.4),C(5.0,25.0,-1.6),C(3.4,27.2,4.4)],[1.7,2.0,2.1,2.1,2.3,2.0,1.4,1.7],M.CAPE,1,g); S.ell(C(-.4,25.6,8.8),j.Rc,(5.8,4.6,5.2),M.CAPE,1.4,g); S.ell(C(5.4,25.4,2.0),j.Rc,(1.0,1.8,1.8),GOLD)
    # head: high cheekbones, silver crop swept back like a crest, one brown feather
    c,R=j.hc,j.Rh; P,g=skull_(S,c,R,M.FC,M.SK,jaw=(4.4,4.7,3.6),jx=1.9,nose=1.3,sz=(6.1,7.0,5.4)); h=S.grp(); S.ell(P(-2.0,1.6,0),R,(6.3,6.8,6.0),M.H,1.2,h)
    for n_,(z,l) in enumerate(((-4.0,0),(-2.4,3.0),(-.8,1.0),(.8,4.4),(2.4,1.2),(4.0,2.4))): e=1-abs(z)/6; S.chain([P(5.2-abs(z)*.35,4.2+.4*e,z*.95),P(3.0,7.2+1.0*e,z*1.05),P(-2.6,8.0+1.2*e,z*1.1),P(-7.2-l*.5,7.4+l*.4,z*1.1),P(-11.0-l,8.6+l*.9,z*1.2)],[.5,1.1,1.45,1.25,.25],M.HC if n_%2 else M.H,.15)
    for s in(1,-1): S.chain([P(3.2,3.4,4.9*s),P(-1.4,2.6,5.9*s),P(-7.0,1.4,4.4*s),P(-11.0,1.0,3.6*s)],[.7,1.3,1.2,.3],M.H,.4,h); S.chain([P(1.8,1.6,5.4*s),P(1.6,-2.6,5.3*s)],[1.1,.3],M.H,.5,h); S.chain([P(1,.4,5.5*s),P(-5.0,-1.2,5.0*s),P(-9.8,-2.4,2.8*s)],[1.1,1.4,.3],M.H,.4,h); S.chain([P(-3,-2.6,4.8*s),P(-6.8,-4.4,2.4*s)],[1.3,.8],M.H,.6,h)
    S.chain([P(5.6,3.0,3.6),P(1.8,4.2,5.6),P(-4.0,4.4,5.8),P(-8.0,5.0,2.6)],[.55,.6,.6,.5],M.RED,.2); S.chain([P(5.6,3.0,-3.6),P(1.8,4.2,-5.6),P(-4.0,4.4,-5.8),P(-8.0,5.0,-2.6),P(-8,5,2.6)],[.55,.6,.6,.5,.5],M.RED,.2); S.cone(P(6.2,2.9,-3.4),P(6.2,2.9,3.4),.55,.55,M.RED)
    if q['wpn']:
        for f in q['wpn']: f(S,j)
        S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
falconer.face=Face(eye=(150,96,30),lash=(40,24,26),white=(252,246,234),brow=(150,154,166),mouth=(140,62,54),shade=(176,120,94),x=6.2,z=2.8,y=.4,my=-5.2,extra=lambda mk,at,T,Rh,a,sg,q:[mk(*at(5.2,-3.2,3.4*s))(0,0,(190,134,106)) for s in(1,-1) if T(Rh@A(.6,0,.5*s))[2]>.4])
def perch(f=(.35,.9,0),up=(-.9,.3,.0),wing=0,flap=20,head=0,off=(0,3.2,0),tail=0,k=1.0):
    return lambda S,j: hawk(S,j.wr[-1]+j.ad[-1]*1.0+A(*off),f,up,wing,flap,head,tail,k=k)
def swing(P): return lambda S,j: lure(S,held(j,1),P(held(j,1)) if callable(P) else P)
falconer.ready=dict(yaw=44,pel=(-4,45.6,0),lean=-6,twist=-6,hyaw=-6,fR=(-13,6.2,5),fL=(9,6.2,-5),tR=34,tL=-4,hR=(-27,58,14),hL=(26,62,-1),eR=(-1,-.4,.5),eL=(.0,-1,-.3),aL=(1,.1,0),wind=(-6,0,0),eyes='open',brow='angry',mouth='shut',wpn=(perch((.42,.80,.42),(-.30,.55,-.78),1.0,42,head=-40,k=1.15,off=(1,3.2,0)),swing(lambda h:arc(h,lambda t:3+20*t,70,250,8))))
# ================= 4. the Fan Dancer
class D_: pass
D_.B=Bones(l1=20.2,l2=19.6,hip=4.4,sh=(-.2,24.0,8.2),u=13.8,f=13.4,head=(1.2,37.0,0),stand=45.6)
D_.SK=Mat('5a2c20 8f5238 c0815a e2ac80 f7d4ac',bias=.06); D_.FC=Mat('77452f ab6c4a d2976c ecbd92 fadcb8',bias=.26,gain=.78); D_.H=Mat('0c0a14 1a1626 2f2740 544a6a 8c80a4',bias=.0,gloss=.3)
D_.ROBE=Mat('5e1024 a02238 dd4c50 f7836c ffc0a0',bias=.04); D_.LIN=Mat('8c7466 c4ae98 ecdfc6 fffbee',bias=.12); D_.ROBE.lin=D_.LIN; D_.IV=Mat('7c6c70 b4a49c e2d6c2 fbf5e4 ffffff',bias=.08); D_.IV.lin=Mat('5e1024 a02238 dd4c50 f7836c',bias=.05)
D_.SASH=Mat('1a1430 2f2552 4d3f7c 7c6cb0',bias=.08); D_.SHOE=Mat('14101c 282036 453a58 76688e',bias=.05); D_.SOLE=Mat('5a4a4a 9a8878 d0c0a4'); D_.FAN=Mat('8a7a72 bfb09e e9dfc8 fffbee',bias=.10); D_.FANR=Mat('7a1428 b82a3c e8585a ff9c84',bias=.08)
def pfan(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; l=l+np.where((u*11)%1<.5,.07,-.13); a=(u-.5); r=np.hypot(a*2.2,(w-.38)*1.15); return (l,[(w>.70,D_.FANR),(w>.955,GOLD),((r<.20),D_.FANR),((r<.10),GOLD)])
D_.FAN.pat=pfan; D_.FAN.lin=None
def prob(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((w>.90)|(u<.05)|(u>.95),D_.SASH),((np.abs(w-.86)<.025),GOLD)])
D_.ROBE.pat=prob; D_.IV.pat=lambda l,loc,n,info:l if info is None else l+.06*np.sin(loc[:,0]*50)
def fan(S,c,d,n,R=27,spread=150):
    """war fan: c in the hand, d the way the middle rib points, n the flat side's normal; spread 0 closes it"""
    l0=S.layer; S.layer='weapon'; d=nrm(d); n=A(*n); n=nrm(n-d*(n@d)); s_=np.cross(n,d); c=c-d*2
    if spread<14:
        S.cone(c,c+d*R,1.5,1.7,D_.FANR); S.cone(c+d*R,c+d*(R+2),1.5,.5,GOLD); S.cone(c-d*2,c+d*5,1.6,1.7,GOLD); S.layer=l0; return
    m=12; an=np.radians(np.linspace(-spread/2,spread/2,m)); G=np.zeros((5,m,3))
    for k,a in enumerate(an):
        u=d*math.cos(a)+s_*math.sin(a)
        for i,r in enumerate(np.linspace(8.5,R,5)): G[i,k]=c+u*(r+(0.7 if i==4 and k%2 else 0))+n*(.7*(1 if k%2 else -1)*(r/R)+(r/R)**2*1.6)
        if k%2==0 or k==m-1: S.cone(c,c+u*9.2,.75,.6,GOLD,.3)
        if k in(0,m-1): S.cone(c,c+u*(R+.4)+n*1.4,1.0,.8,GOLD,.2)
    S.cloth(G,.4,D_.FAN,.15); S.ell(c,np.eye(3),(1.8,1.8,1.8),GOLD); t=c-d*1.5
    for dz in trail(t,3,2.6,A(-3,0,0),.6,1): S.cone(t,t+dz,.8,.9,D_.FANR); t=t+dz
    S.layer=l0
def sleeve(S,j,s,wd,L=17,m=None):
    """the wide hanging sleeve: a sheet from the forearm that swings with the arm"""
    el,w=j.el[s],j.wr[s]; a=nrm(w-el); G=np.zeros((5,5,3)); dn=nrm(A(0,-1,0)-a*(-a[1])*.9+wd*.05) if abs(a[1])<.9 else nrm(j.Rc@A(-1,-.4,0)+wd*.05)
    for i in range(5):
        t=i/4; b=el+a*np.linalg.norm(w-el)*(.02+.80*t)
        for k in range(5): h=k/4; G[k,i]=b+dn*(h*(5+L*t))+wd*.5*h*h+j.Rc[:,2]*s*(1.0*math.sin(t*5+k))*h
    S.cloth(G,.55,m or D_.ROBE,.5)
def fandancer(p):
    B=D_.B; S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind']); M=D_
    for s in(1,-1): leg_(S,j,s,q,M.IV,M.SHOE,M.SOLE,GOLD,r=(5.4,5.2,4.6),bh=8.0,br=(3.0,2.7),k=.92)
    torso_(S,j,B,M.ROBE,w=6.8,d=5.0,waist=.72,hipm=M.IV); S.cone(C(.2,24,0),C(1.0,31,0),2.8,2.5,M.SK); S.ell(C(3.4,22.4,0),j.Rc,(2.4,3.8,2.2),M.SK,.6)
    for s in(1,-1): S.chain([C(-2.6,27.6,2.8*s),C(1.4,26.8,4.4*s),C(4.8,22.0,2.8*s),C(5.2,16.0,-.6*s)],[1.2,1.3,1.3,1.1],M.IV,.4)
    S.cone(C(0,6.4,0),C(0,11.6,0),5.6,5.4,M.SASH,.5); S.chain([C(5.4,9,3),C(5.9,9,0),C(5.4,9,-3)],[.7,.8,.7],GOLD,.2); S.ell(C(-5.6,9.4,0),j.Rc,(2.4,3.6,4.6),M.SASH,.8)
    for z,n in((2.0,8),(-2.0,7)): strip(S,C(-6.2,8.6,z),trail(C(-6.2,8.6,z),n,3.8,wd*1.2+j.Rc@A(-2,0,0),1.2,q['ph']+z,.8),nrm(j.Rc[:,2]+A(0,.4,0))*2.2,M.SASH)
    for a,b,n in((22,176,9),(184,338,9)): cs=np.linspace(a,b,n); skirt(S,j,C(-.1,7.0,0),j.Rc,30,7,cs,M.ROBE,rad=(5.2,6.2),flare=8.0,side=3.6,wind=wd,tip=1+.10*np.cos(np.radians(cs*1.0)),fold=1.4,nf=5.4,margin=1.0,legr=(5.6,5.4,4.8))
    for s in(1,-1): arm_(S,j,s,q,M.ROBE,M.SK,M.SK,GOLD,r=(3.6,3.0,2.5,2.1),end=5.0,cw=1.6); sleeve(S,j,s,wd)
    # head: soft jaw, painted eyes, long braid with gold rings, one long lock in front of each ear
    c,R=j.hc,j.Rh; P,g=skull_(S,c,R,M.FC,M.SK,jaw=(4.3,4.9,3.4),jx=1.9,nose=.45,sz=(6.0,7.0,5.3)); h=S.grp(); S.ell(P(-2.0,1.8,0),R,(6.4,7.1,6.0),M.H,1.2,h)
    for z in(-4,-2,0,2,4): S.chain([P(5.6-abs(z)*.4,3.0+abs(z)*.5,z*.9),P(4.4,6.8-abs(z)*.1,z),P(-.6,9.0-abs(z)*.3,z*1.08),P(-6.6,6.8-abs(z)*.2,z*.9),P(-8.6,3.0,z*.4)],[.5,1.4,1.6,1.6,1.4],M.H,1.0,h)
    for s in(1,-1): S.chain([P(3.4,3.6,4.6*s),P(3.4,-2.0,5.4*s),P(2.6,-7.4,5.2*s),P(1.6,-11.4,4.4*s)],[1.0,1.1,.9,.3],M.H,.5); S.chain([P(1.0,2.0,5.4*s),P(-4,-1.0,5.2*s),P(-8,-1.0,1.8*s)],[1.4,1.6,1.3],M.H,.9,h); S.cone(P(-.4,-3.6,5.9*s),P(-.4,-7.2,6.1*s),.6,1.0,GOLD)
    k=P(-7.4,6.6,0); S.ell(k,R,(3.4,3.4,3.4),M.H,.8,h); ring_(S,P(-9.8,6.0,0),R@A(-1,-.2,0),2.2,.8,GOLD); pts=[P(-9.8,6.0,0)]
    for i,d in enumerate(trail(pts[0],11,3.9,wd*1.3+j.Rc@A(-2.4,0,0),1.1,q['ph'],1.0)): pts.append(pts[-1]+d)
    S.chain(pts,list(np.linspace(1.9,1.7,len(pts)-1))+[.4],M.H,.4)
    for i in(4,8): ring_(S,pts[i],nrm(pts[i+1]-pts[i-1]),1.9,.7,GOLD)
    for w,d,n,sp in(q['wpn'] or ()): fan(S,plan(w,j),A(*d),A(*n),spread=sp)
    for f in q['extra']: f(S,j)
    return S,j
def paint(mk,at,T,Rh,a,sg,q):
    for s in(1,-1):
        if T(Rh@A(.8,0,.5*s))[2]<.35: continue
        x,y,z=at(6.0,.4,2.8*s); mk(x+(2 if s*1>0 and a<200 else -2)*0,y,z)(0,2,(206,70,74))
fandancer.face=Face(eye=(70,46,92),lash=(22,12,24),white=(252,246,238),brow=(26,18,34),mouth=(168,44,56),shade=(188,120,88),x=6.1,z=2.7,y=.4,my=-5.0,extra=paint)
fandancer.ready=dict(yaw=48,pel=(-2,45.2,0),lean=-5,twist=6,hyaw=-4,fR=(-2,6.0,1),fL=(8,25,-3),tR=20,tL=-10,pL=-38,kL=(1,.4,-.3),hR=(-21,79,10),hL=(25,66,0),eR=(-1,.1,.4),eL=(.2,-1,-.4),aR=(-.5,.8,.1),aL=(1,.2,0),wind=(-7,1,0),eyes='half',brow='up',mouth='smile',wpn=(('R',(-.35,.94,.0),(.25,.1,1),150),('L',(.90,.42,.0),(-.25,.1,1),150)))
# ================= 5. the Standard
class K_: pass
K_.B=Bones(l1=22.0,l2=21.2,hip=5.2,sh=(-.3,26.6,10.4),u=15.0,f=14.4,head=(1.4,40.6,0),stand=49.0)
K_.SK=Mat('24110f 47241c 744030 a26546 d0986e',bias=.06); K_.FC=Mat('351a16 5e3226 8a5038 b67a54 dca87c',bias=.24,gain=.8); K_.H=Mat('0c090c 1b1418 32262a 54424a 86707a',bias=.02)
K_.PL=Mat('23283a 47526e 7888a4 b2bfcc ecf3f5',gloss=.4,gain=.88,bias=.02); K_.TAB=Mat('1e0f3a 39206a 5f3aa0 8e66cc c4a4ee',bias=.05); K_.LIN=Mat('5e4a30 97794a c8a868 ecd69c',bias=.08); K_.TAB.lin=K_.LIN; K_.MAIL=Mat('17181f 2d3039 4b505c 757c88',bias=.0); K_.SOLE=Mat('0c0b10 1c1b24 30303e'); K_.LEA=Mat('22120e 43261c 6f432e 9c6a48',bias=.04)
K_.MAIL.pat=lambda l,loc,n,info:l+.10*np.sign(np.sin(loc[:,0]*3.4)*np.sin(loc[:,1]*3.4+loc[:,2]*3.4))
def ptab(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((w>.92)|(u<.06)|(u>.94),GOLD)])
K_.TAB.pat=ptab
K_.FLAG=Mat('1e0f3a 39206a 5f3aa0 8e66cc c4a4ee',bias=.10); K_.FLAG2=Mat('3a2a68 6e5aa4 a694d0 dccff0',bias=.10); K_.FLAG.lin=None; K_.CREAM=Mat('8a7a6c c4b496 ecdfbe fffbe8',bias=.12)
def pflag(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; r=np.hypot((u-.5)*1.0,(w-.40)*1.15); ang=np.arctan2((w-.40)*1.15,(u-.5)); star=r<.13+.10*np.abs(np.cos(ang*3)); return (l,[((w>.95)|(u<.07)|(u>.93),GOLD),(star,K_.CREAM),(r<.07,K_.FLAG)])
K_.FLAG.pat=pflag
def pful(l,loc,n,info): return l-.16*((np.abs(loc[:,1])<.55)&(loc[:,0]<46))+.05*np.sign(loc[:,1])
K_.BL=Mat('2f3850 5d6a86 97a5b9 cfd9e0 fbffff',gloss=.4,gain=.8,bias=.10,pat=pful)
def bsword(S,c,d,n,wind,ph=0,flag=1,L=68,hem=None):
    """the great sword that is also a flagstaff. c between the hands, d along the blade, n the flat side's normal; flag 0 none, 1 flying, 2 wound round the blade"""
    l0=S.layer; S.layer='weapon'; d=nrm(d); F=frame(d,np.cross(A(*n),d)); P=lambda x,y,z=0:c+F@A(x,y,z)
    S.cone(P(-8,0),P(7,0),1.35,1.45,K_.LEA); S.ell(P(-10,0),F,(2.6,2.6,2.0),GOLD); S.chain([P(8.2,-9.5),P(7.2,-4),P(7.6,0),P(7.2,4),P(8.2,9.5)],[1.7,1.3,1.8,1.3,1.7],GOLD,.4)
    S.plate(P(8,0),F,[(0,-3.0),(L*.86,-2.5),(L,0),(L*.86,2.5),(0,3.0)],.55,.4,K_.BL)
    for z in(1.9,-1.9): S.ell(P(7.6,0,z),F,(2.3,2.3,1.2),AMB); S.ell(P(7.6,0,z*1.45),F,(.8,1.6,.7),IRON)
    for x in(12.5,39.5) if flag else (): S.box(P(x,0),F,(.8,3.2,.9),.3,GOLD)
    if flag==1:
        n_=9; m=7; G=np.zeros((n_,m,3)); wd=A(*wind); st=trail(P(26,0),n_-1,4.4,wd*1.2+A(-1e-3,0,0),1.5,ph,1.0)
        for i in range(m):
            t=i/(m-1); q0=P(12.5+27*t,0); G[0,i]=q0
            for k in range(1,n_): s_=st[k-1]; e=1 if k<n_-2 else (1.0-.75*(1-abs(t-.5)*2)); G[k,i]=G[k-1,i]+s_*e+F[:,2]*.8*math.sin(k*1.1+t*2.0+ph)
        G[...,1]=np.maximum(G[...,1],1.2); S.cloth(G,.5,K_.FLAG,.4)
    elif flag==2:
        for k in range(7): x=13+4*k; S.cone(P(x,-2.6,1.0),P(x+3.4,2.6,1.0),2.1,2.1,K_.TAB if k%2 else K_.FLAG2,.4); S.cone(P(x+3.4,2.6,-1),P(x+4,-2.6,-1),2.1,2.1,K_.TAB if k%2 else K_.FLAG2,.4)
    S.layer=l0
def standard(p):
    B=K_.B; S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind']); M=K_
    for s in(1,-1):
        F,P=leg_(S,j,s,q,M.MAIL,M.PL,M.SOLE,GOLD,r=(5.4,4.4,3.8),bh=16.5,br=(4.5,3.4),k=1.04); hip,kn=j.hipj[s],j.kn[s]; d=nrm(kn-hip); f=nrm(j.toe[s]); S.cone(hip+d*7+f*1.0,kn-d*3+f*1.0,5.2,4.6,M.PL,.8); K=frame(f,nrm(hip-kn)); S.ell(kn+f*1.8,K,(4.0,4.6,4.2),M.PL,.5); S.cone(kn+f*4.6,kn+f*7.4,1.4,.4,GOLD,.6)
        for k in(0,1): S.cone(P(3.2+3.2*k,-.2-.9*k,3.0),P(3.2+3.2*k,-.2-.9*k,-3.0),1.1,1.1,M.PL)
    H=26.6; torso_(S,j,B,M.MAIL,w=8.2,d=6.0,waist=.74); g=S.grp(); S.ell(C(.6,20.4,0),j.Rc,(6.4,7.4,8.4),M.PL,1.6,g); S.ell(C(.6,12.6,0),j.Rc,(5.4,5.0,6.2),M.PL,1.6,g); S.cone(C(6.8,22,0),C(6.0,12,0),.6,.6,GOLD,1.0)
    S.cone(C(.4,26,0),C(1.0,33.5,0),3.0,2.8,M.SK); S.cone(C(.4,27.0,0),C(.7,30.0,0),4.4,4.0,M.PL); S.cone(C(.6,30,0),C(.7,30.6,0),4.3,4.2,GOLD)
    belt_(S,j,7.4,5.8,6.8,M.LEA,r=1.5,buckle=GOLD)
    for a,b,n,L in((-26,26,5,31),(56,170,7,26),(190,304,7,26)): cs=np.linspace(a,b,n); skirt(S,j,C(-.1,7.0,0),j.Rc,L,7,cs,M.TAB,rad=(6.0,7.2),flare=5.0,side=2.6,wind=wd*.8,fold=.9,nf=5.0,margin=1.4,legr=(6.0,5.6,5.0))
    for s in(1,-1):
        arm_(S,j,s,q,M.MAIL,M.PL,M.PL,GOLD,r=(4.2,3.7,3.6,2.9),end=10.6,cw=1.6); S.ell(j.el[s],frame(nrm(j.wr[s]-j.el[s]),A(.1,1,.1)),(3.6,3.7,3.7),M.PL,.5)
        for k,(r_,y) in enumerate(((6.0,1.6),(5.3,-2.4))): S.ell(j.sh[s]+j.Rc@A(0,y,(1.2+.7*k)*s),j.Rc@rx(-24*s),(r_,3.6,r_*.92),M.PL,.4)
        S.chain([j.sh[s]+j.Rc@A(4.6,3.0,-1.6*s),j.sh[s]+j.Rc@A(0,5.6,-1.0*s),j.sh[s]+j.Rc@A(-4.6,3.0,-1.6*s)],[.7,.9,.7],GOLD,.3)
        S.ell(j.wr[s]+j.ad[s]*.8,frame(j.ad[s],A(.1,1,.2)),(3.2,2.9,3.0),M.PL,1)
    # head: strong jaw, hair in tight rows drawn up to a high knot, gold band and a scar through one brow
    c,R=j.hc,j.Rh; P,g=skull_(S,c,R,M.FC,M.SK,jaw=(4.7,4.9,3.9),jx=1.8,nose=.8,sz=(6.2,7.1,5.5)); h=S.grp(); S.ell(P(-2.2,1.6,0),R,(6.1,6.6,5.8),M.H,1.0,h)
    for z in(-4.6,-2.8,-.95,.95,2.8,4.6): S.chain([P(4.6-abs(z)*.35,5.0-abs(z)*.1,z*.95),P(1.2,8.2-abs(z)*.34,z*1.05),P(-4.0,8.6-abs(z)*.3,z*.9),P(-6.4,8.2,z*.45)],[.7,1.15,1.15,.9],M.H,.25,h)
    for s in(1,-1): S.chain([P(1.8,2.4,5.2*s),P(-2.6,2.4,5.8*s),P(-6.6,5.8,3.0*s)],[.9,1.3,1.0],M.H,.3,h); S.ell(P(-.4,-4.4,5.7*s),R,(.9,.9,.9),GOLD); S.chain([P(5.6,4.4,2.6*s),P(3.4,4.0,5.0*s),P(-.8,3.2,6.1*s)],[.75,.75,.7],GOLD,.2)
    S.cone(P(6.1,4.5,-2.6),P(6.1,4.5,2.6),.8,.8,GOLD,.3); S.ell(P(-7.2,10.6,0),R,(4.6,4.4,4.4),M.H,.6); ring_(S,P(-6.4,8.0,0),R@A(-.3,1,0),3.0,.9,GOLD)
    if q['wpn']: w,d,n,fl=q['wpn']; bsword(S,plan(w,j) if w!='two' else (held(j,1)+held(j,-1))/2,A(*d),A(*n),wd,q['ph'],fl); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
standard.face=Face(eye=(188,136,48),lash=(16,8,12),white=(250,244,232),brow=(20,12,16),mouth=(112,44,44),shade=(112,64,44),x=6.4,z=2.9,y=.4,my=-5.2)
standard.ready=dict(yaw=44,pel=(-2,45,0),lean=0,twist=14,hyaw=-10,fR=(-20,6.6,8),fL=(17,6.6,-6),tR=34,tL=-4,hR=(-12,70,20),hL=(-9,58,20),eR=(-1,-.5,.5),eL=(.6,-1,.7),wind=(-9,1,0),brow='flat',eyes='open',mouth='shut',wpn=('two',(-.30,.95,.02),(.1,.0,1),1))
# ================= 6. the Harvester
class H_: pass
H_.B=Bones(l1=20.6,l2=20.0,hip=4.7,sh=(-.4,24.6,9.2),u=14.6,f=14.0,head=(1.4,37.4,0),stand=46.6)
H_.SK=Mat('5c3222 965c3c c88c5a eab684 fbdcb0',bias=.06); H_.FC=Mat('7a4a30 ab7248 d09a66 eabf8a f8dcb0',bias=.20,gain=.8); H_.H=Mat('5a3a18 94662a cc9c44 f0cc78 fff0b4',bias=.05)
H_.HAT=Mat('5c3c1c 966a2e cc9c46 efca72 fff0b0',bias=-.12); H_.HATU=Mat('3a2416 5e4020 8a6430',bias=.05); H_.SMOCK=Mat('10101c 20223a 363a58 565c7e 8a90ac',bias=.05); H_.LIN=Mat('241c24 40323a 64505a',bias=.06); H_.SMOCK.lin=H_.LIN
H_.RED=Mat('5a0c18 9c1a24 dc3a2c fa7450 ffb48a',bias=.08); H_.PANT=Mat('40382e 665a48 928266 bcac8a',bias=.02); H_.BOOT=Mat('1c110e 382219 5e3e2b 8a6246',bias=.04); H_.SOLE=Mat('0e0a0a 1f1614 30231e'); H_.STRAW=Mat('7a5a22 b48c3c e2c066 fbe8a0',bias=.08); H_.WOOD=Mat('38241a 684630 9c6e48 cc9e6c',bias=.06)
def phat(l,loc,n,info):
    r=np.hypot(loc[:,0],loc[:,2]); a=np.arctan2(loc[:,2],loc[:,0]); return l+.09*np.sign(np.sin(r*2.6))*np.sign(np.sin(a*18))-.05*(r>15.6)
H_.HAT.pat=phat
def pst(l,loc,n,info): return l-.16*((loc[:,0]*.9%1)<.3) if info is None else l
H_.STRAW.pat=pst
def psm(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((np.abs(w-.86)<.03)|(np.abs(w-.93)<.012),H_.RED)])
H_.SMOCK.pat=psm
def scythe(S,c,d,b,L1=26,L2=50,k=1.0):
    """c: the front grip's place on the pole, d: along the pole to the blade, b: the way the blade points"""
    l0=S.layer; S.layer='weapon'; d=nrm(d); F=frame(d,A(*b)); P=lambda x,y,z=0:c+F@A(x,y,z)
    X=[-L1,-L1*.5,0,L2*.5,L2]; Y=[-2.4,-.6,0,-1.0,1.6]; S.chain([P(x,y) for x,y in zip(X,Y)],[1.45,1.5,1.55,1.6,1.7],H_.WOOD,.5); S.cone(P(L2-5,.9),P(L2+.6,1.7),2.4,2.6,IRON)
    for x in(-15,2): S.chain([P(x,0),P(x,3.4,0),P(x+1.6,5.0,0)],[1.2,1.0,1.2],H_.WOOD,.3)
    t=np.linspace(0,1,9); mx=46*k*t; my=-14*k*t**2.1+2.5*np.sin(t*math.pi); w=7.4*k*(1-t**2.2)+.25; back=[(y+w_*.42,x) for x,y,w_ in zip(mx,my,w)]; edge=[(y-w_*.58,x) for x,y,w_ in zip(mx,my,w)]
    S.plate(P(L2-1.5,1.5),F,edge+back[::-1],.45,.35,BLADE); S.chain([P(L2-1.5+y,1.5+x,0) for (y,x) in back[:-1]],[.9,.95,.95,.9,.85,.8,.7,.5],IRON,.1)
    for z in(1.8,-1.8): S.ell(P(L2-1.2,1.6,z),F,(3.0,2.4,1.4),AMB); S.ell(P(L2-1.2,1.6,z*1.5),F,(.9,1.7,.7),IRON)
    r=P(L2-7,0); 
    for z in(1,-1): strip(S,r+F@A(0,0,1.4*z),trail(r,4,2.9,A(-6,0,0),1.0,z,.8),A(0,.9,.3),H_.RED)
    S.layer=l0
def harvester(p):
    B=H_.B; S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind']); M=H_
    for s in(1,-1):
        leg_(S,j,s,q,M.PANT,M.BOOT,M.SOLE,None,r=(5.4,4.8,4.0),bh=12.5,br=(4.0,3.2),k=1.06); d=nrm(j.kn[s]-j.an[s])
        for k in range(3): ring_(S,j.an[s]+d*(8.6+2.2*k),d,3.7,1.15,M.STRAW)
        S.ell(j.kn[s]+j.toe[s]*3.4,frame(j.toe[s],A(0,1,0)),(1.6,3.0,2.6),M.RED if s<0 else M.SMOCK)
    torso_(S,j,B,M.SMOCK,w=7.6,d=5.6,waist=.84); S.cone(C(.2,25,0),C(1.0,31.4,0),3.0,2.8,M.SK)
    cs=np.linspace(12,348,19); skirt(S,j,C(-.1,7.6,0),j.Rc,21,6,cs,M.SMOCK,rad=(5.6,6.8),flare=5.0,side=2.4,wind=wd*.6,fold=1.3,nf=7.0,margin=1.1,legr=(5.4,5.0,4.4))
    belt_(S,j,7.8,5.8,6.6,M.STRAW,r=1.5); S.chain([C(6.6,7.6,-2.4),C(7.2,3.6,-3.4),C(6.8,-.6,-3.0)],[1.0,.9,1.2],M.STRAW,.3); S.cone(W(-1.6,2.4,7.0),W(-5.2,-4.0,8.6),1.7,1.4,M.WOOD)
    for s in(1,-1): arm_(S,j,s,q,M.SMOCK,M.SK,M.SK,M.PANT,r=(4.3,4.0,3.1,2.5),end=9.4,cw=2.4)
    # poppy scarf, long end behind
    S.chain([C(-3.0,28.6,2.8),C(.6,28.4,4.6),C(4.6,26.0,2.6),C(5.0,25.4,-1.6),C(.8,28.0,-4.6),C(-3.2,28.6,-2.4),C(-3.6,28.8,.4)],[2.0,2.1,2.2,2.1,2.1,2.0,2.0],M.RED,.9); S.ell(C(5.8,24.4,.8),j.Rc,(2.0,2.4,2.2),M.RED,.6)
    for z,n in((1.6,9),(-1.8,6)): strip(S,C(-3.8,28.2,z),trail(C(-3.8,28.2,z),n,3.9,wd*1.25+j.Rc@A(-2.0,0,0),1.5,q['ph']+z,.9),nrm(j.Rc[:,2]+A(0,.7,0))*2.5,M.RED)
    # head: straw-pale hair, wide hat pulled low, a stalk in the corner of the mouth
    c,R=j.hc,j.Rh; P,g=skull_(S,c,R,M.FC,M.SK,jaw=(4.6,4.8,3.8),jx=1.8,nose=1.0); h=S.grp(); S.ell(P(-2.2,.8,0),R,(6.3,6.6,6.0),M.H,1.0,h)
    for z in(-4.4,-2.2,0,2.2,4.4): S.chain([P(-6.6,2.0,z*.9),P(-8.4,-3.0,z),P(-8.8-abs(z)*.1,-7.6+abs(z)*.3,z*1.15)],[1.9,1.7,.4],M.H,.8,h)
    for s in(1,-1): S.chain([P(3.4,3.8,4.8*s),P(3.2,-1.4,5.8*s),P(3.8,-5.0,5.6*s)],[1.3,1.1,.3],M.H,.5,h); S.chain([P(-.8,2,5.8*s),P(-2.4,-4.0,6.0*s),P(-2.0,-8.0,5.8*s)],[1.7,1.5,.4],M.H,.7,h); S.chain([P(5.8,3.6,1.8*s),P(6.8,1.8,2.2*s)],[1.1,.35],M.H,.4,h)
    if not q.get('nohat'):
        HR=R@rz(q.get('hat',-9)); o=P(-.6,4.6,0); G=lambda *v_:o+HR@A(*v_); g=S.grp(); S.ell(G(0,0,0),HR,(17.6,1.5,16.6),M.HAT,1.0,g); S.ell(G(-.4,3.0,0),HR,(7.4,6.0,7.0),M.HAT,2.0,g)
        S.chain([G(7.0*math.cos(a),2.6,6.8*math.sin(a)) for a in np.linspace(0,2*math.pi,13)],[1.05]*13,M.RED,.3)
        for k in range(3): e=G(-3.0+1.6*k,3.2,7.0); S.cone(e,e+HR@A(-3+1.5*k,7.5-k,1.6),.55,.45,M.STRAW); S.ell(e+HR@A(-3.2+1.5*k,8.6-k,1.8),HR,(1.1,2.0,1.1),M.STRAW)
    if q.get('stalk',1): S.cone(P(6.4,-5.6,1.4),P(12.0,-4.0,3.6),.42,.38,M.STRAW); S.ell(P(13.0,-3.6,4.0),R@rz(20),(1.9,.95,.95),M.STRAW)
    if q['wpn']: w,d,b=q['wpn']; scythe(S,plan(w,j),A(*d),A(*b)); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
harvester.face=Face(eye=(62,108,72),lash=(48,28,20),white=(250,244,226),brow=(130,88,36),mouth=(126,64,42),shade=(180,118,76),x=6.4,z=2.8,y=-.2,my=-5.4)
harvester.ready=dict(yaw=44,pel=(-3,42,0),lean=9,twist=-8,hyaw=6,fR=(-18,6.6,8),fL=(14,6.6,-6),tR=30,tL=-4,hR=(-7,60,18),hL=(13,44,9),eR=(-1,-.2,.6),eL=(.2,-.6,-1),wind=(-6,.5,0),eyes='half',brow='flat',mouth='small',wpn=('L',(.72,-.62,-.12),(.70,.70,.0)))
SIX=[('The Tailor',tailor),('The Anchor',anchorwoman),('The Falconer',falconer),('The Fan Dancer',fandancer),('The Standard',standard),('The Harvester',harvester)]
