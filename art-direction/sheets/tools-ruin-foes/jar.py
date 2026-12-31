"""Sour Vintage: a wine jar buried a thousand years too long. It stands on its point with its handles on its hips, and it is not in a good mood."""
from ruin import *
from kit import _h
TERR='3a160e 6c2c16 a24c24 cc7638 e8a05c fcd098'; INKC=Mat('120c10 1e1416 30201e 46302a',gloss=.25); SLIP=Mat('8a6a48 c0a070 ecd8a4 fff4d0',bias=.1); WINE=Mat('2a0818 4c0c28 7c1838 b03a50 e08088',gloss=.5); CORK=Mat('4c2c18 7c5030 ac7c4c d8ac74 f0d4a0',pat=lambda l,q,n:l-(noise(q,.9,2)>.72)*.2)
PROF=[(0,2.0),(5,3.6),(12,8.2),(20,13.6),(28,17.0),(35,17.4),(41,14.8),(45.5,9.6),(49,6.2),(56,5.2),(62,5.4),(66,7.0)]
def rad(y): 
    ys,rs=zip(*PROF); return np.interp(y,ys,rs)
def paint(crack=0,hole=0):
    def p(l,q,n):
        y=q[:,1]; a=np.arctan2(q[:,2],q[:,0]); R=rad(y); u=a*np.maximum(R,3)
        r=l+(fbm(q,.25,4)-.5)*.16
        f=(a/(2*math.pi)*16)%1
        blk=((y>21.6)&(y<23.0))|((y>16.4)&(y<18.0))|(y<5)
        key=(y>18.0)&(y<21.6)&((((a/(2*math.pi)*20)%1)<.5)^(y>19.8))   # stepped border
        ray=(y<16.4)&(y>4)&(np.abs(((a/(2*math.pi)*9)%1)-.5)<.46*(1-(y-5)/12.5))
        tongue=(y>41.2)&(y<49.5)&~((y<46.5)&(np.abs(((a/(2*math.pi)*14)%1)-.5)<.24)); blk=blk|((y>39.4)&(y<40.6))
        back=np.abs(np.abs(a)-math.pi)<1.05; bx_=(np.abs(a)>math.pi-1.05)
        # on the back: a painted vine leaf and grapes
        ub=np.where(a>0,a-math.pi,a+math.pi)*R; vb=y-31.5
        g=np.zeros(len(y),bool)
        for gx,gy in((-3,0),(0,.4),(3,0),(-1.6,-2.8),(1.6,-2.8),(0,-5.4)): g|=np.hypot(ub-gx,vb-gy)<1.55
        lf=(np.hypot(ub-2.4,(vb-5.2)*1.5)<3.0)|(np.hypot(ub+2.4,(vb-5.2)*1.5)<3.0)|((np.abs(ub)<.6)&(vb>1)&(vb<8))
        pan=(np.abs(u)<14.5)&(y>23.6)&(y<38.8)&~((np.abs(np.abs(u)-13.6)<.45)); ink=blk|key|ray|tongue|(back&(g|lf)); L=[(pan,SLIP),(ink,INKC),(y>70,INKC)]
        if crack: c=cracks(q,.085,3)<.62*crack; r=np.where(c,r-.45,r)
        if hole: h=(np.hypot(u+7.5,(y-37))+2*(noise(q,.5,1)-.5)<6.4*hole); r=np.where(np.abs(np.hypot(u+7.5,(y-37))+2*(noise(q,.5,1)-.5)-6.6*hole)<.8,r+.35,r); L.append((h,VOID))
        return r,L
    return p
FACE={
 'sour': ['..kkkk.....kkkk..','.k....k...k....k.','kkkkkkk...kkkkkkk','kwwkkwk...kwkkwwk','.kwkkk.....kkkwk.','........k........','.......kk........','...kkkk...kkkk...','..k....kkk....k..','.....k.....k.....','....k.kkkkk.k....'],
 'angry':['kkk...........kkk','.kkkk.......kkkk.','.kwwkkk...kkkwwk.','.kwwkkw...wkkwwk.','..kkkk.....kkkk..','........k........','.......kk........','..kkkkk...kkkkk..','....kkkkkkkkk....','....kwkwkwkwk....','....kkkkkkkkk....'],
 'wide': ['..kkkk.....kkkk..','.kwwwwk...kwwwwk.','kwwkkwwk.kwwkkwwk','kwwkkwwk.kwwkkwwk','.kwwwwk...kwwwwk.','..kkkk..k..kkkk..','.......kk........','..kkkkk...kkkkk..','.......kkk.......','......krrrk......','.......kkk.......'],
 'dizzy':['.k...k.....k...k.','..k.k.......k.k..','...k.........k...','..k.k.......k.k..','.k...k.....k...k.','........k........','.......kk........','..kkkkk...kkkkk..','.....k.k.k.k.....','....k.k.k.k.k....','.................'],
 'glee': ['..kkkk.....kkkk..','.k....k...k....k.','k..kk..k.k..kk..k','..kwwk.....kwwk..','..kkkk.....kkkk..','........k........','.......kk........','..kkkkk...kkkkk..','.k...kkkkkkk...k.','.....krrrrrk.....','......kkkkk......']}
