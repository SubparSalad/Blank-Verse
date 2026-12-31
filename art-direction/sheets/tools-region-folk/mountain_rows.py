from mountain import *
from cast2 import G_
from cast3 import sitm
import sys
ROCK=M('9a9089'); ROCKD=M('6f6660'); PLANK=M('9c7248'); STRAW=M('c8a468'); STRAWD=M('8f6f3c'); RIND=M('b4782a',gloss=.15); CUT=M('f2d676'); WAX=M('d99a34'); CHEESED=M('8f5f1c'); SPLASH=Mat('8fbfe0 8fbfe0',bias=.6); I3=np.eye(3)
def rock(F,x=-3,h=10,r=9,z=0): o=G_(F,x,0,z); F.S.ell(o+V(0,h*.45,0),F.Rp,(r,h*.62,r*.9),ROCK,1,(g:=F.S.grp())); F.S.ell(o+V(-r*.4,h*.3,3),F.Rp,(r*.7,h*.4,r*.6),ROCKD,1,g)
# ---------------------------------------------------------------- farmer
def basket(F):
    if F.p.get('nobasket'): return
    b=F.b; c=F.C(-b.ch[0]-4.6,b.tl*.34,0); drum(F.S,c,F.Rc,15,4.6,7.8,STRAW,9); oval(F,c+F.Rc@V(0,15.4,0),F.Rc,8.2,8.2,1.0,STRAWD); [oval(F,c+F.Rc@V(0,y,0),F.Rc,4.6+y*.22,4.6+y*.22,.6,STRAWD) for y in(3.5,8,12)]
    F.S.ell(c+F.Rc@V(.5,16,0),F.Rc,(5.6,3.2,5.6),M('6f9a3c'))
    for k in(1,-1): F.S.chain([F.C(-2,b.tl*1.08,b.sw*.55*k),F.C(b.ch[0]*.9,b.tl*.82,b.sw*.55*k),F.C(b.ch[0]*.8,b.tl*.45,b.sw*.6*k),c+F.Rc@V(2,3,4*k)],[.85]*4,LEA,.2)
CAST['terrace_farmer']['extras']=CAST['terrace_farmer']['extras']+[basket]
def hoe(F,tip,h=1):
    """handle from the hand to the blade at the given ground-plan point (x,y,z)"""
    S=F.S; w=F.w[h]; q=G_(F,tip[0],tip[1],tip[2]); d=nrm(q-w); S.cone(w-d*7,q,.95,1.05,WOODL); R=frame(nrm(np.cross(d,V(0,0,1))),d); S.box(q+R[:,0]*2.6,R,(4.0,.9,3.6),.4,IRON)
