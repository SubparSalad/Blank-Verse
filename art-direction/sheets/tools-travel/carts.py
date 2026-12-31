"""Shared by the handcart, farm cart and coach: wheels, plank beds, people walking and sitting. Ground is y=0, forward is x."""
from tk import *; import crew, goods, skiff, moves, copy
WOODW=Mat('1e110e 3a2218 5a3822 7c522e 9e7040 c29458',bias=.12); SPOKE=WOODW.w(bias=.2)
BED=Mat('22140f 3e2618 5e3e24 7e5632 a07444 c4985a',bias=.10); IRONM=goods.HOOP; STUD=Mat('2a2a31 5a5756 9c948a d8d0c4',bias=.2)
def wheel(n,c,r,turn=0,nsp=6,wd=1.0):
    """axle along z; turn in degrees, falling as it rolls forward"""
    m=n.at(c); g=m.grp()
    m.ring((0,0,0),(0,0,1),r-3.0,2.4*wd,WOODW,g=g); m.ring((0,0,0),(0,0,1),r-1.0,1.15*wd,IRONM)
    for i in range(nsp):
        a=math.radians(turn+i*360/nsp); d=A(math.cos(a),math.sin(a),0)
        m.cone(d*3,d*(r-3.6),2.2,1.6,SPOKE)
        for k in (0,.5):
            b=math.radians(turn+(i+k)*360/nsp); e=A(math.cos(b),math.sin(b),0); m.ell(e*(r-1.2)+A(0,0,1.6*wd),.85,STUD)
    m.cone((0,0,-4.5),(0,0,4.5),5.2,4.4,WOODW.w(bias=.02)); m.ring((0,0,4.4),(0,0,1),3.4,.9,IRONM); m.ell((0,0,5.4),(1.9,1.9,1.4),IRONM.w(bias=.2))
def side_boards(n,x0,x1,y0,h,z,m=BED,posts=3,lean=0):
    """one side of a bed: two planks and posts. lean: how far the top leans out"""
    s=1 if z>0 else -1
    for k in range(2):
        y=y0+h*(.27+.5*k); zz=z+s*lean*(y-y0)/h
        n.box(((x0+x1)/2,y,zz),((x1-x0)/2,h*.21,1.4),.5,boards(m.w(bias=.14),99,1,0,37,seed=k+int(z)),g=n.grp())
    for i in range(posts):
        x=x0+2+(x1-x0-4)*i/max(1,posts-1)
        n.cone((x,y0-2,z-s*.4),(x,y0+h+2.5,z+s*(lean+.6)),1.9,1.7,woodgrain(WOODW.w(bias=.06),1))
def end_board(n,x,y0,h,hz,m=BED):
    n.box((x,y0+h/2,0),(1.6,h/2,hz),.6,boards(m.w(bias=.10),h/2,1,2,999,off=0))
def puller(b,who,pose,at,hands,yaw):
    """a person with both hands on two points of the cart (cart coordinates)"""
    ch=dict(crew.cast(who)); f=b.n.P(at); pose=dict(pose); pose['yaw']=yaw; pose.setdefault('norope',1)
    V=lambda p:ry(-b.yaw)@b.n.P(p)
    pose=crew.reach(ch,pose,tR=V(hands[0])-ry(-b.yaw)@f,tL=V(hands[1])-ry(-b.yaw)@f)
    r=crew.board(b,ch,pose,f); r.px,r.n,r.yaw=b.px,b.n,b.yaw; return r
def walkposes(who,yaw,dist,**gait):
    """the townspeople walk, with the step set so that the planted foot goes back `dist` pixels a drawing"""
    ch=dict(crew.cast(who)); hipY=skiff.fk_hip(ch); g=dict(ch.get('gait',{})); g.update(step=dist/hipY,up=.09,**gait); ch['gait']=g; ch.pop('holdw',None); ch.pop('hold',None)
    return moves.walk(yaw,ch)
def shot_(n,yaw,SZ,FT): b=shot(n,yaw=yaw,size=SZ,foot=FT,own=n.fr); b.n=n; b.yaw=yaw; return b
