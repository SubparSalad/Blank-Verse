"""Zenobia, Briska, Evariste and Torquil."""
from skills import *
from shock import bolt
def zenobia():
    S=Sheet()
    def mark_heal(f,x,y,r): mote(f,x,y,r,7,'lamp','2a645e')
    F=[]
    for k in range(8):
        f=Cv(100,128,50,14); h=[10,24,40,52,56,56,56,56][k]
        def wrap_(front):
            u=np.linspace(0,1,90); a=u*4*math.tau+k*.3; x=19*np.cos(a); y=6+h*u+3.4*np.sin(a)
            m=np.sin(a)<0 if front else np.sin(a)>=0
            run=[]
            for i in range(len(u)):
                if m[i]: run.append((x[i],y[i]))
                elif run:
                    if len(run)>2: ln(f,run,3.2 if front else 2.4,'paper','4a3420',.55 if front else .25)
                    run=[]
            if len(run)>2: ln(f,run,3.2 if front else 2.4,'paper','4a3420',.55 if front else .25)
        if k<6: wrap_(False); wrap_(True)
        if k==5: glint(f,(14,h+6),7,'lamp')
        if k>=4:
            for i,(x,y) in enumerate(((-16,30),(14,52),(-6,72),(20,20),(2,46))):
                if k<7 or i%2==0: mark_heal(f,x,y+(k-4)*7,[2.4,3.0,3.4,2.6][k-4])
        if k>=6:
            for x,y,t in((-24,18,40),(22,34,-30),(-18,56,110)): leafshape(f,x,y+(k-6)*9,3.6,t,'heal','2c7050')
        F.append(f)
    S.add('Let Me See That Knee','5 5 5 6 6 6 8 8',F,'A clean bandage winds up, then warmth. Verve 20. Anchor on the floor under the friend')
    F=[]
    for k in range(6):
        f=Cv(130,150,65,14); c=(0,82)
        if k<3:
            r=[46,34,24][k]
            for a0 in(20,140,260):
                T=trem(c,r,a0,a0+80,[4,2.6,1.2][k],[22,16,10][k],ph=k); ln(f,T,np.sin(np.linspace(.08,.92,len(T))*math.pi)*2.0+.1,'paper','4a3420',.55)
        if k>=2:
            j=k-2
            for i,(y,w) in enumerate(((100,30),(90,38),(80,26))[:min(j+1,3)]): ln(f,[(-w+j*2,y),(w-j*2,y)],[2.0,2.2,1.8,1.4][j],'paper','4a3420',.7)
            f.puffs(sum([cloud(x,y,r,4,i) for i,(x,y,r) in enumerate(((-24,108,8),(0,114,11),(25,107,8)))],[]),'steam',seed=2,edge='7c94a4',floor=lambda X:104+0*X)
        F.append(f)
    S.add('Hush Now','4 4 4 5 6 8',F,'The shaking lines go flat and quiet. Then use the stopped time sheet. Verve 25. Anchor on the floor under the foe')
    def kettle(f,x,y,deg):
        Q=lambda p:turn(p,(x,y),deg)
        body_=[(-15,-10),(15,-10),(17,0),(12,9),(4,12),(-4,12),(-12,9),(-17,0)]; fill(f,Q(body_),'steel',.34,'10121a')
        ln(f,Q([(-12,6),(-14,-2),(-12,-7)]),1.8,'silver',None,.7); ln(f,Q([(14,-4),(22,2),(27,10)]),[3.4,2.6,1.8],'steel','10121a',.1)
        ln(f,Q(arcp((0,10),13,11,15,165,n=20)),1.5,'wood','2c1608',.4); disc(f,*Q([(0,13)])[0],2.6,'brass' if 'brass' in RAMP else 'gold',.55,'3a2004')
    F=[]
    for k in range(8):
        f=Cv(130,188,65,16)
        if k<4:
            kettle(f,-14,[124,122,124,112][k],[0,6,-6,-52][k])
            if k in(1,2):
                for i,(x,y) in enumerate(((16,142),(24,152),(10,158))[:k+1]): f.puffs(cloud(x,y,4.6+i,4,i),'steam',seed=i,edge='7c94a4')
            if k==3:
                u=np.linspace(0,1,34); ln(f,np.stack([10+11*u+2.6*np.sin(u*17)*u,124-92*u**1.7],1),np.linspace(2,7,34),'fire','6a1612',.55); [disc(f,x,y,z,'fire',.75,'6a1612') for x,y,z in((30,46,3),(12,26,2.4),(27,18,1.8))]
        else:
            H=[62,96,72,40][k-4]; W_=[14,19,16,11][k-4]
            blaze(f,-W_*.9,3,W_*.45,H*.5,k*2); blaze(f,W_,3,W_*.5,H*.62,k*1.4+2); blaze(f,0,2,W_,H,k*2.2)
            if k<6: kettle(f,-30-(k-4)*10,[116,104][k-4],[-64,-90][k-4])
            if k==7: f.puffs(cloud(0,62,9,6,3),'smoke',seed=3)
        F.append(f)
    S.add('The Kettle Sang','6 4 4 6 4 6 5 8',F,'A kettle sings, tips, and pours fire. Verve 22. Anchor on the floor under the foe')
    F=[]
    def print_(f,x,y,m,s=1.): hand(f,x,y,s*1.15,'frost','34549c',.82,m)
    for k in range(8):
        f=Cv(240,120,26,14)
        spots=[(14,34,1),(38,56,-1),(62,28,1),(90,60,-1),(116,36,1),(144,62,-1),(172,30,1)]
        n=[1,3,5,7,7,7,7,7][k]
        for i,(x,y,m) in enumerate(spots[:n]):
            if k<5: print_(f,x,y,m,1.15 if i==n-1 else 1.0)
            if k>=3:
                g=[0,0,0,.45,1,1,.8,.4][k]
                if k<7: crystal(f,x,0,(22+(i*13)%20)*g,6*max(g,.5),(i*11)%24-12)
            if k in(5,6) and i%2==k%2: glint(f,(x,y+8),5.4,'frost',rot=90,edge='34549c')
            if k>=6: diamondy(f,x+(i%3-1)*8,max(4,y-(k-5)*14),2.4,'frost','34549c')
        F.append(f)
    S.add('Small Hands','6 6 6 6 6 8 5 6',F,'Little frost handprints run across the front, and ice comes up under each. Verve 25. Anchor at Zenobia’s feet')
    F=[]
    for k in range(7):
        f=Cv(250,198,30,14); xs=(60,112,164)
        if k<3:
            for i,x in enumerate(xs[:k+1]): ln(f,[(x-2,130),(x+3,160)],[3.4,2.6,2.6][k-i] if k-i<3 else 2,'storm','17505c',.75); glint(f,(x+3,162),[7,4,3][k-i],'storm',edge='17505c',rot=45)
        else:
            for i,x in enumerate(xs):
                if k<6: bolt(f,(x+(-1)**i*8,162),(x,4),[4.6,3.6,1.8][k-3],seed=i*9+k*3,n=8,amp=8,forks=[3,2,1][k-3])
                if k in(3,4): burst(f,k-2,22,n=9,seed=i+3,ramp='storm',c=(x,6),s=(1.2,.55))
                if k>=5: [zz(f,(x,6),(x+dx,6+dy),k*7+i+j) for j,(dx,dy) in enumerate(((-18,6),(16,10),(2,22))[:8-k])]
        F.append(f)
    S.add('I Counted One','10 8 8 4 5 6 8',F,'One stroke of a tally for each foe, and then it lands. Verve 30. Anchor at Zenobia’s feet')
    def bowl(f,x,y,k,i):
        fill(f,[(x-10,y+7),(x+10,y+7),(x+6,y),(x-6,y)],'glaze',.55,'141c5a'); disc(f,x,y+7,10,'soup',.62,'3a1c06',sq=.28)
        for j,dx in enumerate((-4,3)):
            u=np.linspace(0,1,16); ln(f,np.stack([x+dx+2.6*np.sin(u*7+k*1.4+i+j*2),y+11+u*14],1),np.sin(np.linspace(.1,.95,16)*math.pi)*1.3+.1,'steam','7c94a4',.6)
    F=[]
    for k in range(8):
        f=Cv(260,130,130,14)
        for i,x in enumerate((-90,-44,4,52,96)):
            if k>=i*.5 and k<7: bowl(f,x,30+(i%2)*8+[10,4,0,0,0,0,0][k],k,i)
            if k>=3:
                for j in range(3): t=((k-3)*.2+j*.33+i*.13)%1; mote(f,x+12*math.sin(j*3+i),8+t*92,1.8+1.8*math.sin(t*math.pi),6,'heal','2c7050')
            if k==7: glint(f,(x,44),6,'lamp')
        F.append(f)
    S.add('Everybody Sit','6 6 8 8 8 8 8 10',F,'Hot soup all round. Play when the chant ends. Verve 40. Anchor on the floor in the middle of the party')
    F=[]
    pos=[(c*22,r*15) for r in range(8) for c in range(8)]
    for k in range(10):
        f=Cv(240,214,36,14); n=[8,16,28,40,52,64,64,64,64,64][k]
        for i in range(n):
            c,r_=i%8,i//8; x=22+c*22+(r_%2)*5; y=66+r_*15
            if k<6: q_=rng(i*7+k); zz(f,(x-5,y+q_.uniform(-4,4)),(x+5,y+q_.uniform(-4,4)),i*13+k,w=2.0,n=3,amp=3.2); (glint(f,(x,y),6,'storm',rot=45,edge='17505c') if (i+k*3)%11==0 else None)
            elif k==6: glint(f,(x,y),8,'storm',rot=45*(i%2),edge='17505c')
        if k==7:
            for i in range(8): x=26+i*22; bolt(f,(x+(-1)**i*7,184),(x,4),3.6,seed=i*7,n=9,amp=7,forks=2); burst(f,1,16,n=8,seed=i,ramp='storm',c=(x,5),s=(1,.6))
        if k==8:
            for i in range(8): x=26+i*22; bolt(f,(x-(-1)**i*7,184),(x,4),2.2,seed=i*11+3,n=9,amp=9,forks=1); burst(f,2,20,n=8,seed=i,ramp='storm',c=(x,6),s=(1,.6))
        if k==9:
            q=rng(5); [zz(f,(x,y),(x+q.uniform(-9,9),y+q.uniform(-9,9)),i) for i,(x,y) in enumerate((q.uniform(18,190),q.uniform(8,160)) for _ in range(26))]
        F.append(f)
    S.add('Sixty-Four Versions','8 8 8 8 8 12 16 5 5 10',F,'Sixty four sparks gather, eight by eight, and all come down. Verve 100. Anchor at Zenobia’s feet')
    return S.R
