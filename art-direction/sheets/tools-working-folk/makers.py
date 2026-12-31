"""Working folk, one: people who make things. Carpenter, mason, potter, tailor, glassblower, clockmender."""
import sys; sys.path[:0]=['scratch/w/wf','scratch/w/folk']
from cast4 import *
CAST={}
CLAYM=Mat('3f3231 685551 917b72 b8a397 d9c9ba',bias=.05); STONE=Mat('3b3a42 5f5d63 86827f aaa59b cbc5b6 e6e1d0',bias=.02); DUST=Mat('8f877c b7ae9f d4ccba ebe4d2 faf5e6',bias=.1)
WET=Mat('45322f 6f5650 987c72 bf a698'.replace('bf a698','bfa698')+' e6d6c8',gloss=.3,bias=.02); GLOW=Mat('a83410 e0641a ff9a2c ffc850 fff0a8',bias=.16); PALEW=Mat('8a6238 b98a52 dcb277 efd09a fbe9c0',bias=.08)
def onbody(F,x,y,z): return F.C(x,y,z)
def dungs(col,bib=5.4,top=17,st=4.4): return [(front(bib,-9,top),col),(lambda x,y,z:(np.abs(np.abs(z)-st)<1.0)&(y>top-1),col),(lambda x,y,z:(x<=0)&(y<8),col)]
def stool(F,H=16,x=-1,r=7.4): 
    S=F.S; c=G_(F,x,H,0); S.ell(c,F.Rp,(r,1.5,r),WOODL)
    for i in range(3): a=i*2.094+.5; S.cone(c+F.Rp@V(math.cos(a)*r*.6,-.6,math.sin(a)*r*.6),G_(F,x+math.cos(a)*r*.95,.8,math.sin(a)*r*.95),1.3,1.0,WOOD)
def sskirt(m,L=.80,**k):
    def go(F): b=F.b; y=F.yw*.75; q=L if not F.p.get('sit') else min(L,(F.o[1]+y-1.6)/(b.hip+y)*1.04); skirt(m,L=q,**k)(F)
    return go
def sapron(m,L=.62,**k):
    def go(F): b=F.b; y=F.yw*.85; q=L if not F.p.get('sit') else min(L,(F.o[1]+y-5)/(b.hip+y)); apron(m,L=q,**k)(F)
    return go
sitk=lambda **k:P_(dict(yaw=42,bob=-15,sit=1,open=4,fR=(.46,0,.24),fL=(.40,0,.24),kR=(.6,1,.35),kL=(.6,1,.35)),k)
def bits(F,c,n,r,m,seed=1,s=1.0,up=0,vis=1):
    q=np.random.default_rng(abs(seed))
    for i in range(n): a=q.uniform(0,6.28); d=q.uniform(.45,1)*r; F.S.ell(c+F.Rp@V(math.cos(a)*d,0,math.sin(a)*d*.7)+V(0,q.uniform(-.3,1)*r*.6+up,0),F.Rp,V(1,1,1)*s*q.uniform(.6,1.15),m)
def tool(F,h,d,L,m=WOODL,r=1.0,back=4): w=F.w[h]; D=nrm(F.Rp@A(*d)); F.S.cone(w-D*back,w+D*L,r,r*.92,m); return w+D*L,D
def put(F,h,off): return F.w[h]+F.Rp@V(*off)
# ================================================================ CARPENTER: tall, broad-shouldered woman; yellow shirt, teal dungarees, belt of tools, a plank longer than she is
SAWD=M('dca437'); TEAL=M('33706d'); TEALD=M('214c4c'); PLANK=PALEW
def grain(l,loc,n,info): return l+.08*np.sin(loc[:,1]*4.2+np.sin(loc[:,0]*.25)*1.6)
PLK=Mat('7a4f28 a97a42 d0a263 e8c68c f8e4b8',bias=.06,pat=grain)
def ham(F,q,D,L=9,m=IRON): R=frame(D,F.Rp@V(0,0,1)); S=F.S; S.cone(q,q+D*L,.95,1.0,WOODL); t=q+D*(L+1.2); X=nrm(np.cross(D,F.Rp@V(0,0,1))); S.box(t,frame(X,D),(3.6,1.5,1.5),.5,m); S.cone(t+X*3.0,t+X*4.4,1.8,1.8,m)
def toolbelt(F):
    b=F.b; belt(LEA,4.0,1.4,buckle=BRASS)(F); pouch(LEA,1,.6,.35,1.25)(F); S=F.S; z=b.pz+1.8
    q=F.W(.5,1.5,-z); S.ring(q,frame(F.Rp@V(1,0,0),F.Rp@V(0,0,1)),1.6,.6,LEAD); S.cone(q+V(0,2.6,0),q-V(0,8.6,0)+F.Rp@V(-1.0,0,-.6),.95,.95,WOODL); S.box(q+V(0,3.6,0),F.Rp,(3.4,1.5,1.4),.5,STEEL)
    q=F.W(b.be[0]*.35,3.6,z+.6); S.cone(q,q+V(0,5.0,0)+F.Rp@V(.6,0,.5),.9,.9,WOODL); S.cone(q+F.Rp@V(-2.2,0,0),q+V(0,4.2,0)+F.Rp@V(-2.6,0,.4),.7,.7,GOLD)
def earpencil(F): S=F.S; S.cone(F.P(-3.6,2.8,6.8),F.P(5.4,1.2,7.2),.75*F.b.hs,.7*F.b.hs,GOLD); S.cone(F.P(5.4,1.2,7.2),F.P(6.8,.95,7.2),.6,.25,LEAD)
CAST['carpenter']=person('Carpenter','woman','deep',h_curly(1.9,seed=11,vol=.90),'1d1416',title='measure twice, grumble once',trunk=T_(SAWD,*dungs(TEAL,5.2,16.5,4.2),(lambda x,y,z:(x>0)&(np.abs(z)<2.4)&(y>10)&(y<14.6)&~((np.abs(z)<1.7)&(y>10.7)&(y<14)),TEALD),(vneck(21.5,5,.7),M(SKINS['deep']))),seat=TEAL,colour=(36,98,94),bodyx=dict(hip=38.5,tl=21.5,sw=8.6,ua=12.2,fa=11.8,limb=1.0,hand=1.08,boot=1.04,ch=(5.4,7.4,7.8),be=(5.0,7,6.4),pz=7.4),
  legs=dict(m=TEAL,baggy=1,tuck=1,shoe='boot',boot=LEA,kneewrap=None,guard=LEA),arms=dict(kind='rolled',m=SAWD,cuff=M('f0c468')),hat=headband(M('c4552f'),w=1.7,bow=1),face=dict(nose='broad',jaw=1.0,eye=(66,42,28),lash=1,earring=BRASS),
  extras=[toolbelt,earpencil])
