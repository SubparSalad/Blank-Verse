"""Shared helpers for the coast, the sea and the pirate crew. Everything else comes from tools-foes, which is only read, never changed."""
import sys, os
H_=os.path.dirname(os.path.abspath(__file__))
for d in(H_+'/../foes',H_+'/../tools-foes'):
    if os.path.exists(d+'/kit.py'): sys.path.insert(0,d); break
from pal import *
import sheet
sheet.OUT=os.environ.get('FOE_OUT',H_+'/out/')
def pol(a,l,z=0): return A(math.cos(math.radians(a))*l,math.sin(math.radians(a))*l,z)
def basis(x,z):
    """frame with x along x and z as near z as it can be"""
    x=nrm(x); z=np.asarray(z,float); z=nrm(z-x*np.dot(x,z)); return np.array([x,np.cross(z,x),z]).T
def tube(n,P,r,m,k=.4,g=None):
    """tube through ready-made points; r is a list, or (first, last)"""
    r=r if len(r)==len(P) and len(P)>2 else [r[0]+(r[-1]-r[0])*i/(len(P)-1) for i in range(len(P))]; return n.chain(P,r,m,k,g)
def barn(n,c,out,s,m,hole=None):
    """one barnacle: a small open cone"""
    e=nrm(out); c=A(*c); n.cone(c,c+e*s*1.1,s,s*.55,m,.3); n.ell(c+e*s*1.45,s*.34,hole or DARK)
def flag(n,a,b,drop,m,m2=None,r=.35):
    """pennant hanging between a and b, tip at mid + drop"""
    a,b=A(*a),A(*b); t=(a+b)/2+A(*drop); g=n.grp(); n.tri(a,b,t,r,m,0,g)
    if m2: n.tri(a*.45+t*.55,b*.45+t*.55,t,r+.12,m2,0,g)
def go(*a,**k): return sheet.go(*a,**k)
def tight(ims,out='scratch/s.png',z=3,maxw=1500,bg=(150,160,150),base=True):
    """quick look: drawings cropped and packed in rows, ground lines level"""
    X=[]; 
    for i in ims:
        m=i[...,3]>0; x=np.flatnonzero(m.any(0)); y=np.flatnonzero(m.any(1)); X.append((i[:,max(0,x[0]-3):x[-1]+4],y[0],i.shape[0]-1-y[-1]))
    rows=[[]]; w=0
    for t in X:
        if w+t[0].shape[1]*z>maxw and rows[-1]: rows.append([]); w=0
        rows[-1].append(t); w+=t[0].shape[1]*z
    hs=[max(t[0].shape[0]-t[1]-min(u[2] for u in r) for t in r)+4 for r in rows]; W=Image.new('RGB',(maxw,sum(hs)*z),bg); Y=0
    for r,h in zip(rows,hs):
        lo=min(u[2] for u in r); x=0
        for t in r: c=t[0][max(0,t[0].shape[0]-lo-h):t[0].shape[0]-lo]; j=Image.fromarray(c.copy()); j=j.resize((j.width*z,j.height*z),0); W.paste(j,(x,(Y+h)*z-j.height),j); x+=j.width
        Y+=h
    W.save(out); return W.size
def strip(R,out='scratch/s.png',z=2,maxw=1560,names=True):
    """every drawing of every row in one picture, rows labelled, one shared ground line"""
    from PIL import ImageDraw
    F=[f for r in R for f in r[2]]; x0=min(np.flatnonzero((f[...,3]>0).any(0))[0] for f in F); x1=max(np.flatnonzero((f[...,3]>0).any(0))[-1] for f in F)+3; cw=(x1-x0)*z; S=[]; cur=[]; w=0
    for r in R:
        W_=cw*len(r[2])
        if cur and w+W_>maxw: S.append(cur); cur=[]; w=0
        cur.append(r); w+=W_
    S.append(cur); H=[]
    for s in S: G=[f for r in s for f in r[2]]; a=min(np.flatnonzero((f[...,3]>0).any(1))[0] for f in G); b=max(np.flatnonzero((f[...,3]>0).any(1))[-1] for f in G)+2; H.append((a,b))
    W=Image.new('RGB',(maxw,sum((b-a)*z+16 for a,b in H)),(150,160,150)); D=ImageDraw.Draw(W); y=0
    for s,(a,b) in zip(S,H):
        x=0
        for r in s:
            D.text((x+4,y+2),r[0],fill=(20,10,10))
            for f in r[2]: c=f[a:b,x0:x1].copy(order='C'); j=Image.fromarray(c); j=j.resize((j.width*z,j.height*z),0); W.paste(j,(x,y+14),j); x+=cw
            D.line((x-1,y,x-1,y+(b-a)*z+14),fill=(110,120,110))
        y+=(b-a)*z+16
    W.save(out); return W.size
def edges(R,foot):
    """no drawing may touch the edge of its cell or sink far under the ground line"""
    bad=[]
    for r in R:
        if len(r[2])!=len(r[3].split()): bad.append((r[0],'times'))
        for i,f in enumerate(r[2]):
            a=f[...,3]>0; y=np.flatnonzero(a.any(1)); x=np.flatnonzero(a.any(0)); h,w=a.shape
            if x[0]<1 or x[-1]>w-2 or y[0]<1 or y[-1]>h-2: bad.append((r[0],i+1,'edge',(int(x[0]),int(w-1-x[-1]),int(y[0]),int(h-1-y[-1]))))
    return bad or 'cells ok'
def run(key,title,sub,rows,C,how='',effects='',**kw):
    """x: quick look at every drawing. No argument: the finished sheet, shipped"""
    R=rows(); print(edges(R,C['foot'])); print(strip(R,f'scratch/{key}.png'))
    if 'x' not in sys.argv:
        sheet.go(key,title,sub,R,C,**kw)
        if how or effects: open(sheet.OUT+key+'/NOTE.md','a').write((f'- How it fights (a suggestion): {how}\n' if how else '')+(f'- Effects wanted, on their own layer, not drawn yet: {effects}\n' if effects else ''))
        sheet.ship(key)
SUB='New foe, fits any story. Free method. # drawings.'
