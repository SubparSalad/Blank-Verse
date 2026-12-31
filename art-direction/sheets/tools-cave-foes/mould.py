"""Lacemould: a yellow slime mould that has learned to stand up. It is all net, so blows go through the holes, and it throws the whole of itself over whoever it wants to keep."""
from cave import *
def goo(l,q,n): return l+(fbm(q,.14,23)-.5)*.30
SL=Mat('5c3600 9a6602 d29a08 f4cc18 ffe858 fff9b8',pat=goo,gloss=.55,bias=.04); BK=Mat('3a2200 6a4400 9a6c04 c4960e e4bc2c',gloss=.3,bias=.0); HEAD=Mat('6c4000 aa7404 e0a80c fcd824 fff070 fffcd0',gloss=.6,bias=.08)
HOLE=Mat('180a02 301804 4a2a08',bias=.0); EYE=Mat('b8a46c e8dcb0 fffbe8 ffffff',bias=.3,gloss=.5); WEB=Mat('704400 a87204 cc960a e8b814 f6d434 ffec70',pat=goo,gloss=.4,bias=-.04,gain=.7); POD=Mat('3c0c04 781c08 b83c0c e86814 ff9c30 ffd070',gloss=.7,bias=.04); STK=Mat('6a4a08 a8820c dcbc30 f8e478',bias=.05)
NR,NC=7,5
rng=np.random.default_rng(31)
JIT=rng.uniform(-1,1,(NR,NC,3)); RAD=rng.uniform(.8,1.25,(NR,NC)); EDGES=[]
WEBS=[(0,0,0),(0,1,1),(0,3,0),(1,1,0),(2,3,1),(3,0,0),(4,0,1),(4,2,0),(5,0,0),(5,1,1),(5,3,0),(5,2,0),(3,3,1)]
for r in range(NR):
    for c in range(NC):
        if c+1<NC and (r in(0,NR-1) or rng.uniform()<.62): EDGES.append((r,c,r,c+1))
        if r+1<NR:
            EDGES.append((r,c,r+1,c))
            d=c+(1 if r%2 else -1)
            if 0<=d<NC and rng.uniform()<.6: EDGES.append((r,c,r+1,d))
