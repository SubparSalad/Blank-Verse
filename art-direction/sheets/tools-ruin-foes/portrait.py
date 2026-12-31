"""Disapproving Portrait: somebody's great-aunt, in oils, in a very heavy gilt frame. She has seen how you hold your fork."""
from ruin import *
CANV=Mat('141a16 222c22 34402e 4a563c 66704e',bias=.02,pat=lambda l,q,n:l+(fbm(q*np.array((0,1,1)),.09,3)-.5)*.5+(noise(q,1.1,2)-.5)*.10-np.clip(np.hypot(q[:,1]*.9,q[:,2])/34-.55,0,1)*.6)
GF=Mat('3a1c0c 6e4012 a87022 d8a43c f4d070 fff4b8',gloss=.4,gain=.92,pat=lambda l,q,n:l+(noise(q,.8,2)-.5)*.16); GFD=Mat('2a1408 54300e 86581a b8842c e0b450',gloss=.2); BACK=Mat('241810 443020 66492e 8a6840 ac8a58',pat=lambda l,q,n:l+(noise(q*np.array((1,.25,1.6)),.7,2)-.5)*.3); PAPR=Mat('8a7a58 b8a880 e0d2a8 f8ecc8',bias=.05)
SK=Mat('6a3a34 a4685a d49c84 f0c8ac ffe8d0',bias=.05); HAIR=Mat('4c4c5c 7c7c8c acacb8 d8d8dc f8f8f4',bias=.04,pat=lambda l,q,n:l+(np.sin(q[:,0]*1.6+q[:,1]*1.2)*.10)); DRESS=Mat('181026 2c2044 463466 66508a 907cb4',gloss=.15,bias=.03); LACE=Mat('6c6878 a09ca8 d4d0d0 f6f2ea',bias=.10,pat=lambda l,q,n:l-(noise(q,1.3,4)>.66)*.22); RUBY=Mat('5a0818 a01830 e04050 ffa0a0',gloss=.6,bias=.1); FAN=Mat('3a0c1a 701c30 a83448 d8646c f4a89c',bias=.03)
HWD=30.; HHT=43.
def painted(l,q,n):
    y,z=q[:,1],q[:,2]; r=l+(fbm(q*np.array((0,1,1)),.09,3)-.5)*.5-np.clip(np.hypot(y*.9,z)/34-.55,0,1)*.6; E=lambda cy,cz,ry_,rz_:((y-cy)/ry_)**2+((z-cz)/rz_)**2<1
    return r,[(E(-20,0,22,18)|E(-12,0,12,16),DRESS),(E(-2,0,3.4,11),LACE),(E(-6,0,2,2),RUBY),(E(14,0,12,10),HAIR),(E(25,0,5,6),HAIR),(E(9,0,9.5,7.4),SK),((np.abs(y-10)<.8)&(np.abs(np.abs(z)-3)<1.8),INKP),((np.abs(y-4)<.7)&(np.abs(z)<2.4),RUBY)]
