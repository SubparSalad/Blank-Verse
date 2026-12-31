"""Puts the pieces together as 320x240 game screens. Room and sprites keep separate palettes, as the console did."""
import sys; sys.path.insert(0,'scratch/w/src')
from post import *; from sprites import split,tosprite; import ui
from scipy import ndimage as nd
from PIL import ImageDraw
P='scratch/w/'; Q=lambda a:np.round(np.clip(a,0,255)/255*31)/31*255
sheets={}
def fig(f,i):
    if f not in sheets: sheets[f]=split(Image.open(f'{P}gen/{f}.png'))
    return sheets[f][i]
spr=lambda n:Image.open(f'{P}spr/{n}.png')
def put(a,s,x,y,tint=(1,1,1),dep=None,z=None,flip=False,soft=6,sh=.55,shw=None,alpha=1.0,lift=0):
    """feet centred at x,y; soft ground shadow first, then the figure, hidden behind anything nearer in the room"""
    if flip: s=s.transpose(0)
    H,W=a.shape[:2]; g=np.asarray(s).astype(float); h,w=g.shape[:2]
    yy,xx=np.mgrid[0:H,0:W]; rx=shw or w*.42; ry=max(2.2,rx*.27)
    e=((xx-x-rx*.18)/rx)**2+((yy-y+.5)/ry)**2; k=np.where(e<.55,1,np.where(e<1,.55,0))*(1-sh)
    vis=np.ones((H,W),bool) if dep is None else dep>z-.45
    a[:]=a*(1-(k*vis)[...,None]*np.array([.95,.95,.8]))
    x0=int(round(x-w/2)); y0=int(y-h+1-lift)
    ys=slice(max(0,y0),min(H,y0+h)); xs=slice(max(0,x0),min(W,x0+w)); gg=g[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0]
    m=(gg[...,3]>0)&vis[ys,xs]; b=a[ys,xs]; ol=nd.binary_dilation(m)&~m&vis[ys,xs]; b[ol]*=.45; b[m]=Q(gg[...,:3]*np.array(tint))[m]*alpha+b[m]*(1-alpha)
def save(a,n):
    a=np.clip(a,0,255).astype('uint8') if isinstance(a,np.ndarray) else np.asarray(a); Image.fromarray(a).save(f'{P}out/{n}_1x.png'); big(a,4).save(f'{P}out/{n}_4x.png')
