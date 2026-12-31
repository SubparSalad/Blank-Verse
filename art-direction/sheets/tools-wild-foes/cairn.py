"""Cairn Marmot: a fat mountain marmot that keeps a cairn of flat stones on its head. The pile is its pride, its shield and its ammunition."""
from wild import *
def pb(l,q,n): r=l+(noise(q*[.9,.3,.9],1,3)-.5)*.24; return r,[]
FUR=Mat('1c1418 3c2a28 63493c 8e6e56 b99a78 e2cba4',pat=pb); BACK=fur('14131a 2a2a34 474650 6c6a72 9a968e ccc6b4',.13); GING=fur('3e1c12 74381c a85a2a d08444 efb878 fbe0ac',.10,bias=.04); DK=fur('0c0a10 1a161c 2e282e 4a4246 6e6462',.06); CHEEK=fur('6a5a50 a08e7c cfbfa4 f0e6cc fffbea',.06,bias=.05); TOOTH=Mat('b08a4c e8cf8c fff6d0',bias=.2)
def ps(sd):
    def p(l,q,n): v=fbm(q,.24,sd); return l+(v-.5)*.34+(noise(q,1.1,sd+2)-.5)*.10-.12*(cracks(q,.10,sd)<.5),[((n[:,1]>.35)&(fbm(q,.16,sd+9)>(.56 if sd in(4,1) else 2)),LICH)]
    return p
LICH=Mat('4e5226 7a7e34 a8a650 d4cc80',bias=.05); ST=[Mat(r,pat=ps(i*3+1),bias=-.07) for i,r in enumerate(('141a26 263444 3e5264 607a88 90a6a8 c6d0c4','2a161a 4e2c2a 7c4a3c a87054 cc9c78 ecccA4','1e2024 3c3e42 62645e 8e8e7e bcbaa0 e8e4cc','1c1a26 353442 555464 7c7a88 a8a4aa d4cec8','4a4448 7e7670 b0a694 dcd2b8 f8f0d8 fffef0'))]
STEM=Mat('1e3a22 3a6432 6a9444',bias=.1); PET=Mat('2a2a7c 4656bc 7a90ec c0d0ff',bias=.15)
SZ=[(14,4.6,12),(11.2,3.9,10),(12.0,3.3,9.6),(8.4,3.5,7.6),(5.6,3.0,5.2)]
def stone(n,c,i,R=I3,k=1.):
    a,b,d=SZ[i]; F=n.at(c,R); g=n.grp(); r=np.random.default_rng(i+4); F.box((0,0,0),(a*.86*k,b*k,d*.86*k),b*.92*k,ST[i],0,g); F.ell((a*.22*k,.3,d*.1*k),(a*.84*k,b*1.02*k,d*.92*k),ST[i],2,g); F.ell((-a*.4*k,-.3,-d*.1*k),(a*.62*k,b*.92*k,d*.8*k),ST[i],2,g)
    if i==4:
        for x,z,h in((1.2,.6,5.4),(-1.6,1.4,4.2)): F.cone((x*.4,2,z),(x,h,z),.5,.4,STEM); [F.ell((x+1.3*math.cos(t),h+.7,z+1.3*math.sin(t)),(1.1,.9,1.1),PET) for t in np.linspace(0,6.28,5,False)]
    return F
