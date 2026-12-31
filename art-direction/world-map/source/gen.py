import numpy as np, sys
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
from layout import *
F=np.float32
def h2(i,j,s): 
    n=(i.astype(np.int64)*374761393+j.astype(np.int64)*668265263+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffffff)/F(0xffffff)
def noise(x,y,s=0):
    i=np.floor(x);j=np.floor(y);fx=(x-i).astype(F);fy=(y-j).astype(F);i=i.astype(np.int64);j=j.astype(np.int64)
    a=fx*fx*fx*(fx*(fx*6-15)+10);b=fy*fy*fy*(fy*(fy*6-15)+10)
    def g(di,dj):
        t=h2(i+di,j+dj,s)*2*np.pi; return np.cos(t)*(fx-di)+np.sin(t)*(fy-dj)
    n0=g(0,0)*(1-a)+g(1,0)*a; n1=g(0,1)*(1-a)+g(1,1)*a
    return ((n0*(1-b)+n1*b)*1.5).astype(F)
import ctypes,os
_L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libnz.so')); _p=lambda a:a.ctypes.data_as(ctypes.c_void_p); _c=lambda a:np.ascontiguousarray(a,F)
def fbm(x,y,o=5,s=0,g=.5):
    x=_c(x);y=_c(y);r=np.empty_like(x);_L.fbm(_p(x),_p(y),_p(r),ctypes.c_int64(x.size),o,s,ctypes.c_float(g));return r
def ridged(x,y,o=5,s=0):
    x=_c(x);y=_c(y);r=np.empty_like(x);_L.ridged(_p(x),_p(y),_p(r),ctypes.c_int64(x.size),o,s);return r
def ss(a,b,x): t=((x-a)/(b-a)).clip(0,1); return t*t*(3-2*t)
def ell(U,V,e): return (1-np.sqrt(((U-e[0])/e[2])**2+((V-e[1])/e[3])**2))*min(e[2],e[3])
def smax(a,b,k): h=(.5+.5*(a-b)/k).clip(0,1); return b*(1-h)+a*h+k*h*(1-h)
def catmull(pts,n=14):
    p=[np.array(q,float) for q in pts]; p=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; out=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(.5*((2*p[i])+(-p[i-1]+p[i+1])*t+(2*p[i-1]-5*p[i]+4*p[i+1]-p[i+2])*t*t+(-p[i-1]+3*p[i]-3*p[i+1]+p[i+2])*t**3))
    out.append(p[-2]); return np.array(out)
def polyd(U,V,pts):
    p=np.array(pts,F); p=np.c_[p,np.zeros(len(p),F)] if p.shape[1]==2 else p; p=_c(p); U=_c(U);V=_c(V);o=np.empty_like(U);v=np.empty_like(U)
    _L.polyd(_p(U),_p(V),_p(o),_p(v),ctypes.c_int64(U.size),_p(p),len(p)); return o,v
def cells(U,V,sz,ang,s):
    c,sn=np.cos(ang),np.sin(ang); x=(U*c-V*sn)/sz; y=(U*sn+V*c)/(sz*.7); j=np.floor(y); x=x*(.7+.6*h2(j,j*0,s)); x=x+h2(j,j*0+3,s); i=np.floor(x)
    return h2(i,j,s+5),np.minimum(np.minimum(x-i,1-(x-i)),np.minimum(y-j,1-(y-j))*.8),(y-j)
