"""Old Twoleaf: a desert plant a thousand years old that only ever grew two leaves. It did not waste them. They are very long, and it uses them."""
from snow import *
def pbk(l,q,n): return l+(noise(q*[1.0,.35,1.0],1,3)-.5)*.36-.18*(cracks(q,.18,4)<.6),[]
BARK=Mat('1c1416 342622 52403a 745e50 9a8470 c4b098',pat=pbk,bias=.02); LIPB=Mat('26141a 482428 6c3a38 985850 c28870',bias=.04)
def plf(l,q,n): return l+(np.abs(((q[:,2]/2.6)%1)-.5)-.25)*.22+(noise(q*[.4,1.6,1.6],1,5)-.5)*.14,[]
LEAF=Mat('101e14 213820 39582e 587a3c 82a052 b4c878',pat=plf,bias=.04); TIP_=Mat('3a2a14 68481c 9a7430 c8a454 e8d48c',pat=plf,bias=.04); CONE=Mat('5a0c14 9c1a20 d8352c f4704a ffb090',gloss=.25,bias=.10); EYE_=Mat('b06a10 e8a018 ffd048 fff0a0',bias=.35,gain=.6,glow=1)
P0=dict(x=0,y=0,lean=0,sx=1.,sy=1.,eye='open',jaw=0,hy=0,L=[(14,20),(34,12),(46,3),(62,2),(76,6)],R=[(-14,18),(-30,8),(-46,2),(-60,2),(-70,8)],Lz=-13,Rz=11,drink=0,cones=1.,legs=((0,0),(0,0),(0,0)),tw=0,fr=4,cup=0,Ltw=None,Rtw=None)
def plant(p):
    q=dict(P0); q.update(p); n=N(); x=q['x']; H=n.at((x,26+q['y'],0),rz(-q['lean']))
    # leaves first: pts given as (forward, height) offsets from the crown, z from Lz and Rz
    def leaf(pts,z,tw,key):
        root=A(x,26+q['y'],0)+A(0,8,z*.35); P=[root]+[A(x+a,max(2.4,b),z*(1+.12*i)) for i,(a,b) in enumerate(pts)]
        P[1]=A(x+pts[0][0],max(2.4,pts[0][1]),z*.8)
        m=len(P); Q_=spline(P,24); w=9.6; G=[]
        twist=tw or [0,20,-24,30,-8]
        for i,pt in enumerate(Q_):
            t=i/24; T=nrm(Q_[min(i+1,24)]-Q_[max(i-1,0)]); up=nrm(A(0,0,1)-T*T[2]); N_=np.cross(T,up); a=math.radians(np.interp(t,np.linspace(0,1,len(twist)),twist)+64); u=up*math.cos(a)+N_*math.sin(a); v=np.cross(T,u); ww=w*(1-.35*t**2); G.append((pt,u,v,ww,T))
        e=18; g=n.grp(); n.sheet([[p_-u*ww,p_+v*ww*.22,p_+u*ww] for p_,u,v,ww,T in G[:e+1]],.65,LEAF,.3,g)
        _r=np.random.default_rng(11)
        for j in range(q['fr']):
            c=(j+.5)/q['fr']*2-1; hw=.62/q['fr']; rows_=[]; off=_r.uniform(-.5,.5); end=25-int(_r.integers(0,3))
            for i in range(e,end):
                p_,u,v,ww,T=G[i]; t=(i-e)/6; s=p_+u*(c*ww*(1+t*.6)+off*t*t*ww)+v*(off*t*t*5); rows_.append([s-u*hw*ww*(1-.85*t),s+u*hw*ww*(1-.85*t)])
            n.sheet(rows_,.6,TIP_,.2)
    leaf(q['L'],q['Lz'],q['Ltw'],'L'); leaf(q['R'],q['Rz'],q['Rtw'],'R')
    # the crown: a low, wide, furrowed stump
    T_=H.at((0,0,0),I3); g=n.grp(); sx,sy=q['sx'],q['sy']
    T_.ell((0,-7*sy,0),(17*sx,13*sy,15*sx),BARK,3,g); T_.ell((1,4*sy,0),(14*sx,9*sy,13*sx),BARK,4,g)
    for i in range(9): a=2*math.pi*i/9+.2; T_.ell((math.cos(a)*14*sx,11*sy+math.sin(i*2.3),math.sin(a)*12.4*sx),(5.2,4.6+math.sin(i*1.7),5.0),BARK,1.4,g)
    T_.ell((0,11.4*sy,0),(10.5*sx,3.4,9.6*sx),LIPB,1.0)
    # roots as three stumpy feet
    for k,(dx,dz) in enumerate(((11,9),(-12,7),(2,-11))):
        lx,ly=q['legs'][k]; f=A(x+dx*1.35+lx,2.6+ly,dz*1.45); a=H.P((dx*.6,-13*sy,dz*.7)); g=n.grp(); j,e=ik(a,f,9,10,(np.sign(dx),.4,np.sign(dz)*.5)); n.cone(a,j,5.4,3.8,BARK,2,g); n.cone(j,e,3.8,2.8,BARK,1.4,g)
        for c in(-1,0,1): d=nrm(A(1.0+dx*.03,0,c*.75+dz*.04)); n.cone(e,e+d*6.4+A(0,-1.8,0),2.0,.7,BARK,1,g)
    # red cones on stalks
    c=q['cones']
    for k,(dx,dz,h) in enumerate(((-5,3,17),(1,-4,21),(6,4,14),(-9,-4,11))):
        a=H.P((dx*.6,12*sy,dz*.6)); t=H.P((dx*1.25,12*sy+h*c,dz*1.2)); g=n.grp(); n.curve([a,(a+t)/2+A(-2,1,0),t],1.2,.8,LEAF,6,.4)
        n.ell(t+A(0,1.6,0),(3.0,3.8,3.0),CONE,.8,g); n.cone(t+A(0,2.4,0),t+A(0,6.4,0),2.2,.4,CONE,1.2,g)
    # face
    F=H.at((14.6*sx,.6,0),ry(-q['hy']))
    for z in(1,-1):
        e=F.at((-1.0,2.4,5.6*z))
        if q['eye']!='shut': e.ell((0,0,0),(2.8,3.4,3.0),EYE_); e.stamp((2.8,-.2,.4*z),(.95,0,.3*z),{'open':['kk','kk','kk'],'angry':['kk.','.kk','.kk'],'wide':['.k.','kkk','.k.']}[q['eye']],{'k':'301408'},tol=4)
        else: e.ell((0,0,0),(2.8,3.4,3.0),BARK); e.stamp((3.0,-.4,.4*z),(.95,0,.3*z),['kkkk'],{'k':'120a0c'},tol=4)
        e.cone((1.0,4.4+(1.4 if q['eye']=='angry' else 2.4),3.6*z),(2.4,3.6 if q['eye']!='angry' else 2.0,-3.0*z),2.0,1.5,BARK,.8)
    mo=q['jaw']
    F.ell((-.6,-6.4,0),(3.0,1.4+mo,6.6),MOUTH if mo else LIPB); 
    if mo: F.cone((.4,-5.0,-5.4),(.4,-5.0,5.4),1.3,1.3,LIPB); F.cone((.4,-7.8-mo,-4.4),(.4,-7.8-mo,4.4),1.5,1.5,LIPB)
    return n
