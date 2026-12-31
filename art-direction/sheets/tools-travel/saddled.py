"""The saddled horse, ridden and not. The body and gaits are the farm animals thread's cart horse (tools-farm-animals/horse.py); this file adds the tack and the rider."""
from tk import *; import horse as H, crew, skiff
from critter import loc
import harness
LEA=Mat('160b08 30170e 4e2816 6e3c20 92562e b87a46 d49c62',bias=.10); LEA2=LEA.w(bias=.0); PAD=Mat('101c2a 1a3048 27486a 39648a 5c88aa 8cb0c8',bias=.08)
TRIM=Mat('6a4a18 9c7a2c c8a448 ecd078',bias=.05); BR=BRASS.w(bias=.14)
BED=Mat('24281a 3e4428 5c6238 7c824c a0a466 c4c68a',bias=.08)
class Saddled(H.Horse):
    reins=None; saddle=True; seat=None; knee=None
    def tack(s,n,q):
        F=q['F']; hd=q['nb']; h=q['h']
        for k in (1,-1):                                                             # bridle
            mouth=h.P((19,-4.5,k*4.2)); n.ring(n.inv(mouth),(0,0,1),2.2,.85,BR); h.cone((19,-3,k*4.6),(6,6.5,k*5.2),.95,.95,LEA)
            a=n.inv(mouth)
            b=n.inv(s.reins[0 if k>0 else 1]) if s.reins is not None else n.inv(F(2).P((10,19.5,k*3.5)))
            mid=(a+b)/2+A(0,-6,k*5.5); n.curve([a,mid,b],.75,.75,LEA,14,.2)
        h.cone((19.5,.5,-5),(19.5,.5,5),1.05,1.05,LEA); h.cone((3,6.8,-5.2),(3,6.8,5.2),1.15,1.15,LEA); h.cone((3,6.8,5.3),(6,-5,5.6),.9,.9,LEA); h.cone((3,6.8,-5.3),(6,-5,-5.6),.9,.9,LEA)
        if not s.saddle: return
        g=n.grp()
        for u,dy,rz_ in ((-5.5,-1.0,13.6),(0,-1.0,13.5),(5.5,-1.0,13.4)):                     # blanket with a gold edge
            M=Mat(PAD.ramp,pat=lambda l,p,nn,dy=dy:(l+(noise(p,.5,7)-.5)*.1,[(p[:,1]<dy+.6,s.COAT),((p[:,1]>=dy+.6)&(p[:,1]<dy+3.0),TRIM)]),bias=.08)
            F(u).ell((u,dy,0),(6.6,16.6,rz_+.9),M,2.0,g)
        S_=F(1)
        S_.ell((1,15.6,0),(10.5,3.6,8.8),LEA,2.5,n.grp()); S_.ell((10.0,18.6,0),(3.0,4.6,4.6),LEA.w(bias=.16),1.5,n.grp()); S_.ell((10.4,23.0,0),1.7,BR)
        S_.curve([(-8.6,16.5,8),(-9.6,20.6,0),(-8.6,16.5,-8)],2.4,2.4,LEA.w(bias=.14),10,1.0)
        for z in (1,-1):
            S_.ell((2.5,8.5,z*13.9),(6.4,8.6,1.6),LEA2,.5,n.grp()); S_.ring((2.5,8.5,z*15.4),(0,0,1),5.0,.6,TRIM,e=1.2) if False else None
            S_.cone((4,6,z*15.8),(5.5,-1,z*17.6),1.0,1.0,LEA); S_.ring((5.8,-3.6,z*17.8),(0,0,1),3.0,.95,BR)
        harness.band(F,7,-1.0,15.4,13.7,LEA,1.5)                                                       # girth
        for z in (1,-1):
            n.curve([n.inv(F(6).P((8,8,z*14.6))),n.inv(F(13).P((14,2,z*14.8))),n.inv(F(20).P((23,0,z*9))),n.inv(F(20).P((27,-2,0)))],1.15,1.15,LEA,10,.3)
            bag=F(-12)
            bag.box((-13,3.5,z*16.0),(6.5,6.6,2.6),2.0,LEA.w(bias=.03)); bag.box((-13,8.2,z*16.6),(7.0,2.6,2.6),1.4,LEA.w(bias=.16)); bag.ell((-13,6.0,z*19.2),1.2,BR)
        roll=F(-10)
        roll.cone((-11,18.4,-9),(-11,18.4,9),4.4,4.4,BED.w(lambda l,p,nn:l+(noise(p,.45,9)-.5)*.14))
        for z in (-5,5): roll.ring((-11,18.4,z),(0,0,1),4.7,.8,LEA)
        for z in (1,-1): n.curve([n.inv(F(-10).P((-9,15,z*7))),n.inv(F(-22).P((-22,15.4,z*4))),n.inv(F(-30).P((-29,9,0)))],1.0,1.0,LEA,8,.3)
        s.seat=F(2).P((0.0,19.0,0)); s.knee=F(2).P((5.8,-3.6,0))
