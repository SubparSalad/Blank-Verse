"""Rest Robber: goes into the stopped places at night and takes things out of people's pockets. Hood, scarf, a sack of amber, a hooked knife. An adult, caught and let go."""
from folk import *
NAVY=cloth('10121e 1e2338 313a58 4a5678 6a789a',.08,2); MUST=cloth('4a2c10 7c4e18 b27a26 dca544 f6cf7a',.08,3); PNT=cloth('1a1414 2c2422 453a35 625449 82705e',.08,5); SACK=cloth('2e2018 52392a 7c5a40 a58058 cba87c',.10,6); AMG=Mat('b0480c e07a14 ffae32 ffd668 fff4c0',bias=.3,gain=.75,gloss=.4,glow=1)
class Thief(Folk):
    sk='fair'; coat=NAVY; sleeve=NAVY; cuff=SACK; pant=PNT; boot=Mat('17100d 2b1d17 45301f 5f452c 7c5d3e'); glove=GLV; belt=STRAP; tail=(NAVY,13,60,300,6); shw=8.0; chest=(5.6,7.4,7.6); waist=(4.8,6.8,6.0); brow=(60,34,26); eye=(66,96,70); mouth=False; loose=.94
    def hat(s,H,q):
        g=H.grp(); H.ell((-1.8,1.4,0),(7.8,8.0,7.6),NAVY,1.6,g); H.ell((-4,-3,0),(6.4,6.4,7.0),NAVY,2,g); H.chain([(-5,5,0),(-9.6,4.6,0),(-13,1.4,0)],[5.2,3.2,.6],NAVY,2,g); H.ring((3.6,1.4,0),(1,.12,0),6.7,1.2,NAVY,1.12,.8,g,x=(0,1,0))
        g=H.grp(); H.ell((3.0,-4.6,0),(5.6,3.3,5.6),MUST,1.2,g); H.ring((.6,-7.8,0),(.3,1,0),6.0,2.3,MUST,1.06,1.4,g); wd=H.R.T@A(*q['wind']); a=A(-6,-7,2); H.chain([a,a+A(-4,-1,1)+wd*.3,a+A(-7,-5,2)+wd*.7,a+A(-9,-9,2)+wd*1.0],[2.4,2.3,2.0,.5],MUST,.6); H.chain([a+A(0,-1,1),a+A(-2,-5,2)+wd*.25,a+A(-4,-9,3)+wd*.55],[2.2,2.0,.5],MUST,.6)
        locksh(H,[((5.4,4.4,1.4),(.6,-.7,.3),3.6,1.4),((5.2,4.4,-1.8),(.6,-.7,-.2),4.2,1.4)],Mat('4a2014 7c3a1e b05a2c d88848'))
    def gear(s,B,W,q):
        B.curve([(-3,26,-6.5),(6.2,20,-1.6),(5.4,10,4.6),(0,5,7)],1.1,1.1,STRAP,8)
        o=q['belt']; o.cone((-1.6,-1.5,8.2),(-1.8,-5.5,8.8),2.3,2.7,LEATHER,.3); [o.ring((4.6-k*2.4,-2.4,6.4+k*.6),(.3,0,1),1.5,.5,BRASS) for k in range(3)]; o.disc((2.6,-4.6,8.6),(.4,0,1),1.7,.5,BRASS)
        if q.get('sack',1):
            b=B.at((-9.0,14,-2),rz(-6)); g=b.grp(); b.ell((0,-2,0),(6.4,8.0,7.2),SACK,1.4,g); b.cone((1.5,5,0),(3.2,8.6,0),3.0,1.7,SACK,1.4,g); b.ring((2.6,7.2,0),(.4,1,0),2.2,.7,ROPE)
            for c,d,w in(((-1,6.4,2.6),(-.4,1,.3),2.4),((-3.4,4.6,-1.5),(-.7,1,-.2),2.0),((-4.8,-1,4.6),(-1,.3,.6),1.9)): b.cone(c,A(*c)+nrm(d)*5.2,w,.5,AMG,.2)
            b.glow((-2,8,4),16,.5,AMBC)
    def weapon(s,n,q,g,d,u):
        f=n.at(g,frame(d,u)); f.cone((-3.6,0,0),(3.0,0,0),1.35,1.25,STRAP); f.ell((-4.4,0,0),1.5,BRASS); f.box((3.4,0,0),(.7,2.7,1.1),.4,BRASS); f.plate((3.6,0,0),I3,[(0,-1.5),(9,-2.2),(15.5,-.6),(19.5,3.8),(14,2.4),(8,1.6),(0,1.6)],.5,.35,KN)
