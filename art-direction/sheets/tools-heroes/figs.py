"""Shared figure builder for Zenobia, Evariste and Torquil: skeleton, cloth that rides over the legs, hands, faces and sheet output."""
from core2 import *
import json, os
R3=lambda *a:A(*a)
VIEW=rx(9); FOOT=(84,20); SIZE=(192,168)
WARN=[]
class Bones:
    """proportions of one person"""
    def __init__(s,l1=18.2,l2=17.2,hip=4.6,sh=(0,22.4,8.6),u=12.6,f=12.4,head=(1.0,34.2,0),stand=41.5): s.l1,s.l2,s.hip,s.sh,s.u,s.f,s.head,s.stand=l1,l2,hip,sh,u,f,head,stand
D=dict(yaw=35,pel=(0,40,0),pyaw=0,plean=0,ptilt=0,lean=4,tilt=0,twist=0,hyaw=0,hpitch=0,htilt=0,fR=(-6,6,5),fL=(6,6,-5),tR=None,tL=None,pR=0,pL=0,hR=(4,44,14),hL=(4,44,-14),eR=(-1,-.4,.5),eL=(-1,-.4,-.5),kR=None,kL=None,wind=(-2,0,0),flare=1,gR='fist',gL='fist',aR=None,aL=None,eyes='open',brow='flat',mouth='shut',fx=(),wpn=None,extra=(),roll=0,nogl=0,ph=1.0)
class J: pass
def solve(p,B):
    """hands and feet in world axes (x screen right, y up, z to viewer) from the ground point; everything else follows"""
    q=dict(D); q.update(p); j=J(); y=q['yaw']; j.q=q
    Rl=rz(q['roll']); j.Rp=Rl@ry(-(y+q['pyaw']))@rz(-q['plean'])@rx(q['ptilt']); j.pel=A(*q['pel']); j.Rc=Rl@ry(-(y+q['twist']))@rz(-q['lean'])@rx(q['tilt']); j.Rh=Rl@ry(-(y+q['hyaw']))@rz(q['hpitch']-q['lean']*.25)@rx(q['htilt'])
    j.C=lambda *v_:j.pel+j.Rc@A(*v_); j.W=lambda *v_:j.pel+j.Rp@A(*v_); j.toe,j.hipj,j.kn,j.an,j.sh,j.el,j.wr,j.ad={}, {}, {}, {}, {}, {}, {}, {}
    for s,k in((1,'R'),(-1,'L')):
        t=q['t'+k]; j.toe[s]=nrm((Rl@ry(-(y+(t if t is not None else 14*s))))[:,0]); kp=q['k'+k]; j.hipj[s]=j.W(0,0,B.hip*s)
        j.kn[s],j.an[s]=ik(j.hipj[s],A(*q['f'+k]),B.l1,B.l2,j.toe[s]+A(0,.35,0) if kp is None else A(*kp))
        j.sh[s]=j.C(B.sh[0],B.sh[1],B.sh[2]*s); j.el[s],j.wr[s]=ik(j.sh[s],A(*q['h'+k]),B.u,B.f,A(*q['e'+k])); j.ad[s]=nrm(j.wr[s]-j.el[s]) if q['a'+k] is None else nrm(A(*q['a'+k]))
    if WARN:
        for s,k in((1,'R'),(-1,'L')):
            d=np.linalg.norm(A(*q['h'+k])-j.sh[s])-(B.u+B.f); e=np.linalg.norm(A(*q['f'+k])-j.hipj[s])-(B.l1+B.l2)
            if d>1.5: WARN.append(f'hand {k} short by {d:.0f}')
            if e>2: WARN.append(f'foot {k} short by {e:.0f}')
    j.hc=j.C(*B.head)+j.Rh@A(.6,0,0); return j
