"""The battle in motion: 60 pictures a second, world on the 640x360 grid, interface smooth at 1280x720 on top."""
import sys; sys.path.insert(0,'scratch/w/src')
from scenes import *; from caz_anim import CH,STEP
import subprocess,os
from multiprocessing import Pool
f32=lambda a:np.asarray(a,'float32'); half=lambda a:f32(a[::2,::2]); W2,H2=640,360; Y2,X2=np.mgrid[0:H2,0:W2].astype('float32')
AX,AY=110,175; GY=293; HOME=70; HIT=274      # anchor inside a frame; ground row; where he waits and where he strikes (world pixels)
Zf=np.load(P+'hd/caz_frames.npz'); RAW={**{f'r{i}':f for i,f in enumerate(Zf['run'])},**{f'c{i}':f for i,f in enumerate(Zf['chop'])}}
MID=38                                          # middle of his body, right of the anchor
def pose(a):
    """lit figure + the darkening it lays on the sand, both ready to stamp"""
    k,flip=a; f=RAW[k][:AY]; f=f if not flip else f[:,::-1]; x=np.where(f[...,3].any(0))[0]; x0,x1=x[0],x[-1]+1; g=f[:,x0:x1]; y0=np.where(g[...,3].any(1))[0][0]; big=np.repeat(np.repeat(g[y0:],2,0),2,1)
    L=half(lit(big)); s=np.ones((H,W,3)); cx=640; w=x1-x0; shadow(s,big,cx,592,dx=.6,sq=.22,k=.76); s=half(s)[296-90:296+20]; off=x0 if not flip else x0-(RAW[k].shape[1]-1-AX-MID)-AX+0
    sh=s[:,320-w//2-150:320-w//2+w+150]; dx=(x0-AX) if not flip else x0-(RAW[k].shape[1]-1-(AX+MID))+MID
    return (k,flip),(L,dx,y0-AY,sh,dx-150)
def stamp(a,s,x,y):
    x0,y0=max(0,x),max(0,y); x1,y1=min(W2,x+s.shape[1]),min(H2,y+s.shape[0])
    if x1>x0 and y1>y0: r=s[y0-y:y1-y,x0-x:x1-x]; k=r[...,3:]; a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-k)+r[...,:3]*k
def mult(a,s,x,y):
    x0,x1=max(0,x),min(W2,x+s.shape[1])
    if x1>x0: a[y:y+s.shape[0],x0:x1]*=s[:,x0-x:x1-x]
def bob(s,row,n=1):
    """breathing: everything above the belt sinks n pixels"""
    o=s.copy(); o[n:row]=s[:row-n]; o[:n]=0; return o
def reflect2(a,s,x,wet):
    r=s[::-1][:int(s.shape[0]*.6)]; h=r.shape[0]; y=GY-2
    for i in range(min(h,H2-y)):
        q=int(round(np.sin((y+i)*2/5.))); xa=max(0,x+q); xb=min(W2,x+q+r.shape[1])
        if xb>xa: t=r[i,xa-x-q:xb-x-q]; m=t[:,3:]*(1-i/h)*wet[y+i,xa:xb,None]*.35; a[y+i,xa:xb]=a[y+i,xa:xb]*(1-m)+t[:,:3]*f32([.8,.88,1])*m
def arc(a,cx,cy,r0,r1,t0,t1,k):
    """the axe's trail: from angle t0 (tail) to t1 (head), clockwise on screen"""
    r=np.hypot(X2-cx,(Y2-cy)*1.04); th=np.degrees(np.arctan2(Y2-cy,X2-cx)); u=((th-t0)%360)/max(1,(t1-t0)); m=(u<=1)&(r<r1)&(r>r0+(r1-r0)*(1-np.clip(u,0,1))*.8)
    e=np.clip((r-r0)/(r1-r0),0,1); f=np.where(m,e**1.4*np.clip(u*1.2,0,1)**1.5,0); add=nd.gaussian_filter(f,5)[...,None]*f32([.8,.34,.10])*k+(np.round(f*5)/5)[...,None]*f32([1.,.72,.30])*k
    a[:]=1-(1-a)*(1-np.clip(add,0,1)); c=(np.where(m&(e>.80),np.clip(u*1.3,0,1),0)*.9*k)[...,None]; a[:]=a*(1-c)+f32([1,.99,.90])*c
