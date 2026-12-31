import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
W,H=320,240
rng=np.random.default_rng(7)
BAY=np.array([[-4,0,-3,1],[2,-2,3,-1],[-3,1,-4,0],[3,-1,2,-2]])
def v(*a): return np.array(a,float)
def norm(a): return a/(np.linalg.norm(a)+1e-9)
# ---- textures
def noise(n,m,amp,base=1.0,blur=1):
    a=rng.random((n,m))
    for _ in range(blur): a=(a+np.roll(a,1,0)+np.roll(a,1,1)+np.roll(a,-1,0))/4
    a=(a-a.mean())/(a.std()+1e-6)
    return np.clip(base+a*amp,0,2)[...,None]*np.ones(3)
def t_plate():
    t=noise(64,64,.05); 
    for k in (0,32): t[k:k+2]*=.62; t[:,k:k+2]*=.62; t[k+2]*=1.18; t[:,k+2]*=1.12
    for a in (6,26,38,58):
        for b in (6,26,38,58): t[a:a+2,b:b+2]*=1.35; t[a+2,b:b+3]*=.6
    for _ in range(14):
        x=rng.integers(0,64);y=rng.integers(0,50);l=rng.integers(4,14);t[y:y+l,x]*=v(.75,.62,.5)
    return t
def t_sand(): 
    t=noise(64,64,.07,1,2)
    for y in range(0,64,8):
        for x in range(64): t[(y+int(2*math.sin(x/64*2*math.pi*2)))%64,x]*=.92
    return t
def t_grass():
    t=noise(64,64,.12,1,1); 
    for _ in range(160):
        x=rng.integers(0,64);y=rng.integers(0,60);t[y:y+3,x]*=rng.choice([.8,1.2])
    return t
def t_cobble():
    t=np.ones((64,64,3))*.62
    for r in range(8):
        for c in range(8):
            x=c*8+(4 if r%2 else 0); s=.95+rng.random()*.25
            for yy in range(1,8):
                for xx in range(1,8):
                    if (yy in(1,7) and xx in(1,7)):continue
                    t[r*8+yy,(x+xx)%64]=s*(1.08 if yy<3 else 1)
    return t
def t_plank():
    t=noise(64,64,.05,1,1)
    for x in range(0,64,16): t[:,x]*=.55; t[:,x+1]*=1.15
    for _ in range(40):
        x=rng.integers(0,64);y=rng.integers(0,44);t[y:y+18,x]*=.88
    return t
