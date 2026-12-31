#!/usr/bin/env python3
"""Paint the overworld: heights, regions, roads, walkable cells -> game/data/world.json"""
import numpy as np, json
W,H=160,112
rng=np.random.default_rng(7)
def noise(s,seed):
    r=np.random.default_rng(seed);g=r.random((H//s+3,W//s+3));y,x=np.mgrid[0:H,0:W]/s;yi,xi=y.astype(int),x.astype(int);f=lambda t:t*t*(3-2*t);v,u=f(y-yi),f(x-xi)
    return (g[yi,xi]*(1-u)+g[yi,xi+1]*u)*(1-v)+(g[yi+1,xi]*(1-u)+g[yi+1,xi+1]*u)*v
Y,X=np.mgrid[0:H,0:W].astype(float)
n=noise(14,1)*.6+noise(6,2)*.28+noise(3,3)*.12
def blob(cx,cy,rx,ry): return 1-np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2)
land=np.maximum.reduce([blob(28,60,26,22),blob(66,54,34,34),blob(104,48,36,40),blob(112,84,26,20),blob(98,16,26,14),blob(56,84,18,14)])+(n-.5)*.42
sea=land<0.02
h=np.clip(land*3,0,1.2)*.9+(n-.45)*2.6
lake=blob(76,24,13,9)+(n-.5)*.3>0; isle=blob(82,21,2.6,2)>0
reg=np.full((H,W),'h',dtype='<U1')           # hills
reg[X+ (n-.5)*20<24]='w'                      # west beach country
reg[(X+(n-.5)*16>52)]='k'
reg[(X+(n-.5)*8>95)&(Y<66)]='s'
reg[(Y+(n-.5)*8<20)&(X>84)]='n'
reg[blob(112,86,20,14)+(n-.5)*.3>0]='a'
reg[(X>95)&(Y>=66)&(reg!='a')]='s'
rd=lambda pts:pts
roads=[[(14,58),(22,56),(28,60),(35,60)],[(35,60),(42,56),(50,56),(60,58),(72,55)],[(72,55),(74,46),(70,38),(74,34)],[(72,55),(84,58),(94,58),(104,56),(116,52),(127,50)],[(104,56),(102,44),(108,36)],[(108,36),(104,26),(100,14)],[(104,56),(106,66),(104,74),(110,82)],[(35,60),(44,72),(54,84)],[(94,58),(100,66),(104,74)]]
road=np.zeros((H,W));
def seg(a,b):
    d=np.hypot(b[0]-a[0],b[1]-a[1]);t=np.clip(((X-a[0])*(b[0]-a[0])+(Y-a[1])*(b[1]-a[1]))/d**2,0,1);return np.hypot(X-(a[0]+t*(b[0]-a[0])),Y-(a[1]+t*(b[1]-a[1])))
rdist=np.full((H,W),99.)
wob=(noise(5,9)-.5)*2.4
for r in roads:
    for a,b in zip(r,r[1:]): rdist=np.minimum(rdist,seg(a,b)+0*wob)
road=rdist<.75
# mountains: a ridge between Karstholm and the east, and the high north
ridge=np.maximum(1-np.abs(X-(93+4*np.sin(Y*.17)))/3.6,0)*((Y>28)&(Y<92))
north=np.maximum(1-np.abs(Y-(26+3*np.sin(X*.2)))/3.4,0)*((X>88)&(X<126))
west=np.maximum(1-np.abs(X-(50+3*np.sin(Y*.2)))/3.2,0)*((Y>28)&(Y<82))
amb=np.maximum(1-np.abs(Y-(76+2*np.sin(X*.2)))/2.6,0)*((X>95)&(X<130))
m=np.maximum.reduce([ridge,north,west,amb])
h+=m*(5+noise(3,5)*3.5)
flat=np.clip(1-(rdist-1.2)/2.4,0,1);base=np.clip(land*2.2,.25,1.5)
h=h*(1-flat)+base*flat
wat=(sea|lake)&~isle&~(rdist<1.4)
h=np.where(wat,-.55,np.maximum(h,.22)); h[isle]=.7
places=[["strand","Sennet Strand",14,58,"strand","hut",""],["under","Underfoot",35,59,"underfoot","foot",""],["kessel","Tor Kessel",72,54,"kessel","castle",""],["vesp","Vesperine",74,33.5,"vesperine","town",""],["low","The Low Road",91,58,"lowroad","mine",""],["sol","Solanterre",127,50,"solanterre","white",""],["quiet","The Quiet House",108,35,"quiet","house",""],["ember","Emberspan",100,13,"emberspan","quay",""],["amber","The Amberwold",110,83,"amberwold","ring",""],["tarr","Tarriance",104.5,69,"tarriance","town",""],["bell","The First Bell",54,85,"firstbell","mine",""],["mill","Pennyfold Mill",62,55,"mill","hut",""],["school","Ambling School",67,49,"school","house",""],["bridge","Saddle Bridge",74,44,"bridge","quay",""],["milk","The Milkmaid’s Rest",43,55,"milkrest","tree",""]]
walk=~wat
gx=np.zeros((H,W));
for dy,dx in((0,1),(1,0),(0,-1),(-1,0)): gx=np.maximum(gx,np.abs(h-np.roll(h,(dy,dx),(0,1))))
walk&=(gx<1.25)&(m<.35)|(rdist<1.6)
walk[0]=walk[-1]=False;walk[:,0]=walk[:,-1]=False
blocks=[[49,56,2.4,"r_karst"],[96,57.6,2.6,"r_east"],[105.5,30,2.6,"r_ember"],[106,77,2.8,"r_amber"]]
tree=(noise(4,11)>.62)&walk&(rdist>2.2)&(rng.random((H,W))<.4)
for p in places: tree[np.hypot(X-p[2],Y-p[3])<4]=False
trees=[[int(x),int(y),reg[y,x]] for y,x in zip(*np.where(tree))]
json.dump(dict(w=W,h=H,hgt=[round(float(v),2) for v in h.ravel()],reg=[''.join(r) for r in reg],road=[''.join('1' if q else '0' for q in r) for r in road],walk=[''.join('1' if q else '0' for q in r) for r in walk],places=places,blocks=blocks,trees=trees),open('game/data/world.json','w'))
print(len(trees),'trees; now run worldart.py; reachable check')
from collections import deque
s=(58,14);seen={s};q=deque([s])
while q:
    y,x=q.popleft()
    for a,b in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
        if (a,b) not in seen and walk[a,b]: seen.add((a,b));q.append((a,b))
for p in places: print(p[1],(int(p[3]),int(p[2])) in seen)
