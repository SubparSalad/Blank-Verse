"""Rowing boat."""
from tk import *; import crew
PINE=Mat('2a1a12 4a2f1d 6c482a 8f653a b38650 d3ad76',bias=.10); PINEI=Mat('2a1a12 4a2f1d 6c482a 8f653a b38650 d3ad76',bias=-.03); OAK=Mat('20140f 3a2518 573821 754f2c 967044 b8935f'); GREY=Mat('2b2422 4a403b 6b5f55 8d8071 aea18d cfc4ac')
TEAL=Mat('10242a 1b3f47 2a5f66 3f8488 62a8a4 9ccfc2',bias=.06); CREAMP=Mat('5c4d42 8c7a66 bfae90 e2d4b2 f8efd2',bias=.10); REDP=Mat('33100f 5e1c18 8c2c22 b5452f d46a45 eda077',bias=.08)
K=1.24; LOCK=(4,0)
HULL=Hull([(x*K,h*K,k*K,s*K,m,q) for x,h,k,s,m,q in [(-66,14.5,1.5,23.5,2.2,2.0),(-50,19.5,-3,20,2.3,2.0),(-20,23.6,-6,16.8,2.4,2.0),(10,23.6,-6,16.8,2.3,2.0),(38,18,-4,20,2.0,1.9),(58,9.2,1,26,1.7,1.7),(70,3.2,8,31,1.5,1.5),(75,1.2,20,33.5,1.4,1.4)]])
SEATS=dict(bow=(42*K,14.5*K),mid=(-4*K,11.5*K),stern=(-46*K,13.5*K)); FLOOR=3.4
def lock(side): x=LOCK[0]*K; return A(x-14,float(HULL.sheer(x-14))+6.0,float(HULL.half(x-14))*side)
def oar(n,a,b,tw=0):
    """a: end of the handle, b: tip of the blade, both in n"""
    d=nrm(b-a); n.cone(a,a+d*9,1.35,1.35,PINE); n.cone(a+d*9,b-d*16,1.15,1.05,OAK.w(bias=.12)); R=aim(d,(0,math.cos(math.radians(tw)),math.sin(math.radians(tw)))) if abs(d[1])<.9 else aim(d); 
    n.plate(b-d*9,R,[(-1.2,-10),(-3.8,-3),(-4.2,8),(4.2,8),(3.8,-3),(1.2,-10)],.35,.5,PINE.w(bias=.14)); n.plate(b-d*2.6,R,[(-4.3,-1.6),(-4.3,1.7),(4.3,1.7),(4.3,-1.6)],.4,.6,TEAL)
