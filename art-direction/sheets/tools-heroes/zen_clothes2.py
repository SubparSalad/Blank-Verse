"""Zenobia's second set of clothes: a professor on a walking tour. Short belted jacket, rolled sleeves, tweed knickerbockers, thick mustard socks, a long mustard scarf. Same body, head, staff and poses."""
from zen import *
import zen
JACK=Mat('1f0c1c 401733 632548 86375f a9527a c67a98',bias=.0); JLIN=Mat('2b1512 4a2519 6b3a25'); JACK.lin=JLIN; JCOL=Mat('1c0a18 38142e 5a2344 7c3a5f',bias=.04)
TWEED=Mat('221a18 43352c 6b5744 927a5e b89f7d',bias=.05); SOCK=Mat('5a340f 99611a d0912a edbd4c fbe08a',bias=.1); WOOLY=Mat('5a340f 99611a d0912a edbd4c fbe08a',bias=.08); LINEN=Mat('6d5d58 a3917f d3c3a5 f3e8cb fffbec',bias=.14)
def band(S,c,a,r_,t,m):
    a=nrm(a); x=nrm(np.cross(a,A(.13,.2,1))); S.ring(c,np.array([x,np.cross(a,x),a]).T,r_,t,m)
def ptweed(l,loc,n,info): return l+.10*np.sign(np.sin(loc[:,1]*2.1)*np.sin(np.arctan2(loc[:,2],loc[:,0])*7))
TWEED.pat=ptweed
def pwool(l,loc,n,info): return (l,[(np.abs((loc[:,1] if info is None else loc[:,1]*30)%7-3.5)<.8,JCOL)]) if info is not None else l+.10*np.sign(np.sin(loc[:,1]*2.6))
WOOLY.pat=pwool
def leg2(S,j,s,q):
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; v=kn-ank; g=S.grp(); S.cone(hip,kn,5.3,5.7,TWEED,2,g); S.cone(kn,ank+v*.97,5.7,5.2,TWEED,2,g); band(S,ank+v*.62,v,2.9,1.0,JCOL)
    S.cone(ank+v*.66,ank+v*.18,3.5,2.9,SOCK); band(S,ank+v*.40,v,2.55,.75,LINEN)
    b=S.grp(); S.cone(ank+v*.04,ank,3.4,3.5,BOOT,1,b); pt=q['p'+('R' if s>0 else 'L')]
    f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,up); P=lambda *v_:ank+F@A(*v_)
    S.ell(P(2.2,-2.1,0),F,(6.4,3.9,4.0),BOOT,1.8,b); S.ell(P(6.0,-2.6,0),F,(4.2,3.3,4.0),BOOT,1.4,b); S.box(P(2.8,-5.2,0),F,(7.8,1.0,4.0),.8,SOLE); S.box(P(-2.6,-5.1,0),F,(2.4,1.4,3.5),.6,SOLE)
