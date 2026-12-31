"""quick look at several people: chosen rows (skips up-views) at 2x: python3 compact.py out n1 n2 ... [from=6]"""
import sys,json; from PIL import Image
a=[x for x in sys.argv[2:] if '=' not in x]; kv=dict(x.split('=') for x in sys.argv[2:] if '=' in x); fr=int(kv.get('from',0)); to=int(kv.get('to',99)); k=2; L=[]
for n in a:
    d=f'scratch/w/out/sheets/{n}/'; j=json.load(open(d+'grid.json')); g=Image.open(d+'grid.png')
    for r in j['rows']:
        if r['row']<fr and r['row'] not in(0,1) or r['row']>to: continue
        for i in range(r['frames']):
            if r['row'] in(0,1,2) and i: continue
            c=g.crop((i*160,r['row']*152,i*160+160,r['row']*152+152)); b=c.getbbox(); L.append(c.crop((b[0],b[1],b[2],b[3])))
    L.append(None)
W=1900; x=y=6; h=0; P=[]
for c in L:
    if c is None: x=6; y+=h+8; h=0; continue
    if x+c.width*k>W: x=6; y+=h+8; h=0
    P.append((c,x,y)); x+=c.width*k+8; h=max(h,c.height*k)
rows={}; [rows.setdefault(y_,[]).append((c,x_)) for c,x_,y_ in P]; im=Image.new('RGB',(W,y+h+6),(214,204,182))
for y_,R in rows.items():
    H=max(c.height for c,_ in R)*k
    for c,x_ in R: q=c.resize((c.width*k,c.height*k),0); im.paste(q,(x_,y_+H-q.height),q)
im.save(f'scratch/w/out/{sys.argv[1]}.png'); print(im.size)
