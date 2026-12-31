"""Blender (Cycles) building kit for Blank Verse pre-rendered rooms and stages."""
import bpy, math, random
from mathutils import Matrix, Vector as V, Euler
R=random.Random(7)
TF=[Matrix.Identity(4)]
MESH={}; MATS={}
def reset(seed=7):
    bpy.ops.wm.read_factory_settings(use_empty=True); MESH.clear(); MATS.clear(); R.seed(seed); TF[:]=[Matrix.Identity(4)]
class at:
    def __init__(s,x=0,y=0,z=0,rz=0,rx=0,ry=0,sc=1): s.m=Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@Matrix.Scale(sc,4)
    def __enter__(s): TF.append(TF[-1]@s.m)
    def __exit__(s,*a): TF.pop()
def lin(c): return tuple(max(0,x)**2.2 for x in c[:3])+(1,)
def mat(name,col=None,col2=None,rough=.8,metal=0,grime=.65,edge=.22,ns=3.0,rnd=.16,bump=.25,emit=0,stripe=None,grain=0,ecol=None,streak=0,aod=.35,moss=0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=lambda t:nt.nodes.new('ShaderNode'+t); L=nt.links.new
    out=N('OutputMaterial'); b=N('BsdfPrincipled'); L(b.outputs[0],out.inputs[0]); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    C=lin(col); D=lin(col2 or [x*.68 for x in col])
    if emit:
        b.inputs['Base Color'].default_value=C; b.inputs['Emission Color'].default_value=C; b.inputs['Emission Strength'].default_value=emit; MATS[name]=m; return m
    tc=N('TexCoord'); oi=N('ObjectInfo')
    off=N('VectorMath'); off.operation='ADD'; L(tc.outputs['Object'],off.inputs[0]); cmb=N('CombineXYZ'); mu=N('Math'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=37; L(oi.outputs['Random'],mu.inputs[0]); L(mu.outputs[0],cmb.inputs[0]); L(mu.outputs[0],cmb.inputs[1]); L(cmb.outputs[0],off.inputs[1])
    vec=off.outputs[0]
    def noise(sc,det=6,stretch=None):
        n=N('TexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det
        if stretch: mp=N('Mapping'); mp.inputs['Scale'].default_value=stretch; L(vec,mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector'])
        else: L(vec,n.inputs['Vector'])
        return n.outputs[0]
    def rng(f,a,bb,c=0,d=1):
        q=N('MapRange'); q.inputs[1].default_value=a; q.inputs[2].default_value=bb; q.inputs[3].default_value=c; q.inputs[4].default_value=d; L(f,q.inputs[0]); return q.outputs[0]
    def mix(f,a,bb,mode='MIX'):
        q=N('Mix'); q.data_type='RGBA'; q.blend_type=mode; 
        if isinstance(f,(int,float)): q.inputs[0].default_value=f
        else: L(f,q.inputs[0])
        for i,x in ((6,a),(7,bb)):
            if isinstance(x,tuple): q.inputs[i].default_value=x
            else: L(x,q.inputs[i])
        return q.outputs[2]
    n1=noise(ns); base=mix(rng(n1,.35,.68),D,C)
    if stripe:
        c2,fr,ax=stripe; sx=N('SeparateXYZ'); L(tc.outputs['UV'],sx.inputs[0]); q=N('Math'); q.operation='MULTIPLY'; q.inputs[1].default_value=fr; L(sx.outputs[ax],q.inputs[0]); fq=N('Math'); fq.operation='FRACT'; L(q.outputs[0],fq.inputs[0]); g=N('Math'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.5; L(fq.outputs[0],g.inputs[0]); base=mix(g.outputs[0],base,mix(rng(n1,.35,.68),lin([x*.75 for x in c2]),lin(c2)))
    if grain:
        g=noise(grain,8,(1,1,.08) if grain>0 else (.08,1,1)); base=mix(rng(g,.4,.62),mix(1.0,base,(.42,.38,.36,1),'MULTIPLY'),base)
    if streak:
        g=noise(6,4,(1,1,.06)); base=mix(rng(g,.5,.72,0,streak),base,lin((.42,.27,.16)))
    if rnd:
        h=N('HueSaturation'); L(rng(oi.outputs['Random'],0,1,1-rnd*1.4,1+rnd),h.inputs['Value']); L(rng(oi.outputs['Random'],0,1,.5+rnd*.08,.5-rnd*.08),h.inputs['Hue']); L(base,h.inputs['Color']); base=h.outputs[0]
    if grime:
        ao=N('AmbientOcclusion'); ao.samples=6; ao.inputs['Distance'].default_value=aod; base=mix(rng(ao.outputs['AO'],.35,.95,grime,0),base,(.018,.014,.022,1))
    if moss:
        ge=N('NewGeometry'); sx=N('SeparateXYZ'); L(ge.outputs['Normal'],sx.inputs[0]); k=N('Math'); k.operation='MULTIPLY'; L(rng(sx.outputs[2],.2,.9),k.inputs[0]); L(rng(noise(2.2),.45,.6,0,moss),k.inputs[1]); base=mix(k.outputs[0],base,lin((.36,.45,.18)))
    if edge:
        bv=N('Bevel'); bv.samples=4; bv.inputs['Radius'].default_value=.035; ge=N('NewGeometry'); dt=N('VectorMath'); dt.operation='DOT_PRODUCT'; L(bv.outputs[0],dt.inputs[0]); L(ge.outputs['Normal'],dt.inputs[1]); ed=rng(dt.outputs['Value'],.995,.86,0,1); k=N('Math'); k.operation='MULTIPLY'; L(ed,k.inputs[0]); L(rng(noise(7),.35,.6,edge*.3,edge*2),k.inputs[1]); base=mix(k.outputs[0],base,lin(ecol or [min(1,x*1.35+.1) for x in col]))
    L(base,b.inputs['Base Color'])
    if bump:
        bp=N('Bump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05; L(noise(ns*4,6),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    MATS[name]=m; return m
def add(me,m,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),smooth=False):
    ob=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(ob)
    ob.matrix_world=TF[-1]@Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4()@Matrix.Diagonal((*sc,1))
    if m:
        if len(me.materials)==0: me.materials.append(None)
        ob.material_slots[0].link='OBJECT'; ob.material_slots[0].material=m
    return ob
def mesh(vs,fs,smooth=False,uv=None,key=None):
    me=bpy.data.meshes.new('m'); me.from_pydata(vs,[],fs)
    if uv:
        l=me.uv_layers.new()
        for p in me.polygons:
            for li,vi in zip(p.loop_indices,p.vertices): l.data[li].uv=uv[vi]
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update()
    if key: MESH[key]=me
    return me
def bbox(w,d,h,bv):
    """box with chamfered edges, origin at centre"""
    k=('b',round(w,2),round(d,2),round(h,2),round(bv,3))
    if k in MESH: return MESH[k]
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=V((v.co.x*w,v.co.y*d,v.co.z*h))
    bv=min(bv,min(w,d,h)*.3)
    if bv>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bv,segments=2,affect='EDGES',profile=.6)
    me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); MESH[k]=me; return me
def box(x,y,z,w,d,h,m,rot=(0,0,0),bv=.02): return add(bbox(w,d,h,bv),m,(x,y,z),rot)
def lathe(prof,n=20,key=None):
    if key in MESH: return MESH[key]
    vs=[];fs=[]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; vs.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    fs.append(tuple(range(n))[::-1]); fs.append(tuple((len(prof)-1)*n+i for i in range(n)))
    me=mesh(vs,fs,True,key=key)
    try: me.set_sharp_from_angle(angle=.7)
    except Exception: pass
    return me
def cyl(x,y,z,r,h,m,r2=None,rot=(0,0,0),n=16):
    r2=r if r2 is None else r2; e=min(r,h)*.12
    return add(lathe([(r-e,0),(r,e),(r2,h-e),(max(.001,r2-e),h)],n,('c',round(r,3),round(r2,3),round(h,3),n)),m,(x,y,z),rot)
def rod(a,b,r,m,n=8):
    a,b=V(a),V(b); d=b-a; q=d.to_track_quat('Z','Y').to_euler(); return cyl(*a,r,d.length,m,rot=q,n=n)
def ball(x,y,z,r,m,sc=(1,1,1),n=12):
    k=('s',n)
    if k not in MESH: lathe([(max(.001,math.sin(math.pi*i/n)),-math.cos(math.pi*i/n)) for i in range(n+1)],n*2,k)
    return add(MESH[k],m,(x,y,z),sc=(r*sc[0],r*sc[1],r*sc[2]))
def curve(pts,r,m):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2; s=cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('c',cu); bpy.context.scene.collection.objects.link(o); o.matrix_world=TF[-1].copy(); cu.materials.append(m); return o
def sag(a,b,s,n=16): a,b=V(a),V(b); return [tuple(a.lerp(b,i/n)-V((0,0,4*s*(i/n)*(1-i/n)))) for i in range(n+1)]
def grid(fn,nu,nv,m,th=.0,smooth=True):
    vs=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; uv=[(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; W=nu+1
    o=add(mesh(vs,[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(nv) for i in range(nu)],smooth,uv),m)
    if th: md=o.modifiers.new('s','SOLIDIFY'); md.thickness=th
    return o
def light(x,y,z,p,c=(1,.62,.28),r=.12):
    l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.matrix_world=TF[-1]@Matrix.Translation((x,y,z)); o.visible_camera=False; return o
# ---- shared materials
def std():
    g=globals()
    g['wood']=mat('wood',(.50,.33,.20),(.33,.20,.13),grain=5,rnd=.3,edge=.35)
    g['dwood']=mat('dwood',(.31,.20,.15),(.19,.12,.10),grain=5,rnd=.25,edge=.35,ecol=(.55,.38,.25))
    g['gwood']=mat('gwood',(.56,.47,.36),(.38,.30,.24),grain=5,rnd=.3,edge=.35)
    g['iron']=mat('iron',(.20,.20,.24),(.13,.12,.15),rough=.5,metal=.7,edge=.6,ecol=(.55,.52,.5))
    g['brass']=mat('brass',(.80,.55,.22),(.55,.33,.13),rough=.38,metal=.75,edge=.6,ecol=(1,.86,.5),streak=.35,grime=.75)
    g['enamel']=mat('enamel',(.70,.66,.55),(.46,.40,.33),rough=.45,edge=1.0,ecol=(.34,.19,.12),streak=.55,ns=1.5,grime=.9,rnd=.10,aod=.8,bump=.2)
    g['steel']=mat('steel',(.33,.34,.40),(.22,.22,.28),rough=.45,metal=.6,edge=.6,ecol=(.7,.68,.66),streak=.4)
    g['stone']=mat('stone',(.60,.54,.47),(.42,.37,.35),rnd=.3,edge=.3,bump=.5,moss=.35)
    g['cob']=mat('cob',(.62,.53,.43),(.45,.38,.34),rnd=.42,edge=.25,bump=.4,rough=.62,moss=.25,grime=.85,aod=.15)
    g['mort']=mat('mort',(.27,.22,.19),(.18,.15,.14),edge=0,moss=.5)
    g['plas']=mat('plas',(.88,.76,.58),(.72,.58,.42),ns=1.1,rnd=.0,edge=0,streak=.35,grime=.75,aod=.8,bump=.35)
    g['plas2']=mat('plas2',(.80,.60,.46),(.64,.43,.33),ns=1.1,rnd=.0,edge=0,streak=.35,grime=.75,aod=.8,bump=.35)
    g['plas3']=mat('plas3',(.66,.70,.64),(.50,.53,.48),ns=1.1,rnd=.0,edge=0,streak=.35,grime=.75,aod=.8,bump=.35)
    g['tile']=mat('tile',(.72,.32,.20),(.50,.20,.15),rnd=.4,edge=.3,moss=.4)
    g['tileb']=mat('tileb',(.34,.42,.50),(.23,.28,.36),rnd=.4,edge=.3,moss=.4)
    g['rope']=mat('rope',(.62,.50,.33),edge=0,grime=0,rnd=0,bump=0)
    g['sack']=mat('sack',(.74,.61,.42),(.58,.45,.30),edge=0,rnd=.25)
    g['leaf']=mat('leaf',(.34,.50,.18),(.20,.34,.13),edge=0,rnd=.5,bump=0,grime=.5)
    g['clay']=mat('clay',(.72,.40,.25),(.52,.27,.18),rnd=.3)
    g['dark']=mat('dark',(.05,.04,.05),edge=0,grime=0,rnd=0,bump=0)
    g['glow']=mat('glow',(1,.66,.28),emit=5)
    g['pane']=mat('pane',(1,.60,.24),emit=2.2)
    g['paned']=mat('paned',(.20,.26,.34),(.10,.13,.20),rough=.15,edge=0,grime=0)
    for n,c in dict(red=(.74,.20,.15),blue=(.22,.40,.62),mustard=(.85,.60,.18),green=(.26,.46,.30),cream=(.92,.86,.72),plum=(.46,.24,.36),sky=(.50,.66,.76)).items(): g['c_'+n]=mat('c_'+n,c,edge=0,rnd=.12,grime=.45,ns=2)
    for n,c in dict(red=(.76,.20,.14),blue=(.20,.38,.60),green=(.25,.47,.32),mustard=(.86,.58,.16)).items(): g['s_'+n]=mat('s_'+n,c,edge=0,rnd=0,grime=.4,stripe=((.93,.86,.70),5,0),ns=1.5)
    for n,c in dict(orange=(.95,.50,.12),apple=(.80,.14,.10),lime=(.52,.70,.18),melon=(.30,.50,.18),turnip=(.90,.80,.82),loaf=(.78,.48,.20)).items(): g['f_'+n]=mat('f_'+n,c,edge=0,rnd=.3,rough=.45,grime=.6,aod=.12)
# ---- props
def barrel(x,y,z=0,r=.36,h=.92,lie=False):
    k=('barrel',r,h); lathe([(r*.78,0),(r*.86,.02),(r*.98,h*.3),(r,h*.5),(r*.98,h*.7),(r*.86,h-.02),(r*.80,h),(r*.78,h-.05)],18,k)
    with at(x,y,z+(r if lie else 0),rz=R.uniform(0,6),rx=math.pi/2 if lie else 0):
        add(MESH[k],wood)
        for t in (.14,.34,.66,.86): rr=r*(.86+.14*math.sin(math.pi*t))+.012; cyl(0,0,h*t-.025,rr,.05,iron,n=18)
def crate(x,y,z=0,s=.7,rz=0,fill=None,h=None):
    h=h or s
    with at(x,y,z,rz=rz):
        n=3 if h<.5 else 4; t=.035
        for i in range(n):
            zz=h*(i+.5)/n
            for q in (-1,1): box(0,q*(s/2-t/2),zz,s,t,h/n-.02,wood,bv=.008); box(q*(s/2-t/2),0,zz,t,s-.08,h/n-.02,wood,bv=.008)
        for a in (-1,1):
            for b in (-1,1): box(a*(s/2-.03),b*(s/2+.005),h/2,.09,.05,h,dwood,bv=.008)
        if fill: box(0,0,h*.6,s*.9,s*.9,.02,dark); heap(0,0,h*.8,s*.42,fill)
        else:
            for i in range(4): box(-s/2+s*(i+.5)/4,0,h,s/4-.015,s,.035,wood,bv=.008)
def heap(x,y,z,r,ms,n=None,s=.085):
    for i in range(n or int(26*(r/.3)**2)):
        a=R.uniform(0,6.28); q=math.sqrt(R.random())*r; f=1-(q/r)**2; m=ms[R.randrange(len(ms))] if isinstance(ms,(list,tuple)) else ms
        ball(x+q*math.cos(a),y+q*math.sin(a),z+f*r*.42*R.uniform(.5,1),s*R.uniform(.85,1.15),m,n=8)
def sackp(x,y,z=0,s=1): 
    k='sackm'
    lathe([(.05,0),(.27,.02),(.33,.16),(.31,.34),(.20,.48),(.09,.54),(.12,.60),(.15,.66),(.02,.64)],14,k)
    add(MESH[k],sack,(x,y,z),(R.uniform(-.12,.12),R.uniform(-.12,.12),R.uniform(0,6)),(s,s*R.uniform(.8,1),s))
def pot(x,y,z=0,s=1,plant=True,m=None):
    lathe([(.13,0),(.17,.03),(.22,.2),(.21,.30),(.25,.32),(.25,.37),(.20,.37),(.19,.3)],16,'pot'); add(MESH['pot'],m or clay,(x,y,z),sc=(s,s,s))
    if plant: bush(x,y,z+.42*s,.26*s,60)
def leafmesh():
    if 'leaf' not in MESH: mesh([(0,0,0),(.35,.4,.1),(0,1,-.05),(-.35,.4,.1)],[(0,1,2,3)],key='leaf')
    return MESH['leaf']
def bush(x,y,z,r,n=80,flowers=None):
    for i in range(n):
        d=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*r*R.uniform(.5,1); s=r*R.uniform(.35,.6)
        add(leafmesh(),leaf,(x+d.x,y+d.y,z+d.z*.8),(R.uniform(-1,1),R.uniform(-1,1),R.uniform(0,6.3)),(s,s,s))
        if flowers and R.random()<.22: ball(x+d.x*1.1,y+d.y*1.1,z+d.z*.95,.035,flowers,n=6)
def vine(pts,m=None,dens=26,sp=.16,s=.17):
    curve(pts,.015,dwood)
    for a,b in zip(pts,pts[1:]):
        a,b=V(a),V(b); 
        for i in range(max(1,int((b-a).length*dens))): p=a.lerp(b,R.random()); add(leafmesh(),leaf,(p.x+R.gauss(0,sp),p.y-abs(R.gauss(0,.07)),p.z+R.gauss(0,sp)),(R.uniform(.8,2),R.uniform(-.6,.6),R.uniform(0,6.3)),(s,s*R.uniform(.8,1.3),s))
def lantern(x,y,z,s=1,p=14,hang=.25):
    with at(x,y,z,sc=s):
        if hang: rod((0,0,.36),(0,0,.36+hang),.008,iron,5)
        cyl(0,0,.0,.10,.03,iron,n=6); cyl(0,0,.035,.075,.22,glow,n=6); cyl(0,0,.26,.13,.10,iron,.02,n=6)
        for i in range(6): a=i*math.pi/3; rod((.09*math.cos(a),.09*math.sin(a),.02),(.09*math.cos(a),.09*math.sin(a),.27),.009,iron,4)
        if p: light(0,-.22,.1,p)
def awning(w,d,m,z0,z1,sagk=.07):
    grid(lambda u,v:((u-.5)*w,-v*d,z0+(z1-z0)*v-sagk*math.sin(math.pi*v)-.02*math.sin(u*math.pi*8)*v),40,8,m,.015)
    grid(lambda u,v:((u-.5)*w,-d-.01*v,z1-.02*math.sin(u*math.pi*8)-v*(.13+.07*abs(math.sin(u*math.pi*10)))),80,2,m,.012)
def cloth(w,h,m,x,y,z,rz=0,seed=0):
    ph=R.uniform(0,6)
    with at(x,y,z,rz=rz): grid(lambda u,v:((u-.5)*w*(1-.05*v),.05*math.sin(u*7+ph+v*2)*(.3+v),-v*h-.02*math.sin(u*9+ph)*v),14,8,m,.012)
def laundry(a,b,s,items,m=None):
    curve(sag(a,b,s),.012,rope); a,b=V(a),V(b); rz=math.atan2(b.y-a.y,b.x-a.x)
    n=len(items)
    for i,(w,h,mm) in enumerate(items): t=(i+.7)/(n+.4); p=a.lerp(b,t); cloth(w,h,mm,p.x,p.y,p.z-4*s*t*(1-t),rz)
def lampline(a,b,s,n,p=6,sc=.8):
    curve(sag(a,b,s),.012,rope); a,b=V(a),V(b)
    for i in range(n): t=(i+.5)/n; q=a.lerp(b,t); lantern(q.x,q.y,q.z-4*s*t*(1-t)-.33*sc-.05,sc,p,.06)
def window(x,z,w,h,m,lit=True,shut=None,box_=True,y=0):
    with at(x,y,z):
        box(0,.04,h/2,w,.05,h,pane if lit else paned,bv=0); t=.07
        for q in (-1,1): box(q*w/2,-.03,h/2,t,.12,h+t,m)
        for q in (0,1): box(0,-.03-.02*(1-q),q*h,w+.16,.14+.06*(1-q),t,m)
        box(0,-.01,h/2,.035,.05,h,m,bv=.005)
        for q in (1/3,2/3): box(0,-.01,h*q,w,.05,.03,m,bv=.005)
        if shut:
            for q in (-1,1):
                with at(q*(w/2+.05),-.06,0,rz=q*.28):
                    for i in range(3): box(q*(w/4*(.17+i*.62)+.02),0,h/2,w/6.6,.035,h,shut,bv=.006)
                    for e in (.2,.8): box(q*w*.25,-.03,h*e,w*.46,.02,.06,shut,bv=.005)
        if box_:
            box(0,-.18,-.14,w+.1,.24,.18,wood)
            bush(0,-.2,.05,.15,14); [bush((i-1.5)*w/3.4,-.2,.03,.14,26,[c_red,c_mustard,c_cream][R.randrange(3)]) for i in range(4)]
        if lit: light(0,-.35,h*.5,7)
def door(x,w,h,m,y=0,lit=False):
    with at(x,y,0):
        for i in range(5): box((i-2)*w/5,-.0,h/2,w/5-.012,.07,h,m,bv=.01)
        for q in (-1,1): box(q*(w/2+.06),-.05,h/2,.13,.17,h+.05,dwood)
        box(0,-.06,h+.07,w+.32,.2,.16,dwood)
        for e in (.22,.78): box(0,-.045,h*e,w*.9,.02,.07,iron,bv=.005)
        ball(w*.34,-.09,h*.46,.045,brass,n=8); box(0,-.25,.06,w+.3,.5,.14,stone)
def roof(w,d,rise,m,z,over=.35,rows=9,both=False):
    """ridge along x; front slope faces -y. tiles are real pieces"""
    L=math.hypot(d/2+over,rise*(1+over/(d/2))); ang=math.atan2(rise,d/2); tw=.27; cols=int((w+over*2)/tw)
    if 'tile' not in MESH:
        n=6; vs=[];fs=[]
        for j in (0,1):
            for i in range(n+1): u=i/n-.5; vs.append((u,j-.0,.24*math.cos(u*math.pi)+(.10 if j==0 else 0)))
        for i in range(n): fs.append((i,i+1,n+1+i+1,n+1+i))
        me=mesh(vs,fs,True,key='tile')
    for sgn in ((1,-1) if both else (1,)):
        for r in range(rows):
            t=(r+.0)/rows; 
            for c in range(cols+1):
                x=(c-cols/2)*tw+(tw/2 if r%2 else 0)*.0; dd=-(d/2+over)+t*(d/2+over); zz=z-over*rise/(d/2)+t*rise*(1+over/(d/2))
                if R.random()<.012: continue
                o=add(MESH['tile'],m,(x+R.uniform(-.008,.008),sgn*dd,zz+R.uniform(0,.015)),(sgn*ang,0,R.uniform(-.03,.03)+(0 if sgn>0 else math.pi)),(tw*1.02,L/rows*1.25,tw*.9))
    for c in range(int((w+over*2)/.4)): ob=cyl(-(w/2+over)+c*.4,0,z+rise+.02,.11,.42,m,rot=(0,math.pi/2,0),n=10)
    for q in (-1,1): 
        a=V((q*(w/2+over*.8),-(d/2+over),z-over*rise/(d/2)-.06)); b=V((q*(w/2+over*.8),0,z+rise-.04)); rod(a,b,.075,dwood,6); rod((a.x,-a.y,a.z),b,.075,dwood,6)
def gable(w,d,h,rise,m,x):
    add(mesh([(x,-d/2,h),(x,d/2,h),(x,0,h+rise)],[(0,1,2)]),m)
def stonewall(w,h,y,m,x=0,d=.12,bw=.42,bh=.24):
    for r in range(int(h/bh+.5)):
        xx=-w/2-(bw/2 if r%2 else 0)
        while xx<w/2:
            q=bw*R.uniform(.75,1.25); a=max(xx,-w/2); b=min(xx+q,w/2)
            if b-a>.08: box(x+(a+b)/2,y+R.uniform(-.02,.02),(r+.5)*bh,b-a-.02,d,bh-.02,m,bv=.03)
            xx+=q
def cobbles(x0,x1,y0,y1,zf=lambda x,y:0,s=.30,skip=None):
    add(mesh([(x0,y0,-.05),(x1,y0,-.05),(x1,y1,-.05),(x0,y1,-.05)],[(0,1,2,3)]),mort)
    ny=int((y1-y0)/s)
    import bmesh
    for k in range(5):
        if ('cob',k) not in MESH:
            bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.2,segments=3,affect='EDGES',profile=.55)
            for v in bm.verts: v.co=V((v.co.x+R.gauss(0,.022),v.co.y+R.gauss(0,.022),v.co.z*.5))
            for f in bm.faces: f.smooth=True
            me=bpy.data.meshes.new('cb'); bm.to_mesh(me); bm.free(); MESH[('cob',k)]=me
    for j in range(ny+1):
        x=x0+(s/2 if j%2 else 0)
        while x<x1:
            w=s*R.uniform(.8,1.45); xx=x+w/2; yy=y0+j*s; x+=w
            if skip and skip(xx,yy): continue
            add(MESH[('cob',R.randrange(5))],cob,(xx,yy+R.uniform(-.015,.015),zf(xx,yy)+R.uniform(-.03,.01)),(R.uniform(-.05,.05),R.uniform(-.05,.05),R.uniform(-.06,.06)),(w*.95,s*.95,.3))
def render(path,cam,look,fov,w=960,h=720,spp=96,expo=0,world=((.45,.58,.80),1.0),exr=True,look_='AgX - Medium High Contrast',tr=False,roll=0):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=cam; o.rotation_euler=(V(look)-V(cam)).to_track_quat('-Z','Y').to_euler(); o.rotation_euler.rotate_axis('Z',roll); c.sensor_fit='VERTICAL'; c.angle=math.radians(fov); sc.camera=o
    w_=bpy.data.worlds.new('w'); sc.world=w_; w_.use_nodes=True; bg=w_.node_tree.nodes.get('Background') or w_.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(*world[0],1); bg.inputs[1].default_value=world[1]
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.sample_clamp_indirect=4; cy.caustics_reflective=False; cy.caustics_refractive=False
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.film_transparent=tr; sc.view_settings.view_transform='AgX'
    try: sc.view_settings.look=look_
    except Exception as e: print(e)
    sc.view_settings.exposure=expo; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA' if tr else 'RGB'; sc.render.filepath=path; sc.render.use_persistent_data=False
    bpy.ops.render.render(write_still=True)
def sun(rot,e,c,ang=.02):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=ang; o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=rot; return o
def depthrender(path,far=40):
    """flat depth picture (white near, black far) for sprite sorting and haze"""
    m=bpy.data.materials.new('dz'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); cd=nt.nodes.new('ShaderNodeCameraData'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=far; e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(cd.outputs['View Z Depth'],mr.inputs[0]); nt.links.new(mr.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0])
    sc=bpy.context.scene; bpy.context.view_layer.material_override=m; sc.cycles.samples=4; sc.cycles.use_denoising=False; sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=1
    sc.render.image_settings.color_mode='BW'; sc.render.image_settings.color_depth='16'; sc.render.filepath=path; bpy.ops.render.render(write_still=True); bpy.context.view_layer.material_override=None

def spot(p,t,e,c,ang=30,blend=.35,r=.15):
    l=bpy.data.lights.new('sp','SPOT'); l.energy=e; l.color=c; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new('sp',l); bpy.context.scene.collection.objects.link(o); o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
