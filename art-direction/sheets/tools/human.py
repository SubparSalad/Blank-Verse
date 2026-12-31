"""Shared human body. A character is a Spec: sizes, colour ramps and a few drawing hooks. Poses come from poses.py and are in Caz units (90 tall); Spec.k scales them."""
from core import *
SKIN=Mat('5c2a28 9a4f38 cc7e50 eaa56e f9cb97',bias=.05); FACEM=Mat('7a3a30 b0623f d88c5a efae76 facd99',bias=.24,gain=.8)
VIEW=rx(9)
D=dict(yaw=42,pel=(0,40,0),pyaw=0,lean=4,tilt=0,twist=0,hyaw=0,hpitch=0,htilt=0,fR=(-6,6,5),fL=(6,6,-5),tR=None,tL=None,pR=0,pL=0,hR=(4,44,14),hL=(4,44,-14),eR=(-1,-.4,.5),eL=(-1,-.4,-.5),kR=None,kL=None,wind=(-2,0,0),flare=1,wpn=None,back=True,face='grin',open=None,extra=None,roll=0)
class Spec:
    k=1; headk=1; hipw=4.6; shw=8.6; thigh=18.2; shin=17.2; ua=12.6; fa=12.4; chest=(5.8,7.6,8.0); waist=(5.1,7.0,6.4); pelr=(5.6,5.4,7.2)
    skin=SKIN; facem=FACEM; pant=None; torso=None; eye=(74,60,52); brow=(38,18,22); lip=(96,28,30); beard=None; glasses=None; seed=1
    def leg(s,S,hip,ank,pole,toe,pitch,side): pass
    def head(s,S,c,R,sway): pass
    def trunk(s,S,C,Rc,W,Rp,q): pass
    def lower(s,S,q,o,Rb,Rp,wd,W): pass
    def arm(s,S,sh,el,w,a,side,Rc): pass
    def weapon(s,S,q): pass
    def onback(s,S,C,Rc,q): pass
def basehead(S,c,R,face,ear=True,jaw=(4.9,4.5,4.6),r=(6.9,7.3,6.2)):
    P=lambda q:c+R@np.asarray(q,float); g=S.grp()
    S.ell(c,R,r,face,2,g); S.ell(P((1.9,-4.2,0)),R,jaw,face,2.5,g); S.cone(P((6.6,-.9,0)),P((7.8,-2.2,0)),.5,.8,face,.8,g)
    if ear:
        for s in(1,-1): S.ell(P((-.6,-1.4,6.3*s)),R,(1.7,2.2,1.0),face)
    return P
_tone={}
def tone(m,d):
    """the same colours, a little lighter or darker"""
    if (id(m),d) not in _tone: n=Mat('000000'); n.r,n.gloss,n.pat,n.bias,n.gain=m.r,m.gloss,m.pat,m.bias+d,m.gain; _tone[id(m),d]=n; n.src=m
    return _tone[id(m),d]
def fist(S,c,a,m,r=2.4):
    """closed hand: back of the hand, a darker row of curled fingers below, a lighter thumb across the viewer's side"""
    a=nrm(a); g=S.grp(); S.cone(c-a*1.1,c+a*.9,r-.2,r,m,1,g); dn=nrm(A(0,-1,0)-a*(-a[1])) if abs(a[1])<.95 else A(1,0,0); z=nrm(A(0,0,1)-a*a[2]) if abs(a[2])<.95 else A(1,0,0)
    S.cone(c+a*.2+dn*1.5,c+a*1.7+dn*1.1,1.45,1.35,tone(m,-.16)); S.cone(c-a*.5+z*(r-.5)-dn*.7,c+a*1.7+z*(r-.6)-dn*.1,.95,.8,tone(m,.14))
def openhand(S,c,a,up,m,r=2.2):
    """open hand: palm and four short fingers"""
    g=S.grp(); a=nrm(a); up=nrm(up-a*np.dot(up,a)); sd=np.cross(a,up); S.ell(c,frame(a,up),(2.6,2.9,1.7),m,1,g)
    for i in(-1.5,-.5,.5,1.5): S.cone(c+a*1.8+up*i*1.35,c+a*(6.0-abs(i)*.5)+up*i*2.3,.95,.75,m)
    S.cone(c+up*2.0,c+up*4.8+a*1.6,.95,.8,m)
