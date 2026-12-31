"""Farm cart: two tall wheels, a slatted bed and shafts, with the cart horse in harness. Loads of hay or sacks."""
from tk import *; import crew, goods, carts, harness
from carts import wheel,side_boards,end_board,BED,WOODW,IRONM
R=32.; SZ=(332,212); FT=(128,44); WHO='elder_man'; DIST=8.4; HX=116
STRAW=Mat('2a1c06 48330c 6c4e14 926e1e b69030 d4ae40 ecce62',bias=-.02,gain=.92)
def straw(seed=0):
    def p(l,q,n):
        x,y,z=q[:,0],q[:,1],q[:,2]
        a=noise(np.stack([x*.55+y*.3,y*.09+seed,z*.55],-1),1.,seed)-.5; b=noise(np.stack([x*.10,y*.6+x*.25,z*.5],-1),1.,seed+3)-.5
        return l+a*.62+b*.34
    return STRAW.w(p)
def hay(n,c,size=(52,24,30),seed=2,lumps=True):
    c=A(*c); g=n.grp(); m=straw(seed); rg=np.random.default_rng(seed)
    parts=((0,0,0,1.0),(-.55,-.28,.12,.66),(.55,-.3,-.1,.64),(-.2,.36,-.1,.66),(.28,.3,.18,.58),(-.75,-.45,0,.42),(.76,-.45,.05,.42))
    for i,(dx,dy,dz,s) in enumerate(parts if lumps else parts[:3]):
        n.ell(c+A(dx*size[0],dy*size[1],dz*size[2]),(size[0]*s*.82,size[1]*s,size[2]*s),m,k=5,g=g)
    for i in range(64):
        u=rg.uniform(0,6.283); v=rg.uniform(-.25,1.0); d=A(math.cos(u)*math.sqrt(1-v*v),v,math.sin(u)*math.sqrt(1-v*v))
        p=c+d*A(size[0]*.80,size[1]*(1.02 if v>.3 else .9),size[2]*.95); t=nrm(d+A(rg.uniform(-.8,.8),rg.uniform(-.9,.3),rg.uniform(-.8,.8)))
        n.cone(p-t*2,p+t*rg.uniform(3,8),.75,.45,STRAW.w(bias=.10+rg.uniform(-.2,.14)))
def bed_load(n,kind):
    if kind=='hay': hay(n,(-8,74,0))
    if kind=='sacks':
        for i,(x,y,z,t) in enumerate(((-40,48,-12,10),(-40,48,12,-20),(-16,48,-14,40),(-14,48,12,0),(10,48,-10,-10),(12,48,13,25),(34,48,0,60),(-28,68,0,15),(-2,68,2,-35),(22,67,-2,5))):
            goods.sack(n,(x,y,z),1.1,t,goods.SACK if i%3 else goods.SACK2)
def cart(p={},S=None,pole=True):
    """p: turn, tip (nose up positive), load ('hay','sacks','')"""
    tip=p.get('tip',0); n=N(S).at((0,R,0),rz(tip)).at((0,-R,0))
    n.box((-4,45,0),(58,2.6,28),.6,boards(BED,6,2,0,999))
    for z in (-28,28): side_boards(n,-62,54,47,24,z,posts=4,lean=6)
    end_board(n,53.6,47,20,27)
    if p.get('gate',True): end_board(n,-61.6,47,17,27)
    for z in (-33,33): n.cone((-64,73,z*1.04),(56,73,z*1.04),2.0,2.0,woodgrain(WOODW.w(bias=.16),0))
    n.box((0,39,0),(3.4,3.2,33),.6,WOODW); n.cone((0,R,-41),(0,R,41),2.4,2.4,IRONM)
    for x in (-34,32): n.box((x,41.5,0),(3,2,28),.5,WOODW)
    for z in (-39,39): wheel(n,(0,R,z),R,p.get('turn',0),nsp=6,wd=1.2)
    for z in (-1,1):
        n.chain([(46,44,z*24),(62,47,z*18.5),(100,49,z*17.5),(146,54,z*17)],[3.0,2.7,2.4,2.0],woodgrain(WOODW.w(bias=.14),0),.6)
        for x in (110,140): n.ring((x,49+(x-100)*.11,z*17.3),(1,0,0),3.0,.9,IRONM)
        if p.get('prop'): n.cone((64,45,z*20),(68,3,z*22),2.0,1.6,WOODW)
    bed_load(n,p.get('load','hay'))
    return n
