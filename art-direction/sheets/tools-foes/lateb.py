"""Late Boarder: a marine of the Bell Cities, asleep in a Rest since the war. Bell-shaped helmet, bronze half-plate, a boarding axe and a coil of rope."""
from folk import *
from bell import GRN,BZ,VERD
WINE=cloth('1c0c18 36142a 582441 7c3a58 a45c76 cc909c',.08,2); PNT=cloth('16161e 24252f 393b46 545662 74767e',.08,5); GP=GRN.w(lambda l,q,n:(l+(noise(q,.4,5)-.5)*.16,[(noise(q,.22,8)>.70,VERD)])); LIN=cloth('5a4c44 8e7c6a bca88c dccca8 f4ead0',.08,3); HAIR=Mat('1c1010 34201a 523428 744e3a 9a7254')
AXP=[(1.4,4),(5,5.4),(10.5,8.6),(12.8,5.0),(13.2,-1),(11.6,-6),(8.6,-9.2),(5.6,-4.2),(1.4,-3)]
def pbl(l,q,n): e=np.hypot(q[:,0]-.5,q[:,1]-25.5)>10.4; return l+.05*(((q[:,0]*.8+q[:,1]*.4)%4)<1.1),[(e,STEEL)]
BLD=Mat('15141a 292629 3f3a3a 5c554e 7f7466',gloss=.25,pat=pbl)
class Boarder(Folk):
    sk='deep'; coat=WINE; sleeve=LIN; cuff=GP; pant=PNT; boot=Mat('120e10 251a18 3e2c24 5c4433 7c6148'); cap=GP; glove=GLV; tail=(WINE,15,40,320,5); belt=STRAP; loose=1.08; shw=9.4; chest=(6.8,8.4,9.2); waist=(6.0,7.2,7.4); brow=(20,12,14); eye=(40,30,26)
    def hat(s,H,q):
        beard(H,HAIR,3.4); g=H.grp()
        for y,r in((15.4,2.2),(14,4.6),(12,6.4),(9.6,7.2),(7.2,7.7),(5.2,8.3),(3.8,9.2),(2.8,10.3)): H.ring((-.8,y,0),(0,1,0),r-.6,1.5,GP,1.02,1.8,g)
        H.ell((-.8,9,0),(6.6,6.4,6.6),GP,1.6,g); H.ring((-.8,2.5,0),(0,1,0),10.4,.9,BZ); H.ring((-.8,8.6,0),(0,1,0),8.0,.6,BZ); H.cone((-.8,16.5,0),(-.8,18.6,0),1.5,1.2,BZ); H.ring((-.8,20.6,0),(0,0,1),1.9,.65,BZ)
    def gear(s,B,W,q):
        g=B.grp(); B.ell((1.0,19.4,0),(7.0,7.4,9.0),GP,1.4,g); B.ell((1.0,11,0),(6.4,3.6,8.0),GP,1.4,g); B.ring((.4,12.4,0),(0,1,0),7.0,.7,BZ,1.15,x=(0,0,1)); B.disc((8.0,19,0),(1,.1,0),2.8,.7,BZ); B.curve([(8.6,21,0),(9.3,18.6,0),(8.8,16.8,0)],.8,1.1,DARK,4)
        # rope coil across the body
        for k in(0,1,2): B.curve([(-3,26+k*.9,-7),(6.5+k*.3,22+k*1.3,-3),(8.0,14+k*1.2,3.4),(3,7+k*.8,8.6)],.85,.85,ROPE,10)
        o=q['belt']; o.box((1.0,-4,9.4),(3,3.4,1.6),.8,STRAP); o.box((1.0,-2.6,10.8),(3.2,1.4,.6),.5,BZ)
    def armgear(s,n,sh,el,w,side,B,q):
        b=B.at((0,s.shy+.8,s.shw*side),rx(18*side)); g=n.grp(); b.ell((0,.4,.6*side),(5.4,4.6,4.8),GP,.5,g); b.ring((0,-1.6,.8*side),(0,1,0),5.2,.8,BZ); [b.ring((0,-3.0-1.6*i,1.2*side),(0,1,0),4.8-.3*i,1.0,GP,1,1,g) for i in range(2)]
    def weapon(s,n,q,g,d,u):
        R=frame(u,d); f=n.at(g,R); f.cone((0,-16,0),(0,31,0),1.4,1.35,WOOD); f.cone((0,-17,0),(0,-14.6,0),1.9,1.9,BZ); [f.cone((0,y,0),(0,y+1.6,0),1.95,1.95,BZ) for y in(18,31)]
        f.plate((0,26,0),I3,AXP,.6,.35,BLD); f.cone((0,22.6,0),(0,29.6,0),2.2,2.2,BZ); f.cone((-1.5,26,0),(-8.4,27.6,0),2.0,.35,STEEL); f.cone((0,32,0),(0,38,0),1.2,.25,STEEL)
M=Boarder(); C=dict(size=(236,168),foot=(98,20)); D=lambda **k:M.shot(k,**C); FL=((12,2.8,28),(1,0,.12),(0,.1,1))
def rdy(b=0,**k): return axe_ready(b,**k)
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(**rdy()),D(**carry(1,(-2,40,17),(.35,.9,.1))),D(**CHOPW[1]),D(**CHOPA[1]),D(**hits()[0]),D(**yields(FL)[2])],z=4,cols=3)
    else:
        import sheet; mv=[carry(i,(-4+2*math.sin(i),38+(i%2),17),(-.72,.66,.15)) for i in range(6)]; stag=lambda b:dict(lean_on(b,(20,30,12)),wpn=((20,33,12),(0.02,-1,0),(1,0,0)))
        R=stock_rows(D,rdy,mv,CHOPW,CHOPA,hw=(('R',(-.3,.95,.1),(.95,.3,0)),('R',(.75,.62,.1),(.6,-.75,0))),stag=stag,floor=FL,names=('axe goes over his head','boarding chop')); a=R[0][2][0]; ha=held(a); mix=a.copy(); k=(np.arange(a.shape[0])<a.shape[0]*.62); mix[k]=ha[k]
        R.insert(2,('Entrance','wakes out of the amber, shakes his head',[ha,mix,D(**rdy(1,face='sleep',hyaw=-22)),D(**rdy(0,face='shock',hyaw=26))],'40 10 14 14')); sheet.go('late-boarder','Late Boarder','Chapter 2 foe. First pass, free method. # drawings.',R,C,rough='the rope coil hides part of the breastplate.',move=-1.6,fx=460)
