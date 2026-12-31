"""Caz's second set of clothes, "salvage crew": a short jacket cut from old sailcloth over a dark blue jersey, a rope harness, sea boots with folded tops,
and a red and cream signal flag knotted at the hip (the flag that tells ships they are running into danger). Head, body, axe and all poses are the first ones."""
from caz_acts import *; import caz as C1
SAIL=Mat('4a3428 86684a bd9a6c e2c794 f8ead0',bias=.03); JERS=Mat('131828 1f2a42 30405f 47597a',bias=.03); RED=Mat('4a1420 7f2024 b8342c de5a44'); KNEE2=Mat('222c40 3a4c68 56708e 7890a8'); NAVY=Mat('141a26 222c40 35435a 4c5c73 66768a',bias=.02)
FOLD=Mat('4a3428 86684a c4a478 ecd8b0 fff4da',bias=.06); FLAG=Mat('5a1620 8f2426 c23a30 e2604a',bias=.05); CREAM=Mat('7a5c48 b4957a e0c8a4 fbeed2',bias=.08); STITCH=Mat('4a3428 6d5038 94724e')
def ptor(l,loc,n,info):
    f,u,r=loc[:,0],loc[:,1],loc[:,2]; w=2.0+.34*np.clip(7-u,0,9)*.55; fr=(f>0)&(np.abs(r)<w); neck=fr&(u>6.4)&(np.abs(r)<2.3)
    bk=f<-1.2; st=(u>-1.2)&(u<3.0)&bk; ed=((np.abs(u+1.5)<.35)|(np.abs(u-3.3)<.35))&bk; return (l+np.where(fr,0,.05*np.sin(r*2.1+u*.7)),[(st,RED),(ed,STITCH),(fr,JERS),(neck,SKIN)])
TOR2=Mat('4a3428 86684a bd9a6c e2c794 f8ead0',pat=ptor,bias=.03)
def pflag(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l+.09*np.sin(u*12+w*3),[(np.abs(w-.50)<.15,CREAM)])
FLAG.pat=pflag
def ppant2(l,loc,n,info):
    if info is None: return l
    return (l+np.sin(loc[:,0]*11+loc[:,2]*1.1)*.09,[((info==1)&(np.abs(loc[:,2]-.55)<1.9)&(np.abs(loc[:,0]-.68)<.16),KNEE2)])
