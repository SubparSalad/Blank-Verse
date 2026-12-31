"""Smoother, sharper look from the same models and poses: soft-edged tones, thin tinted lines, faces drawn as shapes. Nothing in core.py or human.py changes.
hd(spec,pose,K) -> RGBA at K pixels per unit (2 = game size on a 1280x720 screen, 4 = 1440p and up, 8 = close-up)."""
from human import *; from core import L_; from PIL import ImageDraw
def _lib(S,view,size,foot,K):
    P=np.array(S.p,'float32').copy(); M=view.astype('float32'); t=P[:,0].astype(int); rot=lambda a:a@M.T
    P[:,19:22]=rot(P[:,19:22]); P[:,3:6]=rot(P[:,3:6]); P[:,6:9]=rot(P[:,6:9]); q=t!=0; P[q,9:12]=rot(P[q,9:12])
    poly=(np.concatenate(S.poly) if S.poly else np.zeros((1,2))).astype('float32').copy(order='C'); w,h=size[0]*K,size[1]*K; out=np.zeros((h*w,9),'float32'); oid=np.zeros(h*w,'int32')
    L_.render(P.copy(order='C'),len(P),poly,w,h,-foot[0]+.5/K,size[1]-foot[1]-.5/K,1/K,200,-200,LIGHT.astype('float32').copy(),out,oid); return P,out,oid,w,h
def soft(x,top,e=.30):
    """tone position with flat steps and soft edges between them"""
    x=np.clip(x-.5,0,top); i=np.floor(x); f=x-i; f=np.clip((f-.5)/e+.5,0,1); return i+f*f*(3-2*f)
def look(S,sp,q,hc,Rh,view=VIEW,size=(160,152),foot=(70,16),K=8,ink=(38,20,26),line=.62,inner=.42,pat=None):
    P,out,oid,w,h=_lib(S,view,size,foot,K); hit=oid>=0; N=out[:,1:4]; cl=hit&(P[np.maximum(oid,0),0]==3)
    if cl.any():                                                     # hanging cloth is flat triangles: round it off inside each panel
        gg=np.where(cl,P[np.maximum(oid,0),1],-1).reshape(h,w); N=N.copy()
        for g_ in np.unique(gg[gg>=0]):
            m_=(gg==g_)
            yy,xx=np.where(m_); b=slice(max(0,yy.min()-2*K),yy.max()+2*K),slice(max(0,xx.min()-2*K),xx.max()+2*K); mm=m_[b].astype(float); ww=nd.gaussian_filter(mm,1.5*K)+1e-6
            for c in range(3): a_=N[:,c].reshape(h,w); sub=a_[b].copy(); sub[m_[b]]=(nd.gaussian_filter(sub*mm,1.5*K)/ww)[m_[b]]; a_[b]=sub
        N[cl]/=np.linalg.norm(N[cl],axis=1)[:,None]+1e-9
    dif=np.clip(N@LIGHT,0,1); spec=np.clip(N@nrm(LIGHT+A(0,0,1)),0,1)
    base=(.16+.84*dif*(.5+.5*out[:,4]))*(.45+.55*out[:,5])+.10*np.clip(N[:,1],-1,1); img=np.zeros((h*w,3)); dark=np.zeros((h*w,3)); face=np.zeros(h*w,bool)
    def paint(k,l,m):
        top=len(m.r)-1; x=soft(l*(top+1),top); i=np.minimum(x.astype(int),max(top-1,0)); f=(x-i)[:,None]; img[k]=m.r[i]*(1-f)+m.r[np.minimum(i+1,top)]*f; dark[k]=m.r[0]
    for i in np.unique(oid[hit]):
        k=np.flatnonzero(oid==i); m=S.m[i]; info=S.info[i] if hasattr(S,'info') else None; loc=out[k,6:9]
        if info is not None and int(P[i,0])==3: uv=np.array(info[:3] if len(info)>3 else info); loc=np.c_[uv[0]+loc[:,:1]*(uv[1]-uv[0])+loc[:,1:2]*(uv[2]-uv[0]),np.zeros(len(k))]
        l=base[k]*m.gain+m.bias+m.gloss*spec[k]**22; sw=[]
        if m.pat is not None:
            r=m.pat(l,loc,N[k],info) if pat is None else pat(m,i,l,k,out,N,w,K,foot,size); l,sw=(r if isinstance(r,tuple) else (r,[]))
        paint(k,l,m); face[k]=sp is not None and m is sp.facem
        for mask,m2 in sw:
            if mask.any(): kk=k[mask]; paint(kk,base[kk]*m2.gain+m2.bias+m2.gloss*spec[kk]**22,m2)
    # cool light along the edge that faces away from the sun, so the figure keeps its shape on dark ground
    img=img.reshape(h,w,3); dark=dark.reshape(h,w,3); al=hit.reshape(h,w); face=face.reshape(h,w); Z=np.where(al,out[:,0].reshape(h,w),-999.); G=np.where(al,P[np.maximum(oid,0),1].reshape(h,w),-1).astype(int)
    if sp is not None: drawface(img,face,sp,hc,Rh,q['face'],foot,size,K,view)
    ln=np.zeros((h,w)); R=max(1,round(inner*K))
    for rr in range(1,R+1):
        for d in range(8):
            dx,dy=round(rr*math.cos(d*math.pi/4)),round(rr*math.sin(d*math.pi/4)); z2,g2=np.roll(Z,(dy,dx),(0,1)),np.roll(G,(dy,dx),(0,1)); ln=np.maximum(ln,(al&(z2>-900)&(g2!=G))*np.clip((z2-Z-1.1)/1.6,0,1))
    ln=nd.gaussian_filter(ln,K*.06)[...,None]*.88; img=img*(1-ln)+dark*.75*ln
    ds,(iy,ix)=nd.distance_transform_edt(~al,return_indices=True); o=np.clip(line*K-ds+.5,0,1)*(~al); near=dark[iy,ix]; edge=np.array(ink)*.62+near*.34
    a=np.where(al,1.,o); img=np.where(al[...,None],img,edge); return np.dstack([np.clip(img,0,255),a*255])
