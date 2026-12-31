"""Coach: green and brass like the coachman's coat, two dapple horses, coachman on the box, a door that opens and a folding step."""
from tk import *; import crew, carts, harness, skiff
from carts import wheel,WOODW,IRONM
SZ=(392,250); FT=(104,62); DIST=8.4; HX=136; RR,RF=33.,26.; XR,XF=-42.,44.
GREEN=Mat('0b1a12 13291c 1f3f2c 2f5a3e 467a56 6a9c76 9cc4a0',bias=.14,gloss=.12); DGREEN=Mat('08120c 0f2016 183021 24442f 35603f',bias=.10)
SEAT=Mat('2a0c10 481620 6c2430 8e3842 b25a62',bias=.10); ROOF=Mat('121016 1f1c24 302b36 453e4c 5e5666',bias=.10)
HOLLOW=Mat('07040a 0e080e 160c12 1e1218 28181c')
GLASS=Mat('0e1626 1a2840 2a3e5c 466488 7ea0c0 c4dcea',bias=.02,gloss=.45); CURT=SEAT.w(bias=.2)
BRS=BRASS.w(bias=.12); TRUNK=Mat('24120c 44241a 66382a 8a5236 ac7048',bias=.12); CANVAS=Mat('42362a 66563e 8c7a58 b09c74 d0be92',bias=.08)
BODY=[(-56,70),(-52,54),(-36,44),(16,44),(32,52),(38,70),(38,106),(-56,106)]
def window(n,x,y,z,w,h,curtain=True):
    s=1 if z>0 else -1
    n.box((x,y,z),(w+1.8,h+1.8,.7),.6,BRS); n.box((x,y,z+s*.5),(w,h,.6),.5,GLASS.w(lambda l,q,nn:l+np.where((((q[:,0]-x)+(q[:,1]-y))%23<4),.22,0)))
    if curtain:
        for k in (-1,1): n.cone((x+k*(w-2),y+h-1,z+s*1.0),(x+k*(w-.8),y-h*.2,z+s*1.0),2.3,.9,CURT)
def panel(n,x0,x1,y0,y1,z):
    s=1 if z>0 else -1
    pts=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
    for a,b in zip(pts,pts[1:]): n.cone((a[0],a[1],z+s*.4),(b[0],b[1],z+s*.4),.85,.85,BRS)
def lamp(n,x,y,z,lit):
    n.cone((x-5,y-6,z*.93),(x,y-6,z),.9,.9,IRONM); n.box((x,y,z),(3.4,5.0,3.4),.8,LAMP if lit else GLASS.w(bias=.25))
    for dy in (-5.6,5.6): n.box((x,y+dy,z),(4.2,1.0,4.2),.4,BRS)
    n.cone((x,y+6,z),(x,y+10,z),2.6,.8,BRS); n.cone((x,y-6,z),(x,y-9,z),1.6,.8,BRS)
    for dx in (-3.4,3.4): n.cone((x+dx,y-5,z+3.4),(x+dx,y+5,z+3.4),.6,.6,BRS)
    if lit: n.glow((x+3,y,z+6),46,1.5,(255,176,64))
