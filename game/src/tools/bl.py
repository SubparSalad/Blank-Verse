"""Pre-renders room backgrounds with Blender (Cycles) from the same room text the game reads."""
import bpy,math,random,json,sys,os,time
import numpy as np
from mathutils import Vector as Ve, Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import parse_rooms
from PIL import Image
T=26; PIT=math.radians(40); SI,CO=math.sin(PIT),math.cos(PIT)
OUT=os.path.expanduser('~/bv/art/bg/')
os.makedirs(OUT,exist_ok=True)
M={}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear()
def lin(c): return tuple(max(0,x)**2.2 for x in c)
def mat(name,c,kind='plain',sc=1,c2=None,rough=.85,emit=0,metal=0,cls=0):
    k=(name,tuple(c),kind,sc)
    if k in M: return M[k]
    m=bpy.data.materials.new(name); m['cls']=cls
    try: m.use_nodes=True
    except Exception: pass
    nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; LK=nt.links.new
    o=N('ShaderNodeOutputMaterial'); b=N('ShaderNodeBsdfPrincipled'); LK(b.outputs[0],o.inputs[0]); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    C=(*lin(c),1); D=(*lin(c2 or [x*.72 for x in c]),1)
    if emit: b.inputs['Emission Color'].default_value=C; b.inputs['Emission Strength'].default_value=emit
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); LK(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=(sc,sc,sc)
    def ramp(f,a,b_,p0=.35,p1=.65):
        r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=p0; r.color_ramp.elements[0].color=a; r.color_ramp.elements[1].position=p1; r.color_ramp.elements[1].color=b_; LK(f,r.inputs[0]); return r.outputs[0]
    def bump(h,s):
        u=N('ShaderNodeBump'); u.inputs['Strength'].default_value=s; u.inputs['Distance'].default_value=.08; LK(h,u.inputs['Height']); LK(u.outputs[0],b.inputs['Normal'])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=5; LK(mp.outputs[0],n.inputs['Vector'])
    if kind=='plain': LK(ramp(n.outputs[0],D,C,.25,.6),b.inputs['Base Color']); bump(n.outputs[0],.25)
    elif kind=='flat': b.inputs['Base Color'].default_value=C
    elif kind=='brick' or kind=='slab':
        t=N('ShaderNodeTexBrick'); LK(mp.outputs[0],t.inputs['Vector']); t.inputs['Color1'].default_value=C; t.inputs['Color2'].default_value=tuple(x*.78 for x in C[:3])+(1,); t.inputs['Mortar'].default_value=tuple(x*.35 for x in C[:3])+(1,); t.inputs['Scale'].default_value=1; t.inputs['Mortar Size'].default_value=.03; t.inputs['Brick Width'].default_value=1.0 if kind=='slab' else .5; t.inputs['Row Height'].default_value=1.0 if kind=='slab' else .25
        if kind=='slab': t.offset=0 if hasattr(t,'offset') else 0
        x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=.6; LK(t.outputs[0],x.inputs[6]); LK(ramp(n.outputs[0],(.45,.45,.5,1),(1,1,1,1),.3,.6),x.inputs[7]); LK(x.outputs[2],b.inputs['Base Color']); bump(t.outputs[0],.5)
    elif kind=='cobble':
        v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=2.6; LK(mp.outputs[0],v.inputs['Vector']); r=ramp(v.outputs['Distance'],C,tuple(x*.30 for x in C[:3])+(1,),.32,.62); x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=.55; LK(r,x.inputs[6]); LK(v.outputs['Color'],x.inputs[7]); y=N('ShaderNodeHueSaturation'); y.inputs['Saturation'].default_value=.35; y.inputs['Value'].default_value=1.55; LK(x.outputs[2],y.inputs['Color']); LK(y.outputs[0],b.inputs['Base Color']); bump(r,.6)
    elif kind=='plank':
        w=N('ShaderNodeTexBrick'); LK(mp.outputs[0],w.inputs['Vector']); w.inputs['Color1'].default_value=C; w.inputs['Color2'].default_value=D; w.inputs['Mortar'].default_value=tuple(x*.25 for x in C[:3])+(1,); w.inputs['Scale'].default_value=1; w.inputs['Brick Width'].default_value=3; w.inputs['Row Height'].default_value=.3; w.inputs['Mortar Size'].default_value=.02
        x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=.5; LK(w.outputs[0],x.inputs[6]); n.inputs['Scale'].default_value=3; LK(ramp(n.outputs[0],(.4,.4,.4,1),(1,1,1,1),.3,.6),x.inputs[7]); LK(x.outputs[2],b.inputs['Base Color']); bump(w.outputs[0],.4)
    elif kind=='grass':
        n.inputs['Scale'].default_value=9; n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=.9; LK(mp.outputs[0],n2.inputs['Vector']); x=N('ShaderNodeMix'); x.data_type='RGBA'; LK(n2.outputs[0],x.inputs[0]); LK(ramp(n.outputs[0],D,C,.35,.6),x.inputs[6]); LK(ramp(n.outputs[0],C,(*lin([min(1,c[0]*1.18+.08),min(1,c[1]*1.05+.03),c[2]]),1),.4,.7),x.inputs[7]); LK(x.outputs[2],b.inputs['Base Color']); bump(n.outputs[0],.7)
    elif kind=='sand':
        w=N('ShaderNodeTexWave'); w.inputs['Scale'].default_value=.9; w.inputs['Distortion'].default_value=7; LK(mp.outputs[0],w.inputs['Vector']); LK(ramp(n.outputs[0],D,C,.2,.55),b.inputs['Base Color']); bump(w.outputs[1],.18)
    elif kind=='plate':
        t=N('ShaderNodeTexBrick'); LK(mp.outputs[0],t.inputs['Vector']); t.inputs['Color1'].default_value=C; t.inputs['Color2'].default_value=tuple(x*.82 for x in C[:3])+(1,); t.inputs['Mortar'].default_value=tuple(x*.2 for x in C[:3])+(1,); t.inputs['Scale'].default_value=1; t.inputs['Brick Width'].default_value=1; t.inputs['Row Height'].default_value=1; t.inputs['Mortar Size'].default_value=.025; x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=.75; LK(t.outputs[0],x.inputs[6]); LK(ramp(n.outputs[0],(.45,.32,.25,1),(1,1,1,1),.34,.52),x.inputs[7]); LK(x.outputs[2],b.inputs['Base Color']); bump(t.outputs[0],.6)
    elif kind=='roof':
        w=N('ShaderNodeTexBrick'); LK(mp.outputs[0],w.inputs['Vector']); w.inputs['Color1'].default_value=C; w.inputs['Color2'].default_value=D; w.inputs['Mortar'].default_value=tuple(x*.3 for x in C[:3])+(1,); w.inputs['Scale'].default_value=1; w.inputs['Brick Width'].default_value=.34; w.inputs['Row Height'].default_value=.3; w.inputs['Mortar Size'].default_value=.03; LK(w.outputs[0],b.inputs['Base Color']); bump(w.outputs[0],.8)
    elif kind=='water':
        n.inputs['Scale'].default_value=2.2; n.inputs['Distortion'].default_value=1.5; LK(ramp(n.outputs[0],D,C,.35,.62),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.18; bump(n.outputs[0],.35)
    elif kind=='stripe':
        w=N('ShaderNodeTexWave'); w.inputs['Scale'].default_value=.8; LK(mp.outputs[0],w.inputs['Vector']); LK(ramp(w.outputs[1],C,D,.49,.51),b.inputs['Base Color'])
    elif kind=='pad':
        v=N('ShaderNodeTexVoronoi'); v.distance='CHEBYCHEV'; v.inputs['Randomness'].default_value=0; v.inputs['Scale'].default_value=1.6; LK(mp.outputs[0],v.inputs['Vector']); r=ramp(v.outputs['Distance'],C,tuple(x*.4 for x in C[:3])+(1,),.3,.52); LK(r,b.inputs['Base Color']); bump(r,1)
    M[k]=m; return m
class G: pass
def obj(vs,fs,m,smooth=False,bev=0,loc=None,rot=0):
    me=bpy.data.meshes.new('o'); me.from_pydata([tuple(v) for v in vs],[],fs); me.update(); me.materials.append(m)
    o=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(o)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'
    if loc is not None: o.location=loc
    if rot: o.rotation_euler=(0,0,rot)
    return o
def box(x,y,z,w,d,h,m,rot=0,bev=.03,taper=1):
    """centre x,y; bottom z"""
    a,b=w/2,d/2; v=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a*taper,-b*taper,h),(a*taper,-b*taper,h),(a*taper,b*taper,h),(-a*taper,b*taper,h)]
    return obj(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,bev=bev,loc=(x,y,z),rot=rot)
