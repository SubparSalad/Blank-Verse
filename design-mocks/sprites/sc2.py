def cobble(s): 
    ground(s,'cob',(1.0,.9,.74),-26,26,-24,14,2,(1,1),vcf=lambda a,b:v(.62,.62,.78) if abs(a-1)<6.4 and -7.5<b<5.5 else v(1,1,1))
def tree(s,x,z,hh,col=(.42,.62,.34),seed=0):
    r=np.random.default_rng(seed+int(abs(x*10))); s.limb((x,0,z),(x+.1,hh*.6,z),.17,.1,(.52,.36,.28),7)
    for i in range(46):
        t=r.uniform(0,2*math.pi); q=math.sqrt(r.random()); yy=hh*(.78+.27*q*math.sin(t)); lit=.72+.62*((yy/hh-.5)/.55); s.ball((x+hh*.30*q*math.cos(t),yy,z+r.normal(0,hh*.06)+q*.1),hh*r.uniform(.07,.115),np.array(col)*lit*r.uniform(.92,1.1),9,6)
def underfoot():
    s=Scene((-7.5,3.3,14.5),(1.2,4.3,0),fov=56,sun=(-.7,.55,.6),sunc=(.66,.58,.42),amb=(.42,.44,.54),fog=(.78,.84,.88),f0=20,f1=62)
    sky(s,[(0,(.38,.6,.82)),(90,(.68,.82,.9)),(150,(.94,.9,.8)),(240,(.8,.8,.75))]); cobble(s)
    r=np.random.default_rng(4); Y,X=np.mgrid[0:H,0:W]
    for x,y,rx in((36,60,60),(270,44,60),(300,70,40)):
        for _ in range(12):
            cx,cy=(x+r.normal(0,rx*.35))*K,(y+r.normal(0,5))*K; a=r.uniform(9,18)*K; b=a*.55; m=((X-cx)/a)**2+((Y-cy)/b)**2; k=(np.clip(1.15-m,0,1)*(s.z==0))[...,None]*.6; s.img=s.img*(1-k)+v(1,.98,.93)*k
    hc=[(1.3,1.12,.86),(1.2,.95,.76),(1.22,1.16,1.0),(1.1,.92,.86)]
    r=np.random.default_rng(11)
    for i,(x,z,ro) in enumerate(((-14,-9,.4),(-9,-14,.25),(-3,-17,0),(4,-17.5,0),(10,-15,-.25),(15,-10,-.5),(-17,-3,.9),(17,-3,-.9))):
        hh=3.6+r.random()*1.8; s.box((x,hh/2,z),(4.4,hh,3.6),hc[i%4],'plain',rot=ro,div=2); c,sn=math.cos(ro),math.sin(ro); g=lambda a,y,b:(x+a*c+b*sn,y,z-a*sn+b*c); rc=(1.15,.5,.36) if i%2 else (.45,.58,.76)
        s.quad(g(-2.6,hh-.1,2.2),g(2.6,hh-.1,2.2),g(2.3,hh+1.8,0),g(-2.3,hh+1.8,0),rc,'plank',(3,1),3); s.tri([g(2.2,hh,1.8),g(2.2,hh,-1.8),g(2.2,hh+1.7,0)],hc[i%4]); s.tri([g(-2.2,hh,1.8),g(-2.2,hh,-1.8),g(-2.2,hh+1.7,0)],hc[i%4])
        for a in(-2.1,0,2.1): s.quad(g(a-.09,hh,1.83),g(a+.09,hh,1.83),g(a+.09,0,1.83),g(a-.09,0,1.83),(.5,.34,.26))
        for a in(-1.15,1.15):
            s.quad(g(a-.5,hh*.76,1.84),g(a+.5,hh*.76,1.84),g(a+.5,hh*.44,1.84),g(a-.5,hh*.44,1.84),(.95,.85,.7)); s.quad(g(a-.38,hh*.73,1.88),g(a+.38,hh*.73,1.88),g(a+.38,hh*.47,1.88),g(a-.38,hh*.47,1.88),(.3,.38,.5) if i%3 else (1.2,.9,.42),lit=False); s.box(g(a,hh*.42,2.0),(1.1,.22,.3),(.4,.62,.3),rot=ro)
        s.quad(g(-.45,1.7,1.86),g(.45,1.7,1.86),g(.45,0,1.86),g(-.45,0,1.86),(.55,.36,.25),'plank')
    BR=(1.15,.84,.42); EN=(1.02,1.0,.93); y=5.0
    s.box((1,y+.5,-1.5),(10.4,1.0,10.5),BR,'plate',rep=(3,1),div=5); s.box((1,y+2.0,-2.6),(8.6,2.2,7.6),EN,'plain',div=4,taper=.72)
    for i in range(4):
        x=-2.9+i*2.6; s.box((x,y+.75,4.6),(2.3,1.7,3.0),EN,'plain',div=3,taper=.8); s.box((x,y+.3,6.2),(1.6,.6,.5),BR,'plain'); s.ball((x,y+1.35,5.5),.28,BR,10,7)
    s.limb((1,y+3,-3.2),(1.5,y+5.4,-3.6),2.3,2.0,BR,14,'plate',rep=(4,2)); s.ball((1.4,y+4.6,-3.4),2.5,EN,18,12); s.limb((1.5,y+5.4,-3.6),(4.5,y+24,-7),2.1,3.4,EN,14,'plate',rep=(3,4))
    for q in(-1,1): s.limb((1.4+q*2.4,y+4.2,-2.6),(4+q*2.8,y+22,-5),.35,.4,BR,8,'plain')
    r=np.random.default_rng(8)
    for i in range(3):
        x0=-1.6+i*2.6
        for _ in range(16): s.ball((x0+r.normal(0,.28),y+1.35+r.uniform(-.25,.3),5.4+r.uniform(-.2,.5)),r.uniform(.13,.24),np.array((.42,.62,.3))*r.uniform(.8,1.25),8,6)
    for _ in range(14): x=1+r.uniform(-4.4,4.4); l=r.uniform(.6,1.6); s.limb((x,y+.9,6.3),(x+.1,y+.9-l,6.35),.07,.03,(.4,.6,.3),4)
    def line(a,b,n,cloth=True):
        a,b=v(*a),v(*b); pr=None
        for i in range(n+1):
            t=i/n; p=a*(1-t)+b*t-v(0,1.0*4*t*(1-t)*.45,0)
            if pr is not None: s.limb(pr,p,.03,.03,(.4,.32,.28),3,cap=False)
            if cloth and 0<i<n:
                dx=norm(b-a)*.38; c=[(1.4,1.36,1.26),(.5,.72,1.15),(1.25,.5,.4),(1.3,1.0,.4)][i%4]; hh=1.0 if i%3 else .7
                s.quad(p-dx,p+dx,p+dx*.95-v(0,hh,-.06),p-dx*1.02-v(0,hh*.94,.06),c,'plain')
            elif 0<i<n: s.box(p-v(0,.22,0),(.24,.34,.24),(1.9,1.4,.6),lit=False); s.glow(p-v(0,.2,0),1.1,(.42,.28,.1),.7)
            pr=p
    line((-4.0,5.2,5.6),(-12.4,4.4,-7),7); line((6.2,5.2,5.4),(14,4.6,-7.5),7); line((-3.6,4.9,5.3),(6,4.9,5.3),6,False)
    for q in(-.3,.3): s.limb((2.3+q,5.2,5.9),(2.3+q,1.0,6.8),.03,.03,(.5,.38,.25),3)
    def stall(x,z,ro,c):
        cc,sn=math.cos(ro),math.sin(ro); g=lambda a,yy,b:(x+a*cc+b*sn,yy,z-a*sn+b*cc)
        s.box((x,.5,z),(2.6,1.0,1.1),(.95,.66,.42),'plank',rot=ro,rep=(2,1),div=2); s.box((x,1.02,z),(2.75,.1,1.25),(1.1,.8,.52),rot=ro)
        for a in(-1.25,1.25):
            for b in(-.8,.8): s.limb(g(a,0,b),g(a,2.2 if b>0 else 2.7,b),.06,.06,(.62,.42,.28),5)
        s.quad(g(-1.45,2.15,1.15),g(1.45,2.15,1.15),g(1.45,2.8,-.95),g(-1.45,2.8,-.95),c,'stripe',(1.5,1),3); s.quad(g(-1.45,2.15,1.15),g(1.45,2.15,1.15),g(1.45,1.9,1.2),g(-1.45,1.9,1.2),np.array(c)*.9,'stripe',(1.5,.5),2)
        rr=np.random.default_rng(int(abs(x*10)))
        for i in range(12): s.ball(g(-1.15+i*.21,1.18,.05+.28*(i%2)),.16,[(1.5,.8,.22),(1.25,.3,.24),(.55,.95,.35),(1.3,1.1,.8)][rr.integers(4)],8,6)
    stall(-4.6,1.2,.45,(1,1,1)); stall(5.6,1.8,-.4,(.62,.95,1.25)); stall(.6,-2.4,.05,(1.15,1.05,.6)); stall(-8.9,4.4,.8,(.75,1.15,.7))
    im=pal(paint(s,3,1.16))
    # people, drawn in order of distance
    def at(name,x,z,J,k0=1.0,flip=False,over=None,**kw):
        ch=CH[name]; 
        if over: CH['_t']={**ch,**over}; name='_t'
        q=P2(s,(x,0,z)); up=P2(s,(x,1.72,z)); k=(q[1]-up[1])/60*k0; shade(im,(q[0],q[1]-.5),11*k,3.4*k,.42); m,c=figure(name,J,k=k,W_=150,**kw); stick(im,m,q,c,flip); return q,k
    ST=dict(hip=(0,19),neck=(1,34),head=(2,46),lk=(-3,11),lf=(-5,0),rk=(4,11),rf=(5,0),le=(8,27),lh=(13,29),re=(-6,26),rh=(-3,19)); BK=dict(hip=(0,19),neck=(0,34),head=(0,46),lk=(-3.5,10),lf=(-4,0),rk=(3.5,10),rf=(4,0),le=(-9,26),lh=(-9,18),re=(9,26),rh=(9,18))
    base=dict(style='short',coat=None,glasses=False,goggles=False,glove=None,rope=None,apron=None)
    at('mum',.4,-3.6,ST,over={**base,'hair':(90,70,60),'top':(110,120,170),'style':'cap','hat':(170,120,70)})
    at('zen',6.5,.6,ST,flip=True,over={**base,'hair':(70,52,46),'top':(110,150,110),'eye':(60,40,30)})
    at('zen',-5.3,-.3,ST,over={**base,'style':'bun','hair':(226,222,226),'top':(196,150,96),'apron':True,'skin':SKIN['any']})
    # child on the swing tied to the toe
    q=P2(s,(2.3,1.0,6.8)); k=.62; m,c=figure('mum',{**SIT,'lh':(8,26),'le':(9,19),'rh':(-3,27),'re':(-6,20)},k=k,over=None) if False else (None,None)
    CH['_k']={**CH['mum'],**base,'style':'bob','hair':(150,92,48),'top':(238,176,60)}; m,c=figure('_k',{**SIT,'lk':(9,10),'lf':(17,8),'rk':(9,9),'rf':(17,6),'lh':(9,25),'le':(9,18),'rh':(-6,25),'re':(-8,17)},k=k,mood='open'); ImageDraw.Draw(im).line([q[0]-8,q[1]+1,q[0]+8,q[1]+1],fill=(110,74,46),width=2); stick(im,m,(q[0]-2,q[1]+2),c)
    at('bri',4.6,4.4,BK,over={**base,'style':'bob','hair':(130,74,44),'top':(178,86,110),'coat':'long','trim':(240,220,180)},view='back')
    at('zen',8.9,5.8,ST,flip=True,over={**base,'style':'cap','hat':(96,120,150),'hair':(190,140,80),'top':(214,186,120),'skin':SKIN['any2']})
    # caz and severine, the size of a field figure
    (qs,ks)=at('sev',-1.7,6.3,k0=.93,J={**BK,'lf':(-3.5,1.5)},view='back')
    def wp(c): axe2(c,(-11,20),1.95,L=34)
    (qc,kc)=at('caz',-3.35,6.9,k0=.93,J={**BK,'rf':(4,1.5),'lh':(-10,22),'le':(-10,27)},view='back',sleeves='bare',front='far',wp=wp)
    # an Aside: the axe hums, small slips of paper
    d=ImageDraw.Draw(im); ax=(int(qc[0]-15*kc),int(qc[1]-46*kc))
    for r_ in(8,12): d.arc([ax[0]-r_,ax[1]-r_,ax[0]+r_,ax[1]+r_],150,250,fill=(255,214,120))
    t="Lad. Don't look up."; l=tw(t); x1=int(qc[0]-24*kc); y0=int(qc[1]-26*kc); d=paper(im,(x1-l-14,y0,x1,y0+15),5,AMBERP,False,side=(x1+7,y0+2)); tx(d,(x1-l-7,y0+3),t)
    t='I looked up.'; l=tw(t); x0=int(qs[0]+20*ks); y0=int(qs[1]-34*ks); d=paper(im,(x0,y0,x0+l+14,y0+15),6,CREAM,False,side=(x0-7,y0+3)); tx(d,(x0+8,y0+3),t)
    d=paper(im,(8,8,8+tw('Underfoot')+20,26),7,CREAM); tx(d,(18,13),'Underfoot'); fin(im,'underfoot')
