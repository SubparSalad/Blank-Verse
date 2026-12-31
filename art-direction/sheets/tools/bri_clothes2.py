from bri import *
"""Briska's second set of clothes, her fair-day best. Same body, head, headscarf and daggers as bri.py, so every pose is simply drawn again.
Open coral waistcoat with a gold edge and small winged shoulders, puffed cream sleeves to the elbow, her rope wound round the waist as a belt, a turquoise sash knotted on the right hip with two long tails, dark knee breeches, striped stockings, low buckled shoes."""
_M='3e1318 842a2d c84a43 ee7d62 ffbb9a'
CREAM=Mat('5d4a4c 947a70 c4ab93 e8d6b6 fff4da',bias=.04); PUFF=Mat('5d4a4c 947a70 c4ab93 e8d6b6 fff4da',bias=-.02,pat=lambda l,loc,n,info:l+.11*np.sin(loc[:,2]*2.5+loc[:,1]*.25)); GOLD=Mat('4a2a12 86561c c08a2c e9bf4e fdeb9c',bias=.12,gloss=.2)
FRONT=Mat('5d4a4c 947a70 c4ab93 e8d6b6 fff4da',bias=.16); CORAL=Mat(_M,bias=.05); CORAL2=Mat('2c0d14 5c1a20 92302e c05444',bias=.02);
BREE=Mat('150f10 2a2022 433536 60504f 827069',bias=.05)
STOCK=Mat('65504f 9c8374 cbb498 efdfc0',bias=.08); STRIPE=Mat('5c1a20 8a2c2c b8443e d66a56',bias=.06)
SHOE=Mat('180d0e 351a18 582a22 7e412c a5623f',bias=.03); SASHR=Mat('0a2a38 114c5c 187680 2f9c9c',bias=.05)
_S='0c3440 146270 1f949a 4cc4bc a8ecd8'
def pstock(l,loc,n,info): return (l,[((loc[:,1]+.4)%4.0<1.75,STRIPE)])
STOCK.pat=pstock
def pvest(l,loc,n,info):
    """info: height of this part above the hip, so the front edge runs straight through both halves of the trunk"""
    f,u,r=loc[:,0],loc[:,1]+(info or 0),loc[:,2]; a=np.abs(r); fr=f>0; w=np.clip(1.25+.21*(u-9),1.25,9)
    return (l+np.where(fr,0,.06*np.sin(r*1.5)),[(fr&(a<w),FRONT),(fr&(np.abs(a-w-.5)<.5),GOLD)])
VEST=Mat(_M,bias=.05,pat=pvest)
def psash(l,loc,n,info):
    """bands near the ends, then a fringe"""
    if info is None: return (l+.10*np.sin(loc[:,1]*2.2),[])
    u,w=loc[:,0],loc[:,1]; return (l+.10*np.sin(u*9+w*2),[((w>.66)&(w<.74),SASHR),((w>.80)&(w<.88),SASHR),((w>.93)&(np.sin(u*32)>-.2),CREAM)])
SASH=Mat(_S,bias=.04,pat=psash); KNOT=Mat(_S,bias=.06)
def phem(l,loc,n,info):
    if info is None: return l
    return (l+.10*np.sin(loc[:,0]*19+loc[:,1]*1.5),[(loc[:,1]>.86,GOLD)])
