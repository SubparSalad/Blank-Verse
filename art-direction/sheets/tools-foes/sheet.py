"""Builds the labelled sheet, transparent grid, separate frames, timing file, stage still and a short game-speed clip."""
import sys, os, json, subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; from PIL import ImageDraw, ImageFont
F_=lambda n,s:ImageFont.truetype(HERE+f'/fonts/{n}.ttf',s); OUT=os.environ.get('FOE_OUT',HERE+'/out/'); CZ=HERE+'/caz/'
CREAM,RED,INK,SOFT,LINE=(240,230,206),(150,46,38),(67,38,31),(104,74,58),(214,198,164)
_cz={}
def cz(n):
    if n not in _cz: _cz[n]=np.asarray(Image.open(CZ+n+'.png').convert('RGBA'))
    return _cz[n]
def tick(t): return [int(x.strip('*')) if x.strip('*').isdigit() else 40 for x in t.split()]
def bbox(ims):
    m=np.max([i[...,3] for i in ims],0)>0; y=np.flatnonzero(m.any(1)); x=np.flatnonzero(m.any(0)); return x[0],y[0],x[-1]+1,y[-1]+1
def slug(s): return ''.join(c if c.isalnum() else '_' for c in s.lower()).replace('__','_').strip('_')
def build(key,title,sub,rows,foot,k=2,spoiler=None,note='',flipfoot=True):
    """rows: (name, detail, [frames], times). foot: ground point in the finished, left-facing cell"""
    d=OUT+key; os.makedirs(d+'/frames',exist_ok=True); [os.remove(d+'/frames/'+f) for f in os.listdir(d+'/frames')]
    H,W=rows[0][2][0].shape[:2]; n=max(len(r[2]) for r in rows); G=Image.new('RGBA',(W*n,H*len(rows))); man=dict(name=title,cell=[W,H],ground_point=list(foot),faces='left',unit='times in 1/60 second',rows=[]); tot=0
    for j,(a,b,fr,t) in enumerate(rows):
        fs=[]
        for i,m in enumerate(fr): im=Image.fromarray(m); G.paste(im,(i*W,j*H)); f=f'{j+1:02d}_{slug(a)}_{i+1}.png'; im.save(d+'/frames/'+f); fs.append(f); tot+=1
        man['rows'].append(dict(row=j,name=a,detail=b,frames=fs,times=t))
    G.save(d+f'/{key}_grid.png',optimize=True); json.dump(man,open(d+f'/{key}.json','w'),indent=1)
    X0=min(bbox(r[2])[0] for r in rows); X1=max(bbox(r[2])[2] for r in rows); cw=(X1-X0+8)*k; LX=330; hs=[(lambda q:(q[1],q[3]))(bbox(r[2])) for r in rows]; hh=[max(84,(b-a)*k+34) for a,b in hs]
    _m=ImageDraw.Draw(Image.new('L',(4,4)))
    def wrap(b,w=LX-52):
        L=['']
        for x in b.split():
            if L[-1] and _m.textlength(L[-1]+' '+x,font=F_('a500',22))>w: L.append(x)
            else: L[-1]=(L[-1]+' '+x).strip()
        return [x for x in L if x]
    hh=[max(h,66+27*len(wrap(r[1]))+14) for h,r in zip(hh,rows)]; man['title']=title; man['sub']=sub; man['spoiler']=spoiler; json.dump(man,open(d+f'/{key}.json','w'),indent=1)
    c=cz('02_ready_stance_1'); cb=bbox([c]); f0=rows[0][2][0]; fb=bbox([f0]); th=max((cb[3]-cb[1])*k,(fb[3]-fb[1])*k)+44; top=max(150,th)
    if spoiler: top=max(top,176)
    WW=max(LX+cw*n+30,LX+((cb[2]-cb[0])+(fb[2]-fb[0])+40)*k+520); S=Image.new('RGB',(WW,top+sum(hh)+20),CREAM); D=ImageDraw.Draw(S)
    D.text((36,22),title,font=F_('sc800',54),fill=RED); y=88
    if spoiler: tw=D.textlength(spoiler,font=F_('sc800',24)); D.rounded_rectangle((36,y+2,36+tw+24,y+36),6,fill=RED); D.text((48,y+3),spoiler,font=F_('sc800',24),fill=(255,244,220)); y+=42
    D.text((38,y),sub.replace('#',str(tot)),font=F_('a500',24),fill=SOFT)
    gx=WW-30-(fb[2]-fb[0])*k; gy=top-14; im=Image.fromarray(f0[fb[1]:fb[3],fb[0]:fb[2]]); im=im.resize((im.width*k,im.height*k),0); S.paste(im,(gx,gy-(H-foot[1]-fb[1])*k),im) if True else 0
    cg=Image.fromarray(c[cb[1]:cb[3],cb[0]:cb[2]]); cg=cg.resize((cg.width*k,cg.height*k),0); S.paste(cg,(gx-24-cg.width,gy-(152-16-cb[1])*k),cg)
    y=top
    for (a,b,fr,t),(u,v),h in zip(rows,hs,hh):
        D.line((30,y,WW-30,y),fill=LINE); m=y+h//2; D.text((38,m-34-13*max(0,len(wrap(b))-1)),a,font=F_('sc800',30),fill=INK)
        Lb=wrap(b); m2=m-13*max(0,len(Lb)-1)
        for i,x in enumerate(Lb): D.text((38,m2+2+i*27),x,font=F_('a500',22),fill=SOFT)
        D.text((38,m2+4+27*len(Lb) if Lb else m+4),'time: '+t.replace('*',''),font=F_('a500',20),fill=SOFT)
        for i,f in enumerate(fr): im=Image.fromarray(f[u:v,X0:X1]).resize(((X1-X0)*k,(v-u)*k),0); S.paste(im,(LX+i*cw,y+17),im)
        y+=h
    S.save(d+f'/{key}_sheet.png',optimize=True); 
    if note: open(d+'/NOTE.md','w').write(note.replace('#N',str(tot)))
    return tot,S.size