def sentry(tint):
    c=Cv(190,170,95,150); B=(232,204,150); E=(214,170,96); c.ol=.9
    for q,far in((-1,1),(1,0)):
        f=.8 if far else 1; col=tuple(int(a*f) for a in B); cc=tuple(int(a*f) for a in E); x=14*q+(-2 if far else 2)
        c.cap([(x*.75,38),(x+3*q,20)],[7,6],cc,sh=2); c.cap([(x+3*q,20),(x+1*q,6)],[5.5,8],col,sh=2); c.poly([(x-13,0),(x+11,0),(x+10,7),(x-6,9),(x-13,5)],cc,True,sh=1.5); c.ell((x+3*q,20),4,4,(250,226,150),sh=1)
    c.cap([(17,80),(34,92)],[8,7],tuple(int(a*.8) for a in E),sh=2)
    # raised arm with club, behind the head
    c.cap([(20,82),(40,104)],[8,7],E,sh=2); c.cap([(40,104),(14,122)],[7,6.5],B,sh=2); c.ell((40,104),6,6,(250,226,150),sh=1.4)
    c.cap([(26,116),(-20,130)],[2.6,3.2],(172,124,82),sh=1); c.poly([(-10,118),(-46,126),(-52,140),(-44,150),(-8,140),(-3,130)],E,True,sh=3,hl=1.5)
    for a in(-14,-26,-38): c.cap([(a,119.5+(-a-14)*.24),(a+2,140+(-a-14)*.22)],[1.4,1.4],(150,106,58),sh=0,hl=0,ol=0)
    c.ell((13,121),6.5,6,B,sh=1.4)
    # barrel body
    c.poly([(-20,36),(-31,56),(-29,78),(-14,92),(14,92),(28,79),(30,56),(20,36),(0,31)],B,True,sh=5,hl=2)
    c.poly([(-31,60),(-31,53),(0,46),(30,53),(30,60),(0,53)],E,True,sh=1.5); c.ell((-6,70),11,11,E,sh=2); c.ell((-6,70),7.5,7.5,(255,240,176),sh=0,hl=2); c.cap([(-6,62.5),(-6,77.5)],[.9,.9],(150,106,58),sh=0,hl=0,ol=0); c.cap([(-13.5,70),(1.5,70)],[.9,.9],(150,106,58),sh=0,hl=0,ol=0)
    for x,y in((-24,79),(-10,87),(8,88),(22,78),(24,48),(12,40),(-12,40),(-24,50)): c.ell((x,y),1.4,1.4,(150,106,58),sh=0,hl=0,ol=0)
    c.poly([(-22,92),(-24,102),(-18,112),(-6,113),(2,106),(2,94),(-8,89)],B,True,sh=2.5); c.poly([(-25,100),(-20,112),(-10,118),(0,112),(3,102),(-10,106)],E,True,sh=1.5); c.ell((-17,99),3.4,3.8,(255,252,214),sh=0,hl=0); c.cap([(-9,117),(-7,124)],[1.6,1],E)
    c.cap([(-24,78),(-38,64),(-44,50)],[8,6.5,6],E,sh=2); c.ell((-38,64),5,5,(250,226,150),sh=1); c.ell((-45,47),7,6.5,B,sh=2)
    return c,c.out(24,tint)
