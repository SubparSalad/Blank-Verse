from north import *
from cast3 import sitm
# ---------------------------------------------------------------- props of the north
def emberpot(F,h=1,sw=0,glow=1):
    """live coals carried on a chain from house to house"""
    w=F.w[h]; S=F.S; c=w+V(0,-11.5,0)+F.Rp@V(sw,0,0); S.chain([w,(w+c)/2+V(0,1.5,0),c+V(0,5.2,0)],[.6]*3,IRON,.1); S.chain([c+F.Rp@V(0,2.0,-3.8),c+V(0,5.4,0),c+F.Rp@V(0,2.0,3.8)],[.6]*3,IRON,.2)
    S.ell(c,F.Rp,(4.6,4.0,4.6),IRON); oval(F,c+V(0,2.2,0),F.Rp,4.0,4.0,.9,IRON); S.ell(c+V(0,2.4,0),F.Rp,(3.9,1.9,3.9),EMB); S.ell(c+V(0,3.6,0),F.Rp,(2.2,1.3,2.2),FIREC)
    for a in(.5,2.2,3.7,5.3): S.ell(c+V(math.cos(a)*4.1,-.4,math.sin(a)*4.1),F.Rp,(1.1,1.2,1.1),FIREC)
def stove(F,x=24,door=1,puff=0):
    """the common stove: a fat iron drum with a hot door"""
    S=F.S; o=G_(F,x,0,0); f=-F.Rp@V(1,0,0); drum(S,o+V(0,4,0),F.Rp,24,10.6,11.4,IRON,3); S.ell(o+V(0,28,0),F.Rp,(11.6,4.4,11.6),IRON); drum(S,o+V(0,30,0)+F.Rp@V(3,0,0),F.Rp,34,3.2,3.0,SMOKED,3); [oval(F,o+V(0,y,0),F.Rp,11.0,11.0,1.0,SMOKED) for y in(6,26)]
    for a in(.8,2.4,4.0,5.5): S.cone(o+V(math.cos(a)*8,5,math.sin(a)*8),o+V(math.cos(a)*9.5,.8,math.sin(a)*9.5),1.7,1.4,IRON)
    q=o+F.Rp@V(-4.0,0,9.6)+V(0,14.5,0); R=frame(nrm(F.Rp@V(-.38,0,.92)),V(0,1,0)); S.box(q,R,(2.0,5.4,5.4),1.0,SMOKED); S.box(q+R@V(1.7,0,0),R,(.7,4.0,4.0),.5,FIREC if door else IRON)
    if puff: [S.ell(o+V(-2*i,66+4*i,0)+F.Rp@V(3,0,0),F.Rp,V(1,1,1)*(2.4+i),SMOKE) for i in range(2)]
def pokes(F,h=1): w=F.w[h]; D=nrm(F.Rp@V(1,-.36,.18)); S=F.S; S.cone(w-D*4,w+D*13,.8,.75,IRON); S.ring(w-D*5.4,frame(D,V(0,1,0)),1.7,.6,IRON); S.ell(w+D*13,F.Rp,(1.5,1.5,1.5),FIREC)
def hotstone(F):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.6,1.0,0); F.S.ell(c,F.Rp,(3.8,2.9,4.6),FELT); F.S.cone(c+V(0,-2.8,0),c+V(0,2.9,0),.8,.8,EMB); F.S.ell(c+V(0,2.6,0),F.Rp,(1.7,1.0,1.9),FIREC)
def hull(F,x=30,y=13,ribs=1,seam=0):
    """an ice boat on its runners, side on"""
    S=F.S; o=G_(F,x,y,0); X,Y=F.Rp[:,0],V(0,1,0); R=frame(X,Y); W2=6.0
    S.plate(o,R,[(-19,7),(-15,-3),(-9,-6),(12,-6),(19,0),(25,9.5),(19,7.4),(6,6.2),(-8,6.0)],W2,.8,WOODL)
    Z=F.Rp[:,2]
    for h_ in(2.6,-1.4): S.cone(o+X*(-15.5-h_*.4)+Y*h_+Z*(W2+.7),o+X*(18+h_*1.0)+Y*h_+Z*(W2+.7),.5,.5,WOOD)
    S.chain([o+X*-19+Y*7.4+Z*W2,o+X*-6+Y*6.4+Z*W2,o+X*8+Y*6.8+Z*W2,o+X*25+Y*10+Z*W2*.4],[1.0]*4,DEEPB,.2)
    for a in(-9,10): S.cone(o+X*a+Y*-6+Z*5,o+X*a+Y*-11.0+Z*7,1.1,1.1,WOOD)
    S.chain([o+X*-18+Y*-11.8+Z*7,o+X*17+Y*-11.8+Z*7,o+X*23+Y*-8.0+Z*7],[1.1,1.1,.9],STEEL,.3)
    if y>16:
        for a in(-11,11):
            S.box(o+X*a+Y*-14.2+Z*2,R,(4.6,1.2,7.5),.4,WOODL)
            for k in(1,-1): S.cone(o+X*(a+2.5*k)+Y*-15+Z*6,o+X*(a+5.0*k)+Y*(1-y)+Z*8,1.2,1.1,WOODL)
    if seam: S.cone(o+X*-14.5+Y*.6+Z*(W2+.9),o+X*(-14.5+30*seam)+Y*.6+Z*(W2+.9),.75,.75,CREAM)
