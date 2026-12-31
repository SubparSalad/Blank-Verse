"""Old Sentry: the same machine as the Lamp Sentry after two hundred years outdoors. Ivy up the lamp post, moss for a cape, a bird on its hat, a patched shoulder and one bare arm."""
from man import *
import sentry as sn, sys
MOSS=Mat('141f12 26381a 415826 647c34 90a24c c4c678',bias=.03,pat=lambda l,q,n:l+(noise(q,.7,3)-.5)*.42); OCH=Mat('4a2c14 7a4c20 a87434 cc9c54 e8c888',bias=.02); LICH=Mat('8a8a5c b4b27c dcd8a4',bias=.12)
OLD=Mat('1e2022 3a3e3c 5e6258 868874 b2b094 e0dabc',gloss=.12,bias=0); VERD=Mat('1a2620 2c4438 44685a 6a947c a0c0a0',gloss=.15,bias=.02); TIN=Mat('28282e 4c4c52 787878 a8a49a d8d0bc',gloss=.4,bias=.02); IVY=Mat('16301a 28522a 48803a 7cac50 bcd47c',bias=.06)
def penam(seed=0,bands=()):
    def p(l,q,n):
        v=fbm(q,.17,seed); w=fbm(q,.23,seed+40); b=np.zeros(len(q),bool)
        for a,t in bands: b|=np.abs(q[:,0]-a)<t
        return l+(noise(q,.45,seed)-.5)*.16,[(b&(w<.55),OCH),((v>.67),RUST),((w>.71),MOSS),((noise(q,.8,seed+9)>.86),LICH)]
    return p
def pchest(l,q,n):
    a=np.degrees(np.arctan2(q[:,2],q[:,0])); y=q[:,1]; v=fbm(q,.15,11); w=fbm(q,.13,31)+np.clip((y-28)/40,-.2,.3); band=(np.abs(y-14)<1.6)&(v<.55); seam=groove((a%45)-22.5,0,1.3)&(y>16)&(y<36); cr=cracks(q,.06,5)<.6
    return np.where(seam|cr,l-.25,l)+(noise(q,.4,2)-.5)*.16,[(band,OCH),(v>.60,RUST),(w>.68,MOSS)]
