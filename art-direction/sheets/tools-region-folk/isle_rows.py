from isle import *
from cast2 import G_
from cast3 import sitm
from far import BONE
from cast_isle import SHELLP, CORALL
import sys
I3=np.eye(3)
EMB=Mat('a8341c e0561e ff8a28 ffc24a fff0a8',bias=.5); STONEG=M('8b8f96'); STONED=M('64686f'); CHAR=M('2e2a2c'); FISHSK=M('a9c4d4',gloss=.45); FISHB=M('b06a26',gloss=.3); IRONH=M('6d7580',gloss=.35); CHIP=M('e2bd80')
def water_(F,x0=20,x1=64): CI.water(F,G_(F,x0,0,0)[0],G_(F,x1,0,0)[0],1.0)
def pond_(F,x=2,r=17): F.S.ell(G_(F,x,.3,0),I3,(r,.8,9),CI.WATR); [F.S.ell(G_(F,x+dx,1.0,dz),I3,(r*.3,.6,2.5),CI.SPR) for dx,dz in((-r*.45,4),(r*.4,-3))]
def splashes(F,x=2,y=8,n=11,seed=4,rx=20,h=22):
    r=np.random.default_rng(seed)
    for i in range(n): a=r.uniform(-1,1); F.S.ell(G_(F,x+a*rx,y+r.uniform(0,h)*(1-.5*abs(a)),r.uniform(-4,9)),I3,V(1.1,1.7,1.1)*r.uniform(.8,1.3),CI.SPR)
def puffs(F,x=14,y=0,n=3,d=1):
    for i in range(n): F.S.ell(F.P(x+4.4*i*d,-4.0+1.0*((i%2)*2-1),0),I3,(1.2+.45*i,1.0+.35*i,1.0+.35*i),FOAM)
# ---------------------------------------------------------------- reef diver
RD=CAST['reef_diver']; RD['stand']=dict(ONEHIP); RD['gait']=dict(step=.29,up=.14,sway=4,arm=.34)
def rd(**k): return P_(REST,dict(yaw=54),k)
def earsplash(F,n=5): CI.drops(F,F.P(0,-1,-9.5),n,2.5,11,7)
def shell_(F,h=1,k=1.5): CI.handshell(F,h,k)
def dive(F): water_(F,24,70)
RD['rows']=[('Shows you a shell',[rd(hR=(.02,-.84,.02),eR=(-1,-.1,.4),hL=(.16,-.82,.2),lean=6,hpitch=-16,eye='side',mouth='flat',htilt=8),
    rd(hR=(.50,-.18,.16),gR='palm',eR=(-.3,-1,.5),hL=ONEHIP['hR'],eL=ONEHIP['eR'],eye='open',mouth='grin',held=(shell_,1,1.5)),
    rd(yaw=62,lean=5,hR=(.62,-.14,.06),hL=(.56,-.22,.04),gR='palm',gL='palm',eR=(-.3,-1,.6),eL=(-.3,-1,.6),eye='happy',mouth='laugh',hpitch=4,blush=1,held=(shell_,1,1.9))],'18 24 36'),
 ('Shakes water from an ear',[rd(htilt=19,hpitch=-4,hR=(.02,.22,.30),eR=(-.3,-.6,1),gR='palm',hL=(-.06,-.60,.60),eL=(-.6,0,1),gL='open',fL=(-.02,.30,.14),pL=-30,bob=1.6,eye='wince',mouth='flat',held=(earsplash,3)),
    rd(htilt=25,hpitch=-6,lean=2,hR=(.06,.14,.22),eR=(-.3,-.6,1),gR='palm',hL=(-.04,-.42,.64),eL=(-.6,0,1),gL='open',fL=(-.02,.22,.14),pL=-30,bob=-2.0,eye='shut',mouth='oh',held=(earsplash,7)),
    rd(htilt=-4,hpitch=4,hR=(.20,.30,.34),gR='palm',eR=(-.3,-.8,1),hL=ONEHIP['hR'],eL=ONEHIP['eR'],eye='happy',mouth='grin')],'9 9 34'),
 ('Holds her breath',[rd(lean=-7,hpitch=10,bob=1.2,mouth='oh',eye='shut',hR=(.24,-.34,-.20),hL=(.24,-.34,-.20),eR=(-.3,-.7,1),eL=(-.3,-.7,1)),
    rd(puff=1,mouth='flat',eye='wide',hR=(.46,-.06,.14),gR='point',eR=(-.3,-1,.5),hL=ONEHIP['hR'],eL=ONEHIP['eR']),
    rd(puff=1,mouth='flat',eye='wince',brow=2,bob=-3,lean=8,hR=(.40,-.56,-.16),hL=(.40,-.56,-.16),eR=(-.3,-.5,1),eL=(-.3,-.5,1),fR=(.12,0,.22),fL=(-.10,0,.2)),
    rd(lean=14,bob=-2,hpitch=-6,mouth='laugh',eye='happy',hR=(.30,-.40,.62),hL=(.30,-.40,.62),gR='open',gL='open',eR=(-.5,-.2,1),eL=(-.5,-.2,1),held=(puffs,13,0,3))],'16 34 34 30'),
 ('Looks under the water',[rd(yaw=30,gog=1,lean=40,bob=-10,hpitch=-20,mouth='flat',fR=(-.22,0,.2),fL=(.26,0,.2),kR=(1,-.5,.2),kL=(1,.6,.2),hR=(.34,-.82,.0),hL=(.30,-.86,.06),eR=(-.4,.1,1),eL=(-.4,.1,1),held=(dive,)),
    rd(yaw=30,gog=1,lean=52,bob=-13,hpitch=-24,mouth='oh',fR=(-.22,0,.2),fL=(.26,0,.2),kR=(1,-.5,.2),kL=(1,.6,.2),hR=(.62,-.62,.04),gR='point',hL=(.20,-.90,.06),eR=(-.4,.1,1),eL=(-.4,.1,1),held=(dive,)),
    rd(yaw=44,lean=-2,hpitch=4,mouth='grin',eye='happy',hR=(.30,.34,.20),gR='palm',eR=(-.3,-.8,1),hL=ONEHIP['hR'],eL=ONEHIP['eR'],held=(dive,))],'30 36 34')]+FEEL()
