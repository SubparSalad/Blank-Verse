import cv2,numpy as np
from scipy import ndimage as nd
a=cv2.imread('scratch/w/gen/bgstrand.png'); f=a[...,::-1].astype(float)/255; H,W=f.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
l=f.mean(-1); R,G,B=f[...,0],f[...,1],f[...,2]
m=np.full((H,W),cv2.GC_PR_BGD,'uint8')           # BGD = sky
box=((xx<412)&(yy>0))|((xx>758)&(xx<1050)&(yy>98)); 
m[(yy<232)&~box]=cv2.GC_BGD
m[(yy<232)&(xx<412)&(l<.50)&(B<R*1.02)]=cv2.GC_FGD; m[(yy<232)&(xx>758)&(xx<1022)&(l<.46)&(B<R*1.15)]=cv2.GC_FGD
m[(yy<232)&(B>R*1.12)&(l>.62)]=cv2.GC_BGD; m[(yy<232)&(l>.86)]=cv2.GC_BGD
m[yy>=236]=cv2.GC_FGD; m[(xx>1180)&(yy>262)]=cv2.GC_FGD
bg=np.zeros((1,65));fg=np.zeros((1,65)); cv2.grabCut(a,m,None,bg,fg,6,cv2.GC_INIT_WITH_MASK)
s=((m==cv2.GC_BGD)|(m==cv2.GC_PR_BGD)); L,n=nd.label(~s); sz=nd.sum(~s,L,range(1,n+1)); 
for i,z in enumerate(sz): 
    if z<30: s[L==i+1]=True
s&=yy<236; L,n=nd.label(s); z=nd.sum(s,L,range(1,n+1)); 
for i,k in enumerate(z):
    if k<400 and xx[L==i+1].mean()>760 and xx[L==i+1].mean()<960: s[L==i+1]=False
cv2.imwrite('scratch/w/gen/strand_sky.png',(s*255).astype('uint8')); v=a.copy(); v[s]=(255,0,255); cv2.imwrite('scratch/w/hd/sky_check.png',v[:300])
