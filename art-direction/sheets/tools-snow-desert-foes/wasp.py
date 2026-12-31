"""Hourglass Wasp: a desert wasp with a waist so thin that sand can only pass one grain at a time. Full tail, full sting. When the sand has run through it must turn itself over, and that is your moment."""
from snow import *
CH=Mat('0c0a18 1c1830 34305200'[:20]+' 54507c 8884ac c8c8dc',gloss=.45,bias=.02); BAND=Mat('5a3a1c 966a30 d2a452 f4d88c fff6cc',gloss=.35,bias=.06); GLS=Mat('24405a 4a7a90 86b4ba c0dcd4 eefaf0 ffffff',gloss=.5,bias=.04); SAND=Mat('8a2418 c4482a ee7c44 ffb478 ffe0b0',bias=.10); LEGM=Mat('100e1c 26223a 443e5e 6e688c a09cb4',gloss=.3); STG=Mat('5a1a18 a03a28 e0704a ffc090 fff2d8',gloss=.5,bias=.08); WNG=Mat('6a5a78 a898ac d8ccc8 f4ecd8 ffffff',bias=.06)
def bulb(n,c,ax,r,l,fill,down,g=None):
    """a glass bulb along ax with sand up to 'fill' (0..1) of its height, measured along world down"""
    c=np.asarray(c,float); ax=nrm(ax); W0=n.P(c); up=-np.asarray(down,float); R=basis(ax,(0,0,1)); F=n.at(c,R); u=F.R.T@up
    def p(l_,q,nn):
        h=(q@u); lim=-1+2*fill; H=h/max(r,1); s=H<lim+(noise(q,.5,3)-.5)*.10; e=np.abs(H-lim)<.10; rim=(np.abs(nn@(F.R.T@A(0,0,1)))<.0)
        return l_*.80+.10,[(s,SAND)]
    F.ell((0,0,0),(l,r,r),GLS.w(p)); return F