# ---------------------------------------------------------------- fish griller
def fishstick(S,base,top,F,cooked=False,k=1.0):
    S.cone(base,top,.65,.55,WOODL); D=nrm(top-base); c=base+(top-base)*.68; q,u,v=CI.cam(); side=nrm(np.cross(D,q)); R=frame(D,side); m=FISHB if cooked else FISHSK
    S.ell(c,R,V(6.2,3.0,2.2)*k,m); S.ell(c+D*3.0*k+side*.9*k+q*1.8*k,I3,V(.9,.9,.9)*k,CHAR)
    S.plate(c-D*5.4*k,frame(D,np.cross(q,D)),[(0,0),(-4.6*k,3.8*k),(-2.8*k,0),(-4.6*k,-3.8*k)],.6,.4,m)
    if cooked: [S.cone(c+D*x*k-side*2.2*k+q*2.0*k,c+D*(x+1.4)*k+side*2.2*k+q*2.0*k,.45*k,.45*k,CHAR) for x in(-2.6,.4)]
def grill(F,x=30,turn=0,flare=0,two=False):
    S=F.S
    for i in range(7): a=i*2*math.pi/7; S.ell(G_(F,x+math.cos(a)*9,1.8,math.sin(a)*8),F.Rp,(3.0,2.2,2.8),STONEG if i%2 else STONED)
    for i in range(6): a=i*2*math.pi/6+.5; S.ell(G_(F,x+math.cos(a)*4.4,2.6,math.sin(a)*4),I3,(2.6,1.7,2.4),EMB if i%3 else CHAR)
    S.ell(G_(F,x,3.6,0),I3,(3.0,2.2,2.8),EMB)
    for i,(dx,dz) in enumerate(((-11,3),(10,7),(10,-6))):
        if two and i==0: continue
        fishstick(S,G_(F,x+dx,0,dz),G_(F,x+dx*.30,20,dz*.45),F,cooked=(turn+i)%3!=0)
    if flare:
        r=np.random.default_rng(flare)
        for i in range(9): F.S.ell(G_(F,x+r.uniform(-7,7),7+r.uniform(0,9+4*flare),r.uniform(-3,6)),I3,(1.0,1.5,1.0),EMB)
