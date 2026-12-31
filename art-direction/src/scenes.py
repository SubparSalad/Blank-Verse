"""The two finished screens."""
import sys; sys.path.insert(0,'scratch/w/src'); from hd import *; import ui_hd
import os; os.makedirs(P+'hd',exist_ok=True)
def grid(a): return np.repeat(np.repeat(np.asarray(img(a).resize((640,360),Image.LANCZOS)).astype(float)/255,2,0),2,1)
yy,xx=np.mgrid[0:H,0:W]
def reflect(a,s,x,y,k=.30):
    """broken mirror image, only where the sand is wet (bluer than it is warm)"""
    L=layer(s[::-1][:int(s.shape[0]*.6)],x,y+int(s.shape[0]*.6)-4); f=np.clip(1-(yy-y)/(s.shape[0]*.6),0,1); wet=np.clip((a[...,2]-a[...,0]+.10)*5,0,1); wet=nd.gaussian_filter(wet,2)
    rip=np.round(np.sin(yy/5.)*2).astype(int); L=L[yy,np.clip(xx+rip,0,W-1)]; m=(L[...,3]*f*wet*k)[...,None]; a[:]=a*(1-m)+L[...,:3]*np.array([.8,.88,1])*m
def contact(a,pts,k=.6):
    for x,y,r in pts: a*=1-(np.exp(-(((xx-x)/r)**2+((yy-y)/(r*.24))**2)**1.5)*k)[...,None]*np.array([.75,.70,.45])
def town(ui=True):
    Z,cx,cy=1.2,150,75; full=Image.open(P+'gen/bgtown.png').convert('RGB').resize((W,H),Image.LANCZOS)
    a=np.asarray(full.resize((640,360),Image.LANCZOS,box=(cx,cy,cx+W/Z,cy+H/Z))).astype(float)/255; l=a.mean(-1,keepdims=True); a=np.repeat(np.repeat(np.clip(l+(a-l)*.94,0,1),2,0),2,1); raw=a.copy(); hz=335
    sun=lambda x,y:float(raw[max(0,y-6):y+6,max(0,x-24):x+24].mean())
    who=[('town',0,398,492,.97,0),('town',1,492,486,.92,0),('town',3,858,488,1.04,0),('town',4,1000,502,1.0,1),('cazf',3,592,528,1.05,0),('sevb',2,722,526,.97,0),('town',2,840,527,.86,0),('town',5,1096,528,1.05,1)]
    ref={'town':590,'cazf':600,'sevb':425}
    for f,i,x,y,m,fl in sorted(who,key=lambda t:t[3]):
        ht=(y-hz)*.80*m*Z; sc=ht/ref[f]/2; s=fig(f,i,sc,sat=.97); x=int((x-cx)*Z); y=int((y-cy)*Z)//2*2
        if fl: s=s[:,::-1]
        L=sun(x,y); g=np.clip(.62+L*.62,.80,1.06); s=lit(s,rim=.30 if L>.5 else .08); s[...,:3]=np.clip(s[...,:3]*g*(np.array([1,1,1]) if L>.5 else np.array([.92,.96,1.10])),0,1)
        shadow(a,s,x,y,dx=.75,sq=.26,k=.62 if L>.5 else .36,soft=1.8); over(a,layer(s,x,y))
    # warm light from the upper left, over room and people alike
    ray=np.clip(1-np.hypot((xx+60)/900,(yy+80)/620),0,1)**1.6; screen(a,ray[...,None]*np.array([.42,.31,.14]))
    bloom(a,.82,14,.30); vignette(a,.24)
    r=np.random.default_rng(4)
    for _ in range(46):
        x,y=int(r.uniform(120,1150))//2*2,int(r.uniform(150,540))//2*2; a[y:y+2,x:x+2]=a[y:y+2,x:x+2]*.45+np.array([1,.95,.72])*.55
    if ui: over(a,ui_hd.talk_ui())
    return a
def slash(a,cx,cy,r0,r1,t0,t1,c0,c1,off,k=1):
    r=np.hypot(xx-cx,(yy-cy)*1.08); th=np.degrees(np.arctan2(yy-cy,xx-cx)); u=((th-t0)%360)/((t1-t0)%360); inn=np.hypot(xx-cx-off[0],(yy-cy-off[1])*1.08)
    m=(u<=1)&(r<r1)&(inn>r0); e=np.clip((r-r0)/(r1-r0),0,1); f=np.where(m,e**1.4*np.clip(u*1.25,0,1)**1.5*np.clip((1-u)*9,0,1),0); q=lambda f:np.repeat(np.repeat(f[::2,::2],2,0),2,1)
    f=q(f); screen(a,nd.gaussian_filter(f,9)[...,None]*np.array(c1)*.8*k); screen(a,(np.round(f*5)/5)[...,None]*np.array(c0)*k)
    core=q(np.where(m&(e>.80),np.clip(u*1.3,0,1)*np.clip((1-u)*9,0,1),0)); a[:]=a*(1-core[...,None]*.9*k)+np.array([1,.99,.90])*core[...,None]*.9*k
