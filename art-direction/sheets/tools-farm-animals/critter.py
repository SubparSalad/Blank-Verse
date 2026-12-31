"""Farm and village animals: one four-legged body that can stand, sit, curl, roll over and fold its legs.
Units are pixels at zoom 1. x forward, y up, z to the viewer, soles at y=0. Same renderer and light as everyone else.
A pose is a dict laid over P0. Angles are in the world, not in the body, so a head keeps looking where you point it when the body tips."""
from quad import *
CD=lambda d:math.cos(math.radians(d)); SD_=lambda d:math.sin(math.radians(d))
P0=dict(dx=0,dy=0,piv=0,pitch=0,roll=0,flex=0,bend=0,arch=0,tl=1.,          # body: where, tilt, spine up/down, spine sideways
        FN=(0,0),FF=(0,0),HN=(0,0),HF=(0,0),wide=0,                          # feet: near/far, front/hind: (forward, lift, fold, paw)
        ne=45,ns=0,nl=1.,hp=-10,hs=0,hr=0,jaw=0,ear=0,e1=None,e2=None,eye='open',  # neck, head, ears, face
        tail='up',ta=0,tk=0,root=None,amt=0)
def loc(a,b,pts):
    """points given in frame a, told to frame b"""
    return [b.inv(a.P(p)) for p in pts]
