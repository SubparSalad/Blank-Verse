"""Soldiers of the two living kingdoms. Karstholm: grey steel, forest green, pike. Solanterre: white linen, coral sash, sea blue. All adults, all beaten and never killed."""
from folk import *
GRNC=cloth('0e1a14 1c3324 2e5038 487252 6e9870 a4c49a',.08,2); GREYC=cloth('1c1e26 30343e 4c525c 6f767c 989e9c c8cabe',.07,3); PN=cloth('17181e 272931 3c3f48 585c62 7a7e7e',.07,5); STL=Mat('1a1d26 343a46 5a636e 8a949a bcc4c0 f0f2e6',gloss=.4,gain=.95); FELT=cloth('241418 47262a 6f3c3a 98584c c07c64',.06,4); GOLD=BRASS
LINEN=cloth('6a6068 9a9094 c6bfb8 e8e2d2 fcf8ea fffef8',.06,2,bias=.06); CORAL=cloth('4a141a 842a28 bc4a38 e4744c f8a472 ffd0a0',.07,3); SEA=cloth('0c2436 164258 24667c 3c8ea0 6cbcc0 b0e4d8',.07,4); STRAW=Mat('5a3e1c 8c662c bc9244 e0bc68 f8e09c',pat=lambda l,q,n:l+(((q[:,1]*1.0+np.hypot(q[:,0],q[:,2]))%2.2)<.7)*-.14); TAN=cloth('3a261c 624432 8a6648 b48c64 d8b48a',.07,6)
HD=Mat('17100e 2e1e18 4a3224 6c4a32 926a48'); HF=Mat('5c3a1c 8c6028 bc8a3c e0b45c f8dc94',bias=.05); HB=Mat('0e0c12 1c1a24 2e2b38 47434f 676270')
def pike(f,L=66):
    f.cone((0,0,0),(L,0,0),1.35,1.25,WOOD); f.cone((-1,0,0),(3,0,0),1.7,1.6,STL); [f.cone((x,0,0),(x+1.6,0,0),1.8,1.8,STL) for x in(18,L-6)]
    f.plate((L+2,0,0),I3,[(-3,-1.2),(1,-3.0),(12,0),(1,3.0),(-3,1.2)],.45,.35,STL); f.plate((L-1,3.4,0),I3,[(-3,-2.5),(3,-2.5),(5.2,3.2),(1,1.4),(-3.4,4.0)],.45,.3,STL); f.cone((L-1,-1,0),(L-2,-6.4,0),1.1,.25,STL)
