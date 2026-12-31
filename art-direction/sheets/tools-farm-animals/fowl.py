"""Farm birds on one two-legged body: hen, rooster, chick, goose, farm duck, duckling. Same renderer, light and sheet builder as the four-legged animals.
Units are pixels. x forward, y up, z to the viewer, soles at y=0. neck and head angles are angles in the world."""
from critter import *
import math,numpy as np
CD=lambda d:math.cos(math.radians(d)); SN=lambda d:math.sin(math.radians(d))
P0=dict(dx=0,dy=0,pitch=8,roll=0,FN=(0,0),FF=(0,0),ne=72,ns=0,nl=1.,hx=0,hp=-4,hs=0,hr=0,beak=0,eye='open',
        w=0.,wa=25,wf=0,tail=0,tk=0,fluff=0,sit=0,nest=0,egg=0,water=0,twist=0)
BEAKY=Mat('6a3c08 a06a10 d49c20 f4cc48 ffe888',bias=.08); ORANGE=Mat('6a2804 a44a06 da7410 f79c2c ffc258',bias=.06); RED=Mat('4a080c 7e1414 b42420 dc4430 f87450',bias=.04)
STRAW=Mat('5a3c10 8c6418 bc9028 e2bc44 f8de74',pat=lambda l,q,n:l+(noise(q,.9,3)-.5)*.8); STRAWD=Mat('2e1c08 4a300c 6c4812 8c6418'); STRAWL=Mat('a87c20 d0a838 eccc58 fce484 fff4b0'); EGG=Mat('a89478 cbb896 e6d8bc f8efd9 fffaf0',gloss=.3); PINKLEG=ORANGE
INKC='120a0c'
def speck(white,thr=.66,seed=3,f=.55):
    return lambda l,q,n:(l+(noise(q*f,1,seed+1)-.5)*.08,[(noise(q,f,seed)>thr,white)])
def bars(dark,f=.55):
    return lambda l,q,n:(l,[((np.floor((q[:,0]*.8+q[:,1]*.55+noise(q,.4,2)*1.4)*f)%2==0),dark)])
