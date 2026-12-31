"""Wreck Gull: a big, bad-tempered gull off the hulks, with a brass washer round its neck and a stolen bolt in its feet."""
from pal import *
BODY=fur('5a5a68 8a8c98 b8bac0 dedcd6 f6f2e6 fffdf4',.05,bias=.12); GREY=fur('20242e 343c4a 505b6b 748292 9daab4',.08); TIP=Mat('121218 1e1e28 30303c 484852'); BEAK=Mat('6a2c10 a8541a e08a28 ffc050 ffe69a',gloss=.2,bias=.1); RED=Mat('6a1a14 a83224 d85a3c'); FEET=Mat('6a3418 a85c2a dc9040 f8c070',bias=.08)
def wing(n,sh,up,sweep,fold,z,m=GREY,span=1.,curl=0):
    """up: angle of the arm above level, sweep: back, fold: 0 open 1 shut; feathers are separate long plates"""
    S=n.S; a=math.radians(up); D1=A(-math.sin(math.radians(sweep))*.7,math.sin(a),math.cos(a)*z); D1=nrm(D1); L1=11*span; b2=math.radians(up*.55-fold*40+curl); D2=nrm(A(-math.sin(math.radians(sweep+10+fold*60)),math.sin(b2),math.cos(b2)*z*(1-fold*.8))); el=A(*sh)+D1*L1; wr=el+D2*L1*1.05; g=S.grp()
    n.cone(sh,el,2.5,1.9,m,.8,g); n.cone(el,wr,1.9,1.2,m,.8,g); back=nrm(A(-1,-.12,0)+A(0,.0,z*.12))
    # coverts, then secondaries and primaries
    for i in range(7):
        t=i/6; p=(A(*sh)*(1-t*2)+el*t*2) if t<.5 else (el*(2-2*t)+wr*(2*t-1)); d=nrm(back*(1-.2*t)+D2*.25*t+A(0,-.10,0)); L=(9.5+2*t)*span; n.cone(p,p+d*L*.55,1.9,1.7,m,.5,g)
        g2=S.grp(); n.cone(p+d*3,p+d*L*1.22,1.7,.7,m.w(bias=-.06),.3,g2)
    for i in range(6):
        t=i/5; d=nrm(D2*(.35+t*.9)+back*(1.05-t*.75)+A(0,-.05,0)); L=(13+5*t-2.5*(t>.9))*span; g3=S.grp(); n.cone(wr-D2*(1-t)*4,wr+d*L*.62,1.6,1.35,m,.3,g3); n.cone(wr+d*L*.62,wr+d*L,1.3,.35,TIP,.3,g3)
P0=dict(y=52,pitch=0,roll=0,dx=0,up=35,sweep=10,fold=0,curl=0,up2=None,neck=(9,3.5),hp=0,jaw=0,tail=0,feet=0,eye='angry',bolt=True,land=False,hy=0)
def gull(p):
    q=dict(P0); q.update(p); n=N(); S=n.S; B=n.at((q['dx'],q['y'],0),rz(q['pitch'])@rx(q['roll'])); g=S.grp()
    B.ell((1,0,0),(10.5,6.6,6.4),BODY,2,g,rz(4)); B.ell((-6,.6,0),(8,4.6,4.8),BODY,3,g); B.cone((-10,1.2,0),(-15,1.6,0),3.4,2.4,BODY,2,g)
    # back saddle in grey
    B.ell((-2.5,3.2,0),(9,4.2,5.4),GREY,1.0)
    for k in range(-2,3): a=math.radians(180+k*9); B.chain([(-13,1.4,k*.9),(-19,1.6+math.sin(math.radians(q['tail']))*5,k*2.0),(-24+abs(k),1.2+math.sin(math.radians(q['tail']))*10,k*3.1)],[1.7,1.7,.9],BODY if abs(k)<2 else GREY,.3)
    nk=A(q['neck'][0],q['neck'][1],0); B.cone((6,1.5,0),nk+A(3,2,0),5.6,4.4,BODY,3,g); hd=nk+A(5,3.4,math.sin(math.radians(q['hy']))*3); h=N(S,B.P(hd),ry(-q['hy'])@rz(q['hp'])); 
    B.ring((nk+A(3,2,0))*.62+A(6,1.5,0)*.38+A(1,.6,0),nrm(nk+A(-3,.5,0)),5.5,1.0,BRASS,1,x=(0,0,1))
    gh=S.grp(); h.ell((.4,.4,0),(5.6,5.0,4.7),BODY,1,gh); up=h.at((4.2,.2,0),rz(q['jaw']*.35)); dn=h.at((4.2,-1.4,0),rz(-q['jaw']*.65))
    gb=S.grp(); up.cone((0,.2,0),(7.6,.4,0),2.2,1.7,BEAK,.8,gb); up.cone((7.4,.4,0),(9.6,-1.8,0),1.6,.45,BEAK,.8,gb); gd=S.grp(); dn.cone((0,0,0),(7.0,.2,0),1.7,1.0,BEAK,.8,gd); dn.ell((5.6,-.5,0),(1.2,.9,1.1),RED,.3,gd)
    if q['jaw']>12: dn.cone((.6,1.2,0),(5.4,1.0,0),1.1,.5,MOUTH)
    for z in(1,-1):
        o={'angry':['kk.','.ok'],'open':['kk','ok'],'shut':['..','kk'],'wide':['oo','ok']}[q['eye']]; h.stamp((3.2,1.6,3.6*z),(.65,.25,.8*z),o,{'k':'181018','o':'ffb42a'})
    wing(B,(2.5,3.4,-4.2),q['up'] if q['up2'] is None else q['up2'],q['sweep'],q['fold'],-1,curl=q['curl']); wing(B,(2.5,3.4,4.2),q['up'],q['sweep'],q['fold'],1,curl=q['curl'])
    f=q['feet']; wf=lambda v_:v_
    for z in(1,-1):
        hip=A(-3,-5,2.4*z); an=hip+(A(-7,-2,0)*(1-f)+A(2.5,-8.5,0)*f); B.cone(hip+A(0,1,0),hip,2.2,1.7,BODY,.8); B.cone(hip,an,1.0,.9,FEET); 
        d=A(-1,-.3,0)*(1-f)+A(.9,-.55,0)*f
        if q['land']: d=A(1,-.05,0)
        for k in(-1,0,1): B.cone(an,an+nrm(d+A(0,0,k*.55))*5.2,.9,.6,FEET)
        B.sheet([[an+nrm(d+A(0,0,-.55))*4.4,an+nrm(d)*4.4],[an+nrm(d)*4.4,an+nrm(d+A(0,0,.55))*4.4]],.3,FEET)
    if q['bolt']:
        o=B.P(A(-3,-5,0)+(A(-11,-3.6,0)*(1-f)+A(4.6,-11.4,0)*f)); b=N(S,o,rz(q['pitch']*.4-6)); b.cone((-5,0,0),(5.5,0,0),1.5,1.5,IRON); b.disc((-5.8,0,0),(1,0,0),2.9,1.0,RUST,n=6); [b.ring((x,0,0),(1,0,0),1.5,.4,STEEL) for x in(.5,2.4,4.3)]
    return n