def lerp(a,b,t): return a+(b-a)*(t[...,None] if np.ndim(a)>np.ndim(t) or np.ndim(b)==1 or np.ndim(a)==1 else t)
def C(h): h=h.lstrip('#'); v=np.array([int(h[i:i+2],16) for i in (0,2,4)],F)/255; return v
def gen(u0,v0,u1,v1,W,H):
    U,V=np.meshgrid(np.linspace(u0,u1,W,dtype=F),np.linspace(v0,v1,H,dtype=F)); px=(u1-u0)/W
    wu=U+1.0*fbm(U*.9,V*.9,4,11)+.34*fbm(U*3.2,V*3.2,5,12); wv=V+.9*fbm(U*.9,V*.9,4,21)+.34*fbm(U*3.2,V*3.2,5,22)
    f=np.full(U.shape,-9,F)
    for b in BLOBS: f=smax(f,ell(wu,wv,b),.25)
    for b in BITES: f=-smax(-f,ell(wu,wv,b)*1.0,.12)
    i1=U+.30*fbm(U*1.9,V*1.9,5,31); i2=V+.26*fbm(U*1.9,V*1.9,5,41)
    for b in ISLES: f=smax(f,ell(i1,i2,b),.05)
    f=f+.03*fbm(U*7,V*7,4,51)
    lake=np.full(U.shape,-9,F)
    for b in LAKES: lake=np.maximum(lake,ell(U+.42*fbm(U*1.8,V*1.8,5,61),V+.30*fbm(U*1.8,V*1.8,5,71),b))
    li=ell(U+.02*fbm(U*9,V*9,3,5),V+.02*fbm(U*9,V*9,3,6),LAKE_ISLE)
    lake=np.where(li>0,-li*1.5,np.minimum(lake,-li*1.5) if False else np.where(lake>0,np.minimum(lake,-li),lake))
    coast=f.copy()
    # base height
    h=np.where(f>0,.012+.075*ss(0,.55,f)+.02*ss(0,.06,f),f*.6)
    h=h+np.where(f>0,ss(.02,.35,f)*(.035*fbm(U*2.2,V*2.2,5,81)+.02*fbm(U*6,V*6,4,82)),0)
    mt=np.zeros(U.shape,F); mu=U+.10*fbm(U*3,V*3,4,91); mv=V+.09*fbm(U*3,V*3,4,92)
    rg=ridged(U*2.6,V*2.9,6,101); rf=ridged(U*6.5,V*7,5,111)
    for pts,w in RIDGES:
        d,val=polyd(mu,mv,catmull(pts,6)); e=(1-d/(w*(.75+.7*val))).clip(0,1); m=val*(e**1.35)*(.62+.42*rg+.16*rf)+val*.10*(rf-.4)*ss(0,.4,e); mt=np.maximum(mt,m)
    vu,vv,vh,vr=VOLCANO; d=np.hypot(U-vu,(V-vv)*1.12); e=(1-d/vr).clip(0,1); an=np.arctan2(V-vv,U-vu); vo=vh*e**1.7*(1+.10*np.sin(an*13+3*rg)*ss(0,.3,e)*ss(1,.7,e)); vo=np.where(d<.075,np.minimum(vo,vh*.70+d*1.2),vo); mt=np.maximum(mt,vo)
    h=np.where(f>0,h+mt*ss(0,.14,f),h)
    # desert mesas
    des=np.maximum.reduce([ell(U,V,b) for b in BIOME['desert']]); q=fbm(U*2.4,V*2.4,4,121); mesa=ss(.2,.24,q)*.09+ss(.33,.37,q)*.08; mesa*=ss(.1,.3,des)*ss(.35,.55,np.hypot(U-6.75,V-7.0)); 
    dune=(1-np.abs(np.sin((U*1.1+V*2.4+.5*fbm(U*1.5,V*1.5,3,131))*9)))**1.5*.018*ss(.05,.3,des)*(1-ss(0,.02,mesa)); h=np.where(f>0,h+mesa+dune,h)
    # fen flat
    fen=np.maximum.reduce([ell(U,V,b) for b in BIOME['fen']]); ff=ss(0,.25,fen)*(f>0); pn=fbm(U*4.5,V*5.5,4,141); h=h*(1-ff)+ff*(.02+.035*pn)*ss(0,.05,f)
    # amber plain sunk flat
    am=np.maximum.reduce([ell(U+.42*fbm(U*1.5,V*1.5,5,151),V+.36*fbm(U*1.5,V*1.5,5,152),b) for b in BIOME['amber']]); af=ss(-.04,.06,am)*ss(0,.05,f); h=h*(1-af)+af*(.055+.03*fbm(U*5,V*5,3,153))
    # lakes and rivers
    h=np.where(f>0,h*(1-ss(-.16,0,lake))+ss(-.16,0,lake)*(-.05*ss(0,.05,lake)+.018*(1-ss(-.03,0.0,lake))),h)
    rd=np.full(U.shape,9,F)
    ru=U+.05*fbm(U*4,V*4,3,161)+.012*fbm(U*16,V*16,2,162); rv=V+.05*fbm(U*4,V*4,3,171)+.012*fbm(U*16,V*16,2,172)
    for r in RIVERS:
        n=len(r); p=catmull([(a[0],a[1],.012+.026*k/(n-1)) for k,a in enumerate(r)],8); d,wv_=polyd(ru,rv,p); rd=np.minimum(rd,d-wv_)
    k=ss(0,.10,rd); h=np.where(f>0,np.where(rd<0,-.02,np.minimum(h,h*k+.010*(1-k))),h)
    rdw=(rd<0)&(f>0)
    # roads
    ro=np.full(U.shape,9,F)
    wu2=U+.03*fbm(U*3.5,V*3.5,3,181); wv2=V+.03*fbm(U*3.5,V*3.5,3,191)
    for r in ROADS: d,_=polyd(wu2,wv2,catmull(r,8)); ro=np.minimum(ro,d)
    land=h>0
    # site pads: flatten under towns
    for k_,r_ in dict(saltbreak=.2,underfoot=.3,solanterre=.32,tarriance=.18,glasswell=.24,coldhearth=.2,farmooring=.14,gloamwater=.2,emberspan=.16,quiet=.12,held=.08,lamptemple=.15,drowned=.1,lowroad=.09,lowroad2=.09).items():
        a,b=P[k_]; d=np.hypot(U-a,V-b); w=ss(r_*1.35,r_*.7,d); t=dict(emberspan=.2,quiet=.14,solanterre=.05,coldhearth=.1).get(k_,.045); h=np.where((h>0)|(k_ in('held',)),h*(1-w)+w*t,h)
    a,b=P['torkessel']; d=np.hypot(U-a,(V-b)*1.15); tor=.20*ss(.34,.20,d+.03*fbm(U*8,V*8,3,7)); h=np.maximum(h,np.where(h>0,h*.5+tor,h))
    # ---------- colour
    ds=edt(land)*px; dw=edt(~land)*px   # distance inside land / into water
    B={}; jit=.62*fbm(U*1.7,V*1.7,6,201)
    for n,es in BIOME.items(): B[n]=np.maximum.reduce([ (1-np.sqrt(((U-e[0])/e[2])**2+((V-e[1])/e[3])**2)) for e in es])+jit*(1 if n!='amber' else 0)
    names=list(B); S=np.stack([B[n] for n in names]); S=np.exp(S*9-(S*9).max(0)); S/=S.sum(0); wt={n:S[i] for i,n in enumerate(names)}
    n1=fbm(U*3,V*3,5,211)*.5+.5; n2=fbm(U*14,V*14,4,221)*.5+.5; n3=fbm(U*45,V*45,3,231)*.5+.5
    pal=dict(meadow=('6f9a3f','a9bf55'),coast_grey=('8f9a5c','b9ac74'),karst=('8a9a50','c0b36a'),forest=('4f7f3c','7c9f48'),lake=('6d9a56','9dbb68'),snow=('d3dde8','f3f3ee'),sun=('94aa4a','d2c26a'),amber=('d98a22','f7c24a'),border=('a89548','cdb25c'),desert=('d9a763','efd092'),fen=('56704a','8b9356'),isle=('6fae4d','aecb5c'),volcanic=('5a4a48','86685a'),bleak=('6d7468','8f907a'),far=('5f8f56','9ab36a'))
    col=np.zeros(U.shape+(3,),F); vary=ss(.25,.75,n1*.65+n2*.35)
    for n in names: col+=wt[n][...,None]*lerp(C(pal[n][0]),C(pal[n][1]),vary)
    # fields
    fm=ss(.30,.55,wt['karst']+wt['sun']*.8+.0*n1)*ss(.50,.53,fbm(U*1.5,V*1.5,4,241)*.75+.50)
    fm=np.maximum(fm,ss(.75,.35,np.hypot((U-3.4),(V-5.0)*1.3))*ss(.5,.8,wt['meadow'])*ss(.45,.5,n1)); gy,gx=np.gradient(gf(h,1.2)/px); sl=np.hypot(gx,gy)
    fm=fm*ss(.5,.25,sl)*(mt<.05)*ss(.05,.09,ds)*ss(.03,.05,ro)
    an=.35; cid,ce,cy=cells(U+.10*fbm(U*1.3,V*1.3,2,8),V+.10*fbm(U*1.3,V*1.3,2,9),.19,an,7)
    fc=np.array([C(c) for c in('d9b955','b9b24d','8fa845','c79a4a','e2cd78','7d9a3e','a98b52')],F)[(cid*6.99).astype(int)]
    st_=.93+.10*(np.sin(cy*2*np.pi*7)>0); fc=fc*st_[...,None]; edge=ss(.05,.09,ce); fc=lerp(C('5f7a35'),fc,edge); fm=fm*(cid<.86); col=lerp(col,fc,fm*.92)
    # rock by slope / height
    rock=ss(.55,1.15,sl+.35*(rf-.5))*ss(.05,.10,h); rk=lerp(C('8d7f72'),C('c5b49a'),ss(.3,.7,n2)); rk=lerp(rk,rk*np.array([1.15,.78,.55],F),ss(.4,.7,wt['desert'])); rk=lerp(rk,C('4b3d3e')*(.8+.5*n2)[...,None],ss(.3,.6,wt['volcanic'])); rk=lerp(rk,C('8a90a3')*(.85+.3*n2)[...,None],ss(.4,.7,wt['snow'])); col=lerp(col,rk,rock)
    alp=ss(.22,.34,mt+.05*n2); col=lerp(col,lerp(C('9b8f80'),C('b9aa94'),n2)*1.0,alp*.75*(1-wt['volcanic']))
    snow=ss(.40,.52,h+.10*(n2-.5)+.25*wt['snow'])*ss(1.7,.8,sl)*(1-ss(.2,.5,wt['volcanic'])); col=lerp(col,C('f4f5f6'),snow)
    lava=np.zeros(U.shape,F); d=np.hypot(U-vu,(V-vv)*1.12); lava=np.where(d<.07,1,0)*1.0; lr=ss(.035,.0,np.abs(np.sin(an_:=np.arctan2(V-vv,U-vu)*1.5+1.2*fbm(U*5,V*5,3,9)+.6))*d)*ss(.55,.1,d)*(d>.06)*ss(.1,.5,np.sin(np.arctan2(V-vv,U-vu)+.4)); lava=np.maximum(lava,lr); col=lerp(col,C('ff8a2a'),lava)
    # amber glass cracks
    ck=ridged(U*7,V*7,4,251); ag=lerp(C('d47a16'),C('ffd766'),ss(.35,.85,ck)); col=lerp(col,ag,af)
    # beach
    bw=.035+.035*n1+.05*ss(.3,.7,wt['coast_grey'])+.03*wt['isle']; be=ss(bw,bw*.55,ds)*ss(.6,.3,sl)*(1-ss(.3,.6,wt['snow']))*(1-af)*(coast<.25); sand=lerp(C('ecd9a4'),C('d9cbb0'),ss(.3,.7,wt['coast_grey'])); sand=lerp(sand,C('6b5a58'),ss(.4,.7,wt['volcanic'])); col=lerp(col,sand,be)
    bank=ss(.05,.01,ds)*(coast>=.25)*(1-wt['snow'])*(1-wt['fen']); col=lerp(col,C('c9c087'),bank*.6)
    # road
    rw=.021; rm=ss(rw,rw*.6,ro+.005*(n3-.5))*land; rs=ss(rw*2.0,rw*.9,ro)*land; col=lerp(col,col*.72,rs*.75); col=lerp(col,lerp(C('f3e3b5'),C('e2c88f'),n3),rm)
    # paint mottling
    col=col*(.90+.13*n2+.09*n3)[...,None]
    # water colour, by distance from shore, with a warm shelf
    dd=dw+.05*(n1-.5)*ss(0,.15,dw); shelf=lerp(C('9fe0cf'),C('49b8bd'),ss(0,.10,dd)); w=lerp(shelf,C('2b8fae'),ss(.08,.32,dd)); w=lerp(w,C('1f6f9c'),ss(.28,.8,dd)); w=lerp(w,C('1b5c8c'),ss(.7,1.8,dd))
    inland=ss(.0,.12,coast); w=lerp(w,lerp(C('7fd0c8'),C('3b9db8'),ss(0,.06,dw)),inland); w=lerp(w,C('6f8f6a'),ss(.4,.8,wt['fen'])*inland*.7); w=lerp(w,C('8fc3d6'),ss(.4,.9,wt['snow'])*ss(.3,0,dw)*.6)
    foam=np.zeros(U.shape,F)
    for r0,wd,a_ in((.012,.012,.95),(.052,.010,.55),(.098,.008,.30)): foam=np.maximum(foam,a_*ss(wd,wd*.3,np.abs(dw-r0-.012*(n2-.5)*2))*ss(.35,.5,fbm(U*9,V*9,3,261+int(r0*1000))*.5+.5+(.25 if r0<.02 else 0)))
    foam*=(1-inland*.7); w=lerp(w,C('fbfff6'),foam); wc=ss(.985,1.0,ridged(U*3.2,V*7,3,271)+.12*n2)*ss(.2,.5,dw)*.0; 
    water=lerp(w,C('fbfff6'),wc)
    return dict(U=U,V=V,h=h,col=col.clip(0,1),water=water.clip(0,1),land=land,wt=wt,ro=ro,rd=rd,ds=ds,dw=dw,sl=sl,fm=fm,mt=mt,af=af,lava=lava,coast=coast,n1=n1,n2=n2,snow=snow,am=am)
if __name__=='__main__':
    import cv2; g=gen(0,0,16,9,1280,720)
    im=np.where(g['land'][...,None],g['col'],g['water']); gy,gx=np.gradient(g['h']/(16/1280)); sh=(1-.55*(gx*.7+gy*.7)*-1).clip(.55,1.35); im=im*np.where(g['land'],(1+.5*(-gx*-.7+ -gy*-.7)).clip(.5,1.4),1)[...,None]
    im=(im.clip(0,1)*255).astype(np.uint8)[...,::-1].copy()
    for k,(a,b) in P.items(): cv2.circle(im,(int(a*80),int(b*80)),4,(0,0,255),-1); cv2.putText(im,k,(int(a*80)+5,int(b*80)),0,.4,(0,0,0),1)
    cv2.imwrite('flat.png',im); print({k:(float(g['h'][int(b*80)-1,int(a*80)-1])) for k,(a,b) in P.items()})
