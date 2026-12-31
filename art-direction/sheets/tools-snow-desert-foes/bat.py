"""Eavesdrop: a big-eared snow bat that has torn off a piece of somebody's roof and will not give it back. It listens, then drops the eaves on whoever spoke."""
from snow import *
FUR=fur('4a4a68 7a7c9a acb0c4 d6d8de f2f0ec ffffff',.09,bias=.06); RUFF=fur('6a6880 a2a2b4 d2d0d6 f2ece8 fffdfa ffffff',.07,bias=.10); SKN=Mat('1c1430 32224e 523a74 7a5c98 a88ab8 d8c0d8',gloss=.15,bias=.0); MEM=Mat('1a1638 2c2858 464480 6c6caa 9a9ccc c8cce8',bias=.02,pat=lambda l,q,n:l*.85+.06+(noise(q,.35,3)-.5)*.10); EARI=Mat('7a2c4c b04c62 dc7c80 f6b0a4 ffdccc',bias=.10); NOSE=Mat('3a1c34 6a3450 9c5c70 d49aa0')
def pshi(l,q,n): r=np.floor((q[:,0]+40)/5.2); c=np.abs(((q[:,2]+r*2.7)/5.6)%1-.5); h=(np.sin(r*12.9+np.floor((q[:,2]+r*2.7)/5.6)*78.2)*43758.5)%1; return l+(h-.5)*.22-.24*(c>.43)-.22*((((q[:,0]+40)/5.2)%1)<.16),[]
SHIN=Mat('22161c 3e2a2c 624440 8a6656 b08e74',pat=pshi,bias=.02); PAINT=Mat('54121a 8e2224 c43e30 e87048 ffae80',bias=.08); TRIM=Mat('8a7a78 c4b6a6 eee4d0 fffaf0',bias=.10)
P0=dict(x=0,y=70,pitch=12,roll=0,up=26,up2=14,fold=0,uf=None,ear=0,earz=0,hp=0,hy=0,jaw=0,eye='open',eave=(0,-24,0,0),ic=1.,legs=1,sweep=0,snow=1,fF=None,wrap=0,held=1)
def wing(B,z,up,up2,fold,sw):
    n=B; sh=A(1,5,4.4*z); L1,L2=15*(1-.15*fold),20*(1-.35*fold); d1=nrm(A(-.25-sw*.5,math.sin(math.radians(up)),math.cos(math.radians(up))*z)); el=sh+d1*L1; d2=nrm(A(.25-sw,math.sin(math.radians(up2)),math.cos(math.radians(up2))*z*(1-fold*1.3))); wr=el+d2*L2
    dn=nrm(np.cross(d2,A(1,0,0))*z); dn=dn if dn[1]<0 else -dn; dn=nrm(dn+A(-.18,0,0)); o=d2; F=30*(1-.10*fold); sp=1-.72*fold
    tips=[wr+nrm(o*(.98*sp+.1)+dn*(-.05+.9*fold))*F*.98,wr+nrm(o*.80*sp+dn*(.62+.2*fold))*F*1.0,wr+nrm(o*.34*sp+dn*1.0)*F*.98,wr+nrm(o*-.22*sp+dn*1.0-A(.05,0,0))*F*.86]; hip=A(-5,-9,3.6*z); g=n.grp()
    def panel(p0,p1,a,b,sc,m=4,rows=4):
        G=[]
        for i in range(rows+1):
            t=i/rows; row=[]
            for j in range(m+1): u=j/m; base=lerp(p0,p1,u); e=lerp(a,b,u); e=e+(base-e)*sc*math.sin(u*math.pi); row.append(lerp(base,e,t)+A(-1.6,0,0)*math.sin(u*math.pi)*math.sin(t*math.pi))
            G.append(row)
        n.sheet(G,.42,MEM,.2,g)
    for i in range(3): panel(wr,wr,tips[i],tips[i+1],.20)
    panel(wr,el,tips[3],lerp(tips[3],hip,.55)*1.0,.12); panel(el,sh,lerp(tips[3],hip,.55),hip,.12)
    g=n.grp(); n.cone(sh,el,2.9,2.0,FUR,.8,g); n.cone(el,wr,1.9,1.5,SKN,.8,g); n.ell(wr,1.9,SKN); n.cone(wr,wr+nrm(d2*.3-dn)*5.5,1.1,.35,BONE)
    for t in tips: n.cone(wr,t,1.15,.45,SKN,.3)