def handfish(F,h=1,up=1.0,bitten=False):
    w=F.w[h]+F.a[h]*1.6; D=nrm(F.Rp@V(.10,up,0)); fishstick(F.S,w-D*3.4,w+D*13.0,F,cooked=True,k=1.0)
    if bitten: F.S.ell(w+D*11.6+F.Rp@V(3.0,.4,0),I3,(1.6,1.6,1.6),FOAM)
def fan_(F,tilt=0,flare=0,x=30): grill(F,x,0,flare); CI.leaf(F,1,tilt,17,9.0,4)
def turnf(F,t=0,x=28): grill(F,x,t)
FG=CAST['fish_griller']; FG['stand']=dict(POCKET); FG['gait']=dict(step=.22,up=.09,sway=5,arm=.26,bob=1.4)
def fg(**k): return P_(REST,dict(yaw=30),k)
def crouch(**k): return P_(dict(yaw=30,bob=-13,lean=24,hpitch=-10,fR=(-.20,0,.22),fL=(.30,0,.22),kR=(1,-.7,.3),kL=(1,.6,.3)),k)
FG['rows']=[('Fans the coals',[crouch(mouth='flat',eye='side',hR=(.52,-.26,.10),eR=(-.3,-.8,1),hL=(.18,-.66,.18),eL=(-.8,0,1),held=(fan_,58,0)),
    crouch(mouth='oh',eye='open',hR=(.66,-.46,.08),eR=(-.3,-.8,1),hL=(.18,-.66,.18),eL=(-.8,0,1),held=(fan_,12,1)),
    crouch(mouth='flat',eye='wince',lean=16,hpitch=4,hR=(.48,-.18,.10),eR=(-.3,-.8,1),hL=(.22,.06,-.24),eL=(-.3,-.8,1),held=(fan_,70,3))],'12 10 24'),
 ('Turns the skewers',[crouch(yaw=34,mouth='smile',eye='side',hR=(.78,-.48,.08),gR='open',eR=(-.3,-.6,1),hL=(.20,-.66,.20),eL=(-.8,0,1),held=(turnf,0)),
    crouch(yaw=34,lean=34,mouth='flat',eye='side',hR=(.92,-.42,.04),eR=(-.3,-.6,1),hL=(.20,-.66,.20),eL=(-.8,0,1),held=(turnf,1)),
    crouch(yaw=34,lean=18,mouth='grin',eye='happy',hR=(.50,-.34,.20),gR='palm',eR=(-.3,-.8,1),hL=(.20,-.66,.20),eL=(-.8,0,1),held=(turnf,2))],'22 26 24'),
 ('Tastes one',[fg(yaw=54,mouth='oh',eye='open',hR=(.58,-.20,.02),eR=(-.3,-1,.6),hL=ONEHIP['hR'],eL=ONEHIP['eR'],held=[(handfish,1,1.0),(puffs,10,0,3)]),
    fg(yaw=54,mouth='oh',eye='shut',hR=(.40,.00,-.20),eR=(-.3,-1,.5),hL=ONEHIP['hR'],eL=ONEHIP['eR'],held=(handfish,1,.55)),
    fg(yaw=62,mouth='grin',eye='happy',htilt=10,lean=-4,hpitch=8,hR=(.48,-.14,.20),eR=(-.3,-1,.6),hL=(.34,-.34,-.24),gL='palm',eL=(-.3,-.7,1),blush=1,held=(handfish,1,1.0,True))],'30 20 44'),
 ('Calls you over',[fg(yaw=62,mouth='shout',eye='open',hR=(.20,.70,.30),eR=(-.2,-.5,1),hL=(.46,.06,-.24),eL=(-.2,-.8,1),gL='open',held=(handfish,1,1.0)),
    fg(yaw=62,mouth='shout',eye='happy',htilt=8,hR=(.18,.60,.62),eR=(-.2,-.4,1),hL=(.46,.06,-.24),eL=(-.2,-.8,1),gL='open',lean=-4,held=(handfish,1,.9)),
    fg(yaw=58,mouth='laugh',eye='happy',hR=(.46,-.40,.34),eR=(-.3,-.6,1),hL=(.40,-.46,.30),gL='palm',eL=(-.3,-.7,1),held=(handfish,1,1.0))],'16 16 30')]+FEEL()
