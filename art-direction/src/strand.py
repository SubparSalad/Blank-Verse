import sys,math; sys.path.insert(0,'scratch/w/src')
import kit; from kit import *
Q=sys.argv[1] if len(sys.argv)>1 else 'lo'
reset(5); std(); globals().update({k:v for k,v in vars(kit).items() if not k.startswith('__')})
sand=mat('sand',(.60,.47,.36),(.42,.32,.28),edge=0,rnd=0,grime=.8,aod=.6,ns=.6,bump=.5,rough=.75)
wet=mat('wet',(.30,.25,.26),(.22,.19,.22),edge=0,rnd=0,grime=0,ns=.4,bump=.05,rough=.08)
sea=mat('sea',(.20,.30,.38),(.14,.22,.30),edge=0,rnd=0,grime=0,ns=2,bump=.6,rough=.12)
hull=mat('hull',(.46,.42,.38),(.27,.22,.21),rough=.6,metal=.25,edge=.9,ecol=(.72,.50,.32),streak=.85,ns=1.4,grime=.9,aod=1.0,bump=.3)
rust=mat('rust',(.52,.27,.16),(.30,.15,.11),rough=.8,metal=.2,edge=.6,ecol=(.80,.48,.28),ns=2,grime=.9,aod=.8,bump=.5)
yel=mat('yel',(.80,.58,.20),(.50,.32,.14),rough=.6,edge=1,ecol=(.35,.18,.12),streak=.6,grime=.8)
import mathutils.noise as mn
def gz(x,y):
    z=.35*mn.noise(V((x*.16,y*.16,1)))+.10*mn.noise(V((x*.6,y*.9,3)))
    k=min(1,max(0,(abs(y)-1.6)/2.2)); z=z*k+.02*mn.noise(V((x*1.4,y*2.6,0)))+.03*(1-k)-.02*k+(max(0,y-16)*-.06); return z
grid(lambda u,v:(-34+68*u,-11+44*v,gz(-34+68*u,-11+44*v)),220,150,sand)
add(mesh([(-60,-12,-.035),(60,-12,-.035),(60,60,-.035),(-60,60,-.035)],[(0,1,2,3)]),wet)
add(mesh([(-160,30,-.05),(160,30,-.05),(160,160,-.05),(-160,160,-.05)],[(0,1,2,3)]),sea)
def ribs(x,y,rz,n,r,m,sp=1.7,drop=.0):
    with at(x,y,0,rz=rz):
        for i in range(n):
            rr=r*(1-.35*((i/(n-1)-.45)*1.6)**2); a0=.05; a1=math.pi*(R.uniform(.45,.62) if i%3 else .93)
            for s0 in (0,1):
                pts=[]; k=14; lim=a1 if s0==0 else math.pi-R.uniform(.35,.5)*math.pi
                for j in range(k+1):
                    a=(a0+(lim-a0)*j/k) if s0==0 else (math.pi-a0-(math.pi-a0-lim)*j/k); pts.append((rr*math.cos(a)*.9,i*sp,rr*math.sin(a)*1.05-.4))
                for p,q in zip(pts,pts[1:]):
                    c=(V(p)+V(q))/2; d=V(q)-V(p); box(c.x,c.y,c.z,.34*r/5,.26*r/5,d.length*1.06,m,rot=(0,math.atan2(d.x,d.z),0),bv=.03)
                if s0==0 and i%3==0: break
        for a in (.5,1.0,1.9): rod((r*.86*math.cos(a),0,r*math.sin(a)-.4),(r*.8*math.cos(a),(n-1)*sp,r*.93*math.sin(a)-.4),.09,m)
        for i in range(n-1):
            if R.random()<.8:
                for a in (.25,.55,.85):
                    if R.random()<.75: box(r*.93*math.cos(a),(i+.5)*sp,r*math.sin(a)-.4,.08,sp*.98,r*.29,m,rot=(0,-(a),0),bv=.02)
