# Blank Verse sound: a tiny sampler-style synth. python3 synth.py [names...]  (no names = everything)
import numpy as np,sys,os,subprocess,re,zlib
from scipy.signal import lfilter,butter
SR=32000;TAU=2*np.pi;OUT='game/snd/'
rng=np.random.default_rng(7)
NN=dict(c=0,d=2,e=4,f=5,g=7,a=9,b=11)
def mid(s):
    v=NN[s[0]];i=1
    while i<len(s) and s[i] in '#b':v+=1 if s[i]=='#' else -1;i+=1
    return v
def hz(m):return 440*2**((m-69)/12)
def env(n,a,d,s,r,L):  # n total, L held samples
    t=np.arange(n)/SR;h=L/SR;e=np.minimum(1,t/max(a,1e-4))*(s+(1-s)*np.exp(-np.maximum(0,t-a)/max(d,1e-4)))
    return e*np.where(t<h,1,np.exp(-(t-h)/r))
def add(f,n,amps,vib=0,vr=5.5,vd=.25,det=0):
    t=np.arange(n)/SR;ph=TAU*f*(1+det)*t
    if vib:ph=ph+vib*f/vr*np.minimum(1,t/vd)**2*np.sin(TAU*vr*t)
    o=np.zeros(n)
    for k,a in enumerate(amps,1):
        if a and f*k<SR*.46:o+=a*np.sin(k*ph+k*k*.7)
    return o