def relabel(key,sub=None,spoiler=None):
    """lay the sheet out again from the saved frames, without drawing anything afresh"""
    d=OUT+key; m=json.load(open(d+f'/{key}.json')); rows=[(r['name'],r['detail'],[np.asarray(Image.open(d+'/frames/'+f)) for f in r['frames']],r['times']) for r in m['rows']]; return build(key,m.get('title',m['name']),m.get('sub') or sub,rows,m['ground_point'],spoiler=m.get('spoiler') or spoiler)
# ---------- stage
_bg={}
def backdrop(name='bgstrand',grade=(1,1,1),sat=.92):
    k=(name,grade,sat)
    if k not in _bg:
        im=Image.open(HERE+f'/stage/{name}.png').convert('RGB').resize((640,360),Image.LANCZOS); a=np.asarray(im).astype(float)/255; l=a.mean(-1,keepdims=True); _bg[k]=np.clip((l+(a-l)*sat)*np.array(grade),0,1)
    return _bg[k]
_sh={}
def shade(m):
    """the figure's own outline laid on the sand, away from the sun"""
    k=id(m)
    if k in _sh: return _sh[k][1]
    al=(m[...,3]>0).astype(float); h,w=al.shape; hh=int(h*.24)+4; o=np.zeros((hh,w+int(h*.5)))
    for j in range(hh):
        sy=h-1-int(j/.24)
        if sy>=0: x=int((h-1-sy)*.42); o[j,x:x+w]=np.maximum(o[j,x:x+w],al[sy])
    o=nd.gaussian_filter(o,1.1); _sh[k]=(m,o); return o
def put(a,m,x,y,foot,sh=.42,lift=0):
    """m: cell; x,y: ground point on the 640x360 stage; foot: ground point in the cell, up from the bottom"""
    h,w=m.shape[:2]; s=shade(m); X,Y=int(x-foot[0]),int(y-(h-foot[1])); sy=int(y+foot[1]-1); 
    b=np.flatnonzero((m[...,3]>0).any(1))
    if len(b)==0: return
    base=int(y-lift)+0
    # shadow, flipped down from the ground line
    H,W=a.shape[:2]; hh,ww=s.shape
    for j in range(hh):
        yy=int(y)+foot[1]-1-0-j if False else int(y)-j+min(foot[1],8)//2
        if 0<=yy<H:
            xa,xb=max(0,X),min(W,X+ww)
            if xb>xa: a[yy,xa:xb]*=1-(s[min(hh-1,j+int(foot[1]*.24)),xa-X:xb-X]*sh)[:,None]*(1-np.array([.34,.36,.6]))
    ya,yb,xa,xb=max(0,Y),min(H,Y+h),max(0,X),min(W,X+w)
    if yb>ya and xb>xa: q=m[ya-Y:yb-Y,xa-X:xb-X]; k=q[...,3:]/255; a[ya:yb,xa:xb]=a[ya:yb,xa:xb]*(1-k)+q[...,:3]/255*k
