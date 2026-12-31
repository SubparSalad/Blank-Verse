"""Feet that stay where they are planted. A drawing-by-drawing pose list drifts a few pixels, which looks like skating when it plays.
plant(rows, ready, k): where a foot is on the ground in neighbouring drawings and moves less than 7 pixels, all of them get one spot.
Rows that start or end in Ready use Ready's own feet. A foot that really steps (7 pixels or more, or in the air) is left alone.
even(run): the runner's planted foot travels back at one speed. Returns the list; speed(run) gives pixels per drawing for the engine."""
import numpy as np, math
from human import D
SKIP=('Run','Dash','Knocked','Jump','Air','Fallen','Getting')
def _on(p,f,top=7.6): return p.get(f,D[f])[1]<=top
def plant(rows,ready=None,top=7.6,near=7.,sp=None):
    out=[]
    for row in rows:
        n,P=row[0],row[1]
        if n.startswith(SKIP) or len(P)<2: out.append(row); continue
        T=[int(''.join(c for c in t if c.isdigit()) or 60) for t in row[2].split()]; T+= [10]*(len(P)-len(T)); Q=[dict(p) for p in P]; tied=ready is not None and n.startswith(('Attack','Guard','Hold','Use','Let','Hit')); tend=tied or (ready is not None and n.startswith(('Entrance','Not Here')))
        for f,pt in(('fR','pR'),('fL','pL')):
            seq=[(ready,None,1e6)]*bool(tied)+[(p,i,T[i]) for i,p in enumerate(P)]+[(ready,None,1e6)]*bool(tend and row[2].strip()[-1]!='*'); i=0
            while i<len(seq):
                if not _on(seq[i][0],f,top): i+=1; continue
                j=i+1; best=seq[i]
                while j<len(seq) and _on(seq[j][0],f,top):
                    a=np.array(seq[j][0].get(f,D[f]),float); lim=[np.array(s[0].get(f,D[f]),float) for s in seq[i:j]]
                    if max(np.hypot(*(a-b)[[0,2]]) for b in lim)>=near or abs(seq[j][0].get(pt,0)-seq[j-1][0].get(pt,0))>18: break
                    if seq[j][2]>best[2]: best=seq[j]
                    j+=1
                # longest held drawing first; a spot that would overstretch a leg in any drawing is passed over
                for c in sorted(seq[i:j],key=lambda s:-s[2]):
                    v=tuple(c[0].get(f,D[f]))
                    if sp is None or all(s[1] is None or far(dict(Q[s[1]],**{f:v}),sp,f)<=max(.5,far(Q[s[1]],sp,f)+.4) for s in seq[i:j]): break
                else: v=None
                for s in seq[i:j]:
                    if s[1] is not None and j-i>1 and v: Q[s[1]][f]=v
                i=j
        out.append((n,Q)+tuple(row[2:]))
    return out
def speed(run):
    a=min(('fR','fL'),key=lambda f:run[0].get(f,D[f])[1]); return (run[0][a][0]-run[2][a][0])/2
def even(run):
    Q=[dict(p) for p in run]
    for s in(0,3):
        a=min(('fR','fL'),key=lambda f:run[s][f][1]); x0,x2=run[s][a][0],run[s+2][a][0]; m=run[s+1][a]; Q[s+1][a]=((x0+x2)/2,m[1],m[2])
    return Q
def far(p,sp,f): return reach(p,hipw=sp.hipw,thigh=sp.thigh,shin=sp.shin)[f=='fL']
def steady(rows,ready=None,sp=None): return [((r[0],even(r[1]))+tuple(r[2:]) if r[0].startswith('Run') and len(r[1])==6 else r) for r in plant(rows,ready,sp=sp)]
def reach(p,k=1.,thigh=18.2,shin=17.2,hipw=4.6):
    """how far each leg target lies past the leg's length"""
    from human import ry; q=dict(D); q.update(p); R=ry(-(q['yaw']+q['pyaw'])); o=[]
    for s,f in((1,'fR'),(-1,'fL')): h=np.array(q['pel'],float)+R@np.array((0,0,hipw*s)); o.append(np.linalg.norm(h-np.array(q[f],float))-(thigh+shin))
    return o
if __name__=='__main__':
    import importlib
    for w,c in(('caz','Caz'),('sev','Severine'),('bri','Briska')):
        M=importlib.import_module(w+'_acts'); Y=importlib.import_module(w+'_styles'); sp=getattr(M,c)()
        for lab,R in((w,M.BATTLE),(w+'2',Y.STYLE2),(w+'3',Y.STYLE3)):
            rd=[r for r in R if r[0].startswith('Ready')][0][1][0]; N=steady(R,rd,sp); mv=0; bad=[]
            for a,b in zip(R,N):
                for i,(p,q) in enumerate(zip(a[1],b[1])):
                    d=max(np.hypot(p.get(f,D[f])[0]-q.get(f,D[f])[0],p.get(f,D[f])[2]-q.get(f,D[f])[2]) for f in('fR','fL')); mv+=d>.3
                    r0,r1=reach(p,hipw=sp.hipw,thigh=sp.thigh,shin=sp.shin),reach(q,hipw=sp.hipw,thigh=sp.thigh,shin=sp.shin)
                    if max(r1)>max(.5,max(r0)+.8): bad.append((a[0][:22],i+1,[round(float(v),1) for v in r1]))
            print(lab,'feet moved in',mv,'drawings; run speed',[round(speed(r[1]),1) for r in N if r[0].startswith('Run')],'overreach',bad)