def stone_(F,h=1): F.S.ell(F.w[h]+V(0,2.4,0),F.Rp,(3.4,2.8,3.2),ROCK)
def flying(F,x=40,y=38): F.S.ell(G_(F,x,y,6),F.Rp,(3.4,2.8,3.2),ROCK); [F.S.ell(G_(F,x-5-4*i,y-2-i,6),I3,(1.0,1.0,1.0),SUDS) for i in range(2)]
TF=CAST['terrace_farmer']; TF['stand']=dict(ONEHIP); TF['gait']=dict(step=.27,up=.12,sway=3,arm=.30)
def hoe_(h,tip,**k): return P_(dict(yaw=30,fR=(-.20,0,.2),fL=(.24,0,.2),mouth='flat',hR=h[0],hL=h[1],eR=(-.4,-.6,1),eL=(-.4,-.5,1),held=(hoe,tip)),k)
TF['rows']=[('Hoes the terrace',[hoe_(((.12,.66,.12),(.34,.50,.0)),(-20,62,6),lean=-6,hpitch=6,bob=.4,eye='wince'),hoe_(((.62,-.20,.10),(.54,-.06,.0)),(42,30,6),lean=14,bob=-2),hoe_(((.66,-.66,.10),(.52,-.50,.0)),(34,1.5,6),lean=30,bob=-6,hpitch=-14,mouth='oh'),hoe_(((.36,-.60,.14),(.34,-.40,.0)),(22,1.5,6),lean=14,bob=-3)],'10 8 14 12'),
 ('Calls across the valley',[P_(yaw=24,lean=6,hpitch=10,mouth='shout',eye='shut',hR=(.46,.06,-.24),hL=(.46,.06,-.24),eR=(-.2,-.8,1),eL=(-.2,-.8,1),gR='open',gL='open',fR=(-.14,0,.2),fL=(.22,0,.2),held=(PK.arcs,None,1,0) if False else (lambda F:PK.arcs(F,F.P(12,-2,0),3),)),
    P_(yaw=30,lean=4,hpitch=2,htilt=10,mouth='flat',eye='side',hR=(.12,.24,.56),gR='palm',eR=(-.5,-.4,1),hL=HIPS['hL'],eL=HIPS['eL'],held=(lambda F:PK.arcs(F,F.P(30,0,0),2,1),)),
    P_(yaw=52,lean=-2,hpitch=4,mouth='grin',eye='happy',hR=(.20,.62,.22),gR='palm',eR=(-.3,-1,.6),hL=HIPS['hL'],eL=HIPS['eL'],blush=1)],'26 34 30'),
 ('Tosses out a stone',[P_(yaw=28,bob=-11,lean=34,hpitch=-14,fR=(-.34,.0,.16),fL=(.28,0,.18),kR=(1,-.6,.2),kL=(1,.5,.2),mouth='flat',hR=(.66,-.80,.08),hL=(.30,-.60,.20),eR=(-.3,-.4,1),held=(stone_,1)),
    P_(yaw=28,lean=-8,hpitch=8,mouth='oh',eye='wince',hR=(-.40,.24,.24),hL=(.54,-.14,.02),eR=(-.6,-.2,.9),eL=(-.4,-.4,1),fR=(-.2,0,.2),fL=(.28,.02,.2),held=(stone_,1)),
    P_(yaw=28,lean=22,bob=-3,hpitch=-4,mouth='grin',hR=(.84,.14,.04),gR='open',hL=(-.30,-.50,.14),eR=(-.3,-.6,1),eL=(-.6,0,1),fR=(-.30,.03,.2),fL=(.28,0,.2),held=(flying,40,46))],'18 10 24'),
 ('Wipes her brow',[P_(REST,yaw=58,lean=-3,hpitch=8,eye='shut',mouth='oh',hR=(.34,.22,-.34),eR=(-.1,-.8,1),hL=HIPS['hL'],eL=HIPS['eL']),P_(REST,yaw=58,eye='happy',mouth='smile',hR=(.30,-.10,.34),gR='open',eR=(-.3,-.8,1),hL=HIPS['hL'],eL=HIPS['eL'])],'22 30')]+FEEL()
# ---------------------------------------------------------------- cheese carrier
def wheelc(S,c,R,r=8.6,w=5.0):
    drum(S,c-R[:,1]*w/2,R,w,r,r,RIND,9); [(S.ell(c+R[:,1]*(w/2)*k,R,(r*.84,.7,r*.84),WAX), S.ell(c+R[:,1]*(w/2+.5)*k,R,(r*.30,.5,r*.30),CHEESED)) for k in(1,-1)]
def pack(F):
    if F.p.get('noframe'): return
    b=F.b; S=F.S; X=-b.ch[0]-7.0
    for k in(1,-1): S.cone(F.C(X+3,b.tl*.05,6.4*k),F.C(X+3,b.tl*2.35,6.4*k),1.2,1.1,WOOD)
    for y in(b.tl*.14,b.tl*.95): S.cone(F.C(X+3,y,7),F.C(X+3,y,-7),.9,.9,WOOD)
    up=F.Rc@V(0,1,0); R=frame(F.Rc@V(0,0,1),F.Rc@V(-1,0,0))
    for y,r in((b.tl*.46,10.0),(b.tl*1.26,9.2),(b.tl*2.04,7.8)): wheelc(S,F.C(X-1.6,y,0),R,r,6.6); S.chain([F.C(X-3.6,y,r),F.C(X-4.2,y,0),F.C(X-3.6,y,-r)],[.55]*3,ROPEC,.1)
    for k in(1,-1): S.chain([F.C(-2,b.tl*1.1,b.sw*.58*k),F.C(b.ch[0]*.95,b.tl*.8,b.sw*.58*k),F.C(b.ch[0]*.9,b.tl*.3,b.sw*.66*k),F.C(X+4,b.tl*.16,6*k)],[.9]*4,LEA,.2)
