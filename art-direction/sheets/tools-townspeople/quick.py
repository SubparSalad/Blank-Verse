"""the three quick checks from sheets/HOWTO.md, side by side: python3 quick.py out slug ...
top: standing drawing at 3x; then grey (do coat, shirt and trousers separate?); then black (is each outline different?); then half size (still the same person?)"""
import sys,json; from PIL import Image
P=[]
for n in sys.argv[2:]:
    g=Image.open(f'scratch/w/out/sheets/{n}/grid.png').convert('RGBA'); c=g.crop((0,0,160,152)); P.append(c.crop((25,18,125,146)))
k=3; w=min(100*k,1960//max(1,len(P))); W=Image.new('RGB',(w*len(P),128*k*3+128),(214,204,182)); off=(w-100*k)//2
for i,c in enumerate(P):
    a=c.split()[3]; gr=Image.merge('RGBA',(*[c.convert('L')]*3,a)); bl=Image.new('RGBA',c.size,(20,18,24,255)); bl.putalpha(a)
    for r,x in enumerate((c,gr,bl)): x=x.resize((100*k,128*k),0); x=x.crop((-off,0,-off+w,128*k)) if off<0 else x; W.paste(x,(i*w+max(0,off),r*128*k),x)
    h=c.resize((50,64),Image.BOX); h=h.resize((100,128),0); W.paste(h,(i*w+(w-100)//2,128*k*3),h)
W.save(f'scratch/w/out/{sys.argv[1]}.png'); print(W.size)
