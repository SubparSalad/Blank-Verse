from desert import *
from cast2 import G_
import sys
gust_w=tuple(V(-14,2,0))
STONE=M('8d8378'); STONED=M('655d55'); ROPEC=M('c8a468'); WATR=M('5fa3b0',gloss=.4,bias=.08); BRZ=Mat('5a3a16 94681f c9992f f0cc5c fff0b0',gloss=.35); BRZD=M('7d5a22'); BREAD=M('d9a455'); CHAR=M('8a5a2a'); SANDC=Mat('7d5a34 a37a48 c79c60 e0ba7c f2d8a2',gain=.80); COPPER=M('b8663a',gloss=.35); SPARK=Mat('fffaf0 fffaf0',bias=.6)
I3=np.eye(3)
# ---------------------------------------------------------------- the well
def bucket(F,c):
    S=F.S; drum(S,c-V(0,6,0),F.Rp,6.6,3.2,4.0,WOODL,6); oval(F,c+V(0,.6,0),F.Rp,4.2,4.2,.55,WOOD); S.ell(c+V(0,.3,0),F.Rp,(3.4,.8,3.4),WATR); S.chain([c+F.Rp@V(0,.6,-4.0),c+V(0,5.2,0),c+F.Rp@V(0,.6,4.0)],[.55]*3,ROPEC,.1)
def well(F,x=27,by=None):
    S=F.S; o=G_(F,x,0,0); drum(S,o,F.Rp,13,11.0,10.4,STONE,5); oval(F,o+V(0,13,0),F.Rp,10.6,10.6,1.5,STONED); S.ell(o+V(0,12.6,0),F.Rp,(9.0,.6,9.0),Mat('1c1410 2a2018 3a2c1e',bias=0))
    X_=F.Rp[:,0]
    for k in(1,-1): S.cone(o+X_*9.8*k+V(0,10,0),o+X_*9.8*k+V(0,54,0),1.7,1.4,WOOD)
    top=o+V(0,54,0); S.cone(top+X_*12,top-X_*12,1.9,1.9,WOOD); S.ring(top-V(0,3.4,0),frame(F.Rp[:,2],V(0,1,0)),3.0,1.1,IRON)
    return top-V(0,3.2,0)
def haul(F,by,x=27):
    p=well(F,x); c=G_(F,x,0,0)+V(0,by,0); line(F,p,c+V(0,5.2,0),.55,ROPEC); bucket(F,c); e=F.w[1]; line(F,p+F.Rp@V(-3,0,0),e,.55,ROPEC); line(F,e,e-V(0,9,0),.55,ROPEC)
def cup_(F,h=1,full=1,tilt=0):
    w=F.w[h]+F.Rp@V(.8,2.2,0); S=F.S; R=F.Rp@rz(tilt); S.ell(w,R,(3.0,2.8,3.0),CLAY); S.ell(w+R@V(0,2.2,0),R,(2.4,.7,2.4),WATR if full else CLAYD); return w+V(0,2.2,0)
def pour(F,f=1):
    c=F.w[-1]+F.Rp@V(2.5,0,0); bucket(F,c+V(0,4,0))
    e=c+V(0,4.6,0)+F.Rp@V(3.4,0,0); q=cup_(F,1,1)
    if f: F.S.chain([e,(e+q)/2+V(0,2,0),q],[.8]*3,WATR,.2)