ribs(-11.0,7,-.45,8,5.6,rust); ribs(10.5,13,.5,7,6.5,rust)
# the giant's head: a war machine sunk to its cheek in the sand
with at(-.6,19,-2.0,rz=.30,ry=-.26,rx=-.10,sc=1.55):
    lathe([(3.0,0),(3.5,1.0),(3.65,2.4),(3.5,3.9),(2.95,5.2),(2.0,6.2),(.9,6.75),(.02,6.9)],48,'skull'); add(kit.MESH['skull'],hull)
    for z,r_ in ((1.0,3.58),(3.9,3.58),(5.2,3.03)): cyl(0,0,z,r_,.26,brass,n=48)
    for i in range(28): a=i*math.pi/14; ball(3.62*math.cos(a),3.62*math.sin(a),4.03,.08,brass,n=6)
    # brow visor, eye sockets with a hut inside one
    for i in range(15): a=-math.pi/2+(i-7)*.17; box(3.62*math.cos(a),3.62*math.sin(a),3.62,.62,.55,.22,brass,rot=(0,0,a+math.pi/2),bv=.04)
    for q,l in ((-.42,1),(.42,0)):
        a=-math.pi/2+q; x,y=3.5*math.cos(a),3.5*math.sin(a)
        with at(x,y,2.55,rz=a+math.pi/2):
            cyl(0,.35,0,.92,.75,brass,rot=(math.pi/2,0,0),n=28); cyl(0,.05,0,.74,.48,dark,rot=(math.pi/2,0,0),n=28)
            if l: cyl(0,-.40,0,.70,.05,pane,rot=(math.pi/2,0,0),n=28); box(0,-.48,0,1.4,.06,.07,iron); box(0,-.48,0,.07,.06,1.4,iron); light(0,-1.1,0,240,(1,.6,.25),.4)
            else: [rod((-.5,-.42,-.3),(.55,-.44,.35),.05,iron),box(.1,-.42,-.2,.9,.05,.3,gwood,rot=(0,.3,0))]
    # scaffolds, ladders and gangways the breakers built on the cheek
    for z in (1.6,3.1,4.6):
        for i in range(9): a=-math.pi/2+1.05+i*.085; rr=4.1; box(rr*math.cos(a),rr*math.sin(a),z,.35,1.2,.07,gwood,rot=(0,0,a+math.pi/2))
        lantern(4.3*math.cos(-.35),4.3*math.sin(-.35),z+.35,1.3,30)
    for i in range(5): a=-math.pi/2+1.0+i*.19; rod((4.6*math.cos(a),4.6*math.sin(a),-.5),(4.6*math.cos(a),4.6*math.sin(a),5.4),.06,dwood)
    for i in range(12): z=.1+i*.38; a=-.95; rod((4.7*math.cos(a)-.2,4.7*math.sin(a),z),(4.7*math.cos(a)+.2,4.7*math.sin(a),z),.03,wood,5)
# huts of hull plate and sailcloth
def hut(x,y,rz,w=2.6,h=2.0):
    with at(x,y,gz(x,y)-.05,rz=rz):
        n=7
        for i in range(n): box(-w/2+w*(i+.5)/n,0,h/2,w/n+.03,.08,h*R.uniform(.96,1.05),[rust,hull,gwood][R.randrange(3)],rot=(0,R.uniform(-.02,.02),0))
        box(0,1.2,h/2,w,2.3,h,dwood); 
        for i in range(8): box(-w/2-.2+(w+.4)*(i+.5)/8,.9,h+.28,(w+.4)/8+.05,3.0,.06,[rust,hull,yel][R.randrange(3)],rot=(.16,R.uniform(-.03,.03),0))
        window(-.5,.85,.6,.6,dwood,True,None,False,-.06); door(.65,.75,1.6,wood,-.06); lantern(1.15,-.3,1.35,1,24); cyl(.9,1.6,h,.12,1.3,iron); barrel(-1.6,-.2); crate(1.75,.1,0,.6,.3)
