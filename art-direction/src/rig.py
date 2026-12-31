"""Jointed Caz. Parts are cut from the approved drawings, bent smoothly at the joints, and put on the game's pixel grid."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
P='scratch/w/'; SC=.345; GW,GH,OX,OY=300,210,130,196     # canvas in world pixels; OX,OY = the point on the ground below the hips
A=np.asarray(Image.open(P+'gen/cazchop.png').convert('RGBA')).astype('float32')/255
pt=lambda *a:np.array(a,'float32')
def cut(poly,keep=None):
    im=Image.new('L',(A.shape[1],A.shape[0])); ImageDraw.Draw(im).polygon([tuple(p) for p in poly],fill=1); m=(np.asarray(im)>0)&(A[...,3]>.4)
    if keep is not None: m&=keep
    y,x=np.where(m); return dict(x=x+.5,y=y+.5,c=A[y,x,:3].copy(),a=np.ones(len(x),'float32'))
def recolor(p,mask,rgb): p['c'][mask]=p['c'][mask]*0+np.array(rgb,'float32')
RED=lambda c:(c[:,0]>.42)&(c[:,0]>c[:,1]*2.9)&(c.mean(1)<.36)
DRK=lambda c:(c[:,0]-c[:,2]<.09)&(c.mean(1)>.13)&(c.mean(1)<.33)
def keep(p,m):
    return {k:p[k][m] for k in p}
def inpaint(p,bad,good_=RED):
    """hidden cloth: carry the nearest visible cloth across"""
    x0,y0=int(p['x'].min()),int(p['y'].min()); w,h=int(p['x'].max())-x0+1,int(p['y'].max())-y0+1; ok=np.zeros((h,w),bool); C=np.zeros((h,w,3),'float32'); xi=(p['x']-.5).astype(int)-x0; yi=(p['y']-.5).astype(int)-y0
    lum=p['c'].mean(1); good=~bad&good_(p['c']); ok[yi[good],xi[good]]=1; C[yi,xi]=p['c']; i=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True); F=np.stack([nd.uniform_filter(C[i[0],i[1]][...,k],7) for k in range(3)],-1); p['c'][bad]=F[yi[bad],xi[bad]]*.92
# ---------- the parts ----------
PT={}
r,g,b=A[...,0],A[...,1],A[...,2]; lum=A[...,:3].mean(-1)
PT['head']=cut([(205,205),(335,205),(335,300),(306,292),(290,306),(276,301),(262,292),(253,286),(246,287),(236,285),(222,281),(205,280)])
PT['neck']=cut([(238,280),(268,290),(276,303),(266,309),(258,318),(250,323),(241,310)])
PT['torso']=cut([(203,747),(210,735),(222,720),(240,710),(262,707),(280,716),(290,735),(290,755),(292,768),(282,782),(274,793),(283,803),(255,806),(238,808),(196,792),(196,778),(204,772)])
t=PT['torso']; skin=(t['c'][:,0]>.5)&(t['c'][:,1]>.33)&(t['c'][:,0]-t['c'][:,2]>.12)&(t['y']<775); band=(t['c'].mean(1)>.45)&(t['y']<775); bad=nd.binary_dilation(np.zeros((1,1)))if 0 else skin|band
im=Image.new('L',(A.shape[1],A.shape[0])); ImageDraw.Draw(im).polygon([(226,745),(232,724),(250,714),(268,716),(292,732),(292,770),(268,762),(256,757),(238,762)],fill=1); arm=np.asarray(im)>0; inpaint(t,bad|arm[(t['y']-.5).astype(int),(t['x']-.5).astype(int)])
gear=(r-b>.14)&(lum>.16)|(lum>.42); gear=nd.binary_dilation(nd.binary_opening(gear,iterations=1),iterations=3)
PT['gear']=cut([(192,776),(214,780),(262,780),(284,804),(262,808),(238,812),(238,838),(236,862),(222,871),(206,868),(203,850),(212,838),(218,824),(205,834),(190,840),(174,837),(168,825),(172,806),(180,797),(192,794)],gear)
PT['pelvis']=cut([(186,800),(200,792),(275,800),(270,828),(246,850),(214,852),(190,838),(180,818)]); q=PT['pelvis']; iy,ix=(q['y']-.5).astype(int),(q['x']-.5).astype(int); inpaint(q,gear[iy,ix]|~DRK(q['c']),DRK)
q=PT['gear']; PT['gear']=keep(q,~((q['c'][:,0]>.35)&(q['c'][:,0]>q['c'][:,1]*2.3)))
PT['leg']=cut([(1331,383),(1340,374),(1378,374),(1434,408),(1448,440),(1442,455),(1455,475),(1478,490),(1502,503),(1510,532),(1403,532),(1406,505),(1412,490),(1398,470),(1378,468),(1370,450),(1332,420),(1322,402)])
q=PT['leg']; m=(q['x']<1346)&((q['c'][:,0]-q['c'][:,2]>.13)|(q['c'].mean(1)>.33)|(q['c'].mean(1)<.12)); inpaint(q,m,DRK)
PT['arm']=cut([(976,760),(978,745),(992,736),(1008,738),(1016,752),(1020,768),(1028,778),(1045,797),(1064,815),(1078,826),(1090,838),(1086,857),(1070,857),(1058,846),(1056,836),(1035,822),(1016,804),(1004,790),(990,774)])
PT['garm']=cut([(286,308),(299,316),(301,330),(293,345),(284,355),(284,370),(282,385),(268,393),(255,401),(245,407),(235,411),(222,408),(222,417),(211,417),(199,406),(199,397),(210,389),(222,388),(238,385),(240,370),(243,357),(258,345),(260,335),(270,318),(278,311)])
PT['fist']=cut([(199,397),(208,389),(220,392),(224,405),(222,417),(211,417),(199,406)])
PT['cape']=cut([(826,770),(840,744),(870,738),(905,740),(958,758),(975,752),(996,766),(996,774),(968,783),(950,797),(930,817),(905,821),(886,850),(872,862),(860,846),(842,838)])
q=PT['cape']; PT['cape']=keep(q,(q['x']<984)&~((q['x']>955)&~RED(q['c'])&(q['c'][:,0]<.3))&~((q['x']>905)&(q['y']>788)&(q['c'][:,0]<.3)))
# axe: head as drawn, handle rebuilt in one piece from the bit seen between the hands
hx=cut([(20,295),(150,295),(150,330),(146,366),(150,372),(148,392),(140,395),(120,460),(20,460)]); hx=keep(hx,~((hx['y']>395)&(hx['x']>66)&(hx['c'][:,0]>.3)&(hx['c'][:,0]>hx['c'][:,1]*1.9)&(np.hypot(hx['x']-85,hx['y']-366)>40))); hx=keep(hx,~((hx['y']>425)&(hx['x']>78)&(hx['x']+hx['y']>520))); po=cut([(264+14.5*np.cos(q_),418+14.5*np.sin(q_)) for q_ in np.arange(0,6.28,.3)]); ax=pt(264-85,418-366); L=np.hypot(*ax); ux=ax/L; uy=pt(-ux[1],ux[0]); O=pt(85,366)
H=dict(x=[],y=[],c=[])
for s in np.arange(60,L-8,.7):
    ss=101+abs((s-101)%28-14)*1.0
    for v in np.arange(-9,8.5,.7):
        qx=O+ux*ss+uy*v; c=A[int(qx[1]),int(qx[0])]
        if c[0]>.3 and c[0]>c[1]*2.3: c=np.array([.05,.04,.05,1])
        if c[3]>.4: w=O+ux*s+uy*v; H['x'].append(w[0]);H['y'].append(w[1]);H['c'].append(c[:3])
H={k:np.array(v,'float32') for k,v in H.items()}; H['a']=np.full(len(H['x']),.49,'float32')
cat=lambda *p:{k:np.concatenate([q[k] for q in p]) for k in 'xyca'}
PT['axe']=cat(H,hx,po)
# source joints
J=dict(head=[pt(250,288),pt(262,240)],neck=[pt(250,316),pt(256,290)],torso=[pt(236,795),pt(262,720)],gear=[pt(236,795),pt(262,720)],pelvis=[pt(230,805),pt(256,730)],
 leg=[pt(1349,398),pt(1414,438),pt(1431,492),pt(1482,512)],arm=[pt(996,756),pt(1022,791),pt(1064,836),pt(1078,848)],garm=[pt(284,325),pt(263,370),pt(226,398),pt(209,405)],fist=[pt(226,398),pt(209,405)],
 cape=[pt(985,768),pt(935,775),pt(890,795),pt(850,820)],axe=[pt(85,366),pt(264,418)])
BLEND=dict(leg=15,arm=9,garm=9,cape=26)
ang=lambda a,b:np.arctan2(b[1]-a[1],b[0]-a[0])
def bend(name,K,scale=None):
    """move every pixel with the bone it sits on, sharing it between two bones near a joint"""
    p=PT[name]; S=J[name]; X=np.stack([p['x'],p['y']],1).astype('float32'); n=len(S)-1; W=np.ones((len(X),n),'float32'); bl=BLEND.get(name,10)
    for i in range(1,n):
        d1=(S[i]-S[i-1])/np.hypot(*(S[i]-S[i-1])); d2=(S[i+1]-S[i])/np.hypot(*(S[i+1]-S[i])); d=d1+d2; d/=np.hypot(*d); s=np.clip(((X-S[i])@d)/bl*.5+.5,0,1); s=s*s*(3-2*s); W[:,:i]*=(1-s)[:,None]; W[:,i:]*=s[:,None]
    W/=W.sum(1,keepdims=True); out=0
    for i in range(n):
        th=ang(K[i],K[i+1])-ang(S[i],S[i+1]); k=np.hypot(*(K[i+1]-K[i]))/np.hypot(*(S[i+1]-S[i])); d=(S[i+1]-S[i])/np.hypot(*(S[i+1]-S[i])); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]],'float32'); Y=X-S[i]; Y=Y+np.outer((Y@d)*(k-1),d) if abs(k-1)<.6 else Y
        out=out+W[:,i:i+1]*(Y@R.T+K[i])
    return out
def splat(name,Y,tint=None):
    """to the pixel grid, by area"""
    p=PT[name]; x=np.floor(Y[:,0]*SC+OX).astype(int); y=np.floor(Y[:,1]*SC+OY).astype(int); m=(x>=0)&(x<GW)&(y>=0)&(y<GH); i=y[m]*GW+x[m]; a=p['a'][m]; N=GW*GH
    Q=np.bincount(i,a,N); C=np.stack([np.bincount(i,a*p['c'][m,k]**2.2,N) for k in range(3)],1)/np.maximum(Q,1e-3)[:,None]; C=np.clip(C,0,1)**(1/2.2); M=(Q*SC*SC>.46).reshape(GH,GW); C=C.reshape(GH,GW,3)
    M=nd.binary_closing(np.pad(M,2),iterations=1)[2:-2,2:-2]&(Q.reshape(GH,GW)>0); q=M[...,None]; bl=np.stack([nd.gaussian_filter(C[...,k]*M,.8) for k in range(3)],-1)/np.maximum(nd.gaussian_filter(M.astype(float),.8),1e-3)[...,None]; C=C+(C-bl)*.42; g=C.mean(-1,keepdims=True); C=np.clip(g+(C-g)*1.1,0,1)
    if tint is not None: C=C*np.array(tint)
    return C*q,M
def hairlag(Y,K,deg):
    """the spikes at the back and top trail behind the skull"""
    p=PT['head']; w=np.clip((258-p['x'])/52,0,1)**1.3; w=np.maximum(w,np.clip((236-p['y'])/30,0,1)**1.3*.6)*np.clip((292-p['y'])/16,0,1); th=ang(K[0],K[1])-ang(*J['head']); c=K[0]+rot(pt(8,-33),th); a=deg*D*w; d=Y-c; return c+np.stack([d[:,0]*np.cos(a)-d[:,1]*np.sin(a),d[:,0]*np.sin(a)+d[:,1]*np.cos(a)],1)
def draw(layers):
    """layers: (name, joints, tint, group). Cut edges inside a group carry no ink; the group's outer edge gets it back."""
    out=np.zeros((GH,GW,4),'float32'); acc={}
    for name,K,tint,grp in layers:
        Y=bend(name,[np.asarray(k,'float32') for k in K])
        if isinstance(grp,tuple): Y=hairlag(Y,K,grp[1]); grp=None
        C,M=splat(name,Y,tint); out[M,:3]=C[M]; out[M,3]=1
        if grp:
            g=acc.get(grp,np.zeros_like(M))|M; acc[grp]=g; e=g&~nd.binary_erosion(g,border_value=0); e&=M; l=out[...,:3].mean(-1); f=e&(l>.13); out[f,:3]*=.34
    k,n=nd.label(out[...,3]>0,np.ones((3,3)))
    if n>1:
        s=np.bincount(k.ravel()); 
        for i in range(1,n+1):
            if s[i]<8: out[k==i]=0
    return out
def ik(a,b,l1,l2,side):
    """middle joint of a two-bone limb; the end is pulled in if it is out of reach"""
    d=np.asarray(b)-a; L=np.hypot(*d); m=(l1+l2)*.998
    if L>m: b=a+d*m/L; d=b-a; L=m
    L=max(L,abs(l1-l2)+1); c=(l1*l1+L*L-l2*l2)/(2*l1*L); t=np.arctan2(d[1],d[0])+side*np.arccos(np.clip(c,-1,1)); return a+l1*np.array([np.cos(t),np.sin(t)]),b
rot=lambda v,t:np.array([v[0]*np.cos(t)-v[1]*np.sin(t),v[0]*np.sin(t)+v[1]*np.cos(t)]); D=np.pi/180
