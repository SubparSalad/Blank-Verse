from ps1 import *
import sys
def ground(s,tex,col,x0,x1,z0,z1,step,rep,hf=None,vcf=None):
    x=x0
    while x<x1:
        z=z0
        while z<z1:
            P=[(x,z),(x+step,z),(x+step,z+step),(x,z+step)]; h=hf or (lambda a,b:0)
            s.quad(*[(a,h(a,b),b) for a,b in P],col,tex,rep,1,vc=None if vcf is None else [vcf(a,b) for a,b in P])
            z+=step
        x+=step
def hulk(s,x,z,L,Hh,rot,col,ribs=6,bow=True,**k):
    """dead walker torso: ribs + plates"""
    c,sn=math.cos(rot),math.sin(rot); g=lambda a,y,b:v(x+a*c+b*sn,y,z-a*sn+b*c)
    for i in range(ribs):
        a=-L/2+L*i/(ribs-1)
        for sd in(-1,1):
            pts=[g(a,-.2,sd*Hh*.25),g(a,Hh*.45,sd*Hh*.55),g(a,Hh*.95,sd*Hh*.42)]
            s.limb(pts[0],pts[1],.17,.15,col,5,'plate',**k); s.limb(pts[1],pts[2],.15,.1,col,5,'plate',**k)
    for i in range(ribs-1):
        a0,a1=-L/2+L*i/(ribs-1),-L/2+L*(i+1)/(ribs-1)
        for sd in(-1,1):
            if (i*7+sd)%5!=0 : s.quad(g(a0,-.1,sd*Hh*.27),g(a1,-.1,sd*Hh*.27),g(a1,Hh*.45,sd*Hh*.56),g(a0,Hh*.45,sd*Hh*.56),col,'plate',(1,1),2,**k)
            if (i*3+sd)%4==0: s.quad(g(a0,Hh*.45,sd*Hh*.56),g(a1,Hh*.45,sd*Hh*.56),g(a1,Hh*.95,sd*Hh*.42),g(a0,Hh*.95,sd*Hh*.42),col,'plate',(1,1),2,**k)
    s.limb(g(-L/2,Hh*.1,0),g(L/2,Hh*.1,0),.2,.2,col,5,'plate',**k)
    return g
def lantern(s,p,r,a=.9):
    s.glow(p,r*7,(.55,.42,.2),a*.7); s.glow(p,r*2.6,(.8,.7,.4),a); s.glow(p,r,(1,1,.9),1)
def far_wreck(s,x,z,h,col,k=1):
    s.box((x,h*.5,z),(h*.5*k,h,h*.4),col,'plate',rot=.4,taper=.6,tilt=.12,rep=(2,2)); s.box((x+h*.1,h*1.05,z),(h*.34,h*.3,h*.3),col,'plate',rot=.7,tilt=.2)
    s.limb((x+h*.25,h*.8,z),(x+h*.9,h*.25,z+.5),h*.08,h*.06,col,5,'plate'); s.limb((x+h*.9,h*.25,z+.5),(x+h*1.1,-.2,z+.3),h*.06,h*.05,col,5,'plate')
def sea(s,y,z0,z1,c0,c1):
    ground(s,'sand',(1,1,1),-60,60,z1,z0,6,(2,2),lambda a,b:y+.12*math.sin(a*.7+b*.9),lambda a,b:np.array(c0)+(np.array(c1)-np.array(c0))*np.clip((b-z0)/(z1-z0),0,1))