def cyl(x,y,z,r,h,m,r2=None,n=20,axis=None,smooth=True):
    r2=r if r2 is None else r2; v=[];f=[]
    for i in range(n): a=2*math.pi*i/n; v.append((math.cos(a)*r,math.sin(a)*r,0)); v.append((math.cos(a)*r2,math.sin(a)*r2,h))
    for i in range(n): j=(i+1)%n; f.append((2*i,2*j,2*j+1,2*i+1))
    f.append(tuple(2*i+1 for i in range(n))); f.append(tuple(2*i for i in reversed(range(n))))
    o=obj(v,f,m,loc=(x,y,z)); 
    if smooth: o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons])
    if axis is not None: o.rotation_mode='QUATERNION'; o.rotation_quaternion=Ve(axis).to_track_quat('Z','Y')
    return o
def rod(a,b,r,m,r2=None,n=10): a,b=Ve(a),Ve(b); return cyl(a.x,a.y,a.z,r,(b-a).length,m,r2,n,axis=b-a)
def sph(x,y,z,r,m,sz=1,sx=1,sy=1,n=16):
    v=[];f=[];nv=n//2
    for j in range(nv+1):
        p=math.pi*j/nv
        for i in range(n): a=2*math.pi*i/n; v.append((math.sin(p)*math.cos(a)*r*sx,math.sin(p)*math.sin(a)*r*sy,math.cos(p)*r*sz))
    for j in range(nv):
        for i in range(n): k=(i+1)%n; f.append((j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k))
    return obj(v,f,m,True,loc=(x,y,z))
def sheet(P,m,rep=0): return obj(P,[tuple(range(len(P)))],m)
def light(x,y,z,c,e,r=.2):
    l=bpy.data.lights.new('p','POINT'); l.color=lin(c); l.energy=e; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=(x,y,z); bpy.context.collection.objects.link(o)
# colours
WOODC=(.62,.42,.27); BR=(.86,.66,.34); EN=(.9,.88,.8); BZ=(.36,.52,.46); STONE=(.68,.65,.62); IRON=(.38,.38,.42)
def wood(): return mat('wood',WOODC,'plank',1)
def dwood(): return mat('dwood',(.42,.28,.2),'plank',1)
def brass(): return mat('brass',BR,'plate',1,rough=.42,metal=.55)
def enam(): return mat('enam',EN,'plate',1,rough=.45)
def bronz(): return mat('bronze',BZ,'plate',1,rough=.5,metal=.5)
def iron(): return mat('iron',IRON,'plate',1.4,rough=.5,metal=.5)
def leaf(c=(.36,.55,.27)): return mat('leaf',c,'grass',2.2,cls=3)
def glow(c=(1,.82,.45),e=6): return mat('glow',c,'flat',emit=e,cls=2)
def cloth(c): return mat('cloth',c,'plain',2)
def stone(c=STONE,k='brick'): return mat('stone',c,k,1)
rnd=random.Random(1)
# ---------------- props: f(x,y,z,args)  (x,y centre in Blender axes)
def house(x,y,z,w=5,d=4,h=3.4,wall=(.86,.76,.62),roof=(.7,.32,.24),door=.5,flat=0,win=1,style='plaster',seed=0,front=1):
    r=random.Random(seed+int(x*7+y*13)); wm=mat('wall',wall,'plain' if style=='plaster' else style,1.2); tm=mat('trim',[c*.55 for c in WOODC] if style=='plaster' else [c*.7 for c in wall],'plank')
    box(x,y,z,w,d,h,wm,bev=.04); box(x,y,z,w+.12,d+.12,.35,stone((.5,.47,.45)),bev=.03)
    if flat: box(x,y,z+h,w+.25,d+.25,.22,mat('trimw',[min(1,c*1.05) for c in wall],'plain'),bev=.04); [box(x+a*(w/2),y,z+h+.2,.16,d+.25,.35,wm) for a in(-1,1)]; [box(x,y+a*(d/2),z+h+.2,w+.25,.16,.35,wm) for a in(-1,1)]
    else:
        rm=mat('roof',roof,'roof',1); o=.35; rh=min(d,w)*.36+.3
        if w>=d:
            for s in(-1,1): 
                P=[(x-w/2-o,y+s*(d/2+o),z+h-.12),(x+w/2+o,y+s*(d/2+o),z+h-.12),(x+w/2+o,y,z+h+rh),(x-w/2-o,y,z+h+rh)]; Ob=sheet(P,rm); q=Ob.modifiers.new('s','SOLIDIFY'); q.thickness=.14
            for s in(-1,1): sheet([(x+s*w/2,y-d/2,z+h),(x+s*w/2,y+d/2,z+h),(x+s*w/2,y,z+h+rh)],wm)
            rod((x-w/2-o,y,z+h+rh),(x+w/2+o,y,z+h+rh),.1,rm)
        else:
            for s in(-1,1):
                P=[(x+s*(w/2+o),y-d/2-o,z+h-.12),(x+s*(w/2+o),y+d/2+o,z+h-.12),(x,y+d/2+o,z+h+rh),(x,y-d/2-o,z+h+rh)]; Ob=sheet(P,rm); q=Ob.modifiers.new('s','SOLIDIFY'); q.thickness=.14
            for s in(-1,1): sheet([(x-w/2,y+s*d/2,z+h),(x+w/2,y+s*d/2,z+h),(x,y+s*d/2,z+h+rh)],wm)
            rod((x,y-d/2-o,z+h+rh),(x,y+d/2+o,z+h+rh),.1,rm)
        cx=x+r.choice((-1,1))*w*.28; box(cx,y+d*.1,z+h+rh*.3,.55,.55,rh*.7+.7,stone((.58,.42,.36)))
    fy=y-d/2
    if style=='plaster' and not flat:
        for a in(-1,1): box(x+a*(w/2-.08),fy-.01,z,.18,.1,h,tm,bev=0)
        box(x,fy-.01,z+h-.2,w,.1,.18,tm,bev=0); 
        if h>3: box(x,fy-.01,z+h*.52,w,.1,.13,tm,bev=0)
    dx=None
    if door>=0:
        dx=x-w/2+w*door; dm=mat('door',r.choice(((.45,.28,.2),(.3,.42,.45),(.5,.25,.22))),'plank',1); box(dx,fy-.03,z,1.15,.12,2.35,tm); box(dx,fy-.08,z+.05,.92,.1,2.15,dm); sph(dx+.3,fy-.16,z+1.1,.06,brass()); box(dx,fy-.35,z,1.3,.6,.14,stone())
    if win:
        n=max(1,int(w/1.7)); 
        for lv in((h*.36,) if h<3 else (h*.34,h*.68)):
            for i in range(n):
                wx=x-w/2+(i+.5)*w/n
                if dx is not None and lv<h*.5 and abs(wx-dx)<1.05: continue
                lit=r.random()<G.night; gm=glow((1,.78,.4),3) if lit else mat('glass',(.35,.47,.56),'flat',rough=.15)
                box(wx,fy-.02,z+lv,.82,.1,.86,tm); box(wx,fy-.06,z+lv+.09,.62,.08,.68,gm,bev=0); box(wx,fy-.1,z+lv+.09,.05,.05,.68,tm,bev=0)
                if r.random()<.5 and not flat: box(wx,fy-.2,z+lv-.14,.86,.25,.16,wood()); [sph(wx-.3+j*.2,fy-.22,z+lv+.08,.12,mat('fl',r.choice(((.85,.3,.3),(.95,.8,.35),(.8,.45,.7))),'flat')) for j in range(4)]
                elif r.random()<.5: [box(wx+s*.55,fy-.05,z+lv+.02,.24,.07,.8,mat('shut',r.choice(((.35,.5,.45),(.5,.35,.3))),'plank'),bev=0) for s in(-1,1)]
def tree(x,y,z,s=1,c=(.36,.55,.27),dead=0):
    r=random.Random(int(x*31+y*17)); rod((x,y,z),(x+.1*s,y,z+1.7*s),.2*s,dwood(),.13*s)
    if dead: [rod((x+.08*s,y,z+(.9+.25*i)*s),(x+math.cos(i*2.1)*.9*s,y+math.sin(i*2.1)*.6*s,z+(1.7+.35*i)*s),.09*s,dwood(),.02*s) for i in range(4)]; return
    for i in range(9): a=i*2.4; q=.0 if i==0 else .62; sph(x+math.cos(a)*q*s,y+math.sin(a)*q*s,z+(2.3+.55*r.random()+(0 if i else .5))*s,(.62+.2*r.random())*s,leaf(c),n=10)