def boot(S,kn,ank,toe,pitch,m,cap=None,sole=None,strap=None,top=.66,size=1.0,brass=None,heel=0):
    b=S.grp(); d=kn-ank
    S.cone(ank+d*top,ank+d*(top-.1),4.5*size,4.0*size,m,.8,b); S.cone(ank+d*(top-.1),ank-d*.05,3.8*size,3.9*size,m,1,b)
    if strap is not None:
        for t in(top-.19,.16):
            q=ank+d*t; dd=nrm(d); S.cone(q-dd*.55,q+dd*.55,4.35*size,4.35*size,strap)
            if brass is not None: S.box(q+nrm(toe)*4.0*size,frame(toe,dd),(.8,1.1,1.3),.3,brass)
    f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda q:ank+F@(np.asarray(q,float)*A(size,1,size))
    S.ell(P((2.6,-2.0,0)),F,(7.2*size,4.3*min(1,size+.05),4.4*size),m,1.8,b)
    if cap is not None: S.ell(P((7.4,-2.3,0)),F,(5.2*size,4.1*min(1,size+.05),4.7*size),cap)
    else: S.ell(P((6.4,-2.7,0)),F,(5.0*size,3.4,4.0*size),m,1.8,b)
    if sole is not None: S.box(P((3.6,-5.2,0)),F,(9.2*size,1.1,4.4*size),.9,sole); S.box(P((-2.9,-5.1,0)),F,(2.6,1.4,3.9*size),.6,sole)
def tails(S,q,o,Rb,Rp,wd,m,a0=82,a1=171,L0=28,tip=None,n=7,side=(1,-1),rf=5.9,rs=7.4,fl=6.5,fs=5.5,r=.55,stiff=.42,wave=1.3):
    """hanging cloth, one panel each side, angles measured from the front"""
    f=q['flare']
    for s in side:
        cols=np.linspace(a0,a1,7); G=np.zeros((n,7,3)); tp=tip or ([.96,.74,1.06,.82,1.1,.80,.92] if s>0 else [.9,.78,1.1,.8,1.02,.84,.98])
        for j,an in enumerate(cols):
            a=math.radians(an); out=Rp@A(math.cos(a),0,s*math.sin(a)); root=o+Rb@A(rf*math.cos(a),0,s*rs*math.sin(a)); sd=math.sin(a)
            for i in range(n):
                t=i/(n-1); L=L0*(tp[j] if i==n-1 else .9*min(1,tp[j]+.1)); w_=np.linalg.norm(wd)
                G[i,j]=root+out*(t**1.25*(fl+fs*sd)*f+1.0)*(1 if t>0 else .8)+A(0,-L*t*(1-stiff*min(1.6,w_/14)*t),0)+wd*t**1.4+out*math.sin(j*2.6)*wave*t
                G[i,j][1]=max(G[i,j][1],1.0)
        S.cloth(G,r,m,.35)
def build(sp,p):
    q=dict(D); q.update(p); k=sp.k; S=Scene(); y=q['yaw']; sc=lambda v_:A(*v_)*k
    roll=rz(q['roll']); Rp=roll@ry(-(y+q['pyaw'])); pel=sc(q['pel']); Rc=roll@ry(-(y+q['twist']))@rz(-q['lean'])@rx(q['tilt']); Rh=roll@ry(-(y+q['hyaw']))@rz(q['hpitch']-q['lean']*.25)@rx(q['htilt'])
    C=lambda v_:pel+Rc@A(*v_); W=lambda v_:pel+Rp@A(*v_)
    q.update(pelw=pel,C=C,W=W,Rc=Rc,Rp=Rp,Rh=Rh)
    for s,f,t,pt,kp in((1,q['fR'],q['tR'],q['pR'],q['kR']),(-1,q['fL'],q['tL'],q['pL'],q['kL'])):
        hip=W((0,0,sp.hipw*s)); toe=nrm(roll@ry(-(y+(t if t is not None else 14*s)))[:,0]); sp.leg(S,hip,sc(f),toe+A(0,.35,0) if kp is None else A(*kp),toe,pt,s)
    Rb=Rp@rz(-q['lean']*.4); o=W((0,4.0,0)); wd=A(*q['wind']); q.update(belt=o,Rb=Rb)
    sp.trunk(S,C,Rc,W,Rp,q); sp.lower(S,q,o,Rb,Rp,wd,W)
    for s,h_,e in((1,q['hR'],q['eR']),(-1,q['hL'],q['eL'])):
        sh=C((0,22.4,sp.shw*s)); w=sc(h_); el,w=ik(sh,w,sp.ua,sp.fa,A(*e)); a=nrm(w-el); q['w'+('R' if s>0 else 'L')]=w; q['a'+('R' if s>0 else 'L')]=a
        sp.arm(S,sh,el,w,a,s,Rc,q['open'] and ('R' if s>0 else 'L') in q['open'],q)
    hc=C((1.0,34.2+getattr(sp,'neck',0),0))+Rh@A(.6,0,0); q['hc']=hc; sp.head(S,hc,Rh,-wd[0]*.05,q)
    S.layer='weapon'
    if q['wpn'] is not None: sp.weapon(S,q,*q['wpn'])
    elif q['back']: sp.onback(S,C,Rc,q)
    S.layer='body'
    if q['extra']: q['extra'](S,q,sp)
    return S,q,hc,Rh
