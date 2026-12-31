"""Furnace Hand: a walking furnace from the Embers. Flat iron cap, red neckerchief, a coal shovel as long as it is tall, and a door in its belly."""
from man import *
import sentry as sn
from sentry import penam,GLASS
IRB=Mat('100e14 211d24 3a3338 564a48 78675c a58f78',gloss=.35,bias=.04); BRICK=Mat('3a1410 6a281c 984030 c2664a e09c78',bias=.03)
def psoot(l,q,n): v=fbm(q,.16,7); r=l+(noise(q,.6,2)-.5)*.14; return r,[(v>.66,RUST)]
IRP=IRB.w(psoot); IRL=Mat('1c1a20 36313a 57504f 7d726a a89a86 d4c6a8',gloss=.35,pat=psoot,bias=.04)
def pbrick(l,q,n):
    a=np.arctan2(q[:,2],q[:,0])*17; y=q[:,1]; row=np.floor(y/4.4); g=(np.abs(y/4.4-np.round(y/4.4))*4.4<.5)|(np.abs(((a+row*3.6)/7.2)%1-.5)*7.2>3.1); h=(np.sin(row*12.9+np.floor((a+row*3.6)/7.2)*78.2)*43758.5)%1; r=l+(h-.5)*.18; return np.where(g,r-.24,r),[((h>.86)&~g,IRL)]
