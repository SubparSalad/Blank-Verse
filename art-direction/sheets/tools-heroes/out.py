"""Engine grid, single frames, body and weapon layers, labelled sheets, and a clip in the approved battle and town."""
from figs import *; import sys,shutil,subprocess; from PIL import ImageDraw,ImageFont
CW,CH=SIZE; FX,FY=FOOT; T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); B_=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
def slug(n):
    for c in ':,’': n=n.replace(c,'')
    return n.lower().replace(' ','_')
NOTE='Cells 192 by 168, feet at 84 across and 20 up. Times are in sixtieths of a second. An asterisk marks where the next button press can cut in.'
_G={}
def _one(ji): j,i=ji; return ji,_G['shot'](_G['rows'][j][1][i],layers=True)
def shots_(shot,rows):
    """every drawing, four at a time"""
    import multiprocessing as mp; os.environ['OMP_NUM_THREADS']='1'; _G.update(shot=shot,rows=rows); J_=[(j,i) for j,r in enumerate(rows) for i in range(len(r[1]))]
    with mp.get_context('fork').Pool(4) as p: return dict(p.imap_unordered(_one,J_,2))
def make(shot,rows,out,groups,colour,note=NOTE):
    for d in('frames','layers'): shutil.rmtree(f'{out}/{d}',ignore_errors=True); os.makedirs(f'{out}/{d}')
    R=[]; index=[]; edge=[]; NF={}; FXL={}; Q=shots_(shot,rows)
    for j,(n,P,t) in enumerate(rows):
        F=[]
        for i,p in enumerate(P):
            a,b,c=Q[j,i]; F.append(a); nm=f'{j+1:02d}_{slug(n)}_{i+1}'; Image.fromarray(a).save(f'{out}/frames/{nm}.png'); w=c.copy(); w[(c==b).all(-1)]=0; fx=a.copy(); fx[(a==c).all(-1)]=0; NF[j,i]=c; FXL[j,i]=fx
            if fx[...,3].any(): Image.fromarray(fx).save(f'{out}/layers/{nm}_effect.png')
            if a[0,:,3].any() or a[-1,:,3].any() or a[:,0,3].any() or a[:,-1,3].any(): edge.append(nm)
            if w[...,3].any(): Image.fromarray(b).save(f'{out}/layers/{nm}_body.png'); Image.fromarray(w).save(f'{out}/layers/{nm}_weapon.png')
        assert len(t.split())==len(P) or len(P)==1,(n,len(P),t); R.append((n,F,t)); index.append(dict(row=j,name=n,frames=len(P),times=t))
    m=max(len(f) for _,f,_ in R); g=Image.new('RGBA',(CW*m,CH*len(R)))
    for j,(n,f,t) in enumerate(R):
        for i,a in enumerate(f): g.paste(Image.fromarray(NF[j,i]),(i*CW,j*CH))
    g.save(f'{out}/grid.png'); g=Image.new('RGBA',(CW*m,CH*len(R))); [g.paste(Image.fromarray(a),(i*CW,j*CH)) for (j,i),a in FXL.items()]; g.save(f'{out}/grid_effects.png'); json.dump(dict(cell=[CW,CH],foot=[FX,CH-FY],rows=index),open(f'{out}/grid.json','w'),indent=1); k=2
    for gt,ids in groups:
        X=[]; W_=1880; L=Image.new('RGB',(W_+80,9000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),gt,font=T(52),fill=colour); d.text((42,86),note,font=B_(22),fill=(90,62,48)); x,y,rowh=40,130,0
        for r in ids:
            n,f,t=R[r]; bb=[Image.fromarray(a).getbbox() for a in f]; x0=min(b[0] for b in bb)-3; x1=max(b[2] for b in bb)+3; y0=max(0,min(b[1] for b in bb)-3); w=(x1-x0)*k*len(f); h=(CH-6-y0)*k; tw=max(d.textlength(n,font=T(28)),d.textlength(t,font=B_(20))); bw=max(w,tw)+36
            if x+bw>W_+60 and x>40: x=40; y+=rowh+30; rowh=0
            X.append((x,y,r,f,x0,x1,y0,h,w)); x+=int(bw); rowh=max(rowh,h+74)
        ys={}
        for e in X: ys[e[1]]=max(ys.get(e[1],0),e[7])
        for x,y_,r,f,x0,x1,y0,h,w in X:
            n,_,t=R[r]; base=y_+ys[y_]; d.line((x,base-8*k,x+w,base-8*k),fill=(222,208,176),width=2)
            for i,a in enumerate(f): c=Image.fromarray(a).crop((x0,y0,x1,CH-6)); c=c.resize((c.width*k,c.height*k),0); L.paste(c,(x+i*(x1-x0)*k,base-h),c)
            d.text((x,base+6),n,font=T(28),fill=(67,38,31)); d.text((x,base+40),'  ·  '.join(t.replace('hold','held').split()),font=B_(20),fill=(110,80,62))
        L=L.crop((0,0,W_+80,y+rowh+30)); L.save(f'{out}/sheet_{slug(gt)}.png'); print(gt,L.size)
    print(sum(len(f) for _,f,_ in R),'drawings; touching the cell edge:',edge); np.save(f'scratch/w/h/{os.path.basename(out)}.npy',np.array([0])); RR={n:(f,[int(''.join(c for c in v if c.isdigit()) or 40) for v in t.split()]) for n,f,t in R}; import pickle; pickle.dump(RR,open(f'scratch/w/h/{os.path.basename(out)}.pkl','wb')); return RR