P0=dict(x=0,hy=11,a=86,hp=0,hy_=0,fN=(4,0),fF=(3,0),hN=None,hF=None,n=5,sway=0,sw0=0,top=None,mouth='shut',eye='open',tail=0,roll=0,held=None,loose=None,stack=True,puff=0,squash=0)
def marmot(p):
    q=dict(P0); q.update(p); n=N(); W=n.at((q['x'],0,0),rx(q['roll'])); a=q['a']; hip=A(0,q['hy'],0); ax=pol(a,1); fw=pol(a-90,1); g=W.grp(); X=basis(ax,(0,0,1)); Z=W
    P=lambda u,v,z=0:hip+ax*u+fw*v+A(0,0,z)
    Z.ell(P(1,0),(12.6,12.8,13.2),FUR,3,g,X); Z.ell(P(12,.6),(12.0,10.8,11.6),FUR,4,g,X); Z.ell(P(21,1.0),(8.4,8.4,9.4),FUR,3,g,X)
    Z.ell(P(3,5.2),(10.5,9.0,10.0),GING,1.5,None,X); Z.ell(P(14,4.2),(10.2,7.6,8.8),GING,1.5,W.S.g,X); Z.ell(P(9,-4.6),(16,9.4,11.2),BACK,1.5,None,X)
    # tail
    t=rot2(pol(a+118,1),q['tail']); tb=P(-4,-10); W.chain([tb,tb+t*7,tb+rot2(t,-16)*14+A(0,.6,0)],[3.4,4.4,2.6],BACK,1.6); locks(W,[(tb+t*11,rot2(t,-16)+A(0,0,k*.4),6.5,2.4) for k in(-1,0,1)],DK,3)
    # head
    hc=P(29,3.4); h=N(n.S,W.P(hc),ry(-q['hy_'])@rz(q['hp'])); g=h.grp(); pf=q['puff']; h.ell((0,0,0),(9.4,8.2,8.8),FUR,2,g); h.ell((6.2,-1.8,0),(5.4,4.6,5.2),FUR,2,g); h.ell((-3.6,2.2,0),(6.6,6.6,7.8),BACK,1.5,h.grp())
    for z in(1,-1):
        h.ell((5.0,-3.4,4.8*z),(4.4+pf,4.0+pf,3.6+pf),CHEEK,1.0); e=(-2.6,6.0,7.0*z); h.ell(e,(2.0,3.0,2.4),FUR if z>0 else BACK); h.ell((-1.9,6.0,7.9*z),(1.3,1.9,1.4),DK)
    h.ell((11.6,-.3,0),(1.6,1.4,2.0),DARK); W_={'k':'140e12','w':'fff6e4','b':'8a5a3a'}
    for z in(1,-1):
        E={'open':['kkk','kwk','kkk'],'shut':['....','kkkk'],'angry':['kk..','.kkk','.kwk'],'wide':['wwww','wkkw','wkkw'],'happy':['.kk.','k..k']}[q['eye']]; h.stamp((6.4,2.4,6.0*z),(.62,.25,.74*z),E,W_,tol=3.5)
    if q['mouth']=='shut': h.box((10.6,-5.2,0),(.7,1.8,1.7),.35,TOOTH)
    else: j=h.at((6.6,-5.0,0),rz(-22)); j.ell((2.2,-.6,0),(3.4,2.2,3.0),GING,1); h.ell((9.6,-4.2,0),(2.4,2.6,2.4),MOUTH); h.box((11.4,-3.0,0),(.6,1.2,1.6),.3,TOOTH)
    # feet
    for z,f in((1,q['fN']),(-1,q['fF'])):
        b=f[2] if len(f)>2 else 0; ft=A(f[0],f[1]+2.6,9.0*z); Z.ell(P(-1,4,8.6*z),(8.0,7.6,5.4),FUR,2,None,X); W.cone(P(-3,5,8.6*z),ft,4.4,3.0,FUR,1.5); F=W.at(ft,rz(-b)); F.ell((3.6,-.4,0),(6.8,2.7,3.8),DK,1); [F.cone((8.6,-.6,k*2),(11.2,-1.6,k*2.4),1.0,.4,BONE) for k in(-1,0,1)]
    # the pile
    if q['stack']:
        if q.get('pile'): c=W.inv(W.P(A(q['pile'][0],q['pile'][1],0))); base=q['pile'][2]; H=W
        else: c=A(-1.0,8.4,0); base=90+q['sw0']-q['hp']; H=h
        tl=base
        for i in range(q['n']):
            hh=SZ[i][1]; d=pol(tl,1); sd=pol(tl-90,1); c=c+d*hh; stone(H,c+sd*(-1)**i*.5,i,rz(tl-90)); c=c+d*hh*.94; tl+=q['sway']
    for st in q['loose'] or []: i,x,y,z,r=st; stone(W,(x,y,z),i,rz(r)@ry(20*i))
    # arms
    for z,f in((1,q['hN']),(-1,q['hF'])):
        s=P(19,1.6,9.0*z)
        if f is None: w=W.inv(h.P((-1+(z<0)*1,9.6,12.0*z)))
        else: w=A(f[0],f[1],(f[2] if len(f)>2 else 8)*z)
        j,e=limb(W,s,w,12,13,(-.2,-.5,1.0*z),(4.4,3.5,3.0),FUR,1.6); d=nrm(e-j); W.ell(e+d*1.4,(3.2,3.2,3.2),DK); X2=basis(d,(0,1,.2)); [W.cone(e+d*2+X2[:,1]*k*1.6,e+d*6.0+X2[:,1]*k*2.2,1.0,.45,DK) for k in(-1,0,1)]
        if z>0 and q['held'] is not None: i,r=q['held']; stone(W,e+d*6+A(0,0,2),i,rz(r))
    return n