class Bird:
    H=13.; L=(8.5,6.6,6.0); HR=4.2; NK=(6.,3.8,2.8); base=(.62,.42); leg=(4.4,4.4,.95,.5); toe=3.8; web=False; bulge=0.; cell=(80,72); gp=(38,12); zoom=1.; cam=12; ln=(3.0,1.7)
    coats={}; SIDE=20; DOWN=85; UP=-95; stride=3.6; lift=3.2; bob=.5; hbob=1.6; waddle=0
    def __init__(s,coat=None): s.c=coat or next(iter(s.coats)); s.dress(s.c)
    def dress(s,c):
        k=s.coats[c]; F=lambda r,p=None:Mat(r,pat=p or (lambda l,q,n:l+(noise(q*[.5,.7,.7],1,3)-.5)*.14),bias=.03)
        s.BODY=F(k['body'],k.get('bpat')); s.WING=F(k.get('wing',k['body']),k.get('wpat')); s.TAIL=F(k.get('tail',k.get('wing',k['body'])),k.get('tpat')); s.NECK=F(k.get('neck',k['body']),k.get('npat')); s.HEAD=F(k.get('head',k.get('neck',k['body'])),k.get('hpat')); s.BEAK=k.get('beak',BEAKY); s.LEG=k.get('leg',BEAKY); s.FLIGHT=F(k.get('flight',k.get('tail',k.get('wing',k['body']))))
    # ---- one posed bird
    def build(s,p):
        q=dict(P0); q.update(p); n=N(); S=n.S; Lx,Ly,Lz=s.L; fl=1+q['fluff']*.16
        B=n.at(A(q['dx'],s.H+q['dy'],0),ry(q['twist'])@rz(q['pitch'])@rx(q['roll'])); q['B']=B; q['n']=n; g=n.grp(); q['g']=g
        B.ell((0,0,0),(Lx,Ly*fl,Lz*fl),s.BODY,2.5,g); B.ell((Lx*.42,-Ly*.08,0),(Lx*.62,Ly*.9*fl,Lz*.9*fl),s.BODY,2.5,g); B.ell((-Lx*.5,Ly*.2,0),(Lx*.6,Ly*.66*fl,Lz*.72*fl),s.BODY,2.5,g)
        s.legs(n,q); s.wings(n,q); s.tailf(n,q); s.neckhead(n,q); s.props(n,q); return n
    def legs(s,n,q):
        if q['sit']: return
        Lx,Ly,Lz=s.L; B=q['B']; l1,l2,r0,r1=s.leg
        for key,z in(('FN',1),('FF',-1)):
            hip=n.inv(B.P((-Lx*.04,-Ly*.55,z*Lz*.46))); fx,fy=q[key][:2]; back=q[key][2] if len(q[key])>2 else 0
            foot=A(q['dx']*.3-Lx*.02+fx,fy+.9,z*Lz*.5); knee,foot=ik(hip,foot,l1,l2,A(-1,0,0))
            n.cone(hip,knee,r0*2.2,r0*1.1,s.BODY,1.2,q['g']); g=n.grp(); n.cone(knee,foot,r0,r1*1.3,s.LEG,.3,g)
            T=s.toe; droop=-back if fy>1 else 0; o=lambda x,zz,y=0.:foot+rz(droop)@A(x,y-.3,zz)
            if s.web:
                R=np.array([rz(droop)@A(1,0,0),A(0,0,1),np.cross(rz(droop)@A(1,0,0),A(0,0,1))]).T
                n.plate(foot+A(0,-.3,0),R,[(-1,-.7),(T*.95,-T*.62),(T*.72,-T*.2),(T,0),(T*.72,T*.2),(T*.95,T*.62),(-1,.7)],.5,.35,s.LEG,.2,g)
            else:
                for a,ln in((-.62,.9),(0,1.),(.62,.9)): n.cone(foot,o(math.cos(a)*T*ln,math.sin(a)*T*ln),r1*1.15,r1*.6,s.LEG,.25,g)
                n.cone(foot,o(-T*.55,0),r1*1.1,r1*.55,s.LEG,.25,g)
    def wingshape(s):
        Lx,Ly,Lz=s.L; return (Lx*.74,Ly*.56,1.5)
    def wings(s,n,q):
        Lx,Ly,Lz=s.L; B=q['B']; fl=1+q['fluff']*.16; w=q['w']
        for z in(1,-1):
            if w<.05:
                a,b,c=s.wingshape(); g=n.grp(); B.ell((-Lx*.1,Ly*.1,z*(Lz*fl-c*.55)),(a,b,c),s.WING,.3,g,rz(-12))
                B.cone((-Lx*.35,Ly*.02,z*(Lz*fl-c*.35)),(-Lx*1.16,Ly*.3,z*Lz*.55),b*.5,.4,s.FLIGHT,.3,n.grp())
            else:
                root=A(Lx*.22,Ly*.3,z*Lz*.72); el=q['wa']; sp=nrm(A(-.12-q['wf']*.6,SN(el),z*CD(el))); ch=nrm(A(-1,0,0)-sp*np.dot(A(-1,0,0),sp)); nn=np.cross(sp,ch)
                R=np.array([sp,ch,nn]).T; WL=Lx*1.78*w+3; WC=Lx*1.05
                B.plate(root,R,[(0,-1),(WL*.45,-1.8),(WL*.86,-.4),(WL,WC*.2),(WL*.9,WC*.36),(WL*.95,WC*.5),(WL*.74,WC*.6),(WL*.76,WC*.78),(WL*.52,WC*.76),(WL*.5,WC*.96),(0,WC*.85)],.55,.55,s.WING,.6)
                for i in range(4):
                    u=WL*(.45+.16*i); tip=root+sp*(u+WL*.08)+ch*(WC*(.72-.12*i)); B.cone(root+sp*u+ch*WC*.2,tip,1.1,.45,s.FLIGHT,.2,n.grp())
    def tailf(s,n,q): pass
    def neckhead(s,n,q):
        Lx,Ly,Lz=s.L; B=q['B']; NL,r0,r1=s.NK; NL*=q['nl']; base=n.inv(B.P((Lx*s.base[0],Ly*s.base[1],0)))
        ne,ns=q['ne'],q['ns']; d=A(CD(ne)*CD(ns),SN(ne),CD(ne)*SN(ns)); hd=base+d*NL+A(q['hx'],0,0); b=s.bulge*max(0,min(1,(ne-20)/50))
        mid1=base+d*NL*.34+A(b,0,0); mid2=base+d*NL*.72+A(b*.4,0,0); start=n.inv(B.P((Lx*(s.base[0]-.34),Ly*(s.base[1]-.3),0)))
        n.curve([start,base,mid1,mid2,hd],r0*1.12,r1,s.NECK,14,1.4,q['g']); q['hd']=hd
        h=n.at(hd,ry(-q['hs'])@rz(q['hp'])@rx(q['hr'])); q['h']=h; s.head(h,q)
    def head(s,h,q): pass
    def eye(s,h,q,x=.34,y=.22,big=True):
        R=s.HR; e=q['eye']
        rows=dict(open=['wk','kk'],wide=['ww','wk'],shut=['kk'],happy=['.k.','k.k'],half=['kk','kk'],angry=['k.','.k'])[e] if big else dict(open=['k'],wide=['wk'],shut=['kk'],happy=['k'],half=['k'],angry=['k'])[e]
        for z in(1,-1): h.stamp((R*(x if big else x+.14),R*y,R*(.93 if big else .80)*z),(.3 if big else .55,.1,z),rows,{'k':INKC,'w':'fff6e4'},3)
    def props(s,n,q):
        if q['nest']:
            g=n.grp(); R=s.L[0]*1.12; n.ring((q['nest'] if q['nest']!=1 else 0,1.6,0),(0,1,0),R,2.3,STRAW,g=g); n.disc((0,.6,0),(0,1,0),R,.6,STRAW,.3,g=g)
            r=np.random.default_rng(4)
            for i in range(46):
                a=r.uniform(0,6.28); rr=R+r.uniform(-.6,2.0); p=A(math.cos(a)*rr,r.uniform(.8,4.0),math.sin(a)*rr); t=nrm(A(-math.sin(a),r.uniform(-.55,.7),math.cos(a))+A(math.cos(a),0,math.sin(a))*r.uniform(-.2,.7))*r.uniform(2.4,4.6)
                n.cone(p-t,p+t,.75,.3,(STRAWD,STRAWL,STRAW)[i%3],.05,n.grp())
            for i in range(q['egg']): n.ell((R*(.5-.34*i),5.2-.6*i,R*(.66-.06*i)),(2.7,3.4,2.7),EGG,0,n.grp(),rz(58-50*i))
    # ---- drawing
    def D(s,yaw=20,cam=None,post=None,**k):
        def f():
            q=dict(P0); q.update(k)
            im=render(s.build(k),yaw=yaw,pitch=s.cam if cam is None else cam,size=s.cell,foot=s.gp,zoom=s.zoom,flip=False,line=s.ln)
            if q['water']:          # nothing below the surface; the game draws the water itself
                y=s.cell[1]-s.gp[1]; im[y+1:]=0; k_=im[y,:,3]>0; im[y,k_,:3]=(im[y,k_,:3]*.35).astype('uint8')
            return post(im) if post else im
        return f
    def walk(s,yaw,**k):
        a=dict(k); e=s.stride; l=s.lift; b=s.bob; hb=s.hbob; wd=s.waddle
        if 60<yaw<90: a.setdefault('hs',4)
        P=[dict(FN=(e,0),FF=(-e,.8,30),dy=-b,hx=hb,roll=wd,hr=-wd*.6),dict(FN=(0,0),FF=(0,l,35),dy=b,hx=0,roll=0),
           dict(FN=(-e,.8,30),FF=(e,0),dy=-b,hx=hb,roll=-wd,hr=wd*.6),dict(FN=(0,l,35),FF=(0,0),dy=b,hx=0,roll=0)]
        return [s.D(yaw,**dict(p,**a)) for p in P]
    def run(s,yaw,**k):
        a=dict(k); e=s.stride*1.9; l=s.lift*1.7
        P=[dict(FN=(e,.8),FF=(-e,l,55),dy=0,pitch=-4,ne=44,w=.45,wa=20),dict(FN=(e*.1,0),FF=(e*.3,l*1.3,40),dy=1.4,pitch=-6,ne=42,w=.5,wa=48),
           dict(FN=(-e,l,55),FF=(e,.8),dy=0,pitch=-4,ne=44,w=.45,wa=12),dict(FN=(e*.3,l*1.3,40),FF=(e*.1,0),dy=1.4,pitch=-6,ne=42,w=.5,wa=-14)]
        return [s.D(yaw,**dict(p,**a)) for p in P]
