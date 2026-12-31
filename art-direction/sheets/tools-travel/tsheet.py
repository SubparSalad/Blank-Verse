"""Finished sheet for one boat, cart or animal: labelled sheet, transparent grid, single drawings, the layers a game needs (front, water), points for people, timing file, note, moving clip.
python3 tsheet.py skiff [ship]"""
from tk import *; import json,subprocess,shutil,importlib,multiprocessing as mp; from PIL import ImageDraw,ImageFont
OUT=HERE_+'/out/'; SHIP='art-direction/sheets/travel/'
FD=HERE_+'/fonts' if os.path.isdir(HERE_+'/fonts') else HERE_+'/../tools-foes/fonts'
F_=lambda n,s:ImageFont.truetype(f'{FD}/{n}.ttf',s); CREAM,INK,SOFT,LINE,SEA=(240,230,206),(67,38,31),(110,80,62),(214,198,164),(150,182,180)
def slug(n):
    for c in ':,’\'!?.': n=n.replace(c,'')
    return n.lower().replace(' ','_')
_J=None
def _run(j): 
    r=_J[j](); return r if isinstance(r,dict) else dict(img=r)
def pool(fs,n=None):
    global _J; _J=fs; os.environ['OMP_NUM_THREADS']='1'
    with mp.get_context('fork').Pool(n or os.cpu_count()) as po: return po.map(_run,range(len(fs)),chunksize=1)
def bbox(a): m=np.argwhere(a[...,3]>0); return (m[:,1].min(),m[:,0].min(),m[:,1].max()+1,m[:,0].max()+1) if len(m) else (0,0,1,1)
def edge(R): return [(n,i+1) for n,f,*_ in R for i,r in enumerate(f) for m in [r['img'][...,3]>0] if m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any()]
def grid(R,key,CW,CH,path):
    m=max(len(f) for _,f,*_ in R); g=Image.new('RGBA',(CW*m,CH*len(R)))
    for j,(n,f,*_) in enumerate(R):
        for i,r in enumerate(f):
            if r.get(key) is not None: g.paste(Image.fromarray(r[key]),(i*CW,j*CH))
    g.save(path,optimize=True)
