"""Bollard Bull: an old walrus that has slept on the quay so long that boats are moored to him. He has kept the ropes, and one of the floats."""
from tide import *
def hidep(l,q,n): v=noise(q,.16,2); r=l+(v-.5)*.16+(noise(q,.8,3)-.5)*.10; return r,[]
WAL=Mat('24161a 46292a 6e463e 976a56 bf957a e2c6a4',pat=hidep,bias=.02); WAL2=Mat('24161a 46292a 6e463e 976a56 bf957a e2c6a4',bias=0); PINK=Mat('5a2a2c 8c4a44 b87464 dca48c',bias=.05); PAD=Mat('5c4438 947660 c8aa8c ecd8b8 fff4dc',bias=.08); TUSK=Mat('6a5236 a88c5c dcc48c f8ecc4 fffdf0',bias=.10,gloss=.3); HAWS=Mat('3c2612 6c4a20 a47c38 d4ae5c f4dc94',bias=.04); FLR=Mat('5a1216 a02420 dc4a30 ff9468',gloss=.3,bias=.10); FLW=Mat('8a8078 ccc2b0 f6eedc fffff4',gloss=.3,bias=.10); BRI=Mat('4a3a30 a89070 f0e2c0',bias=.15)
def lay(l,q,n):
    a=np.arctan2(q[:,1],q[:,0]); rad=np.hypot(q[:,0],q[:,1]); b=np.arctan2(q[:,2],rad-15); return l-.24*(((a*8+b*1.0)%1.6)<.45)
P0=dict(x=0,roll=0,rise=0,lean=0,hp=0,hy=0,hr=0,FN=(0,0),FF=(0,0),jaw=0,eye='open',tail=0,back=0,float=0,wind=(-1,-1,0),nk=0,flat=0,breath=0,fN=None,fF=None,rump=0,trail=0)
def lie(p,root,ang):
    """swing a point of a tusk forward about its root"""
    c,sn=math.cos(math.radians(ang)),math.sin(math.radians(ang)); x,y=p[0]-root[0],p[1]-root[1]; return (root[0]+x*c-y*sn,root[1]+x*sn+y*c,p[2])