def drop(F,h=1): q=cup_(F,1,1,-60); F.S.ell(q+F.Rp@V(2.6,-5,0),I3,(1.0,1.5,1.0),WATR)
def offer(F): cup_(F,1,1)
def ground_(F,x=19): F.S.ell(G_(F,x,.4,0),F.Rp,(6.5,.6,5.0),Mat('5a4430 705338 8a684a',bias=0))
WK=CAST['well_keeper']; WK['stand']=dict(BEHIND,lean=4); WK['gait']=dict(step=.24,up=.09,sway=3,arm=.22,lean=6,bob=.9)
def haulp(hR,hL,by,**k): return P_(dict(yaw=26,lean=8,hpitch=-4,fR=(-.14,0,.2),fL=(.18,0,.2),eR=(-.5,-.4,1),eL=(-.5,-.4,1),hR=hR,hL=hL,held=(haul,by)),k)
def kn_(**k): return P_(dict(yaw=40,bob=-17.5,lean=16,fR=(-.52,.05,.13),fL=(.30,0,.20),pR=-52,kR=(1,-.9,.15),kL=(1,.7,.2)),k)
WK['rows']=[('Draws water',[haulp((.66,.30,.14),(.56,-.40,.12),20),haulp((.50,-.44,.12),(.66,.20,.14),25,lean=13,bob=-1.4),haulp((.68,.34,.14),(.50,-.44,.12),30),haulp((.50,-.44,.12),(.66,.20,.14),35,lean=13,bob=-1.4)],'10 10 10 10'),
 ('Measures one cup',[P_(yaw=40,lean=8,hpitch=-18,eye='side',mouth='flat',hR=(.62,-.34,-.06),hL=(.54,.14,-.20),eR=(-.4,-.6,1),eL=(-.4,-.3,1),held=(pour,1)),
    P_(yaw=40,lean=10,hpitch=-14,eye='wince',mouth='flat',hR=(.68,-.02,-.10),hL=(.36,-.62,.10),eR=(-.4,-.8,1),eL=(-.4,0,1),held=[(lambda F:cup_(F,1,1),),(lambda F:bucket(F,F.w[-1]+F.Rp@V(2,4,0)),)]),
    P_(yaw=40,lean=12,hpitch=-18,eye='open',mouth='oh',hR=(.62,-.20,-.06),hL=(.54,-.40,-.04),eR=(-.4,-.8,1),eL=(-.4,-.3,1),held=[(drop,),(lambda F:bucket(F,F.w[-1]+F.Rp@V(2,4,0)),)])],'18 30 24'),
 ('Listens to the ground',[kn_(lean=50,hpitch=-24,htilt=22,eye='shut',mouth='flat',hR=(.70,-.86,.14),hL=(.20,-.12,-.55),eR=(-.3,-.6,1),eL=(.2,-.4,1),held=(ground_,19)),
    kn_(lean=22,hpitch=8,eye='wide',brow=2,mouth='smile',hR=(.66,.28,.26),gR='point',hL=(.50,-.90,.0),eR=(-.5,-1,.5),eL=(-.4,0,1),held=(ground_,19))],'50 30'),
 ('Offers the cup',[P_(yaw=58,lean=6,mouth='smile',hR=(.68,-.36,-.04),hL=(.56,-.42,-.20),eR=(-.4,-.6,1),eL=(-.4,-.6,1),gL='palm',held=(offer,)),P_(yaw=58,lean=10,mouth='talk',eye='happy',hR=(.70,-.30,-.02),hL=(.60,-.36,-.18),eR=(-.4,-.6,1),eL=(-.4,-.6,1),gL='palm',held=(offer,))],'24 30')]+FEEL()+[('Stern',[P_(REST,BEHIND,yaw=60,eye='glare',brow=3,mouth='flat',lean=4)],'50')]
# ---------------------------------------------------------------- the sun cook
def dish_at(F,c,n,r=10.5,glint=0):
    """a polished dish; n is the way its face looks"""
    n=nrm(n); u=nrm(np.cross(V(0,1,0),n)); R=frame(n,np.cross(n,u)); S=F.S; S.ell(c,R,(1.1,r,r),BRZ,1.0); S.ring(c+n*.6,R,r-.5,1.1,BRZD); S.ell(c+n*1.3,R,(.7,2.4,2.4),BRZD)
    if glint:
        q=c+n*2.4+V(0,r*.45,0)+u*r*.35
        for a,b in((V(0,4.0,0),.8),(u*4.0,.8)): S.cone(q-a,q+a,.25,.25,SPARK); S.ell(q,I3,(1.2,1.2,1.2),SPARK)
def backdish(F):
    if F.p.get('nodish'): return
    b=F.b; c=F.C(-b.ch[0]-3.6,b.tl*.52,0); dish_at(F,c,F.Rc@V(-1,.15,0),9.8); 
    for k in(1,-1): F.S.chain([F.C(-2,b.tl*1.1,b.sw*.55*k),F.C(b.ch[0]*.9,b.tl*.82,b.sw*.55*k),F.C(b.ch[0]*.8,b.tl*.45,b.sw*.62*k),c],[.85]*4,LEA,.2)