C=dict(yaw=36,pitch=11,size=(176,152),foot=(88,18),zoom=1.0)
D=lambda yaw=36,**k:render(marmot(k),**{**C,'yaw':yaw})
def rows():
    idle=[D(),D(hy=10.4,sway=1.2,hp=-2),D(hy=10,sway=4,a=85,hp=-3,hy_=10),D(hy=10.4,sway=-3,a=87,hp=1)]
    wk=[D(fN=(9,0),fF=(-2,1.5,14),a=83,roll=4,sway=-5,hp=-3),D(fN=(3,0),fF=(5,4,-6),hy=12,a=85,sway=.6),D(fN=(-2,1.5,14),fF=(9,0),a=83,roll=-4,sway=5,hp=-3),D(fN=(5,4,-6),fF=(3,0),hy=12,a=85,sway=-.6)]
    wh=[D(puff=.8,eye='shut',hp=4,a=88),D(hy=12,a=93,hp=20,sw0=14,eye='shut',mouth='open',sway=-1.5,tail=-24),D(hy=12,a=93,hp=22,sw0=16,eye='shut',mouth='open',sway=1.0,tail=-30)]
    w1=[D(n=4,hN=(4,66,13),held=(4,0),a=84,hp=6,eye='angry'),D(n=4,hN=(-18,52,16),held=(4,20),a=96,hp=2,eye='angry',sway=1.5,fN=(-3,0),fF=(8,0),yaw=8),D(n=4,hN=(-21,48,16),held=(4,30),a=99,hp=2,eye='angry',sway=2.4,fN=(-3,0),fF=(9,0),yaw=-10,puff=.6)]
    a1=[D(n=4,hN=(27,54,9),held=(4,-10),a=74,hp=-4,eye='angry',mouth='open',sway=-3,fN=(-5,1,16),fF=(11,0),x=3,yaw=22),D(n=4,hN=(33,27,4),a=60,hp=-6,eye='angry',mouth='open',sway=-6,sw0=-6,fN=(-7,2,26),fF=(13,0),x=5,yaw=16,hy=10.6),D(n=4,hN=(20,20,4),a=68,hp=-4,sway=3,fN=(-4,1,16),fF=(11,0),x=3,yaw=26)]
    w2=[D(hy=8.4,a=80,hp=-8,eye='angry',puff=.8),D(hy=13,a=98,hp=18,hN=(-2,52,13),hF=(0,53,13),pile=(-3,54,98),eye='angry',mouth='open',fN=(6,0),fF=(2,0)),D(hy=13.4,a=101,hp=22,hN=(-7,54,13),hF=(-5,55,13),pile=(-9,55,106),sway=1.6,eye='angry',mouth='open',fN=(8,2,-12),fF=(2,0))]
    a2=[D(hy=12,a=70,hp=0,hN=(20,46,12),hF=(21,46,12),pile=(19,46,40),sway=2.4,eye='angry',mouth='open',x=3,fN=(8,0),fF=(-4,0)),D(hy=9,a=44,hp=8,hN=(29,17,13),hF=(30,17,13),pile=(32,13,1),sway=-1,eye='shut',x=4,fN=(10,0),fF=(-6,1,20)),D(hy=9,a=46,hp=10,hN=(28,17,13),hF=(29,17,13),pile=(31,12.6,-1),eye='open',x=4,fN=(10,0),fF=(-6,1,20)),D(hy=10,a=66,hp=-6,hN=(24,30,12),hF=(25,30,12),pile=(22,34,58),sway=3,eye='shut',x=3,fN=(8,0),fF=(0,0))]
    re=[D(n=4,hN=(18,8,8),held=(4,0),a=60,hy=9.6,hp=-14,sway=-2),D(n=4,hN=(12,58,12),held=(4,0),a=86,hp=4,sway=.6),D(eye='happy',hp=3)]
    hit=[D(n=2,sway=8,sw0=10,a=108,hp=20,x=-6,hN=(-20,34,16),hF=(20,48,14),eye='shut',mouth='open',fN=(12,5,-24),fF=(4,0),loose=[(2,-14,84,0,40),(3,2,92,2,-20),(4,-22,98,4,70)])]
    st=[D(sway=13,sw0=-22,a=84,hy=9,hp=-8,roll=5,eye='shut',mouth='open'),D(sway=-13,sw0=22,a=86,hy=8.6,hp=0,roll=-5,eye='shut',mouth='open')]
    fl=[(0,20,4.4,4,3),(1,-20,4,8,-4),(2,27,11.6,2,9),(3,35,3.4,10,2),(4,-28,3,16,10)]
    de=[D(n=1,sw0=20,a=98,hp=12,hy=10,hN=(12,52,14),hF=(14,54,12),eye='wide',mouth='open',loose=[(1,14,62,0,-30),(2,24,48,4,30),(3,28,64,-4,-50),(4,20,80,4,20)]),D(stack=False,loose=fl,a=78,hy=9,hp=-26,hN=(16,14,9),hF=(17,13,7),eye='shut',fN=(8,0),fF=(7,0)),D(stack=False,loose=fl[:2]+[(2,26,11.6,2,2)]+fl[4:],held=(3,-4),a=82,hy=9,hp=-14,hN=(15,22,3),hF=(15,18,5),eye='open',fN=(8,0),fF=(7,0))]
    return [('Idle','keeps the pile steady',idle,'14 14 14 14'),('Walk','',wk,'9 9 9 9'),('Whistle','calls down the next slope',wh,'8 8 26'),('Warning 1','takes the top stone',w1,'8 8 12'),('Attack 1','throws it (the flying stone is separate)',a1,'4 18 8'),('Pick up','puts a new stone on top',re,'10 8 12'),('Warning 2','hoists the whole pile',w2,'10 8 14'),('Attack 2','brings it all down',a2,'4 6 16 10'),('Hit','the pile jumps',hit,'28'),('Held in time','',[held(w2[2])],'hold'),('Staggered','the pile wobbles',st,'14 14'),('Defeated','the pile falls, and it starts again',de,'8 14 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([f for r in R for f in r[2]],z=2,cols=6)
    else: sheet.go('cairn-marmot','Cairn Marmot','Mountain foe. Throws its pile a stone at a time, then all at once. # drawings.',rows(),C,rough='',move=-1.1,fx=470,bg=('bgstrand',(.92,.96,1.06),.75))