CA=CAST['carpenter']; CA['stand']=dict(ONEHIP); CA['gait']=dict(step=.27,up=.12,sway=2,arm=.32,lean=3); CA['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def shplank(F,L=40): 
    S=F.S; c=F.C(1.0,F.b.tl+6.2,F.b.sw+1.6); R=F.Rp@rz(-3); S.box(c+R@V(3,0,0),R,(L,1.5,4.6),.35,PLK); S.box(c+R@V(6,3.0,.6),R,(L-9,1.3,3.8),.35,PALEW)
shp=dict(hR=(.42,.30,.10),eR=(.25,-1,.45),held=(shplank,))
def bench(F,sx=0,cut=0,saw=1,x=23,H=27):
    """two trestles, a board across them, a saw going through it"""
    S=F.S
    for z in(-11,11):
        S.box(G_(F,x,H-2.6,z),F.Rp,(7.5,1.5,1.4),.4,WOOD)
        for a in(1,-1): S.cone(G_(F,x+5.4*a,H-3,z),G_(F,x+8.4*a,1,z+1.4*np.sign(z)),1.3,1.1,WOOD)
    S.box(G_(F,x,H,0),F.Rp,(6.4,1.5,19),.4,PLK); S.box(G_(F,x+.5,H+.9,5.0),F.Rp,(6.3,.9,.45),.1,LEAD)
    if saw:
        w=F.w[1]; e=G_(F,x-2.5,H+1.0,5.0); D=nrm(e-w); q=nrm(np.cross(D,F.Rp@V(0,0,1))); R=frame(D,-q if q[1]<0 else q); S.plate(w+D*3,R,[(0,-3.4),(0,2.6),(27,1.4),(28,-1.2)],.45,.2,STEEL); S.box(w+D*1.0,R,(2.6,3.2,1.2),.8,WOOD)
        bits(F,G_(F,x+3,7,6),5,4.5,PALEW,3,.9)
        for i in range(6): S.ell(G_(F,x+2+(i%3)*3.4,1.0,2+(i//3)*4.4),F.Rp,(2.2,.8,2.0),PALEW)
sw_=lambda x,y,cut,**k:P_(dict(yaw=40,lean=20,hpitch=-12,bob=-1.5,fR=(-.18,0,.24),fL=(.16,0,.18),hR=(x,y,.02),eR=(-.9,.3,.5),hL=(.60,-.84,.0),eL=(-.4,-.2,1),gL='open',held=(bench,(x-.52)*22,cut)),k)
def plane(F,t=0,curl=1,x=21,H=27):
    bench(F,saw=0); S=F.S; c=(F.w[1]+F.w[-1])/2; c[1]=H+3.0; R=F.Rp@ry(0); S.box(c,R,(6.4,1.7,2.3),.5,WOOD); S.box(c+R@V(.4,1.8,0),R@rz(30),(.6,2.6,1.4),.2,STEEL); 
    if curl: S.chain([c+R@V(1.5,2.6,0),c+R@V(4,6.2,.6),c+R@V(1.2,8.8,1.4),c+R@V(-1.2,6.6,2.0),c+R@V(1.0,5.0,2.6)][:2+curl],[1.0]*(2+curl),PALEW,.4)
    for i in range(4): S.ring(G_(F,x-9+i*5,1.8,-6+5*(i%3)),frame(V(1,0,.3),V(0,1,0)),1.9,.65,PALEW)
def rule(F,open_=1):
    a,b=F.w[1],F.w[-1]; d=nrm(b-a); S=F.S; q=frame(d,V(0,1,0)); L=np.linalg.norm(b-a)/2+5; S.box((a+b)/2+V(0,2.4,0),q,(L,1.5,.5),.2,GOLD); [S.box((a+b)/2+V(0,1.9,0)+d*(i*3.0-L+2)+nrm(VIEWI@V(0,0,1))*.4,q,(.35,.8+.4*(i%2),.5),.1,LEAD) for i in range(int(L*2/3))]
def sighted(F): S=F.S; D=nrm(F.Rp@V(1,-.10,.03)); q=F.P(8.0,-.2,2.8); S.box(q+D*30,frame(D,V(0,1,0)),(30,1.3,3.0),.3,PLK)
CA['rows']=[('Carries planks',carry(CA,shp,20),'9 9 9 9'),('Saws',[sw_(.18,-.42,0,brow=-1),sw_(.32,-.58,1,brow=-1),sw_(.46,-.74,2,lean=27,brow=-1),sw_(.32,-.58,3)],'8 6 10 6'),
 ('Planes a board',[P_(dict(yaw=40,lean=10,hpitch=-10,hR=(.44,-.62,-.06),hL=(.56,-.60,-.10),eR=(-.8,.2,.8),eL=(-.8,.2,.8),fR=(-.14,0,.22),fL=(.14,0,.18),held=(plane,0,1))),P_(dict(yaw=40,lean=24,hpitch=-12,bob=-2,hR=(.72,-.62,-.06),hL=(.84,-.58,-.10),eR=(-.6,-.1,1),eL=(-.6,-.1,1),fR=(-.18,0,.22),fL=(.20,0,.18),mouth='smile',held=(plane,1,3)))],'14 16'),
 ('Sights along the wood',[P_(yaw=24,lean=2,hpitch=0,eye='wince',brow=-1,mouth='flat',hR=(.70,.12,-.02),hL=(.92,.08,-.16),eR=(-.1,-1,.6),eL=(-.1,-1,.6),gR='palm',gL='palm',held=(sighted,))],'60'),
 ('Measures twice',[P_(yaw=64,hpitch=-8,eye='open',mouth='flat',hR=(.56,-.34,.30),hL=(.56,-.34,.30),eR=(-.4,-.8,.8),eL=(-.4,-.8,.8),held=(rule,)),P_(yaw=64,hpitch=2,htilt=8,eye='side',brow=2,mouth='smirk',hR=(.56,-.30,.12),hL=(.56,-.30,.12),eR=(-.4,-.8,.9),eL=(-.4,-.8,.9),held=(rule,))],'40 40'),
 ('Good and square',[P_(ONEHIP,yaw=62,lean=-3,hpitch=5,eye='happy',mouth='grin',hL=(.50,.02,.22),eL=(-.2,-1,.6),gL='fist')],'50')]+FEEL()
# ================================================================ MASON: a wall of a man under a folded paper hat; slate apron, red neckerchief, dust to the elbows
SLT=M('56647a'); SLTD=M('384459'); MOUST=M('8b7f78'); LINEN=M('c8bda2')
def paperhat(m):
    def go(F):
        S=F.S; h=F.b.hs; R=F.Rh@rz(-5); c=F.P(-.9,8.0,0); S.box(c,R,V(7.0,3.4,6.8)*h,.7,m); S.box(F.P(-.8,5.7,0),R,V(7.5,1.3,7.3)*h,.4,DUST)
        S.tri(c+R@V(7.2,-1.5,-5)*h,c+R@V(7.2,-1.5,5)*h,c+R@V(7.2,2.8,0)*h,.4,DUST,.1)
    return go
def halfapron(m,L=.46,tie=None): return apron(m,L=L,w=58,flare=3.0,tie=tie or LEAD,depth=.03)
CAST['mason']=person('Mason','big','rosy',h_fringe(L=3.8),'7d7069',title='this wall will be here when you’re not',trunk=T_(LINEN,(lambda x,y,z:patch(z/16+.5,y/26,.62,.45,.12,.10),DUST),(vneck(24,6,.7),M(SKINS['rosy']))),seat=M('5b5148'),colour=(70,84,108),hairm=MOUST,bodyx=dict(hunch=2,hip=36,tl=24.5,be=(7.8,8.4,9.4),pz=8.6),
  legs=dict(m=M('6e6255'),baggy=1,tuck=1,shoe='boot',boot=M('75593c'),strap=LEAD),arms=dict(kind='rolled',m=LINEN,cuff=M('e4dac0'),wrap=None),beard=moustache(1.25,1.3),hat=paperhat(CREAM),face=dict(nose='bulb',jaw=1.10,fat=.35,thick=1,eye=(74,84,92),ear=1.15),
  extras=[halfapron(C_(SLT,(lambda u,w:patch(u,w,.34,.40,.16,.13),M('8a93a0')),(lambda u,w:patch(u,w,.68,.66,.14,.10,2),DUST),(lambda u,w:w>.92,SLTD)),.50),scarf(RED,1,6),lambda F:(F.S.cone(F.W(2.6,3.6,-F.b.pz-1.4),F.W(3.4,-6,-F.b.pz-1.8),.9,.8,STEEL),F.S.cone(F.W(.2,3.4,-F.b.pz-1.6),F.W(.6,-7,-F.b.pz-2.0),.9,1.2,IRON))])
MN=CAST['mason']; MN['stand']=dict(CROSSED); MN['gait']=dict(step=.23,up=.09,sway=4,bob=1.3,arm=.26,out=.17); MN['near']=dict(hR=ONEHIP['hR'],eR=ONEHIP['eR'])
def strat(l,loc,n,info): return l+.05*np.sin(loc[:,1]*2.0+loc[:,0]*.6)+.05*np.sin(loc[:,2]*3.1+loc[:,0]*2.3)
BLK=Mat('45413f 6c665f 948c80 b7ae9d d5ccb8 ede6d2',bias=.04,pat=strat)
def banker(F,hit=0,x=24):
    S=F.S; S.box(G_(F,x,7,0),F.Rp,(9.4,7,12),.7,STONE); S.box(G_(F,x,14.6,0),F.Rp,(10.2,1.4,12.8),.4,WOOD); S.box(G_(F,x+.6,23.4,0),F.Rp,(7.8,7.4,10),.8,BLK); S.box(G_(F,x+.6,32.0,-1.2),F.Rp,(7.6,1.8,8.6),.7,BLK)
    S.add(5,[*G_(F,x-7.4,24,0),*V(0,1,0),*F.Rp[:,2],3.6,.8,1.0],G_(F,x-7,24,0),6,STONE)
    w=F.w[-1]; D=nrm(F.Rp@V(.55,-1,.05)); e=G_(F,x-4.5,34.6,1.0); D=nrm(e-w); S.cone(w-D*4.6,e,1.2,.75,STEEL); m=F.w[1]
    if hit is not None: bits(F,e+V(0,2,0),9 if hit else 4,9 if hit else 7,DUST,5+int(hit),1.7 if hit else 1.2)
def mallet(F,h,d): 
    w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*2.6,w+D*5,1.0,1.0,WOODL); S.cone(w+D*5,w+D*12.5,3.4,4.3,WOOD); S.cone(w+D*12.4,w+D*12.7,3.9,3.9,WOODL)
cz=lambda hR,eR,d,hit=None,**k:P_(dict(yaw=38,hR=hR,eR=eR,hL=(.60,-.52,.02),eL=(-.5,-.5,.9),fR=(-.10,0,.24),fL=(.12,0,.20),lean=8,hpitch=-9,held=[(banker,hit),(mallet,1,d)]),k)
def hugblock(F): c=(F.w[1]+F.w[-1])/2+F.Rp@V(3.0,4.2,0); F.S.box(c,F.Rp@rz(4),(7.2,7.0,11),.9,BLK)
def wall(F,n=5,x=24,mort=0):
    S=F.S; r=np.random.default_rng(4)
    for j in range(n//3+1):
        for i in range(3 if j<n//3 else n%3): S.box(G_(F,x+r.uniform(-.4,.4),4.4+8.6*j,-13+13*i+(3 if j%2 else 0)),F.Rp,(6.4,4.0,6.0),.9,BLK)
    if mort: S.box(G_(F,x,8.6*(n//3)+1.0,-2),F.Rp,(5.6,1.2,14),.8,WHITE)
def trowel(F,h=1,d=(1,-.1,0),load=1): 
    w=F.w[h]; D=nrm(F.Rp@A(*d)); S=F.S; S.cone(w-D*3,w+D*2.6,1.1,.9,WOODL); S.cone(w+D*2.6,w+D*5-V(0,1.4,0),.5,.5,IRON); c=w+D*5-V(0,1.8,0); Z=F.Rp@V(0,0,1); S.plate(c,frame(D,Z),[(0,-3.6),(0,3.6),(4,3.0),(10,0),(4,-3.0)],.35,.2,STEEL)
    if load: S.ell(c+D*4+V(0,1.5,0),frame(D,V(0,1,0)),(3.4,1.5,2.4),WHITE)
def bob(F,sw=0):
    w=F.w[-1]; S=F.S; e=w-V(0,34,0)+F.Rp@V(sw,0,0); S.cone(w,e,.4,.4,LINE); S.cone(e,e-V(0,2.8,0),1.9,1.9,BRASS); S.cone(e-V(0,2.8,0),e-V(0,6,0),1.7,.3,BRASS)
MN['rows']=[('Cuts a block',[cz((.02,.50,.20),(.2,.3,1),(-.5,1,0),None,lean=0,hpitch=-4),cz((.34,.32,.06),(0,.2,1),(.5,1,-.1),None),cz((.44,-.20,.10),(-.3,.1,1),(.72,-.62,-.30),1,lean=13,hpitch=-12,eye='wince'),cz((.36,.06,.14),(-.2,.1,1),(.6,.8,-.1),0)],'14 4 10 8'),
 ('Carries a block',[P_(p,hR=(.52,-.62,.10),hL=(.52,-.62,.10),eR=(-.8,-.1,.8),eL=(-.8,-.1,.8),lean=-9,hpitch=4,brow=-1,mouth='grin' if i%2 else 'flat',held=(hugblock,)) for i,p in enumerate(walk(22,MN))],'10 10 10 10'),
 ('Lays a wall',[P_(yaw=38,lean=20,hpitch=-14,bob=-4,hR=(.70,-.70,.0),eR=(-.4,-.2,1),hL=ONEHIP['hL'],eL=(-.9,-.1,.6),fR=(-.10,0,.24),fL=(.12,0,.2),held=[(wall,8,26,1),(trowel,1,(1,-.3,-.2),1)]),P_(yaw=38,lean=25,hpitch=-16,bob=-5,hR=(.78,-.68,-.24),eR=(-.4,-.2,1),hL=ONEHIP['hL'],eL=(-.9,-.1,.6),fR=(-.10,0,.24),fL=(.12,0,.2),held=[(wall,8,26,1),(trowel,1,(.9,-.2,-.6),0)]),P_(yaw=38,lean=20,hpitch=-14,bob=-4,hR=(.72,-.58,.16),hL=(.72,-.58,.16),eR=(-.4,-.4,1),eL=(-.4,-.4,1),fR=(-.10,0,.24),fL=(.12,0,.2),mouth='smile',held=[(wall,9,26,0)])],'12 12 24'),
 ('Hangs the plumb line',[P_(yaw=58,hpitch=3,eye='wince',brow=-1,mouth='flat',hL=(.66,.14,.14),eL=(-.1,-1,.5),hR=HIPS['hR'],eR=HIPS['eR'],held=(bob,3)),P_(yaw=58,hpitch=3,htilt=5,eye='wince',brow=-1,mouth='flat',hL=(.66,.14,.14),eL=(-.1,-1,.5),hR=HIPS['hR'],eR=HIPS['eR'],held=(bob,-1.5))],'24 30'),
 ('Knocks the dust off',[P_(yaw=62,lean=4,hpitch=-8,eye='shut',mouth='flat',hR=(.40,-.62,.02),eR=(-.6,-.2,1),hL=(.42,-.40,.16),eL=(-.5,-.6,.9),gR='open',gL='open',held=(lambda F:bits(F,F.W(9,-2,0),16,17,DUST,8,1.9),)),P_(yaw=62,lean=2,hpitch=-4,eye='happy',mouth='smile',hR=(.42,-.40,.12),eR=(-.6,-.4,1),hL=(.42,-.62,.06),eL=(-.5,-.4,.9),gR='open',gL='open',held=(lambda F:bits(F,F.W(10,2,0),14,23,DUST,3,1.6),))],'10 14')]+FEEL()+[('Arms folded',[P_(REST,CROSSED,yaw=64,eye='side',brow=-1)],'60')]
# ================================================================ POTTER: sixty, sturdy, clay to the elbows; top-knot held up by her own tools, terracotta smock over duck-egg skirts
TERRA=M('b2583a'); TERRAD=M('7c3a28'); DUCK=M('6f9a9b'); SILV=Mat('5b5560 8a8288 b5adac d8d1c8 f3ede0',bias=.03)
def knot(F):
    cap(F,1.0); swept(F,(-1.5,10.5),6.0,2.3); bangs(F,'wisps'); S=F.S; h=F.b.hs; g=S.grp(); S.ell(F.P(-2.0,11.6,0),F.Rh,V(4.2,3.7,4.2)*h,F.hairm,.5,g); S.ell(F.P(-2.2,14.4,.4),F.Rh,V(2.8,2.2,2.8)*h,F.hairm,.5,g); ring_h(F,9.4,3.6,3.6,.8,DUCK,x=-2.0)
    S.cone(F.P(-2.0,8.6,-6.4),F.P(-.6,17.0,6.4),.95,.9,WOODL); S.cone(F.P(-.6,17.0,6.4),F.P(-.3,19.4,8.6),1.7,.6,CLAYM)
CAST['potter']=person('Potter','matron','tan',knot,'b0a6a2',title='leave it alone, it isn’t dry',trunk=T_(TERRA,(lambda x,y,z:(x>0)&(np.abs(z+.3*(y-8))<.7)&(y>2),TERRAD),(vneck(20.5,5,.8),CREAM)),seat=DUCK,colour=(150,70,44),hairm=SILV,browm=SILV,bodyx=dict(hip=34,hs=1.12,be=(7.0,7.8,7.8),pz=8.6),
  legs=dict(kind='stocking',m=CREAM,shoe='clog',boot=WOODL),arms=dict(kind='rolled',m=TERRA,cuff=TERRAD,glove=None,wrap=CLAYM),face=dict(nose='hook',fat=.3,age=1,eye=(60,78,66),earring=DUCK),
  extras=[sskirt(DUCK,L=.80,flare=6.0,fold=9,depth=.13),sapron(C_(TERRA,(lambda u,w:patch(u,w,.62,.34,.17,.13),CLAYM),(lambda u,w:patch(u,w,.30,.60,.14,.15,3),CLAYM),(lambda u,w:patch(u,w,.80,.74,.08,.08,1),WET),(lambda u,w:w>.94,TERRAD)),L=.66,w=64,flare=5.6,tie=TERRAD)])
PO=CAST['potter']; PO['stand']=dict(FOLDED); PO['gait']=dict(step=.22,up=.09,sway=4,arm=.22); PO['near']=dict(hR=HIPS['hR'],eR=HIPS['eR'])
def pot_(S,c,R,shape,m):
    """a thrown pot: shape is a list of (height, radius)"""
    g=S.grp(); [S.cone(c+R[:,1]*shape[i][0],c+R[:,1]*shape[i+1][0],shape[i][1],shape[i+1][1],m,.6,g) for i in range(len(shape)-1)]; h,r=shape[-1]; S.add(5,[*(c+R[:,1]*(h+.5)),*R[:,0],*R[:,2],r,.75,1.0],c+R[:,1]*h,r*1.5,m); S.ell(c+R[:,1]*(h+.7),R,(r*.82,.7,r*.82),LEAD)
LOW=[(0,5.2),(3,6.0)]; BOWL_=[(0,3.6),(2.5,5.0),(6,6.4)]; TALL=[(0,3.8),(3.5,5.8),(8,5.6),(11.5,3.4),(13.5,3.2)]; VASE=[(0,3.0),(4,5.4),(8,5.0),(11.5,2.6),(14,3.2)]
def wheel(F,shape=LOW,spin=0,x=20,H=22):
    S=F.S; drum(S,G_(F,x,.6,0),F.Rp,3.2,9.6,10.2,STONE,2); S.cone(G_(F,x,3,0),G_(F,x,H-2,0),1.7,1.6,IRON); drum(S,G_(F,x,H-2,0),F.Rp,2.2,8.0,8.4,WOOD,2)
    S.box(G_(F,x+9,H*.5-1,-9),F.Rp,(1.5,H*.5-1,1.5),.4,WOOD); S.box(G_(F,x+9,H*.5-1,9),F.Rp,(1.5,H*.5-1,1.5),.4,WOOD); S.box(G_(F,x+9,H-3.4,0),F.Rp,(1.3,1.2,10),.3,WOOD)
    a=spin; S.cone(G_(F,x+math.cos(a)*8,4.9,math.sin(a)*8),G_(F,x,4.9,0),.7,.7,LEAD); pot_(S,G_(F,x,H+.6,0),F.Rp,shape,WET)
    S.ell(G_(F,x+math.cos(a+2)*7,H+.9,math.sin(a+2)*7),F.Rp,(1.5,.7,1.5),WET)
th_=lambda y,z,shape,sp,**k:sitk(yaw=40,lean=16,hpitch=-16,bob=-13,hR=(.72,y,z),hL=(.72,y,z),eR=(-.3,-.5,1),eL=(-.3,-.5,1),gR='open',gL='open',fR=(.42,0,.42),fL=(.38,0,.42),kR=(.5,1,.8),kL=(.5,1,.8),held=[(stool,17),(wheel,shape,sp)],**k)
def jar(F,h=-1,m=DUCK,sh=VASE,up=1.6): pot_(F.S,F.w[h]+V(0,up,0),F.Rp,sh,m)
def potstack(F):
    c=(F.w[1]+F.w[-1])/2+F.Rp@V(2.6,1.2,0); S=F.S; S.box(c,F.Rp,(6.2,.8,14),.4,WOODL)
    for z,sh,m in((-9,TALL,CLAYM),(0,BOWL_,DUCK),(9,VASE,TERRA)): pot_(S,c+F.Rp@V(0,1.0,z),F.Rp,[(a*.92,b*.78) for a,b in sh],m)
def flop(F): wheel(F,[(0,5.6),(2.6,7.4)],1); S=F.S; c=G_(F,20,24,0); S.chain([c+V(0,1,0),c+V(0,5,0)+F.Rp@V(2,0,2),c+V(0,3.6,0)+F.Rp@V(7,0,5),c-V(0,2,0)+F.Rp@V(10,0,7)],[4.2,3.4,2.8,1.6],WET,1.2)
PO['rows']=[('Throws a pot',[th_(-.52,.04,LOW,0),th_(-.44,.10,BOWL_,1.6,mouth='smile'),th_(-.36,.0,[(0,4.0),(4,5.8),(9,4.6)],3.1),th_(-.26,-.10,TALL,4.7,mouth='smile')],'12 12 12 16'),
 ('It flopped',[sitk(yaw=40,lean=-6,hpitch=2,bob=-13,eye='wide',brow=2,mouth='oh',hR=(.60,-.06,.34),hL=(.60,-.06,.34),eR=(-.2,-1,.6),eL=(-.2,-1,.6),gR='open',gL='open',fR=(.42,0,.42),fL=(.38,0,.42),kR=(.5,1,.8),kL=(.5,1,.8),held=[(stool,17),(flop,)]),sitk(yaw=40,lean=10,hpitch=-18,bob=-14,eye='shut',brow=1,mouth='flat',hR=(.34,-.62,.16),hL=(.34,-.62,.16),fR=(.42,0,.42),fL=(.38,0,.42),kR=(.5,1,.8),kL=(.5,1,.8),held=[(stool,17),(flop,)])],'24 50'),
 ('Holds it to the light',[P_(yaw=58,lean=-4,hpitch=9,eye='open',mouth='flat',hR=(.56,.12,-.20),hL=(.60,.12,-.16),eR=(-.1,-1,.7),eL=(-.1,-1,.7),gR='palm',gL='palm',held=(jar,-1,DUCK)),P_(yaw=58,lean=-3,hpitch=6,htilt=-7,eye='happy',mouth='smile',hR=(.56,.08,-.20),hL=(.60,.08,-.16),eR=(-.1,-1,.7),eL=(-.1,-1,.7),gR='palm',gL='palm',held=(jar,-1,DUCK))],'40 40'),
 ('Carries the day’s pots',carry(PO,dict(hR=(.62,-.40,.16),hL=(.62,-.40,.16),eR=(-.5,-.7,.7),eL=(-.5,-.7,.7),gR='palm',gL='palm',held=(potstack,)),26),'9 9 9 9'),
 ('Hands off!',[P_(ONEHIP,yaw=58,lean=6,eye='glare',brow=-1,mouth='shout',hL=(.78,.10,.14),eL=(-.2,-1,.5),gL='finger')],'50')]+FEEL()
# ================================================================ TAILOR: thin as his own needle, bald on top, tape round his neck, a pincushion on his wrist, plum waistcoat, striped trousers
PLUMW=M('7c3f66'); PLUMX=M('552a48'); STRP=M('6b6672'); STRP.pat=lambda l,loc,n,info:(l,[(np.abs(((np.arctan2(loc[:,2],loc[:,1]+1e-6)*3.2)%1.6)-.8)<.35,M('a19aa0'))]); TAPE=M('e2b83c'); SHEAR=Mat('2c2d36 484a55 6d7079 9a9b9c d8d4c8',gloss=.25); SILKB=Mat('183a52 27597a 3f80a4 6fb0c8 b2dde2',gloss=.25)
def tapeneck(F):
    b=F.b; S=F.S
    for k,L in((1,.10),(-1,.30)): S.chain([F.C(-3.2,b.tl+2.8,1.6*k),F.C(.4,b.tl+2.8,4.4*k),F.C(b.ch[0]*.95,b.tl*.84,3.9*k),F.C(b.ch[0]*1.10,b.tl*.62,3.7*k),F.C(b.be[0]*1.18,b.tl*L,3.6*k)],[1.15]*5,TAPE,.2)
    for k,L in((1,.10),(-1,.30)): S.box(F.C(b.be[0]*1.24,b.tl*L,3.6*k),F.Rc,(.7,1.0,1.2),.2,BRASS)
def pincush(F): w=F.w[-1]-F.a[-1]*4.4; U=F.Rp@V(.45,.2,-.9) ; U=nrm(U-F.a[-1]*np.dot(U,F.a[-1])); F.S.cone(w-F.a[-1]*.6,w+F.a[-1]*.6,2.7,2.7,LEAD); F.S.ell(w+U*2.8,frame(F.a[-1],U),(2.7,2.0,2.7),RED); [F.S.cone(w+U*3.6+F.a[-1]*t,w+U*6.2+F.a[-1]*t*1.7,.35,.45,WHITE) for t in(-1.3,0,1.3)]
CAST['tailor']=person('Tailor','lean','pale',h_fringe(L=4.4,seed=6),'8d8590',title='stand still, or wear it crooked',trunk=T_(PLUMW,(lambda x,y,z:(x>0)&(np.abs(z)<.5),PLUMX),(lambda x,y,z:(x<=0),PLUMX),(vneck(23,9,.42),WHITE)),seat=STRP,colour=(118,58,98),hairm=SILV,browm=SILV,bodyx=dict(hip=39,tl=22.5,sw=6.8,limb=.76,hunch=6,ch=(4.4,7.6,6.2),be=(4.0,7,5.2),pz=5.6,neck=8,hand=.98,boot=.94),
  legs=dict(m=STRP,shoe='shoe',boot=LEAD),arms=dict(kind='long',m=WHITE,cuff=CREAM,wide=1),beard=goatee(2.2),face=dict(nose='long',eye=(76,92,110),age=1,glasses=BRASS,ear=1.25,jaw=.94),
  extras=[tapeneck,buttons(BRASS,4,1.5,.16,.60),cravat(M('3f80a4')),pincush,lambda F:[F.S.cone(F.el[k]+(F.C(0,F.b.tl,F.b.sw*k)-F.el[k])*.42,F.el[k]+(F.C(0,F.b.tl,F.b.sw*k)-F.el[k])*.30,3.1,3.1,PLUMX) for k in(1,-1)]])
TL=CAST['tailor']; TL['stand']=dict(hR=(.36,-.42,-.20),eR=(-.4,-.6,1),hL=(.38,-.48,-.24),eL=(-.4,-.6,1),htilt=4); TL['gait']=dict(step=.23,up=.12,bob=1.2,arm=.24,lean=2)
def shears(F,op=1,at=None,d=(1,-.1,0),k=1.0):
    w=F.w[1] if at is None else at; D=nrm(F.Rp@A(*d)); S=F.S; q=nrm(VIEWI@V(0,0,1)); U=nrm(np.cross(q,D)); p=w+D*4.0*k
    for s in(1,-1):
        a=math.radians(16*op+4)*s; X=D*math.cos(a)+U*math.sin(a); Y=np.cross(q,X); S.plate(p,frame(X,Y),[(0,-1.2),(0,1.2),(9*k,1.0),(15*k,.1),(9*k,-1.0)],.4,.25,SHEAR); S.ring(p-X*7.0*k,frame(X,Y),2.5*k,.8,LEAD,1.25); S.cone(p,p-X*4.2*k,1.0,.8,LEAD)
    S.ell(p+q*.8,F.Rp,(1.1,1.1,1.1),BRASS)
def cutting(F,op=1,adv=0,x=21,H=29):
    table(F,x,H,9,17); S=F.S; G=np.zeros((4,9,3))
    for i in range(4):
        for j in range(9): t=j/8; G[i,j]=G_(F,x-7+13*i/3,H+1.9+.5*math.sin(j*1.4+i),-16+32*t)
    S.cloth(G,.6,SILKB,.3); J=np.zeros((4,4,3))
    for i in range(4):
        for j in range(4): J[i,j]=G_(F,x-6.5+12*j/3,H+1.5-i*4.2,-17-.6*i)
    S.cloth(J,.6,SILKB,.3); shears(F,op,None,(1,-.38,-.1),1.05)
def tapeheld(F,sag=2.5):
    a,b=F.w[1],F.w[-1]; S=F.S; m=(a+b)/2-V(0,sag,0); S.chain([a-V(0,9,0)+F.Rp@V(1,0,1.5),a,m,b,b-V(0,6,0)+F.Rp@V(1,0,-1)],[1.1]*5,TAPE,.2)
def bigtable(F,x=2,H=17,X=17,Z=17): S=F.S; S.box(G_(F,x,H,0),F.Rp,(X,1.6,Z),.5,WOODL); [S.cone(G_(F,x+(X-2.4)*a,H-1,(Z-2.4)*b),G_(F,x+(X-2)*a,1,(Z-2)*b),1.8,1.5,WOOD) for a in(1,-1) for b in(1,-1)]; S.box(G_(F,x,8,Z-2.6),F.Rp,(X-2,1.0,.8),.3,WOOD)
def lapcloth(F,up=0):
    S=F.S; bigtable(F); w=F.w[1]; l=F.w[-1]; G=np.zeros((4,7,3)); c=F.W(12,0,0); c[1]=27
    for i in range(4):
        for j in range(7): t=j/6-.5; G[i,j]=G_(F,8+6.5*i,31-3.6*i+(1.4 if i%2 else 0)+.8*math.sin(j*1.9),t*27)
    G[3,:,1]=19.0; S.cloth(G,.8,SILKB,.4); S.chain([w,(w+G[1,3])/2+V(0,1.6 if up else -.6,0),G[1,3]],[.4]*3,LINE,.1); S.cone(w,w+nrm(F.Rp@V(.5,.8,0))*4.6,.45,.25,STEEL)
lt=lambda hR,up,**k:P_(dict(yaw=44,bob=-17.4,lean=14,hpitch=-16,fR=(.18,.66,.50),fL=(.40,.60,.42),kR=(.6,.15,1.5),kL=(.6,.15,1.5),hR=hR,eR=(-.4,-.4,1),hL=(.56,-.52,-.12),eL=(-.4,-.3,1),held=(lapcloth,up)),k)
def needle(F,t=0): S=F.S; a=F.w[-1]+V(0,2.2,0); S.cone(a,a+V(0,7.4,0),.75,.45,STEEL); b=F.w[1]; e=a+V(0,6.2,0); S.chain([b-V(0,13,0)+F.Rp@V(1,0,1),b-V(0,6,0)+F.Rp@V(-.6,0,1),b,b+(e-b)*(.62+.38*t)],[.6]*4,TAPE if 0 else RED,.1)
def drape(F,sw=0):
    S=F.S; a=F.w[1]+V(0,1.5,0); b=F.w[-1]+V(0,1.5,0); G=np.zeros((6,9,3))
    for i in range(6):
        for j in range(9): t=j/8; G[i,j]=a+(b-a)*(t*1.12-.06)+V(0,-math.sin(t*math.pi)*5.0*(1-i*.1)-i*6.6,0)+F.Rp@V(1.6+1.7*math.sin(j*1.7+i*.35)+sw*i*.6,0,0)
    S.cloth(G,.6,C_(SILKB,(lambda u,w:w>.93,GOLD)),.5)
TL['rows']=[('Measures',[P_(yaw=60,lean=6,hpitch=-6,hR=(.60,-.12,.20),hL=(.60,-.12,.20),eR=(-.3,-1,.7),eL=(-.3,-1,.7),mouth='flat',held=(tapeheld,3.0)),P_(yaw=60,lean=6,hpitch=-4,htilt=6,hR=(.60,-.06,.44),hL=(.60,-.06,.44),eR=(-.3,-1,.7),eL=(-.3,-1,.7),eye='side',brow=2,mouth='flat',held=(tapeheld,.6))],'24 40'),
 ('Cuts the cloth',[P_(yaw=40,lean=18,hpitch=-14,hR=(.58,-.60,.10),eR=(-.6,.1,1),hL=(.74,-.50,-.20),eL=(-.4,-.2,1),gL='open',held=(cutting,1.4)),P_(yaw=40,lean=22,hpitch=-15,hR=(.66,-.60,.10),eR=(-.6,.1,1),hL=(.74,-.50,-.20),eL=(-.4,-.2,1),gL='open',held=(cutting,.1)),P_(yaw=40,lean=26,hpitch=-16,hR=(.76,-.58,.06),eR=(-.6,.1,1),hL=(.80,-.46,-.24),eL=(-.4,-.2,1),gL='open',held=(cutting,1.4))],'12 8 12'),
 ('Sews on the table',[lt((.62,-.42,.06),0),lt((.60,-.10,.24),1,hpitch=-12),lt((.56,.16,.40),1,hpitch=-8,eye='side'),lt((.60,-.12,.18),1,hpitch=-13)],'10 8 14 8'),
 ('Threads a needle',[P_(yaw=62,hpitch=-6,eye='wince',brow=-1,mouth='flat',hR=(.60,.04,.10),hL=(.70,-.08,.22),eR=(-.2,-1,.9),eL=(-.2,-1,.9),held=(needle,0)),P_(yaw=62,hpitch=-4,eye='happy',mouth='smile',hR=(.62,.10,.06),hL=(.70,-.08,.22),eR=(-.2,-1,.9),eL=(-.2,-1,.9),held=(needle,1))],'50 30'),
 ('Shows the silk',[P_(yaw=64,lean=-2,hpitch=4,mouth='talk',brow=2,hR=(.50,.10,.44),hL=(.50,.10,.44),eR=(-.3,-1,.7),eL=(-.3,-1,.7),held=(drape,0)),P_(yaw=64,lean=2,hpitch=0,eye='happy',mouth='smile',hR=(.52,.14,.42),hL=(.52,.14,.42),eR=(-.3,-1,.7),eL=(-.3,-1,.7),held=(drape,2.2))],'30 30')]+FEEL()+[('Stand still!',angry(),'40')]
# ================================================================ GLASSBLOWER: lean, strong arms, one long glove, smoked visor pushed up, blowpipe taller than her shoulder
BOTG=M('2f6650'); BOTGD=M('1f4739'); SMOKG=Mat('17191f 252b33 38424b 566870 8fa9a6',gloss=.35,bias=-.05); AQUA=Mat('2f6f80 4f9eaa 86c9c8 c3ebdf f4fff4',gloss=.5,bias=.1)
def visor(F): 
    S=F.S; h=F.b.hs; ring_h(F,4.2,7.6,7.4,1.15,LEA,tip=10,x=-1.0); R=F.Rh@rz(38); S.box(F.P(5.4,8.6,0),R,V(.8,2.5,5.4)*h,.7,SMOKG); S.box(F.P(5.2,6.2,0),R,V(1.0,.7,6.0)*h,.3,BRASS); [S.ell(F.P(2.0,5.2,7.2*k),F.Rh,V(1.5,1.5,.9)*h,BRASS) for k in(1,-1)]
CAST['glassblower']=person('Glassblower','woman','brown',h_braid('part',7,M('d2762c')),'33201c',title='she has never once been in a hurry',trunk=T_(BOTG,(lambda x,y,z:(x>0)&(np.abs(z)<.45)&(y>6),BOTGD),(vneck(21,6,.95),M(SKINS['brown']))),seat=M('55463c'),colour=(38,92,70),bodyx=dict(hip=37.5,tl=21,sw=7.8,limb=.94,hand=1.0,ch=(5.2,7.2,7.0)),
  legs=dict(m=M('5d4a3c'),shoe='boot',boot=LEA,cuff=M('8a6240')),arms=dict(kind='none',wrap=M('c9b48a')),hat=visor,face=dict(nose='small',eye=(84,58,34),lash=1,earring=AQUA),
  extras=[apron(C_(HIDE,(lambda u,w:patch(u,w,.6,.5,.13,.10),M('4a2c1c')),(lambda u,w:patch(u,w,.28,.72,.09,.08,2),M('3a2420')),(lambda u,w:w>.93,M('5a3622'))),L=.52,w=60,flare=3.2,tie=LEA,depth=.03),scarf(M('d2762c'),1,6),lambda F:(F.S.cone(F.w[1]-F.a[1]*1.6,F.el[1]+(F.C(0,F.b.tl,F.b.sw)-F.el[1])*.18,3.0,3.7,LEA,.6),F.S.cone(F.el[1]+(F.C(0,F.b.tl,F.b.sw)-F.el[1])*.10,F.el[1]+(F.C(0,F.b.tl,F.b.sw)-F.el[1])*.22,4.1,4.1,LEAD))])
GB=CAST['glassblower']; 
def pipe_(F,h=1,x=3): w=F.w[h]; f=V(w[0],1.0,w[2])+F.Rp@V(x,0,0); d=nrm(w-f); S=F.S; S.cone(f,w+d*18,1.05,.95,IRON); S.cone(w+d*18,w+d*20.5,1.3,1.1,WOODL); S.cone(f,f+d*4,1.5,1.4,STEEL); S.cone(w-d*4,w+d*4,1.4,1.4,WOODL)
bp=dict(hR=(.50,-.26,.30),eR=(-.5,-.7,.7),held=(pipe_,1)); GB['hold']=dict(bp); GB['stand']=dict(bp); GB['sidex']=.30; GB['gait']=dict(step=.26,up=.11,sway=2,arm=.28); GB['holdw']=lambda i,s:dict(hR=(.50+(.10,.02,-.05,.02)[i],-.26+(0,.04,0,0)[i],.30))
def blow(F,r=3.2,Ls=0,m=GLOW,puff=0,d=None,L=40,mouthp=True):
    S=F.S; a=F.P(9.0,-4.6,0) if mouthp else F.w[1]; D=nrm(F.w[-1]-a) if d is None else nrm(F.Rp@A(*d)); e=a+D*L; S.cone(a+D*.4,e,1.0,.95,IRON); S.cone(a,a+D*2.4,1.3,1.2,WOODL); g=S.grp(); S.ell(e+D*(r+Ls*.5),frame(D,V(0,1,.01)),(r+Ls,r,r),m,1.0,g); S.cone(e-D*1.5,e+D*1.5,1.6,2.0,GLOW,1.0,g)
    if m is AQUA: q=nrm(VIEWI@V(-.4,.6,1)); S.ell(e+D*(r+Ls*.5)+q*r*.82,F.Rp,(1.3,1.3,1.0),WHITE)
bw=lambda **k:P_(dict(yaw=30,lean=-3,hpitch=-6,mouth='flat',hR=(.56,.02,-.10),hL=(.82,-.10,-.20),eR=(-.2,-1,.6),eL=(-.2,-1,.6),fR=(-.12,0,.18),fL=(.14,0,.18)),k)
def vaseheld(F): c=F.w[-1]+V(0,2.0,0); S=F.S; pot_(S,c,F.Rp,[(0,2.0),(2,3.4),(6,5.2),(10,4.2),(13,2.0),(16,2.2)],AQUA); S.ell(c+V(0,8,0)+VIEWI@V(-2.0,.6,4.6),F.Rp,(1.0,1.8,.8),WHITE)
def marver(F,r=5,x=22,H=24,roll=0): 
    S=F.S; S.box(G_(F,x,H,0),F.Rp,(9,1.6,12),.3,STEEL); [S.cone(G_(F,x+7*a,H-1,9.6*b),G_(F,x+7.4*a,1,10*b),1.3,1.2,IRON) for a in(1,-1) for b in(1,-1)]; a_=F.w[-1]; w=F.w[1]; D=nrm(w-a_); D[1]=min(D[1],-.34); D=nrm(D); e=w+D*min(26,(w[1]-(H+1.6+r*.9))/(-D[1])); S.cone(a_-D*4,e,1.0,.95,IRON); S.ell(e+D*r*.6,frame(D,V(0,1,0)),(r*1.4,r*.9,r*.9),GLOW)
GB['rows']=[('Blows',[bw(held=(blow,3.4,0)),bw(lean=-5,blush=1,hpitch=-5,held=(blow,5.2,1)),bw(lean=-8,blush=1,eye='shut',hpitch=-4,held=(blow,7.6,1.5)),bw(lean=-10,blush=1,eye='shut',hpitch=-3,held=(blow,9.6,1.6,HOT))],'16 16 16 30'),
 ('Swings it long',[P_(yaw=34,lean=4,hpitch=-8,hR=(.40,-.46,.06),hL=(.50,-.40,-.16),eR=(-.6,-.5,.9),eL=(-.6,-.5,.9),fR=(-.10,0,.2),fL=(.12,0,.2),held=(blow,5.4,4,GLOW,0,(-.30,-1,.1),22,False)),P_(yaw=34,lean=0,hpitch=-6,hR=(.46,-.42,.06),hL=(.56,-.36,-.16),eR=(-.6,-.5,.9),eL=(-.6,-.5,.9),fR=(-.10,0,.2),fL=(.12,0,.2),held=(blow,5.2,6,GLOW,0,(.70,-.72,.1),22,False))],'12 12'),
 ('Rolls it on the steel',[P_(yaw=36,lean=16,hpitch=-14,hR=(.62,-.40,.02),hL=(.26,-.30,-.18),eR=(-.6,-.3,1),eL=(-.6,-.3,1),held=(marver,5,22,29,0)),P_(yaw=36,lean=18,hpitch=-14,hR=(.66,-.40,-.08),hL=(.30,-.30,-.24),eR=(-.6,-.3,1),eL=(-.6,-.3,1),held=(marver,5,22,29,7))],'10 10'),
 ('A finished one',[P_(yaw=60,lean=-3,hpitch=8,eye='open',mouth='smile',hL=(.62,.16,.10),eL=(-.1,-1,.5),gL='palm',hR=HIPS['hR'],eR=HIPS['eR'],held=(vaseheld,)),P_(yaw=60,lean=-1,hpitch=4,htilt=-6,eye='happy',mouth='smile',hL=(.62,.12,.10),eL=(-.1,-1,.5),gL='palm',hR=HIPS['hR'],eR=HIPS['eR'],held=(vaseheld,))],'40 40'),
 ('Wipes her brow',[P_(bp,yaw=62,lean=-3,eye='shut',brow=2,mouth='flat',hL=(.24,.34,-.06),eL=(.1,.1,1))],'50')]+[('Laugh',[P_(p,bp) for p in laugh()],'8 8'),('Surprise',[P_(shock()[0],bp)],'40'),('Sad',[P_(sad()[0],bp)],'60')]
# ================================================================ CLOCKMENDER: young, curly, brass goggles, and a tall clock strapped to his back that is always right
MIDB=M('33456f'); MIDBD=M('202c4c'); FACEC=Mat('a08c66 cdbd94 efe4c4 fffaea fffef8',bias=.25); WALN=M('7a452a')
def goggles(F):
    S=F.S; h=F.b.hs; ring_h(F,4.4,7.7,7.5,1.0,LEAD,tip=8,x=-1.0)
    for k in(1,-1): R=frame(F.Rh@rz(24)@V(0,0,1),F.Rh@rz(24)@V(0,1,0)); q=F.P(6.4,6.2,3.0*k); S.ring(q,R,2.3*h,.75*h,BRASS); S.ell(q,F.Rh@rz(24),V(.9,2.0,2.0)*h,AQUA)
CLK=9.5
def clockcase(F,sw=0,door=0,H=1.0):
    b,S=F.b,F.S; R=F.Rc; c=F.C(-b.ch[0]-6.0,b.tl*.50+CLK,0); g=S.grp(); S.box(c+R@V(0,-3,0),R,(4.4,14.5,6.2),.7,WALN); S.box(c+R@V(0,17.5,0),R,(5.0,7.2,7.6),.8,WALN); S.box(c+R@V(0,-18.0,0),R,(5.0,1.6,7.2),.4,LEAD)
    for k in(1,-1): S.chain([c+R@V(0,24.6,7.4*k),c+R@V(0,28.0,3.6*k),c+R@V(0,26.0,.8*k)],[1.5,1.7,1.0],WALN,.5)
    S.ell(c+R@V(0,28.6,0),R,(1.7,2.2,1.7),BRASS); f=c+R@V(-5.2,17.4,0); Q=frame(R[:,2],R[:,1]); S.ring(f,Q,5.5,.9,BRASS); S.ell(f+R@V(.3,0,0),R,(1.0,5.2,5.2),FACEC)
    for a,L in((60,3.2),(-35+sw*0,4.4)): t=math.radians(a); S.cone(f+R@V(-1.0,0,0),f+R@V(-1.0,math.cos(t)*L,math.sin(t)*L),.5,.4,LEAD)
    S.box(c+R@V(-4.4,-4,0),R,(.6,9.2,3.4),.3,SLATEB); p=c+R@V(-5.2,4.5,0); e=p+R@V(0,-13.0,sw); S.cone(p,e,.45,.45,BRASS); S.ell(e,R,(.7,2.1,2.1),BRASS)
    for k in(1,-1): S.chain([c+R@V(5,4,4.6*k),F.C(-1,b.tl+2.8,5.4*k),F.C(b.ch[0]*.94,b.tl*.80,5.4*k),F.C(b.ch[0]*.7,b.tl*.34,7.0*k)],[1.05]*4,LEA,.3)
def cwatch(F,h=-1,o=1): S=F.S; c=F.w[h]+V(0,3.2,0)+F.Rp@V(1.6,0,0); q=nrm(VIEWI@V(0,0,1)); Q=frame(np.cross(V(0,1,0),q),V(0,1,0)); S.ell(c,frame(q,V(0,1,0)),(1.2,3.6,3.6),BRASS); S.ell(c+q*.7,frame(q,V(0,1,0)),(.9,2.8,2.8),FACEC); S.cone(c+q*1.7,c+q*1.7+V(0,2.2,0),.4,.35,LEAD); S.cone(c+q*1.7,c+q*1.7+Q[:,0]*1.6,.4,.35,LEAD); S.chain([c-V(0,3,0),c-V(0,8,0)-F.Rp@V(3,0,-2),F.W(F.b.be[0]*1.1,5,-2)],[.5]*3,BRASS,.1)
CAST['clockmender']=person('Clockmender','lean','olive',h_curly(2.7,seed=21,vol=1.0),'402820',title='he says it’s only slow because it’s thinking',trunk=T_(MIDB,(lambda x,y,z:(x>0)&(np.abs(z)<2.0+y*.06),GOLD),(lambda x,y,z:(x>0)&(np.abs(z)<.45),LEAD),(vneck(22.5,6,.6),CREAM)),seat=M('4a4038'),colour=(56,74,120),bodyx=dict(hip=37.5,tl=21.5,hunch=5),
  legs=dict(m=M('6a5a4a'),shoe='boot',boot=LEAD,cuff=LEA),arms=dict(kind='rolled',m=MIDB,cuff=GOLD),hat=goggles,face=dict(nose='long',eye=(88,62,38),blush=0),
  extras=[coat(C_(MIDB,(lambda u,w:(w>.92)|(u<.04)|(u>.96),GOLD)),L=.52,open_=30,flare=4.0,fold=4),lapels(MIDBD),scarf(M('b5523a'),0),clockcase])
CK=CAST['clockmender']; CK['stand']=dict(STRAPS,lean=5); CK['gait']=dict(step=.25,up=.12,lean=9,sway=2,arm=.2); CK['holdw']=lambda i,s:dict(STRAPS)
nop=lambda F:0
def mantel(F,op=0,x=25,cog=0):
    S=F.S; crate(F,G_(F,x,6.4,0),7.4,6.0,10.5); c=G_(F,x,13.0,0); S.box(c+V(0,1.4,0),F.Rp,(6,1.4,10),.4,WALN); S.box(c+V(0,8.5,0),F.Rp,(4.8,7,7.8),1.0,WALN); S.cone(c+V(0,15,0)-F.Rp@V(4.4,0,0),c+V(0,15,0)+F.Rp@V(4.4,0,0),4.6,4.6,WALN)
    f=c+F.Rp@V(-5.0,0,0)+V(0,10,0); f2=c+F.Rp@V(0,0,8.0)+V(0,9.5,0); Q=frame(F.Rp@V(1,0,0),V(0,1,0)); S.ring(f2,Q,5.0,.9,BRASS); S.ell(f2,F.Rp,(4.7,4.7,.9),FACEC); S.cone(f2+F.Rp@V(0,0,1),f2+F.Rp@V(0,3.4,1),.5,.4,LEAD); S.cone(f2+F.Rp@V(0,0,1),f2+F.Rp@V(2.4,-1,1),.5,.4,LEAD)
    for i,(dx,dz,r) in enumerate(((-10,10,2.6),(-6,15,1.9),(-14,15,1.6))): q=G_(F,x+dx,1.0,dz); S.add(5,[*q,*F.Rp[:,0],*F.Rp[:,2],r,.7,1.0],q,r+2,BRASS); [S.ell(q+F.Rp@V(math.cos(t)*(r+.9),0,math.sin(t)*(r+.9)),F.Rp,(.6,.6,.6),BRASS) for t in np.linspace(0,6.28,9)[:-1]]
    w=F.w[1]; D=nrm(f2-w); S.cone(w-D*2.5,w+D*2,.95,.8,WOODL); S.cone(w+D*2,w+D*6.5,.45,.35,STEEL)
    if cog: S.ring(F.w[-1]+V(0,3,0),Q,2.6,.8,BRASS)
kn_=dict(yaw=46,bob=-14,lean=18,hpitch=-14,fR=(-.36,.0,.18),fL=(.30,0,.22),kR=(1,-.6,.25),kL=(1,.5,.25))
def cuckoo(F,out=1):
    b,S=F.b,F.S; R=F.Rc; c=F.C(-b.ch[0]-6.0,b.tl*.50+CLK,0)+R@V(0,27,0); q=c+R@V(3.0*out,4.5+4.5*out,0); S.chain([c+R@V(0,2,0),c+R@V(-1,6,0),q],[.6,.6,.6],STEEL,.1); S.ell(q+V(0,2,0),F.Rp,(3.4,2.6,2.4),M('5f93a5')); S.ell(q+F.Rp@V(3.0,4.2,0),F.Rp,(2.2,2.1,2.0),M('5f93a5')); S.cone(q+F.Rp@V(5,4.3,0),q+F.Rp@V(8,3.6,0),.9,.3,GOLD); S.ell(q+F.Rp@V(4.0,4.8,1.6),F.Rp,(.6,.6,.5),LEAD); S.ell(q+F.Rp@V(4.0,4.8,-1.6),F.Rp,(.6,.6,.5),LEAD); S.tri(q+V(0,2,0)-F.Rp@V(2.4,0,0),q+V(0,4,0)-F.Rp@V(7,0,1.6),q+V(0,2.6,0)-F.Rp@V(7,0,-1.6),.5,M('3f6f84'))
CK['rows']=[('Mends a clock',[P_(kn_,hR=(.78,-.38,.10),eR=(-.4,-.3,1),hL=(.62,-.48,-.06),eL=(-.4,-.2,1),mouth='flat',held=(mantel,)),P_(kn_,hR=(.82,-.34,.04),eR=(-.4,-.3,1),hL=(.62,-.48,-.06),eL=(-.4,-.2,1),eye='wince',mouth='flat',held=(mantel,)),P_(kn_,lean=8,hpitch=-2,hR=(.60,-.56,.10),eR=(-.4,-.3,1),hL=(.62,-.06,.06),eL=(-.2,-1,.6),eye='side',brow=2,mouth='oh',held=(mantel,0,24,1))],'14 14 36'),
 ('Checks the time',[P_(yaw=62,hpitch=-8,hL=(.50,-.24,-.02),eL=(-.3,-1,.7),gL='palm',hR=HIPS['hR'],eR=HIPS['eR'],held=(cwatch,)),P_(yaw=62,hpitch=-2,brow=2,eye='wide',mouth='oh',hL=(.50,-.14,-.02),eL=(-.3,-1,.7),gL='palm',hR=(.30,-.40,.40),eR=(-.4,-1,.5),gR='open',held=(cwatch,))],'50 30'),
 ('Listens to it tick',[P_(yaw=62,htilt=-14,hpitch=-2,eye='shut',mouth='smile',hL=(.42,.18,-.10),eL=(0,-1,.7),gL='palm',hR=(.30,-.60,-.10),eR=(-.6,-.3,1),held=(cwatch,)),P_(yaw=62,htilt=-14,hpitch=-1,eye='side',brow=2,mouth='flat',hL=(.42,.18,-.10),eL=(0,-1,.7),gL='palm',hR=(.30,-.60,-.10),eR=(-.6,-.3,1),held=(cwatch,))],'50 30'),
 ('On the hour!',[P_(yaw=48,lean=8,bob=-1,eye='wince',brow=1,mouth='flat',hR=(.30,.34,.30),hL=(.30,.34,.30),eR=(0,-.2,1),eL=(0,-.2,1),held=(cuckoo,.35)),P_(yaw=48,lean=12,bob=-2,eye='shut',brow=1,mouth='wobble',hR=(.18,.38,.12),hL=(.18,.38,.12),eR=(0,-.2,1),eL=(0,-.2,1),gR='open',gL='open',held=(cuckoo,1.0))],'10 30')]+FEEL()+[('Thinks',think(),'60')]
