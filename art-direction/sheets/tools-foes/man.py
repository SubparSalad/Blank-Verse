"""Two-legged body on the foe kit. Poses use the same words as Caz's (world positions in Caz units, 90 tall); Man.k scales the pose.
Frames handed to the hooks: B chest (origin at the hips, y up the spine, x forward, z to the figure's right), W hips, H head centre."""
from pal import *
D0=dict(yaw=42,pel=(0,40,0),pyaw=0,lean=4,tilt=0,twist=0,hyaw=0,hpitch=0,htilt=0,fR=(-6,6,5),fL=(6,6,-5),tR=None,tL=None,pR=0,pL=0,hR=(4,44,14),hL=(4,44,-14),eR=(-1,-.4,.5),eL=(-1,-.4,-.5),kR=None,kL=None,wind=(-2,0,0),flare=1,wpn=None,face='shut',open='',roll=0,lamp=1.,x=0)
class Man:
    k=1; hipw=4.6; hipy=0; shw=8.6; shy=22.4; shx=0; thigh=18.2; shin=17.2; ua=12.6; fa=12.4; neck=(1.6,34.2,0); base={}
    brow=(38,18,22); eye=(60,44,40); lip=(96,28,30); headk=1; glasses=None; facer=None; faces=True; mouth=True
    def leg(s,n,hip,kn,ank,toe,pitch,side,q): pass
    def torso(s,B,W,q): pass
    def head(s,H,q): pass
    def arm(s,n,sh,el,w,side,B,q): pass
    def weapon(s,n,q,grip,d,up): pass
    def extra(s,n,q): pass
    def build(s,p):
        q=dict(D0); q.update(s.base); q.update(p); k=s.k; n=N(); y=q['yaw']; sc=lambda v:A(*v)*k+A(q['x'],0,0); roll=rz(q['roll']); pel=sc(q['pel'])
        W=n.at(pel,roll@ry(-(y+q['pyaw']))); B=n.at(pel,roll@ry(-(y+q['twist']))@rz(-q['lean'])@rx(q['tilt'])); H=n.at(B.P(s.neck),roll@ry(-(y+q['hyaw']))@rz(q['hpitch']-q['lean']*.25)@rx(q['htilt'])); q.update(B=B,W=W,H=H)
        for sd,f,t,pt,kp in((1,q['fR'],q['tR'],q['pR'],q['kR']),(-1,q['fL'],q['tL'],q['pL'],q['kL'])):
            hip=W.P((0,s.hipy,s.hipw*sd)); toe=nrm(roll@ry(-(y+(t if t is not None else 14*sd)))[:,0]); kn,ank=ik(hip,sc(f),s.thigh,s.shin,toe+A(0,.35,0) if kp is None else A(*kp)); s.leg(n,hip,kn,ank,toe,pt,sd,q)
        s.torso(B,W,q)
        for sd,h_,e in((1,q['hR'],q['eR']),(-1,q['hL'],q['eL'])):
            sh=B.P((s.shx,s.shy,s.shw*sd)); el,w=ik(sh,sc(h_),s.ua,s.fa,A(*e)); L='R' if sd>0 else 'L'; q['w'+L],q['e'+L],q['s'+L]=w,el,sh; s.arm(n,sh,el,w,sd,B,q)
        s.head(H,q)
        if q['wpn'] is not None:
            g,d,u=q['wpn']; g=q['wR'] if g=='R' else q['wL'] if g=='L' else sc(g); n.S.layer='weapon'; s.weapon(n,q,g,nrm(d),A(*u)); n.S.layer='body'
        s.extra(n,q)
        if s.faces: n.S.fn=[facepix(s,H,q['face'])]
        return n
    def shot(s,p,**k): c=dict(yaw=0,pitch=9); c.update(k); return render(s.build(p),**c)
def bone(n,a,b,up=(0,0,1)):
    """frame at a with x running to b"""
    d=nrm(np.asarray(b,float)-a); u=np.asarray(up,float); u=u-d*np.dot(u,d); u=nrm(u) if np.linalg.norm(u)>.05 else nrm(np.cross(d,A(0,1,0) if abs(d[1])<.9 else A(1,0,0))); return n.at(a,np.array([d,u,np.cross(d,u)]).T),float(np.linalg.norm(np.asarray(b,float)-a))
def footframe(n,ank,toe,pitch):
    f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); return n.at(ank,np.array([f,up,np.cross(f,up)]).T)
