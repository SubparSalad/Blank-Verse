"""Prince Evariste of Solanterre and Dagmara the hammer. A slim, grown young man, far too well dressed, holding something far too heavy."""
from figs import *
B=Bones(l1=18.8,l2=18.0,hip=4.4,sh=(-.2,22.8,9.0),u=12.8,f=12.4,head=(1.2,34.6,0),stand=42.6)
SKIN=Mat('55291f 8b5034 bb7c4d dba570 f2cd9c',bias=.05); FACEM=Mat('7d4630 ad7049 d09a66 ebbf8c f7d9ad',bias=.26,gain=.8)
HAIR=Mat('150e14 271a20 41292a 5f3f36 86604a',bias=.06); HAIRD=Mat('150e14 271a20 38242a',bias=0)
WHITE=Mat('4f4d6d 7f7f9f b3b4c8 dcdbe2 f4f1ec fffef8',bias=.10); GOLD=Mat('4a2710 7f4d17 b27d22 dcaa3a f6d468 fff1b0',gloss=.3,gain=.85,bias=.03); AZ=Mat('173c63 24639a 3f92c4 78c2dd b8e6ec',bias=.05); WHITE.lin=AZ
CREAM=Mat('6b5648 9c826a c8ad8b e6d0ac f7e9cc',bias=.08); BOOT=Mat('1f1214 3b2220 5c362b 82523a b07c55',bias=.02,gloss=.12); SOLE=Mat('120c0f 22171a 34252a'); SHIRT=Mat('77748c b9b7c6 e9e6ea fffdf7',bias=.12)
AZ.bias=.12; GILT=Mat('7f4d17 b27d22 dcaa3a f6d468 fff1b0',bias=.2)
STONE=Mat('262a3a 40475b 636d83 8f9aad bcc6cf e6ecec',bias=.02); STONED=Mat('20232f 363c4d 525a6e'); WOOD=Mat('26161a 4a2a24 70432f 9a6642 c08f60'); AMBER=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.2,gloss=.3); GRIP=Mat('1d2f4d 2c4c78 44709f',bias=.05); GEM=Mat('1a5a8c 38a0cf a8ecf6',bias=.2,gloss=.4)
GLASS=Mat('5a1a3a 9c2f52 d8607c f8b6b8',bias=.15,gloss=.4); CORK=Mat('7a5230 a87a4a cfa56c'); LEATH=Mat('2a1610 4b2918 6f4125 936038 b3834f'); PAPER=Mat('8d7a69 bba98f e4d7b8 fbf4dd fffdf2',bias=.2); MIRR=Mat('6f9ab5 a9d3e2 e4f8fb ffffff',bias=.15)
def pcoat(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((w>.93)|(u<.05)|(u>.95),GOLD)])
WHITE.pat=pcoat
def pcape(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[((w>.90)|(u<.035)|(u>.965),GOLD)])
CAPE=Mat('4f4d6d 7f7f9f b3b4c8 dcdbe2 f4f1ec fffef8',bias=.08); CAPE.lin=AZ; CAPE.pat=pcape
def pstone(l,loc,n,info): return l+.05*np.sign(np.sin(loc[:,0]*1.9+1.3)*np.sin(loc[:,1]*2.3)*np.sin(loc[:,2]*2.1+.6))
STONE.pat=pstone
CURLS=[(5.0,5.6,-2.6,2.5),(5.7,5.2,1.6,2.7),(3.6,8.0,-.4,2.9),(4.6,3.6,5.0,2.3),(4.4,3.8,-5.2,2.2),(1.2,8.6,3.4,2.9),(1.0,8.8,-3.6,2.9),(-1.8,10.0,.2,3.1),(1.6,5.6,6.6,2.6),(1.4,5.6,-6.8,2.6),(-2.4,7.8,5.4,3.0),(-2.6,7.8,-5.4,3.0),(-5.4,8.2,1.8,3.1),(-5.6,7.6,-2.6,3.0),(-1.4,3.6,7.4,2.6),(-1.6,3.6,-7.4,2.6),(-5.8,4.6,5.2,3.0),(-6.0,4.6,-5.2,3.0),(-8.2,5.0,0.4,3.1),(-3.6,.2,6.8,2.5),(-3.8,.2,-6.8,2.5),(-7.6,1.0,3.4,3.0),(-7.8,1.0,-3.0,3.0),(-5.4,-3.2,4.8,2.4),(-5.6,-3.2,-4.6,2.4),(-7.0,-3.6,0.2,2.6)]
def head(S,c,R,q):
    P=lambda *v_:c+R@A(*v_); g=S.grp()
    S.ell(c,R,(6.4,7.0,5.8),FACEM,2,g); S.ell(P(2.0,-4.4,0),R,(4.6,4.4,4.0),FACEM,2.5,g); S.cone(P(6.2,-.6,0),P(7.7,-2.3,0),.5,.95,FACEM,.8,g)
    for s in(1,-1): S.ell(P(-.4,-1.4,5.8*s),R,(1.6,2.2,1.0),SKIN)
    S.ell(P(-.2,-3.9,6.4),R,(.9,.9,.9),GOLD)
    S.ell(P(-2.6,2.0,0),R,(6.4,6.6,6.4),HAIRD)
    for x,y,z,r in CURLS: S.ell(P(x,y,z),R,(r,r,r),HAIR,.5)
    for s in(1,-1): S.chain([P(1.8,2.4,5.9*s),P(2.2,-1.2,5.9*s)],[1.2,.5],HAIR,.4)
    # a circlet, never quite straight
    Q=R@rz(-7)@rx(9); S.ring(P(-1.4,5.2,0),Q@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,9.0,.75,GOLD,.97); f=P(-1.4,5.2,0)+Q@A(9.1,0,0); S.ell(f+Q@A(0,.7,0),Q,(.9,2.0,1.5),GOLD); S.ell(f+Q@A(.6,.8,0),Q,(.8,1.2,.9),GEM)