P0=dict(x=0,y=56,a=90,th=0,bend=0,fill=(.22,.80),wing=20,wing2=None,leg=0,hp=0,hy=0,eye='open',jaw=0,roll=0,sw=0,st=1.,down=(0,-1,0),flow=1,wf=0,ant=0,wsh=0)
def wasp(p):
    """a: direction from tail to thorax (90 is upright, -90 upside down)"""
    q=dict(P0); q.update(p); n=N(); o=A(q['x'],q['y'],0); W=n.at(o,rx(q['roll'])); up=pol(q['a'],1); tl=rot2(-up,q['bend']); fw=pol(q['a']-90,1); d_=nrm(W.R.T@A(*q['down']))
    # waist
    W.cone(-tl*-3.2 if 0 else tl*3.0,up*3.0,2.3,2.3,BAND); W.ring((0,0,0),up,3.0,1.1,CH)
    # upper bulb (thorax) and lower bulb (abdomen)
    T=up*14.5; bulb(W,T,up,10.2,12.4,q['fill'][0],d_); Ab=tl*17.5; bulb(W,Ab,tl,12.4,15.4,q['fill'][1],d_)
    X=basis(up,(0,0,1)); Y=basis(tl,(0,0,1))
    for t,r in((5.2,6.4),(23.6,7.4)): W.ring(up*t,up,r,1.5,CH if t<20 else BAND,1)
    for t,r in((5.0,6.6),(14.0,12.4),(24.6,10.4),(29.6,6.6)): W.ring(tl*t,tl,r,1.35 if t!=14 else .9,CH if t in(5.0,29.6) else BAND,1)
    e=tl*31.5; W.cone(tl*29.5,e+tl*3,5.4,2.6,CH,.4); f2=rot2(tl,-18); W.curve([e+tl*2,e+tl*8,e+tl*12+f2*3,e+tl*13+f2*9*q['st']],1.9,.3,STG,8,.3)
    # collar, head
    c=up*26; W.ell(c,(6.4,6.0,7.0),CH,1,None,X); locks(W,[(c+A(*(fw*math.cos(t)*3.0+A(0,0,1)*math.sin(t)*4.4)),up*.35+fw*math.cos(t)+A(0,0,1)*math.sin(t),5.6,2.1) for t in np.linspace(0,2*math.pi,10,False)],WNG,3,jit=.10)
    hc=c+up*8.5+fw*3.0; H=N(n.S,W.P(hc),W.R@rz(q['a']-90)@ry(-q['hy'])@rz(q['hp'])); g=n.grp(); H.ell((0,0,0),(6.4,7.4,7.8),CH,1,g); H.cone((2,-3.4,0),(6.6,-6.4,0),4.4,2.6,BAND,1)
    for z in(1,-1):
        H.ell((2.6,1.4,5.0*z),(3.4,5.0,3.2),AMB_ if q['eye']!='off' else LEGM); 
        if q['eye']=='angry': H.cone((5.6,5.4,1.4*z),(1.6,6.2,8.0*z),1.5,1.2,CH,.4)
        if q['eye']=='shut': H.ell((2.7,1.4,5.1*z),(3.6,5.2,3.4),CH); H.stamp((5.6,.6,6.0*z),(.75,0,.65*z),['kkk'],{'k':'c8a060'},tol=4)
        j=q['jaw']; H.curve([(6.0,-7.2,1.6*z),(9.6,-8.4,(3.4+j*2)*z),(10.4,-11.6,(1.0+j*2.6)*z)],1.5,.5,BAND,5); t=q['ant']; H.curve([(3.8,5.6,2.2*z),(8.5,11.5+t,4.4*z),(15.5,10.5+t*2,7.0*z)],1.1,.8,LEGM,7)
    # legs: folded they are the posts of the hourglass, open they are claws
    L=q['leg']
    for z in(1,-1):
        for i,an in enumerate((-62,-8,48)):
            s=math.radians(an); d=fw*math.cos(s)*1+A(0,0,1)*math.sin(s); d=fw*(.95-.8*i)+A(0,0,1)*z*(.75+.25*(i==1)); d=nrm(d); a0=up*21+d*7.0; k0=up*8+d*17.5; f0=tl*24+d*12.5; k1=up*(23-6*i)+d*20; f1=up*(8-9*i)+d*17+fw*(15-3*i)
            k=lerp(k0,k1,L); f=lerp(f0,f1,L); W.cone(a0,k,2.0,1.6,LEGM,.6); W.cone(k,f,1.5,.8,LEGM,.6); W.ell(k,1.9,BAND); 
            if L>.5: W.cone(f,f-up*3+fw*2.5,.8,.3,BAND)
    # wings, two pairs, long and narrow, from the back of the thorax
    for z in(1,-1):
        for i,(L_,w,da) in enumerate(((39,6.6,0),(27,5.0,-26))):
            an=(q['wing'] if (z>0 or q['wing2'] is None) else q['wing2'])+da; s=math.radians(an); d=nrm(-fw*.62+A(0,0,1)*z*.95*math.cos(s)*1.0+up*math.sin(s)); r=up*(20-i*4)-fw*6.6+A(0,0,3.4*z); u=nrm(np.cross(d,-fw*z)); Rw=np.array([d,nrm(np.cross(np.cross(d,u),d)),np.cross(d,u)]).T; Rw[:,2]=np.cross(Rw[:,0],Rw[:,1])
            W.plate(r,Rw,[(0,-1.2),(L_*.35,-w*.62),(L_*.72,-w*.92),(L_*.95,-w*.56),(L_,0),(L_*.86,w*.50),(L_*.4,w*.42),(0,1.2)],.12,.35,WNG); W.cone(r,r+Rw@A(L_*.9,w*.34,0),.95,.5,CH,.2); W.cone(r+Rw@A(L_*.3,0,0),r+Rw@A(L_*.86,-w*.5,0),.6,.4,CH,.2)
    return n
