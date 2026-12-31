"""close look at chosen drawings at 4x: python3 crop4.py out slug:RowPrefix:frame ..."""
import sys,json; from PIL import Image
L=[]
for a in sys.argv[2:]:
    n,r,f=a.split(':'); d=f'scratch/w/out/sheets/{n}/'; j=json.load(open(d+'grid.json')); g=Image.open(d+'grid.png')
    R=[x for x in j['rows'] if str(x.get('name',x.get('label',''))).lower().startswith(r.lower())][0]; i=int(f); c=g.crop((i*160,R['row']*152,i*160+160,R['row']*152+152)); L.append(c.crop(c.getbbox()).resize([4*v for v in c.crop(c.getbbox()).size],0))
W=1560; x=y=6; h=0; P=[]
for c in L:
    if x+c.width>W: x=6; y+=h+8; h=0
    P.append((c,x,y)); x+=c.width+10; h=max(h,c.height)
im=Image.new('RGB',(W,y+h+6),(214,204,182)); [im.paste(c,(a,b),c) for c,a,b in P]; im.save(f'scratch/w/out/{sys.argv[1]}.png'); print(im.size)