def common(s,T=('40 40 6','40 40 6','40 40','7 7 7 7','4 4 4 4'),run={},idle={}):
    D=s.D; W=s.SIDE; f=dict(hs=4); br=dict(dy=-.4,fluff=.25); br.update(idle)
    return [('Stand down',[D(s.DOWN,**f),D(s.DOWN,**dict(f,**br)),D(s.DOWN,**dict(f,eye='shut'))],T[0]),('Stand side',[D(W),D(W,**br),D(W,eye='shut')],T[1]),('Stand up',[D(s.UP),D(s.UP,**br)],T[2]),
       ('Walk down',s.walk(s.DOWN),T[3]),('Walk side',s.walk(W),T[3]),('Walk up',s.walk(s.UP),T[3]),('Run',s.run(W,**run),T[4])]
# ------------------------------------------------------------------ hen
class Hen(Bird):
    coats=dict(russet=dict(body='2e1006 58200c 8a3a14 b45c20 da8636 f0b060',wing='200a02 3c1204 622208 8a3812 b25620',tail='180a06 2e140a 4c2412 6c3620'),
               white=dict(body='7e7268 aa9c8e d0c4b2 ece2d0 fbf6e8 ffffff',wing='5e544c 857a6e ac9f90 cdc2b2 e6decf',tail='5e544c 857a6e ac9f90 cdc2b2'),
               speckled=dict(body='121016 232028 38343f 524d59 706a78',bpat=speck(Mat('6a6660 9a968e c8c4ba eceae2'),.63),wpat=speck(Mat('6a6660 9a968e c8c4ba eceae2'),.56,9),tail='0e0c12 1c1a22 302c38 464150'),
               black=dict(body='0a080e 141019 221d2a 342e3f 4a4356 605870',wing='08060b 100d15 1c1824 2c2736 423b4e',tail='07050a 0d0b12 17141f 27222f'))
    H=13.2; L=(8.2,6.8,6.0); HR=4.3; NK=(5.8,4.0,2.9); leg=(4.6,4.6,1.0,.62); toe=4.2; cell=(80,72); gp=(38,12); comb=1.
    def head(s,h,q):
        R=s.HR; h.ell((0,0,0),(R,R*.96,R*.9),s.HEAD,1.2,q['g'])
        g=h.grp(); b=q['beak']; h.cone((R*.7,.1,0),(R+3.1,-.5,0),1.75,.3,s.BEAK,.2,g); j=h.at((R*.62,-1.2,0),rz(-b)); j.cone((0,0,0),(2.9,-.3,0),1.1,.25,s.BEAK,.2,g)
        if b>12: j.cone((.4,.6,0),(2.2,.5,0),.8,.3,MOUTH,.1,h.grp())
        c=s.comb; g=h.grp()
        for x,y,r in((2.0,R+.4,1.25),(.1,R+1.0,1.55),(-1.9,R+.5,1.3)): h.ell((x*c**.5,y+(r*c-r)*.8,0),(r*c,r*c*1.1,.9),RED,.5,g)
        h.ell((R*.72,-R*.72-1.2*c,0),(1.1*c,1.9*c,1.2),RED,.3,h.grp()); s.eye(h,q)
    def tailf(s,n,q):
        Lx,Ly,Lz=s.L; B=q['B']; root=A(-Lx*.8,Ly*.3,0)
        for i,(a,ln,z) in enumerate(((150,1.16,0),(130,1.3,1.6),(130,1.22,-1.6),(108,1.14,0))):
            a+=-q['tail']; d=A(CD(a),SN(a),q['tk']*.3); tip=root+d*Lx*ln*.98+A(0,0,z)
            B.chain([root+A(0,0,z*.5),root+d*Lx*.5*ln+A(0,0,z),tip],[Ly*.44,Ly*.26,.45],s.TAIL,.5,n.grp())
def rows_hen(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a); R=common(s)
    pk=dict(pitch=-24,ne=-34,hp=-52,nl=1.25,FN=(.6,0),FF=(-1.6,0),dy=-.6,tail=-10)
    sit=dict(dy=-(s.H-s.L[1])+.4,sit=1,fluff=1,pitch=4,ne=62)
    R+=[('Pecks',[Y(**dict(pk,ne=6,hp=-30)),Y(**pk),Y(**dict(pk,ne=-44,hp=-62,dx=.4)),Y(**dict(pk,ne=16,hp=-10,beak=10))],'8 5 5 10'),
     ('Scratches the dirt',[Y(pitch=-6,ne=52,hp=-30,FN=(5,4,20),FF=(-1,0)),Y(pitch=-10,ne=46,hp=-36,FN=(-2,.4,40),FF=(-1,0)),Y(pitch=-14,ne=40,hp=-42,FN=(-8,3.5,75),FF=(-1,0),tail=-8),Y(**dict(pk,FN=(1,0)))],'7 4 5 14'),
     ('Clucks',[D(30,ne=70,hp=2,beak=4,hx=.6),D(30,ne=64,hp=10,beak=24,hx=1.4),D(30,ne=76,hp=4,beak=0,hx=-.4)],'8 8 12'),
     ('Flaps her wings',[D(W+10,w=1,wa=62,pitch=26,ne=74,dy=1),D(W+10,w=1,wa=12,pitch=24,ne=72,dy=1.8),D(W+10,w=1,wa=-34,pitch=22,ne=70,dy=1),D(W+10,w=.6,wa=20,pitch=18,ne=72)],'4 4 4 6'),
     ('Preens',[Y(ns=160,ne=34,hp=-34,hs=170,nl=1.0,eye='half'),Y(ns=156,ne=20,hp=-52,hs=168,nl=1.05,eye='shut',w=.0,dy=-.3),Y(ns=162,ne=30,hp=-40,hs=174,beak=14,eye='half')],'10 12 10'),
     ('Tilts her head at you',[D(34,hs=38,hr=20,ne=74),D(34,hs=38,hr=-24,ne=76),D(34,hs=38,hr=-24,ne=76,eye='shut')],'24 24 6'),
     ('Drinks',[Y(pitch=-20,ne=-30,hp=-48,nl=1.2,FN=(.6,0),FF=(-1.6,0),beak=8),Y(ne=80,hp=38,pitch=12,beak=14,eye='half'),Y(ne=76,hp=26,pitch=10,beak=0,eye='half')],'10 14 8'),
     ('Stands on one leg',[Y(FN=(1,6.5,70),ne=80,hs=16,roll=-3),Y(FN=(1,6.5,70),ne=80,hs=-10,roll=-3,eye='half')],'40 24'),
     ('Startled',[Y(dy=-1,ne=84,eye='wide',fluff=.8,beak=14),Y(dy=7,dx=-2,pitch=22,w=1,wa=56,FN=(3,5,30),FF=(-1,7,45),ne=80,eye='wide',beak=30,tail=16),Y(dy=4,dx=-4,pitch=18,w=1,wa=-20,FN=(2,3,20),FF=(-2,4,40),ne=78,eye='wide',beak=20,tail=12)],'5 6 6'),
     ('Dust bath',[D(W+6,**dict(sit,roll=22,w=.55,wa=-18,ne=40,hp=-20,eye='happy')),D(W+6,**dict(sit,roll=-24,w=.75,wa=8,ne=34,hp=-10,hr=24,eye='shut',tail=14)),D(W+6,**dict(sit,roll=12,w=.45,wa=-24,ne=28,hp=-28,eye='happy',beak=10))],'10 10 10'),
     ('Sits on her eggs',[Y(**dict(sit,nest=1,egg=0,dy=sit['dy']+2.4)),Y(**dict(sit,nest=1,dy=sit['dy']+2.4,eye='half',ne=58)),Y(**dict(sit,nest=1,dy=sit['dy']+2.4,hs=34,ne=66))],'60 40 30'),
     ('Shows the egg',[D(W+8,nest=1,egg=1,dy=2.6,dx=-3,FN=(-3,3),FF=(-4,3),ne=38,hp=-44),D(W+8,nest=1,egg=1,dy=3,dx=-3,FN=(-3,3),FF=(-4,3),ne=78,hp=4,beak=22,hs=24,eye='happy')],'20 24'),
     ('Roosts, asleep',[Y(**dict(sit,dy=sit['dy'],ne=52,nl=.6,hp=-26,eye='shut')),Y(**dict(sit,ne=46,nl=.55,hp=-30,eye='shut',fluff=1.25))],'56 56'),
     ('Held in time',[HELD(Y(dy=7,dx=-2,pitch=22,w=1,wa=56,FN=(3,5,30),FF=(-1,7,45),ne=80,eye='wide',beak=30,tail=16))],'hold')]
    return R
