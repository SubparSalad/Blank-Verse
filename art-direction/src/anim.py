"""Animation sheets (rows x cols) -> frames on one pixel grid, lined up on the head so nothing jitters."""
import sys; sys.path.insert(0,'scratch/w/src'); from hd import *
def cells(f,rows=2,cols=4,mina=4000):
    a=np.asarray(Image.open(f'{P}gen/{f}.png').convert('RGBA')); l,n=nd.label(nd.binary_dilation(a[...,3]>100,iterations=5)); out={}
    for i,s in enumerate(nd.find_objects(l)):
        m=(l[s]==i+1)&(a[s][...,3]>100)
        if m.sum()<mina: continue
        c=a[s].copy(); c[...,3]=np.where(m,c[...,3],0); r=int((s[0].start+s[0].stop)/2/a.shape[0]*rows); k=int((s[1].start+s[1].stop)/2/a.shape[1]*cols); out[r*cols+k]=(c,s[1].start,s[0].start)
    return [out[i] for i in sorted(out)]
def goggles(c):
    """centre of the hair mass: strongest red area in the upper half, used as the head anchor"""
    r,g,b,al=[c[...,i].astype(float) for i in range(4)]; m=(r>120)&(g<75)&(b<70)&(al>100)
    d=nd.uniform_filter(m.astype(float),70); y,x=np.unravel_index(d.argmax(),d.shape); return x,y,d.max()
if __name__=='__main__':
    for i,(c,x,y) in enumerate(cells(sys.argv[1])): g=goggles(c); print(i+1,'at',x,y,'size',c.shape[1],c.shape[0],'bottom',y+c.shape[0],'head',g[0]+x,g[1]+y,round(g[2],2))