class Kar(Folk):
    """Karstholm Guard: steel cap with a stone-grey hood, green tabard with a tower on it, pike"""
    sk='fair'; coat=GREYC; sleeve=GREYC; cuff=STL; pant=PN; boot=Mat('14100f 281e1b 40312a 5e493b 806650'); cap=STL; tail=(GRNC,17,-42,42,3.5); belt=STRAP; brow=(92,60,34); eye=(58,88,104)
    def leggear(s,n,hip,kn,ank,toe,side,q): f=bone(n,kn,kn+nrm(toe),(0,1,0))[0]; g=n.grp(); f.ell((1.2,.2,0),(3.6,4.4,4.4),STL,.5,g)
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.6,-2.5,0),(7.2,8.2,7.4),GREYC,1.5,g); H.ring((.6,-8,0),(.25,1,0),6.4,2.0,GREYC,1.05,1.6,g)
        g=H.grp(); H.ell((-.6,4.4,0),(8.0,6.6,7.8),STL,1.2,g); H.ring((-.4,3.4,0),(-.05,1,0),8.0,1.0,STL,1.04,1,g); H.box((7.4,1.2,0),(.8,3.4,1.0),.5,STL); H.box((-.6,10.6,0),(5.4,1.3,.8),.6,STL); H.ring((-.4,5.0,0),(0,1,0),7.9,.55,GOLD)
    def gear(s,B,W,q):
        g=B.grp(); B.ell((.8,18.6,0),(6.6,8.0,7.0),TAB,1.4,g); B.ell((.8,9,0),(6.0,6.6,5.6),TAB,1.4,g); B.stamp((7.4,17,0),(1,0,0),['k.k.k','kkkkk','.kkk.','.k.k.','.kkk.'],{'k':'e6d8a8'}); B.ring((.6,25.2,0),(.1,1,0),5.0,1.7,STL,1.3,1,x=(0,0,1))
        o=q['belt']; o.cone((-2.5,-1,8.6),(-5,-11,9.8),1.6,1.1,STRAP); o.cone((-2.4,-.8,8.6),(-1.4,3.0,8.4),.9,.9,STL)
    def armgear(s,n,sh,el,w,side,B,q):
        b=B.at((0,s.shy+1.0,s.shw*side),rx(16*side)); g=n.grp(); b.ell((0,.5,.5*side),(4.9,4.4,4.5),STL,.5,g); b.ring((0,-2.6,1.0*side),(0,1,0),4.4,1.1,STL,1,1,g); c,L=bone(n,el,w); c.cone((2,0,0),(L-3.4,0,0),3.4,3.3,STL,.4)
    def weapon(s,n,q,g,d,u): pike(bone(n,g-d*q.get('back_',30),g+d,u)[0])
TAB=GRNC
class Sarge(Kar):
    """Karstholm Sergeant: big, grey-bearded, bearskin-high fur hat, a mace as long as his leg"""
    sk='pale'; k=1.0; coat=GRNC; sleeve=GRNC; shw=11.2; chest=(8.2,9.4,10.8); waist=(8.4,8.2,9.8); loose=1.2; hipw=5.6; brow=(120,112,108); eye=(70,84,92); tail=(GRNC,14,20,340,4.5); belt=STRAP
    def hat(s,H,q):
        W_=Mat('5a5458 8a8484 b8b2ac dcd6ca f6f0e2',bias=.05); H.ell((-1.4,.4,0),(6.8,6.6,6.8),W_,.8); beard(H,W_,6.5,5); moustache(H,W_,6.6,3.2,2.0)
        g=H.grp(); FU=fur('17141a 2a2630 443e48 645c64 8a8084',.14); H.ell((-1,9.0,0),(8.6,7.4,8.4),FU,1.5,g); H.ell((-1.4,14,0),(7.8,6.2,7.6),FU,1.5,g); r=np.random.default_rng(3)
        for i in range(16): t=i*math.pi/8; H.chain([(-1+7.8*math.cos(t),6.5+(i%3)*3.4,7.6*math.sin(t)),(-1+9.6*math.cos(t),4.6+(i%3)*3.4,9.4*math.sin(t))],[1.7,.4],FU,.5)
        H.disc((7.4,8.6,0),(1,.12,0),2.8,.8,GOLD); H.disc((8.3,8.7,0),(1,.12,0),1.5,.6,GRNC)
    def gear(s,B,W,q):
        g=B.grp(); B.ell((1.2,18.6,0),(8.6,8.8,10.4),STL,1.6,g); B.ell((1.6,10.5,0),(8.2,5.2,9.4),STL,1.6,g); [B.ell((9.8-abs(k-1)*.5,14+k*4.4,0),.9,GOLD) for k in range(3)]; B.ring((.8,26,0),(.1,1,0),5.6,2.2,GREYC,1.25,1,x=(0,0,1)); B.curve([(4,26,-7.4),(9.6,18,-1),(9.6,9,6),(2,4.4,10)],1.4,1.4,STRAP,8)
        o=q['belt']; o.cone((-2,-1,11),(-2,-6,11.4),2.2,2.6,LEATHER,.3)
    def armgear(s,n,sh,el,w,side,B,q):
        b=B.at((0,s.shy+1.6,s.shw*side),rx(18*side)); g=n.grp(); b.ell((0,.5,.5*side),(6.4,5.4,5.6),STL,.5,g); [b.ring((0,-2.4-2.0*i,(1.0+.6*i)*side),(0,1,0),5.6-.3*i,1.2,STL,1,1,g) for i in range(2)]; c,L=bone(n,el,w); c.cone((1.6,0,0),(L-3.2,0,0),3.9,3.9,STL,.4)
        for k in(0,1,2): c.box((L*.45+k*1.8,3.7,0),(.55,.4,1.8-k*.3),.2,GOLD)
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(u,d)); f.cone((0,-15,0),(0,30,0),1.7,1.7,IRON); f.cone((0,-17,0),(0,-14,0),2.6,2.2,GOLD); [f.cone((0,y,0),(0,y+3,0),2.1,2.1,STRAP) for y in(-9,-3,3)]; f.ell((0,33,0),(5.4,7.0,5.4),STL)
        for k in range(6): t=k*math.pi/3; e=A(math.cos(t),0,math.sin(t)); f.plate((0,33,0),np.array([e,A(0,1,0),np.cross(e,A(0,1,0))]).T,[(2,-7),(8.2,-3.4),(9.2,1.5),(7,5.6),(2,8)],.75,.45,STL)
        f.cone((0,39,0),(0,43,0),1.8,.5,GOLD)
