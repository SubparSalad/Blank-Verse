"""Rows every fighter needs, built from their proportions and a small function that says where the hands and weapon go.
Body space as in figs.py. Each new fighter writes only the entrance, the attacks, the flourishes and their own habits."""
from cast import *
import sys,types
_h=types.ModuleType('human'); _h.D=D; sys.modules['human']=_h; sys.path.append('art-direction/sheets/tools'); from plant import plant,even,speed
TIED=('Attack','Guard','Hold','Use','Hit','Tape','A row')
def onestep(rows,ready,B):
    """feet on the ground in two drawings in a row: small drifts stop dead, and only one foot may step at a time"""
    out=[]
    for r in rows:
        if r[0].startswith(SKIP_): out.append(r); continue
        P=[dict(p) for p in r[1]]; prev=ready if r[0].startswith(TIED) else P[0]
        for i,b in enumerate(P):
            mv={}
            for f in('fR','fL'):
                a_,c=A(*prev.get(f,D[f])),A(*b.get(f,D[f])); d=float(np.hypot(*(a_-c)[[0,2]]))
                if a_[1]<=7.6 and c[1]<=7.6 and d>.5:
                    if d<7: b[f]=tuple(a_)
                    else: mv[f]=d
            if len(mv)==2:
                f=min(mv,key=mv.get); j=solve({**b,f:prev[f]},B); s_=1 if f=='fR' else -1
                if np.linalg.norm(A(*prev[f])-j.hipj[s_])<=B.l1+B.l2-.3: b[f]=prev[f]
                else: c=b[f]; b[f]=(c[0],c[1]+7,c[2])
            prev=b
        out.append((r[0],P)+tuple(r[2:]))
    return out