def build2(p,parts=True):
    S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind'])
    for s in(1,-1): leg2(S,j,s,q)
    S.ell(W(0,.8,0),j.Rp,(5.8,5.4,7.0),TWEED,2)
    # shirt and a knitted waistcoat, then the short jacket
    g=S.grp(); S.ell(C(1.2,16.0,0),j.Rc,(5.4,7.4,6.0),LINEN,3,g); S.ell(C(1.0,7.0,0),j.Rc,(5.6,6.4,6.2),LINEN,3,g); S.ell(C(2.2,22.0,0),j.Rc,(3.9,3.6,3.6),LINEN)
    S.cone(C(.4,22,0),C(1.6,27.4,0),3.0,2.8,SKIN)
    g=S.grp(); S.ell(C(-2.0,17.0,0),j.Rc,(6.2,8.4,8.3),JACK,3,g); S.ell(C(-1.6,8.0,0),j.Rc,(6.2,7.6,7.3),JACK,3,g)
    for s in(1,-1): S.chain([C(1.4,20.5,6.4*s),C(3.4,13.0,5.6*s),C(4.0,4.0,4.6*s)],[2.7,2.5,2.2],JACK,1.6,g)
    # hip-length skirt of the jacket, belt over it
    o=C(-.2,4.6,0); cols=np.linspace(20,340,17); wj=wd*.55
    G,O=skirt(S,j,o,j.Rc,11.5,4,cols,JACK,rad=(6.6,7.6),flare=4.2,side=2.4,wind=wj,tip=1+.05*np.sin(np.arange(17)*1.7),fold=.7,margin=1.3,legr=(5.4,5.6,4.4))
    j.G=G
    S.chain([C(5.6,4.8,3.6),C(3.6,4.7,6.6),C(-1.0,4.6,8.2),C(-5.6,4.8,5.0),C(-7.0,4.9,0),C(-5.6,4.8,-5.0),C(-1.0,4.6,-8.2),C(3.6,4.7,-6.6),C(5.6,4.8,-3.6)],[1.35]*9,LEATH,.3); S.box(C(6.3,4.8,2.6),j.Rc,(.7,1.9,1.7),.4,BRASS)
    for k in range(3): S.ell(C(6.6-.1*k,18.0-3.7*k,.0),j.Rc,(.75,.75,.75),BRASS)
    # turned-down collar
    for s in(1,-1): S.chain([C(-4.8,24.0,2.4*s),C(-1.2,24.8,5.4*s),C(3.4,21.8,5.2*s),C(5.4,16.6,3.8*s)],[1.6,1.9,1.9,.9],JCOL,.7)
    S.chain([C(-4.8,24.0,2.6),C(-5.8,24.2,0),C(-4.8,24.0,-2.6)],[1.6,1.8,1.6],JCOL,.7)
    # the long scarf: twice round the neck, one end far down her back
    S.ring(C(.4,25.0,0),j.Rc@rz(12)@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,5.2,2.4,WOOLY); S.ring(C(.8,26.6,.3),j.Rc@rz(-7)@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,4.5,1.7,WOOLY)
    sp=C(-3.8,25.4,-2.2); sw=wd*1.25+j.Rc[:,0]*-1.6; sd=nrm(np.cross(sw+A(0,-6,.1),A(0,0,1)))*2.6
    strip(S,sp,[A(*(j.Rc@A(-3.4,-.2,-.4)))]+trail(sp,11,3.2,sw,1.6,q['ph']),lambda i:sd*(.85+.03*i),WOOLY)
    e=C(5.0,23.0,2.4); strip(S,e,trail(e,4,3.2,wd*.4,.4,0),j.Rc@A(0,0,2.0),WOOLY)
    # two big patch pockets stuffed with songs
    def pocket(ci,n,seed):
        a,b=G[1,ci],G[3,ci]; out=nrm(np.cross(b-a,G[1,min(ci+1,G.shape[1]-1)]-G[1,ci-1])); out=out*np.sign(out@O[1,ci]+1e-6); dn=nrm(b-a); F=frame(np.cross(-dn,out),-dn); c=(a+b)/2+out*1.2
        S.box(c+dn*.6,F,(4.2,3.6,1.1),.7,JACK); S.box(c-dn*2.6,F,(4.5,1.0,1.4),.5,JCOL); r=np.random.default_rng(seed)
        for k in range(n):
            t=(k-(n-1)/2)*2.6; Q=F@rz(r.uniform(-16,16)-t*3); S.plate(c-dn*(5.6+r.uniform(-1.2,1.2))+F[:,0]*t+out*(.3+.35*(k%2)),Q,[(-2,-3.0),(2,-3.0),(2,3.0),(-2,3.0)],.15,.2,PAPER)
    pocket(4,3,1); pocket(13,2,4)
    # satchel on the far hip, tin cup on the strap
    s0=C(-3.6,24.2,6.4); s1=C(5.6,13.0,-1.4); s2=C(1.6,3.0,-8.8); S.chain([s0,C(3.8,20.0,3.2),s1,s2],[1.0]*4,LEATH,.3); S.chain([s0,C(-7.6,17.0,2.0),C(-6.6,6.0,-6.4),s2],[1.0]*4,LEATH,.3)
    bs=C(-3.4,1.4,-9.8)+wd*.1; nz=j.Rp@A(-.25,0,-1); F=frame(np.cross(A(0,1,0),nz),A(0,1,0)); S.box(bs+A(0,-3,0),F,(5.6,4.6,1.9),1.0,LEATH); S.box(bs+A(0,-.4,0)+nz,F,(5.9,2.6,1.5),.8,COLL); S.box(bs+A(0,-3.4,0)+nz*2.4,F,(.8,1.2,.5),.3,BRASS)
    for k,t in enumerate((-2.8,.2,2.6)): S.plate(bs+A(0,3.2+k%2,0)+F[:,0]*t,F@rz(-t*5),[(-1.9,-3),(1.9,-3),(1.9,3),(-1.9,3)],.15,.2,PAPER)
    # arms: jacket to the elbow, rolled, then white shirt sleeves
    for s,k in((1,'R'),(-1,'L')):
        sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); g=S.grp(); S.ell(sh+j.Rc@A(0,-.6,-.8*s),j.Rc,(4.5,4.5,4.0),JACK,2,g); S.cone(sh,sh+(el-sh)*.72,3.9,3.7,JACK,2,g)
        band(S,sh+(el-sh)*.98,el-sh,3.1,1.25,JCOL); S.cone(sh+(el-sh)*.9,el,3.2,3.2,LINEN,.5); S.cone(el,w-a*4.6,3.2,3.5,LINEN,.5); band(S,w-a*2.6,a,2.5,1.05,SOCK); S.cone(w-a*3,w-a*1.2,2.3,2.2,SKIN); hand(S,w,j.ad[s],SKIN,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
    head(S,j.hc,j.Rh,q)
    if q['wpn'] is not None:
        gp,d,*r=q['wpn']; gp=j.wr[{'R':1,'L':-1}[gp]] if isinstance(gp,str) else A(*gp); f=A(*r[0]) if r else A(0,0,1); rp,_=staff(S,gp,A(*d),f,back=r[1] if len(r)>1 else 46); ribbon(S,rp,wd,q['pel'][1]); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
def shot(p,layers=False,**k): return shoot(build2,FACE,p,layers,**k)
if __name__=='__main__':
    import sys,out,zen_acts as Z,zen_styles as Y
    a=sys.argv[1]; T='Zenobia, walking clothes'; O_='scratch/w/s3/out/zenobia-clothes-2'; col=(130,44,86); n=len(Z.BATTLE)
    if a=='look':
        R={r[0]:r[1] for r in Z.BATTLE+Z.TOWN}; f=lambda k,i:[v for n_,v in R.items() if n_.startswith(k)][0][i]
        L=[f('Stand down',0),f('Stand, half turned',0),f('Stand side',0),f('Stand up',0),f('Ready',0),Y.STYLE2[1][1][0],Y.STYLE3[1][1][0],f('Run',0),Z.JAB[2],Z.SPIN[1],f('Knocked down',2),f('Sit',0)]
        out.preview(shot,[('look',L,'')],int(sys.argv[2]),4,(20,6,180,166))
    elif a=='1': out.make(shot,Z.BATTLE+Z.TOWN,O_+'/style-1',[(T+', in battle',range(n)),(T+', in town',range(n,n+len(Z.TOWN)))],col)
    elif a=='2': out.make(shot,Y.STYLE2,O_+'/style-2',[(T+', style 2',range(len(Y.STYLE2)))],col)
    elif a=='3': out.make(shot,Y.STYLE3,O_+'/style-3',[(T+', style 3',range(len(Y.STYLE3)))],col)