def burst(a,x,y,L,n=16,seed=2):
    r=np.random.default_rng(seed); im=Image.new('L',(640,360)); d=ImageDraw.Draw(im); X,Y=x/2,y/2
    for i in range(n):
        t=i/n*6.283+r.uniform(-.14,.14); l=L/2*r.uniform(.5,1)*(1 if i%2 else .6); w=.14; b=l*.22
        d.polygon([(X+l*np.cos(t),Y+l*np.sin(t)*.9),(X+b*np.cos(t+w*2.4),Y+b*np.sin(t+w*2.4)),(X+b*np.cos(t-w*2.4),Y+b*np.sin(t-w*2.4))],fill=255)
    m=np.asarray(im.resize((W,H),0)).astype(float)/255; screen(a,nd.gaussian_filter(m,26)[...,None]*np.array([1.5,.72,.25])); screen(a,nd.gaussian_filter(m,7)[...,None]*np.array([1.2,.8,.35])); a[:]=a*(1-m[...,None])+np.array([1,.97,.80])*m[...,None]
def battle(ui=True):
    b=bg('bgstrand',sat=.92,con=1.0); far=np.clip((400-yy)/60,0,1)[...,None]; bl=np.stack([nd.gaussian_filter(b[...,i],1.0) for i in range(3)],-1); b=b*(1-far)+(bl*.92+np.array([.80,.90,.97])*.08)*far
    a=grid(b); cz=(640,592); cr=(1000,590); sv=(330,532)
    C=lit(fig('crane',0,.25),rim=.30); S=lit(fig('sevb',0,.25)); Z=lit(fig('cazb',1,.25,sat=1.1))
    reflect(a,C,*cr,k=.42); reflect(a,S,*sv,k=.42); reflect(a,Z,*cz,k=.35)
    shadow(a,C,cr[0],cr[1]-16,dx=.42,sq=.17,k=.56,soft=3); contact(a,[(894,586,66),(1094,570,50),(1194,574,52)],.72)
    shadow(a,S,*sv,dx=.6,sq=.22,k=.72); shadow(a,Z,*cz,dx=.6,sq=.22,k=.76)
    over(a,layer(C,*cr)); over(a,layer(S,*sv))
    slash(a,686,460,96,196,-128,52,(1.0,.72,.30),(1.0,.42,.12),(-26,12))
    over(a,layer(Z,*cz))
    # wet sand and sparks thrown up by the blow
    r=np.random.default_rng(11); bx,by=806,552
    for _ in range(95):
        t=r.uniform(-2.9,-.15); l=r.gamma(2.2,42); x=int(bx+l*np.cos(t)*1.15)//2*2; y=int(by+l*np.sin(t)*.95)//2*2; z=int(r.choice([2,2,4,4,6]))
        if 0<x<W-8 and 90<y<620: a[y:y+z,x:x+z]=((1,.93,.62),(1,.66,.25),(.93,.95,.98),(.72,.60,.48))[int(r.integers(4))]
    for x,y,q,o in((730,594,28,.5),(770,602,40,.62),(846,602,44,.62),(888,596,30,.5),(810,606,48,.6),(516,592,24,.45),(480,596,18,.35)):
        for j in range(5):
            X=x+r.uniform(-q,q)*.8; Y=y-r.uniform(0,q)*.55; R=q*r.uniform(.35,.62); m=np.repeat(np.repeat((np.hypot(xx-X,(yy-Y)*1.2)<R)[::2,::2],2,0),2,1); up=np.clip((Y-yy)/R*.5+.5,0,1)[...,None]; a[m]=(a*(1-o*.55)+(np.array([.99,.96,.90])*up+np.array([.70,.72,.84])*(1-up))*o*.55)[m]
    burst(a,bx,by,104)
    # the furnace and the eye throw light of their own
    for x,y,R,c in((997,402,60,(.8,.32,.08)),(946,294,44,(.9,.42,.1))): screen(a,(np.exp(-((xx-x)**2+(yy-y)**2)/R**2)*.55)[...,None]*np.array(c))
    ray=np.clip(1-np.hypot((xx+40)/900,(yy+60)/600),0,1)**1.7; screen(a,ray[...,None]*np.array([.36,.27,.13]))
    bloom(a,.86,12,.22); vignette(a,.24)
    if ui: over(a,ui_hd.battle_ui())
    return a
if __name__=='__main__':
    w=sys.argv[1:] or ['town','battle']
    if 'town' in w: img(town()).save(P+'hd/town.png')
    if 'battle' in w: img(battle()).save(P+'hd/battle.png')