INKP=Mat('1a1018 2a1a26')
def pic(p):
    """out: how far she leans from the canvas (-6 painted in, 26 right out); fan (grip, direction) from the frame's own middle"""
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,out=-2,bend=0,head=(0,0,0),hdy=0,eye='stern',fan=None,opn=0,flat=None,el=None,sway=0,empty=0); q.update(p); n=N(); R=ry(-q['yaw'])@rz(-q['lean'])@rx(q['roll'])
    lo=min((R@A(x,-HHT-4,z*(HWD+3)))[1] for x in(-4,4) for z in(1,-1)); lo=min(lo,min((R@A(x,HHT+4,z*(HWD+3)))[1] for x in(-4,4) for z in(1,-1)))
    F=n.at((q['x'],-lo+q['y'],0),R)
    F.box((-1.2,0,0),(1.0,HHT-3,HWD-3),.3,CANV.w(painted) if q['empty']==2 else CANV); F.box((-3.0,0,0),(.8,HHT-1,HWD-1),.3,BACK)
    for s in(1,-1): # moulding in three steps
        for w,xx,m,r in((4.6,-.6,GFD,1.2),(3.0,1.4,GF,1.2)): F.box((xx,s*HHT,0),(2.6,w,HWD+4.4),r,m); F.box((xx,0,s*HWD),(2.6,HHT+4.4,w),r,m)
        F.box((1.0,s*(HHT-5.4),0),(1.4,.8,HWD-4),.4,GF); F.box((1.0,0,s*(HWD-5.4)),(1.4,HHT-5,.8),.4,GF)
        # back: cross bars, wire
        F.box((-4.6,s*(HHT-7),0),(1.0,2.4,HWD-2),.3,BACK); F.box((-4.6,0,s*(HWD-7)),(1.0,HHT-3,2.4),.3,BACK)
    F.box((-4.8,2,0),(.9,2.0,HWD-3),.3,BACK); F.curve([(-5.8,22,-HWD+8),(-7,14+q['sway'],0),(-5.8,22,HWD-8)],.55,.55,IRON2,10); F.box((-4.6,-20,7),(1.2,5,7.4),.3,PAPR.w(lambda l,qq,nn:np.where((np.abs((qq[:,1]+20)%3.2-1.6)<.5)&(np.abs(qq[:,2]-7)<5.4),l-.35,l)))
    for sy in(1,-1): # corner scrolls and a shell at the top
        for sz in(1,-1):
            c=A(3.0,sy*HHT,sz*HWD); g=F.grp(); F.ell(c,(3.4,5.8,5.8),GF,1,g); F.ell(c+A(1.6,0,0),(2.6,3.0,3.0),GFD,.4); [F.ell(c+A(.2,-sy*o,-sz*i),(2.4,3.0,3.0),GF,1.0) for o,i in((8.6,.6),(.6,8.6))]; F.ell(c+A(0,sy*3.6,sz*3.6),(2.2,3.6,3.6),GF,1)
    for k in range(-3,4): a=k*.38; F.cone((2.8,HHT+1.0,0),(3.6,HHT+1+9.2*math.cos(a),9.8*math.sin(a)),1.6,2.2,GF,.3)
    F.ell((4.4,HHT+1.4,0),(2.2,3.2,3.2),RUBY)
    for k in range(-2,3): F.ell((3.4,-HHT-1.0-abs(k)*.2,k*4.6),(2.0,3.0-abs(k)*.5,3.0),GF,.8)
    F.box((4.6,-HHT+.4,0),(.8,2.2,9.6),.5,BRASS)
    if not q['empty']:
        o=q['out']; T=F.at((min(o,7)-3,-HHT+7+max(0,o-7)*.8,0),rz(-q['bend'])); g=T.grp(); F.ell((min(o,7)-9,-HHT+17,0),(9.5,13,17.5),DRESS,3,g); T.ell((-3,14,0),(9.0,13,15.4),DRESS,3.4,g); T.ell((0,24,0),(9.2,12.5,15.6),DRESS,3.4,g); T.cone((.6,33,0),(1.6,42,0),5.6,4.6,LACE,1.4)
        for i in range(9): a=math.radians(-100+i*25); T.ell((1.2+7.4*math.cos(a),34.6-abs(i-4)*.2,10.2*math.sin(a)),(2.9,2.5,3.0),LACE,.7)
        T.ell((9.4,31.4,0),(1.6,2.4,2.4),RUBY); T.ring((9.0,31.4,0),(1,0,0),2.7,.8,GILT); [T.ell((9.6-i*.2,26-i*5,0),(1.0,1.1,1.1),GILT) for i in range(4)]
        h=q['head']; H=T.at((3.4,48.6+q['hdy'],0),ry(-h[1])@rz(-h[0])@rx(h[2])); g=H.grp(); H.ell((0,1.6,0),(8.0,8.8,7.6),SK,2,g); H.ell((2.4,-4.4,0),(5.6,4.8,5.8),SK,2,g); H.cone((7.6,1.0,0),(9.8,-1.4,0),1.0,1.6,SK,.8,g); g=H.grp()
        H.ell((-2.4,4.6,0),(8.4,8.8,9.0),HAIR,1.6,g); H.ell((2.0,8.6,0),(6.6,4.0,7.4),HAIR,1.6,g); H.ell((-2,15.4,0),(6.0,5.0,6.0),HAIR,1); H.ring((-2,11.8,0),(0,1,0),4.6,1.1,DRESS); [H.ell((1.6,1.0,7.8*z),(2.6,3.4,1.8),HAIR,1,g) for z in(1,-1)]; [H.ell((.4,-4.6,8.0*z),(1.1,1.8,1.1),RUBY) for z in(1,-1)]; H.cone((-9,17,-3),(4,18,5),.5,.5,GILT)
        E={'stern':['kkk....kkk','.kkk..kkk.','.wkw..wkw.','..........','..........','...rrrr...','..r....r..'],'cross':['kk......kk','.kkk..kkk.','..kw..wk..','..........','..........','..rrrrrr..','.r......r.'],'shock':['.kk....kk.','..........','.www..www.','.wkw..wkw.','.www..www.','...rrrr...','...kkkk...','...rrrr...'],'shut':['..........','kkk....kkk','.kkk..kkk.','..........','..........','...rrrr...','..........'],'sweet':['..........','.kk....kk.','k..k..k..k','..........','..p....p..','..r....r..','...rrrr...']}[q['eye']]
        H.stamp((8.4,.4,0),(1,0,0),E,{'k':'2a1a26','w':'fffaf0','r':'a83040','p':'e89888'},tol=7)
        if q['fan']:
            gr,d=q['fan']; gr=A(*gr); sh=F.inv(T.P((2,29,13.5))); e=sh*.45+gr*.55+A(*(q['el'] or (0,-7,5))); g=F.grp(); F.cone(sh,e,5.0,4.0,DRESS,2,g); F.cone(e,gr*.86+e*.14,4.0,3.4,DRESS,2,g); a=nrm(gr-e); F.ring(gr*.86+e*.14,a,3.4,1.1,LACE); g=F.grp(); F.ell(gr,(3.0,3.0,3.0),SK,.8,g); d=nrm(d)
            if q['opn']:
                u=nrm(np.cross(d,A(1,0,.2))); 
                for i in range(9): t=math.radians(-62+i*15.5); v=nrm(d*math.cos(t)+u*math.sin(t)); F.cone(gr+v*2,gr+v*19,.7,.7,GILT if i in(0,8) else FAN); v2=nrm(d*math.cos(t+.27)+u*math.sin(t+.27)); (i<8) and F.tri(gr+v*6,gr+v*19,gr+v2*19,.7,FAN if i%2 else LACE)
            else: F.cone(gr-d*4,gr+d*21,1.5,2.5,FAN); F.cone(gr+d*19,gr+d*22,2.6,2.4,GILT); F.curve([gr-d*4,gr-d*7+A(0,-4,1),gr-d*5+A(1,-9,1)],.8,.5,RUBY,5)
    return n
