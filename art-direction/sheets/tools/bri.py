from human import *
"""Briska Mudd, 22. Bottle green climbing coat with a hood, harness, a heavy coil of rope at the right hip, wrapped shins, soft boots, ochre headscarf over dark curls. Daggers: Pell (copper, curved) in the right hand, Mell (silver, straight) in the left."""
SKINB=Mat('2e1518 54291f 7f452e a96642 cf8c5c',bias=.08); FACEB=Mat('432019 6d3826 965536 bd774c dc9f6e',bias=.30,gain=.72)
HAIR=Mat('100a0f 21141a 38222a 57363a 7d5250',bias=.06,gain=.8); SCARF=Mat('5a2f12 8e5417 c08224 e3ae42 f7d47c',bias=.05); GREEN=Mat('091a18 10302a 1a4a3c 2b6850 4b8d6c',bias=.05); GREEN2=Mat('071412 0d2521 163b31 235442',bias=.02); LIN=Mat('4a2a18 7c4a26 a66c38 c98f55')
SHIRT=Mat('6a584c a08c76 cdb99a ecdcbc',bias=.08); PANT=Mat('17151c 26242e 3a3743 544f5a 726b70',bias=.05); WRAP0=Mat('5b4b42 8b7863 b8a486 dbcaa8',bias=.06); WRAP1=Mat('40342f 685748 8e7b62 ab987a'); BOOT=Mat('1c110e 38231a 5a3a27 805739 a87b52',bias=.03); SOLE=Mat('120c0c 211715 34261f'); LEATH=Mat('1c100c 3b2217 613c25 8b5c38',bias=.02)
SHEATH=Mat('1a0f12 341c20 522c2c 74423a'); ROPE=Mat('3c2b18 7d6240 b89a6c dcc597 f6e9c6',bias=.08,pat=lambda l,loc,n,info:l+.12*np.sin(np.arctan2(loc[:,1],loc[:,0])*13)); BRASS=Mat('3a2412 6e4818 a67626 d5a53a f6d777',gloss=.25,bias=.05); STEEL=Mat('4b4a56 7f7e89 b1afb4 dcdad8 ffffff',gloss=.45,bias=.12); COPPER=Mat('48190f 7d3218 b4552a e08a4e ffc890',gloss=.3,bias=.05); AMBER=Mat('8f2a0c c8480e ee6f16 ff9a2e ffd676',bias=.1,gloss=.2); GEM2=Mat('7a5210 b58420 e6bb44 fbe28a fffbd8',bias=.1,gloss=.2)
def pw(l,loc,n,info): k=(loc[:,1]+loc[:,2]*.35)%2.7; return (l,[(k<1.0,WRAP1)])
WRAP0.pat=pw
def ptorso(l,loc,n,info):
    f,u,r=loc[:,0],loc[:,1],loc[:,2]; a=np.abs(r); fr=f>0; w=1.2+.32*np.clip(u+2,0,12)
    return (l,[(fr&(a<w),SHIRT),(fr&(np.abs(a-w-.35)<.45),LIN)])
TORSO=Mat('091a18 10302a 1a4a3c 2b6850 4b8d6c',bias=.05,pat=ptorso)
def ptail(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l+.09*np.sin(u*15+w*2),[(w>.90,LIN)])
TAIL=Mat('091a18 10302a 1a4a3c 2b6850 4b8d6c',bias=.05,pat=ptail)
CURVE=[(-.9,0),(1.5,0),(2.6,4.0),(2.5,8.0),(1.0,12.2),(-1.6,15.6),(-1.2,11.0),(-.9,6.0)]; STRAIGHT=[(-1.5,0),(1.5,0),(1.5,9.5),(0,14.8),(-1.5,9.5)]
def dagger(S,g,d,face,which):
    """held at the middle of the grip; d toward the point"""
    d=nrm(d); R=frame(face,d); m=COPPER if which=='pell' else STEEL; c=AMBER if which=='pell' else GEM2
    S.cone(g-d*2.6,g+d*2.4,1.0,1.0,LEATH); S.ell(g-d*3.4,R,(1.5,1.5,1.5),m); S.box(g+d*2.9,R,(3.1,.8,1.1),.4,m)
    for s in(1,-1): S.ell(g+d*3.2+R[:,2]*s*.9,R,(1.5,1.5,1.0),c)
    S.plate(g+d*4.0,R,CURVE if which=='pell' else STRAIGHT,.35,.35,STEEL)
def curls():
    r=np.random.default_rng(11); P=[]
    for el,n in((62,6),(34,10),(6,11),(-20,9),(-40,6)):
        for k in range(n):
            az=-125+250*(k+.5)/n if el<50 else 360*k/n; e,a=math.radians(el+r.uniform(-6,6)),math.radians(az+r.uniform(-6,6)); q=A(-math.cos(e)*math.cos(a),math.sin(e),math.cos(e)*math.sin(a)); P.append((q*A(7.2,6.6,7.4)+A(-1.6,.6,0),r.uniform(2.1,2.9)))
    return P