import os; os.makedirs(P+'out',exist_ok=True)
def add(a,m,c): a[:]=np.minimum(255,a+m[...,None]*np.array(c))
def town(dialogue=False):
    a=np.asarray(Image.open(P+'uf_1x.png').convert('RGB')).astype(float); lum=nd.gaussian_filter(a.mean(-1),7)
    dep=np.asarray(Image.open(P+'uf_depth.png')).astype(float)/65535*40
    dep=dep[::dep.shape[0]//240,::dep.shape[1]//320][:240,:320]
    ref=dep[212,160]
    q=np.clip((np.arange(240)-140)/25,0,1)[:,None,None]*.5; soft=np.stack([nd.gaussian_filter(a[...,i],1.3) for i in range(3)],-1); a=a*(1-q)+soft*q; a=palette(np.clip((a/255)**.80*.98+.012,0,1),256,0).astype(float)
    who=[('town',4,.098,262,198,0),('town',3,.098,137,184,0),('town',0,.098,205,184,0),('town',1,.098,38,190,0),('town',5,.098,232,226,0),('town',2,.100,108,212,0),('cazf',0,.086,160,212,0),('sevb',2,.104,192,207,0)]
    if dialogue: who=[('town',4,.098,262,186,0),('town',3,.098,130,172,0),('town',0,.098,216,180,0),('town',1,.098,38,190,0),('cazf',3,.088,166,186,0),('sevb',2,.104,193,183,0)]
    for f,i,sc,x,y,fl in sorted(who,key=lambda t:t[4]):
        z=dep[y,x]; k=np.clip((ref/z),.62,1.12); t=tosprite(fig(f,i),sc*k,28,75,.5)
        L=np.clip(.55+lum[min(239,y),x]/180,.88,1.16); tint=(L*1.03,L,L*.97)
        put(a,t,x,y,tint,dep,z,bool(fl))
    if not dialogue: return a
    a*=np.array([.80,.78,.82]); im=Image.fromarray(Q(a).astype('uint8'))
    im=ui.paper(im,60,191,312,234,seed=4); ui.staff(im,84,304,218,3,(214,192,152))
    ink=(66,38,34); red=(150,46,38)
    b=np.asarray(im).astype(float).copy(); p=spr('cp3'); g=np.asarray(p).astype(float); h,w=g.shape[:2]; y0=234-h; x0=6
    m=g[...,3]>0; big_m=np.zeros((240,320),bool); big_m[y0:y0+h,x0:x0+w]=m; o=nd.binary_dilation(big_m,iterations=2); s=np.roll(o,(2,3),(0,1)); b[s&~o]*=.45; b[o]=(246,234,204); b[big_m]=g[...,:3][m]
    im=Image.fromarray(b.astype('uint8')); ui.text(im,86,195,'Caz',red); ui.text(im,86,207,'I looked up.',ink)
    t="Lad. Don't look up."; n=ui.width(t); im=ui.paper(im,172,117,172+n+16,133,(230,172,88),seed=9); ui.text(im,180,121,t,(82,40,20))
    ImageDraw.Draw(im).polygon([(178,133),(188,133),(174,141)],fill=(222,160,78),outline=(104,66,44)); ImageDraw.Draw(im).line([(179,133),(187,133)],fill=(222,160,78))
    return np.asarray(im).astype(float)
def face(f,box,n=26,k=40):
    im=Image.open(f'{P}gen/{f}.png').convert('RGBA').crop(box); bg=Image.new('RGBA',im.size,(236,220,186,255)); bg.alpha_composite(im)
    t=bg.convert('RGB').point([min(255,int(i*1.06+8)) for i in range(256)]*3).resize((n,n),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.7,90,1)); return t.quantize(k,dither=0).convert('RGB')
def arc(a,cx,cy,r0,r1,t0,t1,c,off=(0,0),pw=1.0):
    yy,xx=np.mgrid[0:240,0:320]; r=np.hypot(xx-cx,yy-cy); th=np.degrees(np.arctan2(yy-cy,xx-cx)); u=((th-t0)%360)/((t1-t0)%360)
    inn=np.hypot(xx-cx-off[0],yy-cy-off[1]); m=(u>=0)&(u<=1)&(r<r1)&(inn>r0); f=np.clip((r-r0)/(r1-r0),0,1)*np.clip(u,0,1)**pw
    add(a,np.where(m,np.round(f*4)/4,0),c)
def star(a,x,y,n,L,c,seed=0):
    r=np.random.default_rng(seed); im=Image.new('L',(320,240)); d=ImageDraw.Draw(im)
    for i in range(n):
        t=i/n*6.283+r.uniform(-.15,.15); l=L*r.uniform(.45,1)*(1 if i%2 else .55); w=.10 if i%2 else .16
        d.polygon([(x+l*np.cos(t),y+l*np.sin(t)),(x+l*.28*np.cos(t+w*2.2),y+l*.28*np.sin(t+w*2.2)),(x+l*.28*np.cos(t-w*2.2),y+l*.28*np.sin(t-w*2.2))],fill=255)
    m=np.asarray(im).astype(float)/255; add(a,nd.gaussian_filter(m,2.5)*.6,c); add(a,m,(255,236,170))
    yy,xx=np.mgrid[0:240,0:320]; q=np.hypot(xx-x,yy-y)<L*.26; a[q]=(255,255,238)