BK=BRICK.w(pbrick); COAL=Mat('140e12 2a1c1c 4a2c20'); EMB=Mat('a8300c e8641a ffa838 ffe07a fffbe0',bias=.45,gain=.5,glow=1)
def pfire(l,q,n): h=np.hypot(q[:,1]+3,q[:,2]*.8); w=noise(q,.55,5); return .80-h*.066+w*.32,[]
def pcoal(l,q,n): v=noise(q,.55,8); return l,[(v>.52,EMB)]
HOTB=Mat('d86a18 ffa838 ffe07a',bias=.5,gain=.5,glow=1); FIREM=Mat('7a1c08 c83c0c f47c1c ffc040 fff0a0 ffffff',pat=pfire,glow=1); COALM=COAL.w(pcoal); SCAR=cloth_=Mat('4a1014 86201e b83a2c dc6a4a f4a684',bias=.05); PEEP=Mat('d86a18 ffb444 ffe68c fffbe0',bias=.5,gain=.5,glow=1); PEEP0=Mat('2a2024 443438')
class Furn(Man):
    hipw=9.5; hipy=-1; shw=20; shy=35; thigh=13.5; shin=13; ua=17; fa=17; neck=(3,49,0); faces=False; base=dict(yaw=40,pel=(0,29,0),lean=4,fR=(-9,7,12),fL=(9,7,-11),hR=(23,38,26),hL=(24,46,-18),eR=(-.8,-.6,.6),eL=(-.7,-.6,-.6),gp=40,door=.12,fire=1.)
    def leg(s,n,hip,kn,ank,toe,pitch,side,q):
        n.ell(hip,5.6,IRB); t,L=bone(n,hip,kn); t.cone((0,0,0),(L,0,0),5.2,5.0,IRP); n.ell(kn,5.2,BRASS); f=bone(n,kn,kn+nrm(toe),(0,1,0))[0]; f.disc((4.8,0,0),(1,0,0),3.4,.8,IRL)
        c,L=bone(n,kn,ank); g=n.grp(); c.cone((3,0,0),(L-2,0,0),5.4,7.6,IRP,.6,g); c.ring((L*.45,0,0),(1,0,0),6.4,1.0,BRASS); F=footframe(n,ank,toe,pitch); g=n.grp(); F.box((3,-3.4,0),(10.5,3.4,7.6),2.4,IRL,.8,g); F.box((3,-6.2,0),(12,.9,8.2),.7,IRB); [F.ell((11.6,-1.4,z),1.0,BRASS) for z in(-4.6,0,4.6)]
    def torso(s,B,W,q):
        W.box((0,-1,0),(8.5,5,12),3.4,IRP); fi=q['fire']; d=q['door']
        g=B.grp(); B.ell((0,19,0),(18,18.5,19.5),BK,2,g); g2=B.grp(); B.ell((0,33,0),(15,11,18.5),IRP,2,g2)
        for y,r in((8.0,16.6),(30.4,17.2)): B.ring((0,y,0),(0,1,0),r,1.7,IRL,1.0); [B.ell(((r+1.4)*math.cos(t),y,(r+1.4)*math.sin(t)),1.0,BRASS) for t in np.linspace(0,2*math.pi,14,False)]
        # door frame, fire, and the door itself on a side hinge
        e=B.at((16.0*math.cos(.36),18.4,16.4*math.sin(.36)),ry(-20.6)); e.ring((0.6,0,0),(1,0,0),9.6,1.9,IRL,1); e.disc((.2,0,0),(1,0,0),9.0,1.2,FIREM if fi>.15 else COALM.w(None) if 0 else (COALM if fi>.05 else DARK))
        if fi>.15 and d>.3: r_=np.random.default_rng(3); [e.ell((2.2+r_.uniform(0,1.6),-5.6+r_.uniform(0,2.4),z),(2.0,1.9,2.0),COALM) for z in(-5,-2,1.4,4.6)]
        D=e.at((1.6,0,-9.8),ry(-(d*118))); g=D.grp(); D.disc((1.2,0,9.8),(1,0,0),9.2,1.1,IRP); D.ring((2.2,0,9.8),(1,0,0),7.9,.9,IRL); [D.box((2.7,y,9.8),(.5,.75,5.2-abs(y)*.35),.3,HOTB if fi>.15 else DARK) for y in(-3.8,-1.2,1.4,4.0)]; D.cone((2.6,0,17.6),(4.6,0,17.6),1.2,1.2,BRASS); D.cone((4.6,-2.4,17.6),(4.6,2.4,17.6),1.1,1.1,BRASS)
        if fi>.15: e.glow((9,-2,0),(14+26*d),(.45+.75*d)*fi,(255,150,50))
        # gauge, pipes, neckerchief
        B.disc((9.4,37.2,12.6),nrm((.7,.2,.7)),4.0,1.0,BRASS); B.disc((10.2,37.4,13.4),nrm((.7,.2,.7)),2.9,.5,WHITE.w(None,bias=.3)); B.stamp((10.9,37.6,14.1),(.7,.2,.7),['..k','.k.','k..'],{'k':'a02018'}); B.curve([(-8,40,14),(-15,36,16),(-18,24,14),(-16,12,12)],2.0,2.0,COPPER,8); B.curve([(-8,40,-14),(-16,42,-12),(-20,48,-8)],2.0,2.0,COPPER,6)
        for z,h in((7,64),(-7,58)): B.cone((-12,40,z),(-14.5,h,z*1.1),3.6,3.0,IRP); B.ring((-14.5,h,z*1.1),(-.1,1,0),3.4,1.1,IRL); B.disc((-14.6,h+.6,z*1.1),(-.1,1,0),2.6,.4,DARK); B.ring((-13.2,50,z*1.05),(-.1,1,0),3.6,.8,BRASS)
        g=B.grp(); B.ring((1,44.6,0),(.12,1,0),10.4,2.5,SCAR,1.0,1,g); B.tri((9,45.6,8.4),(13.4,43.4,-6),(15.6,33.8,4.4),1.1,SCAR,.8,g); B.curve([(-8,45.4,7),(-13,44,12),(-17+q['wind'][0],40+q['wind'][1]*.5,15)],2.0,1.0,SCAR,5)
    def head(s,H,q):
        fi=q['fire']; g=H.grp(); H.ell((0,1.6,0),(8.8,8.8,9.0),IRL,.8,g); H.cone((0,-4,0),(0,0,0),8.6,9.0,IRL,.8,g)
        for z in(4.0,-3.4): e=H.at((7.4,2.6,z),ry(-14 if z>0 else 10)); e.ring((.6,0,0),(1,0,0),2.9,1.0,BRASS); e.disc((.2,0,0),(1,0,0),2.7,.7,PEEP if fi>.15 and q.get('lid',0)<.9 else PEEP0); e.box((1.4,3.0-q.get('lid',.3)*2.8,0),(1.0,1.0,3.0),.5,IRL,R=rx(-16 if z>0 else 16)); e.glow((3,0,0),7,.6*fi,(255,190,90))
        # speaking grille moustache of brush bristle
        for z in(1,-1): [H.curve([(8.6,-2.6,.8*z+i*1.5*z),(10.6,-4.2-i*.2,1.6*z+i*1.9*z),(9.6,-7.4+i*.9,2.6*z+i*2.4*z)],1.3,.6,BONE if i%2 else ROPE,4) for i in range(4)]
        # flat iron cap with a peak
        g=H.grp(); H.ell((-1.2,8.4,0),(10.8,4.4,10.8),IRP,1.4,g); H.box((8.4,6.6,0),(5.0,.9,7.0),.8,IRP,1.6,g,R=rz(-12)); H.ring((-.4,6.6,0),(.04,1,0),9.6,1.1,BRASS); H.ell((-1.2,12.8,0),1.5,BRASS); [H.ell((10.2*math.cos(t)-1,9.0,10.2*math.sin(t)),.8,BRASS) for t in np.linspace(.6,.6+2*math.pi,8,False)]
    def arm(s,n,sh,el,w,side,B,q):
        t,L=bone(n,sh,el); t.cone((0,0,0),(L,0,0),4.2,4.0,IRB); t.cone((3,2.6,0),(L-1,2.4,0),1.5,1.3,COPPER); n.ell(el,4.8,BRASS); c,L2=bone(n,el,w); g=n.grp(); c.cone((3,0,0),(L2-2,0,0),5.2,7.2,IRP,.6,g); c.ring((L2-3,0,0),(1,0,0),7.0,1.4,BRASS); c.ring((L2*.42,0,0),(1,0,0),6.2,.9,IRL)
        b=B.at((0,s.shy+1.0,s.shw*side),rx(12*side)); g=n.grp(); b.ell((0,0,0),(10.4,9.6,8.8),IRL,.5,g); b.ring((0,-3.4,1.0*side),(0,1,0),9.6,1.2,BRASS); [b.ell((9.2*math.cos(t),2.6,8.0*math.sin(t)),1.0,BRASS) for t in np.arange(8)*math.pi/4]
        h=c.at((L2+2.6,0,0)); g=n.grp(); h.ell((0,0,0),(4.4,5.0,4.8),LEATHER,.8,g)
        if side>0 or q.get('two'): [(h.cone((1.5,3.4,z),(4.6,.6,z),1.9,1.7,LEATHER),h.cone((4.6,.6,z),(2.4,-3.4,z),1.7,1.5,LEATHER)) for z in(-3.4,0,3.4)]
        else: cu=q.get('grab',.4); [(h.cone((2,1.5,z),(7.2,2.0-cu,z*1.3),1.9,1.7,LEATHER),h.cone((7.2,2.0-cu,z*1.3),(9.6-3*cu,-1.8-2*cu,z*1.35),1.7,1.3,LEATHER)) for z in(-3.4,0,3.4)]
    def weapon(s,n,q,g,d,u):
        f,_=bone(n,g-d*q['gp'],g+d,u); f.cone((4,0,0),(56,0,0),2.2,2.2,WOOD.w(lambda l,q,n:l+(noise(q*np.array((.2,1,1)),1.2,3)-.5)*.24)); f.cone((0,0,-5.4),(0,0,5.4),1.9,1.9,IRL); f.cone((0,0,0),(5,0,0),2.4,2.4,IRL)
        b=f.at((56,0,0),rz(8)); g=n.grp(); b.cone((-6,0,0),(3,0,0),2.8,3.2,IRL,1,g); b.plate((13,0,0),np.array([A(1,0,0),A(0,0,1),A(0,-1,0)]).T,[(-11,-8),(-8,-10.5),(6,-10.5),(13,-6),(14.5,0),(13,6),(6,10.5),(-8,10.5),(-11,8)],1.0,.6,IRL,.6,g); [b.box((10,1.6,z*10.4),(9,2.4,.9),.7,IRL,.8,g) for z in(1,-1)]; b.box((1.6,1.8,0),(.9,2.6,9),.7,IRL,.8,g)
        if q.get('coals',1): r=np.random.default_rng(5); [b.ell((6+r.uniform(-2,9),3.2+r.uniform(0,1.6),r.uniform(-6,6)),r.uniform(2.6,3.6),COALM) for _ in range(9)]; b.glow((10,9,0),18,.5*q['fire'],(255,150,50))