def mallet(F,h=1,d=(.5,1,0)): w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*3,w+D*8,1.0,1.0,WOODL); R=frame(nrm(np.cross(D,F.Rp@V(0,0,1))),D); t=w+D*9.6; S.box(t,R,(4.6,2.6,2.6),.8,WOOD); [S.box(t+R[:,0]*3.6*k,R,(.6,2.9,2.9),.3,BRASS) for k in(1,-1)]
def chisel(F,h=-1): w=F.w[h]; D=nrm(F.Rp@V(.8,-.7,.2)); S=F.S; S.cone(w-D*2.6,w+D*2.0,1.1,1.0,WOODL); S.cone(w+D*2,w+D*6,.8,.6,STEEL)
def plank(F,sw=0): c=F.C(0,F.b.tl+5.6,F.b.sw*.95); D=nrm(F.Rp@V(1,.05+sw,0)); R=frame(D,V(0,1,0)); F.S.box(c,R,(31,1.3,3.6),.5,WOODL); [F.S.cone(c+D*a+R[:,2]*3.8-R[:,1]*.2,c+D*(a+9)+R[:,2]*3.8-R[:,1]*.2,.4,.4,WOOD) for a in(-26,-9,8)]
def netting(F,big=0,t=0):
    """a grey net grows from the needle into her lap and over her knees"""
    S=F.S; L=F.w[-1]; R=F.w[1]; m=(L+R)/2+F.Rp@V(1,0,0); g=lambda i,j:m+F.Rp@V(1.0+2.6*j*.7,-2.2-3.0*j,(-1+2*i/6)*(5.4+1.0*j+big))+V(0,.7*math.sin(i*1.9+j),0)
    n=4+big
    for j in range(n):
        for i in range(7):
            a=g(i,j)
            if i<6: line(F,a,g(i+1,j+(1 if (i+j)%2 else 0)),.42,FELT)
            if j and i<6: line(F,g(i+((i+j)%2),j),g(i+1-((i+j)%2),j+1),.42,FELT)
    for i in(0,3,6): S.ell(g(i,n),F.Rp,(1.4,1.2,1.4),MADD)
    d=nrm(F.Rp@V(.5,.35,-.8 if t else -.4)); S.cone(R-d*3,R+d*8,1.0,.45,WOODL)
def sledge(F,x=-27,z=0,rope=1,d=(1,0,0),y=0):
    S=F.S; o=G_(F,x,y,z); X=nrm(F.Rp@A(*d)); Z=np.cross(X,V(0,1,0)); R=frame(X,V(0,1,0))
    for k in(1,-1): S.chain([o+X*-11+V(0,1.1,0)+Z*5*k,o+X*8+V(0,1.1,0)+Z*5*k,o+X*13+V(0,4.0,0)+Z*5*k,o+X*12+V(0,7.5,0)+Z*5*k],[1.0,1.0,1.0,.8],MADD,.3); [S.cone(o+X*a+V(0,1.4,0)+Z*5*k,o+X*a+V(0,5.4,0)+Z*4.6*k,.8,.8,WOOD) for a in(-7,4)]
    for q in(-1,0,1): S.box(o+V(0,6.2,0)+Z*3.6*q+X*-1.5,R,(10.5,.8,1.5),.4,WOODL)
    if rope: e=o+X*12+V(0,7.5,0); w=F.w[1]; S.chain([e+Z*5,w,e-Z*5],[.5]*3,CRUST,.1)
