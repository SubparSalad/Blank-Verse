"""Spells. Casting marks are cut into the air the way an engraving tool cuts: straight strokes, chips flying. Then the spell itself."""
import sys
from status import *
from shock import bolt
RAMP['slate']=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in('232b36','36424f','4e5c69','6d7c87','95a3aa')],np.uint8)
DK=Mat(R_['stone'],bias=-.13,gain=1.0)
EL={'fire':('fire','6a1612'),'frost':('frost','34549c'),'storm':('storm','17505c'),'stone':('stone','1a1824'),'wind':('silver','34364a'),
    'water':('water','1e4a7c'),'light':('lamp','2a645e'),'dusk':('soot','c8b89a'),'mending':('heal','2c7050')}
def poly_(*p): return np.array(p,float)
GLYPH={
 'fire':[poly_((-4,-20),(-18,-10),(-16,4),(-8,-2),(-6,12),(4,23),(6,8),(14,14),(19,-4),(12,-18),(-4,-20)),poly_((-5,-12),(0,2),(7,-9),(2,-15),(-5,-12))],
 'frost':[poly_((0,-22),(0,22)),poly_((-19,-11),(19,11)),poly_((-19,11),(19,-11)),poly_((-6,19),(0,13),(6,19)),poly_((-6,-19),(0,-13),(6,-19))],
 'storm':[poly_((0,23),(19,0),(0,-23),(-19,0),(0,23)),poly_((5,14),(-6,2),(5,-1),(-5,-15))],
 'stone':[poly_((0,23),(20,11),(20,-12),(0,-23),(-20,-12),(-20,11),(0,23)),poly_((-20,11),(0,0),(20,11)),poly_((0,0),(0,-23))],
 'wind':[poly_((-22,12),(8,12),(16,18),(11,22)),poly_((-18,0),(16,0),(22,-6),(17,-10)),poly_((-22,-12),(2,-12),(9,-18),(4,-22))],
 'water':[poly_((-22,12),(-11,20),(0,12),(11,20),(22,12)),poly_((-22,-2),(-11,6),(0,-2),(11,6),(22,-2)),poly_((-22,-16),(-11,-8),(0,-16),(11,-8),(22,-16))],
 'light':[poly_((-23,-10),(23,-10)),poly_((-13,-10),(-10,-1),(0,4),(10,-1),(13,-10)),poly_((0,11),(0,23)),poly_((-11,8),(-19,18)),poly_((11,8),(19,18)),poly_((-14,-19),(14,-19))],
 'dusk':[poly_((-20,14),(20,14),(0,-22),(-20,14)),poly_((-7,7),(7,7),(7,-3),(-2,-3),(-2,2),(2,2))],
 'mending':[poly_((0,-23),(0,14)),poly_((0,-7),(-10,-7),(-18,0),(-21,12),(-10,10),(-3,3),(0,-7)),poly_((0,4),(3,15),(11,22),(22,22),(19,11),(10,5),(0,4))]}
def cut(strokes,frac):
    """the first part of the mark, and where the tool is"""
    segs=[]; total=sum(np.linalg.norm(np.diff(p,axis=0),axis=1).sum() for p in strokes); left=total*frac; tip=strokes[0][0]
    for p in strokes:
        q=[p[0]]
        for a,b in zip(p[:-1],p[1:]):
            d=np.linalg.norm(b-a)
            if left<=0: break
            t=min(1,left/d); q.append(a+(b-a)*t); left-=d; tip=q[-1]
        if len(q)>1: segs.append(np.array(q))
    return segs,tip
def strokes_(f,segs,w,ramp,edge,lv):
    f.lines([(s[i:i+2],w) for s in segs for i in range(len(s)-1)],ramp,lev=lambda v,t:v*.7+lv,edge=edge,th=.4)
def blaze(f,x,y,w,h,ph):
    """a ragged standing flame with three hot layers"""
    u=np.linspace(0,1,34)
    def side(s,W,H,p):
        r=W*np.sin(math.pi*np.clip(u*.82+.09,0,1))**.5*(1-u)**.55*1.5*(1+.34*np.sin(u*17+p+s*1.7)*u**.3)
        return list(zip(x+np.sin(u*6.2+p)*W*.36*u+s*r,y+H*u))
    def shape(W,H,p): return [(x,y-W*.4)]+side(-1,W,H,p)+side(1,W,H,p)[::-1]
    f.poly(shape(w,h,ph),lambda X,Y:np.clip(.45-.35*(Y-y)/h,0,.99),'fire',edge='6a1612',th=.45)
    f.poly(shape(w*.62,h*.68,ph+2.1),lambda X,Y:np.clip(.74-.2*(Y-y)/h,0,.99),'fire',th=.45)
    f.poly(shape(w*.3,h*.4,ph+4.0),.96,'fire',th=.45)
