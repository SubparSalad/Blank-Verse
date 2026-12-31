"""One finished sheet per animal: transparent grid, single frames, timing file, labelled sheet, note. Other coats get a grid each."""
from kit import *; import json,subprocess,lay; from PIL import ImageDraw,ImageFont
OUT=HERE+'/out/'; SHIP='art-direction/sheets/'
F=lambda n,s:ImageFont.truetype(HERE+f'/fonts/{n}.ttf',s); slug=lay.slug
CREAM,INK,SOFT,LINE=(240,230,206),(67,38,31),(110,80,62),(214,198,164)
NOTE="""# {t}
- `sheet.png` labelled sheet. `grid.png` transparent grid, one row per action. `frames/` single drawings. `grid.json` cell size, feet, rows and hold times in sixtieths of a second.
{c}- Side views face right; mirror them for left, as with the townspeople.
- {n} drawings, each one posed afresh from one 3D model in the same light and scale as Caz. No credits spent. It never fights, so there are no battle rows.
{x}"""
def person(n='milkmaid'):
    try: im=Image.open(HERE+f'/{n}.png').convert('RGBA'); return im.crop(im.getbbox())
    except Exception: return None
def layout(R,title,sub,colour,k,out,extra=None):
    W_=1880; L=Image.new('RGB',(W_+80,12000),CREAM); d=ImageDraw.Draw(L); d.text((40,22),title,font=F('sc800',52),fill=colour); d.text((42,86),sub,font=F('a700',22),fill=(90,62,48))
    top=140
    if extra:       # size beside a person, then the other coats
        x=W_+40; ims=[e for e in extra if e]; hh=max(e.height for e in ims)*2
        for e in reversed(ims): e2=e.resize((e.width*2,e.height*2),0); x-=e2.width; L.paste(e2,(x,24+hh-e2.height),e2); x-=26
        top=max(top,24+hh+22)
    X=[]; x,y,rowh=40,top,0; items=[]; H=R[0][1][0].shape[0]
    for n,f,t in R:
        bb=[Image.fromarray(a).getbbox() for a in f]; w1=(max(b[2] for b in bb)-min(b[0] for b in bb)+6)*k; c=max(1,W_//w1)
        for c0 in range(0,len(f),c): items.append((n if c0==0 else n+', continued',f[c0:c0+c],' '.join(t.split()[c0:c0+c])))
    for n,f,t in items:
        bb=[Image.fromarray(a).getbbox() for a in f]; x0=min(b[0] for b in bb)-3; x1=max(b[2] for b in bb)+3; y0=min(b[1] for b in bb)-3; y1=max(b[3] for b in bb)+2
        w=(x1-x0)*k*len(f); h=(y1-y0)*k; bw=max(w,d.textlength(n,font=F('sc800',28)),d.textlength(t,font=F('a700',20))+8*len(f))+36
        if x+bw>W_+60: x=40; y+=rowh+30; rowh=0
        X.append((x,y,n,t,f,x0,x1,y0,y1,h,w)); x+=bw; rowh=max(rowh,h+74)
    ys={}
    for e in X: ys[e[1]]=max(ys.get(e[1],0),e[9])
    for (x,y,n,t,f,x0,x1,y0,y1,h,w) in X:
        base=y+ys[y]; d.line((x,base+1,x+w,base+1),fill=LINE,width=2)
        for i,a in enumerate(f): c=Image.fromarray(a).crop((x0,y0,x1,y1)).resize(((x1-x0)*k,h),0); L.paste(c,(int(x)+i*(x1-x0)*k,int(base-h)),c)
        d.text((x,base+6),n,font=F('sc800',28),fill=INK); d.text((x,base+40),'  ·  '.join(t.replace('hold','held').split()),font=F('a700',20),fill=SOFT)
    L=L.crop((0,0,W_+80,y+rowh+30)); L.save(out,optimize=True); return L.size
def grid(R,CW,CH,path):
    m=max(len(f) for _,f,_ in R); g=Image.new('RGBA',(CW*m,CH*len(R)))
    for j,(n,f,t) in enumerate(R):
        for i,a in enumerate(f): g.paste(Image.fromarray(a),(i*CW,j*CH))
    g.save(path,optimize=True)
def edge(R):
    """drawings that touch the side of their cell"""
    bad=[]
    for n,f,_ in R:
        for i,a in enumerate(f):
            m=a[...,3]>0
            if m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any(): bad.append((n,i+1))
    return bad
def make(key,title,cls,rows,colour,coats=(None,),k=3,rough='',names=None,small=None,beside='milkmaid'):
    """rows(s): list of (name, drawings, times) for one dressed animal"""
    d=OUT+key; subprocess.run(['rm','-rf',d]); os.makedirs(d+'/frames'); strip=[]
    for ci,c in enumerate(coats):
        s=cls(c); P=rows(s); CW,CH=s.cell; it=iter(lay.pool([p for _,f,_ in P for p in f])); R=[(n,[next(it) for _ in f],t) for n,f,t in P]
        for n,f,t in R: assert len(t.split())==len(f),(n,len(f),t)
        if ci==0:
            R0=R; bad=edge(R); print('touching the edge:',bad) if bad else 0
            for j,(n,f,t) in enumerate(R):
                for i,a in enumerate(f): Image.fromarray(a).save(f'{d}/frames/{j+1:02d}_{slug(n)}_{i+1}.png')
            json.dump(dict(name=title,cell=[CW,CH],foot=[s.gp[0],CH-s.gp[1]],coats=[x or 'plain' for x in coats],rows=[dict(row=j,name=n,frames=len(f),times=t) for j,(n,f,t) in enumerate(R)]),open(d+'/grid.json','w'),indent=1)
        grid(R,CW,CH,d+('/grid.png' if ci==0 else f'/grid_{c}.png')); f=next((x for x in R if x[0].endswith(' side')),R[0])[1][0]; im=Image.fromarray(f); strip.append(im.crop(im.getbbox()))
    N_=sum(len(f) for _,f,_ in R0); others=[c for c in coats[1:]]
    sub=f'{N_} drawings. Cells {CW} by {CH}, feet at {s.gp[0]} across and {s.gp[1]} up. Times are in sixtieths of a second.'
    size=layout(R0,title,sub,colour,k,d+'/sheet.png',[person(beside)]+(small or [])+strip)
    cs=f'- Other coats, same drawings: '+', '.join(f'`grid_{c}.png`' for c in others)+'.\n' if others else ''
    open(d+'/NOTE.md','w').write(NOTE.format(t=title,c=cs,n=N_,x='- Rough: '+rough+'\n' if rough else '')); print(key,N_,'drawings',len(coats),'coats',size); return R0
def ship(key): d=SHIP+key; subprocess.run(['mkdir','-p',d]); subprocess.run(['cp','-r',OUT+key+'/.',d+'/'],check=True)
def contact(R,out='scratch/c.png',z=3,only=None,bg=(150,160,150)):
    """every row on its own line, enlarged, to look at"""
    R=[r for r in R if only is None or r[0] in only]; H,W=R[0][1][0].shape[:2]; m=max(len(f) for _,f,_ in R); I=Image.new('RGB',(W*z*m+150,H*z*len(R)),bg); d=ImageDraw.Draw(I)
    for j,(n,f,t) in enumerate(R):
        d.text((4,j*H*z+H*z//2),n[:22],font=F('a700',16),fill=(30,20,20))
        for i,a in enumerate(f): im=Image.fromarray(a).resize((W*z,H*z),0); I.paste(im,(150+i*W*z,j*H*z),im)
    I.save(out); return I.size
