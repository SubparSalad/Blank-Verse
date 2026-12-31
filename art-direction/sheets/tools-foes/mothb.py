"""Welding Moth: a Lamp Moth that found work in the Embers. Heat-blued steel wings, a welder's mask, and a torch for a tongue."""
from pal import *
import moth as m, sys
STEELB=Mat('14161e 2c323e 4e5866 7c8894 b0b8bc e6ebe6',gloss=.4,bias=.04); m.BRASS=STEELB; m.BR2=STEELB; m.EN=Mat('2a1a14 5a3018 94521e cc8030 f0b85c',gloss=.2,bias=.06); m.COPPER=IRON
GASL=Mat('1444a0 2c7cd4 5cbcf0 a8ecff f0ffff',bias=.26,gain=.62,gloss=.3,glow=1); SOOT=fur('16141a 2c2830 47414a 6a6268 948a8a',.12); GREENG=Mat('0c3428 1c6a4c 48b07c b8f0c0',bias=.25,gloss=.4); JET=Mat('2c78e0 58b8ff c4f4ff',bias=.38,gain=.4,glow=1)
T=[Mat(c,bias=.12) for c in('7c6a3a b89c54 e6cc84','7a4a22 b87634 e8ac5c','5a2438 8c3c58 c06c84','2c2a68 48489c 7a80cc','14406c 2470a0 5cacd0','1c2434 343f52 566478')]
def temper(back=False):
    def p(l,q,n):
        z=np.abs(q[:,2]); x=q[:,0]; d=np.hypot(x*.8+(2 if back else 0),z)+noise(q,.25,3)*4.5-2; k=(33 if not back else 25)/33; rib=groove(np.arctan2(z-1,x+(2 if not back else 8)),np.linspace(.35,2.9,7),.028); B=[9,15,20,24.5,29,99]; L=[]; lo=-9
        for b,mt in zip(B,T): L.append(((d>=lo*k)&(d<b*k),mt)); lo=b
        return l*.9+.10-.2*rib,L+[(rib,STEELB)]
    return p
EB=Mat('3a3a44 666672 9a9aa2 d0d0cc',bias=.2); W1,W2=EB.w(temper()),EB.w(temper(True))
def torch(B,q):
    """the mask over the face and the torch under it; f is the pilot flame"""
    h=B.at((9.5,1.2,0),rz(q['hp'])); g=h.grp(); h.box((3.6,.2,0),(1.6,5.6,4.6),1.4,IRON,1,g); h.box((2.0,-3.6,0),(2.4,2.6,3.8),1.2,IRON,1.4,g); h.box((5.2,1.6,0),(.8,1.9,3.6),.6,GREENG if q['eye'] else DARK); h.box((5.4,3.9,0),(.7,.5,4.4),.3,RUST); h.stamp((6.2,2.0,0),(1,0,.3),['..ww'],{'w':'f0fff0'})
    a=q.get('tch',-28); t=h.at((3.6,-5.0,0),rz(a)); t.cone((0,0,0),(6.5,0,0),1.7,1.5,RUST); t.ring((3.2,0,0),(1,0,0),1.7,.7,STEELB); t.cone((6.5,0,0),(9.6,0,0),1.5,2.1,STEELB); f=q.get('fl',1.)
    if f: t.cone((9.8,0,0),(11.6+3.4*f,0,0),1.5,.4,JET); t.glow((12,0,2),9+5*f,.7*min(f,1.5),(110,200,255))
    B.curve([(12,-4.6,1.0),(6,-10,3),(-2,-8.6,4.4),(-8,-4.6,4.4)],.9,.9,Mat('3a1410 7a2c1c b85030'),8)