class Sola(Folk):
    """Harbour Guard: white linen, coral sash, wide straw hat tied over a sea-blue scarf, a boat-hook partisan"""
    sk='tan'; coat=LINEN; sleeve=LINEN; cuff=GOLD; pant=SEA; boot=TAN; cap=None; glove=None; sole=Mat('3a261c 624432 8a6648'); tail=(LINEN,14,18,342,5); belt=CORAL; buckle=CORAL; loose=1.12; brow=(30,20,20); eye=(52,40,30); hatm=STRAW
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.6,.4,0),(6.7,6.6,6.9),HD,1,g); H.ring((.4,-7.6,0),(.25,1,0),5.6,2.1,SEA,1.05,1.4); H.chain([(-5,-8,2),(-9,-12,3),(-11,-18-q['wind'][1]*.4,4)],[2.2,2.4,.7],SEA)
        g=H.grp(); [H.ring((-.6,5.0+i*.36,0),(-.06,1,0),12.6-i*1.55,.85,s.hatm,1.0,1.6,g) for i in range(5)]; H.ell((-.6,7.0,0),(6.2,5.0,6.2),s.hatm,1.2,g); H.ring((-.6,7.4,0),(0,1,0),6.2,.8,CORAL)
    def gear(s,B,W,q):
        g=B.grp(); B.ell((.6,19.6,0),(6.6,6.6,8.6),SEA,1.4,g); B.ring((.2,14.8,0),(.05,1,0),6.7,.8,GOLD,1.22,x=(0,0,1)); B.stamp((7.4,20,0),(1,0,0),['.w.','w.w','.w.','.w.'],{'w':'fff4c8'})
        o=q['belt']; o.ring((0,-2,0),(0,1,0),7.0,1.5,CORAL,1.12,x=(0,0,1)); wd=o.R.T@A(*q['wind']); o.sheet([[(1,-1.5,8.6),(4,-1.5,8.2)],[A(0,-8,10)+wd*.12,A(4,-8,9.4)+wd*.12],[A(-1,-15,10.4)+wd*.35,A(3.4,-16,9.8)+wd*.35]],.6,CORAL)
    def armgear(s,n,sh,el,w,side,B,q):
        b=B.at((0,s.shy+.6,s.shw*side),rx(16*side)); b.ell((0,.4,.4*side),(4.8,3.8,4.3),GOLD); c,L=bone(n,el,w); [c.cone((L*.35+k*2,0,0),(L*.35+k*2+.8,0,0),3.3,3.3,CORAL) for k in(0,1)]
    def weapon(s,n,q,g,d,u):
        f=bone(n,g-d*q.get('back_',30),g+d,u)[0]; f.cone((0,0,0),(66,0,0),1.35,1.25,WHITE); [f.cone((x,0,0),(x+3,0,0),1.7,1.7,CORAL) for x in(16,26,36,46)]; f.cone((64,0,0),(69,0,0),1.9,1.7,GOLD); f.plate((69,0,0),I3,[(-1,-1.6),(3,-3.4),(13,0),(3,3.4),(-1,1.6)],.5,.35,STL); f.curve([(67,-1,0),(67,-6.4,0),(72,-8.0,0),(75,-5.4,0)],1.15,.35,GOLD,7)
