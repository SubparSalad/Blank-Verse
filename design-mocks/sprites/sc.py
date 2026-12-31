import sys, ps1
K=3; ps1.W,ps1.H=320*K,240*K
exec(open('scenes_lowpoly.py').read().split('\nfor n in sys.argv')[0].replace('from ps1 import *','from ps1 import *\nimport sp'))
from sp import *
from PIL import ImageFilter, ImageFont
w,h=320,240
TX['cob']=1-(1-TX['cobble'])*.30; TX['cob']/=TX['cob'].mean()
def sky(s,st): s.sky([(a*K,c) for a,c in st])
def paint(s,seed=1,sat=1.12,soft=5):
    """hand-painted finish: flatten into dabs, vary the hue in big washes, bring down to 320x240"""
    a=np.clip(s.img,0,1); im=Image.fromarray((a*255).astype('uint8'))
    im=im.filter(ImageFilter.MedianFilter(soft)); m=im.filter(ImageFilter.ModeFilter(5)); im=Image.blend(im,m,.55)
    r=np.random.default_rng(seed)
    def wash(n,amp): 
        q=Image.fromarray((r.random((n*3//4,n,3))*255).astype('uint8')).resize((W,H),Image.BICUBIC); return 1+(np.asarray(q)/255.-.5)*amp
    a=np.asarray(im)/255.*wash(9,.08)*wash(46,.06)
    # broken brush strokes, slanted
    st=r.random((H//3,W//14)); st=np.asarray(Image.fromarray((st*255).astype('uint8')).resize((W,H),Image.BILINEAR))/255.
    a=a*(1+(st[...,None]-.5)*.11)
    g=a.mean(2,keepdims=True); a=np.clip(g+(a-g)*sat,0,1)
    return Image.fromarray((a*255).astype('uint8')).resize((w,h),Image.LANCZOS)
def pal(im,n=250): return im.convert('RGB').quantize(n,kmeans=2,dither=Image.Dither.NONE).convert('RGB')
def P2(s,p):
    q=s.proj(v(*p)); return q[0]/K,q[1]/K
def stick(im,sp_,xy,c,flip=False):
    """paste sprite so that its own origin lands on xy"""
    ox=c.w-c.ox if flip else c.ox; sp_=sp_.transpose(Image.FLIP_LEFT_RIGHT) if flip else sp_
    im.paste(sp_,(int(round(xy[0]-ox)),int(round(xy[1]-c.oy))),sp_)
def shade(im,xy,rx,ry,a=.4,col=(30,34,44)):
    ov=Image.new('L',(w*4,h*4),0); ImageDraw.Draw(ov).ellipse([(xy[0]-rx)*4,(xy[1]-ry)*4,(xy[0]+rx)*4,(xy[1]+ry)*4],fill=int(255*a)); im.paste(Image.new('RGB',(w,h),col),(0,0),ov.resize((w,h),Image.LANCZOS))
INK=(62,42,48); CREAM=(246,234,206); AMBERP=(250,204,120)
def tx(d,xy,t,c=INK): d.text(xy,t,font=font(),fill=c)
def tw(t): return int(ImageDraw.Draw(Image.new('L',(4,4))).textlength(t,font=font()))
def paper(im,box,seed=1,col=CREAM,stave=True,tab=None,tabc=(200,70,50),sh=2,tail=None,side=None):
    """a slip torn from a songbook"""
    x0,y0,x1,y1=box; r=np.random.default_rng(seed); m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m)
    L=[(x0+int(r.integers(0,3)),y) for y in range(y1,y0-1,-3)]; R=[(x1-int(r.integers(0,3)),y) for y in range(y0,y1+1,3)]
    top=[(x,y0+int(r.random()<.2)) for x in range(x0+2,x1-2,5)]; bot=[(x,y1-int(r.random()<.25)) for x in range(x1-2,x0+2,-5)]
    d.polygon(L+top+R+bot,fill=255)
    if tail: d.polygon([(tail[0]-4,y1-1),(tail[0]+4,y1-1),tail[1:]],fill=255)
    if side: X=x0 if side[0]<x0 else x1; d.polygon([(X+(2 if X==x0 else -2),side[1]+1),(X+(2 if X==x0 else -2),side[1]+9),side],fill=255)
    A=np.asarray(m)>0; a=np.array(im); S_=np.roll(np.roll(A,sh,0),sh,1); a[S_&~A]=(a[S_&~A]*.5).astype('uint8')
    a[A]=col; a[A&~np.roll(A,1,0)]=np.clip(np.array(col)+8,0,255); edge=A&~(np.roll(A,-1,0)&np.roll(A,-1,1)); a[edge]=(np.array(col)*.72).astype('uint8')
    if stave:
        for i in range(5):
            y=y0+(y1-y0)//2-10+i*5; 
            if y0+2<y<y1-2: q=A[y]&True; a[y][q]=(a[y][q]*.93).astype('uint8')
    im.paste(Image.fromarray(a)); d=ImageDraw.Draw(im)
    if tab: 
        t,x=tab; l=tw(t); d.polygon([(x,y0-10),(x+l+12,y0-10),(x+l+15,y0+2),(x-2,y0+2)],fill=tabc); d.line([x,y0-10,x+l+12,y0-10],fill=tuple(min(255,int(c*1.3)) for c in tabc)); d.text((x+6,y0-9),t,font=font(),fill=(255,248,226))
    return d
def star(im,x,y,r=26,boat=0):
    a=np.array(im).astype(float); Y,X=np.mgrid[0:h,0:w]; D=np.hypot(X-x,Y-y); k=np.clip(1-D/r,0,1)**2.0; a=a+k[...,None]*np.array([150,112,50]); k2=np.clip(1-D/(r*.33),0,1)**1.3; a=a+k2[...,None]*np.array([140,130,90]); im.paste(Image.fromarray(np.clip(a,0,255).astype('uint8')))
    d=ImageDraw.Draw(im); x,y=int(x),int(y)
    if not boat: d.rectangle([x-1,y-1,x+1,y+1],fill=(255,253,236)); return
    if boat==1:
        hull=(112,66,56)
        d.polygon([(x-6,y+3),(x+7,y+3),(x+4,y+7),(x-4,y+7)],fill=hull); d.line([x-7,y+2,x-5,y+3],fill=hull); d.line([x,y-10,x,y+3],fill=hull); d.polygon([(x+1,y-9),(x+7,y+1),(x+1,y+1)],fill=(236,170,110)); d.rectangle([x+2,y-3,x+4,y-2],fill=(196,110,84)); d.rectangle([x-4,y-1,x-2,y+2],fill=(255,255,244)); d.line([x-4,y+5,x+4,y+5],fill=(150,92,66))
def pottle(k=1):
    c=Cv(40,40,20,34,k); B=(226,160,70)
    for a,b in((-4,-7),(0,1),(4,7)): c.cap([(a,9),(b,0)],[1.2,1.0],(196,128,56),hl=0)
    c.poly([(-7,8),(7,8),(8.5,18),(-8.5,18)],B,False,sh=1.6); c.cap([(-9,18.5),(9,18.5)],[1.2,1.2],(240,190,100),sh=.5); c.poly([(-8,20),(8,20),(4,24),(-4,24)],(206,140,62),True); c.ell((0,25.5),1.6,1.6,(250,210,120),sh=0); c.cap([(8,14),(12,17)],[1.3,1.0],B,hl=0); c.ell((3,13.5),1.6,1.8,(90,220,230),sh=0,hl=.4)
    return c
SIT=dict(hip=(0,6),neck=(1,20.5),head=(3,32.5),lk=(10,8),lf=(13,-5),rk=(9,6.5),rf=(9.5,-7),le=(8,14),lh=(14,18),re=(-7,13),rh=(-8,5))
def figure(name,J,wp=None,W_=130,H_=120,k=1,colors=24,tint=None,**kw):
    c=Cv(W_,H_,W_//2,H_-26,k); fig(c,CH[name],J,weapon=(lambda:wp(c)) if wp else None,**kw); return c.out(colors,tint),c
AM=(1.35*255*.97,.93*255*.97,.40*255)
def opening():
    s=Scene((-1.75,2.7,6.3),(.8,2.12,0),fov=49,sun=(.6,.45,-.5),sunc=(.75,.55,.4),amb=(.5,.47,.55),fog=(.93,.76,.62),f0=16,f1=60)
    sky(s,[(0,(.27,.36,.56)),(60,(.6,.6,.72)),(96,(.95,.74,.62)),(118,(1,.88,.66)),(130,(.8,.7,.62)),(240,(.5,.45,.45))])
    # painted clouds
    r=np.random.default_rng(2); Y,X=np.mgrid[0:H,0:W]
    for x,y,rx in((60,34,60),(120,52,70),(210,26,80),(290,58,70),(20,72,50),(180,80,60)):
        for _ in range(9):
            cx,cy=(x+r.normal(0,rx*.4))*K,(y+r.normal(0,3))*K; a=r.uniform(8,20)*K; b=r.uniform(2,5)*K; m=((X-cx)/a)**2+((Y-cy)/b)**2; k=np.clip(1.15-m,0,1)[...,None]*.42; s.img=s.img*(1-k)+v(1,.8,.68)*k
    sea(s,-.35,-8,-56,(.55,.62,.72),(.98,.8,.62)); ground(s,'plain',(.95,.79,.6),-24,28,-9,10,2,(1,1),lambda a,b:-.15+.12*math.sin(a*.8)+.1*math.cos(b))
    for x,z,hh in((-15,-17,6.5),(20,-24,6.5),(-3.5,-34,6.5),(33,-34,9)): far_wreck(s,x,z,hh,(.78,.68,.56))
    s.box((-1.7,.75,1.3),(2.6,1.6,1.7),(1.0,.84,.58),'plate',rot=.15,rep=(2,1),div=3,taper=.9); s.limb((-3,1.3,.6),(-3.6,3.1,.1),.16,.1,(.85,.72,.5),7,'plate')
    s.tint=v(*AMB); keep=(s.amb,s.sunc); s.amb=v(.62,.62,.62); s.sunc=v(.7,.7,.7)
    s.box((3.5,1.0,-1.6),(3.4,2.3,2.0),(.86,.82,.7),'plate',rot=-.25,rep=(3,2),div=4,taper=.85); s.box((2.3,2.35,-1.0),(1.9,.5,1.5),(1,.95,.8),'plate',rot=-.25,rep=(1,.5),div=2)
    for i in range(4):
        x=3.2+i*.62; s.limb((x,2.0,-2.6),(x+.2,3.6,-2.3),.1,.07,(.9,.85,.7),7,'plate'); s.limb((x+.2,3.6,-2.3),(x+.1,4.1,-1.5),.07,.04,(.9,.85,.7),7,'plate')
    s.limb((4.6,1.2,-.6),(5.6,.9,.4),.42,.34,(.86,.82,.7),9,'plate',rep=(4,1)); s.limb((5.6,.9,.4),(6.0,-.2,1.0),.3,.42,(.86,.82,.7),9,'plate',rep=(4,1)); s.ball((3.4,1.3,-.55),.5,(.95,.9,.75),14,9); s.ball((3.4,1.3,-.35),.38,(.35,.33,.3),14,9)
    s.tint=None; s.amb,s.sunc=keep
    im=paint(s)
    star(im,150,97,30,0)
    # amber light: one soft-edged shape
    q=P2(s,(3.2,1.3,-1.5)); a=np.array(im).astype(float); Y,X=np.mgrid[0:h,0:w]; D=((X-q[0]-4)/92)**2+((Y-q[1]+8)/92)**2; ins=np.clip((1-D)*9,0,1)*.9; rim=np.exp(-((D-1)/.035)**2)
    a=a*(1-ins[...,None]*.30)+ins[...,None]*np.array([255,176,62])*.30+rim[...,None]*np.array([70,48,14]); im=Image.fromarray(np.clip(a,0,255).astype('uint8')); im=pal(im)
    # mother
    J=dict(hip=(-1,18),neck=(4,32),head=(8,43),lk=(5,10),lf=(9,0),rk=(-4,10),rf=(-7,0),le=(16,29),lh=(20.5,36),re=(-6,26),rh=(-12,21)); m,c=figure('mum',J,k=.92,tint=AM,mood='open',front='mid')
    p=P2(s,(2.0,2.6,-.75)); stick(im,m,(p[0]+3,p[1]+3),c,flip=True)
    r=np.random.default_rng(3); d=ImageDraw.Draw(im); 
    for _ in range(30):
        x,y=p[0]-30+r.normal(0,13),p[1]-34+r.normal(0,11); d.point([(x,y)],fill=(255,244,190)); 
        if r.random()<.45: d.point([(x+1,y),(x,y+1)],fill=(255,206,110))
    # caz and pottle
    p=P2(s,(-1.35,1.55,1.75)); m,c=figure('caz',SIT,mood='ok',sleeves='bare',front='mid',wp=lambda c:c.ell((15.5,20),3.2,2.2,(232,180,104),rot=.4)); stick(im,m,(p[0],p[1]+4),c)
    c=pottle(.8); stick(im,c.out(),(p[0]+34,p[1]+3),c)
    for x,y in((30,44),(44,38),(58,49)): [im.putpixel((x+i,y+abs(i-2)*-1+2),(70,72,92)) for i in range(5)]
    d=paper(im,(74,188,312,230),tab=('Caz',84),tabc=(200,64,46))
    c=Cv(74,84,34,44); CHc=CH['caz']; c.poly([(-32,-42),(-27,-23),(-9,-15),(11,-15),(26,-23),(31,-42)],SKIN['caz'],True,sh=3,hl=1.2); c.poly([(-15,-42),(-14,-19),(-6,-21),(1,-27),(9,-21),(16,-19),(18,-42)],CHc['top'],False,sh=2,hl=1); c.cap([(0,-24),(1,-10)],[6,6],CHc['skin'],hl=0,sh=2); head(c,(0,2),20.5,CHc,mood='ok',big=True); q=c.out(32); im.paste(q,(2,158),q)
    d=ImageDraw.Draw(im); tx(d,(86,198),'Good morning, Mum.'); d.ellipse([297,219,304,224],fill=(222,160,70),outline=(110,70,36)); d.rectangle([300,217,301,219],fill=(110,70,36)); fin(im,'opening')
def fin(im,n):
    a=np.asarray(im).astype(int)>>3; im=Image.fromarray(((a<<3)|(a>>2)).astype('uint8')); im.save(n+'_1x.png'); im.resize((960,720),Image.NEAREST).save(n+'.png'); print(n)
exec(open('sc2.py').read()) if __import__('os').path.exists('sc2.py') else None
for n in sys.argv[1:]: globals()[n]()
