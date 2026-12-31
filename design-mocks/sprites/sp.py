"""Original sprite figures drawn from code: vector shapes at 8x, cel shaded, brought down to pixels, 16 colours."""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
S=8
def cr(pts,closed=True,n=8):
    P=[np.array(p,float) for p in pts]; N=len(P); out=[]
    for i in range(N if closed else N-1):
        g=lambda k:P[k%N] if closed else P[max(0,min(N-1,k))]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(P[-1])
    return out
class Cv:
    def __init__(s,w,h,ox,oy,k=1,light=(-.7,1)):
        s.w,s.h,s.ox,s.oy,s.k=w,h,ox,oy,k; s.a=np.zeros((h*S,w*S,4)); s.px=[]; s.L=light; s.ol=.75
    def T(s,p): return ((s.ox+p[0]*s.k)*S,(s.oy-p[1]*s.k)*S)
    def mask(s,polys):
        im=Image.new('L',(s.w*S,s.h*S),0); d=ImageDraw.Draw(im)
        for q in polys: d.polygon([s.T(p) for p in q],fill=255)
        return im
    def put(s,m,col,sh=1.6,hl=.8,ol=None,dk=.62,cool=(.95,.92,1.12)):
        """m: mask image; base, shadow (cool), highlight, dark self-coloured outline"""
        c=np.array(col,float); A=np.asarray(m)>127; o=s.ol if ol is None else ol
        def comp(M,cc): s.a[M]=[*np.clip(cc,0,255),255]
        if o>0:
            r=int(o*S)|1; O=np.asarray(m.filter(ImageFilter.MaxFilter(r*2+1 if r%2 else r*2+1)))>127; comp(O&~A,c*.33*np.array([1.05,.9,1.15])+6)
        comp(A,c)
        def shift(M,dx,dy): return np.roll(np.roll(M,int(dy*S*s.k),0),int(dx*S*s.k),1)
        lx,ly=s.L
        if sh: comp(A&~shift(A,lx*sh,-ly*sh)&A,c*dk*np.array(cool))
        if hl: comp(A&~shift(A,-lx*hl,ly*hl),c*1.22+18)
    def poly(s,pts,col,smooth=True,**k): s.put(s.mask([cr(pts) if smooth else pts]),col,**k)
    def ell(s,c,rx,ry,col,rot=0,**k):
        q=[]; 
        for t in np.linspace(0,2*math.pi,40,endpoint=False):
            x,y=math.cos(t)*rx,math.sin(t)*ry; q.append((c[0]+x*math.cos(rot)-y*math.sin(rot),c[1]+x*math.sin(rot)+y*math.cos(rot)))
        s.put(s.mask([q]),col,**k)
    def cap(s,ps,rs,col,**k):
        """tapered limb through several joints"""
        Q=[]
        for (a,ra),(b,rb) in zip(zip(ps,rs),zip(ps[1:],rs[1:])):
            a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.hypot(*d)+1e-6; n=np.array([-d[1],d[0]])/L; Q.append([a+n*ra,b+n*rb,b-n*rb,a-n*ra])
        for p,r in zip(ps,rs): Q.append([(p[0]+math.cos(t)*r,p[1]+math.sin(t)*r) for t in np.linspace(0,2*math.pi,24,endpoint=False)])
        s.put(s.mask(Q),col,**k)
    def line(s,p,q,r,col,**k): s.cap([p,q],[r,r],col,**k)
    def dot(s,x,y,c): s.px.append((x,y,c))
    def out(s,colors=16,tint=None,thr=.5):
        a=s.a.reshape(s.h,S,s.w,S,4); al=a[...,3].mean((1,3))/255; w=a[...,3:4]/255
        rgb=(a[...,:3]*w).sum((1,3))/np.maximum(w.sum((1,3)),1e-6); A=al>=thr
        im=np.zeros((s.h,s.w,4),'uint8'); im[...,:3]=np.clip(rgb,0,255); im[...,3]=A*255
        for x,y,c in s.px:
            X,Y=int(math.floor(s.ox+x*s.k)),int(math.floor(s.oy-y*s.k))
            if 0<=X<s.w and 0<=Y<s.h: im[Y,X]=[*c,255]
        if tint is not None:
            f=im[...,:3].astype(float); g=(f@np.array([.35,.45,.2]))[...,None]/255; t=np.array(tint,float); f=np.clip((g*.86+.14)*t*1.0+f*.14,0,255); im[...,:3]=f
        if colors:
            v=im[im[...,3]>0][:,:3]
            if len(v):
                q=Image.fromarray(v[None].astype('uint8')).quantize(colors,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=Image.Dither.NONE).convert('RGB'); im[im[...,3]>0,:3]=np.asarray(q)[0]
        return Image.fromarray(im,'RGBA')
