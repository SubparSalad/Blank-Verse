"""A moving weapon drawn as one trail instead of a sharp blade."""
import numpy as np
from scipy import ndimage as nd
SM=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in '3a3236 6a6468 a8a4a2 e4dccb fffdf0'.split()],float)
def smear(full,body,w,piv,span=115,sign=1,seed=3,core=True,inner=.60,flat=1.,over=False):
    """w: the clean axe. Its head becomes a crescent that trails back along the swing. piv: centre of the swing, span: degrees of trail"""
    H,W=w.shape[:2]; yy,xx=np.mgrid[:H,:W]; dx,dy=xx-piv[0],(piv[1]-yy)/flat; r=np.hypot(dx,dy); a=np.degrees(np.arctan2(dy,dx)); m=w[...,3]>0; far=r[m].max(); inn=far*inner; head=m&(r>inn); lb,nl=nd.label(m&~head); szs=nd.sum(m,lb,range(1,nl+1)); m=m&~np.isin(lb,[i+1 for i,z in enumerate(szs) if z<12])
    lead=np.median(a[head]); lo,hi=np.percentile(a[head],[6,94]); lead=lo if sign>0 else hi; t=((a-lead)*sign-7*np.sin(np.clip((r-inn)/(far-inn),0,1)*np.pi))%360/span
    rng=np.random.default_rng(seed); u=(r-inn)/(far-inn); q=(t>=0)&(t<=1); ri=.02+.80*np.clip(t,0,1)**1.25; ro=1.0-.10*np.clip(t,0,1)**2; band=q&(u>=ri)&(u<=ro)
    v=np.clip((u-ri)/np.maximum(ro-ri,.02),0,1); lane=(r/1.0).astype(int); jt=t+rng.uniform(-.09,.09,400)[np.clip(lane,0,399)]; gap=rng.uniform(.45,1.25,400)[np.clip(lane,0,399)]; band&=t<gap   # the tail breaks into lines
    lev=np.where(v>.80,4,np.where(v>.55,3,np.where(v>.28,2,1)))-(jt>.34).astype(int)-(jt>.62).astype(int); lev=np.where((jt<.05)&(v>.3),4,lev); lev=np.clip(lev,0,4)
    out=np.zeros_like(w); keep=m&~head; lb,nl=nd.label(keep,np.ones((3,3))); szs=nd.sum(keep,lb,range(1,nl+1)) if nl else []; keep&=~np.isin(lb,[i+1 for i,z in enumerate(szs) if z<max(szs)*.5]); out[keep]=w[keep]; out[band,:3]=SM[lev[band]]; am=core&band&(v<.16)&(jt<.55); out[am,:3]=np.array([[255,226,120],[245,138,28],[176,66,16]])[np.clip((jt[am]*5).astype(int),0,2)]; out[band,3]=255
    o=nd.binary_dilation(band)&~band&(t<.35)&(u>.5); out[o]=(34,22,28,255)
    f=body.copy(); front=out[...,3]>0; hidden=(body[...,3]>0)&band&(t>.55)&(not over); front&=~hidden; f[front]=out[front]; out[hidden]=0; return f,body,out