ROPEC=M('c8a468')
CAST['cheese_carrier']['extras']=CAST['cheese_carrier']['extras']+[pack]
def arm_wheel(F,h=-1): c=F.w[h]+F.Rp@V(4.0,1.4,0); wheelc(F.S,c,frame(F.Rp@V(0,0,1),F.Rp@V(-1,0,0)),7.4,4.6)
def knife(F,h=1,slice_=0): w=F.w[h]; D=nrm(F.Rp@V(1,.12,0)); F.S.cone(w-D*1.5,w+D*2,1.1,1.0,WOODL); F.S.box(w+D*7,frame(D,V(0,1,0)),(5.0,1.6,.45),.3,STEEL); (F.S.box(w+D*9+V(0,3.0,0),frame(D,V(0,1,0)),(3.6,1.4,2.2),.5,CUT) if slice_ else None)
def rolling(F,x,y=8.6,spin=0,z=6): R=frame(F.Rp@V(0,0,1),rz(spin)@V(-1,0,0)); c=G_(F,x,y,z); wheelc(F.S,c,frame(F.Rp@rz(spin)@V(1,0,0),F.Rp@V(0,0,1)),8.4,5.0); F.S.cone(c+F.Rp@(rz(spin)@V(0,0,2.8)),c+F.Rp@(rz(spin)@V(5.4,0,2.8)),.8,.8,CUT)
def streaks(F,x,z=6): [F.S.cone(G_(F,x-14-i*3,4+i*4,z),G_(F,x-9-i*3,4+i*4,z),.55,.55,SUDS) for i in range(3)]
CH_=CAST['cheese_carrier']; CH_['stand']=dict(HIPS); CH_['gait']=dict(step=.23,up=.10,sway=5,lean=10,arm=.24,bob=1.3)
CH_['rows']=[('Cuts you a slice',[P_(yaw=34,noframe=1,lean=10,hpitch=-14,mouth='smile',hL=(.54,-.44,-.14),gL='palm',hR=(.58,-.36,.04),eR=(-.4,-.6,1),eL=(-.4,-.3,1),held=[(arm_wheel,),(knife,)]),
    P_(yaw=46,noframe=1,lean=6,eye='happy',mouth='talk',hL=(.50,-.46,-.10),gL='palm',hR=(.86,-.12,.0),eR=(-.3,-.8,1),eL=(-.4,-.3,1),held=[(arm_wheel,),(knife,1,1)])],'24 36'),
 ('The wheel gets away',[P_(yaw=16,noframe=1,lean=30,bob=-7,hpitch=-14,mouth='flat',hR=(.70,-.66,.08),hL=(.66,-.62,-.04),eR=(-.3,-.3,1),eL=(-.3,-.3,1),fR=(-.20,0,.2),fL=(.24,0,.2),held=(rolling,28,9)),
    P_(yaw=16,noframe=1,lean=14,bob=-1,eye='wide',mouth='oh',hR=(.90,-.20,.04),hL=(.80,-.28,.02),gR='open',gL='open',eR=(-.3,-.5,1),eL=(-.3,-.5,1),fR=(-.2,.03,.2),fL=(.26,0,.2),held=[(rolling,42,9,-70),(streaks,42)]),
    P_(yaw=16,noframe=1,lean=26,mouth='shout',eye='wide',bob=1,hR=(.66,-.06,.14),hL=(-.34,-.44,.14),eR=(-.3,-.6,1),eL=(-.6,0,1),fR=(.46,.12,.16),fL=(-.34,.14,.16),wind=(-6,0,0),held=[(rolling,56,9,-160),(streaks,56)]),
    P_(yaw=40,noframe=1,lean=10,bob=-3,eye='happy',mouth='grin',blush=1,htilt=10,hR=(.56,-.30,-.30),hL=(.54,-.40,-.26),eR=(-.3,-.5,1),eL=(-.3,-.5,1),held=(arm_wheel,1))],'14 8 8 36'),
 ('Smells the rind',[P_(yaw=40,noframe=1,hpitch=-18,eye='shut',mouth='oh',lean=4,hR=(.60,-.06,-.20),hL=(.54,-.20,-.24),eR=(-.3,-.7,1),eL=(-.3,-.7,1),held=(arm_wheel,1)),P_(yaw=40,noframe=1,hpitch=10,eye='happy',mouth='smile',lean=-4,hR=(.56,-.30,-.20),hL=(.54,-.40,-.24),eR=(-.3,-.7,1),eL=(-.3,-.7,1),held=(arm_wheel,1))],'30 36'),
 ('Sets the load down',[sitm(yaw=56,noframe=1,lean=-4,hpitch=8,eye='shut',mouth='oh',hR=(.22,-.60,.34),hL=(.22,-.60,.34),eR=(-.6,-.1,1),eL=(-.6,-.1,1),held=(rock,-2,12,11)),sitm(yaw=56,noframe=1,lean=6,eye='happy',mouth='smile',hR=(.46,-.20,.10),gR='palm',hL=(.40,-.68,.04),eR=(-.3,-.8,1),held=(rock,-2,12,11))],'40 30')]+FEEL()