def bare(S,view,size,foot,K=4,sup=2,pat=None):
    """any scene of any toolset, without the face"""
    a=look(S,None,None,None,None,view=view,size=size,foot=foot,K=K*sup,pat=pat); h,w=a.shape[:2]; al=a[...,3:]/255; f=lambda x:x.reshape(h//sup,sup,w//sup,sup,-1).mean((1,3)); A_=f(al); C=f(a[...,:3]*al)/np.maximum(A_,1e-6); return np.dstack([C,A_*255]).clip(0,255).round().astype('uint8')
def drawface(img,mask,sp,hc,Rh,face,foot,size,K,view):
    hk=sp.headk; f=view@Rh[:,0]
    if f[2]<-.35: return
    r=(6.9,7.3,6.2); H=size[1]
    def pt(z,y):
        s=max(0,1-(y/r[1])**2-(z/r[2])**2); p=view@(hc+Rh@(A(r[0]*math.sqrt(s)+.15,y,z)*hk)); return (p[0]+foot[0])*K,(H-foot[1]-p[1])*K
    ss=2; lay=Image.new('RGBA',(img.shape[1]*ss,img.shape[0]*ss),(0,0,0,0)); d=ImageDraw.Draw(lay)
    def poly(P,c): d.polygon([tuple(v*ss for v in pt(*p)) for p in P],fill=c)
    def ell(z,y,a,b,c,n=28,t0=0,t1=360,flat=None): poly([(z+a*math.cos(math.radians(t)),min(flat,y+b*math.sin(math.radians(t))) if flat is not None else y+b*math.sin(math.radians(t))) for t in np.linspace(t0,t1,n)],c)
    def stroke(Q,wd,c):
        """tapered line through points (z,y), thickest in the middle"""
        Q=np.array(Q,float); t=np.linspace(0,1,24); u=np.linspace(0,1,len(Q)); C=np.c_[np.interp(t,u,Q[:,0]),np.interp(t,u,Q[:,1])]
        if len(Q)==3: C=((1-t)**2)[:,None]*Q[0]+(2*t*(1-t))[:,None]*Q[1]+(t*t)[:,None]*Q[2]
        g=np.gradient(C,axis=0); n=np.c_[-g[:,1],g[:,0]]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; k=(wd*(.35+.65*np.sin(np.pi*t)))[:,None]/2; poly([*(C+n*k),*(C-n*k)[::-1]],c)
    br=tuple(sp.brow)+(255,); ink=(44,20,24,255); skin=tuple(int(v) for v in sp.facem.r[1])+(255,); eye=np.array(sp.eye); e0=tuple((eye*.5).astype(int))+(255,); e1=tuple(np.clip(eye*1.75+14,0,255).astype(int))+(255,); lip=(120,38,36,255)
    for s in(1,-1):
        if (view@(Rh@A(.75,0,.62*s)))[2]<.02: continue
        z,y=2.85*s,-.5
        if face in('happy','sleep','calm','hurt'):
            up=.9 if face=='happy' else -.7; stroke([(z-1.35,y-.1),(z,y+up*1.3),(z+1.35,y-.1)],.62,ink)
        else:
            top={'angry':y+1.25,'shut':y+1.55,'sad':y+1.5,'grin':y+1.6}.get(face,2.0+y); hh=2.5 if face=='shock' else 2.2
            ell(z,y,1.7,hh,(255,250,238,255),flat=top+.1); ell(z-.10*s,y-.1,(.85 if face=='shock' else 1.28),hh*.9,e0,flat=top); ell(z-.10*s,y-.95,.92,hh*.42,e1); ell(z-.10*s,y-.05,.62,.95,(28,16,20,255)); ell(z+.45,y+.8,.46,.55,(255,255,255,255),flat=top)
            sl={'angry':.42,'grin':.2}.get(face,0)*s; stroke([(z-1.95,top-.35-sl),(z,top+.5),(z+1.95,top-.35+sl)],.8,ink)
        by=y+3.5+{'shock':.7,'happy':.4}.get(face,0); t={'angry':.75,'grin':.45,'sad':-.6,'hurt':-.5}.get(face,0)*s; stroke([(z-1.7,by-t),(z,by+.35),(z+1.7,by+t)],.85,br)
    stroke([(.15,-1.9),(.55,-2.35),(.1,-2.5)],.34,skin)
    m=-4.35; o_=poly; W_=1.3 if face in('grin','angry') else 1.1; poly=lambda P,c:o_([(a*W_,m+(b-m)*W_) for a,b in P],c)
    if face=='grin': poly([(-1.5,m+.45),(0,m+.2),(1.9,m+.65),(1.35,m-.55),(.2,m-.95),(-.9,m-.5)],lip); poly([(-1.25,m+.38),(0,m+.12),(1.65,m+.52),(1.35,m+.0),(0,m-.3),(-1.0,m-.02)],(255,250,240,255))
    elif face=='angry': poly([(-1.5,m+.15),(0,m+.5),(1.5,m+.15),(1.35,m-.75),(0,m-.55),(-1.35,m-.75)],lip); poly([(-1.25,m+.08),(0,m+.36),(1.25,m+.08),(1.12,m-.55),(0,m-.38),(-1.12,m-.55)],(255,250,240,255)); stroke([(-1.2,m-.2),(0,m),(1.2,m-.2)],.16,lip)
    elif face in('happy','shock','talk','hurt'): ell(0,m,1.25 if face!='shock' else .9,.95 if face!='shock' else 1.3,lip,flat=m+.45 if face=='happy' else None); ell(0,m-.45,.75,.4,(206,92,82,255))
    else: stroke([(-1.1,m),(0,m-.15),(1.1,m+.1)],.3,ink)
    lay=np.asarray(lay.resize((img.shape[1],img.shape[0]),Image.LANCZOS)).astype(float); a=lay[...,3:]/255*nd.gaussian_filter(mask.astype(float),K*.05)[...,None]*mask[...,None]; img[:]=img*(1-a)+lay[...,:3]*a
def hd(sp,p,K=2,sup=None,**k):
    """K output pixels per unit, sampled finer and averaged"""
    if getattr(sp,'cell',None): k.setdefault('size',sp.cell); k.setdefault('foot',sp.foot)
    sup=sup or {2:4,4:2,8:1}.get(K,2); S,q,hc,Rh=build(sp,p); a=look(S,sp,q,hc,Rh,K=K*sup,**k); h,w=a.shape[:2]; al=a[...,3:]/255
    f=lambda x:x.reshape(h//sup,sup,w//sup,sup,-1).mean((1,3)); A_=f(al); C=f(a[...,:3]*al)/np.maximum(A_,1e-6); return np.dstack([C,A_*255]).clip(0,255).round().astype('uint8')