# ---- hands
def hand(S,c,a,m,kind='fist',up=(0,1,0),side=1):
    """c wrist end, a the way the hand points; kind: fist, open, flat, point, two (two fingers raised)"""
    g=S.grp()
    if kind=='fist': S.cone(c-a*1.0,c+a*1.0,2.35,2.5,m,1,g); return
    F=frame(a,A(*up)); P=lambda *q:c+F@A(*q)
    S.ell(P(1.6,0,0),F,(2.9,1.5,2.4),m,.8,g)
    if kind=='open':
        for k in(-1,0,1): S.cone(P(3.0,0,k*1.5),P(6.6-abs(k)*.7,.3,k*2.7),.95,.75,m,.3,g)
        S.cone(P(1.0,.4,-2.0*side),P(3.2,1.4,-4.0*side),.95,.8,m,.3,g)
    elif kind=='flat':
        S.box(P(4.6,0,0),F,(2.6,.75,2.0),.6,m,.6,g); S.cone(P(1.2,.3,-1.8*side),P(3.6,.9,-3.4*side),.9,.75,m,.3,g)
    elif kind in('point','two'):
        S.cone(P(3.0,0,-.8*side),P(7.6,0,-.8*side),1.0,.8,m,.3,g)
        if kind=='two': S.cone(P(3.0,0,.9*side),P(7.0,.2,1.3*side),.95,.75,m,.3,g)
        S.cone(P(2.6,-1.2,.8*side),P(1.4,-1.8,.8*side),1.3,1.2,m,.5,g)
# ---- cloth hung from a belt line, pushed out by the legs, thrown by the wind
def skirt(S,j,o,R,L,n,cols,mat,rad=(5.9,7.4),flare=6.0,wind=(0,0,0),tip=None,r=.55,k=.35,fold=1.0,nf=2.6,push=True,margin=1.0,side=5.5,floor=.9,legr=(5.6,5.2,4.6),drag=1.0,stiff=.0,g=None):
    """cols: angles from the front (0) round the figure's right (90) to the back (180) and left (270). Returns the grid and outward directions."""
    m=len(cols); G=np.zeros((n,m,3)); O=np.zeros((n,m,3)); wd=A(*wind); w_=np.linalg.norm(wd); tip=np.ones(m) if tip is None else np.asarray(tip); q=j.q
    Rh_=ry(-(q['yaw']+q['pyaw'])); pts=[]
    if push:
        for s in(1,-1):
            for t in np.linspace(0,1,7): pts.append((j.hipj[s]*(1-t)+j.kn[s]*t,legr[0]*(1-t)+legr[1]*t+margin)); pts.append((j.kn[s]*(1-t)+j.an[s]*t,legr[1]*(1-t)+legr[2]*t+margin))
    ex=np.zeros((n,m)); outs=[]
    for c_,an in enumerate(cols):
        a=math.radians(an); out=Rh_@A(math.cos(a),0,math.sin(a)); outs.append(out); root=o+R@A(rad[0]*math.cos(a),0,rad[1]*math.sin(a)); sd=abs(math.sin(a)); Lc=L*tip[c_]
        for i in range(n):
            t=i/(n-1); p=root+out*((t**1.15)*(flare+side*sd)*q['flare']+(1.0 if t>0 else 0)); p=p+A(0,-Lc*t*(1-.42*min(1.6,w_/14)*t),0)+wd*drag*t**1.4+out*math.sin(c_*nf)*fold*t
            G[i,c_]=p; O[i,c_]=out
            if push and i:
                e=0
                for c,rr in pts:
                    d=p-c; b=d@out; q_=b*b-(d@d-rr*rr)
                    if q_>0: e=max(e,-b+math.sqrt(q_))
                ex[i,c_]=min(e,26)
    if push:
        e2=ex.copy()
        for _ in range(2):   # tent the cloth between the knees instead of clinging
            l=np.c_[e2[:,:1],e2[:,:-1]]; r_=np.c_[e2[:,1:],e2[:,-1:]]; e2=np.maximum(ex,(l+r_)/2*.96); u=np.r_[e2[:1],e2[:-1]]; e2=np.maximum(e2,u*.86)
        for c_ in range(m): G[:,c_]+=np.outer(e2[:,c_],outs[c_])
    for c_ in range(m):
        seg=L*tip[c_]/(n-1)*1.06
        for i in range(1,n):
            d=G[i,c_]-G[i-1,c_]; l=np.linalg.norm(d)
            if l>seg or (w_>2.5 and l>.3): G[i,c_]=G[i-1,c_]+d*seg/l
            if G[i,c_][1]<floor:
                G[i,c_][1]=floor+.15*(c_%2); 
    g=S.cloth(G,r,mat,k,g,O=O); return G,O