def t_stripe():
    t=np.ones((64,64,3)); t[:,::1]=1
    for x in range(64):
        if (x//8)%2: t[:,x]=v(1.25,1.2,1.05)
        else: t[:,x]=v(.95,.42,.36)
    t[58:]*=.8
    return t
def t_plain(): return noise(32,32,.03)
def t_face(skin,eye,brow,mouth='smile',beard=None,glasses=False,cheek=False):
    im=Image.new('RGB',(64,64),tuple(int(c*127) for c in skin)); d=ImageDraw.Draw(im)
    e=tuple(int(c*127) for c in eye);b=tuple(int(c*127) for c in brow)
    for s in(-1,1):
        x=32+s*7
        d.rectangle([x-3,29,x+3,36],fill=(226,226,222)); d.rectangle([x-1-(s>0),29,x+1+(s<0),36],fill=e); d.point([(x,31)],fill=(255,255,255))
        d.line([x-4,29,x+4,29],fill=(50,30,30)); d.line([x-4,25+(s>0),x+4,25+(s<0)],fill=b,width=2)
        if glasses: d.ellipse([x-6,27,x+6,39],outline=(230,200,90))
        if cheek: d.rectangle([x-2+s*3,39,x+1+s*3,40],fill=tuple(int(min(1.9,c*(1.12 if i==0 else .88))*127) for i,c in enumerate(skin)))
    d.line([32,37,33,40],fill=tuple(int(c*100) for c in skin))
    if mouth=='smile': d.line([28,44,30,46,34,46,36,44],fill=(120,50,45))
    elif mouth=='open': d.ellipse([28,42,36,51],fill=(110,35,40)); d.line([30,43,34,43],fill=(240,240,235))
    else: d.line([29,45,35,45],fill=(120,50,45))
    return np.asarray(im)/127.
TX=dict(plate=t_plate(),sand=t_sand(),grass=t_grass(),cobble=t_cobble(),plank=t_plank(),stripe=t_stripe(),plain=t_plain())
TX['cobble2']=1-(1-TX['cobble'])*.42; TX['cobble2']/=TX['cobble2'].mean(); g=TX['grass']; TX['grass2']=(1+(g-g.mean())*.5)
# ---- scene
class Scene:
    def __init__(s,eye,at,fov=50,sun=(-.5,.8,.4),sunc=(.75,.7,.6),amb=(.45,.47,.55),fog=None,f0=20,f1=80):
        s.eye=v(*eye); s.fwd=norm(v(*at)-s.eye); s.r=norm(np.cross(s.fwd,v(0,1,0))); s.u=np.cross(s.r,s.fwd)
        s.f=H/2/math.tan(math.radians(fov)/2); s.sun=norm(v(*sun)); s.sunc=v(*sunc); s.amb=v(*amb); s.fog=None if fog is None else v(*fog); s.f0=f0; s.f1=f1
        s.img=np.zeros((H,W,3)); s.z=np.zeros((H,W)); s.n=0; s.tint=None
    def sky(s,stops):
        ys=np.arange(H)
        for c in range(3): s.img[:,:,c]=np.interp(ys,[a for a,_ in stops],[q[c] for _,q in stops])[:,None]
    def proj(s,p):
        d=p-s.eye; z=d@s.fwd
        if z<.15: return None
        return round(W/2+d@s.r*s.f/z),round(H/2-d@s.u*s.f/z),z
    def tri(s,P,col,tex=None,uv=None,lit=True,vc=None,alpha=1,add=False):
        P=[np.asarray(p,float) for p in P]; q=[s.proj(p) for p in P]
        if None in q: return
        (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=q
        A=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if A==0: return
        a,b=max(min(x0,x1,x2),0),min(max(x0,x1,x2),W-1); c,d=max(min(y0,y1,y2),0),min(max(y0,y1,y2),H-1)
        if a>b or c>d: return
        s.n+=1
        X,Y=np.meshgrid(np.arange(a,b+1),np.arange(c,d+1))
        w1=((X-x0)*(y2-y0)-(x2-x0)*(Y-y0))/A; w2=((x1-x0)*(Y-y0)-(X-x0)*(y1-y0))/A; w0=1-w1-w2
        m=(w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6)
        iz=w0/z0+w1/z1+w2/z2
        m&=iz>s.z[c:d+1,a:b+1]
        if not m.any(): return
        n=norm(np.cross(P[1]-P[0],P[2]-P[0])); 
        if n@(P[0]-s.eye)>0:n=-n
        L=s.amb+s.sunc*max(0,n@s.sun) if lit else np.ones(3)
        C=np.ones(m.shape+(3,))*np.asarray(col,float)*L
        if vc is not None: C=C*(w0[...,None]*vc[0]+w1[...,None]*vc[1]+w2[...,None]*vc[2])
        if tex is not None:
            t=TX[tex] if isinstance(tex,str) else tex; h,w=t.shape[:2]
            U=(w0*uv[0][0]+w1*uv[1][0]+w2*uv[2][0]); V=(w0*uv[0][1]+w1*uv[1][1]+w2*uv[2][1])
            C=C*t[np.floor(V*h).astype(int)%h,np.floor(U*w).astype(int)%w]
        if s.tint is not None:
            g=C@v(.35,.45,.2); C=g[...,None]*s.tint*.8+C*s.tint*.25
        if s.fog is not None:
            zz=1/np.maximum(iz,1e-6); k=np.clip((zz-s.f0)/(s.f1-s.f0),0,1)[...,None]; C=C*(1-k)+s.fog*k
        sub=s.img[c:d+1,a:b+1]
        if add: sub[m]=np.clip(sub[m]+C[m]*alpha,0,1.2)
        else: sub[m]=sub[m]*(1-alpha)+C[m]*alpha
        if alpha==1 and not add: s.z[c:d+1,a:b+1][m]=iz[m]
    def quad(s,a,b,c,d,col,tex=None,rep=(1,1),div=1,**k):
        a,b,c,d=map(lambda p:np.asarray(p,float),(a,b,c,d))
        vc=k.pop('vc',None)
        f=lambda i,j:(a*(1-i)+b*i)*(1-j)+(d*(1-i)+c*i)*j
        for i in range(div):
            for j in range(div):
                I=[(i/div,j/div),((i+1)/div,j/div),((i+1)/div,(j+1)/div),(i/div,(j+1)/div)]
                P=[f(*q) for q in I]; UV=[(q[0]*rep[0],q[1]*rep[1]) for q in I]
                V=None if vc is None else [(np.asarray(vc[0])*(1-q[0])+np.asarray(vc[1])*q[0])*(1-q[1])+(np.asarray(vc[3])*(1-q[0])+np.asarray(vc[2])*q[0])*q[1] for q in I]
                for t in((0,1,2),(0,2,3)): s.tri([P[x] for x in t],col,tex,[UV[x] for x in t],vc=None if V is None else [V[x] for x in t],**k)
    def box(s,c,sz,col,tex=None,rot=0,rep=(1,1),div=1,taper=1,tilt=0,**k):
        c=v(*c); hx,hy,hz=[q/2 for q in sz]; cr,sr=math.cos(rot),math.sin(rot); ct,st=math.cos(tilt),math.sin(tilt)
        def p(x,y,z):
            t=taper if y>0 else 1; x,z=x*t,z*t; x,y=x*ct-y*st,x*st+y*ct
            return c+v(x*cr+z*sr,y,-x*sr+z*cr)
        q=[p(a*hx,b*hy,d*hz) for a in(-1,1) for b in(-1,1) for d in(-1,1)]
        for f in((1,5,7,3),(4,0,2,6),(0,1,3,2),(5,4,6,7),(3,7,6,2),(0,4,5,1)):
            s.quad(*[q[i] for i in f],col,tex,rep,div,**k)
    def limb(s,p0,p1,r0,r1,col,n=6,tex=None,flat=1,cap=True,rep=(1,1),**k):
        p0,p1=np.asarray(p0,float),np.asarray(p1,float); a=norm(p1-p0); h=v(0,0,1) if abs(a[2])<.9 else v(1,0,0)
        x=norm(np.cross(a,h)); z=np.cross(x,a)
        R=lambda p,r:[p+(x*math.cos(2*math.pi*i/n)+z*math.sin(2*math.pi*i/n)*flat)*r for i in range(n)]
        A,B=R(p0,r0),R(p1,r1)
        for i in range(n):
            j=(i+1)%n; s.quad(A[i],A[j],B[j],B[i],col,tex or 'plain',(rep[0]/n,rep[1]),**k)
            if cap:
                s.tri([p0,A[i],A[j]],col,**k); s.tri([p1,B[i],B[j]],col,**k)
    def ball(s,c,r,col,nu=8,nv=6,face=None,ang=0,sy=1,**k):
        c=np.asarray(c,float)
        def p(i,j):
            th=2*math.pi*i/nu+ang; ph=math.pi*j/nv; return c+v(math.sin(ph)*math.sin(th),math.cos(ph)*sy,math.sin(ph)*math.cos(th))*r
        for i in range(nu):
            for j in range(nv):
                uv=lambda a,b:(.5+((a+nu/2)%nu-nu/2 if a<nu else (a-nu if a>nu/2 else a))/nu,b/nv)
                i0=i if i<nu/2 else i-nu
                P=[p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)]; UV=[(.5+(i0+a)/nu,(j+b)/nv) for a,b in((0,0),(1,0),(1,1),(0,1))]
                for t in((0,1,2),(0,2,3)): s.tri([P[q] for q in t],col if face is None else (1,1,1),face,[UV[q] for q in t] if face is not None else None,**k)
    def glow(s,p,r,c,a=1):
        q=s.proj(np.asarray(p,float)); 
        if q is None:return
        X,Y=np.meshgrid(np.arange(W),np.arange(H)); d=np.hypot(X-q[0],Y-q[1])/(r*s.f/q[2]); k=np.clip(1-d,0,1)**1.6*a
        s.img=np.clip(s.img+k[...,None]*v(*c),0,1.3)
    def out(s):
        a=np.clip(s.img,0,1)*255; Y,X=np.mgrid[0:H,0:W]
        a=a+BAY[Y%4,X%4][...,None]; a=np.clip(a,0,255).astype(int)>>3
        return Image.fromarray(((a<<3)|(a>>2)).astype('uint8'))
# ---- people. local coords: x right, y up, z forward
SK=(1.42,1.06,.82)
STAND=dict(hip=(0,.78,0),neck=(0,1.24,0),hd=(0,1.40,.02),lh=(-.34,.74,.05),rh=(.34,.74,.05),le=(-.31,.97,-.03),re=(.31,.97,-.03),lf=(-.13,0,.04),rf=(.13,0,.04),lk=(-.13,.4,.05),rk=(.13,.4,.05))
def person(s,pos,face,top,leg,hair,facet,pose=None,scale=1,hairstyle='short',skin=SK,sleeve=None,extra=None,boot=(.45,.32,.25),coat=None,n=6):
    P={**STAND,**(pose or {})}; pos=v(*pos); ca,sa=math.cos(face),math.sin(face)
    g=lambda q:pos+v(q[0]*ca+q[2]*sa,q[1],-q[0]*sa+q[2]*ca)*scale
    J={k:g(q) for k,q in P.items()}; S=scale; sl=sleeve or top
    sh=lambda q:tuple(np.array(P['neck'])+v(q*.2,-.06,0))
    for a in 'lr':
        s.limb(g(np.array(P['hip'])+v(-.09 if a=='l' else .09,0,0)),J[a+'k'],.105*S,.085*S,leg,n)
        s.limb(J[a+'k'],J[a+'f']+v(0,.1*S,0),.085*S,.075*S,boot,n)
        f=J[a+'f']; s.box(f+v(sa,0,ca)*.05*S+v(0,.06*S,0),(.14*S,.12*S,.3*S),boot,rot=face)
        q=g(sh(-1 if a=='l' else 1)); s.limb(q,J[a+'e'],.085*S,.065*S,sl,n); s.limb(J[a+'e'],J[a+'h'],.06*S,.05*S,skin if sleeve==skin else sl,n); s.ball(J[a+'h'],.065*S,skin,5,4)
    hip,neck=J['hip'],J['neck']; mid=(hip+neck)/2
    s.limb(hip-v(0,.08*S,0),mid,.175*S,.15*S,top,n,flat=.8); s.limb(mid,neck,.15*S,.2*S,top,n,flat=.75)
    s.limb(hip-v(0,.02*S,0),hip+v(0,.05*S,0),.185*S,.18*S,(.5,.33,.2),n,flat=.8)
    if coat: s.limb(hip+v(0,.05*S,0),g(np.array(P['hip'])+v(0,-coat,-.03)),.2*S,.31*S,top,8,flat=.95,cap=False)
    s.limb(neck-v(0,.02*S,0),J['hd'],.075*S,.075*S,skin,5)
    h=J['hd']+v(0,.06*S,0); s.ball(h,.2*S,skin,8,6,face=facet,ang=face,sy=1.08)
    F=v(sa,0,ca)*S; R=v(ca,0,-sa)*S; U=v(0,1,0)*S
    # hair cap
    for i in range(8):
        for j in range(3):
            pa=lambda a,b:h+(R*math.sin(a)*math.sin(b)+F*math.cos(a)*math.sin(b)+U*math.cos(b)*1.08)*.222
            a0,a1=2*math.pi*i/8,2*math.pi*(i+1)/8
            lim=lambda a:(1.0 if math.cos(a)>.5 else 2.0 if math.cos(a)<-.3 else (2.15 if hairstyle in('bob','braid','long','wind') else 1.6))
            s.quad(pa(a0,lim(a0)*j/3),pa(a1,lim(a1)*j/3),pa(a1,lim(a1)*(j+1)/3),pa(a0,lim(a0)*(j+1)/3),hair)
    if hairstyle=='wild':
        for a,b,l in((0,.55,.17),(.7,.5,.2),(-.7,.5,.2),(1.5,.8,.22),(-1.5,.8,.22),(2.3,1.1,.24),(-2.3,1.1,.24),(3.1,.7,.26),(3.1,1.5,.2),(0,-.2,.2)):
            d=(R*math.sin(a)*math.sin(b)+F*math.cos(a)*math.sin(b)+U*math.cos(b))
            s.limb(h+d*.15,h+d*(.19+l)+U*.03-F*.04,0.1*S,.005,hair,4,cap=False)
        for q in(-1,1): s.limb(h+F*.17+R*q*.075+U*.14,h+F*.22+R*q*.075+U*.15,.052*S,.05*S,(.9,.7,.3),6); 
    if hairstyle=='braid':
        p=h-F*.2-U*.05
        for k in range(5): p2=p-U*.12-F*.02; s.limb(p,p2,.06*S,.05*S,hair,5); p=p2
    if hairstyle=='bun': s.ball(h-F*.2+U*.13,.12*S,hair,6,4)
    if hairstyle=='long': s.limb(h-F*.06+U*.02,h-F*.12-U*.42,.17*S,.12*S,hair,6,flat=.6)
    if hairstyle=='wind': 
        s.limb(h-F*.08,h-F*.15-R*.36-U*.08,.19*S,.12*S,hair,6,flat=.6); s.limb(h-F*.15-R*.36-U*.08,h-F*.1-R*.7+U*.02,.12*S,.02*S,hair,6,flat=.6)
    return J,g
def axe(s,grip,d,L=1.25,blade=1,col=(1.15,1.2,1.3),side=None):
    d=norm(np.asarray(d,float)); g=np.asarray(grip,float); a=g-d*L*.35; b=g+d*L*.65
    s.limb(a,b,.03,.035,(.75,.45,.25),5); side=norm(np.cross(d,v(0,0,1))) if side is None else side
    c=b-d*.12; k=blade; e=norm(np.cross(d,side))*.045
    for sg,m in((1,1),(-1,.45)):
        p=[c+side*sg*.03+d*.09,c+side*sg*.03-d*.09,c+side*sg*.36*k*m-d*.27*k*m,c+side*sg*.44*k*m,c+side*sg*.36*k*m+d*.27*k*m]
        for w in(e,-e):
            s.tri([p[0]+w,p[1]+w,p[2]],col); s.tri([p[0]+w,p[2],p[4]],col); s.tri([p[2],p[3],p[4]],(1.7,1.75,1.8))
    s.limb(c-d*.12,c+d*.12,.07,.07,(1.2,.9,.4),6)
FACES=dict(caz=t_face(SK,(.5,.75,.4),(.75,.32,.15)),mum=t_face((1.4,1.05,.82),(.5,.75,.4),(.7,.3,.15),'open'),sev=t_face((1.5,1.2,1.02),(.4,.6,1.3),(.3,.25,.35),'flat'),zen=t_face((1.15,.8,.58),(.4,.3,.25),(1.4,1.4,1.4),'smile',glasses=True),bri=t_face((1.28,.9,.66),(.4,.8,.5),(.25,.18,.15),'smile'),any=t_face((1.36,1.02,.82),(.4,.35,.3),(.5,.35,.25),'smile',cheek=False),any2=t_face((1.15,.78,.55),(.3,.25,.2),(.25,.2,.18),'smile',cheek=False))
FONT=None
def font():
    global FONT
    if FONT is None:
        FONT=ImageFont.load_default_imagefont() if hasattr(ImageFont,'load_default_imagefont') else ImageFont.load_default()
    return FONT
def text(d,xy,t,c=(248,248,240),sh=(16,16,40)):
    d.text((xy[0]+1,xy[1]+1),t,font=font(),fill=sh); d.text(xy,t,font=font(),fill=c)
def window(im,box,a=(24,40,104),b=(12,16,56)):
    x0,y0,x1,y1=box; ov=im.copy(); d=ImageDraw.Draw(ov)
    for y in range(y0,y1): 
        k=(y-y0)/(y1-y0); d.line([x0,y,x1,y],fill=tuple(int(a[i]*(1-k)+b[i]*k) for i in range(3)))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle([x0,y0,x1,y1],6,fill=215)
    im.paste(ov,(0,0),m); d=ImageDraw.Draw(im); d.rounded_rectangle([x0,y0,x1,y1],6,outline=(232,216,168)); d.rounded_rectangle([x0+1,y0+1,x1-1,y1-1],5,outline=(120,100,72))
def save(im,n): im.save(n+'_1x.png'); im.resize((960,720),Image.NEAREST).save(n+'.png')
def portrait(kind,size=46,bg=((90,120,170),(40,50,90)),**kw):
    s=Scene((.14,1.46,1.5),(0,1.39,0),fov=30,sun=(.5,.6,.8)); s.sky([(0,[c/255 for c in bg[0]]),(H,[c/255 for c in bg[1]])]); person(s,(0,0,0),.12,**kw)
    im=s.out().crop((40,0,280,240)).resize((size,size),Image.LANCZOS); return im
CAZ=dict(top=(1.2,.42,.28),leg=(.62,.52,.42),hair=(.95,.4,.2),facet=FACES['caz'],hairstyle='wild',sleeve=SK)
SEV=dict(top=(.32,.45,1.05),leg=(1.0,.97,.9),hair=(.4,.32,.42),facet=FACES['sev'],hairstyle='braid',skin=(1.5,1.2,1.02),coat=.38)
ZEN=dict(top=(1.25,.9,.25),leg=(.5,.4,.35),hair=(1.5,1.5,1.55),facet=FACES['zen'],hairstyle='bun',skin=(1.15,.8,.58),coat=.6)
BRI=dict(top=(.25,.65,.4),leg=(.42,.34,.3),hair=(.34,.2,.17),facet=FACES['bri'],hairstyle='bob',skin=(1.28,.9,.66))
MUM=dict(top=(1.0,.75,.5),leg=(.7,.5,.4),hair=(1.05,.4,.18),facet=FACES['mum'],hairstyle='wind',skin=(1.4,1.05,.82))
