"""The pirate crew: harpooner, sailmaker, topman, galley cook. All adults. They steal, they shout, and they give up when beaten. Every one of them wears the ship's striped cloth somewhere."""
from tide import *
from folk2 import *
def stripes(f=3.4,ax=1,w=.5,to=None,sd=2):
    return lambda l,q,n:(l+(noise(q*[.5,.18,.5],1,sd)-.5)*.14,[(((q[:,ax]+60)%f)<f*w,to or INKB)])
INKB=Mat('10142c 1c2850 2c4078 4a64a0',bias=.02); TICK=Mat('6a5c54 a8967e dcceac f8f0d8 fffdf0',pat=stripes(),bias=.05); TICKP=Mat('6a5c54 a8967e dcceac f8f0d8 fffdf0',bias=.05)
SEAL=cloth('0a0c14 161a28 283042 424e62 6c7a88 a4b0b0',.06,2,gloss=.35); PETR=cloth('0c1e28 163848 24586a 3c7e8c 6cacac a8d4c8',.08,5); IVORY=Mat('6a5840 a89270 dcc8a0 fff4d4',bias=.12); JADE=Mat('1a4a44 2c7c6c 58b498 a8e4c4',bias=.12,gloss=.4); BLON=Mat('5a4a34 947c50 cbb274 f0dea0 fffbd8',bias=.05); GREY=Mat('3c3a48 66647a 9a98a8 ccccd0 f4f4ec',bias=.05); CANV=cloth('4a3e38 827060 b8a688 e0d4b4 f8f2dc fffef4',.09,2,bias=.03)
# ---------------------------------------------------------------- the harpooner: tall, long arms, a braid like a rope, a harpoon with a line on it
def harpoon(f,L=70,line=True,head=True):
    """f runs along the shaft from the butt"""
    f.cone((0,0,0),(L-12,0,0),1.5,1.4,WOOD); [f.cone((x,0,0),(x+4,0,0),1.85,1.85,ROPE) for x in(14,L-20)]; f.ring((-2.2,0,0),(0,0,1),2.0,.75,IRON)
    if head: f.cone((L-13,0,0),(L-8,0,0),2.2,1.7,IRON); f.cone((L-8,0,0),(L+3,0,0),1.2,1.0,STEEL); f.plate((L+6,0,0),I3,[(9,0),(1,3.4),(-6,6.0),(-3,1.4),(-3,-1.4),(-6,-6.0),(1,-3.4)],.6,.4,STEEL)
