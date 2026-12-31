"""Sheets for townspeople, in the layout sheet.py uses: grid.png, grid.json, single frames, a labelled sheet."""
import sys; sys.path.insert(0,'scratch/w/folk')
from moves import *; import os,json,importlib; from PIL import ImageDraw,ImageFont; from concurrent.futures import ThreadPoolExecutor
CW,CH,FX,FY=160,152,70,16
T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); B_=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
def slug(n): return n.lower().replace(':','').replace(',','').replace('’','').replace(' ','_')
def frames(ch): return [(n,[render_fig(ch,p) for p in P],t) for n,P,t in base_rows(ch)]
def save(ch,R,out):
    os.makedirs(out+'/frames',exist_ok=True); [os.remove(f'{out}/frames/{f}') for f in os.listdir(out+'/frames')]
    m=max(len(f) for _,f,_ in R); g=Image.new('RGBA',(CW*m,CH*len(R)))
    for j,(n,f,t) in enumerate(R):
        for i,a in enumerate(f): im=Image.fromarray(a); g.paste(im,(i*CW,j*CH)); im.save(f'{out}/frames/{j+1:02d}_{slug(n)}_{i+1}.png')
    g.save(out+'/grid.png'); json.dump(dict(name=ch['name'],cell=[CW,CH],foot=[FX,CH-FY],rows=[dict(row=j,name=n,frames=len(f),times=t) for j,(n,f,t) in enumerate(R)]),open(out+'/grid.json','w'),indent=1)
def panel(ch,R,W_=1880,k=2,rough=None):
    L=Image.new('RGB',(W_+80,4000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,16),ch['name'],font=T(52),fill=ch['colour']); tw=d.textlength(ch['name'],font=T(52)); d.text((40+tw+22,40),ch['title'],font=B_(26),fill=(90,62,48)); y0_=92; x,y=40,y0_; X=[]; ys={}; row=0
    for r,(n,f,t) in enumerate(R):
        bb=[Image.fromarray(a).getbbox() for a in f]; x0=max(0,min(b[0] for b in bb)-3); x1=max(b[2] for b in bb)+3; yy=max(0,min(b[1] for b in bb)-3); w=(x1-x0)*k*len(f); h=(CH-2-yy)*k; bw=max(w,d.textlength(n,font=T(28)))+30
        if x+bw>W_+70: x=40; row+=1
        X.append((x,row,r,f,x0,x1,yy,h,w)); x+=bw; ys[row]=max(ys.get(row,0),h)
    top=[y0_]; 
    for i in range(row+1): top.append(top[-1]+ys[i]+84)
    for x,rw,r,f,x0,x1,yy,h,w in X:
        n,_,t=R[r]; base=top[rw]+ys[rw]; d.line((x,base+1,x+w,base+1),fill=(205,186,150),width=2)
        for i,a in enumerate(f): c=Image.fromarray(a).crop((x0,yy,x1,CH-2)).resize(((x1-x0)*k,h),0); L.paste(c,(int(x+i*(x1-x0)*k),int(base-h)),c)
        d.text((x,base+6),n,font=T(28),fill=(67,38,31)); d.text((x,base+40),'  ·  '.join(t.replace('hold','held').split()),font=B_(20),fill=(110,80,62))
    y=top[-1]
    if rough: d.text((40,y),'Still rough: '+rough,font=B_(22),fill=(140,70,40)); y+=34
    return L.crop((0,0,W_+80,y+12))
def make(mod,names,root='scratch/w/out/sheets',save_=True):
    m=importlib.import_module(mod); out={}
    for n in names:
        ch=m.CAST[n]; R=frames(ch); d=f'{root}/{slug(ch.get("folder",ch["name"]))}'; os.makedirs(d,exist_ok=True)
        if save_: save(ch,R,d)
        p=panel(ch,R,rough=ch.get('rough')); p.save(d+'/sheet.png'); out[n]=(d,R); print(ch['name'],sum(len(f) for _,f,_ in R),'drawings',p.size)
    return out
if __name__=='__main__': make(sys.argv[1],sys.argv[2].split(','))
