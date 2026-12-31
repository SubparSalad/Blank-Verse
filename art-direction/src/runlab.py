from anim import *
from scipy.signal import fftconvolve
def sheet(f): 
    a=np.asarray(Image.open(f'{P}gen/{f}.png').convert('RGBA')).astype(float)/255; return a[...,:3]*a[...,3:]+.45*(1-a[...,3:])
def match(big,t):
    """best place of patch t in big, sum of squared differences"""
    s=0
    for i in range(3): b=big[...,i]; q=t[...,i]; s=s+fftconvolve(b*b,np.ones(q.shape),'valid')-2*fftconvolve(b,q[::-1,::-1],'valid')+(q*q).sum()
    y,x=np.unravel_index(s.argmin(),s.shape); return x,y,(s.min()/t.size)**.5
if __name__=='__main__':
    S=sheet('cazrun'); face=S[150:225,285:345]; torso=S[225:330,200:300]; C=cells('cazrun')
    for i,(c,x,y) in enumerate(C):
        r=S[max(0,y):y+c.shape[0],x:x+c.shape[1]]; f=match(r,face); b=match(r,torso); print(i+1,'face',f[0]+x,f[1]+y,round(f[2],3),'torso',b[0]+x,b[1]+y,round(b[2],3),'diff',f[0]-b[0],f[1]-b[1],'ground',y+c.shape[0]-(f[1]+y))
