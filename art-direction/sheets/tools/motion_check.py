"""Play every row on paper and list what slides, jumps, floats or loses its weapon. python motion_check.py caz|sev|bri"""
import sys,importlib,re,json; import numpy as np; from PIL import Image; from human import D
who=sys.argv[1]; M=importlib.import_module(who+'_acts'); Y=importlib.import_module(who+'_styles'); O='scratch/w/s3/out/'
k=getattr(getattr(M,{'caz':'Caz','sev':'Severine','bri':'Briska'}[who]),'k',1)
g=lambda p,n:np.array(p.get(n,D[n]),float)*k
def lay(d,r,i,kind):
    import glob; f=sorted(glob.glob(f'{O}{d}/layers/{r+1:02d}_*_{i+1}_{kind}.png')); return np.array(Image.open(f[0]))[...,3]>0 if f else (lay2(d,r,i) if kind=='body' else None)
def lay2(d,r,i):
    import glob; return np.array(Image.open(sorted(glob.glob(f'{O}{d}/frames/{r+1:02d}_*_{i+1}.png'))[0]))[...,3]>0
from plant import steady; import caz as _c; _sp=getattr(M,{'caz':'Caz','sev':'Severine','bri':'Briska'}[who])()
for d,R in((who,M.BATTLE),(who+'_2',Y.STYLE2),(who+'_3',Y.STYLE3)):
    print('=====',d); by={}
    J=json.load(open(f'{O}{d}/grid.json')); fy=J['foot'][1]
    ready=[r for r in R if r[0].startswith('Ready')][0][1][0]
    if 'planted' in sys.argv: R=steady(R,ready,_sp)
    for r,row in enumerate(R):
        n,P,T=row[:3]; msg=[]; loop=n.startswith(('Ready','Waiting','Low','Dizzy','Fallen')); run=n.startswith('Run')
        W=[lay(d,r,i,'weapon') for i in range(len(P))]; B=[lay(d,r,i,'body') for i in range(len(P))]
        wc=[0 if w is None else int(w.sum()) for w in W]; low=[fy-int(np.where(b.any(1))[0].max()) for b in B]
        md=np.median(wc)
        for i,c in enumerate(wc):
            if c<.45*md and not P[i].get('smear'): msg.append(f'{i+1}: weapon small {c}/{int(md)}')
        if run:
            pl=[]
            for i,p in enumerate(P):
                a=[(f,g(p,f)) for f in('fR','fL')]; f,v=min(a,key=lambda t:t[1][1]); pl.append((f,v[0],v[1]))
            msg.append('run contact '+' '.join(f'{f[1]}{x:.0f}/{y:.0f}' for f,x,y in pl)+' low '+str(low))
            sp=[pl[i][1]-pl[(i+1)%len(P)][1] for i in range(len(P)) if pl[i][0]==pl[(i+1)%len(P)][0]]; msg.append('ground speed '+str([round(s,1) for s in sp]))
        else:
            seq=list(range(len(P)-1))+([len(P)-1] if loop and len(P)>1 else [])
            for i in seq:
                a,b=P[i],P[(i+1)%len(P)]
                for f in('fR','fL'):
                    u,v=g(a,f),g(b,f); dd=np.hypot(*(u-v)[[0,2]])
                    if u[1]<=7*k and v[1]<=7*k and .6<dd<(7 if not loop else 99): msg.append(f'{i+1}>{(i+1)%len(P)+1}: {f} slides {dd:.0f}')
                hj=np.linalg.norm(g(a,'pel')-g(b,'pel'))
            if any(l>3 or l<-7 for l in low) : msg.append('lowest px above ground '+str(low))
            if not loop and (n.startswith('Attack') or T.strip()[-1] in'568'):
                e=P[-1]
                if np.hypot(*(g(e,'fR')-g(ready,'fR'))[[0,2]])+np.hypot(*(g(e,'fL')-g(ready,'fL'))[[0,2]])>1.5: msg.append('ends off ready feet: '+str([tuple(int(c) for c in g(e,f)) for f in('fR','fL')])+' ready '+str([tuple(int(c) for c in g(ready,f)) for f in('fR','fL')]))
        if msg: print(f'{r+1:2d} {n} [{T}]'); [print('     ',m) for m in msg]
