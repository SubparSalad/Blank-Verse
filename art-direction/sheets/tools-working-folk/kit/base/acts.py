from caz import *
# battle poses: enemy to the right. B() places both hands on the axe shaft: g grip of the front hand, d toward the head, gap to the other hand
def B(pel,fR,fL,g,d,side,lead='R',gap=13,**k):
    g,d=A(*g),nrm(A(*d)); o=g-d*gap; p=dict(yaw=42,hyaw=8,pel=pel,fR=fR,fL=fL,axe=(g,d,side)); p['h'+lead]=tuple(g); p['hL' if lead=='R' else 'hR']=tuple(o); p.update(k); return p
FB,FF=(-17,6,6),(15,6,-5)
def ready(b=0): return B((-3,32-b,0),FB,FF,(-10,38-b,16),(-.93,.30,.05),(-.3,-.95,0),lean=20,twist=10,eR=(-.6,.3,.9),eL=(.6,-.7,.3),wind=(-9-b,3+b,0))
ROWS=[
 ('Idle in town',[dict(STAND),dict(STAND,pel=(0,41,0),hR=(-10,45.4,3),hL=(10,45.4,3))],'30 30'),
 ('Ready stance',[ready(0),ready(1),ready(1.6),ready(1)],'10 10 10 10'),
 ('Run',[ (lambda f,g,ph,pe,k1,k2,w:dict(yaw=30,hyaw=8,lean=24,pel=(0,pe,0),fR=f,fL=g,pR=k1,pL=k2,hR=(-9,41+ph,15),hL=(5,34+ph,11),eR=(-.8,.2,.6),eL=(.3,-.9,.3),axe=((-9,41+ph,15),(-.94,.30,.1),(-.3,-.95,0)),wind=(-18,9+w,0)))(*z) for z in (
   ((20,9,5),(-20,14,-5),0,35,22,-55,0),((7,6,5),(-19,21,-5),-1,33,0,-75,2),((-9,6.5,5),(4,19,-5),1,36,-12,-25,3),((-20,14,5),(20,9,-5),0,35,-55,22,0),((-19,21,5),(7,6,-5),-1,33,-75,0,2),((4,19,5),(-9,6.5,-5),1,36,-25,-12,3))],'6 6 6 6 6 6'),
 ('Attack 1: overhead chop',[
   B((-4,33,0),FB,(12,6,-5),(-9,56,10),(-.75,.66,.1),(-.66,-.75,0),lean=2,twist=26,eR=(-.6,.2,.9),eL=(.2,.4,.9),wind=(-5,1,0)),
   B((-4,37,0),(-13,6,6),(12,15,-5),(-6,76,8),(-.80,-.55,0),(-.55,.80,0),lean=-12,twist=22,hpitch=6,pL=12,eR=(-.7,.6,.6),eL=(.4,.7,.7),wind=(-7,2,0)),
   B((6,33,0),(-18,8,6),(23,6,-5),(28,54,6),(.93,.36,0),(.36,-.93,0),lean=26,twist=-14,pR=-25,eR=(.2,-.8,.6),eL=(.2,-.8,-.2),wind=(-20,18,0)),
   B((8,27,0),(-20,8,6),(24,6,-5),(28,27,9),(.80,-.60,0),(-.60,-.80,0),lean=44,twist=-20,pR=-30,eR=(.1,.3,.9),eL=(.4,-.6,.2),wind=(-18,24,0)),
   B((5,28.5,0),(-19,7,6),(22,6,-5),(20,27,12),(.72,-.69,0),(-.69,-.72,0),lean=34,twist=-10,pR=-15,eR=(-.1,.2,.9),eL=(.4,-.6,.3),wind=(-10,9,0)),
   ready(.5)],'4 10 4 20 4 6*'),
 ('Guard',[B((-6,30,0),(-19,6,6),(10,6,-5),(8,60,12),(.22,.97,0),(.97,-.22,0),lean=2,twist=8,gap=24,eR=(-.5,-.5,.8),eL=(-.2,-.9,.4),face='shut',wind=(-5,1,0))],'hold'),
 ('Hit',[dict(yaw=40,lean=-22,pel=(-8,35,0),fR=(-14,6,6),fL=(9,9,-5),pL=20,hR=(2,50,22),hL=(13,68,-6),eR=(-.8,-.5,.6),eL=(.2,-.9,0),hpitch=-10,face='shock',wind=(12,3,0),axe=((-20,30,-8),(-.75,.62,0),(-.62,-.75,0)))],'28'),
 ('Fallen',[dict(yaw=30,lean=52,pel=(-7,19,0),fR=(-22,6,7),kR=(1,-.3,.5),fL=(8,6,-5),hR=(12,8,16),hL=(16,25,-2),pR=-45,eR=(.2,.2,1),eL=(-.5,.5,0),hpitch=-22,face='shut',wind=(-3,-1,0),axe=((26,3.5,10),(.98,.05,.15),(-.1,.1,.98)))],'hold'),
 ('Victory',[dict(yaw=62,lean=-4,pel=(0,41,0),fR=(-9,6,3),fL=(9,6,-3),hR=(-15,86,6),hL=(12,46,3),eR=(-1,.1,.1),eL=(1,-.1,-.2),axe=((-15,86,6),(.30,.95,0),(.95,-.30,0)),wind=(-7,3,0))],'hold'),
]
def walk(yaw):
    F=[]; r=lambda v_:tuple(ry(90-yaw)@A(*v_)); 
    for s,bob in((1,-1),(0,.6),(-1,-1),(0,.6)):
        i=len(F); lift=5 if s==0 else 0; z=9.5*s
        up=(i==1)   # which foot passes
        F.append(dict(yaw=yaw,lean=4,pel=(0,41+bob,0),fR=r((-5,6+(lift if not up else 0)+(1.5 if s<0 else 0),z)),fL=r((5,6+(lift if up else 0)+(1.5 if s>0 else 0),-z)),pR=-22 if s<0 else 6*s,pL=-22 if s>0 else -6*s,hR=r((-14,40,-8*s+2)),hL=r((14,40,8*s+2)),eR=r((-.6,0,-1)),eL=r((.6,0,-1)),face='shut',wind=r((0,0,-3-1.5*abs(s))),flare=1.3))
    return F
