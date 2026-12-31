"""Pennant Ray: a sea ray that flies over the beach like a kite. It has collected a string of signal flags on its tail, and they go up before it strikes."""
from tide import *
CRM=Mat('5a4440 947664 ccae90 f0dcb8 fffae6',bias=.12); SPOT=Mat('8a6a5a c8a888 ecd4ac',bias=.12)
def top(l,q,n):
    r=l+(noise(q,.28,3)-.5)*.12; u,v=q[:,0],np.abs(q[:,2]); under=n[:,1]<-.06
    d=np.full(len(q),9.)
    for a,b,s in((5,9,2.4),(-1,15,2.0),(-7,8,2.0),(3,20,1.6),(-6,19,1.3),(9,3.4,1.2),(-1,4,1.5)): d=np.minimum(d,np.hypot(u-a,v-b)/s)
    ridge=(v<.8)&(u<4); edge=v>28.5; r=np.where(edge,r-.10,r); r=np.where((d>1)&(d<1.45),r-.18,r); return r,[((d<1)&~under,SPOT),(ridge&~under,SPOT),(under,CRM)]
HIDE=Mat('191320 2e2036 4a3049 69465c 8f6a76 bf9c92',pat=top,gloss=.2,bias=-.03); HID2=Mat('191320 2e2036 4a3049 69465c 8f6a76 bf9c92',bias=0)
FR=Mat('5c1420 a42a2c dc4a36 ff8a5c',bias=.16); FY=Mat('8a5414 cc8e24 f8cc48 fff0a0',bias=.16); FB=Mat('142c5c 24589c 4a90cc a4d4ec',bias=.16); FW=Mat('8a8088 c8beb8 f4ecdc fffff4',bias=.14)
FL=[(FR,FY),(FY,FB),(FW,FR),(FB,FW),(FY,FR),(FR,FW),(FW,FB)]
P0=dict(x=0,y=52,pitch=4,roll=30,yw=0,flap=.15,tip=0,ph=0,rip=1.2,tail=None,wind=(-3,-11,0),eye='open',lobe=0,mouth=0,W=36,fold=0,wt=None,white=0)
def tails(b=0,k=0): return [(-15,0,0),(-26,-4+b,2),(-39,-2+b*1.6,-2),(-53,6+b*2,1+k),(-66,3+b*2.2,k)]
def ray(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),ry(-q['yw'])@rz(q['pitch'])@rx(q['roll'])); W=q['W']; ph=q['ph']*2*math.pi
    G=[]; T=np.linspace(0,1,7)
    for s in np.linspace(-1,1,19):
        a=abs(s); xl=17-3*a-17*a**2.2; xt=-16+13*a**.75; fl=q['flap'] if np.isscalar(q['flap']) else q['flap'][0 if s>0 else 1]
        h=W*(fl*a**1.35+q['tip']*a**4); w=W*a*(1-.30*abs(fl)*a)*(1-q['fold']*.35*a); row=[]
        for t in T: x=xl+(xt-xl)*t-q['fold']*14*a**1.6; row.append((x,h+math.sin(ph+t*3.2+a*2.4)*q['rip']*a+.6*(1-a),w*np.sign(s)))
        G.append(row)
    g=B.grp(); B.sheet(G,1.5,HIDE,2.6,g); B.ell((3,.2,0),(14.5,4.8,8.6),HIDE,3,g); B.ell((-9,.2,0),(9,3.0,5.0),HIDE,3,g)
    # brow, eyes, the two rolled lips
    for z in(1,-1):
        B.ell((10.4,3.6,5.6*z),(3.4,2.6,2.6),HIDE,1.2,g); E={'open':['kkkk','ykky','.yy.'],'angry':['kk..','ykkk','yyky'],'wide':['.yy.','ykky','ykky','.yy.'],'shut':['....','kkkk']}[q['eye']]; B.stamp((12.2,4.6,7.8*z),(.45,.6,.75*z),E,{'k':'160a14','y':'ffd84a'},tol=4)
        c=q['lobe']; B.curve([(13.5,-.4,4.4*z),(19.5,-1+c*3,5.0*z),(22.6,-4+c*6,4.0*z),(20.6,-6.6+c*8,3.0*z)],2.5,1.1,HID2,7,.8)
    B.ell((13.4,-2.4,0),(3.6,1.6+q['mouth']*1.6,3.8),MOUTH if q['mouth'] else CRM,.4)
    # tail with its flags
    tl=[B.P(t) if isinstance(t,tuple) and len(t)==3 else n.P(t[1]) for t in (q['tail'] or tails())]; 
    if q['wt']: o=A(q['x'],q['y'],0); tl=[B.P((-15,0,0))]+[o+A(*t) for t in q['wt']]
    P=spline(tl,28); tube(n,P,(2.8,.9),HID2,.5); wd=A(*q['wind'])
    for i,(a,b) in enumerate(((8,11),(12,15),(16,19),(20,23),(24,27))):
        m,m2=FL[i] if not q['white'] else (FW,None); j=math.sin(ph+i*1.4); k=1.0+.12*(i%2); flag(n,P[a],P[b],wd*k+A(j*1.6,0,j*1.8),m,m2)
    d=nrm(P[-1]-P[-2]); n.cone(P[-1]-d,P[-1]+d*9,1.7,.25,BONE); u=nrm(np.cross(d,A(0,0,1))); [n.cone(P[-1]+d*(2+3*k),P[-1]+d*(-1.6+3*k)+u*2.8*s,.9,.2,BONE) for k in(0,1) for s in(1,-1)]
    return n
