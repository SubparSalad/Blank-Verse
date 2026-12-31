"""Evariste's footwork. Every row of all three styles with the feet pinned: in each change of drawing at least one planted foot stays exactly where it was, so he never skates.
The poses come from eva_acts.py and eva_styles.py; this file only moves feet (and, for steps forward, the whole figure). Use these rows, not the raw ones, to make sheets.
python3 eva_steps.py 1|2|3 make"""
import math,copy,numpy as np
import eva_acts as a, eva_styles as m
from figs import A,solve
from eva import B
def spot(p,k,heel=False):
    """where a foot touches the ground: under the ball, or under the heel"""
    j=solve(p,B); s=1 if k=='R' else -1; t=j.toe[s]; h=math.radians(j.q['p'+k]); an=j.an[s]; c,s_=math.cos(h),math.sin(h); x,y=(0,-5.2) if heel else (5.0,-5.2)
    d=A(t[0],0,t[2]); d=d/np.linalg.norm(d); return an+d*(x*c-y*s_)+A(0,x*s_+y*c,0)
def put(p,k,at,heel=False):
    """move one foot so that it touches the ground at this spot"""
    q=dict(p)
    for _ in range(3): d=at-spot(q,k,heel); f=q['f'+k]; q['f'+k]=(f[0]+d[0],f[1],f[2]+d[2])
    return q
def go(p,dx,**k):
    """the whole figure a step along the Battle Line"""
    q=dict(p); f=lambda v:(v[0]+dx,*v[1:])
    for n in('pel','fR','fL','hR','hL'):
        if q.get(n) is not None: q[n]=f(q[n])
    w=q.get('wpn')
    if w is not None and not isinstance(w[0],str): q['wpn']=(f(tuple(w[0])),*w[1:])
    q.update(k); return q
def pins(F,rd,*spec):
    """one word for each drawing: R or L keeps that foot where the drawing before had it, r or l keeps it where Ready has it"""
    F=list(F); assert len(F)==len(spec),(len(F),spec)
    for i,w in enumerate(spec):
        for c in w.replace('-',''):
            k=c.upper(); ref=rd if c.islower() else F[i-1]; heel=F[i].get('p'+k,0)>4 or ref.get('p'+k,0)>4; F[i]=put(F[i],k,spot(ref,k,heel),heel)
    return F
def even(F,v):
    """a run: every planted foot travels back by the same amount, v, from drawing to drawing"""
    F=list(F); n=len(F)//2
    for k,o in(('R',0),('L',n)):
        g=[(o+i)%len(F) for i in range(4)]
        for u,w,heel in((g[0],g[1],True),(g[1],g[2],False),(g[2],g[3],False)): F[w]=put(F[w],k,spot(F[u],k,heel)-A(v,0,0),heel)
    return F
def redo(rows,rd,S,runs):
    out=[]
    for n,F,t in rows:
        key=n.split(',')[0]
        if key=='Run': F=even(F,runs)
        elif key in S: F=pins(S[key][0](F) if callable(S[key][0]) else F,rd,*[s for s in S[key] if not callable(s)])
        out.append((n,F,t))
    return out
R1,R2,R3=a.ready(0),m.r2(0),m.r3(0)
BATTLE=redo(a.BATTLE,R1,{'Entrance':('r','rl','rl','rl'),'Jump and land':('rl','-','-','-','rl'),'Attack 1':('rl','R','R','RL','RL'),'Attack 2':('rl','r','-','r','RL'),'Attack 3':('rl','-','l','L','rl'),
 'Flourish':('rl',)*5,'Bend Your Knees':('rl','R','RL','RL','RL','L','-','-','rL'),'Down Tools':('rl',)*3,'Turn':('rl',)*3,'Line Break':('r','-','rl'),'Guard':('l','RL'),'Hit':('l','rl'),'Getting up':('-','rL','rl'),'Victory':('-','R','R','R','R')},13)
STYLE2=redo(m.STYLE2,R2,{'Entrance':('-','r','r','rl'),'Waiting':('rl',)*4,'Attack 1':('l','R','RL','Rl','rl'),'Attack 2':('l','l','l','l','rl'),'Attack 3':('r','R','RL','RL','rl'),
 'First Stone':('rl','r','RL','RL','R','rl'),'Guard':('l','RL'),'Victory':('-','RL','RL','RL')},14)
waltz=lambda F:[go(p,spot(F[2],'R')[0]-spot(p,'R')[0]) for p in F[:2]]+F[2:]   # he turns on his right foot and comes in from the left
STYLE3=redo(m.STYLE3,R3,{'Entrance':(waltz,'-','-','-','rl'),'Waiting':('r','RL','RL','RL'),'Attack 1':('l','R','R','Rl','rl'),'Attack 2':('r','Rl','RL','RL','rl'),'Attack 3':('l','-','-','L','Lr','rl'),
 'Keystone':('r','-','-','RL','Rl','L','rl'),'Guard':('l','RL'),'Victory':('-','RL','R','RL')},17)
# the town walk: the same rule, along the way he faces
WALK=8.4; a.Z_[:4]=[11.5,11.5+1.6-WALK,11.5+1.6-2*WALK,11.5+1.6-3*WALK+5-2.2]
TOWN=[(n,{'Walk down':lambda:a.walk(90),'Walk, half turned':lambda:a.walk(42),'Walk side':lambda:a.walk(4),'Walk, half away':lambda:a.walk(-45),'Walk up':lambda:a.walk(-90),
 'No hammer, walk down':lambda:a.bwalk(90),'No hammer, walk side':lambda:a.bwalk(4),'No hammer, walk up':lambda:a.bwalk(-90)}.get(n,lambda:F)(),t) for n,F,t in a.TOWN]
ROWS={1:BATTLE+TOWN,2:STYLE2,3:STYLE3}
if __name__=='__main__':
    import sys,out
    from eva import shot
    k=int(sys.argv[1]); n=len(BATTLE); G=[('Evariste, in battle',range(n)),('Evariste, in town',range(n,n+len(TOWN)))] if k==1 else [('Evariste, style %d'%k,range(len(ROWS[k])))]
    out.make(shot,ROWS[k],'scratch/w/s3/out/'+('evariste' if k==1 else f'eva_{k}'),G,(36,99,154))