C=dict(m.C); D=lambda **k:render(m.moth(k,W1,W2,SOOT,GASL,torch),**C)
def rows():
    fl=[D(up=78,lag=-8,y=48),D(up=48,lag=-16,y=50),D(up=-14,lag=-14,y=52.5),D(up=36,lag=20,y=50.5)]
    mv=[D(up=76,lag=-10,y=49,pitch=-12,hp=10,ab=6),D(up=42,lag=-20,y=51,pitch=-14,hp=12,ab=2),D(up=-32,lag=-10,y=54,pitch=-14,hp=12,ab=-4),D(up=34,lag=22,y=52,pitch=-12,hp=10,ab=2)]
    dw=[D(up=70,lag=-6,y=52,pitch=14,ant=-.2,legs=.4),D(up=82,lag=0,y=55,pitch=24,ant=-.4,legs=.8,ab=-12,fl=0),D(up=78,lag=-3,y=55.4,pitch=24,ant=-.4,legs=.8,ab=-13,fl=0)]
    dv=[D(up=72,sweep=26,lag=6,y=44,dx=6,pitch=-32,hp=16,legs=1,ab=10,tch=0),D(up=66,sweep=36,lag=6,y=31,dx=15,pitch=-36,hp=20,legs=1.2,ab=16,lamp=1.6,tch=10,fl=1.6),D(up=64,lag=-10,y=38,dx=8,pitch=16,legs=.4),D(up=-26,lag=-10,y=48,pitch=8)]
    hw=[D(up=70,lag=-6,y=50,pitch=10,ant=.6,lamp=1.3,ab=-16,tch=-14,fl=.6),D(up=84,lag=0,y=52,dx=-4,pitch=20,ant=1,lamp=1.8,ab=-30,tch=-22,fl=1.8,legs=.6),D(up=78,lag=-4,y=52,dx=-5,pitch=20,ant=1,lamp=2.2,ab=-32,tch=-22,fl=2.4,legs=.6)]
    ht=[D(up=30,lag=-20,sweep=-10,y=47,dx=4,pitch=-8,hp=4,ant=.4,lamp=2.2,ab=6,tch=0,fl=2.6),D(up=-24,lag=-14,sweep=-10,y=49,dx=3,pitch=-10,hp=6,ant=.4,lamp=1.9,ab=8,tch=4,fl=2.8),D(up=34,lag=18,y=49,dx=2,pitch=-6,hp=4,lamp=1.3,tch=-2,fl=2.2),D(up=-20,lag=-10,y=51,lamp=.9,fl=.6)]
    hit=[D(up=74,up2=-14,lag=20,y=50,dx=-8,pitch=32,roll=16,hp=-20,ant=-1.2,legs=1.2,ab=-30,lamp=.5,fl=0)]
    st=[D(up=-10,lag=26,y=33,pitch=-10,roll=9,hp=-26,ant=-1.5,lamp=.35,ab=10,fl=.3),D(up=16,lag=-16,y=35,pitch=-8,roll=-8,hp=-20,ant=-1.6,lamp=0,ab=6,fl=0)]
    de=[D(up=40,up2=0,lag=10,y=28,pitch=-16,roll=16,hp=-10,ant=-1.4,lamp=.35,fl=.2),D(up=-4,lag=-4,y=10.5,pitch=-2,hp=-4,ant=-1.8,lamp=.3,eye=0,legs=1.5,ab=-14,fl=0,tch=10),D(up=-8,up2=4,lag=-6,y=10,pitch=-3,hp=-8,ant=-2.0,lamp=0,eye=0,legs=1.5,ab=-16,fl=0,tch=12)]
    return [('Idle','',fl,'7 6 7 7'),('Fly','',mv,'6 6 6 6'),('Warning 1','pulls up and shuts off the torch',dw,'8 10 12'),('Attack 1','dive',dv,'5 14 6 8'),('Warning 2','the torch flares',hw,'10 12 14'),('Attack 2','heat (the long flame is a separate effect)',ht,'6 10 10 10'),('Hit','',hit,'28'),('Held in time','',[held(dv[0])],'hold'),('Staggered','the flame sputters',st,'9 9'),('Defeated','the flame goes out',de,'8 10 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][2],R[3][2][0],R[4][2][2],R[5][2][1],R[9][2][2]],z=4,cols=3,out='scratch/s1.png')
    else: import sheet; sheet.go('welding-moth','Welding Moth','Chapter 4 foe. First pass, free method. # drawings.',rows(),C,rough='the long torch flame is a separate effect still to draw.',move=-1.8,fx=460)
