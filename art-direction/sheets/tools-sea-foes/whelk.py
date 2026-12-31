"""Foghorn Whelk: a big sea snail that has moved into a ship's brass foghorn. It cannot see far, so it asks loudly."""
from tide import *
SLUG=Mat('151a2c 26304a 3d4c6c 5c7090 8a9fb2 c4d2cc',gloss=.35,bias=.02,pat=lambda l,q,n:(l+(noise(q,.5,2)-.5)*.14,[((noise(q*[.7,1,1],.42,9)>.70)&(n[:,1]>-.2),SLD)])); SLD=Mat('10121f 1c2238 2e3852 46546e',bias=.03); SOLEO=Mat('6a2410 a8481a e07c2c ffb45c ffe0a0',bias=.10); FACE=Mat('26304a 3d4c6c 5c7090 8a9fb2 c4d2cc',gloss=.35,bias=.10)
def hb(l,q,n):
    v=noise(q,.23,5); r=l+(noise(q,.7,1)-.5)*.10; return r,[(v>.70,VERDI)]
VERDI=Mat('1e4a44 3c7c6c 6cb49c a8dcc0 dcf4dc',bias=.03); HORN=Mat('2c1a10 57360f 8c621a bc8e2c e4bc54 fff0ac',pat=hb,gloss=.4,gain=.9); HORNP=Mat('2c1a10 57360f 8c621a bc8e2c e4bc54 fff0ac',gloss=.4,gain=.95); THR=Mat('2a0c14 5a1a22 943434 d06048',bias=-.02); PIT=Mat('0a0610 170c16 28141e'); BARN=Mat('6a6258 a49a88 d8ceb4 f8f0dc',bias=.08); RED=Mat('4a1016 8c2420 c84430 f07c54',bias=.08)
HP=[(0,3.6),(5,4.2),(10,5.0),(15,6.2),(20,7.9),(24,10.0),(27.5,12.6),(30,15.2),(31.6,17.4)]
P0=dict(x=0,tilt=30,hx=0,hy=0,hyaw=0,roll=0,neck=0,head=(29,15),stretch=0,st=(5,13),st2=None,eye='open',puff=0,mouth=0,foot=1.,low=0,ripple=0,inn=0)
def whelk(p):
    q=dict(P0); q.update(p); n=N(); g=n.grp(); x0=q['x']; ph=q['ripple']*2*math.pi; hd=A(q['head'][0]+x0,q['head'][1],0); pf=q['puff']
    if not q['inn']:
        # foot, body and neck, one skin
        L=q['stretch']; pts=[(-38-L*.5+x0,2.4,0),(-28+x0,4.4,0),(-12+x0,7.4+q['low'],0),(4+x0,8.4+q['low'],0),(18+L*.5+x0,7.2,0)]; n.chain(pts,[1.6,4.4,8.2+pf*2,9.0+pf*3,7.0+pf],SLUG,3,g); n.ell((0+x0,3.2,0),(29,3.4,11.5),SLUG,2.5,g)
        nb=A(15+L*.4+x0,9+q['low']*.6,0); n.curve([nb,(nb+hd)/2+A(2,-1.0,0),hd],7.4,6.2+pf*.6,SLUG,6,2.5,g); H=n.at(hd,rz(q['neck'])); H.ell((2.0,.2,0),(7.6,6.2+pf*.8,7.2+pf*1.2),FACE,2,g)
        # hem of the foot, moving in waves
        for i in range(17):
            t=i/16; X=30-t*62+x0; w=12.2*math.sin(math.pi*min(1,.16+t*.86))**.55; u=1.4+1.0*math.sin(ph+t*13)
            for z in(1,-1): n.ell((X,1.5+max(0,u-1.4)*.8,w*z),(2.7,1.5+.3*u,2.2),SOLEO,1.0,None if i==0 else n.S.g)
        # stalks and eyes
        for z,s in((1,q['st']),(-1,q['st2'] or q['st'])):
            a=H.P((2.4,4.4,3.0*z)); b=a+A(s[0],s[1],2.6*z); n.curve([a,(a+b)/2+A(-1.2,1.0,z*.8),b],2.1,1.7,FACE,5,.8); r=3.7 if q['eye']!='wide' else 4.4; e=b+A(.6,1.6,0); n.ell(e,r,WHITE.w(bias=.30)); 
            if q['eye']=='shut': n.ell(e+A(0,.4,0),(r+.35,r+.2,r+.35),FACE); n.stamp(e+A(r,-.6,r*.6),(1,0,.7),['kkkk'],{'k':'10121f'},tol=6)
            else:
                if q['eye']!='wide': n.ell(e+A(-.4,1.9 if q['eye']=='open' else 1.1,0),(r+.4,r*.72,r+.4),FACE)
                n.stamp(e+A(r,-.7,r*.55),(1,0,.7),['kk','kk','kk'] if q['eye']!='wide' else ['kk','kk'],{'k':'120a18'},tol=6)
        m=q['mouth']; H.ell((8.6,-2.6,0),(1.6+m*.6,1.0+m*2.0,2.2+m*1.2),MOUTH if m else SLD,.2)
        for z in(1,-1): H.curve([(7.4,-3.4,3.0*z),(11,-5.4,4.2*z),(12.6,-8.0,4.4*z)],1.5,.8,FACE,4,.6)
    # the horn: coiled pipe behind, flare in front
    B=n.at((-10+q['hx']+x0,15+q['hy'],0),ry(-q['hyaw'])@rz(q['tilt'])@rx(q['roll'])); g=B.grp()
    for (a,r1),(b,r2) in zip(HP,HP[1:]):
        c=max(1,int(math.hypot(b-a,r2-r1)/1.3))
        for i in range(c): u=i/c; B.ring((a+(b-a)*u,0,0),(1,0,0),r1+(r2-r1)*u,1.35,HORN,1,1.4,g)
    B.ring((31.8,0,0),(1,0,0),17.6,1.7,HORNP); B.ring((19,0,0),(1,0,0),8.2,1.0,RED); B.ring((2,0,0),(1,0,0),4.6,1.3,HORNP)
    B.disc((26,0,0),(1,0,0),11.0,.5,THR,n=18); B.disc((26.7,0,0),(1,0,0),6.6,.5,PIT,n=16)
    pts=[]; 
    for i in range(34): t=i/33; a=math.radians(270-t*880); r=11.0*(1-t)**.8+1.0; pts.append((-3+r*math.cos(a),12.4+r*math.sin(a),1.0+t*8.5))
    pts=[(4,0,0),(1,.2,0)]+pts; B.chain(pts,[3.6]*3+[3.7-2.2*(i/33) for i in range(33)],HORN,.35)
    for c,o,s in(((21,8.6,6),(-.3,1,.7),2.0),((17,5.4,7.4),(-.2,.4,1),1.6),((25,9,9),(-.4,.6,.8),1.7),((-13,16,5.4),(-.7,.5,.6),1.7)): barn(B,c,o,s,BARN)
    B.curve([(27,-8,13.4),(24.6,-1,13.6),(23,6,10.6),(21.5,9.4,5)],1.5,.8,WEED,7); B.curve([(24.6,-1,13.6),(20,-4,11.6),(15,-5.4,8.6)],1.2,.5,WEED,6)
    if q['hy']>6 and not q['inn']:
        n.curve([A(-14+x0,8+q['low'],0),(A(-12+x0,10+q['low'],0)+B.P((8,-4,0)))/2+A(-3,0,0),B.P((9,-4,0))],6.4,4.6,SLUG,8,2.5,g)
    if q['inn']:
        lip=B.P((31,0,0))
        n.ell(A(lip[0]+3,2.6,0),(12,2.6,9),SLUG,1.5)
        for z in(1,-1):
            e=A(lip[0]+9,7.4 if q['inn']<2 else 6.0,4.6*z); n.ell(e,3.6,WHITE.w(bias=.3))
            if q['inn']<2: n.stamp(e+A(3.6,0,1),(1,0,.6),['kk','kk'],{'k':'120a18'},tol=6)
            else: n.stamp(e+A(3.6,-.4,1),(1,0,.6),['kkk'],{'k':'120a18'},tol=6)
    return n