sn.penam=penam; sn.ENAM=OLD; sn.TEAL=VERD; sn.BR=VERD.w(bias=.02); sn.BRASS=BRASS.w(bias=-.06); sn.CH=OLD.w(pchest); sn.CHS=OLD.w(lambda l,q,n:(l+(noise(q,.4,3)-.5)*.16,[(fbm(q,.16,31)>.60,RUST),((q[:,1]>1)&(fbm(q,.2,3)>.42),MOSS)])); sn.RED=Mat('5a1c10 8a3420')
class Old(sn.Sentry):
    def leaf(s,f,p,d,k): f.cone(p,A(*p)+nrm(d)*2.6*k,1.5*k,.6*k,IVY)
    def torso(s,B,W,q):
        sn.Sentry.torso(s,B,W,q)
        # moss cape over the shoulders and back, hanging in tatters
        g=B.grp(); wd=A(*q['wind'])*.35
        for i in range(11): a=math.radians(78+i*20.4); o=A(9*math.cos(a)-1,43,12*math.sin(a)); m_=A(16.5*math.cos(a)-1,34,21*math.sin(a)); e=A(18*math.cos(a)-2,22-(i*7%5)*1.8,22.5*math.sin(a))+wd; B.chain([o,m_,e],[3.4,3.6,1.6],MOSS,1.6,g)
        # a copper pot lid patched over the belly seam and a door hinge
        B.disc((9.6,10.5,12.2),nrm((.62,0,.78)),4.6,.8,COPPER); B.ell((10.4,10.5,13.2),1.1,BRASS)
    def head(s,H,q):
        g=H.grp(); H.ell((0,2,0),(8.2,8.6,8.2),OLD.w(penam(15)),.8,g); H.cone((0,-4,0),(0,0,0),8,8.4,OLD.w(penam(15)),.8,g); H.ring((0,-2.2,0),(0,1,0),8.7,1.2,VERD)
        on=q['lamp']; e=H.at((7.4,1.6,1.2),ry(-14)); e.disc((-.6,0,0),(1,0,0),5.0,1.6,VERD); e.ring((1.0,0,0),(1,0,0),4.7,.95,BRASS); e.disc((.7,0,0),(1,0,0),4.4,.5,sn.EYE.w(sn.peye2) if on>.25 else sn.EYE0.w(sn.peye2)); lid=q.get('lid',.5); e.box((1.6,4.8-lid*2.2,0),(1.8,1.2,5.0),.7,VERD)
        if on>.25: e.glow((6,0,0),13,.7*on,(255,190,90)); e.stamp((2.2,.2,0),(1,0,0),['w'],{'w':'fffff4'})
        # wire-brush brows and a long moustache of frayed cable
        [e.cone((1.6,5.2,z),(3.4,7.0+abs(z)*.2,z*1.15),1.1,.5,TIN) for z in(-3.6,-1.4,1.2,3.6)]
        for z in(1,-1): [H.curve([(7.6,-4.6,.8*z+i*1.4*z),(9.6,-7.4-i*.5,1.8*z+i*2.0*z),(8.0,-14+i*1.6,3.0*z+i*2.6*z)],1.4,.6,TIN if i%2 else BONE,5) for i in range(4)]
        # nest and bird
        n_=H.at((-.6,10.6,0),rz(4)); g=n_.grp(); [n_.ring((0,i*1.3,0),(.05*(-1)**i,1,.04),6.6+i*.5,1.5,ROPE if i%2 else WOOD,1.05,.5,g) for i in range(3)]; [n_.cone((6*math.cos(t),2,6*math.sin(t)),(9.4*math.cos(t+.5),3.6,9.4*math.sin(t+.5)),.5,.3,WOOD) for t in np.arange(7)*.9]
        bd=q.get('bird',(0,0,0))
        if bd: x,y,r=bd; b=n_.at((x,5.6+y,1.5),ry(-20)@rz(r)); g=b.grp(); b.ell((0,0,0),(4.2,3.3,3.1),BIRD,1,g); b.ell((3.2,2.6,0),(2.5,2.4,2.3),BIRD,1,g); b.ell((1.6,-1.0,0),(3.0,2.4,2.6),BIRB,.6); b.cone((5.4,2.6,0),(7.6,2.2,0),.8,.25,ROPE); b.cone((-3.6,.6,0),(-8.4,2.0,0),1.5,.9,BIRD); b.stamp((4.4,3.2,1.8),(.4,.2,.9),['k'],{'k':'140c10'})
    def arm(s,n,sh,el,w,side,B,q):
        if side>0: return sn.Sentry.arm(s,n,sh,el,w,side,B,q)
        # the far arm has lost its casing: bare rods, a spring and a patched pan for a shoulder
        t,L=bone(n,sh,el); t.cone((0,1.2,0),(L,1.2,0),2.0,1.8,IRON); t.cone((0,-1.8,0),(L,-1.8,0),1.6,1.6,IRON); n.ell(el,3.6,VERD); c,L2=bone(n,el,w); c.cone((0,0,0),(L2,0,0),2.0,2.0,IRON); [c.ring((2.5+i*2.0,0,0),(1,0,0),3.0,.8,COPPER) for i in range(int((L2-5)/2))]
        b=B.at((0,s.shy+1.5,-s.shw),rx(-14)); g=n.grp(); b.ell((0,0,0),(9.2,8.2,7.8),COPPER.w(lambda l,q_,n_:(l,[(fbm(q_,.2,6)>.58,VERD)])),.5,g); b.cone((0,7,-1),(0,9.6,-1.4),1.4,1.2,IRON)
        h=c.at((L2+2.6,0,0)); g=n.grp(); h.ell((0,0,0),(3.8,4.2,4.2),VERD,.8,g); cu=q.get('grab',.5)
        if q.get('two'): [(h.cone((1.5,3.2,z),(4.2,.6,z),1.5,1.3,VERD),h.cone((4.2,.6,z),(2.4,-3.0,z),1.3,1.2,VERD)) for z in(-3,0,3)]
        else: [(h.cone((2,1.5,z),(6.6,2.0-cu,z*1.25),1.5,1.3,VERD),h.cone((6.6,2.0-cu,z*1.25),(8.6-3*cu,-1.6-2*cu,z*1.3),1.3,1.0,VERD)) for z in(-3.2,0,3.2)]
    def weapon(s,n,q,g,d,u):
        sn.Sentry.weapon(s,n,q,g,d,u); f,_=bone(n,g-d*q['gp'],g+d,u); r=np.random.default_rng(4)
        P=[(x,3.0*math.cos(x*.36),3.0*math.sin(x*.36)) for x in np.arange(2,54,3.2)]; f.chain(P,[.75]*len(P),IVY.w(bias=-.12),.3)
        for i,p_ in enumerate(P[1:]): [s.leaf(f,p_,A(r.uniform(-.6,.8),p_[1],p_[2])+r.normal(0,1.2,3),r.uniform(.9,1.35)) for _ in range(2)]