def leg(S,j,s,q):
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; g=S.grp(); S.cone(hip,kn,5.3,4.1,CREAM,2,g); d=nrm(kn-ank); b=S.grp()
    S.cone(kn+d*1.0,ank+d*8,4.5,4.0,BOOT,1.6,b); S.cone(ank+d*8,ank,4.0,3.0,BOOT,1.6,b); S.cone(kn+d*2.0,kn-d*.2,4.95,4.7,GOLD); pt=q['p'+('R' if s>0 else 'L')]
    f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,up); P=lambda *v_:ank+F@A(*v_)
    S.ell(P(1.6,-2.0,0),F,(5.4,3.6,3.2),BOOT,1.8,b); S.ell(P(6.0,-3.0,0),F,(4.4,2.7,3.0),BOOT,1.4,b); S.box(P(3.6,-5.2,0),F,(6.6,.8,3.0),.6,SOLE); S.box(P(-2.6,-4.6,0),F,(1.9,1.7,2.6),.5,SOLE)
    S.cone(P(1.0,1.2,3.1),P(1.0,1.2,-3.1),.8,.8,GOLD)
HL=48
def hammer(S,pom,d,face,back=0,L=HL):
    """Dagmara: a mason's mallet. pom: the hand, d toward the head, face: the way she strikes"""
    S.layer='weapon'; d=nrm(d); R=frame(face,-d); h=pom+d*(L-back); b=pom-d*back; P=lambda *v_:h+R@A(*v_)
    S.cone(b,h-d*5,1.55,1.75,WOOD); S.cone(b+d*2,b+d*17,1.95,1.95,GRIP); S.ell(b-d*.6,R,(2.3,2.0,2.3),GOLD); S.cone(b+d*17,b+d*18.4,2.2,2.2,GOLD)
    S.box(h,R,(9.6,6.2,6.0),1.0,STONE)
    for s in(1,-1): S.box(P(8.9*s,0,0),R,(1.9,7.0,6.8),.8,GOLD); S.box(P(10.6*s,0,0),R,(1.3,6.2,6.0),.7,STONE)
    S.box(P(0,0,0),R,(2.2,6.8,6.6),.6,GOLD)
    for s in(1,-1): S.ell(P(0,0,6.4*s),R,(2.6,2.6,1.6),AMBER); 
    S.cone(h-d*9.4,h-d*6.0,2.6,3.4,GOLD); S.layer='weapon'; return h-d*11.0,R