cache={}
def lp(x,c,o=1):b,a=butter(o,min(.98,c/(SR/2)));return lfilter(b,a,x)
def hp(x,c):b,a=butter(1,c/(SR/2),'high');return lfilter(b,a,x)
def note(ins,m,L):
    k=(ins,m,L)
    if k in cache:return cache[k]
    f=hz(m);R=dict(gtr=.25,pizz=.1,harp=.5,bell=1.2,cel=.7,pno=.25,mar=.2,bass=.06,sbass=.08,tuba=.08,str=.35,choir=.4,hum=.35).get(ins,.12)
    n=int(L+R*4*SR);r=np.arange
    if ins in('gtr','harp','pizz','mand'):
        p=SR/f-.5;N=int(p);fr=p-N
        exc=rng.uniform(-1,1,N);exc=lp(exc,{'gtr':3500,'harp':2200,'pizz':1800,'mand':6000}[ins]);exc-=exc.mean()
        x=np.zeros(n);x[:N]=exc;g={'gtr':.996,'harp':.998,'pizz':.965,'mand':.993}[ins]
        a=np.zeros(N+3);a[0]=1;a[N:N+3]=-g*np.convolve([.5,.5],[1-fr,fr])
        y=lfilter([1],a,x);y=y/(abs(y).max()+1e-9)*env(n,.001,3,1,R,L)*.9
        if ins=='mand':y=y+.5*np.roll(y,int(.012*SR))
    elif ins=='bass':y=add(f,n,[1,.55,.3,.18,.1,.05])*env(n,.004,.35,.35,R,L)*.8
    elif ins=='sbass':y=np.tanh(1.8*add(f,n,[1,.7,.5,.35,.25,.18,.12,.08]))*env(n,.003,.22,.4,R,L)*.6
    elif ins=='tuba':y=add(f,n,[1,.8,.45,.2,.1])*env(n,.03,.2,.6,R,L)*.6
    elif ins in('brass','horn','tpt'):
        e=env(n,{'brass':.025,'horn':.06,'tpt':.018}[ins],.12,.72,R,L);b={'brass':.62,'horn':.4,'tpt':.7}[ins];o=np.zeros(n)
        t=np.arange(n)/SR;ph=TAU*f*t+.004*f/5.5*np.minimum(1,t/.35)**2*np.sin(TAU*5.5*t)-.5*np.exp(-t/.02)
        for h in range(1,16):
            if f*h<SR*.45:o+=np.sin(h*ph)*(b*(.45+.55*e))**(h-1)*(1 if h!=1 else .8)
        y=o*e*.42
    elif ins=='str':
        o=sum(add(f,n,[1/h**1.25 for h in range(1,16)],.006,5+i*.4,.4,dt) for i,dt in enumerate((-.0035,0,.004)));y=lp(o,3200)*env(n,.09,1,.9,R,L)*.27
    elif ins=='choir' or ins=='hum':
        o=sum(add(f,n,[1/h for h in range(1,22)],.008,4.6+i*.5,.3,dt) for i,dt in enumerate((-.005,.001,.006)))
        def bp(x,c,w):b,a=butter(1,[(c-w)/(SR/2),(c+w)/(SR/2)],'band');return lfilter(b,a,x)
        o=(bp(o,620,120)+.6*bp(o,1080,140)+.12*bp(o,2600,300)) if ins=='choir' else (bp(o,330,130)+.15*bp(o,900,200));y=(o*.55+.04*lp(rng.normal(0,1,n),2500))*env(n,.1,1,.9,R,L)*.62
    elif ins=='clar':
        e=env(n,.03,.3,.85,R,L);y=add(f,n,[1,.04,.55,.05,.32,.04,.16,.02,.07],.004,5,.5)*e*.5+.012*hp(rng.normal(0,1,n),2500)*e
    elif ins=='flute':
        e=env(n,.045,.3,.85,R,L);y=add(f,n,[1,.32,.1,.04],.007,5.2,.3)*e*.62+.035*hp(lp(rng.normal(0,1,n),5000),1500)*e
    elif ins=='whis':
        e=env(n,.03,.3,.9,R,L);y=add(f,n,[1,.08,.12,.02],.009,5.6,.25)*e*.6+.02*hp(rng.normal(0,1,n),3000)*e
    elif ins=='accd':
        a=[1,.75,.6,.5,.32,.3,.18,.14,.1,.08];y=(add(f,n,a,0,5,.3,-.003)+add(f,n,a,0,5,.3,.0035)+.35*add(f*2,n,a[:6]))*env(n,.035,.4,.85,R,L)*.2
    elif ins=='fid':
        o=add(f,n,[1/h**.95*(1.5 if h in(2,3,5) else 1) for h in range(1,18)],.009,5.8,.18);y=lp(o,4200)*env(n,.04,.5,.85,R,L)*.3
    elif ins=='cel':
        t=np.arange(n)/SR;y=(np.sin(TAU*f*t)*np.exp(-t/.9)+.4*np.sin(TAU*f*4*t)*np.exp(-t/.18)+.12*np.sin(TAU*f*9.1*t)*np.exp(-t/.05))*env(n,.001,9,1,R,L)*.6
    elif ins=='bell':
        t=np.arange(n)/SR;y=sum(a*np.sin(TAU*f*q*t)*np.exp(-t/d) for q,a,d in((.5,.5,2.6),(1,.8,1.9),(1.19,.5,1.4),(1.5,.3,1.1),(2,.6,1.),(2.52,.25,.6),(3.01,.2,.4),(4.1,.12,.2)))*env(n,.001,9,1,R,L)*.35
    elif ins=='mar':
        t=np.arange(n)/SR;y=(np.sin(TAU*f*t)*np.exp(-t/.28)+.35*np.sin(TAU*f*3.93*t)*np.exp(-t/.05)+.1*np.sin(TAU*f*9.2*t)*np.exp(-t/.015))*.8
    elif ins=='pno':
        t=np.arange(n)/SR;y=sum(np.sin(TAU*f*h*(1+.0004*h*h)*t)*np.exp(-t*(.9+.55*h)*(f/260)**.5)/h**1.1 for h in range(1,11) if f*h<SR*.45)*env(n,.002,9,1,R,L)*.5
    elif ins=='lead':
        y=lp(np.sign(add(f,n,[1],.008,5.5,.2))*.5,3800)*env(n,.008,.4,.7,R,L)*.5
    else:raise KeyError(ins)
    y=y.astype(np.float32);cache[k]=y;return y
