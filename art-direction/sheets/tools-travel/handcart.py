"""Handcart: two wheels, a plank bed and two shafts. The merchant pulls it."""
from tk import *; import crew, goods, carts
from carts import wheel,side_boards,end_board,BED,WOODW,IRONM
R=26.; SZ=(244,184); FT=(112,36); WHO='merchant'; DIST=6.8
def load(n,kind):
    if kind=='full':
        goods.crate(n,(-20,36,4),(12,10,13),4); goods.sack(n,(10,36,9),.9); goods.sack(n,(24,36,-6),.85,40,goods.SACK2)
        goods.barrel(n,(2,36,-10),10,26); goods.sack(n,(-18,56,2),.8,-20,goods.SACK2)
        n.curve([(-32,38,23),(-20,68,8),(2,66,-2),(20,56,6),(32,40,23)],.75,.75,ROPE,14,.2)
    if kind=='half': goods.crate(n,(-20,36,4),(12,10,13),4); goods.sack(n,(10,36,6),.9)
def cart(p={},S=None):
    """p: turn (wheels), tip (degrees, nose up positive), load ('full','half','')"""
    tip=p.get('tip',0); base=N(S); n=base.at((0,R,0),rz(tip)).at((0,-R,0))
    n.box((0,33,0),(36,2.4,22),.6,boards(BED,5.5,2,0,999))
    for z in (-22,22): side_boards(n,-36,36,35,15,z)
    end_board(n,35.4,35,14,21)
    if p.get('gate',True): end_board(n,-35.4,35,12,21)
    n.box((0,29,0),(3,2.4,26),.6,WOODW); n.cone((0,R,-30),(0,R,30),2.0,2.0,IRONM)
    for z in (-28,28):
        wheel(n,(0,R,z),R,p.get('turn',0))
        n.chain([(24,32,z*.6),(40,35,z*.62),(66,42,z*.56),(84,46,z*.54)],[2.4,2.2,1.9,1.7],woodgrain(WOODW.w(bias=.14),0),.5)
        n.cone((76,44.7,z*.55),(86,46.4,z*.54),2.3,2.3,LEATHER)
        n.cone((42,33,z*.6),(47,10,z*.62),2.0,1.6,WOODW)
    n.cone((44,35,-18),(44,35,18),1.8,1.8,WOODW)
    load(n,p.get('load','full'))
    return n
PARK=-12
def pic(p={},yaw=10): return carts.shot_(cart(p),yaw,SZ,FT)
FRONT={'side':lambda x,y,z:z>9,'down':lambda x,y,z:x>60,'up':lambda x,y,z:x<-30}
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
def pts(b): return dict(puller=[round(float(c),1) for c in b.px(b.n.P((66,0,0)))[:2]],rider=[round(float(c),1) for c in b.px(b.n.P((-6,36,0)))[:2]])
def pulled(yaw,i,load_='full'):
    b=pic(dict(turn=-15*i,load=load_),yaw); po=carts.walkposes(WHO,yaw,DIST,lean=12,bob=.8)[i]
    r=carts.puller(b,WHO,po,(66,0,0),((66,45,15.5),(66,45,-15.5)),yaw)
    return dict(img=done(r),front=front(b,FRONT[view(yaw)]),pts=pts(b))
def alone(p,yaw=10,v='side'):
    b=pic(p,yaw); return dict(img=done(b),front=front(b,FRONT[v]),pts=pts(b))
def loading(i):
    """the merchant lifts a sack into the parked cart"""
    b=pic(dict(tip=PARK,load='half'),10); n=b.n
    c=[(-68,14,12),(-62,44,12),(-40,62,10),(-20,50,4)][i]
    base=N(n.S)
    goods.sack(base,c,.8,10,goods.SACK2)
    b=carts.shot_(n,10,SZ,FT)
    xs=[-70,-64,-52,-46][i]; ln=[34,8,2,16][i]
    ch=dict(crew.cast(WHO))
    pose=dict(lean=ln,bob=[-9,-2,0,-1][i],fR=(.22,0,.2),fL=(-.22,0,.2),kR=(1,.1,.3),kL=(1,.1,.3),eR=(-.6,-.5,.8),eL=(-.6,-.5,.8))
    base_=A(*c)
    r=carts.puller(b,WHO,pose,(xs,0,4),(base_+A(-4,12,11),base_+A(-4,12,-11)),10)
    return dict(img=done(r),pts=pts(b))
def tipped(i):
    n=cart(dict(tip=[18,38][i],load='',gate=False)); g=N(n.S)
    if i==0: goods.sack(g,(-44,18,4),.9,20); goods.crate(n,(-20,36,4),(12,10,13),4); goods.barrel(n,(2,36,-10),10,26)
    else:
        goods.sack(g,(-60,0,10),.9,30); goods.sack(g,(-74,0,-8),.85,-40,goods.SACK2); goods.barrel(g,(-46,0,-6),10,26,True,40); goods.crate(g,(-84,0,12),(12,10,13),24)
    b=carts.shot_(n,10,SZ,FT); return dict(img=done(b))
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='handcart','Handcart',(122,78,30),SZ,FT,2
LZ=1
WHAT='A two-wheeled handcart with a plank bed, pulled by the merchant. Six spokes, fifteen degrees a drawing; move it 6.8 pixels a drawing so feet and wheels do not slide.'
BESIDE=[('merchant','01_stand_down_1')]
ROWS=[('Pulled side',[lambda i=i:pulled(10,i) for i in range(4)],'10 10 10 10'),('Pulled down',[lambda i=i:pulled(90,i) for i in range(4)],'10 10 10 10'),('Pulled up',[lambda i=i:pulled(-90,i) for i in range(4)],'10 10 10 10'),
 ('Pulled empty',[lambda i=i:pulled(10,i,'') for i in range(4)],'10 10 10 10'),
 ('Parked',[lambda:alone(dict(tip=PARK)),lambda:alone(dict(tip=PARK,load='half')),lambda:alone(dict(tip=PARK,load='')),lambda:alone(dict(tip=PARK),90,'down'),lambda:alone(dict(tip=PARK),-90,'up')],'60 60 60 60 60'),
 ('Loading a sack',[lambda i=i:loading(i) for i in range(4)],'16 14 16 24'),
 ('Tipping out',[lambda i=i:tipped(i) for i in range(2)],'12 40')]
CLIP=[('Pulled side',5,6.8),('Loading a sack',2,0),('Pulled down',3,0)]
if __name__=='__main__':
    import tsheet; tsheet.make('handcart')
