"""python3 motion.py slug slug ...   looks for jumps between drawings that follow each other at real timing.
feet: how far the planted boots shift in a row where nobody walks. head: how far the head moves per game tick (1/60 s). short: drawings held under 4 ticks."""
import sys,json,numpy as np; from PIL import Image
WALK=('Walk','Runs','Comes running','Too much','Pushes','Sows','Not calm','Carries','Rolls','Backs','Hurries')
for s in sys.argv[1:]:
    d=f'scratch/w/out/sheets/{s}/'; j=json.load(open(d+'grid.json')); g=np.asarray(Image.open(d+'grid.png'))[...,3]>0
    for r in j['rows']:
        t=[60 if not x.isdigit() else int(x) for x in r['times'].split()]; n=r['frames']; F=[g[r['row']*152:r['row']*152+152,i*160:i*160+160] for i in range(n)]
        if any(x<4 for x in t): print(s,r['name'],'short',t)
        if n<2: continue
        loop=range(n) if n>2 else range(n-1)
        for i in loop:
            a,b=F[i],F[(i+1)%n]; q=lambda m:(np.nonzero(m[128:138].any(0))[0][[0,-1]] if m[128:138].any() else (0,0)); fa,fb=q(a),q(b); ta,tb=np.nonzero(a.any(1))[0][0],np.nonzero(b.any(1))[0][0]
            if not r['name'].startswith(WALK) and max(abs(fa[0]-fb[0]),abs(fa[1]-fb[1]))>3: print(f"{s}: {r['name']} {i+1}>{(i+1)%n+1} feet {fa[0]-fb[0]:+d} {fa[1]-fb[1]:+d}")
            if r['name'].startswith(('Walk','Stand')) and abs(int(ta)-int(tb))>6: print(f"{s}: {r['name']} {i+1}>{(i+1)%n+1} top {int(ta)-int(tb):+d}")