CU=curls()
class Briska(Spec):
    name='Briska'; colour=(34,92,70); k=.945; cell=(168,152); foot=(76,16); facem=FACEB; skin=SKINB
    hipw=4.4; shw=7.4; neck=.6; chest=(5.3,6.9,6.9); ua=11.8; fa=11.6; thigh=17.4; shin=16.6; eye=(196,140,48); brow=(28,14,18); lip=(120,34,40); lash=True
    def head(s,S,c,R,sway,q):
        P=basehead(S,c,R,s.facem,jaw=(4.6,4.3,4.2),r=(6.6,7.0,5.9)); h=S.grp(); S.ell(P((-2.0,1.6,0)),R,(6.9,6.8,6.7),HAIR,1.2,h); sw=A(-sway*.5,0,0)
        for q_,w in CU: S.ell(P(q_)+sw*(.3+.1*abs(q_[1])),R,(w,w*.92,w),HAIR,.35)
        for z,y,x,w in((3.4,4.4,5.2,1.9),(5.4,2.2,4.0,2.1),(6.3,-1.2,2.6,2.0),(-3.6,4.6,5.0,1.9),(-5.6,2.4,3.8,2.1),(-6.3,-1.0,2.6,2.0),(1.2,5.4,5.6,1.7),(6.2,-4.4,1.2,1.7),(-6.2,-4.4,1.2,1.7)): S.ell(P((x,y,z))+sw*.2,R,(w,w,w),HAIR,.35)
        # headscarf, knotted behind with two loose ends
        G=R@rz(4); o=P((-1.6,4.5,0)); S.add(5,[*o,*G[:,0],*G[:,2],7.9,1.5,1.0],o,10,SCARF)
        k=P((-9.6,3.4,0)); S.ell(k,R,(1.9,1.8,2.2),SCARF); w=A(*q['wind'])
        for z in(1.6,-1.4): e=k-R[:,0]*3.6+A(0,-7.5*(1-.5*min(1,np.linalg.norm(w)/18)),0)+w*.42+R[:,2]*z*1.6; S.chain([k,(k+e)/2+A(0,1.0,0)-R[:,0]*1.0,e],[1.2,1.6,1.0],SCARF,.4)
        S.ring(P((-.2,-4.6,6.3)),R,1.25,.4,BRASS)
    def leg(s,S,hip,ank,pole,toe,pitch,side):
        kn,ank=ik(hip,ank,s.thigh,s.shin,pole); d=kn-ank; g=S.grp(); S.cone(hip,kn,5.2,3.9,PANT,2.1,g,1); S.cone(kn,ank+d*.62,3.9,4.1,PANT,2.1,g,2); S.cone(ank+d*.64,ank+d*.18,3.5,2.9,WRAP0,.5)
        S.ell(kn+nrm(toe)*1.8,frame(nrm(toe),d),(2.4,3.0,2.9),LEATH,.4)
        f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda q:ank+F@np.asarray(q,float); b=S.grp()
        S.cone(ank+d*.24,ank,3.4,3.0,BOOT,1,b); S.cone(P((-1.0,-2.2,0)),P((4.4,-3.2,0)),3.2,2.9,BOOT,1.4,b); S.cone(P((4.4,-3.2,0)),P((7.4,-3.8,0)),2.9,2.1,BOOT,1,b); S.box(P((2.8,-5.5,0)),F,(6.2,.6,2.5),.5,SOLE)
    def trunk(s,S,C,Rc,W,Rp,q):
        g=S.grp(); S.ell(W((0,.8,0)),Rp,(5.4,5.2,7.0),PANT,2,g)
        g=S.grp(); S.ell(C((0,18.2,0)),Rc,s.chest,TORSO,3,g); S.ell(C((-.2,9.4,0)),Rc,(4.6,6.6,5.4),TORSO,3,g); S.cone(C((.1,23.6,0)),C((.8,28.0,0)),2.8,2.6,SKINB)
        # hood lying on the shoulders
        h=S.grp(); S.chain([C((3.4,24.0,4.2)),C((.2,26.0,5.6)),C((-4.6,25.6,3.6)),C((-5.8,24.2,0)),C((-4.6,25.6,-3.6)),C((.2,26.0,-5.6)),C((3.4,24.0,-4.2))],[1.1,1.8,2.5,3.0,2.5,1.8,1.1],GREEN2,.8,h)
        # harness
        S.chain([C((3.9,24.0,5.2)),C((5.9,17.0,1.4)),C((5.0,9.0,-3.6))],[.9,.9,.9],LEATH); S.ring(C((6.4,16.2,1.0)),Rc@ry(90),1.5,.5,BRASS); S.chain([C((-3.6,24.6,5.2)),C((-6.2,16.0,0)),C((-4.6,8.0,-4.4))],[.9,.9,.9],LEATH)
    def lower(s,S,q,o,Rb,Rp,wd,W):
        tails(S,q,o,Rb,Rp,wd*.8,TAIL,a0=64,a1=172,L0=13,tip=[.55,.75,.95,1.0,1.0,.95,.85],n=6,rf=5.4,rs=6.8,fl=2.6,fs=2.0,wave=.8)
        S.add(5,[*o,*Rb[:,0],*Rb[:,2],6.5,1.2,.88],o,9,LEATH); S.box(o+Rb@A(5.9,0,0),Rb,(.7,1.4,1.6),.4,BRASS); S.box(o+Rb@A(2.6,-2.8,-6.6),Rb,(2.3,2.6,1.4),.7,LEATH)
        w=A(*q['wind'])*.10
        for k in range(4): S.ring(o+Rb@A(1.2-k*.35,-6.8-k*.35,9.4+k*.7)+w*(k+1)*.4,frame(Rb@A(1,.0,.10-.05*k),Rb@A(0,1,.14)),4.6+(k%2)*.75,.95,ROPE,1.0)
        S.cone(o+Rb@A(1.2,-.2,8.8),o+Rb@A(1.2,-3.2,10.8),1.9,1.9,LEATH); S.chain([o+Rb@A(-2.6,-9.8,12.0),o+Rb@A(-3.4,-16.5,11.6)+w*3],[.95,.85],ROPE)
    def arm(s,S,sh,el,w,a,side,Rc,op,q):
        g=S.grp(); S.ell(sh,Rc,(3.2,3.3,3.1),GREEN,2,g); S.cone(sh,el,2.9,2.8,GREEN,2,g); S.cone(el+a*.4,el+a*2.4,3.1,3.2,LIN); S.cone(el+a*1.5,w-a*1.6,2.3,1.8,SKINB,.8); S.cone(w-a*5.0,w-a*1.6,2.3,2.15,WRAP0,.4)
        openhand(S,w,a,A(0,1,.01),SKINB) if op else fist(S,w,a,LEATH,2.2)
    def weapon(s,S,q,dR,dL):
        for h,d,n in(('wR',dR,'pell'),('wL',dL,'mell')):
            if d is not None:
                d=nrm(A(*d)); dagger(S,q[h],d,nrm(np.cross(A(0,0,1),d)+A(.001,0,0))*(1 if h=='wR' else -1),n)
    def onback(s,S,C,Rc,q):
        for z,n in((2.6,'pell'),(-2.6,'mell')):
            g,d=C((-7.0,7.0,z*1.7)),nrm(Rc@A(-.1,-.55,-z*.28)); m,c=(COPPER,AMBER) if n=='pell' else (STEEL,GEM2)
            S.cone(g-d*3.0,g+d*2.0,1.05,1.0,LEATH); S.ell(g-d*3.6,np.eye(3),(1.5,1.5,1.5),m); S.cone(g+d*2.2,g+d*3.4,2.2,2.2,m); S.ell(g+d*2.8-Rc[:,0]*1.6,np.eye(3),(1.2,1.2,1.2),c); S.cone(g+d*3.6,g+d*14,2.0,1.2,SHEATH); S.cone(g+d*13.6,g+d*15.2,1.4,.8,m)