# ------------------------------------------------------------------ rooster
class Rooster(Hen):
    coats=dict(gold=dict(body='280a08 4e160c 7e2a10 a8441a cc6428 e48a40',neck='4a2004 8a4a0a c47e14 eeb42c ffe064',head='5a2a06 9a5a0e d29018 f4c438 ffec78',wing='1e0806 3a1008 621c0c 8c2e12 b04618',flight='140504 2a0b06 481408 6c220e 8e3614',tail='040c0c 0a1c1c 12302e 1e4a44 2e6a5c 4a8c74'),
               white=dict(body='7e7268 aa9c8e d0c4b2 ece2d0 fbf6e8 ffffff',neck='8a7a60 bcaa84 e2d2a8 f8ecc8 fff8e0',wing='6e645c 988c80 c0b4a4 e0d6c4 f4eee0',flight='5a5048 82766c a89c8e c8bcae e2d8c8',tail='787068 a49a8e cec4b4 eae2d2 fbf7ea'),
               black=dict(body='0a080e 141019 221d2a 342e3f 4a4356',neck='4a2004 8a4a0a c47e14 eeb42c ffe064',head='0a080e 141019 221d2a 342e3f 4a4356',wing='08060b 100d15 1c1824 2c2736 423b4e',flight='050407 0a080e 14111a 201c2a 322c3e',tail='030a10 08161f 102834 183e4c 25586a 36748a'))
    H=17.2; L=(8.8,7.4,6.2); HR=4.4; NK=(8.4,4.8,3.0); leg=(6.2,6.2,1.15,.72); toe=5.0; comb=1.55; cell=(96,88); gp=(46,12); base=(.6,.45)
    def tailf(s,n,q):
        Lx,Ly,Lz=s.L; B=q['B']; root=A(-Lx*.8,Ly*.36,0); t=q['tail']
        for i,(a,ln,fall) in enumerate(((92,1.45,1.0),(112,1.75,.8),(130,1.85,.6),(146,1.6,.4),(100,1.2,1.0),(160,1.2,.2))):
            a-=t; d=A(CD(a),SN(a),0); z=(i%3-1)*1.7+q['tk']*2; p1=root+d*Lx*.7*ln+A(0,0,z*.6); p2=p1+A(-Lx*.55*ln,Lx*.08,z*.5); p3=p2+A(-Lx*.25*ln,-Lx*.75*fall*ln,z*.3)
            B.curve([root+A(0,0,z*.3),p1,p2,p3],2.1,.45,s.TAIL,12,.6,n.grp())
        for z in(1,-1): B.chain([A(-Lx*.55,Ly*.55,z*Lz*.55),A(-Lx*.95,Ly*.35,z*Lz*.7),A(-Lx*1.15,-Ly*.25,z*Lz*.6)],[2.4,1.7,.4],s.NECK,.6,n.grp())       # saddle hackles
