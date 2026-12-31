"""Lamp Walker: a three-legged street lamp from Ignara that walks its round. Enamel dome, one lens, a nozzle that spits light."""
from pal import *
def pdome(l,q,n):
    a=np.degrees(np.arctan2(q[:,2],q[:,0])); g=groove((a%60)-30,0,1.7)&(q[:,1]>1.5); rim=(q[:,1]<2.6)&(q[:,1]>.6); v=fbm(q,.17,6); chip=(v>.61)
    tick=(q[:,1]>9.6)&(np.hypot(q[:,0],q[:,2])>2.4)&(np.hypot(q[:,0],q[:,2])<5.4)
    return np.where(g,l-.26,l)+(noise(q,.5,2)-.5)*.08,[(rim|tick,TEAL),(chip,RUST),(chip&(v<.635),DARK)]
TEAL=Mat('10302e 1c4a45 2f6a62 4e9184 82bba6',gloss=.2); DOME=ENAM.w(pdome); BR=weather(BRASS,.35,.10,3); COP=weather(COPPER,.3,.1)
P0=dict(y=44,tilt=0,roll=0,dx=0,yaw=0,L=((24,0,0),(-13,0,21),(-15,0,-20)),noz=0,rec=0,lens=1.,fin=0,open=0,steam=0,smoke=0)
def walker(p,DOME=DOME,TR=TEAL,LM=LAMP,crack=0):
    q=dict(P0); q.update(p); n=N(); S=n.S; B=n.at((q['dx'],q['y'],0),rz(q['tilt'])@rx(q['roll'])@ry(-q['yaw'])); on=q['lens']; LZ=LM if on>.25 else Mat('2a2226 453a3e 6a5c5c 94827a')
    # legs: hip ball, thigh with piston, shin, enamel spat, brass toe
    for i,(a,f) in enumerate(zip((0,122,-122),q['L'])):
        d=A(math.cos(math.radians(a)),0,math.sin(math.radians(a))); hip=B.P(d*8.5+A(0,-3,0)); f=A(*f)+A(q['dx'],0,0); od=nrm(A(f[0]-B.o[0],0,f[2])+d*4); kn,ft=ik(hip,f+A(0,3.6,0),20,25,A(0,1,0)+od*.55); g=S.grp()
        B.S and n.ell(hip,4.2,BR); u=nrm(kn-hip); n.cone(hip,kn,2.5,2.1,BR); n.cone(hip+u*5,hip+u*14,3.3,2.8,DOME.w(None,pat=None) if 0 else ENAM); w=nrm(np.cross(u,A(0,0,1))); w=w*(1 if w[1]>0 else -1); n.cone(hip+w*4.4+u*2,kn+w*3.0-u*2,1.0,.9,STEEL); n.cone(hip+w*4.4+u*2,hip+w*3.6+u*9,1.7,1.7,COP)
        n.ell(kn,3.5,BR); n.disc(kn+A(0,0,3.0),(0,0,1),2.2,.5,TR); v=nrm(ft-kn); n.cone(kn,ft,2.2,1.8,BR); n.cone(kn+v*9,kn+v*20,2.2,3.7,ENAM); n.cone(kn+v*19,kn+v*21,3.9,3.9,TR)
        lv=A(f[0],f[1]+1.4,f[2]); n.cone(lv+A(0,1.8,0),lv+A(0,0,0),2.6,4.4,BR,.4)
        for k in(0,120,240): t=math.radians(k+a); n.cone(lv+A(math.cos(t)*2.5,0,math.sin(t)*2.5),lv+A(math.cos(t)*6.6,-.6,math.sin(t)*6.6),1.4,1.0,BR,.3)
    # body
    g=S.grp(); B.cone((0,-5,0),(0,-1,0),7.2,13.0,BR,1,g); B.ring((0,.4,0),(0,1,0),13.6,1.5,BR,1); g=S.grp(); B.ell((0,.6,0),(13.8,12.4,13.8),DOME,.5,g)
    for k in range(12): t=k*math.pi/6; B.ell((14.6*math.cos(t),.4,14.6*math.sin(t)),1.0,BRASS)
    B.cone((0,-9,0),(0,-5,0),3,6,DARK); B.ell((0,-9.5,0),(3.6,2.4,3.6),LZ); 
    # lens with eyelid shutters: turned toward the viewer so the eye always reads
    e=B.at((9.4,5.0,5.6),ry(-34)@rz(8)); e.cone((-7,0,0),(-5,0,0),5.6,6.0,BR); e.disc((-.6,0,0),(1,0,0),6.8,2.4,BR); e.ring((2.0,0,0),(1,0,0),6.5,1.15,BRASS,1,x=(0,1,0)); e.disc((1.5,0,0),(1,0,0),6.2,.5,EYE if on>.25 else EYE0)
    sh=q['open']; e.box((2.6,6.6+min(sh*1.6,1.6) if sh>0 else 6.4+sh*2.2,0),(2.4,1.3,6.2),.8,TR); 
    if sh<-.5: e.box((2.4,-7.4-sh*1.4,0),(2.2,1.0,5.6),.6,TR)
    if on>.25: e.glow((8,0,0),19,.8*on,(255,190,90)); e.stamp((4.4,0.2,0),(1,0,0),['w'],{'w':'fffff4'})
    # nozzle on the near shoulder
    z=B.at((8.6-q['rec'],-7.6,6.0),rz(q['noz'])@ry(4)); z.ell((0,0,0),4.4,BR); z.cone((2,0,0),(13,0,0),2.4,2.1,COP); [z.cone((x,0,0),(x+1.2,0,0),3.0,3.0,BR) for x in(4,7.4)]; z.cone((13,0,0),(17.4,0,0),2.2,3.7,BR); z.ell((17.2,0,0),(1.0,2.6,2.6),LZ if q['smoke']>.5 else DARK)
    if q['smoke']: z.glow((20,0,0),20,q['smoke'],(255,200,110)); z.ell((20.5,0,0),3.4*q['smoke'],LAMP); z.ell((20.5,0,0),1.9*q['smoke'],Mat('fff8d8 fffdf0',bias=.5,glow=1))
    # top: chimney, ring handle, number plate, ladder rungs
    B.cone((0,12,0),(0,16.5,0),3.4,2.6,BR); B.cone((0,16.2,0),(0,17.2,0),3.8,3.0,TR); B.ring((0,21.5,0),(0,0,1),3.2,.85,BRASS); B.ell((0,24.9,0),1.5,RED if on>.25 else DARK)
    B.box((-6.5,7.6,10.4),(3.8,2.6,.6),.4,BRASS,R=ry(-28)@rx(-36)); B.stamp((-6.5,8.0,11.6),(-.3,.55,1),['k.kkk','k.k..','k.kkk','k...k','k.kkk'][:5],{'k':'3a2414'})
    B.curve([(-10,3,8),(-15,0,8),(-15.5,-7,6),(-9,-8,5)],1.0,1.0,COP,8)
    return n