def drum(c):
    if c in cache:return cache[c]
    def T(s):return np.arange(int(s*SR))/SR
    if c=='K':t=T(.3);y=np.sin(TAU*(48*t+22*(1-np.exp(-t/.03))*.09*10))*np.exp(-t/.09)*1.1
    elif c=='S':t=T(.28);y=hp(rng.normal(0,1,len(t)),900)*np.exp(-t/.07)*.5+np.sin(TAU*190*t)*np.exp(-t/.05)*.5
    elif c=='s':t=T(.12);y=hp(rng.normal(0,1,len(t)),1500)*np.exp(-t/.03)*.28
    elif c=='B':t=T(.3);y=hp(lp(rng.normal(0,1,len(t)),6500),1800)*np.sin(np.pi*np.minimum(1,t/.16))**2*.3*np.exp(-t/.12)
    elif c=='H':t=T(.07);y=hp(hp(rng.normal(0,1,len(t)),7000),7000)*np.exp(-t/.018)*.5
    elif c=='O':t=T(.35);y=hp(hp(rng.normal(0,1,len(t)),7000),6000)*np.exp(-t/.12)*.4
    elif c=='C':t=T(1.8);y=hp(hp(rng.normal(0,1,len(t)),4500),3500)*np.exp(-t/.5)*.6
    elif c=='T':t=T(.4);y=np.sin(TAU*(95*t+6*(1-np.exp(-t/.05))))*np.exp(-t/.13)*.9
    elif c=='t':t=T(.35);y=np.sin(TAU*(145*t+6*(1-np.exp(-t/.04))))*np.exp(-t/.1)*.8
    elif c=='J':t=T(.18);y=hp(hp(rng.normal(0,1,len(t)),8000),5000)*(np.exp(-t/.04)+.4*(t>.05)*np.exp(-(t-.05)/.03))*.45
    elif c=='A':t=T(.5);y=sum(np.sin(TAU*q*t) for q in(523,1187,1723,2411,3307))*np.exp(-t/.08)*.16   # anvil
    elif c=='P':t=T(.2);y=hp(lp(rng.normal(0,1,len(t)),2600),700)*(np.exp(-t/.02)+.7*(t>.012)*np.exp(-(t-.012)/.03))*.8  # clap
    elif c=='W':t=T(.06);y=np.sin(TAU*1250*t)*np.exp(-t/.012)*.5
    elif c=='F':t=T(.5);y=lp(rng.normal(0,1,len(t)),1400)*np.exp(-t/.14)*1.6*np.minimum(1,t/.03)  # steam
    y=y.astype(np.float32);cache[c]=y;return y
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'M7':(0,4,7,11),'dim':(0,3,6),'sus':(0,5,7),'9':(0,4,7,14),'m9':(0,3,7,14),'5':(0,7),'+':(0,4,8),'6':(0,4,7,9),'m6':(0,3,7,9)}
def chord(s):
    b=None
    if '/' in s:s,b=s.split('/')
    m=re.match(r'([A-G][#b]?)(.*)',s);r=mid(m[1].lower());return r,Q[m[2]],mid(b.lower()) if b else r
def voicing(c,lo):
    r,q,_=c;o=sorted({lo+(r+i-lo)%12 for i in q});return o
def parse(s):
    out=[];o=4;t=0;d0=1
    for k in s.split():
        if k=='|':continue
        m=re.match(r'([a-gr][#b]*)(\d?)(?:/([\d.]+))?(!?)$',k);assert m,k
        if m[2]:o=int(m[2])
        d=float(m[3]) if m[3] else 1
        if m[1]!='r':out.append((t,d,12*(o+1)+mid(m[1]),1.2 if m[4] else 1))
        t+=d
    return out,t
def rev(x,mix,size):
    if mix<=0:return np.stack([x,x],1) if x.ndim==1 else x
    m=lp(x.mean(1),4200);o=[]
    for sp in(0,23):
        s=0
        for d,g in((1116,.8),(1188,.79),(1277,.78),(1356,.77)):
            D=int((d+sp)*size*SR/44100);a=np.zeros(D+1);a[0]=1;a[D]=-g*min(1,.93+.06*size);s=s+lfilter([1],a,m)
        for d in(556,341):
            D=int((d+sp)*SR/44100);b=np.zeros(D+1);b[0]=-.5;b[D]=1;a=np.zeros(D+1);a[0]=1;a[D]=-.5;s=lfilter(b,a,s)
        o.append(s*.18)
    return x+mix*np.stack(o,1)
