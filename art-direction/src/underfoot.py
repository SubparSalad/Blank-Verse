import sys,math; sys.path.insert(0,'scratch/w/src')
import kit; from kit import *
FX=.55
Q=sys.argv[1] if len(sys.argv)>1 else 'lo'
reset(11); std(); from kit import *
globals().update({k:v for k,v in vars(kit).items() if not k.startswith('__')})
def house(w,d,h,wall,rm,rise=1.7,floor=2.3,jet=.25,sh=None,dr=None,wins=((-1,1),(1,1)),up=((-1,1),(1,1)),base=.7):
    box(0,d/2,h/2,w,d,h,wall,bv=0); stonewall(w+.06,base,-.03,stone); 
    with at(0,0,0,rz=0):
        for q in (-1,1): box(q*(w/2),-.03,h/2,.2,.2,h,dwood)
        # jettied upper floor
        box(0,-jet/2,(floor+h)/2,w+.1,jet,h-floor,wall,bv=0); box(0,-jet-.02,floor,w+.25,.2,.2,dwood); box(0,-jet-.02,h,w+.25,.18,.18,dwood)
        n=max(2,int(w/1.1))
        for i in range(int(w/.55)): box(-w/2+.3+i*.55,-jet/2-.06,floor-.16,.11,jet+.3,.13,dwood)
        for i in range(n+1): box(-w/2+w*i/n,-jet-.02,(floor+h)/2,.14,.12,h-floor,dwood)
        for i in range(n):
            if i in (0,n-1):
                a=-w/2+w*i/n; b=a+w/n; s=1 if i==0 else -1; a,b=(a,b) if s>0 else (b,a); L=math.hypot(b-a,h-floor); box((a+b)/2,-jet-.0,(floor+h)/2,.12,.08,L,dwood,rot=(0,math.atan2(b-a,h-floor),0))
        for x,l in up: window(x*w*.24,floor+.55,.72,.95,gwood,bool(l),sh,True,-jet-.02)
        for x,l in wins: window(x*w*.27,.95,.8,.9,gwood,bool(l),sh,False,-.02)
        if dr is not None: door(dr,.95,1.95,c_door,-.03)
    with at(0,d/2,0): roof(w,d+jet,rise,rm,h); gable(w,d,h,rise,wall,-w/2); gable(w,d,h,rise,wall,w/2)
def chimney(x,y,z,h): stonew=[box(x+R.uniform(-.02,.02),y,z+i*.2,.55,.5,.19,stone,bv=.03) for i in range(int(h/.2))]; box(x,y,z+h,.7,.65,.12,stone); cyl(x,y,z+h,.14,.35,clay)
def stall(w,m,goods,d=1.1,back=True):
    for q in (-1,1): rod((q*w/2,-d/2-.45,0),(q*w/2,-d/2-.45,2.05),.05,dwood); rod((q*w/2,d/2,0),(q*w/2,d/2,2.55),.05,dwood)
    with at(0,d/2,0): awning(w+.35,d+.75,m,2.6,2.02)
    n=int(w/.2)
    for i in range(n): box(-w/2+w*(i+.5)/n,-d/2+.02,.42,w/n-.015,.05,.84,gwood,bv=.01)
    box(0,0,.86,w+.12,d+.1,.07,wood); box(0,.32,1.12,w,.45,.05,wood); box(0,.12,1.0,w,.04,.28,dwood)
    k=len(goods)
    for i,g in enumerate(goods):
        x=-w/2+w*(i+.5)/k; 
        with at(x,-.2,.93,rx=.0):
            box(0,0,.02,w/k-.08,.55,.07,dwood); heap(-.1,0,.06,.2,g,24); heap(.1,.05,.06,.2,g,20)
        heap(x,.34,1.16,.17,goods[(i+1)%k],18,.075)
    for i in range(5): x=-w/2+.3+i*(w-.6)/4; rod((x,-d/2-.15,2.1),(x,-d/2-.15,1.84),.006,rope,4); ball(x,-d/2-.15,1.74,.07,[f_loaf,f_apple,f_mel][i%3],(.7,.7,1.6),8)
    lantern(w*.3,-.35,1.72,.9,16); 