HEM=Mat(_M,bias=.03,pat=phem)
def prope(l,loc,n,info): return l+.12*np.sin(np.arctan2(loc[:,1],loc[:,0])*17+loc[:,2]*2.2)
ROPEB=Mat('3c2b18 7d6240 b89a6c dcc597 f6e9c6',bias=.10,pat=prope)
class BriskaFair(Briska):
    name='Briska'; colour=(158,50,46)
    def leg(s,S,hip,ank,pole,toe,pitch,side):
        kn,ank=ik(hip,ank,s.thigh,s.shin,pole); d=kn-ank; g=S.grp(); S.cone(hip,kn,5.4,4.9,BREE,2.1,g); S.cone(kn,ank+d*.79,4.9,4.2,BREE,2.1,g)
        S.cone(ank+d*.735,ank+d*.70,4.0,3.9,CORAL2); S.cone(ank+d*.68,ank+d*.08,3.25,2.55,STOCK,.4)
        f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda q:ank+F@np.asarray(q,float); b=S.grp()
        S.cone(P((-1.4,-1.4,0)),P((4.2,-3.0,0)),3.1,2.9,SHOE,1.4,b); S.cone(P((4.2,-3.0,0)),P((8.0,-3.6,0)),2.9,1.9,SHOE,1,b); S.box(P((2.9,-5.4,0)),F,(6.4,.7,2.5),.5,SOLE)
        S.box(P((3.0,.1,0)),F@rz(-18),(1.5,.7,1.7),.4,GOLD)
    def trunk(s,S,C,Rc,W,Rp,q):
        g=S.grp(); S.ell(W((0,.8,0)),Rp,(5.4,5.2,7.0),BREE,2,g)
        g=S.grp(); S.ell(C((0,18.2,0)),Rc,s.chest,VEST,3,g,18.2); S.ell(C((-.2,9.4,0)),Rc,(4.6,6.6,5.4),VEST,3,g,9.4); S.cone(C((.1,23.6,0)),C((.8,28.0,0)),2.8,2.6,SKINB)
        # open shirt collar over the waistcoat, and a coin on a cord
        for z in(1,-1): S.chain([C((-3.6,25.4,2.4*z)),C((.4,25.6,4.4*z)),C((4.6,23.2,3.3*z)),C((5.7,20.6,1.9*z))],[1.2,1.6,1.5,.7],CREAM,.6)
        S.ell(C((6.3,20.4,0)),Rc,(.9,1.35,1.35),GOLD)
    def lower(s,S,q,o,Rb,Rp,wd,W):
        # flared skirt of the waistcoat, sash, two turns of rope
        tails(S,q,o+Rb@A(0,.6,0),Rb,Rp,wd*.55,HEM,a0=40,a1=177,L0=10.2,tip=[1.12,.95,.82,.8,.9,1.0,1.1],n=5,rf=5.8,rs=7.2,fl=2.6,fs=2.4,wave=.5)
        Rs=Rp@rz(-q['lean']*.78); os_=o*.25+q['C']((0,4.7,0))*.75   # the sash and rope lean with the back
        S.ell(os_,Rs,(5.7,2.6,6.8),KNOT,.5)
        for k_ in range(2): S.ring(os_+Rs@A(0,.95-k_*1.9,0),frame(Rs@A(1,0,.06*(k_-.5)),Rs@A(0,0,1)),6.45,.92,ROPEB,.86)
        w=A(*q['wind']); k=o+Rb@A(-2.2,-1.6,7.2)
        tails(S,q,o+Rb@A(-1.4,-1.8,1.4),Rb,Rp,w*1.15,SASH,a0=94,a1=126,L0=29,tip=[.98,1,1.02,1.04,1.04,1.02,1.0],n=9,side=(1,),rf=4.6,rs=6.2,fl=4.0,fs=2.2,wave=.35)
        tails(S,q,o+Rb@A(-1.8,-1.8,1.0),Rb,Rp,w*.95,SASH,a0=132,a1=164,L0=22,tip=[1.0,1,1.02,1.04,1.04,1.02,1.0],n=8,side=(1,),rf=5.0,rs=6.4,fl=5.4,fs=2.2,wave=.35)
        S.ell(k,Rb,(2.5,2.2,1.7),KNOT,.5); S.ell(k+Rb@A(-2.6,1.3,.2),Rb@rz(28),(2.3,1.5,1.1),KNOT); S.ell(k+Rb@A(2.5,1.0,.1),Rb@rz(-24),(2.2,1.4,1.1),KNOT)
        S.box(os_+Rs@A(5.9,-.2,-1.0),Rs,(.8,1.9,1.6),.5,GOLD)
    def arm(s,S,sh,el,w,a,side,Rc,op,q):
        wd=A(*q['wind'])*.05; u=nrm(el-sh); sag=A(0,-.6,0)+wd; L=np.linalg.norm(el-sh); g=S.grp()
        S.cone(sh+u*4.0,sh+u*L*.80+sag*.6,3.4,4.1,PUFF,2,g); S.cone(sh+u*L*.80+sag*.6,el+a*1.4+sag*.3,4.1,3.1,PUFF,2,g)
        S.cone(el+a*1.9,el+a*3.1,3.0,2.8,CORAL); S.cone(el+a*1.5,w-a*1.6,2.35,1.8,SKINB,.8)
        S.cone(w-a*3.1,w-a*2.6,2.15,2.15,GOLD)
        # winged shoulder of the waistcoat, a gold edge under it
        h=S.grp(); S.ell(sh,Rc,(3.4,3.5,3.3),CORAL,2,h); S.cone(sh,sh+u*6.2,3.45,4.0,CORAL,2,h); S.cone(sh+u*6.4,sh+u*6.8,4.1,4.15,GOLD)
        openhand(S,w,a,A(0,1,.01),SKINB) if op else fist(S,w,a,SKINB,2.2)