# ---------------------------------------------------------------- hull carver
def hull(F,x=34,chips=0,seed=1):
    S=F.S; g=S.grp()
    S.chain([G_(F,x-21,33,0),G_(F,x-15,26.5,0),G_(F,x,24.5,0),G_(F,x+15,26.5,0),G_(F,x+22,36,0)],[1.2,5.0,6.6,5.0,1.2],BOATW,1.4,g)
    S.chain([G_(F,x-21,33.4,0),G_(F,x-14,30.8,1.4),G_(F,x,30.6,1.8),G_(F,x+14,30.8,1.4),G_(F,x+22,36.4,0)],[.8,1.2,1.3,1.2,.8],FOAM,.2)
    S.chain([G_(F,x-19,27.5,3.6),G_(F,x-8,26,5.8),G_(F,x+8,26,5.8),G_(F,x+19,28.5,3.6)],[.6,.9,.9,.6],BOATD,.2)
    for dx in(-11,12):
        for k in(1,-1): S.cone(G_(F,x+dx+5*k,.5,6*k),G_(F,x+dx,20,0),1.5,1.4,BOATD)
        S.cone(G_(F,x+dx-4,9,3),G_(F,x+dx+4,9,-3),.9,.9,BOATD)
    r=np.random.default_rng(seed)
    for i in range(chips): S.box(G_(F,x-18+r.uniform(-7,9),1.0+r.uniform(0,1.5),r.uniform(-6,10)),frame(nrm(V(1,r.uniform(-.6,.6),r.uniform(-.6,.6))),V(0,1,.1)),(2.2,.6,1.2),.3,CHIP)
def flychips(F,x=22,y=36,n=6,seed=3):
    r=np.random.default_rng(seed)
    for i in range(n): F.S.box(G_(F,x+r.uniform(-9,9),y+r.uniform(-3,12),r.uniform(-2,9)),frame(nrm(V(1,r.uniform(-1,1),r.uniform(-1,1))),V(0,1,.1)),(1.7,.6,1.0),.3,CHIP)
def adze(F,d=(1,.0),h=1):
    w=F.w[h]; D=nrm(F.Rp@V(d[0],d[1],0)); e=w+D*11.0; F.S.cone(w-D*3.4,e,1.1,1.1,WOODL); P=nrm(np.cross(D,F.Rp@V(0,0,1))); R=frame(P,D); F.S.box(e+P*2.0,R,(3.8,1.3,2.0),.5,IRONH)
