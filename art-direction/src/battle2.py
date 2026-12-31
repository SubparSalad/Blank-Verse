"""The battle in motion: 60 pictures a second, world on the 640x360 grid, interface smooth at 1280x720 on top."""
import sys; sys.path.insert(0,'scratch/w/src')
from scenes import *; import move as M
import subprocess,os
from multiprocessing import Pool
f32=lambda a:np.asarray(a,'float32'); half=lambda a:f32(a[::2,::2]); W2,H2=640,360; Y2,X2=np.mgrid[0:H2,0:W2].astype('float32')
GY=293; HOME=112; HIT=326                       # ground row; hips at rest; hips where the attack begins (world pixels)
def pose(i):
    """lit figure + the darkening it lays on the sand, both ready to stamp"""
    f,wx,wy=M.world(TL[i]); f=f32(f[:M.OY]); x=np.where(f[...,3].any(0))[0]; x0,x1=x[0],x[-1]+1; g=f[:,x0:x1]; y0=np.where(g[...,3].any(1))[0][0]; big=np.repeat(np.repeat(g[y0:],2,0),2,1); w=x1-x0
    L=half(lit(big)); s=np.ones((H,W,3)); shadow(s,big,640,592,dx=.6,sq=.22,k=.76); s=half(s)[206:316]; l=320-w//2-150; r=l+w+300; l=max(0,l); return i,(L,wx+x0,y0-M.OY,s[:,l:r],wx+x0-(320-w//2-l))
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
def axehead(i,k=0.):
    """hand, direction and reach of the axe at tick i+k, world pixels"""
    q,n=TL[i]['q'],TL[min(i+1,len(TL)-1)]['q']; c=M.SC; h=(q['hand']*(1-k)+n['hand']*k)*c; d=q['dir']*(1-k)+n['dir']*k; g=(q['grip']*(1-k)+n['grip']*k)*c; return h[0],GY+h[1],np.radians(d),g
def trail(a,t):
    """light left behind by the blade: the real path of its edge over the last few ticks"""
    im=Image.new('L',(W2*2,H2*2)); d=ImageDraw.Draw(im); N=7; pts=[]
    for i in range(max(1,t-N),t):
        if 'att' not in TL[i] or abs(TL[i+1]['q']['dir']-TL[i]['q']['dir'])>60: pts=[]; continue
        for k in np.arange(0,1,.2):
            x,y,th,g=axehead(i,k); v=abs(TL[i+1]['q']['dir']-TL[i]['q']['dir']); age=(t-i-k)/N; pts.append((x+(g+24)*np.cos(th),y+(g+24)*np.sin(th),x+(g-6+22*age)*np.cos(th),y+(g-6+22*age)*np.sin(th),255*max(0,1-age)**1.1*min(1,max(0,v-7)/10)))
    for p,q in zip(pts,pts[1:]): d.polygon([(2*p[0],2*p[1]),(2*q[0],2*q[1]),(2*q[2],2*q[3]),(2*p[2],2*p[3])],fill=int(q[4]))
    m=f32(im.resize((W2,H2),Image.BOX))/255
    if m.max()<=0: return
    g=nd.gaussian_filter(m,5)[...,None]*f32([.95,.42,.12]); a[:]=1-(1-a)*(1-np.clip(g,0,1)); m=(np.round(m*6)/6)[...,None]; col=f32([1,.62,.22])*(1-m)+f32([1,.98,.86])*m; k=np.clip(m*1.15,0,.92); a[:]=a*(1-k)+col*k
def flash(a,x,y,L,seed,k=1):
    r=np.random.default_rng(seed); im=Image.new('L',(W2,H2)); d=ImageDraw.Draw(im)
    for i in range(16):
        t=i/16*6.283+r.uniform(-.14,.14); l=L*r.uniform(.5,1)*(1 if i%2 else .6); b=l*.22; w=.34
        d.polygon([(x+l*np.cos(t),y+l*np.sin(t)*.9),(x+b*np.cos(t+w),y+b*np.sin(t+w)),(x+b*np.cos(t-w),y+b*np.sin(t-w))],fill=255)
    m=f32(im)/255*k; g=nd.gaussian_filter(m,13)[...,None]*f32([1.5,.72,.25])+nd.gaussian_filter(m,4)[...,None]*f32([1.2,.8,.35]); a[:]=1-(1-a)*(1-np.clip(g,0,1)); m=m[...,None]; a[:]=a*(1-m)+f32([1,.97,.80])*m
# ---- what happens when (one tick = 1/60 second)
def script(): return M.script(HOME/M.SC,HIT/M.SC)
def shown(i):
    """thirty drawings a second, but a hit always lands on its own drawing"""
    j=i-i%2; return i if any(TL[k].get('hit') for k in range(j+1,i+1)) else j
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
def feet(a,e):
    """the dark patch under each boot: tight when it bears weight, faint when it is in the air"""
    for n in('nf','ff'):
        x,y,r=e['q'][n]; x=(x+(30 if r>18 else 12))*M.SC; x=e['mx']*M.SC-x if e['flip'] else x; h=min(1,max(0,-y)/60); k=.5*(1-h)**1.5; w=(13 if r>18 else 22)
        d=np.exp(-(((X2[GY-8:GY+8]-x)/w)**2+((Y2[GY-8:GY+8]-GY+1)/3.2)**2)**1.5)[...,None]*k; a[GY-8:GY+8]=a[GY-8:GY+8]*(1-d*f32([1,.95,.8]))