def jar(p):
    """tl tilt, rl roll, sp spin of the body, hR hL hands in the jar's own frame (None: on the hip)"""
    q=dict(x=0,y=0,tl=0,rl=0,sp=0,hR=None,hL=None,eR=None,eL=None,face='sour',cork=0,crack=0,hole=0,lay=0,ck=None); q.update(p); n=N()
    T=n.at((q['x'],q['y'],0),rz(-q['tl'])@rx(q['rl'])); B=T.at((0,0,0),ry(q['sp']-38)); m=Mat(TERR,gloss=.22,bias=.09,pat=paint(q['crack'],q['hole']))
    g=B.grp(); [B.cone((0,a[0],0),(0,b[0],0),a[1],b[1],m,.5,g) for a,b in zip(PROF[:-1],PROF[1:])]
    B.ring((0,65.6,0),(0,1,0),6.6,1.9,Mat(TERR,gloss=.3,bias=.08),1,.5); B.ring((0,58.6,0),(0,1,0),5.2,1.0,INKC,1,.4)
    if q['cork'] is not None: c=q['cork']; g=B.grp(); B.cone((0,63+c,0),(0,69+c,0),4.4,5.0,CORK,.3,g); [B.ell((4.6*math.cos(a),70.8+c,4.6*math.sin(a)),(2.4,2.6,2.4),Mat('5c1418 942a24 c85040 ec8c6c',gloss=.3),1) for a in np.linspace(0,6.28,7)[:-1]]; B.ell((0,73.6+c,0),(5.4,2.8,5.4),Mat('5c1418 942a24 c85040 ec8c6c',gloss=.3),1)
    else: B.disc((0,66.4,0),(0,1,0),5.4,.5,WINE)
    if q['ck'] is not None: c=n.at(q['ck'],rz(60)@rx(30)); c.cone((0,-2.4,0),(0,2.4,0),3.4,4.0,CORK); c.ell((0,3.6,0),(3.6,1.8,3.6),Mat('5c1418 942a24 c85040 ec8c6c',gloss=.3),1)
    # face, painted on the belly
    B.stamp((17.2,31.4,0),(1,0,0),FACE[q['face']],{'k':'1a0e10','w':'fff0cc','r':'a02c30'},tol=9)
    # the handles: on the hips they are just handles
    AR=Mat(TERR,gloss=.25,bias=.05,pat=lambda l,q_,n_:(l,[]))
    for sd,h,e in((1,q['hR'],q['eR']),(-1,q['hL'],q['eL'])):
        s=A(0,61.0,5.0*sd); 
        if h is None: P=[s,(-.4,65.0,12*sd),(-.6,61,21.5*sd),(-.4,49.6,23.5*sd),(1.0,41.4,15.6*sd)]; hd=A(1.4,41.0,15.0*sd)
        else:
            h=A(*h); el=(s+h)/2+A(*(e or (0,6,9*sd))); P=[s,s+(el-s)*.5+A(0,2.5,2*sd),el,el+(h-el)*.55,h]; hd=h
        B.curve(P,2.9,2.5,AR,12,.6)
        B.ell(hd,(3.6,3.3,3.6),INKC,.8); B.ring(P[0]+A(0,.2,.6*sd),(0,.25,sd),2.6,1.0,INKC)
        if h is not None: a=nrm(hd-A(*P[3])); [B.ell(hd+a*2.4+A(0,t,0)*1.0+np.cross(a,A(0,1,0))*0,(1.5,1.3,1.5),INKC,.4) for t in(-1.8,.2,2.0)]
    return n