def rows_rooster(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a); R=common(s,run={},idle=dict(fluff=.2,tail=3))
    pk=dict(pitch=-24,ne=-32,hp=-52,nl=1.2,FN=(.6,0),FF=(-2,0),dy=-.8,tail=-18)
    R+=[('Struts',[D(W,FN=(6,3.6,-20),FF=(-2,0),ne=84,hp=4,pitch=20,dy=.6,hx=-.6),D(W,FN=(5,0),FF=(-4,1,30),ne=80,hp=-2,pitch=16,hx=1),D(W,FF=(6,3.6,-20),FN=(-2,0),ne=84,hp=4,pitch=20,dy=.6,hx=-.6),D(W,FF=(5,0),FN=(-4,1,30),ne=80,hp=-2,pitch=16,hx=1)],'11 9 11 9'),
     ('Crows',[D(W+4,pitch=22,ne=60,hp=-14,dy=.4),D(W+4,pitch=34,ne=86,hp=34,nl=1.25,beak=30,dy=1.4,fluff=.4,tail=8),D(W+4,pitch=30,ne=78,hp=44,nl=1.35,beak=40,eye='shut',dy=1.6,fluff=.5,tail=12),D(W+4,pitch=18,ne=58,hp=-6,nl=1.1,beak=12,eye='shut')],'14 16 34 10'),
     ('Claps his wings',[D(W+10,w=1,wa=66,pitch=36,ne=86,dy=2.2,tail=10),D(W+10,w=1,wa=10,pitch=34,ne=84,dy=2.8,tail=10),D(W+10,w=1,wa=-36,pitch=30,ne=82,dy=2.0,tail=8)],'4 4 5'),
     ('Pecks',[Y(**dict(pk,ne=8,hp=-30)),Y(**pk),Y(**dict(pk,ne=18,hp=-12,beak=10))],'7 5 12'),
     ('Calls the hens',[D(30,pitch=-16,ne=-8,hp=-40,FN=(.6,0),beak=18,tail=-12),D(30,pitch=-14,ne=4,hp=-22,beak=4,hs=30,tail=-10)],'10 10'),
     ('Looks about',[Y(ne=88,hs=40,pitch=18),Y(ne=88,hs=-34,pitch=18),Y(ne=80,hs=52,hr=18)],'20 20 24'),
     ('Stands on one leg',[Y(FN=(1,8.5,70),ne=86,pitch=18,roll=-3),Y(FN=(1,8.5,70),ne=86,pitch=18,roll=-3,hs=20,eye='half')],'40 24'),
     ('Startled',[Y(dy=-1,ne=88,eye='wide',fluff=.8,beak=16,tail=14),Y(dy=8,dx=-2,pitch=24,w=1,wa=56,FN=(4,6,30),FF=(-1,9,45),eye='wide',beak=34,tail=20),Y(dy=5,dx=-4,pitch=20,w=1,wa=-20,FN=(3,4,20),FF=(-2,5,40),eye='wide',beak=24,tail=16)],'5 6 6'),
     ('Roosts, asleep',[Y(dy=-(s.H-s.L[1])+.4,sit=1,fluff=1,pitch=6,ne=50,nl=.55,hp=-26,eye='shut',tail=-22),Y(dy=-(s.H-s.L[1])+.4,sit=1,fluff=1.2,pitch=4,ne=44,nl=.52,hp=-30,eye='shut',tail=-24)],'56 56'),
     ('Held in time',[HELD(D(W+4,pitch=30,ne=78,hp=44,nl=1.35,beak=40,eye='shut',dy=1.6,fluff=.5,tail=12))],'hold')]
    return R
# ------------------------------------------------------------------ chick
class Chick(Bird):
    coats=dict(yellow=dict(body='7a4a08 a87010 d89c1c f8c834 ffe468 fff4a8',wing='6a3e06 90600c bc8414 e4ae24 fcd448'),
               striped=dict(body='5a3a10 8c6420 bc9038 e0bc5c f6dc8c',wing='3a2408 5c3c12 805820 a47830 c49844',bpat=lambda l,q,n:(l,[(((q[:,1]>2.3)|(np.abs(q[:,1]-.4+noise(q,.7,5)*.6-.3)<.6)),Mat('1e1006 3a200c 5c3816 7c5224'))]),hpat=lambda l,q,n:(l,[((q[:,1]>2.0)&(q[:,0]<1.6),Mat('2e1a08 50300e 744c1e 966a32'))])),
               dusky=dict(body='14100c 282018 403426 5a4a36 766248',wing='0a0806 18130e 2a2218 3e3224 544432',head='14100c 282018 403426 5a4a36 766248',bpat=lambda l,q,n:(l,[(q[:,1]<-1.0+noise(q,.6,3),Mat('8a5a0c c08a14 ecba28 ffdc50 fff094'))])))
    H=6.6; L=(3.9,3.6,3.4); HR=3.3; NK=(2.4,2.8,2.5); base=(.55,.5); leg=(2.2,2.3,.65,.5); toe=2.4; cell=(48,40); gp=(22,8); stride=1.8; lift=1.8; bob=.4; hbob=.6; ln=(2.2,1.3)
    def dress(s,c): Bird.dress(s,c); s.BEAK=ORANGE; s.LEG=ORANGE
    def wingshape(s): return (s.L[0]*.64,s.L[1]*.5,1.2)
    def head(s,h,q):
        R=s.HR; h.ell((0,0,0),(R,R*.97,R*.95),s.HEAD,1.2,q['g']); g=h.grp(); b=q['beak']; h.cone((R*.75,-.2,0),(R+2.5,-.6,0),1.3,.35,s.BEAK,.1,g); h.at((R*.7,-1.1,0),rz(-b)).cone((0,0,0),(2.1,-.2,0),.85,.3,s.BEAK,.1,g); s.eye(h,q,x=.45,y=.18,big=False)
    def tailf(s,n,q): q['B'].cone((-s.L[0]*.8,s.L[1]*.25,0),(-s.L[0]*1.35,s.L[1]*.75,0),1.6,.4,s.BODY,.8,q['g'])
def rows_chick(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a); R=common(s,T=('36 36 6','36 36 6','36 36','5 5 5 5','3 3 3 3'))
    sit=dict(dy=-(s.H-s.L[1])+.3,sit=1,fluff=1,pitch=2,ne=60)
    R+=[('Peeps',[D(30,ne=76,hp=10,beak=8),D(30,ne=86,hp=26,beak=42,eye='shut',dy=.4)],'10 14'),
     ('Pecks',[Y(pitch=-26,ne=-30,hp=-48,nl=1.3),Y(pitch=-28,ne=-44,hp=-58,nl=1.4),Y(pitch=-2,ne=50,hp=-10,beak=14)],'7 5 12'),
     ('Hops',[Y(dy=-1.2,fluff=.4),Y(dy=5,FN=(1,4.5,40),FF=(-1,5,40),w=1,wa=50,eye='happy'),Y(dy=3,FN=(1.4,2.6,10),FF=(-.6,3,20),w=1,wa=-20,eye='happy')],'5 7 7'),
     ('Flaps',[Y(w=1,wa=55,pitch=18,dy=.6),Y(w=1,wa=-30,pitch=16,dy=1)],'3 3'),
     ('Looks up at you',[D(58,ne=84,hp=28,hs=30),D(58,ne=84,hp=28,hs=30,hr=24),D(58,ne=84,hp=28,hs=30,eye='shut')],'30 30 6'),
     ('Scratches',[Y(FN=(3,2,10),pitch=-8,ne=40),Y(FN=(-4,2,60),pitch=-14,ne=30,hp=-30)],'5 5'),
     ('Sits',[Y(**sit),Y(**dict(sit,hs=36,beak=12))],'50 30'),
     ('Asleep',[Y(**dict(sit,ne=30,nl=.7,hp=-30,eye='shut')),Y(**dict(sit,ne=24,nl=.6,hp=-36,eye='shut',fluff=1.4))],'50 50'),
     ('Startled',[Y(dy=-.8,ne=90,eye='wide',fluff=1,beak=30),Y(dy=6,dx=-2,w=1,wa=55,FN=(2,4,30),FF=(0,5,40),eye='wide',beak=36)],'5 9'),
     ('Held in time',[HELD(Y(dy=5,FN=(1,4.5,40),FF=(-1,5,40),w=1,wa=50,eye='happy'))],'hold')]
    return R
