"""Lay rows out as an engine grid, single frames and a labelled sheet."""
from human import *; import os,json; from PIL import ImageDraw,ImageFont
CW,CH,FX,FY=160,152,70,16
T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); B_=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
def slug(n): return n.lower().replace(':','').replace(',','').replace('’','').replace(' ','_')
_J=None
def _one(j):
    p=dict(_J[1][j]); sm=p.pop('smear',None); r=shot(_J[0],p,layers=True)
    if sm: from smear import smear; r=smear(*r,**sm)
    return r
def make(sp,rows,out,title,groups=None,note='',layers=True,cols=8,draft=''):
    CW,CH=getattr(sp,'cell',None) or (160,152); FX,FY=getattr(sp,'foot',(70,16)); note=note or f'Cells {CW} by {CH}, feet at {FX} across and {FY} up. Times are in sixtieths of a second. An asterisk marks where the next button press can cut in.'
    os.makedirs(out+'/frames',exist_ok=True); os.makedirs(out+'/layers',exist_ok=True); R=[]; index=[]
    for f in os.listdir(out+'/frames'): os.remove(f'{out}/frames/{f}')
    for f in os.listdir(out+'/layers'): os.remove(f'{out}/layers/{f}')
    global _J; import multiprocessing as mp; _J=(sp,[p for _,P,_t in rows for p in P])
    os.environ['OMP_NUM_THREADS']='1'
    with mp.get_context('fork').Pool(os.cpu_count()) as po: done=iter(po.map(_one,range(len(_J[1])),chunksize=2))
    for j,(n,P,t) in enumerate(rows):
        F=[]
        for i,p in enumerate(P):
            a,b,w=next(done); F.append(a); nm=f'{j+1:02d}_{slug(n)}_{i+1}'; Image.fromarray(a).save(f'{out}/frames/{nm}.png')
            if w[...,3].any(): Image.fromarray(b).save(f'{out}/layers/{nm}_body.png'); Image.fromarray(w).save(f'{out}/layers/{nm}_weapon.png')
        R.append((n,F,t)); index.append(dict(row=j,name=n,frames=len(P),times=t))
    m=max(len(f) for _,f,_ in R); g=Image.new('RGBA',(CW*m,CH*len(R)))
    for j,(n,f,t) in enumerate(R):
        for i,a in enumerate(f): g.paste(Image.fromarray(a),(i*CW,j*CH))
    g.save(f'{out}/grid.png'); json.dump(dict(cell=[CW,CH],foot=[FX,CH-FY],rows=index),open(f'{out}/grid.json','w'),indent=1)
    # labelled sheet: rows flow in one or two columns, cropped to the figures so nothing is wasted
    k=2; pages=groups or [(title,range(len(R)))]
    for gi,(gt,ids) in enumerate(pages):
        X=[]; W_=1880; part={}
        L=Image.new('RGB',(W_+80,9000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),gt,font=T(52),fill=sp.colour); d.text((42,86),(draft+' ' if draft else '')+note,font=B_(22),fill=(90,62,48)); x,y,rowh=40,130,0
        ids2=[]
        for r in ids:
            f=R[r][1]; bb=[Image.fromarray(a).getbbox() for a in f]; w1=(max(b[2] for b in bb)-min(b[0] for b in bb)+6)*2; n_=max(1,W_//w1)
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