def finish(a): return Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).resize((1280,720),0)
CF=(70,16)
def clip(key,rows,foot,seq,bg=('bgstrand',(1,1,1),.92),fly=0,y=296,cx=230,fx=430,fps=60):
    """seq: list of (row name, foe dx per tick, caz row or None, caz x). Plays each foe row at its own times"""
    R={r[0]:r for r in rows}; B=backdrop(*bg); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(fps),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',OUT+f'{key}/{key}_moving.mp4'],stdin=subprocess.PIPE)
    C={'idle':(['02_ready_stance_%d'%i for i in(1,2,3,4)],[10]*4),'chop':(['04_attack_1_overhead_chop_%d'%i for i in range(1,7)],[4,10,4,20,4,30]),'hit':(['06_hit_1'],[28]),'guard':(['05_guard_1'],[40])}
    x=fx; ct=0; crow='idle'; n=0; last=None
    for s in seq:
        nm,v,cr=s[0],s[1],s[2]; delay=s[3] if len(s)>3 else 0; r=R[nm]; ts=tick(r[3]); T=0; crow_t=0
        for f,t in zip(r[2],ts):
            for _ in range(t):
                use=cr if cr and T>=delay else 'idle'; fr,tt=C[use]; tc=(T-delay) if use!='idle' else n; 
                if use=='idle': tc%=sum(tt)
                if use!='idle' and tc>=sum(tt): fr,tt=C['idle']; tc=n%40
                i=0
                while i<len(tt)-1 and tc>=tt[i]: tc-=tt[i]; i+=1
                st=(id(f),fr[i],int(x))
                if st!=last: a=B.copy(); put(a,cz(fr[i]),cx,y,CF); put(a,f,x,y-fly*0,foot); im=np.asarray(finish(a)).tobytes(); last=st
                p.stdin.write(im); x+=v; T+=1; n+=1
    p.stdin.close(); p.wait(); return n/fps
def still(path,items,bg=('bgstrand',(1,1,1),.92),y=296,k=1):
    """items: (cell, x, foot, dy)"""
    a=backdrop(*bg).copy()
    for m,x,f,dy in items: put(a,m,x,y+dy,f)
    finish(a).save(path,optimize=True)
def autoclip(key,R,foot,move=-2.0,fx=430,cx=230,bg=('bgstrand',(1,1,1),.92),y=296,gap=0):
    """a small staged fight that shows every row at game speed"""
    names=[r[0] for r in R]; seq=[]; mv=[n for n in names if n in('Move','Run','Walk','Fly','Hop')][:1]
    if 'Entrance' in names: seq+=[('Entrance',0,None)]
    if mv: k=max(2,int(80/sum(tick(dict((r[0],r[3]) for r in R)[mv[0]])))); seq+=[(mv[0],move,None)]*k
    if 'Skip step' in names: seq+=[('Skip step',move*1.6,None)]
    seq+=[('Idle',0,None)]
    for n in names:
        if n.startswith('Warning'): i=names.index(n); seq+=[(n,0,None),(names[i+1],0,'hit',6),('Idle',0,None)]
        elif n.startswith('Attack') and not names[names.index(n)-1].startswith('Warning'): seq+=[(n,-.3,'hit',24),('Idle',.4,None)]
    if 'Hit' in names: seq+=[('Hit',.7,'chop',0),('Idle',0,None)]
    if 'Held in time' in names: seq+=[('Held in time',0,None)]
    if 'Staggered' in names: seq+=[('Staggered',0,'chop'),('Staggered',0,None)]
    if 'Defeated' in names: seq+=[('Defeated',0,None),]
    return clip(key,R,foot,seq,bg=bg,fx=fx,cx=cx,y=y)
def ship(key):
    d='art-direction/sheets/'+key; subprocess.run(['mkdir','-p',d]); subprocess.run(['cp','-r',OUT+key+'/.',d+'/'],check=True)
NOTE="""# {t}
- `{k}_sheet.png` labelled sheet, twice game size (big bosses at game size). `{k}_grid.png` transparent grid, one row per action. `frames/` single drawings. `{k}.json` cell size, ground point, rows and hold times. `{k}_moving.mp4` game-speed clip on a stand-in stage.
- Faces left, as foes do in battle, lit from the upper left like Caz. Do not mirror the picture for the other side: ask for a right-facing render, the model can do it.
- One 3D model, posed afresh for each of the #N drawings. Same light, scale and outline as Caz. No credits spent.
{x}
"""
def go(key,title,sub,R,C,k=2,spoiler=None,rough='',do=True,**kw):
    f=(C['size'][0]-C['foot'][0],C['foot'][1]); r=build(key,title,sub,R,f,k,spoiler,NOTE.format(t=title,k=key,x='- Rough: '+rough if rough else '')); 
    if do: autoclip(key,R,f,**kw)
    print(key,r); return r
