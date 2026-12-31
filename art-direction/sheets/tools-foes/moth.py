"""Lamp Moth: brass clockwork with enamel wings, built to light lamps on tall poles. It still tries."""
from pal import *
def pwing(back=False):
    def p(l,q,n):
        # wing frame: u along the wing 0..1, v back 0..1 are baked into the point grid through q (own frame: x back/front, y up, z out)
        r=l*.9+.12; z=np.abs(q[:,2]); x=q[:,0]; cx,cz_,R=((3.5,20.5,6.0) if not back else (-13,14.5,4.0)); d=np.hypot(x-cx,z-cz_); rib=groove(np.arctan2(z-1,x+(2 if not back else 8)),np.linspace(.35,2.9,7),.028); edge=(np.hypot(x+(0 if not back else 3),z)>(28 if not back else 22))
        return r-.10*rib,[(edge,TIPB),(rib&(d>R)&~edge,EDK),(d<R,SPOT),(d<R*.62,DARK),(d<R*.3,AMB_)]
    return p
BR2=BRASS.w(bias=.05); SPOT=Mat('5a1c10 963218 cc5a24 ee8c3c',bias=.1); EN=Mat('6a5e5c 9c9086 cabda6 ebe0c6 fffaea',bias=.24,gloss=.15); VERD=Mat('1a2a26 2a463c 44705e 6ea088')
EDK=Mat('8a7a66 b09e84 cfbf9f'); TIPB=Mat('3a1a14 6a2c1c 99482a c0683a',bias=.1)
W1,W2=EN.w(pwing()),EN.w(pwing(True)); FUZZ=fur('5a3a18 8a6024 b88a38 dcb458 f6dc90',.12,bias=.05)
P0=dict(y=50,pitch=0,roll=0,dx=0,up=30,up2=None,lag=0,sweep=0,ant=0,legs=0,lamp=1.,eye=1,hp=0,ab=0,open=0)
def moth(p,W1=W1,W2=W2,FUZZ=FUZZ,LP=LAMP,torch=False):
    q=dict(P0); q.update(p); n=N(); S=n.S; B=n.at((q['dx'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); on=q['lamp']; LM=LP if on>.25 else Mat('3a2a24 5a4438 7c6450 a08870')
    # thorax: brass drum with a collar of brass wool
    g=S.grp(); B.ell((0,0,0),(7.4,6.6,6.4),BRASS,1.5,g); B.ring((1.5,0,0),(1,.05,0),6.2,.8,EN,1,x=(0,1,0))
    for i in range(12): a=i*math.pi/6; d=A(.55,math.cos(a),math.sin(a)); B.cone(A(4.6,0,0)+d*A(0,3.4,3.4),A(5.2,0,0)+d*A(2,6.4,6.2),2.2,.7,FUZZ,.3)
    # abdomen: a glass lamp in brass hoops
    ab=B.at((-6,-1,0),rz(18+q['ab'])); pts=[(0,0,0),(-6,-1.4,0),(-12,-1.8,0),(-17.5,-.6,0)]; ab.chain(pts,[4.6,5.4,4.4,2.2],LM,1.2)
    for (x,y,_),r in zip(spline(pts,5)[1:5],(5.5,5.6,5.0,3.8)): ab.ring((x,y,0),(1,.1,0),r,.62,BRASS,1,x=(0,1,0))
    ab.cone((-17.5,-.6,0),(-21.5,.6,0),2.2,.7,BRASS)
    if on>.25: ab.glow((-9,-2,0),26,.85*on,(255,176,70))
    # head
    h=B.at((9.5,1.2,0),rz(q['hp'])); h.ell((0,0,0),(4.6,4.4,4.4),EN,.6)
    for z in(1,-1):
        h.cone((1.4,.8,2.9*z),(2.6,1.0,4.3*z),2.6,2.4,BRASS); h.ell((2.9,1.1,4.6*z),(2.0,2.4,1.7),LM if q['eye'] else DARK)
        t=q['ant']; an=[(1.5,3.6,1.6*z),(5,9.5+t*2,3.8*z),(11,12.5+t*4,6.4*z)]; P=spline(an,6); h.chain(P,[.8]*7,BRASS,.3)
        for i in range(1,7): d=nrm(P[i]-P[i-1]); u=np.cross(d,A(0,0,1)*z); [h.cone(P[i],P[i]+u*s*(3.6-abs(i-3)*.7)+d*1.2,.6,.35,FUZZ) for s in(1,-1)]
    h.curve([(4,-1.4,0),(7.5,-3.4,0),(7.2,-6.4,0),(4.8,-6.2,0)],.9,.6,COPPER,7)
    # wings: enamel sheets on brass spars
    for z in(-1,1):
        up=q['up'] if (z>0 or q['up2'] is None) else q['up2']
        for back,a in((True,up*.8-q['lag']),(False,up)):
            Rm=ry(-q['sweep']*z*(1 if not back else .5))@(rx(-a) if z>0 else rx(a)); w=B.at((1.5 if not back else -3,4.4 if not back else 2.6,3.2*z),Rm); 
            ed=[(4,1),(10,10),(16,22),(17,30),(12,33),(3,31),(-5,26),(-9.5,18),(-9,8),(-4,1)] if not back else [(1,1),(-3,9),(-6,18),(-11,23),(-15,21),(-18,24),(-22,18),(-21,11),(-15,5),(-7,1)]
            poly=[(x,y) for x,y in ed]; F=np.array([[1,0,0],[0,0,1],[0,z,0]],float).T; F=np.array([A(1,0,0),A(0,0,z),A(0,-z,0)]).T
            g=S.grp(); w.plate((0,0,0),F,poly,.10,.42,W1 if not back else W2,0,g)
            nn=len(poly); [w.cone((poly[i][0],0,poly[i][1]*z),(poly[i+1][0],0,poly[i+1][1]*z),.72,.6,BRASS,.3) for i in range(3 if not back else 2)]
            for k in((5,7) if not back else (5,)): w.cone((0,.2,1.5*z),(poly[k][0]*.98,.2,poly[k][1]*.98*z),.75,.4,BRASS,.2)
            w.ell((0,0,1.5*z),2.0,BRASS); 
    for z in(1,-1):
        for k,x in enumerate((4,1,-2)): l=q['legs']; a=A(x,-5,2.6*z); e=a+A(1.5+l*2-k,-4.4,3.0*z); f=e+A(-1.5+l*5-k*1.4,-4.6+l*1.5,-.6*z); B.cone(a,e,.95,.8,BRASS); B.cone(e,f,.8,.4,COPPER)
    if torch: torch(B,q)
    return n
C=dict(yaw=36,pitch=12,size=(176,176),foot=(84,16),zoom=1.12)
D=lambda **k:render(moth(k),**C)
def dust(ims,seq):
    """brass filings and sparks shaken off the wings"""
    out=[]; r=np.random.default_rng(4); pts=r.uniform(0,1,(46,4))
    for im,t in zip(ims,seq):
        a=im.copy(); H,W=a.shape[:2]
        for u,v,w,c in pts:
            x=int(W*.02+u*W*.86-t*10*(w-.4)); y=int(H*.42+v*H*.30+t*(22+w*18)); s=1+(w>.72)
            if y<H-12 and 0<x<W-2: a[y:y+s,x:x+s]=[(255,240,170,255),(255,190,70,255),(214,110,30,255)][int(c*3)]
        out.append(a)
    return out
def rows():
    fl=[D(up=78,lag=-8,y=48),D(up=48,lag=-16,y=50),D(up=-14,lag=-14,y=52.5),D(up=36,lag=20,y=50.5)]
    mv=[D(up=76,lag=-10,y=49,pitch=-12,hp=10,ab=6),D(up=42,lag=-20,y=51,pitch=-14,hp=12,ab=2),D(up=-32,lag=-10,y=54,pitch=-14,hp=12,ab=-4),D(up=34,lag=22,y=52,pitch=-12,hp=10,ab=2)]
    w1=[D(up=70,lag=-6,y=52,pitch=18,ant=.6,lamp=1.2,ab=-14),D(up=86,lag=0,y=54,pitch=26,ant=1,lamp=1.7,ab=-26,legs=.6),D(up=80,lag=-4,y=54,pitch=26,ant=1,lamp=2.1,ab=-28,legs=.6)]
    du=dust([D(up=20,lag=-24,y=52,pitch=14,lamp=2.0,ab=-20,ant=.6),D(up=-40,lag=-14,y=54,pitch=6,lamp=1.6,ab=-8,ant=.3),D(up=30,lag=20,y=53,pitch=8,lamp=1.2,ab=-6),D(up=-30,lag=-10,y=54,pitch=4,lamp=1.)],(0,1,2,3))
    dv=[D(up=82,lag=0,y=54,pitch=22,ant=-.4,legs=.8,ab=-12),D(up=72,sweep=26,lag=6,y=44,dx=6,pitch=-32,hp=16,legs=1,ab=10),D(up=66,sweep=36,lag=6,y=31,dx=15,pitch=-36,hp=20,legs=1.2,ab=16,lamp=1.6),D(up=64,lag=-10,y=38,dx=8,pitch=16,legs=.4),D(up=-26,lag=-10,y=48,pitch=8)]
    hit=[D(up=74,up2=-14,lag=20,y=50,dx=-8,pitch=32,roll=16,hp=-20,ant=-1.2,legs=1.2,ab=-30,lamp=.5)]
    st=[D(up=-10,lag=26,y=33,pitch=-10,roll=9,hp=-26,ant=-1.5,lamp=.35,ab=10),D(up=16,lag=-16,y=35,pitch=-8,roll=-8,hp=-20,ant=-1.6,lamp=0,ab=6)]
    de=[D(up=40,up2=0,lag=10,y=28,pitch=-16,roll=16,hp=-10,ant=-1.4,lamp=.35),D(up=-4,lag=-4,y=9.5,pitch=-4,hp=-16,ant=-1.8,lamp=.3,eye=0,legs=1.5,ab=-14),D(up=-8,up2=4,lag=-6,y=9,pitch=-6,hp=-22,ant=-2.0,lamp=0,eye=0,legs=1.5,ab=-16)]
    return [('Idle','',fl,'7 6 7 7'),('Fly','',mv,'6 6 6 6'),('Warning 1','lamp swells',w1,'10 12 14'),('Attack 1','spark dust',du,'5 10 8 12'),('Attack 2','dive, warning included',dv,'24 5 14 6 8'),('Hit','',hit,'28'),('Held in time','',[held(dv[1])],'hold'),('Staggered','lamp flickers',st,'9 9'),('Defeated','the lamp goes out',de,'8 10 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(up=48,lag=-14,y=49),D(up=72,sweep=26,lag=6,y=44,dx=6,pitch=-32,hp=16,legs=1,ab=10)],z=6)
    else: import sheet; sheet.go('lamp-moth','Lamp Moth','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='the spark dust belongs in a separate effect layer later.',move=-1.8,fx=460)
