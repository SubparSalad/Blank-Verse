import sys,importlib
from PIL import Image
m=importlib.import_module(sys.argv[1]); z=int(sys.argv[2]); cols=int(sys.argv[3]); ims=[]
for e in sys.argv[4].split(';'):
    r=eval('m.'+e); bg=Image.new('RGB',m.SZ,(118,158,162))
    for k in ('img','water'):
        if r.get(k) is not None: im=Image.fromarray(r[k]); bg.paste(im,(0,0),im)
    ims.append(bg.resize((m.SZ[0]*z,m.SZ[1]*z),0))
W,H=ims[0].size; c=Image.new('RGB',(W*cols,H*((len(ims)+cols-1)//cols)),(118,158,162))
for i,im in enumerate(ims): c.paste(im,((i%cols)*W,(i//cols)*H))
c.save('ow.png')
