"""The pack donkey, alone and led. The body and gaits are the farm animals thread's donkey (tools-farm-animals/donkey.py); this file adds the pack frame, the load, the lead rope and the walker."""
from tk import *; import donkey as D_, crew, goods, saddled as sd, carts
from equine import rest, folds
LEA=sd.LEA; BR=sd.BR
BLANKET=Mat('201420 3a2438 563852 74506c 946c86 b890a2',bias=.08); STRIPE=Mat('6a4a18 9c7a2c c8a448 ecd078',bias=.05)
TENT=Mat('343022 544c36 766c4c 988e68 b8ae86 d8d0aa ece6c6',bias=.10); PACKW=Mat('22140c 3e2816 5c3e22 7c5830 9c7442 bc945c',bias=.12)
POT=Mat('101014 1e1e26 303038 4a4a50 6a6a6c 92908c',gloss=.45,bias=.08); SKIN=Mat('26120c 462414 683a1e 8a522a ac6e3a c88c50',gloss=.15,bias=.08)
class Pack(D_.Donkey):
    lead=None; load=3; hand=None
    def tack(s,n,q):
        F=q['F']; h=q['h']
        for k in (1,-1): h.cone((14,-2.6,k*3.6),(4.5,5.4,k*4.6),.8,.8,LEA)                 # halter
        h.ring((13.5,-1.8,0),(1,.25,0),4.1,.85,LEA); h.cone((4.5,5.4,-4.6),(4.5,5.4,4.6),.8,.8,LEA)
        ring=h.P((15,-6.0,0)); h.ring((15,-5.6,0),(0,0,1),1.5,.6,BR); s.chin=ring
        a=n.inv(ring)
        if s.lead is not None:
            b=n.inv(s.lead); d=np.linalg.norm(b-a); n.curve([a,(a+b)/2+A(0,-max(2,46-d)*.45,0),b],.75,.75,ROPE,18,.2)
        else:
            b=n.inv(F(4).P((4,13,6))); n.curve([a,(a+b)/2+A(0,-13,8),b],.75,.75,ROPE,14,.2)
        g=n.grp()
        for u,dy,rz_ in ((-5,-1.0,10.4),(0,-1.0,10.4),(5,-.9,10.2)):
            M=Mat(BLANKET.ramp,pat=lambda l,p,nn,dy=dy:(l+(noise(p,.5,7)-.5)*.1,[(p[:,1]<dy-1.0,s.COAT),((p[:,1]>=dy-1.0)&(p[:,1]<dy+1.4),STRIPE)]),bias=.08)
            F(u).ell((u,dy,0),(6.0,12.4,rz_+.9),M,2.0,g)
        S_=F(0)
        for x in (-7,6):                                                          # the sawbuck frame: crossed wood over the back
            for z in (1,-1): S_.cone((x,7,z*12.2),(x,17.5,-z*4.4),1.25,1.15,PACKW)
        for z in (1,-1): S_.cone((-9,9.6,z*11.6),(8,9.6,z*11.6),1.2,1.2,PACKW)
        for x in (-7,6): n.ring(n.inv(S_.P((x,0,0))),n.D((1,0,0)),12.2,.8,LEA,e=1.06,x=(0,1,0)) if False else None
        sd.harness.band(F,7,-1.0,11.8,10.3,LEA,1.1)
        cl=lambda m:m.w(lambda l,p,nn:l+(noise(p,.45,9)-.5)*.14)
        if s.load>=1:                                                             # near side bag, far side keg
            f=F(-1)
            f.box((-1,5.0,13.6),(8.0,7.0,3.6),3.0,cl(goods.SACK)); f.box((-1,10.2,13.9),(8.4,2.6,3.8),1.6,LEA.w(bias=.04))
            for x in (-5,3): f.cone((x,13,13),(x,3,17.6),.9,.9,LEA); f.ell((x,3,17.8),1.1,BR)
            goods.barrel(f,(-1,4.6,-15.2),5.6,16,lie=True,turn=0) if False else None
            k=f.at((-1,6,-15.2),rz(90)); goods.barrel(k,(0,-8,0),6.0,16)
        if s.load>=2:                                                             # the tent roll on top, with a waterskin
            f=F(0)
            f.cone((-10,20.6,0),(9,20.6,0),5.6,5.6,cl(TENT)); 
            for x in (-6,5): f.ring((x,20.6,0),(1,0,0),5.9,.85,LEA)
            f.cone((-12,21,-1),(11,21,-1),1.2,1.2,PACKW)
            f.ell((8,4.5,14.6),(4.2,5.6,3.0),SKIN); f.cone((8,9,14.6),(8,12.6,14.4),1.4,1.0,SKIN); f.cone((8,12,14.4),(6,17,9),.6,.6,LEA)
        if s.load>=3:                                                             # pot, rope and a bed roll behind
            f=F(-9)
            f.ell((-10,1.0,14.8),(4.6,4.0,4.2),POT); f.ring((-10,4.2,14.8),(0,1,0),4.2,.8,POT.w(bias=.2)); f.curve([(-14,4,14.8),(-10,9.5,13.6),(-6,4,14.8)],.6,.6,POT.w(bias=.14),8,.2)
            f.cone((-12,15.5,-9),(-12,15.5,9),3.8,3.8,cl(BLANKET.w(bias=.16))); f.ring((-12,15.5,4),(0,0,1),4.0,.7,LEA)
            for i in range(3): F(8).ring((8,12.5-i*1.6,11.4),(0,0,1),3.6,.75,ROPE)
