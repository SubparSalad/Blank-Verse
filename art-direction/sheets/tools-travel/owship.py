"""The ship as it shows on the overworld: the same ship as the sailing-ship sheet, drawn small and chunky, in eight directions."""
from tk import *; import ship as S_, tsheet
HULL=Hull([(x*.245,h*.30,k*.30,s*.29,m,q) for x,h,k,s,m,q in [(-142,27,6,90,2.6,2.2),(-118,42,-8,84,2.5,2.1),(-84,51,-18,76,2.5,2.1),(-62,54,-20,62,2.5,2.1),(-40,56,-22,50,2.5,2.1),(10,57,-22,48,2.5,2.1),(60,49,-20,53,2.3,2.0),
    (96,35,-14,64,1.9,1.8),(122,18,-4,72,1.6,1.6),(138,5,10,78,1.4,1.4),(144,2.4,44,80,1.4,1.4)]])
CANVAS,BAND,TEAL,OCHRE=S_.CANVAS,S_.BAND,S_.TEAL,S_.OCHRE
FOAM=Mat('7fb0b4 a8cccb c4e0da dcefe8 f2fbf4',bias=.55,gain=.3)
PITCH=25; SZ=(120,120); FT=(60,36)
DIRS=[('east',6),('south-east',45),('south',90),('south-west',135),('west',174),('north-west',-135),('north',-90),('north-east',-45)]
BRACE={6:-52,45:-62,90:-20,135:20,174:52,-135:-52,-90:-20,-45:-30}
def hs(x): return float(HULL.sheer(x))
def hw(x): return float(HULL.half(x))
def sail(s,x,yt,yb,wt,wb,t,band,furled):
    ph=t*math.pi/2
    s.cone((x+1,yt,-wt-2),(x+1,yt,wt+2),1.0,1.0,woodgrain(OAK_,2))
    if furled:
        s.chain([(x+1.5,yt-1.4,u*wt) for u in np.linspace(-1,1,6)],[1.7,2.3,2.0,2.3,2.0,1.6],CANVAS,k=1.0); return
    Nu,Nv=7,7; G=np.zeros((Nv,Nu,3))
    for i in range(Nv):
        v=i/(Nv-1)
        for j in range(Nu):
            u=j/(Nu-1)*2-1; w=wt+(wb-wt)*v
            G[i,j]=(x+1+(5.5+.8*math.sin(ph+v*2.5))*(1-.7*u*u)*math.sin(math.pi*min(1,v*.84+.08)),yt-v*(yt-yb)+(1-u*u)*2.4*v**3,u*w)
    if band:
        y0,y1=yt-(yt-yb)*.70,yt-(yt-yb)*.46
        m=CANVAS.w(lambda l,q,nn:(l,[((q[:,1]>y0)&(q[:,1]<y1),BAND)]))
    else: m=CANVAS
    s.sheet(G,.8,m,k=.4)
OAK_=S_.OAK.w(bias=.16)
def ship_(p):
    n=N().at((0,p.get('y',0),0),rz(p.get('pitch',0))@rx(p.get('roll',0))); H=HULL; t=p.get('t',0); f=p.get('furled',False); br=p.get('brace',-40)
    H.put(n,planked(H,S_.WALNUT,S_.INSIDE,n=4,bands=((.80,1.2,S_.TRIM),(.62,.80,S_.WINE)),seed=11,line=.14,L=40,rib=9,joint=0),'shell',1.2)
    H.put(n,woodgrain(OAK_),'rim',1.2,.6); H.put(n,boards(S_.PINE,3,2,0,30),'floor',1.0,8.0)
    n.box((-24,12,0),(8,5,hw(-24)-.8),.6,S_.WALNUT.w(bias=.18)); n.box((-24,17.2,0),(9,.8,hw(-24)-.4),.3,boards(S_.PINE,3,2,0,999))
    n.box((HULL.x0-.2,hs(HULL.x0)-5,0),(.8,4,hw(HULL.x0)-1.2),.3,S_.WALNUT.w(bias=.12))
    for z in (-4,0,4): n.box((HULL.x0-1.2,hs(HULL.x0)-6,z),(.4,1.6,1.1),.2,S_.LIT)
    n.ell((HULL.x0-.5,hs(HULL.x0)+4,0),2.0,OCHRE)
    MX,FX=-8.0,13.0; MT,FT_=66.0,59.0
    for x,top,r in ((MX,MT,1.6),(FX,FT_,1.45)):
        n.cone((x,8,0),(x,top,0),r,r*.7,woodgrain(OAK_,1))
    n.cone((31,17,0),(47,24,0),1.3,.8,woodgrain(OAK_,0))
    n.cone((FX,FT_,0),(46,24,0),.45,.45,ROPE); n.cone((MX,MT,0),(HULL.x0+3,hs(HULL.x0),0),.45,.45,ROPE)
    s=n.at((FX,0,0),ry(br)); sail(s,0,37,19,13,14,t,True,f); sail(s,0,51,40,9,12,t,False,f)
    g=n.at((MX,0,0),ry(p.get('swing',-16)))                                      # the gaff sail
    g.cone((-1,17,0),(-27,20,0),1.0,.9,woodgrain(OAK_,0))
    if f: g.chain([(-2,19,0),(-10,20.5,0),(-18,21.5,0),(-25,21,0)],[1.8,2.4,2.2,1.6],CANVAS,k=1.0)
    else:
        T,C,Th,Pk=A(-2,18,0),A(-25,21,0),A(-2,45,0),A(-21,57,0); G=np.zeros((7,7,3))
        for i in range(7):
            v=i/6
            for j in range(7):
                u=j/6; q_=(T*(1-u)+C*u)*(1-v)+(Th*(1-u)+Pk*u)*v
                G[i,j]=q_+A(0,0,-(4+.7*math.sin(t*math.pi/2+v*3))*math.sin(math.pi*u)*math.sin(math.pi*(v*.9+.05)))
        g.sheet(G,.8,CANVAS,k=.4)
        g.cone((-2,45,0),(-21,57,0),1.0,.8,woodgrain(OAK_,0))
        J=np.array([[A(FX+2,51,0)*(1-v)+A(44,24,0)*v,(A(FX+2,51,0)*(1-v)+A(24,22,4)*v)] for v in np.linspace(.05,1,6)])
        Gj=np.array([[a*(1-u)+b*u+A(0,0,3*math.sin(math.pi*u)*v) for u in np.linspace(0,1,5)] for (a,b),v in zip(J,np.linspace(.05,1,6))])
        n.sheet(Gj,.8,CANVAS,k=.4)
    ph=t*math.pi/2
    for x,top,L,h,m in ((MX,MT,17,6.0,TEAL),(FX,FT_,10,4.0,OCHRE)):
        G=np.zeros((3,7,3))
        for i in range(7):
            u=i/6
            for k in range(3): G[k,i]=(x+1+u*L*(.55 if f else 1),top+1.5-u*(6 if f else 1)+math.sin(u*5-ph)*1.2*u+h*.5*(1-u*.8)*(1-k),math.sin(u*5-ph+1)*1.6*u)
        n.sheet(G,.9,m,k=.3)
    return n