c_door=mat('cdoor',(.24,.42,.40),(.15,.28,.28),grain=5,rnd=.2,edge=.6,ecol=(.62,.5,.36)); f_mel=f_melon; f_or=f_orange
shg=mat('shg',(.28,.46,.40),(.18,.32,.30),rnd=.15,edge=.5,ecol=(.66,.56,.42)); shr=mat('shr',(.60,.25,.18),(.42,.16,.13),rnd=.15,edge=.5,ecol=(.76,.56,.42)); shb=mat('shb',(.30,.40,.55),(.20,.26,.40),rnd=.15,edge=.5,ecol=(.70,.62,.5))
wood,dwood=kit.wood,kit.dwood
# ground: street, with a raised terrace at back left reached by steps
cobbles(-10,10,-9,8.6)
# left house, turned toward the street
with at(-6.0,.6,0,rz=.62): 
    house(4.6,3.6,4.7,plas,tile,sh=shg,dr=.95,wins=((-1,1),)); 
    with at(-1.15,-.05,0): awning(1.9,.95,s_green,2.25,1.88); 
    crate(-1.7,-.65,0,.6,.1,[f_apple]); crate(-1.0,-.6,0,.55,-.1,[f_lime,f_orange]); pot(1.75,-.45,0,1.2); pot(2.05,-.25,0,.8); barrel(-2.45,-.6)
    # hanging sign: a pie
    rod((2.2,-.2,2.75),(2.2,-1.05,2.75),.03,iron); 
    with at(2.2,-.75,2.32): cyl(0,.04,0,.27,.08,brass,rot=(math.pi/2,0,0)); ball(0,0,.0,.17,f_loaf,(1,.4,.75))
    lantern(.25,-.42,2.05,1,22)
    chimney(-1.2,2.6,5.2,1.5)
# back left: taller house on the terrace
with at(-2.7,5.6,.9,rz=.12): house(3.7,3,4.3,plas2,tileb,sh=shr,dr=-.9,wins=((1,1),)); lantern(-1.75,-.3,2.0,1,20); pot(-.05,-.35); pot(.35,-.3,0,.7); chimney(1.1,1.9,4.9,1.5)
with at(-3.0,3.9,0): # terrace wall and steps
    box(.2,1.6,.43,5.4,3.2,.86,mort); stonewall(5.4,.9,0,stone,x=.2); 
    for i in range(22): box(-2.4+i*.25,.02,.95,.25,.35,.12,stone,bv=.03) if not 15<i<21 else None
    for i in range(5): box(1.9,-.17-i*.3,.86-.17*(i+1)+.0,1.5,.34,.18,stone,bv=.04); box(1.9,-.17-i*.3,(.86-.17*(i+1))/2-.05,1.45,.3,max(.05,.86-.17*(i+1)-.05),stone,bv=.02)
    for x in (-2.4,-1.2,0,1.05): rod((x,0,.95),(x,0,1.75),.045,iron); ball(x,0,1.8,.07,brass)
    for z in (1.35,1.7): rod((-2.4,0,z),(1.05,0,z),.022,iron)
    pot(-.6,.35,.95,.9); pot(-1.8,.4,.95,1.1)
# back right: narrow house + arch between
with at(4.7,5.3,0,rz=-.3): house(3.6,3,5.2,plas3,tile,rise=1.9,sh=shb,dr=.9,wins=((-1,1),)); lantern(.2,-.35,2.05,1,20); barrel(-1.4,-.5); sackp(-.8,-.5)
# street arch in the gap, sunlight beyond
with at(1.05,6.4,0,rz=-.05):
    for q in (-1,1): stonewall(.75,3.0,0,stone,x=q*1.05,d=.7,bw=.4,bh=.28)
    for i in range(13): a=math.pi*i/12; box(math.cos(a)*.92,0,2.85+math.sin(a)*.72,.3,.75,.34,stone,rot=(0,-a+math.pi/2+math.pi/2*0,0),bv=.04)
    for r in range(3): 
        for i in range(8): box(-1.35+i*.39,0,3.78+r*.26,.37,.7,.25,stone,bv=.03)
    vine([(-1.3,-.4,4.4),(-1.2,-.42,3.6),(-1.0,-.42,2.8),(-1.1,-.42,2.0)]); vine([(-1.2,-.42,4.4),(0,-.42,4.3),(1.2,-.42,4.45),(1.35,-.42,3.5)])