def pine(x,y,z,s=1): rod((x,y,z),(x,y,z+1*s),.16*s,dwood()); [cyl(x,y,z+(.6+.65*i)*s,(1.0-.22*i)*s,1.1*s,leaf((.25,.45,.32)),.05,10,smooth=False) for i in range(4)]
def bush(x,y,z,s=1,c=(.36,.55,.27)): [sph(x+math.cos(i*2.2)*.28*s,y+math.sin(i*2.2)*.2*s,z+.3*s,.36*s,leaf(c),n=10) for i in range(4)]
def barrel(x,y,z): cyl(x,y,z,.33,.5,wood(),.4); cyl(x,y,z+.45,.4,.45,wood(),.33); [cyl(x,y,z+q,.405,.07,iron()) for q in(.2,.68)]
def crate(x,y,z,s=.85): box(x,y,z,s,s,s,wood(),rot=(x*3.7)%.5-.25); 
def crates(x,y,z): crate(x-.4,y,z); crate(x+.5,y+.1,z,.75); crate(x,y,z+.85,.7)
def stall(x,y,z,c=(.75,.28,.24)):
    box(x,y-.1,z,2.5,.9,.95,wood()); [rod((x+a*1.25,y+b*.75,z),(x+a*1.25,y+b*.75,z+(2.5 if b>0 else 2.1)),.05,dwood()) for a in(-1,1) for b in(-1,1)]
    o=sheet([(x-1.45,y-1.05,z+2.0),(x+1.45,y-1.05,z+2.0),(x+1.45,y+.95,z+2.65),(x-1.45,y+.95,z+2.65)],mat('aw',c,'stripe',2.2,(.93,.9,.82))); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.05
    r=random.Random(int(x*5)); [sph(x-1.05+i*.23,y-.25+.22*(i%2),z+1.03,.13,mat('fr',r.choice(((.9,.55,.2),(.8,.22,.2),(.45,.65,.25),(.92,.8,.4))),'flat',rough=.4),n=10) for i in range(10)]
def lamp(x,y,z,lit=1): rod((x,y,z),(x,y,z+2.7),.06,iron()); cyl(x,y,z,.18,.2,iron(),.1); box(x,y,z+2.65,.34,.34,.45,glow() if lit else mat('gl',(.8,.8,.7),'flat')); cyl(x,y,z+3.1,.3,.22,iron(),.03,8); light(x,y-.1,z+2.5,(1,.75,.4),(60+140*G.night)*lit)
def well(x,y,z):
    n=12; [box(x+math.cos(2*math.pi*i/n)*.72,y+math.sin(2*math.pi*i/n)*.72,z,.42,.26,.75,bronz(),rot=2*math.pi*i/n+math.pi/2) for i in range(n)]; cyl(x,y,z+.3,.62,.05,mat('dk',(.08,.14,.2),'water',2,(.05,.08,.12),cls=1)); cyl(x,y,z,1.0,.12,stone())
    [rod((x+s*.78,y,z),(x+s*.78,y,z+1.9),.07,dwood()) for s in(-1,1)]; rod((x-.95,y,z+1.85),(x+.95,y,z+1.85),.07,dwood()); cyl(x,y,z+1.25,.2,.34,bronz(),.1); sph(x,y,z+1.22,.07,brass())
def fountain(x,y,z): cyl(x,y,z,1.7,.5,stone(),n=24); cyl(x,y,z+.42,1.5,.1,mat('wt',(.4,.65,.75),'water',1,(.25,.5,.65),cls=1),n=24); cyl(x,y,z,.28,1.5,stone()); cyl(x,y,z+1.4,.8,.22,stone(),.9); cyl(x,y,z+1.6,.75,.05,mat('wt',(.4,.65,.75),'water',1,(.25,.5,.65),cls=1)); sph(x,y,z+1.85,.25,stone())
def bench(x,y,z): box(x,y,z+.42,1.6,.45,.1,wood()); [box(x+s*.6,y,z,.12,.4,.42,iron()) for s in(-1,1)]; box(x,y+.22,z+.55,1.6,.07,.45,wood())
def table(x,y,z,w=1.8,d=1.1): box(x,y,z+.72,w,d,.1,wood()); [box(x+a*(w/2-.12),y+b*(d/2-.12),z,.12,.12,.72,dwood()) for a in(-1,1) for b in(-1,1)]; cyl(x-.3,y,z+.82,.13,.05,enam()); cyl(x+.35,y+.1,z+.82,.07,.18,mat('cup',(.5,.35,.25),'flat'))
def chair(x,y,z,r=0): box(x,y,z+.42,.5,.5,.08,wood()); [box(x+a*.2,y+b*.2,z,.07,.07,.42,dwood()) for a in(-1,1) for b in(-1,1)]; box(x-math.sin(r)*.22,y+math.cos(r)*.22,z+.5,.5 if abs(math.cos(r))>.5 else .07,.07 if abs(math.cos(r))>.5 else .5,.6,wood())
def longtable(x,y,z,w=8): box(x,y,z+.72,w,1.25,.12,wood()); [box(x+i,y,z,.14,.9,.72,dwood()) for i in np.linspace(-w/2+.4,w/2-.4,4)]; r=random.Random(3); [cyl(x-w/2+.5+i*.62,y+(.3 if i%2 else -.3),z+.84,.16,.05,enam()) for i in range(int((w-.6)/.62))]; [cyl(x-w/2+.8+i*1.4,y,z+.84,.14,.26,brass()) for i in range(int(w/1.4))]; [box(x,y+s*1.0,z+.36,w-.4,.35,.1,wood()) for s in(-1,1)]
def bed(x,y,z,c=(.5,.32,.36)): box(x,y,z,1.25,2.2,.38,wood()); box(x,y-.08,z+.38,1.15,2.0,.2,cloth((.92,.9,.84)),bev=.08); box(x,y-.4,z+.5,1.22,1.4,.14,cloth(c),bev=.07); box(x,y+.8,z+.55,.85,.4,.16,cloth((.97,.96,.9)),bev=.07); box(x,y+1.08,z,1.3,.12,1.15,dwood())
def shelf(x,y,z,w=1.8,h=2.5):
    box(x,y,z,w,.5,h,dwood()); r=random.Random(int(x*9+y)); 
    for lv in range(int(h/.6)):
        box(x,y-.22,z+.12+lv*.6,w-.16,.12,.5,mat('dkk',(.12,.08,.08),'flat'),bev=0); q=x-w/2+.14
        while q<x+w/2-.2: b=.07+.08*r.random(); box(q+b/2,y-.24,z+.12+lv*.6,b*.9,.2,.3+.15*r.random(),mat('bk',r.choice(((.6,.22,.2),(.25,.35,.55),(.3,.45,.3),(.75,.6,.35),(.45,.3,.45))),'flat'),bev=0); q+=b
def counter(x,y,z,w=3): box(x,y,z,w,.8,1.0,wood()); box(x,y,z+1.0,w+.15,.95,.1,dwood())
def stove(x,y,z): box(x,y,z,1.4,.9,1.1,iron()); box(x,y-.44,z+.25,.7,.1,.5,glow((1,.5,.2),5)); cyl(x-.3,y,z+1.1,.28,.4,iron()); rod((x+.4,y+.2,z+1.1),(x+.4,y+.2,z+3.4),.13,iron()); light(x,y-.9,z+.6,(1,.5,.2),30)
def rug(x,y,z,w=3,d=2,c=(.6,.25,.25)): box(x,y,z,w,d,.03,cloth([q*.6 for q in c]),bev=0); box(x,y,z+.01,w-.25,d-.25,.03,cloth(c),bev=0); box(x,y,z+.02,w-.8,d-.8,.03,mat('rg',(.85,.68,.4),'pad',1.2,c),bev=0)
def pillar(x,y,z,h=4,c=STONE): cyl(x,y,z,.42,h,stone(c,'plain'),.36); cyl(x,y,z,.55,.3,stone(c,'plain')); cyl(x,y,z+h-.3,.4,.3,stone(c,'plain'),.58)
def banner(x,y,z,c=(.3,.35,.6),h=3): rod((x-.5,y,z+h),(x+.5,y,z+h),.04,brass()); sheet([(x-.42,y-.02,z+h),(x+.42,y-.02,z+h),(x+.42,y-.02,z+h-1.7),(x,y-.02,z+h-2.1),(x-.42,y-.02,z+h-1.7)],cloth(c)); sph(x,y-.02,z+h-.9,.2,brass(),sy=.2)
def statue(x,y,z,c=(.72,.7,.68)): m=stone(c,'plain'); box(x,y,z,1.2,1.2,.9,stone(c)); cyl(x,y,z+.9,.42,1.3,m,.26); sph(x,y,z+2.65,.24,m); cyl(x,y,z+2.0,.3,.5,m,.34); rod((x+.45,y-.1,z+.9),(x+.45,y-.1,z+3.2),.05,m); rod((x+.25,y,z+2.4),(x+.45,y-.1,z+1.9),.1,m)
def fence(x,y,z,w=1): [box(x+q,y,z,.1,.1,.9,wood()) for q in np.arange(-w/2+.1,w/2,.45)]; [box(x,y,z+h,w,.06,.1,wood()) for h in(.35,.7)]
def rock(x,y,z,s=1,c=(.55,.5,.47)):
    r=random.Random(int(x*11+y*7)); [sph(x+(r.random()-.5)*.6*s,y+(r.random()-.5)*.5*s,z+.18*s,(.35+.3*r.random())*s,mat('rock',c,'plain',1.5),sz=.8,n=8) for _ in range(4)]