def bull(p):
    """rise lifts the chest, lean pushes it forward, back moves the hips, fN/fF place the flippers"""
    q=dict(P0); q.update(p); n=N(); W=n.at((q['x'],0,0),I3 if not q['roll'] else I3); ro=q['roll']
    if ro: W=n.at((q['x'],23,0),rx(ro)).at((0,-23,0))
    ri,le,b,fl,br=q['rise'],q['lean'],q['back'],q['flat'],q['breath']; g=W.grp()
    ru=q['rump']; tail=A(-48+b,6+ru*.7,0); hip=A(-33+b,15-fl*3+ru,0); bel=A(-13+b*.6+le*.2,22+ri*.25-fl*7+ru*.55,0); che=A(8+le*.6,33+ri*.75-fl*14,0); nk=A(17+le*.9,49+ri+q['nk']-fl*26,0); hd=A(26+le*1.1,60+ri*1.12+q['nk']*1.3-fl*37,0)
    W.chain([tail,hip,bel,che,nk],[5.5,14.5,20.5+br,19.5+br,14.6],WAL,5,g); W.ell(che+A(3,-10+fl*4,0),(16,15-fl*4,17.5),WAL,4,g); W.ell(hip+A(4,-4,0),(18,11,17),WAL,4,g); W.ell(bel+A(2,-9+fl*4,0),(21,12.5-fl*2,19.5),WAL,4,g)
    # rolls of the neck, cut by old rope
    ax=nrm(hd-che); R=frame(ax,A(0,1,0)); K=W.at(che*.42+nk*.58,frame(ax,A(0,1,0)))
    for i,(u,rr) in enumerate(((-4.6,19.2),(-.4,18.7),(3.8,18.1))): K.ring((u,0,0),(1,.10*(i-1),.05),rr-.6,2.5,HAWS.w(lambda l,qq,nn:l-.26*(((np.arctan2(qq[:,2],qq[:,1])*7+qq[:,0]*.9)%1.9)<.5)),1.0,.4)
    fr=A(math.cos(1.0),0,math.sin(1.0)); kp=K.P((1.0,-7.5,18.0)); n.ell(kp,3.9,HAWS); wd=A(*q['wind']); fp=kp+A(3+q['float']*7,-13+abs(q['float'])*3,3.5)+wd; fp=A(fp[0],max(fp[1],8.0),fp[2]); n.curve([kp,(kp+fp)/2+A(-1,0,1.5),fp+A(0,4,0)],1.0,1.0,HAWS,6); F=n.at(fp,rz(-10+q['float']*34)); F.ell((0,0,0),(6.4,7.2,6.4),FLR.w(lambda l,qq,nn:(l,[(np.abs(qq[:,1])<2.1,FLW)])),0); F.cone((0,7,0),(0,9,0),1.6,1.4,IRON); e1=kp+A(-5,-7,3)+wd*.6; e2=kp+A(-6,-16,3.6)+wd*1.6; n.curve([kp,A(e1[0],max(e1[1],3.0),e1[2]),A(e2[0],max(e2[1],2.0),e2[2])],1.3,1.6,HAWS,6)
    # head
    H=W.at(hd,ry(-q['hy'])@rz(q['hp'])@rx(q['hr'])); g=H.grp(); H.ell((-1,1,0),(11.5,10.6,10.8),WAL,3,g); H.ell((-7,-5,0),(11,11,12),WAL,4,g); j=H.at((4,-6,0),rz(-q['jaw'])); j.ell((3,-1.6,0),(6.6,3.4,5.6),WAL2,1)
    if q['jaw']>5: j.ell((4,.8,0),(5.8,2.4,4.6),MOUTH,.3)
    for z in(1,-1):
        T=[(9.6,-5.5,5.2*z),(12.0,-15,6.0*z),(12.4,-25 if z>0 else -17,5.2*z),(11.2,-32 if z>0 else -19,4.0*z)]
        # a head held low lays its tusks forward, so they never go into the ground
        for lay in range(0,111,3):
            U=[lie(t,T[0],lay) for t in T]
            if min(H.P(t)[1] for t in U)>2.6: break
        H.curve(U,2.9,1.0 if z>0 else 2.3,TUSK,8,.4)
        if z<0: H.ell(lie((11.3,-19.2,-4.2),T[0],lay),2.7,BRASS)
        H.ell((9.8,-2.6,4.6*z),(6.0,5.6,5.8),PAD,1.2,g if 0 else n.S.g+1000); [H.cone((13.2,-1-2.2*k,(6.6-k*.8)*z),(18.4-k*.4,-3.6-2.9*k,(10.4-k)*z),.62,.25,BRI) for k in(0,1,2)]
        [H.stamp((14.6-abs(v)*.2,-1.6-2.0*u,(4.4+v)*z),(1,-.1,.5*z),['k'],{'k':'6a4436'},tol=5) for u,v in((0,0),(1,1.4),(1,-1.4))]
        E={'open':['kkk','kwk'],'angry':['kk.','.kkk','.kwk'],'shut':['...','kkkk'],'wide':['www','wkw','wkw']}[q['eye']]; H.ell((6.4,4.6,7.4*z),(2.6,2.3,2.4),WAL2,.8); H.stamp((8.4,5.0,8.6*z),(.6,.2,.75*z),E,{'k':'140c10','w':'fff4dc'},tol=6); H.curve([(8.6,8.4,4.6*z),(7.6,8.4,7.4*z),(4.8,7.6,9.4*z)],1.2,1.0,WAL2,4)
    H.ell((13.6,1.4,0),(2.2,1.7,3.4),DARK,.4)
    # flippers
    for z,f,o in((1,q['fN'],q['FN']),(-1,q['fF'],q['FF'])):
        sh=W.P(che+A(4,-5,13.5*z)); f=A(20+le*.6+o[0],2.4+o[1],23*z) if f is None else A(*f); f=f+A(q['x'],0,0) if not ro else W.P(f); el=(sh+f)/2+A(-7,3,5*z); g2=n.grp(); n.chain([sh,el,f],[8.2,6.2,4.2],WAL2,2.5,g2)
        if q['trail']: el=(sh+f)/2+A(0,1,7*z)
        d=nrm(f-el); d=nrm(A(d[0]+.7,min(d[1],-.05)*.35 if o[1]<6 and q['fN' if z>0 else 'fF'] is None else d[1],d[2])); P=n.at(f,basis(d,A(-d[1],d[0],0) if abs(d[1])<.8 else A(1,0,0))); 
        if q['trail']: d=nrm(A(-1,-.04,.42*z))
        P=n.at(f,frame(d,A(0,1,0) if abs(d[1])<.8 else A(1,0,0)))
        for k in range(5): a=math.radians(-34+k*17); P.cone((-1,0,0),(11.5*math.cos(a),0,11.5*math.sin(a)),3.0,1.5,WAL2,1.6,g2); P.cone((11.0*math.cos(a),.5,11.0*math.sin(a)),(12.8*math.cos(a),.3,12.8*math.sin(a)),1.0,.6,PAD)
    tw=q['tail']
    for z in(1,-1):
        T=W.at(tail+A(-2,-1,4*z),rz(tw)@ry(180+20*z)); g3=n.grp()
        for k in range(4): a=math.radians(-26+k*17); T.cone((-2,0,0),(15*math.cos(a),(-3 if not tw else 0),15*math.sin(a)),3.8,1.6,WAL2,1.8,g3)
    return n
