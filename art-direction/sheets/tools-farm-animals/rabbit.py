"""Hutch rabbit. Its own small body: a round haunch, long hind feet, two ears that move on their own. It hops; it does not walk.
Grey-brown, white with pink eyes, black and white (banded), sandy lop with hanging ears."""
from fowl import *
INK='140c0c'
PINK=Mat('7a4448 b06a6c d8928e f2b8b0 ffd8d0',bias=.08); GREENS=Mat('16360e 2a5a16 44801e 68a82c 96cc44'); CARROT=Mat('7a2a04 b44a08 e06c10 f8942c ffbc5c',bias=.06)
WHITE='8a807a bab0a8 ddd4ca f4eee4 fffaf2 ffffff'
class Rabbit(Bird):
    coats=dict(grey=dict(body='241c18 3e322a 5e4e40 80705c a2927a c0b298',belly='8a7c6c b4a692 d6cab6 eee4d2 fcf6e8'),
               white=dict(body=WHITE,belly=WHITE,eye='c02838'),
               banded=dict(body='08060a 121018 201c26 332e3a 4a4452',belly=WHITE,band=True),
               sandy=dict(body='5a3414 8a5420 b87a30 dca04c f2c272 ffdc9c',belly='b09070 d4b894 eeddbc fcf2da fffcf0',lop=True))
    H=8.4; cell=(64,56); gp=(30,10); SIDE=20; DOWN=80; UP=-98; ln=(2.6,1.5); lop=False
    def dress(s,c):
        k=s.coats[c]; s.cn=c; F=lambda r,p=None:Mat(r,pat=p or (lambda l,q,n:l+(noise(q,.9,3)-.5)*.34),bias=.03)
        s.FUR=F(k['body']); s.BELLY=F(k['belly']); s.EYE=k.get('eye',INK); s.band=k.get('band',False); s.lop=k.get('lop',False)
        s.HIND=s.BELLY if s.band else s.FUR; s.LOP=F('3a2008 5e3610 865420 a87230 c89048 e4b06a')
    # pose: dy lift, pitch of the trunk, stretch (long body), e1 e2 ear angles (0 upright, + back), ef ears forward spread, hind (x,y,angle) fore (x,y)
    def build(s,p):
        q=dict(P0); q.update(dict(st=0,e1=18,e2=30,tw=0,hind=(0,0,0),fore=(0,0),fz=0,paws=0,leaf=0,ne=0,nose=0)); q.update(p); n=N(); g=n.grp()
        B=n.at(A(q['dx'],s.H+q['dy'],0),ry(q['twist'])@rz(q['pitch'])@rx(q['roll'])); q['B']=B; q['g']=g; st=q['st']; fl=1+q['fluff']*.14
        chest=s.BELLY if s.band else s.FUR
        B.ell((-4.4-st*2,.2,0),(6.6-st*.4,6.2*fl-st*1.3,5.8*fl),s.FUR,3.0,g)          # haunch
        B.ell((.4,-.4,0),(5.6+st*1.6,5.0*fl-st*.8,4.8*fl),s.FUR,3.0,g)
        B.ell((4.4+st*2.4,-.2,0),(4.2,4.4*fl-st*.5,4.2*fl),chest,3.0,g)
        B.ell((2.6+st,-2.6,0),(4.8+st,2.6,3.8),s.BELLY,2.0,g)
        t=A(-10.4-st*2.4,1.8+q['tail']*.06,q['tk']); n2=B; B.ell(t,(2.7,2.7,2.7),s.BELLY,.6,n.grp())
        # hind legs: thigh in the haunch, long foot along the ground
        hx,hy,ha=q['hind']
        for z in(1,-1):
            hip=A(-5.4-st*2,-1.2,z*4.2)
            if q['nest']==0:
                heel=n.inv(B.P(A(-6.6-st*2.6,-s.H+1.2+.0,z*4.4))) if False else A(q['dx']-6.6-st*2+hx,1.25+hy+(q['fz'] if z>0 else 0),z*4.5)
                knee=n.inv(B.P(hip))*.5+heel*.5+A(2.2,.4,z*.3); g2=n.grp()
                n.cone(n.inv(B.P(hip)),knee,3.0,2.0,s.FUR,1.6,g); n.cone(knee,heel,2.0,1.15,s.HIND,.6,g2)
                n.cone(heel,heel+rz(ha)@A(6.4,-.1,0),1.2,1.05,s.HIND,.5,g2)
        s.neckhead(n,q); h=q['h']
        # fore legs
        fx,fy=q['fore']
        for z in(1,-1):
            top=n.inv(B.P(A(4.8+st*2,-1.4,z*2.6)))
            if q['paws']:           # both forepaws up at the face
                paw=n.inv(h.P(A(5.6-(q['nose']>2)*1.6,-3.2+q['nose']*.9+(.9 if z>0 else 0),z*3.3)))
            else: paw=A(q['dx']+5.6+st*2.6+fx+(1.0 if z>0 else 0),1.0+fy,z*2.7)
            g2=n.grp(); n.cone(top,paw,1.7,1.05,chest,.8,g2); n.ell(paw+A(.5,0,0),(1.6,1.05,1.3) if not q['paws'] else (1.8,1.5,1.5),s.BELLY if s.band or s.cn=='grey' or q['paws'] else s.FUR,.4,g2)
        return n
    def neckhead(s,n,q):
        B=q['B']; st=q['st']; base=n.inv(B.P(A(5.2+st*2.4,1.6,0))); hd=base+A(2.0+q['hx'],3.4+q['ne'],0)
        n.cone(base,hd,3.6,3.2,s.FUR,2.4,q['g']); h=n.at(hd,ry(-q['hs'])@rz(q['hp'])@rx(q['hr'])); q['h']=h; R=4.4
        h.ell((0,0,0),(R*1.02,R*.96,R*.92),s.FUR,1.6,q['g']); h.ell((2.8,-1.2,0),(2.8,2.6,2.9),s.BELLY if s.band else s.FUR,1.6,q['g'])
        h.ell((2.9,-2.4,0),(2.2,1.6,2.5),s.BELLY,.8,q['g'])
        if s.band: h.ell((2.4,.4,0),(2.6,3.4,1.6),s.BELLY,1.0,q['g'])          # a blaze
        h.stamp((5.6,-.9+q['nose']*.3,0),(1,0,0),['pp'],{'p':'c4646c'},3)
        e=q['eye']; rows=dict(open=['wk','kk'],wide=['ww','wk'],shut=['kk'],happy=['.k.','k.k'],half=['kk','kk'],angry=['k.','.k'])[e]
        for z in(1,-1): h.stamp((1.2,.9,R*.92*z),(.35,.12,z),rows,{'k':s.EYE,'w':'fff6e4'},3)
        for z,a,ph in((1,q['e1'],0),(-1,q['e2'],1)):
            g=h.grp(); root=A(-1.2,R*.72,z*1.9)
            if s.lop:           # hanging ears, lifting a little when they swing back
                lift=max(0,min(.4,(20-a)/80)); mid=root+A(-.8-a*.02,.9+lift*2.4,z*2.8); tip=mid+A(-.9-a*.03,-6.4+lift*5.0,z*1.2)
                h.curve([root,mid,tip],1.5,2.0,s.LOP,8,.4,g); h.ell(tip,(2.0,2.0,1.1),s.LOP,.5,g)
            else:
                d=A(-SN(a),CD(a),z*(.16+q['tw'])); d=d/np.linalg.norm(d); mid=root+d*5.2; tip=root+d*10.0+A(-.6 if a>40 else 0,0,0)
                h.chain([root,mid,tip],[1.35,1.95,.75],s.FUR,.4,g); f=nrm(A(.55,0,z*.85)); h.chain([root+d*1.6+f*1.5,mid+f*1.55,tip-d*1.8+f*.9],[.5,.85,.3],PINK,.15)
        if q['leaf']==1:      # a leaf held in the mouth
            h.chain([A(4.8,-2.6,.6),A(7.4,-3.4,1.4),A(9.4,-5.0,1.8)],[.5,1.9,.4],GREENS,.3,h.grp())
        if q['leaf']==2:
            g=h.grp(); h.chain([A(4.4,-3.0,1.0),A(8.2,-3.6,1.4),A(10.6,-4.2,1.6)],[1.9,1.3,.4],CARROT,.4,g); [h.cone((4.4,-3.0,1.0),(1.8+d,-1.4+e_,2.2),.7,.3,GREENS,.2,h.grp()) for d,e_ in((0,1.2),(1.0,-.4),(-.6,.4))]
    def props(s,n,q): pass
    # ---- hopping: gather, push, fly, land
    def hop(s,yaw,far=1.,**k):
        a=dict(k)
        P=[dict(pitch=10,dy=-.6,hind=(3.0,0,0),fore=(-1.6,0),e1=26,e2=36),
           dict(pitch=18,dy=2.6*far,st=.6,hind=(-2.6*far,.6,-24),fore=(1.6,3.4),e1=40,e2=50),
           dict(pitch=-2,dy=5.4*far,st=1.0,hind=(-4.0*far,4.4*far,-34),fore=(3.6,4.0*far),e1=52,e2=62),
           dict(pitch=-16,dy=1.0,st=.4,hind=(-.6,2.6,-22),fore=(3.0,0),e1=30,e2=42)]
        return [s.D(yaw,**dict(p,**a)) for p in P]
