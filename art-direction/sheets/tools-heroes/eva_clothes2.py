"""Evariste's second clothes: working clothes, cut by the best tailor he could find. Same head, same body, same hammer, so every pose is drawn again.
A short azure jacket over a cream shirt, sleeves rolled, dark trousers, a mason's leather apron, a marigold scarf, and a brass plumb bob on the belt. Still too many buttons."""
from eva import *
import eva
BLUE=Mat('10294a 1b4a7a 2c74ab 4fa3cf 8ccde4',bias=.05); CREAMS=Mat('77685e ab9883 d6c5a6 efe3c6 fffaea',bias=.10); DARK=Mat('12151f 1f2636 313c53 4a5974 6d7f9a',bias=.05)
HIDE=Mat('341a12 5b301c 854c29 ad6f3d d09a5e',bias=.04); HIDE_D=Mat('24110d 3f2014 5f361e',bias=.03); HIDE_L=Mat('8d5a30 b98146 dfae6c',bias=.12); TAN=Mat('4d2c18 7d4d29 ab7740 d2a363 efcd92',bias=.08); MARI=Mat('9a3c08 d0650f f0921f ffbd48 ffe494',bias=.24,gain=.85); BRASS=GOLD
MARI.lin=MARI; HIDE.lin=HIDE_D
def pjack(l,loc,n,info):
    """open front: the shirt shows in a narrow V, a gold edge runs down both sides"""
    x,y,z=loc[:,0],loc[:,1],loc[:,2]; w=1.5+np.clip(y+4,0,12)*.21; f=x>0; return (l,[(f&(np.abs(z)<w),CREAMS),(f&(np.abs(z)>=w)&(np.abs(z)<w+.75),GOLD)])
JACK=Mat('10294a 1b4a7a 2c74ab 4fa3cf 8ccde4',bias=.05,pat=pjack)
APRON_LIFT=7   # leather is heavy: an updraught lifts the apron this far and no more, or it folds over and shows its dark back
def papron(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; pk=(np.abs(u-.5)<.27)&(w>.30)&(w<.66); inn=(np.abs(u-.5)<.215)&(w>.40)&(w<.60); return (l,[(pk&~inn,HIDE_D),(pk&(w<.40),HIDE_L),((w>.91)|(u<.05)|(u>.95),GOLD)])
HIDE.pat=papron
def leg2(S,j,s,q):
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; g=S.grp(); d=nrm(kn-ank); S.cone(hip,kn,5.6,4.5,DARK,2,g); S.cone(kn,ank+d*8,4.6,4.4,DARK,2,g); b=S.grp()
    S.cone(ank+d*7.2,ank+d*9.8,4.7,4.9,CREAMS); S.cone(ank+d*7.4,ank,4.1,3.2,TAN,1.6,b); pt=q['p'+('R' if s>0 else 'L')]; out=nrm(j.kn[s]-(j.hipj[s]+j.an[s])/2+j.toe[s]*3)
    S.ell(kn+out*2.6,frame(out,d),(2.4,4.6,3.9),HIDE,.6); S.ell(kn+out*4.6,frame(out,d),(.9,1.5,1.5),GOLD)
    f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,up); P=lambda *v_:ank+F@A(*v_)
    S.ell(P(1.6,-2.0,0),F,(5.4,3.6,3.3),TAN,1.8,b); S.ell(P(6.0,-2.8,0),F,(4.6,3.0,3.3),TAN,1.4,b); S.box(P(3.6,-5.2,0),F,(6.7,.8,3.1),.6,SOLE); S.box(P(-2.6,-4.6,0),F,(1.9,1.7,2.6),.5,SOLE); S.ell(P(8.6,-2.7,0),F,(2.3,2.5,2.9),HIDE_D,.4)
