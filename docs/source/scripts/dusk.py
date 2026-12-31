"""Sennet Strand at other hours: the same painting, lit again."""
from relight import *
def duskbase(cx=0,cy=0,Z=1.,hour='dusk',star=None,pool=.0,huts=True,ext=False):
    N=128 if ext else 0; cy=cy+(0 if ext else 0)
    a=view('bgstrandx' if ext else 'bgstrand',cx,cy,Z,sat=.95); A=lin(a); hz=(232+N-cy)*Z; T=lambda x,y:((x-cx)*Z,(y+N-cy)*Z)
    M=Image.open(P+('gen/strandx_sky.png' if ext else 'gen/strand_sky.png')).convert('L'); sky=np.asarray(M.resize((640,360),Image.BOX,box=(cx,cy,cx+W/Z,cy+H/Z))).astype(float)/255; sky=np.repeat(np.repeat(sky,2,0),2,1)
    u=np.clip(yy/max(hz,1),0,1)[...,None]
    if hour=='dusk':
        top,mid,low=np.array([.105,.095,.33]),np.array([.62,.25,.38]),np.array([1.35,.62,.28])
        S=np.where(u<.55,top+(mid-top)*(u/.55),mid+(low-mid)*((u-.55)/.45)); lum=A.mean(-1,keepdims=True); loc=lum/np.maximum(nd.gaussian_filter(lum,(60,60,0)),1e-3); S=S*(.30+lum*.95)*np.clip(loc,.35,1.5)**.9; q=np.clip((loc-.80)/.30,0,1); S=S*(np.array([.80,.74,1.0])*(1-q)+np.array([1.08,1.0,.96])*q)
        g=np.array([.50,.31,.40]); E=np.zeros((H,W,3))+g; E+= (np.exp(-((xx+80)/620)**2)*np.exp(-((yy-hz)/260)**2))[...,None]*np.array([1.0,.42,.12])*.9
        v=np.clip((yy-hz)/(H-hz),0,1)[...,None]; wet=np.clip((a[...,2]-a[...,0]+.06)*6,0,1)[...,None]*(yy>hz)[...,None]; E=E*(1-.55*v**1.2)*np.array([1.,.97,1.05])+np.exp(-((xx-640)/430)**2-((yy-520)/120)**2)[...,None]*np.array([.42,.22,.16])*pool
        out=A*E; refl=np.array([.95,.45,.34])*(1-v)+np.array([.28,.20,.46])*v; out=out*(1-wet*.62)+A.mean(-1,keepdims=True)*refl*wet*.62
        out=out*(1-sky[...,None])+S*sky[...,None]
    if ext:
        r=np.random.default_rng(5)
        for _ in range(190):
            x,y=int(r.uniform(0,W))//2*2,int(r.uniform(0,1)**1.5*190)//2*2
            if sky[y,x]>.9: out[y:y+2,x:x+2]+=r.uniform(.05,.62)*(1-y/220)*np.array([1,.92,.86])
    if huts:
        for x,y,s in((42,268,1.),(76,270,1.),(478,303,1.),(505,303,.9),(1160,299,.8),(1172,299,.6)):
            X,Y=T(x,y); out+=((np.abs(xx-X)<3*Z)&(np.abs(yy-Y)<4*Z))[...,None]*np.array([1.9,1.0,.36])*s+(np.exp(-((xx-X)**2+(yy-Y)**2)/(24*Z)**2)*.35*s)[...,None]*np.array([1.,.5,.18])
    amb=np.array([.40,.27,.40])
    if star:
        X,Y=T(*star); out+=(np.exp(-((xx-X)**2+(yy-Y)**2)/70**2)*.20+np.exp(-((xx-X)**2+(yy-Y)**2)/13**2)*.7)[...,None]*np.array([1.2,.72,.30])
        x,y=int(X)//2*2,int(Y)//2*2; out[y-2:y+4,x-2:x+4]+=np.array([2.4,2.,1.3]); out[y-8:y+10,x:x+2]+=np.array([1.,.7,.35]); out[y:y+2,x-10:x+12]+=np.array([1.,.7,.35])
        r=np.random.default_rng(2)
        for i in range(int((H-hz)/7)):
            y0=int(hz+6+i*7); w=r.uniform(.4,1)*(10+i*2.2); k=.75*np.exp(-i/15); xa=int(X+r.uniform(-1,1)*(3+i*.5)-w)//2*2; out[y0//2*2:y0//2*2+2,max(0,xa):max(0,xa+int(2*w))]+=k*np.array([1.,.62,.28])*wet[y0,max(0,min(W-1,int(X)))].clip(.35,1)
    return out,amb,T,a,hz
if __name__=='__main__':
    o,*_=duskbase(star=(700,206)); a=tone(o*1.75,2.4); bloom(a,.75,16,.4); vignette(a,.3); img(a).save(P+'hd/dusk.png')