def nick(f,c,deg,l,w,ramp,edge):
    d=pol(l,deg); a=np.array(c,float)-d/2; b=np.array(c,float)+d/2; f.lines([spk(a,b,w,peak=.5,bend=.08)],ramp,lev=lambda v,t:v*.8+.55,edge=edge,th=.4)
def briska():
    S=Sheet(); G=('leaf','0e2a14'); Sv=('silver','34364a')
    def coin(f,x,y,k): disc(f,x,y,3.4*max(.25,abs(math.cos(k*1.3))),'gold',.6,'5a3808') if False else f.poly([(x+3.4*max(.3,abs(math.cos(k*1.3)))*math.cos(a),y+3.4*math.sin(a)) for a in np.linspace(0,math.tau,20,endpoint=False)],.65,'gold',edge='5a3808',th=.45)
    F=[]
    for k in range(8):
        f=Cv(130,100,30,12)
        if k in(1,2): nick(f,(32,50),38,44,[4.4,2.2][k-1],*Sv)
        if k in(3,4): nick(f,(34,48),-38,44,[4.4,2.2][k-3],*G)
        if k in(5,6): nick(f,(40,48),8,58,[5,2.6][k-5],*Sv); nick(f,(40,48),98,34,[3.6,1.8][k-5],*G); burst(f,k-4,22,n=9,seed=4,c=(42,48))
        if k==7: [nick(f,(x,y),a,9,1.4,*Sv) for x,y,a in((24,66,38),(56,58,-38),(60,40,8))]
        if k>=5: [coin(f,44+d*(k-4)*9,52+(k-4)*11-(k-4)**2*4-j*5,k+j) for j,d in enumerate((-1,.4,1.2))]
        F.append(f)
    S.add('Both Pockets','7 3 2 3 3 4 5 5',F,'Two quick cuts and a third, and something drops out of a pocket. Verve 12. Anchor at Briska’s feet')
    F=[]
    for k in range(5):
        f=Cv(120,120,60,14)
        if k==0: hand(f,-30,52,1.25,'leaf','0e2a14',.6,-1)
        if k==1: hand(f,-10,52,1.25,'leaf','0e2a14',.6,-1); burst(f,1,18,n=8,seed=3,c=(-2,52))
        if k>=2:
            for i,y in enumerate((30,46,62)[:k]): ln(f,arcp((0,y),21,6,150,390,n=36),2.0,'wood','2c1608',.55)
        if k>=3:
            ln(f,[(-4,39),(6,54),(-6,56),(5,38),(-4,39)],1.9,'wood','2c1608',.6); ln(f,[(5,38),(13,28),(12,20)],[1.8,1.4,.6],'wood','2c1608',.55); ln(f,[(-4,39),(-12,30),(-16,24)],[1.8,1.4,.6],'wood','2c1608',.55)
        if k==4: glint(f,(18,70),6,'gold',edge='7a4a08')
        F.append(f)
    S.add('Hands Off','8 3 3 4 6',F,'A tap where it is least expected, and a knot. Then use the stopped time sheet. Verve 25. Anchor on the floor under the foe')
    F=[]
    for k in range(8):
        f=Cv(140,110,36,10)
        seq=[(-40,Sv),(40,G),(12,Sv),(-12,G)]
        for j,(a,c) in enumerate(seq):
            if k==j: nick(f,(36+j*3,50-j*2),a,48,4.6,*c); burst(f,1,11,n=7,seed=j,c=(38+j*4,50))
            if k==j+1: nick(f,(36+j*3,50-j*2),a,48,2.0,*c)
        if k in(4,5): nick(f,(46,48),45,[66,72][k-4],[6,3.4][k-4],*Sv); nick(f,(46,48),-45,[66,72][k-4],[6,3.4][k-4],*G); burst(f,k-3,30,n=12,seed=9,c=(46,48))
        if k>=6: [nick(f,pol(30+(k-6)*9,a)+np.array((46,48)),a,11,[2,1.2][k-6],*(Sv if i%2 else G)) for i,a in enumerate((45,135,225,315))]
        F.append(f)
    S.add('Family Argument','8 6 6 6 8 4 4 6',F,'Silver, green, silver, green, then both at once. Verve 20. Anchor at Briska’s feet')
    def knife(f,x,y,deg):
        Q=lambda p:turn(p,(x,y),deg)
        fill(f,Q([(-2,3),(10,2.4),(17,0),(10,-2.4),(-2,-3)]),'silver',.7,'1c1e2c'); ln(f,Q([(0,0),(13,0)]),.6,'silver',None,.98); fill(f,Q([(-12,1.8),(-2,2.2),(-2,-2.2),(-12,-1.8)]),'leaf',.35,'0e2a14'); fill(f,Q([(-3,4.4),(-1,4.4),(-1,-4.4),(-3,-4.4)]),'gold',.55,'3a2004')
    F=[]
    for k in range(4):
        f=Cv(126,80,80,40)
        pts=[(8+[0,1,0,-1][k],16+[0,2,0,-2][k]),(16+[1,0,-1,0][k],[2,-1,-2,1][k]),(6+[0,-1,0,1][k],-16+[0,-2,0,2][k])]
        u=np.linspace(0,1,30); ws=np.array([(-70,0)]) 
        for i,(x,y) in enumerate(pts):
            P=np.stack([-66+(x-12+66)*u,y*u**.6+3*np.sin(u*9+k*1.6+i*2)*(1-u)],1); ln(f,P,.9,'wood','2c1608',.6)
        for i,(x,y) in enumerate(pts): knife(f,x,y,[8,0,-8][i]); streak(f,x-34,x-13,y+[4,-4,-4][i],1.0,'silver','34364a')
        F.append(f)
    S.add('Rope Trick','3 3 3 3',F,'Three small knives on one long string. Flies right. Verve 18',loop=True)
    F=[]
    for k in range(8):
        f=Cv(372,150,186,12)
        if k==0: disc(f,0,6,6,'soot',.3,'0a080e'); ln(f,[(0,11),(3,17),(1,20)],1.2,'wood','2c1608',.5); glint(f,(1,23),6,'gold',edge='8a3010')
        else:
            R_=[0,16,24,30,31,29,24,18][k]
            for i,x in enumerate((-96,-58,-20,18,56,94)):
                reach=[0,30,60,100,120,130,130,130][k]
                if abs(x)<=reach: f.puffs(cloud(x*(1+.04*k),16+(i%3)*9+max(0,k-4)*6,R_*(1.1,.82,1,.9,1.15,.85)[i],6,i+1),'smoke',seed=i,floor=lambda X:0*X-3,holes=[(x+10,40+(k-4)*9,(k-4)*5)] if k>4 else (),bias=(.24,.1)[i%2])
            if k==1: burst(f,1,26,n=10,seed=7,c=(0,8),s=(1.2,.7))
        F.append(f)
    S.add('Not Here','8 4 4 8 20 30 8 10',F,'A smoke pot bursts and hides the whole party. Verve 20. Anchor on the floor in the middle of them')
    F=[]
    cuts=[(-14,70,30),(16,40,-50),(-2,56,80),(12,76,-20),(-18,36,55),(20,62,10),(-8,26,-35),(4,88,65),(0,50,-75),(-20,56,-8)]
    for k in range(12):
        f=Cv(180,130,110,14)
        if k==0: hand(f,0,60,1.1,'leaf','0e2a14',.6,1) if False else glint(f,(0,62),9,'silver',edge='34364a',rot=45)
        elif k<9:
            for j,(x,y,a) in enumerate(cuts):
                age=k-1-j*.7
                if 0<=age<1: nick(f,(x,y),a,50,4.6,*(Sv if j%2 else G))
                elif 1<=age<2.6: nick(f,(x,y),a,44,1.6,*(Sv if j%2 else G))
            if k in(3,5,7): burst(f,1,14,n=7,seed=k,c=(cuts[k][0],cuts[k][1]))
        if k>=6:
            for i in range(min(k-5,5)):
                x=-22-i*17; y=2+(i%2)*5; fill(f,[(x-1,y),(x+4,y-.4),(x+7,y+1.6),(x+6,y+3.6),(x,y+3.4),(x-1.6,y+1.8)],'mud',.2,'2a1a10'); fill(f,[(x-7,y+.2),(x-3.6,y),(x-3.4,y+3.2),(x-6.8,y+3)],'mud',.2,'2a1a10')
        if k==9: [nick(f,(0,56),a,92,5.4,*c) for a,c in((35,Sv),(-35,G))]; burst(f,1,34,n=12,seed=8,c=(0,56))
        if k==10: [nick(f,(0,56),a,100,2.4,*c) for a,c in((35,Sv),(-35,G))]; burst(f,2,40,n=12,seed=8,c=(0,56))
        if k==11: burst(f,4,40,n=12,seed=8,c=(0,56))
        F.append(f)
    S.add('Out Before the Bell','12 6 6 6 6 6 6 6 8 8 10 12',F,'Cuts from every side, footprints walking off, and only then the big one lands. Verve 100. Anchor on the floor under the foe')
    return S.R
