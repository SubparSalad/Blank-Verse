from human import *
HAIR=Mat('380c13 5e1518 85201a a92f1e c94527 e4683a',gain=1.0,bias=.07); 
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
    x,y=loc[:,0],loc[:,1]; e=np.hypot(x-1.2,(y+.5)*.98)>13.2; return (l+.05*((x*.8+y*.35)%5<1.3),[(e,STEEL)])
BLADE=Mat('15141a 292629 3f3a3a 58504a 77695b',gloss=.25,pat=pblade)
def axe(S,grip,d,side,L=44,back=15,k=1.0):
    """grip: point of the front hand; d: direction to the head; side: where the big blade faces"""
    d=nrm(d); R=frame(side,d); X,Y,Z=R[:,0],R[:,1],R[:,2]; top=grip+d*(L-back); bot=grip-d*back
    S.cone(bot,top+d*5*k,1.15,1.25,WOOD); S.ring(bot-d*1.8,np.array([Y,X,Z]).T,1.7,.75,BRASS)
    for t in(6,9.5): S.cone(top-d*t,top-d*(t-1.3),1.9,1.9,BRASS)
    S.plate(top,R,np.array(BL)*k,.55,.35,BLADE); R2=frame(-X,Y); S.plate(top,R2,np.array(BL)*k*[.86,.84],.55,.35,BLADE)
    S.cone(top-d*5.5*k,top+d*5*k,2.3,2.3,BRASS)
    S.ell(top+d*6.6*k,R,(1.7,1.7,1.7),BRASS)
    for s in(1,-1): S.ell(top+Z*s*1.8,R,(4.9*k,4.9*k,1.9),BRASS); S.ell(top+Z*s*3.2,R,(2.9*k,2.9*k,1.8),AMBER)
    return top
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
class Caz(Spec):
    shw=9.1; neck=.7; chest=(6,7.8,8.6)
    name='Caz'; facem=Mat('7a3a30 b0623f d88c5a efae76 facd99',bias=.38,gain=.68); colour=(150,46,38)
    def head(s,S,c,R,sway,q):
        P=basehead(S,c,R,s.facem); h=S.grp(); S.ell(P((-1.7,1.9,0)),R,(7.3,7.2,7.2),HAIR,1.2,h); sw=R.T@A(-sway,abs(sway)*.18,0)
        for i,(q_,d,l,w) in enumerate(SP+BANGS):
            q_,d=A(*q_),nrm(d); b=i<len(SP); a=q_*.92; dd=nrm(d+sw*(.5 if b else .2)+A(0,-.10 if b else 0,0)); m=a+d*l*.5; e=m+dd*l*.55
            S.chain([P(a),P(m),P(e)],[w,w*.7,.22],HAIR,.35,None)
        # goggles pushed up on the brow
        G=R@rz(14); o=P((-.6,3.4,0)); S.add(5,[*o,*G[:,0],*G[:,2],7.7,.95,1.04],o,9.5,STRAP)
        for s in(1,-1):
            q=P((6.6,5.2,3.1*s)); f=nrm(R@A(1,.28,.30*s)); S.cone(q-f*1.2,q+f*.5,2.8,2.7,BRASS); S.cone(q+f*1.2,q+f*1.9,2.0,1.9,LENS)
    def leg(s,S,hip,ank,pole,toe,pitch,side):
        kn,ank=ik(hip,ank,18.2,17.2,pole); g=S.grp(); S.cone(hip,kn,5.7,5.0,PANT,2.2,g,1); S.cone(kn,ank+(kn-ank)*.70,5.2,5.8,PANT,2.2,g,2); S.cone(ank+(kn-ank)*.68,ank+(kn-ank)*.60,5.7,4.0,PANT,1.2,g,2)
        boot(S,kn,ank,toe,pitch,BOOT,CAP,SOLE,STRAP,brass=BRASS)
    def trunk(s,S,C,Rc,W,Rp,q):
        g=S.grp(); S.ell(W((0,1.0,0)),Rp,(5.6,5.4,7.2),PANT,2,g)
        g=S.grp(); S.ell(C((0,18.4,0)),Rc,s.chest,TORSO,3,g); S.ell(C((-.2,9.0,0)),Rc,(5.1,7.0,6.4),TORSO,3,g)
        S.cone(C((0,24,0)),C((.8,28.6,0)),3.0,2.8,SKIN)
        for t in(1,-1): S.chain([C((-4.6,26.5,2.4*t)),C((-1.2,27.4,5.0*t)),C((3.4,24.2,4.6*t)),C((5.6,18.6,3.6*t)),C((5.6,11.0,4.2*t)),C((5.2,5.0,4.8*t))],[1.7,1.8,1.5,1.0,.85,.85],COAT,.6)
        S.chain([C((-4.8,26.6,2.6)),C((-5.6,27.0,0)),C((-4.8,26.6,-2.6))],[1.7,1.8,1.7],COAT,.6)
    def lower(s,S,q,o,Rb,Rp,wd,W):
        S.add(5,[*o,*Rb[:,0],*Rb[:,2],6.9,1.25,.86],o,9,STRAP); S.box(o+Rb@A(6.1,0,0),Rb,(.8,1.6,1.8),.4,BRASS)
        for k in range(3): S.ring(o+Rb@A(6.6-k*.5,-3.4-k*.8,5.0+k*.5),frame(Rb@A(0,1,0),Rb@A(.62,0,-.78)),2.9+k*.4,.62,ROPE,1.35)
        S.ring(o+Rb@A(6.6,-6.0,1.2),frame(Rb@A(0,1,0),Rb@A(0,0,1)),1.35,.5,STEEL,1.5)
        tails(S,q,o,Rb,Rp,wd,COAT)
    def arm(s,S,sh,el,w,a,side,Rc,op,q):
        g=S.grp(); S.ell(sh,Rc,(3.6,3.8,3.5),SKIN,2,g); S.cone(sh,el,3.15,2.55,SKIN,2,g); m=SKIN if side>0 else GLOVE
        if side>0: S.cone(el+a*1.5,w-a*2.0,2.75,2.2,BAND0,.5)
        else: S.cone(el-(el-sh)*.38,el-(el-sh)*.2,3.2,3.1,STRAP); S.cone(el+a*.5,w-a*1.6,2.8,2.7,GLOVE); S.ell(el+a*5.0,frame(a,A(0,1,.1)),(4.6,3.5,3.5),BRASS); S.cone(el+a*8.4,el+a*9.2,3.3,3.2,STRAP)
        openhand(S,w,a,A(0,1,.01),m) if op else fist(S,w,a,m)
    def weapon(s,S,q,gp,d,side): axe(S,q['w'+gp] if isinstance(gp,str) else A(*gp),A(*d),A(*side))
    def onback(s,S,C,Rc,q): axe(S,C((-8.2,13,-2.5)),Rc@A(0,.86,.52),Rc@A(0,-.5,.86),L=40,back=17,k=.86)