def make(coat='bay'):
    s=Saddled(coat); s.D=lambda yaw,cam=None,post=None,**k:k; return s
ME=make()
def walkp(yaw,**k): ME.stride=11; return ME.walk(yaw,**k)
def trotp(yaw,**a): ME.stride=11; return H.rest(ME)[7](yaw,**dict(dict(ne=54,hp=-42,ta=-16,wind=.25,ear=.05),**a))
def gallop(yaw): return ME.run(yaw,ne=34,hp=-26,tail='fly',wind=.9,ear=.25)
def acts(): return {n:f for n,f,t in H.rows(ME)}
# ---------------------------------------------------------------- pictures
SZ=(256,200); FT=(118,26)
DOWN,SIDE,UP=76,ME.SIDE,-104
def horse_(pose,yaw,reins=None,saddle=True):
    n=N(); ME.reins=reins; ME.saddle=saddle; p=dict(pose); p['root']=(A(0,0,0),I3); ME.build(p,n.S)
    b=shot(n,yaw=yaw,size=SZ,foot=FT); b.n=n; b.yaw=yaw; b.seat=None if ME.seat is None else ME.seat.copy(); return b
def person_(ch,pose,b,at,tR=None,tL=None):
    """a person at the scene point `at`, on a sheet the size of the horse's, so it can be kept as a layer of its own"""
    V=lambda p:ry(-b.yaw)@(A(*p)-A(*at))
    pose=dict(pose); pose.setdefault('norope',1)
    if tR is not None or tL is not None: pose=crew.reach(ch,pose,tR=None if tR is None else V(tR),tL=None if tL is None else V(tL))
    else: pose['held']=None
    P,_=crew.person(ch,pose); x,y,z=b.px(at)
    e=Buf(np.zeros_like(b.img),np.zeros_like(b.al),np.full_like(b.Z,-9999),None,b.foot)
    h,w=P.al.shape; X0,Y0=int(round(x))-70,int(round(y))-(152-16)
    BH,BW=b.al.shape; sx,sy=slice(max(0,X0),min(BW,X0+w)),slice(max(0,Y0),min(BH,Y0+h)); tx,ty=slice(sx.start-X0,sx.stop-X0),slice(sy.start-Y0,sy.stop-Y0)
    k=P.al[ty,tx]; e.img[sy,sx][k]=P.img[ty,tx][k]; e.al[sy,sx][k]=True; e.Z[sy,sx][k]=P.Z[ty,tx][k]+z
    return e
def together(b,r):
    """the horse with its rider: whichever is nearer wins. Also the horse's parts that pass in front of the rider"""
    c=mix(b,r); img=done(c)
    hi=done(b); k=r.al&b.al&(b.Z>r.Z); k=nd.binary_dilation(k)&r.al&b.al&(b.Z>r.Z-1.5)
    fr=np.zeros_like(img); fr[k]=img[k]
    return img,hi,done(r),fr
HSEAT=21.0                                                                      # hips this far above the rider's ground point
def ride_pose(ch,yaw,lean=4,bounce=0.,**k):
    return dict(dict(yaw=yaw,lean=lean,bob=HSEAT-skiff.fk_hip(ch),sit=1,fR=(.22,-.13,.48),fL=(.22,-.13,.48),kR=(1,.3,.55),kL=(1,.3,.55),eR=(-.6,-.7,.6),eL=(-.6,-.7,.6)),**k)
def rider(who):
    """the townsperson without the long cloak, which would hide the legs in the saddle"""
    ch=dict(crew.cast(who)); ch['extras']=[e for e in ch.get('extras',()) if not getattr(e,'__qualname__','').startswith('cloak')]; return ch
def ridden(pose,yaw,who='traveller',lean=4,lift=0.,hands=(13,5)):
    ch=rider(who)
    b0=horse_(pose,yaw); seat=b0.seat
    tR=seat+A(hands[0],hands[1],4.5); tL=seat+A(hands[0],hands[1],-4.5)
    b=horse_(pose,yaw,reins=(tR,tL))
    at=b.seat+A(0,-HSEAT+2.0+lift,0)
    r=person_(ch,ride_pose(ch,yaw,lean),b,at,tR=tR,tL=tL)
    img,hi,ri,fr=together(b,r)
    q=b.px(b.seat)
    return dict(img=img,horse=hi,rider=ri,front=fr,pts=dict(seat=[round(float(q[0]),1),round(float(q[1]),1)]))
def bare(pose,yaw,**k):
    b=horse_(pose,yaw,**k); q=b.px(b.seat) if k.get('saddle',True) else None
    im=done(b); return dict(img=im,horse=im,pts={} if q is None else dict(seat=[round(float(q[0]),1),round(float(q[1]),1)]))