C=dict(yaw=34,pitch=13,size=(190,150),foot=(92,16),zoom=1.16); D=lambda **k:render(whelk(k),**C)
def rows():
    idle=[D(st=(5,13),ripple=0),D(st=(3.6,14),head=(29,15.8),puff=.25,ripple=.25,hy=.6),D(st=(3,14.4),head=(29,16),puff=.4,ripple=.5,hy=1),D(st=(4.4,13.4),head=(29,15.3),puff=.15,ripple=.75,eye='shut')]
    mv=[D(stretch=a,ripple=i/4,head=(29+a*.4,15+b),hx=c,hy=d,tilt=30+e,st=(5-a*.1,13-b*.4)) for i,(a,b,c,d,e) in enumerate(((0,0,0,0,0),(8,-1.5,2,1,-4),(12,-2,3.4,1.6,-7),(4,-.6,1,.6,2)))]
    w1=[D(tilt=46,head=(26,14),eye='shut',puff=.5,st=(1,12),ripple=.1),D(tilt=60,head=(24,13),eye='shut',puff=1,st=(-2,11),hx=-3,hy=1),D(tilt=66,head=(23,12.4),eye='shut',puff=1.4,st=(-3,10.4),hx=-4,hy=2,ripple=.3)]
    a1=[D(tilt=18,hx=6,hy=8,head=(30,10),eye='shut',st=(1,10),mouth=.5,low=-1),D(tilt=2,hx=11,hy=12,head=(34,9),eye='shut',st=(-8,6),mouth=1,low=-3,stretch=4,puff=0),D(tilt=4,hx=10,hy=12,head=(33,9),eye='shut',st=(-6,7),mouth=1,low=-2,stretch=3),D(tilt=26,hx=1,hy=3,head=(29,14),eye='open',st=(5,11),puff=.2)]
    w2=[D(tilt=58,hy=8,hx=-2,head=(26,13),eye='open',st=(3,12),puff=.4),D(tilt=82,hy=22,hx=-6,head=(23,11),eye='wide',st=(0,13),puff=1.1,low=-2,ripple=.3),D(tilt=90,hy=24,hx=-8,head=(22,10),eye='wide',st=(-1,13),puff=1.3,low=-3,ripple=.6)]
    a2=[D(tilt=28,hy=20,hx=6,head=(22,10),eye='shut',st=(-6,8),low=-2),D(tilt=-34,hy=17,hx=22,head=(17,8),eye='shut',st=(-12,4),low=-4),D(tilt=-36,hy=16,hx=23,head=(17,8),eye='shut',st=(-11,5),low=-4,puff=.6),D(tilt=14,hy=8,hx=8,head=(26,13),eye='open',st=(3,11))]
    hit=[D(tilt=44,hx=-7,hy=3,hyaw=18,roll=10,neck=14,head=(22,20),eye='wide',mouth=1,st=(-6,15),st2=(2,16),stretch=-4,ripple=.4)]
    sg=[D(tilt=14,roll=-26,hy=-2,head=(31,9),neck=-20,eye='shut',st=(10,4),st2=(6,9),ripple=.1,low=-2),D(tilt=20,roll=-34,hy=-3,head=(32,8),neck=-24,eye='shut',st=(11,3),st2=(8,8),ripple=.6,low=-2)]
    de=[D(tilt=18,hy=2,head=(25,12),eye='wide',st=(-2,8),mouth=.6,stretch=-8),D(tilt=-78,hy=27,inn=1),D(tilt=-82,hy=25,inn=2)]
    return [('Idle','breathes through its horn',idle,'13 11 13 12'),('Move','inches along, the horn swaying',mv,'9 9 10 9'),('Warning 1','fills its lungs, horn tipped back',w1,'10 12 14'),('Attack 1','blasts',a1,'4 18 10 9'),('Warning 2','lifts the horn high',w2,'9 10 14'),('Attack 2','claps the horn down',a2,'4 14 10 9'),('Hit','',hit,'28'),('Held in time','',[held(a1[1])],'hold'),('Staggered','the horn slides off centre',sg,'18 18'),('Defeated','goes in and stays in',de,'10 14 hold')]
if __name__=='__main__': run('foghorn-whelk','Foghorn Whelk',SUB,rows,C,how='slow and stays back. It tips the horn back to breathe in, then blasts a ring of sound that pushes heroes away. Second attack: lifts the horn and claps it down. Beaten, it hides inside and only its eyes show.',effects='sound rings and a fog puff from the horn, sand ring where the horn lands.',move=-1.1,fx=465,rough='the slime trail is not drawn; the shell coil is stiff while it moves.')
