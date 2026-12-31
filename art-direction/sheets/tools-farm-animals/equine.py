"""What horse and donkey share: the long head, one solid hoof, hair along the crest, a tail of hair, and the ways they rest."""
from critter import *
def blaze(k,x0=3.5,w=1.5,snip=True): return lambda q:(np.abs(q[:,2])<w*k*(1+.35*np.sin(q[:,0]*.5)))&(q[:,1]>-1*k)&(q[:,0]>x0*k)&((q[:,0]<20*k)|snip)
class Equine(Crit):
    K=1.; earL=8.5; earW=2.5; MUZ=None; HAIR=None; HOOF=Mat('1c1614 3a302a 5c4e42 84725e'); SOCK=(None,None); sockh=.45; iris='6a3a1c'; lash='0c080a'; hooft=1.; hd_=(1.,1.)
    def limb(s,n,j,k1,k2,up,r,m,g,front,q,k):
        """muscle above, bone and a knuckle at the knee, a sock below if it has one"""
        n.cone(j,k1,r[0]*1.25,r[1]*1.15,s.COAT,3.2,g); n.cone(k1,k2,r[1]*1.12,r[2]*1.08,m,1.6,g); n.ell(k2,r[2]*1.22,m,1.2,g); so=s.SOCK[0 if front else 1]
        if so: mid=k2+(up-k2)*(1-s.sockh); n.cone(k2,mid,r[2]*1.0,r[3]*.98,m,.8,g); n.cone(mid,up,r[3]*1.0,r[3]*1.12,so,.5,g)
        else: n.cone(k2,up,r[2]*1.0,r[3],m,.8,g)
        n.ell(up,r[3]*1.25,so or m,.8,g)
    feather=0
    def paw(s,f,g,front,q,k):
        so=s.SOCK[0 if front else 1]; m=so or s.LEGM or s.COAT; hoof(f,g,s.HOOF,3.7*s.K*s.hooft,s.sole,False,2.5*s.K,m)
        if s.feather:       # long hair over the hoof, swinging behind it
            r=np.random.default_rng(5)
            for a in np.linspace(0,2*math.pi,11,False): d=A(math.cos(a)*.9-.25,-1.0,math.sin(a)*.9); f.chain([(-.4+math.cos(a)*1.6*s.K,s.sole+2.0*s.K,math.sin(a)*1.6*s.K),A(-.2,s.sole+2.0*s.K,0)+d*A(3.8,3.4+r.uniform(0,1),3.8)*s.K,A(-.4,s.sole+2.0*s.K,0)+d*A(4.6,6.2+r.uniform(0,1),4.6)*s.K],[1.7*s.K,1.5*s.K,.5],so or s.LEGM,.8,g)
    def head(s,h,q):
        K=s.K*s.hd_[0]; E=lambda *a:tuple(x*K for x in a); w=s.hd_[1]; g=h.grp(); M=s.HEADM; Z=s.MUZ or M
        h.ell(E(2.2,-.6,0),E(8.0,7.8,5.2*w),M,2.4*K,g); h.cone(E(4,1.6,0),E(19,-.6,0),5.0*K,3.7*K,M,2.2*K,g); h.ell(E(21.4,-1.2,0),E(4.3,4.0,3.9),Z,1.6*K,g)
        j=h.at(E(4,-3.4,q.get('chew',0)*1.0),rz(-q['jaw'])); j.cone((0,0,0),E(10,-.6,0),3.6*K,2.6*K,M,2.0*K); j.cone(E(10,-.6,0),E(16.6,-.4,0),2.7*K,2.4*K,Z,1.0*K)
        if q['jaw']>8: j.cone(E(6,1.8,0),E(16.4,1.5,0),1.9*K,1.7*K,MOUTH); j.cone(E(15.6,2.2,0),E(17.2,2.2,0),1.5*K,1.3*K,Mat('b0a080 e0d4b4 fbf4dc',bias=.2)); h.cone(E(20,-4.0,0),E(22.4,-4.0,0),1.5*K,1.3*K,Mat('b0a080 e0d4b4 fbf4dc',bias=.2))
        for z in(1,-1): h.stamp(A(*E(24.0,.2,2.9*z)),(.62,.25,.72*z),['nn','n.'] if K>.85 else ['nn'],{'n':'140c0e'},3)
        for z,e in((1,q['e1']),(-1,q['e2'])): cone_ear(h,E(-1.6,5.6,2.9*z),(-.52-e*.75,1-max(0,e)*.72,(.30+q.get('flap',0))*z),s.earL*K,s.earW*K,s.EARM,s.EARIN)
        peep(h,E(8.0,3.3,4.7*w),(.42,.28,.86),q['eye'],iris=s.iris,white='fff4e0',lid=s.lash,big=1)
        s.forelock(h,q,K)
    def forelock(s,h,q,K): pass
    mane=(9.,2.2)
    def crest(s,n,q,k=14):
        """hair along the crest, falling to the near side; wind lifts and streams it"""
        P=spline(q['crest'],k); up,d=q['nup'],q['nd']; w=q.get('wind',0); L,r=s.mane; rg=np.random.default_rng(7); g=n.grp(); sd=nrm(np.cross(d,up)); sd=sd*(1 if sd[2]>-.2 else -1); r0,r1=s.nk[3],s.nk[4]; K=s.K
        lo=max(0,min(1,(30-q['ne'])/60)); k=int(k*(1+.5*lo)); P=spline(q['crest'],k); L*=1-.25*lo
        for i in range(k+1):
            t=i/k; R=r0*(1-t)+r1*t; p=P[i]+up*(.9-1.1*lo)*K; l=L*rg.uniform(.85,1.18)*(.72+.45*math.sin(math.pi*min(1,t+.15))); back=-d*(.10+w*.9); dn=lambda h,o:-up*h*(1-w*.9)+sd*o*(1-w*.55)
            n.chain([p,p+dn(R*.26,R*.66+1.3*K)+back*l*.30+up*(.8-.7*lo)*K,p+dn(R*.30+l*.45,R*1.0+2.3*K)+back*l*.7+up*w*2.2,p+dn(R*.30+l*.95,R*1.02+2.0*K)+back*l*1.15+up*w*rg.uniform(1,3.5)],[r*.9,r,r*.85,.4],s.HAIR,.7,g if i%3 else n.grp())
    def tailhair(s,n,q,r=2.6,k=12,n_=7,fork=2.4):
        """a tail of separate locks, narrow at the dock, full in the middle, ending at different lengths"""
        T=q['T']; rg=np.random.default_rng(4); m=len(T)-1
        for j in range(n_):
            a=j/n_*2*math.pi; e=1-rg.uniform(0,.22)*(j>1); o=A(math.cos(a)*.75,math.sin(a)*.35,math.sin(a))*r*.9; c=spline(T,40); c=c[:int(40*e)+1]; c=[c[int(round(i*(len(c)-1)/k))] for i in range(k+1)]
            P=[p+o*(.25+fork*.55*math.sin(math.pi*min(.75,i/k*.8))) for i,p in enumerate(c)]; n.chain(P,[r*(.62+.42*math.sin(math.pi*min(1,(i/k)*.95))) if i<k else .35 for i in range(k+1)],s.HAIR,.7,n.grp())
