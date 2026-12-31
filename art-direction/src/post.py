"""Render -> 320x240 painted room: haze, light shafts, colour grade, 256-colour ordered-dither palette."""
import numpy as np
from PIL import Image, ImageFilter
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(float)/255
def grade(a,sat=1.12,con=1.08,gain=1.0,shadow=(.02,.015,.05),warm=(1.03,1.0,.95)):
    a=a*gain; l=a.mean(-1,keepdims=True); a=l+(a-l)*sat; a=(a-.45)*con+.45; a=a*np.array(warm); a=a+np.array(shadow)*(1-np.clip(l*2.2,0,1)); return np.clip(a,0,1)
def shrink(a,w=320,h=240,sharp=70):
    im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).resize((w,h),Image.LANCZOS)
    return np.asarray(im.filter(ImageFilter.UnsharpMask(.8,sharp,1))).astype(float)/255
def palette(a,n=256,d=.020):
    h,w,_=a.shape; im=Image.fromarray((a*255).astype('uint8')); p=im.quantize(n,method=Image.Quantize.MEDIANCUT,dither=0).convert('RGB').quantize(n)
    pal=np.array(p.getpalette()[:n*3]).reshape(-1,3)
    t=np.clip(a+np.tile(B,(h//4+1,w//4+1))[:h,:w,None]*d,0,1); t=np.round(t*31)/31*255
    from scipy.spatial import cKDTree
    _,i=cKDTree(pal).query(t.reshape(-1,3)); return pal[i].reshape(h,w,3).astype('uint8')
def shaft(a,pts,c,k):
    from PIL import ImageDraw
    h,w,_=a.shape; m=Image.new('L',(w,h)); ImageDraw.Draw(m).polygon([(x*w/320,y*h/240) for x,y in pts],fill=255); m=np.asarray(m.filter(ImageFilter.GaussianBlur(w/320*5))).astype(float)/255
    return 1-(1-a)*(1-(m*k)[...,None]*np.array(c))
def big(a,k=3): return Image.fromarray(a).resize((a.shape[1]*k,a.shape[0]*k),0)
