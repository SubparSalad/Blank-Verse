"""Plain posed figure for planning drawings. x forward, y up, z toward the viewer (his right side is the near side). About 100 units tall."""
import numpy as np, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
D=np.pi/180; V=lambda *a:np.array(a,float); UP=V(0,1,0)
TH,SH,UA,FA=23.,22.,16.,15.; SW,HW=11.,6.5; K=3.0; W_,H_=520,470; GX,GY=230,430
CY,CP=16*D,7*D                                          # camera turned slightly to his front, looking slightly down
def cam(p): x,y,z=p; X=x*np.cos(CY)-z*np.sin(CY)*.0-0*z; X=x*np.cos(CY)+z*np.sin(CY); Z=-x*np.sin(CY)+z*np.cos(CY); return X,y*np.cos(CP)-Z*np.sin(CP),Z*np.cos(CP)+y*np.sin(CP)
def fr(yaw,lean,side=0):
    """body frame: forward, up, right. yaw>0 turns the front toward the viewer, lean>0 tips forward, side>0 drops the near side"""
    f=V(np.cos(yaw*D),0,np.sin(yaw*D)); r=V(-np.sin(yaw*D),0,np.cos(yaw*D)); u=UP*np.cos(lean*D)+V(1,0,0)*np.sin(lean*D); f=f-u*(f@u); f/=np.linalg.norm(f); r=np.cross(f,u); u2=u*np.cos(side*D)+r*np.sin(side*D); r2=r*np.cos(side*D)-u*np.sin(side*D); return f,u2,r2
def ik(a,b,l1,l2,pole):
    d=b-a; L=np.linalg.norm(d); over=max(0,L-(l1+l2)*.995); L=np.clip(L,abs(l1-l2)+2,(l1+l2)*.995); n=d/np.linalg.norm(d); c=(l1*l1+L*L-l2*l2)/(2*l1*L); p=pole-n*(pole@n); p/=np.linalg.norm(p)+1e-9; m=a+n*l1*c+p*l1*np.sqrt(max(0,1-c*c)); return m,a+n*L,over
class Buf:
    def __init__(s): s.z=np.full((H_,W_),-1e9); s.c=np.ones((H_,W_,3))*V(.93,.92,.90); s.id=np.zeros((H_,W_),int); s.n=0
    def ball(s,p,r,col,id=None,sq=None):
        X,Y,Z=cam(p); cx,cy,R=GX+X*K,GY-Y*K,r*K; x0,x1=int(max(0,cx-R)),int(min(W_,cx+R+2)); y0,y1=int(max(0,cy-R)),int(min(H_,cy+R+2))
        if x1<=x0 or y1<=y0: return
        yy,xx=np.mgrid[y0:y1,x0:x1]; dx,dy=(xx-cx)/R,(yy-cy)/R; q=1-dx*dx-dy*dy; m=q>0; h=np.sqrt(np.clip(q,0,1)); z=Z+h*r; m&=z>s.z[y0:y1,x0:x1]; sh=np.clip(.62+.38*(h*.6-dx*.45-dy*.6),.35,1.05)[...,None]
        s.z[y0:y1,x0:x1][m]=z[m]; s.c[y0:y1,x0:x1][m]=(V(*col)*sh)[m]; s.id[y0:y1,x0:x1][m]=id
    def cap(s,a,b,ra,rb,col,id):
        n=max(2,int(np.linalg.norm(b-a)/1.0)); [s.ball(a+(b-a)*t,ra+(rb-ra)*t,col,id) for t in np.linspace(0,1,n)]
    def img(s):
        o=s.c.copy(); i=s.id; e=np.zeros_like(i,bool); e[:,1:]|=i[:,1:]!=i[:,:-1]; e[1:]|=i[1:]!=i[:-1]; o[e]=.12; o[GY+8:GY+10]*=.75; return Image.fromarray((np.clip(o,0,1)*255).astype('uint8'))
