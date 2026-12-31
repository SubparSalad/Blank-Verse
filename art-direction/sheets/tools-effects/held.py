"""Stopped time, in amber and nothing else. Anchor: the floor under the one it happens to (a blow held in amber: the blow itself)."""
from paper import *
from shock import zig
CY=46; RX,RY=31,52
def diamond(f,x,y,r,tilt=0,edge='ink',sq=.6):
    t=math.radians(tilt); c,s=math.cos(t),math.sin(t); R=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    P=[R(0,r*1.35),R(r*sq,0),R(0,-r*1.35),R(-r*sq,0)]
    f.poly(P,lambda X,Y:np.where((X-x)*(-c)+(Y-y)*(c)>0,.82,.45),'amber',edge=edge,th=.45)
def ring_arcs(f,segs,w=1.6,rx_=RX,ry_=RY,cy=CY,lv=.55):
    for a0,a1 in segs:
        P=arcp((0,cy),rx_,ry_,a0,a1,n=max(8,int(abs(a1-a0)/3))); f.lines([(P,w*np.sin(np.linspace(.12,.88,len(P))*math.pi)**.5+.1)],'amber',lev=lambda v,t:v*.6+lv,edge='8c3a08',th=.4)
def brackets(f,s=1.,w=1.9):
    for sx in(-1,1):
        for sy_ in(-1,1):
            x,y=sx*(RX+3)*s,CY+sy_*(RY-3)*s
            f.lines([(np.array([(x-sx*13,y),(x,y),(x,y-sy_*13)]),w)],'amber',lev=lambda v,t:v*.7+.45,edge='8c3a08',th=.4)
MOTES=[(-30,70,3.2,8),(27,86,2.4,-14),(33,42,3.6,12),(-35,28,2.2,-6),(22,12,2.8,18),(-18,92,2.0,4),(9,100,2.6,-8),(-26,9,3.0,14),(38,66,1.9,2),(-40,52,2.6,-16)]
def motes(f,drop=None):
    for x,y,r,t in MOTES: diamond(f,x,y,r,t)
def star4(f,x,y,r): f.star((x,y),[(90*i,r*(1 if i%2 else .75),max(r*.22,.8)) for i in range(4)],max(r*.3,1.1),'amber',lev=lambda v,t:v*1.6+.5,edge='8c3a08')
def shard(f,a,l,w,r0,cy=CY):
    c=np.array([0,cy]); p=c+pol(r0,a)*[RX/40,RY/50]; q_=c+pol(r0+l,a)*[RX/40,RY/50]; f.spike(q_,p,w,'amber',lev=lambda v,t:v*1.2+.4,edge='8c3a08')
