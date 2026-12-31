from human import *
"""Severine Valcroft, 19. Navy survey uniform, half cape on the left shoulder, tall boots, white gloves, a very long tight braid with a gold tip. Spear: Dame Ottoline."""
HAIR=Mat('0a0b14 121523 1d2136 2c3451 4f5c86',bias=.05,gain=.52,pat=lambda l,loc,n,info:l+.13*np.sin(loc[:,2]*2.6+loc[:,0]*.5)+.30*np.exp(-((loc[:,1]-4.2+.1*loc[:,2]**2*.4)/.8)**2)*(loc[:,0]>-6)); NAVY=Mat('0b0c19 12152a 1b1f3f 283055 3e4a7c',bias=.05); GOLD=Mat('3a2412 6e4818 a67626 d5a53a f6d777',bias=.08,gloss=.2); LINING=Mat('3a2412 6b4a1e 97702e b98f42')
CREAM=Mat('6e5344 a5866a d2b48e ecd8b4 fff3d8',bias=.12); GLOVE=Mat('6d6672 a39da2 d3ced0 f3f0ec ffffff',bias=.16); BOOT=Mat('0a0b18 12152b 1c213e 2e375c 62719e',gloss=.35); PLATE=Mat('3f3c48 6c6873 9b97a0 c9c5c6 f2eeea',gloss=.35,bias=.08); BELT=Mat('26150f 45291a 6d4528 94663c')
SHAFT=Mat('26130e 47271a 6d3f27 935d39',bias=.04); SILVER=Mat('4b4a56 7f7e89 b1afb4 dcdad8 ffffff',gloss=.45,bias=.1); AMBER=Mat('8f2a0c c8480e ee6f16 ff9a2e ffd676',bias=.05,gloss=.15,gain=.9); COLLAR=Mat('6d6672 a39da2 dcd7d2 fbf7ee',bias=.12)
def jacket(off):
    def f(l,loc,n,info):
        f_,u,r=loc[:,0],loc[:,1]+off,loc[:,2]; a=np.abs(r); fr=f_>0
        return (l,[(fr&(np.abs(a-(4.4+.10*(u-12)))<.42)&(u>5),GOLD),(fr&(np.abs(a-2.2)<.72)&(((u+1.0)%4.4)<1.45)&(u>5)&(u<24),GOLD)])
    return Mat('0b0c19 12152a 1b1f3f 283055 3e4a7c',bias=.05,pat=jacketpat(f))
def jacketpat(f): return f
CHEST=jacket(18.2); WAIST=jacket(9.0)
def trim(edge,m=GOLD,base=0):
    def f(l,loc,n,info):
        if info is None: return l
        u,w=loc[:,0],loc[:,1]; return (l+.10*np.sin(u*14+w*2)*(w>.12),[(w>edge,m)])
    return f
def pcape(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l+.16*np.sin(u*17+w*2),[((w>.91)|(u<.07),GOLD)])
SKIRT=Mat('0b0c19 12152a 1b1f3f 283055 3e4a7c',bias=.05,pat=trim(.86)); CAPE=Mat('0b0c19 14172e 202549 303a66 4a5890',bias=.08,pat=pcape)
def prib(l,loc,n,info):
    if info is None: return l
    w=loc[:,1]; return (l,[(((w*3.1+loc[:,0]*.5)%1.0)<.42,CREAM)])