def coach(p={},S=None):
    """p: turn, door (0 shut, 1 ajar, 2 open), step, lit, luggage"""
    n=N(S); t=p.get('turn',0); door=p.get('door',0); lit=p.get('lit',0)
    n.plate((0,0,0),I3,BODY,27,1.6,GREEN)
    for s in (1,-1):
        z=s*28.6
        pts=BODY+[BODY[0]]
        for a,b in zip(pts,pts[1:]): n.cone((a[0],a[1],z),(b[0],b[1],z),1.25,1.25,BRS)
        panel(n,-52,-22,56,74,z); panel(n,20,34,58,74,z); panel(n,-14,12,51,72,z)
        window(n,-37,89,z,10,11); window(n,26,89,z,7,11)
        if s<0: window(n,-1,89,z,10,11); n.box((-1,62,z),(1.6,1.0,1.0),.3,BRS)
    n.box((-1,76,28.4),(15,28,.6),.4,HOLLOW); n.box((-1,98,28.9),(13,2.2,.4),.3,CURT.w(bias=.05))                     # the inside, seen when the door is open
    n.box((-4,64,29),(11,4.5,.4),.3,SEAT.w(bias=.14)); n.box((-11,77,28.9),(4,9,.4),.3,SEAT.w(bias=.0))
    ang=[0,-42,-128][door]; hinge=n.at((15,0,29.6),ry(ang))                          # the door swings out on its front edge
    hinge.box((-16,76,0),(16,29,1.3),.8,GREEN.w(bias=.17))
    for a,b in (((-31,48),(-1,48)),((-31,104),(-1,104)),((-31,48),(-31,104)),((-1,48),(-1,104))): hinge.cone((a[0],a[1],1.4),(b[0],b[1],1.4),.95,.95,BRS)
    window(hinge,-16,89,1.4,10,11,door==0); panel(hinge,-27,-5,53,71,1.2)
    hinge.plate((-16,62,2.2),I3,[(0,6),(5,0),(0,-6),(-5,0)],.5,.6,BRS); hinge.ell((-27,77,2.4),1.8,BRS)
    for k,(x,y) in enumerate(((-1,34),(-1,22))):                                     # the folding step
        if p.get('step',0)>k: n.box((x,y,37),(11,1.4,7),.5,boards(IRONM.w(bias=.14),3,2,0,999,nails=False)); n.cone((-11,y,33),(-9,44,30),.9,.9,IRONM); n.cone((9,y,33),(7,44,30),.9,.9,IRONM)
    if not p.get('step',0): n.box((-1,42,30),(11,1.4,2.5),.5,IRONM)
    # roof and what rides on it
    n.box((-9,108,0),(50,2.6,31),1.4,ROOF)
    for z in (-28,28):
        n.cone((-52,117,z),(30,117,z),1.0,1.0,BRS)
        for x in (-52,-24,4,30): n.cone((x,110,z),(x,117,z),.9,.9,BRS)
    if p.get('luggage',1):
        n.box((-34,118,-4),(15,8,17),2.4,TRUNK); [n.box((x,118,-4),(1.5,8.6,17.6),.6,LEATHER) for x in (-42,-26)]; n.box((-34,118,13.4),(2.2,2.0,.6),.3,BRS)
        n.ell((-4,116,6),(13,7,12),CANVAS,k=2); n.ell((8,115,-8),(9,6,9),CANVAS.w(bias=-.05)); n.curve([(-52,110,22),(-26,129,6),(2,124,4),(28,110,22)],.7,.7,ROPE,14,.2)
    # the box, the footboard and the lamps
    n.box((45,70,0),(9,12,23),1.6,GREEN.w(bias=.06)); n.box((48,83,0),(11,3.2,25),2.0,SEAT); n.box((39,92,0),(2.4,8,24),1.6,SEAT)
    n.box((66,62,0),(11,1.8,22),.6,boards(WOODW,6,2,0,999),R=rz(14)); n.cone((76,66,-22),(76,66,22),1.3,1.3,BRS)
    for z in (-25,25): n.curve([(56,86,z),(54,95,z),(40,100,z)],1.0,1.0,BRS,8,.3)
    for z in (-29,29): lamp(n,39,96,z*1.28,lit)
    # boot, springs, axles
    n.box((-60,62,0),(7,9,22),2.0,DGREEN); n.box((-60,72,0),(8,1.4,23),.6,LEATHER)
    for z in (-24,24):
        for x,r in ((XR,RR),(XF,RF)):
            n.curve([(x-14,48,z),(x-6,r+8,z),(x+6,r+8,z),(x+14,48,z)],1.5,1.5,IRONM,10,.4); n.cone((x,r+8,z),(x,r,z),1.8,1.8,IRONM)
    n.cone((XR,RR,-37),(XR,RR,37),2.4,2.4,IRONM); n.cone((XF,RF,-37),(XF,RF,37),2.2,2.2,IRONM); n.cone((XR,RR,0),(XF,RF+6,0),2.4,2.4,WOODW)
    for z in (-36,36):
        wheel(n,(XR,RR,z),RR,t,nsp=6,wd=1.15); wheel(n,(XF,RF,z),RF,t,nsp=6)
        for x,r in ((XR,RR),(XF,RF)): n.ell((x,r,z+(6 if z>0 else -6)),2.2,BRS)
    n.chain([(50,36,0),(84,46,0),(HX+40,54,0)],[2.6,2.4,1.8],woodgrain(WOODW.w(bias=.12),0),.6); n.cone((HX+28,52,-20),(HX+28,52,20),1.6,1.6,WOODW)
    return n
