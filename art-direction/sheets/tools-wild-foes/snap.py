"""Snagjaw: an old snapping turtle that lies in the shallows looking like a mossy rock, wriggles the red thread on its tongue, and takes whatever comes to look."""
from wild import *
def pshell(l,q,n): c=cracks(q,.10,6); return l-.22*(c<1.3)+(noise(q,.55,2)-.5)*.16,[((noise(q,.20,11)+(noise(q,.8,4)-.5)*.5>.56)&(q[:,1]>4),MOSS),((noise(q,.30,5)>.84)&(q[:,1]>0),LICHT)]
SHELL=Mat('0e100b 1f2318 363c2a 525940 74795a 9a9c7a',pat=pshell); MOSS=Mat('10180c 1f2e14 32481e 4c662a 6e8838',pat=lambda l,q,n:l+(noise(q,.7,8)-.5)*.34); LICHT=Mat('5a5a34 8a8a54 bcbc80 e4e4b0'); KEEL=Mat('12120d 27281d 434533 65684c 8c8d6c b6b592',pat=lambda l,q,n:l+(noise(q,.7,9)-.5)*.2)
PLAST=Mat('38280f 66501f 987a36 c4a65a e4d294'); RIM=Mat('171710 2e2f22 4c4e38 6e7052 969674')
def pskin(l,q,n): return l-.18*(cracks(q,.30,4)<.5)+(noise(q,.8,3)-.5)*.22,[]
SKIN=Mat('180f0a 2f1f14 4b3322 6b4b32 8f6a48 b8946c',pat=pskin); BELLYS=Mat('3c3420 6a5c3c 988860 c0b088 e0d4ac',pat=pskin); BEAKT=Mat('241a0a 4a3816 7c642c b49a54 e4d28c',gloss=.3); MOUTH=Mat('3e1018 7c2e38 bc5a60 e8948e'); LURE=Mat('4c080c 9c1418 e03c34 ff8c74',bias=.12); CLAWT=Mat('18120c 3a2e1c 6a5836 a8945c'); GOLD=Mat('5a3c08 a87810 e8b828 ffe878',bias=.08)
P0=dict(x=0,y=27,pitch=0,roll=0,nk=(17,3),hp=-6,jaw=8,eye='open',lure=0,feet=None,tail=(188,196,206),tuck=0,yw=0,hy=0)
SX,SY,SZ=33.,17.,24.
def surf(x,z): return SY*math.sqrt(max(1-(x/SX)**2-(z/SZ)**2,0))
def snap(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),rz(q['pitch'])@rx(q['roll'])@ry(q['yw'])); g=n.grp(); B.ell((0,1,0),(SX,SY,SZ),SHELL,0,g); B.ell((-10,2,0),(22,16,20),SHELL,7,g)
    B.ell((1,-6,0),(29,8.5,20),PLAST,1.2)
    for z,H,s in((0,8.5,1.),(-13,7.,.9),(13,7.,.9)):
        for i,x in enumerate((19,8,-4,-16,-26)):
            if abs(z)>0 and i in(0,4): continue
            y=surf(x,z)+1; B.cone((x+1,y-3,z),(x-3.5,y+H*(1-.12*(i==4)),z*1.06),5.6*s,.7,KEEL,1.4)
    for i in range(22):  # toothed rim
        a=2*math.pi*i/22; x,z=math.cos(a)*SX*.95,math.sin(a)*SZ*.95; B.cone((x*.92,-1,z*.92),(x*1.07-2.5,-3.4-(x<-18)*1.6,z*1.08),3.6,.5,RIM,.8)
    for x,z,hh in((12,6,7),(-9,-5,8),(-20,7,6),(2,-11,6),(-2,12,7)):
        y=surf(x,z)-.5
        for dx,dz,m in((-2.2,0,.9),(0,.8,1.15),(2.0,-.6,.8)): B.cone((x+dx,y,z+dz),(x+dx*1.9-1.2,y+hh*m,z+dz*2),1.1,.35,MOSS,.3)
        B.ell((x,y,z),(3.4,1.8,3.4),MOSS,.8)
    # tail: thick, saw-backed
    P=[B.P((-28,-4,0))]
    for a in q['tail']: P.append(P[-1]+pol(a,11))
    S=spline(P,9); g=n.grp(); n.chain(S,list(np.linspace(6.4,1.4,10)),SKIN,1,g)
    for i in range(1,9): n.cone(S[i]+A(0,2.0,0),S[i]+A(-3,7.0-i*.5,0),2.2,.4,KEEL,.4)
    # neck and the great wedge of a head
    nx,ny=q['nk']; tk=q['tuck']; a0=A(25-8*tk,-2,0); a1=A(29+nx-12*tk,-1+ny,0); mid=(a0+a1)/2+A(0,2.6 if nx<26 else .6,0); pts=spline([a0,mid,a1],10); g=B.grp(); B.chain(pts,list(np.linspace(10.5,8.0,11)),SKIN,1.6,g)
    for i in(2,4,6,8):
        for z in(1,-1): B.cone(pts[i]+A(0,6,3.4*z),pts[i]+A(-2.4,10.2,4.6*z),1.5,.3,SKIN,.3)
    for i in range(1,10): B.cone(pts[i]+A(0,-4.6,0),pts[i+1]+A(0,-4.6,0),5.2,5.2,BELLYS,.6)
    h=SN(n.S,B.P(a1),B.R@ry(-q['hy'])@rz(q['hp']),1.22); j=q['jaw']
    g=h.grp(); h.ell((2,2.4,0),(10.5,7.6,9.6),SKIN,2,g); h.ell((-2,1,0),(8,8,10.2),SKIN,3,g)
    u=h.at((5,.6,0),rz(j*.28)); u.cone((0,1.0,0),(11,1.0,0),6.6,3.6,SKIN,1.6); u.cone((3,-1.8,0),(13,-.6,0),3.8,2.6,BEAKT,.8); u.curve([(12,1.6,0),(16,0,0),(15.6,-5,0)],3.0,.5,BEAKT,7,.4)
    d=h.at((1,-3.4,0),rz(-j*.82)); d.cone((0,-1.4,0),(10,-2.0,0),5.2,3.0,BELLYS,1.4); d.cone((2,.2,0),(11,-.4,0),3.4,2.0,BEAKT,.8); d.curve([(10,-.8,0),(14,0,0),(14.6,3.6,0)],2.2,.45,BEAKT,6,.4)
    if j>14:
        d.ell((6,1.6,0),(6.4,1.4,4.0),MOUTH,.6); u.ell((5,-3.0,0),(6,1.4,3.6),MOUTH,.6)
        w=q['lure']; b=A(5,2.6,1.0); d.curve([b,b+A(3.4,3.6+w,1.8),b+A(-.4+w*3.4,7.6,3.0),b+A(5+w*1.6,10.6-w*2.2,2.4)],1.9,1.0,LURE,9,.3); d.ell(b+A(5+w*1.6,10.6-w*2.2,2.4),(1.7,1.7,1.7),LURE,.3)
    for z in(1,-1):
        h.ell((5.0,5.6,7.0*z),(3.4,3.0,2.6),SKIN,1.4); h.ell((6.6,5.4,8.4*z),(2.0,1.9,1.2),GOLD if q['eye'] not in('shut',) else SKIN,.2)
        h.stamp((7.0,5.6,9.6*z),(.45,.1,.88*z),{'open':['.k.','kkk','.k.'],'shut':['...','kkk'],'angry':['kk.','.kk','.k.'],'wide':['ykk','kkk'],'dizzy':['k.k','.k.','k.k']}[q['eye']],{'k':'120c06','y':'fff0b0'},tol=3.5)
        h.cone((2,8.0,6.4*z),(-5,11.4,7.6*z),2.2,.4,KEEL,.6); h.stamp((15.0,2.6,2.2*z),(.9,.3,.3*z),['k'],{'k':'1a1008'},tol=3.5)
    # four stumpy legs with long claws
    ft=q['feet'] or {}
    for i,(hx,z) in enumerate(((17,1),(-19,1),(17,-1),(-19,-1))):
        f=ft.get(i,(hx+(7 if hx>0 else -3),2.6)); hip=B.P((hx-6*tk*(1 if hx>0 else -1),-7,17*z)); w=A(f[0]+q['x'],f[1],25*z if not tk else 17*z)
        if len(f)>2: w=B.P((f[0],f[1],25*z))
        jn,e=ik(hip,w,13,13,(.3 if hx>0 else -.3,.2,1.0*z)); g=n.grp(); n.cone(hip,jn,8.6,6.4,SKIN,1.6,g); n.cone(jn,e,6.4,5.2,SKIN,1.2,g); d_=nrm(A(1,0,.35*z)) if hx>0 else nrm(A(.6,0,.8*z))
        if len(f)>2: d_=nrm(e-jn)
        n.ell(e,(6.0,3.6,5.6),SKIN,1.0,g)
        for a in(-.55,0,.55): sd=nrm(np.cross(d_,A(0,1,.01))); v=nrm(d_+sd*a); n.cone(e+v*4.4,e+v*10.4+A(0,-1.8,0),1.6,.3,CLAWT,.2)
    return n
