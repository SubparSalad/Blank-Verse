"""Late Lampman: a soldier of the Lamp Cities, 312 years late for his post. Lamplighter's pole for a lance, kettle helmet with a wick on the brow. He surrenders; nobody is killed."""
from folk import *
CREAM=cloth('3c3230 6e6052 a08f76 cab894 ecdfb8 fffbe2',.07,2,bias=.04); TEAL=cloth('0c2428 163e40 256060 3d8580 6cb0a2 a8dcc4',.08,4); PNT=cloth('2a1e1c 48362c 6b5340 8e7354 b0946c',.08,5); BR=weather(BRASS,.4,.08,3); STACHE=Mat('5a4636 8c7458 bca27c e0c8a0 f8ecd0',bias=.22)
def quilt(l,q,n):
    d=(np.abs(((q[:,1]+q[:,2]*.9)%5)-2.5)<.42)|(np.abs(((q[:,1]-q[:,2]*.9)%5)-2.5)<.42); fr=(q[:,0]>0)&(np.abs(q[:,2])<1.0); return np.where(d,l-.17,l),[(fr,TEAL)]
QU=Mat('3c3230 6e6052 a08f76 cab894 ecdfb8 fffbe2',bias=.17,pat=quilt)
class Late(Folk):
    sk='tan'; coat=QU; sleeve=CREAM; cuff=TEAL; pant=PNT; boot=Mat('17110f 2c211c 45362c 63503f 86705a'); cap=BR; glove=GLV; tail=(CREAM,13,24,336,5); belt=TEAL; brow=(74,52,40); eye=(50,60,66); lit=1.
    def hat(s,H,q):
        H.ell((-1.2,1.6,0),(6.6,5.4,6.8),STACHE,.6); moustache(H,STACHE,6.0,2.6,1.7)
        g=H.grp(); H.ell((-.4,5.8,0),(8.0,6.8,7.9),BR,1.4,g); [H.ring((-.4,4.6-.3*i,0),(-.05,1,0),8.4+i*1.5,.95,BR,1.02,1.6,g) for i in range(4)]; H.ring((-.4,6.6,0),(0,1,0),8.1,.6,TEAL); H.cone((-.4,11,0),(-.4,13,0),1.5,1.1,BR)
        on=q['lamp']; H.cone((8.0,6.0,0),(8.6,9.0,0),2.2,1.9,IRON); H.ell((8.9,9.8,0),(1.7,2.4,1.7),LAMP if on>.25 else DARK); H.ring((8.6,7.6,0),(.2,1,0),2.2,.5,BRASS)
        if on>.25: H.glow((11,9,0),16,.6*on,(255,190,90))
        H.curve([(1.0,2,6.4),(2.0,-4,5.8),(3.6,-8.6,0)],.7,.7,STRAP,6); H.curve([(1.0,2,-6.4),(2.0,-4,-5.8),(3.6,-8.6,0)],.7,.7,STRAP,6)
    def gear(s,B,W,q):
        # gorget, small breast lamp plate, sash and oil can
        g=B.grp(); B.ring((.6,25.4,0),(.1,1,0),5.2,1.8,BR,1.25,1,g,x=(0,0,1)); B.curve([(4.2,24.6,-6.6),(6.6,18,-1),(5.6,10,5),(1,5.6,7.2)],1.5,1.5,TEAL,8); B.disc((6.9,19.6,-1.8),(1,.1,-.1),2.7,.7,BR)
        o=q['belt']; o.cone((-1.5,-2,9.2),(-1.5,-7.5,9.6),3.0,3.3,COPPER,.4); o.cone((-1.5,-1.4,9.2),(-1.5,1.0,9.0),1.3,1.0,BRASS); o.ring((-1.5,-4,12),(0,0,1),1.8,.5,BRASS)
    def armgear(s,n,sh,el,w,side,B,q):
        b=B.at((0,s.shy+1.0,s.shw*side),rx(16*side)); g=n.grp(); b.ell((0,.6,.6*side),(4.9,4.2,4.4),BR,.5,g); b.ring((0,-1.4,.8*side),(0,1,0),4.7,.7,BRASS)
    def weapon(s,n,q,g,d,u):
        f,_=bone(n,g-d*(q.get('back_',32)),g+d,u); on=q['lamp']; f.cone((0,0,0),(68,0,0),1.35,1.25,WOOD); f.cone((-1,0,0),(3,0,0),1.7,1.6,IRON); [f.cone((x,0,0),(x+2,0,0),1.9,1.9,BR) for x in(18,44,62)]
        f.cone((66,0,0),(72,0,0),1.9,1.5,BR); f.cone((72,0,0),(81,0,0),1.5,.25,STEEL); f.curve([(68,0,0),(71,-4.6,0),(76,-5.6,0),(77.4,-2.6,0)],1.05,.5,STEEL,7); f.cone((66,1.6,0),(70,4.6,0),1.3,1.0,BR); f.cone((70,4.6,0),(74,5.2,0),1.7,1.1,BR)
        if on>.25: f.cone((74.6,5.4,0),(78.6,6.0,0),1.9,.4,FIRE); f.cone((74.6,5.4,0),(76.4,5.7,0),1.1,.4,LAMP); f.glow((76,4,0),20,.6*on,(255,170,70))