hut(-3.6,7.0,.25); hut(-6.3,5.6,.45,2.2,1.8); hut(10.2,6.2,-.4,2.6,2.1)
# the crane's torn pedestal and rails on the right
with at(8.6,3.4,-.15,rz=.2,ry=.10):
    cyl(0,0,0,1.25,.9,stone,1.1,n=12); 
    for i in range(8): a=i*math.pi/4; rod((.8*math.cos(a),.8*math.sin(a),.7),(.95*math.cos(a)+R.uniform(-.3,.3),.95*math.sin(a),1.6+R.uniform(-.3,.4)),.05,rust,6)
    for i in range(10): box(R.uniform(-2.2,1.8),R.uniform(-1.6,-.6),.25,R.uniform(.3,.7),R.uniform(.3,.6),R.uniform(.2,.5),stone,rot=(R.random(),R.random(),R.random()),bv=.05)
for q in (0,.9): rod((-13,3.0+q,.10),(6.2,3.2+q,.12),.06,rust,6)
for i in range(24): box(-12.6+i*.78,3.5+R.uniform(-.05,.05),.03,.26,1.7,.12,gwood,rot=(0,0,R.uniform(-.06,.06)))
# clutter along the back and front edges
for x,y in ((-8.4,3.9),(-7.9,4.4),(6.2,4.8)): barrel(x,y,gz(x,y)-.05)
for x,y,s in ((-8.9,4.8,.8),(5.4,5.0,.7),(-1.4,6.6,.7)): crate(x,y,gz(x,y)-.05,s,R.uniform(-.5,.5))
def anchor(x,y,z,rz,s):
    with at(x,y,z,rz=rz,rx=-.35,ry=.5,sc=s):
        rod((0,0,0),(0,0,2.4),.11,iron,10); rod((-.7,0,2.0),(.7,0,2.0),.08,wood)
        pts=[(1.0*math.sin(a),0,1.0-1.0*math.cos(a)) for a in [(-1.2+2.4*i/12) for i in range(13)]]; curve(pts,.12,iron); [ball(q*.93,0,.62,.2,iron,(1,.5,1.2)) for q in (-1,1)]
anchor(-10.0,2.0,-.2,.4,1.1)
for (a,b,s) in (((-9.6,7.2,4.4),(-3.4,7.0,2.6),.6),((1.6,9.5,4.8),(-3.2,7.2,2.6),.5)): curve(sag(a,b,s),.035,iron)
laundry((-4.6,6.6,2.7),(-7.6,8.0,3.3),.25,[(.6,.7,c_cream),(.5,.6,c_blue),(.6,.8,c_red),(.45,.5,c_mustard)])
for i in range(46):
    x,y=R.uniform(-11,11),R.choice([R.uniform(-4.2,-2.2),R.uniform(2.0,6)]); m=R.choice([rust,hull,stone,gwood,rust]); box(x,y,gz(x,y),R.uniform(.12,.5),R.uniform(.1,.3),R.uniform(.05,.16),m,rot=(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,3)),bv=.02)
# far giants, already half sky
fm=mat('fm',(.60,.50,.52),emit=.62); fm2=mat('fm2',(.74,.60,.55),emit=.75)
def wreck(x,y,s,m,tilt):
    """far, haze-coloured hulk: sunk helmet, one raised gauntlet of girders, leaning gantry"""
    with at(x,y,-2,sc=s,ry=tilt):
        add(kit.MESH['skull'],m,(0,0,-1.2)); [cyl(0,0,z,r_,.4,m,n=30) for z,r_ in ((0,3.75),(2.7,3.75))]; rod((-2.6,0,4.2),(-3.6,0,6.6),.28,m); rod((2.0,0,4.4),(2.4,0,6.0),.2,m)
def gantry(x,y,h,m,tilt=0):
    with at(x,y,-1,ry=tilt):
        for q in (-1.3,1.3):
            rod((q,0,0),(q*.55,0,h),.17,m)
        n=int(h/2.4)
        for i in range(n): a=1.3-.75*i/n; b=1.3-.75*(i+1)/n; z0=h*i/n; z1=h*(i+1)/n; rod((-a,0,z0),(b,0,z1),.09,m); rod((a,0,z0),(-b,0,z1),.09,m); rod((-a,0,z0),(a,0,z0),.1,m)
        rod((-h*.32,0,h*.99),(h*.62,0,h*1.06),.22,m); rod((-h*.32,0,h*1.0),(0,0,h*1.22),.07,m); rod((0,0,h*1.22),(h*.62,0,h*1.06),.07,m); rod((h*.5,0,h*1.05),(h*.5,0,h*.55),.05,m); rod((0,0,h),(0,0,h*1.22),.12,m)