SKIP_=('Run','Dash','Knocked','Jump','Air','Fallen','Getting')
def steady(rows,ready,B=None): return (lambda R:onestep(R,ready,B) if B else R)([((r[0],even(r[1]))+tuple(r[2:]) if r[0].startswith('Run') and len(r[1])==6 else r) for r in plant(rows,ready)])
def sizes(B): return B.stand/51.4,(B.l1+B.l2)/45.8
def common(C):
    """run, dash, jump, break, guard, item, hit, knocked down, getting up, low, dizzy, fallen"""
    B=C['B']; R=C['ready']; sc,k=sizes(B); h=B.stand-4.4; arm=C['arm']
    def P(state,i=0,**kw):
        p={**R,**kw}; j=solve(p,B); p.update(arm(state,i,j)); return p
    X=lambda x,y,z:(x*k,y if y<=6.25 else y*k if y<20 else y*sc,z*k)
    f=lambda x,y,z:(x*k,6.2+(y-6.2)*k,z*k)
    RUN=[P('run',i,yaw=32,hyaw=6,lean=18,twist=tw,pel=(0,h+pe-.5,0),fR=f(*fR),fL=f(*fL),pR=pR,pL=pL,wind=(-16,3+w,0),eyes='open',brow='flat',mouth='shut',ph=1+i) for i,(fR,fL,pR,pL,pe,w,tw) in enumerate((((25,9,5),(-23,16,-4),18,-52,1,0,8),((10,6.2,5),(-20,27,-4),0,-78,-1,2,3),((-10,6.5,5),(10,27,-4),-14,-18,4,3,-5),((-23,16,5),(25,9,-4),-52,18,1,0,-10),((-20,27,5),(10,6.2,-4),-78,0,-1,2,-4),((10,27,5),(-10,6.5,-4),-18,-14,4,3,5)))]
    DASH=[P('dash',i,yaw=24,twist=-24,lean=36,hyaw=12,pel=(-6*k,h-8*sc,0),fR=f(*a),fL=f(*b),pR=c,pL=8,wind=(-20,5,0),brow='angry',eyes='open',mouth='shut') for i,(a,b,c) in enumerate((((-40,14,5),(18,8,-5),-62),((-38,10,5),(20,6.2,-5),-46)))]
    J=[('crouch',dict(pel=(-4,h*.70,0),lean=22,fR=f(-13,6.2,5),fL=f(10,6.2,-5),wind=(-3,3,0))),('rise',dict(pel=(-2,h+17*sc,0),lean=2,fR=f(-9,20,5),fL=f(8,34,-4),pR=-74,pL=-34,wind=(-3,-14,0),hpitch=8)),('apex',dict(pel=(0,h+25*sc,0),lean=6,fR=f(-18,48,5),fL=f(12,50,-5),pR=-70,pL=-20,wind=(-5,3,0))),('fall',dict(pel=(-1,h+17*sc,0),lean=6,fR=f(-12,25,5),fL=f(9,20,-4),pR=-36,pL=-14,wind=(-2,18,0),flare=1.3)),('land',dict(pel=(-5,h*.66,0),lean=16,fR=f(-22,6.2,7),fL=f(13,6.2,-6),kR=(-.2,1,.5),wind=(-2,14,0),flare=1.25,brow='angry'))]
    JUMP=[P('jump',i,**d) for i,(n,d) in enumerate(J)]
    BREAK=[P('break',0,yaw=56,twist=0,pel=(-3,h-4.5*sc,6),fR=f(-17,6.2,15),fL=f(11,9,-1),pL=-16,lean=4,tilt=9,wind=(-2,3,-12)),P('break',1,yaw=64,twist=0,pel=(-2,h-2.5*sc,17),fR=f(-14,6.2,21),fL=f(10,10,13),pL=-32,lean=2,tilt=5,wind=(-3,8,-16),flare=1.2),P('ready',0,wind=(-5,6,-3))]
    GUARD=[P('guard',0,yaw=40,pel=(-7,h-3*sc,0),lean=-2,brow='angry',mouth='shut',wind=(-3,1,0)),P('guard',1,yaw=40,pel=(-13*k,h-5*sc,0),fR=f(-26,6.2,7),fL=f(3,7.4,-4),pL=12,lean=-12,eyes='shut',brow='sad',mouth='grit',wind=(10,4,0))]
    ITEM=[P('item',i,yaw=62,hyaw=-16,twist=0,pel=(-3,h,0),lean=l,eyes=e,hpitch=hp,brow='up',mouth=m,wind=(-3,0,0)) for i,(l,e,hp,m) in enumerate(((0,'down',-8,'shut'),(-3,'shut',8,'none'),(0,'happy',0,'smile')))]
    HIT=[P('hit',0,yaw=50,twist=0,pel=(-10*k,h-1.5,0),fR=f(-20,6.2,5),fL=f(5,11,-4),pL=26,lean=-24,hpitch=-14,eyes='shut',brow='sad',mouth='open',wind=(13,4,0)),P('hit',1,yaw=46,twist=0,pel=(-9*k,h-7*sc,0),lean=40,hpitch=-8,fR=f(-19,6.2,5),fL=f(8,6.2,-4),eyes='shut',brow='sad',mouth='grit',wind=(10,8,0))]
    DOWN=[P('down',0,yaw=56,roll=46,lean=-10,twist=0,tR=None,tL=None,pel=(-10*k,h-1.5,0),fR=f(15,46,8),fL=f(20,58,-6),pR=20,pL=30,eyes='wide',brow='up',mouth='open',wind=(12,9,0)),P('floor',0,yaw=70,roll=80,lean=-6,twist=0,tR=None,tL=None,pel=(-6,9,0),fR=f(28,24,8),fL=f(34,15,-7),kR=(0,1,.1),kL=(0,1,-.1),pR=60,pL=50,eyes='shut',brow='sad',mouth='grit',wind=(4,8,0)),P('floor',1,yaw=74,roll=86,lean=0,twist=0,tR=None,tL=None,pel=(-6,7,0),fR=f(38,6.2,7),fL=f(38,6.2,-7),kR=(0,1,.2),kL=(0,1,-.2),pR=70,pL=70,eyes='shut',brow='none',mouth='shut',wind=(0,-2,0))]
    UP=[P('up',0,yaw=46,twist=0,lean=36,pel=(-5,h*.54,0),fR=f(-25,7,6),kR=(.8,-1,.2),pR=-62,fL=f(15,6.2,-5),kL=(.3,1,.2),eyes='half',brow='sad',mouth='grit',wind=(-2,-1,0)),P('up',1,yaw=50,twist=0,pel=(-4,h-8*sc,0),lean=18,eyes='half',brow='flat',mouth='shut',wind=(-3,0,0)),P('up',2,eyes='shut',brow='up',mouth='shut')]
    LOW=[P('low',b,yaw=46,twist=0,pel=(-6,h-6*sc-b,0),lean=24+b*2,hpitch=-6-b*4,fR=f(-18,6.2,7),fL=f(13,6.2,-5),eyes='shut' if b else 'half',brow='sad',mouth='open' if b else 'shut',wind=(-1,0,0)) for b in(0,1)]
    DIZZY=[P('dizzy',i,yaw=60,twist=0,hyaw=-10,pel=(x-3,h-2,0),lean=5,tilt=t*.5,htilt=t,fR=f(-15,6.2,6),fL=f(11,6.2,-5),eyes='shut' if x<0 else 'half',brow='sad',mouth='wobble',wind=(-x,0,0)) for i,(x,t) in enumerate(((-3,-12),(3,12)))]
    FALLEN=[P('fallen',b,yaw=52,twist=0,pel=(-8,h*.45-b,0),lean=26+b*2,hpitch=-24,fR=f(-29,6.2,6),kR=(1,-.4,.4),pR=-62,fL=f(-24,6.2,-6),kL=(1,-.4,-.2),pL=-62,eyes='shut',brow='sad',mouth='shut',wind=(-1,-1,0)) for b in(0,1)]
    return dict(RUN=RUN,DASH=DASH,JUMP=JUMP,BREAK=BREAK,GUARD=GUARD,ITEM=ITEM,HIT=HIT,DOWN=DOWN,UP=UP,LOW=LOW,DIZZY=DIZZY,FALLEN=FALLEN)
