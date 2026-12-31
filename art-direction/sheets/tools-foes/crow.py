"""Rook of Kessel: a big ragged rook from the castle walls, with a grey bare face and a stolen castle key on a chain."""
from pal import *
BODY=fur('0c0c16 171a2c 262c48 3c4668 5f6c90 9aa6c0',.09,gloss=.12); GREY=fur('0a0a14 14172a 232a4a 3a4a74 5e76a4 a0b4d4',.08,gloss=.2); TIP=Mat('08080e 12131e 20222f 343748'); FACE=Mat('3e3a42 6a646a 9c9490 cac2b4 efe8d6',bias=.08); BEAK=Mat('17161c 302e36 524e54 807a78 b8b0a4',gloss=.25); RED=BEAK; FEET=Mat('1a181e 35323a 575258 847c7c',bias=.08)
def wing(n,sh,up,sweep,fold,z,m=GREY,span=1.,curl=0):
    """up: angle of the arm above level, sweep: back, fold: 0 open 1 shut; feathers are separate long plates"""
    S=n.S; a=math.radians(up); D1=A(-math.sin(math.radians(sweep))*.7,math.sin(a),math.cos(a)*z); D1=nrm(D1); L1=11*span; b2=math.radians(up*.55-fold*40+curl); D2=nrm(A(-math.sin(math.radians(sweep+10+fold*60)),math.sin(b2),math.cos(b2)*z*(1-fold*.8))); el=A(*sh)+D1*L1; wr=el+D2*L1*1.05; g=S.grp()
    n.cone(sh,el,2.5,1.9,m,.8,g); n.cone(el,wr,1.9,1.2,m,.8,g); back=nrm(A(-1,-.12,0)+A(0,.0,z*.12))
    # coverts, then secondaries and primaries
    for i in range(7):
        t=i/6; p=(A(*sh)*(1-t*2)+el*t*2) if t<.5 else (el*(2-2*t)+wr*(2*t-1)); d=nrm(back*(1-.2*t)+D2*.25*t+A(0,-.10,0)); L=(9.5+2*t)*span; n.cone(p,p+d*L*.55,1.9,1.7,m,.5,g)
        g2=S.grp(); n.cone(p+d*3,p+d*L*1.22,1.7,.7,m.w(bias=-.06),.3,g2)
    for i in range(6):
        t=i/5; d=nrm(D2*(.35+t*.9)+back*(1.05-t*.75)+A(0,-.05,0)); L=(14+7*t-4*(t>.9))*span; g3=S.grp(); n.cone(wr-D2*(1-t)*4,wr+d*L*.62,1.7,1.45,m,.2,g3); n.cone(wr+d*L*.62,wr+d*L,1.4,.4,TIP,.3,g3)