def strip(S,p0,dirs,w,m,r=.45,k=.3,wv=None,g=None):
    """ribbon: start point, list of step vectors, half width vector(s)"""
    P=[np.asarray(p0,float)]
    for d in dirs: P.append(P[-1]+A(*d))
    G=np.zeros((len(P),2,3))
    for i,p in enumerate(P): w_=np.asarray(w(i) if callable(w) else w,float); G[i,0],G[i,1]=p-w_,p+w_
    return S.cloth(G,r,m,k,g)
def trail(p,n,step,wind,wob=1.0,ph=0,heavy=1.0,floor=1.0):
    """steps of a loose end: hangs down, streams with the wind, ripples across its own path"""
    wd=A(*wind); w=np.linalg.norm(wd); base=nrm(A(0,-6*heavy,0)+wd*1.15); sd=nrm(np.cross(base,A(0,0,1))); amp=wob*min(1,.25+w/12); out=[]; y=p[1]
    for i in range(n):
        d=nrm(base+A(0,-.04*i*heavy,0)+sd*amp*.62*math.sin(ph+i*1.25))*step
        if y+d[1]<floor: d=nrm(A(d[0]+(1e-2 if wd[0]>=0 else -1e-2),0,d[2]))*step+A(0,floor-y,0)
        y+=d[1]; out.append(d)
    return out
# ---- faces: drawn on the finished pixels like a pixel artist would
class Face:
    def __init__(s,eye=(74,60,52),lash=(38,18,22),white=(255,248,232),brow=(60,40,40),mouth=(96,28,30),shade=(180,110,80),teeth=(255,250,238),z=2.9,x=6.6,y=.1,my=-4.4,glasses=None,extra=None): s.__dict__.update(locals())