def rows():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    def cell_(): return Fx(132,138,66,16)
    F=[]
    for k in range(7):
        f=cell_()
        if k<3:
            d=[1.55,1.28,1.06][k]; l=[13,11,8][k]
            for i in range(12):
                a=30*i+[0,7,13][k]; p=pol(1,a); c=np.array([0,CY]); A0=c+p*[RX*d,RY*min(d,1.10)]; A1=c+p*[RX*d-l,RY*min(d,1.10)-l]; f.spike(A0,A1,[1.5,1.9,2.2][k],'amber',lev=lambda v,t:v*1.1+.35,edge='8c3a08')
        elif k==3: ring_arcs(f,[(i*30+4,i*30+26) for i in range(12)],w=2.4,lv=.75); 
        elif k==4: ring_arcs(f,[(i*60+8,i*60+52) for i in range(6)],w=2.6,lv=.75); brackets(f,1.08,2.4)
        elif k==5: ring_arcs(f,[(i*60+12,i*60+48) for i in range(6)],w=1.8); brackets(f); [diamond(f,x,y,r*.7,t) for x,y,r,t in MOTES[::2]]
        else: ring_arcs(f,[(i*60+14,i*60+46) for i in range(6)],w=1.4,lv=.4); brackets(f,1.,1.6); motes(f)
        F.append(f)
    add('Time stops on someone','3 3 3 4 4 5 6',F,'Twelve strokes close in and lock. Then play the held row. Freeze the foe on its drawing')
    F=[]
    for k in range(6):
        f=cell_(); ring_arcs(f,[(i*60+14,i*60+46) for i in range(6)],w=1.4,lv=.4); brackets(f,1.,1.6); motes(f)
        x,y,r,_=MOTES[[0,2,4,6,8,9][k]]; star4(f,x,y,7)
        F.append(f)
    add('Held in time','10 10 10 10 10 10',F,'Nothing moves but the one glint. Draw over the frozen figure',loop=True)
    F=[]
    q=rng(3); spikes=[(a+q.uniform(-8,8),q.uniform(.75,1.15)) for a in range(0,360,36)]
    for k in range(4):
        f=Fx(100,100)
        f.star((0,0),[(a,30*v,3.6) for a,v in spikes],9,'amber',lev=lambda v,t:v*.9+.3,edge='8c3a08')
        f.star((0,0),[(a+18,15*v,2.4) for a,v in spikes[::2]],4,'amber',lev=lambda v,t:v*1.6+.55)
        for a,v in spikes[1::3]: diamond(f,*pol(38*v,a+9),2.6,a-90)
        a,v=spikes[[1,4,6,9][k]]; star4(f,*pol(27*v,a),7); F.append(f)
    add('A blow held in amber','12 12 12 12',F,'The hit stays in the air until time lets go. Anchor at the hit',loop=True)
    F=[]
    q=rng(9); V=[(q.uniform(-1,1),q.uniform(0,1),q.uniform(1.4,3.6),q.uniform(0,360)) for _ in range(22)]
    for k in range(6):
        f=cell_()
        if k==0: ring_arcs(f,[(i*60+8,i*60+52) for i in range(6)],w=2.6,lv=.8); brackets(f,1.08,2.4); motes(f)
        else:
            for i,(u,v,r,ph) in enumerate(V):
                a=360*i/len(V); p=np.array([0,CY])+pol(1,a)*[RX+4,RY-4]; t=k/5; p=p+pol(1,a)*np.array([14,9])*t*(.6+v); y=p[1]-44*t*t*(.5+v)
                if y<3: y=3+ (i%3)
                if k==5 and i%2: continue
                diamond(f,p[0],y,r*[1,1.25,1.1,.95,.8,.65][k],ph+k*47*(1 if u>0 else -1))
        F.append(f)
    add('Time lets go','2 3 3 4 4 5',F,'The lock breaks and the pieces fall')
    F=[]
    for k in range(4):
        f=cell_(); q=rng(60+k)
        ring_arcs(f,[(i*60+14+q.uniform(-8,8),i*60+38+q.uniform(-6,10)) for i in range(6) if (i+k)%3],w=1.3,lv=.35)
        for i in range(3):
            a=q.uniform(0,360); p=np.array([0,CY])+pol(1,a)*[RX,RY]*np.array([1,1]); e=np.array([0,CY])+pol(1,a+q.uniform(-25,25))*[RX*.45,RY*.55]
            f.lines([(zig(p,e,4,4.5,k*7+i),np.linspace(1.6,.3,5))],'amber',lev=lambda v,t:v*1.3+.45,edge='8c3a08')
        motes(f) if k%2==0 else [diamond(f,x,y,r,t) for x,y,r,t in MOTES[1::2]]
        F.append(f)
    add('Wearing off','6 6 6 6',F,'Warning that time is about to move again. Cracks jump about',loop=True)
    F=[]
    for k in range(5):
        f=cell_(); q=rng(80+k); n=[5,9,9,6,3][k]
        for i in range(n):
            x=q.uniform(-24,24)+[-10,-3,6,12,16][k]; y=q.uniform(4,60); l=q.uniform(20,44)*[.6,1,1,.8,.5][k]
            f.lines([spk((x,y),(x+q.uniform(-1,1),y+l),[1.6,2.2,1.8,1.3,.9][k],peak=.5)],'amber',lev=lambda v,t:v*1.2+.3,edge='8c3a08')
        for i in range([2,4,5,3,2][k]): diamond(f,q.uniform(-30,30),q.uniform(10,84),q.uniform(1.4,2.6),q.uniform(-20,20))
        F.append(f)
    add('A blink, time skips','2 2 3 3 4',F,'Play over a figure as it jumps to a new place. Anchor where it lands')
    F=[]
    for k in range(7):
        f=cell_(); q=rng(33)
        if k<5:
            d=[33,28,20,11,5][k]
            for i in range(14):
                a=360*i/14+q.uniform(-9,9); p=np.array([0,CY])+pol(1,a)*[d*.9,d*1.3]; e=np.array([0,CY])+pol(1,a)*[d*.9+[9,13,14,12,8][k],(d*1.3+[9,13,14,12,8][k])]
                f.spike(e,p,[2.0,2.2,2.2,1.9,1.5][k],'amber',lev=lambda v,t:v*1.2+.35,edge='8c3a08')
                if i%2==0 and k<3: diamond(f,*(np.array([0,CY])+pol(1,a+13)*[d*1.05,d*1.7]),2.4,a-90)
        if k>=2 and k<6: star4(f,0,CY,[0,0,6,10,18,7][k])
        if k==6:
            for i in range(5): a=72*i+20; diamond(f,*(np.array([0,CY])+pol(19,a)),1.6,a)
        F.append(f)
    add('Gone','3 3 3 3 4 5 8',F,'A foe struck out of time folds into one point. Remove the figure on the fifth drawing')
    return R
if __name__=='__main__':
    import book; book.make('stopped-time','Stopped time','# drawings, all in amber. Amber is used for this and for nothing else, so it is read at once.',rows(),'the floor under the one it happens to (A blow held in amber: the blow)')
