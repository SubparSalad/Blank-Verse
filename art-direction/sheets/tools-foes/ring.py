"""Ring Dancer: throws two great bladed rings and never stands on more than one foot for long."""
from folk2 import *
import sys
SILK=cloth('4a0a2e 7e124a b82468 e64a86 ff8cb4',.04,4); GOLD=Mat('6a4400 ac7400 e8a800 ffd42c fff08a',gloss=.7,bias=.06); TEAL=cloth('04343a 0a5a60 14888c 2cbcb6 7ce8dc',.04,3); CREAM=cloth('8a7a58 bcae84 e4d8b0 fff6dc',.04,2); LTH=Mat('1c100a 341e10 503020 72482e 9a6a44'); STL=Mat('1c222a 3c4852 667784 9aaeb8 e4f4f8',gloss=.9); HAIR=Mat('05050c 10101c 202032 34344c 505070',gloss=.4)
def ring(f,r=10.5,q=None):
    f.ring((0,0,0),(0,0,1),r,1.35,STL); f.ring((0,0,0),(0,0,1),r-2.2,.6,GOLD)
    for i in range(8):
        a=i*math.pi/4; u=A(math.cos(a),math.sin(a),0); v=A(-u[1],u[0],0); f.cone(u*(r+.4)+v*1.2,u*(r+4.2)-v*2.2,1.3,.15,STL,.4)
    f.cone((-2.4,-r,0),(2.4,-r,0),1.8,1.8,TEAL,.3)
class Ring(Big):
    k=1.0; sk='tan'; coat=SILK; sleeve=None; cuff=GOLD; pant=TEAL; boot=Mat('6a4400 ac7400 e8a800 ffd42c fff08a'); bootcuff=CREAM; belt=GOLD; buckle=GOLD; chest=(5.8,7.6,8.0); waist=(4.6,6.4,5.4); hw=.92; bw=.82; nk=.85; ar=.9; lr=.9; hs=2.3; bs=.88; glove=None; loose=1.14; brow=(20,20,30); eye=(40,140,100); lip=(190,50,80); tail=None; bstrap=False; bare=True; capsl=True
    def __init__(s): super().__init__(); d=1.03; s.hipw=4.4; s.shw=8.0; s.shy=21.8*d; s.thigh=18.6*d; s.shin=17.8*d; s.ua=12.6*d; s.fa=12.4*d; s.neck=(1.4,33.6*d,0)
    def armgear(s,n,sh,el,w,side,B,q):
        g=n.grp(); n.ell(sh,3.8,SILK,.8,g); n.ring(el*.6+w*.4,nrm(w-el),3.0,.9,GOLD); n.ring(w-nrm(w-el)*1.6,nrm(w-el),2.7,.8,GOLD)
    def hat(s,H,q):
        wd=H.R.T@A(*q['wind'])
        g=H.grp(); H.ell((-1.6,2.2,0),(6.9,5.9,6.8),HAIR,1.4,g); H.ell((-5.6,6.6,0),(3.8,3.6,3.8),HAIR,1.0); H.ring((-5.0,5.2,0),(-.5,1,0),3.0,.9,GOLD)
        H.chain([(-7.6,8.0,0),A(-12,7,0)+wd*.35,A(-14.6,-1,0)+wd*.75,A(-13,-10,0)+wd*1.1],[2.4,2.8,2.0,.4],HAIR,.9)
        [H.chain([(2.8,5.0,3.6*z),A(6.8,2.4,5.0*z),A(5.6,-3.0,6.2*z)+wd*.2],[1.4,1.1,.3],HAIR,.4) for z in(1,-1)]
        H.ring((.4,3.4,0),(-.2,1,0),6.7,.55,GOLD); H.ell((7.0,4.4,0),(.9,1.3,1.2),TEAL); [H.ell((-1.2,-3.6,6.6*z),(1.3,1.6,.9),GOLD) for z in(1,-1)]
    def gear(s,B,W,q):
        k=s.k; g=B.grp(); B.ell((.2,8.6*k,0),(4.6,3.4,5.2),s.skin,1.4,g); B.ring((1.2,28.4*k,0),(.14,1,0),3.6,.8,GOLD,1.1,1.0); B.ell((6.4,20*k,0),(1.2,1.8,1.8),GOLD,.3); B.curve([(1.6,13.2*k,-7),(5.6,12.4*k,0),(1.6,13.2*k,7)],.9,.9,GOLD,9)
        t=A(*q['wind']); wd=B.R.T@t; fl=q.get('fl',0)
        for z,ph in((5.4,0),(-5.4,2.2)):
            p=[A(-3,26*k,z),A(-11,24*k+math.sin(ph+fl)*3,z*1.4)+wd*.6,A(-17,16*k+math.sin(ph+fl+1.6)*4,z*1.9)+wd*1.1,A(-24,13*k+math.sin(ph+fl+3.2)*5,z*2.1)+wd*1.6]; B.chain(p,[1.9,2.1,1.7,.5],CREAM,.8)
        o=q['belt']; w=o.R.T@t
        for dx,sg,m in((7.0,1,SILK),(-6.6,-1,SILK)):
            G=np.zeros((4,4,3))
            for i in range(4):
                for j in range(4): G[i,j]=A(dx+sg*i*.9,-i*6.0,(j-1.5)*3.0*(1-.14*i))+w*.16*i
            o.sheet(G,.8,m,.5)
    def extra(s,n,q):
        for side in('R','L'):
            v=q.get('r'+side,(0,0,0))
            if v is not None:
                off,a,yw=v if len(v)==3 and not isinstance(v[0],(int,float)) else ((0,-9,1 if side=='R' else -1),0,-20)
                f=n.at(q['w'+side]+A(*off),ry(yw)@rz(a)); n.S.layer='weapon' if side=='R' else 'body'; ring(f,10.5,q); n.S.layer='body'
        for c,a,yw,*t in q.get('loose',()): ring(n.at(A(*c)*s.k+A(q['x'],0,0),ry(yw)@rz(a)@rx(t[0] if t else 0)))