def flash(a,x,y,L,seed,k=1):
    r=np.random.default_rng(seed); im=Image.new('L',(W2,H2)); d=ImageDraw.Draw(im)
    for i in range(16):
        t=i/16*6.283+r.uniform(-.14,.14); l=L*r.uniform(.5,1)*(1 if i%2 else .6); b=l*.22; w=.34
        d.polygon([(x+l*np.cos(t),y+l*np.sin(t)*.9),(x+b*np.cos(t+w),y+b*np.sin(t+w)),(x+b*np.cos(t-w),y+b*np.sin(t-w))],fill=255)
    m=f32(im)/255*k; g=nd.gaussian_filter(m,13)[...,None]*f32([1.5,.72,.25])+nd.gaussian_filter(m,4)[...,None]*f32([1.2,.8,.35]); a[:]=1-(1-a)*(1-np.clip(g,0,1)); m=m[...,None]; a[:]=a*(1-m)+f32([1,.97,.80])*m
# ---- what happens when (one tick = 1/60 second)
RT=5; V=23/RT                                    # run: ticks a frame is held, world pixels a tick
def script():
    T=[]; add=lambda k,x,n,flip=False,**e:T.extend([dict(k=k,x=x,flip=flip,first=(i==0),i=i,**(e if i==0 else {})) for i in range(n)])
    add('c0',HOME,40,idle=1); n=0; x=float(HOME)
    while x<HIT-V: x+=V; f=n//RT%8; T.append(dict(k=f'r{f}',x=round(x),flip=False,first=n%RT==0,i=n%RT,step=f in(1,5))); n+=1
    X=HIT
    for j in range(2):
        for f,t in((1,6 if j==0 else 4),(2,8),(3,3),(4,3)): add(f'c{f}',X,t,sw=f)
        add('c5',X,17,hit=j+1); add('c6',X,7 if j else 6); add('c7',X,6 if j else 5); X+=STEP
    add('c0',X,34,idle=1); x=float(X); n=0
    while x>HOME+V: x-=V; f=n//RT%8; T.append(dict(k=f'r{f}',x=round(x),flip=True,first=n%RT==0,i=n%RT,step=f in(1,5))); n+=1
    add('c0',HOME,14,idle=1); return T