CAST['sun_cook']['extras']=CAST['sun_cook']['extras']+[backdish]
def stove_(F,x=26,tip=.6,glint=0,bread=None,pan=1):
    S=F.S; o=G_(F,x,0,0); h=15; c=o+V(0,h,0)
    for a in(.3,2.4,4.5): S.cone(c-V(0,4,0),o+V(math.cos(a)*9,.8,math.sin(a)*9),.9,.9,WOOD)
    n=F.Rp@V(-.20,.45+tip*.6,.80); dish_at(F,c,n,11.0,glint)
    if pan:
        p=o+V(0,h+14,0)+F.Rp@V(-3.0,0,1.0); S.ell(p,F.Rp,(7.0,1.2,7.0),IRON); S.cone(o+F.Rp@V(6,h-3,0),p+F.Rp@V(5.6,0,0),.7,.7,IRON)
        if bread is None: S.ell(p+V(0,1.3,0),F.Rp,(5.2,.9,5.2),BREAD); S.ell(p+V(0,1.9,0),F.Rp,(2.2,.5,2.2),CHAR)
def bread_(F,c,roll=0,r=5.0): R=F.Rp@rz(roll); F.S.ell(c,R,(r,1.0,r),BREAD); F.S.ell(c+R@V(0,.7,0),R,(r*.45,.5,r*.45),CHAR)
def panhand(F,h=1,d=(1,.05,0)): w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*2,w+D*8,.8,.8,IRON); t=w+D*14; S.ell(t,frame(D,V(0,1,0)),(7.0,1.1,6.6),IRON); return t
def toss(F,h_,roll): t=panhand(F,1); bread_(F,t+V(0,2.0+h_,0),roll)
def held_bread(F,h=1,bite=0): bread_(F,F.w[h]+F.Rp@V(1.4,1.4,0),-20,4.2)
SC=CAST['sun_cook']; SC['stand']=dict(ONEHIP); SC['gait']=dict(step=.26,up=.11,sway=3,arm=.30)
def cook_(**k): return P_(dict(yaw=30,nodish=1),k)
SC['rows']=[('Angles the mirror',[cook_(lean=22,bob=-6,hpitch=-14,eye='wince',mouth='flat',fR=(-.18,0,.2),fL=(.22,0,.2),hR=(.74,-.56,.16),hL=(.62,-.50,.04),eR=(-.4,-.5,1),eL=(-.4,-.3,1),held=(stove_,27,.15,0)),
    cook_(lean=24,bob=-6.6,hpitch=-14,eye='wince',mouth='flat',fR=(-.18,0,.2),fL=(.22,0,.2),hR=(.74,-.40,.16),hL=(.64,-.44,.04),eR=(-.4,-.5,1),eL=(-.4,-.3,1),held=(stove_,27,.6,0)),
    cook_(lean=10,bob=-3,hpitch=-8,eye='happy',mouth='smile',fR=(-.18,0,.2),fL=(.22,0,.2),hR=(.62,-.44,.16),hL=(.16,-.50,.20),eR=(-.4,-.6,1),held=(stove_,27,.6,1))],'14 14 30'),
 ('Flips the bread',[cook_(lean=14,bob=-4,hpitch=-10,mouth='flat',hR=(.52,-.50,.10),hL=HIPS['hL'],eR=(-.6,-.4,1),eL=HIPS['eL'],held=[(stove_,28,.5,0,0,0),(toss,0,0)]),
    cook_(lean=2,hpitch=12,mouth='oh',hR=(.62,-.14,.10),hL=HIPS['hL'],eR=(-.6,-.6,1),eL=HIPS['eL'],held=[(stove_,28,.5,0,0,0),(toss,17,70)]),
    cook_(lean=0,hpitch=20,mouth='oh',eye='wide',hR=(.62,-.16,.10),hL=HIPS['hL'],eR=(-.6,-.6,1),eL=HIPS['eL'],held=[(stove_,28,.5,0,0,0),(toss,30,200)]),
    cook_(lean=12,bob=-3,hpitch=-8,eye='happy',mouth='grin',hR=(.52,-.46,.10),hL=HIPS['hL'],eR=(-.6,-.4,1),eL=HIPS['eL'],held=[(stove_,28,.5,0,0,0),(toss,0,360)])],'12 8 8 24'),
 ('Burns her fingers',[cook_(lean=18,bob=-4,hpitch=-12,mouth='smile',hR=(.66,-.46,.10),hL=(.20,-.66,.10),eR=(-.5,-.5,1),held=[(stove_,28,.5,0,1,1),(held_bread,)]),
    cook_(lean=-6,bob=.6,hpitch=10,eye='wince',mouth='shout',hR=(.34,.20,.44),gR='open',hL=(.20,-.66,.10),eR=(-.4,-.8,1),held=(stove_,28,.5,0,1,1)),
    cook_(lean=4,hpitch=-6,eye='shut',mouth='oh',hR=(.40,.14,-.26),hL=(.20,-.66,.10),eR=(-.2,-1,.8),held=(stove_,28,.5,0,1,1))],'20 8 30'),
 ('A cloud comes',[P_(REST,yaw=50,nodish=1,hpitch=24,eye='sad',brow=2,mouth='flat',hR=HIPS['hR'],hL=HIPS['hL'],eR=HIPS['eR'],eL=HIPS['eL']),P_(REST,yaw=58,nodish=1,hpitch=6,eye='shut',mouth='frown',htilt=10,hR=(.46,-.34,.44),hL=(.46,-.34,.44),eR=(-.3,-1,.4),eL=(-.3,-1,.4),gR='palm',gL='palm')],'34 30')]+FEEL()