def rest(s):
    """poses every horse and donkey shares, sized to the animal"""
    f=s.H/56; m=merge; top=s.trunk[1][3]
    lie=lambda **a:m(dict(dy=-(s.HH-top-.6*f),ne=52,**folds(s.H,17*f,19*f,3.2*f,True,1.95*f)),a)
    graze=lambda **a:m(dict(ne=-58,hp=-70,nl=s.reach,pitch=-4,dy=-1.5*f,FN=(9*f,0,-8),FF=(-7*f,0,12),HN=(-3*f,0),HF=(4*f,0)),a)
    flat=lambda **a:m(dict(root=side(s.trunk[1][4]*.98,s.H,3*f,-80),FN=(16*f,7*f,10),FF=(6*f,3*f,46),HN=(12*f,6*f,10),HF=(-3*f,3*f,-20),ne=8,hp=-8,ns=-4,eye='shut',ear=.3),a)
    rear=lambda **a:m(dict(piv=-1,pitch=50,dy=-7*f,dx=-4*f,HN=(-3*f,0,14),HF=(7*f,0,14),FN=(20*f,34*f,96),FF=(26*f,42*f,74),ne=78,hp=-30,ear=.4,ta=-20,wind=.3),a)
    buck=lambda **a:m(dict(piv=1,pitch=-34,dy=-3*f,FN=(4*f,0,-6),FF=(-3*f,0,10),HN=(-34*f,34*f,-120),HF=(-30*f,39*f,-116),ne=-4,hp=-40,ear=.9,ta=40,wind=.5),a)
    def trot(yaw,**a):
        e,l=13*f,11*f; P=[dict(FN=(e*.7,l,58),HF=(e*.7,l*.7,-20),FF=(-e,l*.35,40),HN=(-e,l*.4,-40),dy=3.4*f,pitch=1),dict(FN=(e*.75,0,-10),HF=(e*.6,0,2),FF=(-e*.2,l*1.1,84),HN=(-e*.1,l*.8,-44),dy=-1*f)]
        P+=[{dict(FN='FF',FF='FN',HN='HF',HF='HN').get(k,k):v for k,v in p.items()} for p in P]; return [s.D(yaw,**dict(m(s.st,a),**p)) for p in P]
    return f,m,lie,graze,flat,rear,buck,trot
def rollpose(s,f,sw=0):
    J=lambda a,b,c,p:('j',(a[0]*f,a[1]*f,3*f),(b[0]*f,b[1]*f,3*f),(c[0]*f,c[1]*f,3*f),p)
    return dict(FN=J((4,30),(16,22),(8,10+sw),130),FF=J((3,28),(13,16),(4,8-sw),150),HN=J((13,30),(1,19),(12,8-sw),150),HF=J((11,28),(-2,20),(6,8+sw),160),ne=-16,hp=4,hs=-10,pitch=-11,eye='happy',jaw=10,ear=.2)
