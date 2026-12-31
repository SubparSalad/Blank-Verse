"""enlarge chosen rows: python3 zoom.py out k slug:row slug:row ...  (row = start of the row's name)"""
import sys,json; from PIL import Image
o,k=sys.argv[1],int(sys.argv[2]); L=[]
for it in sys.argv[3:]:
    s,r=it.split(':'); d=f'scratch/w/out/sheets/{s}/'; j=json.load(open(d+'grid.json')); g=Image.open(d+'grid.png')
    for x in j['rows']:
        if x['name'].startswith(r):
            f=[g.crop((i*160,x['row']*152,i*160+160,x['row']*152+152)) for i in range(x['frames'])]; b=[a.getbbox() for a in f]; X0=min(q[0] for q in b)-1; X1=max(q[2] for q in b)+1; Y0=min(q[1] for q in b)-1
            L+= [a.crop((X0,Y0,X1,142)).resize(((X1-X0)*k,(142-Y0)*k),0) for a in f]; break
x=y=0; h=0; P=[]
for a in L:
    if x+a.width>1960: x=0; y+=h+6; h=0
    P.append((a,x,y)); x+=a.width+6; h=max(h,a.height)
W=Image.new('RGB',(1960,y+h),(150,146,136)); [W.paste(a,(x,y),a) for a,x,y in P]; W.save(f'scratch/w/out/{o}.png'); print(W.size)