class Solb(Sola):
    """Harbour Archer: sleeveless, hair in a knot, short coral cape, quiver at the hip, a tall white bow"""
    sk='deep'; sleeve=None; hair=HB; brow=(18,12,16); chest=(5.6,7.4,7.7); waist=(4.7,6.8,5.9); shw=8.0; loose=.98; tail=(LINEN,11,18,342,4.5); lip=(150,56,48)
    def arm(s,n,sh,el,w,side,B,q):
        g=n.grp(); a=nrm(w-el); n.ell(sh,3.3,s.skin,2,g); n.cone(sh,el,2.9,2.3,s.skin,2,g); n.cone(el,w-a*1.6,2.5,2.1,s.skin,1.4,g); c,L=bone(n,el,w); c.cone((2.4,0,0),(L-2.4,0,0),2.9,2.7,TAN if side<0 else GOLD); hand(n,w,a,s.skin,2.2,open=('R' if side>0 else 'L') in q['open'])
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.5,1.6,0),(7.1,7.0,6.9),HB,1.2,g); H.ell((-7,7.6,0),(3.7,3.7,3.7),HB,1.0); H.ring((-4.8,5.6,0),(.7,.7,0),2.9,.8,GOLD); locksh(H,[((5.2,4.6,3.2*z),(.3,-.8,.4*z),6,1.8) for z in(1,-1)]+[((4.4,5.6,1.0),(.6,-.5,.3),4.2,1.8)],HB); H.ring((-.8,3.6,0),(-.12,1,0),7.2,.8,CORAL,1.02); [H.ell((-.4,-4.6,6.8*z),1.0,GOLD) for z in(1,-1)]
    def gear(s,B,W,q):
        g=B.grp(); B.ell((.5,19.8,0),(6.1,6.4,7.9),SEA,1.4,g); wd=B.R.T@A(*q['wind']); 
        G=[]
        for t in(0,.35,.7,1): G.append([A(-3.2-t*4,25.5-t*15,z*(6.6+t*2.4))+wd*t**1.4*.7+A(math.sin(z*3)*t,0,0) for z in(-1,-.6,-.2,.2,.6,1)])
        B.sheet(G,.6,CORAL); B.curve([(3.6,25,-5.8),(5.4,25.4,0),(3.6,25,5.8)],1.3,1.3,CORAL,6)
        o=q['belt']; o.ring((0,-1.6,0),(0,1,0),6.4,1.2,CORAL,1.12,x=(0,0,1)); u=nrm(A(-.55,.8,.1)); a=A(2,-9,9); o.cone(a,a+u*15,2.2,2.6,TAN,.3); [o.cone(a+u*15+A(k*.9,0,k*.4),a+u*20.5+A(k*1.6,0,k*.5),.6,1.0,WHITE if k else CORAL) for k in(-1,0,1)]
    def weapon(s,n,q,g,d,u):
        """bow in the far hand; q['pull'] 0 to 1; q['nock'] shows the arrow"""
        p=q.get('pull',0); f=n.at(g,frame(d,u)); L=25-p*2.2; bk=-5.5-p*5.5
        for z in(1,-1): f.curve([(0,0,0),(1.6,L*.35*z,0),(-1.0-p*2,L*.75*z,0),(bk+1.0,L*z,0),(bk+3.4,(L+2.6)*z,0)],1.45,.65,WHITE,9)
        f.cone((0,-3,0),(0,3,0),1.8,1.8,CORAL); [f.ell((bk+1.4,L*z,0),1.0,GOLD) for z in(1,-1)]
        hn=f.inv(q['wR']) if p>0 else A(bk+1.2,0,0); [f.cone((bk+1.2,L*z,0),hn,.32,.32,WHITE) for z in(1,-1)]
        if q.get('nock'): a=hn+A(-1,0,0); e=A(9,.6,0); v=nrm(e-a); e=a+v*30; f.cone(a,e,.62,.62,WOOD); f.cone(e,e+v*4.2,1.5,.2,STL); [f.cone(a+v*1+A(0,z,0),a+v*5+A(0,z*.7,0),.7,.3,CORAL) for z in(1.1,-1.1)]