def stamps(sp,hc,Rh,face,foot=(70,16)):
    f=VIEW@Rh[:,0]; ang=math.degrees(math.atan2(f[0],f[2])); a=abs(ang); skin=tuple(int(v) for v in sp.facem.r[3]); dk=tuple(int(v) for v in sp.facem.r[1]); cl=tuple(int(v) for v in sp.facem.r[0]*.92+sp.facem.r[1]*.08)
    F={'k':sp.brow,'w':(255,248,232),'e':sp.eye,'m':sp.lip,'s':skin,'d':dk,'c':cl,'t':(120,190,235),'g':(255,236,170)}; hk=sp.headk
    def go(img,al,Z,T):
        H,W=al.shape
        def at(q): p=T(hc+Rh@(A(*q)*hk)); return p[0]+foot[0],H-foot[1]-p[1]
        def px(x,y,k):
            x,y=int(x),int(y)
            if 0<=x<W and 0<=y<H and al[y,x]: img[y,x,:3]=F[k]
        if a>112 or f[1]<-.93: return
        for s in(1,-1):
            vis=T(Rh@A(.9,0,.38*s))[2]
            if vis<.12: continue
            x,y=at((6.6,.1,2.9*s)); x,y=math.floor(x),math.floor(y); inn=-1 if (at((6.6,0,0))[0]<x+.5) else 1; wide=vis>.45
            if face in('sleep','happy','hurt','calm'):
                for i in((0,-inn) if wide else (0,)): px(x+i,y+(1 if face!='happy' else 0),'k')
                if face=='happy' and wide: px(x+inn,y+1,'k'); px(x-2*inn,y+1,'k')
                if face=='hurt': px(x+inn,y,'k'); px(x-inn,y-1,'k')
                continue
            up={'shock':-1,'sad':0}.get(face,0)
            if sp.brow:
                for i in((0,-inn) if wide else (0,)): px(x+i,y-1+up,'k')
                if wide and face in('grin','angry','shut'): px(x+inn,y+(0 if face!='shut' else -1),'k')
                if wide and face=='sad': px(x+inn,y-2,'k')
            if wide and face!='angry': px(x,y,'e'); px(x,y+1,'e'); px(x-inn,y,'w'); px(x-inn,y+1,'w')
            elif wide: px(x,y+1,'e'); px(x-inn,y,'e'); px(x-inn,y+1,'w')
            else: px(x,y,'e'); px(x,y+1,'e')
            if getattr(sp,'lash',False) and wide and face!='shock': px(x-2*inn,y,'k')
            if face=='sad' and s>0: px(x-inn,y+3,'t')
        x,y=at((6.6,-4.4,.6 if a>20 else 0)); x,y=math.floor(x),math.floor(y); sg=1 if ang>=0 else -1
        if face=='grin':
            for i in(-1,0,1): px(x+i,y,'w')
            px(x-2*sg,y,'m'); px(x-1,y+1,'m'); px(x,y+1,'m')
        elif face in('happy',):
            for i in(-1,0,1): px(x+i,y,'m'); 
            px(x,y+1,'m')
        elif face=='angry':
            for i in(-1,0,1): px(x+i,y,'w'); px(x+i,y-1,'m')
        elif face=='talk': px(x,y,'m'); px(x+sg,y,'m'); px(x,y+1,'m')
        elif face in('shock','hurt'):
            for i in(-1,0,1):
                for j in((0,1,2) if face=='shock' else (0,1)): px(x+i,y+j,'m')
        elif face=='sad': px(x-1,y+1,'c'); px(x,y,'c'); px(x+1,y+1,'c')
        elif face=='calm': px(x-1,y,'d'); px(x,y,'c'); px(x+1,y,'c'); px(x+2 if ang>=0 else x-2,y-1,'d')
        else: px(x-1,y,'c'); px(x,y,'c'); px(x+1,y,'c')
        if a<40: x,y=at((7.2,-2.2,.3)); px(math.floor(x),math.floor(y),'d')
        if sp.glasses:
            for s in(1,-1):
                if T(Rh@A(.9,0,.38*s))[2]<.12: continue
                x,y=at((6.9,-.2,2.9*s)); x,y=math.floor(x),math.floor(y)
                for i,j in((-1,-2),(0,-2),(-2,-1),(1,-1),(-2,0),(1,0),(-2,1),(1,1),(-1,2),(0,2)): 
                    if 0<=y+j<H and 0<=x+i<W and al[y+j,x+i]: img[y+j,x+i,:3]=sp.glasses
    return go
def shot(sp,p,layers=False,**k):
    if getattr(sp,'cell',None): k.setdefault('size',sp.cell); k.setdefault('foot',sp.foot)
    S,q,hc,Rh=build(sp,p); st=[stamps(sp,hc,Rh,q['face'],k.get('foot',(70,16)))]; full=render(S,VIEW,stamps=st,**k)
    if not layers: return full
    body=render(S,VIEW,stamps=st,only=('body',),**k); w=full.copy(); same=(full==body).all(-1); w[same]=0; return full,body,w