SKIN=dict(caz=(246,190,146),sev=(250,212,184),zen=(168,112,78),bri=(222,160,116),mum=(246,196,154),any=(240,190,150),any2=(196,136,98))
# ------------ heads. units: head radius=1, x to the front, y up. centre (0,0)
def head(c,o,R,ch,view='side',mood='ok',big=False):
    """o: head centre in canvas units"""
    u=lambda *p:[(o[0]+x*R,o[1]+y*R) for x,y in p]; sk=ch['skin']; hr=ch['hair']; st=ch['style']; sh=R*.16; hl=R*.07
    H=lambda pts,col=hr,smooth=False,**k: c.poly(u(*pts),col,smooth,sh=k.pop('sh',sh),hl=k.pop('hl',hl),**k)
    back=view=='back'
    # ---- hair behind
    if st=='wild':
        H([(-.5,-.75),(-1.25,-.72),(-1.0,-.3),(-1.72,-.05),(-1.15,.28),(-1.6,.85),(-.85,.82),(-.85,1.5),(-.2,1.05),(.25,1.65),(.5,1.0),(1.12,1.12),(.9,.45),(.6,-.3)] if not back else [(-.55,-.85),(-1.2,-.75),(-1.02,-.3),(-1.55,0),(-1.1,.3),(-1.4,.9),(-.8,.85),(-.65,1.5),(-.1,1.08),(.35,1.6),(.6,1.0),(1.25,1.05),(1.05,.35),(1.5,-.05),(1.0,-.3),(1.15,-.8),(.5,-.8),(0,-1.05)])
    elif st=='braid':
        if not back: H([(-.3,-.9),(-.95,-.8),(-1.18,0),(-1.0,.75),(-.3,1.14),(.4,1.08),(.8,.6),(.3,-.2)],smooth=True)
        bx=-1.05 if not back else .12
        if not back:
            for i in range(5): c.ell((o[0]+(bx-.06*i)*R,o[1]+(-.75-.42*i)*R),R*(.27-.015*i),R*.27,hr,sh=sh,hl=hl)
            c.ell((o[0]+(bx-.32)*R,o[1]-2.85*R),R*.13,R*.2,(240,200,90),sh=0,hl=0)
    elif st=='bun':
        c.ell((o[0]-.72*R if not back else o[0],o[1]+.95*R),R*.5,R*.46,hr,sh=sh,hl=hl); H([(-.3,-.75),(-1.0,-.55),(-1.15,.1),(-.95,.8),(-.2,1.12),(.45,1.02),(.7,.5)],smooth=True)
    elif st=='bob':
        H([(-.15,-.95),(-.9,-1.02),(-1.3,-.6),(-1.2,.2),(-.9,.85),(-.2,1.15),(.5,1.05),(.85,.5),(.4,-.3)],smooth=True)
    elif st=='wind':
        H([(.1,-.7),(-.8,-1.2),(-1.9,-1.35),(-2.9,-.7),(-3.5,-.75),(-2.8,-.3),(-3.3,.1),(-2.2,.1),(-1.4,.7),(-.6,1.14),(.4,1.08),(.85,.5)],smooth=True)
    elif st in('short','cap'): H([(-.2,-.7),(-.98,-.6),(-1.13,.1),(-.9,.8),(-.2,1.12),(.5,1.02),(.8,.5)],smooth=True)
    if back:
        if st!='wild':
            H([(-1.0,-.55),(-1.12,.1),(-.8,.85),(0,1.14),(.8,.85),(1.12,.1),(1.0,-.55),(.45,-.95),(-.45,-.95)],smooth=True)
        if st=='braid':
            for i in range(5): c.ell((o[0]+.05*R,o[1]+(-.7-.42*i)*R),R*(.3-.015*i),R*.27,hr,sh=sh,hl=hl)
            c.ell((o[0]+.05*R,o[1]-2.8*R),R*.14,R*.2,(240,200,90),sh=0,hl=0)
        if st=='wild': c.poly(u((-1.05,.42),(0,.2),(1.08,.42),(1.06,.62),(0,.42),(-1.08,.62)),(120,78,44),True,sh=0,hl=0,ol=.4)
        return
    # ---- face
    c.poly(u((-.62,.6),(.55,.75),(.93,.25),(.92,-.2),(.72,-.62),(.3,-.93),(-.2,-.82),(-.62,-.4)),sk,True,sh=R*.13,hl=0)
    c.ell((o[0]-.55*R,o[1]-.14*R),R*.17,R*.24,sk,sh=R*.1,hl=0)
    # ---- fringe
    if st=='wild': H([(-.75,-.35),(-.62,.1),(-.42,-.12),(-.28,.32),(.02,.05),(.2,.42),(.55,.12),(.62,.46),(.98,.28),(.95,.72),(.4,1.02),(-.5,1.0),(-.98,.5)])
    elif st=='braid': H([(-.74,-.45),(-.55,.15),(-.1,.42),(.42,.4),(.62,.1),(.98,.0),(.98,.5),(.5,1.03),(-.3,1.08),(-.95,.6)],smooth=True)
    elif st=='bun': H([(-.72,-.25),(-.5,.25),(.2,.55),(.86,.36),(.7,.86),(.1,1.1),(-.7,.86)],smooth=True)
    elif st=='bob': H([(-.95,-.95),(-.5,-.75),(-.52,-.1),(-.2,.25),(.05,.0),(.3,.3),(.6,.06),(.98,.1),(.92,.62),(.35,1.08),(-.5,1.03),(-1.12,.4)],smooth=False)
    elif st=='wind': H([(-.85,-.5),(-.55,.05),(-.2,.38),(.3,.3),(.55,.46),(.98,.2),(.92,.72),(.3,1.08),(-.5,1.02),(-1.0,.4)],smooth=True)
    elif st=='short': H([(-.75,-.35),(-.55,.2),(-.1,.3),(.4,.5),(.9,.3),(.8,.8),(.1,1.1),(-.75,.86)])
    elif st=='cap': c.poly(u((-1.0,.3),(.95,.34),(.75,.95),(.1,1.25),(-.7,1.05)),ch.get('hat',(110,130,90)),True,sh=sh,hl=hl); c.poly(u((.4,.3),(1.4,.24),(1.3,.44),(.5,.5)),ch.get('hat',(110,130,90)),True,sh=0,hl=0)
    if ch.get('goggles'):
        c.poly(u((-1.0,.5),(.2,.62),(1.02,.5),(1.0,.72),(.2,.84),(-1.0,.72)),(120,78,44),True,sh=0,hl=0,ol=.4)
        for x in(.2,.78): c.ell((o[0]+x*R,o[1]+.72*R),R*.27,R*.25,(226,170,72),sh=R*.08,hl=0,ol=.5); c.ell((o[0]+x*R,o[1]+.72*R),R*.16,R*.15,(130,220,226),sh=0,hl=R*.06,ol=0)
    eye=ch['eye']; DK=(52,28,34)
    ex=[.16,.7]
    if big: # portrait eyes, vector
        for x,wd in((.12,.2),(.66,.15)):
            q=lambda a,b:(o[0]+(x+a)*R,o[1]+(-.12+b)*R)
            if mood=='shut': c.cap([q(-wd,.0),q(0,-.06),q(wd,0)],[R*.035]*3,DK,sh=0,hl=0,ol=0)
            else:
                c.ell(q(0,0),R*wd,R*.27,(252,250,246),sh=0,hl=0,ol=0); c.ell(q(.03,-.02),R*wd*.72,R*.24,eye,sh=0,hl=0,ol=0); c.ell(q(.03,.02),R*wd*.36,R*.13,(30,24,40),sh=0,hl=0,ol=0); c.ell(q(-.03,.12),R*.055,R*.07,(255,255,255),sh=0,hl=0,ol=0)
                c.cap([q(-wd-.02,.17),q(-wd*.2,.29),q(wd+.03,.2)],[R*.03,R*.055,R*.03],DK,sh=0,hl=0,ol=0)
            t=dict(ok=(0,.02),fierce=(.09,-.1),sad=(-.08,.08),grin=(.0,.06),shut=(0,.02),flat=(.04,-.04)).get(mood,(0,0)); s_=1 if x<.4 else -1
            c.cap([q(-wd-.02,.46+t[0]*s_),q(wd,.46+(t[1])*s_)],[R*.045,R*.03],tuple(int(k*.55) for k in hr) if sum(hr)>600 else tuple(int(k*.7) for k in hr),sh=0,hl=0,ol=0)
        n=lambda a,b:(o[0]+a*R,o[1]+b*R); dk=tuple(int(k*.62) for k in sk)
        c.cap([n(.5,-.3),n(.55,-.4),n(.47,-.43)],[R*.02]*3,dk,sh=0,hl=0,ol=0)
        if mood in('grin','fierce'): c.poly([n(.18,-.52),n(.45,-.58),n(.72,-.5),n(.62,-.7),n(.4,-.76),n(.25,-.68)],(140,46,52),True,sh=0,hl=0,ol=.4); c.poly([n(.24,-.55),n(.45,-.6),n(.67,-.53),n(.62,-.6),n(.42,-.65),n(.28,-.6)],(255,255,250),True,sh=0,hl=0,ol=0)
        else: c.cap([n(.26,-.6),n(.42,-.64 if mood!='flat' else -.61),n(.6,-.57 if mood!='flat' else -.61)],[R*.026]*3,(120,56,52),sh=0,hl=0,ol=0)
        if ch.get('glasses'):
            for x,w in((.12,.3),(.68,.24)):
                m=ImageDraw.Draw(im:=Image.new('L',(c.w*S,c.h*S),0)); X,Y=c.T((o[0]+x*R,o[1]-.12*R)); a,b=w*R*c.k*S,.32*R*c.k*S; m.ellipse([X-a,Y-b,X+a,Y+b],outline=255,width=int(R*.055*c.k*S)); c.put(im,(228,190,90),sh=0,hl=0,ol=0)
        return
    # pixel eyes
    k=c.k; ox,oy=o; px=lambda dx,dy,col: c.dot(ox+dx/k,oy+dy/k,col)
    Rp=R*k; e1=round(Rp*.1); e2=round(Rp*.66); y0=-round(Rp*.02); tall=3 if Rp>8 else 2
    for e,wd in((e1,2),(e2,2 if Rp>8 else 1)):
        if mood=='shut': [px(e+i,y0-2,DK) for i in range(wd)]; continue
        for i in range(wd):
            px(e+i,y0+1,DK)
            for j in range(tall): px(e+i,y0-j,eye if (i==wd-1 or wd==1) else (250,250,246) if j<tall-1 else eye)
        if wd==2: px(e+1,y0-tall+1,tuple(int(q*.55) for q in eye))
        if Rp>8:
            b=y0+3+(0 if mood!='fierce' else -0); bc=tuple(int(q*.6) for q in hr)
            f=1 if mood=='fierce' else 0
            if e==e1: px(e-1,b+f,bc); px(e,b,bc); px(e+1,b-0,bc)
            else: px(e,b,bc); px(e+1,b+f,bc)
    m=(150,64,56); ym=-round(Rp*.6)
    if mood in('grin','fierce'): [px(e1+2+i,ym,(130,40,44)) for i in range(3)]; px(e1+2,ym+0,(250,244,236)) if Rp>8 else None
    elif mood=='open': [px(e1+1+i,ym-j,(130,40,44)) for i in range(3) for j in range(2)]
    else: [px(e1+2+i,ym,m) for i in range(2)]
    if ch.get('glasses'):
        g=(232,196,96)
        for e in(e1,e2):
            for i in range(-1,3): px(e+i,y0+2,g); px(e+i,y0-tall,g)
            for j in range(-tall+1,2): px(e-1,y0+j,g); px(e+2,y0+j,g)