HC=CAST['hull_carver']; HC['stand']=dict(BEHIND,lean=6); HC['gait']=dict(step=.17,up=.07,sway=2,arm=.18,lean=10,bob=.8)
def hc(**k): return P_(REST,dict(yaw=30,lean=8),k)
def work(**k): return P_(hc(bob=-5,fR=(-.20,0,.2),fL=(.26,0,.2),kR=(1,-.6,.2),kL=(1,.5,.2)),k)
HC['rows']=[('Shapes the hull',[work(lean=-2,hpitch=-8,mouth='flat',eye='side',hR=(.30,.20,.12),eR=(-.4,-.8,1),hL=(.62,-.34,.04),eL=(-.3,-.8,1),gL='palm',held=[(hull,38,4),(adze,(-.3,1))]),
    work(lean=20,bob=-7,hpitch=-18,mouth='oh',eye='wince',hR=(.70,-.46,.06),eR=(-.3,-.7,1),hL=(.58,-.40,.10),eL=(-.3,-.8,1),gL='palm',held=[(hull,38,6),(adze,(1,-.55)),(flychips,26,35,6,3)]),
    work(lean=12,hpitch=-12,mouth='flat',eye='side',hR=(.52,-.30,.10),eR=(-.3,-.8,1),hL=(.62,-.34,.04),eL=(-.3,-.8,1),gL='palm',held=[(hull,38,7),(adze,(1,.1))])],'24 9 20'),
 ('Blows off the shavings',[work(lean=30,bob=-8,hpitch=-6,mouth='oh',eye='shut',hR=(.60,-.54,.16),gR='open',hL=(.56,-.56,.14),gL='open',eR=(-.4,-.3,1),eL=(-.4,-.3,1),held=[(hull,38,7),(flychips,24,34,4,8)]),
    work(lean=32,bob=-8,hpitch=-4,mouth='oh',eye='shut',puff=1,hR=(.60,-.54,.16),gR='open',hL=(.56,-.56,.14),gL='open',eR=(-.4,-.3,1),eL=(-.4,-.3,1),held=[(hull,38,7),(puffs,11,0,4),(flychips,34,37,9,5)]),
    work(lean=10,hpitch=-14,mouth='smile',eye='happy',hR=(.58,-.40,.14),gR='palm',hL=(.20,-.78,.16),eR=(-.4,-.3,1),held=(hull,38,7))],'14 22 30'),
 ('Sights along the keel',[work(yaw=20,lean=28,bob=-17,hpitch=14,eye='wince',mouth='flat',brow=2,htilt=8,hR=(.62,-.16,.04),gR='palm',hL=(.60,-.20,.14),gL='palm',eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(hull,36,7)),
    work(yaw=20,lean=30,bob=-18,hpitch=16,eye='wince',mouth='oh',brow=2,htilt=14,hR=(.62,-.16,.04),gR='palm',hL=(.36,.10,.34),gL='open',eR=(-.3,-.8,1),eL=(-.3,-.8,1),held=(hull,36,7)),
    hc(yaw=44,lean=0,hpitch=2,eye='happy',mouth='grin',hR=(.42,-.10,.16),gR='point',eR=(-.3,-1,.6),hL=(-.22,-.62,.04),eL=(-.8,0,1),held=(hull,40,7))],'36 36 34'),
 ('Pats the boat',[work(yaw=40,lean=6,hpitch=-6,mouth='smile',eye='open',hR=(.66,-.22,.10),gR='palm',eR=(-.3,-.8,1),hL=ONEHIP['hR'],eL=ONEHIP['eR'],held=(hull,34,7)),
    work(yaw=40,lean=12,hpitch=-12,mouth='grin',eye='happy',hR=(.68,-.50,.10),gR='palm',eR=(-.3,-.8,1),hL=ONEHIP['hR'],eL=ONEHIP['eR'],htilt=8,blush=1,held=(hull,34,7))],'18 22')]+FEEL()
# ---------------------------------------------------------------- tide child
def row_(F,n=5,x=17,pick=None):
    for i in range(n):
        if i==pick: continue
        CI.shell(F.S,G_(F,x+5.0*(i%2),2.6,-11+5.6*i),1.0,(SHELLP,FOAM,CORALL)[i%3],(CORAL,LAGO,FOAM)[i%3])
