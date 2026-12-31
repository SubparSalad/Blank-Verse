"""Do planted feet stay put between drawings? python3 slide.py std_acts"""
import sys,importlib,numpy as np,kit
M=importlib.import_module(sys.argv[1]); ready=next(r for r in M.BATTLE if r[0]=='Ready')[1][0]
SKIP=('Run','Dash','Knocked','Jump','Air','Fallen','Getting')
bad=[]; both=[]
for r in kit.steady(M.BATTLE,ready,M.B):
    if r[0].startswith(SKIP): continue
    for i,(a,b) in enumerate(zip(r[1],r[1][1:])):
        moved=[]
        for f in('fR','fL'):
            p,q=np.array(a.get(f),float),np.array(b.get(f),float); d=float(np.hypot(*(p-q)[[0,2]]))
            if p[1]<=7.6 and q[1]<=7.6 and d>.5: moved.append(d); (bad.append((r[0][:24],i+2,f,round(d,1))) if d<7 else None)
        if len(moved)==2: both.append((r[0][:24],i+2,[round(v) for v in moved]))
print('small slides:',bad); print('both grounded feet move at once:',both)