WID=[84,40,34,46,60,56,24]; HGT=[0,13,29,46,63,80,94]
P0=dict(h=1.,w=1.,lean=0,ph=0,amp=2.5,root=1.,thick=1.,throw=0.,tc=(62,46),tw=1.,slump=0.,eye='open',head=(0,0),arm=(((30,34),(34,58))),pods=0.,pop=0,window=0.,tilt=0.)
def net(p):
    q=dict(P0); q.update(p); n=N(); S=q['slump']
    def node(r,c):
        u=c/(NC-1); v=r/(NR-1); j=JIT[r,c]; off=(.5/(NC-1)) if r%2 else -(.5/(NC-1))*.4
        uu=u+off*(0 if c in(0,NC-1) else 1)
        wd=WID[r]*(q['root'] if r==0 else q['w'] if r>1 else (q['w']+q['root'])/2)
        x=(uu-.5)*wd+q['lean']*v**1.5+q['amp']*math.sin(math.radians(q['ph']+r*55))*v+j[0]*2.6
        y=2.0 if r==0 else HGT[r]*q['h']+j[1]*3.0-abs(uu-.5)*14*v
        z=9*math.cos((uu-.5)*math.pi)+j[2]*3.5+(uu-.5)*(34 if r==0 else 6)*(1 if c%2 else -1)*(1 if r==0 else .3)
        if q['window'] and 1<=r<=3 and 1<=c<=3: d=np.array([uu-.5,(r-2)/2.]); d=d/(np.linalg.norm(d)+1e-6); x+=d[0]*16*q['window']; y+=d[1]*10*q['window']
        if q['throw'] and r>0:
            a=q['throw']*min(1,r/2.); tx=q['tc'][0]+(uu-.5)*72*q['tw']+(v-.5)*26; ty=q['tc'][1]+(v-.6)*82*q['tw']-abs(uu-.5)*22+j[1]*3; x=x*(1-a)+tx*a; y=y*(1-a)+ty*a
        if S: x=x*(1+.5*S)+j[0]*5*S; y=max(2.0,y*(1-S*.95)+j[1]*2*S); z=z*(1+.8*S)+j[2]*7*S
        return A(x,max(y,1.6),z)
    Q={(r,c):node(r,c) for r in range(NR) for c in range(NC)}; G=n.grp()
    for r0,c0,r1,c1 in EDGES:
        a,b=Q[(r0,c0)],Q[(r1,c1)]; L=np.linalg.norm(b-a)
        if q['pop'] and r0>=5 and (r0+c0+c1)%3==0: continue
        k=q['thick']*(1.25 if r0<2 else 1.0 if r0<4 else .9); ra=2.4*RAD[r0,c0]*k*(1-.25*(L>30)); rb=2.4*RAD[r1,c1]*k*(1-.25*(L>30))
        mid=(a+b)/2+A(JIT[r0,c1,1]*2.4,-1.8-JIT[r1,c0,0]*2.2,JIT[r1,c1,2]*2)*(1-S); w=min(ra,rb)*.56
        n.cone(a,mid,ra,w,SL,2.6,G); n.cone(mid,b,w,rb,SL,2.6,G)
    for r,c,d in WEBS:
        if q['window'] and 1<=r<=3 and 0<=c<=3: continue
        if q['pop'] and r>=4: continue
        a,b,e=Q[(r,c)],Q[(r,c+1)],Q[(r+1,c+d)]
        if max(np.linalg.norm(a-b),np.linalg.norm(a-e),np.linalg.norm(b-e))<44: n.tri(a,b,e,1.1*q['thick'],WEB,2.0,G)
    # threads creeping out along the floor
    for i,(c,dx,dz) in enumerate(((0,-22,6),(0,-14,-14),(4,22,4),(4,12,18),(2,6,26))):
        a=Q[(0,c)]; e=a+A(dx*q['root'],0,dz); e[1]=1.4; m=(a+e)/2+A(0,1.6,(-1)**i*4); n.curve([a,m,e],2.6,.7,SL,8,.8); n.ell(e,1.8,SL,.8)
    # the drip that hangs from its chin and the elbows
    top=Q[(5,2)]; hx,hy=q['head']; hc=A(top[0]+4+hx,max(top[1]+hy,8 if S<.9 else 11),top[2]+8)
    k=1.22-.34*S; H=n.at(hc,rz(q['tilt'])@ry(-14)); fy=1-.45*S
    H.ell((0,-1,0),(15*k,8.6*fy*k,11*k),HEAD,3.4,G); H.ell((-2,-7*k*fy,0),(10*k,5.4*fy*k,8*k),HEAD,3.4,G)
    E=q['eye']
    for z,ex in((1,7.0),(-1,-6.6)):
        o=A(ex*k,(7.6 if E!='wide' else 9.6)*k*fy,6.4*k)
        H.cone((ex*.7*k,3*k*fy,4*k),o,3.4*k,3.0*k,HEAD,2.0,G); H.ell(o,4.6*k,HEAD,1.5,G)
        if E in('open','wide','glare'):
            ball=o+A(0,.3,2.6*k); H.ell(ball,(4.1*k,(5.0 if E=='wide' else 4.3)*k,3.4*k),EYE); H.stamp(ball+A(1.2,0,3.6*k),(0,0,1),['.pp.','pppp','pppp','.pp.'] if E!='wide' else ['pp','pp'],{'p':'301804'},tol=6)
            if E=='glare': H.cone(ball+A(-3.6,4.4 if z<0 else 2.0,2.4),ball+A(3.6,2.0 if z<0 else 4.4,2.4),1.6,1.6,HEAD)
        else: H.stamp(o+A(0,0,4.6*k),(0,0,1),{'shut':['k....k','.kkkk.'],'happy':['.kkkk.','k....k'],'dizzy':['k..k','.kk.','.kk.','k..k']}[E],{'k':'301804'},tol=5)
    if S<.6:
        m0=A(.6,-4.6,10.6)*k
        if E in('wide','glare'): H.ell(m0,(4.0*k,3.4*k,2.2),HOLE)
        else:
            pts=[(-4,.8),(-2,-.6),(0,-1.1),(2,-.6),(4,.8)] if E!='dizzy' else [(-4,-.6),(-2,.6),(0,-.6),(2,.6),(4,-.6)]
            for (x0,y0),(x1,y1) in zip(pts,pts[1:]): H.cone(m0+A(x0*1.15,y0*1.3,.7),m0+A(x1*1.15,y1*1.3,.7),.95,.95,HOLE)
    for side in(-1,1):
        d=hc+A(side*7,-9*fy,7); e=d+A(0,-(5+3*(side>0))*(1-S),0); n.cone(d,e,1.8,.6,SL,1); n.ell(e,1.9*(1-.3*S),SL,.6)
    # two long feelers
    for i,(tx,ty) in enumerate(q['arm']):
        z=1 if i==0 else -1; a=Q[(4,NC-1 if i==0 else NC-2)]; e=A(tx,max(ty*(1-S),2),14*z+4); m=(a+e)/2+A(0,9*(1-S),7*z)
        n.curve([a,m,e],3.2,1.3,SL if i==0 else BK,10,1.0); 
        for t in(-1,0,1): n.cone(e,e+A(5.4,t*4.2-.5,t*2),1.3,.5,SL if i==0 else BK,.4)
    # spore pods on stalks
    if q['pods']>0:
        for i,(c,dx,ht) in enumerate(((0,-16,24),(1,-5,35),(3,9,32),(4,19,21))):
            a=Q[(6,c)]; e=a+A(dx*q['pods'],ht*q['pods'],(i%2)*6-3); m=(a+e)/2+A(-3,2,0); n.curve([a,m,e],1.7,1.1,STK,8,.5)
            if q['pop']:
                for t in range(5):
                    an=t*72+i*20; n.cone(e,e+A(cosd(an)*7,sind(an)*7,(t%2)*3-1),1.5,.4,POD,.3)
            else:
                rr=7.6*q['pods']; n.ell(e+A(0,rr*.5,0),(rr,rr*1.15,rr),POD); n.cone(e+A(0,rr*1.5,0),e+A(0,rr*2.0,0),1.6,.4,POD,.5); n.stamp(e+A(-rr*.35,rr*.9,rr*.9),(-.2,.3,1),['ee','e.'],{'e':'ffe0a0'},tol=5)
    return n