class Harp(Folk2):
    sk='deep'; coat=SEAL; bare=True; pant=PETR; boot=Mat('120f12 252026 3c363c 5a5256 7c7272'); cap=None; glove=None; belt=TICK; buckle=IVORY; tail=None; brow=(18,12,14); eye=(80,60,34); lip=(150,56,48); loose=1.02; hs=2.5; ar=1.06; chest=(6.0,8.0,8.6); waist=(5.0,7.2,6.4)
    k=1.1; locals().update({a:b for a,b in sized(1.1).items()})
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.6,2.0,0),(7.0,6.6,6.7),BLON,1.2,g); locksh(H,[((4.6,5.8,2.6*z),(-.5,.5,.5*z),5,2.4) for z in(1,-1)]+[((5.0,6.4,.4),(-.3,.9,.2),5.4,2.6),((1.5,7.6,2),(-.7,.7,.3),6,2.6)],BLON)
        # one thick braid down the back, tied off with a jade ring
        wd=H.R.T@A(*q['wind']); P=spline([A(-6.5,3,0),A(-10.5,0,1)+wd*.1,A(-12.5,-8,2)+wd*.45,A(-12.5,-18,3)+wd*1.0,A(-11.5,-27,3.6)+wd*1.7],10); [H.ell(P[i],(3.0-.07*i,2.6,3.0-.07*i),BLON,.3) for i in range(10)]; H.ring(P[10],nrm(P[10]-P[9]),2.0,1.0,JADE); H.chain([P[10],P[10]+nrm(P[10]-P[9])*5],[2.1,.4],BLON); [H.ring((-.3,-5.6,6.7*z),(0,0,1),1.4,.5,JADE) for z in(1,-1)]
        H.stamp((5.0,-1.8,5.2),(.6,0,.8),['ww'],{'w':'f4ead0'},tol=4)
    def gear(s,B,W,q):
        g=B.grp(); B.ell((.5,20.4,0),(6.9,5.4,9.2),SEAL,2,g); B.ring((.7,27.0,0),(.12,1,0),4.6,1.5,SEAL,1.25,1,x=(0,0,1)); 
        for i in range(5): a=(i-2)*.42; c=A(5.4*math.cos(a)+1.2,24.4-1.9*math.cos(a*1.3),5.6*math.sin(a)); B.cone(c,c+A(1.1,-4.0+abs(i-2)*.5,.2*(i-2)),1.05,.25,IVORY)
        o=q['belt']; o.ring((0,-2.2,0),(0,1,0),7.0,1.6,TICKP.w(stripes(2.6,2)),1.12,x=(0,0,1)); wd=o.R.T@A(*q['wind']); o.sheet([[A(-2,-2,8.4),A(2.4,-2,8.8)],[A(-3.4,-9,10.2)+wd*.15,A(1.2,-9.6,10.4)+wd*.15],[A(-5,-17,11)+wd*.5,A(-.4,-18,11)+wd*.5]],.6,TICKP.w(stripes(3.2,1)))
        # coil of line at the hip
        [o.ring((-3.4,-6.5,9.4+k*1.3),(.15,.1,1),4.6-k*.3,1.05,ROPE) for k in range(3)]
    def armgear(s,n,sh,el,w,side,B,q):
        c,L=bone(n,el,w); c.cone((L*.42,0,0),(L-3.0,0,0),3.5,3.1,SEAL,.4); c.cone((L*.42,0,0),(L*.42+1.0,0,0),3.8,3.8,JADE); u,L2=bone(n,sh,el); u.cone((L2*.42,0,0),(L2*.42+1.5,0,0),4.35,4.3,IVORY)
    def extra(s,n,q):
        o=q.get('out')
        if o is None: return
        a=q['wR']; c=q['belt'].P((-3.4,-5.0,13)); b=A(*o)*s.k+A(q['x'],0,0); sag=q.get('sag',0)
        n.curve([c,(a+c)/2+A(0,-9,2),a],.62,.62,ROPE,10); n.curve([a,(a+b)/2+A(0,-sag,0),b],.7,.7,ROPE,14)
    def weapon(s,n,q,g,d,u):
        f=bone(n,g-d*q.get('back_',34),g+d,u)[0]; harpoon(f)
        if q.get('line',1): a=f.P((-3,0,0)); b=q['belt'].P((-3.4,-5.0,13)); m=(a+b)/2+A(0,-11,3); n.curve([a,m,b],.62,.62,ROPE,12)
# ---------------------------------------------------------------- the sailmaker: old, tall, narrow, wrapped in a patched sail, a needle as long as she is
RUSS=cloth('2a1420 4c2436 74384c a05a64 cc8c84',.08,4); PA=[Mat('4a1a1a 8a3428 c45c3c ec9860',bias=.06),Mat('16344a 2a5c78 5090a4 98c8c8',bias=.06),Mat('4a3a12 8a6c20 c8a23c f0d880',bias=.06)]
def sailp(l,q,n):
    """seams, stitches and three patches. q runs in the figure's own frame"""
    u=np.degrees(np.arctan2(q[:,2],q[:,0]))%360; y=q[:,1]; seam=np.abs((u%36)-18)<1.6; L=[]; r=l+(noise(q,.3,2)-.5)*.12; r=np.where(seam,r-.16,r)
    for (a,b,w,h),m in zip(((112,8,17,6.5),(205,16,18,6),(72,-12,15,6)),PA): d=np.maximum(np.abs((u-a+180)%360-180)/w,np.abs(y-b)/h); L.append((d<1,m)); L.append(((d>=1)&(d<1.22)&(((u*.5+y)%3)<1.4),INKB))
    return r,L