C=dict(yaw=32,pitch=9,size=(208,168),foot=(100,18),zoom=1.0)
D=lambda yaw=32,**k:render(wasp(k),**{**C,'yaw':yaw})
def rows():
    def flap(k,**kw):
        wg,dy=((46,0),(12,1.5),(-24,3),(16,1))[k]; kw.setdefault('y',56); kw['y']+=dy; kw.setdefault('wing',wg); return D(**kw)
    F=(.72,.3)
    idle=[flap(k,fill=((.72,.3),(.68,.34),(.64,.38),(.6,.42))[k]) for k in range(4)]
    fly=[flap(k,a=66,fill=F,leg=.25) for k in range(4)]
    run=[D(fill=(.55,.5),wing=40),D(fill=(.3,.75),wing=10,y=55),D(fill=(.08,.95),wing=-20,y=53,eye='angry')]
    w1=[D(a=112,bend=26,wing=60,x=-4,y=64,eye='angry',fill=F),D(a=140,bend=52,leg=.6,wing=74,x=-7,y=68,eye='angry',jaw=.6,fill=F,hp=-12)]
    a1=[D(a=150,bend=62,leg=1,wing=50,x=6,y=52,eye='angry',jaw=1,fill=F),D(a=162,bend=70,leg=1,wing=-10,x=15,y=42,eye='angry',jaw=1,fill=F,st=1.3),D(a=120,bend=38,leg=.5,wing=30,x=8,y=50,fill=F),D(a=96,bend=8,wing=10,x=2,y=55,fill=F)]
    w2=[D(a=104,leg=.75,wing=78,wing2=66,y=60,eye='angry',fill=(.1,.95)),D(a=122,bend=34,leg=1,wing=84,wing2=80,y=64,x=-5,eye='angry',jaw=1,fill=(.1,.95),hp=-10)]
    a2=[D(a=172,bend=26,leg=.9,wing=60,x=2,y=54,eye='angry',jaw=1,fill=(.1,.8)),D(a=180,bend=30,leg=.9,wing=-20,x=4,y=54,eye='angry',jaw=1,fill=(.1,.55),st=1.3),D(a=172,bend=28,leg=.9,wing=40,x=3,y=55,eye='angry',fill=(.1,.3),st=1.3),D(a=130,bend=20,leg=.6,wing=10,y=52,fill=(.1,.2))]
    over=[D(a=30,wing=40,fill=(.1,.95),y=56,leg=.4),D(a=-35,wing=-10,fill=(.1,.95),y=54,eye='shut',leg=.3),D(a=-90,wing=-24,fill=(.1,.9),y=52,eye='shut')]
    fill_=[D(a=-90,wing=-28,fill=(.35,.65),y=50,eye='shut'),D(a=-90,wing=-20,fill=(.55,.45),y=51,eye='shut'),D(a=-90,wing=-28,fill=(.75,.25),y=50,eye='shut')]
    hit=[D(a=124,bend=-20,x=-8,y=62,eye='shut',wing=72,wing2=-30,leg=.6,jaw=1.4,roll=14,fill=F,ant=2)]
    st=[D(a=-76,y=42,wing=-40,wing2=-66,leg=.85,eye='shut',fill=(.6,.3),roll=10,jaw=.8),D(a=-106,y=39,wing=-60,wing2=-36,leg=.85,eye='shut',fill=(.6,.3),roll=-10,jaw=.8)]
    de=[D(a=58,y=40,leg=.6,eye='shut',wing=20,wing2=-30,bend=14,fill=(.45,.4)),D(a=18,y=17,leg=.45,eye='off',wing=-20,wing2=-34,fill=(.45,.45)),D(a=2,y=13,leg=.2,eye='off',wing=-38,wing2=-46,fill=(.5,.5),ant=-3)]
    return [('Idle','hovers, sand trickling down',idle,'6 6 6 6'),('Fly','leans into it',fly,'5 5 5 5'),('Sand runs out','the top glass empties',run,'hold hold hold'),('Warning 1','draws up, sting forward',w1,'10 18'),('Attack 1','dives and stings',a1,'5 14 10 8'),('Warning 2','opens its legs and rears back',w2,'10 24'),('Attack 2','pours its sand at you',a2,'6 10 10 14'),
        ('Turns over','when the top is empty',over,'10 10 14'),('Refilling','upside down and helpless',fill_,'30 30 30'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','stuck upside down',st,'12 12'),('Defeated','runs out and lies down',de,'10 10 hold')]
NOTE="""## How it fights
- A wasp built like an hourglass. Sand runs from its top glass to the bottom one, and the player can see how much is left (`Sand runs out`).
- **Sting (Attack 1):** draws up with the sting forward, then dives.
- **Sand pour (Attack 2):** only with a full tail. Sprays its sand in a blinding stream.
- **The opening:** when the top is empty it has to turn over and hang upside down while it refills. It cannot attack and takes extra damage.
- Holding it in time stops the sand too.

## Effects it needs, on their own layer (for "Draw battle effects")
- A thin trickle of sand grains inside the waist (optional, at game size it may not read).
- The sand stream and the cloud it makes where it lands (Attack 2).
- A small flash at the sting when Attack 1 lands.
- A small spill of sand where it lies beaten.
"""
SEQ=[('Idle',0,None),('Fly',-.6,None),('Fly',-.6,None),('Fly',-.6,None),('Idle',0,None),('Warning 1',0,None),('Attack 1',-2.0,'hit',8),('Idle',1.6,None),('Sand runs out',0,None),('Warning 2',0,None),('Attack 2',0,'guard',0),('Turns over',0,None),('Refilling',0,'chop'),('Hit',.3,'chop',0),('Held in time',0,None),('Staggered',0,'chop'),('Staggered',0,None),('Defeated',0,None)]
if __name__=='__main__': main('hourglass-wasp','Hourglass Wasp','Desert foe. When its sand runs out it has to turn itself over. # drawings.',rows,C,note=NOTE,bg=('bgstrand',(1.10,1.0,.84),.85),seq=SEQ,fx=440)
