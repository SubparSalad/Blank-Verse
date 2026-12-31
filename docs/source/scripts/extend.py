"""more sky above the beach painting, so a title has room"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
N=128
a=np.asarray(Image.open('scratch/w/gen/bgstrand.png').convert('RGB')).astype(float); m=np.asarray(Image.open('scratch/w/gen/strand_sky.png').convert('L'))>127
H,W=m.shape
def fill(z):   # sky only, structures and giants painted out
    w=m.astype(float).copy(); w[90:]=0; o=np.stack([nd.gaussian_filter(z[...,i]*w,(14,40))/np.maximum(nd.gaussian_filter(w,(14,40)),1e-4) for i in range(3)],-1); return o
s=fill(a); top=np.zeros((N,W,3)); 
for y in range(N):
    r=N-1-y; src=s[min(r//3,40)]; t=min(1,r/26); top[y]=(a[min(r,H-1)]*(m[min(r,H-1)][:,None])+s[min(r,60)]*(~m[min(r,H-1)][:,None]))*(1-t)+src*t
top=np.stack([nd.gaussian_filter(top[...,i],(1.2,1.2)) for i in range(3)],-1)
o=np.concatenate([top,a],0)
# hide the join
band=slice(N-14,N+3); mm=np.concatenate([np.ones((N,W),bool),m],0); b=np.stack([nd.gaussian_filter(o[...,i],(7,5)) for i in range(3)],-1); k=np.exp(-((np.arange(H+N)-N)/9.)**2)[:,None,None]*mm[...,None]; o=o*(1-k)+b*k
Image.fromarray(np.clip(o,0,255).astype('uint8')).save('scratch/w/gen/bgstrandx.png'); Image.fromarray((mm*255).astype('uint8')).save('scratch/w/gen/strandx_sky.png')