def hulk(x,y,z,s=1,am=0):
    b=brass(); e=mat('rust',(.62,.45,.33),'plate',1,rough=.7,metal=.3); R=random.Random(int(x+y*3))
    for i in range(6):
        a=(i-2.5)*.95*s
        for sd in(-1,1): rod((x+a,y+sd*.5*s,z-.2),(x+a+.1,y+sd*1.5*s,z+1.6*s),.15*s,e); rod((x+a+.1,y+sd*1.5*s,z+1.6*s),(x+a+.15,y+sd*1.05*s,z+(3.1+.4*R.random())*s),.13*s,e,.08*s)
        if i<5 and i%3!=1: box(x+a+.47*s,y+1.35*s,z+.1,.9*s,.1,1.7*s,b)
        if i<5 and i%2==0: box(x+a+.47*s,y-.95*s,z,.9*s,.1,.7*s,b)
    rod((x-2.8*s,y,z+.25*s),(x+2.8*s,y,z+.25*s),.24*s,e); box(x+3.1*s,y,z,1.2*s,1.9*s,1.8*s,b,rot=.15); sph(x+3.6*s,y-.5*s,z+1.3*s,.34*s,mat('eye',(.25,.3,.35),'flat',rough=.1))
def wreckhut(x,y,z,w=4,d=3.4,h=2.7):
    e=mat('rust',(.66,.5,.38),'plate',1,rough=.7,metal=.2); box(x,y,z,w,d,h,e); 
    n=9
    P=[(x+math.cos(math.pi*i/n)*(w/2+.2),z+h+math.sin(math.pi*i/n)*1.25) for i in range(n+1)]
    for i in range(n): o=sheet([(P[i][0],y-d/2-.3,P[i][1]),(P[i+1][0],y-d/2-.3,P[i+1][1]),(P[i+1][0],y+d/2+.2,P[i+1][1]),(P[i][0],y+d/2+.2,P[i][1])],brass() if i%3 else e); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.1
    sheet([(p[0],y-d/2,p[1]) for p in P],mat('rust2',(.55,.42,.34),'plate',1)); fy=y-d/2; box(x,fy-.04,z,1.2,.12,2.2,iron()); box(x,fy-.1,z+.05,.95,.1,2.0,wood()); 
    for s in(-1,1): cyl(x+s*w*.33,fy-.05,z+1.6,.34,.14,brass(),axis=(0,-1,0)); cyl(x+s*w*.33,fy-.12,z+1.6,.25,.12,glow((1,.78,.4),2.5) if G.night else mat('glass',(.35,.47,.56),'flat',rough=.15),axis=(0,-1,0))
    rod((x+w*.3,y,z+h+.6),(x+w*.3,y,z+h+2.2),.14,iron())
def crane(x,y,z): rod((x-.6,y,z),(x,y,z+5),.12,dwood()); rod((x+.6,y,z),(x,y,z+5),.12,dwood()); rod((x,y+.8,z),(x,y,z+5),.12,dwood()); rod((x-1.2,y,z+3.4),(x+2.8,y-.4,z+6),.12,wood()); rod((x+2.7,y-.4,z+5.9),(x+2.7,y-.4,z+2.4),.03,iron()); box(x+2.7,y-.4,z+1.6,1.0,.2,.9,brass(),rot=.4)
def boat(x,y,z,c=(.35,.45,.55)):
    w=mat('hull',c,'plank'); n=8; 
    for s in(-1,1):
        P=[(x+(i/n-.5)*4,y+s*.75*math.sin(math.pi*min(1,.12+i/n*.88)),z) for i in range(n+1)]
        for i in range(n): a,b=P[i],P[i+1]; sheet([(a[0],y+(a[1]-y)*.5,z),(b[0],y+(b[1]-y)*.5,z),(b[0],b[1],z+.75+(.3 if i>5 else 0)),(a[0],a[1],z+.75)],w)
    box(x,y,z+.06,3.2,.7,.06,wood(),bev=0); [box(x+a,y,z+.4,.3,1.1,.07,wood()) for a in(-.8,.6)]
def ship(x,y,z,s=1): 
    w=mat('hull2',(.45,.32,.24),'plank')
    n=10
    for sd in(-1,1):
        for i in range(n):
            f=lambda t:(x+(t-.5)*9*s,1.5*s*math.sin(math.pi*min(1,.15+t*.85))); a,b=f(i/n),f((i+1)/n); sheet([(a[0],y+sd*a[1]*.4,z-1),(b[0],y+sd*b[1]*.4,z-1),(b[0],y+sd*b[1],z+.9*s),(a[0],y+sd*a[1],z+.9*s)],w)
    rod((x,y,z),(x+.6,y,z+6*s),.16*s,wood()); rod((x-1.6*s,y,z+4*s),(x+2.4*s,y,z+4.3*s),.09*s,wood())
def tent(x,y,z,c=(.8,.7,.5)): 
    for s in(-1,1): sheet([(x-1.4,y+s*1.1,z),(x+1.4,y+s*1.1,z),(x+1.4,y,z+1.9),(x-1.4,y,z+1.9)],cloth(c))
    sheet([(x+1.4,y-1.1,z),(x+1.4,y+1.1,z),(x+1.4,y,z+1.9)],cloth([q*.7 for q in c]))
def fire(x,y,z): [rod((x+math.cos(i)*.4,y+math.sin(i)*.4,z+.05),(x-math.cos(i)*.1,y-math.sin(i)*.1,z+.4),.08,dwood()) for i in range(0,6)]; [rock(x+math.cos(i*.7)*.7,y+math.sin(i*.7)*.7,z,.3) for i in range(9)]; cyl(x,y,z+.1,.26,.75,glow((1,.55,.2),7),.02,8); light(x,y,z+.9,(1,.55,.25),260,.4)
def gear(x,y,z,r=1.4,flat=0):
    m=brass(); n=12; o=[cyl(x,y,z+(.0 if flat else r+.1),r*.86,.24,m,axis=(0,-1,0) if not flat else None,n=24)]
    for i in range(n):
        a=2*math.pi*i/n; 
        if flat: box(x+math.cos(a)*r*.92,y+math.sin(a)*r*.92,z,.3*r,.24*r,.24,m,rot=a)
        else: q=box(0,0,0,.24*r,.24,.3*r,m); q.location=(x+math.cos(a)*r*.8,y-.12,z+r+.1+math.sin(a)*r*.8); q.rotation_euler=(0,math.pi/2-a,0)
    if flat: cyl(x,y,z+.24,r*.28,.2,iron())
    else: cyl(x,y-.2,z+r+.1,r*.28,.2,iron(),axis=(0,-1,0))
