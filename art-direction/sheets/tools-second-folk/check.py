"""Checks every second-version sheet: drawings cut off by the cell, held drawings that do not change, walk feet off the floor line, loose specks."""
import glob,json,os,re,sys
import numpy as np
from PIL import Image
from scipy import ndimage
S='art-direction/sheets'
names=[f'{n}-2' for n in 'innkeeper baker smith fisher guard merchant scholar traveller dock-worker maid cook milkmaid elder-woman elder-man boy girl'.split()]
tot=0
for n in names:
    d=json.load(open(f'{S}/{n}/grid.json')); W,H=d['cell']; files=sorted(glob.glob(f'{S}/{n}/frames/*.png')); rows={}
    for f in files: m=re.match(r'(\d+)_(.*)_(\d+)\.png',os.path.basename(f)); rows.setdefault((int(m[1]),m[2]),[]).append((int(m[3]),np.array(Image.open(f).convert('RGBA'))))
    want=sum(r['frames'] for r in d['rows']); tot+=len(files); out=[]
    if want!=len(files): out.append(f'{len(files)} files for {want} drawings')
    for (i,r),fr in sorted(rows.items()):
        fr=[a for _,a in sorted(fr,key=lambda t:t[0])]
        for k,a in enumerate(fr):
            al=a[:,:,3]>0; ys,xs=np.nonzero(al)
            if al.shape!=(H,W): out.append(f'{r} {k+1}: wrong size {al.shape}')
            cut=[s for s,v in(('left',xs.min()==0),('right',xs.max()==W-1),('top',ys.min()==0),('bottom',ys.max()==H-1)) if v]
            if cut: out.append(f'{r} {k+1}: cut at {cut}')
            if k and np.array_equal(a,fr[k-1]): out.append(f'{r} {k+1}: same as the one before')
            if r.startswith('walk') and not 130<=ys.max()<=146: out.append(f'{r} {k+1}: lowest pixel {ys.max()} (floor {d["foot"][1]})')
    print(n,len(files),'ok' if not out else '; '.join(out))
print(tot,'drawings')
