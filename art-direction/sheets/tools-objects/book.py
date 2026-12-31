"""Writes each object's own folder (grid.png, grid.json, frames/, layers/ when something passes in front of a hero) and one labelled page per group."""
from okit import *; import os,json,sys; from PIL import ImageDraw,ImageFont; from multiprocessing import get_context
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get('OBJ_OUT','scratch/w/out/objects'); T=lambda n:ImageFont.truetype(HERE+'/fonts/alegreya-sc800.ttf',n); B=lambda n:ImageFont.truetype(HERE+'/fonts/alegreya700.ttf',n)
BIG,FT=(420,360),(210,110); slug=lambda n:''.join(c if c.isalnum() else '_' for c in n.lower()).strip('_').replace('__','_')
_J=[]
def _go(i): f,p,yaw=_J[i]; return shot(f,p,yaw,BIG,FT)
def page(key,title,sub,items,foot=(0,0),big=None):
    """items: dict(key,name,what,fn,rows=[(name,[poses],times[,yaw])],solid=(w,d)). Times in 1/60 second, 'held' for a still"""
    global _J,BIG,FT
    if big: BIG,FT=big
    _J=[(it['fn'],p,(r[3] if len(r)>3 else 0)) for it in items for r in it['rows'] for p in r[1]]
    os.environ['OMP_NUM_THREADS']='1'
    with get_context('fork').Pool(4) as po: F=iter(po.map(_go,range(len(_J)),chunksize=2))
    total=0; laid=[]
    for it in items:
        R=[(r[0],[next(F) for _ in r[1]],r[2]) for r in it['rows']]; al=np.max([f[0][...,3] for _,fs,_ in R for f in fs],0)>0; ys=np.flatnonzero(al.any(1)); xs=np.flatnonzero(al.any(0)); x0,x1,y0,y1=xs[0]-2,xs[-1]+3,ys[0]-2,ys[-1]+3
        assert xs[0]>0 and ys[0]>0 and xs[-1]<BIG[0]-1 and ys[-1]<BIG[1]-1,('too big for the canvas',it['key'])
        cw,ch=int(x1-x0),int(y1-y0); gp=[int(FT[0]-x0),int(BIG[1]-FT[1]-y0)]; d=f"{OUT}/{it['key']}"; os.makedirs(d+'/frames',exist_ok=True); [os.remove(f'{d}/frames/{q}') for q in os.listdir(d+'/frames')]
        lay=any(f[1] is not None for _,fs,_ in R for f in fs); 
        if lay: os.makedirs(d+'/layers',exist_ok=True)
        n=max(len(fs) for _,fs,_ in R); G=Image.new('RGBA',(cw*n,ch*len(R))); idx=[]
        for j,(nm,fs,t) in enumerate(R):
            li=[]
            for i,(a,bk,fr,L) in enumerate(fs):
                c=Image.fromarray(a[y0:y1,x0:x1]); G.paste(c,(i*cw,j*ch)); fn=f'{j+1:02d}_{slug(nm)}_{i+1}'; c.save(f'{d}/frames/{fn}.png'); li.append([[l[0]-int(x0),l[1]-int(y0),l[2],l[3]] for l in L]); total+=1
                if fr is not None: Image.fromarray(bk[y0:y1,x0:x1]).save(f'{d}/layers/{fn}_behind.png'); Image.fromarray(fr[y0:y1,x0:x1]).save(f'{d}/layers/{fn}_in_front.png')
            idx.append(dict(row=j,name=nm,frames=len(fs),times=t,lights=li))
        G.save(d+'/grid.png',optimize=True); json.dump(dict(name=it['name'],what=it['what'],cell=[cw,ch],ground_point=gp,solid=it.get('solid'),lights='x, y in the cell, colour, reach in pixels',rows=idx),open(d+'/grid.json','w'),indent=1)
        laid.append((it,[(nm,[f[0][y0:y1,x0:x1] for f in fs],t) for nm,fs,t in R],gp,cw,ch))
    k=2; W=1960; L=Image.new('RGB',(W,16000),(240,230,206)); D=ImageDraw.Draw(L); D.text((40,22),title,font=T(52),fill=(150,46,38)); D.text((42,88),sub.replace('#',str(total)),font=B(22),fill=(90,62,48)); y=140; cz=Image.open(HERE+'/caz/25_stand_down_1.png').convert('RGBA'); cb=cz.getbbox(); cz=cz.crop(cb); cz=cz.resize((cz.width*k,cz.height*k),0)
    for q,(it,R,gp,cw,ch) in enumerate(laid):
        D.line((40,y,W-40,y),fill=(214,198,164),width=2); D.text((40,y+8),it['name'],font=T(34),fill=(67,38,31)); D.text((52+D.textlength(it['name'],font=T(34)),y+18),it['what'],font=B(21),fill=(110,80,62)); y+=58; x=40; line=[]
        def flush():
            nonlocal y,x,line
            if not line: return
            up=max(e[4] for e in line); dn=max(e[5] for e in line); base=y+up*k
            for (nm,fs,t,X,u,v,l_,wd) in line:
                D.line((X,base+dn*k+4,X+wd,base+dn*k+4),fill=(214,198,164),width=2)
                for i,a in enumerate(fs): c=Image.fromarray(a); c=c.crop((l_[0],0,l_[1],a.shape[0])).resize(((l_[1]-l_[0])*k,a.shape[0]*k),0); L.paste(c,(int(X+i*(l_[1]-l_[0])*k),int(base-gp[1]*k)),c)
                if nm: D.text((X,base+dn*k+8),nm,font=T(24),fill=(67,38,31)); D.text((X,base+dn*k+36),'  ·  '.join(t.split()),font=B(18),fill=(110,80,62))
            y=int(base+dn*k+72); x=40; line=[]
        if q==0: L.paste(cz,(W-40-cz.width,y-30),cz); czr=W-60-cz.width
        else: czr=W-40
        for nm,fs,t in R:
            b=[Image.fromarray(a).getbbox() for a in fs]; l0=max(0,min(e[0] for e in b)-2); l1=max(e[2] for e in b)+2; u=gp[1]-min(e[1] for e in b); v=max(e[3] for e in b)-gp[1]; wd=max((l1-l0)*k*len(fs),D.textlength(nm,font=T(24)),D.textlength('  ·  '.join(t.split()),font=B(18)))
            if x+wd>(czr if q==0 and y<260 else W-40): flush()
            line.append((nm,fs,t,x,u,max(v,2),(l0,l1),(l1-l0)*k*len(fs))); x+=wd+34
        flush()
    L=L.crop((0,0,W,y+10)); L.save(f'{OUT}/sheet_{key}.png',optimize=True); print(title,total,'drawings',L.size); return laid