# ------------------------------------------------------------------ goose
class Goose(Bird):
    coats=dict(white=dict(body='7a747a a6a0a4 cecaca ebe8e4 fbf9f2 ffffff',wing='686470 948e98 bcb8be dcdade f2f0ee',tail='686470 948e98 bcb8be dcdade'),
               grey=dict(body='2e2a28 4c4642 6e6660 928a82 b4aca2',bpat=lambda l,q,n:(l+(noise(q,.7,3)-.5)*.1,[(q[:,1]<-3.5+noise(q,.3,8)*2,Mat('8a847c b6b0a6 d8d4ca f2f0e8 ffffff'))]),neck='3a3430 58504a 7a706a 9c928a bcb2a8',wing='221e1c 3a3430 56504a 746c66 948c84',wpat=bars(Mat('1a1614 2c2826 44403c 605a54 7e766e'),.5),tail='cec8c0 e4e0da f4f2ee ffffff'),
               pied=dict(body='7a747a a6a0a4 cecaca ebe8e4 fbf9f2 ffffff',head='241e1c 3e3632 5c524c 7c716a 9c9088',neck='7a747a a6a0a4 cecaca ebe8e4 fbf9f2',npat=None,wing='221e1c 3a3430 56504a 746c66 948c84',tail='686470 948e98 bcb8be dcdade'))
    H=18.4; L=(12.4,8.6,8.0); HR=4.4; NK=(17.,4.6,2.5); base=(.62,.34); leg=(6.0,6.4,1.45,1.0); toe=6.2; web=True; bulge=3.4; cell=(112,96); gp=(52,14); stride=4.6; lift=3.6; bob=.5; hbob=.8; waddle=7; ln=(3.2,1.8)
    def dress(s,c):
        Bird.dress(s,c); s.BEAK=ORANGE; s.LEG=ORANGE
        if 'flight' not in s.coats[c]: s.FLIGHT=s.WING
    def head(s,h,q):
        R=s.HR; h.ell((0,0,0),(R*1.08,R*.9,R*.84),s.HEAD,1.4,q['g']); g=h.grp(); b=q['beak']
        h.cone((R*.7,.2,0),(R+4.6,-1.0,0),2.3,1.0,s.BEAK,.4,g); h.ell((R*.95,1.2,0),(1.5,1.3,1.5),s.BEAK,.6,g)
        j=h.at((R*.6,-1.4,0),rz(-b)); j.cone((0,0,0),(5.0,-.2,0),1.35,.7,s.BEAK,.2,g)
        if b>12: j.cone((.6,.8,0),(4.0,.6,0),1.0,.5,MOUTH,.1,h.grp())
        h.stamp((R+2.6,.0,1.4),(.5,.2,.8),['n'],{'n':'5a2204'},3); s.eye(h,q,x=.26,y=.26)
    def tailf(s,n,q):
        Lx,Ly,Lz=s.L; B=q['B']; a=152-q['tail']; d=A(CD(a),SN(a),q['tk']*.35)
        for z in(1,0,-1): B.cone((-Lx*.82,Ly*.3,z*2.0),A(-Lx*.82,Ly*.3,z*1.2)+d*Lx*(.62 if z==0 else .52),Ly*.38,.7,s.TAIL,1.0,q['g'])
def rows_goose(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a); R=common(s,T=('44 44 6','44 44 6','44 44','8 8 8 8','4 4 4 4'),idle=dict(fluff=.2,hx=.4))
    R[-1]=('Run',s.run(W,ne=36,nl=1.05,beak=10),'4 4 4 4')
    wk=s.walk(W)
    rest=dict(dy=-(s.H-s.L[1])+.2,sit=1,pitch=2,fluff=.5); gz=dict(pitch=-14,ne=-38,hp=-50,nl=1.04,FN=(.8,0),FF=(-2,0),dy=-.8); sw=dict(water=1,dy=-s.H+s.L[1]*.42,sit=1,pitch=4)
    R+=[('Honks',[D(30,ne=74,hp=8,beak=6),D(30,ne=82,hp=26,nl=1.1,beak=34,dy=.6),D(30,ne=80,hp=18,beak=8),D(30,ne=84,hp=30,nl=1.12,beak=38,eye='shut',dy=.6,tail=12)],'7 12 7 16'),
     ('Hisses, wings half open',[D(W,pitch=-8,ne=8,hp=0,nl=1.05,beak=24,w=.6,wa=26,eye='angry',tail=10),D(W,pitch=-10,ne=2,hp=4,nl=1.12,beak=32,w=.7,wa=36,eye='angry',dx=1.6,tail=12),D(W,pitch=-6,ne=12,hp=-4,beak=14,w=.55,wa=20,eye='angry')],'10 12 10'),
     ('Rears up and flaps',[D(W+8,w=1,wa=66,pitch=42,ne=78,dy=2.6,FN=(1.6,0),FF=(-.6,0),tail=-6),D(W+8,w=1,wa=16,pitch=46,ne=80,dy=3.2,FN=(1.6,0),FF=(-.6,0),tail=-8,beak=18),D(W+8,w=1,wa=-34,pitch=40,ne=76,dy=2.4,FN=(1.6,0),FF=(-.6,0),tail=-6,beak=10),D(W+8,w=.7,wa=16,pitch=30,ne=74,dy=1.4)],'5 5 6 6'),
     ('Grazes',[Y(**gz),Y(**dict(gz,ne=-46,hp=-62,beak=12,dx=.8)),Y(**dict(gz,ne=-34,hp=-44,beak=4,hs=16))],'14 8 10'),
     ('Nips at the air',[Y(ne=30,hp=-6,pitch=-6,nl=1.1,beak=28,hs=16,eye='angry'),Y(ne=26,hp=-10,pitch=-8,nl=1.18,beak=2,hs=16,dx=1.6,eye='angry')],'8 6'),
     ('Preens',[Y(ns=150,ne=42,hp=-46,hs=164,nl=.95,eye='half'),Y(ns=146,ne=26,hp=-64,hs=160,nl=1.0,eye='shut'),Y(ns=156,ne=38,hp=-52,hs=170,beak=12,eye='half')],'10 12 10'),
     ('Wags its tail',[Y(tk=2.6,fluff=.6,tail=18,eye='happy'),Y(tk=-2.6,fluff=.6,tail=18,eye='happy'),Y(tk=2.0,fluff=.3,tail=14,eye='happy')],'4 4 4'),
     ('Turns to look',[Y(hs=40,ne=78),Y(hs=62,ne=80,hr=12),Y(hs=62,ne=80,hr=12,eye='shut')],'12 50 6'),
     ('Settles down',[D(W+4,**dict(rest,ne=68)),D(W+4,**dict(rest,ne=74,hs=30))],'50 30'),
     ('Asleep, head tucked',[D(W+4,**dict(rest,ns=164,ne=30,hp=-30,hs=176,nl=.8,eye='shut')),D(W+4,**dict(rest,ns=164,ne=26,hp=-34,hs=176,nl=.76,eye='shut',fluff=.9))],'56 56'),
     ('Swims',[D(W,**dict(sw,ne=72)),D(W,**dict(sw,ne=68,hx=1,dy=sw['dy']-.6)),D(W,**dict(sw,ne=74,hs=26))],'18 18 18'),
     ('Dips its head, swimming',[D(W,**dict(sw,ne=-4,hp=-66,pitch=-6,nl=1.1,beak=6)),D(W,**dict(sw,ne=-52,hp=-80,pitch=-22,nl=1.15,tail=14)),D(W,**dict(sw,ne=78,hp=24,beak=10,eye='half'))],'10 24 14'),
     ('Held in time',[HELD(D(W,pitch=-10,ne=2,hp=4,nl=1.12,beak=32,w=.7,wa=36,eye='angry',dx=1.6,tail=12))],'hold')]
    return R
