import sys,importlib; sys.path[:0]=['scratch/w/wf','scratch/w/folk']; from folk import *; from PIL import Image
def look(names,mod,poses=None,k=5,out='scratch/w/out/look.png',box=(22,18,124,146)):
    m=importlib.import_module(mod); R=[]
    for n in names:
        ims=[]
        for p in (poses or [dict(yaw=90),dict(yaw=55),dict(yaw=12),dict(yaw=-90)]):
            a=Image.fromarray(render_fig(m.CAST[n],p)).crop(box); ims.append(a)
        R.append(ims)
    w,h=box[2]-box[0],box[3]-box[1]; W=Image.new('RGB',(w*k*len(R[0]),h*k*len(R)),(150,146,136))
    for j,r in enumerate(R):
        for i,a in enumerate(r): b=a.resize((w*k,h*k),0); W.paste(b,(i*w*k,j*h*k),b)
    W.save(out); print(W.size)
if __name__=='__main__': look(sys.argv[2].split(','),sys.argv[1],k=int(sys.argv[3]) if len(sys.argv)>3 else 5)