C=dict(yaw=36,pitch=12,size=(216,160),foot=(110,20),zoom=1.0); D=lambda **k:render(bull(k),**C)
def rows():
    idle=[D(eye='shut',hp=-4),D(breath=1.4,rise=1.6,eye='shut',hp=-2,float=.08),D(breath=2.2,rise=2.4,hp=3,hy=10,float=.16),D(breath=.8,rise=.8,eye='shut',hp=-3,float=.06)]
    mv=[D(FN=(13,10,0),FF=(-4,0,0),rise=7,lean=1,hp=5),D(FN=(10,0,0),FF=(12,9,0),rise=1,lean=8,back=2,hp=-6,float=.2),D(FN=(-3,0,0),FF=(10,0,0),rise=-6,lean=6,back=11,hp=-10,tail=14,float=.35),D(FF=(-4,0,0),rise=4,lean=-2,back=4,float=.15)]
    w1=[D(rise=10,lean=-4,hp=8,eye='angry'),D(rise=22,lean=-9,hp=20,jaw=14,eye='angry',fN=(28,30,25),fF=(26,34,-23),float=.4),D(rise=26,lean=-11,x=-3,hp=27,jaw=24,eye='angry',fN=(28,47,26),fF=(26,51,-24),float=.55)]
    a1=[D(rise=10,lean=10,x=6,hp=2,jaw=10,eye='angry',fN=(40,24,26),fF=(38,28,-24),float=.9,wind=(-8,10,0)),D(rise=-16,lean=17,back=6,x=8,hp=-24,eye='shut',FN=(12,0,5),FF=(10,0,-5),tail=20),D(rise=-14,lean=15,back=5,x=8,hp=-20,breath=1.6,FN=(11,0,4),FF=(9,0,-4),tail=10),D(rise=-4,lean=8,x=4,hp=-6)]
    w2=[D(rise=-9,lean=-4,back=3,rump=6,hp=-12,eye='angry',tail=16),D(rise=-17,lean=-9,x=-5,rump=17,hp=-8,eye='angry',tail=36,FN=(12,0,3),FF=(10,0,-3),float=.2),D(rise=-19,lean=-11,x=-8,rump=22,hp=2,jaw=13,eye='angry',tail=46,FN=(15,0,4),FF=(13,0,-4),float=.35)]
    a2=[D(flat=.55,lean=16,x=3,hp=16,eye='angry',trail=1,fN=(-6,5,27),fF=(-8,6,-27),wind=(-5,3,0),float=.6,rump=7),D(flat=.75,lean=20,x=9,hp=23,jaw=9,eye='angry',trail=1,fN=(-19,5,29),fF=(-21,6,-29),wind=(-7,5,0),float=1.0,tail=18,rump=3),D(flat=.75,lean=20,x=11,hp=19,jaw=4,eye='angry',trail=1,fN=(-17,3.4,30),fF=(-19,4,-30),wind=(-7,2,0),float=.6,tail=-6),D(flat=.2,lean=8,x=5)]
    hit=[D(rise=12,lean=-14,x=-9,hp=30,hy=-18,jaw=20,eye='wide',float=-.9,wind=(5,8,0),fN=(14,16,26),tail=22)]
    sg=[D(rise=-6,lean=4,hp=-18,hr=18,hy=16,eye='shut',jaw=8),D(rise=-3,lean=2,hp=-10,hr=-18,hy=-16,eye='shut',jaw=13)]
    de=[D(rise=-7,hp=-14,eye='wide',jaw=12,float=.5),D(flat=.7,hp=-3,eye='shut',jaw=6,fN=(30,3,30),fF=(28,3,-30),float=.2),D(flat=1,hp=-2,eye='shut',fN=(34,2.4,31),fF=(30,2.4,-31))]
    return [('Idle','dozes with one eye on the boats',idle,'18 16 22 16'),('Move','heaves himself along',mv,'10 10 10 10'),('Warning 1','rears up',w1,'8 10 16'),('Attack 1','falls on you',a1,'4 14 10 10'),('Warning 2','braces, tail up',w2,'9 10 16'),('Attack 2','belly slide, tusks first',a2,'5 8 9 14'),('Hit','',hit,'28'),('Held in time','',[held(a1[0])],'hold'),('Staggered','head swimming',sg,'18 18'),('Defeated','goes back to sleep',de,'10 12 hold')]
if __name__=='__main__': run('bollard-bull','Bollard Bull',SUB,rows,C,how='an old walrus with half the quay still tied to him. He rears up and falls on whoever stands in front. Second attack: he braces with his tail up, then slides along the Battle Line on his belly, tusks first. Beaten, he flops down and goes back to sleep.',effects='a ring of sand or spray where he lands, and a skid of spray behind the slide.',move=-1.2,fx=455,rough='the mooring ropes on his neck read as a wide collar.')