# ------------------------------------------------------------------ farm duck
class Duck(Goose):
    coats=dict(white=dict(body='7a747a a6a0a4 cecaca ebe8e4 fbf9f2 ffffff',wing='686470 948e98 bcb8be dcdade f2f0ee',tail='686470 948e98 bcb8be dcdade'),
               khaki=dict(body='2e1e10 4c341c 6e4e2a 926c3c b48c52 d0ac70',bpat=speck(Mat('1e1208 36220e 523616 6e4c22'),.62,5,.8),head='22160c 3a2814 563c1e 705028 8a6634',wing='241608 402a12 5e421e 7e5c2c 9a763c',wpat=speck(Mat('161006 2a1c0a 422c12'),.5,8,.7),tail='241608 402a12 5e421e 7e5c2c'),
               pied=dict(body='7a747a a6a0a4 cecaca ebe8e4 fbf9f2 ffffff',bpat=lambda l,q,n:(l,[(fbm(q,.13,14)>.56,Mat('0c0a10 18151d 27232d 3a3541'))]),head='0c1410 16281e 22402e 346044 4a805a',wing='0c0a10 18151d 27232d 3a3541 524c59',tail='0c0a10 18151d 27232d 3a3541'))
    H=11.8; L=(9.8,6.6,7.0); HR=4.2; NK=(7.4,4.2,2.8); base=(.68,.34); leg=(3.8,4.0,1.3,.9); toe=5.4; bulge=1.6; cell=(88,72); gp=(42,12); stride=3.4; lift=2.6; hbob=.6; waddle=10; ln=(3.0,1.7)
    def head(s,h,q):
        R=s.HR; h.ell((0,0,0),(R*1.04,R*.96,R*.9),s.HEAD,1.4,q['g']); g=h.grp(); b=q['beak']
        for z in(1.0,-1.0): h.cone((R*.7,-.2,z*.7),(R+3.6,-1.2,z*1.2),1.35,.9,s.BEAK,1.4,g)
        j=h.at((R*.6,-1.5,0),rz(-b)); j.cone((0,0,0),(4.0,-.2,0),1.2,.9,s.BEAK,.4,g)
        if b>12: j.cone((.6,.8,0),(3.2,.6,0),.9,.55,MOUTH,.1,h.grp())
        s.eye(h,q,x=.3,y=.26)
def rows_duck(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a); R=common(s,T=('40 40 6','40 40 6','40 40','6 6 6 6','4 4 4 4'),idle=dict(fluff=.25))
    rest=dict(dy=-(s.H-s.L[1])+.2,sit=1,pitch=2,fluff=.5); sw=dict(water=1,dy=-s.H+s.L[1]*.4,sit=1,pitch=4)
    R+=[('Quacks',[D(30,ne=72,hp=6,beak=6),D(30,ne=78,hp=20,beak=34,dy=.5,tail=14),D(30,ne=74,hp=10,beak=4),D(30,ne=78,hp=18,beak=30,eye='happy',dy=.5,tail=14)],'6 9 6 12'),
     ('Wags its tail',[Y(tk=2.8,fluff=.7,tail=30,eye='happy'),Y(tk=-2.8,fluff=.7,tail=30,eye='happy'),Y(tk=1.8,fluff=.4,tail=22,eye='happy')],'4 4 4'),
     ('Flaps',[D(W+8,w=1,wa=62,pitch=36,ne=78,dy=2),D(W+8,w=1,wa=12,pitch=38,ne=80,dy=2.6,beak=14),D(W+8,w=1,wa=-32,pitch=32,ne=76,dy=1.8)],'4 4 5'),
     ('Nibbles the ground',[Y(pitch=-22,ne=-40,hp=-56,nl=1.3,beak=6),Y(pitch=-22,ne=-46,hp=-62,nl=1.34,beak=20,dx=.8),Y(pitch=-20,ne=-36,hp=-50,nl=1.28,beak=2,hs=18)],'6 6 6'),
     ('Preens',[Y(ns=154,ne=36,hp=-46,hs=166,nl=1.0,eye='half'),Y(ns=150,ne=20,hp=-62,hs=162,eye='shut'),Y(ns=160,ne=32,hp=-52,hs=172,beak=12,eye='half')],'10 12 10'),
     ('Looks up',[D(34,ne=80,hs=30,hr=22),D(34,ne=80,hs=30,hr=-20,eye='shut')],'30 20'),
     ('Sits',[D(W+4,**dict(rest,ne=66)),D(W+4,**dict(rest,ne=70,hs=34,beak=10))],'50 30'),
     ('Asleep, head tucked',[D(W+4,**dict(rest,ns=164,ne=26,hp=-30,hs=176,nl=.8,eye='shut')),D(W+4,**dict(rest,ns=164,ne=22,hp=-34,hs=176,nl=.76,eye='shut',fluff=.9))],'56 56'),
     ('Swims',[D(W,**dict(sw,ne=72)),D(W,**dict(sw,ne=68,hx=.8,dy=sw['dy']-.5)),D(W,**dict(sw,ne=72,tk=2,tail=16))],'14 14 14'),
     ('Dabbles, tail in the air',[D(W,**dict(sw,pitch=-36,ne=-60,hp=-80,dy=sw['dy']+.6)),D(W,**dict(sw,sit=0,pitch=-62,ne=-88,hp=-90,nl=.9,dy=sw['dy']+2.2,tk=1.6,FN=(-9.5,3.2,0),FF=(-7,.6,0),w=0)),D(W,**dict(sw,sit=0,pitch=-60,ne=-88,hp=-90,nl=.9,dy=sw['dy']+1.8,tk=-1.6,FN=(-7,.6,0),FF=(-9.5,3.2,0))),D(W,**dict(sw,ne=76,hp=26,beak=12,eye='happy'))],'8 16 16 14'),
     ('Held in time',[HELD(D(W+8,w=1,wa=62,pitch=36,ne=78,dy=2))],'hold')]
    return R