def town(C,own):
    """stand and walk in five facings, the faces and gestures, sit and sleep, the fighter's own habits, then without the weapon"""
    B=C['B']; sc,k=sizes(B); h=B.stand-.6; sy=h+B.sh[1]; hy=h+B.head[1]; wz=B.sh[2]; arm=B.u+B.f; z=wz+6.6; ex=wz-7.9; low=sy-arm*.89
    carry=C.get('carry',())
    STAND=dict(yaw=90,lean=0,pel=(0,h,0),fR=(-4.6*k,6.2,1),fL=(4.6*k,6.2,-1),tR=20,tL=-10,hR=(-z,low,2),hL=(z,low,2),eR=(-1,-.1,-.5),eL=(1,-.1,-.6),gL='fist',gR='fist',wind=(0,0,0),mouth='shut',eyes='open',brow='flat',wpn=None,extra=carry,**C.get('stand',{}))
    def t(**kw): return {**STAND,**kw}
    H=lambda x,dy,zz:(x+(ex if x>0 else -ex),sy+dy,zz); HD=lambda x,dy,zz:(x,hy+dy,zz)
    def idle(y,bare=False):
        base=t(extra=()) if bare else t(); down=dict(hR=(-z,low-.6,2),hL=(z,low-.6,2),pel=(0,h-.6,0))
        return [turn(p,y) for p in(base,{**base,**down},{**base,**down,'eyes':'shut'})]
    Z_=[v*k for v in(14,8,0,-10,-9,2)]; Y_=[6.2+v*k for v in(.8,0,0,2.4,9.3,7.3)]; P_=[18,0,0,-26,-50,-14]
    def walk(yaw,bare=False):
        F=[]
        for i in range(6):
            l=(i+3)%6; s=math.cos(math.pi*i/3); p=t(lean=2,twist=-4*s,fR=(-3.4*k,Y_[i],Z_[i]),fL=(3.4*k,Y_[l],Z_[l]),tR=6,tL=-6,pR=P_[i],pL=P_[l],pel=(0,h-[1.6,2.2,.2][i%3],0),hR=(-z,low+1+abs(s),1-8*s*k),hL=(z,low+1+abs(s),1+8*s*k),wind=(1.4*s,0,-6-1.5*abs(s)),ph=1+i*1.05)
            if bare: p['extra']=()
            F.append(turn(p,yaw))
        return F
    LH=dict(hL=(z+.5,low+3,-1),gL='fist')
    SIT=dict(pel=(0,h*.45,-7*k),lean=0,fR=(-5*k,6.2,17*k),fL=(8*k,6.2,16*k),tR=14,tL=-20,kR=(-.35,1,.4),kL=(.45,1,.5),wind=(0,0,-1),extra=())
    ssy=h*.45+B.sh[1]; lap=(lambda x,dy,zz:(x,ssy+dy,zz)); HA=dict(hR=(-6,low+10,16),hL=(6,low+10,16),eR=(-1,-.6,-.1),eL=(1,-.6,-.1))
    rows=[('Stand down',idle(90),'40 40 6'),('Stand, half turned',idle(42),'40 40 6'),('Stand side',idle(4),'40 40 6'),('Stand, half away',idle(-45)[:2],'40 40'),('Stand up',idle(-90)[:2],'40 40'),
     ('Walk down',walk(90),'8 8 8 8 8 8'),('Walk, half turned',walk(42),'8 8 8 8 8 8'),('Walk side',walk(4),'8 8 8 8 8 8'),('Walk, half away',walk(-45),'8 8 8 8 8 8'),('Walk up',walk(-90),'8 8 8 8 8 8'),
     ('Talk',[t(**LH,hR=H(-17,-7,17),gR='flat',aR=(-.5,.5,.6),eR=(-1,-.6,-.2),mouth='open'),t(**LH,hR=H(-13,-1,17),gR='two',aR=(.1,1,.3),eR=(-1,-.6,-.1),mouth='small',eyes='half'),t(**LH,hR=H(-6,-5,16),gR='flat',aR=(.9,.3,.3),eR=(-1,-.6,-.1),mouth='open',eyes='shut',hpitch=3),t(mouth='smile',eyes='half',htilt=6)],'12 12 14 20'),
     ('Surprise',[t(hR=H(-13,1,15),gR='open',aR=(-.3,1,.2),eR=(-1,-.6,-.1),hL=H(13,1,15),gL='open',aL=(.3,1,.2),eL=(1,-.6,-.1),lean=-5,eyes='wide',brow='up',mouth='o',wind=(0,3,-2)),t(**LH,hR=HD(-3,-10,14),gR='flat',aR=(.6,.8,0),eR=(-1,-.5,0),eyes='wide',brow='up',mouth='small')],'10 44'),
     ('Laugh',[t(**LH,hR=H(-3,5,14),gR='flat',aR=(.8,.6,0),eR=(-1,-.4,0),hpitch=8,lean=-4,eyes='happy',mouth='laugh'),t(**LH,hR=H(-3,4,14),gR='flat',aR=(.8,.6,0),eR=(-1,-.4,0),hpitch=12,lean=-7,pel=(0,h-.6,0),eyes='happy',mouth='laugh'),t(eyes='happy',mouth='smile',htilt=5)],'9 9 24'),
     ('Sad',[t(**HA,hpitch=-16,eyes='down',brow='sad',mouth='frown'),t(**{**HA,'hR':(-6,low+9,16),'hL':(6,low+9,16)},hpitch=-20,lean=4,eyes='shut',brow='sad',mouth='frown')],'50 44'),
     ('Angry',[t(hR=(-z-.5,low+7,4),hL=(z+.5,low+7,4),eR=(-1,.1,-.4),eL=(1,.1,-.4),brow='angry',mouth='frown',hpitch=-4),t(**LH,hR=H(-15,11,8),gR='point',aR=(0,1,0),eR=(-1,-.3,0),brow='angry',mouth='shout',lean=3),t(**LH,hR=H(-9,-5,24),gR='point',aR=(.1,-.1,1),eR=(-1,-.5,-.2),brow='angry',mouth='open',hpitch=-3,lean=6)],'30 8 20'),
     ('Think',[t(hR=HD(-3.4,-9,12),aR=(.7,.7,0),eR=(-1,-.7,.1),hL=H(-7,-13,12),eL=(1,-.5,.2),eyes='down',htilt=5,hpitch=-2),t(hR=HD(-4.4,-8.4,12),gR='two',aR=(.6,.8,0),eR=(-1,-.7,.1),hL=H(-7,-13.4,12),eL=(1,-.5,.2),eyes='up',htilt=5,mouth='small')],'60 40'),
     ('Nod',[t(),t(hpitch=-13,lean=3,eyes='shut'),t(mouth='smile')],'8 14 16'),
     ('Sit',[t(**SIT,hR=lap(-7,-20,14),gR='flat',aR=(.8,-.2,.4),eR=(-1,.1,-.2),hL=lap(7,-21,14),gL='flat',aL=(-.8,-.2,.4),eL=(1,.1,-.2)),t(**{**SIT,'pel':(0,h*.45-.4,-7*k)},hR=lap(-7,-20.4,14),gR='flat',aR=(.8,-.2,.4),eR=(-1,.1,-.2),hL=lap(7,-21.4,14),gL='flat',aL=(-.8,-.2,.4),eL=(1,.1,-.2),eyes='shut')],'70 8'),
     ('Sleep',[t(**{**SIT,'lean':8+b*1.5},hR=lap(3,-18-b*.6,13),hL=lap(-3,-19-b*.6,14),gR='flat',gL='flat',aR=(1,.2,0),aL=(-1,.2,0),eR=(-1,-.4,.2),eL=(1,-.4,.2),hpitch=-20-b*3,eyes='sleep',brow='none',mouth='shut' if b else 'small') for b in(0,1)],'60 60')]
    rows+=own(t,H,HD,dict(h=h,sy=sy,hy=hy,low=low,z=z,k=k,LH=LH,SIT=SIT,lap=lap))
    rows+=[('No weapon, stand down',idle(90,True),'40 40 6'),('No weapon, stand side',idle(4,True)[:2],'40 40'),('No weapon, stand up',idle(-90,True)[:2],'40 40'),('No weapon, walk down',walk(90,True),'8 8 8 8 8 8'),('No weapon, walk side',walk(4,True),'8 8 8 8 8 8'),('No weapon, walk up',walk(-90,True),'8 8 8 8 8 8')]
    return rows