IRON2=Mat('1a1a22 34343e 565660 84828a b8b4b0',gloss=.4)
C=dict(yaw=46,pitch=9,size=(216,164),foot=(104,22),zoom=.98)
def rows():
    D=drawer(pic,C); FI=((13,-21,13),(.05,.42,-1)); I=lambda **k:D(**{**dict(fan=FI),**k})
    idle=[I(),I(roll=.8,head=(2,6,0)),I(roll=1.2,head=(3,14,3),eye='shut'),I(roll=.6,head=(1,6,0))]
    mv=[I(roll=9,yaw=-16,lean=2,head=(0,10,-6)),I(roll=4,yaw=-6,lean=4,y=3,head=(0,4,-3)),I(roll=-9,yaw=16,lean=2,head=(0,-8,6)),I(roll=-4,yaw=6,lean=4,y=3,head=(0,-3,3))]
    gd=[I(yaw=78,roll=2),D(yaw=180,empty=1,lean=-2),D(yaw=182,empty=1,lean=-3,sway=2)]
    w1=[I(out=2,eye='cross',lean=-3,fan=((14,2,16),(-.4,1,.1))),I(out=5,eye='cross',lean=-10,x=-3,bend=-6,fan=((4,24,20),(-.9,.6,.3)),el=(0,-2,8),head=(-6,0,0)),I(out=5,eye='cross',lean=-12,x=-4,bend=-8,fan=((2,27,20),(-.95,.4,.3)),el=(0,-2,8),head=(-8,0,0))]
    a1=[I(out=14,eye='cross',lean=2,bend=16,fan=((26,22,14),(.3,1,0)),el=(0,2,6)),I(out=22,eye='cross',lean=9,x=4,bend=40,fan=((50,-10,8),(.9,-.45,-.1)),el=(0,4,5),head=(-20,0,0)),I(out=21,eye='cross',lean=8,x=4,bend=37,fan=((49,-13,8),(.86,-.5,-.1)),el=(0,4,5),head=(-18,0,0)),I(out=8,eye='stern',lean=2,bend=10,fan=((22,-18,14),(.2,.5,-1)))]
    w2=[I(eye='stern',lean=-6,out=0,fan=((12,-6,14),(-.1,1,-.3)),opn=1),I(eye='sweet',lean=-13,x=-4,out=0,opn=1,fan=((11,0,12),(-.1,1,-.35))),I(eye='sweet',lean=-15,x=-5,out=0,opn=1,fan=((11,1,12),(-.1,1,-.35)))]
    a2=[D(lean=34,x=10,out=-2,eye='cross',fan=FI),D(lean=88,x=40,y=0,empty=1),D(lean=78,x=38,y=0,empty=1),D(lean=30,x=14,out=-4,eye='stern',fan=FI)]
    hit=[D(lean=-20,roll=-8,x=-8,out=8,bend=2,eye='shock',head=(-10,-8,-8),fan=((8,22,26),(-.3,1,.6)),el=(0,-4,8))]
    sg=[D(lean=-6,roll=13,out=6,bend=18,eye='shut',head=(26,0,8),fan=((22,-22,14),(.7,-1,0))),D(lean=-6,roll=-10,out=6,bend=20,eye='shut',head=(28,0,-8),fan=((22,-23,14),(.7,-1,0)))]
    de=[D(lean=-24,roll=10,x=-6,out=6,eye='shock',fan=((12,14,20),(-.2,1,.5))),D(lean=-58,x=-26,roll=4,out=2,eye='shock',head=(10,0,0)),D(lean=-80,x=-40,empty=2)]
    return [('Idle','waits for you to stand up straight',idle,'22 12 18 12'),('Move','walks on its corners',mv,'9 7 9 7'),('Guard','turns its face to the wall',gd,'5 10 hold'),('Warning 1','raises the fan',w1,'8 10 14'),('Attack 1','leans out and raps your knuckles',a1,'4 14 7 9'),('Warning 2','smiles',w2,'8 12 18'),('Attack 2','falls on you, all four feet of oak',a2,'5 18 12 10'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','',sg,'16 16'),('Defeated','goes over backwards and is only a painting',de,'8 10 hold')]
if __name__=='__main__': run('disapproving-portrait','Disapproving Portrait','Haunted foe',rows,C,move=-1.2,fx=480,
    fight='Turns its back when you hit it three times in a row, and nothing you do to the back counts: use Line Break to walk round to the painted side, or just wait. The fan is quick and long. When she smiles, step back: the whole frame is coming down, and it lies flat for a moment after, which is the best time to hit it.',
    effects='- dust all round when the frame lands (Attack 2, drawing 2)\n- flakes of gold leaf for Hit')
