from core import *
HAIR=Mat('380c13 5e1518 85201a a92f1e c94527 e4683a',gain=1.0,bias=.07); SKIN=Mat('5c2a28 9a4f38 cc7e50 eaa56e f9cb97',bias=.05); FACEM=Mat('7a3a30 b0623f d88c5a efae76 facd99',bias=.24,gain=.8)
COAT=Mat('300f18 541620 7b2021 9f2c27 bd4234'); LIN=Mat('30141c 4a1a22 6a2422'); PATCH=Mat('6b4a3c 9c7a5c c9ad86 e6d3ab'); SHIRT=Mat('1b1920 2b2a33 3d3d48 565662',bias=.05)
PANT=Mat('1c1a21 2c2a31 403d43 57524f 6f675d',bias=.03); BOOT=Mat('20140f 3c2618 5f3f25 825a34 a57a48'); SOLE=Mat('1a1210 2b1d17 41301f'); CAP=Mat('2c1d18 543c2c 7d6047 a58a68 d6c39d fff6de',gloss=.3,gain=.8)
BRASS=Mat('2f1c10 5a3916 86601f b4862e dcb14e ffe9a0',gloss=.25,gain=.8); STRAP=Mat('1f1410 38241a 553823 74512f'); GLOVE=Mat('21150f 3b271b 58402c 775a3d'); BAND0=Mat('6a5850 9b8976 c6b69b e8dcc0',bias=.1); BAND1=Mat('50403c 7c6a5a a08d76 b8a688',bias=.02)
IRON=Mat('16161c 2a2a31 403f44 5a5756 7a736c',gloss=.25); STEEL=Mat('56535a 8b888a bdb8b0 ebe5d6 fffdf0',gloss=.4,bias=.12); WOOD=Mat('20140f 3a2518 573821 754f2c'); LENS=Mat('5a2410 a04a14 dd8424 ffc75a fff2c4',gloss=.3,bias=.05); AMBER=Mat('8f2a0c d2540f f58a1c ffbe45 fff0b0',bias=.2,gloss=.3); ROPE=Mat('4a3115 7d5a26 b0863c d8b361'); EYEW=Mat('ffffff')
def pband(l,loc,n,info): k=(loc[:,1]+loc[:,2]*.28)%2.6; return (l,[(k<.95,BAND1)])
BAND0.pat=pband
def pboot(l,loc,n,info): return l
KNEE=Mat('2a201c 453428 65503a 806a4d')
def ppant(l,loc,n,info):
    if info is None: return l
    f=np.sin(loc[:,0]*11+loc[:,2]*1.1)*.11; k=(info==1)&(((loc[:,0]-.66)/.17)**2+((loc[:,2]-.6)/2.3)**2+.2*np.sin(loc[:,2]*3+loc[:,0]*20)<1); return (l+f,[(k,KNEE)])