def build2(p):
    S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind'])
    for s in(1,-1): leg2(S,j,s,q)
    S.ell(W(0,.6,0),j.Rp,(5.5,5.0,6.5),DARK,2)
    g=S.grp(); S.ell(C(0,8.0,0),j.Rc,(5.2,7.0,6.0),CREAMS,3,g); S.ell(C(-.2,3.4,0),j.Rc,(5.4,3.4,6.4),CREAMS,2,g)
    g=S.grp(); S.ell(C(-.2,17.4,0),j.Rc,(6.4,7.4,8.2),JACK,2.4,g); S.ell(C(-.2,11.6,0),j.Rc,(6.1,4.6,7.2),JACK,2.4,g)
    # a band of cream round the short hem
    S.ring(C(-.2,8.6,0),j.Rc@np.array([[1,0,0],[0,0,1],[0,1,0]]).T,6.3,.85,GOLD,1.13)
    S.cone(C(.2,23,0),C(1.0,28.4,0),3.1,2.9,SKIN)
    for s in(1,-1):
        for k in range(4): y=19.6-3.0*k; S.ell(C(5.6-.012*(y-16)**2,y,(5.0-.22*k)*s),j.Rc,(1.0,1.05,1.05),GOLD)
    # apron: belt, front panel that rides over the knees
    S.chain([C(5.6,5.0,3.2),C(6.1,4.7,0),C(5.6,5.0,-3.2),C(0,5.4,-7.0),C(-5.4,5.6,-3.6),C(-5.4,5.6,3.6),C(0,5.4,7.0),C(5.6,5.0,3.2)],[1.5]*8,HIDE_D,.5); S.box(C(6.9,4.8,0),j.Rc,(.8,1.9,2.2),.4,GOLD)
    cs=np.linspace(-68,68,9); skirt(S,j,C(.2,5.2,0),j.Rc,21.5,6,cs,HIDE,rad=(5.6,6.7),flare=3.0,side=1.2,wind=np.array([wd[0],min(wd[1],APRON_LIFT),wd[2]])*.55,tip=1-.10*np.abs(np.linspace(-1,1,9))**2,fold=.35,margin=.9,legr=(5.6,5.0,4.8),drag=.9)
    # plumb bob on its cord, on the near hip
    o=C(-.6,4.8,7.6); T=trail(o,3,3.5,wd*.55,.4,q['ph'],heavy=1.5); P=[o]
    for t in T: P.append(P[-1]+t)
    S.chain(P,[.55]*4,CREAMS,.2); dn=nrm(P[-1]-P[-2]); S.cone(P[-1],P[-1]+dn*2.4,1.6,2.8,GILT,.4); S.cone(P[-1]+dn*2.4,P[-1]+dn*7.4,2.8,.6,GILT,.4)
    # arms: jacket to the elbow, a fat cream roll, bare forearm, work gloves with a cuff
    for s,k in((1,'R'),(-1,'L')):
        sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); u=nrm(el-sh); g=S.grp(); S.ell(sh+j.Rc@A(0,-.2,-.8*s),j.Rc,(4.1,4.4,3.9),BLUE,2,g); S.cone(sh,el-u*2.6,3.8,3.5,BLUE,2,g); S.cone(el-u*4.6,el-u*3.4,3.9,3.9,GOLD); S.cone(el-u*3.6,el-u*1.2,3.75,3.55,CREAMS)
        S.ell(el,np.eye(3),(2.85,2.85,2.85),SKIN,1.4); S.cone(el,w-a*2.4,2.9,2.3,SKIN,1.4); S.cone(w-a*3.2,w-a*1.0,3.2,2.7,TAN); S.cone(w-a*3.5,w-a*2.9,3.4,3.4,HIDE_D); hand(S,w,j.ad[s],TAN,q['g'+k],up=q.get('u'+k,(0,1,0)),side=s)
    # marigold scarf: a roll at the neck and two long ends that stream behind
    r_=j.Rc@np.array([[1,0,0],[0,0,1],[0,1,0]]).T; S.ring(C(.6,25.4,0),r_@rx(6),4.3,2.0,MARI); S.ell(C(-3.8,25.0,4.6),j.Rc,(2.4,2.2,2.2),MARI,.5)
    for i,(n,wv,ph) in enumerate(((8,1.0,0.),(5,.9,.5))):
        e_=C(-4.6,24.6,4.4-2.2*i)+A(0,-2.6*i,0); w2=wd*wv+j.Rc@A(-3.0,0,-.8*i); sd=nrm(np.cross(w2+A(0,-5,.1),A(0,0,1)))
        strip(S,e_,trail(e_,n,3.5,w2,1.25,q['ph']+ph),lambda t:sd*(1.6+.2*t)+A(0,0,.9),MARI,r=.6)
    head(S,j.hc,j.Rh,q)
    if q['wpn'] is not None:
        gp,d,*r=q['wpn']; gp=j.wr[{'R':1,'L':-1}[gp]] if isinstance(gp,str) else A(*gp); f=A(*r[0]) if r else A(1,0,0); rp,_=hammer(S,gp,A(*d),f,r[1] if len(r)>1 else 0); bow(S,rp,wd,q['ph']); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
def shot2(p,layers=False,**k): return shoot(build2,FACE,p,layers,**k)
if __name__=='__main__':
    import sys,out,eva_steps as a,eva_styles as m
    R=a.ROWS
    if sys.argv[1]=='look':
        I=m.idle; ps=[I(90)[0],I(42)[0],I(4)[0],I(-45)[0],I(-90)[0],m.ready(0),m.r2(0),m.r3(0),m.RUN3[0],m.RAM[2],m.FULL[3],m.AIR3[0]]; out.preview(shot2,[('look',ps,'')],int(sys.argv[2]),6,(0,16,192,162)); sys.exit()
    k=int(sys.argv[1]); n=len(a.BATTLE); G=[('Evariste, second clothes, in battle',range(n)),('Evariste, second clothes, in town',range(n,n+len(a.TOWN)))] if k==1 else [('Evariste, second clothes, style %d'%k,range(len(R[k])))]
    out.make(shot2,R[k],f'scratch/w/s3/out/eva_c2_{k}',G,(36,99,154))