def rows_rabbit(s):
    D=s.D; W=s.SIDE; Y=lambda **a:D(W,**a)
    up=dict(pitch=62,dy=4.2,fore=(-1,5),hp=-52,ne=-.4,hx=-1.6,hind=(2.4,0,0),paws=1)
    loaf=dict(dy=-2.0,fluff=.5,pitch=2,fore=(-2.4,-.4),hx=-1.2,ne=-1.6,hind=(2.4,-.1,0),e1=58,e2=70)
    sprawl=dict(dy=-2.8,st=1.4,pitch=0,fore=(4.0,-.3),hind=(-7.0,.2,180),ne=-3.6,hx=.4,hp=-6,e1=70,e2=82)
    nib=dict(pitch=-10,ne=-3.6,hx=1.0,hp=-26)
    R=[('Sits down',[D(s.DOWN),D(s.DOWN,fluff=.3,nose=1,dy=-.2),D(s.DOWN,eye='shut')],'40 40 6'),('Sits side',[Y(),Y(nose=1,fluff=.2),Y(eye='shut')],'40 40 6'),('Sits up',[D(s.UP),D(s.UP,fluff=.3,tail=8)],'40 40'),
       ('Hops down',s.hop(s.DOWN),'6 5 7 6'),('Hops side',s.hop(W),'6 5 7 6'),('Hops up',s.hop(s.UP),'6 5 7 6'),('Bolts',s.hop(W,far=1.6),'3 3 4 3'),
       ('Twitches its nose',[Y(nose=0),Y(nose=1),Y(nose=0),Y(nose=1,e1=8)],'5 5 5 20'),
       ('Stands up to look',[Y(**dict(up,paws=0,pitch=38,dy=2.4,fore=(0,2.4),hp=-30,e1=4,e2=12)),D(W,**dict(up,paws=2,e1=-6,e2=4,hs=0)),D(W,**dict(up,paws=2,e1=-10,e2=2,hs=38)),D(W,**dict(up,paws=2,e1=-6,e2=8,hs=-34))],'8 24 24 24'),
       ('Turns one ear',[Y(e1=-14,e2=56),Y(e1=60,e2=-10),Y(e1=-22,e2=-12,eye='wide')],'18 18 24'),
       ('Washes its face',[D(W+10,**dict(up,paws=2,pitch=48,dy=3,nose=-1,hp=-58,eye='shut',e1=34,e2=44)),D(W+10,**dict(up,paws=2,pitch=48,dy=3,nose=1.6,hp=-50,eye='shut',e1=26,e2=36)),D(W+10,**dict(up,paws=2,pitch=48,dy=3,nose=2.6,hp=-40,eye='half',e1=8,e2=20))],'7 7 10'),
       ('Combs an ear',[D(W+10,**dict(up,paws=2,pitch=44,dy=3,nose=3,hr=22,hp=-40,eye='shut',e1=-112,e2=30)),D(W+10,**dict(up,paws=2,pitch=44,dy=3,nose=.4,hr=26,hp=-48,eye='shut',e1=-132,e2=30))],'9 9'),
     ('Nibbles a leaf',[Y(leaf=1,**nib),Y(leaf=1,**dict(nib,nose=1,ne=-3.2)),Y(leaf=1,**dict(nib,hp=-20,ne=-2.4,eye='happy'))],'6 6 12'),
       ('Eats a carrot',[Y(leaf=2,**nib),Y(leaf=2,nose=1,e1=26),Y(leaf=2,nose=0,eye='happy',hp=4)],'8 8 16'),
       ('Thumps',[Y(pitch=14,hind=(-2.4,4.6,-40),fz=.0,dy=1.2,e1=-8,e2=-2,eye='wide'),Y(pitch=4,hind=(.6,0,0),dy=-.6,e1=-4,e2=2,eye='angry'),Y(pitch=6,hind=(.4,0,0),e1=-8,e2=0,eye='wide')],'6 6 30'),
       ('Jumps and twists',[Y(dy=-1.4,pitch=4,hind=(3,0,0),e1=50,e2=60),D(W+10,dy=9,pitch=20,roll=24,twist=28,st=.6,hind=(-3,8,-46),fore=(2,10),e1=16,e2=60,eye='happy',hr=-20),D(W+10,dy=11,pitch=-4,roll=-26,twist=-30,st=.7,hind=(-5,11,-60),fore=(3,11),e1=64,e2=6,eye='happy',hr=22,hs=20),D(W+10,dy=.6,pitch=-14,hind=(0,2,-10),fore=(3,0),e1=30,e2=40,eye='happy')],'6 7 8 7'),
       ('Flattens',[Y(dy=-2.6,fluff=.6,pitch=0,fore=(1,-.3),ne=-4,hx=.2,e1=78,e2=88,eye='wide',hind=(2,-.1,0)),Y(dy=-2.8,fluff=.6,pitch=0,fore=(1,-.3),ne=-4.2,hx=.2,e1=84,e2=92,eye='half',hind=(2,-.1,0))],'30 30'),
       ('Loaf',[Y(**loaf),Y(**dict(loaf,nose=1,eye='half')),Y(**dict(loaf,e1=6,e2=74))],'20 20 30'),
       ('Stretches out',[D(W+4,**dict(sprawl,eye='half')),D(W+4,**dict(sprawl,eye='half',e1=20,hs=30,ne=-2))],'40 24'),
       ('Asleep',[D(W+4,**dict(sprawl,eye='shut',ne=-4)),D(W+4,**dict(sprawl,eye='shut',ne=-4.2,fluff=.5,dy=-2.6))],'56 56'),
       ('Held in time',[HELD(D(W+10,dy=11,pitch=-4,roll=-26,twist=-30,st=.7,hind=(-5,11,-60),fore=(3,11),e1=64,e2=6,eye='happy',hr=22,hs=20))],'hold')]
    return R
if __name__=='__main__':
    import sys
    a=sys.argv[1:]
    main(__name__,'hutch-rabbit','Hutch rabbit',Rabbit,rows_rabbit,(150,116,84),('grey','white','banded','sandy'),k=3)
