"""Original sprite maker: poses small jointed figures and draws them as outlined, few-colour pixel art."""
import numpy as np, math, json, os
from PIL import Image
SS=4
def V(*a): return np.array(a,float)
def nrm(a): 
    n=np.linalg.norm(a); return a/n if n>1e-9 else a*0
LIGHT=nrm(V(-.55,.75,.62))
INK=(26,18,34)
def ramp(c):
    c=np.clip(np.array(c,float)/1.55,0,1)          # looks.json uses 0..1.6
    c=c**.85
    def mix(a,b,t): return a*(1-t)+b*t
    dk=mix(c*.50,V(.16,.08,.30),.18); md=mix(c*.76,V(.25,.15,.35),.07); lt=c; hi=mix(c,V(1,.97,.85),.38); ol=mix(c*.24,V(.08,.04,.14),.45)
    return [tuple(int(round(x*31))*255//31 for x in q) for q in (ol,dk,md,lt,hi)]
class Canvas:
    def __init__(s,w,h,ox,oy,scale,yaw=0,pitch=.25):
        s.w,s.h=w*SS,h*SS; s.ox,s.oy=ox*SS,oy*SS; s.sc=scale*SS
        s.z=np.full((s.h,s.w),-1e9); s.m=np.zeros((s.h,s.w),int)-1; s.t=np.zeros((s.h,s.w),int); s.g=np.zeros((s.h,s.w),int); s.grp=0
        cy,sy=math.cos(yaw),math.sin(yaw); cp,sp=math.cos(pitch),math.sin(pitch)
        Ry=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]); Rx=np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]]); s.R=Rx@Ry
        s.mats=[]; s.idx={}
    def mat(s,c):
        k=tuple(np.round(c,3)); 
        if k not in s.idx: s.idx[k]=len(s.mats); s.mats.append(ramp(c))
        return s.idx[k]
    def pr(s,p): q=s.R@np.asarray(p,float); return q[0]*s.sc+s.ox, s.oy-q[1]*s.sc, q[2]*s.sc
    def ell(s,c,r,col,bias=0,flatshade=None):
        """sphere/ellipsoid; r scalar or (rx,ry,rz) axis-aligned in model space"""
        r=np.ones(3)*r if np.isscalar(r) else np.array(r,float); m=s.mat(col)
        x,y,z=s.pr(c); A=s.R@np.diag(r*s.sc); Q=np.linalg.inv(A@A.T)
        ext=np.sqrt(np.diag(A@A.T)); x0,x1=int(max(0,x-ext[0]-1)),int(min(s.w-1,x+ext[0]+1)); y0,y1=int(max(0,y-ext[1]-1)),int(min(s.h-1,y+ext[1]+1))
        if x0>x1 or y0>y1: return
        X,Y=np.meshgrid(np.arange(x0,x1+1)-x+.5,y-np.arange(y0,y1+1)-.5)
        a=Q[2,2]; b=2*(Q[0,2]*X+Q[1,2]*Y); cc=Q[0,0]*X*X+2*Q[0,1]*X*Y+Q[1,1]*Y*Y-1
        D=b*b-4*a*cc; k=D>=0; Z=np.where(k,(-b+np.sqrt(np.maximum(D,0)))/(2*a),0)
        N=np.stack([Q[0,0]*X+Q[0,1]*Y+Q[0,2]*Z,Q[0,1]*X+Q[1,1]*Y+Q[1,2]*Z,Q[0,2]*X+Q[1,2]*Y+Q[2,2]*Z],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
        s._put(x0,y0,k,Z+z+bias*s.sc,N,m,flatshade)
    def _put(s,x0,y0,k,Z,N,m,fs):
        h,w=k.shape; sl=(slice(y0,y0+h),slice(x0,x0+w)); k=k&(Z>s.z[sl])
        L=N@LIGHT; t=np.where(L>.88,4,np.where(L>.36,3,np.where(L>-.06,2,1)))
        if fs is not None: t=np.full_like(t,fs)
        s.z[sl][k]=Z[k]; s.m[sl][k]=m; s.t[sl][k]=t[k]; s.g[sl][k]=s.grp
    def limb(s,a,b,r0,r1,col,flat=1,**k):
        a,b=np.asarray(a,float),np.asarray(b,float); L=np.linalg.norm(b-a); n=max(2,int(L/max(min(r0,r1),.012)/.55)+1); n=min(n,26)
        for i in range(n+1):
            t=i/n; r=r0*(1-t)+r1*t; s.ell(a*(1-t)+b*t,(r,r,r*flat) if flat!=1 else r,col,**k)
    def quad(s,pts,col,shade=None):
        """flat convex polygon"""
        P=[s.pr(p) for p in pts]; W3=[s.R@np.asarray(p,float) for p in pts]; n=nrm(np.cross(W3[1]-W3[0],W3[2]-W3[0])); 
        if n[2]<0:n=-n
        m=s.mat(col)
        for i in range(1,len(P)-1): s._tri(P[0],P[i],P[i+1],n,m,shade)
    def _tri(s,a,b,c,n,m,fs):
        x0,x1=int(max(0,min(a[0],b[0],c[0])-1)),int(min(s.w-1,max(a[0],b[0],c[0])+1)); y0,y1=int(max(0,min(a[1],b[1],c[1])-1)),int(min(s.h-1,max(a[1],b[1],c[1])+1))
        A=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if x0>x1 or y0>y1 or abs(A)<1e-6: return
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
        w1=((X-a[0])*(c[1]-a[1])-(c[0]-a[0])*(Y-a[1]))/A; w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/A; w0=1-w1-w2
        k=(w0>=-.01)&(w1>=-.01)&(w2>=-.01); Z=w0*a[2]+w1*b[2]+w2*c[2]; N=np.broadcast_to(n,X.shape+(3,))
        s._put(x0,y0,k,Z,N,m,fs)
    def box(s,c,sz,col,ax=None):
        c=np.asarray(c,float); ax=np.eye(3) if ax is None else np.array([nrm(a) for a in ax]); h=np.array(sz)/2
        q=lambda i,j,k:c+ax[0]*h[0]*i+ax[1]*h[1]*j+ax[2]*h[2]*k
        for f in range(3):
            for sg in(-1,1):
                o=[0,1,2]; o.remove(f); P=[]
                for (u,v) in((-1,-1),(1,-1),(1,1),(-1,1)): e=[0,0,0]; e[f]=sg; e[o[0]]=u; e[o[1]]=v; P.append(q(*e))
                s.quad(P,col)
    def out(s,ink=True,post=None):
        h,w=s.h//SS,s.w//SS; z=s.z; m=s.m
        # inner lines: depth or group jump
        e=np.zeros_like(m,bool); th=.05*s.sc
        for ax in(0,1):
            for d in(1,-1):
                z2=np.roll(z,d,ax); g2=np.roll(s.g,d,ax); m2=np.roll(m,d,ax)
                e|=(m>=0)&(m2>=0)&(z2-z>th*(1.0))&((g2!=s.g)|(z2-z>th*2.2))
        t=np.where(e,0,s.t)
        code=np.where(m>=0,m*8+t,-1)
        c=code.reshape(h,SS,w,SS).transpose(0,2,1,3).reshape(h,w,SS*SS)
        img=np.zeros((h,w,4),'uint8'); 
        for y in range(h):
            for x in range(w):
                q=c[y,x]; f=q[q>=0]
                if len(f)*2<SS*SS: continue
                u,n=np.unique(f,return_counts=True); n=n*np.where(u%8==0,1.15,1); k=u[np.argmax(n)]; img[y,x]=(*s.mats[k//8][k%8],255)
        if post: post(img,s)
        if ink:
            a=img[...,3]>0; b=np.zeros_like(a)
            for ax in(0,1):
                for d in(1,-1):
                    r=np.roll(a,d,ax); 
                    if ax==0: r[0 if d==1 else -1]=False
                    else: r[:,0 if d==1 else -1]=False
                    b|=r
            b&=~a; img[b]=(*INK,255)
        return img
def ik(a,b,l1,l2,pole):
    """middle joint"""
    d=b-a; L=np.linalg.norm(d); L=min(max(L,1e-4),(l1+l2)*.999); u=nrm(d); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(l1*l1-x*x,0)); p=pole-u*(pole@u); return a+u*x+nrm(p)*h
FIELD=dict(leg=.27,tor=.23,hr=.185,arm=.235,sh=.115,hipw=.06,thick=1.18)
BAT=dict(leg=.42,tor=.27,hr=.128,arm=.34,sh=.12,hipw=.062,thick=1.02)
LEA=(.5,.33,.24); GOLD=(1.35,1.02,.38); STEEL=(1.05,1.15,1.35); WOOD=(.82,.52,.3)
def weapon(c,k,g,d,side):
    """k kind, g grip point, d direction of the head, side blade side"""
    d=nrm(np.asarray(d,float)); side=np.asarray(side,float); side=nrm(side-d*(side@d)); up=np.cross(d,side); c.grp=9
    if k in('axe','bigaxe'):
        L=.62; a=g-d*L*.42; b=g+d*L*.58; c.limb(a,b,.014,.016,WOOD); h=b-d*.07; c.ell(a,.022,GOLD)
        for sg,q in((1,1),(-1,.42)):
            p=[h+side*sg*.02+d*.055,h+side*sg*.02-d*.055,h+side*sg*.17*q-d*.15*q,h+side*sg*.225*q,h+side*sg*.17*q+d*.15*q]
            c.quad(p,STEEL); e=p[2]-side*sg*.045*q; f=p[4]-side*sg*.045*q; c.quad([p[2]+up*.004,p[3]+up*.004,p[4]+up*.004,f+up*.004,p[3]-side*sg*.05*q+up*.004,e+up*.004],(1.6,1.65,1.75))
        c.limb(h-d*.06,h+d*.06,.03,.03,GOLD)
    elif k=='spear':
        a=g-d*.42; b=g+d*.5; c.limb(a,b,.013,.013,(.95,.72,.45)); c.limb(b,b+d*.03,.035,.035,GOLD); c.quad([b+d*.02-side*.045,b+d*.08-side*.05,b+d*.24,b+d*.08+side*.05,b+d*.02+side*.045],(1.5,1.55,1.7)); c.limb(b-d*.02,b-d*.02+V(0,-.1,0),.02,.006,(1.2,.3,.35))
    elif k=='staff':
        a=g-d*.42; b=g+d*.42; c.limb(a,b,.015,.017,WOOD); 
        for q in(-1,1): c.limb(b,b+d*.07+side*q*.06,.017,.014,WOOD); c.limb(b+d*.07+side*q*.06,b+d*.15+side*q*.025,.014,.008,WOOD)
        c.ell(b+d*.075,.036,(.7,1.35,1.5))
    elif k=='dagger':
        c.limb(g-d*.035,g+d*.01,.016,.016,LEA); c.limb(g-side*.035,g+side*.035,.012,.012,GOLD); c.quad([g+d*.01-side*.022,g+d*.01+side*.022,g+d*.1+side*.02,g+d*.17,g+d*.1-side*.02],(1.5,1.55,1.7))
    elif k=='hammer':
        a=g-d*.3; b=g+d*.34; c.limb(a,b,.015,.017,WOOD); c.box(b,(.3,.17,.17),(1.0,.98,1.02),(side,d,up)); 
        for q in(-1,1): c.box(b+side*q*.145,(.035,.19,.19),GOLD,(side,d,up))
    elif k=='bow':
        P=[g+d*t*.36+side*(-.1*t*t*1.4+.02) for t in np.linspace(-1,1,11)]
        for i in range(10): c.limb(P[i],P[i+1],.014,.014,(.85,.5,.35))
        c.limb(P[0],P[-1],.004,.004,(1.4,1.4,1.4))
    elif k=='sword':
        c.limb(g-d*.07,g,.016,.016,LEA); c.limb(g-side*.06,g+side*.06,.015,.015,GOLD); c.quad([g-side*.028,g+side*.028,g+side*.026+d*.36,g+d*.43,g-side*.026+d*.36],(1.3,1.35,1.45))
    elif k=='broken':
        c.limb(g-d*.07,g,.016,.016,LEA); c.limb(g-side*.06,g+side*.06,.015,.015,(1.0,1.0,1.1)); c.quad([g-side*.028,g+side*.028,g+side*.02+d*.2,g+side*.0+d*.13,g-side*.026+d*.16],(1.0,1.03,1.12))
    elif k=='lance':
        a=g-d*.34; b=g+d*.62; c.limb(a,b-d*.2,.03,.022,GOLD); c.limb(b-d*.2,b,.035,.006,STEEL); c.limb(g+d*.06,g+d*.1,.06,.05,GOLD); c.limb(a,a-d*.06,.045,.03,STEEL)
    elif k=='club': c.limb(g-d*.1,g+d*.4,.02,.055,WOOD)
    elif k=='halberd':
        a=g-d*.42; b=g+d*.5; c.limb(a,b,.013,.013,WOOD); c.quad([b-d*.12,b-d*.12+side*.13,b+side*.14,b],STEEL); c.limb(b,b+d*.14,.02,.004,STEEL)
    elif k=='wrench': c.limb(g-d*.05,g+d*.22,.017,.02,STEEL); c.box(g+d*.26,(.09,.07,.04),STEEL,(side,d,up))
    elif k=='cane': c.limb(g-d*.36,g,.012,.012,WOOD)
    elif k=='ladle': c.limb(g,g+d*.2,.012,.012,STEEL); c.ell(g+d*.23,.035,STEEL)
def figure(cv,l,P,B=FIELD,ex='base'):
    """l look, P pose. body space: x right hand side (screen left when facing viewer is their right), y up, z forward"""
    T=B['thick']; sz=l.get('small',1); legL=B['leg']*(sz**1.3); tor=B['tor']*sz; hr=B['hr']*(1-(1-sz)*.35)
    wide=l.get('wide',1); skin=l['skin']; top=l['top']; leg=l['leg']; hair=l['hair']; boot=l.get('boot',LEA); hs=l['hs']; hat=l.get('hat',hair)
    hip=V(0,legL+.03,0)+V(*P.get('hip',(0,0,0))); lean=P.get('lean',(0,0)); tw=P.get('tw',0)
    up=nrm(V(lean[0],1,lean[1])); rt=nrm(np.cross(up,V(math.sin(tw),0,math.cos(tw)))); fw=np.cross(rt,up)
    chest=hip+up*tor; bd=lambda q:chest+rt*q[0]+up*q[1]+fw*q[2]
    neck=chest+up*.02
    # legs
    hw=B['hipw']*wide
    for i,k in enumerate('lr'):
        s=-1 if k=='l' else 1; f=V(*P.get(k+'f',(s*hw*1.05,0,0))); h0=hip+V(s*hw,0,0); a=f+V(0,.055,0); kn=ik(h0,a,legL*.52,legL*.52,V(s*.25+math.sin(tw)*.6,0,1)); cv.grp=1+i
        cv.limb(h0,kn,.052*T*wide,.046*T,leg); cv.limb(kn,a,.045*T,.037*T,leg if l.get('noboot') else leg)
        if not l.get('noboot'): cv.limb(kn*.45+a*.55,a,.05*T,.045*T,boot)
        fd=nrm(V(s*.22,0,1)*1.0+V(math.sin(tw),0,0)); 
        if P.get(k+'t'): fd=nrm(V(*P[k+'t']))
        cv.limb(a+V(0,-.02,0),a+fd*.06*T-V(0,.026,0),.036*T,.032*T,boot)
    # torso
    cv.grp=3
    cv.limb(hip+up*.0,hip+up*tor*.5,.078*T*wide,.074*T*wide,top,flat=.8); cv.limb(hip+up*tor*.5,chest-up*.035,.076*T*wide,.094*T*wide,top,flat=.78)
    if l.get('coat'):
        cl=l['coat']*(legL+.1)*1.25; n=26; sw=P.get('sway',0); r1=.115*T*wide+cl*.22; dn=nrm(V(-sw*.6-lean[0]*.3,-1,-lean[1]*.5-abs(sw)*.2))
        for i in range(n+1): t=i/n; r=.082*T*wide*(1-t)+r1*t; cv.ell(hip+up*.03+dn*cl*t,(r,.045,r*.86),top)
    if l.get('apron'): cv.grp=4; cv.limb(hip+up*tor*.45+fw*.05,hip-up*legL*.55+fw*.08,.06*T,.075*T,l['apron'],flat=.5); cv.grp=3
    cv.grp=4; bc=l.get('belt',LEA); cv.ell(hip+up*.025,(.084*T*wide,.022,.07*T*wide),bc)
    if l.get('coat') or l.get('buttons'):
        for i in range(3): cv.ell(hip+up*tor*(.3+.22*i)+fw*(.066+.006*i)*T,.013,GOLD)
    if l.get('scarfc'): cv.limb(neck-up*.0+rt*.05+fw*.02,neck+rt*-.05+fw*.02,.045*T,.045*T,l['scarfc']); cv.limb(neck+fw*.06,neck+fw*.075-up*.12,.026*T,.022*T,l['scarfc'])
    if l.get('rope'): 
        for i in range(8): a=i*math.pi/4; p=hip+rt*.1*T+up*-.03; cv.ell(p+V(.015,math.sin(a)*.05,math.cos(a)*.05),.017,(1.2,1.0,.65))
    if l.get('cape'):
        cv.grp=5; sw=P.get('sway',0)
        for i in range(26): t=i/25; r=.09*T+.07*t; cv.ell(chest-up*(.0+t*(tor+legL*.45))-fw*(.06+.05*t+abs(sw)*.12*t)-rt*sw*.12*t,(r,.045,.03),l['cape'])
    # arms
    for i,k in enumerate('lr'):
        s=-1 if k=='l' else 1; sh=chest+rt*s*B['sh']*wide-up*.03; h=bd(P[k+'h']) if k+'h' in P else sh+V(s*.045,-B['arm']*.93*sz,.02)
        al=B['arm']*sz*.52; d=h-sh; 
        if np.linalg.norm(d)>al*2: h=sh+nrm(d)*al*2
        pole=rt*s*.55-up*.4-fw*.7; el=ik(sh,h,al,al,pole); cv.grp=6+i; sl=skin if l.get('slv') else l.get('sleeve',top)
        cv.limb(sh,el,.042*T,.036*T,sl); cv.limb(el,h*.92+el*.08,.035*T,.031*T,skin if l.get('half') else sl); 
        if l.get('cuff'): cv.limb(h*.75+el*.25,h*.88+el*.12,.04*T,.04*T,l['cuff'])
        cv.ell(h,.037*T,l.get('glove',skin) if (k=='r') else l.get('glove2',skin)); P['_'+k]=h
        if l.get('cape'): cv.ell(sh+up*.01,.056*T,l['cape'])
    wp=P.get('wp')
    if wp: weapon(cv,wp[0],P['_r'] if len(wp)<4 or wp[3]!='l' else P['_l'],rt*wp[1][0]+up*wp[1][1]+fw*wp[1][2],rt*wp[2][0]+up*wp[2][1]+fw*wp[2][2])
    if P.get('wp2'): wp=P['wp2']; weapon(cv,wp[0],P['_l'],rt*wp[1][0]+up*wp[1][1]+fw*wp[1][2],rt*wp[2][0]+up*wp[2][1]+fw*wp[2][2])
    if P.get('back'): k=P['back']; weapon(cv,k,chest-fw*.115*T-up*.1,rt*.55+up*.83,rt*.83-up*.55 if k=='axe' else rt)
    # head
    cv.grp=10; ht=P.get('head',(0,0,0)); yaw=tw+ht[0]; hu=nrm(up+V(ht[2],0,ht[1]*1.0)); hf=nrm(V(math.sin(yaw),-ht[1],math.cos(yaw))); hrr=nrm(np.cross(hu,hf)); hf=np.cross(hrr,hu); h=neck+hu*(hr*.93); H=lambda a,b,c:h+(hrr*a+hu*b+hf*c)*hr
    cv.limb(chest-up*.02,h,.036*T,.036*T,skin)
    cv.ell(h,(hr*.94,hr,hr*.94),skin); cv.ell(H(0,-.42,.28),hr*.62,skin)
    for s in(-1,1): cv.ell(H(s*.93,-.12,.0),hr*.2,skin)
    cv.grp=11
    if l.get('beard'): 
        for a in(-.5,-.25,0,.25,.5): cv.ell(H(a,-.72+abs(a)*.5,.62-abs(a)*.4),hr*.3,l['beard'])
        if l.get('longbeard'): cv.limb(H(0,-.8,.6),H(0,-1.5,.6),hr*.32,hr*.1,l['beard'])
    hc=hat if hs in('hood','scarf') else hair; cap=lambda r=1.0,back=1:(cv.ell(H(0,.2,-.26),hr*1.0*r,hc),cv.ell(H(0,.46,-.02),hr*.8*r,hc))
    fringe=lambda n=5,l_=.36,y=.8,sp=.6:[cv.limb(H((i/(n-1)-.5)*2*sp,y,.62),H((i/(n-1)-.5)*2*sp*1.18+.05,y-l_*(1-.25*abs(i/(n-1)-.5)),.86-abs(i/(n-1)-.5)*.5),hr*.2,hr*.07,hc) for i in range(n)]
    if hs!='bald': cap()
    else: 
        for s in(-1,1): cv.ell(H(s*.75,-.0,-.3),hr*.42,hair)
        cv.ell(H(0,-.1,-.62),hr*.5,hair)
    if hs=='wild':
        fringe(5,.4)
        for a,b,ln in((0,.35,.75),(.8,.55,.8),(-.8,.55,.8),(1.6,.8,.85),(-1.6,.8,.85),(2.4,.9,.95),(-2.4,.9,.95),(3.14,.7,1.0),(3.14,1.35,.8),(2.2,1.45,.7),(-2.2,1.45,.7)):
            d=V(math.sin(a)*math.sin(b),math.cos(b),math.cos(a)*math.sin(b)); p=h+(hrr*d[0]+hu*d[1]+hf*d[2])*hr*.7; e=h+(hrr*d[0]+hu*(d[1]+.12)+hf*(d[2]-.15))*hr*(1.05+ln*.72); cv.limb(p,e,hr*.42,hr*.05,hc)
    elif hs in('short','cap','helm','crown'): fringe(5,.3)
    elif hs=='curly':
        for i in range(12): a=i*math.pi/6; f=math.cos(a); cv.ell(H(math.sin(a)*.86,.42 if f>.4 else .0,f*.8-.06),hr*.38,hc)
        for i in range(6): a=i*math.pi/3; cv.ell(H(math.sin(a)*.5,.92,math.cos(a)*.45),hr*.38,hc)
    elif hs in('bob','braid','bun','long','wind','tail','hood','scarf'):
        if hs not in('hood','scarf'): fringe(5,.4)
        if hs in('bob','long','braid','wind'): 
            for s in(-1,1): cv.limb(H(s*.9,.2,.0),H(s*.95,-.72,-.02),hr*.27,hr*.18,hc)
            cv.limb(H(0,0,-.5),H(0,-.7,-.45),hr*.75,hr*.55,hc,flat=.7)
    sw=P.get('sway',0)
    if hs=='braid':
        p=H(0,-.5,-.75)
        for i in range(5): q=p-hu*hr*.42-hf*hr*.06+hrr*sw*hr*.4; cv.limb(p,q,hr*.27,hr*.2,hc); p=q
        cv.ell(p,hr*.2,(1.2,.35,.35))
    if hs=='bun': cv.ell(H(0,.75,-.72),hr*.48,hc)
    if hs in('long','crown'): cv.limb(H(0,-.1,-.55),H(sw,-1.9,-.7-abs(sw)*.6),hr*.8,hr*.45,hair,flat=.6)
    if hs=='wind': cv.limb(H(0,.0,-.6),H(-1.6,-.2,-.9),hr*.7,hr*.25,hc); cv.limb(H(-1.6,-.2,-.9),H(-2.5,.1,-.8),hr*.25,hr*.03,hc)
    if hs=='tail': cv.ell(H(0,.15,-1.0),hr*.26,(1.0,.3,.3)); cv.limb(H(0,.1,-1.05),H(sw*1.2,-1.25,-1.3-abs(sw)*.5),hr*.32,hr*.06,hc)
    if hs=='hood': cv.limb(H(0,.1,-.3),H(0,-1.3,-.55),hr*1.0,hr*.85,hat,flat=.8); [cv.limb(H(s*.9,.35,.3),H(s*.8,-.95,.35),hr*.26,hr*.24,hat) for s in(-1,1)]; cv.limb(H(-.55,.78,.5),H(.55,.78,.5),hr*.16,hr*.16,(1.4,1.4,1.4))
    if hs=='scarf': [cv.limb(H(s*.8,.55,.35),H(s*.55,-.85,.45),hr*.2,hr*.16,hat) for s in(-1,1)]; cv.ell(H(0,-.95,.55),hr*.24,hat); cv.limb(H(-.5,.72,.6),H(.5,.72,.6),hr*.13,hr*.13,hair)
    cv.grp=12
    if hs=='helm':
        cv.ell(H(0,.34,-.04),(hr*1.08,hr*.92,hr*1.08),hat); [cv.limb(H(math.sin(a)*1.08,.32,math.cos(a)*1.08),H(math.sin(a+.4)*1.08,.32,math.cos(a+.4)*1.08),hr*.15,hr*.15,[min(1.6,x*1.2) for x in hat]) for a in np.arange(0,6.28,.4)]; cv.limb(H(0,1.2,-.05),H(0,1.75,-.25),hr*.14,hr*.05,l.get('plume',GOLD))
    if hs=='cap': cv.ell(H(0,.62,-.02),(hr*1.05,hr*.55,hr*1.05),hat); cv.ell(H(0,.42,.75),(hr*.75,hr*.1,hr*.55),[x*.75 for x in hat])
    if hs=='crown': [cv.limb(H(math.sin(a)*.72,.75,math.cos(a)*.72),H(math.sin(a)*.8,1.3,math.cos(a)*.8),hr*.17,hr*.05,hat if l['hat'][0]>1 else GOLD) for a in np.arange(0,6.28,.785)]
    if l.get('goggles'): [cv.ell(H(s*.34,.66,.84),hr*.25,GOLD) for s in(-1,1)]; [cv.ell(H(s*.34,.68,.99),hr*.15,(.55,1.1,1.3)) for s in(-1,1)]
    P['_head']=(H,hf,hr); P['_ex']=ex; P['_l_']=l
def face_post(P):
    def f(img,cv):
        H,hf,hr=P['_head']; l=P['_l_']; ex=P['_ex'];
        if l.get('sil'): return
        v=cv.R@hf; 
        if v[2]<-.05: return
        px=hr*cv.sc/SS; big=px>7; sk=ramp(l['skin']); br=ramp(l.get('brow',l['hair'])); ec=ramp(l['eye'])
        hd,wd=img.shape[:2]
        zb=lambda x,y:cv.z[min(y*SS+2,cv.h-1),min(x*SS+2,cv.w-1)]
        def dot(x,y,c,zz=None):
            if 0<=x<wd and 0<=y<hd and img[y,x,3] and (zz is None or zb(x,y)<zz+cv.sc*.045): img[y,x,:3]=c
        for s in(-1,1):
            p=H(s*.38,-.2,.90); q=cv.R@(p-H(0,0,0)); 
            if q[2]<hr*.18: continue
            X,Y,Z=cv.pr(p); x,y=int(X//SS),int(Y//SS); w=2 if big and q[2]>hr*.5 else 1; hh=3 if big else 2
            sx=x-(1 if s<0 and w==2 else 0) if v[0]>-.5 else x
            shut=ex=='shut'
            W_=(248,248,244)
            for j in range(hh):
                for i in range(w):
                    if shut:
                        if j==hh-1: dot(sx+i,y+j-1,INK,Z)
                        continue
                    if hh==2: c=INK if j==0 else ec[1]
                    else:
                        inner=(i==(1 if s<0 else 0)) if w==2 else True
                        c=INK if j==0 else (ec[2] if inner else W_) if j==1 else (ec[3] if inner else W_)
                        if ex in('sad','angry') and j==2: c=ec[2] if inner else sk[2]
                    dot(sx+i,y+j-1,c,Z)
            if big and px>10: 
                bd={'angry':(0,1)}.get(ex,(0,0)); [dot(sx+i,y-3+(bd[1] if (i==0)==(s>0) else 0),br[1],Z) for i in range(w+1 if s>0 else w)]
        p=H(0,-.62,.86); q=cv.R@(p-H(0,0,0))
        if q[2]>hr*.3:
            X,Y,Z=cv.pr(p); x,y=int(X//SS),int(Y//SS)
            if ex=='open': [dot(x+i-1,y+j,(110,35,45),Z) for i in range(2) for j in range(2)]
            else: [dot(x+i-1,y,sk[1],Z) for i in range(2)]
        if l.get('glasses'):
            for s in(-1,1):
                p=H(s*.42,-.16,.95); X,Y,Z=cv.pr(p); x,y=int(X//SS),int(Y//SS); dot(x-1,y+2,GOLDC,Z); dot(x,y+2,GOLDC,Z)
    return f
GOLDC=(230,196,90)
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'looks.json')))
def draw(k,pose,yaw=0,size=(32,52),scale=44,B=FIELD,pitch=.3,ex='base',look=None,foot=None):
    l=look or L[k]; w,h=size; cv=Canvas(w,h,w/2,h-(foot or 5),scale,yaw,pitch); P=dict(pose); figure(cv,l,P,B,ex); return cv.out(post=face_post(P))
def sheet(rows,bg=(120,140,110)):
    h=max(r[0].shape[0] for r in rows); W=max(sum(i.shape[1] for i in r) for r in rows); S=Image.new('RGBA',(W,sum(r[0].shape[0] for r in rows)),(*bg,255)); y=0
    for r in rows:
        x=0
        for i in r: im=Image.fromarray(i); S.alpha_composite(im,(x,y)); x+=i.shape[1]
        y+=r[0].shape[0]
    return S

# ---------------- poses
def walk(t,run=0):
    a=t*2*math.pi; s=math.sin(a); c=math.cos(a); st=.105+.05*run; W=.062
    lf=(-W,max(0,-c)*0+max(0,math.cos(a))*.05,s*st); rf=(W,max(0,-math.cos(a))*.05,-s*st)
    return dict(lf=lf,rf=rf,hip=(0,-.012+.018*abs(c),0),lean=(0,.06+.1*run),lh=(-.17,-.2+.03*abs(s),-s*.13+.02),rh=(.17,-.2+.03*abs(s),s*.13+.02),sway=.25*math.sin(a),tw=.12*s)
def field_poses(k):
    """name -> (pose, expr)"""
    P={}
    P['idle0']=({},'base'); P['idle1']=(dict(hip=(0,-.012,0)),'base'); P['blink']=({},'shut')
    for i in range(6): P['walk%d'%i]=(walk(i/6),'base')
    return P
def emotes():
    E={}
    E['nod']=(dict(head=(0,.4,0)),'shut'); E['shake']=(dict(head=(.5,.1,0)),'shut')
    E['jump']=(dict(hip=(0,.1,0),lf=(-.07,.1,.04),rf=(.07,.13,-.04),lh=(-.22,.12,.05),rh=(.22,.12,.05)),'open')
    E['slump']=(dict(lean=(0,.25),head=(0,.5,0),lh=(-.1,-.22,.12),rh=(.1,-.22,.12)),'sad')
    E['laugh']=(dict(lean=(0,-.12),head=(0,-.35,0),lh=(-.12,-.12,.12),rh=(.12,-.12,.12)),'shut')
    E['point']=(dict(rh=(.1,.0,.3),lh=(-.17,-.1,.0),lean=(0,.08)),'open')
    E['cheer']=(dict(rh=(.17,.3,.05),lh=(-.15,-.08,.08),hip=(0,.02,0)),'open')
    E['hips']=(dict(lh=(-.13,-.17,.06),rh=(.13,-.17,.06),head=(0,-.1,0)),'angry')
    E['think']=(dict(rh=(.03,-.02,.13),lh=(.02,-.13,.12),head=(.2,.15,.1)),'base')
    E['sit']=(dict(hip=(0,-.16,-.02),lf=(-.08,.0,.2),rf=(.08,.0,.2),lh=(-.1,-.17,.13),rh=(.1,-.17,.13)),'base')
    E['kneel']=(dict(hip=(0,-.12,0),lf=(-.08,0,.1),rf=(.08,0,-.1),lean=(0,.2),rh=(.12,-.15,.15)),'sad')
    E['lie']=('lie','shut')
    E['reach']=(dict(rh=(.12,.05,.26),lh=(-.17,-.1,-.05),lean=(0,.2)),'open')
    E['shout']=(dict(rh=(.08,.08,.14),lh=(-.2,-.1,-.1),lean=(0,.15),head=(0,-.1,0)),'open')
    return E
# battle poses face +x (screen right): yaw 90deg-ish. body coords: z forward = to the right on screen
STN=dict(lf=(-.06,0,.13),rf=(.07,0,-.12),hip=(0,-.03,0),lean=(0,.1))
def mk(**k): d=dict(STN); d.update(k); return d
def bat(kind):
    """returns name->(pose,expr)"""
    w=lambda d,s=(0,0,1),kd=None:(kd or {'axe':'axe','spear':'spear','staff':'staff','dagger':'dagger','hammer':'hammer','bow':'bow'}[kind],d,s)
    B={}
    if kind=='axe':
        G=lambda r,l,d,s:dict(rh=r,lh=l,wp=w(d,s))
        idle=G((.1,-.13,.13),(-.06,-.08,.18),(-.05,.75,.6),(0,-.6,.75))
        wind=dict(rh=(.1,.2,-.06),lh=(-.05,.24,.02),wp=w((0,.55,-.85),(0,.85,.5)),lean=(0,-.12),tw=-.3)
        mid=dict(rh=(.08,.16,.2),lh=(-.05,.1,.2),wp=w((0,.8,.6),(0,-.6,.8)),lean=(0,.15))
        hit=dict(rh=(.06,-.1,.27),lh=(-.05,-.06,.22),wp=w((0,-.35,.93),(0,-.93,-.35)),lean=(0,.38),lf=(-.06,0,.22),rf=(.07,0,-.17),hip=(0,-.07,.05))
        low=dict(rh=(.1,-.2,-.1),lh=(-.05,-.18,.0),wp=w((0,-.6,-.8),(0,-.8,.6)),lean=(0,.25),tw=-.5,hip=(0,-.08,0))
        upp=dict(rh=(.08,.2,.2),lh=(-.05,.12,.2),wp=w((0,.95,.3),(0,-.3,.95)),lean=(0,-.05),lf=(-.06,0,.2),tw=.3)
        side0=dict(rh=(.2,-.04,-.1),lh=(.02,-.05,.06),wp=w((.6,0,-.8),(.8,0,.6)),tw=-.7,lean=(0,.05))
        side1=dict(rh=(.02,-.04,.28),lh=(-.1,-.05,.2),wp=w((-.35,0,.93),(-.93,0,-.35)),tw=.6,lean=(0,.25),lf=(-.06,0,.22),rf=(.07,0,-.18))
    elif kind=='spear':
        G=0; idle=dict(rh=(.1,-.12,-.02),lh=(-.05,-.08,.2),wp=w((-.12,.12,1),(0,1,0)))
        wind=dict(rh=(.12,-.06,-.16),lh=(-.05,-.05,.1),wp=w((-.1,.05,1),(0,1,0)),lean=(0,-.05),tw=-.3)
        mid=dict(rh=(.08,-.05,.08),lh=(-.04,-.04,.26),wp=w((0,.03,1),(0,1,0)),lean=(0,.2))
        hit=dict(rh=(.05,-.03,.27),lh=(-.05,-.04,.28),wp=w((0,0,1),(0,1,0)),lean=(0,.35),lf=(-.06,0,.25),rf=(.07,0,-.2),hip=(0,-.07,.06))
        low=dict(rh=(.1,-.1,-.12),lh=(-.05,-.15,.08),wp=w((0,-.45,.9),(0,1,0)),lean=(0,.15),hip=(0,-.07,0))
        upp=dict(rh=(.08,.05,.18),lh=(-.05,.16,.24),wp=w((0,.75,.7),(0,.7,-.7)),lean=(0,.05),lf=(-.06,0,.2))
        side0=dict(rh=(.18,.1,-.08),lh=(0,.12,.05),wp=w((.3,.5,-.8),(0,.8,.5)),tw=-.6); side1=dict(rh=(.06,-.05,.24),lh=(-.12,-.08,.2),wp=w((-.3,-.25,.9),(0,1,.2)),tw=.5,lean=(0,.28),lf=(-.06,0,.22),rf=(.07,0,-.18))
    elif kind=='staff':
        idle=dict(rh=(.12,-.02,.16),lh=(-.12,-.18,.08),wp=w((0,1,.1),(1,0,0)))
        wind=dict(rh=(.1,.12,-.02),lh=(-.05,.0,.05),wp=w((0,.7,-.7),(1,0,0)),lean=(0,-.1)); mid=dict(rh=(.08,.1,.2),lh=(-.05,.02,.18),wp=w((0,.7,.7),(1,0,0)),lean=(0,.12))
        hit=dict(rh=(.06,-.06,.26),lh=(-.05,-.08,.18),wp=w((0,-.1,1),(1,0,0)),lean=(0,.28),lf=(-.06,0,.2)); low=dict(rh=(.1,-.12,-.08),lh=(-.05,-.15,.02),wp=w((0,-.4,-.9),(1,0,0)),lean=(0,.1)); upp=dict(rh=(.08,.12,.2),lh=(-.05,.02,.18),wp=w((0,.9,.4),(1,0,0)))
        side0=dict(rh=(.18,.0,-.06),lh=(0,-.02,.05),wp=w((.6,.2,-.8),(0,1,0)),tw=-.5); side1=dict(rh=(.02,-.02,.26),lh=(-.1,-.05,.18),wp=w((-.3,.1,.9),(0,1,0)),tw=.5,lean=(0,.2))
    elif kind=='dagger':
        D=lambda r,l,dr,dl,**k:dict(rh=r,lh=l,wp=w(dr,(0,dr[2],-dr[1])),wp2=('dagger',dl,(0,dl[2],-dl[1])),**k)
        idle=D((.12,-.12,.1),(-.1,-.05,.2),(0,.35,.9),(0,.6,.8),lean=(0,.2),hip=(0,-.06,0))
        wind=D((.14,-.02,-.16),(-.1,-.02,.18),(0,.5,-.8),(0,.5,.8),lean=(0,.1),tw=-.4); mid=D((.08,.0,.2),(-.1,-.05,.08),(0,.1,1),(0,.4,.9),lean=(0,.25)); hit=D((.04,-.02,.3),(-.12,-.05,-.08),(0,0,1),(0,.3,-.9),lean=(0,.35),tw=.4,lf=(-.06,0,.22),rf=(.07,0,-.2),hip=(0,-.08,.04))
        low=D((.12,-.18,.05),(-.1,-.18,.1),(0,-.5,.8),(0,-.4,.9),lean=(0,.35),hip=(0,-.12,0)); upp=D((.1,.22,.18),(-.1,.15,.2),(0,.9,.4),(0,.9,.4),lean=(0,.05)); side0=D((.12,.0,.05),(-.14,.0,-.16),(0,.5,.8),(0,.4,-.9),tw=.5); side1=D((.12,-.05,-.1),(-.02,-.02,.3),(0,.3,-.9),(0,.05,1),tw=-.5,lean=(0,.35),lf=(-.06,0,.22),rf=(.07,0,-.2),hip=(0,-.08,.04))
    elif kind=='hammer':
        idle=dict(rh=(.12,-.16,.02),lh=(-.05,-.13,.16),wp=w((-.1,-.15,1),(1,0,0)),lean=(0,.14))
        wind=dict(rh=(.1,.22,-.05),lh=(-.04,.24,.02),wp=w((0,.5,-.85),(0,.85,.5)),lean=(0,-.2),tw=-.2); mid=dict(rh=(.08,.2,.18),lh=(-.05,.14,.2),wp=w((0,.85,.5),(0,-.5,.85)),lean=(0,.1)); hit=dict(rh=(.06,-.13,.26),lh=(-.05,-.1,.24),wp=w((0,-.45,.9),(0,.9,.45)),lean=(0,.45),lf=(-.06,0,.22),rf=(.07,0,-.17),hip=(0,-.09,.04))
        low=dict(rh=(.1,-.2,-.12),lh=(-.05,-.18,-.02),wp=w((0,-.4,-.9),(0,.9,-.4)),lean=(0,.25),tw=-.5,hip=(0,-.08,0)); upp=dict(rh=(.08,.18,.2),lh=(-.05,.1,.2),wp=w((0,.95,.3),(0,-.3,.95)),lean=(0,-.08),lf=(-.06,0,.2)); side0=dict(rh=(.2,-.06,-.1),lh=(.02,-.06,.05),wp=w((.6,-.1,-.8),(.8,0,.6)),tw=-.7); side1=dict(rh=(.02,-.05,.28),lh=(-.1,-.06,.2),wp=w((-.35,0,.93),(-.93,0,-.35)),tw=.6,lean=(0,.25),lf=(-.06,0,.22),rf=(.07,0,-.18))
    else:
        b=lambda l,r,d=(0,1,.05),s=(0,-.05,1),**k:dict(lh=l,rh=r,wp=('bow',d,(0,-s[1],-s[2]) if 0 else s,'l'),**k)
        idle=b((-.05,-.1,.2),(.1,-.15,.05),(0,.9,.4),(0,-.4,.9),lean=(0,.02)); wind=b((-.03,.03,.3),(.08,.02,.18),lean=(0,-.02)); mid=b((-.03,.05,.33),(.1,.05,-.06),lean=(0,-.06),tw=-.25); hit=b((-.03,.05,.33),(.12,.09,-.17),lean=(0,-.03),tw=-.25)
        low=b((-.03,-.05,.32),(.1,-.02,-.06),(0,.9,.35),(0,-.35,.9),hip=(0,-.09,0),lean=(0,.05)); upp=b((-.03,.2,.28),(.1,.12,-.06),(0,.75,-.6),(0,.6,.75),lean=(0,-.2)); side0=b((-.1,.0,.15),(.1,.0,.05),(0,.8,-.6),(0,.6,.8),tw=.4); side1=b((-.03,-.05,.33),(.1,-.1,.05),(0,.3,.95),(0,-.95,.3),lean=(0,.3),lf=(-.06,0,.22))
    I=mk(**idle); B['idle0']=(I,'base'); B['idle1']=({**I,'hip':(0,I['hip'][1]-.015,0),'sway':.12},'base')
    arms={k:v for k,v in idle.items() if k in('rh','lh','wp','wp2')}
    for i in range(6):
        r=walk(i/6,1); a=i/6*2*math.pi; B['run%d'%i]=({**r,'lf':(-.055,max(0,math.cos(a))*.13,math.sin(a)*.23),'rf':(.055,max(0,-math.cos(a))*.13,-math.sin(a)*.23),'hip':(0,-.04+.03*abs(math.cos(a)),0),'lean':(0,.3),**arms,'sway':.5},'base')
    B['back']=(mk(**{**idle,'lean':(0,-.12),'lf':(-.06,.03,.2),'sway':-.3}),'base')
    for n,p in(('a1',wind),('a2',mid),('a3',hit),('b1',low),('b2',upp),('c1',side0),('c2',side1)): B[n]=(mk(**p),'open' if n in('a3','b2','c2') else 'angry')
    B['jump']=(mk(**{**idle,'lf':(-.06,.1,.1),'rf':(.07,.05,-.12),'hip':(0,.02,0),'sway':-.3}),'base'); B['fall']=(mk(**{**idle,'lf':(-.06,.03,.13),'rf':(.07,.12,-.06),'sway':.5}),'open')
    gd={**idle,'lean':(0,-.02),'hip':(0,-.08,0),'lf':(-.06,0,.15),'rf':(.07,0,-.15)}
    if kind in('axe','hammer'): gd.update(rh=(.1,.0,.2),lh=(-.08,.05,.22),wp=w((-.3,.95,.0),(0,0,1)))
    elif kind=='spear': gd.update(rh=(.12,-.08,.18),lh=(-.1,.1,.22),wp=w((-.3,.95,.05),(0,0,1)))
    elif kind=='staff': gd.update(rh=(.1,-.02,.22),lh=(-.08,.05,.2),wp=w((-.2,.95,.0),(1,0,0)))
    elif kind=='dagger': gd.update(rh=(.02,.0,.2),lh=(-.08,.06,.2),wp=w((-.7,.7,0),(0,0,1)),wp2=('dagger',(.7,.7,0),(0,0,1)))
    else: gd.update(lh=(-.05,.02,.24),rh=(.05,-.02,.2))
    B['guard']=(mk(**gd),'angry')
    ar={k:v for k,v in idle.items() if k in('wp','wp2')}
    B['hurt']=(mk(**{**arms,'lean':(0,-.35),'head':(0,-.3,0),'lf':(-.06,.03,.2),'rh':(.2,.0,.02),'lh':(-.2,.05,.05)}),'shut')
    B['kneel']=(mk(**{**arms,'hip':(0,-.2,0),'lean':(0,.3),'head':(0,.35,0),'lf':(-.07,0,.16),'rf':(.07,0,-.18)}),'sad')
    B['cast0']=(mk(**{**arms,'lean':(0,0),'head':(0,.15,0),'rh':(.06,.02,.18) if kind!='bow' else (.04,.05,.16)}),'shut'); 
    B['cast1']=(mk(**{**arms,'lean':(0,-.1),'head':(0,-.2,0),'rh':(.1,.25,.12),'lh':(-.15,.2,.12),**({'wp':w((0,1,.15),(1,0,0))} if kind in('staff','hammer','axe','spear') else {})}),'open')
    B['win0']=(dict(rh=(.12,-.02,.12),lh=(-.13,-.17,.06),**({'wp':w((.35,.9,-.3),(0,.3,.9) if kind=='axe' else (1,0,0))} if kind not in('dagger','bow') else ar)),'base'); B['win1']=(dict(rh=(.14,.28,.05),lh=(-.13,-.15,.07),**({'wp':w((.15,1,.0),(0,0,1) if kind=='axe' else (1,0,0))} if kind not in('dagger','bow') else ar)),'grin')
    B['down']=('down','shut')
    return B
def lie(img,size):
    """turn a standing sprite onto its back"""
    r=np.rot90(img,1); ys,xs=np.where(r[...,3]>0); c=r[ys.min():ys.max()+1,xs.min():xs.max()+1]; W,H=size; o=np.zeros((H,W,4),'uint8'); h,w=c.shape[:2]; w=min(w,W); h=min(h,H-4); x=(W-w)//2; o[H-3-h:H-3,x:x+w]=c[-h:,:w]; return o
FW,FH=48,56
BW,BH=128,112
WPN={'caz':'axe','sev':'spear','zen':'staff','bri':'dagger','eva':'hammer','tor':'bow'}
def fdraw(k,pose,yaw,ex='base',look=None):
    if pose=='lie': return lie(draw(k,{},math.pi/2*0,(FW,FH),46,look=look,ex='shut'),(FW,FH))
    p=dict(pose); 
    if look is None and k in WPN and k!='bri' and 'back' not in p and p.get('nb') is None: p['back']=WPN[k]
    return draw(k,p,yaw,(FW,FH),46,look=look,ex=ex)
def bdraw(k,pose,ex='base',yaw=1.12,scale=66,look=None,size=None):
    sz=size or (BW,BH)
    if pose=='down': return lie(draw(k,{},.5,sz,scale,BAT,look=look,ex='shut'),sz)
    return draw(k,pose,yaw,sz,scale,BAT,pitch=.12,look=look,ex=ex)
if __name__=='__main__':
    import sys; from multiprocessing import Pool
    ks=['caz','sev','zen','bri','eva','tor']
    if sys.argv[1]=='f':
        P=field_poses('caz'); R=[[fdraw(k,P[n][0],d*math.pi/4,P[n][1]) for d,n in((0,'idle0'),(0,'walk1'),(1,'walk1'),(2,'walk0'),(2,'walk1'),(2,'walk2'),(3,'walk1'),(4,'walk4'))]+[fdraw(k,emotes()[e][0],.4,emotes()[e][1]) for e in('jump','slump','point','sit','lie','shout')] for k in ks]
        S=sheet(R); S.resize((S.width*2,S.height*2),0).save('scratch/s.png')
    else:
        ks=sys.argv[2].split(','); R=[]
        for k in ks:
            B=bat(WPN[k]); q=[bdraw(k,*B[n]) for n in('idle0','run1','a1','a2','a3','b1','b2','c1','c2','jump','guard','hurt','kneel','cast1','win1','down')]; R+=[q[:8],q[8:]]
        S=sheet(R); S.resize((S.width*2,S.height*2),0).save('scratch/s.png')