C=dict(size=(256,168),foot=(98,20)); CB=dict(size=(250,186),foot=(98,20)); CA=dict(size=(200,164),foot=(92,20))
# club poses
SG_FL=((10,3.6,28),(1,.05,.12),(0,.1,1))
# archer poses
BE=dict(eR=(-1,.35,.5),eL=(.2,-1,-.2))
def aim_(pel=(-2,37,0),h=(27,58,-4),pull=(0,0),p=0,d=(1,.03,0),nock=1,**k):
    return {**dict(pel=pel,fR=(-14,6,8),fL=(12,6,-6),hL=h,hR=pull if len(pull)==3 else (h[0]-10,h[1]+1,h[2]+3),wpn=('L',d,(0,1,.12)),pull=p,nock=nock,lean=0,twist=20,hyaw=2,wind=(-2,0,0)),**BE,**k}
def ready_a(b=0,**k): return {**dict(pel=(-2,37.6-b,0),fR=(-12,6,7),fL=(11,6,-5),hL=(18,44-b,-6),hR=(-4,38-b*.8,16),wpn=('L',(.9,-.25,0),(.25,1,.1)),lean=5,twist=12,hyaw=6,wind=(-3-b,b,0),eR=(-.9,-.3,.5),eL=(.2,-1,-.2)),**k}
BWARN=[dict(ready_a(0),hR=(-7,30,14),lean=8,face='shut'),aim_(h=(24,52,-4),pull=(12,52,4),p=.25,face='shut'),aim_(h=(29,60,-6),pull=(4,60.4,5),p=.75,pel=(-3,36,0),lean=-2,face='angry',d=(1,.04,-.03)),aim_(h=(29.5,60,-6),pull=(1.5,60.6,6),p=1.,pel=(-3.4,35.6,0),lean=-3,face='angry',d=(1,.04,-.03))]
BSHOT=[aim_(h=(29.5,60,-6),pull=(-7,63,13),p=0,nock=0,pel=(-3,36,0),lean=-3,face='angry',open='R',d=(1,.04,-.03),wind=(4,2,0)),aim_(h=(28,58,-6),pull=(-10,58,17),p=0,nock=0,pel=(-3,36.4,0),lean=0,face='shut',open='R',d=(.98,-.15,0),wind=(2,2,0)),dict(ready_a(.5),hR=(-7,30,14)),ready_a(0)]
def lay_bow(p): p=dict(p); p['wpn']=((22,5,20),(.1,1,.2),(1,-.05,.1)); return p
def arch_rows(D):
    mv=[]
    for i in range(6): p=march(i,(15,46,1),(.86,.5,.04)); sw=math.cos(i*math.pi/3); p.update(hL=(15,42,-10),wpn=('L',(.75,-.6,.1),(.6,.75,.1)),hR=(-6-14*sw,42+3*abs(sw),13),eR=(-.8,-.6,.3),eL=(.1,-1,-.3)); mv.append(D(**p))
    bw=('L',(.7,-.5,.2),(.5,.8,.1)); ht=[D(**{**p,'wpn':bw}) for p in hits()]; w=[D(**p) for p in BWARN]; a=[D(**p) for p in BSHOT]
    sg=[D(**{**lean_on(b,(6,33,14)),'hL':(18,40,-4),'wpn':('L',(1,.1,0),(-.05,1,.1))}) for b in(0,1.6)]; de=[D(**lay_bow(p)) for p in yields(FLOOR)]
    vol=[D(**aim_(h=(22,70,-6),pull=(2,54,6),p=.9,pel=(-4,35,0),lean=-14,hpitch=12,d=(.72,.70,-.03),face='angry')),D(**aim_(h=(22,70,-6),pull=(-10,50,14),p=0,nock=0,pel=(-4,35,0),lean=-14,hpitch=12,d=(.72,.70,-.03),open='R',face='angry')),D(**dict(ready_a(.4),hpitch=6))]
    return [('Idle','',[D(**ready_a(b)) for b in(0,.8,1.4,.8)],'13 13 13 13'),('Run','',mv,'6 6 6 6 6 6'),('Warning 1','nocks and draws',w,'8 8 10 14'),('Attack 1','straight shot',a,'6 10 8 6'),('Attack 2','high shot, warning included',vol,'20 10 10'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(w[3])],'hold'),('Staggered','',sg,'16 16'),('Defeated','lays the bow down, hands where you can see them',de,'10 12 hold')]