def pipe(x,y,z,h=4,r=.24): cyl(x,y,z,r,h,brass()); [cyl(x,y,z+q,r*1.3,.16,iron()) for q in np.arange(.3,h,1.3)]
def boiler(x,y,z): cyl(x,y,z,.95,2.6,brass(),n=24); sph(x,y,z+2.6,.95,brass(),sz=.5); [cyl(x,y,z+q,1.0,.14,iron(),n=24) for q in(.3,1.3,2.3)]; cyl(x,y-.9,z+1.7,.22,.12,enam(),axis=(0,-1,0)); box(x,y-.93,z+.55,.6,.12,.45,glow((1,.5,.2),4)); light(x,y-1.6,z+.8,(1,.5,.2),40)
def console(x,y,z): box(x,y,z,1.8,.7,1.0,enam()); sheet([(x-.9,y-.4,z+1.0),(x+.9,y-.4,z+1.0),(x+.9,y+.35,z+1.45),(x-.9,y+.35,z+1.45)],brass()); [sph(x-.6+i*.3,y-.15,z+1.2,.07,glow(((1,.4,.3),(1,.8,.4),(.5,1,.7))[i%3],3),n=8) for i in range(5)]
def bigchair(x,y,z,c=(.5,.2,.2)): box(x,y,z,1.2,1.1,.6,dwood()); box(x,y-.05,z+.6,1.0,.9,.15,cloth(c),bev=.06); box(x,y+.5,z+.5,1.2,.18,1.9,dwood()); box(x,y+.4,z+.75,.9,.08,1.45,cloth(c),bev=.05); [box(x+s*.55,y,z+.6,.14,.9,.45,dwood()) for s in(-1,1)]
def rwindow(x,y,z,r=1.4,c=(.75,.88,.98),e=2.5): cyl(x,y,z,r+.2,.25,brass(),axis=(0,-1,0),n=28); cyl(x,y-.12,z,r,.18,glow(c,e),axis=(0,-1,0),n=28); [box(x,y-.34,z-r,.08,.06,2*r,brass(),bev=0),box(x,y-.34,z-.04,2*r,.06,.08,brass(),bev=0)]
def roundtable(x,y,z,cake=0): cyl(x,y,z+.75,.95,.08,cloth((.95,.93,.88)),n=24); cyl(x,y,z+.1,.9,.66,cloth((.92,.9,.85)),.95,n=24); [cyl(x+math.cos(i*1.05)*.65,y+math.sin(i*1.05)*.65,z+.83,.15,.03,enam()) for i in range(6)]; 
def cake(x,y,z): roundtable(x,y,z); w=cloth((.98,.94,.9)); [cyl(x,y,z+.83+i*.42,.62-.17*i,.42,w,n=24) for i in range(3)]; [cyl(x,y,z+.83+i*.42,.65-.17*i,.07,mat('ic',(.9,.55,.6),'flat'),n=24) for i in range(3)]; sph(x,y,z+2.2,.1,brass())
def bellp(x,y,z,s=1): cyl(x,y,z+1.6*s,.85*s,.9*s,bronz(),.5*s,n=24); sph(x,y,z+2.5*s,.5*s,bronz(),sz=.6); sph(x,y,z+1.55*s,.2*s,brass()); [rod((x+a*1.2*s,y,z),(x+a*1.0*s,y,z+3.2*s),.12*s,dwood()) for a in(-1,1)]; rod((x-1.2*s,y,z+3.1*s),(x+1.2*s,y,z+3.1*s),.13*s,dwood())
def pipeorgan(x,y,z): [cyl(x-.9+i*.3,y,z+.5,.12,1.6+.9*math.sin(i*.6),bronz(),.13) for i in range(7)]; box(x,y-.1,z,2.3,.6,.6,dwood()); cyl(x,y-.45,z+.6,.32,.25,brass(),.2,axis=(0,-1,.4))
def conveyor(x,y,z,w=3): box(x,y,z,w,.95,.4,iron()); box(x,y,z+.4,w,.75,.06,mat('belt',(.25,.23,.25),'stripe',3,(.35,.32,.33)),bev=0); [cyl(x+i,y-.48,z+.2,.14,.06,brass(),axis=(0,-1,0)) for i in np.arange(-w/2+.3,w/2,.6)]
def case(x,y,z): box(x,y,z,1.3,.9,.85,dwood()); box(x,y,z+.85,1.2,.8,.9,mat('gls',(.7,.82,.86),'flat',rough=.1),bev=0) if 0 else None; [rod((x+a*.6,y+b*.4,z+.85),(x+a*.6,y+b*.4,z+1.7),.03,brass()) for a in(-1,1) for b in(-1,1)]; box(x,y,z+1.68,1.3,.9,.06,brass()); sph(x,y,z+1.15,.24,enam()); box(x,y,z+.86,.6,.4,.1,cloth((.5,.2,.25)))
def furnace(x,y,z): box(x,y,z,3,1.6,2.8,stone((.42,.32,.3))); cyl(x,y-.7,z+1.0,.8,.25,iron(),axis=(0,-1,0),n=20); cyl(x,y-.8,z+1.0,.62,.25,glow((1,.45,.15),8),axis=(0,-1,0),n=20); cyl(x,y,z+2.8,.6,2.2,stone((.42,.32,.3)),.45); light(x,y-2,z+1.2,(1,.45,.2),300,.5)
def cannon(x,y,z): rod((x-.9,y+.2,z+.6),(x+1.1,y-.3,z+1.0),.24,iron(),.17); [cyl(x-.2,y+s*.5,z+.5,.5,.12,dwood(),axis=(0,1,0)) for s in(-1,1)]; box(x-.6,y+.1,z+.25,1.2,.3,.25,dwood())
def spikes(x,y,z,w=3): [rod((x+q,y-.5,z),(x+q+.1,y+.4,z+1.4),.07,dwood(),.02) for q in np.arange(-w/2,w/2,.42)]; rod((x-w/2,y,z+.6),(x+w/2,y,z+.6),.07,dwood())
def flag(x,y,z,c=(.3,.35,.6)): rod((x,y,z),(x,y,z+3.6),.05,dwood()); sheet([(x,y,z+3.5),(x+1.3,y-.2,z+3.3),(x+1.2,y+.1,z+2.7),(x,y,z+2.6)],cloth(c))
def sign(x,y,z): box(x,y,z,.12,.12,1.3,dwood()); box(x,y-.08,z+.8,1.1,.08,.6,wood()); [box(x,y-.13,z+.92+i*.16,.8,.02,.05,dwood(),bev=0) for i in range(3)]
def plant(x,y,z): cyl(x,y,z,.24,.42,mat('pot',(.7,.42,.3),'plain'),.32); [sph(x+math.cos(i*1.3)*.2,y+math.sin(i*1.3)*.15,z+.7+.1*(i%3),.22,leaf(),n=8) for i in range(6)]
def bookpile(x,y,z): [box(x+(i%2)*.06,y,z+i*.13,.55,.42,.12,mat('bk',((.6,.22,.2),(.25,.35,.55),(.3,.45,.3),(.75,.6,.35))[i%4],'flat'),rot=i*.4) for i in range(6)]
def mapt(x,y,z): box(x,y,z,2.6,1.5,.85,dwood()); box(x,y,z+.85,2.4,1.3,.03,cloth((.86,.78,.6)),bev=0); [box(x-.6+i*.5,y+.2*(-1)**i,z+.88,.3,.2,.01,mat('ink',(.4,.5,.45),'flat'),bev=0) for i in range(4)]; cyl(x+.9,y+.3,z+.88,.07,.18,iron()); light(x,y,z+2,(1,.8,.5),30)
def shoes(x,y,z): [box(x+s*.12,y,z+1.2,.14,.28,.12,cloth((.65,.25,.25)),bev=.05) for s in(-1,1)]; box(x,y+.1,z+1.1,1.2,.4,.07,wood())
def laundry(x,y,z,w=6): 
    a,b=(x-w/2,y,z+3.1),(x+w/2,y,z+3.1); r=random.Random(int(x)); cs=((.93,.9,.84),(.5,.6,.78),(.8,.4,.36),(.88,.76,.45)); pr=None
    [rod((x+s*w/2,y,z),(x+s*w/2,y,z+3.1),.06,dwood()) for s in(-1,1)]
    for i in range(int(w)+1): t=i/int(w); q=(a[0]+(b[0]-a[0])*t,y,z+3.1-.5*math.sin(math.pi*t)); 
    n=int(w*1.2)
    for i in range(n+1):
        t=i/n; q=(a[0]+(b[0]-a[0])*t,y,z+3.1-.5*math.sin(math.pi*t))
        if pr: rod(pr,q,.02,dwood())
        if 0<i<n: h=.95 if i%3 else .6; sheet([(q[0]-.3,y,q[2]),(q[0]+.3,y,q[2]),(q[0]+.33,y-.12,q[2]-h),(q[0]-.27,y-.12,q[2]-h)],cloth(cs[r.randrange(4)]))
        pr=q
def foot(x,y,z):  # Grandstride's raised foot
    b,e=brass(),enam(); box(x,y,z,9.6,8.4,.9,b); box(x,y+.6,z+.9,8.2,6.4,2.0,e,taper=.75); [box(x-3.6+i*2.4,y-4.6,z+.1,2.1,2.4,1.5,e,taper=.85) or box(x-3.6+i*2.4,y-5.85,z+.15,1.5,.3,.6,b) for i in range(4)]; cyl(x,y+1,z+2.8,2.2,3,b,1.9,n=20); sph(x,y+1,z+4.6,2.4,e)
