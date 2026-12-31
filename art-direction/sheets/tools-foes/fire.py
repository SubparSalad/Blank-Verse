"""Fire Spitter: fell out with the circus over whose fire it was. One staff, both ends lit, one flask of lamp oil."""
from folk2 import *
import sys
COAL=cloth('0c0a10 1a171e 302b34 4c4550 6e6670',.07,4,bias=.02); YEL=cloth('6a3404 b06808 eca01c fccc4c fff0a0',.05,2); HRED=Mat('4a0c08 8c2010 d04a18 f48c2c ffcc5c',pat=lambda l,q,n:l+.10*(q[:,1]-3)*.12+(noise(q*np.array((1,.3,1)),.8,3)-.5)*.35); WICK=Mat('1a0c08 3a1a0c 8a3a10 f08a1c ffe27a',pat=lambda l,q,n:l+(noise(q,.7,5)-.4)*.9,glow=.6); FLM=Mat('b4300a dc5410 f48a1c fcb838 ffd860',glow=.4,bias=-.12); FL2=Mat('fcc034 ffe884 fff8d0',glow=.4,bias=-.1); STF=Mat('18100c 34241a 5a4230 846548 ac8c66'); SMK=Mat('4a484e 747078 a09ca2 c8c4c6'); FLK=Mat('2c1c10 5a3a1c 94652c c89a4c f0d088',gloss=.4)
class Fire(Folk2):
    sk='tan'; coat=COAL; sleeve=COAL; bare=True; capsl=False; cuff=YEL; pant=COAL; boot=Mat('1c1010 38201a 5c382a 86583f b0805c'); bootcuff=YEL; belt=YEL; buckle=BRASS; chest=(5.2,7.4,7.4); waist=(4.2,6.6,5.4); shw=8.0; ar=.94; lr=.90; hs=2.3; bs=.94; loose=1.28; glove=None; brow=(70,24,14); eye=(96,54,20); lip=(168,52,46); thigh=18.8; shin=18.0; bstrap=False; tail=None
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind']); g=H.grp(); H.ell((-1.8,1.6,0),(5.9,6.4,6.1),COAL.w(bias=.04),1,g)
        # one crest of hair from brow to nape, combed up like a flame
        g=H.grp(); T=[(5.4,5.0,7.5,2.6),(2.2,7.0,10.5,3.0),(-1.6,7.6,12.5,3.2),(-5.0,6.0,12.0,3.0),(-7.2,2.6,10.0,2.7),(-7.8,-1.6,8.5,2.2)]
        for i,(x,y,L,w) in enumerate(T): b=A(x,y,0); d=nrm(A(x*.55-3.4,y+2.0,0)); H.chain([b*.86,b+d*L*.45+wd*.12,b+d*L*.8+A(-1.4,1.0,.8*(-1)**i)+wd*.35,b+d*L+A(-3.2,1.2,.5*(-1)**i)+wd*.6],[w,w*.95,w*.62,.3],HRED,1.0,g)
        [H.stamp((6.6,.6,3.0*z),(.9,0,.4*z),['y','.','y'],{'y':'f0b030'}) for z in(1,-1)]; H.ring((-.6,-4.8,6.5),(.2,0,1),1.7,.5,BRASS); H.ring((-.6,-4.8,-6.5),(.2,0,1),1.7,.5,BRASS)
        if q.get('puff'): [H.ell((4.6,-3.8,3.6*z),(3.0,2.7,2.7),s.facem,1.2) for z in(1,-1)]
    def gear(s,B,W,q):
        # high yellow collar band, crossed straps, flask on the hip, sash end: the one trailing piece
        B.ring((.6,26.6,0),(.1,1,0),4.2,1.5,YEL,1,.4); B.curve([(1.5,26,5.6),(6.2,18,1.0),(3.6,8,-4.8)],1.1,1.1,YEL,7); B.curve([(1.5,26,-5.6),(6.4,18,-1.0),(3.6,8,4.8)],1.1,1.1,YEL,7); B.ell((6.6,18.2,0),(1.2,2.0,2.0),BRASS)
        o=q['belt']; wd=o.R.T@A(*q['wind']); dn=o.R.T@A(0,-1,0); a=A(-5.6,-.4,5.4); o.ell(a,2.1,YEL); o.sheet([[a+dn*L*t+wd*(.95*t**1.3)+A(-1.0*t+.7*math.sin(5*t+j),0,(j-1)*(1.3+.9*t)) for j in range(3)] for t,L in ((t,21) for t in np.linspace(0,1,8))],.7,YEL,.4)
        if not q.get('flask'): s.flask(o.at((1.6,-5.0,8.4),rz(6)))
    def flask(s,f): f.cone((0,-2.6,0),(0,2.2,0),3.1,2.9,FLK,.5); f.cone((0,3.4,0),(0,5.4,0),1.2,1.3,BRASS); f.ring((0,-.4,0),(0,1,0),3.1,.5,BRASS)
    def armgear(s,n,sh,el,w,side,B,q): n.cone(sh+(el-sh)*.52,sh+(el-sh)*.66,3.55,3.5,YEL,.3)
    def flame(s,n,p,sz,lean,seed):
        r=np.random.default_rng(seed); g=n.grp(); up=nrm(A(0,1,0)*1.0+A(*lean)*.09)
        for i in range(4):
            a=i*1.6+seed; b=p+A(math.cos(a)*1.4,-.6,math.sin(a)*1.2)*sz; L=(7.5+3.5*r.random())*sz*(1.25 if i==0 else .8); n.chain([b,b+up*L*.45+A(math.cos(a)*1.2,0,0),b+up*L+A(.8*math.sin(seed+i),0,0)],[2.7*sz,2.1*sz,.3],FLM,.8,g)
        n.chain([p+up*.6,p+up*4.2*sz],[1.8*sz,.4],FL2,.4); n.glow(p+up*3,15*sz,.35,(255,130,40))
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(d,u)); f.cone((-34,0,0),(34,0,0),1.15,1.15,STF); [f.cone((x-1.2,0,0),(x+1.2,0,0),1.7,1.7,BRASS) for x in(-9,9)]; lit=q.get('lit',1.); sd=int(q.get('fs',0))
        for e in(1,-1):
            f.cone((e*30,0,0),(e*36.5,0,0),2.7,2.7,WICK if lit else SMK,.6); [f.ring((e*x,0,0),(1,0,0),2.8,.5,IRON) for x in(30.4,33.4)]
            if lit: s.flame(n,f.P((e*34.4,0,0)),lit*(1. if e>0 else .92),A(*q['wind'])+A(*q.get('drag',(0,0,0)))*e,sd+(e<0)*3)
    def extra(s,n,q):
        if q.get('flask'): L=q['flask']; f=n.at(q['w'+L]+A(1.5,2.2,0),rz(q.get('fa',0))); s.flask(f)
        for c,r in q.get('smoke',()): g=n.grp(); [n.ell(A(*c)+A(math.cos(i*2.1)*r*.7,math.sin(i*2.1)*r*.5,0),r*(.8-.08*i),SMK,.8,g) for i in range(4)]
