"""Flat pole ferry: a plank deck with rails, a ramp at each end and cargo. The ferryman poles from the stern."""
from tk import *; import crew, goods, skiff
HULLM=Mat('1c1210 2e1e17 453020 5f4329 7c5a36 9a754a',bias=.10); DECK=Mat('2e241e 4a3b30 68554a 8a7462 a8937a c6b296',bias=.06)
RAIL=Mat('20140f 3a2518 573821 754f2c 967044 b8935f',bias=.14); BAND=Mat('33100f 5e1c18 8c2c22 b5452f d46a45 eda077',bias=.06); IRONM=goods.HOOP
L,W,DY=136.,46.,14.
SEATS=dict(aft=(-64.,0),mid=(-4.,6),fore=(64.,0),man=(-108.,22))
def ramp(n,s,state):
    """s: 1 right end, -1 left end. state: up, half, down"""
    ang=dict(up=54,half=22,down=-15)[state]; m=n.at((s*(L+4),DY-1,0),rz(s*ang))
    deck=boards(DECK.w(bias=.10),7,0,2,999,off=3)
    m.box((s*25,0,0),(25,1.7,36),.7,deck)
    for x in (9,21,33,45): m.box((s*x,2.3,0),(1.6,.9,35),.4,RAIL)
    for z in (-34,34): m.box((s*25,0.6,z),(25.5,2.6,2.2),.6,RAIL)
    for z in (-37,37):
        tip=m.P((s*47,1.5,z*.94)); top=n.P((s*(L-6),DY+40,z*1.14))
        sag=0 if state=='up' else 2.5
        a,b=n.inv(top),n.inv(tip); n.curve([a,(a+b)/2+A(0,-sag,0),b],.75,.75,ROPE,8,.2)
        m.ring((s*47,1.5,z*.94),(0,0,1),2.2,.8,IRONM)
def ferry(p={},S=None):
    n=N(S).at((0,p.get('y',0),0),rz(p.get('pitch',0))@rx(p.get('roll',0)))
    side=boards(HULLM,7,1,0,58,seed=4)
    for z in (-W,W):
        n.plate((0,0,z),I3,[(-L-8,DY-2),(-L+12,-10),(L-12,-10),(L+8,DY-2),(L+8,DY+1),(-L-8,DY+1)],3.0,.9,side)
        n.cone((-L-8,DY+1,z+3.4*np.sign(z)),(L+8,DY+1,z+3.4*np.sign(z)),2.2,2.2,woodgrain(RAIL,0))
        n.box((0,3.2,z+3.2*np.sign(z)),(L-4,1.8,.9),.4,BAND)
        for x in range(-112,113,32): n.box((x,3,z+3.6*np.sign(z)),(1.6,9,1.2),.5,RAIL)
    for s in (-1,1):
        a,b,c,d=A(s*(L+8),DY,-W),A(s*(L+8),DY,W),A(s*(L-12),-10,W),A(s*(L-12),-10,-W)
        m=boards(HULLM.w(bias=.14),7,2,1,999); n.tri(a,b,c,1.4,m); n.tri(a,c,d,1.4,m)
    n.box((0,DY-3,0),(L+4,3,W-1),.6,boards(DECK,8,0,2,70,seed=2))
    for z in (-W+2,W-2):
        xs=(-116,-70,-23,23,70,116)
        for x in xs:
            n.box((x,DY+13,z),(2.2,13.5,2.2),.7,woodgrain(RAIL,1)); n.ell((x,DY+28,z),(3.0,2.0,3.0),RAIL.w(bias=.22))
        for y in (25,13):
            n.cone((-116,DY+y,z),(116,DY+y,z),1.6,1.6,woodgrain(RAIL,0))
        for x in (-L+6,L-6):
            n.box((x,DY+20,z*1.04),(2.8,21,2.8),.8,woodgrain(RAIL,1)); n.ell((x,DY+42,z*1.04),(3.6,2.6,3.6),BAND)
    ramp(n,-1,p.get('left','up')); ramp(n,1,p.get('right','up'))
    for x in (-126,126):
        n.cone((x,DY,0),(x,DY+9,0),3.0,2.6,IRONM); n.ell((x,DY+10,0),(4.2,2.0,4.2),IRONM)
    for i in range(3): n.ring((104,DY+1.4+1.7*i,-20),(0,1,0),9-.8*(i%2),1.15,ROPE)
    g=p.get('cargo','load')
    if g in ('load','more'):
        goods.crate(n,(-28,DY,-20),(14,13,13),8); goods.crate(n,(-28,DY+26,-20),(10,9,10),-12)
        goods.barrel(n,(2,DY,-24)); goods.barrel(n,(27,DY,-22))
        goods.sack(n,(54,DY,-22),1.05); goods.sack(n,(72,DY,-16),.9,30,goods.SACK2)
    if g=='more': goods.barrel(n,(112,DY,4),13,30,True,p.get('turn',0))
    return n