def dawn(s): s.sky([(0,(.26,.33,.5)),(70,(.55,.55,.66)),(105,(.9,.72,.6)),(122,(1,.85,.62)),(130,(.8,.7,.62)),(H,(.5,.45,.45))])
AMB=(1.35,.92,.38)
def opening():
    s=Scene((-1.75,2.7,6.3),(.8,2.12,0),fov=49,sun=(.6,.45,-.5),sunc=(.75,.55,.4),amb=(.5,.47,.55),fog=(.93,.76,.62),f0=16,f1=60)
    dawn(s); lantern(s,(1.5,16.5,-46),1.0)
    sea(s,-.35,-8,-56,(.55,.62,.72),(.95,.78,.62))
    ground(s,'sand',(.92,.78,.6),-24,28,-9,10,2,(1,1),lambda a,b:-.15+.12*math.sin(a*.8)+.1*math.cos(b))
    for x,z,h in((-15,-17,6.5),(20,-24,6.5),(-3.5,-34,6.5),(33,-34,9)): far_wreck(s,x,z,h,(.75,.66,.52))
    # caz's wreck
    s.box((-1.7,.75,1.3),(2.6,1.6,1.7),(.95,.82,.58),'plate',rot=.15,rep=(2,1),div=3,taper=.9); s.limb((-3,1.3,.6),(-3.6,3.1,.1),.16,.1,(.8,.7,.5),5,'plate')
    J,g=person(s,(-1.25,1.38,1.2),1.75,**CAZ,pose=dict(hip=(0,.22,-.1),neck=(0,.68,-.06),hd=(0,.84,0),lk=(-.13,.2,.38),rk=(.13,.2,.38),lf=(-.14,-.3,.4),rf=(.14,-.26,.44),lh=(-.3,.17,.0),le=(-.36,.42,-.12),rh=(.16,.42,.3),re=(.33,.38,.05)))
    s.box(J['rh']+v(.02,.05,0),(.16,.1,.1),(1.3,.95,.55))
    # Pottle
    p=v(-.62,1.5,2.0)
    for a in(.5,2.6,4.7): s.limb(p+v(math.cos(a)*.13,.3,math.sin(a)*.13),p+v(math.cos(a)*.24,0,math.sin(a)*.24),.035,.03,(1.2,.9,.4),4)
    s.limb(p+v(0,.26,0),p+v(0,.5,0),.17,.21,(1.25,.92,.4),7); s.limb(p+v(0,.5,0),p+v(0,.55,0),.23,.12,(.9,.66,.3),7); s.ball(p+v(0,.6,0),.045,(1.4,1.1,.6),5,4); s.limb(p+v(.15,.4,.08),p+v(.3,.52,.15),.04,.03,(1.25,.92,.4),4)
    # amber hulk
    s.tint=v(*AMB); keep=(s.amb,s.sunc); s.amb=v(.62,.62,.62); s.sunc=v(.7,.7,.7)
    c=v(3.7,0,-1.6)
    s.box((3.5,1.0,-1.6),(3.4,2.3,2.0),(.86,.82,.7),'plate',rot=-.25,rep=(3,2),div=4,taper=.85); s.box((2.3,2.35,-1.0),(1.9,.5,1.5),(1,.95,.8),'plate',rot=-.25,rep=(1,.5),div=2)
    for i in range(4):
        x=3.2+i*.62; s.limb((x,2.0,-2.6),(x+.2,3.6,-2.3),.1,.07,(.9,.85,.7),5,'plate'); s.limb((x+.2,3.6,-2.3),(x+.1,4.1,-1.5),.07,.04,(.9,.85,.7),5,'plate')
    M=dict(MUM); J,g=person(s,(2.0,2.6,-.75),-.72,**M,scale=1.22,pose=dict(neck=(0,1.22,.12),hd=(0,1.37,.2),rh=(.16,1.36,.44),re=(.38,1.12,.2),lh=(-.5,1.08,-.28),le=(-.36,1.05,-.12),lf=(-.12,0,.25),lk=(-.1,.4,.22),rf=(.13,0,-.22),rk=(.14,.4,-.02)))
    s.limb((4.6,1.2,-.6),(5.6,.9,.4),.42,.34,(.86,.82,.7),7,'plate',rep=(4,1)); s.limb((5.6,.9,.4),(6.0,-.2,1.0),.3,.42,(.86,.82,.7),7,'plate',rep=(4,1)); s.ball((3.4,1.3,-.55),.5,(.95,.9,.75),8,5); s.ball((3.4,1.3,-.35),.38,(.35,.33,.3),8,5)
    s.tint=None; s.amb,s.sunc=keep
    # amber dome
    zc=v(3.2,1.6,-1.5)
    for i in range(12):
        for j in range(5):
            q=lambda a,b:zc+v(math.cos(a)*math.cos(b)*3.0,math.sin(b)*3.4-1.6,math.sin(a)*math.cos(b)*2.6)
            a0,a1=2*math.pi*i/12,2*math.pi*(i+1)/12; b0,b1=j*math.pi/10,(j+1)*math.pi/10
            s.quad(q(a0,b0),q(a1,b0),q(a1,b1),q(a0,b1),(.5,.31,.08),lit=False,add=True,alpha=.13+.05*((i+j)%2))
    r=np.random.default_rng(3)
    for _ in range(34):
        o=v(r.normal(0,.75),r.normal(.1,.65),r.normal(0,.4)); s.glow(v(1.75,3.5,-.45)+o,.045+r.random()*.03,(1,.75,.3),1)
    for x,y in((30,40),(44,34),(58,45)):
        for k in range(5): s.img[y-(k%3==0)*0+abs(k-2)*-1+2,x+k]=(.25,.25,.32)
    im=s.out(); window(im,(8,176,312,232)); im.paste(portrait('caz',46,((150,110,90),(60,40,60)),**CAZ),(14,181)); d=ImageDraw.Draw(im); d.rectangle([13,180,60,227],outline=(232,216,168))
    text(d,(68,182),'CAZ',(255,208,112)); text(d,(68,196),'Good morning, Mum.'); d.polygon([(300,223),(306,223),(303,227)],fill=(248,240,200)); print('opening',s.n); save(im,'opening')