def mounting(i,who='traveller'):
    ch=rider(who); pose=ME.st.copy(); pose.update(ne=48,dy=(0,-.6,-1.0,0)[i])
    if i==3: return ridden(pose,SIDE,who)
    b=horse_(pose,SIDE); seat=b.seat; hip=skiff.fk_hip(ch)
    if i==0:
        at=A(seat[0]+3,0,27); p=dict(yaw=SIDE-112,lean=4,bob=0,fR=(.06,0,.16),fL=(-.06,0,.16),eR=(-.5,-.7,.6),eL=(-.5,-.7,.6))
        r=person_(ch,p,b,at,tR=seat+A(-8,1,9),tL=seat+A(9,4,7))
    elif i==1:
        at=A(seat[0]-3,1,27); p=dict(yaw=SIDE-48,lean=14,bob=0,fR=(-.08,0,.16),fL=(.40,.62,.14),kL=(1,.5,.2),eR=(-.5,-.7,.6),eL=(-.5,-.7,.6))
        r=person_(ch,p,b,at,tR=seat+A(-8,2,8),tL=seat+A(10,6,6))
    else:
        at=A(seat[0]-1,seat[1]-34,15); p=dict(yaw=SIDE-20,lean=34,bob=0,fR=(-.62,.42,.16),fL=(.14,0,.14),kR=(.2,-.2,1),eR=(-.5,-.7,.6),eL=(-.5,-.7,.6))
        r=person_(ch,p,b,at,tR=seat+A(10,2,4),tL=seat+A(10,2,-6))
    img,hi,ri,fr=together(b,r); q=b.px(seat)
    return dict(img=img,horse=hi,rider=ri,front=fr,pts=dict(seat=[round(float(q[0]),1),round(float(q[1]),1)]))
def W(y,i): return walkp(y)[i]
def stand(y,**k): a=dict(ME.st,**(dict(hs=90-y) if 60<y<90 else {})); a.update(k); return a
def rows_():
    R=[('Saddled, walk '+n,[lambda i=i,y=y:bare(W(y,i),y) for i in range(4)],'8 8 8 8') for n,y in (('side',SIDE),('down',DOWN),('up',UP))]
    R+=[('Ridden, walk '+n,[lambda i=i,y=y:ridden(W(y,i),y,bounce=None) if False else ridden(W(y,i),y,lift=(0,1,0,1)[i]) for i in range(4)],'8 8 8 8') for n,y in (('side',SIDE),('down',DOWN),('up',UP))]
    R+=[('Ridden, trot '+n,[lambda i=i,y=y:ridden(trotp(y)[i],y,lean=10,lift=(3,-.5,3,-.5)[i],hands=(14,5)) for i in range(4)],'6 6 6 6') for n,y in (('side',SIDE),('down',DOWN),('up',UP))]
    R+=[('Ridden, gallop',[lambda i=i:ridden(gallop(SIDE)[i],SIDE,lean=30,lift=(3,4,6,5,4)[i],hands=(17,4)) for i in range(5)],'5 5 5 5 5'),
        ('Ridden, halted',[lambda y=y:ridden(stand(y),y,lean=0) for y in (DOWN,SIDE,UP)],'40 40 40'),
        ('Mounting',[lambda i=i:mounting(i) for i in range(4)],'30 16 14 30'),
        ('Waiting',[lambda:bare(stand(SIDE),SIDE),lambda:bare(stand(SIDE,dy=-.6,ear=.12,tk=.8,ta=5),SIDE),lambda:bare(stand(SIDE,eye='shut'),SIDE),lambda:bare(stand(SIDE,ns=18,hs=34),SIDE),lambda:bare(stand(SIDE,ns=24,hs=60,ne=46,hp=-36),SIDE)],'40 20 6 14 40'),
        ('Grazing',[lambda j=j:bare(acts()['Grazes'][j],SIDE) for j in range(3)],'24 10 10'),
        ('Without the saddle',[lambda:bare(stand(y),y,saddle=False) for y in (DOWN,SIDE,UP)] if False else [lambda y=y:bare(stand(y),y,saddle=False) for y in (DOWN,SIDE,UP)],'30 30 30')]
    return R
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='saddled-horse','Saddled horse',(120,62,30),SZ,FT,3
WHAT='The bay horse under saddle, with a blanket, saddlebags, a bed roll and a bridle: walking, trotting and galloping, with the traveller riding, mounting and at rest. The `seat` point in sheet.json is where any rider sits.'
BESIDE=[('traveller','01_stand_down_1')]
ROUGH='- `horse/` the horse alone, `rider/` the rider alone, `front/` the parts of the horse that pass in front of the rider. Draw horse, rider, then front.\n- Walking covers 11 dots a drawing.\n'
ROWS=rows_()
CLIP=[('Ridden, walk side',5,11),('Ridden, trot side',5,16),('Ridden, gallop',5,22),('Mounting',2,0),('Ridden, walk down',3,0)]
LZ=2
