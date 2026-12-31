"""Ballroom Sting: a chandelier that let go of the ceiling. It walks on its brass arms and carries its own chain and ceiling hook over its back like a sting."""
from ruin import *
CRYS=Mat('3c5a78 6c98b0 a4d0dc dcf4f4 ffffff',gloss=.7,bias=.12); FLAM=Mat('c8400c f07818 ffae30 ffe27a',bias=.18,gain=.75,glow=1); FLI=Mat('ffd860 fff8d0',bias=.6,glow=1); WAX=Mat('6a5444 94785c c0a47c e0cca0 f4e8c8',bias=-.02); BR=Mat('2f1a10 5e3816 92681f c0943a e8c462 fff0b0',gloss=.4,gain=.9); DRP=Mat('4a1020 80203a b8405c e07c88',gloss=.2); BR2=BR.w(None,bias=-.07)
def chand(p):
    """st: sting chain points (from the body), ft: extra per leg (dx,dy), hl: how high the body stands, fl: flame size"""
    q=dict(x=0,y=27,yo=3.5,lean=0,roll=0,yaw=0,ft=None,fl=1.,st=None,eye='open',hk=0,melt=0,sway=0,spread=1.,out=()); q.update(p); n=N(); B=n.at((q['x'],q['y']+q['yo'],0),ry(-q['yaw'])@rz(-q['lean'])@rx(q['roll']))
    # body: a turned brass baluster with a glass bowl for a head at the front
    g=B.grp(); B.ell((0,0,0),(9.6,6.4,9.6),BR,1.2,g); B.ell((0,7.4,0),(5.8,5.0,5.8),BR,1.2,g); B.ell((0,14,0),(7.6,3.6,7.6),BR,1.2,g); B.ring((0,3.9,0),(0,1,0),7.4,1.2,BR); B.ring((0,14.2,0),(0,1,0),8.2,1.0,BR)
    for i in range(10): a=2*math.pi*i/10; s=q['sway']; o=A(8.4*math.cos(a),12.6,8.4*math.sin(a)); B.ell(o+A(-s*.3,-3.2,0),(1.1,2.2,1.1),CRYS,0); B.ell(o+A(-s*.6,-6.6,0),(1.4,1.9,1.4),CRYS,0)
    g=B.grp(); B.ell((0,-6.6,0),(5.2,3.0,5.2),BR2,1,g); B.ell((0,-11,0),(3.0,3.8,3.0),CRYS,0)
    H=B.at((13.5,3.4,0),rz(q['lean']*.6)@ry(-27)); H.cone((-8,0,0),(-2,0,0),4.4,6.0,BR,1); H.disc((-1.8,0,0),(1,0,0),9.0,1.6,BR); H.ell((0,0,0),(6.6,7.6,7.6),EYG if q['eye']!='shut' else EYO,0); H.ring((-.2,0,0),(1,0,0),8.0,1.25,BR); H.ell((-1.0,8.8,0),(1.7,2.4,1.7),BR,.5)
    H.stamp((6.4,.2,0),(1,.05,0),{'open':['.kk....kk.','kkkk..kkkk','.kk....kk.','..........','..k....k..','...kkkk...'],'angry':['kk......kk','kkkk..kkkk','.kkk..kkk.','..........','..kkkkkk..','.k......k.'],'wide':['.kkk..kkk.','.kkk..kkk.','.kkk..kkk.','..........','...kkkk...','...kkkk...'],'shut':['..........','kkkk..kkkk','..........','...kkkk...','..k....k..','..........']}[q['eye']],{'k':'5a2408'},tol=6)
    if q['eye']!='shut': B.glow((20,3,0),24,.7,AMBC)
    # six S-shaped arms: they are the legs, and each still carries its candle
    for i in range(6):
        sd=1 if i<3 else -1; k=i%3; a=math.radians((62,106,150)[k] if sd>0 else (-36,-92,-146)[k]); d=A(math.cos(a),0,math.sin(a)); f=(q['ft'] or [(0,0)]*6)[i]; R=30*q['spread']; root=B.P(d*8.4+A(0,-1.0,0)); foot=A(q['x'],0,0)+ry(-q['yaw'])@(d*A(1.05,1,1.0)*R)+A(f[0],f[1],0); kn=(root*.40+foot*.60); kn=A(kn[0],max(root[1]+6.5,foot[1]+27),kn[2]); m=BR if sd>0 else BR2
        n.curve([root,root*.62+kn*.38+A(0,-3.6,0),kn+A(0,-1.5,0)+(foot-kn)*A(-.10,0,-.10),kn*.5+foot*.5+(foot-root)*A(.10,0,.10),foot+A(0,2.0,0)],2.5,1.5,m,14,.6)
        dd=nrm((foot-root)*A(1,0,1)); n.curve([foot+A(0,2.0,0),foot+dd*3.0+A(0,1.2,0),foot+dd*4.8+A(0,3.6,0),foot+dd*3.2+A(0,5.2,0)],1.6,1.0,m,6); c=n.at(kn+A(0,.6,0),rz(-q['lean']*.35)); n.ell(kn+A(0,-.5,0),(2.6,2.2,2.6),m,.8)
        c.cone((0,1.6,0),(0,2.6,0),4.4,5.0,m,.3); ch=9.5-q['melt']*4-(k==1)*1.2; g=c.grp(); c.cone((0,3,0),(0,3+ch,0),2.5,2.4,WAX,.4,g); [c.cone((2.2*math.cos(t),2.6+ch*u,2.2*math.sin(t)),(2.5*math.cos(t),2.4,2.5*math.sin(t)),.9,1.2,WAX,.4,g) for t,u in((.4,.8),(1.9,.55),(3.6,.7))]
        if q['fl']>0 and i not in q['out']: fl=q['fl']; c.cone((0,ch+4.0,0),(0,ch+6.4,0),.6,.6,DARK); w_=2.5*min(1.3,fl**.5); g=c.grp(); c.cone((0,ch+7.4,0),(-.5*fl*q['sway']*.4,ch+9.6+5.0*fl,0),w_,.5,FLAM,.4,g); c.ell((w_*.5,ch+7.4,w_*.7),(w_*.42,w_*.6,w_*.42),FLI); c.glow((0,ch+8,0),15,.55*fl,AMBC)
        else: c.cone((0,ch+3,0),(.3,ch+6.4,0),.5,.4,DARK)
        s=q['sway']; mid=kn*.45+root*.55; n.ell(mid+A(-s*.3,-6.4,0),(1.2,2.4,1.2),CRYS); n.ell(mid+A(-s*.5,-10.2,0),(1.5,2.2,1.5),CRYS)
        nx=(38,90,146,146,90,38); 
    # swags of crystal between the candles
    # the sting: chain links and the hook that used to hold it up
    P=q['st'] or [(-4,17,0),(-17,27,0),(-24,44,0),(-18,62,0),(-3,70,0),(10,66,0)]; S=[B.P(x) for x in spline(P,30)]; 
    ac=[0]+list(np.cumsum([np.linalg.norm(S[i+1]-S[i]) for i in range(30)])); tot=ac[-1]; cnt=max(6,int(round(tot/5.6)))
    pts=[A(*[np.interp(tot*j/cnt,ac,[s[k] for s in S]) for k in range(3)]) for j in range(cnt+1)]
    for j in range(cnt):
        a,b=pts[j],pts[j+1]; d=nrm(b-a); u=A(0,0,1) if j%2 else np.cross(d,A(0,0,1)); n.ring((a+b)/2,u,2.6,1.05,IRON2,1.5,0,None,d)
    d=nrm(pts[-1]-pts[-2]); T=n.at(pts[-1]+d*1.5,frame(d,A(0,1,0))@rz(q['hk'])); T.ell((1,0,0),(3.4,3.2,3.2),BR,.5); T.ring((-1.4,0,0),(1,0,0),3.4,1.0,BR); T.curve([(2,0,0),(9,3.0,0),(15.5,-2.0,0),(13.5,-10.0,0),(6.5,-10.5,0)],2.3,.5,IRON2,14)
    return n