def wake(yaw,t):
    """broken foam behind the stern and a curl at the bow, on the water's own layer"""
    n=N(); x0=HULL.x0; rg=np.random.default_rng(7+t)
    for k,(z_,spread) in enumerate(((1,1),(-1,1))):
        for i in range(7):
            u=(i+(t%4)*.25)/7; x=x0-1-u*30; z=z_*(5+u*13*spread)
            if rg.uniform()<.82: n.ell((x,.4,z),(2.6*(1-u*.5),.5,.9),FOAM)
        for i in range(4):
            u=(i+(t%4)*.25)/4; x=30-u*18; n.ell((x,.4,z_*(hw(x)+2+u*5)),(2.2*(1-u*.4),.5,.8),FOAM)
    b=shot(n,yaw=yaw,pitch=PITCH,size=SZ,foot=FT,line=(99,99),cover=.3); return b
def draw(p,yaw,wk=True):
    n=ship_(dict(p,brace=BRACE[yaw])); b=shot(n,yaw=yaw,pitch=PITCH,size=SZ,foot=FT,water=0,own=n.fr,line=(2.6,1.4)); img=S_.despeck(done(b),6)
    w=lap(b,p.get('t',0),seed=13,deep=2)
    if wk:
        k=wake(yaw,p.get('t',0)); m=k.al&(img[...,3]==0)&(w[...,3]==0); w[m]=k.img[m]
    return dict(img=img,water=w)
RUN=[dict(pitch=1.2,roll=2,y=0),dict(pitch=.2,roll=1.2,y=.7),dict(pitch=-1.2,roll=2,y=0),dict(pitch=-.2,roll=2.8,y=-.6)]
def sailing(yaw,i): return draw(dict(RUN[i],t=i),yaw)
def stopped(yaw,i): return draw(dict(pitch=(0,.3)[i],roll=(1.4,-1.4)[i],y=(0,.6)[i],t=i*2,furled=True),yaw,False)
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='overworld-ship','Overworld ship',(34,92,96),SZ,FT,4
WHAT='The sailing ship drawn small for the overworld, in eight directions, sailing (with its wake) and stopped with the sails furled.'
BESIDE=[]
ROUGH='- `water/` holds the broken water line and the wake, without outline, to lay over or under the ship.\n'
ROWS=[('Sailing '+n,[lambda i=i,y=y:sailing(y,i) for i in range(4)],'10 10 10 10','sea') for n,y in DIRS]+[
      ('Stopped, '+', '.join(n for n,y in DIRS[a:a+4]),[lambda y=y,i=i:stopped(y,i) for n,y in DIRS[a:a+4] for i in (0,1)],' '.join(['30']*8),'sea') for a in (0,4)]
CLIP=[('Sailing east',5,3),('Sailing south-east',4,0),('Sailing south',3,0),('Sailing west',5,-3),('Sailing north',3,0)]
LZ,CK=4,5