CH=dict(
 caz=dict(skin=SKIN['caz'],hair=(226,84,42),style='wild',eye=(70,150,80),goggles=True,top=(206,58,44),leg=(150,122,92),boot=(96,62,48),glove=(120,78,44)),
 sev=dict(skin=SKIN['sev'],hair=(84,66,110),style='braid',eye=(66,110,210),top=(44,78,182),trim=(236,206,110),leg=(238,232,220),boot=(72,54,60),coat=True),
 zen=dict(skin=SKIN['zen'],hair=(238,236,244),style='bun',eye=(96,60,40),glasses=True,top=(226,168,52),trim=(160,96,46),leg=(110,84,72),boot=(90,60,50),coat='long'),
 bri=dict(skin=SKIN['bri'],hair=(70,44,48),style='bob',eye=(60,150,96),top=(38,128,84),leg=(92,74,70),boot=(66,48,44),rope=True),
 mum=dict(skin=SKIN['mum'],hair=(196,74,40),style='wind',eye=(70,150,80),top=(214,160,104),leg=(120,90,70),boot=(96,62,48),apron=True))
def fig(c,ch,J,mood='ok',view='side',R=10.5,weapon=None,front=None,sleeves=None):
    """J joints: hip, neck, head, lf/rf feet, lk/rk knees, ls? hands lh/rh, elbows le/re. l=far side, r=near side"""
    top,leg,boot,sk=ch['top'],ch['leg'],ch['boot'],ch['skin']; sl=sk if sleeves=='bare' else top; f=R/10.5
    hip,neck=np.array(J['hip'],float),np.array(J['neck'],float)
    far=lambda col:tuple(int(q*.78) for q in col)
    def Leg(a,col,bt):
        k,ft=np.array(J[a+'k'],float),np.array(J[a+'f'],float); h=hip+np.array([(-1.5 if a=='l' else 1.0)*f,0]); an=ft+np.array([0,3.2*f]); m=k*.35+an*.65
        c.cap([h,k,an],[3.9*f,3.4*f,2.8*f],col); c.cap([m,an],[3.6*f,3.3*f],bt)
        d=1 if J.get('toe'+a,1)>0 else -1
        if view=='back': c.ell((ft[0],ft[1]+1.8*f),3.4*f,2.2*f,bt,sh=.8)
        else: c.poly([ft+np.array(q)*f*np.array([d,1]) for q in((-3,0),(5.5,0),(6,2.2),(3,4),(-2.5,4.6))],bt,True,sh=1)
    def Arm(a,col,skn):
        s_=neck+np.array([(-3.4 if a=='l' else 3.4)*f if view=='back' else (2.5 if a=='l' else -2.2)*f,-3.2*f]); e,h=np.array(J[a+'e'],float),np.array(J[a+'h'],float)
        c.cap([s_,e,h],[3.1*f,2.6*f,2.1*f],col); 
        if ch.get('glove'): c.cap([e*.3+h*.7,h],[2.4*f,2.3*f],ch['glove'],hl=0)
        c.ell(h,2.5*f,2.4*f,ch.get('glove',skn) if ch.get('glove') else skn,sh=.8,hl=.4)
    if ch.get('coat')=='long': c.poly([neck+np.array(q)*f for q in((-4,-3),(-9,-22),(-7.5,-29),(6,-29),(5.5,-14))],far(top),True)
    elif ch.get('coat'): c.poly([neck+np.array(q)*f for q in((-4,-8),(-10,-20),(-11,-26),(-3,-25),(2,-16))],far(top),True)
    if view!='back' or True:
        Arm('l',far(sl),far(sk))
        if front=='far' and weapon: weapon()
    Leg('l',far(leg),far(boot)); Leg('r',leg,boot)
    # torso
    ax=(neck-hip); L=np.hypot(*ax)+1e-6; ax/=L; pr=np.array([ax[1],-ax[0]]); B=lambda x,y:hip+pr*x*f+ax*y*L
    c.poly([B(-4.6,-.12),B(-4.4,.4),B(-5.6,.82),B(-3,1.0),B(3,1.0),B(5.8,.8),B(4.8,.4),B(4.6,-.12)],top,True)
    if ch.get('coat'):
        lo=-1.0 if ch['coat']=='long' else -.72
        c.poly([B(-5,.25),B(-7.2,lo),B(1.2,lo),B(.4,.25)],top,True); c.poly([B(1.2,.25),B(2.6,lo*.92),B(6.4,lo*.86),B(4.8,.25)],top,True) if view!='back' else c.poly([B(-.4,.25),B(-.2,lo),B(7,lo),B(5,.25)],top,True)
        c.cap([B(0.6,.95),B(1.0,.2)],[.55*f,.55*f],ch['trim'],sh=0,hl=0,ol=0) if view!='back' else None
    if ch.get('apron'): c.poly([B(-1,.7),B(-3,-.75),B(5.5,-.7),B(4.6,.7)],(238,222,190),True)
    c.poly([B(-5,-.04),B(-5,.14),B(5,.14),B(5,-.04)],(112,70,44),False,sh=.6,hl=0)
    c.ell(B(2.4 if view!='back' else 0,.05),1.3*f,1.2*f,(232,190,90),sh=0,hl=0,ol=.4) if view!='back' else None
    if ch.get('rope'): 
        for q in range(3): c.ell(B(-3.6+q*.5,-.12-q*.03),2.4*f,3.1*f,(206,170,112),sh=.6,hl=0,ol=.5)
    c.cap([neck-ax*1.5*f,np.array(J['head'],float)-np.array([0,R*.7])],[2.4*f,2.4*f],sk,hl=0)
    if front=='mid' and weapon: weapon()
    head(c,J['head'],R,ch,view,mood)
    if weapon and front in(None,'near'): weapon()
    Arm('r',sl,sk)
    if front=='over': weapon()