C=dict(yaw=34,pitch=16,size=(256,160),foot=(100,24),zoom=1.0)
D=lambda yaw=34,**k:render(plant(k),**{**C,'yaw':yaw})
def rows():
    L0=[(14,20),(34,12),(46,3),(62,2),(76,6)]; R0=[(-14,18),(-30,8),(-46,2),(-60,2),(-70,8)]
    def rip(P,k,a=4.5,f=1.5): return [(x_,max(2.4,y_+a*math.sin(k*math.pi/2-i*f)*(.4+i*.16))) for i,(x_,y_) in enumerate(P)]
    idle=[D(L=rip(L0,k),R=rip(R0,k+2),y=(0,-.6,-1,-.5)[k],eye='shut' if k==3 else 'open',cones=(1,1.03,1.06,1.02)[k]) for k in range(4)]
    wk=[D(L=rip(L0,k,8),R=rip(R0,k+1,8),legs=(((7,0),(0,0),(-4,6)),((0,0),(6,6),(0,0)),((-6,0),(0,0),(6,0)),((0,6),(-6,0),(0,0)))[k],y=(0,1.4,0,1.4)[k],lean=(3,5,3,5)[k]) for k in range(4)]
    w1=[D(L=[(12,52),(0,70),(-20,66),(-34,52),(-40,38)],eye='angry',lean=-5,R=rip(R0,0,2)),D(L=[(-6,62),(-34,66),(-52,46),(-62,30),(-64,16)],eye='angry',lean=-12,x=-3,R=rip(R0,1,2))]
    a1=[D(L=[(16,56),(46,68),(72,60),(84,42),(78,28)],eye='angry',lean=4,jaw=1,R=R0),D(L=[(34,30),(64,26),(96,20),(122,14),(140,8)],eye='angry',jaw=3,lean=14,x=-4,R=[(-18,22),(-34,16),(-48,6),(-62,2),(-72,6)]),D(L=[(30,20),(56,6),(84,2),(110,2),(126,8)],eye='open',jaw=1,lean=8,x=-4,R=R0),D(L=[(22,22),(48,12),(64,3),(80,2),(92,8)],lean=3,R=R0)]
    w2=[D(L=[(20,36),(32,48),(36,62),(32,72),(26,78)],R=[(-18,36),(-30,50),(-34,64),(-30,74),(-24,80)],eye='shut',lean=-4),D(L=[(20,44),(36,62),(34,80),(26,86),(16,88)],R=[(-20,44),(-34,62),(-32,80),(-24,86),(-14,88)],eye='angry',lean=-8,jaw=2)]
    a2=[D(L=[(26,34),(52,38),(76,34),(94,26),(106,18)],R=[(8,44),(34,56),(62,54),(84,44),(96,32)],Lz=-30,Rz=30,eye='angry',lean=6,jaw=2),D(L=[(28,22),(54,18),(80,16),(98,18),(106,28)],R=[(12,34),(40,38),(66,36),(90,34),(102,38)],Lz=-14,Rz=14,eye='angry',lean=12,jaw=3,x=-3),D(L=[(28,18),(54,12),(78,14),(92,28),(80,40)],R=[(12,30),(38,40),(64,42),(88,32),(94,16)],Lz=-4,Rz=4,eye='angry',lean=14,x=-3,jaw=1),D(L=L0,R=[(-6,34),(-22,30),(-40,14),(-56,4),(-66,8)],lean=3)]
    drink=[D(L=[(20,28),(36,42),(48,54),(54,66),(52,76)],R=[(-20,28),(-36,42),(-48,54),(-54,66),(-52,76)],eye='shut',jaw=3,cones=1.12,lean=-5),D(L=[(18,30),(30,48),(36,62),(36,74),(30,82)],R=[(-18,30),(-30,48),(-36,62),(-36,74),(-30,82)],eye='shut',jaw=4,cones=1.3,lean=-7,sx=1.08,sy=1.08)]
    hit=[D(L=[(8,34),(18,52),(20,68),(10,76),(-2,76)],R=[(-18,30),(-38,34),(-54,24),(-64,12),(-68,4)],eye='wide',lean=-18,x=-7,jaw=3,cones=.75,legs=((5,6),(0,0),(0,0)))]
    st=[D(L=[(26,30),(16,50),(-6,48),(-20,32),(-8,18)],R=[(-24,28),(-10,44),(14,42),(28,26),(16,12)],eye='wide',lean=9,cones=.8,jaw=2),D(L=[(28,28),(18,46),(-4,44),(-18,28),(-6,14)],R=[(-22,32),(-8,48),(16,46),(30,30),(18,16)],eye='wide',lean=-9,cones=.8,jaw=1)]
    de=[D(L=[(14,14),(34,6),(48,2.4),(58,2.4),(66,10)],R=[(-14,14),(-30,6),(-44,2.4),(-56,2.4),(-62,12)],eye='shut',sy=.9,y=-5,cones=.6),D(L=[(24,16),(30,28),(20,34),(6,34),(-4,30)],R=[(-22,14),(-28,26),(-18,32),(-6,30),(4,24)],eye='shut',sy=.86,y=-7,cones=.4,jaw=0),D(L=[(26,14),(30,26),(18,33),(2,34),(-12,28)],R=[(-24,12),(-28,22),(-16,28),(-2,27),(10,20)],eye='shut',sy=.82,y=-9,cones=.3)]
    return [('Idle','its two leaves ripple along the ground',idle,'14 14 14 14'),('Walk','drags itself on three roots',wk,'10 10 10 10'),('Warning 1','draws one leaf back overhead',w1,'10 24'),('Attack 1','cracks it like a whip',a1,'5 6 12 12'),('Warning 2','raises both leaves',w2,'12 24'),('Attack 2','closes them like a trap',a2,'6 6 20 12'),
        ('Drinks fog','holds its leaves up and heals',drink,'24 40'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','tangled in its own leaves',st,'16 16'),('Defeated','wraps itself up and sleeps',de,'10 12 hold')]
NOTE="""## How it fights
- A desert plant that only ever grew two leaves. It barely moves and does not need to: the leaves reach almost across the field.
- **Whip (Attack 1):** draws one leaf back over its head, then cracks it far forward. Stepping off the Battle Line (Line Break) is the answer.
- **Trap (Attack 2):** raises both leaves, then closes them round one target and squeezes.
- **Heal (Drinks fog):** holds its leaves up and drinks. Striking the crown stops it.
- **The opening:** right after a whip, while the leaf lies flat. It tangles itself if hit at the top of a swing.

## Effects it needs, on their own layer (for "Draw battle effects")
- A sharp crack and a spray of sand where the whip lands.
- Fog gathering on the leaves and running down to the crown while it drinks, with a heal glow.
- Dust where the leaves drag.
"""
SEQ=[('Idle',0,None),('Walk',-.3,None),('Walk',-.3,None),('Idle',0,None),('Warning 1',0,None),('Attack 1',0,'hit',5),('Idle',0,None),('Warning 2',0,None),('Attack 2',0,'guard',0),('Drinks fog',0,None),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('old-twoleaf','Old Twoleaf','Desert foe. A thousand years old, with two leaves, and it knows how to use them. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(1.10,1.0,.84),.85),seq=SEQ,fx=450,sink=9)