def casting():
    R=[]
    for name,(ramp,edge) in EL.items():
        F=[]; G=GLYPH[name]
        for k in range(7):
            f=Fx(84,84); q=rng(k*7+len(name))
            if k<4:
                segs,tip=cut(G,[.06,.34,.68,1.0][k]); strokes_(f,segs,1.7,ramp,edge,.3 if k<3 else .45)
                glint(f,tip,[7,6,6,5][k],ramp,rot=45,edge=edge)
                for i in range(5): p=tip+pol(q.uniform(6,15),q.uniform(0,360)); diamondy(f,p[0],p[1],q.uniform(1.2,2.4),ramp,edge)
            elif k==4:
                segs,_=cut(G,1.0); strokes_(f,segs,2.6,ramp,edge,.75)
                for i in range(8): a=45*i+22; f.spike(pol(27,a),pol(35,a),1.5,ramp,lev=lambda v,t:v*1.2+.45,edge=edge)
            elif k==5:
                segs,_=cut([s*1.22 for s in G],1.0); strokes_(f,[s[:2]*1 for s in segs]+[s[-2:] for s in segs if len(s)>2],1.4,ramp,edge,.6)
                glint(f,(0,0),10,ramp,rot=90,edge=edge)
            else:
                for i in range(12): a=30*i+q.uniform(-10,10); p=pol(q.uniform(24,37),a); diamondy(f,p[0],p[1],q.uniform(1.4,2.6),ramp,edge)
            F.append(f)
        R.append(dict(name=f'{name.title()} mark',times='3 4 4 6 4 3 4',frames=F,note=f'Cut into the air before a {name} spell. Hold the fourth while the caster speaks',layer='front'))
    return R
def diamondy(f,x,y,r,ramp,edge): f.poly([(x,y+r*1.4),(x+r*.75,y),(x,y-r*1.4),(x-r*.75,y)],lambda X,Y:np.where((Y-y)-(X-x)>0,.85,.5),ramp,edge=edge,th=.45)
def arc_blade(f,c,r,a0,a1,w,ramp,edge,lv=.55):
    P=arcp(c,r,r,a0,a1,n=24); f.lines([(P,w*np.sin(np.linspace(.04,.96,24)*math.pi)**.8+.1)],ramp,lev=lambda v,t:v*.8+lv,edge=edge,th=.4)