def crab():
    c=Cv(110,70,55,62); A=(206,78,62)
    for q in(-1,1):
        for i,a in enumerate((8,15,22)): c.cap([(q*a,14),(q*(a+10),21-i*2),(q*(a+15),0)],[2.2,2,1],(168,56,52),sh=.8)
    c.poly([(-25,16),(-20,28),(0,33),(20,28),(25,16),(14,7),(-14,7)],A,True,sh=3,hl=1.6)
    for x,y in((-9,25),(2,27),(12,23)): c.ell((x,y),2.6,1.8,(236,130,96),sh=0,hl=0,ol=0)
    for q in(-1,1):
        c.cap([(q*20,18),(q*30,26)],[3.4,3.6],A); c.poly([(q*26,24),(q*28,38),(q*36,47),(q*35,38),(q*39,36),(q*43,44),(q*43,30),(q*34,23)],(224,96,70),True,sh=2); c.cap([(q*5,28),(q*6,38)],[1.3,1.3],A); c.ell((q*6,40),3.2,3.4,(250,250,240),sh=0,hl=0); c.dot(q*6-1.5,40,(40,24,34)); c.dot(q*6-1.5,39,(40,24,34)); c.dot(q*6-2.5,40,(40,24,34)); c.dot(q*6-2.5,39,(40,24,34))
    c.cap([(-5,13),(0,11.5),(5,13)],[.7]*3,(110,34,40),sh=0,hl=0,ol=0); return c,c.out()
