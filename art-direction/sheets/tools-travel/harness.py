"""The farm animals thread's cart horse (tools-farm-animals/horse.py), dressed for harness. Poses come from its own walk and rows."""
from tk import *; import horse as H
from critter import loc
LEA=Mat('120a08 2a1710 46281a 653c24 865434 a87248',bias=.08); PAD=Mat('2a1214 501e22 7a2e30 a04440 c46a58',bias=.06)
BR=BRASS.w(bias=.12)
def band(F,u,dy,ry_,rz_,m,t=1.5):
    F(u).ring((0,dy,0),(1,0,0),rz_+.5,t,m,e=(ry_+.5)/(rz_+.5),x=(0,1,0))
class Harnessed(H.Horse):
    reins=None; bare=False
    def tack(s,n,q):
        if s.bare: return
        F=q['F']; nb,hd=q['nb'],q['hd']; d=nrm(hd-nb); up=q.get('nup',A(0,1,0))
        c=nb+d*(np.linalg.norm(hd-nb)*.20); r=s.nk[3]+2.0
        n.ring(c,d,r,3.0,LEA,e=(r+s.ndeep*.8)/r,x=tuple(up))                          # the collar
        n.ring(c+d*3.0,d,r-.4,1.1,BR,e=(r+s.ndeep*.8)/r,x=tuple(up))
        side=nrm(np.cross(d,up))
        for k in (1,-1):
            top=c+up*(r+s.ndeep*.8+1.0)+side*k*3; n.cone(top,top+up*7,1.1,.9,BR); n.ell(top+up*8,1.8,BR)
        band(F,13,-1.0,15.2,13.6,LEA,1.6); band(F,13,-1.0,15.6,14.0,BR,.55) if False else None
        F(9).ell((0,14.6,0),(8.5,3.2,9),PAD,k=1.0); F(9).ring((0,18.5,0),(1,0,0),2.6,1.1,BR)
        for k in (1,-1):                                                              # breeching round the quarters and the traces
            pts=[F(13).P((0,-3,k*14.4)),F(0).P((0,-5,k*15.8)),F(-13).P((0,-3,k*16.2)),F(-24).P((0,-1,k*11.5)),F(-32).P((0,0,0))]
            n.chain([n.inv(p) for p in pts],[1.35]*5,LEA,.3)
            n.curve([n.inv(F(-16).P((0,14,k*7))),n.inv(F(-18).P((0,5,k*15.6))),n.inv(F(-15).P((0,-3,k*16.6)))],1.2,1.2,LEA,8,.3)
            n.chain([c+side*k*(r-1)+up*-3,n.inv(F(13).P((0,0,k*15.4)))],[1.2,1.2],LEA)
        h=q['h']
        for k in (1,-1):
            mouth=h.P((19,-4.5,k*4.2)); n.ring(n.inv(mouth),(0,0,1),2.0,.8,BR)
            h.cone((19,-3,k*4.6),(6,6.5,k*5.2),.9,.9,LEA); 
            if s.reins is not None:
                a=n.inv(mouth); b=n.inv(s.reins[0 if k>0 else 1]); mid=(a+b)/2+A(0,-9,k*3); n.curve([a,mid,b],.7,.7,LEA,12,.2)
        h.cone((19.5,.5,-5),(19.5,.5,5),1.0,1.0,LEA); h.cone((3,6.8,-5.2),(3,6.8,5.2),1.1,1.1,LEA)
def make(coat='bay'):
    s=Harnessed(coat); s.D=lambda yaw,cam=None,post=None,**k:k; return s          # D now hands back the pose instead of drawing it
def walk(s,yaw,stride):
    s.stride=stride; return s.walk(yaw)
def acts(s): return {n:(f,t) for n,f,t in H.rows(s)}
def stand_in(S,s,pose,at,reins=None):
    """draw the horse into scene S with its soles at `at`"""
    s.reins=reins; p=dict(pose); p['root']=(A(*at),I3); return s.build(p,S)