RIB=Mat('1f2c4e 34487a 5470a8 86a2cf',bias=.08,pat=prib)
LEAF=[(0,-2.4),(2.3,-1.0),(3.5,3.2),(2.8,8.0),(1.4,13.6),(0,18.5),(-1.4,13.6),(-2.8,8.0),(-3.5,3.2),(-2.3,-1.0)]
def pleaf(l,loc,n,info): return (l+.20*(loc[:,0]<0)-.10,[(np.abs(loc[:,0])<.42,PLATE)])
BLADE=Mat('4b4a56 7f7e89 b1afb4 dcdad8 ffffff',gloss=.4,bias=.12,pat=pleaf)
def spear(S,g,d,side,back=13,L=66,wind=(0,0,0)):
    """g: the rear hand; d: toward the head; side: the blade's flat width"""
    d=nrm(d); R=frame(side,d); X,Y,Z=R[:,0],R[:,1],R[:,2]; bot=g-d*back; top=bot+d*L
    S.cone(bot,top,1.05,1.05,SHAFT); S.cone(bot-d*2.6,bot,.7,1.7,GOLD); S.cone(bot,bot+d*1.8,1.75,1.5,GOLD)
    for a in(-9,-4.2): S.cone(top+d*a,top+d*(a+1.5),1.9,1.9,GOLD)
    S.cone(top-d*3,top+d*7,1.45,1.6,GOLD); S.ring(top+d*2,np.array([X,Y,Z]).T if 0 else R,3.7,.8,GOLD)
    for s in(1,-1): S.ell(top+d*2+Z*s*1.2,R,(3.1,3.1,2.6),AMBER)
    S.plate(top+d*8.4,R,LEAF,.45,.4,BLADE)
    w=A(*wind)
    for i,(L0,ph) in enumerate(((19,.0),(14.5,1.4))):
        n=6; G=np.zeros((n,3,3)); r0=top-d*3.4
        for k in range(n):
            t=k/(n-1); c=r0+A(0,-L0*t*(1-.35*min(1,np.linalg.norm(w)/16)*t),0)+w*t**1.3*.75+A(1,0,.6)*(1.5*math.sin(t*5+ph)*t+(i*2.6-1.0)*t)
            for j in range(3): G[k,j]=c+(A(1,0,.55)*(j-1)*1.75)+A(0,(-1.6 if (k==n-1 and j!=1) else 0),0)
        S.cloth(G,.4,RIB,.2)
    return top
def sboot(S,kn,ank,toe,pitch):
    d=kn-ank; b=S.grp(); S.cone(ank+d*.80,ank+d*.42,3.75,3.35,BOOT,1,b); S.cone(ank+d*.42,ank,3.35,2.5,BOOT,1,b)
    f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda q:ank+F@np.asarray(q,float)
    S.cone(P((-.6,-1.6,0)),P((4.6,-3.4,0)),2.9,2.5,BOOT,1.4,b); S.cone(P((4.6,-3.5,0)),P((8.6,-4.3,0)),2.4,1.5,BOOT,1.0,b)
    S.box(P((-2.0,-4.6,0)),F,(1.3,1.6,1.7),.4,SOLE); S.box(P((5.2,-5.6,0)),F,(3.6,.5,1.9),.4,SOLE)