def swing(x,y,z,h=4): [rod((x+s*.35,y,z+h),(x+s*.35,y-.2,z+.75),.03,dwood()) for s in(-1,1)]; box(x,y-.2,z+.7,.95,.35,.07,wood())
def sack(x,y,z): sph(x,y,z+.3,.36,cloth((.75,.65,.48)),sz=1.0); cyl(x,y,z+.58,.12,.18,cloth((.75,.65,.48)),.18)
def flowers(x,y,z,c=None): r=random.Random(int(x*3+y*5)); [sph(x+(r.random()-.5)*.9,y+(r.random()-.5)*.8,z+.12+.1*r.random(),.07,mat('fl',c or r.choice(((.85,.3,.3),(.95,.8,.35),(.85,.85,.95),(.7,.45,.75))),'flat'),n=6) for _ in range(9)]
def wheat(x,y,z): r=random.Random(int(x*3+y*5)); [rod((x+(r.random()-.5),y+(r.random()-.5),z),(x+(r.random()-.5),y+(r.random()-.5)*.9,z+.9+.3*r.random()),.025,mat('wh',(.85,.7,.35),'flat'),n=4) for _ in range(26)]
def grave(x,y,z): box(x,y,z,.8,.2,1.0,stone(),bev=.12)
def rib(x,y,z,s=1): e=mat('rust',(.62,.45,.33),'plate',1,rough=.7,metal=.3); rod((x,y,z-.2),(x+.5*s,y,z+1.8*s),.16*s,e); rod((x+.5*s,y,z+1.8*s),(x+.2*s,y,z+3.2*s),.13*s,e,.06*s)
def plates(x,y,z): [box(x+(i%2)*.15,y+.05*i,z+i*.13,1.3-.1*i,1.0,.12,brass() if i%2 else enam(),rot=i*.35) for i in range(5)]
def wheelp(x,y,z): cyl(x,y,z+1.2,.9,.12,wood(),axis=(0,-1,0),n=20) if 0 else [rod((x+math.cos(a)*.85,y,z+1.3+math.sin(a)*.85),(x+math.cos(a+.4)*.85,y,z+1.3+math.sin(a+.4)*.85),.09,brass()) for a in np.arange(0,6.28,.4)]+[rod((x,y,z+1.3),(x+math.cos(a)*1.1,y,z+1.3+math.sin(a)*1.1),.05,wood()) for a in np.arange(0,6.28,.785)]; box(x,y+.35,z,.5,.4,1.4,brass())
def door3(x,y,z,c=(.45,.55,.5)): box(x,y,z,1.9,.35,3.0,stone()); box(x,y-.12,z,1.45,.25,2.6,bronz()); [sph(x+s*.2,y-.28,z+1.3,.09,brass()) for s in(-1,1)]
def bigdoor(x,y,z): box(x,y,z,3.4,.5,3.8,stone()); [box(x+s*.7,y-.2,z,1.35,.25,3.3,dwood()) for s in(-1,1)]; [box(x,y-.34,z+q,2.7,.06,.16,iron()) for q in(.6,2.4)]
def quilt(x,y,z,w=2): box(x,y,z,w,.3,3,mat('padw',(.86,.8,.76),'pad',1),bev=.1)
def swordrack(x,y,z): box(x,y,z,1.6,.3,.9,dwood()); [rod((x-.5+i*.33,y-.1,z+.3),(x-.5+i*.33,y+.05,z+2.0),.035,iron()) for i in range(4)]
def glowlamp(x,y,z): cyl(x,y,z,.3,.2,brass()); cyl(x,y,z+.2,.06,1.6,brass()); sph(x,y,z+2.0,.26,glow((1,.93,.7),5)); light(x,y-.2,z+2,(1,.88,.6),90)
def waterfall(x,y,z,w=2,h=5): sheet([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y+.2,z+h),(x-w/2,y+.2,z+h)],mat('wf',(.62,.82,.9),'water',1.6,(.4,.65,.78),cls=1))
def coral(x,y,z,c=(.85,.45,.45)): [rod((x,y,z),(x+math.cos(i*1.3)*.5,y+math.sin(i*1.3)*.3,z+.8+.2*(i%3)),.09,mat('cor',c,'plain'),.04) for i in range(6)]
def bucket(x,y,z): cyl(x,y,z,.2,.36,wood(),.27)
def campseat(x,y,z): rod((x-.7,y,z+.2),(x+.7,y,z+.2),.2,dwood())
P=dict(house=house,tree=tree,pine=pine,bush=bush,barrel=barrel,crate=crate,crates=crates,stall=stall,lamp=lamp,well=well,fountain=fountain,bench=bench,table=table,chair=chair,longtable=longtable,bed=bed,shelf=shelf,counter=counter,stove=stove,rug=rug,pillar=pillar,banner=banner,statue=statue,fence=fence,rock=rock,hulk=hulk,wreckhut=wreckhut,crane=crane,boat=boat,ship=ship,tent=tent,fire=fire,gear=gear,pipe=pipe,boiler=boiler,console=console,bigchair=bigchair,rwindow=rwindow,roundtable=roundtable,cake=cake,bell=bellp,organ=pipeorgan,conveyor=conveyor,case=case,furnace=furnace,cannon=cannon,spikes=spikes,flag=flag,sign=sign,plant=plant,books=bookpile,mapt=mapt,shoes=shoes,laundry=laundry,foot=foot,swing=swing,sack=sack,flowers=flowers,wheat=wheat,grave=grave,rib=rib,plates=plates,wheel=wheelp,door3=door3,bigdoor=bigdoor,quilt=quilt,rack=swordrack,glowlamp=glowlamp,waterfall=waterfall,coral=coral,bucket=bucket,log=campseat,light=lambda x,y,z,c=(1,.8,.5),e=60,h=2.5:light(x,y,z+h,c,e))
# ---------------- themes: floor, alt floor, wall (material, height), sun, ambience
def TH(n):
    d=dict(floor=((.78,.7,.6),'cobble',1),alt=((.42,.56,.3),'grass',1),wall=((.7,.62,.55),'brick',1),wh=3.2,sun=(3.6,(1,.93,.8),(.75,.45)),amb=((.55,.65,.85),.7),night=0,water=((.32,.52,.62),(.2,.38,.52)),void=None,step=((.72,.66,.6),'slab',1))
    X=dict(
     beach=dict(floor=((.86,.74,.56),'sand',.6),alt=((.6,.5,.42),'plate',1),wall=((.62,.47,.36),'plate',1),wh=1.6,sun=(3.4,(1,.86,.68),(.95,.75)),water=((.45,.6,.64),(.3,.45,.55))),
     beachn=dict(floor=((.86,.74,.56),'sand',.6),alt=((.6,.5,.42),'plate',1),wall=((.62,.47,.36),'plate',1),wh=1.6,sun=(.5,(.6,.7,1),(.8,.5)),amb=((.3,.38,.7),.35),night=1,water=((.25,.35,.5),(.15,.25,.4))),
     town=dict(),
     city=dict(floor=((.62,.62,.66),'slab',1),wall=((.6,.6,.66),'brick',.8),wh=4.2,sun=(3,(1,.95,.88),(.7,.5))),
     lake=dict(floor=((.66,.52,.4),'plank',1),alt=((.4,.55,.36),'grass',1),wall=((.55,.45,.4),'plank',1),sun=(2.8,(1,.9,.85),(.8,-.5)),water=((.3,.48,.6),(.2,.36,.5))),
     terrace=dict(floor=((.92,.86,.76),'slab',.8),alt=((.48,.6,.34),'grass',1),wall=((.94,.91,.85),'plain',.6),wh=3,sun=(4.2,(1,.94,.82),(.8,.55)),water=((.2,.55,.68),(.12,.42,.6))),
     terracen=dict(floor=((.92,.86,.76),'slab',.8),alt=((.48,.6,.34),'grass',1),wall=((.94,.91,.85),'plain',.6),wh=3,sun=(1.0,(1,.8,.5),(.5,.2)),amb=((.4,.42,.75),.5),night=.8,water=((.2,.35,.55),(.12,.25,.45))),
     border=dict(floor=((.68,.58,.42),'sand',.8),alt=((.6,.58,.32),'grass',1),wall=((.6,.5,.4),'plank',1),sun=(3.4,(1,.84,.6),(1.0,.8)),amb=((.7,.62,.6),.6)),
     field=dict(floor=((.5,.6,.32),'grass',1),alt=((.68,.56,.4),'sand',1),wall=((.52,.47,.43),'plain',1),wh=2.4),
     fieldn=dict(floor=((.5,.6,.32),'grass',1),alt=((.68,.56,.4),'sand',1),wall=((.52,.47,.43),'plain',1),wh=2.4,sun=(.5,(.6,.7,1),(.8,.5)),amb=((.3,.38,.7),.32),night=1),
     wood=dict(floor=((.66,.47,.31),'plank',1),alt=((.6,.3,.28),'pad',1),wall=((.8,.7,.56),'plain',1),wh=2.8,sun=(1.2,(1,.88,.7),(.5,.4)),amb=((.8,.7,.6),.55)),
     hall=dict(floor=((.72,.7,.7),'slab',.8),alt=((.5,.2,.24),'pad',.8),wall=((.6,.58,.62),'brick',.8),wh=4,sun=(1.3,(1,.92,.8),(.5,.4)),amb=((.7,.7,.8),.55)),
     palace=dict(floor=((.93,.88,.8),'slab',.7),alt=((.25,.4,.55),'pad',.8),wall=((.95,.9,.8),'plain',.5),wh=4,sun=(1.8,(1,.94,.82),(.5,.4)),amb=((.8,.78,.8),.6)),
     brass=dict(floor=((.7,.56,.34),'plate',1),alt=((.82,.8,.74),'plate',1),wall=((.84,.8,.7),'plate',.7),wh=3.4,sun=(.9,(1,.85,.6),(.4,.4)),amb=((.7,.62,.55),.42)),
     ball=dict(floor=((.78,.6,.42),'slab',.7),alt=((.55,.2,.25),'pad',.8),wall=((.82,.72,.56),'plain',.5),wh=4,sun=(1.4,(1,.85,.55),(.6,.4)),amb=((.85,.68,.45),.55)),
     shaft=dict(floor=((.42,.44,.46),'slab',1),alt=((.36,.5,.45),'plate',1),wall=((.36,.42,.42),'brick',.7),wh=3.4,sun=(.5,(.6,.85,.9),(.4,.4)),amb=((.4,.55,.62),.4),water=((.15,.3,.36),(.08,.2,.28))),
     wave=dict(floor=((.36,.62,.72),'water',.8),alt=((.6,.5,.38),'sand',1),wall=((.3,.58,.72),'water',.6),wh=3.6,sun=(2.0,(.75,.95,1),(.5,.4)),amb=((.45,.7,.9),.75),water=((.12,.38,.55),(.08,.28,.48)),step=((.46,.7,.78),'water',1)),
     quiet=dict(floor=((.62,.58,.6),'slab',1.2),alt=((.8,.75,.72),'pad',1),wall=((.84,.79,.76),'pad',.8),wh=3.2,sun=(.7,(.9,.92,1),(.4,.4)),amb=((.66,.68,.8),.5)),
     factory=dict(floor=((.44,.38,.36),'plate',1),alt=((.6,.5,.36),'plate',1),wall=((.42,.33,.3),'brick',.8),wh=3.8,sun=(.7,(1,.7,.45),(.4,.4)),amb=((.6,.45,.42),.42),water=((1,.42,.12),(.8,.2,.05))),
     amber=dict(floor=((.78,.62,.34),'grass',1),alt=((.62,.46,.28),'sand',1),wall=((.6,.46,.28),'plain',1),wh=2.2,sun=(3.6,(1,.74,.36),(1.15,.9)),amb=((1,.72,.4),.6)),
     wick=dict(floor=((.9,.89,.88),'slab',.8),alt=((.75,.62,.36),'plate',1),wall=((.93,.92,.9),'brick',.6),wh=3.8,sun=(1.6,(1,.93,.78),(.5,.4)),amb=((.7,.74,.9),.6)),
     cabin=dict(floor=((.86,.84,.78),'plate',1),alt=((.8,.64,.36),'plate',1),wall=((.92,.9,.84),'plate',.8),wh=3.4,sun=(1.6,(1,.92,.7),(.3,.3)),amb=((1,.92,.75),.7)))
    d.update(X.get(n,{})); return d