with at(1.6,11.5,0): house(4.2,3,3.8,plas,tile,sh=shr,dr=0,wins=())
with at(-7.5,9.5,.8,rz=.3): house(4.2,3,5.5,plas3,tile,sh=shg,dr=None,wins=())
with at(9.5,8.6,0,rz=-.5): house(4.2,3,6.0,plas2,tileb,sh=shg,dr=None,wins=())
# right side: the pie stall and its brick oven
with at(5.7,.9,0,rz=-.55): stall(2.7,s_red,[[f_orange],[f_apple,f_lime],[f_turnip],[f_loaf]])
with at(2.35,3.75,0,rz=-.18): stall(1.9,s_blue,[[f_loaf],[f_turnip,f_lime],[f_orange]])
with at(7.3,2.6,0):
    for r in range(8):
        for i in range(12): a=i*math.pi/6+(r%2)*.26; q=.75*math.sqrt(max(.02,1-(r/8.4)**2)); box(q*math.cos(a),q*math.sin(a),.15+r*.17,.36*q/.75+.05,.2,.16,tile,rot=(0,0,a+math.pi/2),bv=.03)
    cyl(0,0,1.3,.2,2.6,iron); 
# market cross / well in the middle left
with at(-1.9,.5,0):
    for r in range(3):
        for i in range(14): a=i*2*math.pi/14+(r%2)*.22; box(.72*math.cos(a),.72*math.sin(a),.12+r*.23,.31,.24,.22,stone,rot=(0,0,a+math.pi/2),bv=.04)
    cyl(0,0,.4,.6,.03,paned)
    for q in (-1,1): box(q*.75,0,1.2,.13,.13,2.0,dwood)
    rod((-.85,0,1.75),(.85,0,1.75),.08,wood); rod((0,0,1.7),(0,0,1.05),.012,rope); cyl(0,0,.8,.13,.26,wood,.17); 
    with at(0,0,0): roof(1.7,1.3,.55,tileb,2.2,.18,4,True)
# crates, barrels, sacks scattered along the edges
for a in ((6.6,-1.6,0,.8,.3),(7.4,-1.3,0,.7,-.2),(6.75,-1.5,.8,.6,.5)): crate(*a)
for x,y in ((5.75,-2.0),(5.3,-1.45),(3.75,4.5),(-4.3,3.3)): barrel(x,y)
barrel(5.0,-2.3,lie=True); sackp(4.5,-1.7); sackp(4.25,-2.05,0,.9); sackp(3.55,2.75); sackp(-3.6,3.35)
crate(-4.9,3.3,0,.65,.2,[f_turnip]); crate(1.05,3.4,0,.55,.3,[f_orange]); crate(-7.4,-2.2,0,.8,.4); crate(-7.3,-3.2,0,.7,.1,[f_lime]); barrel(-6.6,-2.9); 
water=mat('water',(.16,.20,.26),(.10,.13,.18),rough=.04,edge=0,grime=0,bump=0)
for x,y,a,b in (): add(mesh([(x+a*math.cos(t*.2094)*(1+.18*math.sin(t*.2094*3)),y+b*math.sin(t*.2094)*(1+.2*math.cos(t*.2094*2)),.075) for t in range(30)],[tuple(range(30))]),water)
with at(-3.6,-3.4,0,rz=.25):
    grid(lambda u,v:((u-.5)*2.3,(v-.5)*1.35,.13+.015*math.sin(u*19)*math.sin(v*13)),24,12,mat('rug',(.60,.20,.20),edge=0,rnd=0,grime=.3,stripe=((.86,.62,.28),6,0)),.02)
    for i,(x,y) in enumerate(((-.8,.3),(-.35,.35),(.1,.3),(.55,.35),(.85,-.1))): pot(x,y,.13,.55+.12*(i%3),False,[clay,brass,c_blue][i%3])
    for i in range(6): cyl(-.8+i*.27,-.32,.13,.10,.05,[brass,clay,steel][i%3])
    crate(1.6,.35,0,.5,.3); sackp(1.65,-.3,0,.8)
# a hand cart
with at(2.9,-.9,0,rz=.5):
    box(0,0,.62,1.5,.85,.07,wood)
    for q in (-1,1):
        box(0,q*.42,.8,1.5,.05,.3,wood); rod((.7,q*.36,.62),(1.75,q*.3,.42),.035,dwood)
        lathe([(.33,-.035),(.41,-.035),(.41,.035),(.33,.035),(.33,-.035)],24,'rim')
        add(kit.MESH['rim'],dwood,(-.1,q*.5,.4),(math.pi/2,0,0)); cyl(-.1,q*.56 if q>0 else q*.5+.0,.4,.07,.08,iron,rot=(math.pi/2,0,0))
        for i in range(8): a=i*math.pi/4; rod((-.1,q*.5,.4),(-.1+.36*math.cos(a),q*.5,.4+.36*math.sin(a)),.018,wood,5)
    heap(-.35,0,.7,.33,[f_turnip],44,.10); heap(.3,0,.7,.33,[f_mel],16,.16)