# ---------------------------------------------------------------- the shade seller
CLOTHA=M('e8dcc0'); CLOTHB=M('c0694a'); CLOTHT=M('3f9c96')
def shade_(F,c,tilt=0,roll=0,r=17.0,n=16):
    """a flat wheel of striped cloth on spokes"""
    S=F.S; R=rz(tilt)@rx(roll); G=np.zeros((4,n+1,3))
    for j in range(n+1):
        a=2*math.pi*j/n; ca,sa=math.cos(a),math.sin(a)
        for i in range(4): t=i/3; G[i,j]=c+R@V(ca*r*t,3.6*(1-t)**1.0-2.4*t**2+(.7 if j%2 else -.3)*t*(i==3),sa*r*t)
    S.cloth(G,.5,C_(CLOTHA,(lambda u,w:((u*n/2)%2)<1.0,CLOTHB),(lambda u,w:w>.80,CLOTHT)),.2)
    for j in range(0,n,2): q=G[3,j]; S.cone(q,q-V(0,3.2,0),.5,.5,CLOTHT); S.ell(q-V(0,4.0,0),I3,(1.1,1.1,1.1),BRZ)
    S.ell(c+R@V(0,5.0,0),I3,(1.8,1.8,1.8),BRZ)
def pole(F,h=1,tilt=0,lift=0,off=(0,0,0)):
    if F.p.get('nopole'): return
    w=F.w[h]+F.Rp@V(.6,0,0)+A(*off); up=rz(tilt)@V(0,1,0); top=w+F.Rp@(up*0)+V(0,0,0)+up*(52+lift); F.S.cone(w-up*15,top,1.1,1.0,WOOD); shade_(F,top,tilt,0)