def footfall(j):
    d=TL[j]
    if d.get('att')==40 and not d.get('hit'): return TL[j-1].get('att')!=40
    if 'run' not in d or j==0 or 'run' not in TL[j-1]: return False
    return int(TL[j-1]['run']*2)!=int(d['run']*2)
def frame(t):
    T=TL; e=T[t]; a=B.copy(); hits=[(i,q['hit'],0) for i,q in enumerate(T) if q.get('hit')]; r=np.random.default_rng(t)
    since=[t-i for i,_,_ in hits]; last=max([j for j,s in enumerate(since) if s>=0],default=-1); s=since[last] if last>=0 else 999; hp=[(lambda x,y,th,g:(x+(g+14)*np.cos(th),min(GY-8,y+(g+14)*np.sin(th))))(*axehead(h[0])) for h in hits]
    kick=[0,4,4,-3,3,-2,2,-1,1][s] if s<9 else 0
    c=CR[0]; c=bob(c,150) if (t//34)%2 else c
    if s<4: c=c.copy(); c[...,:3]=np.clip(c[...,:3]*f32([1.75,1.6,1.4])+.10,0,1)
    stamp(a,c,CR[1]+kick,CR[2]); stamp(a,bob(SV[0],62) if (t//30)%2 else SV[0],SV[1],SV[2])
    L,x,y,sh,sx=POSE[shown(t)]; mult(a,sh,sx,GY-90); feet(a,TL[shown(t)]); reflect2(a,L,x,WET); trail(a,t); stamp(a,L,x,GY+y)
    # dust off his heels
    for j in range(max(0,t-16),t+1):
        d=T[j]
        if footfall(j):
            g=t-j; R=np.random.default_rng(j); sgn=-1 if d['flip'] else 1
            for _ in range(5):
                X=d['q']['P'][0]*M.SC*(-1 if d['flip'] else 1)+(d.get('mx',0)*M.SC if d['flip'] else 0)+(66 if 'att' in d else 18*sgn)+R.uniform(-12,8)-sgn*g*R.uniform(.3,1.1); Y=GY-2-g*R.uniform(.1,.55); Q=R.uniform(2,4.6)*(1+g*.05)*(1-g/17); m=(np.hypot(X2-X,(Y2-Y)*1.2)<Q); a[m]=a[m]*.62+f32([.95,.91,.84])*.38
    for j,(h,_,_) in enumerate(hits):
        g=t-h
        if 0<=g<46:
            R=np.random.default_rng(11+j); bx,iy=hp[j]; G=max(0,g-3)
            for _ in range(95):
                th=R.uniform(-2.9,-.15); l=R.gamma(2.2,1.5); z=int(R.choice([1,1,2,2,3])); col=f32(((1,.93,.62),(1,.66,.25),(.93,.95,.98),(.72,.60,.48))[int(R.integers(4))]); life=R.uniform(14,44)
                X=int(bx+(6+l*G)*np.cos(th)*1.1); Y=int(iy+(6+l*G)*np.sin(th)*.8+.085*G*G)
                if g<life and 0<=X<W2-3 and 0<=Y<min(H2-3,GY+18): a[Y:Y+z,X:X+z]=col
            for _ in range(20):
                X=bx+R.uniform(-34,46)*(1+G*.03); Y=GY+2-(0 if j else 30)-R.uniform(0,16)-G*R.uniform(.05,.35); Q=R.uniform(7,14)*min(1,.5+g*.12)*(1-g/46); o=.34*(1-g/46); m=np.hypot(X2-X,(Y2-Y)*1.2)<Q; up=np.clip((Y-Y2)/max(Q,1)*.5+.5,0,1)[...,None]; a[m]=(a*(1-o)+(f32([.99,.96,.90])*up+f32([.70,.72,.84])*(1-up))*o)[m]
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
            if 0<=g<50 and not (j==0 and last==1):
                z=(1.7,1.55,1.35,1.18,1.05,.97,.96,.98)[g] if g<8 else 1; al=1 if g<38 else 1-(g-38)/12; n=NUM[j]; n=f32(n.resize((int(n.width*z),int(n.height*z)),Image.BILINEAR))/255; cx,cy=962+j*44,452-j*30-int(26*(1-np.exp(-g/9))); x0,y0=cx-n.shape[1]//2,cy-n.shape[0]//2; w=a[y0:y0+n.shape[0],x0:x0+n.shape[1]]; k_=n[...,3:]*al; w[:]=w*(1-k_)+n[...,:3]*k_
    return (np.clip(a,0,1)*255+.5).astype('uint8').tobytes()
ui_on=True; TL=script()
if __name__=='__main__':
    want=[int(v) for v in sys.argv[1:]]; setup(); keys=sorted({shown(i) for i in (want or range(len(TL)))}); h=[i for i,e in enumerate(TL) if e.get('hit')]; print(len(TL),'ticks',len(TL)/60,'s',len(keys),'poses; hits at',h,'attack',[i for i,e in enumerate(TL) if 'att' in e][::200])
    with Pool(4) as p: POSE=dict(p.map(pose,keys))
    if want:
        for t in want: Image.frombytes('RGB',(W,H),frame(t)).save(f'{P}hd/m{t}.png')
    else:
        os.environ['OMP_NUM_THREADS']='1'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',P+'hd/caz_battle2.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for b in p.imap(frame,range(len(TL)),4): ff.stdin.write(b)
        ff.stdin.close(); ff.wait()