def make(coat='grey'):
    s=Pack(coat); s.D=lambda yaw,cam=None,post=None,**k:k; return s
ME=make()
SZ=(256,184); FT=(108,34)
DOWN,SIDE,UP=76,ME.SIDE,-104
DIST=ME.stride
def donkey_(pose,yaw,lead=None,load=3):
    n=N(); ME.lead=lead; ME.load=load; p=dict(pose); p['root']=(A(0,0,0),I3); ME.build(p,n.S)
    b=shot(n,yaw=yaw,size=SZ,foot=FT); b.n=n; b.yaw=yaw; return b
def alone(pose,yaw,**k): b=donkey_(pose,yaw,**k); im=done(b); return dict(img=im,horse=im)
def led(pose,yaw,wp,x=None,z=None,lean=None,who='traveller',load=3,brace=0):
    """the walker goes ahead, a little to one side, with the rope in the trailing hand"""
    ch=dict(crew.cast(who)); side=abs(yaw)<45; z=(6 if side else 40) if z is None else z; x=(68 if side else 30) if x is None else x; at=A(x,0,z)
    fwd=A(1,0,0); hand=at+A(-9-brace,37,-5)
    b=donkey_(pose,yaw,lead=hand,load=load); p=dict(wp)
    if lean is not None: p['lean']=lean
    r=sd.person_(ch,p,b,at,tR=hand)
    img,hi,ri,fr=sd.together(b,r); return dict(img=img,horse=hi,rider=ri,front=fr)
def stand(y,**k): a=dict(ME.st,**(dict(hs=90-y) if 60<y<90 else {})); a.update(k); return a
def walkp(y): return ME.walk(y)
def walker(y): return carts.walkposes('traveller',y,DIST)
def acts(): return {n:f for n,f,t in D_.rows(ME)}
NO=dict(pitch=5,dx=-6,dy=-4,FN=(13,0,-20),FF=(17,0,-24),HN=(6,0,12),HF=(12,0,16),ne=28,hp=-18,ear=.95,eye='angry')
def stubborn(i):
    q=[NO,dict(NO,dx=-8,ne=34,hp=-10,FN=(15,0,-24),FF=(19,0,-28),pitch=8,eye='shut'),dict(NO,hs=42,ns=10,eye='side',ear=.9)][i]
    wp=dict(walker(SIDE)[1]); wp.update(lean=(-14,-22,-6)[i],fR=(.34,0,.16),fL=(-.06,0,.18),bob=(-3,-5,-1)[i],mouth='flat',brow=-1)
    return led(stand(SIDE,**q),SIDE,wp,x=64,brace=(2,6,0)[i])
def rows_():
    R=[('Walk '+n,[lambda i=i,y=y:alone(walkp(y)[i],y) for i in range(4)],'9 9 9 9') for n,y in (('side',SIDE),('down',DOWN),('up',UP))]
    R+=[('Led, walk '+n,[lambda i=i,y=y:led(walkp(y)[i],y,walker(y)[i]) for i in range(4)],'9 9 9 9') for n,y in (('side',SIDE),('down',DOWN),('up',UP))]
    R+=[('Will not move',[lambda i=i:stubborn(i) for i in range(3)],'14 12 40'),
        ('Waiting',[lambda:alone(stand(SIDE),SIDE),lambda:alone(stand(SIDE,dy=-.6,ear=.12,tk=.8),SIDE),lambda:alone(stand(SIDE,e1=-.35,e2=.8),SIDE),lambda:alone(stand(SIDE,e1=.8,e2=-.35,eye='shut'),SIDE),lambda:alone(stand(SIDE,ns=24,hs=60,ne=46,hp=-36),SIDE)],'40 20 10 10 40'),
        ('Brays',[lambda j=j:alone(acts()['Brays'][j],26) for j in range(4)],'10 14 10 20'),
        ('Grazes',[lambda j=j:alone(acts()['Grazes'][j],SIDE) for j in range(3)],'20 9 9'),
        ('Unloading',[lambda k=k:alone(stand(SIDE),SIDE,load=k) for k in (3,2,1,0)],'30 24 24 40'),
        ('Standing, down and up',[lambda y=y:alone(stand(y),y) for y in (DOWN,UP)],'40 40')]
    return R
KEY,TITLE,COLOUR,CELL,FOOT,SCALE='pack-donkey','Pack donkey',(86,74,92),SZ,FT,3
WHAT='The grey donkey with a wooden pack frame: a tent roll, a bag, a keg, a waterskin, a pot, rope and a blanket. Walking alone or led by the traveller, refusing to move, waiting, braying and being unloaded.'
BESIDE=[('traveller','01_stand_down_1')]
ROUGH='- `horse/` the donkey alone, `rider/` the walker alone, `front/` the parts of the donkey nearer than the walker.\n- Walking covers %g dots a drawing.\n'%DIST
ROWS=rows_()
CLIP=[('Led, walk side',5,7.5),('Will not move',2,0),('Led, walk down',3,0),('Unloading',1,0)]
LZ=2