def setup():
    global B,CR,SV,RAY,VIG,WET,POSE,UI,NUM,SAY
    b=bg('bgstrand',sat=.92,con=1.0); far=np.clip((400-yy)/60,0,1)[...,None]; bl=np.stack([nd.gaussian_filter(b[...,i],1.0) for i in range(3)],-1); b=b*(1-far)+(bl*.92+np.array([.80,.90,.97])*.08)*far
    a=grid(b); wet=np.clip((a[...,2]-a[...,0]+.10)*5,0,1); WET=half(nd.gaussian_filter(wet,2)); C=lit(fig('crane',0,.25),rim=.30); S=lit(fig('sevb',0,.25)); cr=(1000,590); sv=(330,532)
    reflect(a,C,*cr,k=.42); reflect(a,S,*sv,k=.42); shadow(a,C,cr[0],cr[1]-16,dx=.42,sq=.17,k=.56,soft=3); contact(a,[(894,586,66),(1094,570,50),(1194,574,52)],.72); shadow(a,S,*sv,dx=.6,sq=.22,k=.72); B=half(a)
    CR=(half(C),*[v//2 for v in place(C.shape,*cr)]); SV=(half(S),*[v//2 for v in place(S.shape,*sv)])
    ray=np.clip(1-np.hypot((xx+40)/900,(yy+60)/600),0,1)**1.7; RAY=half(ray[...,None]*np.array([.36,.27,.13])); v=np.ones((H,W,3)); vignette(v,.24); VIG=half(v)
    UI=[f32(ui_hd.battle_ui(.70,.0,5,False,False,'m0')),f32(ui_hd.battle_ui(.66,.04,6,False,False,'m1')),f32(ui_hd.battle_ui(.62,.04,7,False,False,'m2'))]
    NUM=[]
    for t in('148','163'):
        q=ui_hd.render(ui_hd.num(640,360,t,88,-5),'n'+t); y,x=np.where(q[...,3]>0); NUM.append(Image.fromarray((q[y.min():y.max()+1,x.min():x.max()+1]*255).astype('uint8')))
    SAY=f32(ui_hd.render(ui_hd.slip(356,212,196,48,"One more, lad!",(526,296),24),'say'))
def frame(t):
    T=TL; e=T[t]; a=B.copy(); hits=[(i,q['hit'],q['x']) for i,q in enumerate(T) if q.get('hit')]; r=np.random.default_rng(t)
    since=[t-i for i,_,_ in hits]; last=max([j for j,s in enumerate(since) if s>=0],default=-1); s=since[last] if last>=0 else 999; ix=lambda j:hits[j][2]+int(404*CH)+4; iy=GY-14
    kick=[0,4,4,-3,3,-2,2,-1,1][s] if s<9 else 0
    c=CR[0]; c=bob(c,150) if (t//34)%2 else c
    if s<4: c=c.copy(); c[...,:3]=np.clip(c[...,:3]*f32([1.75,1.6,1.4])+.10,0,1)
    stamp(a,c,CR[1]+kick,CR[2]); stamp(a,bob(SV[0],62) if (t//30)%2 else SV[0],SV[1],SV[2])
    k=(e['k'],e['flip']); L,dx,dy,sh,sdx=POSE[k]; x=e['x']; mult(a,sh,x+sdx,GY-90); 
    if e.get('idle') or (e['k']=='c0' and (e['i']//24)%2): L=bob(L,58) if (e['i']//24)%2 else L
    reflect2(a,L,x+dx,WET) if dy+L.shape[0]>=-1 else None; stamp(a,L,x+dx,GY+dy)
    # axe trail
    ccx,ccy=x+int(185*CH),GY-int(200*CH); q=e['k']; i=e['i']
    if not e['flip']:
        if q=='c3': arc(a,ccx,ccy,46,100,-170,-72,.75)
        if q=='c4': arc(a,ccx,ccy,46,100,-125,-8,.9)
        if q=='c5' and i<9: arc(a,ccx,ccy,46,100,-95+i*8,38,1-i/9)
    # dust off his heels
    for j in range(max(0,t-16),t+1):
        d=T[j]
        if d.get('step') and d['first']:
            g=t-j; R=np.random.default_rng(j); sgn=-1 if d['flip'] else 1
            for _ in range(5):
                X=d['x']+MID+R.uniform(-12,8)*1-sgn*g*R.uniform(.3,1.1); Y=GY-2-g*R.uniform(.1,.55); Q=R.uniform(2,4.6)*(1+g*.05)*(1-g/17); m=(np.hypot(X2-X,(Y2-Y)*1.2)<Q); a[m]=a[m]*.62+f32([.95,.91,.84])*.38
    for j,(h,_,_) in enumerate(hits):
        g=t-h
        if 0<=g<46:
            R=np.random.default_rng(11+j); bx=ix(j); G=max(0,g-3)
            for _ in range(95):
                th=R.uniform(-2.9,-.15); l=R.gamma(2.2,1.5); z=int(R.choice([1,1,2,2,3])); col=f32(((1,.93,.62),(1,.66,.25),(.93,.95,.98),(.72,.60,.48))[int(R.integers(4))]); life=R.uniform(14,44)
                X=int(bx+(6+l*G)*np.cos(th)*1.1); Y=int(iy+(6+l*G)*np.sin(th)*.8+.085*G*G)
                if g<life and 0<=X<W2-3 and 0<=Y<min(H2-3,GY+18): a[Y:Y+z,X:X+z]=col
            for _ in range(20):
                X=bx+R.uniform(-34,46)*(1+G*.03); Y=GY+2-R.uniform(0,16)-G*R.uniform(.05,.35); Q=R.uniform(7,14)*min(1,.5+g*.12)*(1-g/46); o=.34*(1-g/46); m=np.hypot(X2-X,(Y2-Y)*1.2)<Q; up=np.clip((Y-Y2)/max(Q,1)*.5+.5,0,1)[...,None]; a[m]=(a*(1-o)+(f32([.99,.96,.90])*up+f32([.70,.72,.84])*(1-up))*o)[m]
            if g<9: flash(a,bx,iy,(34,56,60,54,44,34,24,15,8)[g],2+j,1 if g<6 else .7)
    for X,Y,R,cc in((498.5+kick,201,30,(.8,.32,.08)),(473+kick,147,22,(.9,.42,.1))): a[:]=1-(1-a)*(1-(np.exp(-((X2-X)**2+(Y2-Y)**2)/R**2)*(.52+.06*np.sin(t*.21)))[...,None]*f32(cc))
    a=1-(1-a)*(1-RAY); hi=np.clip(a[::2,::2]-.86,0,1)/.14; g=np.stack([nd.gaussian_filter(hi[...,j],3) for j in range(3)],-1)*.22; g=np.asarray([np.asarray(Image.fromarray(g[...,j]).resize((W2,H2),Image.BILINEAR)) for j in range(3)]).transpose(1,2,0); a=(1-(1-a)*(1-g))*VIG
    if s<14:
        A=(3,3,2,2,2,1,1,1,1,1,1,0,0,0)[s]; sx,sy=(A if s%2 else -A),(A if s%4<2 else -A)//2; a=np.pad(a,((3,3),(3,3),(0,0)),'edge')[3+sy:3+sy+H2,3+sx:3+sx+W2]
    a=np.repeat(np.repeat(a,2,0),2,1)
    if ui_on:
        u=UI[last+1]
        if last>=0 and s<10: m=s/10; u=UI[last]*(1-m)+u*m
        k_=u[...,3:]; a=a*(1-k_)+u[...,:3]*k_
        if last==0 and 6<=s<62 or (last==1 and s<8):
            k_=SAY[...,3:]*(min(1,(s-6)/5) if last==0 else 1-s/8); a=a*(1-k_)+SAY[...,:3]*k_
        for j in range(len(hits)):
            g=t-hits[j][0]
            if 0<=g<50:
                z=(1.7,1.55,1.35,1.18,1.05,.97,.96,.98)[g] if g<8 else 1; al=1 if g<38 else 1-(g-38)/12; n=NUM[j]; n=f32(n.resize((int(n.width*z),int(n.height*z)),Image.BILINEAR))/255; cx,cy=962+j*44,452-j*30-int(26*(1-np.exp(-g/9))); x0,y0=cx-n.shape[1]//2,cy-n.shape[0]//2; w=a[y0:y0+n.shape[0],x0:x0+n.shape[1]]; k_=n[...,3:]*al; w[:]=w*(1-k_)+n[...,:3]*k_
    return (np.clip(a,0,1)*255+.5).astype('uint8').tobytes()
ui_on=True; TL=script()
if __name__=='__main__':
    setup(); keys=sorted({(e['k'],e['flip']) for e in TL}); print(len(TL),'ticks',len(TL)/60,'s',len(keys),'poses')
    with Pool(4) as p: POSE=dict(p.map(pose,keys))
    want=[int(v) for v in sys.argv[1:]]
    if want:
        for t in want: Image.frombytes('RGB',(W,H),frame(t)).save(f'{P}hd/m{t}.png')
    else:
        os.environ['OMP_NUM_THREADS']='1'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',P+'hd/caz_battle.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for b in p.imap(frame,range(len(TL)),4): ff.stdin.write(b)
        ff.stdin.close(); ff.wait()