SZ=(452,224); FT=(204,58)
def pic(p={},yaw=10,water=0,**k):
    n=ferry(p); b=shot(n,yaw=yaw,size=SZ,foot=FT,water=water,own=n.fr,**k); b.n=n; b.yaw=yaw; return b
def V(b,p): return ry(-b.yaw)@b.n.P(p)
def aboard(b,pose,at,tR=None,tL=None,who='ferryman'):
    ch=dict(crew.cast(who)); f=b.n.P(at); pose=dict(pose); pose.setdefault('norope',1)
    if tR is not None or tL is not None: pose=crew.reach(ch,pose,tR=None if tR is None else V(b,tR)-ry(-b.yaw)@f,tL=None if tL is None else V(b,tL)-ry(-b.yaw)@f)
    else: pose['held']=None
    r=crew.board(b,ch,pose,f); r.px,r.n,r.yaw=b.px,b.n,b.yaw; return r
# one push of the pole: (where its foot is, the upper hand, lean, drop of the hips)
POLE=[((-70,-6),(-88,80),2,-1),((-96,-8),(-84,76),12,-3),((-124,-8),(-80,68),22,-5),((-152,-7),(-84,60),30,-8),((-142,12),(-92,66),14,-4),((-100,22),(-90,78),0,0)]
ZM,ZP=24.,37.
def polepic(p,i,yaw=10,man=True):
    (wx,wy),(hx,hy),ln,bob=POLE[i]; b0=pic(p,yaw); n=b0.n
    w=A(wx,wy,63); h=A(hx,hy,ZP); d=nrm(h-w); top=h+d*22
    n.cone(w,top,1.7,1.4,woodgrain(RAIL.w(bias=.2),1)); n.cone(w,w+d*7,2.2,2.2,IRONM)
    b=shot(n,yaw=yaw,size=SZ,foot=FT,water=0,own=n.fr); b.n=n; b.yaw=yaw
    if not man: return b
    low=h-d*19
    pose=dict(yaw=yaw+8,lean=ln,bob=bob,fR=(-.26,0,.16),fL=(.30,0,.16),eR=(-.5,-.6,.8),eL=(-.5,-.6,.8),mouth='flat' if i in (2,3) else 'smile',brow=1 if i in (2,3) else 0)
    return aboard(b,pose,(-104,DY+1,ZM),tR=h+A(0,0,-1),tL=low+A(0,0,-2))
FRONT={'side':lambda x,y,z:z>39,'down':lambda x,y,z:x>112,'up':lambda x,y,z:x<-112}
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
def pk(b,t): return dict(img=done(b),water=lap(b,t,seed=9,deep=3))
def pack(b,t,v='side'):
    return dict(img=done(b),water=lap(b,t,seed=9,deep=3),front=front(b,FRONT[v]),pts={k:[round(float(c),1) for c in b.px(ry(-b.yaw)@b.n.P((x,DY+1,z)))[:2]] for k,(x,z) in SEATS.items()})
BOB=[dict(pitch=.3,roll=.5,y=0),dict(pitch=0,roll=-.4,y=.6),dict(pitch=-.3,roll=-.6,y=0),dict(pitch=0,roll=.4,y=-.6)]
def poling(yaw,i):
    p=dict(BOB[i%4],cargo='load'); v=view(yaw); b=polepic(p,i,yaw)
    r=pack(b,i,v); return r
