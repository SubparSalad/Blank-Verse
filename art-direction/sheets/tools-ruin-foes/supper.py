"""Cold Supper: a table laid for guests who never came. Now it has got up to look for them. The covered dish is its head, the carving set its horns."""
from ruin import *
CLTH=Mat('5c6478 8c94a4 bcc2c8 e2e4e0 fdfbf2',bias=.06); HEM=Mat('5a2030 943444 c85c5c ec9c88',bias=.06); SILV=Mat('26303e 4c5a6c 8494a4 c0ccd4 eef6f6 ffffff',gloss=.6,bias=.04); OAK=Mat('24120c 42241a 683c26 90583a b88458',pat=lambda l,q,n:l+(noise(q*np.array((.3,1.4,1.4)),.8,2)-.5)*.24); EMB=Mat('d84c14 ff9c28 ffe070',bias=.5,gain=.5,glow=1); CHN=Mat('6a7084 a4acb8 d8dcdc fdfcf6',gloss=.4,bias=.1); WINEG=Mat('5a1024 942038 d05060 ffb0b0',gloss=.7,bias=.1); GLS=Mat('6c94a0 a8ccd0 e0f4f0 ffffff',gloss=.8,bias=.12); BREAD=Mat('5a2c10 94541c cc8c3c f0c474',bias=.05); GRP=Mat('3a1440 683070 9c5c9c d0a0c8',gloss=.5,bias=.05); APP=Mat('5a1014 a02820 dc5838 ffb078',gloss=.5,bias=.05)
def cloth(l,q,n): return l+(noise(q*np.array((1,.2,1)),.35,3)-.5)*.10
CL2=CLTH.w(cloth)
def table(p):
    """feet FN FF HN HF as (forward, lift); lid opens the dish; hy hp: head turn and nod; fl: how the cloth flies"""
    q=dict(x=0,y=0,pitch=0,roll=0,yaw=0,FN=(0,0),FF=(0,0),HN=(0,0),HF=(0,0),lid=24,hp=0,hy=0,hx=0,eye='open',fl=(0,0),drop=0,things=1,cs=0,H=37); q.update(p); n=N(); T=n.at((q['x'],q['H']+q['y'],0),ry(-q['yaw'])@rz(q['pitch'])@rx(q['roll'])); LX,LZ=29,15
    T.box((0,0,0),(LX,1.8,LZ),.8,OAK); T.box((0,-3.6,0),(LX-3,2.4,LZ-3),.6,OAK)
    # turned legs with claw feet and a knee
    for k,sx,sz in(('FN',1,1),('FF',1,-1),('HN',-1,1),('HF',-1,-1)):
        root=T.P((sx*(LX-6),-4,sz*(LZ-4.5))); f=q[k]; ft=A(q['x'],0,0)+ry(-q['yaw'])@A(sx*(LX-5)+f[0],0,sz*(LZ-3))+A(0,f[1]+3.0,0); kn,ft=ik(root,ft,16,17,A(sx*1.0,.1,sz*.12)); m=OAK if sz>0 else OAK.w(None,bias=-.05); g=n.grp(); d=nrm(kn-root)
        n.cone(root,root+d*5,4.4,4.2,m,.8,g); n.ell(root+d*8,(4.6,4.6,4.6),m,.6,g); n.cone(root+d*10,kn,2.8,3.4,m,.8,g); n.ell(kn,(3.8,3.8,3.8),m,1,g); d=nrm(ft-kn); n.cone(kn,ft-d*3,3.4,2.0,m,.8,g); n.ring(ft-d*4,d,2.6,1.0,BRASS); n.ell(ft,(3.6,3.0,3.4),BRASS,.6); [n.cone(ft+A(1,-.2,z),ft+A(4.8,-1.6,z*1.5),1.3,.6,BRASS,.4) for z in(-1.8,0,1.8)]
    # the cloth: four falls with folds and a red hem
    fx,fy=q['fl']; top=2.6
    T.box((0,top-.3,0),(LX+1.4,1.0,LZ+1.4),.9,CL2)
    def fall(P0,P1,out,L,cnt,seed):
        P0,P1,out=A(*P0),A(*P1),A(*out); rg=np.random.default_rng(seed); G=[]; ph=rg.uniform(0,6)
        for i in range(5):
            t=i/4; row=[]
            for j in range(cnt):
                u=j/(cnt-1); w=math.sin(u*math.pi*(cnt-1)*.62+ph); c=P0*(1-u)+P1*u; dn=T.R.T@A(0,-1,0); fly=T.R.T@A(fx,fy,0)
                row.append(c+out*(1.0+(1.4+2.2*t)*(.5+.5*w)*t)+dn*L*t*(1-.16*(w<0))+fly*t*t)
            G.append(row)
        g=T.grp(); T.sheet(G[:4],.8,CL2,.4,g); T.sheet(G[3:],.95,HEM,.4)
    fall((-LX-1,top,LZ+1),(LX+1,top,LZ+1),(0,0,1),15,13,1); fall((-LX-1,top,-LZ-1),(LX+1,top,-LZ-1),(0,0,-1),15,13,2); fall((LX+1,top,LZ+1),(LX+1,top,-LZ-1),(1,0,0),13,8,3); fall((-LX-1,top,LZ+1),(-LX-1,top,-LZ-1),(-1,0,0),15,8,4)
    # the dish and its cover
    H=T.at((LX-10+q['hx'],top+1.4,0),ry(-24-q['hy'])@rz(q['hp'])); H.ell((2,1.4,0),(16.5,1.7,14.5),SILV,0); H.ring((2,1.8,0),(0,1,0),15,1.2,SILV,1.08); H.ell((2,2.2,0),(12.4,2.4,11.4),VOID)
    if q['eye']!='gone':
        e=H.at((9.6,5.4,0)); L_=q['lid']; H.ell((2,4.4,0),(10,4.6,9.6),VOID,0)
        for z in(1,-1): e.ell((2.4,.2+L_*.055,4.7*z),(1.6,{'open':2.6,'angry':2.3,'wide':3.4,'shut':.7}[q['eye']],3.0),EMB); 
        if q['eye']=='angry': [e.at((3.0,2.6+L_*.055,4.7*z),rx(-26*z)).box((0,0,0),(1.6,1.0,3.8),.3,VOID) for z in(1,-1)]
        if q['eye']!='shut': H.glow((18,5,0),18,.7,AMBC)
    L=H.at((-9.8,2.6,0),rz(q['lid'])); L=L.at((11.8,0,0)); g=L.grp(); L.ell((0,1.2,0),(13.2,13.4,12.2),SILV.w(lambda l,qq,nn:(np.where(np.abs(qq[:,1]-6.2)<.55,l-.22,l),[(qq[:,1]<.2,VOID)])),0,g); L.ring((0,.8,0),(0,1,0),12.9,1.4,SILV,1.06); L.ell((0,15.4,0),(2.6,2.2,2.6),SILV,.8); L.ell((0,18.6,0),(2.3,2.4,2.3),BRASS,.5)
    # horns: carving knife and fork, stuck through the handles
    for z in(1,-1):
        h=H.at((4,5.2,12.6*z),ry(-20*z)@rz(26)@rx(-16*z)); h.cone((-5,0,0),(3,0,0),1.9,2.2,OAK,.4); h.ring((3.4,0,0),(1,0,0),2.1,.8,BRASS)
        if z>0: h.plate((4,0,0),I3,[(0,-1.9),(17,-1.6),(23,2.4),(16,2.6),(0,1.9)],.55,.3,STEEL)
        else: h.cone((4,0,0),(11,.3,0),1.1,1.3,SILV); [h.chain([(11,.3,0),(13,.6,o),(22,2.0,o*1.1)],[1.2,1.0,.4],SILV,.4) for o in(-1.9,1.9)]
    if q['things']:
        s=q['cs']
        c=T.at((-3,top+1,-6),rz(s)); c.cone((0,0,0),(0,1.6,0),4.6,3.2,BRASS,.5); c.cone((0,1,0),(0,13,0),1.5,1.2,BRASS,.5); c.ell((0,6,0),(2.2,1.6,2.2),BRASS,.6)
        for z in(-6.4,0,6.4): c.curve([(0,9,0),(0,8.2,z*.6),(0,12+(z==0)*3,z)],1.1,1.0,BRASS,6); b=12.6+(z==0)*3; c.ell((0,b,z),(2.6,1.1,2.6),BRASS); c.cone((0,b+1,z),(0,b+9,z),1.7,1.7,WAXC,.3); c.cone((0,b+10.4,z),(-.2*s*.2,b+15,z),1.9,.4,FLAM2) if q['things']!=2 else c.cone((0,b+9,z),(.2,b+11.6,z),.5,.4,DARK)
        if q['things']!=2: c.glow((0,26,0),24,.5,AMBC)
        f=T.at((-17,top+1,2),rz(s*.7)); f.cone((0,0,0),(0,2.4,0),4.2,2.4,CHN,.5); f.ell((0,4.6,0),(7.6,2.0,7.2),CHN); [f.ell((x,y+1.6,z),(2.7,2.6,2.7),m) for x,y,z,m in((-2.8,5.6,2.6,APP),(2.8,5.8,1.6,APP),(0,5.8,-3,BREAD),(.4,9,.8,APP))]; [f.ell((3.6+math.cos(i*2)*2,4.6-i*.8,5.6+math.sin(i*2)*1.4),(1.5,1.5,1.5),GRP) for i in range(6)]
        w=T.at((2,top+1,10),rz(-s)); w.cone((0,0,0),(0,.8,0),2.6,2.0,GLS,.3); w.cone((0,.6,0),(0,5,0),.7,.7,GLS,.3); w.ell((0,8.2,0),(2.9,3.6,2.9),WINEG); w.ring((0,11,0),(0,1,0),2.3,.6,GLS)
    return n