PAN=dict(bass=0,sbass=0,tuba=0,str=-.25,gtr=.3,mand=-.35,harp=.3,pizz=.25,brass=-.15,horn=.2,accd=.2,choir=0,cel=.35,bell=-.3,mar=-.3,pno=.15)
def render(song):
    B=song['m'];e=30/song['bpm']*song.get('unit',1)*SR;tr=song.get('tr',0);sw=song.get('sw',0);S=song['sec'];order=song['order'].split()
    bars=sum(len(S[o]['ch'].split()) for o in order);N=int(bars*B*e);tail=4*SR
    bus=[np.zeros((N+tail,2),np.float32) for _ in range(2)]
    def put(b,t,y,g,p):
        i=int((t+(sw if abs(t%1-.5)<.01 else 0))*e);
        if i>=N+tail:return
        y=y[:N+tail-i];bus[b][i:i+len(y),0]+=y*g*min(1,1-p);bus[b][i:i+len(y),1]+=y*g*min(1,1+p)
    t0=0
    for o in order:
        sec=S[o];chs=[chord(c) for c in sec['ch'].split()];nb=len(chs)
        for spec in sec.get('mel',()):
            ins,g,txt=spec[:3];sh=spec[3] if len(spec)>3 else 0;bs=spec[4] if len(spec)>4 else 1
            ns,tot=parse(song.get('tunes',{}).get(txt,txt));assert abs(tot-nb*B)<.01 or tot<nb*B,(o,txt[:30],tot,nb*B)
            for(t,d,m,v)in ns:put(bs,t0+t,note(ins,m+tr+sh,int(d*e*.94)),g*v,PAN.get(ins,0)*.4)
        for spec in sec.get('pat',()):
            ins,g,pats=spec[:3];oc=spec[3] if len(spec)>3 else (36 if 'bass' in ins or ins=='tuba' else 55);pats=pats.split('|')
            for bi,c in enumerate(chs):
                pt=pats[bi%len(pats)].replace(' ','');st=B/len(pt);v=voicing(c,oc);i=0
                while i<len(pt):
                    ch=pt[i];j=i+1
                    while j<len(pt) and pt[j]=='.':j+=1
                    if ch not in '-.':
                        L=int((j-i)*st*e*.93);T=t0+bi*B+i*st
                        lo=oc+(c[2]-oc)%12
                        if ch in 'xX':
                            for q,mm in enumerate(v):put(0,T+q*(.03 if ins in('gtr','mand','harp') else 0),note(ins,mm+tr,L),g*(1.25 if ch=='X' else 1)*.62,PAN.get(ins,0))
                        elif ch=='r':put(0,T,note(ins,lo+tr,L),g,PAN.get(ins,0))
                        elif ch=='R':put(0,T,note(ins,lo+12+tr,L),g,PAN.get(ins,0))
                        elif ch=='f':put(0,T,note(ins,oc+(c[0]+7-oc)%12+tr,L),g,PAN.get(ins,0))
                        elif ch=='t':put(0,T,note(ins,oc+(c[0]+c[1][1]-oc)%12+tr,L),g,PAN.get(ins,0))
                        else:
                            q=int(ch)-1;put(0,T,note(ins,v[q%len(v)]+12*(q//len(v))+tr,L),g,PAN.get(ins,0))
                    i=j
        for spec in sec.get('dr',()):
            g=spec[1] if isinstance(spec,tuple) else 1;s=spec[0] if isinstance(spec,tuple) else spec
            c,pt=s.split(':');pats=pt.split('|')
            for bi in range(nb):
                q=pats[bi%len(pats)].replace(' ','');st=B/len(q)
                for i,x in enumerate(q):
                    if x in 'xXo':put(0,t0+bi*B+i*st,drum(c),g*{'x':.7,'X':1,'o':.38}[x]*rng.uniform(.93,1.05),dict(H=.3,O=.3,J=-.35,T=-.2,t=.2,A=.35,W=.3).get(c,0))
        t0+=nb*B
    out=[]
    for i,b in enumerate(bus):
        b=rev(b,song.get('rev',.35),song.get('size',1.));b[:tail]+=b[N:N+tail] if N>=tail else 0;out.append(b[:N])
    pk=np.percentile(abs(out[0]+out[1]),99.7);g=song.get('vol',.62)/pk
    return [np.tanh(o*g*1.1)*.92 for o in out]
def save(n,x,q=2):
    x=np.clip(x,-1,1);p=(x*32767).astype('<i2')
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2' if x.ndim>1 else '1','-i','-','-c:a','libvorbis','-q:a',str(q),'-map_metadata','-1','-fflags','+bitexact',OUT+n+'.ogg'],input=p.tobytes(),check=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);sys.path.insert(0,os.path.dirname(__file__));import songs,sfx
    A=sys.argv[1:];k,nk=0,1
    if A and '/' in A[0]:k,nk=map(int,A.pop(0).split('/'))
    L=[n for n in songs.S if not A or n in A]
    for n in L[k::nk]:
        rng=np.random.default_rng(zlib.crc32(n.encode()));a,m=render(songs.S[n]);save('m_'+n,a)
        if abs(m).max()>.001:save('m_'+n+'_mel',m.mean(1),1)
        print(n,round(len(a)/SR,1),'s',flush=True)
    if k==0:sfx.make(A)