def snowball(F,h=1,r=2.8): F.S.ell(F.w[h]+V(0,1.8,0)+F.Rp@V(.8,0,0),F.Rp,V(1,1,1)*r,SNOWC)
# ================================================================ rows
SK=CAST['stove_keeper']; pot_=dict(hR=(.42,-.40,.26),eR=(-.6,-.6,.8),held=(emberpot,1)); SK['stand']=dict(FOLDED); SK['gait']=dict(step=.22,up=.09,sway=5,arm=.22,bob=1.0); SK['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
SK['rows']=[('Carries the embers',[P_(p,dict(hR=(.42,-.40,.26),eR=(-.6,-.6,.8),held=(emberpot,1,s))) for p,s in zip(walk(20,SK),(-1.6,0,1.6,0))],'9 9 9 9'),
 ('Stokes the stove',[P_(yaw=30,lean=16,bob=-3,hR=(.62,-.40,.16),eR=(-.6,-.3,.9),hL=(.36,-.56,.10),eL=(-.5,-.3,1),fR=(-.12,0,.18),fL=(.16,0,.18),held=[(stove,30),(pokes,1)]),P_(yaw=30,lean=22,bob=-4,hR=(.78,-.30,.10),eR=(-.6,-.3,.9),hL=(.36,-.56,.10),eL=(-.5,-.3,1),fR=(-.12,0,.18),fL=(.16,0,.18),held=[(stove,30,1,1),(pokes,1)])],'12 12'),
 ('Warms her hands',[P_(yaw=30,hpitch=4,eye='shut',mouth='smile',hR=(.72,-.18,.20),hL=(.72,-.18,.20),eR=(-.4,-1,.5),eL=(-.4,-1,.5),gR='open',gL='open',held=(stove,32)),P_(yaw=30,hpitch=4,eye='shut',mouth='smile',bob=-.6,hR=(.70,-.24,.06),hL=(.70,-.22,.06),eR=(-.4,-1,.6),eL=(-.4,-1,.6),gR='open',gL='open',held=(stove,32,1,1))],'30 30'),
 ('Hands you a hot stone',[P_(REST,yaw=62,mouth='smile',hR=(.40,-.52,-.06),hL=(.40,-.52,-.06),eR=(-.5,-.4,1),eL=(-.5,-.4,1),gR='palm',gL='palm',held=(hotstone,)),P_(REST,yaw=62,lean=8,mouth='talk',brow=2,hR=(.70,-.34,-.02),hL=(.70,-.34,-.02),eR=(-.5,-.6,1),eL=(-.5,-.6,1),gR='palm',gL='palm',held=(hotstone,))],'16 40')]+FEEL()+[('Stern',[P_(REST,HIPS,yaw=60,eye='glare',brow=3,mouth='flat')],'50')]
IB=CAST['ice_boat_builder']; IB['stand']=dict(ONEHIP); IB['gait']=dict(step=.26,up=.11,sway=3,bob=1.3,arm=.30,out=.16); IB['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
hit=lambda u,s,**k:P_(dict(yaw=28,lean=20,hpitch=-10,bob=-4,fR=(-.16,0,.2),fL=(.18,0,.2),hL=(.62,-.66,.02),eL=(-.4,-.4,1),hR=(.20,.16,.46) if u else (.46,-.36,.10),eR=(-.5,-.3,1),held=[(hull,37,32,1,s),(chisel,-1),(mallet,1,(-.5,1,.1) if u else (.95,.25,-.05))]),k)
IB['rows']=[('Caulks a seam',[hit(1,.3),hit(0,.45,brow=-1),hit(1,.6),hit(0,.8,brow=-1)],'9 6 9 6'),
 ('Carries a plank',[P_(p,hR=(.16,.44,.30),eR=(.3,-.4,1),htilt=-6,held=(plank,s)) for p,s in zip(walk(24,IB),(.02,0,-.02,0))],'9 9 9 9'),
 ('Beats himself warm',[P_(yaw=70,lean=-3,hR=(.10,-.10,.90),hL=(.10,-.10,.90),eR=(-.4,-.2,1),eL=(-.4,-.2,1),mouth='oh',held=(breath,2)),P_(yaw=70,lean=5,eye='shut',mouth='flat',hR=(.42,-.22,-.52),hL=(.44,-.36,-.48),eR=(.1,-.2,1),eL=(.1,-.4,1))],'8 8'),
 ('Points out to the ice',[P_(yaw=36,hyaw=6,mouth='talk',brow=2,hL=(.90,.16,.10),eL=(-.3,-1,.4),gL='point',hR=HIPS['hR'],eR=HIPS['eR'],held=(breath,2)),P_(yaw=36,hyaw=34,mouth='grin',hL=(.90,.16,.10),eL=(-.3,-1,.4),gL='point',hR=HIPS['hR'],eR=HIPS['eR'])],'30 30')]+FEEL()+[('Proud',smile(hR=CROSSED['hR'],eR=CROSSED['eR'],hL=CROSSED['hL'],eL=CROSSED['eL']),'60')]
NK=CAST['net_knitter']; NK['stand']=dict(FOLDED); NK['gait']=dict(step=.24,up=.09,sway=7,lean=6,arm=.18,bob=.9)
kn_=lambda a,**k:sitm(**P_(dict(yaw=56,lean=6,hpitch=-14,hR=(.50,-.34+.10*a,.02-.10*a),hL=(.50,-.36,.04),eR=(-.5,-.5,1),eL=(-.5,-.5,1),held=[(netting,0,a),(block,)]),k))
NK['rows']=[('Knits a net',[kn_(0),kn_(1),kn_(0,mouth='smile'),kn_(1)],'12 12 12 12'),
 ('Looks up',[kn_(0,hpitch=6,hyaw=10,brow=2,mouth='flat'),kn_(0,hpitch=4,hyaw=10,mouth='talk')],'20 14'),
 ('Nods off',[kn_(0,hpitch=-22,eye='shut',lean=12),kn_(0,hpitch=-28,eye='shut',lean=14,mouth='oh',bob=-15.5)],'50 50'),
 ('Hot tea',[sitm(yaw=60,hpitch=-6,eye='shut',mouth='oh',hR=(.46,-.14,-.12),hL=(.46,-.16,-.14),eR=(-.4,-.9,1),eL=(-.4,-.9,1),held=[(lambda F:mug(F,1,ICE),),(block,)]),sitm(yaw=60,hpitch=4,eye='happy',mouth='smile',hR=(.46,-.34,-.12),hL=(.46,-.36,-.14),eR=(-.4,-.7,1),eL=(-.4,-.7,1),held=[(lambda F:mug(F,1,ICE),),(block,)])],'24 40')]+FEEL()
SC_=CAST['sledge_child']; SC_['stand']=dict(hR=(.10,-.70,.52),hL=(.10,-.70,.52),eR=(-.6,0,1),eL=(-.6,0,1),fR=(.02,0,.24),fL=(0,0,.24)); SC_['gait']=dict(step=.30,up=.17,bob=1.4,arm=.30,sway=6,out=.22)
SC_['rows']=[('Pulls the sledge',[P_(p,lean=12,hR=(-.20,-.60,.10),eR=(-.8,0,.6),hL=(-.10,-.70,.10),mouth=m,held=(sledge,-24,0)) for p,m in zip(walk(16,SC_),('flat','flat','oh','flat'))],'8 8 8 8'),
 ('Down is fast',[sitm(yaw=16,bob=-12.2,lean=-10,mouth='laugh',eye='happy',fR=(.95,.16,.16),fL=(.95,.16,.16),pR=30,pL=30,hR=(.50,-.46,.24),hL=(.46,.62,.40),eR=(-.4,-.4,1),eL=(-.2,-.5,1),wind=(-6,2,0),held=(sledge,1,0,0)),sitm(yaw=16,bob=-9.6,lean=-16,mouth='shout',eye='wide',fR=(.95,.30,.18),fL=(.95,.30,.18),pR=36,pL=36,hR=(.50,-.40,.24),hL=(.30,.80,.44),eR=(-.4,-.4,1),eL=(-.2,-.5,1),wind=(-8,3,0),held=(sledge,1,0,0,(1,.10,0),2.4))],'6 6'),
 ('Makes a snowball',[P_(yaw=54,bob=-9,lean=18,hpitch=-6,mouth='smile',fR=(-.30,.0,.14),fL=(.26,0,.18),kR=(1,-.6,.2),kL=(1,.5,.2),hR=(.62,-.56,-.12),hL=(.62,-.56,-.12),eR=(-.4,-.2,1),eL=(-.4,-.2,1),held=(snowball,1,2.4)),P_(yaw=54,eye='happy',mouth='grin',hR=(.56,-.20,.02),eR=(-.4,-1,.6),gR='palm',hL=(.10,-.70,.52),eL=(-.6,0,1),held=(snowball,1,3.4))],'20 30'),
 ('Run',RUN(14),'6 6 6 6'),('Shivers',[P_(REST,yaw=68,lean=5,hpitch=-6,eye='wince',mouth='wobble',dx=x,hR=(.42,-.30,-.50),hL=(.44,-.42,-.46),eR=(.1,-.3,1),eL=(.1,-.5,1),held=(breath,2)) for x in(-.6,.6)],'4 4')]+FEEL()
if __name__=='__main__':
    import sheetf; [sheetf.make('north_rows',[n]) for n in (sys.argv[1].split(',') if len(sys.argv)>1 else CAST)]