NEAR=(.90,.55,.42); FAR=(.45,.55,.72); CH=(.86,.82,.70); FRONT=(.85,.25,.20); PEL=(.55,.52,.50); AX=(.35,.33,.36); BL=(.72,.76,.82)
def draw(q,smear=None):
    b=Buf(); P=V(q['x'],q['y'],0); hf,hu,hr=fr(q['hyaw'],q.get('hlean',0),q.get('hside',0)); cf,cu,cr=fr(q['cyaw'],q['lean'],q.get('side',0)); W=P+hu*5; C=W+cu*15; N=W+cu*26; over={}
    for i,(s,n,col) in enumerate(((1,'R',NEAR),(-1,'L',FAR))):
        h=P+hr*s*HW; fx,fy,a=q[n]; z=s*4.5+hr[0]*0; an=V(fx,fy,z); t=V(np.cos(a*D),np.sin(a*D),0); u=V(-np.sin(a*D),np.cos(a*D),0); ank=an+u*5; kn,ank2,o=ik(h,ank,TH,SH,V(1,.15,.12*s)+.3*hf); over[n]=round(o,1); d=ank2-ank
        b.cap(h,kn,6.2,5,col,10+i); b.cap(kn,ank2,5,3.8,col,12+i); b.cap(ank2-t*2.5-u*1.6,ank2+t*8-u*1.8,3.4,2.8,(.40,.30,.24),14+i)
    b.cap(P-hr*3.5,P+hr*3.5,7.5,7.5,PEL,1); b.ball(P+hf*5.5,3.2,(.9,.75,.3),2)
    b.cap(W,C,6.8,8,CH,3); b.cap(C-cr*4.5,C+cr*4.5,8.2,8.2,CH,3); b.cap(C+cf*4+cu*4,C+cf*4.4-cu*7,4.6,4.0,FRONT,4)
    hyaw=q.get('head',q['cyaw']*.35); gf,gu,gr=fr(hyaw,q.get('nod',q['lean']*.4)); HD=N+cu*3+gu*10+gf*2; b.cap(N,HD,3.5,3.5,NEAR,5); b.ball(HD,11.5,NEAR,6); b.cap(HD+gu*4-gf*2,HD+gu*7-gf*5,9.5,8,(.70,.20,.14),7); b.ball(HD+gf*10.6,2.2,(.95,.7,.55),8)
    a=q['axe']; u=V(np.cos(a[0]*D)*np.cos(a[1]*D),np.sin(a[0]*D),np.cos(a[0]*D)*np.sin(a[1]*D)); hR=C+cu*7+cr*SW+V(*q['sR']) if 'sR' in q else V(*q['hR']); hL=C+cu*7-cr*SW+V(*q['sL']) if 'sL' in q else V(*q['hL']) if q.get('hL') is not None else hR-u*a[3]
    for s,n,tg,col,i in ((1,'aR',hR,NEAR,0),(-1,'aL',hL,FAR,1)):
        S=C+cu*7+cr*s*SW; e,w,o=ik(S,tg,UA,FA,V(-.35,-1,.55*s)+.0*cr if n not in q else V(*q[n])); over[n]=round(o,1); b.ball(S,5.2,col,20+i); b.cap(S,e,4.6,3.8,col,22+i); b.cap(e,w,3.8,3.2,col,24+i); b.ball(w,4,(.95,.72,.58),26+i)
    T=hR+u*a[2]; b.cap(hR-u*(46-a[2]),T,1.5,1.5,AX,30); v=np.cross(u,V(0,0,1)); v/=np.linalg.norm(v)
    for sg in(1,-1):
        for k in np.linspace(3,14,10): b.cap(T+v*sg*k-u*(k*.55),T+v*sg*k+u*(k*.55),1.3,1.3,BL if k>10 else AX,31)
    b.ball(T,3.6,(1,.55,.15),32)
    if 'smear' in q:
        a0,a1=q['smear']; O=C+cu*7
        for k,t in enumerate(np.linspace(0,1,150)):
            A=(a0+(a1-a0)*t)*D; 
            for rr in np.linspace(56-20*t,60,3+int(12*t)): b.ball(O+V(np.cos(A)*rr,np.sin(A)*rr,-2),1.6,BL,33)
    return b,over