NAVY.pat=ppant2
class Caz2(Caz):
    name='Caz, second clothes'; colour=(150,46,38)
    def leg(s,S,hip,ank,pole,toe,pitch,side):
        kn,ank=ik(hip,ank,18.2,17.2,pole); g=S.grp(); d=ank-kn
        S.cone(hip,kn,5.8,4.9,NAVY,2.2,g,1); S.cone(kn,kn+d*.34,4.9,4.6,NAVY,2,g,2)
        boot(S,kn,ank,toe,pitch,BOOT,CAP,SOLE,None,top=.62)
        S.cone(kn+d*.36,kn+d*.52,5.3,4.8,FOLD,.8)                                   # folded boot top
        q=ank-d*.14; S.cone(q-nrm(d)*.6,q+nrm(d)*.6,4.4,4.4,ROPE)                    # rope round the ankle
    def trunk(s,S,C,Rc,W,Rp,q):
        g=S.grp(); S.ell(W((0,1.0,0)),Rp,(5.6,5.4,7.2),NAVY,2,g)
        g=S.grp(); S.ell(C((0,18.4,0)),Rc,(6.4,7.9,9.0),TOR2,3,g); S.ell(C((-.1,9.4,0)),Rc,(5.9,6.6,7.0),TOR2,3,g)
        S.cone(C((0,24,0)),C((.8,28.6,0)),3.0,2.8,SKIN)
        # high collar, open at the throat
        for t in(1,-1): S.chain([C((-5.0,27.6,0)),C((-3.8,28.6,3.6*t)),C((.4,28.2,5.6*t)),C((4.0,25.4,4.4*t)),C((5.8,21.6,2.9*t))],[1.9,2.1,2.0,1.6,.9],SAIL,.6)
        for t in(1,-1): S.chain([C((5.9,20.6,2.6*t)),C((6.2,14.5,3.2*t)),C((5.6,6.4,4.0*t))],[.8,.8,.8],SAIL,.5)
        # rope harness over one shoulder, with an iron ring on the back
        S.chain([C((4.8,24.4,-6.2)),C((7.2,17.0,-1.6)),C((6.6,9.4,3.8)),C((2.4,4.4,7.0))],[1.0]*4,STRAP,.3); S.chain([C((-3.2,25.0,-6.6)),C((-7.0,17.2,-1.0)),C((-5.6,8.4,4.0)),C((-1.6,4.4,7.0))],[1.0]*4,STRAP,.3)
        S.ring(C((-7.4,16.6,-.6)),frame(Rc@A(0,1,0),Rc@A(1,0,0)),1.9,.6,STEEL)
    def lower(s,S,q,o,Rb,Rp,wd,W):
        tails(S,q,o+Rb@A(0,1.5,0),Rb,Rp,wd*.35,SAIL,a0=38,a1=178,L0=7.5,tip=[1]*7,fl=1.8,fs=1.0,rf=6.4,rs=8.0,r=.75,wave=.5)
        S.add(5,[*o,*Rb[:,0],*Rb[:,2],7.4,1.35,.86],o,9.4,STRAP); S.box(o+Rb@A(6.7,0,0),Rb,(.8,1.7,1.9),.4,BRASS)
        S.ell(o+Rb@A(-1.6,-1.2,8.6),Rb,(2.0,1.7,1.7),FLAG)                           # knot
        tails(S,q,o+Rb@A(0,-1.2,.8),Rb,Rp,wd,FLAG,a0=84,a1=150,L0=26,tip=[1,.97,1,.96,1,.97,1],side=(1,),fl=6.0,fs=3.4,rs=8.4,stiff=.5)
        S.box(o+Rb@A(1.2,-3.0,-7.8),Rb,(2.6,2.7,1.4),.7,STRAP); S.box(o+Rb@A(1.4,-1.7,-8.6),Rb,(2.7,1.2,1.1),.5,BOOT); S.ell(o+Rb@A(1.6,-2.4,-9.7),Rb,(.6,.6,.5),BRASS)
    def arm(s,S,sh,el,w,a,side,Rc,op,q):
        g=S.grp(); S.ell(sh,Rc,(4.3,4.4,4.1),SAIL,2,g); S.cone(sh,el,3.9,3.5,SAIL,2,g); m=SKIN if side>0 else GLOVE
        S.cone(el-a*.2,el+a*2.6,3.75,3.6,RED,.6)                                      # rolled red cuff
        S.cone(el+a*2.4,w-a*1.6,2.7,2.2,SKIN)
        if side>0: S.cone(w-a*5.6,w-a*2.0,2.65,2.3,BAND0,.5)
        else: S.cone(w-a*5.0,w-a*1.6,2.9,2.7,GLOVE); S.cone(w-a*5.6,w-a*4.8,3.2,3.2,BRASS)
        openhand(S,w,a,A(0,1,.01),m) if op else fist(S,w,a,m)
if __name__=='__main__':
    import sys,sheet; import caz_styles as Y; sp=Caz2(); nb=len(BATTLE); O='scratch/w/s3/out/caz_c2_'
    J={'1':(ROWS,[('Caz, second clothes, in battle',range(nb)),('Caz, second clothes, in town',range(nb,len(ROWS)))]),'2':(Y.STYLE2,[('Caz, second clothes, style 2: trusting',range(len(Y.STYLE2)))]),'3':(Y.STYLE3,[('Caz, second clothes, style 3: together',range(len(Y.STYLE3)))])}
    k=sys.argv[1]; R,G=J[k]; sheet.make(sp,R,O+k,'Caz clothes 2',groups=G)
