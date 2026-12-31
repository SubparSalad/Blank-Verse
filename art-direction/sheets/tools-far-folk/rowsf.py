"""python3 rowsf.py module name "Row,Row" scale out: chosen rows, enlarged. 'all' for every row of their own (after Talk); 'base' for the shared ones."""
import sys; sys.path[:0]=['scratch/w/far']; import far,importlib; from moves import *; from PIL import Image,ImageDraw
m=importlib.import_module(sys.argv[1]); c=m.CAST[sys.argv[2]]; want=sys.argv[3]; k=int(sys.argv[4]) if len(sys.argv)>4 else 3; out=sys.argv[5] if len(sys.argv)>5 else 'scratch/w/out/rows.png'
B=base_rows(c); R=c.get('rows',[]) if want=='all' else B[:7] if want=='base' else [r for r in B if any(r[0].startswith(w) for w in want.split(','))]
L=[]
for n,P,t in R:
    I=[Image.fromarray(render_fig(c,p)) for p in P]
    for i,a in enumerate(I):
        q=np.asarray(a)[...,3]
        if q[0].any() or q[:,0].any() or q[:,-1].any(): print('TOUCHES THE EDGE:',n,i+1)
    b=[min(i.getbbox()[0] for i in I)-2,min(i.getbbox()[1] for i in I)-2,max(i.getbbox()[2] for i in I)+2,150]; L.append((n,[a.crop(b) for a in I]))
X=[]; x=y=0; rowh=0; MW=1900
for n,I in L:
    w=I[0].width*k*len(I)+16; h=I[0].height*k+18
    if x+w>MW and x: x=0; y+=rowh; rowh=0
    X.append((x,y,n,I)); x+=w; rowh=max(rowh,h)
W=Image.new('RGB',(max(x+I[0].width*k*len(I) for x,y,n,I in X)+10,y+rowh),(150,146,136)); d=ImageDraw.Draw(W)
for x,y,n,I in X:
    d.text((x+4,y+3),n,fill=(30,20,20))
    for i,a in enumerate(I): b=a.resize((a.width*k,a.height*k),0); W.paste(b,(x+i*b.width,y+16),b)
W.save(out); print(W.size)
