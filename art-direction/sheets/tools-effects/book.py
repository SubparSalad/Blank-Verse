"""Lays effect rows out as an engine grid with a timing file, single drawings, and a labelled sheet for people."""
import os, json, sys; from fx import *; from PIL import ImageDraw, ImageFont
FD=[p for p in(HERE+'/../tools-foes/fonts',HERE+'/../ref/fonts') if os.path.exists(p)][0]
F_=lambda n,s:ImageFont.truetype(f'{FD}/{n}.ttf',s); OUT=os.environ.get('FX_OUT',HERE+'/out/')
CREAM,RED,INK,SOFT,LINE,DUSK=(240,230,206),(150,46,38),(67,38,31),(104,74,58),(214,198,164),(84,97,106)
def slug(s): return ''.join(c for c in '_'.join(''.join(ch if ch.isalnum() else ' ' for ch in s.lower().replace('’','')).split()))
def secs(t): return sum(int(x.strip('*')) for x in t.split() if x.strip('*').isdigit())
def ext(f):
    a=f.img[...,3]>0
    if not a.any(): return 1,1,1,1
    y,x=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0)); return f.ax-x[0],x[-1]+1-f.ax,(f.H-f.ay)-y[0],y[-1]+1-(f.H-f.ay)   # left, right, up, down of the anchor
def clip_check(rows):
    for r in rows:
        for i,f in enumerate(r['frames']):
            a=f.img[...,3]>0
            if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any(): print('   touches the edge:',r['name'],i+1,f.W,f.H,'LRTB'[0]*int(a[:,0].any())+'R'*int(a[:,-1].any())+'T'*int(a[0].any())+'B'*int(a[-1].any()))
def make(key,title,sub,rows,anchor,k=2,note='',W=1960):
    clip_check(rows); d=OUT+key; os.makedirs(d+'/frames',exist_ok=True); [os.remove(d+'/frames/'+f) for f in os.listdir(d+'/frames')]
    E=np.array([ext(f) for r in rows for f in r['frames']]).max(0); L,Rr,U,D=[int(max(v,1))+2 for v in E]; w,h=L+Rr,U+D; n=max(len(r['frames']) for r in rows); G=Image.new('RGBA',(w*n,h*len(rows))); tot=0
    man=dict(name=title,cell=[w,h],anchor=[L,U],anchor_is=anchor,unit='times in 1/60 second',faces='right',rows=[])
    for j,r in enumerate(rows):
        fs=[]; r['cells']=[]
        for i,f in enumerate(r['frames']):
            c=np.zeros((h,w,4),'uint8'); ys,xs=np.nonzero(f.img[...,3]); c[ys-(f.H-f.ay)+U,xs-f.ax+L]=f.img[ys,xs]; r['cells'].append(c); G.paste(Image.fromarray(c),(i*w,j*h)); nm=f'{j+1:02d}_{slug(r["name"])}_{i+1}.png'; Image.fromarray(c).save(f'{d}/frames/{nm}'); fs.append(nm); tot+=1
        assert len(r['times'].split())==len(fs),(r['name'],r['times'],len(fs))
        man['rows'].append(dict(row=j,name=r['name'],times=r['times'],loop=bool(r.get('loop')),layer=r.get('layer','front'),blend='add' if 'add' in r.get('layer','') else 'normal',use=r.get('note',''),frames=fs,**({'with':r['with_']} if r.get('with_') else {})))
    G.save(f'{d}/grid.png',optimize=True); json.dump(man,open(f'{d}/grid.json','w'),indent=1,ensure_ascii=False)
    # sheet for people: rows flow, on dusk panels because pale light cannot be judged on cream
    im=Image.new('RGB',(W,16000),CREAM); dr=ImageDraw.Draw(im); dr.text((40,20),title,font=F_('sc800',54),fill=RED); y=86
    def wrap(t,f,mw):
        o=['']
        for x in t.split():
            if o[-1] and dr.textlength(o[-1]+' '+x,font=f)>mw: o.append(x)
            else: o[-1]=(o[-1]+' '+x).strip()
        return [x for x in o if x]
    for l in wrap(sub.replace('#',str(tot)),F_('a500',24),W-90): dr.text((42,y),l,font=F_('a500',24),fill=SOFT); y+=30
    y+=16; x=40; line=[]
    def flush():
        nonlocal y,x,line
        if not line: return
        ph=max(b[3] for b in line); th=max(b[4] for b in line)
        for bx,r,pw,h1,_,fl,(u,dn),lab in line:
            dr.rounded_rectangle((bx,y,bx+pw,y+ph),8,fill=DUSK); top=y+ph-h1
            for li,ln in enumerate(fl):
                gy=top+(li+1)*((u+dn)*k+8)-dn*k; px=bx+10
                if r.get('ground','ground' in anchor[:14]): dr.line((bx+8,gy,bx+pw-8,gy),fill=(104,117,125),width=2)
                for i,l,rr in ln:
                    q=Image.fromarray(r['cells'][i][U-u:U+dn,L-l:L+rr]); q=q.resize((q.width*k,q.height*k),0); py=gy-u*k
                    if 'add' in r.get('layer',''): base=np.asarray(im.crop((px,py,px+q.width,py+q.height))).astype(int); A_=np.asarray(q).astype(int); v=np.clip(base+A_[...,:3]*(A_[...,3:]>0)*6//10,0,255).astype('uint8'); im.paste(Image.fromarray(v),(px,py))
                    else: im.paste(q,(px,py),q)
                    px+=(l+rr)*k+14
            dr.text((bx,y+ph+4),r['name'],font=F_('sc800',28),fill=INK); yy=y+ph+38
            dr.text((bx,yy),'  ·  '.join(r['times'].replace('*','').split())+('   round and round' if r.get('loop') else ''),font=F_('a500',20),fill=SOFT); yy+=25
            for t in lab: dr.text((bx,yy),t,font=F_('a500',20),fill=(126,92,70)); yy+=24
        y+=ph+th+22; x=40; line=[]
    for r in rows:
        e=[ext(f) for f in r['frames']]; u,dn=[int(max(max(q[i] for q in e),1))+2 for i in(2,3)]; fl=[[]]; ww=0; pw=0
        for i,q in enumerate(e):
            l,rr=int(max(q[0],3))+1,int(max(q[1],3))+1; z=(l+rr)*k+14
            if l+rr>L+Rr: l,rr=L,Rr
            if ww+z>W-100: fl.append([]); ww=0
            fl[-1].append((i,l,rr)); ww+=z; pw=max(pw,ww)
        pw+=8; bw=max(pw,int(dr.textlength(r['name'],font=F_('sc800',28)))+10,330 if r.get('note') else 0); lab=wrap(r.get('note',''),F_('a500',20),max(pw,330))
        if x+bw>W-30: flush()
        line.append((x,r,pw,((u+dn)*k+8)*len(fl)+4,70+24*len(lab),fl,(u,dn),lab)); x+=bw+26
    flush(); im.crop((0,0,W,y+10)).save(f'{d}/sheet_{slug(title)}.png',optimize=True); print(key,tot,'drawings, cell',w,h,'sheet',W,y+10); return tot