def look(sp,P,out,cols=4,z=2):
    F=[shot(sp,p) for p in P]; W,H=sp.cell; n=-(-len(P)//cols); g=Image.new('RGBA',(W*cols,H*n),(123,137,146,255))
    for i,f in enumerate(F): f=Image.fromarray(f); g.paste(f,((i%cols)*W,(i//cols)*H),f)
    g.resize((g.width*z,g.height*z),0).save(out)
if __name__=='__main__':
    from poses import *
    rd=dict(yaw=42,hyaw=10,lean=24,twist=14,pel=(-4,29,0),fR=(-19,6,6),fL=(13,6,-5),hR=(-16,40,15),hL=(16,46,4),eR=(-.7,.3,.5),eL=(.3,-.9,.2),wpn=((-.8,.35,.2),(.75,.62,0)),face='grin',wind=(-7,1,0))
    lg=dict(yaw=30,hyaw=10,lean=38,twist=-20,pel=(6,26,0),fR=(-28,8,6),fL=(24,6,-4),pR=-35,hR=(36,42,8),hL=(-2,38,-14),eR=(.2,-.6,.8),eL=(-.6,.3,-.5),wpn=((.95,-.2,.1),(-.7,-.6,-.2)),face='angry',wind=(-22,8,0))
    look(Briska(),[rd,lg]+[turn(t(face='grin' if y==90 else 'shut'),y) for y in(90,45,0,-45,-90)],'scratch/w/s3/out/bri_look.png',z=2); F=[Image.fromarray(shot(Briska(),p)) for p in(rd,t(face='grin'),turn(t(),12))]; g=Image.new('RGBA',(330,125),(123,137,146,255))
    for i,f in enumerate(F): c=f.crop((20,25,130,150)); g.paste(c,(i*110,0),c)
    g.resize((1650,625),0).save('scratch/w/s3/out/bri_big.png')