BIRD=Mat('2a1a14 4e3222 7a5434 a87e50 d0ac78',bias=.04); BIRB=Mat('8a3018 c8582c f08c48 ffc080',bias=.08)
sn.M=Old(); C=sn.C; D=sn.D
def rows():
    R=sn.rows(); I=lambda dy=0,**k:D(**{**dict(pel=(0,37+dy,0),hR=(30,49+dy*.3,22),hL=(8,27+dy*.8,-30)),**k})
    keep={r[0]:r for r in R}
    w2=[I(0,lean=-4,lid=1.0,lamp=1.2,hL=(18,40,-30)),I(0,lean=-11,pel=(-5,37,0),lid=1.9,lamp=1.7,hL=(10,52,-34),bird=(0,3,14)),I(0,lean=-13,pel=(-6,37,0),lid=2.2,lamp=2.2,hL=(8,54,-34),bird=(0,4,20))]
    a2=[I(0,lean=8,pel=(3,36,0),lid=2.4,lamp=2.6,hL=(2,44,-36),fL=(13,7,-10),bird=None),I(0,lean=-7,pel=(-6,35.4,0),lid=2.0,lamp=1.6,hL=(4,42,-36),fR=(-14,7,11),bird=None),I(0,lean=-2,pel=(-2,36.4,0),lid=.3,lamp=.8,bird=(0,2,10))]
    out=[]
    for r in R:
        if r[0]=='Hit': out+=[('Warning 2','the eye fills with light, the bird leaves',w2,'10 12 16'),('Attack 2','light bolt (a separate effect)',a2,'10 8 12')]
        if r[0]=='Idle': r=(r[0],'ivy has the lamp post',*r[2:])
        if r[0]=='Defeated': r=(r[0],'kneels, goes dark, the bird stays',*r[2:])
        if r[0]=='Entrance': r=(r[0],'wakes under the moss',*r[2:])
        out.append(r)
    return out
if __name__=='__main__':
    if 'x' in sys.argv: R=rows(); show([R[0][2][0],R[2][2][2],R[3][2][2],R[4][2][2],R[8][2][0] if len(R)>8 else R[0][2][0],R[-2][2][2]],z=3,cols=3)
    else: import sheet; sheet.go('old-sentry','Old Sentry','Chapter 4 foe. First pass, free method. # drawings.',rows(),C,rough='the light bolt and the bird flying off are separate effects still to draw.',move=-.6,fx=430)