def crabat(F,x,k=1.0,claws=(1.2,1.2),y=1.5): CI.crab(F,G_(F,x,y,5),k,claws)
def bigconch(F,h=None): CI.conch(F,F.P(-2,-2.5,8.2),F.Rh@V(.55,.45,.7),.95)
TC=CAST['tide_child']; TC['stand']=dict(BEHIND); TC['gait']=dict(step=.30,up=.20,sway=5,arm=.46,bob=1.6)
def tc(**k): return P_(REST,dict(yaw=50),k)
def sitc(**k): return sitm(**dict(dict(yaw=36,bob=-12,lean=14,hpitch=-16),**k))
TC['rows']=[('Counts her finds',[sitc(mouth='oh',eye='side',hR=(.66,-.66,.20),gR='point',eR=(-.3,-.6,1),hL=(.20,-.72,.20),eL=(-.7,0,1),held=(row_,5,19)),
    sitc(mouth='flat',eye='side',htilt=8,hR=(.74,-.64,-.14),gR='point',eR=(-.3,-.6,1),hL=(.20,-.72,.20),eL=(-.7,0,1),held=(row_,5,19)),
    sitc(mouth='laugh',eye='happy',hpitch=6,lean=4,hR=(.34,.26,.18),gR='palm',eR=(-.3,-.8,1),hL=(.32,-.40,.16),gL='palm',eL=(-.3,-.6,1),held=[(row_,5,19,2),(shell_,1,1.5)])],'22 22 38'),
 ('Runs from a crab',[tc(yaw=20,lean=18,bob=-6,hpitch=-22,mouth='flat',eye='side',hR=(.40,-.56,.14),gR='point',eR=(-.3,-.6,1),hL=(.04,-.82,.2),fR=(-.10,0,.2),fL=(.18,0,.2),held=(crabat,40,.95,(.3,.3))),
    tc(yaw=20,lean=-10,bob=3,hpitch=-14,mouth='shout',eye='wide',brow=2,hR=(.30,.30,.56),hL=(-.20,.20,.56),gR='open',gL='open',eR=(-.5,-.3,1),eL=(-.5,-.3,1),fR=(.34,.34,.18),fL=(-.20,.18,.18),dx=-8,held=(crabat,30,.95,(1.2,1.2))),
    tc(yaw=20,lean=-14,bob=1,hpitch=-18,mouth='laugh',eye='happy',hR=(.14,.44,.52),hL=(-.30,.10,.52),gR='open',gL='open',eR=(-.5,-.3,1),eL=(-.5,-.3,1),fR=(-.38,.06,.16),fL=(.14,.30,.16),dx=-14,held=(crabat,24,1.05,(1.2,.4)))],'40 12 30'),
 ('Listens to the shell',[tc(yaw=62,hR=(.40,-.28,.12),hL=(.40,-.28,.02),gR='palm',gL='palm',eR=(-.3,-1,.6),eL=(-.3,-1,.6),eye='open',mouth='oh',htilt=4,held=(lambda F:CI.conch(F,F.w[-1]+V(0,3,0),F.Rp@V(.2,.45,.9),.9),)),
    tc(yaw=62,hR=(.02,.14,.42),hL=(.20,.04,-.18),eR=(-.3,-.7,1),eL=(-.3,-.8,1),eye='shut',mouth='smile',htilt=14,held=(bigconch,)),
    tc(yaw=62,hR=(.02,.14,.42),hL=(.20,.04,-.18),eR=(-.3,-.7,1),eL=(-.3,-.8,1),eye='wide',mouth='oh',brow=2,htilt=14,bob=1.0,held=(bigconch,))],'26 50 30'),
 ('Splashes',[tc(yaw=56,bob=-6,lean=12,mouth='grin',eye='happy',hR=(-.20,-.60,.34),hL=(-.20,-.60,.34),eR=(-.8,0,1),eL=(-.8,0,1),held=(pond_,2,17)),
    tc(yaw=56,bob=10,lean=-6,air=1,mouth='laugh',eye='happy',hR=(.14,.60,.62),hL=(.14,.60,.62),gR='open',gL='open',eR=(-.3,-.4,1),eL=(-.3,-.4,1),fR=(.10,.46,.3),fL=(-.10,.40,.3),held=(pond_,2,17)),
    tc(yaw=56,bob=-7,lean=10,mouth='laugh',eye='happy',hR=(.10,-.10,.72),hL=(.10,-.10,.72),gR='open',gL='open',eR=(-.3,-.6,1),eL=(-.3,-.6,1),fR=(.02,0,.30),fL=(.02,0,.30),held=[(pond_,2,17),(splashes,2,4,14,4)])],'12 16 30')]+FEEL()
if __name__=='__main__':
    import sheetf; [sheetf.make('isle_rows',[n]) for n in (sys.argv[1].split(',') if len(sys.argv)>1 else CAST)]