NEAR=harness.make('dapple'); FAR=harness.make('dapple')
def scene(p,po_near,po_far,drive=True,team=True):
    n=coach(p); hands=(n.P((70,100,8)),n.P((70,100,-8)))
    if team:
        harness.stand_in(n.S,FAR,po_far,(HX-4,0,-18),(hands[1],hands[1]) if drive else None)
        harness.stand_in(n.S,NEAR,po_near,(HX,0,18),(hands[0],hands[0]) if drive else None)
    return n
def driver(b,yaw,style=0):
    ch=crew.cast('coachman'); seat=86.2
    pose=dict(yaw=yaw+(14 if abs(yaw)<45 else 0),bob=26.6-skiff.fk_hip(ch),lean=[-3,-1,-3,1][style],fR=(.62,.05,.20),fL=(.62,.05,.20),kR=(.6,1,.3),kL=(.6,1,.3),eR=(-.6,-.5,.8),eL=(-.6,-.5,.8),sit=1,open=34)
    return carts.puller(b,'coachman',pose,(48,seat-22,0),((69,100+[0,2,0,-2][style],8),(69,100+[0,-2,0,2][style],-8)),pose['yaw'])
FRONT={'side':lambda x,y,z:z>26,'down':lambda x,y,z:x>96,'up':lambda x,y,z:x<-44}
def view(yaw): return 'side' if abs(yaw)<45 else 'down' if yaw>0 else 'up'
def pts(b): return dict(door=[round(float(c),1) for c in b.px(b.n.P((-1,0,52)))[:2]],coachman=[round(float(c),1) for c in b.px(b.n.P((48,64,0)))[:2]],roof=[round(float(c),1) for c in b.px(b.n.P((-9,110,0)))[:2]])
def finish(n,yaw,man=True,style=0,front_=True):
    b=carts.shot_(n,yaw,SZ,FT)
    if man: b=driver(b,yaw,style)
    r=dict(img=done(b),pts=pts(b))
    if front_: r['front']=front(b,FRONT[view(yaw)])
    return r
def driving(yaw,i,lit=0):
    hy={10:NEAR.SIDE,90:NEAR.DOWN,-90:NEAR.UP}[yaw]
    a=harness.walk(NEAR,hy,DIST)[i]; b=harness.walk(FAR,hy,DIST)[(i+1)%4]
    return finish(scene(dict(turn=-15*i,lit=lit),a,b),yaw,True,i)
def wait(i,door=0,step=0,yaw=10,lit=0,style=0):
    A_=harness.acts(NEAR); S_=A_['Stand side'][0]
    near=[S_[0],S_[1],S_[2],S_[0],S_[0],S_[1]][i]; far=[S_[1],S_[0],S_[0],S_[1],S_[2],S_[0]][i]
    if i==3: near=A_['Tosses its head'][0][1]
    if i==4: near=A_['Tosses its head'][0][2]; far=A_['Swishes at flies'][0][0]
    return finish(scene(dict(door=door,step=step,lit=lit),near,far),yaw,True,style)
def alone(yaw): return finish(coach({}),yaw,False)
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='coach','Coach and pair',(52,100,70),SZ,FT,2
LZ=1
WHAT='A green and brass coach with two dapple horses in harness, the coachman on the box, luggage on the roof, lamps, a door that opens and a folding step. Move it 8.4 pixels a drawing while walking.'
BESIDE=[('coachman','01_stand_down_1')]
ROWS=[('Driving side',[lambda i=i:driving(10,i) for i in range(4)],'10 10 10 10'),('Driving down',[lambda i=i:driving(90,i) for i in range(4)],'10 10 10 10'),('Driving up',[lambda i=i:driving(-90,i) for i in range(4)],'10 10 10 10'),
 ('Night drive',[lambda i=i:driving(10,i,1) for i in range(4)],'10 10 10 10'),
 ('Waiting',[lambda i=i:wait(i) for i in range(6)],'40 30 20 14 14 30'),
 ('Door and step',[lambda:wait(0,0,0),lambda:wait(1,1,0),lambda:wait(0,2,1),lambda:wait(1,2,2)],'20 10 10 60'),
 ('Without the team',[lambda:alone(10),lambda:alone(90),lambda:alone(-90)],'60 60 60')]
CLIP=[('Driving side',6,8.4),('Door and step',1,0),('Waiting',1,0),('Driving down',3,0)]
if __name__=='__main__':
    import tsheet; tsheet.make('coach')