def planted(F,x=-14,z=-12,tilt=0): o=G_(F,x,0,z); top=o+V(0,62,0)+F.Rp@V(tilt,0,0); F.S.cone(o+V(0,.8,0),top,1.2,1.0,WOOD); shade_(F,top,tilt*.02,0)
def coins(F,h=-1,n=3): w=F.w[h]+V(0,2.6,0); [F.S.ell(w+F.Rp@V(a,b,c),I3,(1.7,.9,1.7),BRZ) for a,b,c in((0,0,0),(1.8,.4,1.8),(-1.0,1.0,-1.6))[:n]]
def coin_(F,h=1): q=F.w[h]+V(0,3.4,0); F.S.ell(q,F.Rp,(2.0,2.0,.8),BRZ)
def gust_shade(F,dx=40,y=60,tilt=-26): c=G_(F,dx,y,6); shade_(F,c,math.radians(tilt),.35); F.S.cone(c,c+F.Rp@V(-6,-28,0),1.1,1.0,WOOD)
H=dict(hR=(.30,-.42,.26),eR=(-.6,-.5,.9))
SS=CAST['shade_seller']; SS['stand']=dict(HIPS,**H); SS['gait']=dict(step=.22,up=.09,sway=6,arm=.24,bob=1.0); SS['hold']=dict(H); SS['holdw']=lambda i,s:dict(H); SS['near']=dict(H); SS['extras']=SS['extras']+[lambda F:pole(F) if not F.p.get('nopole') else None]
SS['rows']=[('Calls his price',[P_(REST,H,yaw=56,mouth='shout',hL=(.46,.06,-.36),gL='open',eL=(-.2,-.8,.9)),P_(REST,H,yaw=50,mouth='shout',eye='happy',lean=-4,hpitch=8,hL=(.50,.12,-.30),gL='open',eL=(-.2,-.8,.9),bob=.4)],'20 20'),
 ('Counts his coppers',[P_(REST,yaw=58,nopole=1,hpitch=-16,eye='side',mouth='flat',hL=(.56,-.40,-.14),gL='palm',hR=(.50,-.30,-.24),eR=(-.5,-.6,.9),eL=(-.4,-.6,1),held=[(planted,),(coins,),(coin_,)]),
    P_(REST,yaw=58,nopole=1,hpitch=-14,eye='happy',mouth='smile',hL=(.56,-.40,-.14),gL='palm',hR=(.66,-.20,.06),eR=(-.4,-.8,1),eL=(-.4,-.6,1),held=[(planted,),(coins,-1,2),(coin_,)]),
    P_(REST,yaw=60,nopole=1,hpitch=4,eye='happy',mouth='grin',hL=(.30,-.60,-.06),hR=(.56,-.10,.10),gR='palm',eR=(-.3,-1,.5),held=[(planted,),(coin_,)])],'24 24 30'),
 ('Naps under his shade',[P_(dict(yaw=52,sit=1,bob=-22,open=4,lean=-14,hpitch=8,eye='shut',mouth='flat',fR=(.62,0,.34),fL=(.56,0,.34),kR=(.6,1,.5),kL=(.6,1,.5),hR=(.20,-.60,-.30),hL=(.18,-.64,-.28),eR=(-.3,-.2,1),eL=(-.3,-.2,1),nopole=1,held=(planted,-10,-14,6))),
    P_(dict(yaw=52,sit=1,bob=-22,open=4,lean=-10,hpitch=-14,eye='shut',mouth='oh',fR=(.62,0,.34),fL=(.56,0,.34),kR=(.6,1,.5),kL=(.6,1,.5),hR=(.20,-.60,-.30),hL=(.18,-.64,-.28),eR=(-.3,-.2,1),eL=(-.3,-.2,1),nopole=1,held=(planted,-10,-14,6)))],'50 50'),
 ('The wind takes it',[P_(REST,yaw=24,nopole=1,lean=-10,eye='wide',mouth='oh',hR=(.56,.26,.14),hL=(-.10,-.30,.40),gR='open',eR=(-.3,-.7,1),wind=gust_w,held=(gust_shade,22,82,-14)),
    P_(REST,yaw=16,nopole=1,lean=24,bob=-3,eye='wide',mouth='shout',hR=(.92,.14,.08),hL=(.80,.06,.08),eR=(-.2,-.6,1),eL=(-.2,-.6,1),fR=(.42,.14,.16),fL=(-.34,.06,.16),wind=gust_w,held=(gust_shade,38,66,-30)),
    P_(REST,yaw=16,nopole=1,lean=40,bob=-8,eye='wince',mouth='wobble',hR=(.96,-.40,.08),hL=(.70,-.50,.08),eR=(-.2,-.6,1),eL=(-.2,-.6,1),fR=(.50,0,.16),fL=(-.44,0,.16),wind=gust_w,held=(gust_shade,46,30,-70)),
    P_(REST,H,yaw=58,lean=-2,hpitch=6,eye='happy',mouth='grin',blush=1,hL=(.24,.30,-.20),eL=(-.3,-.9,.8))],'10 8 14 30')]+[(n_,[P_(p,H) for p in P],t_) for n_,P,t_ in FEEL()]
# ---------------------------------------------------------------- the doorstep child
REED=M('c8a468'); REEDD=M('8a6a34')
def broom(F,base=(30,0,0),h=1,puff=0):
    """a bundle of reeds on a stick"""
    S=F.S; w=F.w[h]; b=G_(F,base[0],base[1]+6,base[2]); d=nrm(w-b); S.cone(b,w+d*9,.9,.8,WOOD); S.ring(b+d*1.5,frame(d,V(0,0,1)),1.8,.8,CLAY)
    for i,a in enumerate((-4.6,-3.0,-1.5,0,1.5,3.0,4.6)): e=b-d*8+F.Rp@V(a*1.05,0,a*.55); S.cone(b+d*1,e,1.25,.75,REEDD if i%2 else REED)
    if puff: [S.ell(G_(F,base[0]+4+i*3.4,2+i*1.8,(-1)**i*3),I3,(2.6+i*.3,2.0,2.6),SANDC) for i in range(puff)]
