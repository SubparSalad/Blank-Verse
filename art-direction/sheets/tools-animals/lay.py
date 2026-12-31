"""Lay rows out as an engine grid, single frames and a labelled sheet."""
from kit import *; import os,json; from PIL import ImageDraw,ImageFont
CW,CH,FX,FY=160,152,70,16
T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); B_=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
def slug(n): return n.lower().replace(':','').replace(',','').replace('’','').replace(' ','_')
_J=None
def _run(j): return _J[j]()
def pool(jobs):
    """draw every pose at once, one per core"""
    global _J; import multiprocessing as mp; _J=jobs; os.environ['OMP_NUM_THREADS']='1'
    with mp.get_context('fork').Pool(os.cpu_count()) as po: return po.map(_run,range(len(jobs)),chunksize=1)
def make(rows,out,title,colour,cell,foot,groups=None,note=''):
    """rows: (name, [functions that draw one cell], times)"""
    CW,CH=cell; FX,FY=foot; note=note or f'Cells {CW} by {CH}, feet at {FX} across and {FY} up. Times are in sixtieths of a second. No battle rows: this one never fights.'
    class sp: pass
    sp.colour=colour; draft=''; os.makedirs(out+'/frames',exist_ok=True); R=[]; index=[]
    for f in os.listdir(out+'/frames'): os.remove(f'{out}/frames/{f}')
    done=iter(pool([p for _,P,_t in rows for p in P]))
    for j,(n,P,t) in enumerate(rows):
        F=[next(done) for _ in P]
        for i,a in enumerate(F): Image.fromarray(a).save(f'{out}/frames/{j+1:02d}_{slug(n)}_{i+1}.png')
        R.append((n,F,t)); index.append(dict(row=j,name=n,frames=len(P),times=t))
    m=max(len(f) for _,f,_ in R); g=Image.new('RGBA',(CW*m,CH*len(R)))
    for j,(n,f,t) in enumerate(R):
        for i,a in enumerate(f): g.paste(Image.fromarray(a),(i*CW,j*CH))
    g.save(f'{out}/grid.png'); json.dump(dict(cell=[CW,CH],foot=[FX,CH-FY],rows=index),open(f'{out}/grid.json','w'),indent=1)
    # labelled sheet: rows flow in one or two columns, cropped to the figures so nothing is wasted
    k=3 if CH<=100 else 2; pages=groups or [(title,range(len(R)))]
    for gi,(gt,ids) in enumerate(pages):
        X=[]; W_=1880; part={}
        L=Image.new('RGB',(W_+80,9000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),gt,font=T(52),fill=sp.colour); d.text((42,86),(draft+' ' if draft else '')+note,font=B_(22),fill=(90,62,48)); x,y,rowh=40,130,0
        ids2=[]
        for r in ids:
            f=R[r][1]; bb=[Image.fromarray(a).getbbox() for a in f]; w1=(max(b[2] for b in bb)-min(b[0] for b in bb)+6)*k; n_=max(1,W_//w1)
            for c0 in range(0,len(f),n_): ids2.append((r,c0,c0+n_))
        for r,c0,c1 in ids2:
            n,f,t=R[r]; f=f[c0:c1]; t=' '.join(t.split()[c0:c1]); n=n if c0==0 else n+', continued'; bb=[Image.fromarray(a).getbbox() for a in f]; x0=min(b[0] for b in bb)-3; x1=max(b[2] for b in bb)+3; y0=min(b[1] for b in bb)-3; w=(x1-x0)*k*len(f); h=(CH-2-y0)*k; name=[n]
            tw=max(d.textlength(name[-1],font=T(28)),d.textlength(t,font=B_(20))); bw=max(w,tw)+36
            if x+bw>W_+60: x=40; y+=rowh+30; rowh=0
            X.append((x,y,(n,t),f,x0,x1,y0,h,w)); x+=bw; rowh=max(rowh,h+74); X[-1]+=(rowh,)
        # align the ground of every row
        ys={}
        for e in X: ys[e[1]]=max(ys.get(e[1],0),e[7])
        for (x,y,r,f,x0,x1,y0,h,w,_) in X:
            n,t=r; base=y+ys[y]
            d.line((x,base+1,x+w,base+1),fill=(214,198,164),width=2)
            for i,a in enumerate(f): c=Image.fromarray(a).crop((x0,y0,x1,CH-2)).resize(((x1-x0)*k,h),0); L.paste(c,(int(x)+i*(x1-x0)*k,int(base-h)),c)
            d.text((x,base+6),n,font=T(28),fill=(67,38,31)); d.text((x,base+40),'  ·  '.join(t.replace('hold','held').split()),font=B_(20),fill=(110,80,62))
        L.crop((0,0,W_+80,y+rowh+30)).save(f'{out}/sheet_{slug(gt)}.png'); print(gt,L.size,y+rowh+30)
    print(sum(len(f) for _,f,_ in R),'drawings')