C=dict(yaw=36,pitch=11,size=(176,160),foot=(84,16),zoom=1.1)
D=lambda **k:render(gull(k),**C)
def rows():
    fl=[D(up=58,curl=20,y=51),D(up=18,curl=12,y=53,sweep=4),D(up=-30,curl=-26,y=55.5,sweep=-4),D(up=-6,curl=-50,fold=.35,y=54,sweep=22)]
    idle=[D(up=48,curl=16,y=50,feet=.55,pitch=12,hp=-14),D(up=8,curl=6,y=52,feet=.55,pitch=12,hp=-14),D(up=-34,curl=-22,y=54,feet=.55,pitch=12,hp=-14),D(up=2,curl=-44,fold=.4,y=53,feet=.55,pitch=12,hp=-14,sweep=20)]
    warn=[D(up=66,curl=18,y=58,pitch=24,hp=-30,feet=.7,jaw=18,tail=-20),D(up=80,curl=24,y=62,pitch=34,hp=-46,feet=.8,jaw=44,tail=-30),D(up=74,curl=20,y=62.5,pitch=34,hp=-46,feet=.8,jaw=46,tail=-30)]
    dive=[D(up=62,sweep=52,fold=.55,curl=0,y=50,pitch=-22,hp=-6,jaw=6,neck=(11,2.5)),D(up=38,sweep=66,fold=.72,y=33,dx=8,pitch=-42,hp=4,neck=(13,1.5),jaw=26),D(up=40,sweep=60,fold=.6,y=28,dx=16,pitch=-34,hp=2,neck=(13.5,1.5),jaw=2),D(up=66,curl=26,y=33,dx=10,pitch=14,hp=-14,feet=.6,tail=-26,jaw=10),D(up=-34,curl=-22,y=44,pitch=16,hp=-16,feet=.4)]
    hit=[D(up=70,up2=-20,curl=-20,fold=.2,y=54,dx=-8,pitch=38,roll=16,hp=30,jaw=50,feet=1,eye='shut',tail=30,bolt=False)]
    st=[D(up=14,curl=-50,fold=.3,y=30,pitch=-6,hp=-34,feet=.9,eye='shut',jaw=16,tail=10,roll=8,bolt=False),D(up=-14,curl=-40,fold=.3,y=32,pitch=-4,hp=-26,feet=.9,eye='shut',jaw=22,tail=14,roll=-8,bolt=False)]
    de=[D(up=40,up2=10,curl=-30,fold=.4,y=28,pitch=20,roll=14,hp=16,feet=1,eye='shut',jaw=30,bolt=False),D(up=-14,curl=-10,fold=.2,sweep=30,y=9,pitch=2,hp=-8,feet=0,eye='wide',jaw=0,neck=(8,3),bolt=False),D(up=12,curl=-6,fold=1,sweep=88,y=8.4,pitch=4,hp=-10,feet=0,eye='open',jaw=0,neck=(6,5),hy=30,bolt=False)]
    return [('Idle','hanging in the wind',idle,'8 7 8 9'),('Fly','',fl,'6 6 6 7'),('Warning','climbs and screams',warn,'8 10 10'),('Attack','dive',dive,'6 5 14 6 8'),('Hit','drops its bolt',hit,'28'),('Held in time','',[held(dive[1])],'hold'),('Staggered','',st,'9 9'),('Defeated','sits down in a huff',de,'8 10 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(up=48,curl=16,y=50,feet=.55,pitch=12,hp=-14),D(up=38,sweep=66,fold=.72,y=33,dx=8,pitch=-42,hp=4,neck=(13,1.5),jaw=26)],z=6)
    else: import sheet; sheet.go('wreck-gull','Wreck Gull','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='far wing gets muddled when both wings are folded.',move=-2.2,fx=460)