def title():
    s=Scene((0,3.1,8.5),(0,3.7,0),fov=46,sun=(.2,.35,-.8),sunc=(.5,.38,.35),amb=(.3,.32,.45),fog=(.62,.5,.55),f0=14,f1=70)
    s.sky([(0,(.07,.1,.24)),(80,(.22,.26,.45)),(135,(.62,.46,.52)),(158,(.98,.7,.5)),(166,(.6,.5,.52)),(H,(.2,.2,.3))])
    r=np.random.default_rng(5)
    for _ in range(46): s.img[r.integers(0,90),r.integers(0,W)]=v(.7,.75,.9)*(.6+r.random()*.6)
    lantern(s,(13,8.6,-50),.75)
    sea(s,-.4,-6,-60,(.22,.27,.4),(.9,.66,.5)); ground(s,'sand',(.62,.55,.55),-24,24,-7,8,2,(1,1),lambda a,b:-.2+.1*math.sin(a))
    dk=(.42,.36,.38)
    for x,z,h in((-19,-20,10),(-9,-30,8),(17,-22,11),(27,-32,14),(-30,-34,15)): far_wreck(s,x,z,h,dk)
    hulk(s,5.0,-2.5,6,3.6,.25,(.5,.42,.42)); 
    s.box((-1.4,1.0,1.6),(4.4,2.2,2.2),(.62,.52,.48),'plate',rot=.12,rep=(3,1.5),div=4,taper=.9); s.box((.35,2.2,1.3),(1.2,.45,1.5),(.62,.52,.48),'plate',rot=.12,div=2); s.limb((-3.2,1.8,1.2),(-4.2,4.0,.4),.2,.1,(.55,.46,.44),5,'plate')
    J,g=person(s,(-.75,1.78,2.0),math.pi-.25,**CAZ,pose=dict(hip=(0,.4,-.1),neck=(0,.86,-.1),hd=(0,1.02,-.06),lk=(-.13,.4,.4),rk=(.13,.4,.4),lf=(-.14,-.1,.4),rf=(.14,-.1,.4),lh=(-.36,.36,-.25),le=(-.36,.6,-.2),rh=(.36,.36,-.25),re=(.36,.6,-.2)))
    axe(s,(.22,2.72,2.05),(.12,1,-.15),L=1.1,side=norm(v(1,0,0)))
    im=s.out()
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',37)
    lay=Image.new('L',(W*4,H*4),0); F4=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',150); dl=ImageDraw.Draw(lay)
    def put(tx,y,sp):
        w=sum(dl.textlength(c,font=F4) for c in tx)+sp*(len(tx)-1); x=(W*4-w)/2; X0=x
        for c in tx: dl.text((x,y),c,font=F4,fill=255); x+=dl.textlength(c,font=F4)+sp
        return X0
    bx=put('BLANK',70,34); put('VERSE',222,34)
    # hollow B: keep only its outline
    from PIL import ImageFilter
    bb=(int(bx)-6,70,int(bx+dl.textlength('B',font=F4))+6,232); b=lay.crop(bb); er=b.filter(ImageFilter.MinFilter(9)); b.paste(0,(0,0),er); lay.paste(b,bb[:2])
    m=lay.resize((W,H),Image.LANCZOS); a=np.asarray(im).astype(float); mk=np.asarray(m)/255.
    sh=np.roll(np.roll(mk,2,0),2,1); a=a*(1-sh[...,None]*.7)
    g=np.zeros((H,W,3)); ys=np.arange(H); 
    for c in range(3): g[:,:,c]=np.interp(ys,[20,52,58,94],[[255,246,214][c],[232,190,112][c],[255,240,204][c],[222,164,92][c]])[:,None]
    a=a*(1-mk[...,None])+g*mk[...,None]; Y,X=np.mgrid[0:H,0:W]; a=np.clip(a+BAY[Y%4,X%4][...,None],0,255).astype(int)>>3; im=Image.fromarray(((a<<3)|(a>>2)).astype('uint8'))
    d=ImageDraw.Draw(im); w=d.textlength('PRESS START',font=font()); text(d,((W-w)//2,206),'PRESS START',(255,236,190)); print('title',s.n); save(im,'title')
def underfoot():
    s=Scene((-7.5,3.3,14.5),(1.2,4.3,0),fov=56,sun=(-.7,.55,.6),sunc=(.56,.5,.38),amb=(.4,.43,.52),fog=(.74,.8,.84),f0=20,f1=62)
    s.sky([(0,(.45,.62,.78)),(90,(.7,.8,.86)),(150,(.86,.86,.8)),(H,(.8,.8,.75))]); lantern(s,(40,17,-60),1.2,.8)
    ground(s,'cobble2',(1.0,.93,.8),-26,26,-24,14,2,(1,1),vcf=lambda a,b:v(1,1,1)*(.52 if abs(a-1)<6.2 and -7.5<b<5.5 else 1.0))
    hc=[(1.25,1.1,.9),(1.15,.95,.8),(1.2,1.15,1.0),(1.05,.9,.85)]
    r=np.random.default_rng(11)
    for i,(x,z,ro) in enumerate(((-14,-9,.4),(-9,-14,.25),(-3,-17,0),(4,-17.5,0),(10,-15,-.25),(15,-10,-.5),(-17,-3,.9),(17,-3,-.9))):
        h=3.6+r.random()*1.8; s.box((x,h/2,z),(4.4,h,3.6),hc[i%4],'plain',rot=ro,div=2); c,sn=math.cos(ro),math.sin(ro); g=lambda a,y,b:(x+a*c+b*sn,y,z-a*sn+b*c); rc=(1.1,.5,.38) if i%2 else (.55,.6,.72)
        s.quad(g(-2.5,h,2.1),g(2.5,h,2.1),g(2.2,h+1.7,0),g(-2.2,h+1.7,0),rc,'plank',(3,1),3); s.tri([g(2.2,h,1.8),g(2.2,h,-1.8),g(2.2,h+1.7,0)],hc[i%4]); s.tri([g(-2.2,h,1.8),g(-2.2,h,-1.8),g(-2.2,h+1.7,0)],hc[i%4])
        for a in(-1.3,1.3): s.quad(g(a-.4,h*.72,1.84),g(a+.4,h*.72,1.84),g(a+.4,h*.45,1.84),g(a-.4,h*.45,1.84),(.35,.4,.5) if i%3 else (1.6,1.2,.5),lit=False)
        s.quad(g(-.45,1.7,1.84),g(.45,1.7,1.84),g(.45,0,1.84),g(-.45,0,1.84),(.55,.36,.25),'plank')
    # the foot: sole, instep, toes, shin
    BR=(1.15,.88,.5); EN=(1.02,1.0,.92); y=5.0
    s.box((1,y+.5,-1.5),(10.4,1.0,10.5),BR,'plate',rep=(4,1),div=5); s.box((1,y+2.0,-2.6),(8.6,2.2,7.6),EN,'plate',rep=(3,1),div=4,taper=.72)
    for i in range(4): 
        x=-2.9+i*2.6; s.box((x,y+.75,4.6),(2.2,1.7,3.0),EN,'plate',rep=(1,1),div=3,taper=.82); s.box((x,y+.3,6.2),(1.5,.6,.5),BR,'plate')
    s.limb((1,y+3,-3.2),(1.5,y+5.4,-3.6),2.3,2.0,BR,8,'plate',rep=(6,2)); s.ball((1.4,y+4.6,-3.4),2.5,EN,10,6); s.limb((1.5,y+5.4,-3.6),(4.5,y+24,-7),2.1,3.4,EN,9,'plate',rep=(6,8))
    for q in(-1,1): s.limb((1.4+q*2.4,y+4.2,-2.6),(4+q*2.8,y+22,-5),.35,.4,BR,5,'plate',rep=(3,8))
    # laundry + lamps
    def line(a,b,n,cloth=True):
        a,b=v(*a),v(*b); pr=None
        for i in range(n+1):
            t=i/n; p=a*(1-t)+b*t-v(0,1.0*4*t*(1-t)*.45,0)
            if pr is not None: s.limb(pr,p,.025,.025,(.4,.35,.3),3,cap=False)
            if cloth and 0<i<n:
                dx=norm(b-a)*.36; c=[(1.5,1.45,1.35),(.7,.85,1.2),(1.3,.6,.5),(1.4,1.2,.6)][i%4]; hh=.95 if i%3 else .65
                s.quad(p-dx,p+dx,p+dx*.95-v(0,hh,-.06),p-dx*1.02-v(0,hh,.06),c,'plain')
            elif 0<i<n: s.box(p-v(0,.2,0),(.22,.3,.22),(1.9,1.4,.6),lit=False); s.glow(p-v(0,.2,0),.9,(.4,.28,.1),.6)
            pr=p
    line((-4.0,5.2,5.6),(-12.4,4.4,-7),7); line((6.2,5.2,5.4),(14,4.6,-7.5),7); line((-3.6,4.9,5.3),(6,4.9,5.3),6,False)
    # swing from the toe
    for q in(-.3,.3): s.limb((2.3+q,5.2,5.9),(2.3+q,1.0,6.8),.03,.03,(.5,.38,.25),3)
    s.box((2.3,.98,6.8),(.8,.06,.3),(.8,.55,.35))
    person(s,(2.3,.98-.14,6.75),-.5,(1.3,.8,.35),(.5,.5,.7),(.4,.25,.15),FACES['any'],dict(hip=(0,.22,-.05),neck=(0,.68,-.12),hd=(0,.86,-.14),lk=(-.13,.24,.38),rk=(.13,.24,.38),lf=(-.13,-.02,.62),rf=(.13,-.02,.62),lh=(-.38,.8,.05),le=(-.36,.55,-.05),rh=(.38,.8,.05),re=(.36,.55,-.05)),scale=.78,hairstyle='bob')
    def stall(x,z,ro,c):
        cc,sn=math.cos(ro),math.sin(ro); g=lambda a,yy,b:(x+a*cc+b*sn,yy,z-a*sn+b*cc)
        s.box((x,.5,z),(2.6,1.0,1.1),(.95,.68,.45),'plank',rot=ro,rep=(2,1),div=2)
        for a in(-1.25,1.25):
            for b in(-.8,.8): s.limb(g(a,0,b),g(a,2.2 if b>0 else 2.7,b),.05,.05,(.7,.5,.32),4)
        s.quad(g(-1.45,2.15,1.15),g(1.45,2.15,1.15),g(1.45,2.8,-.95),g(-1.45,2.8,-.95),c,'stripe',(1.5,1),3)
        rr=np.random.default_rng(int(abs(x*10)))
        for i in range(9): s.ball(g(-1.05+i*.26,1.1,.1+.25*(i%2)),.14,[(1.5,.9,.3),(1.2,.35,.28),(.6,1.0,.4),(1.3,1.1,.8)][rr.integers(4)],5,4)
    stall(-4.6,1.2,.45,(1,1,1)); stall(5.6,1.8,-.4,(.72,.95,1.1)); stall(.6,-2.4,.05,(1.1,1.02,.7)); stall(-8.6,4.2,.8,(.8,1.1,.8))
    ps=[(-5.6,-.4,.5,(.9,.75,.5),(.5,.45,.4),(1.1,1.1,1.1),'any','bun'),(6.4,.2,-.4,(.6,.8,.6),(.5,.4,.35),(.3,.22,.18),'any2','short'),(3.9,4.6,2.6,(.9,.5,.6),(.5,.45,.5),(.6,.38,.2),'any','bob'),(-1.6,1.8,1.4,(.75,.75,.95),(.45,.4,.4),(.4,.3,.25),'any2','short'),(8.6,5.6,-2.2,(1.1,.9,.55),(.5,.42,.36),(.8,.6,.35),'any','short')]
    for x,z,f,t,l,h,fc,hs in ps: person(s,(x,0,z),f,t,l,h,FACES[fc],hairstyle=hs,coat=.5 if hs in('bun','bob') else None)
    J,g=person(s,(-3.5,0,8.3),2.75,**CAZ,pose=dict(hd=(0,1.41,-.05),rh=(.24,1.02,.2),re=(.4,.92,-.02),lh=(-.3,.95,.36),le=(-.36,.95,.05))); axe(s,J['rh'],(-.25,1,.5),L=1.2,side=norm(v(-.8,.1,-.4)))
    person(s,(-2.2,0,7.7),2.9,**SEV)
    im=s.out(); d=ImageDraw.Draw(im); window(im,(8,8,100,28)); text(d,(18,13),'UNDERFOOT',(255,232,176)); print('underfoot',s.n); save(im,'underfoot')
def battle():
    s=Scene((0,2.7,8.2),(0,.92,0),fov=46,sun=(-.5,.7,.6),sunc=(.62,.55,.42),amb=(.42,.45,.52),fog=(.78,.82,.82),f0=14,f1=50)
    s.sky([(0,(.42,.6,.78)),(70,(.72,.82,.88)),(115,(.92,.88,.78)),(H,(.7,.75,.65))]); lantern(s,(9,10.0,-45),1.0,.8)
    for i,(x,h) in enumerate(((-26,7),(-15,9),(-5,6),(6,8),(17,10),(28,7))): 
        for a in(-1,1): s.tri([(x,h,-32),(x+a*9,-1,-28),(x,-1,-26)],(.55,.68,.6))
    ground(s,'grass2',(.72,.86,.48),-18,18,-20,6,1.6,(1,1),lambda a,b:0 if b>-4 else .35*math.sin(a*.6)+.02*abs(b+4)*2,lambda a,b:(1.18,1.05,.88) if abs(b-.3)<1.3 else (1,1,1))
    for x,z,h in((-7,-7,2.6),(-4.4,-10,3),(7.5,-8,2.8),(3,-12,3.4),(10.5,-10,3)):
        s.limb((x,0,z),(x,h*.5,z),.16,.12,(.6,.42,.3),5); s.limb((x,h*.35,z),(x,h*.8,z),1.0,.75,(.5,.75,.4),6,'grass'); s.limb((x,h*.75,z),(x,h*1.3,z),.8,.03,(.55,.82,.42),6,'grass')
    far_wreck(s,-9.5,-15,4.2,(.8,.75,.62))
    def shadow(x,z,r,a=.35):
        for i in range(8):
            A,B=2*math.pi*i/8,2*math.pi*(i+1)/8; s.tri([(x,.02,z),(x+math.cos(A)*r,.02,z+math.sin(A)*r*.6),(x+math.cos(B)*r,.02,z+math.sin(B)*r*.6)],(.12,.16,.12),lit=False,alpha=a)
    for x,z,r in((-.75,.6,.5),(-2.25,1.0,.45),(-3.3,-.2,.5),(-2.9,1.9,.45),(1.35,.2,1.0),(3.5,.5,.6)): shadow(x,z,r)
    # held ogre-machine mid swing: Lamp sentry with a club
    s.tint=v(1.45,1.0,.42); a0,su=s.amb,s.sunc; s.amb=v(.36,.36,.36); s.sunc=v(.72,.72,.72); x=1.45; z=.2
    BR=(1.1,1.0,.8)
    for q in(-1,1):
        s.limb((x+q*.38,1.0,z),(x+q*.52-.1,.5,z+.15),.17,.15,BR,6,'plate'); s.limb((x+q*.52-.1,.5,z+.15),(x+q*.5,.08,z),.14,.2,BR,6,'plate'); s.box((x+q*.5-.1,.08,z+.05),(.5,.16,.42),BR,'plate')
    s.limb((x,.9,z),(x-.08,1.5,z),.42,.68,BR,8,'plate',rep=(4,1)); s.limb((x-.08,1.5,z),(x-.1,2.0,z),.68,.36,BR,8,'plate',rep=(4,1)); s.ball((x-.35,2.1,z+.12),.27,(1.2,1.15,1.0),7,5); s.ball((x-.56,2.12,z+.26),.09,(1.9,1.8,1.2),5,4,lit=False)
    s.limb((x+.5,1.75,z),(x+.75,2.4,z+.1),.17,.15,BR,6,'plate'); s.limb((x+.75,2.4,z+.1),(x+.15,2.85,z+.25),.14,.13,BR,6,'plate'); s.limb((x-.6,1.7,z+.1),(x-.8,1.15,z+.35),.16,.13,BR,6,'plate'); s.limb((x-.8,1.15,z+.35),(x-1.0,.85,z+.5),.13,.15,BR,6,'plate')
    s.limb((x+.3,2.75,z+.22),(x-.85,3.15,z+.4),.07,.1,(.9,.7,.5),6); s.limb((x-.55,3.05,z+.36),(x-1.25,3.28,z+.45),.2,.27,BR,6,'plate')
    s.tint=None; s.amb,s.sunc=a0,su
    # skip-crab
    c=v(3.25,.42,.7); s.ball(c,.5,(1.1,.5,.38),10,5,sy=.5)
    for q in(-1,1):
        for k in(-.25,0,.25): s.limb(c+v(k+q*.3,0,.1),c+v(k*1.3+q*.62,.22,.25),.055,.045,(.95,.42,.32),4); s.limb(c+v(k*1.3+q*.62,.22,.25),c+v(k*1.6+q*.85,-.42,.4),.045,.02,(.95,.42,.32),4)
        s.limb(c+v(q*.25,.05,.35),c+v(q*.5,.2,.6),.07,.08,(1.1,.5,.38),5); s.ball(c+v(q*.46,.42,.66),.19,(1.3,.6,.42),6,4,sy=1.2); s.limb(c+v(q*.12,.15,.3),c+v(q*.14,.42,.34),.03,.03,(1.0,.5,.4),4); s.ball(c+v(q*.14,.46,.36),.07,(1.7,1.7,1.6),5,4)
    # heroes
    J,g=person(s,(-.62,0,.6),1.45,**CAZ,pose=dict(neck=(0,1.18,.14),hd=(0,1.34,.2),lf=(-.13,0,.5),lk=(-.13,.42,.36),rf=(.13,.04,-.44),rk=(.13,.4,-.06),rh=(.1,1.12,.62),re=(.3,1.08,.36),lh=(-.04,.98,.55),le=(-.3,.98,.3)))
    axe(s,J['rh'],(.75,.55,.15),L=1.35,side=norm(v(.55,-.75,0)))
    for i in range(7):
        A=lambda t,R:v(-.45+math.cos(t)*R,1.05+math.sin(t)*R,.9); t0,t1=2.35-i*.28,2.35-(i+1)*.28; s.quad(A(t0,1.45),A(t1,1.45),A(t1,1.05),A(t0,1.05),(1,.92,.7),lit=False,add=True,alpha=.08+.07*i)
    J,g=person(s,(-2.2,0,1.0),1.35,**SEV,pose=dict(rh=(.2,.95,.45),re=(.36,.95,.1),lh=(-.1,1.02,.7),le=(-.32,1.02,.32),lf=(-.13,0,.34),lk=(-.13,.4,.28),rf=(.13,0,-.3),rk=(.13,.4,0)))
    a,b=J['rh'],J['lh']; d=norm(b-a); s.limb(a-d*.7,b+d*1.0,.03,.03,(.8,.55,.35),5); s.limb(b+d*1.0,b+d*1.42,.08,.005,(1.5,1.6,1.8),4); s.limb(b+d*.94,b+d*1.02,.07,.07,(1.3,.95,.4),5)
    J,g=person(s,(-3.45,0,-.2),1.2,**ZEN,pose=dict(rh=(.34,1.3,.3),re=(.4,1.0,.15),lh=(-.25,1.1,.4),le=(-.36,.92,.12))); s.limb(J['rh']-v(0,1.3,0),J['rh']+v(0,.55,0),.035,.035,(.7,.5,.35),5); s.ball(J['rh']+v(0,.62,0),.11,(.8,1.3,1.4),6,4,lit=False); s.glow(J['rh']+v(0,.62,0),.7,(.25,.5,.6),.9)
    J,g=person(s,(-3.0,0,1.75),1.5,**BRI,pose=dict(neck=(0,1.16,.12),hd=(0,1.32,.18),rh=(.22,.9,.45),re=(.38,.92,.1),lh=(-.3,1.0,.42),le=(-.38,.92,.1),lf=(-.15,0,.32),lk=(-.15,.38,.3),rf=(.15,0,-.3),rk=(.15,.38,.05)))
    for h in('lh','rh'): s.limb(J[h],J[h]+v(.36,.08,0),.035,.005,(1.5,1.6,1.7),4)
    im=s.out(); d=ImageDraw.Draw(im)
    # finish outline on ground
    pts=[s.proj(v(-.05+math.cos(a)*1.05,.03,.85+math.sin(a)*.75))[:2] for a in np.linspace(0,2*math.pi,17)]
    for i in range(16):
        if i%2==0 or 1: d.line([pts[i],pts[i+1]],fill=(255,255,255),width=2)
    # ring + kept
    q=s.proj(v(1.45,2.0,.6)); cx,cy=q[0]+38,q[1]-22; 
    d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=(40,24,16),outline=(90,60,30)); d.arc([cx-12,cy-12,cx+12,cy+12],-90,150,fill=(255,200,80),width=3); text(d,(cx-(6 if True else 3),cy-6),'11',(255,244,208),(60,30,0))
    for (px,py,n) in((1.0,1.9,'64'),(1.7,1.55,'58'),(1.25,1.25,'71'),(1.95,1.1,'33')):
        q=s.proj(v(px,py,.95)); [d.text((q[0]-6+a,q[1]-5+b),n,font=font(),fill=(70,20,10)) for a in(-1,0,1) for b in(-1,0,1)]; d.text((q[0]-6,q[1]-5),n,font=font(),fill=(255,255,255))
    window(im,(4,4,120,20),(60,36,24),(32,18,14)); text(d,(10,6),'LAMP SENTRY  HELD',(255,216,120))
    text(d,(262,8),'R1',(255,216,120)); text(d,(278,8),'Let Go')
    names=[('Caz',CAZ,612,640,78),('Severine',SEV,540,588,45),('Zenobia',ZEN,402,455,90),('Briska',BRI,318,498,22)]
    for i,(n,k,hp,mx,ve) in enumerate(names):
        x=3+i*79; window(im,(x,190,x+77,237)); im.paste(portrait(n,28,**k),(x+4,206)); d=ImageDraw.Draw(im); d.rectangle([x+3,205,x+32,234],outline=(232,216,168)); text(d,(x+5,193),n,(255,232,176))
        text(d,(x+36,204),str(hp),(248,248,240) if hp>mx*.7 else (255,220,130))
        d.rectangle([x+36,218,x+72,221],fill=(30,20,30)); d.rectangle([x+36,218,x+36+int(36*hp/mx),221],fill=(96,208,96)); d.line([x+36,218,x+36+int(36*hp/mx),218],fill=(170,244,150))
        d.rectangle([x+36,226,x+72,229],fill=(30,20,30)); d.rectangle([x+36,226,x+36+int(36*ve/100),229],fill=(88,152,240)); d.line([x+36,226,x+36+int(36*ve/100),226],fill=(170,210,255))
        if ve>=25: d.ellipse([x+66,206,x+72,212],fill=(255,190,60),outline=(120,70,20))
    window(im,(4,173,164,188),(40,60,60),(20,34,40)); text(d,(10,175),'GALLIARD: One more, lad!',(248,244,224)); print('battle',s.n); save(im,'battle')
for n in sys.argv[1:] or ['opening','title','underfoot','battle']: globals()[n]()