# ---- the clip
def clip(R,path,battle,town,ally=None,scale=2,shots=None):
    """battle, town: lists of (row, x start, move per drawing or None, effects {drawing: ('hit',dx,dy)}, first drawing, last)"""
    sys.path[:0]=['scratch/w/src']; import scenes as sc; from hd import bg,lit,layer,shadow,over,screen,bloom,vignette; from scenes import grid,contact,burst
    big=lambda m:np.repeat(np.repeat(np.asarray(m).astype(float)/255,2,0),2,1)
    def bplate():
        b=bg('bgstrand',sat=.92); a=grid(b); C=lit(sc.fig('crane',0,.25),rim=.30); cr=(1000,590); shadow(a,C,cr[0],cr[1]-16,dx=.42,sq=.17,k=.56,soft=3); contact(a,[(894,586,66),(1094,570,50),(1194,574,52)],.72); over(a,layer(C,*cr))
        if ally is not None: s=lit(big(ally)); shadow(a,s[:-28],250,548,dx=.6,sq=.22,k=.7); over(a,layer(s,250+(s.shape[1]//2-140),548+32))
        bloom(a,.86,12,.22); return a
    def tplate(): a=grid(bg('bgtown',sat=.95)); bloom(a,.86,12,.2); return a
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',path],stdin=subprocess.PIPE); N=0; stills=[]
    for plate,TL,gy in((bplate(),battle,600),(tplate(),town,610)):
        x=None
        for ent in TL:
            row,x0,mv,fx,a0,a1=(list(ent)+[None]*6)[:6]; F,Tm=R[row]; x=x if x0 is None else x0; a0=a0 or 0; a1=len(F) if a1 is None else a1
            for i in range(a0,a1):
                t=Tm[min(i,len(Tm)-1)]; dx=(mv[i-a0] if isinstance(mv,(list,tuple)) else mv or 0); flip=getattr(ent,'flip',False); s=lit(big(F[i])); f_=(fx or {}).get(i); frz=6 if f_ and f_[0]=='hit' else 0; last=None
                for kk in range(t+frz):
                    q=max(0,kk-frz); px=int(x+dx*min(1,(q+1)/min(t,6)))//2*2; key=(px,kk if f_ and kk<14 else -1)
                    if key!=last:
                        a=plate.copy(); cx=px+24; shadow(a,s[:-(FY-3)*2],cx,gy,dx=.6,sq=.22,k=.7); over(a,layer(s,cx,gy+FY*2))
                        if f_ and kk<9: burst(a,px+2*f_[1],gy-2*f_[2],78 if kk<5 else 44)
                        if kk<frz: a=np.roll(a,2 if kk%2 else -2,1)
                        fr=(np.clip(a,0,1)*255).astype('uint8'); last=key; b=fr.tobytes()
                    pr.stdin.write(b); N+=1
                    if shots and N in shots: stills.append(fr.copy())
                x+=dx
    pr.stdin.close(); pr.wait(); print(path,round(N/60,1),'s'); return stills
def _two(ji):
    import figs; j,i=ji; figs.WARN[:]=['']; r=_G['shot'](_G['rows'][j][1][i]); return ji,r,[w for w in figs.WARN if w]
def preview(shot,rows,k,cols,crop,path='scratch/w/h/v.png'):
    """contact sheet of some rows, four drawings at a time, with a list of limbs that cannot reach"""
    import multiprocessing as mp; os.environ['OMP_NUM_THREADS']='1'; _G.update(shot=shot,rows=rows); J_=[(j,i) for j,r in enumerate(rows) for i in range(len(r[1]))]
    with mp.get_context('fork').Pool(4) as p: Q={a:(b,c) for a,b,c in p.imap_unordered(_two,J_,1)}
    for (j,i),(a,w) in sorted(Q.items()):
        e=[n for n,z in(('top',a[0]),('bottom',a[-1]),('left',a[:,0]),('right',a[:,-1])) if z[:,3].any()]
        if w or e: print(rows[j][0],i+1,w,e)
    print(len(J_),view([Q[a][0] for a in J_],cols,k,crop=crop,path=path))
