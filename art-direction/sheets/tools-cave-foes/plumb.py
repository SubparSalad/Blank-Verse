"""Plumb Spider: hangs from the cave roof on one thread. Its body has grown into a stalactite, point down, and it uses it like a mason's plumb bob: to swing, and to drop."""
from cave import *
def pst(l,q,n):
    a=np.arctan2(q[:,2],q[:,0]); y=q[:,1]+np.sin(a*3)*1.1+(noise(q,.35,4)-.5)*3.2; b=((y+4)%15.); fl=np.sin(a*6+noise(q,.2,8)*3); return l+.10*fl+(noise(q,.9,3)-.5)*.10+np.clip(-q[:,1]-18,0,30)*.006,[((b<4.2),OCH),((b>=4.2)&(b<5.0),RSTY)]
STONE=Mat('3a2c2c 6c5650 a38a7a d2bca0 f0e2c6 fffaea',pat=pst,bias=.0,gloss=.25); OCH=Mat('4a2016 80391f b8602c e09046 f8c47c',bias=.02,gloss=.25); RSTY=Mat('301612 562418 82401f',bias=0)
FUR=fur('17131f 2e2639 4a3f58 6d6180 988cab c8bfd2',.11,(1.3,.5,1.3)); KNEE=Mat('4a3038 8a5a4c c89070 f0c8a0',bias=.08); LEG=fur('17131f 2e2639 4a3f58 6d6180 988cab',.08,(1.5,.4,1.5)); EYEW=Mat('0c3a3c 188480 4cd0b4 b8f8dc ffffff',bias=.30,gain=.6,gloss=.4,glow=1); SILK=Mat('8c8894 d0ccd4 ffffff',bias=.35); FANG=Mat('6a3a2a b87850 f0c898 fff4d8',bias=.12); FACE_=Mat('241c2c 40354d 62546f 8d7f9b',bias=0)
P0=dict(x=0,y=62,a=0,spin=0,legs=(38,-62),roll=0,grip=(9,17),eye='open',fang=0,legs2=None,curl=0,sway=0,thread=1,hp=0,jit=0,top=(0,300))
def spider(p):
    q=dict(P0); q.update(p); n=N(); B=n.at((q['x'],q['y'],0),rz(q['a'])@rx(q['roll'])@ry(-q['spin'])); W=n
    # thread up to the roof
    if q['thread']==1:
        t0=B.P((-.5,20,0)); up=nrm(A(q['top'][0],q['top'][1],0)-t0); L=(168-t0[1])/max(up[1],.2); n.cone(t0-up*2,t0+up*L,.55,.55,SILK); n.cone(B.P((-2.0,2,0)),t0,.6,.55,SILK); n.ell(t0,(1.2,1.6,1.2),SILK)
    elif q['thread']==0: n.curve([B.P((-2,2,0)),B.P((-2,12,0)),B.P((-9,17,2)),B.P((-13,10,3))],.55,.4,SILK,10,.2)
    # the stone: neck, bulge, long point
    s=B.at((-2.0,-3.5,0),rz(q['sway'])); lathe(s,[(2,3.2),(-3,7.4),(-10,11.6),(-18,11.0),(-27,7.4),(-37,4.0),(-47,1.7),(-53,.45)],STONE,1.6,None,16)
    for y,r in((-7.6,10.9),(-16.8,11.4),(-26,8.0),(-35.4,4.6)): s.ring((0,y,0),(0,1,0),r,.85,STONE,1,.8)
    for i,(an,y,l) in enumerate(((20,-9,7),(75,-14,6),(130,-8,8),(200,-13,6),(265,-9,7),(320,-15,6))):
        r=11.4; c=A(cosd(an)*r,y,sind(an)*r); s.cone(c,c+A(cosd(an)*1.0,-l,sind(an)*1.0),1.9,.35,STONE,.8)
    # furry front, head
    g=B.grp(); B.ell((-1.5,0,0),(7.2,6.4,7.2),FUR,2,g); B.ell((-1.5,4.0,0),(5.0,4.0,5.4),FUR,2,g)
    h=BigN(B.at((8.0,-2.4,0),rz(q['hp']-6)),1.32); g=h.grp(); h.ell((0,0,0),(6.0,5.8,6.6),FACE_,1.5,g); h.ell((-1.2,3.4,0),(4.6,3.4,5.2),FUR,1.2,g)
    for z in(1,-1):
        E=q['eye']; r=2.9 if E!='wide' else 3.5
        if E!='shut':
            h.ell((4.0,1.0,2.9*z),r,EYEW); h.ell((1.8,3.4,5.0*z),1.7,EYEW); h.stamp((6.4,1.2-(E=='angry')*.4,3.2*z),(.85,.1,.45*z),['kk','kk'] if E!='wide' else ['k'],{'k':'0a1420'},tol=4)
            if E=='angry': h.cone((4.4,4.4,5.6*z),(6.4,2.6,1.0*z),1.3,1.0,FUR)
        else: h.stamp((6.4,.6,3.1*z),(.85,.1,.45*z),['kkk'],{'k':'b8f8dc'},tol=4)
        f=q['fang']; b=A(5.0,-3.4,1.9*z); k=b+A(1.6+f*1.6,-2.6+f*1.0,.5*z); h.cone(b,k,1.9,1.6,FACE_,.6); h.cone(k,k+A(.8+f*2.4,-4.2,-.2*z),1.35,.25,FANG,.3)
    # two front legs hold the thread
    if q['grip']:
        for z,y in((1,q['grip'][0]),(-1,q['grip'][1])): limb(B,(-1,3.4,5.0*z),(-.6,y,.9*z),9.5,10.5,(.1,.5,1.6*z),(2.3,1.8,1.1),LEG,.6)
    # six long legs
    up,dn=q['legs']; r=np.random.default_rng(3)
    for i,ph in enumerate((62,102,146)):
        for z in(1,-1):
            u,d=(q['legs2'] or {}).get((i,z),(up+(i==1)*8+r.uniform(-1,1)*q['jit'],dn-(i==1)*4+r.uniform(-1,1)*q['jit']))
            o=A(cosd(ph),0,sind(ph)*z); a=A(-1.5,1.0,0)+o*5.4; k=a+(o*cosd(u)+A(0,sind(u),0))*17.5; e=k+(o*cosd(d)+A(0,sind(d),0))*21; f=e+(o*cosd(d-26-q['curl'])+A(0,sind(d-26-q['curl']),0))*7
            g=B.grp(); B.cone(a,k,2.7,2.0,LEG,.6,g); g=B.grp(); B.ell(k,2.5,KNEE); m=k+(e-k)*.40; B.cone(k,m,1.9,1.7,LEG,.5,g); B.cone(m,e,1.7,1.3,KNEE,.5,g); B.cone(e,f,1.25,.45,LEG,.4,g)
    return n