M=Late(); C=dict(size=(256,168),foot=(98,20)); D=lambda **k:M.shot(k,**C)
def soldier_rows(D,floor=FLOOR,wake=None,thrust3=True):
    idle=[D(**pole_ready(0)),D(**pole_ready(.8)),D(**pole_ready(1.4,hyaw=10)),D(**pole_ready(.8))]
    mv=[D(**march(i,(15,46,1),(.86,.5,.04))) for i in range(6)]
    w1=[D(**p) for p in POLE_WARN]; at=[D(**p) for p in POLE_THRUST]; R=[('Idle','',idle,'13 13 13 13'),('Run','',mv,'6 6 6 6 6 6'),('Warning 1','draws the pole back',w1,'6 8 12'),('Attack 1','lunge',at,'3 14 6 7')]
    if thrust3: R+=[('Attack 2','three thrusts, each with its own draw',[D(**p) for p in POLE_THREE],'8 6 8 10 14 6 7')]
    ht=[D(**p) for p in hits()]; sg=[D(**lean_on(0)),D(**lean_on(1.6))]; de=[D(**p) for p in yields(floor)]
    return R+[('Hit','high and low',ht,'28 28'),('Held in time','',[held(at[0])],'hold'),('Staggered','props himself on the pole',sg,'16 16'),('Defeated','gives up, hands where you can see them',de,'10 12 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(**pole_ready(0)),D(**march(1,(15,46,1),(.86,.5,.04))),D(**POLE_WARN[1]),D(**POLE_THRUST[1]),D(**lean_on(0)),D(**yields(FLOOR)[2])],z=4,cols=3)
    else:
        import sheet; R=soldier_rows(D); a=R[0][2][0]; w=D(lean=2,pel=(-1,38,0),fR=(-9,6,6),fL=(8,6,-5),hR=(16,52,16),wpn=('R',(.05,1,0),(1,0,0)),hL=(8,66,-6),eL=(.5,-.6,-.4),face='calm',lamp=.2)
        ha=held(a); mix=a.copy(); k=(np.arange(a.shape[0])<a.shape[0]*.60); mix[k]=ha[k]; R.insert(2,('Entrance','wakes out of the amber, rubs his eyes',[ha,mix,w,D(**pole_ready(0,face='shock'))],'40 10 24 12')); sheet.go('late-lampman','Late Lampman','Chapter 2 foe. First pass, free method. # drawings.',R,C,rough='the pole crosses the face in one or two drawings.',move=-1.8,fx=470)