def boat(p={},S=None):
    """p: y lift, pitch, roll, oars (None, 'in', or (sweep, height, feather) with height the blade tip above the water), rope"""
    n=N(S).at((0,p.get('y',0),0),rz(p.get('pitch',0))@rx(p.get('roll',0))); H=HULL; S=n.S
    H.put(n,planked(H,PINE,PINEI,n=6,bands=((.80,1.2,TEAL),(.735,.80,CREAMP),(-1,.26,REDP.w(bias=.0))),seed=2,line=.24,L=62,rib=13),'shell',1.9)
    H.put(n,woodgrain(OAK.w(bias=.06)),'rim',1.7,.6); H.put(n,boards(GREY,5,2,0,60),'floor',1.9,FLOOR)
    for x,y in SEATS.values(): w=float(H.half(x,y)); n.box((x,y,0),(5.2,1.1,w-1.4),.6,boards(OAK.w(bias=.05),5.2,0,2,999,off=2.6)); [n.box((x,y-2.4,z*(w-3.2)),(2.0,1.8,1.6),.4,OAK) for z in(1,-1)]
    x0=H.x0; n.box((x0+.6,float(H.sheer(x0))+.8,0),(1.5,1.1,float(H.half(x0))+1.0),.7,woodgrain(OAK.w(bias=.06),2)); n.box((x0+4,float(H.sheer(x0))-4.0,0),(4,1.0,float(H.half(x0))-3.4),.5,boards(OAK,4,0,2,999))
    xb=H.x1; n.chain([(x,float(H.keel(x))+.4,0) for x in np.linspace(xb-26,xb-.8,8)]+[(xb,30*K,0),(xb+.6,37*K,0)],[1.5]*7+[1.6,1.8,2.1],OAK.w(bias=.05),.6); n.ell((xb+.7,37.5*K,0),(2.4,1.8,2.4),OAK.w(bias=.08))
    for z in(1,-1):
        L=lock(z); n.box(L-A(0,4.6,0),(3.6,1.6,1.9),.7,OAK.w(bias=.06)); n.cone(L-A(0,5,0),L-A(0,2.4,0),1.0,.9,IRON); g=n.grp(); n.chain([L+A(-2.4,1.8,0),L+A(-1.7,-1.4,0),L+A(0,-2.2,0),L+A(1.7,-1.4,0),L+A(2.4,1.8,0)],[.75]*5,IRON,.2,g)
    n.ring((xb-5.4,31*K,0),(0,.25,1),2.8,.65,IRON)
    o=p.get('oars'); q={}
    if o=='in':
        for z in(1,-1): oar(n,A(-64,17+1.4*z,7*z),A(46,18.5+1.4*z,13*z),90)
    elif o:
        sw,ht,fe=o
        for z in(1,-1): L=lock(z); a=math.radians(sw); v=(ht-L[1])/66; c=math.sqrt(1-v*v); d=A(math.sin(a)*c,v,math.cos(a)*c*z); oar(n,L-d*25,L+d*66,fe); q[z]=n.P(L-d*22.5)
    r=p.get('rope')
    if r is not None:  # painter: tied up to the right, or coiled in the bow
        a=A(xb-5.4,28*K,0); n.curve([a,a+A(12,-14-r,2),a+A(22,-17-r,5),a+A(33,-10-r,7)],.85,.85,ROPE,12,.2)
    else:
        c=A(26*K,FLOOR+1.2,2); [n.ring(c+A(0,1.5*i,0),(0,1,0),6.2-.5*(i%2),.95,ROPE) for i in range(3)]; n.curve([c+A(5,3,3),c+A(12,6,2),A(xb-13,25*K,0),A(xb-5.4,28*K,0)],.75,.75,ROPE,8,.2)
    n.hand=q; return n
SZ=(240,150); FT=(116,46)
def pic(p={},yaw=10,water=0,**k): n=boat(p); b=shot(n,yaw=yaw,size=SZ,foot=FT,water=water,own=n.fr,**k); b.n=n; b.yaw=yaw; return b
def rowed(p,yaw,lean,who='dock_worker',bend=0,**k):
    b=pic(p,yaw); n=b.n; ch=dict(crew.cast(who)); f=n.P((SEATS['mid'][0],FLOOR+1,0)); hip=SEATS['mid'][1]-FLOOR+4.6; B=fk_hip(ch)
    H={z:ry(-yaw)@(n.hand[z]-f) for z in(1,-1)}; pose=dict(yaw=yaw+180,bob=hip-B,lean=lean,fR=(.80,.05,.20),fL=(.80,.05,.20),kR=(.35,1,.2),kL=(.35,1,.2),eR=(-.7,-.5,.6),eL=(-.7,-.5,.6),norope=1,**k)
    return crew.board(b,ch,crew.reach(ch,pose,tR=H[-1],tL=H[1]),f)
def fk_hip(ch): import folk; b=dict(folk.BODY[ch['body']]); b.update(ch.get('bodyx',{})); return b['hip']