ID=dict(hR=(-9,31,34),eR=(-.8,-.1,.6),hL=(27,44,-14),wpn=('L',(.10,1,.02),(-.35,.05,.93)),gp=40)
M=Furn(); C=dict(size=(300,226),foot=(122,20),zoom=1.12)
def D(**k):
    if 'wpn' not in k: k['wpn']=('R',(.34,1,.04),(-.9,.3,0))
    return M.shot(k,**C)
def rows():
    def I(dy=0,**k): return D(**{**dict(pel=(0,29+dy,0)),**ID,**k})
    idle=[I(),I(-.8,door=.16),I(-1.6,door=.2,hyaw=6),I(-.7,door=.15,hyaw=3)]
    mv=[I(-1,fR=(12,7,12),pR=12,fL=(-11,7,-11),lean=7,twist=-6),I(-2.2,fR=(9,7,12),fL=(-13,9,-11),pL=-20,lean=9,twist=-3),I(.6,fR=(0,7,12),fL=(-2,14,-11),pL=-10,lean=6,roll=-2),I(-1,fR=(-10,7,12),fL=(12,7,-11),pL=12,lean=7,twist=7),I(-2.2,fR=(-13,9,12),pR=-20,fL=(9,7,-11),lean=9,twist=4),I(.6,fR=(-2,14,12),pR=-10,fL=(0,7,-11),lean=6,roll=2)]
    W=lambda **k:D(**{**dict(lean=-12,twist=-30,pel=(-5,29,0),hR=(-14,68,20),wpn=('R',(-.75,.7,.1),(.30,.30,.90)),gp=18,hL=(24,50,-22),lid=0,fL=(13,7,-11),fR=(-13,7,12)),**k})
    w1=[D(lean=-4,twist=-14,pel=(-2,29,0),hR=(10,56,27),wpn=('R',(-.25,.95,.1),(-.3,-.1,.95)),gp=26,hL=(20,40,-26)),W(door=.2),W(pel=(-6,28.4,0),lean=-14,door=.28)]
    a1=[D(lean=6,twist=4,pel=(2,29.6,0),hR=(18,78,12),wpn=('R',(.25,1,0),(1,-.2,0)),gp=18,hL=(14,74,-6),two=1,fL=(17,9,-12),pL=12,fR=(-15,7,12)),D(lean=28,twist=22,pel=(7,25,0),fL=(20,7,-12),fR=(-17,8,12),pR=-14,hR=(38,38,10),wpn=('R',(1,-.35,0),(0,-1,0)),gp=16,hL=(34,40,-6),two=1,coals=0,door=.3),D(lean=33,twist=24,pel=(8,22.6,0),fL=(20,7,-12),fR=(-18,8,12),pR=-16,hR=(37,23,12),wpn=('R',(1,-.20,.05),(0,-1,0)),gp=16,hL=(33,26,-6),two=1,coals=0,door=.4),D(lean=30,twist=22,pel=(8,23.4,0),fL=(20,7,-12),fR=(-18,8,12),pR=-14,hR=(37,24,12),wpn=('R',(1,-.18,.05),(0,-1,0)),gp=16,hL=(33,27,-6),two=1,coals=0,door=.24),D(lean=14,twist=6,pel=(3,27,0),fL=(14,7,-12),fR=(-13,7,12),hR=(32,38,20),wpn=('R',(.7,.7,.05),(-.7,.7,0)),gp=26,hL=(12,28,-28),coals=0)]
    SH=dict(hR=(-15,36,31),eR=(-.9,.1,.5),wpn=('R',(-.22,1,.0),(-.3,0,.95)),gp=34)
    w2=[D(lean=-3,pel=(-1,29,0),door=.35,hL=(26,34,-20),fire=1.1,**SH),D(lean=-10,pel=(-5,29.6,0),door=.7,hL=(16,54,-30),fire=1.3,lid=.6,**SH),D(lean=-13,pel=(-6,30,0),door=.9,hL=(12,58,-32),fire=1.6,lid=.7,**SH)]
    a2=[D(lean=12,pel=(4,28,0),door=1,hL=(4,46,-34),fire=1.7,fL=(17,7,-12),fR=(-15,7,12),**{**SH,'hR':(-14,34,32)}),D(lean=19,pel=(7,26,0),door=1,hL=(0,42,-34),fire=1.9,fL=(19,7,-12),fR=(-17,7,12),pR=-8,**{**SH,'hR':(-14,33,32)}),D(lean=17,pel=(6,26.4,0),door=1,hL=(0,41,-34),fire=1.4,fL=(19,7,-12),fR=(-17,7,12),pR=-8,**{**SH,'hR':(-14,33,32)}),D(lean=6,pel=(1,28,0),door=.4,hL=(18,32,-27),fire=.7,lid=.6,**SH)]
    hit=[D(lean=-19,twist=16,pel=(-9,28,0),fL=(7,12,-11),pL=18,fR=(-14,7,12),hR=(14,58,31),wpn=('R',(-.1,1,.3),(-.9,-.1,0)),gp=32,hL=(12,62,-34),hpitch=14,hyaw=-14,door=.55,fire=.8,lid=.8,coals=0)]
    dn=dict(pel=(-2,20,0),fL=(18,7,-12),fR=(-15,5,13),pR=-30,coals=0)
    sg=[D(lean=22,hpitch=-14,fire=.5,door=.3,hR=(31,36,12),wpn=('R',(.12,1,.0),(-.4,0,.92)),gp=36,hL=(22,18,-22),lid=.7,**dn),D(lean=25,hpitch=-18,fire=.3,door=.36,hR=(31,34,12),wpn=('R',(.12,1,.0),(-.4,0,.92)),gp=34,hL=(22,16,-22),lid=1,**dn)]
    fl=((26,6,34),(1,0,.22),(0,1,0)); sit=dict(fL=(22,7,-13),pL=26,fR=(20,7,14),pR=26,kR=(.3,1,.4),kL=(.3,1,-.4),coals=0)
    de=[D(lean=4,pel=(-4,24,0),roll=6,hR=(14,28,30),hL=(10,22,-32),wpn=((26,24,34),(.9,.5,.2),(0,1,0)),fire=.5,door=.5,lid=.7,fR=(-8,7,12),fL=(14,7,-12),coals=0),D(lean=2,pel=(-7,12,0),hR=(8,9,33),hL=(8,9,-33),wpn=fl,fire=.3,door=.8,lid=1,hpitch=-10,**sit),D(lean=4,pel=(-7,11.4,0),hR=(9,7.6,33),hL=(9,7.6,-33),wpn=fl,fire=.1,door=.9,lid=1,hpitch=-22,**sit)]
    return [('Idle','leans on the shovel',idle,'16 16 16 16'),('Walk','heavy',mv,'9 9 9 9 9 9'),('Warning 1','shovel goes back',w1,'10 14 18'),('Attack 1','slams a shovelful of coals down',a1,'5 4 20 8 10'),('Warning 2','the belly door swings open',w2,'10 12 16'),('Attack 2','heat (the flame is a separate effect)',a2,'5 12 14 12'),('Hit','',hit,'28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','the fire burns low',sg,'14 14'),('Defeated','sits down, fire out',de,'8 12 hold')]
if __name__=='__main__':
    import sys
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][2],R[3][2][2],R[4][2][2],R[5][2][1],R[8][2][0],R[9][2][2]],z=3,cols=4)
    else: import sheet; sheet.go('furnace-hand','Furnace Hand','Chapter 4 foe. First pass, free method. # drawings.',rows(),C,rough='the flame and the scattered coals are separate effects still to draw.',move=-.6,fx=430)