M=Ring(); C=dict(size=(360,260),foot=(172,24)); D=shooter(M,C); FT=dict(fR=(-13,6,9),fL=(13,6,-9))
def rows():
    OUT=((0,-9,1),0,-20); UP=((0,9,0),180,-20); FW=((10,0,0),90,-20); BK=((-10,0,0),-90,-20)
    I=lambda b=0,**k:D(**{**dict(pel=(-2,32-b*1.4,0),yaw=40,**FT,lean=4+b*2,twist=4,hyaw=8,hR=(-6,46+b*2,20),eR=(-.9,-.3,.6),hL=(20,50+b*1.5,-13),eL=(.2,-1,-.6),rR=((0,-9,2),b*30,-20),rL=((0,-9,-2),-b*30,-20),wind=(-3-b,0,0),fl=b*2.4),**k})
    idle=[I(0),I(.8),I(1.3,face='happy'),I(.6)]
    walk=[]
    for i,(fr,fl_,y) in enumerate((((10,6,6),(-10,9,-6),33),((4,6,6),(2,24,-6),35),((-4,6,6),(12,16,-6),36),((-10,9,6),(10,6,-6),33),((2,24,6),(4,6,-6),35),((12,16,6),(-4,6,-6),36))):
        sw=math.cos(i*math.pi/3); walk.append(D(pel=(0,y,0),yaw=42,fR=fr,fL=fl_,pR=(-34 if fr[1]>8 else 0),pL=(-34 if fl_[1]>8 else 0),lean=6,hyaw=8,hR=(-8-6*sw,48+4*abs(sw),20),eR=(-.9,-.2,.6),hL=(18+6*sw,52-4*abs(sw),-13),eL=(.2,-1,-.6),rR=OUT,rL=OUT,wind=(-6,1+i%2,0),fl=i*1.05))
    w1=[I(0,hR=(-10,56,19),rR=BK,twist=20,lean=-2),I(0,hR=(-16,62,17),rR=((-9,3,0),-70,-20),twist=34,hyaw=2,lean=-8,hL=(24,54,-10),face='angry'),I(0,hR=(-19,64,15),rR=((-9,4,0),-64,-20),twist=46,hyaw=0,lean=-12,hL=(25,57,-9),face='angry',fR=(-15,6,9),wind=(2,1,0))]
    S1=dict(fR=(-19,8,9),fL=(23,6,-9),pR=-28,yaw=42,hyaw=4)
    a1=[I(0,pel=(2,34,0),hR=(8,70,19),rR=UP,twist=-4,lean=8,eR=(0,-.3,1),fL=(17,8,-9),pR=-18,face='shout',wind=(-8,3,0)),D(pel=(9,29,0),**S1,lean=24,twist=-32,hR=(34,52,9),eR=(-.3,0,1),rR=None,hL=(-4,56,-16),eL=(-.7,-.2,-.7),rL=OUT,face='shout',wind=(-13,8,0),fl=1),D(pel=(9,29,0),**S1,lean=22,twist=-30,hR=(33,54,9),eR=(-.3,0,1),rR=None,hL=(-5,54,-16),eL=(-.7,-.2,-.7),rL=OUT,face='grin',wind=(-8,6,0),fl=2.6),I(.5,hR=(16,54,18),rR=((6,-6,0),40,-20))]
    X=dict(hR=(12,56,14),hL=(14,56,-8),eR=(-.4,-.8,.8),eL=(.1,-1,-.6),rR=((2,8,2),180,-20),rL=((2,8,-2),180,-20))
    w2=[I(0,**{**X,'face':'shut','lean':8}),I(0,**{**X,'hR':(2,72,16),'hL':(12,74,-10),'lean':-4,'pel':(-3,35,0),'fR':(-6,6,7),'fL':(2,24,-7),'pL':-40,'face':'angry','fl':2}),I(0,**{**X,'hR':(-8,70,19),'hL':(20,74,-12),'rR':BK,'rL':FW,'lean':-8,'pel':(-3,37,0),'fR':(-5,6,7),'fL':(3,28,-7),'pL':-44,'face':'shout','fl':4})]
    SP=lambda yw,pel,h,hl,**k:D(**{**dict(pel=pel,yaw=yw,fR=(-6,8,7),fL=(8,26,-7),pR=-20,pL=-44,lean=4,hyaw=4,hR=h,hL=hl,eR=(-.2,-.6,1),eL=(.1,-.6,-1),rR=((9,0,0),90,-20),rL=((-9,0,0),-90,-20),face='shout',wind=(-4,0,0)),**k})
    a2=[SP(40,(2,38,0),(26,54,14),(-20,56,-14),fl=0),SP(150,(8,40,0),(24,56,14),(-20,58,-14),fl=2,hyaw=-100,wind=(2,0,-6)),SP(290,(12,39,0),(26,52,14),(-20,56,-14),fl=4,hyaw=100,wind=(0,0,6)),D(pel=(10,27,0),yaw=42,fR=(-19,8,9),fL=(22,6,-9),pR=-24,lean=24,hyaw=4,twist=-14,hR=(30,34,16),eR=(-.5,-.2,.9),hL=(-10,50,-16),eL=(-.7,-.3,-.7),rR=((6,-7,0),40,-20),rL=OUT,face='grin',wind=(-6,3,0))]
    ht=[D(**{**hits()[0],'pel':(-6,34,0),'wpn':None,'hR':(-4,52,22),'hL':(10,66,-14),'rR':UP,'rL':((8,6,0),130,-20),'fR':(-14,6,9),'fL':(10,10,-9),'fl':2}),D(**{**hits()[1],'pel':(-3,30,0),'wpn':None,'lean':30,'hR':(12,38,18),'hL':(16,40,-4),'rR':OUT,'rL':OUT})]
    sg=[D(pel=(-2,28-b,0),yaw=42,**FT,lean=20+b*3,hyaw=8,hpitch=-10-b*3,hR=(16,24-b,18),eR=(-.7,-.3,.8),hL=(18,26-b,-8),eL=(.1,-.9,-.7),rR=((3,-9,1),14,-20),rL=((3,-9,-1),-10,-20),face='hurt',wind=(-1,0,0),fl=b) for b in(0,1.4)]
    S=dict(yaw=46,pel=(-4,11,0),fR=(17,6,14),fL=(20,6,-9),kR=(.2,1,.6),kL=(.3,1,-.5),pR=14,pL=14,rR=None,rL=None)
    LR=[((34,3,10),0,-20,78),((24,3,-16),0,20,78)]
    de=[D(pel=(-5,29,0),yaw=44,fR=(-9,6,9),fL=(11,10,-9),pL=20,lean=-14,hR=(-8,60,20),hL=(18,58,-16),eR=(-.9,-.3,.4),eL=(.4,-.8,-.4),open='RL',face='shock',rR=None,rL=None,loose=[((-24,66,14),40,-20),((28,62,-14),-30,20)],wind=(5,2,0),fl=2),D(**S,lean=16,hR=(14,22,14),hL=(16,24,-9),face='sad',hpitch=-14,loose=[((34,3,10),0,-20,78),((24,3,-16),0,20,78)]),D(**S,lean=6,hR=(18,40,7),hL=(18,40,-5),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),open='RL',face='shut',hpitch=6,loose=[((34,3,10),0,-20,78),((24,3,-16),0,20,78)]),D(**S,lean=24,hR=(20,36,7),hL=(20,36,-5),eR=(-.4,-.8,.8),eL=(.1,-1,-.7),open='RL',face='shut',hpitch=-12,loose=[((34,3,10),0,-20,78),((24,3,-16),0,20,78)])]
    return [('Idle','turns the rings on her wrists',idle,'12 12 12 12'),('Step','',walk,'8 8 8 8 8 8'),('Warning 1','winds one ring far back',w1,'8 9 14'),('Attack 1','throws it (the flying ring is an effect)',a1,'3 14 14 10'),('Warning 2','lifts onto one foot',w2,'10 8 14'),('Attack 2','spinning rush',a2,'5 5 5 16'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(a2[1])],'hold'),('Staggered','the rings are suddenly heavy',sg,'16 16'),('Defeated','sets the rings down and bows',de,'10 18 16 hold')]
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[1][2][1],R[2][2][2],R[3][2][1],R[4][2][2],R[5][2][1],R[6][2][0],R[8][2][0],R[9][2][1],R[9][2][3]],z=3,cols=5)
    else: import sheet; sheet.go('ring-dancer','Ring Dancer','New foe, fits any story. First pass, free method. # drawings.',rows(),C,rough='the flying ring and spin trails are effects still to draw.',move=-1.6,fx=500)