SAILC=Mat('4a3e38 827060 b8a688 e0d4b4 f8f2dc fffef4',pat=sailp,bias=.05)
class Smith(Folk2):
    sk='pale'; coat=RUSS; sleeve=TICK; cuff=RUSS; pant=RUSS; boot=Mat('17100d 2b1d17 45301f 5f452c 7c5d3e'); glove=None; belt=LEATHER; tail=(RUSS,30,-10,350,4.6); brow=(120,114,118); eye=(56,84,96); loose=.86; hs=2.35; ar=.86; chest=(5.2,8.0,7.2); waist=(4.4,7.2,5.4); k=1.06; locals().update({a:b for a,b in sized(1.06,shw=7.6).items()})
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.4,1.8,0),(6.9,6.6,6.6),GREY,1.2,g); H.ell((-3.4,9.6,0),(4.6,4.4,4.6),GREY,1.0); locksh(H,[((5.0,5.2,3.0*z),(-.2,-.7,.6*z),5.5,2.0) for z in(1,-1)],GREY)
        # bobbins on pins through the bun
        for d,c in((A(-.2,.55,.85),PA[0]),(A(-.75,.7,-.3),PA[2])): a=A(-3.4,9.6,0); d=nrm(d); H.cone(a-d*7,a+d*8,.55,.45,WOOD); H.cone(a+d*4.8,a+d*9.0,3.0,3.0,c); H.cone(a+d*4.2,a+d*4.8,2.4,2.4,WOOD); H.cone(a+d*9.0,a+d*9.8,2.4,2.4,WOOD)
        for z in(1,-1): H.ring((6.5,.1,3.0*z),(1,.1,.35*z),1.9,.42,BRASS)
    def gear(s,B,W,q):
        # the sail: a cape from the shoulders to the calves, open in front
        G=[]; wd=B.R.T@A(*q['wind']); fl=q['flare']; n_=7
        for i in range(n_):
            t=i/(n_-1); row=[]
            for a in np.linspace(52,308,15):
                r=math.radians(a); e=A(math.cos(r),0,math.sin(r)); bk=max(0,-math.cos(r)); y=27.5-t*q.get('sail',50)+t*t*q.get('lift',0); w=5.6+t*(9.5*fl)+math.sin(a*.11+t*2)*1.7*t; row.append(A(e[0]*(w+.6),y,e[2]*(w+4.6-1.5*(1-t)))+wd*t**1.5*(.35+.65*bk)*1.0)
            G.append(row)
        B.sheet(G,.75,SAILC,.6); B.ring((.4,27.6,0),(.15,1,0),5.6,1.9,CANV,1.25,1,x=(0,0,1)); B.ell((6.2,25.6,0),1.9,BRASS)
        o=q['belt']; o.cone((3.6,-1.5,7.4),(3.4,-6.5,8.4),2.6,3.0,LEATHER,.3); o.cone((3.0,-1,8.0),(2.4,4.4,8.6),.5,.4,STEEL)
    def weapon(s,n,q,g,d,u):
        L=q.get('nl',80); f=bone(n,g-d*q.get('back_',34),g+d,u)[0]; f.cone((4,0,0),(L-10,0,0),1.7,1.6,STEEL); f.cone((L-10,0,0),(L+3,0,0),1.6,.2,STEEL); f.ring((0,0,0),(0,0,1),2.6,.95,STEEL,2.0,x=(1,0,0)); [f.cone((x,0,0),(x+1.4,0,0),1.95,1.95,BRASS) for x in(9,)]
        th=q.get('thread',1)
        if th:
            a=f.P((-2.5,0,0)); wd=A(*q['wind']); low=lambda v,m:A(v[0],max(v[1],m),v[2]); n.curve([a,low(a+A(-5,-9,2)+wd*.4,4.0),low(a+A(-3,-20,4)+wd*.9,2.0),low(a+A(-9,-28,4)+wd*1.5,1.4)],.8,.6,PA[0],10)