# ---- THE FOOT: hanging toes of a stopped war machine, joined to the sole above
def toe(w,L,zb,plat=False,seed=0):
    """a hooked iron claw: knuckle, two plated joints, then a steel nail curling down toward the street"""
    n=28; p=3.0
    # spine in the y,z plane (comes out of the sole, forward, then down)
    sp=[(3.6,zb+5.4,1.0),(2.3,zb+5.5,1.08),(.9,zb+5.1,1.1),(-.35,zb+4.1,1.04),(-1.05,zb+2.9,.94),(-1.2,zb+1.75,.80),(-.95,zb+.8,.62),(-.45,zb+.05,.38),(.15,zb-.45,.08)]
    def ringat(t):
        i=min(int(t),len(sp)-2); f=t-i; q=[sp[max(0,min(len(sp)-1,i+k))] for k in (-1,0,1,2)]
        def cr(a,b,c,d): return .5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3)
        return tuple(cr(*[z[k] for z in q]) for k in range(3))
    def seg(t0,t1,m,sc=1.0,st=8,cap=True):
        vs=[]; ts=[t0+(t1-t0)*i/st for i in range(st+1)]
        prof=[1.0]*(st+1); 
        ts=[t0]+ts+[t1]; prof=[.90]+prof+[.90]
        for t,k in zip(ts,prof):
            y,z,r=ringat(t); y2,z2,_=ringat(min(len(sp)-1.001,t+.05)); y1,z1,_=ringat(max(0,t-.05)); ty,tz=y2-y1,z2-z1; l=math.hypot(ty,tz) or 1; ny,nz=-tz/l,ty/l
            for i in range(n):
                a=2*math.pi*i/n; c,s_=math.cos(a),math.sin(a); u=w/2*r*k*sc*abs(c)**(2/p)*(1 if c>0 else -1); v=w*.44*r*k*sc*abs(s_)**(2/p)*(1 if s_>0 else -1); vs.append((u,y+ny*v,z+nz*v))
        k=len(ts); me=mesh(vs,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]+[tuple(range(n)),tuple((k-1)*n+i for i in range(n))],True); me.set_sharp_from_angle(angle=.6); return add(me,m)
    seg(0,2.35,enamel); seg(2.2,2.62,brass,1.035,4); seg(2.55,4.1,enamel,.985); seg(4.0,4.38,brass,1.05,4); seg(4.3,5.35,enamel,.98); seg(5.25,5.6,brass,1.06,3); seg(5.5,7.95,steel,.97,10)
    for t in (2.41,4.19,5.42):
        y,z,r=ringat(t)
        for i in range(9): x=(i-4)/4.6*w/2*r; ball(x,y-w*.455*r*(1-abs((i-4)/4.6)**5*.35)*1.0,z-.02,.055,brass,n=8)
    y,z,r=ringat(3.35)
    with at(0,y-w*.44*r,z,rx=.12):
        cyl(0,.12,0,.42,.18,brass,rot=(math.pi/2,0,0),n=24); cyl(0,.02,0,.31,.14,pane,rot=(math.pi/2,0,0),n=24); box(0,-.13,0,.62,.04,.045,brass); box(0,-.13,0,.045,.04,.62,brass); light(0,-.5,0,16)
        for i in range(8): a=i*math.pi/4+.39; ball(.365*math.cos(a),-.07,.365*math.sin(a),.03,steel,n=6)
    # pistons down each side
    for q in (-1,1):
        rod((q*w*.60,.9,zb+5.0),(q*w*.52,-.95,zb+3.0),.13,steel,12); rod((q*w*.60,.9,zb+5.0),(q*w*.56,-.05,zb+4.0),.2,brass,12); ball(q*w*.51,-1.0,zb+2.9,.24,brass)
    # panel seams and stencilled lamp-city band
    for t in (1.3,2.0,3.05,3.75,4.8): seg(t,t+.035,dark,.992 if t>2.6 else 1.004,1)
    if plat:
        z=zb+1.75; y=-1.9
        for i in range(16): box(-w*.62+i*w*1.24/15,y-.55,z,w*1.24/16-.02,1.1,.06,gwood)
        for x in (-w*.62,0,w*.62): rod((x,y-1.05,z),(x,y-1.05,z+.8),.035,dwood); rod((x,y-1.0,z),(x*.6,y+.15,z-.6),.045,dwood)
        rod((-w*.66,y-1.05,z+.78),(w*.66,y-1.05,z+.78),.035,dwood); curve(sag((-w*.62,y-1.05,z+.42),(w*.62,y-1.05,z+.42),.06),.018,rope)
        lantern(w*.62,y-1.15,z+.35,1,26); pot(-w*.5,y-.8,z+.03,.8); pot(-w*.34,y-.75,z+.03,.6)
        for i in range(9): zz=z-.34*i; rod((-w*.2,y-1.0,zz),(-w*.2+.42,y-1.0,zz),.02,wood,6)
        for q in (0,.42): rod((-w*.2+q,y-1.0,z),(-w*.2+q,y-1.0,z-2.9),.014,rope,5)