M=Fire(); C=dict(size=(260,186),foot=(120,20)); D=shooter(M,C); FT=dict(fR=(-15,6,6),fL=(14,6,-6)); E=dict(eR=(-.7,-.6,.6),eL=(.2,-1,-.4))
def rows():
    # staff held low across the body, far end forward
    def I(b=0,i=0,**k): return D(**hold(k.pop('pel',(-3,34.6-b,0)),FT['fR'],FT['fL'],(17,47-b,3),(.90,.42,.05),lead='L',gap=17,**{**dict(lean=8,twist=12,hyaw=6,fs=i,wind=(-3-b,b*.5,0)),**E,**k}))
    idle=[I(0,0),I(.8,1),I(1.4,2),I(.7,3)]
    rn=[D(**{**carry(i,(-2,44,17),(-.93,.32,.05)),'fs':i,'wind':(-13,4+(i%3)*2,0),'lean':20}) for i in range(6)]
    W=dict(fR=(-13,6,7),fL=(11,6,-6))
    w1=[D(pel=(-3,35,0),yaw=46,**W,lean=0,twist=8,hyaw=8,hR=(-8,46,18),eR=(-.9,-.3,.4),wpn=('R',(-.35,.93,.1),(1,.3,0)),hL=(20,54,-4),eL=(.3,-1,-.4),flask='L',face='grin',fs=1,wind=(-1,0,0)),D(pel=(-5,35,0),yaw=46,**W,lean=-12,twist=8,hyaw=8,hpitch=14,hR=(-10,46,18),eR=(-.9,-.3,.4),wpn=('R',(-.45,.89,.1),(1,.3,0)),hL=(13,70,-3),eL=(.7,-.7,-.4),flask='L',fa=128,face='calm',fs=2,wind=(-1,0,0)),D(pel=(-6,34,0),yaw=46,**W,lean=-8,twist=10,hyaw=8,hR=(6,50,20),eR=(-.6,-.8,.5),wpn=('R',(.60,.78,.0),(-.7,.7,0)),hL=(4,42,-15),eL=(-.7,-.6,-.4),flask='L',puff=1,face='angry',fs=3,wind=(-1,0,0))]
    a1=[D(pel=(0,33,0),yaw=44,fR=(-16,7,6),fL=(17,6,-6),pR=-14,lean=10,twist=0,hyaw=2,hR=(19,56,16),eR=(-.3,-1,.6),wpn=('R',(.86,.5,.05),(-.5,.8,0)),hL=(-4,44,-16),eL=(-.7,-.5,-.4),flask='L',puff=1,face='angry',fs=1,wind=(-5,2,0)),D(pel=(5,30,0),yaw=44,fR=(-19,8,6),fL=(21,6,-6),pR=-28,lean=28,twist=-6,hyaw=0,hpitch=10,hR=(24,50,16),eR=(-.3,-1,.6),wpn=('R',(.93,.36,.05),(-.4,.9,0)),hL=(-10,45,-17),eL=(-.7,-.4,-.4),flask='L',face='shout',fs=2,wind=(-12,6,0),drag=(8,0,0)),D(pel=(5,30,0),yaw=44,fR=(-19,8,6),fL=(21,6,-6),pR=-28,lean=30,twist=-8,hyaw=0,hpitch=11,hR=(24,49.4,16),eR=(-.3,-1,.6),wpn=('R',(.93,.37,.05),(-.4,.9,0)),hL=(-11,45,-17),eL=(-.7,-.4,-.4),flask='L',face='shout',fs=4,wind=(-13,7,0),drag=(8,0,0)),D(pel=(5,30.6,0),yaw=44,fR=(-19,8,6),fL=(21,6,-6),pR=-26,lean=26,twist=-5,hyaw=0,hpitch=8,hR=(23,50,16),eR=(-.3,-1,.6),wpn=('R',(.91,.41,.05),(-.4,.9,0)),hL=(-9,45,-17),eL=(-.7,-.4,-.4),flask='L',face='shout',fs=5,wind=(-9,4,0),drag=(6,0,0)),I(1,6)]
    H_=lambda pel,g,d,gap=15,**k:D(**hold(pel,k.pop('fR',FT['fR']),k.pop('fL',FT['fL']),g,d,lead='L',gap=gap,**{**E,**k}))
    w2=[H_((-4,34,0),(9,56,10),(.2,.98,.1),lean=2,twist=10,hyaw=8,fs=1,face='grin',wind=(1,0,0),drag=(-5,0,0)),H_((-6,33,0),(-6,60,-4),(-.95,.28,-.1),gap=13,lean=-4,twist=-76,hyaw=12,eR=(.3,-.9,.4),eL=(-.6,-.7,-.3),fs=2,face='grin',wind=(3,1,0),drag=(4,3,0)),H_((-7,32.4,0),(-8,60,-4),(-.98,.16,-.1),gap=13,lean=-6,twist=-82,hyaw=12,eR=(.3,-.9,.4),eL=(-.6,-.7,-.3),fs=3,face='angry',wind=(3,1,0))]
    a2=[H_((1,34,0),(12,54,-14),(.35,.35,-.87),gap=13,fL=(17,8,-6),lean=8,twist=-52,hyaw=8,fs=4,face='shout',wind=(-8,3,0),drag=(-6,0,0)),H_((6,29,0),(27,45,0),(.99,-.08,.1),fR=(-20,8,6),fL=(22,6,-6),pR=-26,lean=22,twist=-8,fs=5,face='shout',wind=(-17,8,0),drag=(-8,3,0)),H_((5,31,0),(17,58,6),(-.55,.83,.1),gap=-13,fR=(-17,8,6),fL=(20,6,-6),pR=-18,lean=8,twist=4,fs=6,face='shout',wind=(-8,3,0),drag=(6,3,0)),H_((7,28,0),(28,42,2),(.95,-.30,.05),fR=(-20,8,6),fL=(23,6,-6),pR=-28,lean=28,twist=-12,fs=7,face='shout',wind=(-13,12,0),drag=(0,8,0)),H_((6,28.6,0),(27,42,2),(.95,-.30,.05),fR=(-20,7,6),fL=(23,6,-6),pR=-24,lean=26,twist=-10,fs=8,face='angry',wind=(-6,4,0)),I(1,9,pel=(0,33,0))]
    ht=[D(**{**hits()[0],'wpn':('R',(.35,.93,.1),(-.9,.3,0)),'fs':2,'lit':.6}),D(**{**hits()[1],'wpn':('R',(.72,.68,.1),(-.6,.75,0)),'fs':3,'lit':.6})]
    sg=[D(yaw=44,hyaw=6,lean=30+b*2,pel=(-4,29-b,0),fR=(-15,6,7),fL=(11,6,-6),hR=(18,38,12),eR=(-.4,-.4,.8),wpn=('R',(.10,1,0),(1,0,0)),hL=(17,52-b,-3),eL=(.5,-.8,-.4),hpitch=-8-b*3,face='hurt',lit=.45,fs=i,smoke=[((27+b*2,56+b*2,4),2.6-b*.4)],wind=(-1,0,0)) for i,b in enumerate((0,1.6))]
    K=dict(yaw=46,pel=(-4,20.6,0),fR=(-20,6,8),fL=(-17,6,-7),kR=(1,-.2,.3),kL=(1,-.2,-.2),pR=-55,pL=-55)
    de=[D(pel=(-5,33,0),yaw=46,fR=(-14,6,7),fL=(10,7,-5),lean=0,hR=(6,48,20),wpn=('R',(.6,.8,.1),(-.8,.6,0)),hL=(20,56,-12),eR=(-.7,-.7,.5),eL=(.3,-.9,-.4),open='L',face='shock',lit=.35,fs=1,wind=(3,2,0)),D(**K,lean=14,hR=(8,37,16),hL=(20,37,-2),eR=(-.7,-.5,.6),eL=(.3,-.9,-.5),wpn=((14,37,7),(.92,.38,.1),(-.4,.9,0)),face='sad',lit=0,hpitch=-6,smoke=[((49,56,8),2.2),((-19,30,6),1.8)],wind=(-1,0,0)),D(**K,lean=18,hR=(8,37,16),hL=(20,37,-2),eR=(-.7,-.5,.6),eL=(.3,-.9,-.5),wpn=((14,37,7),(.92,.38,.1),(-.4,.9,0)),puff=1,face='sad',lit=0,hpitch=-2,smoke=[((52,61,8),2.4),((-18,34,6),1.6)],wind=(-1,0,0)),D(**K,lean=12,hR=(8,33,16),hL=(20,33,-2),eR=(-.7,-.5,.6),eL=(.3,-.9,-.5),wpn=((14,33,7),(.96,.22,.1),(-.3,.95,0)),face='sad',lit=0,hpitch=-16,smoke=[((52,58,8),1.6)],wind=(-1,0,0))]
    return [('Idle','',idle,'10 10 10 10'),('Run','',rn,'6 6 6 6 6 6'),('Warning 1','a mouthful of lamp oil',w1,'10 14 12'),('Attack 1','breathes fire (the long flame is an effect)',a1,'5 6 6 14 10'),('Warning 2','winds the staff round, back to us',w2,'7 8 12'),('Attack 2','low end, high end, low end again',a2,'4 10 5 14 8 9'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','swallowed some',sg,'16 16'),('Defeated','blows on the wick; it stays out',de,'10 14 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][0],R[2][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[5][2][2],R[6][2][0],R[8][2][0],R[9][2][2],R[9][2][3]],z=3,cols=4)
    else: import sheet; sheet.go('fire-spitter','Fire Spitter','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the small flames on the staff are part of the drawing; the long breath is not.',move=-2.2,fx=480)