def scene(p,pose,horse,at=(HX,0,0),driver=False,reins=None):
    n=cart(p); r=reins
    if driver: r=(n.P((58,80,7)),n.P((58,80,-7)))
    if horse is not None: harness.stand_in(n.S,horse,pose,at,r)
    if driver: n.box((48,68,0),(8,2.2,27),.6,boards(BED.w(bias=.18),5,2,0,999))
    return n
FRONT={'side':lambda x,y,z:z>15,'down':lambda x,y,z:x>68,'up':lambda x,y,z:x<-30}
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
def pts(b): return dict(driver=[round(float(c),1) for c in b.px(b.n.P((48,71,0)))[:2]],rider=[round(float(c),1) for c in b.px(b.n.P((-30,48,0)))[:2]])
def finish(n,yaw,driver=False,front_=True,who=WHO):
    b=carts.shot_(n,yaw,SZ,FT)
    if driver:
        ch=crew.cast(who); seat=70.; x=48
        pose=dict(yaw=yaw+(12 if abs(yaw)<45 else 0),bob=22+4.6-__import__('skiff').fk_hip(ch),lean=6,fR=(.62,.05,.20),fL=(.62,.05,.20),kR=(.6,1,.3),kL=(.6,1,.3),eR=(-.6,-.5,.8),eL=(-.6,-.5,.8),sit=1,open=30)
        pose['bob']=26.6-__import__('skiff').fk_hip(ch)
        b=carts.puller(b,who,pose,(x,seat-22,0),((59,80,7),(59,80,-7)),pose['yaw'])
    r=dict(img=done(b),pts=pts(b))
    if front_: r['front']=front(b,FRONT[view(yaw)])
    return r
HORSE=harness.make('bay')
def pulled(yaw,i,load='hay',driver=True):
    hy={10:HORSE.SIDE,90:HORSE.DOWN,-90:HORSE.UP}[yaw]; po=harness.walk(HORSE,hy,DIST)[i]
    return finish(scene(dict(turn=-15*i,load=load),po,HORSE,driver=driver),yaw,driver)
def strain(i):
    po=harness.acts(HORSE)['Pulls a load'][0][i]; po=dict(po)
    return finish(scene(dict(turn=-15*i,load='sacks'),po,HORSE,driver=True),10,True)
def stopped(i,yaw=10):
    A_=harness.acts(HORSE)
    po=[A_['Stand side'][0][0],A_['Stand side'][0][1],A_['Turns to look'][0][1],A_['Swishes at flies'][0][0],A_['Swishes at flies'][0][1],A_['Paws the ground'][0][0]][i]
    return finish(scene(dict(load='hay',prop=1),po,HORSE),yaw)
def tipped(i):
    n=cart(dict(tip=[14,30][i],load='',gate=False,prop=False)); g=N(n.S)
    if i==0: hay(n,(-20,70,0),(44,22,28))
    else: hay(g,(-78,10,0),(36,20,34),seed=5); hay(n,(-44,60,0),(22,13,22),seed=7,lumps=False)
    return finish(n,10,front_=False)
def alone(yaw,load): return finish(cart(dict(load=load,prop=1)),yaw)
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='farm-cart','Farm cart and horse',(132,88,24),SZ,FT,2
LZ=1
WHAT='A two-wheeled farm cart with the cart horse in collar and harness, carrying hay, sacks or nothing, with the carter (the elder man) on the front board. Move it 8.4 pixels a drawing while walking.'
BESIDE=[('elder-man','01_stand_down_1')]
ROWS=[('Hay, side',[lambda i=i:pulled(10,i) for i in range(4)],'10 10 10 10'),('Hay, down',[lambda i=i:pulled(90,i) for i in range(4)],'10 10 10 10'),('Hay, up',[lambda i=i:pulled(-90,i) for i in range(4)],'10 10 10 10'),
 ('Sacks, side',[lambda i=i:pulled(10,i,'sacks') for i in range(4)],'10 10 10 10'),('Empty, side',[lambda i=i:pulled(10,i,'',False) for i in range(4)],'10 10 10 10'),
 ('Heavy pull',[lambda i=i:strain(i) for i in range(4)],'11 9 11 9'),
 ('Stopped',[lambda i=i:stopped(i) for i in range(6)],'40 30 60 10 10 14'),
 ('Without the horse',[lambda:alone(10,'hay'),lambda:alone(10,'sacks'),lambda:alone(10,''),lambda:alone(90,'hay'),lambda:alone(-90,'hay')],'60 60 60 60 60'),
 ('Tipping out',[lambda i=i:tipped(i) for i in range(2)],'14 40')]
CLIP=[('Hay, side',6,8.4),('Stopped',1,0),('Heavy pull',4,5),('Hay, down',3,0)]
if __name__=='__main__':
    import tsheet; tsheet.make('farmcart')
