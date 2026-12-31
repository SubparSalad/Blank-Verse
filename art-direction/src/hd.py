"""Modern version: 1280x720. Painted room at full size, figures on a 640x360 pixel grid, one shared light over both."""
import sys; sys.path.insert(0,'scratch/w/src')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from sprites import split
P='scratch/w/'; W,H=1280,720; _s={}
def src(f,i):
    if f not in _s: _s[f]=split(Image.open(f'{P}gen/{f}.png'))
    return _s[f][i]
def fig(f,i,scale,k=2,sat=1.05,out=.0):
    """figure at `scale` of its sheet, on the coarse grid, enlarged k times with square pixels"""
    im=src(f,i); a=np.asarray(im).astype(float)/255; w=max(1,round(im.width*scale)); h=max(1,round(im.height*scale))
    rs=lambda x:np.asarray(Image.fromarray(x.astype('float32')).resize((w,h),Image.HAMMING if scale<.24 else Image.BOX)); al=a[...,3]; A=rs(al)
    C=np.stack([rs(a[...,i]**2.2*al) for i in range(3)],-1)/np.maximum(A,1e-3)[...,None]; C=np.clip(C,0,1)**(1/2.2)
    if scale<.24:
        bl=np.stack([nd.gaussian_filter(C[...,i]*A,.8) for i in range(3)],-1)/np.maximum(nd.gaussian_filter(A,.8),1e-3)[...,None]; C=C+(C-bl)*.55
    l=C.mean(-1,keepdims=True); C=np.clip(l+(C-l)*sat,0,1); M=A>.5; o=np.dstack([C,M.astype(float)]); r=np.where(M.any(1))[0]; o=o[r[0]:r[-1]+1]
    return np.repeat(np.repeat(o,k,0),k,1)
def bg(n,blur=0,sat=1,con=1,gain=1):
    a=np.asarray(Image.open(f'{P}gen/{n}.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(float)/255
    l=a.mean(-1,keepdims=True); return np.clip(((l+(a-l)*sat)-.5)*con+.5,0,1)*gain
def place(shape,x,y):
    """top-left for feet at x,y"""
    return int(round(x-shape[1]/2)),int(round(y-shape[0]))
def layer(s,x,y):
    L=np.zeros((H,W,4)); x0,y0=place(s.shape,x,y); xa,ya,xb,yb=max(0,x0),max(0,y0),min(W,x0+s.shape[1]),min(H,y0+s.shape[0])
    if xb>xa and yb>ya: L[ya:yb,xa:xb]=s[ya-y0:yb-y0,xa-x0:xb-x0]
    return L
def shadow(a,s,x,y,dx=.55,sq=.30,tone=(.36,.38,.62),k=.62,soft=2.2,mask=None):
    """the figure's own outline laid on the ground, away from the sun at upper left"""
    h=s.shape[0]; m=s[...,3]; big=np.zeros((H,W)); x0,y0=place(s.shape,x,y); yy,xx=np.mgrid[0:H,0:W]; t=(yy-(y-3))/sq
    sy=h-1-t; sx=xx-x0-t*dx; v=nd.map_coordinates(m,[sy,sx],order=1,cval=0); v=np.where((t>=-6)&(t<h),v,0); v=nd.gaussian_filter(v,soft)*np.clip(1.15-t/h*.55,0,1)
    r=s.shape[1]*.30; c=np.exp(-(((xx-x)/r)**2+((yy-y+2)/(r*.20+3))**2)*1.3)*.55; v=np.maximum(v,c)
    # dark contact right under each foot
    foot=(m[-10:].max(0)>0).astype(float); foot=nd.gaussian_filter1d(foot,3); col=np.zeros(W); xa,xb=max(0,x0),min(W,x0+s.shape[1]); col[xa:xb]=foot[xa-x0:xb-x0]; ct=np.roll(col,4)[None,:]*np.exp(-((yy-y-1)/5.)**2); v=np.maximum(v,np.clip(ct*1.25,0,1.25))
    if mask is not None: v=v*mask
    a*=1-(v*k)[...,None]*(1-np.array(tone))
def lit(s,key=(1.10,1.03,.90),amb=(.93,.94,1.05),rim=.38,rimc=(1,.90,.62)):
    """shared light: warm from upper left, cool on the far side, thin sunlit edge"""
    o=s.copy(); m=s[...,3]>0; h,w=m.shape; yy,xx=np.mgrid[0:h,0:w]; t=np.clip(.5+.55*((xx/w-.5)*.9+(yy/h-.5)*.7),0,1)[...,None]
    o[...,:3]=np.clip(s[...,:3]*(np.array(key)*(1-t)+np.array(amb)*t),0,1)
    sh=np.zeros_like(m); sh[4:,4:]=m[:-4,:-4]; e=m&~sh&nd.binary_erosion(m,iterations=2,border_value=0); o[e,:3]=o[e,:3]*(1-rim)+np.array(rimc)*rim*(.35+o[e,:3].mean(-1,keepdims=True))
    return np.clip(o,0,1)
def over(a,L,alpha=1):
    k=L[...,3:]*alpha; a[:]=a*(1-k)+L[...,:3]*k
def screen(a,g): a[:]=1-(1-a)*(1-np.clip(g,0,1))
def bloom(a,t=.80,r=14,k=.35):
    b=np.clip(a-t,0,1)/(1-t); screen(a,np.stack([nd.gaussian_filter(b[...,i],r) for i in range(3)],-1)*k)
def vignette(a,k=.22):
    yy,xx=np.mgrid[0:H,0:W]; d=((xx/W-.5)/.72)**2+((yy/H-.48)/.72)**2; a*=1-np.clip(d,0,1)[...,None]*k*np.array([1,.95,.8])
def img(a): return Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))