C=dict(yaw=30,pitch=14,size=(216,176),foot=(112,18),zoom=1.12); D=lambda **k:render(ray(k),**C)
UP=[(-22,10,1),(-30,24,2),(-28,40,0),(-18,52,-2)]; OVER=[(-19,14,0),(-8,27,0),(9,29,0),(24,18,0)]; HITT=[(-15,17,0),(0,25,0),(18,18,0),(29,2,0)]; LOW=[(-25,-3,2),(-38,-8,-2),(-52,-6,1),(-64,-10,0)]
def rows():
    idle=[D(flap=f,ph=i/4,y=52+b,roll=30+r,tail=tails(b*.8,i-1)) for i,(f,b,r) in enumerate(((.10,0,0),(.24,1.6,-3),(.30,2.6,-4),(.18,1.2,0)))]
    mv=[D(flap=f,ph=i/4,y=y,roll=24,pitch=p,tip=t,wind=(-9,-7,0),tail=tails(b,0)) for i,(f,y,p,t,b) in enumerate(((.55,50,2,.05,-1),(.10,54,-2,.12,1),(-.38,57,-4,-.05,3),(-.02,53,0,-.12,1)))]
    w1=[D(flap=.2,y=54,pitch=2,wt=[(-24,4,2),(-34,14,2),(-40,28,1),(-40,42,0)],wind=(-2,-10,0),ph=.1),D(flap=.42,y=56,pitch=-8,roll=26,wt=UP,wind=(-9,-5,2),ph=.3,eye='angry',lobe=.4),D(flap=.46,y=57,pitch=-10,roll=26,wt=[(a-1,b+1.5,c) for a,b,c in UP],wind=(-10,-2,2),ph=.55,eye='angry',lobe=.5)]
    a1=[D(flap=.1,y=52,pitch=-16,x=6,wt=OVER,wind=(-10,3,0),ph=.6,eye='angry',lobe=.6),D(flap=-.32,y=46,pitch=-24,x=12,roll=34,wt=HITT,wind=(-9,8,0),ph=.8,eye='angry',lobe=.8,mouth=1),D(flap=-.22,y=46,pitch=-20,x=11,roll=34,wt=[(-15,17,0),(0,24,0),(18,16,0),(28,-1,0)],wind=(-4,-9,0),ph=.0,eye='angry',lobe=.6),D(flap=.2,y=51,pitch=-4,x=4,wt=[(-21,12,0),(-24,28,0),(-14,42,0),(2,46,0)],wind=(6,-9,0),ph=.3)]
    w2=[D(flap=.6,y=62,pitch=14,roll=16,ph=.2,tail=tails(-3)),D(flap=.92,y=78,pitch=30,roll=6,ph=.4,wt=[(-22,-10,0),(-28,-23,1),(-30,-37,0),(-34,-49,0)],eye='angry',wind=(-6,-9,0),mouth=1),D(flap=.98,y=80,pitch=32,roll=5,ph=.5,wt=[(-22,-10,0),(-28,-23,1),(-31,-37,0),(-36,-49,0)],eye='angry',wind=(-6,-8,0),mouth=1)]
    a2=[D(flap=.45,y=44,pitch=-14,x=10,roll=20,ph=.6,wt=[(-24,12,0),(-34,24,1),(-42,36,0),(-52,46,0)],wind=(-3,10,0),eye='angry',tip=.2),D(flap=-.06,y=15,pitch=0,x=16,roll=12,W=42,rip=.6,ph=.7,wt=[(-24,6,0),(-36,14,1),(-47,24,0),(-55,34,0)],wind=(-2,9,0),eye='angry'),D(flap=-.05,y=18,pitch=0,x=16,roll=10,W=42,rip=1.4,ph=.95,wt=[(-24,0,0),(-37,0,1),(-49,1,0),(-61,-1,0)],wind=(-3,-3,3),eye='angry'),D(flap=.5,y=28,pitch=12,x=8,roll=22,ph=.2,tip=-.15,tail=tails(-3))]
    hit=[D(flap=(.7,.35),y=58,pitch=46,x=-10,roll=-34,ph=.3,eye='wide',mouth=1,wt=[(-12,-14,2),(-6,-28,3),(6,-37,2),(18,-34,0)],wind=(-9,2,0))]
    sg=[D(flap=.02,y=13,pitch=-6,roll=26,rip=2.2,ph=.1,eye='shut',wt=[(-26,-4,3),(-38,-8,2),(-50,-7,-1),(-62,-9,0)],wind=(-3,-4,4),W=34),D(flap=(-.06,.16),y=14.5,pitch=-3,roll=24,rip=2.4,ph=.5,eye='shut',wt=[(-26,-5,3),(-38,-9.5,2),(-50,-9,-1),(-61,-10.5,0)],wind=(-3,-4,4),W=34)]
    de=[D(flap=(.5,-.3),y=30,pitch=-12,roll=44,ph=.3,eye='wide',wt=[(-22,14,0),(-34,24,2),(-46,28,-1),(-58,38,0)],wind=(2,10,0)),D(flap=-.03,y=6,roll=10,pitch=0,W=38,rip=1.0,ph=.6,eye='shut',wt=[(-26,-1,0),(-38,-1,2),(-50,0,-1),(-62,-1,0)],wind=(-3,-3,3)),D(flap=-.03,y=6,roll=10,pitch=0,W=38,rip=.7,ph=.8,eye='open',wt=[(-24,3,0),(-31,14,0),(-32,29,0),(-28,44,0)],wind=(-9,-5,2),white=1)]
    return [('Idle','hangs on the wind',idle,'11 11 13 11'),('Move','glides',mv,'7 7 8 7'),('Warning 1','the flags go up',w1,'7 9 12'),('Attack 1','whips its tail over its head',a1,'4 14 6 8'),('Warning 2','climbs and shows its belly',w2,'8 9 12'),('Attack 2','drops flat like a blanket',a2,'4 12 10 8'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','flaps on the sand',sg,'16 16'),('Defeated','comes down, runs up white flags',de,'9 14 hold')]
if __name__=='__main__': run('pennant-ray','Pennant Ray',SUB,rows,C,how='flies. The signal flags on its tail going up are the warning, then it whips the tail over its head. Second attack: it climbs, then drops flat like a blanket. Beaten, it runs up white flags.',effects='a gust under the wings, sand where it lands flat, a short arc for the tail strike.',move=-2.4,fx=460,rough='the spots move a little when a wing turns edge on.')
