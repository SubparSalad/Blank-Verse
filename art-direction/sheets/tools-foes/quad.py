"""Four-legged bodies. Units are pixels at zoom 1. x forward, soles at y=0."""
from pal import *
class Q:
    """sizes and hooks of one species"""
    H=33; HH=33; LEN=17      # shoulder height, hip height, half length of the trunk
    rch=(9.5,10.5,7.6); rhip=(7.8,8.2,6.6); waist=5.6
    fl=(11,12,5); hl=(12,11.5,9.5); rf=(3.6,2.5,1.9,1.7); rh=(5.4,3.0,2.0,1.8); sw=5.0; hw=4.6
    neck=(15,6.6,4.8); COAT=None; LEGM=None; paw=(3.6,2.1,2.7); PAW=None
    nk=(40,); tail=[(0,0,0),(-6,3,0),(-12,2,0),(-17,6,0)]; tr=(2.4,.8)
    eyew=(255,248,232)
    def head(s,h,q): pass
    def coat(s,B,q): pass
    def foot(s,n,p,f,g,q,front): n.ell(p+A(1.2,1.6,0),s.paw,s.PAW or s.COAT,.8,g); [n.cone(p+A(2.6,1.0,z),p+A(4.4,.7,z*1.15),.9,.55,s.PAW or s.COAT,.2,g) for z in(-1.4,0,1.4)]
P0=dict(dx=0,dy=0,pitch=0,roll=0,hip=0,arch=0,FN=(3,0),FF=(-2,0),HN=(-3,0),HF=(3,0),neck=48,hp=-14,hy=0,hr=0,jaw=0,tail=0,tk=0,eye='open',ear=0,nlen=1,twist=0,amb=1,wide=0,face=None)
def quad(s,p,S=None):
    """FN, FF, HN, HF: near and far feet, forward shift and lift (lift may bring a bend)"""
    q=dict(P0); q.update(p); n=N(S); S=n.S; B=n.at((q['dx'],s.H*.5+s.HH*.5+q['dy'],0),rz(q['pitch'])@rx(q['roll'])); q['B']=B; q['n']=n
    d=(s.H-s.HH)/2; ch=A(s.LEN,d-4,0); hp=A(-s.LEN+q['hip'],-d-3.4,0); mid=A(0,-2.4+q['arch'],0); Bh=B.at(hp,ry(q['twist'])); q['Bh']=Bh
    g=S.grp(); q['g']=g; B.ell(ch,s.rch,s.COAT,3,g,rz(-12)); Bh.ell((0,0,0),s.rhip,s.COAT,3,g,rz(8)); B.cone(ch+A(-4,.6,0),mid,s.rch[1]*.80,s.waist,s.COAT,4,g); B.cone(mid,hp+A(3,.6,0),s.waist,s.rhip[1]*.85,s.COAT,4,g)
    for k,z,front in(('FN',1,1),('HN',1,0),('FF',-1,1),('HF',-1,0)):
        fx,fy=q[k][:2]; bend=q[k][2] if len(q[k])>2 else 0; w=(s.sw if front else s.hw)*z; base=(s.LEN-1 if front else -s.LEN-1.5); foot=A(q['dx']+base+fx,fy,w*(1.05+q['wide']))
        root=(B.P(ch+A(-1,-1.5,w)) if front else Bh.P((-1,-.6,w))); L=s.fl if front else s.hl; R=s.rf if front else s.rh; m=s.LEGM or s.COAT; g2=S.grp()
        if front:
            t=math.radians(bend); an=foot+A(-math.sin(t)*L[2]*1.0-.6,math.cos(t)*L[2]+1.6,0); el,an=ik(root,an,L[0],L[1],(-1,.1,0)); n.cone(root,el,R[0]*1.25,R[1]*1.1,m,2.0,g2); n.cone(el,an,R[1]*1.05,R[2],m,1.4,g2); foot=an+A(math.sin(t)*L[2]+.6,-math.cos(t)*L[2]-1.6,0); n.cone(an,foot+A(0,1.8,0),R[2],R[3],m,.8,g2)
        else:
            t=math.radians(24+bend); an=foot+A(-math.sin(t)*L[2],math.cos(t)*L[2]+1.4,0); kn,an=ik(root,an,L[0],L[1],(1,.15,.12*z)); n.cone(root,kn,R[0]*1.2,R[1]*1.15,m,2.4,g2); n.cone(kn,an,R[1]*1.05,R[2],m,1.4,g2); foot=an-A(-math.sin(t)*L[2],math.cos(t)*L[2]+1.4,0); n.cone(an,foot+A(0,1.8,0),R[2],R[3],m,.8,g2)
        s.foot(n,foot,bend,g2,q,front); q['f'+k]=foot
    # neck and head
    a=math.radians(q['neck']); nb=ch+A(3.2,3.2,0); L,r0,r1=s.neck; L*=q['nlen']; hd=nb+A(math.cos(a)*L,math.sin(a)*L,math.sin(math.radians(q['hy']))*3); g3=S.grp(); B.curve([nb+A(-4,-1,0),nb+A(math.cos(a)*L*.4,math.sin(a)*L*.55,0),hd],r0*1.15,r1,s.COAT,6,2.2,g); q['nb'],q['hd']=nb,hd
    h=N(S,B.P(hd),ry(-q['hy'])@rz(q['hp'])@rx(q['hr'])); q['h']=h; s.head(h,q); s.coat(B,q)
    # tail
    T=[A(*t) for t in s.tail]; c,sn=_cs2(q['tail']); T=[A(t[0]*c-t[1]*sn,t[0]*sn+t[1]*c,t[2]+q['tk']*(i/len(T))**1.5*6) for i,t in enumerate(T)]; q['T']=[Bh.P(A(-s.rhip[0]*.82,2.6,0)+t) for t in T]; s.tailf(n,q)
    return n
def _cs2(d): return math.cos(math.radians(d)),math.sin(math.radians(d))
def tailf(s,n,q): n.curve(q['T'],s.tr[0],s.tr[1],s.COAT,8,.8)
Q.tailf=tailf
def locks(B,rows,m,seed=1,k=.4,jit=.18):
    """tufts: each (base, direction, length, width)"""
    r=np.random.default_rng(seed)
    for b,d,L,w in rows: b=A(*b); d=nrm(nrm(d)+r.normal(0,jit,3)); L*=r.uniform(.82,1.18); B.chain([b,b+d*L*.5,b+d*L+A(0,-L*.08,0)],[w,w*.72,.2],m,.3)
def eye(h,pos,out,kind,iris='4a3020',white='fff6e0',size=2,lid='1c1014'):
    """two-pixel animal eye, both sides"""
    for z in(1,-1):
        p=A(pos[0],pos[1],pos[2]*z); o=A(out[0],out[1],out[2]*z); P_={'k':lid,'i':iris,'w':white}
        r={'open':['kk','iw'] if size==2 else ['kkk','iiw'],'shut':['..','kk'],'angry':['k.','ik'],'wide':['ww','iw'],'glow':['kk','wi']}[kind]; h.stamp(p,o,r,P_)