def hammer_head(f,x,y,s=1.):
    fill(f,[(x-18*s,y),(x+18*s,y),(x+18*s,y+22*s),(x-18*s,y+22*s)],'stone',.42,'14121c'); fill(f,[(x-18*s,y+22*s),(x-14*s,y+18*s),(x+14*s,y+18*s),(x+18*s,y+22*s)],'stone',.72,None)
    for dx in(-12,12): fill(f,[(x+(dx-3)*s,y),(x+(dx+3)*s,y),(x+(dx+3)*s,y+22*s),(x+(dx-3)*s,y+22*s)],'gold',.5,'3a2004')
    fill(f,[(x-3.6*s,y+22*s),(x+3.6*s,y+22*s),(x+3.6*s,y+62*s),(x-3.6*s,y+62*s)],'wood',.4,'2c1608')
def evariste():
    S=Sheet()
    F=[]
    for k in range(7):
        f=Cv(190,162,40,30)
        if k==0: glint(f,(4,108),8,'gold',edge='7a4a08',rot=45)
        elif k==1: hammer_head(f,52,30,.8); [streak_v(f,52+dx,128,82,2.0,'silver') for dx in(-12,0,12)]
        else:
            if k==2: hammer_head(f,52,0,.8); burst(f,1,38,n=12,seed=4,c=(52,5),s=(1.3,.65))
            if k==3: burst(f,2,44,n=12,seed=4,c=(52,5),s=(1.3,.65))
            crk(f,(52,3),[0,0,30,40,44,44,40][k],[0,0,3.2,3.2,2.6,2,1.4][k],seed=5)
            if k>=3:
                j=k-3
                for i,(x,y,w,h) in enumerate(((44,30,13,10),(60,40,11,9),(52,54,9,9),(70,26,10,8),(32,48,9,8))): 
                    X=x+(x-52)*j*.45; Y=max(1,y+j*7-j*j*5+(i%2)*j*2); block(f,X,Y,w*(1,1,.9,.75)[j]*1.5,h*(1,1,.9,.75)[j]*1.5,.45)
            if k in(2,3,4): dust(f,20-k*3,5,5+k,k); dust(f,86+k*3,5,5+k,k+3)
        F.append(f)
    S.add('Good Wall','17 5 4 4 5 6 7',F,'One slow blow that breaks a guard into blocks. Verve 18. Anchor at Evariste’s feet')
    F=[]
    for k in range(6):
        f=Cv(130,172,65,14)
        if k<3:
            y=[118,70,28][k]
            fill(f,turn([(-2.4,-14),(2.4,-14),(2.4,14),(-2.4,14)],(-16,y),35+k*40),'wood',.45,'2c1608'); fill(f,turn([(-8,10),(8,10),(8,19),(-8,19)],(-16,y),35+k*40),'steel',.45,'14161f')
            fill(f,turn([(-10,0),(10,0),(0,16)],(14,y+8),-30-k*50),'steel',.6,'14161f'); ln(f,turn([(0,0),(0,-10)],(14,y+8),-30-k*50),2.6,'wood','2c1608',.45)
        if k==2: dust(f,-20,5,6,1); dust(f,20,5,6,2)
        if k>=3: teacup(f,0,[94,96,97][k-3],k,[1.3,1.55,1.55][k-3]); 
        if k==3: burst(f,1,20,n=8,seed=2,c=(0,104))
        if k==5: glint(f,(20,112),6,'gold',edge='7a4a08')
        F.append(f)
    S.add('Down Tools','10 10 3 4 4 7',F,'The tools drop and somebody puts a cup of tea there. Then use the stopped time sheet. Verve 25. Anchor on the floor under the foe')
    F=[]
    courses=[(0,[(-20,20),(0,20)]),(14,[(-20,10),(-10,20),(10,10)]),(28,[(-20,20),(0,20)]),(42,[(-20,10),(-10,20),(10,10)]),(56,[(-20,20),(0,20)])]
    for k in range(9):
        f=Cv(90,120,45,14); n=[1,2,3,4,5,5,5,5,5][k]
        for j,(y,row) in enumerate(courses[:n]):
            drop_=(14 if j==n-1 and k<5 else 0)
            for x,w in row:
                if k<8: block(f,x,y+drop_,w-1,13,.45+.07*((j+int(x))%3))
        if k<4: dust(f,-28,5,5,k); dust(f,28,5,5,k+5)
        if k==5: ln(f,[(-20,71),(20,71)],2.2,'gold','7a4a08',.7); glint(f,(20,72),8,'gold',edge='7a4a08')
        if k==6: glint(f,(-18,36),5,'gold',edge='7a4a08',rot=45)
        if k==8: rocks(f,m=DK,P=[(x,y,4.4,i) for i,(x,y) in enumerate(((-24,6),(-14,16),(-4,5),(8,12),(20,6),(26,18),(-9,30),(12,34)))]); dust(f,-12,5,8,9); dust(f,16,5,7,10)
        F.append(f)
    S.add('Meant to Stay','5 5 5 5 6 8 40 40 10',F,'A wall goes up course by course. Hold the seventh and eighth while it lasts. Verve 25. Anchor on the floor in front of the party')
    F=[]
    for k in range(9):
        f=Cv(282,142,40,16); x0=26
        if k<3:
            y=[88,48,9][k]; ln(f,[(x0,118),(x0,y+10)],.8,'paper','4a3420',.6); fill(f,[(x0-6,y+10),(x0+6,y+10),(x0+7,y+6),(x0,y-8),(x0-7,y+6)],'gold',.55,'3a2004')
        if k==2: burst(f,1,18,n=8,seed=3,ramp='gold',c=(x0,3),s=(1.4,.6))
        if k>=3:
            L=[0,0,0,60,110,170,205,205,205][k]
            crk(f,(x0+L/2,3),L/2,[0,0,0,3.2,3.2,2.8,2.4,1.8,1.2][k],seed=19); ln(f,[(x0,6),(x0+L,6)],.7,'gold','7a4a08',.8)
            for i,x in enumerate((48,82,116,150,184,214)):
                a=k-3-i*.55
                if 0<=a<3.4:
                    g=np.interp(a,[0,.8,2,3.4],[.5,1,.8,.2]); crystal(f,x,2,(44+(i*13)%30)*g,10*max(g,.5),(i*13)%20-10,'stone','1a1824',(.48,.18))
                    if a<1.2: dust(f,x,5,5,i)
        F.append(f)
    S.add('Plumb Line','8 6 4 6 6 6 8 8 6',F,'A plumb bob marks the line and the floor runs along it, then up. Verve 24. Anchor at Evariste’s feet')
    F=[]
    for k in range(8):
        f=Cv(250,130,125,20); g=[.3,.7,1,1,1,1,1,1][k]; half=108*g
        for i in range(-5,5):
            x=i*22
            if abs(x+11)<=half+10: block(f,x,-8,21,9,.5 if i%2 else .4)
        if 2<=k<=5: ln(f,[(-half,3),(half,3)],[1.6,2.4,2.0,1.2][k-2],'gold','7a4a08',.8)
        if k>=3:
            for i,x in enumerate((-90,-50,-12,28,66,98)):
                t=((k-3)*.21+i*.17)%1; mote(f,x,8+t*86,1.6+2.0*math.sin(t*math.pi),6,'heal' if i%2 else 'lamp','2c7050' if i%2 else '2a645e')
        if 3<=k<=6: [chev(f,x,30+(k-3)*9,8,6,'gold','7a4a08',1.8,lv=.6) for x in(-66,0,66)]
        F.append(f)
    S.add('Foundation','6 6 6 6 8 8 10 10',F,'A course of stone is laid under everyone, and they stand steadier. Verve 28. Anchor on the floor in the middle of the party')
    F=[]
    for k in range(10):
        f=Cv(390,310,100,72); x=80
        if k<3:
            y=[112,120,96][k]; hammer_head(f,x,y,[1.6,1.8,2.1][k])
            if k<2: [glint(f,(x+dx,y+dy),r,'gold',edge='7a4a08') for dx,dy,r in((-44,24,7),(46,44,5))]
        if k==3: hammer_head(f,x,42,2.2); [streak_v(f,x+dx,232,182,3.4,'silver') for dx in(-28,0,28)]
        if k==4: hammer_head(f,x,0,2.2); burst(f,1,82,n=16,seed=21,c=(x,6),s=(1.5,.75))
        if k>=5:
            j=k-5
            if k==5: hammer_head(f,x,0,2.2); burst(f,2,90,n=16,seed=21,c=(x,8),s=(1.5,.75))
            crk(f,(x,4),[0,0,0,0,0,110,150,160,160,160][k],[0,0,0,0,0,4.4,4.4,3.4,2.4,1.4][k],seed=13)
            chips(f,(x,6),26,.6+j*.75,seed=41,sp=1.55)
            if j<4:
                for i,dx in enumerate((-74,-36,40,82,130)): 
                    if abs(dx)<44+j*40: dust(f,x+dx,6+j*5,[11,15,15,9][j]+(i%2)*3,i+j)
            for i,dx in enumerate((-60,66,108,150)):
                if 1<=j<=3: crystal(f,x+dx,2,(44,58,40,30)[i]*[0,1,.9,.5][j],10,(-dx)*.1,'stone','1a1824',(.48,.18))
        F.append(f)
    S.add('Bend Your Knees','14 12 12 4 5 8 8 8 10 14',F,'The hammer is lifted properly, once. Shake the view on the fifth drawing. Verve 100. Anchor at Evariste’s feet')
    return S.R