def bow(S,p,wind,ph=0):
    """the ribbon she insists on"""
    w=A(*wind); s=nrm(np.cross(w+A(0,-6,0),A(0,0,1)))*1.35
    for k,n in((0,5),(1,4)): strip(S,p,trail(p,n,3.0,w*.8,2.0,ph+k*2.4),s,AZ)
    S.ell(p,np.eye(3),(2.6,2.1,2.6),AZ)
    for a in(1,-1): S.ell(p+A(3.6*a,1.4,1.6),rz(24*a),(3.2,1.7,1.4),AZ)
def ham(head,pom,tR=1,tL=None,face=(1,0,0),**k):
    """hammer by where its head is and where the handle points; hands by distance from the pommel"""
    h=A(*head); d=nrm(h-A(*pom)); p=h-d*HL; o=dict(wpn=(tuple(p),tuple(d),tuple(face),0))
    if tR is not None: o['hR']=tuple(p+d*tR); o['gR']='fist'; o['aR']=None
    if tL is not None: o['hL']=tuple(p+d*tL); o['gL']='fist'; o['aL']=None
    o.update(k); return o
def bottle(hand='L',tip=0):
    def f(S,j):
        s=1 if hand=='R' else -1; c=j.wr[s]+j.ad[s]*1.8+A(0,1.6,0); u=nrm(A(0,1,0)*math.cos(math.radians(tip))-j.Rh[:,0]*math.sin(math.radians(tip))); S.layer='item'; S.ell(c,frame(j.Rc[:,0],u) if abs(u@j.Rc[:,0])<.9 else np.eye(3),(2.6,2.6,2.6),GLASS); S.cone(c+u*2,c+u*4.6,1.0,1.1,GLASS); S.layer='body'
    return f
def mirror_(hand='L'):
    def f(S,j):
        s=1 if hand=='R' else -1; c=j.wr[s]+j.ad[s]*1.5; u=nrm(j.ad[s]+A(0,.2,0)); S.layer='item'; S.cone(c,c+u*2.6,.8,.8,GOLD); n=nrm(j.hc-c); F=frame(u,n); S.ell(c+u*6.4,F,(4.0,.7,3.5),GILT); S.ell(c+u*6.4+F[:,1]*.5,F,(3.1,.6,2.6),MIRR); S.layer='body'
    return f