C=dict(yaw=34,pitch=11,size=(176,132),foot=(80,20),zoom=1.12)
def rows():
    D=drawer(jar,C)
    idle=[D(tl=3,rl=2),D(tl=5,rl=-3,sp=4),D(tl=2,rl=-4),D(tl=0,rl=1,sp=-4)]
    mv=[D(tl=13,sp=0,y=1),D(tl=10,rl=11,sp=60),D(tl=5,rl=2,sp=140,y=2),D(tl=8,rl=-11,sp=-130,y=0),D(tl=11,rl=-8,sp=-55)]
    w1=[D(tl=-4,sp=26,face='angry',hR=(4,46,22),hL=(6,46,-22)),D(tl=-13,sp=58,face='angry',hR=(-12,50,26),hL=(14,52,-24),x=-3),D(tl=-16,sp=72,face='angry',hR=(-16,52,25),hL=(16,54,-23),x=-4)]
    ew=dict(eR=(0,3,2),eL=(0,3,-2))
    a1=[D(tl=13,sp=-24,face='angry',hR=(12,46,33),hL=(-8,50,-33),x=6,**ew),D(tl=20,sp=-176,face='angry',hR=(3,50,38),hL=(-3,52,-38),x=14,**ew),D(tl=21,sp=-262,face='angry',hR=(3,50,37),hL=(-3,52,-37),x=19,rl=5,**ew),D(tl=19,sp=-352,face='angry',hR=(3,50,38),hL=(-3,52,-38),x=16,rl=-4,**ew),D(tl=4,sp=6,face='dizzy',x=8,rl=-9,hR=(4,30,24),hL=(5,32,-24),eR=(0,7,8),eL=(0,7,-8))]
    w2=[D(tl=-3,face='glee',hR=(5,63,8),hL=None,cork=1),D(tl=-12,face='glee',hR=(6,72,9),hL=(4,42,-22),cork=8,x=-3),D(tl=-17,face='wide',hR=(-10,76,22),hL=(6,46,-24),cork=None,ck=(-29,84,12),x=-4)]
    a2=[D(tl=26,face='glee',hR=(-4,64,22),hL=(8,50,-24),cork=None,x=4),D(tl=62,face='glee',hR=(4,40,25),hL=(4,44,-25),cork=None,x=-6,y=5),D(tl=66,face='glee',hR=(4,40,25),hL=(4,44,-25),cork=None,x=-7,y=5.4),D(tl=20,face='sour',hR=(6,60,10),cork=3,x=0)]
    hit=[D(tl=-30,rl=-9,sp=8,face='wide',hR=(8,66,26),hL=(6,68,-26),cork=5,crack=.8,x=-2)]
    sg=[D(tl=14,rl=11,face='dizzy',crack=.9,hR=(7,26,23),hL=(5,26,-23),eR=(0,8,8),eL=(0,8,-8)),D(tl=15,rl=-10,face='dizzy',crack=.9,hR=(7,25,22),hL=(5,25,-24),eR=(0,8,8),eL=(0,8,-8))]
    de=[D(tl=48,rl=8,face='wide',crack=1,hR=(16,52,24),hL=(14,54,-22),x=-8,y=2,cork=4),D(tl=86,rl=0,sp=-14,face='dizzy',crack=1,hole=1,hR=(12,30,22),hL=(-6,40,-24),x=-26,y=15.6,cork=None,ck=(48,4,10)),D(tl=94,rl=0,sp=-22,face='dizzy',crack=1,hole=1.1,hR=(-4,36,22),hL=(-10,40,-22),eR=(-6,2,6),x=-26,y=15.8,cork=None,ck=(52,4,12))]
    return [('Idle','balances, handles on hips',idle,'14 14 14 14'),('Move','twirls along on its point',mv,'6 6 6 6 6'),('Warning 1','winds itself up',w1,'8 10 14'),('Attack 1','spins like a top',a1,'4 6 6 6 16'),('Warning 2','pulls its own cork',w2,'8 10 14'),('Attack 2','pours out sour wine (the wine is a separate effect)',a2,'5 16 8 10'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','',sg,'14 14'),('Defeated','tips over and lets out a sigh',de,'8 10 hold')]
if __name__=='__main__': run('sour-vintage','Sour Vintage','Ruin foe',rows,C,move=-1.8,fx=460,
    fight='A skirmisher. It spins through the front line and comes out dizzy: that last drawing of Attack 1 is the moment to hit back. The wine it pours stays on the ground for a few seconds, slows whoever stands in it, and makes foes who drink it braver. Cracks show once it has been hit hard.',
    effects='- a sheet of dark wine from the mouth (Attack 2, drawings 2 and 3), and the puddle it leaves\n- a thin wind ring for the spin (Attack 1)\n- cork pop (Warning 2, drawing 3)')
