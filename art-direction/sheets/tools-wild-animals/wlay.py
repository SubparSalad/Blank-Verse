"""Lays the rows out as an engine grid, single drawings and a labelled sheet with Caz beside it for size. Same files as Pottle's sheet."""
from kit import *; import json; from PIL import ImageDraw,ImageFont
OUT=os.environ.get('WILD_OUT',HERE+'/out/')
F_=lambda n,z:ImageFont.truetype(HERE+f'/fonts/{n}.ttf',z)
def slug(n): return ''.join(c if c.isalnum() else '_' for c in n.lower().replace("'",'').replace('’','')).replace('__','_').strip('_')
_J=None
def _run(j): return _J[j]()
def pool(jobs):
    global _J; import multiprocessing as mp; _J=jobs; os.environ['OMP_NUM_THREADS']='1'
    with mp.get_context('fork').Pool(os.cpu_count()) as po: return po.map(_run,range(len(jobs)),chunksize=1)
def edges(R,key):
    """tell on any drawing that touches the edge of its cell"""
    for n,F,_ in R:
        for i,a in enumerate(F):
            m=a[...,3]>0
            if m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any(): print('  TOUCHES THE EDGE',key,n,i+1)
            if not m.any(): print('  EMPTY',key,n,i+1)
def make(rows,key,title,colour,cell,foot,groups=None,note=''):
    CW,CH=cell; FX,FY=foot; out=OUT+key; os.makedirs(out+'/frames',exist_ok=True); [os.remove(f'{out}/frames/{f}') for f in os.listdir(out+'/frames')]; R=[]; index=[]
    done=iter(pool([p for _,P,_t in rows for p in P]))
    for j,(n,P,t) in enumerate(rows):
        assert len(t.split())==len(P),(key,n,len(P),t)
        F=[next(done) for _ in P]; fs=[]
        for i,a in enumerate(F): fs.append(f'{j+1:02d}_{slug(n)}_{i+1}.png'); Image.fromarray(a).save(f'{out}/frames/{fs[-1]}')
        R.append((n,F,t)); index.append(dict(row=j,name=n,frames=len(P),times=t,files=fs))
    edges(R,key); m=max(len(f) for _,f,_ in R); g=Image.new('RGBA',(CW*m,CH*len(R))); tot=sum(len(f) for _,f,_ in R)
    for j,(n,f,t) in enumerate(R):
        for i,a in enumerate(f): g.paste(Image.fromarray(a),(i*CW,j*CH))
    g.save(f'{out}/grid.png',optimize=True); json.dump(dict(name=title,cell=[CW,CH],foot=[FX,CH-FY],faces='right; mirror for left',unit='times in 1/60 second',rows=index),open(f'{out}/grid.json','w'),indent=1)
    k=3 if CH<=110 else 2; W_=1880; L=Image.new('RGB',(W_+80,12000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),title,font=F_('sc800',52),fill=colour)
    line=f'{tot} drawings. Cells {CW} by {CH}, feet at {FX} across and {FY} up. Times are in sixtieths of a second. It never fights.'; d.text((42,86),line,font=F_('a500',22),fill=(90,62,48))
    if note: d.text((42,114),note,font=F_('a500',22),fill=(90,62,48))
    # Caz beside the first side view, for size
    c=Image.open(HERE+'/caz/02_ready_stance_1.png').convert('RGBA'); c=c.crop(c.getbbox()); sd=next((f[0] for n,f,_ in R if 'side' in n.lower()),R[0][1][0]); s=Image.fromarray(sd); s=s.crop(s.getbbox()); zz=2; top=max(158,max(c.height,s.height)*zz+40); x=W_+40
    for im in(s,c): im=im.resize((im.width*zz,im.height*zz),0); x-=im.width; L.paste(im,(x,top-14-im.height),im); x-=24
    d.text((x-86,top-40),'for size',font=F_('a500',20),fill=(110,80,62)); x,y,rowh=40,top+14,0; X=[]; ids=[]
    for r,(n,f,t) in enumerate(R):
        bb=[Image.fromarray(a).getbbox() for a in f]; w1=(max(b[2] for b in bb)-min(b[0] for b in bb)+6)*k; n_=max(1,W_//w1)
        for c0 in range(0,len(f),n_): ids.append((r,c0,c0+n_))
    for r,c0,c1 in ids:
        n,f,t=R[r]; bb=[Image.fromarray(a).getbbox() for a in f]; f=f[c0:c1]; t=' '.join(t.split()[c0:c1]); n=n if c0==0 else n+', continued'; x0=min(b[0] for b in bb)-3; x1=max(b[2] for b in bb)+3; y0=min(b[1] for b in bb)-3; y1=max(CH-FY+3,max(b[3] for b in bb)+2); w=(x1-x0)*k*len(f); h=(y1-y0)*k
        tw=max(d.textlength(n,font=F_('sc800',28)),d.textlength(t,font=F_('a500',20))); bw=max(w,tw)+36
        if x+bw>W_+60: x=40; y+=rowh+26; rowh=0
        rowh=max(rowh,h+74); X.append((x,y,n,t,f,x0,x1,y0,y1,w,h)); x+=bw
    lo={}; hi={}
    for e in X: b=(CH-FY-e[7])*k; lo[e[1]]=max(lo.get(e[1],0),b); hi[e[1]]=max(hi.get(e[1],0),(e[8]-(CH-FY))*k)
    # rows line up on the ground point; walk them down again now the true heights are known
    ys={}; yy=top+14
    for v in sorted(lo): ys[v]=yy+lo[v]; yy+=lo[v]+hi[v]+92
    for x,y,n,t,f,x0,x1,y0,y1,w,h in X:
        gy=ys[y]; base=gy+hi[y]
        for i,a in enumerate(f): im=Image.fromarray(a).crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),0); L.paste(im,(int(x)+i*(x1-x0)*k,int(gy-(CH-FY-y0)*k)),im)
        d.line((x,base+1,x+w,base+1),fill=(214,198,164),width=2); d.text((x,base+6),n,font=F_('sc800',28),fill=(67,38,31)); d.text((x,base+40),'  ·  '.join(t.replace('hold','held').split()),font=F_('a500',20),fill=(110,80,62))
    L.crop((0,0,W_+80,yy)).save(f'{out}/sheet.png',optimize=True); print(key,tot,'drawings',(W_+80,yy))
def ship(key):
    import subprocess; d='art-direction/sheets/'+key; subprocess.run(['mkdir','-p',d],check=True); subprocess.run(['cp','-r',OUT+key+'/.',d+'/'],check=True)
