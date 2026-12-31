"""python3 lookf.py module names scale [out]: front, three-quarter, side and back of each, enlarged and at game size"""
import sys; sys.path[:0]=['scratch/w/far']; import far,importlib; from folk import *; from PIL import Image
m=importlib.import_module(sys.argv[1]); ns=sys.argv[2].split(','); k=int(sys.argv[3]) if len(sys.argv)>3 else 4; out=sys.argv[4] if len(sys.argv)>4 else 'scratch/w/out/look.png'
from moves import stand,walk; R=[]
for n in ns:
    c=m.CAST[n]; R.append([Image.fromarray(render_fig(c,p)) for p in(stand(90,c)[0],P_(stand(12,c)[0],yaw=62) if 0 else dict(stand(12,c)[0],yaw=62),stand(12,c)[0],stand(-90,c)[0],walk(12,c)[0])])
bb=[min(i.getbbox()[0] for r in R for i in r)-2,min(i.getbbox()[1] for r in R for i in r)-2,max(i.getbbox()[2] for r in R for i in r)+2,140]
w,h=bb[2]-bb[0],bb[3]-bb[1]; per=len(R[0]); W=Image.new('RGB',(w*k*per+w,h*k*len(R)),(150,146,136))
for j,r in enumerate(R):
    for i,a in enumerate(r): b=a.crop(bb).resize((w*k,h*k),0); W.paste(b,(i*w*k,j*h*k),b)
    for i,a in enumerate(r[:k]): b=a.crop(bb); W.paste(b,(per*w*k,j*h*k+i*h),b)
W.save(out); print(W.size)