def film(name,laid,secs=8,W=640,H=360,k=2):
    """plain clip: every object plays its rows at game speed, standing on a bare floor"""
    import subprocess; n=len(laid); cols=min(4,n); rw=(n+cols-1)//cols; cw=W//cols; rh=H//rw; bg=np.zeros((H,W,3),'uint8'); bg[:]=(92,86,92)
    for r in range(rw): bg[int(rh*(r+1))-34:int(rh*(r+1))]=(112,104,104)
    P=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*k}x{H*k}','-r','60','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',f'{OUT}/{name}.mp4'],stdin=subprocess.PIPE)
    TL=[]
    for it,R,gp,cw_,ch in laid:
        s=[]
        for nm,fs,t in R:
            if nm not in it.get('film',[r[0] for r in R]): continue
            tt=[int(v) if v.isdigit() else 40 for v in t.split()]
            for _ in range(it.get('loops',{}).get(nm,1)): s+=[(a,v) for a,v in zip(fs,tt)]
        TL.append((s,sum(v for _,v in s)))
    last=None
    for f in range(secs*60):
        cur=[]
        for s,N in TL:
            q=f%N
            for i,(a,v) in enumerate(s):
                if q<v: break
                q-=v
            cur.append(i)
        if cur!=last:
            im=Image.fromarray(bg.copy())
            for j,((s,N),i,(it,R,gp,cw_,ch)) in enumerate(zip(TL,cur,laid)):
                c=Image.fromarray(s[i][0]); im.paste(c,(j%cols*cw+cw//2-gp[0],(j//cols+1)*rh-14-gp[1]),c)
            b=np.asarray(im.resize((W*k,H*k),0)).tobytes(); last=cur
        P.stdin.write(b)
    P.stdin.close(); P.wait()