C=dict(yaw=32,pitch=10,size=(196,176),foot=(96,16),zoom=1.0)
def P(**k): return k
def swing(a,R=150,cy=212,**k):
    """on the end of its thread: a is the swing in degrees, forward positive"""
    return dict(dict(x=R*sind(a),y=cy-R*cosd(a),a=a,top=(0,cy)),**k)
ROWS=[('Idle','turns a little on its thread',[P(spin=0),P(spin=5,y=61.4,legs=(35,-60),sway=1),P(spin=9,y=61,legs=(33,-58),grip=(9.5,17)),P(spin=4,y=61.6,legs=(36,-61),sway=-1)],'16 14 16 14'),
 ('Move','hand over hand along the roof',[swing(-7,legs=(44,-50),grip=(8,18),sway=5),swing(0,legs=(36,-62),grip=(13,13)),swing(6,legs=(30,-72),grip=(18,8),sway=-5),swing(0,legs=(38,-60),grip=(13,14))],'8 7 8 7'),
 ('Warning 1','pulls itself back',[swing(-8,legs=(48,-48),eye='angry',sway=4),swing(-17,legs=(58,-34),eye='angry',sway=6,fang=.4),swing(-21,legs=(62,-28),eye='angry',sway=7,fang=.6)],'7 9 14'),
 ('Attack 1','swings through, point first',[swing(-6,legs=(24,-80),eye='angry',sway=-10,fang=1),swing(11,legs=(12,-96),eye='angry',sway=16,fang=1),swing(19,legs=(18,-90),eye='angry',sway=24,fang=1),swing(6,legs=(34,-66),sway=-6)],'3 5 16 9'),
 ('Warning 2','winds itself up to the roof',[P(y=78,legs=(20,-86),grip=(7,18),eye='angry'),P(y=100,legs=(4,-112),grip=(6,15),eye='angry',curl=16),P(y=104,legs=(-2,-122),grip=(5,14),eye='angry',curl=20,jit=3)],'7 8 16'),
 ('Attack 2','drops like a mason’s weight',[P(y=76,legs=(64,44),grip=None,eye='wide',curl=-24),P(y=46.5,legs=(24,-34),grip=None,eye='angry',fang=1,curl=-6,thread=1),P(y=47.4,legs=(40,-48),grip=None,eye='shut'),P(y=54,legs=(46,-52),grip=(8,18),eye='open')],'4 18 8 8'),
 ('Hit','',[swing(-14,legs=(70,20),eye='wide',sway=-18,fang=1,grip=(8,8),spin=-14,roll=8,curl=-30,jit=14)],'28'),
 ('Held in time','',[HELD(swing(11,legs=(12,-96),eye='angry',sway=16,fang=1))],'hold'),
 ('Staggered','the thread will not stop turning',[P(spin=48,legs=(8,-78),eye='shut',y=58,curl=8,grip=(8,11),a=5),P(spin=-42,legs=(6,-80),eye='shut',y=57,curl=8,grip=(8,11),a=-5)],'14 14'),
 ('Defeated','the thread snaps, and it is only a stone again',[P(y=60,x=-3,legs=(62,40),grip=None,thread=0,eye='wide',curl=-20),P(y=46.5,x=-3,legs=(18,-52),grip=None,thread=0,eye='wide',a=-3),P(y=46,x=-3,legs=(-6,-96),grip=None,thread=-1,eye='shut',a=-8,curl=20)],'7 9 hold')]
if __name__=='__main__': main('plumb-spider','Plumb Spider','Cave foe. Hangs from the roof, so it swings and drops instead of walking. # drawings.',spider,C,ROWS,rough='the thread ends at the top of the cell; the engine carries it on up to the roof.',move=-1.2,fx=450,effects=[
    'The thread, carried on from the top of the cell up to the roof, at the same slant as the drawing (all rows except Defeated).',
    'Swing arc behind the stone point: Attack 1, drawings 2 and 3.',
    'Dust ring and stone chips where the point lands: Attack 2, drawing 2.',
    'The snapped end of the thread curling up out of sight: Defeated, drawing 1.',
    'A small puff of dust when it comes to rest as a stone: Defeated, drawing 3.'])