SOLE=Mat('08080f 11121e 1c1e30')
class Severine(Spec):
    name='Severine'; facem=Mat('7a3a34 b8705a e0a07a f6c69e ffe2c2',bias=.30,gain=.75);  colour=(48,62,118); k=1.0; cell=(196,152); foot=(84,16)
    hipw=4.3; shw=7.5; neck=1.6; chest=(5.2,7.0,6.8); ua=12.2; fa=12.0; thigh=18.6; shin=18.0; eye=(52,78,128); brow=(26,26,44); lip=(150,62,60); lash=True
    def head(s,S,c,R,sway,q):
        P=basehead(S,c,R,s.facem,ear=False,jaw=(4.5,4.3,4.1),r=(6.6,7.0,5.9)); h=S.grp()
        S.ell(P((-1.9,2.5,0)),R,(7.1,6.8,6.5),HAIR,1.2,h)
        S.ell(P((-4.4,-1.6,0)),R,(4.6,5.6,5.9),HAIR,1.6,h)
        # centre part: smooth wings swept back over the ears, two loose locks at the cheeks
        for z in(1,-1):
            S.chain([P((5.0,6.6,.7*z)),P((5.0,4.8,3.8*z)),P((2.4,2.2,6.2*z)),P((-3.6,-2.2,5.2*z))],[1.4,1.6,1.7,1.6],HAIR,.6)
            S.chain([P((5.0,5.8,3.4*z)),P((4.4,1.4,6.6*z)),P((3.6,-7.6,6.8*z))+A(-sway*.6,0,0)],[1.0,.9,.3],HAIR,.3)
        # the braid
        w=A(*q['wind']); L=getattr(s,'braid',54)*(1 if q['pel'][1]>24 else .8); r0=P((-7.6,-3.6,0)); bk=-R[:,0]*A(1,0,1); bk=nrm(bk); n=16; pts=[]
        body=q['C']((-9.4,6,0)); f=min(1.0,np.linalg.norm(w)/20)
        for i in range(n+1):
            t=i/n; p=r0+bk*(3.0*math.sin(min(t*3,1.57))+3.2*t+min(17,abs(w[0])*2.2)*t**.8)+A(0,-L*t*(1-.62*f*t**.6),0)+w*t**1.25*1.15*(1+.5*f)
            lean=q['C']((-8.6,max(0,24-L*t*.9),0)); 
            if t<.62 and np.dot(p-lean,bk)<0: p=p+bk*(-np.dot(p-lean,bk))
            p[1]=max(p[1],2.2); pts.append(p)
        g=S.grp()
        for i in range(n):
            a,b=pts[i],pts[i+1]; m=(a+b)/2; d=nrm(b-a); sd=nrm(np.cross(d,A(.3,.2,1))); r=2.75-.05*i
            S.ell(m+sd*(.95 if i%2 else -.95),frame(d+sd*(.55 if i%2 else -.55),sd),(2.5,r*.72,r*.80),HAIR,.25,None if i%1 else g+0)
        d=nrm(pts[-1]-pts[-2]); e=pts[-1]; S.cone(e-d*1.6,e-d*.2,2.0,2.0,GOLD); S.cone(e+d*.6,e+d*5.6,2.1,.35,GOLD)
    def leg(s,S,hip,ank,pole,toe,pitch,side):
        kn,ank=ik(hip,ank,s.thigh,s.shin,pole); g=S.grp(); S.cone(hip,kn,5.1,3.7,CREAM,2,g); S.cone(kn,ank+(kn-ank)*.6,3.7,3.5,CREAM,2,g)
        sboot(S,kn,ank,toe,pitch); d=kn-ank; f=nrm(toe-nrm(d)*np.dot(toe,nrm(d)))
        S.cone(ank+d*.80,ank+d*.74,3.9,3.7,BELT); S.plate(ank+d*.80+f*3.4,frame(np.cross(nrm(d),f),nrm(d)),[(0,-9.5),(2.0,-3.0),(2.9,3.2),(1.6,5.6),(0,6.4),(-1.6,5.6),(-2.9,3.2),(-2.0,-3.0)],.55,.55,PLATE)
        t=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-t*t[1]) if abs(t[1])<.98 else -nrm(toe)
    def trunk(s,S,C,Rc,W,Rp,q):
        g=S.grp(); S.ell(W((0,.6,0)),Rp,(5.4,5.2,6.9),CREAM,2,g)
        g=S.grp(); S.ell(C((0,18.2,0)),Rc,s.chest,CHEST,3,g); S.ell(C((-.2,9.0,0)),Rc,(4.4,7.0,5.1),WAIST,3,g)
        S.cone(C((.1,23.6,0)),C((.7,27.2,0)),3.3,3.1,NAVY); S.cone(C((.7,27.3,0)),C((.9,28.5,0)),3.2,3.1,COLLAR); S.cone(C((3.2,24.6,0)),C((3.9,26.0,0)),1.0,1.2,COLLAR)
        for z in(1,-1): S.ell(C((0,24.4,7.0*z)),Rc,(3.0,1.0,2.6),GOLD if z<0 else NAVY)
        # half cape: from the breastbone round the left shoulder to the spine
        w=A(*q['wind']); n,m=8,9; G=np.zeros((n,m,3)); f=min(1.2,np.linalg.norm(w)/16); y0=-(q['yaw']+q['twist'])
        for j,an in enumerate(np.linspace(28,205,m)):
            a=math.radians(an); out=Rc@A(math.cos(a),0,-math.sin(a)*1.0); root=C((-.4+5.6*math.cos(a),25.4-1.2*abs(math.cos(a)),-4.8-6.6*math.sin(a))); L0=25+3.5*(an/205)+(1.5 if j%2 else -.5)
            for i in range(n):
                t=i/(n-1); p=root+out*(5.6*t**.7+3.5*t*(q['flare']-1))+A(0,-L0*t*(1-.55*min(1,f)*t),0)+w*t**1.35*(.95 if an>90 else .28)+Rc[:,2]*(-2.5*t)+out*math.sin(j*2.4)*1.1*t; p[1]=max(p[1],1); G[i,j]=p
        S.cloth(G,.5,CAPE,.35)
        S.ell(C((4.2,22.6,-5.4)),Rc,(1.9,1.9,1.9),GOLD)
    def lower(s,S,q,o,Rb,Rp,wd,W):
        tails(S,q,o+Rb@A(0,-.6,0),Rb,Rp,wd*.45,SKIRT,a0=14,a1=172,L0=8.5,tip=[1.0,.96,1.0,.95,1.0,.96,1.0],n=5,rf=5.3,rs=6.6,fl=2.6,fs=1.4,wave=.4)
        S.add(5,[*o,*Rb[:,0],*Rb[:,2],6.2,1.15,.90],o,9,BELT); S.box(o+Rb@A(5.8,0,0),Rb,(.7,1.5,1.7),.4,GOLD); S.chain([o+Rb@A(6.3,-1.6,.4),o+Rb@A(7.0,-5.8,.9)],[1.1,1.7],GOLD)
        for z,sz in((-5.6,1),(5.8,.86)): S.box(o+Rb@A(2.4,-3.0,z*1.18),Rb,(2.4*sz,2.7*sz,1.4),.7,BELT); S.box(o+Rb@A(2.4,-1.8,z*1.30),Rb,(2.6*sz,1.2,1.4),.5,Mat('3a2318 60402a 8d623c b48650'))
    def arm(s,S,sh,el,w,a,side,Rc,op,q):
        g=S.grp(); S.ell(sh,Rc,(3.2,3.4,3.1),NAVY,2,g); S.cone(sh,el,2.8,2.4,NAVY,2,g); S.cone(el,w-a*3.4,2.4,2.5,NAVY,1.6,g); S.cone(w-a*4.0,w-a*3.5,2.75,2.8,GOLD); S.cone(w-a*3.2,w-a*1.2,2.3,2.2,GLOVE)
        openhand(S,w,a,A(0,1,.01),GLOVE) if op else fist(S,w,a,GLOVE,2.35)
    def weapon(s,S,q,gp,d,side,back=13): spear(S,q['w'+gp] if isinstance(gp,str) else A(*gp),A(*d),A(*side),back,wind=A(*q['wind']))
    def onback(s,S,C,Rc,q): spear(S,C((-8.0,8,2.5)),Rc@A(-.05,.93,-.36),Rc@A(0,.36,.93),back=27,wind=A(*q['wind']))