def run(slug,title,shot,BATTLE,TOWN,colour,argv,B=None):
    """make, or preview rows a to b at scale k with n columns"""
    import out
    ready=next(r for r in BATTLE if r[0]=='Ready')[1][0]; BATTLE=steady(BATTLE,ready,B)
    sp=speed(next(r for r in BATTLE if r[0]=='Run')[1])
    if argv[1]=='make':
        n=len(BATTLE); G=[(f'{title}, in battle',range(n)),(f'{title}, in town',range(n,n+len(TOWN)))]; D_=f'scratch/w/s3/out/{slug}'; out.make(shot,BATTLE+TOWN,D_,G,colour); relabel(D_,G,colour); print('run speed, pixels per drawing',round(sp,1)); return
    out.preview(shot,(BATTLE+TOWN)[int(argv[1]):int(argv[2])],int(argv[3]),int(argv[4]),tuple(int(v) for v in argv[5].split(',')) if len(argv)>5 else (6,4,190,166))
def relabel(out_dir,groups,colour,note=None):
    """labelled sheets drawn again from the saved frames, wrapping rows wider than the page (out.make cuts them off)"""
    import json,glob,out
    from PIL import Image,ImageDraw
    J=json.load(open(f'{out_dir}/grid.json')); CW,CH=J['cell']; k=2; W_=1880; note=note or out.NOTE
    F=[[Image.open(f'{out_dir}/frames/{j+1:02d}_{out.slug(r["name"])}_{i+1}.png').convert('RGBA') for i in range(r['frames'])] for j,r in enumerate(J['rows'])]
    for gt,ids in groups:
        L=Image.new('RGB',(W_+80,14000),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),gt,font=out.T(52),fill=colour); d.text((42,86),note,font=out.B_(22),fill=(90,62,48)); X=[]; x,y,rowh=40,130,0
        for r in ids:
            n=J['rows'][r]['name']; t=J['rows'][r]['times']; f=F[r]; bb=[a.getbbox() for a in f]; x0=min(b[0] for b in bb)-3; x1=max(b[2] for b in bb)+3; y0=max(0,min(b[1] for b in bb)-3); cw=(x1-x0)*k; per=max(1,W_//cw); h=(CH-6-y0)*k
            lines=[f[i:i+per] for i in range(0,len(f),per)]; w=cw*max(len(l) for l in lines); tw=max(d.textlength(n,font=out.T(28)),d.textlength(t,font=out.B_(20))); bw=max(w,tw)+36
            if (x+bw>W_+60 and x>40) or (len(lines)>1 and x>40): x=40; y+=rowh+30; rowh=0
            X.append((x,y,n,t,lines,x0,x1,y0,h,w)); x+=int(bw); rowh=max(rowh,h*len(lines)+74)
            if len(lines)>1: x=40; y+=rowh+30; rowh=0
        ys={}
        for e in X: ys[e[1]]=max(ys.get(e[1],0),e[8]*len(e[4]))
        for x,y_,n,t,lines,x0,x1,y0,h,w in X:
            base=y_+ys[y_]
            for m,line in enumerate(lines):
                b=base-h*(len(lines)-1-m); d.line((x,b-8*k,x+w,b-8*k),fill=(222,208,176),width=2)
                for i,a in enumerate(line): c=a.crop((x0,y0,x1,CH-6)); c=c.resize((c.width*k,c.height*k),0); L.paste(c,(x+i*(x1-x0)*k,b-h),c)
            d.text((x,base+6),n,font=out.T(28),fill=(67,38,31)); d.text((x,base+40),'  ·  '.join(t.replace('hold','held').split()),font=out.B_(20),fill=(110,80,62))
        L=L.crop((0,0,W_+80,y+rowh+30)); L.save(f'{out_dir}/sheet_{out.slug(gt)}.png'); print('relabelled',gt,L.size)
