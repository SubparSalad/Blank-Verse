"""Painted sprite sheet -> separate game sprites: find the art's own pixel grid, resample, limit colours, clean edges."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
def period(a):
    g=np.asarray(a.convert('RGBA')).astype(float); r=g[...,:3]*(g[...,3:]/255); out=[]
    for ax in (0,1):
        d=np.abs(np.diff(r,axis=ax)).sum(-1); p=d.sum(1-ax) if ax==0 else d.sum(0); p=p-nd.uniform_filter1d(p,41)
        best=max(((sum(p[int(round(o+i*k))] for i in range(int((len(p)-o-1)/k)))/((len(p)-o)/k),k,o) for k in np.arange(2.5,9,.02) for o in np.arange(0,k,.5)))
        out.append(best)
    return out
def split(im,mina=4000,join=6):
    a=np.asarray(im)[...,3]>100; l,n=nd.label(nd.binary_dilation(a,iterations=join)); res=[]
    for i,s in enumerate(nd.find_objects(l)):
        m=(l[s]==i+1)&a[s]
        if m.sum()<mina: continue
        c=np.asarray(im)[s].copy(); c[...,3]=np.where(m,c[...,3],0); res.append((s[1].start,Image.fromarray(c)))
    return [r for _,r in sorted(res,key=lambda t:t[0])]
if __name__=='__main__':
    for f in ('cazb','sevb','cazf','crane'):
        im=Image.open(f'scratch/w/gen/{f}.png'); print(f,[tuple(round(float(x),2) for x in p) for p in period(im)],[s.size for s in split(im)])
def tosprite(im,scale,n=24,sharp=110,outline=.55,thr=.5):
    """downsample in linear premultiplied space, sharpen, reduce to n colours, re-ink the silhouette"""
    a=np.asarray(im).astype(float)/255; w=max(1,round(im.width*scale)); h=max(1,round(im.height*scale)); al=a[...,3]; rgb=a[...,:3]**2.2
    rs=lambda x:np.asarray(Image.fromarray(x.astype('float32')).resize((w,h),Image.BOX if scale>.5 else Image.HAMMING))
    A=rs(al); C=np.stack([rs(rgb[...,i]*al) for i in range(3)],-1)/np.maximum(A,1e-3)[...,None]; C=np.clip(C,0,1)**(1/2.2)
    bl=np.stack([nd.gaussian_filter(C[...,i]*A,.9) for i in range(3)],-1)/np.maximum(nd.gaussian_filter(A,.9),1e-3)[...,None]
    C=np.clip(C+(C-bl)*sharp/100,0,1); M=A>thr
    l,k=nd.label(M,np.ones((3,3))); 
    for i in range(1,k+1):
        if (l==i).sum()<5: M[l==i]=False
    edge=M&~nd.binary_erosion(M,border_value=0); lum=C.mean(-1)
    C[edge]=C[edge]*np.where(lum[edge]>.35,outline,outline+.25)[:,None]
    from scipy.cluster.vq import kmeans2
    px=C[M]; np.random.seed(3); w8=np.concatenate([px,px[(px.max(1)-px.min(1))>.45],px[px.min(1)>.75].repeat(6,0)]); pal,_=kmeans2(w8,n,minit='++',iter=25,seed=3); pal=np.round(np.clip(pal,0,1)*31)/31
    d=((px[:,None]-pal[None])**2).sum(-1).argmin(1); out=np.zeros((h,w,4),'uint8'); out[M,:3]=(pal[d]*255).astype('uint8'); out[M,3]=255
    ys,xs=np.where(M); return Image.fromarray(out[ys.min():ys.max()+1,xs.min():xs.max()+1])