def blow(F,k=1):
    for i in range(12): q=F.P(9+(i%4)*3.2,(i%3)*2.4-3+(i%5)*.6,(i%5-2)*3.1); F.S.ell(q,I3,(1.1,1.0,1.1),SANDC)
def drawing(F,x=22):
    for a in range(18):
        t=a/18*2*math.pi; q=G_(F,x+math.cos(t)*8.4,.7,math.sin(t)*5.0); F.S.ell(q,I3,(1.0,.6,1.0),STONED)
    for k in(1,-1): F.S.chain([G_(F,x-8,.7,0),G_(F,x-12,.7,3.8*k),G_(F,x-12,.7,-3.8*k),G_(F,x-8,.7,0)],[.55]*4,STONED,.2)
    F.S.ell(G_(F,x+4,.9,2.6),I3,(1.1,.7,1.1),STONED)
    w=F.w[1]; F.S.cone(w,G_(F,x+5,.8,0),.55,.4,WOOD)
CH=CAST['doorstep_child']; CH['stand']=dict(BEHIND,htilt=6); CH['gait']=dict(step=.31,up=.19,bob=1.5,arm=.44)
def sweep(h,f,puff,bx,**k): return P_(dict(yaw=24,lean=18,hpitch=-6,fR=(-.14,0,.2),fL=(.18,0,.2),mouth='flat',hR=h,hL=(.56,-.30,.02),eR=(-.4,-.6,1),eL=(-.4,-.6,1),held=(broom,(bx,0,0),1,puff)),k)
CH['rows']=[('Sweeps the step',[sweep((.60,-.56,.10),0,0,24),sweep((.56,-.62,.10),0,2,18,lean=22,bob=-1),sweep((.40,-.56,.14),0,3,13,lean=18,bob=-.4),sweep((.62,-.40,.10),0,0,30,lean=12,eye='happy',mouth='smile')],'8 8 8 8'),
 ('The wind sweeps it back',[P_(REST,yaw=40,eye='wince',mouth='wobble',lean=-10,hR=(.40,.14,.10),hL=(.40,.14,.10),eR=(-.4,-.6,1),eL=(-.4,-.6,1),gR='palm',gL='palm',held=(blow,)),
    P_(REST,yaw=40,eye='shut',mouth='oh',lean=18,bob=-2,hR=(.40,.08,-.20),hL=(.20,-.66,.10),eR=(-.2,-1,.6),held=(blow,)),
    P_(REST,yaw=56,eye='glare',brow=-1,mouth='shout',lean=6,hR=(.20,.50,.28),gR='fist',hL=HIPS['hL'],eL=HIPS['eL'],eR=(-.6,-.6,.6))],'16 10 30'),
 ('Pushes up the visor',[P_(REST,yaw=62,eye='wince',mouth='flat',hpitch=-12,hR=(.30,.30,.10),hL=(.30,.30,.10),eR=(-.2,-.9,.9),eL=(-.2,-.9,.9),gR='palm',gL='palm'),P_(REST,yaw=62,eye='happy',mouth='grin',hpitch=10,htilt=8,hR=(.24,.52,.14),eR=(-.2,-1,.7),hL=(.10,-.80,.20),blush=1)],'22 34'),
 ('Draws in the sand',[kn_(yaw=40,bob=-12,lean=30,hpitch=-22,eye='happy',mouth='flat',hR=(.66,-.86,.10),hL=(.30,-.66,.20),eR=(-.3,-.6,1),held=(drawing,23)),kn_(yaw=54,bob=-12,lean=8,hpitch=8,eye='happy',mouth='laugh',hR=(.40,-.70,.20),gR='fist',hL=(.40,-.10,.20),gL='palm',eL=(-.4,-.8,1),held=(drawing,23))],'40 30')]+FEEL()
if __name__=='__main__':
    import sheetf; [sheetf.make('desert_rows',[n]) for n in (sys.argv[1].split(',') if len(sys.argv)>1 else CAST)]