def val(s):
    try: return float(s) if s.startswith((".","-.")) and "," not in s else json.loads(s)
    except Exception: return s
def args(ts):
    k={}
    for t in ts:
        a,b=t.split('=',1); v=val(b)
        if isinstance(v,str) and ',' in v: v=tuple(float(q) for q in v.split(','))
        k[a]=v
    return k
STATIC_FLOOR='.'
def build(r):
    t=TH(r.get('theme','town')); G.night=t['night']; G.t=t; mp=r['map']; w,h=r['w'],r['h']; ROOF=float(r.get('wh',t['wh']))
    fm=mat('floor',*t['floor'][:2],sc=t['floor'][2]); am=mat('alt',*t['alt'][:2],sc=t['alt'][2]); wm=mat('wallm',*t['wall'][:2],sc=t['wall'][2]); sm=mat('step',*t['step'][:2],sc=t['step'][2]); wt=mat('water',t['water'][0],'water',.6,t['water'][1],cls=1 if r.get('theme')!='factory' else 2,emit=0 if r.get('theme')!='factory' else 2.5)
    kind=[[' ']*w for _ in range(h)]; H_=np.zeros((h,w))
    for y in range(h):
        for x in range(w):
            c=mp[y][x]; k=r['key'].get(c)
            if k is not None:
                a=k.split(); b='.'
                for q in a:
                    if q.startswith('on='): b=q[3:]
                kind[y][x]=b; 
                if b.isdigit(): H_[y][x]=int(b)*.5
            elif c.isdigit(): kind[y][x]=c; H_[y][x]=int(c)*.5
            elif c.isalpha(): kind[y][x]='.'
            else: kind[y][x]=c
    r['kind']=[''.join(q) for q in kind]
    gr=lambda y,x:kind[y][x] if 0<=y<h and 0<=x<w else '#'
    # merge runs into strips so textures stay continuous
    def strip(pred,z0,z1,m,bev=0):
        done=set()
        for y in range(h):
            x=0
            while x<w:
                if (y,x) in done or not pred(y,x): x+=1; continue
                x1=x
                while x1+1<w and pred(y,x1+1) and (y,x1+1) not in done: x1+=1
                y1=y
                while y1+1<h and all(pred(y1+1,q) and (y1+1,q) not in done for q in range(x,x1+1)): y1+=1
                [done.add((a,b)) for a in range(y,y1+1) for b in range(x,x1+1)]
                box0(x,y,x1+1,y1+1,z0,z1,m,bev); x=x1+1
    def box0(x0,y0,x1,y1,z0,z1,m,bev=0):
        v=[(x0,-y1,z0),(x1,-y1,z0),(x1,-y0,z0),(x0,-y0,z0),(x0,-y1,z1),(x1,-y1,z1),(x1,-y0,z1),(x0,-y0,z1)]
        # side faces get their own object so brick patterns run upright
        o=obj(v,[(4,5,6,7)],m,bev=0)
        for f,ax in(((0,1,5,4),0),((2,3,7,6),0),((1,2,6,5),1),((3,0,4,7),1)):
            P_=[Ve(v[i]) for i in f]; q=obj(P_,[(0,1,2,3)],m); q.data.transform(Matrix.Rotation(0,4,'X'))
            loc=P_[0].copy(); R=Matrix.Rotation(math.pi/2,4,'X') if ax==0 else Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); inv=R.inverted(); q.data.transform(inv); q.matrix_world=R
    G.box0=box0
    strip(lambda y,x:kind[y][x] in '.-_',-.5,0,fm); strip(lambda y,x:kind[y][x]==',',-.5,.0,am); strip(lambda y,x:kind[y][x]=='=',-.5,.01,sm)
    strip(lambda y,x:kind[y][x]=='~',-1.2,-.35,wt); strip(lambda y,x:kind[y][x]=='w',-1.2,-.05,wt)
    for d in range(1,10): strip(lambda y,x:kind[y][x]==str(d),-.5,d*.5,sm if d<9 else fm)
    # walls: ones just south of open floor are cut low so they never hide it
    def low(y,x): return any(gr(y-q,x) not in '# ' for q in(1,2,3)) 
    lw=float(r.get('low',.5))
    strip(lambda y,x:kind[y][x]=='#' and not low(y,x),-.5,ROOF,wm,.03); strip(lambda y,x:kind[y][x]=='#' and low(y,x),-.5,lw,wm,.03)
    for y in range(h):
        for x in range(w):
            if kind[y][x]=='-': box(x+.5,-(y+.5),0,1.0,.22,.62,wm,bev=.03)
            if kind[y][x]=='_': pass
    for y in range(h):
        for x in range(w):
            c=mp[y][x]; k=r['key'].get(c)
            if not k: continue
            a=k.split(); 
            if a[0]=='prop' or a[0] in('well','sit'):
                n='well' if a[0]=='well' else a[1]
                kw=args([q for q in a[1:] if '=' in q and not q.startswith(('on=','r=','say=','ox=','oy='))]); o=args([q for q in a if q.startswith(('ox=','oy='))])
                P[n](x+.5+o.get('ox',0),-(y+.5)-o.get('oy',0),H_[y][x],**kw)
    for s in r['put']:
        a=s.split(); kw=args([q for q in a[4:] if '=' in q]); P[a[0]](float(a[1]),-float(a[2]),float(a[3]),**kw)
    return t