def eave(n,o,rx_,rz_,ic,sn,seed=3):
    """a length of roof edge: slates, snow, a painted fretwork board and its icicles"""
    E=n.at(o,rx(rx_)@rz(rz_)); g=n.grp(); S_=E.at((0,0,0),rz(-24)); S_.box((0,0,0),(10,1.3,27),.6,SHIN); r=np.random.default_rng(seed)
    if sn>0: 
        for i in range(7): S_.ell((-1.5+r.uniform(-1,1.5),1.6+2.0*sn,-24+i*8),(8.6,2.6+1.8*sn*r.uniform(.8,1.2),6.4),SNOW,2.5,g)
    b=E.at((9.6,-5.6,0)); b.box((0,2.4,0),(.9,2.4,27),.4,PAINT); b.box((.9,4.4,0),(.7,.8,27.6),.4,TRIM)
    for i in range(9): z=-24+i*6; b.disc((0,-.4,z),(1,0,0),3.1,.9,PAINT); b.disc((.9,-.2,z),(1,0,0),1.15,.5,DARK)
    for z in(-27.4,27.4): E.box((1.4,-2.6,z),(10.4,3.6,.9),.5,PAINT,R=rz(-24))
    L=[13,20,9,25,15,29,11,21,14,8]; 
    for i,l in enumerate(L):
        z=-25+i*5.5; k=l*ic
        if k>1.5: E.cone((8.6,-7.2,z),(8.6+r.uniform(-.5,.5),-7.2-k,z+r.uniform(-.8,.8)),2.3,.35,ICE)
    return E