IRON2=Mat('1a1a22 34343e 565660 84828a b8b4b0 ece8dc',gloss=.4,bias=.04); EYG=Mat('d07818 f4a83c ffd878 fff4c8',bias=.42,gain=.45,glow=1); EYO=Mat('4a4038 746654 a09078 c8bca0',gloss=.4)
C=dict(yaw=36,pitch=12,size=(216,164),foot=(108,24),zoom=1.04)
def rows():
    D=drawer(chand,C); ST=lambda a,b=0,c=0:[(-4,17,0),(-17+a*.2,27,0),(-24+a*.5,44+b*.3,c*.4),(-18+a*.8,62+b*.7,c*.8),(-3+a,70+b,c),(10+a*1.1,66+b*1.2,c)]
    idle=[D(st=ST(0),sway=0),D(st=ST(2,-1,1),sway=2,y=26.4,fl=1.12),D(st=ST(3,-2,2),sway=0,y=26,fl=.95),D(st=ST(1,-1,1),sway=-2,y=26.4,fl=1.1)]
    def legs(ph): 
        o=[]
        for i in range(6): t=(ph+(0 if i in(0,2,4) else .5))%1; o.append((7*math.cos(2*math.pi*t),max(0,math.sin(2*math.pi*t))*7))
        return o
    mv=[D(ft=legs(i/4),st=ST(-3+i%2*3,(0,-2,0,-2)[i]),sway=5,y=27+(1,0,1,0)[i],lean=4) for i in range(4)]
    w1=[D(st=ST(-6,2),eye='angry',lean=4,y=24),D(st=[(-4,17,0),(-18,24,0),(-31,38,0),(-33,56,0),(-24,71,0),(-11,74,0)],eye='angry',lean=12,y=21,x=-2,fl=1.2,hk=24),D(st=[(-4,17,0),(-19,23,0),(-34,36,0),(-38,54,0),(-30,70,0),(-17,74,0)],eye='angry',lean=14,y=20,x=-3,fl=1.4,hk=34)]
    a1=[D(st=[(-4,17,0),(-14,31,0),(-14,50,0),(2,66,0),(20,66,0),(31,54,0)],eye='angry',lean=8,y=24,x=3,sway=-6),D(st=[(-4,17,0),(-9,32,0),(2,50,0),(22,56,0),(38,42,0),(45,24,0)],eye='angry',lean=10,y=23,x=6,sway=-9,hk=-14,fl=.8),D(st=[(-4,17,0),(-9,32,0),(2,49,0),(22,54,0),(38,40,0),(44,21,0)],eye='angry',lean=9,y=23,x=6,sway=-3,hk=-18),D(st=ST(8,-4),lean=3,y=26,x=3,sway=3)]
    w2=[D(y=20,eye='open',fl=.8,st=ST(4,-6)),D(y=14,eye='wide',fl=.6,st=[(-4,17,0),(-16,25,0),(-22,40,4),(-14,54,6),(0,56,0),(6,48,-4)],spread=1.05),D(y=13,eye='wide',fl=1.7,st=[(-4,17,0),(-16,25,0),(-22,39,4),(-14,52,6),(0,54,0),(6,46,-4)],spread=1.05)]
    a2=[D(y=44,eye='angry',fl=1.6,lean=-8,ft=[(4,18),(0,15),(-3,14)]*2,st=[(-4,17,0),(-14,14,0),(-26,20,0),(-34,32,0),(-36,46,0),(-28,54,0)],spread=.92,sway=6,x=4),D(y=16,eye='angry',fl=1.9,spread=1.16,melt=.4,st=[(-4,17,0),(-12,33,0),(-18,52,0),(-12,70,0),(2,76,0),(12,70,0)],sway=-8,x=8),D(y=18,eye='angry',fl=1.3,spread=1.12,melt=.5,st=[(-4,17,0),(-14,31,0),(-20,49,0),(-14,66,0),(0,72,0),(11,67,0)],sway=4,x=8),D(y=25,fl=1,st=ST(0,-2),x=3,melt=.3)]
    hit=[D(y=33,lean=-22,x=-7,eye='wide',fl=.5,ft=[(8,16),(3,5),(0,0)]*2,st=[(-4,17,0),(-20,14,0),(-34,22,4),(-38,40,8),(-28,54,8),(-14,54,4)],sway=9,out=(0,4))]
    sg=[D(y=15,lean=12,roll=8,eye='shut',fl=.4,out=(0,2,4),spread=1.1,st=[(-4,17,0),(-16,20,2),(-28,14,6),(-34,4.6,10),(-26,3.6,18),(-16,3.8,22)],melt=.3),D(y=14,lean=13,roll=-7,eye='shut',fl=.35,out=(0,2,4),spread=1.12,st=[(-4,17,0),(-16,19,1),(-28,13,3),(-35,4.6,6),(-28,3.6,14),(-18,3.8,18)],melt=.3,sway=3)]
    de=[D(y=16,lean=-14,roll=14,eye='wide',fl=.3,out=(0,1,2,4),spread=1.2,ft=[(5,8),(0,0),(0,0),(0,0),(0,6),(0,0)],st=[(-4,17,0),(-18,20,0),(-30,26,4),(-40,20,8),(-44,8,10),(-36,3.6,14)]),D(y=11.5,lean=6,eye='shut',fl=0,spread=1.34,st=[(-4,14,0),(-18,14,2),(-30,4,8),(-24,-6,20),(-8,-7,25),(6,-7,25)],melt=.6,sway=3),D(y=11,lean=8,eye='shut',fl=0,spread=1.38,st=[(-4,14,0),(-18,14,2),(-30,4,8),(-24,-6,20),(-8,-7,25),(6,-7,25)],melt=.6)]
    return [('Idle','its chain sways overhead',idle,'14 12 14 12'),('Move','clinks along',mv,'6 6 6 6'),('Warning 1','draws the hook back',w1,'8 10 12'),('Attack 1','stings from above',a1,'4 14 7 9'),('Warning 2','sinks down, candles flare',w2,'8 10 14'),('Attack 2','jumps and spatters hot wax',a2,'8 14 8 8'),('Hit','',hit,'28'),('Held in time','',[H(a1[1])],'hold'),('Staggered','half its candles go out',sg,'16 16'),('Defeated','sinks into a heap of brass, every candle out',de,'9 11 hold')]
if __name__=='__main__': run('ballroom-sting','Ballroom Sting','Haunted foe',rows,C,move=-1.6,fx=470,
    fight='The hook comes down from above and lands one step in front of it, so the safe places are right against it or far away. The wax lands all round it and cools into slow ground. When half the candles are out it cannot jump any more.',
    effects='- drops of hot wax in a ring (Attack 2, drawing 2) and the pale spots they leave\n- candle light on the floor\n- a wisp of smoke from each dead candle (Staggered, Defeated)')