def boot(n,kn,ank,toe,pitch,m,cap=None,sole=None,top=.66,size=1.,strap=None,cuff=None):
    b=n.grp(); d=kn-ank; n.cone(ank+d*top,ank+d*(top-.1),4.5*size,4.0*size,m,.8,b); n.cone(ank+d*(top-.1),ank-d*.05,3.8*size,3.9*size,m,1,b)
    if cuff: n.cone(ank+d*(top+.03),ank+d*(top-.07),5.0*size,4.6*size,cuff)
    if strap:
        for t in(top-.19,.16): dd=nrm(d); n.cone(ank+d*t-dd*.5,ank+d*t+dd*.5,4.3*size,4.3*size,strap)
    F=footframe(n,ank,toe,pitch); z=size; F.ell((2.6*z,-2,0),(7.2*z,4.3,4.4*z),m,1.8,b)
    if cap: F.ell((7.4*z,-2.3,0),(5.2*z,4.1,4.7*z),cap)
    else: F.ell((6.4*z,-2.7,0),(5.0*z,3.4,4.0*z),m,1.8,b)
    if sole: F.box((3.6*z,-5.2,0),(9.2*z,1.1,4.4*z),.9,sole); F.box((-2.9*z,-5.1,0),(2.6,1.4,3.9*z),.6,sole)
def hand(n,c,a,m,r=2.4,open=False,up=(0,1,0)):
    a=nrm(a); g=n.grp()
    if not open: n.cone(c-a,c+a,r-.05,r+.1,m,1,g); return
    f,_=bone(n,c,c+a,up); f.ell((0,0,0),(2.6*r/2.4,2.9*r/2.4,1.7*r/2.4),m,1,g)
    for i in(-1.5,-.5,.5,1.5): n.cone(f.P((1.8,i*1.35*r/2.4,0)),f.P(((6-abs(i)*.5)*r/2.4,i*2.2*r/2.4,0)),.95*r/2.4,.75*r/2.4,m)
    n.cone(f.P((0,2,0)),f.P((1.8,4.8*r/2.4,0)),.95,.8,m)
def facepix(sp,H,face):
    """eyes, brows and mouth as hand-set pixels, same marks as the heroes'"""
    hc,R=H.o,H.R; hk=sp.headk
    def go(img,al,Z,T,zoom,foot):
        F={'k':sp.brow,'w':(255,248,232),'e':sp.eye,'m':sp.lip,'d':sp.facer or (150,84,58),'t':(120,190,235)}; h,w=al.shape; f=T(R[:,0]); a=abs(math.degrees(math.atan2(f[0],f[2])))
        if a>112 or f[1]<-.93: return
        def at(q): p=T(hc+R@(A(*q)*hk)); return p[0]*zoom+foot[0],h-foot[1]-p[1]*zoom
        def px(x,y,k):
            x,y=int(x),int(y)
            if 0<=x<w and 0<=y<h and al[y,x]: img[y,x,:3]=F[k]
        for s in(1,-1):
            vis=T(R@A(.9,0,.38*s))[2]
            if vis<.12: continue
            x,y=at((6.6,.1,2.9*s)); x,y=math.floor(x),math.floor(y); inn=-1 if at((6.6,0,0))[0]<x+.5 else 1; wide=vis>.45
            if face in('sleep','happy','hurt','calm'):
                for i in((0,-inn) if wide else (0,)): px(x+i,y+(face!='happy'),'k')
                if face=='happy' and wide: px(x+inn,y+1,'k'); px(x-2*inn,y+1,'k')
                if face=='hurt': px(x+inn,y,'k'); px(x-inn,y-1,'k')
                continue
            up=-1 if face=='shock' else 0
            for i in((0,-inn) if wide else (0,)): px(x+i,y-1+up,'k')
            if wide and face in('grin','angry','shut'): px(x+inn,y-(face=='shut'),'k')
            if wide and face=='sad': px(x+inn,y-2,'k')
            if wide and face!='angry': px(x,y,'e'); px(x,y+1,'e'); px(x-inn,y,'w'); px(x-inn,y+1,'w')
            elif wide: px(x,y+1,'e'); px(x-inn,y,'e'); px(x-inn,y+1,'w')
            else: px(x,y,'e'); px(x,y+1,'e')
            if sp.glasses:
                for i,j in((-1,-2),(0,-2),(-2,-1),(1,-1),(-2,0),(1,0),(-2,1),(1,1),(-1,2),(0,2)):
                    if 0<=y+j<h and 0<=x+i<w and al[y+j,x+i]: img[y+j,x+i,:3]=sp.glasses
        if not sp.mouth: return
        x,y=at((6.6,-4.4,.6 if a>20 else 0)); x,y=math.floor(x),math.floor(y); sg=1 if f[0]>=0 else -1; r3=(-1,0,1)
        if face=='grin': [px(x+i,y,'w') for i in r3]; px(x-2*sg,y,'m'); px(x-1,y+1,'m'); px(x,y+1,'m')
        elif face=='happy': [px(x+i,y,'m') for i in r3]; px(x,y+1,'m')
        elif face=='angry': [(px(x+i,y,'w'),px(x+i,y-1,'m')) for i in r3]
        elif face=='talk': px(x,y,'m'); px(x+sg,y,'m'); px(x,y+1,'m')
        elif face in('shock','hurt','shout'): [px(x+i,y+j,'m') for i in r3 for j in((0,1) if face=='hurt' else (0,1,2))]
        elif face=='sad': px(x-1,y+1,'d'); px(x,y,'d'); px(x+1,y+1,'d')
        else: [px(x+i,y,'d') for i in r3]
    return go