ROWS+=[('Walk down',walk(90),'8 8 8 8'),('Walk side',walk(8),'8 8 8 8'),('Walk up',walk(-90),'8 8 8 8')]
if __name__=='__main__':
    import sys,os; from PIL import ImageDraw,ImageFont
    CW,CH=160,152; T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); B_=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
    R=[(n,[shot(p) for p in f],t) for n,f,t in ROWS]; np.save('scratch/w/s3/out/rows.npy',np.array([0])); os.makedirs('scratch/w/s3/out/frames',exist_ok=True)
    grid=Image.new('RGBA',(CW*6,CH*len(R)))
    for j,(n,f,t) in enumerate(R):
        for i,m in enumerate(f): im=Image.fromarray(m); grid.paste(im,(i*CW,j*CH)); im.save(f"scratch/w/s3/out/frames/{j+1:02d}_{n.lower().replace(' ','_').replace(':','')}_{i+1}.png")
    grid.save('scratch/w/s3/out/caz_grid.png')
    k=2; L=[R[0:1]+R[4:8]]; W=Image.new('RGB',(CW*k*6+260,CH*k*len(R)+120),(240,230,206)); d=ImageDraw.Draw(W); d.text((40,22),'Caz: sprite sheet, work in progress',font=T(50),fill=(150,46,38))
    for j,(n,f,t) in enumerate(R):
        y=100+j*CH*k; d.text((30,y+110),n.split(':')[0],font=T(30),fill=(67,38,31)); d.text((30,y+146),(n.split(': ')[1] if ':' in n else ''),font=B_(22),fill=(90,62,48)); d.text((30,y+172),'time: '+t.replace('*',''),font=B_(22),fill=(90,62,48)); d.line((30,y,W.width-30,y),fill=(214,198,164))
        for i,m in enumerate(f): im=Image.fromarray(m).resize((CW*k,CH*k),0); W.paste(im,(250+i*CW*k,y),im)
    W.save('scratch/w/s3/out/caz_sheet.png')