def faces(F,j):
    hc,Rh,q=j.hc,j.Rh,j.q; f=VIEW@Rh[:,0]; ang=math.degrees(math.atan2(f[0],f[2])); a=abs(ang); eyes,brow,mouth=q['eyes'],q['brow'],q['mouth']; up=VIEW@Rh[:,1]; roll=math.degrees(math.atan2(up[0],up[1]))
    def go(img,al,Z,T):
        H,W=al.shape
        def at(*v_): p=T(hc+Rh@A(*v_)); return p[0]+FOOT[0],H-FOOT[1]-p[1],p[2]
        cr,sr=math.cos(math.radians(roll)),math.sin(math.radians(roll))
        def mk(cx,cy,cz):
            cx,cy=math.floor(cx),math.floor(cy)
            def px(dx,dy,c,near=3.4):
                x,y=round(cx+dx*cr-dy*sr),round(cy+dx*sr+dy*cr)
                if 0<=x<W and 0<=y<H and al[y,x] and Z[y,x]<cz+near: img[y,x,:3]=c
            return px
        s.go=None
        if a>112 or f[1]<-.93: return
        E=[]
        for s_ in(1,-1):
            vis=T(Rh@A(.9,0,.38*s_))[2]
            if vis<.12: continue
            x,y,z=at(F.x,F.y,F.z*s_); nx=at(F.x,F.y,0)[0]; inn=-1 if nx<x+.5 else 1; E.append((mk(x,y,z),inn,vis>.45,vis))
        for px,inn,wide,vis in E:
            if F.glasses and not q['nogl']:
                fr,gl,shine=F.glasses; w=2 if wide else 1
                for dx in range(-w,w+1):
                    for dy in(-1,0,1): px(dx,dy,gl) if abs(dx)<w or w==1 else None
                for dx in range(-w+1,w): px(dx,-2,fr); px(dx,2,fr)
                for dy in(-1,0,1): px(-w-(w==1),dy,fr) if w==2 or inn>0 else None; px(w+(w==1),dy,fr) if w==2 or inn<0 else None
                if eyes=='glint':
                    for dy in(-1,0,1):
                        for dx in range(-w+1,w): px(dx,dy,shine)
                    continue
                if w==2: px(-1,-1,shine)
                if eyes in('shut','sleep'): [px(d,1 if eyes=='sleep' else 0,F.lash) for d in((-1,0,1) if wide else (0,))]
                elif eyes=='happy': px(-1,1,F.lash) if wide else 0; px(0,0,F.lash); px(1,1,F.lash) if wide else 0
                elif eyes=='wide': px(0,0,F.lash); px(0,-1,F.white); px(1,0,F.white) if wide else 0; px(-1,0,F.white) if wide else 0; px(0,1,F.white)
                elif eyes=='down': px(0,1,F.lash); px(inn if wide else 0,1,F.lash); px(-inn,0,F.shade) if wide else 0
                elif eyes=='up': px(0,-1,F.lash); px(0,0,F.white)
                elif brow=='angry' and eyes=='open': px(inn if wide else 0,-1 if wide else -1,F.lash); px(0,-1,F.lash); px(0,0,F.lash); px(0,1,F.eye); px(-inn,0,F.white) if wide else 0; px(inn,0,F.shade) if wide else 0
                else: px(0,0,F.lash); px(0,1 if eyes!='half' else 0,F.eye); px(-inn,0,F.white) if wide else 0
            else:
                if eyes in('shut','sleep'):
                    for d in((-1,0,1) if wide else(0,)): px(d,1 if d==0 or eyes=='sleep' else 0,F.lash)
                elif eyes=='happy': px(-1,1,F.lash) if wide else 0; px(0,0,F.lash); px(1,1,F.lash) if wide else px(0,1,F.lash)
                elif eyes=='wide':
                    for d in((-1,0,1) if wide else(0,)): px(d,-2,F.lash)
                    for dy in(-1,0,1):
                        for d in((-1,0,1) if wide else(0,)): px(d,dy,F.white)
                    px(0,0,F.eye); px(0,-1,F.lash) if not wide else 0
                elif eyes=='half':
                    for d in((-1,0,1) if wide else(0,)): px(d,0,F.lash)
                    px(0,1,F.eye); px(-inn,1,F.white) if wide else 0
                elif eyes=='down':
                    for d in((-1,0,1) if wide else(0,)): px(d,0,F.lash)
                    px(0,1,F.lash)
                else:
                    if wide:
                        px(0,-1,F.lash); px(-inn,-1,F.lash); px(inn,-1 if eyes=='wideopen' else 0,F.lash) if brow!='x' else 0; px(0,0,F.eye); px(0,1,F.eye); px(-inn,0,F.white); px(-inn,1,F.white)
                    else: px(0,-1,F.lash); px(0,0,F.eye); px(0,1,F.eye)
            by=-3 if not F.glasses or q['nogl'] else -4
            o={'flat':(0,0,0),'angry':(1,0,-1),'sad':(-1,0,1),'up':(-1,-1,-1),'none':None}.get(brow,(0,0,0))
            if o is not None:
                if wide: [px(d*inn,by+o[1-d],F.brow) for d in(-1,0,1)]
                else: px(0,by+o[1],F.brow); px(inn,by+o[0],F.brow)
        if F.glasses and not q['nogl'] and len(E)==2: x,y,z=at(F.x+.6,F.y+.3,0); mk(x,y,z)(0,0,F.glasses[0],5)
        x,y,z=at(F.x,F.my,.6 if a>20 else 0); px=mk(x,y,z); sg=1 if ang>=0 else -1; m,w=F.mouth,F.teeth; sd=a>72
        def row(xs,y_,c): [px(d,y_,c) for d in xs if not(sd and d*sg<-0.5)]
        if mouth=='shut': row((-1,0,1),0,m)
        elif mouth=='small': row((0,sg),0,m)
        elif mouth=='smile': row((-1,0,1),1,m); row((-2,2),0,m)
        elif mouth=='frown': row((-1,0,1),0,m); row((-2,2),1,m)
        elif mouth=='grin': row((-1,0,1),0,w); row((-2,2),-0,m); row((-1,0,1),1,m)
        elif mouth=='o': row((0,sg),0,m); row((0,sg),1,m)
        elif mouth=='open': row((-1,0,1),0,m); row((-1,0,1),1,m)
        elif mouth=='shout': row((-1,0,1),-1,w); row((-1,0,1),0,m); row((-1,0,1),1,m); row((0,),2,m)
        elif mouth=='laugh': row((-2,-1,0,1,2),-1,w); row((-2,-1,0,1,2),0,m); row((-1,0,1),1,m)
        elif mouth=='grit': row((-1,0,1),0,w); row((-1,0,1),1,m); row((-2,2),0,m)
        elif mouth=='wobble': row((-1,1),0,m); row((0,),1,m)
        if F.extra: F.extra(mk,at,T,Rh,a,sg,q)
    s=J(); return go
