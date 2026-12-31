"""Dead Letters: post that could never be delivered, whirled up into something with a face. An old envelope upside down is the head: the flap is its jaw, two wax seals are its eyes."""
from ruin import *
PAP=Mat('6a5444 a08a6c d0bc94 efe2c0 fffae6',bias=.10,gain=.9); PAPB=Mat('3e4c64 6c8098 a0b4c0 d0dcd8 f2f6ee',bias=.10,gain=.9); PAPP=Mat('6c3c44 a4686c d4a098 f0ccbc fff0e4',bias=.10,gain=.9); KRAFT=Mat('4a2c18 7c5028 ac7a44 d0a468 ecca90',bias=.08,gain=.9); INK=Mat('1c1626 2a2238 40344c'); SEAL=Mat('4a0c14 8c1820 b82a2c d84c3c f49070',gloss=.35,bias=.0,gain=.9); STR=Mat('5c2020 98302c d05c48',bias=.1)
STAMPS=[Mat('6c1c28 b43840 e8786c',bias=.15),Mat('1c4868 3478a0 78b8cc',bias=.15),Mat('24502c 448444 90c070',bias=.15),Mat('6c4410 b8842c ecc864',bias=.15)]
RIB=Mat('4c1024 902040 d04c5c f49890',gloss=.3,bias=.1)
def pat(kind,seed,w,h):
    rg=np.random.default_rng(seed+500); sm=STAMPS[int(rg.integers(4))]; a=rg.uniform(-.4,.4)
    def p(l,q,n):
        x,y,z=q[:,0],q[:,1],q[:,2]; ed=np.minimum(w-np.abs(x),h-np.abs(y)); L=[]; f=z>0; r=l+(noise(q,.5,seed)-.5)*.10
        if kind=='mourn': L.append(((ed<1.25),INK))
        if kind=='sheet': L.append((f&(np.abs((y+20)%2.0-1)<.42)&(ed>1.2)&(x<w-1.2-2*noise(np.stack([y//2,y*0,y*0],-1),1.7,seed)),INK.w(None,bias=.25)))
        else:
            L.append((f&(x>w-3.6)&(y>h-3.6)&(ed>.7),sm)); L.append((f&(np.abs(y+.6)<.42)&(np.abs(x+.6)<2.6),INK.w(None,bias=.2))); L.append((f&(np.abs(y+2.4)<.42)&(np.abs(x+1.2)<2.0),INK.w(None,bias=.2)))
            b=~f; r=np.where(b&(np.abs(np.abs(x)*h/w-(y+h*.1))<.6)&(y>-h*.1),r-.22,r); L.append((b&((x*x+(y-.0)**2)<2.4),SEAL))
        return r,L
    return p
KIND=['env','mourn','sheet','env','blue','env','kraft','sheet','mourn','pink','env','sheet']
def letter(n,c,R,i,s=1.):
    k=KIND[i%12]; w,h=(5.6*s,3.9*s) if k!='sheet' else (4.3*s,5.3*s); base={'blue':PAPB,'kraft':KRAFT,'pink':PAPP}.get(k,PAP); m=base.w(pat(k,i,w,h)); f=n.at(c,R)
    if k=='sheet' and i%2:   # an opened sheet, still creased
        f.at((0,h*.5,0),rx(-20)).plate((0,0,0),I3,[(-w,-h*.5),(w,-h*.5),(w,h*.5),(-w,h*.5)],.2,.25,m); f.at((0,-h*.5,0),rx(20)).plate((0,0,0),I3,[(-w,-h*.5),(w,-h*.5),(w,h*.5),(-w,h*.5)],.2,.25,m)
    else: f.plate((0,0,0),I3,[(-w,-h),(w,-h),(w,h),(-w,h)],.25,.25,m)
def face_out(N_,T): N_=nrm(N_); T=nrm(T-N_*np.dot(T,N_)); return np.array([T,np.cross(N_,T),N_]).T
def head(n,q):
    f=n.at((q['hx'],q['hy'],q['hz']),ry(-26-q['ht'])@rz(q['hn'])@rx(q['hr'])).at((0,0,0),ry(90)); W,Hh=15.5,10.5   # in this frame z looks ahead, x runs across the face
    def env(l,qq,nn):
        x,y,z=qq[:,0],qq[:,1],qq[:,2]; r=l+(noise(qq,.35,3)-.5)*.14; ed=np.minimum(W-np.abs(x),Hh-np.abs(y)); s=np.abs(y-(Hh-np.abs(x)*.62))<.55; r=np.where((z>0)&s,r-.28,r); r=np.where((z>0)&(np.abs(y-(Hh-np.abs(x)*.62)-1.2)<.6),r+.12,r)
        st=(z<0)&(x<-W+7)&(y>Hh-8)&(ed>1.2); return r,[(ed<1.5,INK),(st,STAMPS[0])]
    f.box((0,0,0),(W,Hh,1.6),.6,PAP.w(env))
    j=q['jaw']  # 0 shut over the face, 180 hanging straight down
    if j>8:
        f.box((0,-Hh+.6,1.3),(W-2.4,1.5,.9),.4,VOID)   # the open pocket is the mouth
        if q['tongue']: t=q['tongue']; f.sheet([[(x,-Hh+1.4,1.6),(x,-Hh-2.5,3.0+t*.2),(x,-Hh-5-t*.35,4+t*.75),(x,-Hh-6-t*.15,5+t*1.5)] for x in(-6,-2,2,6)],.35,PAP.w(lambda l,qq,nn:(l,[((np.abs((qq[:,1]+qq[:,2]*.6+50)%2.2-1.1)<.4)&(np.abs(qq[:,0])<4.6),INK.w(None,bias=.25))])),.2)
    g=f.at((0,-Hh,1.4),rx(j)); T=12.6
    def flap(l,qq,nn): x,y=qq[:,0],qq[:,1]; e=np.minimum((T-y)*.77-np.abs(x)*.62+0,9); return l+(noise(qq,.4,8)-.5)*.12,[(e<1.2,INK)]
    g.plate((0,0,0),I3,[(-W+.6,0),(W-.6,0),(2.2,T),(-2.2,T)],.35,.4,PAP.w(flap),0)
    if j>8:   # teeth: the torn, gummed edge
        for x in(-10,-5,0,5,10): g.at((x,0,0),I3).cone((0,.4,-1.2),(0,.6,-3.2),1.1,.2,PAP.w(None,bias=.25),.2)
    if q['eye']!='gone':
        for s in(1,-1):
            e=f.at((6.6*s,1.6,2.0),rz(0)); k=q['eye']; e.disc((0,0,0),(0,0,1),4.3 if k!='wide' else 5.0,.7,SEAL,.6); [e.ell((3.6*math.cos(a),3.6*math.sin(a),0),(1.5,1.3,1.1),SEAL,.4) for a in(.6,2.2,3.9,5.3)]
            if k=='shut': e.box((0,0,1.4),(2.8,.55,.4),.2,VOID)
            else: e.disc((-.7*0,-.2,1.2),(0,0,1),2.0 if k!='wide' else 1.7,.5,VOID,.2); e.ell((.5,.5,1.9),(1.0,1.0,.5),GLOWE)
            if k=='angry': e.at((0,3.0,1.6),rz(24*s)).box((0,0,0),(4.8,1.3,.8),.4,PAP.w(None,bias=-.12))
    else: f.at((0,-Hh+T-.5,2.6)).disc((0,0,0),(0,0,1),4.2,.9,SEAL,.6); f.at((0,-Hh+T-.5,3.7)).ring((0,0,0),(0,0,1),2.0,.5,SEAL)
    return f
def ghost(p):
    q=dict(x=0,hx=2,hy=62,hz=0,ht=0,hn=0,hr=0,jaw=150,tongue=0,eye='open',sp=0,r=1.,sway=0,mode='robe',NH=(26,40,16),FH=(22,44,-20),fan=26,point=0,gx=66,gr=34,lift=0,arms=1,t=0); q.update(p); n=N(); n=n.at((q['x'],q['lift'],0)); B=n
    head(B,q); hx,hy,hz=q['hx'],q['hy'],q['hz']; M=q['mode']
    def arm(sh,ha,i0,z):
        sh,ha=A(*sh),A(*ha); mid=(sh+ha)/2+A(-5,3,z*5); P=spline([sh,mid,ha],6)
        for k in range(1,5):
            c=P[k]; d=nrm(P[k+1]-P[k-1]); letter(B,c,face_out(A(0,.35,z*.9)+A(.25,0,.5),d),i0+k,.86)
        d=nrm(ha-mid)
        for k in range(5):   # the hand is a fan of letters held like cards
            a=(k-2)*q['fan']; u=rz(q['point']+a)@nrm(A(d[0],d[1],0)+A(.2,0,0)); letter(B,ha+u*6.6+A(0,0,(k-2)*.7*z),face_out(A(.22,0,1.),u),i0+6+k,1.0)
    if q['arms']: arm((hx-3,hy-21,9),q['NH'],0,1); arm((hx-3,hy-21,-9),q['FH'],12,-1)
    rg=np.random.default_rng(7)
    if M=='robe':
        m=26
        for i in range(m):
            t=(i+.5)/m; a=i*2.399+math.radians(q['sp']); y=5+t*(hy-29); rad=(4.5+9.5*t**.8)*q['r']; c=A(hx*t+q['sway']*(1-t)*(1+.4*math.sin(t*5+a*0)),y,hz*t)+A(math.cos(a)*rad,0,math.sin(a)*rad*.9); T=A(-math.sin(a),-.42,math.cos(a)); letter(B,c,face_out(A(math.cos(a),.30-.5*(1-t),math.sin(a)),T),i+3,.95+.15*t)
    if M=='burst':
        for i in range(26):
            t=(i+.5)/26; a=i*2.399+math.radians(q['sp']); e=rg.normal(0,1,3); rad=(12+20*q['t'])*(.75+.25*abs(e[0])); y=8+t*(hy-10)+e[1]*3; c=A(hx*t+math.cos(a)*rad*1.35,y,math.sin(a)*rad*.7); letter(B,c,frame(A(math.cos(a),e[1]*.5,math.sin(a)*.5),A(e[2]*.5,1,.4)),i+3,1.)
    if M=='spear':
        for i in range(30):
            t=(i+.5)/30; a=i*1.35+math.radians(q['sp']); rad=11.5*(1-t)**.7*q['r']+2.4; c=A(hx-8-t*q['len'],hy-2+math.sin(t*3.2)*q['wave'],0)+A(0,math.sin(a)*rad,math.cos(a)*rad); letter(B,c,face_out(A(-.3,math.sin(a),math.cos(a)),A(1,.35*math.cos(a),-.35*math.sin(a))),i+3,1.05-.3*t)
    if M=='ring':
        for i in range(24):
            a=i/24*2*math.pi+math.radians(q['sp']); rr=q['gr']; c=A(q['gx']+math.cos(a)*rr,34+math.sin(a)*rr*.92,math.sin(a*2)*4); u=A(-math.cos(a),-math.sin(a),0); letter(B,c,face_out(A(.2,0,1.),rz(24)@u),i+3,1.05)
        for i in range(4): a=i*1.7; letter(B,A(hx-4+math.cos(a)*7,hy-22-i*7,math.sin(a)*6),face_out(A(math.cos(a),.3,math.sin(a)+.4),A(1,-.4,.2)),i+30,.9)
    if M=='fall':
        for i in range(26):
            a=i*2.399; e=rg.normal(0,1,3); rad=8+26*math.sqrt((i+.5)/26); y=(1-q['t'])*(26*rg.uniform(0,1))+.8+(i%5)*.8; c=A(hx+math.cos(a)*rad*1.1,y,math.sin(a)*rad*.62); f=frame(A(math.cos(e[0]*3),0,math.sin(e[0]*3)),A(e[1]*.3*(1-q['t']*.8),e[2]*.3*(1-q['t']*.8),-1)); letter(B,c,f@rx(180 if i%4==0 else 0),i+3,1.05)
    if M=='bundle':
        for i in range(9): letter(B,A(rg.uniform(-1,1),1.2+i*1.75,rg.uniform(-1,1)),rx(-90)@rz(rg.uniform(-7,7)),i+3,2.0 if KIND[(i+3)%12]!='sheet' else 1.7)
        y=17.4; [B.box((0,8.5,z),(12.3,8.9,.4),.3,RIB) for z in(0,)]; B.box((0,8.5,0),(1.0,8.9,9.0),.3,RIB); B.curve([(0,y,0),(6,y+6,3),(9,y+2,5),(0,y,0)],.8,.8,RIB); B.curve([(0,y,0),(-5,y+6,3),(-9,y+2,3),(0,y,0)],.8,.8,RIB); B.curve([(0,y,0),(4,y-1,7),(6,y-5,10.5)],.8,.7,RIB); B.curve([(0,y,0),(-4,y-1,8),(-5,y-4,10.5)],.8,.7,RIB); B.ell((0,y+.5,0),(1.7,1.5,1.7),RIB)
    return n
C=dict(yaw=30,pitch=9,size=(268,140),foot=(88,22),zoom=1.0)
def rows():
    D=drawer(ghost,C)
    idle=[D(sp=i*26,hy=62+(0,1.5,2.4,1.2)[i],hn=(0,-2,-3,-1)[i],jaw=(150,146,140,146)[i],NH=(24,41+(0,2,3,1)[i],16),FH=(20,45+(0,1,3,2)[i],-20),sway=(-2,-3,-4,-3)[i],lift=(0,1,2,1)[i]) for i in range(4)]
    mv=[D(sp=i*48,hx=10,hy=59+(0,2,3,1)[i],hn=-8,jaw=148,NH=(26,38+(0,3,4,1)[i],17),FH=(28,44-(0,3,4,1)[i],-18),fan=18,point=-10,sway=(-14,-16,-19,-16)[i],lift=2+(0,1,2,1)[i]) for i in range(4)]
    w1=[D(sp=20,hx=-2,hy=60,eye='angry',NH=(12,44,20),FH=(12,50,-20),point=20,fan=20),D(sp=90,hx=-12,hy=64,hn=10,eye='angry',jaw=120,NH=(-20,60,20),FH=(-14,66,-20),point=60,fan=10,sway=8,r=.8),D(sp=170,hx=-15,hy=64,hn=12,eye='angry',jaw=112,NH=(-26,62,20),FH=(-20,69,-20),point=66,fan=8,sway=10,r=.7)]
    a1=[D(mode='spear',arms=0,hx=24,hy=52,hn=-8,eye='angry',jaw=164,sp=0,len=66,wave=8,r=1.1),D(mode='spear',arms=0,hx=74,hy=38,hn=-10,eye='angry',jaw=176,tongue=5,sp=80,len=88,wave=11,r=.9),D(mode='spear',arms=0,hx=72,hy=38,hn=-6,eye='angry',jaw=168,tongue=3,sp=160,len=74,wave=14,r=1.1),D(hx=30,hy=54,hn=6,eye='open',sp=230,r=1.35,NH=(40,42,20),FH=(44,50,-20),sway=-14,fan=34)]
    w2=[D(sp=40,eye='angry',NH=(20,52,20),FH=(18,56,-20),point=35,hy=63),D(sp=90,eye='angry',NH=(44,56,14),FH=(8,76,-20),point=70,fan=32,hy=66,hn=6,jaw=130,r=1.25),D(sp=130,eye='angry',NH=(46,60,14),FH=(6,79,-21),point=74,fan=36,hy=68,hn=9,jaw=120,r=1.4)]
    a2=[D(mode='burst',t=1,sp=20,eye='angry',NH=(28,52,20),FH=(28,56,-20),point=0,fan=36,hy=64,jaw=168),D(mode='ring',gr=36,sp=0,eye='angry',NH=(28,46,20),FH=(28,50,-20),point=8,fan=30,hy=62,jaw=160),D(mode='ring',gr=30,sp=16,eye='angry',NH=(28,45,20),FH=(28,49,-20),point=8,fan=22,hy=62,jaw=150),D(mode='ring',gr=13,sp=60,eye='angry',NH=(30,43,18),FH=(30,46,-18),point=0,fan=5,hy=60,hn=-8,jaw=176,tongue=4),D(mode='burst',t=.35,sp=80,eye='open',hy=61,NH=(26,42,18),FH=(22,46,-20))]
    sc=[D(mode='burst',t=.3,sp=0,hy=70,hz=-6,hn=8,eye='wide',arms=0),D(mode='burst',t=1.0,sp=14,hy=80,hz=-8,hn=12,eye='open',jaw=120,arms=0),D(mode='burst',t=.4,sp=50,hy=70,hn=4,arms=0,jaw=140)]
    hit=[D(hx=-10,hy=63,hn=26,hr=-10,eye='wide',jaw=100,NH=(18,56,20),FH=(10,62,-22),point=30,fan=40,sp=70,r=1.45,sway=8)]
    sg=[D(hx=4,hy=44,hn=-24,hr=10,eye='shut',jaw=172,NH=(18,20,17),FH=(16,22,-18),point=-70,fan=12,sp=10,r=1.15),D(hx=3,hy=42,hn=-27,hr=-8,eye='shut',jaw=176,NH=(17,18,17),FH=(15,20,-18),point=-74,fan=10,sp=22,r=1.2)]
    de=[D(mode='fall',t=0,hx=0,hy=40,hn=-14,hr=16,eye='wide',jaw=130,arms=0),D(mode='fall',t=.75,hx=2,hy=22,hn=-6,hr=-14,eye='shut',jaw=80,arms=0),D(mode='fall',t=1,hx=0,hy=14,hn=16,eye='gone',jaw=3,arms=0),D(mode='bundle',hx=0,hy=300,arms=0,eye='gone',jaw=3)]
    return [('Idle','hovers; the letters turn',idle,'11 11 11 11'),('Move','',mv,'6 6 6 6'),('Scatter','lets a blow pass through',sc,'4 14 6'),('Warning 1','draws itself up tight',w1,'8 9 13'),('Attack 1','swoops through as one long stream',a1,'4 14 6 9'),('Warning 2','both hands up, the robe loosens',w2,'8 10 14'),('Attack 2','deals a ring of letters, then shuts it',a2,'5 10 8 12 8'),('Hit','',hit,'28'),('Held in time','',[H(a2[1])],'hold'),('Staggered','the paper sags',sg,'16 16'),('Defeated','falls, and is sealed; last drawing: tied up, ready to post',de,'8 10 20 hold')]
if __name__=='__main__': run('dead-letters','Dead Letters','Haunted foe',rows,C,move=-1.8,fx=520,
    fight='Paper: heavy swings pass straight through while it scatters, so wait until the letters come back together. Its ring (Attack 2) leaves the head bare for a moment. Step off the line, let the ring shut on nothing, then hit the envelope. Beaten, it becomes a tied bundle, which can be picked up and posted.',
    effects='- loose scraps of paper on every hit, never sparks\n- a thin swirl of wind under it while it moves\n- a white flash when the ring shuts (Attack 2, drawing 4)')