def axe2(c,grip,ang,L=34,k=1,eye=True,flip=1):
    d=np.array([math.cos(ang),math.sin(ang)]); n=np.array([-d[1],d[0]])*flip; g=np.array(grip,float); a=g-d*L*.32; b=g+d*L*.68
    c.cap([a,b],[1.15*k,1.25*k],(150,92,52),hl=.4,sh=.6); c.ell(a,1.7*k,1.7*k,(228,178,80),sh=.5,hl=0)
    e=b-d*4.5*k; q=lambda x,y:e+n*x*k+d*y*k
    c.poly([q(-1,2.4),q(-6.4,4),q(-7,0),q(-6.4,-4),q(-1,-2.4)],(150,160,180),True,sh=1)
    c.poly([q(1,2.8),q(6,4.8),q(10.5,9.2),q(13,4.5),q(13.8,0),q(13,-4.5),q(10.5,-9.2),q(6,-4.8),q(1,-2.8)],(196,208,226),True,sh=1.5,hl=1)
    c.poly([q(10.9,8.2),q(12.7,4.4),q(13.4,0),q(12.7,-4.4),q(10.9,-8.2),q(11.6,-4),q(12,0),q(11.6,4)],(250,252,255),True,sh=0,hl=0,ol=0)
    c.cap([e-d*3*k,e+d*3*k],[2.3*k,2.3*k],(228,178,80),sh=.8,hl=.5); c.ell(e,1.5*k,1.5*k,(255,214,110),sh=0,hl=.4,ol=.4)