# ---------------- run: contact, down, passing, up; then the other side. Chest turns against the hips, the axe drags behind in the near hand
def RUN():
    A=dict(y=[45,42.5,46,48.5],lean=[20,24,20,16],R=[(27,0,14),(9,0,0),(-9,0,-6),(-27,1,-44)],L=[(-38,12,-66),(-29,21,-84),(0,18,-40),(24,15,6)])
    out=[]
    for half in(0,1):
        for i in range(4):
            tw=[1,.75,.05,-.7][i]*(1 if half==0 else -1); f,b=A['R'][i],A['L'][i]; R,L=(f,b) if half==0 else (b,f)   # tw=1: near leg is in front
            q=dict(x=0,y=A['y'][i],lean=A['lean'][i],hyaw=-20*tw,cyaw=8+34*tw,hside=0,side=-5*tw,R=R,L=L,head=6,nod=6)
            q['sR']=(-12-11*tw,-21+4*abs(tw)+[0,-2,0,2][i],3); q['axe']=(172+[4,-6,-9,3][i]-6*tw,10+8*tw,30,0); q['sL']=(4+15*tw,-16+9*tw,-2+7*tw); q['aL']=(-1,-.8,-.5); q['aR']=(-1,.2,.5); out.append((['contact','down','passing','up'][i],4,q))
    return out
SW8=[('ready',4,dict(x=0,y=41,lean=6,hyaw=18,cyaw=30,R=(-17,0,0),L=(16,0,0),hR=(4,53,16),axe=(146,16,18,10),head=8)),
 ('wind-up',8,dict(x=-5,y=40,lean=-6,hyaw=30,cyaw=58,R=(-20,0,0),L=(17,4,14),hR=(-20,76,16),axe=(118,10,16,16),head=10,aR=(-1,-.3,.6),aL=(.3,-1,.3))),
 ('deepest',6,dict(x=-10,y=37,lean=-19,hyaw=40,cyaw=78,side=8,R=(-23,0,0),L=(21,11,22),hR=(-31,86,12),axe=(186,0,16,14),head=14,nod=2,aR=(-1,.4,.6),aL=(.2,1,.4))),
 ('smear',2,dict(x=9,y=40,lean=16,hyaw=0,cyaw=-8,R=(-22,0,-30),L=(37,0,4),hR=(30,84,6),axe=(42,0,18,14),head=4,smear=(165,32),aR=(.2,.2,1),aL=(.4,-1,-.4))),
 ('impact',10,dict(x=17,y=33,lean=34,hyaw=-26,cyaw=-44,side=5,R=(-19,0,-46),L=(39,0,0),hR=(50,44,4),axe=(-6,0,20,13),head=2,nod=10,aR=(.1,-.3,1),aL=(-.2,-1,-.5))),
 ('follow-through',5,dict(x=20,y=28,lean=58,hyaw=-30,cyaw=-58,side=8,R=(-19,1,-56),L=(39,0,0),hR=(50,20,2),axe=(-38,0,18,13),head=0,nod=24,aR=(.1,-.3,1),aL=(-.2,-1,-.5))),
 ('held low',10,dict(x=19,y=30,lean=48,hyaw=-27,cyaw=-52,side=7,R=(-19,1,-52),L=(39,0,0),hR=(50,25,3),axe=(-27,0,18,13),head=2,nod=14,aR=(.1,-.3,1),aL=(-.2,-1,-.5))),
 ('recover',5,dict(x=24,y=38,lean=18,hyaw=4,cyaw=6,R=(4,7,-14),L=(39,0,0),hR=(40,54,12),axe=(80,0,18,10),head=6))]
def sheet(P,name,n=4):
    F=[]; f=ImageFont.load_default(20)
    for i,(nm,t,q) in enumerate(P):
        b,o=draw(q); im=b.img(); ImageDraw.Draw(im).text((12,10),f'{i+1} {nm}, {t}/60 s',fill=(40,30,30),font=f); F.append(im); bad={k:v for k,v in o.items() if v>1.5}; print(i+1,nm,'out of reach:' if bad else 'ok',bad or '')
    a=Image.new('RGB',(W_*n,H_*((len(F)+n-1)//n))); [a.paste(m,(i%n*W_,i//n*H_)) for i,m in enumerate(F)]; a.save(name); return F
if __name__=='__main__': sheet(RUN(),'scratch/w/plan/run_poses.png'); sheet(SW8,'scratch/w/plan/swing_poses.png')