def build(p):
    S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind'])
    for s in(1,-1): leg(S,j,s,q)
    S.ell(W(0,.6,0),j.Rp,(5.4,5.0,6.4),CREAM,2)
    # fitted white coat, padded at the chest, nipped at the waist
    g=S.grp(); S.ell(C(-.2,17.6,0),j.Rc,(6.0,7.4,8.0),WHITE,3,g); S.ell(C(0,8.4,0),j.Rc,(5.0,7.0,6.0),WHITE,3,g); S.ell(C(-.2,3.4,0),j.Rc,(5.4,3.4,6.5),WHITE,2,g)
    S.cone(C(.2,23,0),C(1.0,28.4,0),3.1,2.9,SKIN); S.cone(C(.1,23.6,0),C(.8,27.4,0),4.0,3.9,WHITE); S.ring(C(.9,27.6,0),j.Rc@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,3.9,.75,GOLD); S.ell(C(4.4,24.4,0),j.Rc,(1.6,2.2,2.2),SHIRT); S.ell(C(5.4,24.2,0),j.Rc,(1.0,1.1,1.1),GEM)
    # far too many buttons
    for k in range(6):
        y=21.0-2.9*k; x=5.9-.012*(y-16.5)**2 if y>12 else 5.2; w=(3.9 if y>14 else 3.0+.06*y)
        for s in(1,-1): S.ell(C(x-.35,y,w*s),j.Rc,(.95,.95,.95),GOLD)
        if k<5: S.cone(C(x+.15,y,1.9),C(x+.15,y,-1.9),.42,.42,GOLD)
    # sash with loose ends on his left hip
    S.chain([C(5.4,4.6,3.6),C(6.0,4.0,-.5),C(4.6,3.0,-5.0),C(0,3.2,-7.2),C(-5.0,4.6,-4.0),C(-5.6,5.4,1.0),C(-3.0,5.6,6.2),C(2.4,5.4,6.4),C(5.4,4.6,3.6)],[1.9]*9,GOLD,.5)
    e=C(4.4,2.6,-5.6); sd=nrm(np.cross(wd+A(0,-6,.1),A(0,0,1)))*1.5
    for k in(0,1): strip(S,e,trail(e,4+k,3.0,wd*.5,.7,q['ph']+k),nrm(j.Rp[:,2]+j.Rp[:,0]*.4)*(1.5-.2*k)+0*sd,GOLD)
    # two tails behind
    o=C(-.4,4.2,0)
    for a,b in((104,177),(183,256)): cs=np.linspace(a,b,5); skirt(S,j,o,j.Rc,25,6,cs,WHITE,rad=(5.2,6.4),flare=5.5,side=2.0,wind=wd*.95,tip=1+.10*np.cos((cs-180)*math.pi/110),fold=.7,margin=.9,legr=(5.0,4.4,4.2))
    # arms: narrow sleeves, deep gold cuffs, buttons on those too; white gloves
    for s,k in((1,'R'),(-1,'L')):
        sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); g=S.grp(); S.ell(sh+j.Rc@A(0,-.4,-.8*s),j.Rc,(4.0,4.2,3.6),WHITE,2,g); S.cone(sh,el,3.5,2.9,WHITE,2,g); S.cone(el,w-a*4.4,2.9,2.7,WHITE,1.6,g)
        S.cone(w-a*6.4,w-a*3.6,3.3,3.7,WHITE); S.cone(w-a*6.6,w-a*6.0,3.5,3.5,GOLD); S.cone(w-a*3.6,w-a*3.1,3.9,3.9,GOLD); S.cone(w-a*3,w-a*1.2,2.1,2.1,SHIRT); hand(S,w,j.ad[s],SHIRT,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
        up=nrm(sh-el); t=sh+j.Rc@A(0,3.6,.6*s); S.ell(t,j.Rc@rx(16*s),(4.4,1.5,4.0),GOLD,.6)
        for m in range(7): z_=math.radians(-75+25*m); f=t+j.Rc@A(4.0*math.sin(z_),-.4,3.7*math.cos(z_)*s); S.cone(f,f+A(0,-2.8,0)+j.Rc@A(0,0,.7*s),.75,.6,GOLD)
    # the half cape: off the left shoulder and across the back
    cs=np.linspace(q.get('cape0',138),q.get('cape1',300),12); G,O=skirt(S,j,C(-1.2,24.0,-1.2),j.Rc,q.get('capeL',40),9,cs,CAPE,rad=(5.4,9.0),flare=9.5,side=2.5,wind=wd*1.25,tip=1+.05*np.sin(np.arange(12)*2.1)-.10*(np.arange(12)<3),fold=1.5,nf=3.1,margin=1.2,legr=(5.0,4.4,4.0),drag=1.05)
    S.chain([C(5.0,21.6,6.4),C(6.2,20.4,0),C(3.4,23.6,-6.6)],[.6,.6,.6],GOLD,.2); S.ell(C(3.6,23.8,-7.2),j.Rc,(1.8,1.8,1.8),GOLD); S.ell(C(4.6,24.0,-7.4),j.Rc,(1.2,1.2,1.2),GEM)
    S.chain([C(-4.6,24.4,6.4),C(-6.0,25.4,1.0),C(-4.6,25.2,-5.0),C(0,25.0,-9.6),C(3.4,23.6,-7.0)],[1.0,1.3,1.4,1.3,1.0],GOLD,.4)
    head(S,j.hc,j.Rh,q)
    if q['wpn'] is not None:
        gp,d,*r=q['wpn']; gp=j.wr[{'R':1,'L':-1}[gp]] if isinstance(gp,str) else A(*gp); f=A(*r[0]) if r else A(1,0,0); rp,_=hammer(S,gp,A(*d),f,r[1] if len(r)>1 else 0); bow(S,rp,wd,q['ph']); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
FACE=Face(eye=(58,104,84),lash=(30,16,22),white=(255,250,240),brow=(44,24,26),mouth=(122,48,42),shade=(196,136,92),z=2.9,y=.2,my=-4.7)
def shot(p,layers=False,**k): return shoot(build,FACE,p,layers,**k)
STAND=dict(yaw=90,lean=-1,hpitch=3,pel=(1,42.4,0),fR=(-5.5,6.2,3),fL=(7,6.2,-2),tR=20,tL=-26,eR=(-1,-.2,-.2),hL=(13,43,3),eL=(1,.1,-.8),gL='fist',wind=(0,0,0),mouth='smile',**ham((-19,6.6,9),(-13,54,9)))