# ---------------------------------------------------------------- rows
def spin(p,dy):
    """turn a whole pose, hands, feet and weapon with the body, about the hips"""
    q=dict(p); c=A(q['pel'][0],0,q['pel'][2]); M=ry(-dy); rot=lambda v:tuple(M@(A(*v)-c)+c)
    for k in('fR','fL','hR','hL'):
        if k in q: q[k]=rot(q[k])
    for k in('eR','eL'):
        if k in q: q[k]=tuple(M@A(*q[k]))
    if q.get('wpn') is not None:
        g,d,u=q['wpn']; q['wpn']=(g if isinstance(g,str) else rot(g),tuple(M@A(*d)),tuple(M@A(*u)))
    q['yaw']=q.get('yaw',42)+dy; return q
CH=dict(size=(236,176),foot=(98,20)); CS=dict(size=(236,184),foot=(108,24))
W_=(1,0,0)
def harp_rows():
    D=lambda p:Harp().shot(p,**CH)
    idle=[dict(pel=(-1,39.6-b*.8,0),fR=(-9,6,8),fL=(8,6,-7),lean=1+b*.7,twist=6,hyaw=8+b*5,hR=(13,50-b*.6,15),eR=(-.5,-1,.6),hL=(-2,42-b*.4,-13),eL=(-.6,-.2,-1),wpn=('R',(.06,1,0),W_),back_=50,wind=(-2-b,0,0)) for b in(0,.7,1.4,.7)]
    mv=runs(lambda i,sw:dict(hR=(1,60,14),eR=(-.4,-.9,.7),hL=(3+13*sw,42+4*abs(sw),-14),wpn=('R',(-.93,.34,.02),(0,1,0)),back_=24),face='shut')
    T=dict(E1); 
    def th(pel,lean,tw,hr,hl,d=(.99,.1,0),back=38,fR=(-16,6,8),fL=(12,6,-6),**k):
        return dict(pel=pel,fR=fR,fL=fL,lean=lean,twist=tw,hR=hr,hL=hl,eR=(-.8,-.5,.6),eL=(.2,-1,-.2),wpn=('R',d,(0,1,0)),back_=back,hyaw=6,face='angry',wind=(4,1,0),**k)
    w1=[th((-3,36,0),0,22,(-2,58,13),(17,50,-9)),th((-8,36,0),-13,40,(-19,65,15),(19,58,-8),(.95,.31,0),32,fL=(13,15,-6),pL=18),th((-10,33,0),-19,48,(-24,61,15),(20,60,-7),(.93,.36,0),30,fR=(-18,6,8),fL=(17,9,-6),pL=-8)]
    a1=[dict(th((4,33,0),13,-4,(13,66,10),(-6,44,-14),(1,.07,0),22,fR=(-19,7,8),fL=(18,6,-6)),face='shout',wind=(-14,8,0)),
        dict(pel=(8,30,0),fR=(-21,9,8),fL=(22,6,-6),pR=-30,lean=30,twist=-18,hR=(27,42,2),eR=(-.2,-.6,.8),hL=(-14,46,-15),eL=(-.7,.2,-.7),face='shout',wind=(-16,9,0),wpn=None,out=(52,45,0),sag=2),
        dict(pel=(7,31,0),fR=(-20,7,8),fL=(22,6,-6),pR=-22,lean=26,twist=-14,hR=(25,40,3),eR=(-.2,-.6,.8),hL=(-10,42,-14),eL=(-.7,.1,-.7),face='angry',wind=(-8,4,0),wpn=None,out=(52,30,0),sag=9),
        pole_ready(0)]
    def haul(pel,lean,hr,hl,out,sag=0,face='angry',fR=(-17,6,8),fL=(16,6,-6),**k):
        return dict(pel=pel,fR=fR,fL=fL,lean=lean,twist=2,hyaw=4,hR=hr,hL=hl,eR=(-.7,-.4,.8),eL=(-.5,-.7,-.6),wpn=None,out=out,sag=sag,face=face,wind=(-3,1,0),**k)
    w2=[haul((2,35,0),17,(23,44,5),(15,43,-3),(52,26,0),10,'shut'),haul((4,31,0),24,(27,41,5),(18,40,-3),(52,27,0),7),haul((0,30,0),6,(19,46,5),(9,45,-3),(53,40,0),2)]
    a2=[haul((-9,31,0),-16,(-2,50,11),(-10,47,-2),(53,44,0),0,'shout',fR=(-22,6,8),pR=0,pL=-12,fL=(15,9,-6)),haul((-14,29,0),-30,(-17,48,13),(-23,45,0),(46,50,0),0,'shout',fR=(-25,6,8),fL=(12,11,-6),pL=-24),haul((-10,32,0),-12,(-6,45,11),(-13,43,-2),(34,14,0),8,fL=(14,6,-6))]
    ht=[dict(p) for p in hits()]; sg=[{**lean_on(b),'back_':52} for b in(0,1.6)]
    A1=[D(p) for p in a1]
    return [('Idle','harpoon grounded, hand on hip',[D(p) for p in idle],'14 14 14 14'),('Move','harpoon over the shoulder',[D(p) for p in mv],'6 6 6 6 6 6'),('Warning 1','draws back to throw',[D(p) for p in w1],'6 8 14'),('Attack 1','throws, the line runs out',A1,'4 10 10 10'),('Warning 2','takes up the line',[D(p) for p in w2],'8 9 14'),('Attack 2','hauls',[D(p) for p in a2],'5 14 10'),('Hit','high and low',[D(p) for p in ht],'28 28'),('Held in time','',[held(A1[0])],'hold'),('Staggered','',[D(p) for p in sg],'16 16'),('Defeated','gives up, hands where you can see them',[D(p) for p in yields(FLOOR)],'10 12 hold')]