if __name__=='__main__':
    import sys, sheet; k=sys.argv[1]; look=len(sys.argv)>2; cls={'kar':Kar,'kare':Sarge,'sola':Sola,'solb':Solb}[k]; M=cls(); CC={'kare':CB,'solb':CA}.get(k,C); D=lambda **q:M.shot(q,**CC)
    if look:
        P=[pole_ready(0),march(1,(15,46,1),(.86,.5,.04)),POLE_THRUST[1],yields(FLOOR)[2]] if k in('kar','sola') else [axe_ready(),carry(1,(-4,38,17),(-.72,.66,.15)),CHOPW[1],CHOPA[1]] if k=='kare' else [ready_a(),BWARN[3],BSHOT[0],lay_bow(yields(FLOOR)[2])]
        show([D(**p) for p in P],z=3,cols=4,out=f'scratch/s_{k}.png')
    elif k in('kar','sola'):
        from late import soldier_rows
        N={'kar':('karstholm-guard','Karstholm Guard'),'sola':('harbour-guard','Harbour Guard')}[k]; sheet.go(N[0],N[1],'Chapter 4 foe. First pass, free method. # drawings.',soldier_rows(D,thrust3=k=='kar'),C,rough='the pole crosses the face in one or two drawings.',move=-1.8,fx=470)
    elif k=='kare':
        mv=[carry(i,(-4+2*math.sin(i),38+(i%2),18),(-.72,.66,.15)) for i in range(6)]; stag=lambda b:dict(lean_on(b,(20,32,12)),wpn=((20,34,12),(0.02,-1,0),(1,0,0)))
        sheet.go('karstholm-sergeant','Karstholm Sergeant','Chapter 4 foe. First pass, free method. # drawings.',stock_rows(D,axe_ready,mv,CHOPW,CHOPA,hw=(('R',(-.3,.95,.1),(.95,.3,0)),('R',(.75,.62,.1),(.6,-.75,0))),stag=stag,floor=SG_FL,names=('mace goes over his head','mace down')),CB,rough='the fur hat could use hand-placed strokes.',move=-1.2,fx=450)
    else: sheet.go('harbour-archer','Harbour Archer','Chapter 4 foe. First pass, free method. # drawings.',arch_rows(D),CA,rough='the arrow in flight is a separate effect still to draw.',move=-1.8,fx=480)