# ---------------------------------------------------------------- bridge mender
def rope_between(F,k=0):
    S=F.S; a,b=F.w[1],F.w[-1]; m=(a+b)/2
    if k==0: S.chain([a,m+V(0,-7,3),b],[.95]*3,STRAW,.2); S.chain([b,b+V(0,-14,0),b+V(2,-20,3)],[.95]*3,STRAW,.2)
    if k==1: q=m+V(0,3,0); S.ring(q,frame(F.Rp@V(1,0,.2),V(0,1,0)),5.6,.95,STRAW); S.chain([a,q+V(0,-5,0),b],[.95]*3,STRAW,.2); S.chain([b,b+V(2,-16,3)],[.95]*2,STRAW,.2)
    if k==2: q=m; S.ell(q,F.Rp,(2.6,2.8,2.6),STRAWD); S.chain([a,q,b],[.95]*3,STRAW,.2); S.chain([q,q+V(0,-12,2),q+V(2,-20,3)],[.95]*3,STRAW,.2)
    if k==3: q=m; S.ell(q,F.Rp,(2.4,2.6,2.4),STRAWD); S.chain([a,q,b],[1.1]*3,STRAW,.2); S.chain([a,a+V(0,-10,2)],[.95]*2,STRAW,.2); S.chain([b,b+V(0,-10,2)],[.95]*2,STRAW,.2)
def plank_on(F,sag=0,x=8):
    S=F.S; R=F.Rp
    for k in(-1,1): rock(F,x+26*k,8,6.5)
    for s in(-1,1): S.cone(G_(F,x,8-sag,0),G_(F,x+28*s,9.4,0),2.0,2.0,PLANK)
def peek(F): pass
def ropeground(F,x=30): S=F.S; S.chain([G_(F,-24,1.3,0),G_(F,0,1.3,0),G_(F,x,1.3,0)],[1.0]*3,STRAW,.2); [S.cone(G_(F,x_,0,0),G_(F,x_,4.4,0),1.4,1.2,WOOD) for x_ in(-26,32)]
BM=CAST['bridge_mender']; BM['stand']=dict(ONEHIP); BM['gait']=dict(step=.29,up=.14,arm=.36,lean=4,bob=1.2)
def tie(k,h,**kw): return P_(dict(yaw=44,lean=8,hpitch=-16,mouth='flat',hR=h[0],hL=h[1],eR=(-.4,-.6,1),eL=(-.4,-.4,1),held=(rope_between,k)),kw)
def onp(bob,sag,**kw): return P_(dict(yaw=24,bob=bob,lean=4,mouth='flat',fR=(.10,.16,.14),fL=(-.06,.16,.14),hR=(.26,-.30,.62),hL=(.26,-.30,.62),eR=(-.6,-.4,.7),eL=(-.6,-.4,.7),held=(plank_on,sag)),kw)
BM['rows']=[('Ties a knot',[tie(0,((.58,-.40,.16),(.58,-.40,-.16))),tie(1,((.62,-.24,.02),(.52,-.34,-.04))),tie(2,((.60,-.40,-.02),(.58,-.40,-.10))),tie(3,((.44,-.34,.56),(.52,-.34,-.52)),eye='happy',mouth='grin')],'14 14 14 30'),
 ('Tests the plank',[onp(-1.4,1.6,eye='side'),onp(1.6,0,fR=(.10,.20,.14),fL=(-.06,.20,.14),mouth='oh'),onp(-4.6,4.6,lean=10,mouth='wobble',eye='wide'),onp(0,.6,eye='happy',mouth='grin')],'10 8 10 26'),
 ('Walks a tightrope',[P_(yaw=16,lean=r,htilt=t,mouth='flat',eye='wide' if i%2 else 'open',hR=(.14,.02+a,.82),hL=(.14,.02-a,.82),eR=(-.2,-.2,1),eL=(-.2,-.2,1),gR='open',gL='open',fR=f,fL=g,held=(ropeground,)) for i,(r,t,a,f,g) in enumerate(((3,0,.10,(.24,.06,.02),(-.20,.06,.02)),(8,8,-.34,(.04,.08,.02),(-.18,.20,.04)),(3,0,-.08,(-.20,.06,.02),(.24,.06,.02)),(-6,-9,.36,(-.18,.20,.04),(.04,.08,.02))))],'10 14 10 14'),
 ('Peers over the edge',[P_(yaw=30,lean=36,bob=-6,hpitch=-18,eye='wide',mouth='oh',hR=(.36,.26,-.10),gR='palm',eR=(-.2,-.8,1),hL=(.14,-.80,.20),eL=(-.8,0,1),fR=(-.24,0,.18),fL=(.26,0,.18),held=(rock,30,10,10)),P_(yaw=58,lean=-8,hpitch=10,eye='shut',mouth='oh',hR=(.34,-.40,-.34),hL=(.10,-.80,.30),eR=(-.3,-.6,1))],'32 30')]+FEEL()
