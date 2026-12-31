"""Wild rabbit: a long-eared field rabbit, warm brown with a dark-tipped ear and a white scut that flashes when it runs. Snow coat for the mountains."""
from wild import *
class Rabbit(Crit):
    BR='2a1814 4e3026 78502f a37348 c89a68 e6c594'; WHT='7e6a64 b8a496 e0d0bc f6ecd8 fffdf4'; INN='8a4a44 c07c70 e8b0a0'; TIP_='1a1012 33211e 55392f'
    rad=(9.2,9.8,7.6,4.6); cell=(80,72); gp=(38,14); zoom=.62; hk=1.16; fw,hw=3.2,5.4; hfoot=(9,1.9,1.7); thigh=(8.5,7.2,4.0); shn=(7.5,7.5); thn=(9,8.5)
    stand=dict(sp=[(-11,10.5),(-3,13),(7,11)],hd=(15.5,18.5),FN=(11.5,0),FF=(9.5,0),HN=(-9,0),HF=(-7.5,0),hp=-4)
    def __init__(s,snow=0):
        s.F=fur(s.BR,.09,(.9,.6,.9),gain=.94,bias=-.03); s.W=fur(s.WHT,.05,bias=.2); s.T=Mat(s.TIP_); s.I=Mat(s.INN,bias=.15)
        s.mat=s.F.w(lambda l,q,n:(l+(noise(q*[.6,.5,.8],1,3)-.5)*.2-.08*(q[:,1]>5),[(q[:,1]<-5.2+noise(q,.3,5)*2,s.W)])); s.leg=s.F; s.paw=s.F.w(bias=.1)
        if snow: s.F=fur('4a5a78 7e8ea8 b4c0d4 dce6f0 f4f8fc ffffff',.05,(.9,.6,.9)); s.W=s.F.w(bias=.1); s.T=Mat('0c0c14 1c1c28 34343f'); s.I=Mat('9a5a6c d8909c f4c0c4',bias=.1); s.mat=s.F.w(lambda l,q,n:(l+(noise(q*[.6,.5,.8],1,3)-.5)*.12,[(q[:,1]<-5.2+noise(q,.3,5)*2,s.W)])); s.leg=s.F; s.paw=s.F.w(bias=.05)
    def head(s,h,q):
        g=h.grp(); h.ell((0,0,0),(6.2,5.4,4.9),s.F,1.4,g); h.cone((2.5,-1.0,0),(6.6,-1.6,0),3.9,2.6,s.F,1.6,g); h.ell((6.8,-3.0,0),(2.0,1.4,2.1),s.W,.6,g); h.ell((3.4,-3.8,0),(3.2,1.8,3.0),s.W,.6,g); h.ell((9.0,-.8+q.get('nose',0),0),(1.0,.9,1.1),Mat('7a3834 b8665c e09a8c',bias=.15))
        e=q['ear']; E=q.get('ears') or (e,e)
        for z,e in((1,E[0]),(-1,E[1])):
            a=math.radians(102+e*70); d=A(math.cos(a),math.sin(a),.20*z*(1+.4*e)); ear(h,(-2.0,3.6,2.3*z),d,18,2.7,s.F,s.I,side=z,bend=(0,-1.5*e,1.2*z)); u=nrm(d); b=A(-2.0,3.6,2.3*z)+u*18+A(0,-1.5*e,1.2*z); h.cone(b-u*4,b,1.7,.9,s.T,.3)
        eye2(h,(3.2,1.4,4.3),(.45,.15,.9),q['eye'])
    def tailf(s,sp,q): p=sp.p(0,(-7.6,.55+q['tail']*.35,0)); sp.n.ell(p,(3.6,3.6+q['tail']*.6,3.4),s.W); sp.n.ell(p+A(-.2,2.2,0),(2.6,1.8,2.4),s.F)