def spells_a():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    def shot(): return Fx(96,40,70,20)
    def area(w=180,h=150): return Fx(w,h,w//2,16)
    # ---- fire
    F=[]
    for k in range(4):
        f=shot(); q=rng(k)
        for i,(y,l) in enumerate(((5,34),(0,52),(-5,30))): f.spike((-2,y),(-l-[0,5,-3,3][(k+i)%4],y*1.6+[2,-2,1,-1][(k+i)%4]),4.2 if i==1 else 2.8,'fire',lev=lambda v,t:v*.6+.2+.35*(1-t),edge='6a1612')
        f.puffs([(0,0,8.5),(-6,[2,-2,1,-1][k],6)],'fire',seed=k,amp=.2,bias=.12); disc(f,2,0,3.8,'fire',.98,None)
        for i in range(5): f.dots([(-q.uniform(14,60),q.uniform(-12,12),int(q.integers(2,5)),int(q.integers(1,3)))],'fire')
        F.append(f)
    add('Ember, in flight','3 3 3 3',F,'Small fire spell. Flies right. When it lands play Fire bursts',loop=True)
    F=[]
    for k in range(8):
        f=area(130,170)
        if k==0: [flame(f,x,2,w,h,sw) for x,w,h,sw in ((-13,4,9,-3),(0,7,15,2),(12,4,8,3))]; [f.dots([(x,y,3,1)],'fire') for x,y in((-20,8),(-6,22),(9,19),(19,7))]
        else:
            H=[0,34,82,118,126,100,58,20][k]; W_=[0,16,20,22,20,16,13,9][k]
            blaze(f,-W_*1.0,3,W_*.45,H*.5,k*2.3+1); blaze(f,W_*1.05,4,W_*.5,H*.66,k*1.7+3); blaze(f,0,2,W_*.9,H,k*1.9)
            for j,(dx,t) in enumerate(((-.9,.78),(.8,.92),(.2,1.04))):
                if (j+k)%3: flame(f,dx*W_,H*t,2.6,9+H*.05,3 if (j+k)%2 else -3)
            for i in range(10): t=((i*.13+k*.21)%1); f.dots([(((i*23)%50)-25,8+t*min(H+24,128),4 if t<.4 else 2,2 if t<.6 else 1)],'fire')
            if k>=6: f.puffs(cloud(-4,H+14+(k-6)*14,9,6,k),'smoke',seed=k,holes=[(2,H+18+(k-6)*14,5)] if k==7 else ())
        F.append(f)
    add('Flame column','4 3 4 5 5 4 5 6',F,'Middle fire spell, on one foe. Anchor on the floor under it')
    F=[]
    for k in range(8):
        f=Fx(280,120,140,14)
        for i,x in enumerate(range(-108,120,36)):
            a=k-i*.6
            if a<0: continue
            H=np.interp(a,[0,1,2,3,4,5],[14,52,82,58,28,0])*(.82,1.05,.72,1.15,.9,1.02,.76)[i]
            if H>5: blaze(f,x,2,(10,13,8,14,11,12,9)[i],H,i*2.1+k*1.9); blaze(f,x+15,1,7,H*(.5,.34,.62)[(i+k)%3],i+k*2.6); flame(f,x-13,0,5,H*(.28,.42)[(i+k)%2],(-3 if k%2 else 3))
            if H>40 and (i+k)%2: flame(f,x+(-6,7)[k%2],H*1.06,2.6,11,3 if i%2 else -3)
            if 3<a<5.5: f.puffs(cloud(x,30+(a-3)*16,7,5,i),'smoke',seed=i)
        if k<7: [f.dots([(-108+((i*41)%230),10+((i*17+k*13)%70),3,2)],'fire') for i in range(min(k*3,14))]
        F.append(f)
    add('Wildfire','3 3 4 4 4 4 5 6',F,'Great fire spell. Sweeps along the Battle Line. Anchor on the floor in the middle of the foes')
    # ---- frost
    F=[]
    for k in range(4):
        f=shot()
        f.poly([(17,0),(2,6),(-16,3),(-16,-3),(2,-6)],lambda X,Y:np.where(Y>0,.85,.5),'frost',edge='34549c',th=.45)
        f.lines([([(-12,0),(12,0)],.7)],'frost',lev=lambda v,t:v*0+.99,th=.3)
        for i in range(2): crystal(f,-16,[2,-2][i],10,2.6,[110,70][i])
        for i,(y,l) in enumerate(((6,30),(-7,42),(1,50))): x=-20-((k*9+i*17)%24); f.spike((x,y),(x-l*.5,y),1.1,'frost',lev=lambda v,t:v*.6+.55,edge='34549c')
        glint(f,[(8,3),(-2,-4),(12,-1),(-8,4)][k],3.6,'frost',rot=90,edge='34549c'); F.append(f)
    add('Ice nail, in flight','3 3 3 3',F,'Small frost spell. Flies right',loop=True)
    spikes=[(0,66,10,0),(-17,44,7.5,16),(18,48,8,-16),(-30,26,6,28),(31,28,6,-30),(9,30,6,-6),(-9,34,6,8)]
    F=[]
    for k in range(8):
        f=area(130,130)
        if k==0: [diamondy(f,x,3,2.4,'frost','34549c') for x in(-30,-18,-6,8,20,31)]
        elif k<6:
            g=[0,.45,.95,1.0,1.0,1.0][k]
            for x,h,w,tl in spikes: crystal(f,x,0,h*g,w*min(1,g+.2),tl)
            if k in(2,3): [glint(f,(x*1.15,h*.9+6),4.6,'frost',rot=45,edge='34549c') for x,h,w,tl in spikes[1:5]]
            if k in(4,5): glint(f,[(0,70),(-24,40)][k-4],7,'frost',rot=90,edge='34549c')
        else:
            q=rng(5)
            for i in range(20):
                x=q.uniform(-40,40)*(1+(k-6)*.3); y=max(3,q.uniform(4,60)-(k-6)*22)
                if k==7 and i%2: continue
                crystal(f,x,y,q.uniform(6,13)*(1 if k==6 else .7),2.6,q.uniform(0,360))
        F.append(f)
    add('Ice spikes','3 3 4 6 8 8 3 5',F,'Middle frost spell. Anchor on the floor under the foe')
    F=[]
    for k in range(8):
        f=Fx(270,160,135,16)
        for i,x in enumerate(range(-100,110,33)):
            a=k-abs(x)/48
            if a<=0: continue
            g=np.interp(a,[0,1,2,5],[0,.6,1,1])
            h=[46,70,96,128,92,66,44][i]
            if k<6: crystal(f,x,0,h*g,11,(-x)*.08); crystal(f,x-12,0,h*g*.45,6,22); crystal(f,x+12,0,h*g*.5,6,-22)
            else:
                q=rng(40+i)
                for j in range(5):
                    y=max(3,q.uniform(5,h)-(k-6)*34)
                    if k==7 and j%2: continue
                    crystal(f,x+q.uniform(-20,20),y,q.uniform(8,17)*(1 if k==6 else .65),3.4,q.uniform(0,360))
        if 1<=k<=5:
            e=min(36*k,116)
            for j,x in enumerate(range(-e,e+1,11)): crystal(f,x,0,5+(j*5)%7,2.6,(j*37)%40-20)
            for x in(-e,e): f.puffs(cloud(x,5,5,4,x+k),'snow',seed=k)
        if 3<=k<=5: [glint(f,p,6,'frost',rot=90,edge='34549c') for p in([(0,132),(-64,70),(66,66)] if k!=4 else [(-34,100),(33,96),(98,48)])]
        F.append(f)
    add('Hard winter','3 3 4 5 8 8 4 6',F,'Great frost spell, on the whole foe side')
    # ---- storm
    F=[]
    for k in range(4):
        f=shot(); q=rng(20+k)
        disc(f,0,0,8,'storm',.55,'17505c'); disc(f,-1.5,1.5,4,'storm',.98,None)
        for i in range(5): a=72*i+k*31; zz(f,pol(6,a),pol(q.uniform(12,19),a+q.uniform(-20,20)),k*9+i,w=1.5,n=3,amp=3)
        for i in range(2): zz(f,(-9,[3,-3][i]),(-q.uniform(30,56),[9,-9][i]*q.uniform(.4,1)),k*5+i+50,w=1.6,n=5,amp=3.6)
        F.append(f)
    add('Spark ball, in flight','3 3 3 3',F,'Small storm spell. Flies right',loop=True)
    F=[]
    P=[(-90,40),(-30,62),(34,34),(92,56)]
    for k in range(6):
        f=Fx(240,110,120,8)
        for j in range(3):
            if j<=k<j+3:
                a=k-j; bolt(f,P[j],P[j+1],[4.2,2.8,1.3][a],seed=j*11+a*3,n=7,amp=6,forks=[2,1,0][a])
                gleam(f,P[j+1],[15,11,6][a],'storm',w=2.4)
        if k<3: gleam(f,P[0],[10,8,5][k],'storm',w=2)
        F.append(f)
    add('Chain spark','3 3 4 4 3 4',F,'Middle storm spell. Leaps foe to foe. Anchor on the floor in the middle')
    F=[]
    for k in range(8):
        f=Fx(280,206,140,12); n=[5,7,9,9,9,8,6,4][k]
        f.puffs(sum([cloud(x,146+(i%2)*5,[9,14,21,21,21,18,13,8][k]*(1.15,.85,1.0)[i%3],4,i,k=.62) for i,x in enumerate(np.linspace(-96,96,n))],[]),'slate',seed=3,bias=-.04,gain=.82,floor=lambda X:136+2.5*np.sin(X/8))
        hits={2:(-70,30),3:(-70,30,),4:(20,),5:(84,-24),6:(52,)}.get(k,())
        for j,x in enumerate(hits):
            bolt(f,(x+14*(-1)**j,138),(x,4),4.6 if k!=3 else 3.0,seed=k*13+j*7,n=9,amp=9,forks=3)
            gleam(f,(x,6),18,'storm',w=2.6); [f.spike((x,4),pol(l,a)+np.array((x,4)),2.2,'storm',lev=lambda v,t:v+.4,edge='17505c') for a,l in((12,30),(42,18),(138,20),(168,28))]
        F.append(f)
    add('Tempest','5 5 3 4 3 3 4 7',F,'Great storm spell. Cloud first, then bolts along the foe side')
    return R
def spells_b():
    R=[]
    def add(n,t,F,note='',layer='front',**k): R.append(dict(name=n,times=t,frames=F,note=note,layer=layer,**k))
    def shot(): return Fx(96,40,70,20)
    def area(w=180,h=150): return Fx(w,h,w//2,16)
    # ---- stone
    F=[]
    for k in range(4):
        f=shot(); rock(f,0,0,11,3,yaw=k*47,ramp=DK)
        for i,(x,y,s) in enumerate(((-20,6,4),(-30,-5,3),(-44,2,2.6))): rock(f,x-[0,3,6,2][(k+i)%4],y,s,i+9,yaw=k*60,ramp=DK)
        f.puffs([(-18,0,4.6),(-27,[1,-1,2,-2][k],3.6),(-37,0,2.4)],'dust',seed=k,bias=-.2)
        F.append(f)
    add('Stone shot, in flight','4 4 4 4',F,'Small stone spell. Flies right',loop=True)
    T=[(0,58,12,0),(-21,36,9,14),(22,42,9.5,-14),(-37,20,7,26),(39,22,7,-28)]
    F=[]
    for k in range(7):
        f=area(130,120); g=[0,.4,1.0,1.0,1.0,.6,.2][k]
        if k==0: crack(f,((0,34),(180,32),(35,20),(150,22)),2.4)
        else:
            for x,h,w,tl in T[::-1]: crystal(f,x,0,h*g,w,tl,'stone','1a1824',(.48,.18))
            if k<3: f.puffs(sum([cloud(x,4,7 if k==1 else 9,5,i) for i,x in enumerate((-34,-12,14,36))],[]),'dust',seed=k,holes=[(0,8,9)] if k==2 else (),bias=-.24)
            rocks(f,m=DK,P=[(x,y,s,i) for i,(x,y,s) in enumerate([(-28,26*g+6,3.4),(30,32*g+8,3),(-8,66*g,2.8),(14,56*g,3.2)])] if 1<k<6 else [(-30,3,3,1),(28,3,3.4,2)])
        F.append(f)
    add('Stone teeth','4 3 4 8 6 4 5',F,'Middle stone spell, up through the floor')
    F=[]
    for k in range(8):
        f=Fx(210,248,105,40)
        if k<3:
            y=[164,116,54][k]; rock(f,0,y,30,7,yaw=k*25,ramp=DK,squash=.95)
            for x in(-20,0,19): f.spike((x,y+28),(x*1.1,y+28+[14,30,44][k]),2.4,'stone',lev=lambda v,t:v*.5+.5,edge='1a1824')
            disc(f,0,2,[14,22,30][k],'soot',.3,None,sq=.2)
        elif k==3:
            rock(f,0,24,31,7,yaw=75,squash=.66,ramp=DK); gleam(f,(0,6),38,'sand',w=4)
            crack(f,((0,80),(180,78),(30,46),(150,50)),3.2)
        else:
            j=k-4; q=rng(61)
            crack(f,((0,80),(180,78),(30,46),(150,50)),[3.0,2.6,2.0,1.2][j])
            rocks(f,m=DK,P=[(q.uniform(-1,1)*(34+j*18),max(3,q.uniform(16,66)*[1,1.1,.6,.05][j]),q.uniform(4,10)*[1,1,.9,.8][j],i) for i in range(16)])
            if j<3: f.puffs(sum([cloud(x,6+j*3+(i%3)*4,[9,11,9][j]+(i%2)*3,5,i) for i,x in enumerate((-66,-46,-24,-4,18,42,64))],[]),'dust',seed=j,holes=[(-34,14,10),(30,12,9),(2,20,8)] if j==2 else (),bias=-.24)
        F.append(f)
    add('Boulder','5 4 3 6 4 5 6 8',F,'Great stone spell. Shake the view on the fourth drawing')
    # ---- wind
    F=[]
    for k in range(4):
        f=Fx(96,56,70,28)
        arc_blade(f,(-12,0),22,-70+k*4,70-k*4,4.0,'silver','34364a',.6); arc_blade(f,(-24,[3,-3,2,-2][k]),17,-64,64,2.8,'silver','34364a',.45)
        for i,(y,l) in enumerate(((12,26),(-12,32),(0,20))): x=-22-((k*11+i*13)%20); f.spike((x,y),(x-l,y),1.2,'silver',lev=lambda v,t:v*.6+.55,edge='34364a')
        F.append(f)
    add('Cutting wind, in flight','3 3 3 3',F,'Small wind spell. Flies right',loop=True)
    F=[]
    for k in range(6):
        f=area(110,156)
        for i in range(13):
            y=4+i*9.4; r=8+i*2.6; x=6*math.sin(i*.7+math.tau*k/6); a=(k*60+i*47)%360
            for a0 in(a,a+180): f.lines([(arcp((x,y),r,r*.26,a0,a0+[120,100][i%2],n=16),np.sin(np.linspace(.05,.95,16)*math.pi)**.7*(1.4+i*.09)+.1)],'silver',lev=lambda v,t:v*.6+.45+.2*t,edge='34364a',th=.4)
        for i in range(7): y=10+(i*17+k*19)%108; a=math.tau*(k/6+i/7)*2; leafshape(f,math.cos(a)*(10+y*.26),y,3.6,i*50+k*60,'leaf' if i%2 else 'petal','1c3a1e' if i%2 else 'a05c08')
        F.append(f)
    add('Whirlwind','4 4 4 4 4 4',F,'Middle wind spell. Holds a foe up while it goes round',loop=True)
    F=[]
    for k in range(7):
        f=Fx(300,166,150,10); q=rng(3); x0=[-150,-100,-40,20,70,110,140][k]
        for i,y in enumerate((14,32,52,70,90,112,130)):
            x=x0+[0,26,-10,34,6,22,-4][i]; l=[50,90,120,130,110,70,30][k]; a=max(-144,x-l); b=min(140,x)
            if b-a<8: continue
            xs=np.linspace(a,b,30); P=np.stack([xs,y+4*np.sin(xs/22+i)],1); P=np.concatenate([P,arcp((b,y+4*math.sin(b/22+i)+7),7,7,-90,150,n=14)[1:]]) if i%2==0 and b<130 else P
            f.lines([(P,np.sin(np.linspace(.04,.96,len(P))*math.pi)**.6*2.2+.1)],'silver',lev=lambda v,t:v*.6+.6,edge='34364a',th=.4)
        for i in range(9):
            x=x0-20-i*11+((i*29)%17)
            if -140<x<140: leafshape(f,x,14+(i*31)%110,3.8,i*40+k*70,'rust' if i%2 else 'petal','6a2016' if i%2 else 'a05c08')
        F.append(f)
    add('Gale','3 3 3 3 3 4 5',F,'Great wind spell. Crosses the whole foe side, pushing back')
    # ---- water
    F=[]
    for k in range(6):
        f=Fx(170,100,24,40); L=[30,82,130,132,100,60][k]
        xs=np.linspace(0,L,60); ys=np.sin(xs/19-k*1.4)*[16,22,14,6,10,4][k]*np.clip(xs/30,0,1); start=[0,0,0,12,34,30][k]; m=xs>=min(start,L-4)
        P=np.stack([xs,ys],1)[m]; f.lines([(P,np.linspace(5.4,1.4,len(P)))],'water',lev=lambda v,t:v*.75+.35,edge='1e4a7c',th=.4)
        for i in range([2,4,9,12,9,6][k]): disc(f,P[-1][0]+((i*13)%26)-10,P[-1][1]+((i*19)%34)-17-(k>3)*(k-3)*7,1.4+(i%3)*.8,'water',.7,'1e4a7c')
        F.append(f)
    add('Water lash','3 3 3 4 4 5',F,'Small water spell. Anchor at the caster’s hand')
    F=[]
    for k in range(4):
        f=area(120,130); r=38; y=46+[0,2,3,1][k]
        f.lines([(arcp((0,y),r+[0,1,0,-1][k],r-[0,1,0,-1][k],0,360,n=80),2.6)],'water',lev=lambda v,t:v*.6+.45,edge='1e4a7c',th=.4)
        arc_blade(f,(0,y),r-7,110+k*8,168+k*8,3.2,'water',None,.9); arc_blade(f,(0,y),r-7,300-k*6,330-k*6,2,'water',None,.85)
        for i in range(6): t=(i/6+k/4)%1; disc(f,-26+((i*23)%52),y-28+t*54,1.6+(i%3),'water',.8,'1e4a7c')
        F.append(f)
    add('Bubble hold','6 6 6 6',F,'Middle water spell. A foe hangs inside and cannot act',loop=True)
    F=[]
    for k in range(8):
        f=area(150,194)
        if k<2: f.puffs(cloud(0,146,[12,18][k],7,3),'steam',seed=3); [f.spike((x,126-k*18),(x,134),1.4,'water',lev=lambda v,t:v+.3,edge='1e4a7c') for x in(-10,0,11)]
        elif k<5:
            bot=[46,2,2][k-2]; w=[19,24,18][k-2]; ys=np.linspace(148,bot,44); u=(148-ys)/(148-bot)
            wl=w*(.7+.3*u)+2.6*np.sin(ys/6+k*2.1); wr=w*(.7+.3*u)+2.6*np.sin(ys/7+k*3.3+2)
            f.poly(list(zip(-wl,ys))+list(zip(wr,ys))[::-1],lambda X,Y,w=w:np.where(X<-w*.3,.6,np.where(X<w*.35,.45,.3)),'water',edge='1e4a7c',th=.45)
            for j,x in enumerate((-.62,-.3,.02,.34,.64)):
                for seg in range(3):
                    y1=146-((seg*47+j*29+k*31)%132); y0=max(bot+3,y1-(12+(j*7+seg*5)%15))
                    if y1>y0: f.lines([([(x*w,y1),(x*w,y0)],1.0)],'water',lev=lambda v,t:v*0+.97,th=.34)
            for j in range(10): disc(f,(-1)**j*(w+4+(j*7)%11),bot+8+((j*31+k*40)%118),1.2+(j%3)*.6,'water',.75,'1e4a7c')
        if k>=3:
            j=k-3
            for i,a in enumerate(range(20,180,23)):
                d=[24,40,54,62,68][j]; p=pol(d,a); y=max(4,p[1]*[.9,1.0,.7,.3,.1][j])
                disc(f,p[0]*1.1,y,[6,5,3.6,2.4,1.5][j]*(.7+.3*(i%3)),'water',.7,'1e4a7c')
            d=[30,44,54,60,63][j]; H=[24,18,12,7,4][j]
            f.lines([([(-d,2),(d,2)],[3.0,2.4,1.8,1.3,.9][j])],'water',lev=lambda v,t:v*.6+.55,edge='1e4a7c',th=.4)
            for sd in(-1,1):
                for off,h in((0,1.0),(-13,.7),(-27,.45)): x=sd*(d+off); f.spike((x,2),(x+sd*7,2+H*h),3.2,'water',lev=lambda v,t:v*.7+.5,edge='1e4a7c')
        F.append(f)
    add('Downpour','5 4 3 4 6 4 5 7',F,'Great water spell. Falls on one spot')
    # ---- light
    F=[]
    for k in range(4):
        f=shot()
        f.spike((2,0),(-58-[0,6,2,8][k],0),3.6,'lamp',lev=lambda v,t:v*.9+.4,edge='2a645e')
        f.poly([(24,0),(6,7),(-6,0),(6,-7)],lambda X,Y:np.where(Y>0,.95,.55),'lamp',edge='2a645e',th=.45)
        for i,(x,y) in enumerate(((-14,8),(-30,-7),(-46,6))): glint(f,(x-[0,4,8,12][(k+i)%4],y),3+((k+i)%2)*1.6,'lamp',rot=90)
        F.append(f)
    add('Light lance, in flight','3 3 3 3',F,'Small light spell. Flies right',loop=True)
    F=[]
    for k in range(7):
        f=Fx(170,180,85,26); c=(0,56); r=[10,22,42,58,62,46,20][k]
        disc(f,*c,[5,9,14,16,13,8,3][k],'lamp',.9,'2a645e')
        for i in range(12):
            a=30*i+k*7; r0=[7,13,20,26,34,42,48][k]
            if i%2==0 or k<5: f.spike(pol(r0,a)+c,pol(r*(1 if i%2==0 else .7)+[4,6,6,8,6,4,2][k],a)+c,[2.4,3.4,4.4,4.4,3.2,2.0,1.2][k],'lamp',lev=lambda v,t:v*1.2+.35,edge='2a645e')
        if k>=3: [glint(f,pol(50+k*4,a)+np.array(c),[5,4,3,2][k-3],'lamp',rot=45) for a in range(15,375,60)]
        F.append(f)
    add('Sunburst','4 3 3 4 4 4 5',F,'Middle light spell. Anchor on the floor under the foe')
    F=[]
    stars=[(-88,0),(-30,1),(36,2),(92,3),(-60,3),(8,4),(64,4)]
    for k in range(9):
        f=Fx(280,180,140,12)
        for x,t0 in stars:
            a=k-t0
            if a==0 or a==1: y=[128,62][a]; p=(x-[30,14][a],y); f.spike(p,(p[0]-16,y+34),3.0,'lamp',lev=lambda v,t:v+.4,edge='2a645e'); star5(f,p[0],y,9,rot=a*36,ramp='lamp',edge='2a645e')
            elif a==2: gleam2(f,(x,12),24)
            elif a in(3,4):
                for ang in range(20,180,35): glint(f,pol([0,0,0,22,32][a],ang)+np.array((x,6)),[0,0,0,4,2.4][a],'lamp',rot=45)
        F.append(f)
    add('Falling stars','4 4 4 4 4 4 4 5 6',F,'Great light spell. They land one after another')
    # ---- dusk
    def thorn(f,x,h,lean,w,seed):
        u=np.linspace(0,1,24); P=np.stack([x+lean*u+4*np.sin(u*5+seed),u*h],1); L=[(P,np.linspace(w,.4,24))]
        for i in(6,11,16):
            s=1 if (i+seed)%2 else -1; L.append(spk(P[i],P[i]+(s*(5+w),4),w*.55))
        f.lines(L,'soot',lev=lambda v,t:v*.7+.15+.35*t,edge='0a080e',th=.4)
    F=[]
    for k in range(7):
        f=area(130,120); g=[0,.4,.85,1.0,1.0,.6,.2][k]
        if k==0 or k>=5: disc(f,0,3,[30,0,0,0,0,26,16][k],'soot',.2,'0a080e',sq=.16)
        if k: [thorn(f,x,h*g,l*(1+.3*(k%2)),w,i) for i,(x,h,l,w) in enumerate(((-30,52,16,3.4),(-14,84,6,4.2),(10,94,-8,4.6),(30,58,-18,3.6),(-2,40,10,3)))]
        if 2<=k<=4: [f.dots([(pol(34+k*4,a)[0],50+pol(34+k*4,a)[1],3,2)],'red') for a in range(k*20,360+k*20,60)]
        F.append(f)
    add('Ink thorns','4 3 3 6 6 4 5',F,'Small and middle dusk spell. Black thorns, no purple')
    F=[]
    for k in range(8):
        f=Fx(270,130,135,14)
        for i,x in enumerate((-92,-46,0,46,92)):
            a=k-i*.5
            if a<=0 or a>6: continue
            m=(1,-1,1,-1,1)[i]; z=(1,.82,1.2,.9,1.08)[i]
            h=np.interp(a,[0,1,2,4,5,6],[0,32,70,74,36,6])*(1,.78,1.12,.86,.96)[i]; cl=np.interp(a,[0,2.5,3.5,5],[0,0,.5,1])
            f.puffs(cloud(x,3,13,6,i,a0=0,a1=180,squash=.4),'soot',seed=i)
            if h>12:
                f.lines([(bez((x,2),(x-8*m,h*.4),(x+4,h*.62),n=14),np.linspace(5.4,3.6,14))],'soot',lev=lambda v,t:v*.6+.2,edge='0a080e')
                b=np.array((x+4,h*.62)); disc(f,b[0],b[1]+1,5.6*z,'soot',.4,'0a080e')
                for dx,dy in ((-17*m,21),(-7*m,32),(5*m,33),(18*m,20)):
                    dx,dy=dx*z,dy*z; e=b+(dx*(1-.35*cl),dy*(1-.5*cl))
                    f.lines([(bez(b,b+(dx*1.1,dy*.55),e+(-dx*.7*cl,4*cl),n=14),np.linspace(3.0,.5,14))],'soot',lev=lambda v,t:v*.6+.2+.3*t,edge='0a080e')
        F.append(f)
    add('Grasping dark','4 4 4 4 6 6 4 5',F,'Great dusk spell. Hands come up and close along the foe side')
    return R
def gleam2(f,c,r): f.star(c,[(90*i,r*(1 if i%2==0 else .7),3.6) for i in range(4)]+[(45+90*i,r*.45,2.6) for i in range(4)],6,'lamp',lev=lambda v,t:v*1.4+.4,edge='2a645e')
if __name__=='__main__':
    import book; which=sys.argv[1]
    if which=='cast': book.make('spell-marks','Casting marks','# drawings. A spell is cut into the air, stroke by stroke, before it goes off. Each school has its own mark and colour.',casting(),'the middle of the mark, a little in front of the caster’s hand')
    if which=='a': book.make('spells-fire-frost-storm','Spells: fire, frost and storm','# drawings. Three sizes of each school: one that flies, one for a single foe, one for the whole side.',spells_a(),'the head of a flying spell, or the floor under the target')
    if which=='b': book.make('spells-stone-wind-water-light-dusk','Spells: stone, wind, water, light and dusk','# drawings. Three sizes of stone, wind, water and light, and two of dusk.',spells_b(),'the head of a flying spell, the caster’s hand, or the floor under the target')