class Duckling(Duck):
    coats=dict(yellow=dict(body='8a5a0c c08a14 ecba28 ffdc50 fff094 fffbd0'),
               brown=dict(body='8a5a0c c08a14 ecba28 ffdc50 fff094',bpat=lambda l,q,n:(l,[(q[:,1]>-.6+noise(q,.6,3)*1.4,Mat('2a1a08 4a3010 6c481a 8c6226'))]),head='2a1a08 4a3010 6c481a 8c6226 a87a34'))
    H=5.4; L=(4.4,3.5,3.7); HR=3.2; NK=(2.8,2.8,2.4); base=(.6,.45); leg=(1.6,1.6,.75,.55); toe=2.6; bulge=0; cell=(48,40); gp=(22,8); stride=1.8; lift=1.6; bob=.4; hbob=.4; waddle=12; ln=(2.2,1.3)
    def wingshape(s): return (s.L[0]*.6,s.L[1]*.48,1.0)
    def head(s,h,q):
        R=s.HR; h.ell((0,0,0),(R,R*.96,R*.94),s.HEAD,1.2,q['g']); g=h.grp(); b=q['beak']
        for z in(.5,-.5): h.cone((R*.75,-.3,z),(R+2.0,-.8,z*1.3),.85,.6,s.BEAK,.8,g)
        h.at((R*.65,-1.1,0),rz(-b)).cone((0,0,0),(2.1,-.1,0),.75,.55,s.BEAK,.3,g); s.eye(h,q,x=.42,y=.2,big=False)
    def tailf(s,n,q): q['B'].cone((-s.L[0]*.8,s.L[1]*.2,0),(-s.L[0]*1.4,s.L[1]*.7,q['tk']*.3),1.5,.4,s.BODY,.8,q['g'])
def rows_duckling(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a); R=common(s,T=('36 36 6','36 36 6','36 36','4 4 4 4','3 3 3 3'))
    rest=dict(dy=-(s.H-s.L[1])+.2,sit=1,pitch=2,fluff=.6); sw=dict(water=1,dy=-s.H+s.L[1]*.4,sit=1,pitch=4)
    R+=[('Peeps',[D(30,ne=76,hp=10,beak=8),D(30,ne=86,hp=26,beak=40,eye='shut',dy=.4)],'10 14'),
     ('Wags its tail',[Y(tk=2.6,eye='happy'),Y(tk=-2.6,eye='happy')],'3 3'),
     ('Flaps',[Y(w=1,wa=55,pitch=26,dy=.8),Y(w=1,wa=-28,pitch=24,dy=1.2)],'3 3'),
     ('Nibbles',[Y(pitch=-24,ne=-40,hp=-54,nl=1.3),Y(pitch=-26,ne=-48,hp=-62,nl=1.4,beak=16)],'6 6'),
     ('Tumbles',[Y(pitch=-30,dy=-1,ne=20,hp=-30,FN=(-2,2,40),eye='wide',w=.8,wa=30),Y(pitch=-58,dy=-1.4,ne=-6,hp=-20,sit=1,w=1,wa=10,eye='shut'),Y(dy=-.6,fluff=1.2,hr=20,eye='half')],'5 16 20'),
     ('Sits',[Y(**dict(rest,ne=60)),Y(**dict(rest,ne=66,hs=36))],'40 30'),
     ('Asleep',[Y(**dict(rest,ne=28,nl=.7,hp=-32,eye='shut')),Y(**dict(rest,ne=22,nl=.6,hp=-36,eye='shut',fluff=1.2))],'50 50'),
     ('Swims',[D(W,**dict(sw,ne=72)),D(W,**dict(sw,ne=68,dy=sw['dy']-.4,tk=1.4))],'10 10'),
     ('Dives, bottom up',[D(W,**dict(sw,sit=0,pitch=-60,ne=-88,hp=-90,nl=.8,dy=sw['dy']+1.4,tk=1,FN=(-4.4,1.8),FF=(-3,.4))),D(W,**dict(sw,sit=0,pitch=-58,ne=-88,hp=-90,nl=.8,dy=sw['dy']+1.0,tk=-1,FN=(-3,.4),FF=(-4.4,1.8)))],'10 10'),
     ('Held in time',[HELD(Y(w=1,wa=55,pitch=26,dy=.8))],'hold')]
    return R
BIRDS=dict(hen=('hen','Hen',Hen,rows_hen,(150,70,40),dict(k=3)),rooster=('rooster','Rooster',Rooster,rows_rooster,(150,56,20),dict(k=3)),chick=('chick','Chick',Chick,rows_chick,(176,130,30),dict(k=4)),
           goose=('goose','Goose',Goose,rows_goose,(100,96,104),dict(k=2)),duck=('farm-duck','Farm duck',Duck,rows_duck,(120,92,50),dict(k=3)),duckling=('duckling','Duckling',Duckling,rows_duckling,(176,130,30),dict(k=4)))
if __name__=='__main__':
    import sys
    for a in sys.argv[1:]:
        if a in BIRDS:
            key,title,cls,rows,col,kw=BIRDS[a]; main(__name__,key,title,cls,rows,col,tuple(cls.coats),**kw)