def rows(s):
    D=s.D; S=s.stand
    up=dict(sp=[(-8,9.5),(-5,17),(-1.5,25)],hd=(2.5,33.5),FN=(7,17,-60),FF=(6,18,-60),HN=(-6,0),HF=(-4.5,0),hp=2)
    # hop: gather, push, stretch, land
    def hop(y): return [D(y,sp=[(-7,11),(0,15),(7,11.5)],hd=(15,18),FN=(9,0),FF=(7,0),HN=(-3,0),HF=(-1,0),hp=-6),D(y,sp=[(-10,14),(-1,17),(8,17.5)],hd=(17,24),FN=(14,8,-20),FF=(12,8,-20),HN=(-12,2,-50),HF=(-10,2,-50),hp=2,ear=.2),D(y,dy=4,sp=[(-10,15),(-1,16),(9,14)],hd=(18,19),FN=(17,3,-10),FF=(15,4,-10),HN=(-15,8,-60),HF=(-13,8,-60),hp=-8,ear=.35,tail=1),D(y,sp=[(-10,16),(-1,14.5),(7,9.5)],hd=(15,15),FN=(10,0),FF=(12,0),HN=(-8,6,-20),HF=(-6,6,-20),hp=-10,ear=.1,tail=.6)]
    def run(y): e=dict(ear=.5 if y==UP else .86,eye='wide',tail=1.4); return [D(y,dy=5,sp=[(-13,13),(-3,14.5),(9,13)],hd=(19,16.5),FN=(23,6,10),FF=(20,8,10),HN=(-22,5,-70),HF=(-20,7,-70),hp=2,**e),D(y,dy=0,sp=[(-12,15),(-3,14),(7,10)],hd=(17,14),FN=(13,0,-10),FF=(10,1,-10),HN=(-14,10,-40),HF=(-12,11,-40),hp=-4,**e),D(y,dy=2,sp=[(-6,12),(1,17),(7,12)],hd=(16,16),FN=(0,2,-60),FF=(3,2,-60),HN=(6,4,10),HF=(8,5,10),hp=-2,**e),D(y,dy=0,sp=[(-9,9.5),(-2,14),(7,14.5)],hd=(17,20),FN=(13,8,-30),FF=(11,9,-30),HN=(-3,0,-6),HF=(-1,0,-6),hp=6,**e)]
    lie=dict(sp=[(-11,8),(-2,9.5),(8,7.5)],hd=(16,11),FN=(16,0),FF=(15,0),HN=(-9,0),HF=(-7,0))
    return [('Stand down',[D(DN),D(DN,nose=.7,hd=(15.5,18))],'36 8'),('Stand side',[D(SD),D(SD,nose=.7,ears=(0,.25)),D(SD,hd=(15.5,18),ears=(.1,0))],'36 8 20'),('Stand up',[D(UP),D(UP,ears=(.3,0))],'36 10'),
     ('Hop down',hop(DN),'5 5 7 5'),('Hop side',hop(SD),'5 5 7 5'),('Hop up',hop(UP),'5 5 7 5'),
     ('Bolts down',run(DN),'4 4 4 4'),('Bolts side',run(SD),'4 4 4 4'),('Bolts up',run(UP),'4 4 4 4'),
     ('Nibbles',[D(TQ,hd=(17.5,9),hp=-38,sp=[(-11,11.5),(-3,13.5),(7,10)],ear=.15),D(TQ,hd=(17.5,8.3),hp=-44,sp=[(-11,11.5),(-3,13.5),(7,10)],ear=.2,nose=.8),D(TQ,hd=(16,14),hp=-12,ear=.05,nose=.6,straw=1)],'12 8 26'),
     ('Notices you',[D(TQ,**dict(up,eye='wide',hy=10)),D(TQ,**dict(up,eye='wide',hy=10,ears=(.12,-.08),nose=.7))],'30 8'),
     ('Freezes',[D(TQ,**dict(lie,eye='wide',ear=.95,hd=(16,9.5)))],'40'),
     ('Turns and springs',[D(SD,sp=[(-7,9),(0,13),(6,9)],hd=(13,14),FN=(9,0),FF=(7,0),HN=(-2,0),HF=(0,0),ear=.6,eye='wide',hy=-20),D(50,dy=9,sp=[(-10,12),(-2,17),(7,18)],hd=(14,25),FN=(14,10,-40),FF=(12,12,-40),HN=(-13,2,-70),HF=(-9,4,-70),roll=-16,hp=8,ear=.5,eye='wide',tail=1.4)],'6 8'),
     ('Washes its ears',[D(TQ,**dict(up,hp=-20,hd=(3,31),FN=(9,27,70),FF=(7.5,28,70),eye='shut',ears=(.0,0))),D(TQ,**dict(up,hp=-34,hd=(4.5,30),FN=(8,33,100),FF=(8.5,25,60),eye='shut',ears=(-.75,.1),hr=14)),D(TQ,**dict(up,hp=-38,hd=(4.5,29.5),FN=(10,29,60),FF=(9.5,28,60),eye='shut',ears=(-.9,.1),hr=18))],'9 9 9'),
     ('Thumps a warning',[D(SD,ear=-.05,eye='wide',HN=(-8,5,20),sp=[(-11,12.5),(-3,14),(7,12)],hd=(15.5,21),hp=6),D(SD,ear=-.05,eye='wide',hd=(15.5,20),hp=4)],'7 7'),
     ('Lies down',[D(TQ,**dict(lie,ear=.55)),D(TQ,**dict(lie,ear=.6,hd=(16,10.4)))],'40 40'),('Sleep',[D(TQ,**dict(lie,ear=.98,eye='shut',hd=(15.5,8.4),hp=-6)),D(TQ,**dict(lie,ear=.98,eye='shut',hd=(15.5,8),hp=-6,sp=[(-11,8.6),(-2,10.3),(8,8)]))],'44 44'),
     ('Held in time',[D(SD,post=held,dy=5,sp=[(-13,13),(-3,14.5),(9,13)],hd=(19,16.5),FN=(23,6,10),FF=(20,8,10),HN=(-22,5,-70),HF=(-20,7,-70),hp=2,ear=.86,eye='wide',tail=1.4)],'hold')]
if __name__=='__main__': go('field-rabbit','Field Rabbit',Rabbit(),rows,(150,88,40)); go('snow-hare','Snow Rabbit',Rabbit(1),rows,(78,98,132))