def peye(l,q,n):
    r=np.hypot(q[:,1],q[:,2]); return np.where(r<1.9,.02,np.where(r<3.4,.95,np.where(r<4.9,.62,.3)))
EYE=Mat('5a1c0a d2540f f59a2c ffd268 fff8d8',pat=peye,glow=1); EYE0=Mat('1c1618 2e2426 463a3c 6a5c5c a09490',pat=peye)
RED=Mat('5a1410 9c2a1c dc5030 ff9068',bias=.15,gloss=.3)
C=dict(yaw=34,pitch=12,size=(144,120),foot=(68,16),zoom=1.0)
D=lambda **k:render(walker(k),**C)
L0=((24,0,0),(-13,0,21),(-15,0,-20))
def fr(img,off,rr,cols,cell):
    """round flash"""
    return img
def rows():
    idle=[D(),D(y=43.2,noz=-2),D(y=42.4,noz=-4,yaw=4),D(y=43.2,noz=-2,yaw=2)]
    lf=lambda i,dx,dy:tuple(A(*l)+A(dx if j==i else 0,dy if j==i else 0,0) for j,l in enumerate(L0))
    mv=[D(L=((32,11,0),(-10,0,21),(-10,0,-20)),y=43,tilt=5,noz=4),D(L=((34,0,0),(-14,0,21),(-14,0,-20)),y=41.5,tilt=-4,noz=-8),D(L=((25,0,0),(-4,10,22),(-19,0,-20)),y=43.5,tilt=2,roll=-6),D(L=((21,0,0),(-6,0,21),(-19,0,-20)),y=42,tilt=-2),D(L=((18,0,0),(-10,0,21),(-6,10,-21)),y=43.5,tilt=1,roll=6),D(L=((15,0,0),(-14,0,21),(-10,0,-20)),y=42.4,tilt=-2)]
    w1=[D(L=((26,14,0),(-13,0,21),(-15,0,-20)),y=43,tilt=11,open=1,lens=1.3),D(L=((27,30,0),(-13,0,21),(-15,0,-20)),y=43,dx=-3,tilt=19,open=1.4,lens=1.7,noz=10),D(L=((26,32,0),(-13,0,21),(-15,0,-20)),y=43.4,dx=-3.6,tilt=20,open=1.4,lens=2.0,noz=12)]
    st=[D(L=((33,14,0),(-15,0,21),(-17,0,-20)),y=43,dx=3,tilt=4,open=1,lens=1.6),D(L=((33,0,0),(-18,0,21),(-20,0,-20)),y=33,dx=7,tilt=-14,noz=-10,lens=1.6),D(L=((33,0,0),(-18,0,21),(-20,0,-20)),y=35.5,dx=6,tilt=-11,noz=-14),D(L=((29,0,0),(-15,0,21),(-17,0,-20)),y=41,dx=3,tilt=-3,noz=-4)]
    w2=[D(noz=2,open=.6,lens=1.,smoke=.3,tilt=2),D(noz=3,open=1.4,lens=1.5,smoke=.7,tilt=4,y=42.6),D(noz=3,open=1.5,lens=2.,smoke=1.15,tilt=5,y=42)]
    bo=[D(noz=2,rec=4,lens=1.8,smoke=1.7,tilt=9,y=42,dx=-2,open=1.5),D(noz=0,rec=8,lens=1.0,smoke=.6,tilt=13,y=41.6,dx=-5,open=.6),D(noz=-3,rec=5,lens=.8,tilt=7,y=42.6,dx=-3,open=0),D(noz=-2,rec=1,lens=.9,tilt=2,y=43.5,dx=-1)]
    hit=[D(y=43,dx=-7,tilt=24,roll=-8,noz=30,open=1.6,lens=.6,L=((22,9,0),(-13,0,21),(-15,0,-20)))]
    sg=[D(y=33,tilt=-9,roll=9,noz=-34,lens=.4,open=-.9,L=((30,0,0),(-17,0,25),(-19,0,-24))),D(y=32,tilt=-7,roll=-8,noz=-30,lens=0,open=-1.2,L=((30,0,0),(-17,0,25),(-19,0,-24)))]
    de=[D(y=31,tilt=16,roll=-14,noz=-20,lens=.5,open=-.6,L=((29,5,0),(-17,0,25),(-19,0,-24))),D(y=15,tilt=-12,roll=8,noz=-24,lens=0,open=-1.4,L=((37,0,6),(-16,0,32),(-22,0,-31))),D(y=13.6,tilt=-10,roll=7,noz=-30,lens=0,open=-2.2,L=((37,0,6),(-16,0,32),(-22,0,-31)))]
    return [('Idle','',idle,'14 14 14 14'),('Walk','one leg at a time',mv,'8 8 8 8 8 8'),('Warning 1','front leg goes up',w1,'10 14 20'),('Attack 1','stomp',st,'4 18 8 8'),('Warning 2','lens opens, nozzle glows',w2,'10 14 14'),('Attack 2','light bolt',bo,'4 8 8 8'),('Hit','',hit,'28'),('Held in time','',[held(w1[1])],'hold'),('Staggered','lamp stutters',sg,'14 14'),('Defeated','folds up and goes out',de,'8 10 hold')]
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: show([D(),D(L=((27,30,0),(-13,0,21),(-15,0,-20)),y=43,dx=-3,tilt=19,open=1.4,lens=1.7,noz=10),D(noz=2,rec=4,lens=1.8,smoke=1.7,tilt=9,y=42,dx=-2,open=1.5),D(y=13.6,tilt=-10,roll=7,noz=-30,lens=0,open=-2.2,L=((37,0,6),(-16,0,32),(-22,0,-31)))],z=5,cols=4)
    else: import sheet; sheet.go('lamp-walker','Lamp Walker','Chapter 1 foe. First pass, free method. # drawings.',rows(),C,rough='the bolt itself is a separate effect still to draw.',move=-1.0,fx=430)