with at(-4.5,3.0,0,rz=.62): toe(2.9,3,3.75)
with at(.35,4.0,0,rz=.10): toe(3.0,3.2,3.35,plat=True)
with at(5.3,2.7,0,rz=-.62): toe(2.9,3,3.8)
vine([(-3.9,1.4,8.6),(-3.7,1.2,7.6),(-3.5,1.1,6.6),(-3.3,1.3,5.7),(-3.2,1.5,4.9)],s=.2); vine([(4.4,1.0,8.4),(4.2,.75,7.2),(4.4,.6,6.2),(4.3,.7,5.4)],s=.2)
C=[c_cream,c_sky,c_red,c_mustard,c_blue,c_plum]
laundry((-3.3,1.0,5.6),(-1.2,1.1,5.5),.25,[(.55,.7,c_cream),(.4,.55,c_red),(.6,.75,c_sky)])
laundry((2.0,1.1,5.5),(4.1,.9,5.7),.25,[(.6,.8,c_mustard),(.45,.6,c_cream),(.5,.65,c_plum)])
lampline((-4.5,.3,4.0),(-.1,1.2,4.5),.55,5,7); lampline((1.4,1.2,4.5),(5.6,1.4,4.0),.55,5,7)
# foreground frame: awning corner, sign and barrels close to the camera
with at(-5.0,-5.0,0,rz=.35): 
    stallm=awning(3.4,1.4,s_mustard,2.75,2.3); rod((1.55,-1.35,0),(1.55,-1.35,2.3),.06,dwood); crate(.9,-.6,0,.8,.2,[f_orange,f_apple]); barrel(0,-.3); crate(1.7,.1,0,.6,-.3)
with at(4.1,-5.0,0): barrel(0,0); barrel(.75,-.3); barrel(.35,-.2,.92,.3,.7); sackp(-.6,.1); crate(1.5,.2,0,.9,.1)
sun((math.radians(50),0,math.radians(200)),17,(1,.74,.42),.012)
sky=mat('sky1',(.96,.84,.66),emit=1.2); add(mesh([(-30,30,-5),(30,30,-5),(30,30,30),(-30,30,30)],[(0,1,2,3)]),sky)
hz=mat('hz',(.74,.64,.58),emit=.9)
for i in range(16): x=-20+i*2.7; hh=R.uniform(3.5,6.5); box(x,24,hh/2,2.4,.2,hh,hz,bv=0); add(mesh([(x-1.4,23.9,hh),(x+1.4,23.9,hh),(x,23.9,hh+1.5)],[(0,1,2)]),hz)
spot((-2.2,1.0,11),(.6,-1.6,0),9000,(1,.80,.55),24,.25)
spot((3.0,-1.5,12),(4.9,-.2,1.4),5000,(1,.80,.46),20,.3)
spot((-6.5,-3.5,10),(-4.6,-.2,2.4),6000,(1,.74,.44),26,.4)
spot((0,-9,1.5),(.3,3.5,6.2),2200,(1,.55,.25),50,.8,1.0)
print('objs',len(bpy.data.objects))
w,h,s=(960,720,110) if Q=='hi' else (480,360,24)
render(f'scratch/w/uf_{Q}.png',(.6,-13.0,5.6),(.2,1.4,2.75),41,w,h,s,FX,((.30,.42,.85),.55))
if Q=='hi': depthrender('scratch/w/uf_depth.png')