# ---------------------------------------------------------------- weather watcher
def rstaff(F,x=20,a=0,z=-4):
    """a stick with a ribbon that says where the wind goes"""
    S=F.S; o=G_(F,x,0,z); top=o+V(0,66,0); S.cone(o+V(0,.6,0),top,1.3,1.1,WOOD); S.ell(top+V(0,1.6,0),I3,(2.2,2.2,2.2),BRASS)
    d=F.Rp@V(math.cos(a),0,math.sin(a)); P=[top]+[top+d*(6*i)+V(0,-1.0*i+2.2*math.sin(i*1.9),0) for i in range(1,5)]; S.chain(P,[1.6,2.0,1.8,1.5,1.0],RUSTY,.2)
def drops_(F,n=10,seed=2):
    r=np.random.default_rng(seed)
    for i in range(n): q=F.Rp@V(r.uniform(-20,24),0,r.uniform(-10,10))+V(0,r.uniform(36,118),0); F.S.cone(q,q+V(.6,3.6,0),.75,.3,SPLASH)
def cloudhand(F): pass
WW=CAST['weather_watcher']; WW['stand']=dict(BEHIND,lean=6); WW['gait']=dict(step=.17,up=.07,sway=2,arm=.18,lean=9,bob=.8)
def ww(**k): return P_(REST,dict(yaw=50,lean=6),k)
WW['rows']=[('Tries the wind',[ww(hpitch=-4,eye='shut',mouth='oh',hR=(.40,.04,-.34),gR='point',eR=(-.2,-.8,1),hL=BEHIND['hL'],eL=BEHIND['eL']),ww(hpitch=8,eye='open',mouth='flat',hR=(.42,.60,.12),gR='point',eR=(-.3,-.8,1),hL=BEHIND['hL'],eL=BEHIND['eL']),ww(hpitch=14,eye='side',mouth='flat',brow=2,htilt=12,hR=(.42,.60,.12),gR='point',eR=(-.3,-.8,1),hL=(.36,.0,-.36),eL=(-.3,-.8,1))],'24 30 30'),
 ('Reads the ribbon',[ww(yaw=34,hpitch=16,eye='side',mouth='flat',brow=2,hR=(.50,.30,.04),gR='palm',hL=(.40,-.46,-.30),eR=(-.3,-.8,1),held=(rstaff,30,0.2)),ww(yaw=34,hpitch=14,eye='wide',mouth='oh',brow=2,lean=-2,hR=(.20,-.10,.44),gR='open',hL=(.40,-.46,-.30),eR=(-.3,-.8,1),held=(rstaff,30,2.9))],'34 34'),
 ('Says it will rain',[ww(yaw=60,hpitch=-6,eye='shut',mouth='frown',htilt=-10,hR=(.46,-.44,-.16),hL=(.46,-.44,-.16),eR=(-.4,-.4,1),eL=(-.4,-.4,1)),ww(yaw=72,hpitch=-6,eye='shut',mouth='frown',htilt=12,hR=(.46,-.44,-.16),hL=(.46,-.44,-.16),eR=(-.4,-.4,1),eL=(-.4,-.4,1))],'18 18'),
 ('It does rain',[ww(yaw=58,hpitch=16,eye='wide',mouth='oh',brow=2,hR=(.48,.02,.34),gR='palm',hL=(.48,.02,.34),gL='palm',eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(drops_,10,2)),ww(yaw=58,lean=16,bob=-5,hpitch=-10,eye='happy',mouth='grin',hR=(.26,.66,.20),hL=(.26,.66,.20),eR=(-.2,-.4,1),eL=(-.2,-.4,1),held=(drops_,14,7))],'26 30'),
 ('Nods off on a stone',[sitm(yaw=54,lean=10,hpitch=-18,eye='shut',mouth='flat',hR=(.50,-.62,.0),hL=(.46,-.66,.04),eR=(-.4,-.2,1),eL=(-.4,-.2,1),held=(rock,-3,12,10)),sitm(yaw=54,lean=14,hpitch=-30,eye='shut',mouth='oh',htilt=10,hR=(.50,-.62,.0),hL=(.46,-.66,.04),eR=(-.4,-.2,1),eL=(-.4,-.2,1),held=(rock,-3,12,10))],'50 50')]+FEEL()
if __name__=='__main__':
    import sheetf; [sheetf.make('mountain_rows',[n]) for n in (sys.argv[1].split(',') if len(sys.argv)>1 else CAST)]