def shoot(r,t,name,spp=20):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.render.film_transparent=True
    sc.view_settings.view_transform='Standard'
    s=bpy.data.lights.new('s','SUN'); e,c,(a,b)=t['sun']; s.energy=e; s.color=lin(c); s.angle=.03; o=bpy.data.objects.new('s',s); o.rotation_euler=(a*.75,-b,0); bpy.context.collection.objects.link(o)
    W=bpy.data.worlds.new('w'); sc.world=W
    try: W.use_nodes=True
    except Exception: pass
    bg=[n for n in W.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(*lin(t['amb'][0]),1); bg.inputs[1].default_value=t['amb'][1]
    cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); bpy.context.collection.objects.link(cam); sc.camera=cam; cd.clip_end=500
    persp=r.get('cam')
    if persp:
        q=[float(x) for x in persp.split()]; E=Ve((q[0],-q[1],q[2])); A=Ve((q[3],-q[4],q[5])); px,py=int(r.get('pw',320)),int(r.get('ph',240)); cam.location=E; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=(A-E).to_track_quat('-Z','Y'); cd.sensor_fit='VERTICAL'; cd.angle=math.radians(q[6]); top=0
    else:
        cd.type='ORTHO'; top=int(float(r.get('top',round(4.4*CO*T)))); px=r['w']*T; py=int(top+r['h']*SI*T); cd.sensor_fit='HORIZONTAL'; cd.ortho_scale=px/T
        u=Ve((0,SI,CO)); f=Ve((0,CO,-SI)); uc=-(py/2-top)/T; cam.location=Ve((px/2/T,0,0))+u*uc-f*60; cam.rotation_euler=(math.pi/2-PIT,0,0)
    sc.render.resolution_x=px; sc.render.resolution_y=py; sc.render.filepath='scratch/bg_%s.png'%name; sc.render.image_settings.color_mode='RGBA'
    bpy.ops.render.render(write_still=True)
    # position map
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); D=np.zeros((py,px,3),'uint8'); mw=cam.matrix_world; R=mw.to_3x3(); O=mw.translation
    ang=math.tan(cd.angle/2) if persp else 0
    for j in range(py):
        for i in range(px):
            if persp: d=(R@Ve(((i+.5-px/2)/(py/2)*ang,-(j+.5-py/2)/(py/2)*ang,-1))).normalized(); og=O
            else: og=O+R@Ve(((i+.5-px/2)/T,-(j+.5-py/2)/T,0)); d=R@Ve((0,0,-1))
            hit,loc,nr,idx,ob,_=sc.ray_cast(dg,og,d)
            if hit: v=int(min(65535,max(0,(-loc.y+64)*256))); D[j,i]=(v>>8,v&255,ob.data.materials[0].get('cls',0)*40 if ob.data.materials else 0)
            else: D[j,i]=(0,0,255)
    Image.fromarray(D).save(OUT+name+'_d.png')
    im=Image.open('scratch/bg_%s.png'%name).convert('RGBA'); a=np.asarray(im).astype(float)
    sky=r.get('sky')
    if sky:
        st=[[float(z) for z in q.split(',')] for q in sky.split()]; ys=np.arange(py)/py; g=np.stack([np.interp(ys,[q[0] for q in st],[q[k+1]*255 for q in st]) for k in range(3)],-1)[:,None,:]*np.ones((1,px,1))
    else: vc=[float(z)*255 for z in r.get('void','.06,.05,.08').split(',')]; g=np.ones((py,px,3))*vc
    al=a[...,3:]/255; c=a[...,:3]*al+g*(1-al)
    if not persp or r.get('grade'): c=c
    B=np.array([[-4,0,-3,1],[2,-2,3,-1],[-3,1,-4,0],[3,-1,2,-2]]); Y,X=np.mgrid[0:py,0:px]; c=np.clip(c+B[Y%4,X%4][...,None]*.9,0,255)
    Image.fromarray(c.astype('uint8')).quantize(256,dither=0).convert('RGB').save(OUT+name+'.png')
    r['iw'],r['ih'],r['top']=px,py,top
def pshoot(name,fn,w,h,ax,ay,spp=32,theme='town'):
    """one prop as a see-through sprite; (ax,ay) is the pixel of its ground point"""
    reset(); t=TH(theme); G.night=t['night']; fn(); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'
    s=bpy.data.lights.new('s','SUN'); e,c,(a,b)=t['sun']; s.energy=e; s.color=lin(c); o=bpy.data.objects.new('s',s); o.rotation_euler=(a*.75,-b,0); bpy.context.collection.objects.link(o)
    W=bpy.data.worlds.new('w'); sc.world=W
    try: W.use_nodes=True
    except Exception: pass
    bg=[n for n in W.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs[0].default_value=(*lin(t['amb'][0]),1); bg.inputs[1].default_value=t['amb'][1]
    cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); bpy.context.collection.objects.link(cam); sc.camera=cam; cd.type='ORTHO'; cd.sensor_fit='HORIZONTAL'; cd.ortho_scale=w/T; cd.clip_end=500
    cam.location=Ve(((w/2-ax)/T,0,0))+Ve((0,SI,CO))*(-(h/2-ay)/T)-Ve((0,CO,-SI))*60; cam.rotation_euler=(math.pi/2-PIT,0,0)
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.filepath='scratch/o.png'; sc.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
    im=Image.open('scratch/o.png').convert('RGBA'); a=np.asarray(im).copy(); a[...,3]=(a[...,3]>120)*255; Image.fromarray(a).save(os.path.expanduser('~/bv/game/art/')+'o_'+name+'.png')
def chest(op=0):
    box(0,0,0,.95,.62,.45,wood()); [box(q,0,0,.09,.66,.47,brass()) for q in(-.36,.36)]
    if op: box(0,.32,.45,.95,.12,.5,wood()); box(0,0,.4,.8,.5,.06,mat('dk',(.12,.08,.08),'flat'))
    else: box(0,0,.45,.95,.62,.2,wood(),taper=.85); box(0,-.33,.36,.16,.06,.18,brass())
def piston(m=0):
    box(0,0,-3,1.9,1.9,2.72,brass() if not m else bronz()); box(0,0,-.3,2,2,.3,enam()); [cyl(a*.75,b*.75,0,.08,.05,iron()) for a in(-1,1) for b in(-1,1)]
def gatep(w=2): [box(q,0,0,.16,.16,2.4,bronz()) for q in np.linspace(-w/2+.15,w/2-.15,int(w*3))]; box(0,0,2.2,w,.24,.22,brass()); box(0,0,1.0,w,.2,.14,brass())
def lever(on=0): box(0,0,0,.5,.4,.4,iron()); rod((0,0,.35),(.35 if on else -.35,-.05,1.0),.05,brass()); sph(.35 if on else -.35,-.05,1.05,.12,mat('kn',(.8,.25,.2),'flat',rough=.3))
def ball(): sph(0,0,.4,.42,iron())
def hangarrow(): rod((-.7,0,.9),(.6,-.05,1.0),.035,wood()); cyl(.6,-.05,1.0,.09,.22,iron(),.01,8,axis=(1,-.03,.08)); [box(-.7+i*.08,0,.86+.0,.05,.02,.16,mat('fe',(.9,.88,.8),'flat')) for i in range(3)]
def slab(): box(0,0,-.3,2,1,.3,wood())
def drum(): barrel(0,0,0)
OB=dict(chest0=(lambda:chest(0),40,40,20,30),chest1=(lambda:chest(1),40,44,20,32),piston=(piston,56,100,28,24),pistonb=(lambda:piston(1),56,100,28,24),gate2=(lambda:gatep(2),64,64,32,56),gate3=(lambda:gatep(3),92,64,46,56),lever0=(lambda:lever(0),40,40,20,32),lever1=(lambda:lever(1),40,40,20,32),ball=(ball,32,32,16,22),arrow=(hangarrow,48,40,24,34),drum=(drum,32,40,16,30),plank=(slab,60,36,30,16),sack=(lambda:sack(0,0,0),32,36,16,28),crate=(lambda:box(0,0,0,.92,.92,.9,wood()),34,46,17,34))
if __name__=='__main__':
    if 'props' in sys.argv:
        for k,v in OB.items(): pshoot(k,*v)
        json.dump({k:v[1:] for k,v in OB.items()},open(os.path.expanduser('~/bv/game/data/ob.json'),'w')); sys.exit()
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; R=parse_rooms.load()
    for n in (a or R):
        if not a and os.path.exists(OUT+n+'.png'): continue
        t0=time.time(); reset(); r=R[n]; t=build(r); shoot(r,t,n,int(os.environ.get('SPP','20'))); print('##',n,r['iw'],r['ih'],round(time.time()-t0,1),flush=True)