PANT.pat=ppant
def pcoat(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; k=((u-.42)/.24)**2+((w-.60)/.15)**2+.18*np.sin(u*23)<1; f=.10*np.sin(u*15+w*3); return (l+f,[(k,PATCH)])
COAT.pat=pcoat
def ptorso(l,loc,n,info):
    """shirt shows in the open front of the coat; the coat's edge has a light seam"""
    f,u,r=loc[:,0],loc[:,1],loc[:,2]; w=2.6+.28*(6-u); fr=(f>0)&(np.abs(r)<w); sk=fr&(u>6.2-.55*np.abs(r)*0)&(np.abs(r)<2.9); return (l,[(fr,SHIRT),(sk,SKIN)])
TORSO=Mat('300f18 541620 7b2021 9f2c27 bd4234',pat=ptorso)
def phair(l,loc,n,info): return l+.10*np.sin(loc[:,1]*1.3+loc[:,2]*2.2)
HAIR.pat=None
# blade of Galliard: a tall upper horn and a shorter lower one, cut away toward the shaft (x outward, y along the shaft toward the head)
BL=[(1.5,3.4),(4.6,4.6),(6.6,8.0),(7.6,14.6),(12.2,12.2),(15.4,7.6),(17,2),(16.6,-3.6),(14.6,-9.0),(10.6,-13.6),(9.0,-8.0),(5.6,-4.4),(1.5,-3.4)]
def pblade(l,loc,n,info):
    x,y=loc[:,0],loc[:,1]; e=np.hypot(x-1.2,(y+.5)*.98)>13.2; return (l+.08*np.sin(x*1.9+y*1.1),[(e,STEEL)])
BLADE=Mat('15141a 292629 3f3a3a 58504a 77695b',gloss=.25,pat=pblade)
def axe(S,grip,d,side,L=44,back=15,k=1.0):
    """grip: point of the front hand; d: direction to the head; side: where the big blade faces"""
    S.layer='weapon'; d=nrm(d); R=frame(side,d); X,Y,Z=R[:,0],R[:,1],R[:,2]; top=grip+d*(L-back); bot=grip-d*back
    S.cone(bot,top+d*5*k,1.15,1.25,WOOD); S.ring(bot-d*1.8,np.array([Y,X,Z]).T,1.7,.75,BRASS)
    for t in(6,9.5): S.cone(top-d*t,top-d*(t-1.3),1.9,1.9,BRASS)
    S.plate(top,R,np.array(BL)*k,.55,.35,BLADE); R2=frame(-X,Y); S.plate(top,R2,np.array(BL)*k*[.86,.84],.55,.35,BLADE)
    S.cone(top-d*5.5*k,top+d*5*k,2.3,2.3,BRASS)
    S.ell(top+d*6.6*k,R,(1.7,1.7,1.7),BRASS)
    for s in(1,-1): S.ell(top+Z*s*1.8,R,(4.9*k,4.9*k,1.9),BRASS); S.ell(top+Z*s*3.2,R,(2.9*k,2.9*k,1.8),AMBER)
    S.layer='body'; return top
def spikes():
    """many thin locks swept back from the brow: rows over the skull, each lock pointing out, up and back"""
    r=np.random.default_rng(5); P=[]
    for el,n,L,w in((80,3,8,3.4),(56,6,9.5,3.4),(32,7,10.5,3.4),(8,7,10.5,3.3),(-14,6,9.5,3.1),(-32,5,8,2.8)):
        for k in range(n):
            az=-150+300*(k+.5)/n if el>50 else -128+256*(k+.5)/n     # measured from the back of the head
            if el<0: az*=.62
            e,a_=math.radians(el+r.uniform(-7,7)),math.radians(az+r.uniform(-8,8)); q=A(-math.cos(e)*math.cos(a_),math.sin(e),math.cos(e)*math.sin(a_)); 
            d=q*A(1,.9,.85)+A(-.75,.42 if el>0 else -.05,0)+A(*r.uniform(-.13,.13,3)); fr=q[0]>.45
            P.append((q*A(6.6,6.6,6.3),d if not fr else q*.8+A(-.1,.75,0),L*r.uniform(.8,1.2)*(.62 if fr else 1),w))
    return P
SP=spikes()
BANGS=[((5.8,4.6,1.4),(.55,-.8,.35),4.6,1.5),((6.0,4.6,-1.2),(.6,-.8,-.25),5.0,1.5),((5.2,4.4,3.8),(.42,-.85,.38),5.6,1.6),((5.2,4.4,-3.6),(.42,-.88,-.36),6.2,1.7),((3.4,3.6,5.6),(.22,-.97,.24),7.4,1.7),((3.2,3.6,-5.8),(.22,-.97,-.24),7.8,1.7),((1.4,2.0,6.4),(-.1,-1,.2),6.4,1.6),((1.4,2.0,-6.4),(-.1,-1,-.2),6.4,1.6)]
def head(S,c,R,sway=0,face='grin'):
    P=lambda q:c+R@np.asarray(q,float); g=S.grp()
    S.ell(c,R,(6.9,7.3,6.2),FACEM,2,g); S.ell(P((1.9,-4.2,0)),R,(4.9,4.5,4.6),FACEM,2.5,g); S.cone(P((6.6,-.9,0)),P((7.8,-2.2,0)),.5,.8,FACEM,.8,g)
    for s in(1,-1): S.ell(P((-.6,-1.4,6.3*s)),R,(1.7,2.2,1.0),SKIN)
    h=S.grp(); S.ell(P((-1.7,1.9,0)),R,(7.3,7.2,7.2),HAIR,1.2,h)
    sw=R.T@A(-sway,abs(sway)*.18,0)
    for i,(q,d,l,w) in enumerate(SP+BANGS):
        q,d=A(*q),nrm(d); b=i<len(SP); a=q*.92; dd=nrm(d+sw*(.5 if b else .2)+A(0,-.10 if b else 0,0)); m=a+d*l*.5; e=m+dd*l*.55
        S.chain([P(a),P(m),P(e)],[w,w*.7,.22],HAIR,.35,None)
    # goggles pushed up on the brow
    G=R@rz(14); o=P((-.6,3.4,0)); S.add(5,[*o,*G[:,0],*G[:,2],7.7,.95,1.04],o,9.5,STRAP)
    for s in(1,-1):
        q=P((6.6,5.2,3.1*s)); f=nrm(R@A(1,.28,.30*s)); S.cone(q-f*1.2,q+f*.5,2.8,2.7,BRASS); S.cone(q+f*1.2,q+f*1.9,2.0,1.9,LENS)
def hand(S,c,a,m):
    """fist: c centre, a the direction from the wrist"""
    g=S.grp(); S.cone(c-a*1.0,c+a*1.0,2.35,2.5,m,1,g)
def leg(S,hip,ank,pole,toe,pitch,side):
    kn,ank=ik(hip,ank,18.2,17.2,pole); g=S.grp(); S.cone(hip,kn,5.7,5.0,PANT,2.2,g,1); S.cone(kn,ank+(kn-ank)*.70,5.2,5.8,PANT,2.2,g,2); S.cone(ank+(kn-ank)*.68,ank+(kn-ank)*.60,5.7,4.0,PANT,1.2,g,2)
    b=S.grp(); S.cone(ank+(kn-ank)*.66,ank+(kn-ank)*.56,4.5,4.0,BOOT,.8,b); S.cone(ank+(kn-ank)*.56,ank-(kn-ank)*.05,3.8,3.9,BOOT,1,b)
    for t in(.47,.16): q=ank+(kn-ank)*t; dd=nrm(kn-ank); S.cone(q-dd*.55,q+dd*.55,4.35,4.35,STRAP); S.box(q+nrm(toe)*4.0,frame(toe,dd),(.8,1.1,1.3),.3,BRASS)
    f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda q:ank+F@np.asarray(q,float)
    S.ell(P((2.6,-2.0,0)),F,(7.2,4.3,4.4),BOOT,1.8,b); S.ell(P((7.4,-2.3,0)),F,(5.2,4.1,4.7),CAP); S.box(P((3.6,-5.2,0)),F,(9.2,1.1,4.4),.9,SOLE); S.box(P((-2.9,-5.1,0)),F,(2.6,1.4,3.9),.6,SOLE)
D=dict(yaw=35,pel=(0,40,0),pyaw=0,lean=4,tilt=0,twist=0,hyaw=0,hpitch=0,htilt=0,fR=(-6,6,5),fL=(6,6,-5),tR=None,tL=None,pR=0,pL=0,hR=(4,44,14),hL=(4,44,-14),eR=(-1,-.4,.5),eL=(-1,-.4,-.5),kR=None,kL=None,wind=(-2,0,0),flare=1,axe=None,back=True,face='grin',world=True)
def build(p):
    """hands and feet are given in world axes (x screen right, y up, z to viewer), relative to the figure's ground point"""
    q=dict(D); q.update(p); S=Scene(); y=q['yaw']; Rp=ry(-(y+q['pyaw'])); pel=A(*q['pel']); Rc=ry(-(y+q['twist']))@rz(-q['lean'])@rx(q['tilt']); Rh=ry(-(y+q['hyaw']))@rz(q['hpitch']-q['lean']*.25)@rx(q['htilt'])
    C=lambda v_:pel+Rc@A(*v_); W=lambda v_:pel+Rp@A(*v_)
    # legs
    for s,f,t,pt,kp in((1,q['fR'],q['tR'],q['pR'],q['kR']),(-1,q['fL'],q['tL'],q['pL'],q['kL'])):
        hip=W((0,0,4.6*s)); toe=nrm(ry(-(y+(t if t is not None else 14*s)))[:,0]); leg(S,hip,A(*f),toe*1.0+A(0,.35,0) if kp is None else A(*kp),toe,pt,s)
    g=S.grp(); S.ell(W((0,1.0,0)),Rp,(5.6,5.4,7.2),PANT,2,g)
    # trunk: one form, coat or shirt decided by where the point lies
    g=S.grp(); S.ell(C((0,18.4,0)),Rc,(5.8,7.6,8.0),TORSO,3,g); S.ell(C((-.2,9.0,0)),Rc,(5.1,7.0,6.4),TORSO,3,g)
    S.cone(C((0,24,0)),C((.8,28.6,0)),3.0,2.8,SKIN)
    for s in(1,-1): S.chain([C((-4.6,26.5,2.4*s)),C((-1.2,27.4,5.0*s)),C((3.4,24.2,4.6*s)),C((5.6,18.6,3.6*s)),C((5.6,11.0,4.2*s)),C((5.2,5.0,4.8*s))],[1.7,1.8,1.5,1.0,.85,.85],COAT,.6)
    S.chain([C((-4.8,26.6,2.6)),C((-5.6,27.0,0)),C((-4.8,26.6,-2.6))],[1.7,1.8,1.7],COAT,.6)
    # belt, rope and hook
    Rb=Rp@rz(-q['lean']*.4); o=W((0,4.0,0)); S.add(5,[*o,*Rb[:,0],*Rb[:,2],6.9,1.25,.86],o,9,STRAP); S.box(o+Rb@A(6.1,0,0),Rb,(.8,1.6,1.8),.4,BRASS)
    for k in range(3): S.ring(o+Rb@A(6.6-k*.5,-3.4-k*.8,5.0+k*.5),frame(Rb@A(0,1,0),Rb@A(.62,0,-.78)),2.9+k*.4,.62,ROPE,1.35)
    S.ring(o+Rb@A(6.6,-6.0,1.2),frame(Rb@A(0,1,0),Rb@A(0,0,1)),1.35,.5,STEEL,1.5)
    # coat tails: two ragged halves hung from the belt, thrown by the wind
    wd=A(*q['wind']); fl=q['flare']
    for s in(1,-1):
        cols=np.linspace(82,171,7); n=7; G=np.zeros((n,7,3)); tip=[.96,.74,1.06,.82,1.1,.80,.92] if s>0 else [.9,.78,1.1,.8,1.02,.84,.98]
        for j,an in enumerate(cols):
            a=math.radians(an); out=Rp@A(math.cos(a),0,s*math.sin(a)); root=o+Rb@A(5.9*math.cos(a),0,s*7.4*math.sin(a)); sd=math.sin(a)
            for i in range(n):
                t=i/(n-1); L=28*(tip[j] if i==n-1 else .9*min(1,tip[j]+.1)); w_=np.linalg.norm(wd)
                G[i,j]=root+out*(t**1.25*(6.5+5.5*sd)*fl+1.0)*(1 if t>0 else .8)+A(0,-L*t*(1-.42*min(1.6,w_/14)*t),0)+wd*t**1.4+out*math.sin(j*2.6)*1.3*t
        S.cloth(G,.55,COAT,.35)
    # arms
    for s,h_,e in((1,q['hR'],q['eR']),(-1,q['hL'],q['eL'])):
        sh=C((0,22.4,8.6*s)); w=A(*h_); el,w=ik(sh,w,12.6,12.4,A(*e)); a=nrm(w-el); g=S.grp()
        S.ell(sh,Rc,(3.6,3.8,3.5),SKIN,2,g); S.cone(sh,el,3.15,2.55,SKIN,2,g)
        if s>0: S.cone(el+a*1.5,w-a*2.0,2.75,2.2,BAND0,.5); hand(S,w,a,SKIN)
        else: S.cone(el-(el-sh)*.38,el-(el-sh)*.2,3.2,3.1,STRAP); S.cone(el+a*.5,w-a*1.6,2.8,2.7,GLOVE); S.ell(el+a*5.0,frame(a,A(0,1,.1)),(4.6,3.5,3.5),BRASS); S.cone(el+a*8.4,el+a*9.2,3.3,3.2,STRAP); hand(S,w,a,GLOVE)
        q['w'+('R' if s>0 else 'L')]=w
    hc=C((1.0,34.2,0))+Rh@A(.6,0,0); head(S,hc,Rh,sway=-wd[0]*.05)
    if q['axe'] is not None:
        gp,d,side=q['axe']; gp=q['w'+gp] if isinstance(gp,str) else A(*gp); axe(S,gp,A(*d),A(*side))
    elif q['back']:
        d=Rc@A(0,.86,-.0)+Rc@A(0,0,.52); axe(S,C((-8.2,13,-2.5)),d,Rc@A(0,-.5,.86),L=40,back=17,k=.86)
    return S,q,hc,Rh
VIEW=rx(9)
FACE={'k':(38,18,22),'w':(255,248,232),'e':(74,60,52),'b':(120,32,24),'s':(204,126,80),'d':(140,66,50),'m':(96,28,30)}
def stamps(hc,Rh,face='grin'):
    f=VIEW@Rh[:,0]; ang=math.degrees(math.atan2(f[0],f[2]))  # 0 looks at the viewer, 90 looks right
    a=abs(ang)
    def go(img,al,Z,T):
        H,W=al.shape; c=T(hc); up,rt=T(Rh[:,1]),T(Rh[:,2])
        def at(q): p=T(hc+Rh@A(*q)); return p[0]+70,H-16-p[1]
        def px(x,y,k):
            x,y=int(x),int(y)
            if 0<=x<W and 0<=y<H and al[y,x]: img[y,x,:3]=FACE[k]
        if a>112: return
        for s in(1,-1):
            vis=T(Rh@A(.9,0,.38*s))[2]
            if vis<.12: continue
            x,y=at((6.6,.1,2.9*s)); x,y=math.floor(x),math.floor(y); inner=-1 if (at((6.6,0,0))[0]<x+.5) else 1   # toward the nose
            wide=vis>.45
            ys=y
            if wide:
                for i,k in((0,'k'),(-inner,'k')): px(x+i,ys-1,k)
                px(x+inner,ys-1+(1 if face!='shock' else 0),'k'); px(x,ys,'e'); px(x,ys+1,'e'); px(x-inner,ys,'w'); px(x-inner,ys+1,'w')
            else: px(x,ys-1,'k'); px(x,ys,'e'); px(x,ys+1,'e')
        x,y=at((6.6,-4.4,.6 if a>20 else 0)); x,y=math.floor(x),math.floor(y); sg=1 if ang>=0 else -1
        if face=='grin':
            for i in(-1,0,1): px(x+i,y,'w')
            px(x-2*sg,y,'m'); 
            for i in(-1,0): px(x+i,y+1,'m')
        elif face=='shut':
            for i in(-1,0,1): px(x+i,y,'m')
        else:
            for i in(-1,0,1):
                for j in(0,1,2): px(x+i,y+j,'m')
    return go
def shot(p,**k):
    S,q,hc,Rh=build(p); return render(S,VIEW,stamps=[stamps(hc,Rh,q['face'])],**k)
# front standing: hands on the hips
STAND=dict(yaw=90,lean=0,pel=(0,41.5,0),fR=(-8.5,6.2,0),fL=(8.5,6.2,0),tR=26,tL=-26,hR=(-10,46,3),hL=(10,46,3),eR=(-1,0,-.3),eL=(1,0,-.3),wind=(0,0,0),flare=1.7)
if __name__=='__main__':
    import time; t=time.time(); ims=[]
    for yw in(90,40,0,-90):
        c,s_=math.cos(math.radians(90-yw)),math.sin(math.radians(90-yw)); r=lambda v_:tuple(ry(90-yw)@A(*v_)); ims.append(shot(dict(STAND,yaw=yw,**{k:r(STAND[k]) for k in('fR','fL','hR','hL','eR','eL')})))
    RD=dict(yaw=32,twist=8,lean=22,pel=(-3,31,0),fR=(-17,6,6),fL=(15,6,-5),hR=(-12,37,16),hL=(2,33,13),eR=(-.6,.2,.9),eL=(.6,-.7,.2),axe=((-12,37,16),(-.93,.34,0),(-.3,-.95,0)),wind=(-9,2,0),hyaw=-4)
    ims.append(shot(RD)); print(time.time()-t)
    T=Image.open('scratch/w/sk/target.png').crop((0,0,1400,480)).convert('RGB'); W=Image.new('RGB',(2300,480+5*110),(128,128,128)); W.paste(T,(0,560))
    for i,m in enumerate(ims): m=Image.fromarray(m).crop((15,8,125 if i>3 else 115,130)); m=m.resize((m.width*5,m.height*5),0); W.paste(m,(i*450-(30*i if i<5 else 0),-30),m)
    W.save('scratch/w/s3/out/m.png')