def bat(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=n.grp(); B.ell((0,0,0),(8.6,11.5,8.8),FUR,2,g); B.ell((-1,-7,0),(7,7,7),FUR,3,g); B.ell((4.6,1.6,0),(6.4,8.4,7.2),RUFF,1.5)
    locks(B,[((6+(i%2),7-3.2*(i//5),(i%5-2)*2.8),(.75,-.85,(i%5-2)*.16),7.0,2.4) for i in range(15)],RUFF,6)
    H=B.at((5.5,14,0),ry(-q['hy'])@rz(q['hp']-q['pitch']*.8)); g=n.grp(); H.ell((0,0,0),(7.6,7.0,7.6),FUR,1.5,g); H.cone((3,-1.4,0),(8.6,-2.4,0),4.6,3.0,RUFF,1.6); H.ell((10.4,-.6,0),(2.0,2.2,2.6),NOSE); H.cone((9.8,.6,0),(9.4,4.4,0),1.3,.4,NOSE)
    if q['jaw']: H.ell((9.0,-4.6-q['jaw']*.5,0),(2.2,1.0+q['jaw'],3.0),MOUTH); [H.cone((10.0,-3.8,1.8*z),(10.3,-6.4,1.7*z),.8,.2,BONE) for z in(1,-1)]
    else: [H.cone((9.4,-3.8,1.7*z),(9.8,-6.0,1.7*z),.75,.2,BONE) for z in(1,-1)]
    E={'open':['.kk','kyk','kkk'],'shut':['...','kkk'],'angry':['kk.','kyk','.kk'],'wide':['yyy','yky','yyy']}[q['eye']]
    for z in(1,-1): H.stamp((5.6,1.8,4.8*z),(.72,.1,.7*z),E,{'k':'16102a','y':'ffd860'},tol=4)
    for z in(1,-1):
        e=q['ear']+(q['earz'] if z>0 else 0); d=nrm(A(-.15-e*.8,1-e*.55,(.52+e*.25)*z)); u=nrm(np.cross(d,A(1,0,.15*z))*z); f=nrm(np.cross(u,d)*1.0); f=f if f[0]>0 else -f; b=A(-1.2,4.8,4.2*z); R=np.array([u,d,np.cross(u,d)]).T
        poly=[(-3.0,-1),(-5.6,8),(-5.4,16),(-2.4,23),(.6,27),(2.8,22),(4.8,15),(5.0,7),(2.8,-1)]; H.plate(b,R,poly,.7,.7,FUR); H.plate(b+f*1.2+d*1.2,R,[(x*.70,y*.84) for x,y in poly],.5,.4,EARI); [H.cone(b+f*2.0+d*(5+i*4.2)-u*2.6,b+f*2.0+d*(5.4+i*4.2)+u*2.6,.45,.45,NOSE) for i in range(3)]
    # legs hold the eave from above, unless it has been let go
    E_=None
    if q['eave'] is not None:
        a,b_,rx_,rz_=q['eave']; o=A(q['x']+a,q['y']+b_,0); eave(n,o,rx_,rz_,q['ic'],q['snow']); E_=n.at(o,rx(rx_)@rz(rz_))
    for z in(1,-1):
        h=B.P((-2,-11,4.0*z))
        if E_ is not None and q['held']:
            t=E_.P((-1,4.4,7*z)); j,t=ik(h,t,7.5,8.5,(1,.2,z*.4)); n.cone(h,j,2.8,1.9,FUR,1); n.cone(j,t,1.5,1.3,SKN,.6); [n.cone(t,t+A(3.6*c,-2.0,k*1.6),1.0,.4,SKN) for c in(1,-1) for k in(-1,0,1)]
        else:
            t=h+A(-3+q['legs']*4,-7-3*q['legs'],1.5*z) if q['fF'] is None else A(*q['fF'])*A(1,1,z); j,t=ik(h,t,5.5,6.5,(1,.2,z*.4)); n.cone(h,j,2.8,1.9,FUR,1); n.cone(j,t,1.5,1.2,SKN,.6); [n.cone(t,t+A(3.0,-1.6,k*1.7),.95,.35,SKN) for k in(-1,0,1)]
    for z in(1,-1): wing(B,z,(q['uf'] if (q['uf'] is not None and z<0) else q['up']),q['up2'],q['fold'],q['sweep'])
    return n
C=dict(yaw=58,pitch=8,size=(208,176),foot=(100,20),zoom=1.0)
D=lambda yaw=58,**k:render(bat(k),**{**C,'yaw':yaw})
def rows():
    def flap(k,**kw):
        up,up2,dy=((48,36,-2),(14,6,0),(-22,-34,3),(16,42,1))[k]; kw.setdefault('y',70); kw['y']+=dy; return D(up=up,up2=up2,**kw)
    E0=(0,-24,0,0)
    idle=[flap(k,eave=(0,-24,0,(2,0,-2,0)[k])) for k in range(4)]
    fly=[flap(k,pitch=22,sweep=.22,eave=(-6,-24,0,(-10,-13,-9,-7)[k]),hp=-4) for k in range(4)]
    w1=[D(up=30,up2=24,ear=-.25,hy=-34,hp=-4),D(up=36,up2=30,ear=-.3,earz=-.2,hy=30,hp=-4,y=72),D(up=62,up2=56,ear=-.36,hp=-14,eye='angry',jaw=1,y=78,eave=(2,-23,0,6))]
    a1=[D(up=66,up2=64,y=84,pitch=26,eye='angry',eave=(12,-22,0,18),ear=.4),D(up=-30,up2=-52,y=86,pitch=8,eye='angry',jaw=3,held=0,eave=(18,-38,8,-10),legs=1.3),D(up=14,up2=4,y=84,pitch=10,eye='angry',held=0,eave=(22,-58,16,-18),ic=.8),D(up=44,up2=34,y=80,pitch=6,eye='open',held=0,eave=(22,-63,3,-4),ic=.2,snow=1.7)]
    bare=[flap(k,eave=None,y=62) for k in (0,2)]
    w2=[D(eave=None,y=74,up=64,up2=74,fold=.3,pitch=-14,eye='angry',ear=.5),D(eave=None,y=84,up=78,up2=88,fold=.45,pitch=-20,eye='angry',jaw=2,ear=.9)]
    a2=[D(eave=None,x=8,y=60,up=56,up2=70,fold=.3,pitch=-34,sweep=.4,eye='angry',jaw=2,ear=.9),D(eave=None,x=20,y=42,up=34,up2=46,fold=.4,pitch=-48,sweep=.6,eye='angry',jaw=4,ear=1,legs=1.4),D(eave=None,x=12,y=50,up=-34,up2=-56,pitch=-12,eye='open',jaw=1),D(eave=None,x=2,y=64,up=30,up2=20,pitch=6)]
    hit=[D(x=-7,y=72,pitch=-18,roll=16,up=64,up2=76,ear=.7,eye='wide',jaw=3,eave=(2,-23,-10,-16),legs=1)]
    st=[D(eave=None,y=53,up=-18,up2=-62,fold=.25,roll=14,pitch=-6,eye='shut',ear=.8,jaw=2),D(eave=None,y=50,up=-30,up2=-70,fold=.3,roll=-14,pitch=4,eye='shut',ear=1,earz=-.3,jaw=1)]
    OE=(1,-19,0,0)
    de=[D(y=44,up=40,up2=30,fold=.3,eye='shut',ear=.6,held=0,eave=(2,-26,6,8),ic=.2),D(y=33,up=-24,up2=-70,fold=.7,pitch=4,eye='shut',ear=.9,held=0,eave=(1,-19,0,0),ic=.1),D(y=30,up=-46,up2=-86,fold=1,pitch=2,eye='open',ear=1,hy=28,hp=-8,held=0,eave=(1,-17,0,0),ic=.1)]
    return [('Idle','hovers, hugging its stolen roof',idle,'8 8 8 8'),('Fly','the roof swings behind',fly,'7 7 7 7'),('Warning 1','listens for whoever spoke',w1,'12 12 24'),('Attack 1','drops the eaves on them',a1,'6 6 6 22'),
        ('Idle, roofless','small and quick without it',bare,'7 7'),('Warning 2','climbs and draws in its wings',w2,'10 24'),('Attack 2','dives and bites',a2,'5 12 8 10'),
        ('Hit','',hit,'28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','dizzy, wings dragging',st,'14 14'),('Defeated','sits on what is left of its roof',de,'10 10 hold')]
NOTE="""## How it fights
- A big-eared bat that has torn the eaves off somebody's roof. It listens, then drops the whole thing on a target (Attack 1). Its ears turn first: that is the tell.
- Without the roof (`Idle, roofless`) it is faster and dives to bite (Attack 2), but every hit on it counts more.
- **The opening:** right after the drop, while it looks down at the roof.
- Later in a fight it can fly off and come back with a new piece of roof.

## Effects it needs, on their own layer (for "Draw battle effects")
- Sound rings arriving at its ears during the warning.
- Falling icicles and slates, a burst of snow and broken wood where the roof lands.
- Loose snow dust drifting off the roof while it flies.
"""
SEQ=[('Idle',0,None),('Fly',-.5,None),('Fly',-.5,None),('Fly',-.5,None),('Idle',0,None),('Warning 1',0,None),('Attack 1',0,'guard',4),('Idle, roofless',0,None),('Idle, roofless',0,None),('Warning 2',0,None),('Attack 2',-1.5,'hit',8),('Idle, roofless',1.6,None),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('eavesdrop','Eavesdrop','Snow foe. A bat that will not give the roof back. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(.88,.96,1.12),.6),seq=SEQ,fx=440)