if __name__=='__main__':
    sp=Severine(); from poses import *; P=[]
    rd=dict(yaw=42,hyaw=16,lean=2,twist=-4,pel=(-1,33.5,0),fR=(-19,6,6),fL=(18,6,-5),hR=(-19,40,13),hL=(16,42,9),eR=(-.7,.3,.2),eL=(.3,-.8,.4),wpn=((-19,40,13),(1,.06,-.11),(0,1,0)),face='shut',wind=(-7,1,0))
    lg=dict(yaw=30,hyaw=12,lean=20,twist=-10,pel=(4,27,0),fR=(-34,7,6),fL=(26,6,-4),pR=-25,hR=(-2,54,8),hL=(33,57,3),eR=(-.8,.2,.5),eL=(.2,-.8,.2),wpn=((-2,54,8),(1,.08,-.13),(0,1,0)),face='angry',wind=(-26,8,0))
    fr=t(hR=(-16,43,8),eR=(-1,-.2,0),wpn=((-16,43,8),(.02,1,0),(1,0,0),32))
    P=[rd,lg,fr]+[turn(t(),y) for y in(90,45,0,-45,-90)]
    F=[shot(sp,p) for p in P]; W=sp.cell[0]; g=Image.new('RGBA',(W*4,152*2),(123,137,146,255))
    for i,f in enumerate(F): f=Image.fromarray(f); g.paste(f,((i%4)*W,(i//4)*152),f)
    g.resize((g.width*2,g.height*2),0).crop((0,90,g.width*2,g.height*2)).save('scratch/w/s3/out/sev_look.png'); Image.fromarray(np.hstack([F[0],F[2]])).crop((20,30,300,152)).resize((1400,610),0).save('scratch/w/s3/out/sev_big.png')