# ---- contact sheets
def view(ims,cols,k=4,bg=(122,150,124),path='scratch/w/h/v.png',crop=None):
    W,H=SIZE; c=crop or (0,0,W,H); w,h=(c[2]-c[0])*k,(c[3]-c[1])*k; r=(len(ims)+cols-1)//cols; T=Image.new('RGB',(w*cols,h*r),bg)
    for i,m in enumerate(ims): m=Image.fromarray(m).crop(c).resize((w,h),0); T.paste(m,(i%cols*w,i//cols*h),m)
    T.save(path); return T.size
def turn(P,yaw):
    """a front-facing pose (yaw 90) turned to another way of standing"""
    r=lambda v_:tuple(ry(90-yaw)@A(*v_)); Q=dict(P,yaw=yaw)
    for k in('fR','fL','hR','hL','eR','eL','kR','kL','aR','aL','pel','wind'):
        if Q.get(k) is not None: Q[k]=r(Q[k])
    if Q.get('wpn') is not None: Q['wpn']=tuple(r(v_) if not isinstance(v_,(str,int,float)) else v_ for v_ in Q['wpn'])
    return Q

def mirror(P):
    """a front-facing town pose with left and right hands changed over"""
    m=lambda v_:None if v_ is None else (-v_[0],v_[1],v_[2]); Q=dict(P)
    for a in('f','h','e','k','a','u'):
        x,y=P.get(a+'R'),P.get(a+'L')
        if a+'R' in P or a+'L' in P: Q[a+'R'],Q[a+'L']=m(y if y is not None else D.get(a+'L')) if a!='u' else m(y),m(x if x is not None else D.get(a+'R')) if a!='u' else m(x)
    Q['tR'],Q['tL']=[None if v_ is None else -v_ for v_ in(P.get('tL'),P.get('tR'))]; Q['pR'],Q['pL']=P.get('pL',0),P.get('pR',0); Q['gR'],Q['gL']=P.get('gL','fist'),P.get('gR','fist')
    for a in('twist','tilt','htilt','hyaw','pyaw'): Q[a]=-P.get(a,0)
    Q['pel']=m(P.get('pel',D['pel'])); Q['wind']=m(P.get('wind',(0,0,0))); w=P.get('wpn')
    if w is not None: Q['wpn']=({'R':'L','L':'R'}[w[0]] if isinstance(w[0],str) else m(w[0]),)+tuple(m(v_) if isinstance(v_,tuple) else v_ for v_ in w[1:])
    return Q

def shoot(build,face,p,layers=False,**k):
    """one drawing; with layers: everything, the body alone, and everything but effects"""
    S,j=build(p); st=[faces(face,j)]; full=render(S,VIEW,stamps=st,**k)
    if not layers: return full
    return full,render(S,VIEW,stamps=st,only=('body','item'),**k),render(S,VIEW,stamps=st,only=('body','item','weapon'),**k) if 'fx' in S.lay else full