def labelled(M,R,k,out,beside=None):
    W_=1880; L=Image.new('RGB',(W_+80,16000),CREAM); d=ImageDraw.Draw(L); d.text((40,22),M.TITLE,font=F_('sc800',52),fill=M.COLOUR); N_=sum(len(f) for _,f,*_ in R)
    d.text((42,86),f'{N_} drawings. Cells {M.CELL[0]} by {M.CELL[1]}. Times are in sixtieths of a second.',font=F_('a700',22),fill=(90,62,48)); top=140
    if beside:
        x=W_+40; e=[Image.open(p).convert('RGBA') for p in beside]; e=[i.crop(i.getbbox()) for i in e]; h=max(i.height for i in e)*k
        for i in reversed(e): j=i.resize((i.width*k,i.height*k),0); x-=j.width; L.paste(j,(x,20+h-j.height),j); x-=18
        top=max(top,20+h+20)
    items=[]
    for n,f,t,*o in R:
        bb=[bbox(r['img']) for r in f]; w1=(max(b[2] for b in bb)-min(b[0] for b in bb)+6)*k; c=max(1,W_//w1); T=t.split()
        for c0 in range(0,len(f),c): items.append((n if c0==0 else n+', continued',f[c0:c0+c],T[c0:c0+c],o[0] if o else ''))
    X=[]; x,y,rh=40,top,0; ys={}
    for n,f,t,o in items:
        bb=[bbox(r['img']) for r in f]; x0,x1,y0,y1=min(b[0] for b in bb)-3,max(b[2] for b in bb)+3,min(b[1] for b in bb)-3,max(b[3] for b in bb)+(5 if 'sea' in o else 2); w=(x1-x0)*k*len(f); h=(y1-y0)*k; bw=max(w,d.textlength(n,font=F_('sc800',28)),d.textlength('  ·  '.join(t),font=F_('a700',20)))+36
        if x+bw>W_+60: x=40; y+=rh+26; rh=0
        X.append((x,y,n,f,t,o,x0,x1,y0,y1,w,h)); x+=bw; rh=max(rh,h+74); ys[y]=max(ys.get(y,0),h)
    for x,yy,n,f,t,o,x0,x1,y0,y1,w,h in X:
        base=yy+ys[yy]
        if 'sea' in o:
            wl=M.CELL[1]-M.FOOT[1]; ty=base-(y1-wl)*k; d.rectangle((x,ty-10*k,x+w,base),fill=SEA); [d.line((x,ty-10*k+q*k,x+w,ty-10*k+q*k),fill=(172,199,194),width=1) for q in(0,)]
        d.line((x,base+1,x+w,base+1),fill=LINE,width=2)
        for i,r in enumerate(f):
            for key in('img','water'):
                if r.get(key) is not None: c=Image.fromarray(r[key]).crop((x0,y0,x1,y1)).resize(((x1-x0)*k,h),0); L.paste(c,(int(x)+i*(x1-x0)*k,int(base-h)),c)
        d.text((x,base+6),n,font=F_('sc800',28),fill=INK); d.text((x,base+40),'  ·  '.join(t),font=F_('a700',20),fill=SOFT)
    L=L.crop((0,0,W_+80,y+rh+26)); L.save(out,optimize=True); return L.size
def contact(R,out,z=2,cols=6):
    """what I look at: every row on its own line, enlarged"""
    CH,CW=R[0][1][0]['img'].shape[:2]; bb=[bbox(r['img']) for _,f,*_ in R for r in f]; x0,y0,x1,y1=max(0,min(b[0] for b in bb)-2),max(0,min(b[1] for b in bb)-2),max(b[2] for b in bb)+2,min(CH,max(b[3] for b in bb)+5); m=max(len(f) for _,f,*_ in R); w,h=(x1-x0)*z,(y1-y0)*z; I=Image.new('RGB',(w*m,h*len(R)),(134,158,158)); d=ImageDraw.Draw(I)
    for j,(n,f,*_) in enumerate(R):
        for i,r in enumerate(f):
            for key in('img','water'):
                if r.get(key) is not None: c=Image.fromarray(r[key]).crop((x0,y0,x1,y1)).resize((w,h),0); I.paste(c,(i*w,j*h),c)
        d.text((4,j*h+2),n,font=F_('a700',15),fill=(20,16,20))
    I.save(out); return I.size
def clip(M,R,path,k=2,size=(1280,720)):
    """a short plain film: chosen rows in turn on a flat ground. M.CLIP: list of (row name, times round, dots moved per drawing)"""
    W,H=size; gy=int(H*.80); D={n:(f,[int(x) for x in t.split()],o) for n,f,t,*o in R}; CW,CH=M.CELL; fx,fy=M.FOOT
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',path],stdin=subprocess.PIPE)
    for name,times,step in M.CLIP:
        f,t,o=D[name]; sea=o and 'sea' in o[0]; bg=Image.new('RGB',(W,H),(203,196,176)); d=ImageDraw.Draw(bg); d.rectangle((0,gy-(26*k if sea else 10*k),W,H),fill=(118,158,162) if sea else (176,160,130)); total=step*len(f)*times; x=W/2/k-total/2; font=F_('sc800',30); d.text((36,28),name,font=font,fill=INK)
        for c in range(times):
            for r,T in zip(f,t):
                x+=step; im=bg.copy(); X,Y=int(round(x-fx))*k,gy-(CH-fy)*k
                for key in('img','water'):
                    if r.get(key) is not None: a=Image.fromarray(r[key]).resize((CW*k,CH*k),0); im.paste(a,(X,Y),a)
                b=im.tobytes(); [p.stdin.write(b) for _ in range(T)]
    p.stdin.close(); p.wait()
NOTE="""# {t}
{what}
- `sheet.png` labelled sheet. `grid.png` transparent grid, one row per action. `frames/` single drawings. `sheet.json` cell size, ground point, rows, hold times in sixtieths of a second, and for every drawing the points where people stand or sit.
{layers}- Side views face right; mirror them for left, as with the townspeople.
- {n} drawings, each one posed afresh from one 3D model in the same light, outline and scale as Caz. No credits spent.
{x}"""
def make(key,look=False):
    M=importlib.import_module(key); CW,CH=M.CELL; P=M.ROWS; it=iter(pool([p for r in P for p in r[1]])); R=[(r[0],[next(it) for _ in r[1]],*r[2:]) for r in P]
    for r in R: assert len(r[2].split())==len(r[1]),(r[0],len(r[1]),r[2])
    b=edge(R); print('touching the edge:',b) if b else 0
    if look: return R
    d=OUT+M.KEY; shutil.rmtree(d,ignore_errors=True); os.makedirs(d+'/frames'); lay=[k for k in('front','water','hull','sails','flag','horse','rider') if any(x.get(k) is not None for r in R for x in r[1])]
    for k in lay: os.makedirs(f'{d}/{k}')
    for j,r in enumerate(R):
        for i,x in enumerate(r[1]):
            nm=f'{j+1:02d}_{slug(r[0])}_{i+1}.png'; Image.fromarray(x['img']).save(f'{d}/frames/{nm}')
            for k in lay:
                if x.get(k) is not None: Image.fromarray(x[k]).save(f'{d}/{k}/{nm}')
    json.dump(dict(name=M.TITLE,cell=[CW,CH],ground=[M.FOOT[0],CH-M.FOOT[1]],layers=lay,rows=[dict(row=j,name=r[0],frames=len(r[1]),times=[int(t) for t in r[2].split()],on='water' if len(r)>3 and 'sea' in r[3] else 'ground',points=[x.get('pts') or {} for x in r[1]]) for j,r in enumerate(R)]),open(d+'/sheet.json','w'),indent=1)
    grid(R,'img',CW,CH,d+'/grid.png'); [grid(R,k,CW,CH,f'{d}/grid_{k}.png') for k in lay]
    k=getattr(M,'SCALE',2); size=labelled(M,R,k,d+'/sheet.png',[f'{SHIP}../{n}/frames/{fr}.png' for n,fr in getattr(M,'BESIDE',[('caz','01_stand_1')]) if os.path.exists(f'{SHIP}../{n}/frames/{fr}.png')])
    LT=dict(horse='- `horse/` the animal and its tack without the rider.\n',rider='- `rider/` the rider alone.\n',hull='- `hull/` the ship and its standing rigging with no sails, flags or people.\n',sails='- `sails/` only what the sails and yards add; lay it over `hull/`.\n',flag='- `flag/` only the flags; lay it over `sails/`.\n',front='- `front/` only the parts nearer than the people aboard: draw the boat or cart, then the person, then this.\n',water='- `water/` the broken light line of water round the hull, on its own layer.\n'); n=sum(len(r[1]) for r in R)
    open(d+'/NOTE.md','w').write(NOTE.format(t=M.TITLE,what=M.WHAT,layers=''.join(LT[k] for k in lay),n=n,x=getattr(M,'ROUGH','')))
    if getattr(M,'CLIP',None): clip(M,R,d+'/moving.mp4',k=getattr(M,'CK',2))
    contact(R,f'{OUT}{M.KEY}_look.png',z=getattr(M,'LZ',2)); print(M.KEY,n,'drawings',size); return R
def ship(key): M=importlib.import_module(key); d=SHIP+M.KEY; os.makedirs(d,exist_ok=True); subprocess.run(['cp','-r',OUT+M.KEY+'/.',d+'/'],check=True)
if __name__=='__main__':
    for a in sys.argv[1].split(','): 
        make(a)
        if 'ship' in sys.argv: ship(a)