FRONT={'side':lambda x,y,z:z>9,'down':lambda x,y,z:x>6,'up':lambda x,y,z:x<-16}
def pack(b,t=0,view='side',lapped=True):
    r=dict(img=done(b),front=front(b,FRONT[view]),pts={k:[round(float(v),1) for v in b.px(ry(-b.yaw)@b.n.P((x,FLOOR+1,0)))[:2]] for k,(x,y) in SEATS.items()})
    if lapped: r['water']=lap(b,t,seed=3)
    return r
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
ROCK=[dict(pitch=1.1,roll=1.2,y=0),dict(pitch=.3,roll=-.8,y=.9),dict(pitch=-1.1,roll=-1.4,y=.1),dict(pitch=-.3,roll=.9,y=-.9)]
def rock(yaw,**k): return [lambda i=i:pack(pic(dict(ROCK[i],**k),yaw),i,view(yaw)) for i in range(4)]
STROKE=[(38,-5,0,30,dict(pitch=-.6,y=0)),(6,-7,0,2,dict(pitch=.6,y=.4)),(-32,-4,0,-24,dict(pitch=1.2,y=.7)),(-33,17,80,-20,dict(pitch=.6,y=.3)),(4,20,80,8,dict(pitch=0,y=0)),(36,16,50,27,dict(pitch=-.6,y=-.3))]
def row(yaw,i,who='dock_worker'):
    sw,ht,fe,ln,m=STROKE[i]; b=rowed(dict(m,oars=(sw,ht,fe)),yaw,ln,who,brow=-1 if i in(1,2) else 0,hpitch=ln*.5); return pack2(b,i,view(yaw))
def pack2(b,t,v): return dict(img=done(b),water=lap(b,t,seed=3))
def drip(yaw): return [lambda i=i:row(yaw,i) for i in range(6)]
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='rowing-boat','Rowing boat',(38,92,98),SZ,FT,2
WHAT='A clinker rowing boat with two oars and three benches. It carries three people. The rower shown is the dock worker; any other townsperson can be put in his place with one word in skiff.py.'
BESIDE=[('dock-worker','01_stand_down_1')]
ROUGH='- Still rough: the bow of the boat turned over floats a little above the sand, so set it on a trestle or a tuft of grass.\n'
ROWS=[('Afloat side',rock(10,oars='in'),'16 16 16 16','sea'),('Afloat down',rock(90,oars='in'),'16 16 16 16','sea'),('Afloat up',rock(-90,oars='in'),'16 16 16 16','sea'),
 ('Rowed side',drip(10),'9 9 14 7 7 7','sea'),('Rowed down',drip(90),'9 9 14 7 7 7','sea'),('Rowed up',drip(-90),'9 9 14 7 7 7','sea'),
 ('Tied up',rock(10,oars='in',rope=0),'20 20 20 20','sea'),('Someone steps in',[lambda i=i:pack(pic(dict(oars='in',**[dict(roll=9,y=-2.6),dict(roll=-6,y=-1.2),dict(roll=3,y=-2.0)][i]),10),i) for i in range(3)],'10 10 12','sea'),
 ('Pulled up on the shore',[lambda:pack(pic(dict(oars='in',roll=11,y=8.4,pitch=.6),10,water=None),0,lapped=False),lambda:pack(pic(dict(oars='in',roll=6,y=8,pitch=.6),60,water=None),0,'down',False)],'60 60'),
 ('Turned over to dry',[lambda:dict(img=done(turned(10))),lambda:dict(img=done(turned(55)))],'60 60')]
def turned(yaw):
    n=N(None).at((0,31.5,0),rx(176)); H=HULL; P,R_=PINE.w(bias=-.08,gain=.78),REDP.w(bias=-.06,gain=.72)      # seen from below, so the light falls on it full
    H.put(n,planked(H,P,PINEI,n=6,bands=((.80,1.2,TEAL.w(gain=.85)),(.735,.80,CREAMP.w(gain=.85)),(-1,.26,R_)),seed=2,line=.24,L=62),'shell',1.9); H.put(n,woodgrain(OAK.w(bias=.06)),'rim',1.7,.6); xb=H.x1
    n.chain([(x,float(H.keel(x))-.6,0) for x in np.linspace(H.x0+6,xb-.8,22)]+[(xb,30*K,0)],[1.5]*23,OAK.w(bias=.02),.6); return shot(n,yaw=yaw,size=SZ,foot=FT)
CLIP=[('Afloat side',2,0),('Rowed side',4,9),('Someone steps in',2,0),('Rowed down',3,0)]
if __name__=='__main__':
    import tsheet; tsheet.make('skiff')
