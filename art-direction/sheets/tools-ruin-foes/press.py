"""Hot Press: a printing press left running in an empty shop. The platen and the type bed are its jaws, the screw lever its one long arm."""
from ruin import *
OAKP=Mat('24120c 42241a 683c26 90583a b88458 d8a870',pat=lambda l,q,n:l+(noise(q*np.array((1.4,.3,1.4)),.8,2)-.5)*.24)
LEAD=Mat('2e323c 4a505c 6c7480 969ea8 c4ccd0',gloss=.4,bias=.05); SHEET=Mat('6a5444 a08a6c d0bc94 efe2c0 fffae6',bias=.10,gain=.9); INKP=Mat('141020 221c34 342c4c'); CLTH2=Mat('4c1420 8c2830 c04c40 e88468',bias=.05)
def print_(l,q,n):
    x,y=q[:,0],q[:,1]; lines=(np.abs((y+40)%3.0-1.5)<.5)&(np.abs(x)<7-2*noise(np.stack([y//3,y*0,y*0],-1),1.4,5)); big=(y>3)&(y<6.4)&(np.abs(x)<5.5)
    return l+(noise(q,.5,3)-.5)*.10,[(lines|big,INKP.w(None,bias=.2))]
def press(p):
    """open: how far the jaws are apart; bar: the lever's swing; rock: waddle; paper: the sheet hanging out of the mouth"""
    q=dict(x=0,y=0,lean=0,roll=0,yaw=0,open=.45,bar=30,rock=0,FN=(0,0),FF=(0,0),eye='open',paper=9,flap=0,beam=0,bdrop=0,fall=0,drop=0); q.update(p); n=N()
    B=n.at((q['x'],q['y'],0),ry(-q['yaw'])@rz(q['lean'])@rx(q['roll']+q['rock']))
    W,D=19,12
    # iron claw feet and the sled they are bolted to
    for k,sx in(('FN',1),('FF',-1)):
        for z in(1,-1):
            fx,fy=q[k]; a=B.P((sx*(W-3),12,z*(D-1))); foot=A(q['x'],0,0)+ry(-q['yaw'])@A(sx*(W+1)+fx,fy+3,z*(D+1))
            n.cone(a,foot,4.0,2.6,IRON,.8); n.ell(foot+A(2.5,-.6,0),(5.6,3.0,3.6),IRON,.8); [n.cone(foot+A(5,-1,o),foot+A(9.4,-2.6,o*1.7),1.3,.5,STEEL,.3) for o in(-1.8,1.8)]
    B.box((0,13,0),(W+2,3.2,D),1.0,OAKP); [B.box((sx*(W+1),13,0),(1.6,3.8,D+.8),.5,BRASS) for sx in(1,-1)]
    # type bed: the lower jaw
    B.box((0,19.5,1),(W-4,3.2,D-1),.8,IRON); B.box((0,23.2,1),(W-5,.8,D-2),.3,LEAD)
    for i in range(7):
        x=-12+i*4; h=2.6+(i%3==1)*1.0; B.box((x,24+h,D-2.2),(1.5,h,1.4),.45,LEAD); B.box((x,24+2*h-.2,D-.8),(.7,.7,.3),.2,INKP)
    # uprights
    for sx in(1,-1):
        fall=q['fall']*(1 if sx>0 else -1); U=B.at((sx*W,16,0),rz(-fall))
        U.box((0,26,0),(3.6,28,5.0),1.6,OAKP); [U.box((0,y,0),(4.4,1.8,5.8),.5,BRASS) for y in(3,45)]; [U.ell((0,y,5.9),(1.1,1.1,.8),IRON) for y in(3,45)]; U.ell((0,57,0),(3.8,4.2,3.8),BRASS,1)
    # crossbeam
    T=B.at((0,68-q['bdrop'],0),rz(q['beam'])); T.box((0,0,0),(W+6,5.0,6.8),2,OAKP); [T.box((sx*(W-1),0,0),(1.6,5.8,7.6),.5,IRON) for sx in(1,-1)]
    T.box((0,-.2,7.2),(8,3.0,.8),.4,BRASS.w(lambda l,qq,nn:l-.18*((np.abs(qq[:,1])<1.3)&(np.abs(np.abs(qq[:,0])%3.2-1.6)<.7))))
    # platen: the upper jaw, with the face on it
    py=31+q['open']*17-q['drop']; P=B.at((0,py,0),I3)
    top=(68-q['bdrop']-5)-py
    P.cone((0,6,0),(0,max(top,10),0),3.0,3.0,STEEL.w(lambda l,qq,nn:l-.26*(np.abs((qq[:,1]*1+np.arctan2(qq[:,2],qq[:,0])*1.6)%3.4-1.7)<.55)),.3)
    P.box((0,4.5,1),(W-3.6,6.2,D-1),2.2,IRON.w(lambda l,qq,nn:l+(noise(qq,.3,4)-.5)*.16)); P.box((0,10.6,1),(W-6,1.6,D-3),.6,BRASS)
    for i in range(6): P.cone((-10+i*4,-1.6,D-2),(-10+i*4,-4.4-(i%2),D-2),1.4,.5,LEAD,.2)
    F=P.at((2,4.8,D+.2),ry(-6))
    for s in(1,-1):
        e=F.at((6.4*s,0,0))
        e.disc((0,0,0),(0,0,1),4.6,.6,BRASS,.4)
        if q['eye']=='shut': e.box((0,0,1.2),(3.2,.55,.4),.2,VOID)
        else:
            e.disc((0,0,.9),(0,0,1),3.4 if q['eye']!='wide' else 3.9,.4,AMB_,.2); e.ell((.8,-.2,1.6),(1.2 if q['eye']!='wide' else .9,1.8 if q['eye']!='wide' else 1.1,.6),VOID)
            if q['eye']=='angry': e.at((0,3.3,2.0),rz(24*s)).box((0,0,0),(5.0,1.3,.8),.4,STEEL)
    # the sheet hanging out of its mouth
    if q['paper']:
        L=q['paper']; f=q['flap']; pts=[[(x,24.6,D-4),(x,24.0,D+2.5),(x+f*.4,24-L*.55,D+4+abs(f)*.3),(x+f,24-L,D+4+f*.2)] for x in(-7,-2.3,2.3,7)]
        B.sheet(pts,.4,SHEET.w(print_),.2)
    # screw head and the lever
    S=B.at((0,78-q['bdrop'],0),ry(-q['bar'])); S.cone((0,-6,0),(0,0,0),4.2,3.2,IRON,.8); S.ell((0,1,0),(4.6,3.2,4.6),BRASS,.6)
    S.curve([(-18,3,0),(-8,1,0),(0,0,0),(12,1,0),(27,3,0)],1.8,1.8,STEEL,10); S.ell((29.5,3.3,0),(5.0,5.0,5.0),CLTH2,.4); S.ring((25.5,2.8,0),(1,0,0),2.3,.8,BRASS); S.ell((-20,3.2,0),(3.2,3.2,3.2),IRON,.5)
    return n
C=dict(yaw=28,pitch=10,size=(216,156),foot=(100,22),zoom=1.0)
def rows():
    D=drawer(press,C)
    idle=[D(open=.30,bar=24,paper=8),D(open=.52,bar=34,flap=1.4,paper=10),D(open=.72,bar=44,flap=3,paper=12,lean=2),D(open=.50,bar=34,flap=1.0,paper=10)]
    mv=[D(rock=-11,FN=(6,6),FF=(0,0),flap=3,x=0),D(rock=0,FN=(8,0),FF=(-3,0),y=1.5,flap=0,open=.55),D(rock=11,FN=(2,0),FF=(6,6),flap=-3),D(rock=0,FN=(-3,0),FF=(8,0),y=1.5,flap=0,open=.55)]
    w1=[D(eye='angry',open=.6,bar=80,lean=4),D(eye='angry',open=.85,bar=160,lean=8,x=-4,FN=(-2,6),paper=12,flap=-2),D(eye='angry',open=1.0,bar=240,lean=12,x=-6,FN=(-2,8),paper=13,flap=-4)]
    a1=[D(eye='angry',open=1.0,bar=300,lean=-6,x=10,y=6,FN=(12,6),FF=(8,9),flap=-8),D(eye='angry',open=0,bar=380,lean=-30,x=30,y=-2,FN=(16,0),FF=(-2,16),paper=6,flap=-6),D(eye='angry',open=0,bar=390,lean=-24,x=30,FN=(14,0),FF=(0,10),paper=6),D(open=.5,bar=390,lean=-6,x=12,FN=(6,0),FF=(2,0))]
    w2=[D(eye='angry',open=.3,bar=110,yaw=-10),D(eye='angry',open=.2,bar=150,yaw=-26,lean=5,x=-4),D(eye='angry',open=.15,bar=168,yaw=-34,lean=7,x=-5,paper=7)]
    a2=[D(eye='angry',open=.3,bar=110,yaw=6,x=4,flap=6),D(eye='angry',open=.45,bar=20,yaw=24,x=10,lean=-6,flap=12,paper=11),D(eye='angry',open=.45,bar=-55,yaw=34,x=11,lean=-6,flap=10),D(open=.45,bar=-70,yaw=14,x=6,flap=3)]
    hit=[D(x=-9,lean=18,eye='wide',open=1.0,bar=75,paper=17,flap=-9,FN=(2,9),beam=7)]
    sg=[D(eye='shut',open=.2,bar=-10,rock=-8,beam=8,bdrop=2,paper=13,flap=3),D(eye='shut',open=.24,bar=10,rock=8,beam=-6,bdrop=2,paper=13,flap=-3)]
    de=[D(eye='wide',open=.9,bar=200,beam=16,bdrop=5,fall=7,lean=8,paper=18,flap=6),D(eye='shut',open=.1,bar=170,beam=-20,bdrop=16,fall=20,paper=16,flap=8,y=-5,FN=(8,0),FF=(-8,0)),D(eye='shut',open=0,bar=150,beam=-9,bdrop=30,fall=62,paper=16,flap=4,y=-9,FN=(12,0),FF=(-12,0))]
    return [('Idle','chews over yesterday\'s news',idle,'15 11 15 11'),('Move','waddles',mv,'7 7 7 7'),('Warning 1','winds itself wide open',w1,'9 9 14'),('Attack 1','tips forward and stamps',a1,'4 16 7 9'),('Warning 2','cocks the lever back',w2,'8 10 14'),('Attack 2','sweeps the long lever',a2,'4 14 7 9'),('Hit','',hit,'28'),('Held in time','',[H(a1[0])],'hold'),('Staggered','the beam comes loose',sg,'14 14'),('Defeated','comes apart at the joints',de,'9 11 hold')]
if __name__=='__main__': run('hot-press','Hot Press','Old-machine foe',rows,C,move=-1.6,fx=490,
    fight='Heavy and slow, with two warnings that look nothing alike. When it opens wide (Warning 1) it will stamp straight ahead: Line Break aside. When the lever goes back (Warning 2) it will sweep: guard, or stay out of reach. A stamp that misses leaves it stuck to the floor for a moment.',
    effects='- a puff of ink and dust where the stamp lands (Attack 1, drawing 2); a hero who is hit is printed with a word for a short while\n- an arc along the lever in Attack 2\n- loose printed sheets when it comes apart')
