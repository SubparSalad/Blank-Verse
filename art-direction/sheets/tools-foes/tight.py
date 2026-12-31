"""pack a quick look (scratch/s.png, z=3) tightly so more pixels reach the eye: python3 tight.py [cols] [scale]"""
import sys
from PIL import Image, ImageChops
import numpy as np
cols=int(sys.argv[1]) if len(sys.argv)>1 else 5; n=int(sys.argv[2]) if len(sys.argv)>2 else 10; sc=int(sys.argv[3]) if len(sys.argv)>3 else 3
im=Image.open('scratch/s.png').convert('RGB'); a=np.asarray(im)[::3,::3]; rows=-(-n//cols); h=a.shape[0]//rows; w=a.shape[1]//cols; bg=a[0,0].astype(int); out=[]
for i in range(n):
    c=a[(i//cols)*h:(i//cols+1)*h,(i%cols)*w:(i%cols+1)*w]; m=np.abs(c.astype(int)-bg).sum(2)>12; ys,xs=np.where(m)
    if len(ys): out.append(c[max(0,ys.min()-3):ys.max()+4,max(0,xs.min()-3):xs.max()+4])
W=max(c.shape[1] for c in out); R=[out[i:i+cols] for i in range(0,len(out),cols)]; H=[max(c.shape[0] for c in r) for r in R]; tw=max(sum(c.shape[1] for c in r) for r in R)
o=np.zeros((sum(H),tw,3),'uint8')+bg.astype('uint8'); y=0
for r,hh in zip(R,H):
    x=0
    for c in r: o[y+hh-c.shape[0]:y+hh,x:x+c.shape[1]]=c; x+=c.shape[1]
    y+=hh
Image.fromarray(o).resize((o.shape[1]*sc,o.shape[0]*sc),0).save('scratch/t.png'); print(o.shape)
