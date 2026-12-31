import bpy, math, random
import numpy as np
def lin(h):
    if isinstance(h,str): h=h.lstrip('#'); h=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in h)+(1,)
MATS={}
def mat(name,col,col2=None,moss=None,emit=0,nscale=14,rough=.85,rnd=.0,mosst=(.35,.75)):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    out=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.15
    L.new(b.outputs[0],out.inputs[0]); geo=N.new('ShaderNodeNewGeometry')
    def rgb(c): n=N.new('ShaderNodeRGB'); n.outputs[0].default_value=lin(c); return n.outputs[0]
    def mix(f,a,c):
        n=N.new('ShaderNodeMix'); n.data_type='RGBA'; L.new(f,n.inputs[0]); L.new(a,n.inputs[6]); L.new(c,n.inputs[7]); return n.outputs[2]
    def nz(s):
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=3; L.new(geo.outputs['Position'],n.inputs['Vector']); return n.outputs[0]
    def rng(f,a,b_):
        n=N.new('ShaderNodeMapRange'); n.inputs[1].default_value=a; n.inputs[2].default_value=b_; L.new(f,n.inputs[0]); return n.outputs[0]
    cur=rgb(col)
    if rnd:
        oi=N.new('ShaderNodeObjectInfo'); cur=mix(oi.outputs['Random'],cur,rgb(col2)); 
    elif col2: cur=mix(rng(nz(nscale),.35,.65),cur,rgb(col2))
    if moss:
        sx=N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'],sx.inputs[0]); a=N.new('ShaderNodeMath'); a.operation='ADD'; L.new(sx.outputs[2],a.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(nz(nscale*.8),s.inputs[0]); s.inputs[1].default_value=1.6; s.inputs[2].default_value=-.8; L.new(s.outputs[0],a.inputs[1]); cur=mix(rng(a.outputs[0],*mosst),cur,rgb(moss))
    L.new(cur,b.inputs['Base Color'])
    if emit: L.new(cur,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    MATS[name]=m; return m
class Kit:
    def __init__(s,name): s.n=name; s.v=[]; s.f=[]; s.mi=[]; s.ms=[]; s.sm=[]
    def m(s,mt):
        if mt not in s.ms: s.ms.append(mt)
        return s.ms.index(mt)
    def add(s,vs,fs,mt,smooth=False):
        o=len(s.v); s.v+= [tuple(map(float,v)) for v in vs]; i=s.m(mt)
        for f in fs: s.f.append(tuple(o+k for k in f)); s.mi.append(i); s.sm.append(smooth)
    def box(s,x,y,z,w,d,h,mt,r=0,tw=1,td=None):
        td=tw if td is None else td; c,sn=math.cos(r),math.sin(r); vs=[]
        for zz,a,b in((z,1,1),(z+h,tw,td)):
            for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):
                p,q=sx*w/2*a,sy*d/2*b; vs.append((x+p*c-q*sn,y+p*sn+q*c,zz))
        s.add(vs,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mt)
    def gable(s,x,y,z,w,d,h,mt,r=0,ov=.12):
        c,sn=math.cos(r),math.sin(r); W=w/2*(1+ov*2); D=d/2*(1+ov*2); vs=[]
        for p,q,zz in((-W,-D,0),(W,-D,0),(W,D,0),(-W,D,0),(-W*.96,0,h),(W*.96,0,h)): vs.append((x+p*c-q*sn,y+p*sn+q*c,z+zz))
        s.add(vs,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],mt)
    def cyl(s,x,y,z,r0,r1,h,mt,n=10,smooth=True,cap=True):
        vs=[]; 
        for k in range(n): a=2*math.pi*k/n; vs.append((x+r0*math.cos(a),y+r0*math.sin(a),z))
        for k in range(n): a=2*math.pi*k/n; vs.append((x+r1*math.cos(a),y+r1*math.sin(a),z+h))
        s.add(vs,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],mt,smooth)
        if cap and r1>1e-4: s.add(vs[n:],[tuple(range(n))],mt)
    def beam(s,p,q,r0,r1,mt,n=10,sq=1,smooth=True):
        p=np.array(p,float);q=np.array(q,float);d=q-p;d/=np.linalg.norm(d)+1e-9;u=np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.cross(d,[0,1.,0]);u/=np.linalg.norm(u);w=np.cross(u,d);vs=[]
        for c,r in((p,r0),(q,r1)):
            for k in range(n): a=2*math.pi*(k+.5)/n; vs.append(c+u*r*math.cos(a)+w*r*sq*math.sin(a))
        s.add(vs,[(n+k,n+(k+1)%n,(k+1)%n,k) for k in range(n)],mt,smooth); s.add(vs[:n],[tuple(range(n))],mt); s.add(vs[n:],[tuple(range(n))[::-1]],mt)
    def ball(s,x,y,z,rx,ry,rz,mt,n=12,m=8,zmin=-1,wob=0,seed=0,rot=0):
        vs=[];fs=[];rn=random.Random(seed); c,sn=math.cos(rot),math.sin(rot)
        for i in range(m+1):
            p=-math.pi/2+math.pi*i/m
            for k in range(n):
                a=2*math.pi*k/n; q=1+wob*(rn.random()-.5); X=rx*math.cos(p)*math.cos(a)*q;Y=ry*math.cos(p)*math.sin(a)*q; vs.append((x+X*c-Y*sn,y+X*sn+Y*c,z+rz*max(math.sin(p),zmin)*q))
        for i in range(m):
            for k in range(n): fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
        s.add(vs,fs,mt,True)
    def arc(s,c,ax,rad,r,mt,a0=0,a1=math.pi,n=12,taper=1,ns=6,sz=1):
        """arch in the vertical plane along horizontal angle ax"""
        pts=[(c[0]+math.cos(ax)*rad*math.cos(a),c[1]+math.sin(ax)*rad*math.cos(a),c[2]+rad*sz*math.sin(a)) for a in np.linspace(a0,a1,n)]
        for i in range(n-1):
            t=i/(n-1); t2=(i+1)/(n-1); s.beam(pts[i],pts[i+1],r*(1-(1-taper)*t),r*(1-(1-taper)*t2),mt,ns)
    def house(s,x,y,z,sz,wall,roof,r=0,rn=random,win=None,chim=True):
        w=sz*(1.05+.35*rn.random()); d=sz*(.8+.15*rn.random()); h=sz*(.55+.35*rn.random()); s.box(x,y,z-.02,w,d,h+.02,wall,r); s.gable(x,y,z+h,w,d,sz*.62,roof,r)
        if chim and rn.random()<.6: c,sn=math.cos(r),math.sin(r); s.box(x+w*.28*c-d*.15*sn*-1*0,y+w*.28*sn,z+h+sz*.2,sz*.14,sz*.14,sz*.55,wall,r)
        if win:
            c,sn=math.cos(r),math.sin(r)
            for t in(-.28,.05,.3): p,q=t*w,-d/2-.001; s.box(x+p*c-q*sn,y+p*sn+q*c,z+h*.35,sz*.13,sz*.02,sz*.2,win,r)
        return h
    def done(s,coll=None):
        me=bpy.data.meshes.new(s.n); me.from_pydata(s.v,[],s.f); 
        for m in s.ms: me.materials.append(m)
        me.polygons.foreach_set('material_index',s.mi); me.polygons.foreach_set('use_smooth',s.sm); me.update(); o=bpy.data.objects.new(s.n,me); (coll or bpy.context.scene.collection).objects.link(o); return o