P0=dict(y=50,pitch=0,roll=0,dx=0,up=35,sweep=10,fold=0,curl=0,up2=None,neck=(9,3.5),hp=0,jaw=0,tail=0,feet=0,eye='angry',bolt=True,land=False,hy=0)
def rook(p):
    q=dict(P0); q.update(p); n=N(); S=n.S; B=n.at((q['dx'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=S.grp()
    B.ell((1,0,0),(10.5,6.6,6.4),BODY,2,g,rz(4)); B.ell((-6,.6,0),(8,4.6,4.8),BODY,3,g); B.cone((-10,1.2,0),(-15,1.6,0),3.4,2.4,BODY,2,g)
    for i in range(7): B.chain([(7-i*3,-5.2+abs(i-2)*.4,(i%2-.5)*3),(4.6-i*3,-9.6+abs(i-2)*.7,(i%2-.5)*4)],[2.1,.4],BODY,.4)
    # back saddle in grey
    B.ell((-2.5,3.2,0),(9,4.2,5.4),GREY,1.0)
    for k in range(-2,3): a=math.radians(180+k*9); B.chain([(-13,1.4,k*.9),(-19,1.6+math.sin(math.radians(q['tail']))*5,k*2.0),(-24+abs(k),1.2+math.sin(math.radians(q['tail']))*10,k*3.1)],[1.7,1.7,.9],BODY if abs(k)<2 else GREY,.3)
    nk=A(q['neck'][0],q['neck'][1],0); B.cone((6,1.5,0),nk+A(3,2,0),5.6,4.4,BODY,3,g); hd=nk+A(5,3.4,math.sin(math.radians(q['hy']))*3); h=N(S,B.P(hd),ry(-q['hy'])@rz(q['hp'])); 
    B.ring((nk+A(3,2,0))*.62+A(6,1.5,0)*.38+A(1,.6,0),nrm(nk+A(-3,.5,0)),5.5,1.0,BRASS,1,x=(0,0,1))
    gh=S.grp(); h.ell((.2,.8,0),(5.8,5.2,4.9),BODY,1,gh); h.ell((3.4,-.4,0),(2.9,3.0,3.5),FACE,.6); up=h.at((5.0,.4,0),rz(q['jaw']*.35)); dn=h.at((5.0,-1.4,0),rz(-q['jaw']*.65))
    gb=S.grp(); up.cone((0,.2,0),(8,.1,0),2.5,1.3,BEAK,.8,gb); up.cone((8,.1,0),(12,-1.4,0),1.3,.3,BEAK,.8,gb); gd=S.grp(); dn.cone((0,0,0),(9.4,.1,0),1.8,.6,BEAK,.8,gd)
    if q['jaw']>12: dn.cone((.6,1.2,0),(5.4,1.0,0),1.1,.5,MOUTH)
    r=np.random.default_rng(3)
    for i in range(6): h.chain([(-1-i*.6,5-i*1.2,(i%2-.5)*2),(-4.6-i*.6,7-i*1.7,(i%2-.5)*4)],[1.7,.4],BODY,.4)
    for i in range(6): B.chain([nk+A(5-i*1.6,-1.2-i*.5,(i%3-1)*2.4),nk+A(4.4-i*2.0,-6.8-i*.4,(i%3-1)*3.4)],[2.0,.4],BODY,.4)
    for z in(1,-1):
        o={'angry':['kk.','.ok'],'open':['kk','ok'],'shut':['..','kk'],'wide':['oo','ok']}[q['eye']]; h.stamp((2.2,1.9,4.2*z),(.65,.25,.8*z),o,{'k':'08080e','o':'ff5a3a'})
    wing(B,(2.5,3.4,-4.2),q['up'] if q['up2'] is None else q['up2'],q['sweep'],q['fold'],-1,curl=q['curl']); wing(B,(2.5,3.4,4.2),q['up'],q['sweep'],q['fold'],1,curl=q['curl'])
    f=q['feet']; wf=lambda v_:v_
    for z in(1,-1):
        hip=A(-3,-5,2.4*z); an=hip+(A(-7,-2,0)*(1-f)+A(2.5,-8.5,0)*f); B.cone(hip+A(0,1,0),hip,2.2,1.7,BODY,.8); B.cone(hip,an,1.0,.9,FEET); 
        d=A(-1,-.3,0)*(1-f)+A(.9,-.55,0)*f
        if q['land']: d=A(1,-.05,0)
        for k in(-1,0,1): B.cone(an,an+nrm(d+A(0,0,k*.55))*5.2,.9,.6,FEET)
        B.sheet([[an+nrm(d+A(0,0,-.55))*4.4,an+nrm(d)*4.4],[an+nrm(d)*4.4,an+nrm(d+A(0,0,.55))*4.4]],.3,FEET)
    if q['bolt']:
        o=B.P(A(-3,-5,0)+(A(-11,-3.6,0)*(1-f)+A(4.6,-11.4,0)*f)); b=N(S,o,rz(q['pitch']*.4-14)); b.ring((-6.4,0,0),(0,0,1),3.0,.95,BRASS); b.cone((-3.4,0,0),(7,0,0),1.05,1.05,BRASS); b.box((6.0,-2.0,0),(.8,1.8,.5),.3,BRASS); b.box((3.6,-1.6,0),(.8,1.4,.5),.3,BRASS)
    return n
C=dict(yaw=36,pitch=11,size=(176,160),foot=(84,16),zoom=1.1)
D=lambda **k:render(rook(k),**C)
def rows():
    fl=[D(up=58,curl=20,y=51),D(up=18,curl=12,y=53,sweep=4),D(up=-30,curl=-26,y=55.5,sweep=-4),D(up=-6,curl=-50,fold=.35,y=54,sweep=22)]
    idle=[D(up=48,curl=16,y=50,feet=.55,pitch=12,hp=-14),D(up=8,curl=6,y=52,feet=.55,pitch=12,hp=-14),D(up=-34,curl=-22,y=54,feet=.55,pitch=12,hp=-14),D(up=2,curl=-44,fold=.4,y=53,feet=.55,pitch=12,hp=-14,sweep=20)]
    warn=[D(up=66,curl=18,y=58,pitch=24,hp=-30,feet=.7,jaw=18,tail=-20),D(up=80,curl=24,y=62,pitch=34,hp=-46,feet=.8,jaw=44,tail=-30),D(up=74,curl=20,y=62.5,pitch=34,hp=-46,feet=.8,jaw=46,tail=-30)]
    dive=[D(up=62,sweep=52,fold=.55,curl=0,y=50,pitch=-22,hp=-6,jaw=6,neck=(11,2.5)),D(up=38,sweep=66,fold=.72,y=33,dx=8,pitch=-42,hp=4,neck=(13,1.5),jaw=26),D(up=40,sweep=60,fold=.6,y=28,dx=16,pitch=-34,hp=2,neck=(13.5,1.5),jaw=2),D(up=66,curl=26,y=33,dx=10,pitch=14,hp=-14,feet=.6,tail=-26,jaw=10),D(up=-34,curl=-22,y=44,pitch=16,hp=-16,feet=.4)]
    hit=[D(up=70,up2=-20,curl=-20,fold=.2,y=54,dx=-8,pitch=38,roll=16,hp=30,jaw=50,feet=1,eye='shut',tail=30,bolt=False)]
    st=[D(up=14,curl=-50,fold=.3,y=30,pitch=-6,hp=-34,feet=.9,eye='shut',jaw=16,tail=10,roll=8,bolt=False),D(up=-14,curl=-40,fold=.3,y=32,pitch=-4,hp=-26,feet=.9,eye='shut',jaw=22,tail=14,roll=-8,bolt=False)]
    de=[D(up=40,up2=10,curl=-30,fold=.4,y=28,pitch=20,roll=14,hp=16,feet=1,eye='shut',jaw=30,bolt=False),D(up=-14,curl=-10,fold=.2,sweep=30,y=9,pitch=2,hp=-8,feet=0,eye='wide',jaw=0,neck=(8,3),bolt=False),D(up=12,curl=-6,fold=1,sweep=88,y=8.4,pitch=4,hp=-10,feet=0,eye='open',jaw=0,neck=(6,5),hy=30,bolt=False)]
    return [('Idle','hanging in the wind',idle,'8 7 8 9'),('Fly','',fl,'6 6 6 7'),('Warning','climbs and screams',warn,'8 10 10'),('Attack','dive',dive,'6 5 14 6 8'),('Hit','drops the key',hit,'28'),('Held in time','',[held(dive[1])],'hold'),('Staggered','',st,'9 9'),('Defeated','sits down in a huff',de,'8 10 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(up=48,curl=16,y=50,feet=.55,pitch=12,hp=-14),D(up=38,sweep=66,fold=.72,y=33,dx=8,pitch=-42,hp=4,neck=(13,1.5),jaw=26)],z=6)
    else: import sheet; sheet.go('rook-of-kessel','Rook of Kessel','Chapter 2 foe. First pass, free method. # drawings.',rows(),C,rough='far wing gets muddled when both wings are folded.',move=-2.2,fx=460)