def rest(i,p):
    b0=pic(p,10); n=b0.n
    w=A(-96,DY,34); h=A(-92,DY+66,30); d=nrm(h-w); n.cone(w,h+d*46,1.7,1.4,woodgrain(RAIL.w(bias=.2),1)); n.cone(w,w+d*7,2.2,2.2,IRONM)
    b=shot(n,yaw=10,size=SZ,foot=FT,water=0,own=n.fr); b.n=n; b.yaw=10
    pose=dict(yaw=22+(i==2)*30,lean=-2,bob=-1+(i==1),eR=(-.5,-.7,.7),eL=(-.5,-.7,.7),fR=(-.14,0,.16),fL=(.14,0,.16),eye='happy' if i==3 else 'open' if False else None,hL=(.10,-.86,-.22))
    pose={k:v for k,v in pose.items() if v is not None}
    return aboard(b,pose,(-106,DY+1,ZM),tR=h+A(-2,0,0))
def moored(i): return pack(rest(i,dict(BOB[i],right='down',cargo='load')),i)
def lowering(i): return pack(rest(0,dict(BOB[i],right=['up','half','down'][i],cargo='load')),i)
def ramp_y(x):
    a=math.radians(15); d=(x-(L+4))/math.cos(a); return max(0.,DY+1-max(0,d)*math.sin(a)) if d>0 else DY+1
def rolling(i):
    bx=[178,162,146,120][i]; turn=[0,66,132,210][i]
    b0=pic(dict(BOB[i],right='down',cargo='load'),10); n=b0.n
    goods.barrel(n,(bx,ramp_y(bx)-.5,4),13,30,True,turn)
    n.cone((-112,DY+2.5,-37),(14,DY+2.5,-37),1.7,1.4,woodgrain(RAIL.w(bias=.2),0)); n.cone((-112,DY+2.5,-37),(-104,DY+2.5,-37),2.2,2.2,IRONM)
    b=shot(n,yaw=10,size=SZ,foot=FT,water=0,own=n.fr); b.n=n; b.yaw=10
    ch_x=bx+[28,29,28,30][i]; fy=ramp_y(ch_x)
    pose=dict(yaw=190,lean=[26,30,28,20][i],bob=-7,fR=[(.30,.0,.18),(-.20,.06,.18),(-.30,0,.18),(.10,0,.18)][i],fL=[(-.28,0,.18),(.30,0,.18),(.12,.05,.18),(-.26,0,.18)][i],kR=(1,.1,.3),kL=(1,.1,.3),eR=(-.6,-.6,.7),eL=(-.6,-.6,.7),brow=-1)
    by=ramp_y(bx)+13
    return aboard(b,pose,(ch_x,fy,4),tR=(bx+10,by+9,14),tL=(bx+10,by+9,-6),who='dock_worker')
# ---------------------------------------------------------------- the sheet
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='ferry','Flat pole ferry',(116,70,34),SZ,FT,2
LZ=1
WHAT='A flat ferry with a plank deck, two rails, a ramp at each end and cargo. The ferryman poles from the stern; a dock worker rolls a barrel aboard.'
BESIDE=[('ferryman','01_stand_down_1')]
ROWS=[('Poling side',[lambda i=i:poling(10,i) for i in range(6)],'12 12 14 18 12 12','sea'),
 ('Poling down',[lambda i=i:poling(90,i) for i in range(6)],'12 12 14 18 12 12','sea'),
 ('Poling up',[lambda i=i:poling(-90,i) for i in range(6)],'12 12 14 18 12 12','sea'),
 ('Moored, ramp down',[lambda i=i:moored(i) for i in range(4)],'30 30 40 30','sea'),
 ('Lowering the ramp',[lambda i=i:lowering(i) for i in range(3)],'14 10 24','sea'),
 ('Rolling a barrel aboard',[lambda i=i:pack(rolling(i),i) for i in range(4)],'14 14 14 24','sea'),
 ('Empty',[lambda:pack(pic(dict(cargo='',left='down',right='down'),10),0),lambda:pack(pic(dict(cargo=''),90),0,'down'),lambda:pack(pic(dict(cargo=''),-90),0,'up')],'60 60 60','sea')]
CLIP=[('Poling side',4,6),('Lowering the ramp',2,0),('Rolling a barrel aboard',3,0),('Poling down',2,0)]
CK=2
if __name__=='__main__':
    import tsheet; tsheet.make('ferry')