fm3=mat('fm3',(.52,.42,.46),emit=.5)
gantry(-13,34,17,fm3,.05); gantry(17,44,24,fm,-.07); gantry(-25,70,30,fm2,-.04); gantry(33,85,34,fm2,.05); wreck(-27,62,1.9,fm,.3); wreck(30,60,2.0,fm,-.35)
# sky card painted with clouds
sk=bpy.data.materials.new('sky'); sk.use_nodes=True; nt=sk.node_tree; nt.nodes.clear(); N=lambda t:nt.nodes.new('ShaderNode'+t); L=nt.links.new
tc=N('TexCoord'); sx=N('SeparateXYZ'); L(tc.outputs['UV'],sx.inputs[0]); r1=N('ValToRGB'); L(sx.outputs[1],r1.inputs[0]); e=r1.color_ramp.elements; e[0].position=.16; e[0].color=lin((1.0,.80,.52)); e[1].position=.8; e[1].color=lin((.24,.42,.66)); q=e.new(.30); q.color=lin((.96,.70,.55)); q=e.new(.47); q.color=lin((.62,.62,.72))
mp=N('Mapping'); mp.inputs['Scale'].default_value=(3.2,9,1); L(tc.outputs['UV'],mp.inputs[0]); n1=N('TexNoise'); n1.inputs['Scale'].default_value=1.6; n1.inputs['Detail'].default_value=9; n1.inputs['Distortion'].default_value=.5; L(mp.outputs[0],n1.inputs['Vector'])
mp2=N('Mapping'); mp2.inputs['Scale'].default_value=(3.2,9,1); mp2.inputs['Location'].default_value=(-.04,.17,0); L(tc.outputs['UV'],mp2.inputs[0]); n2=N('TexNoise'); n2.inputs['Scale'].default_value=1.6; n2.inputs['Detail'].default_value=9; n2.inputs['Distortion'].default_value=.5; L(mp2.outputs[0],n2.inputs['Vector'])
al=N('MapRange'); al.inputs[1].default_value=.49; al.inputs[2].default_value=.60; L(n1.outputs[0],al.inputs[0])
sb=N('Math'); sb.operation='SUBTRACT'; L(n1.outputs[0],sb.inputs[0]); L(n2.outputs[0],sb.inputs[1]); lt=N('MapRange'); lt.inputs[1].default_value=-.09; lt.inputs[2].default_value=.10; L(sb.outputs[0],lt.inputs[0])
r2=N('ValToRGB'); L(lt.outputs[0],r2.inputs[0]); e=r2.color_ramp.elements; e[0].color=lin((.50,.44,.56)); e[1].color=lin((1,.90,.72)); q=e.new(.45); q.color=lin((.80,.60,.60))
mx=N('Mix'); mx.data_type='RGBA'; L(al.outputs[0],mx.inputs[0]); L(r1.outputs[0],mx.inputs[6]); L(r2.outputs[0],mx.inputs[7]); em=N('Emission'); em.inputs[1].default_value=1.15; L(mx.outputs[2],em.inputs[0]); o=N('OutputMaterial'); L(em.outputs[0],o.inputs[0])
add(mesh([(-110,150,-4),(110,150,-4),(110,150,90),(-110,150,90)],[(0,1,2,3)],uv=[(0,.12),(1,.12),(1,1),(0,1)]),sk).visible_shadow=False
sun((math.radians(70),0,math.radians(-58)),8.5,(1,.74,.48),.02); sun((math.radians(50),0,math.radians(120)),1.0,(.45,.60,1),.3)
w,h,s=(960,720,72) if Q=='hi' else (480,360,20)
render(f'scratch/w/st_{Q}.png',(0,-15.5,3.4),(0,4,2.75),31,w,h,s,.25,((.48,.56,.80),.75))