def bigtext(im,x,y,t,cols,out):
    w=ui.width(t)+4+len(t); s=Image.new('RGB',(w,12),(1,2,3)); ui.text(s,2,2,t,cols,outline=out); s=s.resize((w*2,24),0); k=np.asarray(s); b=np.asarray(im).copy(); m=~(k==(1,2,3)).all(-1)
    b[y:y+24,x:x+w*2][m]=k[m]; return Image.fromarray(b)
def battle():
    s=load(P+'st_hi.png'); s=grade(s,1.10,1.12,1.02,(.02,.01,.05),(1.03,1.0,.97)); a=palette(shrink(s),256,.018).astype(float)
    hz=(np.clip((186-np.arange(240))/14,0,1)*.20)[:,None,None]; a=Q(a*(1-hz)+np.array((226,200,206))*hz)
    put(a,spr('cr1'),238,197,(1.04,1.0,.96),sh=.45,shw=66)
    put(a,spr('sb2'),62,186,(1.04,1.0,.98),sh=.45,shw=34)
    arc(a,142,160,30,52,-120,42,(255,196,92),(-9,2),1.3); arc(a,142,160,44,53,-95,42,(120,110,90),(-3,1),1.5)
    put(a,spr('cb2'),128,203,(1.06,1.02,.98),sh=.42,shw=32)
    star(a,176,176,14,27,(230,120,40),5)
    r=np.random.default_rng(8)
    for i in range(34):
        t=r.uniform(-2.6,.5); l=r.uniform(16,54); x=int(176+l*np.cos(t)); y=int(176+l*np.sin(t)*.8)
        if 2<x<316 and 2<y<200: a[y:y+1+(i%3==0),x:x+1+(i%2)]=((255,240,180),(255,190,80),(214,96,40))[i%3]
    yy,xx=np.mgrid[0:240,0:320]
    for x,y,q in((150,202,7),(160,205,5),(104,205,6),(95,204,4),(170,203,5)):
        m=((xx-x)/(q*1.7))**2+((yy-y)/q)**2<1; a[m]=a[m]*.45+np.array((226,204,182))*.55
    im=Image.fromarray(Q(a).astype('uint8'))
    im=bigtext(im,186,122,'148',[(255,255,232),(255,244,190),(255,214,110),(248,160,58)],(96,24,20))
    ui.text(im,206,78,'32',[(255,255,240),(236,236,220)],outline=(50,40,70))
    # who is being fought, small and out of the way
    n=ui.width('The Crane'); im=ui.paper(im,316-n-14,5,316,20,(232,216,180),seed=12); ui.text(im,316-n-7,8,'The Crane',(66,38,34))
    # one ribbon of music paper across the bottom
    im=ui.paper(im,-4,206,324,238,seed=21); ui.staff(im,0,319,215,4,(212,190,152)); d=ImageDraw.Draw(im); ink=(66,38,34); red=(150,46,38)
    for x,fc,nm,hp,mx,v in((6,face('cazp',(185,215,475,505)),'Caz',212,260,3.4),(168,face('sev',(355,45,480,170)),'Severine',188,231,2.0)):
        d.rectangle((x-1,208,x+26,235),fill=(104,66,44)); im.paste(fc,(x,209)); ui.text(im,x+32,209,nm,red); 
        ui.text(im,x+32,219,str(hp),ink); w0=ui.width(str(hp)); d.rectangle((x+34+w0,221,x+34+w0+28,224),fill=(104,66,44)); d.rectangle((x+35+w0,222,x+35+w0+int(26*hp/mx),223),fill=(196,74,44)); d.line((x+35+w0,222,x+35+w0+int(26*hp/mx),222),fill=(240,140,84))
        for i in range(4): ui.note(im,x+100+i*9,214,min(1,max(0,v-i)))
    return np.asarray(im).astype(float)
if __name__=='__main__':
    save(town(),'town'); save(town(True),'talk'); save(battle(),'battle')