C=dict(yaw=36,pitch=13,size=(280,182),foot=(128,26),zoom=1.2)
D=lambda yaw=36,**k:render(snap(k),**{**C,'yaw':yaw})
def rows():
    idle=[D(),D(y=27.6,nk=(17,4),hp=-4,jaw=11),D(y=28,nk=(16,5),hp=-2,jaw=13,hy=18),D(y=27.6,nk=(17,4),hp=-5,jaw=9,eye='shut',hy=18)]
    W=lambda a,b,c,d,dy=0: D(y=28+dy,nk=(19,2+dy),feet={0:a,1:b,2:c,3:d})
    wk=[W((34,2.6),(-17,2.6),(16,2.6),(-31,2.6)),W((26,2.6),(-22,8),(24,8),(-24,2.6),1),W((16,2.6),(-31,2.6),(34,2.6),(-17,2.6)),W((24,8),(-24,2.6),(26,2.6),(-22,8),1)]
    T=dict(y=15,tuck=1,nk=(11,-3),hp=8,jaw=54,feet={0:(10,2),1:(-15,2),2:(10,2),3:(-15,2)},tail=(182,186,190))
    lure=[D(**T,lure=0,eye='shut'),D(**T,lure=1,eye='shut'),D(**T,lure=-1,eye='open')]
    w1=[D(nk=(10,2),hp=0,jaw=20,eye='angry'),D(y=26,x=-3,pitch=4,nk=(4,4),hp=4,jaw=34,eye='angry',feet={0:(20,2.6),2:(20,2.6)}),D(y=25,x=-5,pitch=6,nk=(1,5),hp=6,jaw=48,eye='angry',tail=(176,168,158))]
    a1=[D(x=8,y=27,pitch=-4,nk=(38,4),hp=-4,jaw=58,eye='angry',tail=(184,190,196)),D(x=12,y=27,pitch=-6,nk=(48,1),hp=-8,jaw=4,eye='angry',feet={0:(46,2.6),1:(-18,2.6),2:(36,2.6),3:(-20,2.6)}),D(x=10,y=27,pitch=-4,nk=(42,3),hp=4,jaw=2,hy=22,eye='angry',feet={0:(40,2.6),2:(32,2.6)}),D(x=4,nk=(26,3),jaw=6)]
    w2=[D(y=22,nk=(12,-2),hp=2,jaw=4,eye='angry'),D(y=18,pitch=-7,nk=(8,-1),hp=10,jaw=2,eye='angry',feet={0:(30,2.6),1:(-28,2.6),2:(30,2.6),3:(-28,2.6)}),D(y=17,pitch=-10,nk=(5,0),hp=14,jaw=2,eye='wide',feet={0:(32,2.6),1:(-24,2.6),2:(32,2.6),3:(-24,2.6)},tail=(168,152,136))]
    a2=[D(x=4,y=42,pitch=30,nk=(30,8),hp=-4,jaw=62,eye='angry',feet={0:(40,44),1:(-20,2.6),2:(36,54),3:(-24,2.6)},tail=(206,196,184)),D(x=10,y=52,pitch=42,nk=(34,4),hp=-16,jaw=66,eye='angry',feet={0:(46,58),1:(-14,6),2:(40,70),3:(-20,3)},tail=(212,194,180)),D(x=18,y=25,pitch=-9,nk=(36,0),hp=2,jaw=6,eye='angry',feet={0:(52,2.6),1:(-8,2.6),2:(50,2.6),3:(-10,2.6)},tail=(166,156,148)),D(x=8,y=27,nk=(20,3),jaw=6,feet={0:(36,2.6),2:(34,2.6)})]
    hit=[D(x=-9,y=33,pitch=20,roll=-12,nk=(14,16),hp=38,jaw=40,eye='shut',feet={0:(20,20),2:(16,26),1:(-30,2.6),3:(-32,2.6)},tail=(176,160,140))]
    K=dict(roll=180,y=26,nk=(22,13),eye='dizzy')
    st=[D(**K,hp=-12,jaw=20,feet={0:(26,-34,1),1:(-22,-26,1),2:(18,-26,1),3:(-30,-32,1)},tail=(180,188,192)),D(**K,hp=-4,jaw=30,hy=30,feet={0:(14,-27,1),1:(-32,-33,1),2:(28,-32,1),3:(-18,-26,1)},tail=(176,168,160))]
    de=[D(y=22,tuck=.6,nk=(8,-2),hp=-6,jaw=2,eye='wide',feet={0:(18,3),1:(-18,3),2:(18,3),3:(-18,3)}),D(y=17,tuck=1,nk=(0,-2),hp=2,jaw=0,eye='shut',feet={0:(12,3),1:(-14,3),2:(12,3),3:(-14,3)},tail=(186,200,240)),D(y=16,tuck=1,nk=(3,-3),hp=4,jaw=0,eye='open',feet={0:(8,3),1:(-12,3),2:(8,3),3:(-12,3)},tail=(196,330,10))]
    return [('Idle','old, slow and patient',idle,'18 14 18 10'),('Walk','a heavy, rolling plod',wk,'11 11 11 11'),('Lure','sits like a rock and wriggles its tongue',lure,'18 12 18'),('Warning 1','draws its head back, jaws open',w1,'10 8 16'),('Attack 1','the neck shoots out and snaps',a1,'3 12 8 10'),('Warning 2','hunkers into the mud',w2,'10 10 16'),('Attack 2','heaves up and crashes down',a2,'8 6 16 12'),('Hit','',hit,'28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','over on its back',st,'14 14'),('Defeated','shuts itself in and peeks out',de,'10 12 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=5)
    else: sheet.go('snagjaw','Snagjaw','Swamp foe. Looks like a mossy rock until something comes to see the red thing wriggling. # drawings.',rows(),C,rough='',move=-.8,fx=470,bg=('bgstrand',(.74,.90,.78),.7))
