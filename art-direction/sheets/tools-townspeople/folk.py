"""Townspeople kit for Blank Verse. Builds on core.py (the shared figure kit): one parametric body, swappable heads, hair, hats, clothes and props.
Body space: x forward, y up, z to the figure's own right. Hands are given from the shoulder in arm lengths, feet from the ground point in hip heights,
so one pose fits every body. One unit is one game pixel."""
import sys; sys.path[:0]=['scratch/w/s3']
from core import *
import colorsys
def hx(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def M(mid,gloss=0,n=6,bias=0,gain=1,pat=None,hi=.20,lo=.80):
    """ramp from one middle colour: shade leans to plum, light leans to warm cream"""
    m=hx(mid); d=np.array([30,14,26.]); w=np.array([255,236,190.]); ts=np.linspace(-1,1,n); out=[]
    for t in ts:
        c=m*(1+t*lo)+d*(-t*lo) if t<0 else np.minimum(m*(1+.30*t),255)*(1-t*hi)+w*(t*hi); out.append('%02x%02x%02x'%tuple(int(max(0,min(255,round(v)))) for v in c))
    return Mat(' '.join(out),gloss=gloss,bias=bias+.03,gain=gain,pat=pat)
class O(dict):
    __getattr__=dict.get
    def __setattr__(s,k,v): s[k]=v
SKINS=dict(fair='d8946a',rosy='d58662',tan='bb7544',olive='ad7645',brown='8a4f30',deep='653720',pale='dea07c')
# shared stuff
LEA=M('6a452a'); LEAD=M('46301f'); BRASS=Mat('2f1c10 5a3916 86601f b4862e dcb14e ffe9a0',gloss=.25,gain=.8); IRON=Mat('16161c 2f2f37 4c4b52 6d6a70 95918f c9c3b8',gloss=.3); STEEL=Mat('3a3942 5f5d66 8b888a bdb8b0 ebe5d6 fffdf0',gloss=.35,bias=.05)
WOOD=M('6d4728'); WOODL=M('9a6b3d'); WHITE=Mat('5c5058 8d7f80 bfb09f e4d8bf fbf4de',bias=.06); CREAM=Mat('55433d 8a735f b9a07f dcc8a0 f4e6c4',bias=.05); SOLE=Mat('1a1210 2b1d17 41301f')
BODY=dict(  # hip height, torso to shoulder, shoulder half width, upper arm, forearm, chest(x,y,z), belly(x,y,z), pelvis z, limb, head, hunch, neck, hand, boot
 man  =O(hip=37,tl=21.5,sw=8.4,ua=12,fa=11.6,ch=(5.8,7.6,8.0),be=(5.4,7,6.6),pz=6.6,limb=1.0,hs=1.10,hunch=0,neck=6.4,hand=1.05,boot=1.0),
 lean =O(hip=39,tl=22,sw=7.6,ua=12.4,fa=12,ch=(5.0,7.6,7.0),be=(4.6,7,5.8),pz=6,limb=.86,hs=1.08,hunch=4,neck=7,hand=1.0,boot=.95),
 big  =O(hip=38,tl=25,sw=11.4,ua=13.2,fa=12.6,ch=(7.6,9,11),be=(6.8,8,8.6),pz=8,limb=1.38,hs=1.08,hunch=4,neck=6.2,hand=1.3,boot=1.16),
 stout=O(hip=33,tl=21.5,sw=9.4,ua=11.6,fa=11,ch=(7.0,7.8,9.0),be=(9.6,8.6,10),pz=9,limb=1.14,hs=1.14,hunch=0,neck=5.6,hand=1.12,boot=1.04),
 woman=O(hip=36,tl=20,sw=7.0,ua=11.2,fa=11,ch=(5.0,7.0,6.5),be=(4.4,6.6,5.4),pz=6.8,limb=.84,hs=1.10,hunch=0,neck=6.2,hand=.94,boot=.9,bust=1),
 matron=O(hip=33,tl=20.5,sw=8.6,ua=11.2,fa=10.8,ch=(6.8,7.4,8.2),be=(8.0,8,8.8),pz=9.4,limb=1.12,hs=1.16,hunch=0,neck=5.4,hand=1.05,boot=.98,bust=1.35),
 oldm =O(hip=33,tl=20.5,sw=7.6,ua=11.8,fa=11.4,ch=(5.4,7.4,7.2),be=(5.4,7,6.4),pz=6.6,limb=.92,hs=1.14,hunch=30,neck=6.4,hand=1.06,boot=1.06),
 gran =O(hip=25,tl=18.5,sw=8.0,ua=10.6,fa=10.2,ch=(6.8,7.0,7.6),be=(7.6,7.4,8.0),pz=8.6,limb=1.05,hs=1.18,hunch=20,neck=5.0,hand=1.1,boot=1.12,bust=1.1),
 child=O(hip=22.5,tl=14.2,sw=5.2,ua=8.2,fa=8.0,ch=(4.4,5.4,5.0),be=(4.3,5,4.7),pz=4.9,limb=.72,hs=1.06,hunch=0,neck=5.2,hand=.80,boot=.86),
 small=O(hip=18,tl=12.4,sw=4.7,ua=7.2,fa=6.8,ch=(4.2,4.9,4.6),be=(4.3,4.6,4.5),pz=4.7,limb=.70,hs=1.02,hunch=0,neck=4.8,hand=.78,boot=.82))
PD=dict(yaw=62,bob=0,lean=0,tilt=0,twist=0,hyaw=0,hpitch=0,htilt=0,fR=(0,0,.17),fL=(0,0,.17),tR=None,tL=None,pR=0,pL=0,kR=None,kL=None,hR=(.10,-.93,.16),hL=(.10,-.93,.16),eR=(-.7,-.2,.5),eL=(-.7,-.2,.5),wR=None,wL=None,
 gR='fist',gL='fist',eye='open',brow=0,mouth='flat',wind=(0,0,0),shift=(0,0),dx=0,held=None,flare=1.0)
def V(*a): return A(*a)
def patch(u,w,cu,cw,ru,rw,seed=0): return ((u-cu)/ru)**2+((w-cw)/rw)**2+.22*np.sin(u*37+w*23+seed)<1
# ---------------------------------------------------------------- figure
class Fig:
    def __init__(s,ch,pose):
        s.ch=ch; b=s.b=O(BODY[ch['body']]); b.update(ch.get('bodyx',{})); p=s.p=O(PD); p.update(ch.get('base',{})); p.update(pose); S=s.S=Scene(); y=p.yaw
        s.skin=ch['skinm']; s.face=ch['facem']; s.hairm=ch['hairm']
        s.Rp=ry(-y); s.o=V(0,b.hip+p.bob,0)+s.Rp@V(p.shift[0],0,p.shift[1])+V(p.dx,0,0)
        tl=b.tl; s.yw=tl*.42; s.Rl=ry(-(y+p.twist*.35))@rz(-p.lean*.55)@rx(p.tilt*.5); s.Rc=ry(-(y+p.twist))@rz(-(p.lean+b.hunch))@rx(p.tilt); s.wp=s.o+s.Rl@V(0,s.yw,0)
        s.Rh=ry(-(y+p.twist*.5+p.hyaw))@rz(p.hpitch-p.lean*.3-b.hunch*.22)@rx(p.htilt)
        s.legs(); s.trunk(); s.arms(); s.head()
        for f in ch.get('extras',[]): f(s)
        if p.held:
            for h in (p.held if isinstance(p.held,list) else [p.held]): h[0](s,*h[1:])
    W=lambda s,*v:s.o+s.Rp@A(*v)
    C=lambda s,*v:s.wp+s.Rc@(A(*v)-A(0,s.yw,0))
    def P(s,*v): return s.hc+s.Rh@(A(*v)*s.b.hs)
    # legs
    def legs(s):
        b,p,S,ch=s.b,s.p,s.S,s.ch; L=O(ch.get('legs',{})); th=(b.hip-5.8*b.boot)*.53; sh=(b.hip-5.8*b.boot)*.52; s.kn={}; s.an={}
        for k,f,t,pt,kp in((1,p.fR,p.tR,p.pR,p.kR),(-1,p.fL,p.tL,p.pL,p.kL)):
            hip=s.W(0,0,b.pz*.62*k); toe=nrm(ry(-(p.yaw+(t if t is not None else 18)*k))[:,0]); an=s.Rp@V(f[0]*b.hip,0,f[2]*b.hip*k)+V(p.dx,(5.6*b.boot)+f[1]*b.hip,0)
            kn,an=ik(hip,an,th,sh,toe*1.0+V(0,.3,0) if kp is None else s.Rp@(A(*kp)*[1,1,k])); s.kn[k]=kn; s.an[k]=an; l=b.limb; m=L.m or LEAD; d=nrm(kn-an)
            kind=L.kind or 'trousers'
            if kind=='trousers':
                g=S.grp(); S.cone(hip,kn,5.6*min(l,1.2),4.9*l,m,2.2,g,1); S.cone(kn,an+(kn-an)*.42,4.9*l,(5.3 if L.baggy else 4.4)*l,m,2.2,g,2)
                S.cone(an+(kn-an)*.42,an+(kn-an)*(.30 if L.tuck else .20),(5.2 if L.baggy else 4.5)*l,(4.2 if L.tuck else 4.7)*l,m,1.2,g,2)
            elif kind=='shorts':
                g=S.grp(); S.cone(hip,hip+(kn-hip)*.72,5.8*l,5.9*l,m,2,g,1); S.cone(hip+(kn-hip)*.6,kn,3.9*l,3.5*l,s.skin,.5); S.cone(kn,an+(kn-an)*.3,3.6*l,3.2*l,s.skin,1)
            elif kind=='bare':
                S.cone(hip,kn,4.2*l,3.6*l,s.skin,.5); S.cone(kn,an+(kn-an)*.3,3.6*l,3.1*l,s.skin,1)
            elif kind=='stocking':
                S.cone(hip,kn,3.8*l,4.0*l,ch.get('seat') or m,1); S.cone(kn,an,3.8*l,3.0*l,m,1)
            if L.sock: S.cone(an+(kn-an)*.46,an+(kn-an)*.18,3.7*l,3.6*l,L.sock,.4); S.cone(an+(kn-an)*.50,an+(kn-an)*.44,4.1*l,4.1*l,L.sock,.4)
            if L.kneewrap: S.cone(kn+d*2.2,kn-d*2.2,5.3*l,5.2*l,L.kneewrap,.4)
            s.boot(an,kn,toe,pt,L,b.boot)
            if L.guard: S.ell(kn+toe*2.6*l,frame(toe,d),V(3.4,3.9,3.9)*l,L.guard)
    def boot(s,an,kn,toe,pitch,L,k):
        S=s.S; m=L.boot or LEA; h={'shoe':.16,'boot':.40,'wader':.92,'clog':.08,'slipper':.06}[L.shoe or 'boot']; l=s.b.limb; g=S.grp(); d=nrm(kn-an)
        if h>.1: S.cone(an+(kn-an)*h,an+(kn-an)*(h-.12),(4.7 if h>.3 else 3.9)*l,(4.3 if h>.3 else 3.8)*l,m,.8,g)
        if h>.3: S.cone(an+(kn-an)*(h-.1),an,4.0*l,3.7*l,m,1,g); S.cone(an+(kn-an)*(h+.02),an+(kn-an)*(h-.07),(5.1)*l,(5.0)*l,L.cuff or m,.3)
        f=nrm(nrm(toe)*math.cos(math.radians(pitch))+V(0,math.sin(math.radians(pitch)),0)); up=nrm(V(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda *q:an+F@(A(*q)*k)
        S.ell(P(2.4,-2.0,0),F,V(6.9,4.1,4.2)*k,m,1.8,g); S.ell(P(6.7,-2.4,0),F,V(4.9,3.7,4.4)*k,L.cap or m,.8,None if L.cap else g)
        S.box(P(3.2,-5.0,0),F,V(8.6,1.0,4.1)*k,.8,SOLE)
        if (L.shoe or 'boot') in('boot','wader') and k>.8: S.box(P(-2.8,-4.9,0),F,V(2.6,1.3,3.7)*k,.6,SOLE)
        if L.strap: S.cone(an+d*2.4,an+d*1.2,4.5*l,4.5*l,L.strap); S.box(an+d*1.8+nrm(toe)*4.2*l,frame(toe,d),(.7,1.0,1.2),.3,BRASS)
        if L.lace:
            for t in(1.0,3.2): S.cone(P(t+1.8,2.0-t*.35,-1.8),P(t+1.8,2.0-t*.35,1.8),.55,.55,L.lace)
    # trunk
    def trunk(s):
        b,S,ch=s.b,s.S,s.ch; tl=b.tl; m=ch['trunk']; lm=O(ch.get('legs',{})); pm=ch.get('seat') or lm.m or LEAD
        S.ell(s.W(0,.6,0),s.Rp,(b.be[0]*1.0,5.4,b.pz),pm,2)
        g=S.grp(); S.ell(s.C(0,tl*.80,0),s.Rc,b.ch,m,3.2,g,('t',tl*.80)); S.ell(s.C(b.be[0]*.10,tl*.36,0),(s.Rc+s.Rl)/2 if b.hunch<5 else s.Rl,b.be,m,3.2,g,('t',tl*.36))
        if b.bust:
            for k in(1,-1): S.ell(s.C(b.ch[0]*.58,tl*.74,b.ch[2]*.40*k),s.Rc,V(3.4,3.5,3.5)*b.bust,m,2.4,g,('t',tl*.74,b.ch[0]*.58,b.ch[2]*.40*k))
        nb=s.C(b.hunch*.02,tl+1.4,0); s.nb=nb; hc=nb+(s.Rc@V(.6,b.neck,0)*.45+s.Rh@V(.8+b.hunch*.045,b.neck,0)*.55)+s.Rh@V(0,3.0*b.hs,0); s.hc=hc
        S.cone(nb-s.Rc@V(0,1,0),nb+(hc-nb)*.62,3.0*b.limb**.5,2.8*b.limb**.5,s.skin)
    # arms
    def arms(s):
        b,p,S,ch=s.b,s.p,s.S,s.ch; a=O(ch.get('arms',{})); s.w={}; s.a={}; s.el={}; al=b.ua+b.fa; l=b.limb
        for k,h,e,wd,gr in((1,p.hR,p.eR,p.wR,p.gR),(-1,p.hL,p.eL,p.wL,p.gL)):
            sh=s.C(0,b.tl,b.sw*k); w=s.C(*(A(*wd)*[1,1,k])) if wd is not None else sh+s.Rp@(A(*h)*[1,1,k])*al; el,w=ik(sh,w,b.ua,b.fa,s.Rp@(A(*e)*[1,1,k])); f=nrm(w-el); s.w[k],s.a[k],s.el[k]=w,f,el
            kind=(a.kindR if k>0 else a.kindL) or a.kind or 'long'; m=a.m or ch['trunk']; g=S.grp(); sk=s.skin
            if kind=='none':
                S.ell(sh,s.Rc,V(3.7,3.9,3.6)*l,sk,2,g); S.cone(sh,el,3.4*l,2.8*l,sk,2,g); S.cone(el,w-f*1.6,2.9*l,2.2*l,sk,1.4,g)
            elif kind=='short':
                S.cone(el+(sh-el)*.45,el,2.7*l,2.5*l,sk,1); S.cone(el,w-f*1.6,2.7*l,2.1*l,sk,1); S.ell(sh,s.Rc,V(3.9,4.0,3.8)*l,m,2,g); S.cone(sh,sh+(el-sh)*.58,3.7*l,3.8*l,m,2,g)
            elif kind=='rolled':
                S.cone(el+f*1.5,w-f*1.4,2.6*l,2.1*l,sk,1); S.ell(sh,s.Rc,V(3.8,4.0,3.7)*l,m,2,g); S.cone(sh,el,3.6*l,3.4*l,m,2,g); S.cone(el-f*.4,el+f*2.0,3.5*l,3.6*l,a.cuff or m,.4)
            elif kind=='puff':
                S.cone(el+(sh-el)*.2,w-f*1.4,2.5*l,2.0*l,sk,1); S.ell(sh+(el-sh)*.30,frame(nrm(el-sh),V(0,1,.1)),V(6.4,4.7,4.7)*l**.6,m,2,g); S.cone(sh+(el-sh)*.70,sh+(el-sh)*.82,3.1*l,3.0*l,a.cuff or m,.4)
            else:
                S.ell(sh,s.Rc,V(3.8,4.0,3.7)*l,m,2,g); S.cone(sh,el,3.6*l,3.2*l,m,2,g); S.cone(el,w-f*2.4,3.3*l,(3.5 if a.wide else 2.8)*l,m,1.6,g); S.cone(w-f*3.4,w-f*2.0,(3.9 if a.wide else 3.1)*l,(3.9 if a.wide else 3.1)*l,a.cuff or m,.3)
            hm=a.glove or sk
            if a.glove: S.cone(w-f*4.2,w-f*2.2,3.4*l,3.1*l,a.glove,.4)
            if a.wrap: S.cone(el+f*3,w-f*2,2.9*l,2.6*l,a.wrap,.4)
            s.hand(w,f,k,gr,hm)
    def hand(s,c,a,k,kind,m):
        S=s.S; h=s.b.hand; g=S.grp(); side=nrm(np.cross(a,s.Rp@V(1,0,0))+V(1e-6,0,0)); up=V(0,1,0)
        if kind=='fist': S.cone(c-a*1.0*h,c+a*1.1*h,2.3*h,2.45*h,m,1,g)
        elif kind=='open':   # flat hand, fingers along the arm
            S.cone(c-a*1.2*h,c+a*.6*h,2.0*h,2.3*h,m,1,g); q=nrm(up-a*np.dot(a,up)) if abs(a[1])<.85 else nrm(s.Rp@V(1,0,0)-a*np.dot(a,s.Rp@V(1,0,0)))
            for t in(-1.3,0,1.3): S.cone(c+a*1.6*h+np.cross(a,q)*t*h,c+a*(4.6-.3*abs(t))*h+np.cross(a,q)*t*1.35*h,.95*h,.75*h,m,.6,g)
            S.cone(c+a*.4*h,c+a*1.8*h+q*2.9*h,.9*h,.75*h,m,.6,g)
        elif kind=='palm':   # palm up, offering
            f=nrm(V(a[0],0,a[2])); S.cone(c-a*1.0*h,c+f*.8*h,2.0*h,2.1*h,m,1,g); z=np.cross(f,up)
            for t in(-1.4,0,1.4): S.cone(c+f*1.6*h+z*t*h,c+f*4.6*h+z*t*1.4*h+up*.5,.9*h,.75*h,m,.6,g)
            S.cone(c,c+f*1.4*h+up*2.0*h-z*k*1.0,.9*h,.7*h,m,.5,g)
        elif kind=='point':
            S.cone(c-a*1.0*h,c+a*.9*h,2.2*h,2.3*h,m,1,g); S.cone(c+a*1.5*h+up*.6,c+a*5.4*h+up*1.0,.95*h,.75*h,m,.4,g)
        elif kind=='finger': # one finger up
            S.cone(c-a*1.0*h,c+a*.9*h,2.2*h,2.3*h,m,1,g); S.cone(c+up*1.0*h,c+up*5.6*h+a*.6,.95*h,.8*h,m,.4,g)
    # ------------------------------------------------------------ head
    def head(s):
        S,ch,b=s.S,s.ch,s.b; h=b.hs; f=O(ch.get('face',{})); R=s.Rh; P=s.P; F=s.face; g=S.grp(); fat=f.fat or 0; j=f.jaw or 1
        S.ell(s.hc,R,V(6.9,7.3,6.2+.3*fat)*h,F,2,g,'skull'); S.ell(P(1.9,-4.2-.3*(j-1),0),R,V(4.9*j,4.5*j,(4.6+.9*fat)*j)*h,F,2.5,g,'jaw')
        if fat:
            for k in(1,-1): S.ell(P(3.2,-3.2,2.9*k),R,V(2.7,2.6,2.7)*h*(.7+.3*fat),F,1.8,g,'ch')
        if f.chin: S.ell(P(5.0,-7.2,0),R,V(1.9,1.6,1.9)*h*f.chin,F,1.4,g)
        n=f.nose or 'small'
        if n=='small': S.cone(P(6.6,-.9,0),P(7.8,-2.2,0),.5*h,.8*h,F,.8,g)
        elif n=='button': S.ell(P(7.4,-1.9,0),R,V(1.1,1.1,1.2)*h,F,.6,g)
        elif n=='long': S.chain([P(6.3,.6,0),P(8.3,-1.6,0),P(8.7,-2.7,0)],[.6*h,1.05*h,1.0*h],F,.7,g)
        elif n=='hook': S.chain([P(6.3,1.0,0),P(8.6,-.6,0),P(8.8,-2.9,0)],[.8*h,1.15*h,.9*h],F,.7,g)
        elif n=='bulb': S.cone(P(6.5,.2,0),P(7.8,-1.7,0),.8*h,1.2*h,F,.7,g); S.ell(P(8.1,-2.0,0),R,V(1.7,1.6,1.8)*h,F,.7,g)
        elif n=='broad': S.cone(P(6.4,.2,0),P(7.8,-2.0,0),.8*h,1.2*h,F,.7,g); [S.ell(P(7.4,-2.4,1.2*k),R,V(1.1,1.0,1.1)*h,F,.6,g) for k in(1,-1)]
        for k in(1,-1):
            S.ell(P(-.6,-1.4,6.3*k),R,V(1.7,2.2*(f.ear or 1),1.0)*h,s.skin)
            if f.earring: S.ell(P(-.3,-4.0,6.8*k),R,V(.9,.9,.9)*h,f.earring)
        if ch.get('hair'): ch['hair'](s)
        if ch.get('hat') and not s.p.get('bare'): ch['hat'](s)
        if ch.get('beard'): ch['beard'](s)
        if f.glasses:
            for k in(1,-1):
                q=P(7.2,.1,2.95*k); S.ring(q,frame(R[:,2],R[:,1]),2.2*h,.42*h,f.glasses)
            S.cone(P(7.6,.3,.9),P(7.6,.3,-.9),.4,.4,f.glasses)
            for k in(1,-1): S.cone(P(6.4,.4,5.0*k),P(.5,.2,6.7*k),.4,.4,f.glasses)
VIEW=rx(9)
def render_fig(ch,pose,**k):
    F=Fig(ch,pose); return render(F.S,VIEW,stamps=[stamp(F)]+getattr(F,'stamps',[]),**k)
# ---------------------------------------------------------------- faces, drawn onto the pixels
def stamp(F):
    ch,p,hc,Rh=F.ch,F.p,F.hc,F.Rh; fd=O(ch.get('face',{})); f=VIEW@Rh[:,0]; ang=math.degrees(math.atan2(f[0],f[2])); a=abs(ang); sk=ch['skinm'].r; hr=(ch.get('browm') or ch['hairm']).r
    C={'k':(34,18,22),'w':(255,248,232),'e':fd.eye or (74,50,40),'b':tuple(hr[0]*.6+hr[1]*.4),'s':tuple(sk[-3]),'d':tuple(sk[-4]*.7+sk[-3]*.3),'m':(98,30,32),'t':(214,110,96),'c':tuple(np.clip(sk[-2]*A(1.0,.80,.76),0,255)),'l':tuple(sk[-1])}
    def go(img,al,Z,T):
        H,W=al.shape
        def at(*q): v=T(hc+Rh@(A(*q)*F.b.hs)); return v[0]+70,H-16-v[1],v[2]
        def px(x,y,k,z=None):
            x,y=int(x),int(y)
            if 0<=x<W and 0<=y<H and al[y,x] and (z is None or Z[y,x]<z+2.4): img[y,x,:3]=C[k]
        if a>112: return
        sg=1 if ang>=0 else -1; nx=at(6.8,0,0)[0]; ez=fd.ez or 2.95; ey=fd.ey or .1
        for s in(1,-1):
            if T(Rh@V(.9,0,.38*s))[2]<.14: continue
            x,y,z=at(6.6,ey,ez*s); near=T(Rh@V(.9,0,.38*s))[2]>.45; x=math.floor(x); y=math.floor(y); inn=1 if nx>x+.5 else -1; e=p.eye
            if a>70: inn=sg
            wide=near and a<75
            if a>=75: x-=sg               # profile: the eye sits a pixel back from the edge
            X=[x,x-inn] if wide else [x]       # inner pixel first: iris toward the nose
            if e in('open','wide','sad','glare','side'):
                yl=y-1
                for i in X: px(i,yl,'k',z)
                if wide and e!='sad': px(x+inn,yl+(0 if e=='wide' else 1) if False else yl,'s',z) if False else None
                px(X[0],y,'e',z); px(X[0],y+1,'k' if e!='glare' else 'e',z)
                if a>=75 and e!='sad': px(x-sg,y-1,'k',z); px(x-sg,y,'w',z); px(x-sg,y+1,'w' if e!='glare' else 's',z)
                if wide:
                    px(X[1],y,'w',z); px(X[1],y+1,'w' if e!='glare' else 's',z); px(X[1]-inn,yl+(1 if e=='sad' else 0),'k',z)
                if e=='wide':
                    for i in X: px(i,yl-1,'k',z); px(i,yl,'w',z)
            elif e=='happy':
                for i in X: px(i,y-1,'k',z)
                px(X[0]+inn,y,'k',z); px(X[-1]-inn,y,'k',z)
            elif e=='shut':
                for i in X: px(i,y+1,'k',z)
                if wide: px(X[1]-inn,y,'k',z)
            elif e=='wince':
                px(X[0],y,'k',z); px(X[-1],y-1,'k',z); px(X[-1],y+1,'k',z)
            # brows
            by=y-(4 if e=='wide' else 3)-(fd.browy or 0); br=p.brow; n=3 if wide else 2
            for i in range(n):
                xx=x+inn-i*inn if wide else x-i*inn; d={0:0,1:(1 if i==0 else 0 if i==1 else 0),-1:(-1 if i==0 else 0),2:-1,3:(1 if i==0 else (0 if i==1 else -1))}[br]
                px(xx,by+d,'b',z)
                if fd.thick: px(xx,by+d+1,'b',z) if i<2 else None
            if fd.age and near: px(x-inn*2,y+2,'d',z); px(x-inn*1,y+3,'s',z)
            if fd.lash and wide and e not in('happy','shut'): px(X[1]-inn,y-1,'k',z); px(X[1]-inn,y-2,'k',z)
            if (fd.blush or p.blush) and near: px(x-inn,y+3,'c',z); px(x-inn*2,y+3,'c',z); px(x,y+3,'c',z) if a<50 else None
            if p.tear: px(x-inn,y+2,'l',z); img_t=(200,232,240); 
            if p.tear and near:
                for q in(2,3): 
                    if al[y+q,x-inn]: img[y+q,x-inn,:3]=(206,232,238)
        if ch.get('nomouth'): 
            if p.mouth not in('laugh','talk','oh','shout'): return
        x,y,z=at(6.4,-4.5+(fd.my or 0),0); x,y=math.floor(x),math.floor(y); m=p.mouth; off=0 if a<20 else -sg*0; z+=2
        if a>70: # profile: the mouth is a notch near the front edge
            x-=sg
            if m in('laugh','talk','oh','shout'): 
                for i in(0,-sg): px(x+i,y,'m',z); px(x+i,y+1,'t' if m=='laugh' else 'm',z)
            else:
                px(x,y,'m',z); px(x-sg,y+(-1 if m in('smile','grin','smirk') else 1 if m=='frown' else 0),'m',z)
            return
        R3=(-1,0,1)
        if m=='flat': [px(x+i,y,'m',z) for i in R3]
        elif m=='smile': [px(x+i,y,'m',z) for i in R3]; px(x-2,y-1,'m',z); px(x+2,y-1,'m',z)
        elif m=='smirk': [px(x+i,y,'m',z) for i in R3]; px(x+2*sg,y-1,'m',z)
        elif m=='frown': [px(x+i,y,'m',z) for i in R3]; px(x-2,y+1,'m',z); px(x+2,y+1,'m',z)
        elif m=='grin': [px(x+i,y-1,'m',z) for i in(-2,2)]; [px(x+i,y-1,'w',z) for i in R3]; [px(x+i,y,'m',z) for i in R3]
        elif m=='talk': [px(x+i,y-1,'m',z) for i in R3]; [px(x+i,y,'m',z) for i in R3]; px(x,y+1,'t',z)
        elif m=='oh': [px(x+i,y+j,'m',z) for i in(0,sg) for j in(-1,0,1)]
        elif m=='laugh': [px(x+i,y-1,'w',z) for i in R3]; px(x-2,y-1,'m',z); px(x+2,y-1,'m',z); [px(x+i,y,'m',z) for i in R3]; [px(x+i,y+1,'t',z) for i in R3]
        elif m=='shout': [px(x+i,y-1,'w',z) for i in R3]; [px(x+i,y+j,'m',z) for i in R3 for j in(0,1)]; px(x,y+2,'t',z)
        elif m=='wobble': px(x-2,y,'m',z); px(x-1,y-1,'m',z); px(x,y,'m',z); px(x+1,y-1,'m',z); px(x+2,y,'m',z)
        if fd.gap and m in('grin','laugh'): px(x,y-1,'m',z)
    return go