def pk(l,q,n): return l,[(q[:,1]<-.5,STEEL)]
KN=Mat('2a2c36 4c515e 767e8a a4acb2 d6dcd8',gloss=.4,pat=pk); M=Thief(); C=dict(size=(210,156),foot=(92,20)); D=lambda **k:M.shot(k,**C)
def rd(b=0,**k): return {**dict(pel=(-3,31-b,0),fR=(-15,6,7),fL=(13,6,-6),hR=(6,38-b,20),hL=(17,44-b,-8),wpn=('R',(.86,.45,.1),(-.45,.86,0)),lean=20,twist=8,hyaw=4,eR=(-.9,-.3,.6),eL=(.2,-.9,-.4),wind=(-4-b,1+b,0)),**k}
WARN=[rd(0,lean=22,pel=(-4,29,0)),rd(0,lean=12,twist=30,pel=(-7,28,0),hR=(-14,40,20),hL=(16,50,-8),wpn=('R',(.98,-.1,.15),(.1,1,0)),face='angry',wind=(3,2,0)),rd(0,lean=10,twist=34,pel=(-8,27.4,0),hR=(-16,40,20),hL=(16,51,-8),wpn=('R',(.98,-.1,.15),(.1,1,0)),face='angry',wind=(3,1,0))]
STAB=[rd(0,lean=24,twist=6,pel=(2,31,0),fL=(20,10,-6),pL=12,fR=(-17,8,7),pR=-20,hR=(14,44,18),wpn=('R',(1,0,0),(0,1,0)),face='angry',wind=(-14,6,0)),rd(0,lean=36,twist=-28,pel=(10,26,0),fL=(26,6,-6),fR=(-21,8,7),pR=-36,hR=(38,42,8),hL=(0,40,-22),eL=(-.8,-.3,-.6),wpn=('R',(1,.05,-.05),(-.05,1,0)),face='angry',wind=(-20,12,0)),rd(0,lean=34,twist=-26,pel=(9,26.6,0),fL=(26,6,-6),fR=(-21,7,7),pR=-30,hR=(37,42,8),hL=(0,40,-22),eL=(-.8,-.3,-.6),wpn=('R',(1,.02,-.05),(-.05,1,0)),face='angry',wind=(-10,6,0)),rd(1,lean=22,pel=(1,30,0),fL=(17,6,-6),hR=(14,40,18))]
def rows():
    run=[]
    for i in range(6): p=march(i,(15,46,1),(.86,.5,.04)); sw=math.cos(i*math.pi/3); p.update(lean=30,pel=(0,p['pel'][1]-3,0),hR=(-6-12*sw,38+4*abs(sw),18),hL=(10+12*sw,40+4*abs(sw),-12),eR=(-.8,-.3,.6),eL=(-.4,-.8,-.4),wpn=('R',(-.75,-.3,.3),(-.3,.75,0)),wind=(-20,8+(i%3)*2,0),hyaw=4); run.append(D(**p))
    dodge=[D(**rd(0,lean=2,pel=(-10,30,0),fR=(-22,8,7),fL=(3,12,-6),pL=20,hL=(14,54,-10),wind=(16,6,0))),D(**rd(0,lean=14,pel=(-16,34,0),fR=(-26,14,7),fL=(-6,16,-6),pR=-20,wind=(18,10,0),x=0)),D(**rd(2,lean=26,pel=(-12,26,0),fR=(-26,6,7),fL=(2,6,-6),wind=(6,10,0)))]
    ht=[D(**{**p,'wpn':('R',(.6,.6,.3),(-.6,.6,0))}) for p in hits()]; st=lambda b:dict(yaw=42,hyaw=8,lean=36+b*2,pel=(-4,28-b,0),fR=(-16,6,7),fL=(10,6,-5),hR=(6,24-b,20),hL=(13,30-b,2),eR=(-.8,.2,.6),eL=(.8,.3,0),hpitch=-14-b*2,face='hurt',wpn=('R',(.6,-.7,.2),(.7,.6,0)),wind=(-1,0,0))
    fl=((22,1.8,26),(1,0,.2),(0,.1,1)); de=[D(**p) for p in yields(fl)]
    fle=[D(**rd(0,face='shock',lean=4,twist=20,hyaw=60,pel=(-3,34,0),hR=(-6,46,20),hL=(12,50,-12),open='RL',wpn=None)) ]
    at=[D(**p) for p in STAB]
    return [('Idle','shifts its weight',[D(**rd(b)) for b in(0,.9,1.6,.9)],'11 11 11 11'),('Run','low and fast',run,'5 5 5 5 5 5'),('Dodge','back step',dodge,'5 6 10'),('Warning 1','knife arm goes back',[D(**p) for p in WARN],'5 7 11'),('Attack 1','stab',at,'3 3 16 8'),('Hit','high and low',ht,'28 28'),('Held in time','',[held(at[1])],'hold'),('Staggered','',[D(**st(b)) for b in(0,1.6)],'16 16'),('Defeated','gives up, hands where you can see them',de,'10 12 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(**rd()),D(**WARN[1]),D(**STAB[1]),D(**yields(((22,1.8,26),(1,0,.2),(0,.1,1)))[2])],z=4,cols=4)
    else: import sheet; sheet.go('rest-robber','Rest Robber','Chapter 2 foe. First pass, free method. # drawings.',rows(),C,rough='the scarf ends could move more.',move=-3.0,fx=470)