def torquil():
    S=Sheet()
    F=[]
    for k in range(4):
        f=Cv(120,50,86,24)
        for i,(x,y) in enumerate(((18,6),(-6,-6))):
            for j in range(3): streak(f,x-62-((k*9+j*13+i*7)%18),x-36-j*4,y+(j-1)*2.6,.9,'silver','34364a')
            arr(f,(x,y+[0,.6,0,-.6][(k+i*2)%4]),0,30,roll=k*40+i*60)
        F.append(f)
    S.add('Two, to Be Sure','3 3 3 3',F,'Two arrows, one a breath behind. Flies right. Verve 14',loop=True)
    F=[]
    stick=[(-27,-80,18),(26,-100,-18),(-17,-70,8),(19,-110,-8)]
    for k in range(7):
        f=Cv(120,130,60,14)
        if k<2: f.puffs(cloud(-26+k*12,92,[7,10][k],5,2),'steam',seed=2,edge='7c94a4',holes=[(-12,92,5)] if k else ())
        for i,(x,a,_) in enumerate(stick):
            t=k-1-i
            if t>=0:
                tip=np.array((x,1.0)); wob_=[5,-3,1.5,0,0,0][min(t,5)]; arr(f,tip,a+wob_,34,roll=i*50)
                if t==0: dust(f,x,3,4,i)
        if k>=5: ln(f,[(-27,26),(-17,30),(19,30),(26,26)],.9,'silver','34364a',.85); glint(f,(0,31),[7,4][k-5],'silver',edge='34364a')
        F.append(f)
    S.add('One Breath','10 9 3 4 6 8 8',F,'A held breath, then arrows pin the ground round the foe. Then use the stopped time sheet. Verve 25. Anchor on the floor under it')
    F=[]
    for k in range(7):
        f=Cv(286,136,212,68)
        if k==0: glint(f,(-168,0),10,'lamp'); [ln(f,arcp((-168,0),18,18,a,a+60,n=14),1.4,'lamp','2a645e',.6) for a in(30,150,270)]
        elif k<4:
            tx=[-110,-40,0][k-1]; L=[60,110,80][k-1]
            for y,w in((0,4.6),(7,1.6),(-7,1.6)): streak(f,max(-206,tx-L-24),tx-22,y,w,'lamp','2a645e')
            arr(f,(tx,0),0,34,roll=k*40)
            if k==3: burst(f,1,32,n=12,seed=6,ramp='gold',c=(4,0))
        else:
            burst(f,k-2,42,n=14,seed=6,ramp='gold',c=(4,0))
            if k==4: gleam(f,(4,0),34,'lamp',w=4)
            if k>=5: [leafshape(f,4+dx*(k-4),dy*(k-4),4,dx*9,'paper','4a3420') for dx,dy in((-16,14),(12,18),(18,-8),(-10,-16))]
        F.append(f)
    S.add('Forgive the Arrow','8 4 4 4 5 6 8',F,'One heavy shot that cannot miss. Verve 30. Anchor on the middle of the foe')
    F=[]
    q=rng(7); drops_=[(q.uniform(-84,84),q.uniform(0,1),q.integers(0,3)) for _ in range(20)]
    for k in range(8):
        f=Cv(230,198,115,16)
        if k<6: f.puffs(sum([cloud(x,148+(i%2)*4,[9,15,17,17,15,10][k]*(1.1,.85,1)[i%3],4,i,k=.62) for i,x in enumerate((-66,-33,0,33,66))],[]),'slate',seed=3,bias=.1,floor=lambda X:142+2*np.sin(X/8))
        if 2<=k<=5:
            for i,(x,o,_) in enumerate(drops_[:[0,0,8,16,20,10][k]]):
                y=136-((o+(k-2)*.37)%1)*112; arr(f,(x-6,y),-80,22,roll=i*30); ln(f,[(x-12,y+26),(x-13.6,y+36)],.8,'silver','34364a',.8)
        if k>=4:
            for i,(x,o,_) in enumerate(drops_[:[0,0,0,0,7,14,18,18][k]]):
                if k<7 or i%2: arr(f,(x,0),-80+(i%3-1)*6+((-1)**i*3 if k<6 else 0),22,roll=i*30)
            if k in(4,5): [dust(f,x,3,4,i) for i,(x,_,_) in enumerate(drops_[::4])]
        F.append(f)
    S.add('Weather Report','6 6 5 5 5 6 8 10',F,'Dry, with arrows later. Verve 28. Anchor on the floor in the middle of the foes')
    def candle(f,x,lit,k):
        fill(f,[(x-4,14),(x+4,14),(x+4,32),(x-4,32)],'paper',.75,'4a3420'); ln(f,[(x-2,17),(x-2,29)],1.0,'paper',None,.98); fill(f,[(x-9,8),(x+9,8),(x+6,14),(x-6,14)],'gold',.45,'3a2004'); ln(f,[(x,32),(x,36)],.8,'soot','0a080e',.2)
        if lit: flame(f,x,39,3.6,13+(k%2)*2,[2,-2][k%2])
    F=[]
    for k in range(9):
        f=Cv(260,130,130,14); n=[0,1,2,3,4,5,5,5,5][k]
        for i,x in enumerate((-92,-46,0,46,92)):
            if k<8: candle(f,x,i<n,k+i)
            if i==n-1 and k<=5: glint(f,(x,52),9,'gold',edge='7a4a08')
            if k>=6:
                for j in range(3): t=((k-6)*.25+j*.33+i*.13)%1; mote(f,x+13*math.sin(j*3+i),30+t*66,1.6+1.8*math.sin(t*math.pi),6,'lamp','2a645e')
            if k==8: flame(f,x,20,2.6,9,2)
        F.append(f)
    S.add('Grace Before Meals','6 6 6 6 6 10 10 10 12',F,'Candles light one by one, then warmth for everyone. Play when the chant ends. Verve 30. Anchor on the floor in the middle of the party')
    F=[]
    q=rng(17); post=[(q.uniform(0,1),q.uniform(-1,1),q.uniform(-25,25)) for _ in range(22)]
    for k in range(11):
        f=Cv(344,196,40,24); tgt=np.array((196,56.))
        if k<8:
            for i,(o,v,a) in enumerate(post):
                t=k*.16-o*.55
                if t<0 or t>1.0: continue
                p=np.array((6,66.))*(1-t)+tgt*t+np.array((0,v*62*math.sin(t*math.pi)))
                envelope(f,p[0],p[1],a*math.cos(t*6+i)*1.5+v*24*(1-t),(.85,1.25,1.05)[i%3])
                if t>.12: streak(f,p[0]-24,p[0]-11,p[1]-v*6,.9,'paper','4a3420')
        if k==0: glint(f,(8,66),9,'gold',edge='7a4a08')
        if k in(6,7): burst(f,k-5,34,n=12,seed=9,ramp='gold',c=tuple(tgt))
        if k>=8:
            j=k-8; burst(f,j+2,56,n=16,seed=10,ramp='gold',c=tuple(tgt))
            if j==0: gleam(f,tuple(tgt),44,'lamp',w=4.4)
            for i,(o,v,a) in enumerate(post[:14]):
                d=26+j*20+o*16; p=tgt+pol(d,i*26+10); p[1]-=j*j*9
                if p[1]>5: envelope(f,p[0],p[1],a*2+j*40,.85)
        F.append(f)
    S.add('Letters to Elodie','10 6 6 6 6 6 6 8 8 10 14',F,'Every letter that was never sent goes at once. Verve 100. Anchor at Torquil’s feet')
    return S.R
ALL=dict(zenobia=zenobia,briska=briska,evariste=evariste,torquil=torquil)