C=dict(yaw=24,pitch=12,size=(288,212),foot=(108,22),zoom=1.0)
def P(**k): return k
def W(ph,h=1.,w=1.,**k): return P(ph=ph,h=h,w=w,**k)
lay=P(slump=.93,eye='glare',arm=((48,4),(36,6)),amp=0,head=(22,0),tilt=-4)
throw=P(throw=1.,tc=(86,46),tw=1.08,head=(30,-14),eye='glare',arm=((100,48),(96,20)),lean=14,root=.9,tilt=-14,thick=.95)
ROWS=[('Idle','sways and drips',[W(0),W(90,1.02,.98,head=(1,1),arm=((31,37),(33,60))),W(180,1.0,1.02,arm=((32,32),(36,56))),W(270,.97,1.03,head=(-1,-2),arm=((29,30),(33,55)),eye='happy')],'11 11 11 11'),
 ('Move','creeps along on its roots',[W(0,.93,1.08,lean=-8,root=.82),W(90,1.02,.94,lean=10,root=1.0,arm=((42,40),(40,62))),W(180,1.0,.96,lean=16,root=1.2,arm=((46,28),(44,50))),W(270,.9,1.08,lean=2,root=1.02,arm=((34,22),(36,46)))],'9 9 9 9'),
 ('Warning 1','draws back and spreads wide',[W(20,1.05,1.14,lean=-10,eye='glare',head=(-6,0),arm=((14,58),(8,78))),W(50,1.12,1.3,lean=-20,eye='glare',head=(-12,4),tilt=10,arm=((-4,78),(-12,94))),W(80,1.16,1.4,lean=-26,eye='wide',head=(-15,6),tilt=14,arm=((-16,86),(-24,102)))],'8 9 16'),
 ('Attack 1','throws all of itself over you',[P(throw=.5,tc=(44,72),tw=1.1,head=(10,0),eye='glare',arm=((60,88),(50,100)),lean=6),P(throw=1.,tc=(72,70),tw=1.16,head=(24,0),eye='wide',arm=((92,78),(84,96)),lean=12,tilt=-8),throw,P(throw=.45,tc=(56,30),tw=1.0,head=(10,-8),arm=((56,30),(52,44)),lean=8)],'3 4 16 10'),
 ('Warning 2','grows a crop of spore pods',[W(40,.94,1.08,pods=.55,eye='happy',head=(0,-4),arm=((20,20),(26,40))),W(60,.9,1.14,pods=1.0,eye='wide',head=(0,-7),arm=((14,18),(20,36)))],'10 18'),
 ('Attack 2','pops the lot',[W(0,1.06,1.02,pods=1.12,pop=1,eye='glare',head=(6,3),tilt=-8,lean=12,arm=((52,52),(46,72))),W(0,.98,1.02,pods=.85,pop=1,eye='happy',lean=4)],'14 10'),
 ('Guard','opens a window and lets the blow through',[W(0,1.0,1.18,window=.6,head=(0,8),eye='open',arm=((26,50),(28,70))),W(0,1.04,1.28,window=1.0,head=(0,12),eye='happy',arm=((22,56),(24,78)),thick=.86)],'5 hold'),
 ('Hit','',[W(120,.9,1.2,lean=-30,eye='wide',head=(-10,-4),tilt=22,arm=((-10,42),(-4,70)),window=.35,amp=7)],'28'),
 ('Held in time','',[HELD(throw)],'hold'),
 ('Staggered','sags like wet washing',[W(90,.7,1.22,lean=-10,eye='dizzy',head=(-4,-4),tilt=14,arm=((34,6),(16,12)),root=1.15,amp=6),W(250,.66,1.26,lean=8,eye='dizzy',head=(8,-7),tilt=-14,arm=((44,4),(30,8)),root=1.18,amp=6)],'12 12'),
 ('Defeated','settles into a puddle and sulks',[P(slump=.3,eye='wide',h=.9,w=1.15,lean=-12,arm=((30,50),(14,70)),head=(-4,0),tilt=12),P(slump=.65,eye='shut',w=1.2,arm=((40,20),(30,30)),head=(2,-2)),lay],'10 12 hold')]
if __name__=='__main__': main('lacemould','Lacemould','Cave foe, slime mould. A standing net that lets blows through and throws itself over you. # drawings.',net,C,ROWS,rough='drips, strands and spores are separate effects.',move=-.8,fx=450,effects=[
    'Slow drips from the net (Idle, Move).',
    'Sticky strands stretching back to the floor as it flies: Attack 1.',
    'A wet slap where the net lands: Attack 1, drawing 3.',
    'Clouds of spores bursting from the pods: Attack 2, drawing 1, drifting through drawing 2.',
    'A blow passing through the window, no spark: Guard.',
    'Splashed yellow dabs: Hit, and as it settles (Defeated).'])