if __name__=='__main__':
    sh=Image.new('RGB',(420,250),(150,170,140))
    def mk(name,J,wp=None,x=0,y=0,**k):
        c=Cv(110,100,50,88); w=(lambda:wp(c)) if wp else None
        fig(c,CH[name],J,weapon=w,**k); im=c.out(); sh.paste(im,(x,y),im)
    ST=dict(hip=(0,19),neck=(1,34),head=(2,46),lk=(-3,11),lf=(-5,0),rk=(4,11),rf=(5,0),le=(7,26),lh=(9,20),re=(-6,26),rh=(-4,19))
    mk('caz',dict(hip=(-1,17),neck=(4,31),head=(7,43),lk=(8,11),lf=(12,0),rk=(-7,10),rf=(-14,0),le=(12,25),lh=(17,27),re=(3,22),rh=(10,23)),lambda c:axe2(c,(13,25),.75,flip=-1),0,0,mood='fierce',sleeves='bare',front='mid')
    mk('sev',ST,None,80,0); mk('zen',ST,None,160,0); mk('bri',ST,None,240,0); mk('mum',ST,None,320,0,mood='open')
    BK=dict(hip=(0,19),neck=(0,34),head=(0,46),lk=(-3.5,10),lf=(-4,0),rk=(3.5,10),rf=(4,0),le=(-9,26),lh=(-9,18),re=(9,26),rh=(9,18))
    mk('caz',BK,None,0,120,view='back',sleeves='bare'); mk('sev',BK,None,80,120,view='back')
    from PIL import ImageDraw
    def por(name,x,mood):
        c=Cv(64,80,30,46,1); 
        ch=CH[name]; c.poly([(-26,-40),(-22,-22),(-8,-15),(10,-15),(24,-22),(28,-40)],ch['top'],True,sh=3,hl=1.2); c.cap([(0,-22),(1,-10)],[6,6],ch['skin'],hl=0,sh=2); head(c,(0,2),20,ch,mood=mood,big=True); im=c.out(32); sh.paste(im,(x,130),im)
    for i,(n,m) in enumerate((('caz','grin'),('sev','flat'),('zen','ok'),('bri','grin'))): por(n,160+i*64,m)
    sh.resize((1260,750),Image.NEAREST).save('sheet.png')