def battle():
    s=Scene((0,2.7,8.2),(0,1.1,0),fov=46,sun=(-.5,.7,.6),sunc=(.66,.58,.42),amb=(.42,.46,.54),fog=(.8,.86,.88),f0=14,f1=50)
    sky(s,[(0,(.36,.6,.84)),(60,(.66,.82,.92)),(104,(.98,.92,.8)),(240,(.7,.75,.65))]); r=np.random.default_rng(6); Y,X=np.mgrid[0:H,0:W]
    for x,y,rx in((60,34,70),(180,22,60),(285,46,60),(130,60,50)):
        for _ in range(12):
            cx,cy=(x+r.normal(0,rx*.35))*K,(y+r.normal(0,4))*K; a=r.uniform(8,18)*K; b=a*.5; m=((X-cx)/a)**2+((Y-cy)/b)**2; k=np.clip(1.15-m,0,1)[...,None]*.6; s.img=s.img*(1-k)+v(1,.99,.95)*k
    for i,(x,hh) in enumerate(((-26,7),(-15,9),(-5,6),(6,8),(17,10),(28,7))):
        for a in(-1,1): s.tri([(x,hh,-32),(x+a*9,-1,-28),(x,-1,-26)],(.5,.62,.68) if a<0 else (.58,.7,.72))
    for x,z,rr in((-12,-24,6),(0,-26,7),(11,-24,6.5),(20,-22,6)): s.ball((x,-2.6,z),rr,(.55,.72,.44),18,12,sy=.7)
    ground(s,'plain',(.66,.8,.4),-18,18,-20,6,.8,(.4,.4),lambda a,b:0 if b>-4 else .35*math.sin(a*.6)+.02*abs(b+4)*2,lambda a,b:v(1.35,1.02,.98) if abs(b-.35+.25*math.sin(a))<1.35 else v(1,1,1)*(1+.1*math.sin(a*2.3+b*3)))
    for i,(x,z,hh) in enumerate(((-7,-7,3.6),(-4.0,-11,4),(7.8,-8,4.2),(3,-13,4.4),(11,-11,4.4),(-11,-10,4.6))): tree(s,x,z,hh,seed=i)
    far_wreck(s,-9.8,-16,4.6,(.86,.8,.66))
    r=np.random.default_rng(9)
    for _ in range(150):
        x,z=r.uniform(-7,7),r.uniform(-4,5); 
        if abs(z-.35)>1.5: 
            for q in(-.05,0,.05): s.limb((x+q,0,z),(x+q*2.4,r.uniform(.12,.26),z),.02,.006,np.array((.5,.72,.3))*r.uniform(.8,1.25),3)
    im=pal(paint(s,5,1.18))
    a=np.array(im); im=Image.fromarray(a); g=lambda x,z:P2(s,(x,0,z))
    c,m=sentry((1.42*255,1.0*255,.42*255)); q=g(1.55,.35); a=np.array(im).astype(float); Yy,Xx=np.mgrid[0:h,0:w]; kk=np.exp(-(((Xx-q[0]+4)/62)**2+((Yy-q[1]+64)/82)**2)**2)[...,None]; im=Image.fromarray(np.clip(a*(1-kk*.18)+kk*np.array([64,38,4]),0,255).astype('uint8'))
    shade(im,(q[0],q[1]),36,6); stick(im,m,q,c)
    d=ImageDraw.Draw(im); 
    CH1=dict(hip=(0,16),neck=(5,30),head=(9,42),lk=(9,11),lf=(14,0),rk=(-6,9),rf=(-13,0),le=(13,25),lh=(19,28),re=(2,22),rh=(9,23))
    qz=g(-3.75,-.55); shade(im,qz,14,4); 
    def staff(c): c.cap([(12,-1),(13,58)],[1.2,1.2],(142,92,58)); c.poly([(9,56),(8,63),(13,69),(18,63),(17,56)],(228,184,92),True,sh=.6); c.ell((13,62),3,3.4,(150,246,236),sh=0,hl=1)
    m,c=figure('zen',dict(hip=(0,19),neck=(1,34),head=(2,46),lk=(-3,11),lf=(-5,0),rk=(4,11),rf=(5,0),le=(8,28),lh=(13,33),re=(-8,27),rh=(-3,33)),wp=staff,front='mid',mood='ok'); a=np.array(im).astype(float); D=np.hypot(Xx-qz[0]-13,Yy-qz[1]+62); k2=np.clip(1-D/22,0,1)[...,None]**1.6; im=Image.fromarray(np.clip(a+k2*np.array([70,150,140]),0,255).astype('uint8')); stick(im,m,qz,c)
    qs=g(-2.05,.35); shade(im,qs,15,4)
    def spear(c): c.cap([(-14,22),(40,30)],[1.1,1.1],(150,96,60)); c.cap([(39,29.8),(42,30.3)],[2.2,2.2],(236,200,100),sh=.5); c.poly([(42,27),(56,32.4),(42,33.6)],(224,236,250),False,sh=.8)
    m,c=figure('sev',dict(hip=(0,17),neck=(3,32),head=(6,44),lk=(8,11),lf=(11,0),rk=(-5,10),rf=(-11,0),le=(12,25),lh=(18,27),re=(-4,23),rh=(1,24.5)),wp=spear,front='over',mood='fierce'); stick(im,m,qs,c)
    qb=g(-3.3,1.65); shade(im,qb,15,4)
    def dag(c):
        for x,y in((21,27),(7,20)): c.cap([(x-1,y-1),(x+3,y+.6)],[1.5,1.2],(228,184,92),sh=0); c.poly([(x+3,y-1.2),(x+14,y+3.5),(x+4,y+2.6)],(226,238,248),False,sh=.6)
    m,c=figure('bri',dict(hip=(0,15),neck=(6,29),head=(10,41),lk=(10,10),lf=(14,0),rk=(-6,9),rf=(-13,0),le=(14,24),lh=(20,26),re=(0,21),rh=(6,19)),wp=dag,front='over',mood='grin'); stick(im,m,qb,c)
    # white outline: where the club will land
    q0=g(-.35,.95); d=ImageDraw.Draw(im); n=30
    for i in range(n):
        if i%3<2: t0,t1=2*math.pi*i/n,2*math.pi*(i+1)/n; d.line([q0[0]+math.cos(t0)*34,q0[1]+math.sin(t0)*9,q0[0]+math.cos(t1)*34,q0[1]+math.sin(t1)*9],fill=(255,255,255),width=2)
    qc=g(-.45,.9); shade(im,qc,15,4)
    # slash arc
    a=np.array(im).astype(float); c0=(qc[0]+9,qc[1]-26); D=np.hypot(Xx-c0[0],(Yy-c0[1])*1.05); th=np.degrees(np.arctan2(-(Yy-c0[1]),Xx-c0[0])); f=np.clip((130-th)/150,0,1)*(th>-20)*(th<130); band=np.clip((D-(20+8*(1-f)))/2,0,1)*np.clip((36-D)/2,0,1)*f; im=Image.fromarray(np.clip(a+band[...,None]*np.array([215,205,150]),0,255).astype('uint8'))
    m,c=figure('caz',CH1,wp=lambda c:axe2(c,(14,25.5),-.05,L=36,flip=-1),front='mid',mood='fierce',sleeves='bare'); stick(im,m,qc,c)
    qk=g(3.3,.75); shade(im,qk,30,5); c,m=crab(); stick(im,m,qk,c)
    d=ImageDraw.Draw(im)
    for x,y,t in((-22,96,'64'),(10,74,'58'),(-14,56,'71'),(24,52,'33')):
        X0,Y0=q[0]+x,q[1]-y; [d.text((X0+a,Y0+b),t,font=font(),fill=(88,30,16)) for a in(-1,0,1) for b in(-1,0,1)]; d.text((X0,Y0),t,font=font(),fill=(255,255,240))
    cx,cy=int(q[0]+62),int(q[1]-104); d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=CREAM,outline=INK); d.arc([cx-11,cy-11,cx+11,cy+11],-90,150,fill=(222,120,40),width=3); tx(d,(cx-tw('11')//2,cy-5),'11')
    t='Lamp Sentry'; d=paper(im,(6,6,6+tw(t)+18,23),3,CREAM,False); tx(d,(15,10),t); t='R1  Let Go'; l=tw(t); d=paper(im,(w-l-24,6,w-6,23),4,AMBERP,False); tx(d,(w-l-15,10),t)
    # ribbon of music paper
    y0=196; d=paper(im,(-4,y0,w+3,h+6),12,CREAM,False,sh=0)
    for i in range(5): d.line([0,y0+13+i*6,w,y0+13+i*6],fill=(214,198,168))
    P=[('caz','fierce',612,640,78),('sev','flat',540,588,45),('zen','ok',402,455,90),('bri','sad',198,498,22)]; nm=dict(caz='Caz',sev='Severine',zen='Zenobia',bri='Briska')
    for i,(n_,mo,hp,mx,ve) in enumerate(P):
        x=4+i*79; c=Cv(40,40,20,20); head(c,(0,0),10.5,CH[n_],mood={'flat':'ok','sad':'ok'}.get(mo,mo)); mm=c.out(24); top=mm.crop((0,0,40,33)); im.paste(top,(x-6,y0-18),top)
    d=ImageDraw.Draw(im)
    for i,(n_,mo,hp,mx,ve) in enumerate(P):
        x=4+i*79; tx(d,(x+28,y0+3),nm[n_]); low=hp/mx<.5; ink=(190,44,40) if low else (62,42,48)
        d.text((x+3,y0+17),str(hp),font=font(),fill=ink); L=int(70*hp/mx); d.line([x+2,y0+29,x+72,y0+29],fill=(226,210,182),width=2); 
        for j in range(L): d.line([x+2+j,y0+29+(j%9==4),x+2+j,y0+30+(j%7==3)],fill=ink)
        for j in range(4): # Verve as four notes
            nx=x+36+j*10; ny=y0+22-(j%2)*3; full=ve>=25*(j+1); part=(not full) and ve>25*j; col=(40,92,176) if full else (150,170,204) if part else (206,190,160)
            d.ellipse([nx-2,ny-1,nx+2,ny+2],fill=col if full or part else CREAM,outline=col); d.line([nx+2,ny-7,nx+2,ny],fill=col); full and d.line([nx+2,ny-7,nx+4,ny-5],fill=col)
        if i: d.line([x-3,y0+4,x-3,h],fill=(206,190,160))
    t='One more, lad!'; l=tw(t); x0=76; y0=62; d=paper(im,(x0,y0,x0+l+16,y0+15),9,AMBERP,False,tail=(x0+l-4,x0+l+4,y0+30)); tx(d,(x0+8,y0+3),t); fin(im,'battle')
GL=dict(B=[[(0,0),(0,10)],[(0,10),(4.6,9.6),(5,7.4),(3.6,5.4),(0,5.3)],[(3.6,5.4),(5.8,4.0),(5.6,1.2),(4.2,0),(0,0)]],L=[[(0,10),(0,0),(4.8,.3)]],A=[[(-.2,0),(2.6,10),(3.2,10),(6,0)],[(1.1,3.2),(4.9,3.4)]],N=[[(0,0),(0,10),(5.2,0),(5.2,10)]],K=[[(0,0),(0,10)],[(5,10),(.6,5),(5.4,0)]],V=[[(-.2,10),(2.8,0),(3.1,0),(6,10)]],E=[[(4.8,10),(0,10),(0,0),(5,0)],[(0,5.2),(3.9,5.3)]],R=[[(0,0),(0,10),(4.6,9.7),(5.2,7.4),(4,5.2),(0,5)],[(2.4,5),(5.6,0)]],S=[[(5,8.6),(4,10),(1,10),(.1,8.4),(.5,6.4),(4.6,4.2),(5.2,1.8),(4.2,0),(1,0),(0,1.3)]])
def logo(im,y1=30,u=4.0):
    M=8; m=Image.new('L',(w*M,h*M),0); d=ImageDraw.Draw(m); hol=Image.new('L',(w*M,h*M),0); dh=ImageDraw.Draw(hol); r=np.random.default_rng(12); th=1.75*u
    for word,yy in(('BLANK',y1),('VERSE',y1+13.2*u)):
        W_=len(word)*8.3*u-2.6*u; x=(w-W_)/2
        for i,ch in enumerate(word):
            tilt=r.uniform(-.018,.018); dy=r.uniform(-.8,.8)
            for st in GL[ch]:
                pts=[((x+(a+b*tilt)*u)*M,(yy+dy+(10-b)*u)*M) for a,b in st]
                for p,q in zip(pts,pts[1:]):
                    p,q=np.array(p),np.array(q); dd=(q-p)/(np.hypot(*(q-p))+1e-6); n_=np.array([-dd[1],dd[0]])*th*M/2; e=dd*th*M/2; pg=[tuple(p-e+n_),tuple(q+e+n_*r.uniform(.94,1.06)),tuple(q+e-n_),tuple(p-e-n_*r.uniform(.94,1.06))]; (dh if (word,i)==('BLANK',0) else d).polygon(pg,fill=255)
            x+=8.3*u
    er=hol.filter(ImageFilter.MinFilter(19)); ring=np.asarray(hol).astype(int)-np.asarray(er).astype(int); A=np.maximum(np.asarray(m),ring.clip(0,255)).astype('uint8'); m=Image.fromarray(A)
    dn=lambda q:np.asarray(q.resize((w,h),Image.LANCZOS))/255.
    k=dn(m); ol=dn(m.filter(ImageFilter.MaxFilter(25))); a=np.array(im).astype(float); sh=np.roll(np.roll(ol,2,0),1,1); a=a*(1-sh[...,None]*.55); a=a*(1-ol[...,None])+ol[...,None]*np.array([48,26,40])
    Y,X=np.mgrid[0:h,0:w]; f=((Y-y1)%(13.2*u))/(10*u); c=np.stack([np.interp(f,[0,.45,.5,1],[p,q,s_,t]) for p,q,s_,t in((255,250,226,190),(240,196,146,92),(196,112,72,52))],-1); rr=np.random.default_rng(3); st=rr.random((h,w)); st=(st+np.roll(st,1,1)+np.roll(st,2,1)+np.roll(st,3,1))/4; c=c*(1+(st[...,None]-.5)*.22); a=a*(1-k[...,None])+c*k[...,None]
    up=np.clip(k-np.roll(k,1,0),0,1); a=np.clip(a+up[...,None]*np.array([60,66,60]),0,255); im=Image.fromarray(a.astype('uint8')); return im
def title():
    s=Scene((0,3.1,8.5),(0,3.7,0),fov=46,sun=(.2,.35,-.8),sunc=(.55,.4,.36),amb=(.32,.33,.48),fog=(.66,.52,.58),f0=14,f1=70)
    sky(s,[(0,(.07,.11,.28)),(80,(.24,.27,.5)),(128,(.66,.46,.56)),(150,(1,.72,.52)),(163,(.62,.5,.54)),(240,(.2,.2,.3))]); r=np.random.default_rng(4); Y,X=np.mgrid[0:H,0:W]
    for x,y,rx in((60,118,80),(250,108,80),(160,132,90),(30,96,60),(300,128,50)):
        for _ in range(9):
            cx,cy=(x+r.normal(0,rx*.4))*K,(y+r.normal(0,3))*K; a=r.uniform(10,24)*K; b=r.uniform(1.6,4)*K; m=((X-cx)/a)**2+((Y-cy)/b)**2; k=np.clip(1.15-m,0,1)[...,None]*.4; s.img=s.img*(1-k)+v(.98,.62,.56)*k
    sea(s,-.4,-6,-60,(.22,.27,.44),(.95,.68,.52)); ground(s,'plain',(.6,.52,.54),-24,24,-7,8,2,(1,1),lambda a,b:-.2+.1*math.sin(a)); dk=(.42,.35,.42)
    for x,z,hh in((-19,-20,10),(-9,-30,8),(17,-22,11),(27,-32,14),(-30,-34,15)): far_wreck(s,x,z,hh,dk)
    hulk(s,5.0,-2.5,6,3.6,.25,(.52,.42,.44)); s.box((-1.4,1.0,1.6),(4.4,2.2,2.2),(.66,.53,.5),'plate',rot=.12,rep=(3,1.5),div=4,taper=.9); s.box((.35,2.2,1.3),(1.2,.45,1.5),(.66,.53,.5),'plate',rot=.12,div=2); s.limb((-3.2,1.8,1.2),(-4.2,4.0,.4),.2,.1,(.56,.45,.46),7,'plate')
    im=paint(s,8,1.14); r=np.random.default_rng(5); d=ImageDraw.Draw(im)
    for _ in range(60):
        x,y=int(r.integers(0,w)),int(r.integers(0,84)); f=r.random()
        if x>286 or (x<10 and y>45): continue; d.point([(x,y)],fill=tuple(int(q*(.6+.4*f)) for q in(220,226,255)))
    star(im,176,140,30,0); im=pal(im)
    J=dict(hip=(0,4),neck=(0,18.5),head=(0,31),lk=(-5,1),lf=(-5,-9),rk=(5,1),rf=(5,-9),le=(-10,10),lh=(-11,1),re=(10,10),rh=(11,1)); m,c=figure('caz',J,view='back',sleeves='bare'); p=P2(s,(-.9,2.1,1.9)); 
    cw=Cv(80,90,40,70); axe2(cw,(0,18),1.45,L=40,flip=-1); q=cw.out(); im.paste(q,(int(p[0]+22-40),int(p[1]+6-70)),q); stick(im,m,(p[0],p[1]+3),c)
    im=logo(im,16,3.7); d=ImageDraw.Draw(im); t='Press Start'; l=tw(t); d=paper(im,(160-l//2-12,208,160+l//2+12,225),4,CREAM,False); tx(d,(160-l//2,212),t); fin(im,'title')
