import bpy, sys, os, json, math, time
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import gen, kit, marks
from kit import *
from layout import *
from scipy.ndimage import map_coordinates
T=time.time()
cfg=json.load(open(sys.argv[1]))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def image(name,a):
    H,W=a.shape[:2]; im=bpy.data.images.new(name,W,H,alpha=False,float_buffer=False); im.colorspace_settings.name='sRGB'; b=np.ones((H,W,4),np.float32); b[...,:3]=a[::-1]; im.pixels.foreach_set(b.ravel()); im.update(); im.pack(); return im
def teximg(m,im,rough,spec):
    N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; t=N.new('ShaderNodeTexImage'); t.image=im; t.extension='EXTEND'; L.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; return b
def terrain(win,mw,tw,name,hole=None,zoff=0):
    u0,v0,u1,v1=win; asp=(v1-v0)/(u1-u0); g=gen.gen(u0,v0,u1,v1,tw,int(tw*asp)); h=g['h']; mh=int(mw*asp)
    yy,xx=np.meshgrid(np.linspace(0,h.shape[0]-1,mh),np.linspace(0,h.shape[1]-1,mw),indexing='ij'); hm=map_coordinates(h,[yy,xx],order=1).astype(np.float32); hm=np.maximum(hm,-.12)
    co=np.empty((mh*mw,3),np.float32); co[:,0]=np.tile(np.linspace(u0,u1,mw)-8,mh); co[:,1]=np.repeat(4.5-np.linspace(v0,v1,mh),mw); co[:,2]=hm.ravel()+zoff
    i=np.arange((mh-1)*mw).reshape(mh-1,mw)[:,:-1]; keep=np.ones(i.shape,bool)
    q=np.maximum.reduce([hm[:-1,:-1],hm[1:,:-1],hm[:-1,1:],hm[1:,1:]]); keep&=q>-.115
    if hole: cu=(np.linspace(u0,u1,mw)[:-1]); cv=np.linspace(v0,v1,mh)[:-1]; keep&=~((cu[None]>hole[0])&(cu[None]<hole[2])&(cv[:,None]>hole[1])&(cv[:,None]<hole[3]))
    i=i[keep].ravel(); fc=np.stack([i,i+mw,i+mw+1,i+1],1).astype(np.int32); me=bpy.data.meshes.new(name); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(fc.size); me.loops.foreach_set('vertex_index',fc.ravel()); me.polygons.add(len(fc)); me.polygons.foreach_set('loop_start',np.arange(0,fc.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(fc),bool))
    uv=me.uv_layers.new(name='uv'); vi=fc.ravel(); uvs=np.stack([(co[vi,0]+8-u0)/(u1-u0),1-((4.5-co[vi,1])-v0)/(v1-v0)],1).astype(np.float32); uv.data.foreach_set('uv',uvs.ravel()); me.update(); me.validate()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); m=bpy.data.materials.new(name); m.use_nodes=True; teximg(m,image(name,g['col']),.95,.05); me.materials.append(m)
    # water surface, same window
    wm=bpy.data.meshes.new(name+'w'); x0,x1,y0,y1=u0-8,u1-8,4.5-v1,4.5-v0
    if hole and 0: pass
    wz=-.0008*(hole is not None)
    def quad(a,b,c,d): return [(a,b,wz),(c,b,wz),(c,d,wz),(a,d,wz)]
    if hole: hx0,hx1,hy0,hy1=hole[0]-8,hole[2]-8,4.5-hole[3],4.5-hole[1]; Q=quad(x0,y0,hx0,y1)+quad(hx1,y0,x1,y1)+quad(hx0,y0,hx1,hy0)+quad(hx0,hy1,hx1,y1)
    else: Q=quad(x0,y0,x1,y1)
    wm.from_pydata(Q,[],[tuple(range(a,a+4)) for a in range(0,len(Q),4)]); uv=wm.uv_layers.new(name='uv')
    for l in wm.loops: p=wm.vertices[l.vertex_index].co; uv.data[l.index].uv=((p.x-x0)/(x1-x0),(p.y-y0)/(y1-y0))
    wo=bpy.data.objects.new(name+'w',wm); sc.collection.objects.link(wo); m=bpy.data.materials.new(name+'w'); m.use_nodes=True; b=teximg(m,image(name+'w',g['water']),.22,.35); N=m.node_tree.nodes; L=m.node_tree.links; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=cfg.get('ripple',26); n.inputs['Detail'].default_value=4; ge=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,2.4,1); L.new(ge.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.02; L.new(n.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); wm.materials.append(m)
    return g
G=[]
for t in cfg['terrain']: G.append((t['win'],terrain(t['win'],t['mesh'],t['tex'],t['name'],t.get('hole'),t.get('z',0)))); print('terrain',t['name'],round(time.time()-T,1),flush=True)
def look(field):
    def f(x,y):
        u,v=x+8,4.5-y
        for w,g in reversed(G):
            if w[0]<=u<=w[2] and w[1]<=v<=w[3]:
                a=g[field]; return float(a[min(int((v-w[1])/(w[3]-w[1])*(a.shape[0]-1)+.5),a.shape[0]-1),min(int((u-w[0])/(w[2]-w[0])*(a.shape[1]-1)+.5),a.shape[1]-1)])
        return -.1 if field=='h' else 9
    return f
H=look('h'); marks.build(H,look('ro')); marks.wave(); print('marks',round(time.time()-T,1),flush=True)
# ------- sea far away
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.013)); o=bpy.context.object; m=bpy.data.materials.new('deep'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin('1b5c8c'); b.inputs['Roughness'].default_value=.3; o.data.materials.append(m)
# ------- trees
def proto(name,fn,smooth=True):
    k=Kit(name); fn(k); o=k.done(); return o
L1=mat('leafA','5c8a35','86ab3f',rnd=1); L2=mat('leafB','3f6f37','5f8f3f',rnd=1); L3=mat('conif','2f5f43','4a7a4a',rnd=1); LS=mat('snowc','e8eff5','cfdde8',rnd=1); LP=mat('palm','5fa544','83bf4a',rnd=1); TR=mat('trunk','6b4a34','553a2a'); DD=mat('dead','6f6a55','57543f',rnd=1); AU=mat('autumn','d08a35','b8632f',rnd=1); RK=mat('rock','a08f7c','85776a',rnd=1); CY=mat('cyp','3d6a3a','557f3c',rnd=1)
def broad(l,q):
    def f(k):
        rn=random.Random(q); k.cyl(0,0,-.1,.09,.06,.45,TR,6)
        for i in range(5): a=i*1.257+rn.random(); r=.24*(i>0); k.ball(r*math.cos(a),r*math.sin(a),.62+.18*(i==0)+.1*rn.random(),.32,.32,.30,l,9,7,wob=.14,seed=q*9+i)
    return f
def conif(l,q,sn=False):
    def f(k):
        k.cyl(0,0,-.1,.06,.05,.3,TR,6)
        for i in range(4): k.cyl(0,0,.15+.24*i,.36-.075*i,.02,.42,LS if sn and i>0 else l,8)
    return f
def palm(k):
    k.beam((0,0,-.1),(.08,0,.8),.05,.035,TR,6)
    for i in range(7): a=i*.9; k.beam((.08,0,.8),(.08+.24*math.cos(a),.24*math.sin(a),.90),.03,.07,LP,4,.25); k.beam((.08+.24*math.cos(a),.24*math.sin(a),.90),(.08+.46*math.cos(a),.46*math.sin(a),.68),.07,.01,LP,4,.25)
def dead(k):
    k.beam((0,0,-.1),(.05,0,.5),.07,.045,DD,6)
    for i in range(5): a=i*1.3; k.beam((.04,0,.3+.07*i),(.3*math.cos(a),.3*math.sin(a),.62+.09*i),.03,.008,DD,4)
def rock(k): k.ball(0,0,.08,.35,.28,.3,RK,7,5,wob=.4,seed=3); k.ball(.3,.1,.03,.2,.18,.18,RK,7,5,wob=.4,seed=5)
def cyp(k): k.cyl(0,0,-.1,.04,.04,.2,TR,5); k.ball(0,0,.62,.15,.15,.58,CY,8,8,wob=.1,seed=2)
PR=dict(b1=broad(L1,1),b2=broad(L1,2),d1=broad(L2,3),d2=broad(L2,4),c1=conif(L3,1),s1=conif(L3,2,True),p=palm,x=dead,a1=broad(AU,5),r=rock,y=cyp)
rn=np.random.default_rng(7); W0=cfg['trees']; acc={k:[] for k in PR}
def smp(u,v,f,g,w): a=g[f] if isinstance(f,str) else g['wt'][f[0]]; return a[((v-w[1])/(w[3]-w[1])*(a.shape[0]-1)).astype(int).clip(0,a.shape[0]-1),((u-w[0])/(w[2]-w[0])*(a.shape[1]-1)).astype(int).clip(0,a.shape[1]-1)]
for wi,(w,g) in enumerate(G):
    sp=W0['step']; uu,vv=np.meshgrid(np.arange(w[0]+.02,w[2]-.02,sp),np.arange(w[1]+.02,w[3]-.02,sp)); u=(uu+rn.uniform(-.45,.45,uu.shape)*sp).ravel(); v=(vv+rn.uniform(-.45,.45,uu.shape)*sp).ravel(); hole=cfg['terrain'][wi].get('hole')
    if hole: k=~((u>hole[0])&(u<hole[2])&(v>hole[1])&(v<hole[3])); u,v=u[k],v[k]
    S=lambda f:smp(u,v,f,g,w); h=S('h'); ok=(h>.012)&(S('ro')>.045)&(S('sl')<.9)&(S('fm')<.25)&(S('rd')>.02)&(S('ds')>.045)&(S('af')<.05)&(S('lava')<.1)&(S('mt')<.33)
    PR_R=dict(saltbreak=.32,underfoot=.36,torkessel=.38,gloamwater=.27,solanterre=.42,tarriance=.29,glasswell=.36,coldhearth=.27,farmooring=.2,held=.1,lowroad=.13,lowroad2=.13,quiet=.17,emberspan=.3,wick=.16,lamptemple=.2,drowned=.2,hand=.18,blank=.18)
    for n,r in PR_R.items(): ok&=np.hypot(u-P[n][0],v-P[n][1])>r
    ok&=np.hypot(u-4.22,v-4.52)>.15; c1=gen.fbm(u.astype(np.float32)*1.7,v.astype(np.float32)*1.7,4,301)*.75+.5; c2=gen.fbm(u.astype(np.float32)*5,v.astype(np.float32)*5,3,311)*.75+.5; r=rn.random(u.size)
    wt={n:S((n,)) for n in BIOME}; ss=gen.ss
    clump=ss(.52,.60,c1*.6+c2*.4)
    de=dict(forest=ss(.30,.42,c1*.5+c2*.5)*.98+.03,meadow=clump*.75+.015,karst=clump*.6+.02,lake=clump*.8+.05,snow=ss(.42,.55,c1)*.55+.02,sun=clump*.45+.05,border=clump*.4+.02,fen=.10+.4*clump,isle=clump*.7+.12,coast_grey=clump*.15+.02,desert=.015,volcanic=.02,bleak=.5,far=clump*.8+.1,amber=0)
    d=sum(wt[n]*de[n] for n in de); ok&=r<d*W0.get('dens',1); u,v,h=u[ok],v[ok],h[ok]; dom=np.stack([wt[n][ok] for n in BIOME]).argmax(0); nm=list(BIOME); q=rn.random(u.size); mt=S.__call__('mt') if 0 else smp(u,v,'mt',g,w)
    tab=dict(forest=[('d1',.42),('d2',.8),('c1',1)],meadow=[('b1',.5),('b2',1)],karst=[('b1',.5),('b2',.8),('a1',1)],lake=[('b1',.35),('d1',.7),('c1',1)],snow=[('s1',1)],sun=[('y',.55),('b1',1)],border=[('a1',.6),('b2',.85),('r',1)],fen=[('x',.55),('d1',1)],isle=[('p',.75),('b1',1)],coast_grey=[('r',.4),('b2',1)],desert=[('r',1)],volcanic=[('x',.5),('r',1)],bleak=[('c1',1)],far=[('d1',.5),('p',1)],amber=[('r',1)])
    for i in range(len(u)):
        n=nm[dom[i]]; key=next(a for a,b in tab[n] if q[i]<=b)
        if mt[i]>.12 and n not in('snow',): key='c1'
        s=W0['size']*(.7+.6*rn.random())*(1.35 if n=='forest' else 1)*(.6 if key=='r' else 1); acc[key].append((u[i]-8,4.5-v[i],h[i]-.004,s))
print('trees',{k:len(v) for k,v in acc.items()},round(time.time()-T,1),flush=True)
for key,L in acc.items():
    if not L: continue
    L=np.array(L); a=rn.random(len(L))*6.283; s=L[:,3]/2; vs=[];
    for j in range(4): b=a+j*math.pi/2; vs.append(np.stack([L[:,0]+s*np.cos(b)*1.41421/1,L[:,1]+s*np.sin(b)*1.41421/1,L[:,2]],1))
    vs=np.stack(vs,1).reshape(-1,3); me=bpy.data.meshes.new('sc_'+key); me.from_pydata(vs.tolist(),[],[tuple(range(i*4,i*4+4)) for i in range(len(L))]); o=bpy.data.objects.new('sc_'+key,me); sc.collection.objects.link(o); c=proto('pr_'+key,PR[key]); c.parent=o; o.instance_type='FACES'; o.use_instance_faces_scale=True; o.show_instancer_for_render=False
# ------- light, sky, camera
s=bpy.data.lights.new('sun','SUN'); s.energy=cfg.get('sun',4.2); s.angle=math.radians(1.6); s.color=(1,.90,.74); so=bpy.data.objects.new('sun',s); sc.collection.objects.link(so); from mathutils import Vector; so.rotation_euler=Vector(cfg.get('sundir',(-.62,.50,.72))).to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=lin(cfg.get('sky','9fc0ee')); bg.inputs[1].default_value=cfg.get('amb',.75)
c=cfg['cam']; cd=bpy.data.cameras.new('c'); cd.angle=math.radians(c['fov']); cd.clip_end=400; cd.clip_start=.01; co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; co.location=c['pos']; co.rotation_euler=(Vector(c['pos'])-Vector(c['at'])).to_track_quat('Z','Y').to_euler()
r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=cfg['res']; r.resolution_percentage=100; cy=sc.cycles; cy.samples=cfg['spp']; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; r.threads_mode='FIXED'; r.threads=4
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; r.image_settings.file_format='PNG'; r.filepath=cfg['out']
vl=sc.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True
r.film_transparent=cfg.get('alpha',False)
if r.film_transparent: r.image_settings.color_mode='RGBA'
# where places land on the picture
from bpy_extras.object_utils import world_to_camera_view as wc
bpy.context.view_layer.update(); json.dump({n:list(wc(sc,co,Vector((p[0]-8,4.5-p[1],max(H(p[0]-8,4.5-p[1]),0)))))[:3] for n,p in list(P.items())+[tuple(e) for e in cfg.get('extra',[])]},open(cfg['out']+'.json','w'))
if cfg.get('blend'): bpy.ops.wm.save_as_mainfile(filepath=cfg['blend'])
bpy.ops.render.render(write_still=True); print('done',round(time.time()-T,1))