def banded(n,T,r0,r1,ms,k=12,b=2,smooth=.5):
    """a tail in bands: ms are the coats in turn, b segments each"""
    q=spline(T,k); g=n.grp(); [n.cone(q[i],q[i+1],r0+(r1-r0)*i/k,r0+(r1-r0)*(i+1)/k,ms[(i//b)%len(ms)],smooth,g) for i in range(k)]
def hoof(f,g,m,r=2.2,sole=4.,split=True,past=1.6,mp=None):
    """pastern leaning forward into a hoof; soles at y=0"""
    f.cone((0,sole,0),(1.0,r*1.0,0),past,past*1.05,mp or m,.6,g if mp else None)
    if split: [f.cone((.5,r*1.15,z*r*.42),(1.7,r*.66,z*r*.55),r*.62,r*.66,m,.25) for z in(1,-1)]
    else: f.cone((.6,r*1.5,0),(1.7,r*.95,0),r*.85,r*1.05,m,.3); f.disc((1.7,.5,0),(0,1,0),r*1.3,.45,m,.3,.3)
class Crit:
    H=24; HH=24; LEN=12                      # height of shoulder and hip centres, half the trunk
    trunk=[(-12,0,6,6,5),(-4,0,7,5.4,4.6),(4,0,7,5.8,4.8),(11,0,6,6.4,4.9)]; tk_=4.
    sh=(-.5,-2,3.0); hj=(-.5,-1,3.0)         # leg roots, from the shoulder and hip centres
    fl=(8.5,8.5,3.5); hl=(10,9.5,6.8); rf=(2.7,2.0,1.5,1.4); rh=(4.4,2.4,1.6,1.4); hk=24; sole=1.4; fpole=(-1,.1,0); hpole=(1,.15,.12)
    nk=(2.5,2.5,8.5,4.8,3.8); nup=.12        # neck: base from the shoulder centre, length, radius at base and head
    tails=dict(up=[(0,0,0),(-6,1,0),(-10,8,0),(-10,17,0)]); tr=(1.8,1.3); troot=(-5,2.6,0)
    COAT=LEGM=NECKM=TAILM=None; cell=(96,80); gp=(46,14); zoom=1.; ln=(3.2,1.8); st={}; cam=12
    def __init__(s,coat=None): s.c=coat; s.dress(coat)
    def dress(s,c): pass
    def paw(s,n,f,g,front,fold): pass
    def head(s,h,q): pass
    def coat(s,n,q): pass
    def tailf(s,n,q): n.curve(q['T'],s.tr[0],s.tr[1],s.TAILM or s.COAT,10,.6)
    # ---- one posed body
    def build(s,p,S=None):
        q=dict(P0); q.update(s.st); q.update(p); n=N(S) if q['root'] is None else N(S,q['root'][0],q['root'][1]); S=n.S; q['n']=n; L=s.LEN*q['tl']
        bp=math.degrees(math.atan2(s.H-s.HH,2*L)); u0=q['piv']*L; R=rz(bp+q['pitch'])@rx(q['roll'])
        o=A(u0*CD(bp),(s.H+s.HH)/2+u0*SD_(bp),0)+A(q['dx'],q['dy'],0)-R@A(u0,0,0); B=n.at(o,R); q['B']=B
        def F(u):
            """the slice of the body at u along the spine; its own x still counts along the spine, so patterns run through bends"""
            u=u*q['tl']; Rr=lambda v:ry(-q['bend']*v/L/2)@rz(-q['flex']*v/L/2); p_=np.zeros(3)
            for i in range(6): p_=p_+Rr(u*(i+.5)/6)[:,0]*u/6
            p_=p_+A(0,q['arch']*max(0,1-(u/L)**2),0); return B.at(p_,Rr(u)).at((-u/q['tl'],0,0))
        q['F']=F; g=S.grp(); q['g']=g
        for u,dy,rx_,ry_,rz_ in s.trunk: F(u).ell((u,dy,0),(rx_,ry_,rz_),s.COAT,s.tk_,g)
        C,Hf=F(s.LEN),F(-s.LEN); q['C'],q['Hf']=C,Hf
        for k,z,front in (('FN',1,1),('HN',1,0),('FF',-1,1),('HF',-1,0)): s.leg(n,q,k,z,front,(C if front else Hf).P(A((s.LEN if front else -s.LEN),0,0)+A(*(s.sh if front else s.hj))*A(1,1,z)))
        # neck and head
        nx,ny,NL,r0,r1=s.nk; NL*=q['nl']; nb=n.inv(C.P((s.LEN+nx,ny,0))); d=A(CD(q['ne'])*CD(q['ns']),SD_(q['ne']),CD(q['ne'])*SD_(q['ns'])); hd=nb+d*NL; g3=g if s.NECKM is None else S.grp()
        cx=n.inv(C.P((s.LEN+nx-4,ny-1.5,0))); mid=nb+d*NL*.45+n.inv(n.o+C.D((0,1,0)))*NL*s.nup; q['nb'],q['hd'],q['nd']=nb,hd,d; s.neck(n,q,[cx,mid,hd],r0,r1,g3)
        h=n.at(hd,ry(-q['hs'])@rz(q['hp'])@rx(q['hr'])); q['h']=h; q['e1']=q['ear'] if q['e1'] is None else q['e1']; q['e2']=q['ear'] if q['e2'] is None else q['e2']; s.head(h,q)
        # tail: control points in the hip's own frame, turned by ta (up) and swung by tk (sideways)
        T=q['tail']; T=s.tails[T] if isinstance(T,str) else T; c,sn=CD(q['ta']),SD_(q['ta']); T=[A(*t) for t in T]; k=len(T)-1
        T=[A(t[0]*c-t[1]*sn,t[0]*sn+t[1]*c,t[2]+q['tk']*(i/k)**1.4*6) for i,t in enumerate(T)]; q['T']=[n.inv(Hf.P(A(-s.LEN,0,0)+A(*s.troot)+t)) for t in T]
        if q.get('tw'): q['T']=[q['T'][0]]+[A(*t) for t in q['tw']]          # or laid by hand on the ground
        s.tailf(n,q); s.coat(n,q); s.tack(n,q); return n
    def tack(s,n,q):
        """empty on purpose: harness, saddle, baskets. q['F'](u) is the slice of the body at u along the spine, q['h'] the head, q['nb'] q['hd'] the neck's ends"""
    ndeep=0
    def neck(s,n,q,P,r0,r1,g):
        """drawn in the chest's frame, so its coat joins up; ndeep makes it taller than wide"""
        C=q['C']; m=s.NECKM or s.COAT
        if not s.ndeep: C.curve(loc(n,C,P),r0*1.12,r1,m,6,2.2,g); return
        z=A(-SD_(q['ns']),0,CD(q['ns'])); up=nrm(np.cross(z,q['nd'])); 
        for k in(1,-1): C.curve(loc(n,C,[P[0]+up*k*s.ndeep*1.2,P[1]+up*k*s.ndeep,P[2]+up*k*s.ndeep*.45]),r0*1.05,r1,m,6,3.0,g)
        q['crest']=[P[0]+up*(s.ndeep*1.2+r0*1.0),P[1]+up*(s.ndeep+(r0+r1)/2),P[2]+up*(s.ndeep*.45+r1)]; q['nup']=up
    def leg(s,n,q,k,z,front,rootw):
        v=q[k]; m=s.LEGM or s.COAT; j=n.inv(rootw); g=n.grp(); L=s.fl if front else s.hl; r=s.rf if front else s.rh
        if v and v[0]=='j':                                                       # joints given by hand, from the ground under the leg's root
            O=A(j[0],0,j[2]); Z=A(1,1,z); k1,k2,ft=[O+A(*x)*Z for x in v[1:4]]; pp=v[4] if len(v)>4 else 0; up=ft+rz(pp)@A(0,s.sole,0)
        else:
            fx,fy=v[0],v[1]; b=v[2] if len(v)>2 else 0; up=A(j[0]+fx,fy+s.sole,j[2]*(1.0+q['wide'])+z*q['wide']*2+(v[4]*z if len(v)>4 else 0))
            t=b if front else -(s.hk+b); k2=up+A(SD_(t)*L[2],CD(t)*L[2],0)
            k1,k2b=ik(j,k2,L[0],L[1],A(*s.fpole)*A(1,1,z) if front else A(*s.hpole)*A(1,1,z)); up=up+(k2b-k2); k2=k2b
            pp=v[3] if len(v)>3 and v[3] is not None else ((-b*.8 if front else min(0,(s.hk+b)*.95)) if fy>1.2 else 0)
        Rp=rz(pp); ft=up-Rp@A(0,s.sole,0); s.limb(n,j,k1,k2,up,r,m,g,front,q,k); s.paw(n.at(ft,Rp),g,front,q,k); q['f'+k]=ft; q['k'+k]=k2
    def limb(s,n,j,k1,k2,up,r,m,g,front,q,k):
        n.cone(j,k1,r[0]*1.2,r[1]*1.12,m,2.2,g); n.cone(k1,k2,r[1]*1.05,r[2],m,1.3,g); n.cone(k2,up,r[2],r[3],m,.8,g)
    # ---- drawing
    def D(s,yaw=20,cam=None,post=None,**k):
        """cam is the camera's tilt; `pitch` belongs to the pose"""
        def f():
            im=render(s.build(k),yaw=yaw,pitch=s.cam if cam is None else cam,size=s.cell,foot=s.gp,zoom=s.zoom,flip=False,line=s.ln); return post(im) if post else im
        return f
    # ---- walks. One stride is four drawings: reach, pass, reach, pass
    stride=6; lift=4.5; bob=.7; SIDE=20; DOWN=76; UP=-104
    def walk(s,yaw,**k):
        a=dict(s.st,**(dict(hs=90-yaw) if 60<yaw<90 else {})); a.update(k); e=s.stride; l=s.lift; ne=a.get('ne',45); ta=a.get('ta',0); b=s.bob
        P=[dict(FN=(e,0,-6),FF=(-e,.6,22),HN=(-e,.6,-16),HF=(e,0,4),dy=-b,ne=ne-2,ta=ta-3,bend=3),dict(FN=(0,0),FF=(1,l,55),HN=(1.5,l,-34),HF=(0,0),dy=b*.8,ne=ne+1),
           dict(FN=(-e,.6,22),FF=(e,0,-6),HN=(e,0,4),HF=(-e,.6,-16),dy=-b,ne=ne-2,ta=ta+3,bend=-3),dict(FN=(1,l,55),FF=(0,0),HN=(0,0),HF=(1.5,l,-34),dy=b*.8,ne=ne+1)]
        return [s.D(yaw,**dict(a,**p)) for p in P]
    gal=1.; rx_=1.
    def run(s,yaw,**k):
        """gallop: stretched, front lands, folded, gathered, reaching"""
        a=dict(s.st); a.update(k); g=s.gal; r=s.rx_*s.H/20; f=s.H/22
        P=[dict(pitch=3,dy=1,FN=(14*r,5*f,-24),FF=(17*r,8*f,-30),HN=(-19*r,5*f,-74),HF=(-16*r,2.5*f,-66),flex=-6),
           dict(pitch=-6,dy=-2,FN=(1*r,0,0),FF=(9*r,.5,-10),HN=(-15*r,11*f,-92),HF=(-18*r,13*f,-98),flex=-4),
           dict(pitch=-6,dy=1.5,FN=(-10*r,3*f,58),FF=(-5*r,1,34),HN=(4*r,8*f,-26),HF=(9*r,7*f,-6),flex=18),
           dict(pitch=5,dy=.5,FN=(-1*r,9*f,85),FF=(4*r,8*f,78),HN=(10*r,1,14),HF=(14*r,0,16),flex=24),
           dict(pitch=10,dy=2,FN=(9*r,11*f,50),FF=(14*r,12*f,26),HN=(-4*r,0,-14),HF=(-9*r,0,-26),flex=6)]
        return [s.D(yaw,**dict(a,**dict(p,pitch=p['pitch']*g,dy=p['dy']*g))) for p in P]
def town(s,face={},side={},idle={},run={},walk={},T=('40 40 6','40 40 6','40 40','7 7 7 7','5 5 5 5 5')):
    """the rows every animal has: stand and walk three ways, and run"""
    D=s.D; W=s.SIDE; f=dict(hs=90-s.DOWN,**face); br=dict(dict(dy=-.6,ear=.12,tk=.8),**idle)
    R=[('Stand down',[D(s.DOWN,**f),D(s.DOWN,**dict(f,**br)),D(s.DOWN,**dict(f,eye='shut'))],T[0]),('Stand side',[D(W,**side),D(W,**dict(side,**dict(br,tk=0,ta=side.get('ta',s.st.get('ta',0))+5))),D(W,**dict(side,eye='shut'))],T[1]),('Stand up',[D(s.UP),D(s.UP,**dict(br,tk=1.4))],T[2]),
       ('Walk down',s.walk(s.DOWN,**walk),T[3]),('Walk side',s.walk(W,**walk),T[3]),('Walk up',s.walk(s.UP,**walk),T[3])]
    if run is not None: R.append(('Run',s.run(W,**run),T[4]))
    return R
def main(mod,key,title,cls,rows,colour,coats,**kw):
    """python3 cat.py x   look at every row    python3 cat.py go   make and save the sheet"""
    import sys,farmsheet as f,lay; a=sys.argv[1:]
    if 'x' in a:
        s=cls(coats[0]); P=rows(s); it=iter(lay.pool([p for _,F,_ in P for p in F])); R=[(n,[next(it) for _ in F],t) for n,F,t in P]; print(f.layout(R,title,'',colour,2,f'scratch/{key}.png'),'edge',f.edge(R))
        for n,F,t in R: assert len(F)==len(t.split()),n
    if 'go' in a: f.make(key,title,cls,rows,colour,coats,**kw); f.ship(key)
def cone_ear(h,a,d,L,w,m,inner=None,flat=1.):
    """a pointed ear with a lit inside that faces forward and out"""
    a,d=A(*a),nrm(A(*d)); z=1 if a[2]>0 else -1; h.chain([a,a+d*L*.55,a+d*L],[w,w*.72,.3],m,.3)
    if inner: f=nrm(A(.9,.1,.45*z)); h.chain([a+f*w*.62+d*L*.1,a+f*w*.55+d*L*.6],[w*.5,.25],inner,.2)
def leaf(h,a,d,face,L,w,m,inner=None,droop=0,th=.8,g=None):
    """a flat ear or leaf: root a, runs along d, broad side faces `face`"""
    a,d=A(*a),nrm(A(*d)); f=nrm(A(*face)-d*np.dot(A(*face),d)); R=np.array([np.cross(d,f),d,f]).T; pts=[(-.35,0),(-.85,.28),(-1,.52),(-.7,.8),(0,1),(.7,.8),(1,.52),(.85,.28),(.35,0)]
    h.plate(a,R,[(x*w,y*L) for x,y in pts],th*.35,th*.65,m,.4,g)
    if inner: h.plate(a+f*th*.75,R,[(x*w*.62,y*L*.86+.4) for x,y in pts],.15,.25,inner,.1)
def peep(h,pos,out,kind,iris='4a3020',white='fff6e0',lid='1c1014',big=0):
    """small animal eyes that also read from the front. big=1: three rows"""
    B=dict(open=['kk','iw'],shut=['..','kk'],angry=['k.','ik'],wide=['wk','kw'],happy=['.k','k.'],soft=['kk','ki'],side=['kk','ki'],half=['kk','kk'],up=['iw','kk'],down=['..','ik'])
    G=dict(open=['.kk','kiw','kii'],shut=['...','...','kkk'],angry=['k..','kik','.ii'],wide=['www','wkw','wkw'],happy=['.k.','k.k','...'],soft=['kkk','kiw','.kk'],half=['...','kkk','kii'],up=['kiw','kii','...'],down=['...','kkk','kiw'],side=['.kk','kiw','kii'])
    for z in(1,-1): h.stamp(A(pos[0],pos[1],pos[2]*z),A(out[0],out[1],out[2]*z),(G if big else B)[kind],{'k':lid,'i':iris,'w':white})
def folds(H,front=7.,hind=8.,z=1.6,one=True,k=1.):
    """hoofed animals lie on folded knees; one front leg may stretch out. k scales the joints with the size of the animal"""
    a=('j',(-1.5*k,5*k,z*.4),(front,2.4*k,z),(1.5*k,.6*k,z*.7),-150); b=('j',(-1.5*k,5*k,z*.4),(front*.9,2.4*k,z*.6),(front*1.75,.2,z*.6),0)
    h=('j',(hind,6.4*k,z*1.2),(-1.0*k,3.0*k,z*2.2),(hind*.92,.3,z*2.0),0); return dict(FN=a,FF=b if one else a,HN=h,HF=h)
def side(w,H,z=0,r=-82): 
    """root frame for lying flat on the flank, legs toward us"""
    return (A(0,w,H*.9+z),rx(r))
def back(H,w,r=176): return (A(0,H+w,0),rx(r))
def merge(*d): r={}; [r.update(x) for x in d]; return r
def HELD(f): return lambda:held(f())
def look(fs,out='scratch/s.png',z=5,cols=5):
    import lay; ims=lay.pool(fs); return show(ims,out,z,cols)
