"""quick look: python3 look.py module out.png expr[,expr...] [zoom]"""
import sys,importlib; from PIL import Image
f=importlib.import_module(sys.argv[1]); ims=eval('['+sys.argv[3]+']',vars(f)); W,H=f.SZ; z=int(sys.argv[4]) if len(sys.argv)>4 else 2; cols=int(sys.argv[5]) if len(sys.argv)>5 else len(ims); rows=(len(ims)+cols-1)//cols
c=Image.new('RGB',(W*cols,H*rows),(150,182,180))
for i,r in enumerate(ims):
    if not isinstance(r,dict): r=dict(img=f.done(r))
    at=((i%cols)*W,(i//cols)*H); a=Image.fromarray(r['img']); c.paste(a,at,a)
    if r.get('water') is not None: w=Image.fromarray(r['water']); c.paste(w,at,w)
c.resize((W*cols*z,H*rows*z),0).save(sys.argv[2])