WAXC=Mat('6a5444 94785c c0a47c e0cca0 f4e8c8',bias=.02); FLAM2=Mat('c8400c f07818 ffae30 ffe27a',bias=.22,gain=.75,glow=1)
C=dict(yaw=34,pitch=14,size=(216,156),foot=(104,26),zoom=1.0)
def rows():
    D=drawer(table,C)
    idle=[D(),D(y=-.8,lid=28,cs=1),D(y=-1.4,lid=32,cs=0,eye='open'),D(y=-.7,lid=27,cs=-1)]
    g=[dict(FN=(14,2),FF=(16,6),HN=(-10,0),HF=(-14,4),pitch=5,y=2),dict(FN=(12,0),FF=(6,0),HN=(2,8),HF=(-2,10),pitch=-3,y=1),dict(FN=(-6,0),FF=(-10,2),HN=(14,6),HF=(12,4),pitch=-8,y=0),dict(FN=(-12,6),FF=(-6,9),HN=(6,0),HF=(10,0),pitch=3,y=2)]
    mv=[D(fl=(-7,3),cs=(5,-3,-6,3)[i],lid=(20,32,24,36)[i],**g[i]) for i in range(4)]
    w1=[D(pitch=-4,hp=-6,eye='angry',FN=(6,0),FF=(6,0),y=-3),D(pitch=-9,hp=-10,eye='angry',lid=26,FN=(-8,9),FF=(10,0),HN=(-4,0),HF=(-4,0),x=-5,y=-4,cs=-4),D(pitch=-11,hp=-12,eye='angry',lid=30,FN=(-12,3),FF=(10,0),HN=(-4,0),HF=(-4,0),x=-7,y=-5,cs=-5,fl=(-2,0))]
    a1=[D(pitch=-6,hp=-12,eye='angry',x=4,FN=(14,6),FF=(17,8),HN=(-13,0),HF=(-15,0),fl=(-10,5),cs=8),D(pitch=-15,hp=-6,eye='angry',lid=17,x=13,y=-3,FN=(-4,0),FF=(2,0),HN=(-13,8),HF=(-15,10),fl=(-16,9),cs=12),D(pitch=-13,hp=-4,eye='angry',lid=17,x=14,y=-3,FN=(-4,0),FF=(2,0),HN=(-11,4),HF=(-13,6),fl=(-8,4),cs=4),D(pitch=0,x=6,lid=22,FN=(4,0),FF=(2,0),HN=(-4,0),HF=(-6,0),cs=-4)]
    w2=[D(pitch=5,eye='angry',lid=20,HN=(4,0),HF=(4,0),y=-1),D(pitch=19,eye='wide',lid=34,hp=4,FN=(2,14),FF=(6,18),HN=(6,0),HF=(6,0),x=-5,y=3,cs=9),D(pitch=22,eye='wide',lid=42,hp=6,FN=(4,18),FF=(8,23),HN=(6,0),HF=(6,0),x=-6,y=4,cs=11)]
    a2=[D(pitch=5,eye='angry',lid=20,FN=(8,6),FF=(9,8),HN=(4,0),HF=(4,0),x=2,cs=-8),D(pitch=-17,eye='angry',lid=70,hp=-4,FN=(4,0),FF=(7,0),HN=(-6,14),HF=(-8,18),x=8,y=0,fl=(8,11),cs=-13),D(pitch=-14,eye='angry',lid=62,hp=-4,FN=(4,0),FF=(7,0),HN=(-6,9),HF=(-8,12),x=8,y=0,fl=(5,4),cs=-8),D(pitch=-2,x=3,lid=18,HN=(-2,0),HF=(-2,0),cs=4)]
    hit=[D(pitch=14,roll=-8,eye='wide',lid=52,x=-8,hy=-12,FN=(8,12),FF=(12,16),HN=(2,0),HF=(4,0),fl=(9,7),cs=17)]
    sg=[D(y=-7,pitch=-7,roll=5,eye='shut',lid=6,FN=(12,0),FF=(9,0),HN=(-9,0),HF=(-7,0),cs=6,things=2),D(y=-8,pitch=-8,roll=-5,eye='shut',lid=9,FN=(12,0),FF=(9,0),HN=(-9,0),HF=(-7,0),cs=-6,things=2)]
    de=[D(pitch=-20,y=-13,eye='wide',lid=40,FN=(16,0),FF=(12,0),HN=(-4,0),HF=(-6,0),cs=-14,x=3,fl=(6,6),things=2),D(pitch=-13,y=-23,eye='shut',lid=8,FN=(23,0),FF=(21,0),HN=(-20,0),HF=(-22,0),cs=-10,things=2,fl=(0,6)),D(pitch=-2,y=-28,eye='gone',lid=0,FN=(28,0),FF=(26,0),HN=(-29,0),HF=(-27,0),cs=0,things=2,fl=(0,10))]
    return [('Idle','the dish breathes',idle,'16 12 16 12'),('Run','',mv,'5 5 5 5'),('Warning 1','paws the ground, knife and fork down',w1,'8 9 13'),('Attack 1','charges',a1,'5 14 6 9'),('Warning 2','rears up on two legs',w2,'8 10 14'),('Attack 2','bucks and throws the supper (plates fly as a separate effect)',a2,'4 14 7 9'),('Hit','',hit,'28'),('Held in time','',[H(w2[2])],'hold'),('Staggered','candles out',sg,'16 16'),('Defeated','kneels, lies down, and is laid again',de,'9 11 hold')]
if __name__=='__main__': run('cold-supper','Cold Supper','Haunted foe',rows,C,move=-2.2,fx=520,
    fight='A bull made of furniture. It charges the whole length of the line and cannot turn, so step off with Line Break and hit it as it passes. The plates it throws land in three places, near, middle and far, and break into something you can pick up and eat.',
    effects='- three plates, a spoon and a bread roll in the air (Attack 2, drawing 2), then breaking\n- scuffed dust under the front foot (Warning 1)\n- candle light')