def sail_rows():
    D=lambda p:Smith().shot(p,**CS)
    idle=[dict(pel=(-1,38.6-b*.8,0),fR=(-8,6,7),fL=(7,6,-6),lean=8+b,twist=4,hpitch=-3-b*4,hyaw=6+b*3,hR=(16,52-b*.6,14),eR=(-.5,-1,.7),hL=(8,46-b,-7),eL=(-.4,-.6,-1),wpn=('R',(.05,1,0),W_),back_=50) for b in(0,.7,1.4,.6)]
    mv=[march(i,(15,44,1),(.96,.17,0),lean=15,wind=(-12,3+(i%3),0),flare=1.3) for i in range(6)]
    def po(pel,fR,fL,g,d,**k): return hold(pel,fR,fL,g,d,**{**E1,**k})
    w1=[po((-3,34,0),(-16,6,7),(12,6,-5),(10,52,4),(.99,.1,.02),lean=4,twist=24,wind=(2,1,0)),po((-8,33,0),(-18,6,7),(12,6,-5),(3,56,6),(.995,.07,.03),lean=-2,twist=34,face='angry',wind=(3,1,0)),po((-9,32,0),(-19,6,7),(12,6,-5),(1,56,6),(.996,.05,.03),lean=-4,twist=37,face='angry',wind=(2,1,0))]
    stab=lambda g,d,px,py,lean,**k:po((px,py,0),(-21,8,7),(24,6,-5),g,d,pR=-30,lean=lean,twist=-10,gap=17,face='shout',wind=(-17,9,0),flare=1.3,**k)
    back=po((2,33,0),(-18,7,7),(20,6,-5),(17,47,2),(1,.06,0),lean=12,twist=12,face='angry',wind=(-4,2,0))
    a1=[stab((39,49,-2),(1,.0,0),8,29,29),stab((38,31,-2),(1,-.24,0),8,26,33),stab((36,65,-2),(1,.25,0),8,31,22),back]
    def gather(yw,py,lean,hr,hl,d,fl,**k):
        return dict(yaw=yw,pel=(-2,py,0),fR=(-12,6,9),fL=(11,6,-7),lean=lean,twist=14,hR=hr,hL=hl,eR=(-.9,.1,.6),eL=(.1,-.8,-.6),wpn=('R',d,(0,1,0)),back_=30,face='angry',flare=fl,wind=(0,0,0),**k)
    w2=[gather(36,35,10,(-8,46,15),(12,52,-6),(-.93,.12,.34),.8),gather(14,31,20,(-10,42,14),(13,54,-5),(-.9,.1,.42),.6),gather(-6,29,24,(-11,40,13),(12,56,-3),(-.86,.1,.5),.55,sail=50)]
    base=dict(yaw=42,pel=(0,36,0),fR=(-11,6,10),fL=(11,6,-10),lean=6,twist=0,hR=(6,55,30),hL=(6,55,-30),eR=(0,-1,.4),eL=(0,-1,-.4),wpn=('R',(.55,0,.83),(0,1,0)),back_=14,flare=2.3,lift=22,wind=(0,0,0),face='shout',nl=66)
    a2=[D(spin(base,0)),D(spin({**base,'pel':(0,38,0),'fL':(11,13,-10)},100)),D(spin(base,200)),D(spin({**base,'pel':(0,38,0),'fR':(-11,13,10)},300)),D(dict(gather(62,34,4,(14,44,14),(4,48,-18),(.98,-.1,.15),1.5,lift=6)))]
    ht=[D(p) for p in hits()]; sg=[{**lean_on(b),'back_':50} for b in(0,1.6)]
    A1=[D(p) for p in a1]
    return [('Idle','leans on the needle',[D(p) for p in idle],'15 15 15 15'),('Move','',[D(p) for p in mv],'6 6 6 6 6 6'),('Warning 1','draws the needle back',[D(p) for p in w1],'6 8 14'),('Attack 1','three quick stitches',A1,'6 6 8 12'),('Warning 2','winds into her sail',[D(p) for p in w2],'8 9 14'),('Attack 2','whirls the sail',a2,'5 5 5 5 14'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(A1[2])],'hold'),('Staggered','',[D(p) for p in sg],'16 16'),('Defeated','gives up, hands where you can see them',[D(p) for p in yields(FLOOR)],'10 12 hold')]
PIR='New foe, a pirate, fits any story. Free method. # drawings.'
if __name__=='__main__':
    who=[a for a in sys.argv[1:] if a!='x'] or ['harp','sail']
    if 'harp' in who: run('harpooner','Harpooner',PIR,harp_rows,CH,how='a tall pirate with a harpoon on a line. She throws it from far off. Second attack: she takes up the line and hauls, which drags whoever it caught out of place. Beaten, she drops it and puts her hands up.',effects='the harpoon in flight, the rest of the line from the end of the drawn piece to the hero she has caught, and a skid of dust at her heels.',move=-1.0,fx=485,rough='the drawn line stops in mid-air where the effect takes over.')
    if 'sail' in who: run('sailmaker','Sailmaker',PIR,sail_rows,CS,how='the crew\'s old sailmaker, with a needle as long as she is. Three quick stabs. Second attack: she winds herself into her sail cape and spins it out. Beaten, she drops the needle and puts her hands up.',effects='a red thread and stitch marks after the stabs, and a ring of wind around the whirling sail.',move=-.9,fx=475,rough='the needle is thin and can be hard to see against pale backgrounds.')
