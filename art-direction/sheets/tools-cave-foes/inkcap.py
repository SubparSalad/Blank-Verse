"""Weeping Inkcap: a tall shaggy toadstool that cries ink. It opens and shuts like an umbrella, and when it has cried enough there is nothing left of it."""
from cave import *
INKR='0c0a1c 15122f 211f4c 32356f 4d59a6 a4b2ee'; INK=Mat(INKR,bias=-.06,gain=.56,gloss=.16,pat=lambda l,q,n:np.clip(l,.05,.70)); FLAT=[Mat(INKR,bias=(i+.5)/6,gain=0) for i in range(6)]; INKF=Mat('0c0a1c 15122f 211f4c 32356f 5a68b4',bias=-.10,gain=.8,gloss=.2)
def pstem(l,q,n):
    a=np.arctan2(q[:,2],q[:,0]); return l+.07*np.sin(a*9+noise(q,.15,3)*3)+(noise(q,.6,5)-.5)*.10
STEM=Mat('5a3c44 94686a c89c92 ecccb4 fdf0da fffcf0',pat=pstem,bias=.0); ROOT=Mat('6a4a50 a87e78 dcb8a4 f8e6d0',bias=.05); RING=Mat('5a3c44 94686a c89c92 ecccb4 fdf0da',bias=.04)
GILD=Mat('14102a 201a40 30284e',bias=.0); GILL=Mat('2a2040 54406a 8a6a8c c49ca4 ecd0c0',bias=-.02,gain=.85,pat=lambda l,q,n:(l,[(np.sin(np.arctan2(q[:,2],q[:,0])*15)>.25,GILD)]))
CAPR='54444c 8c7672 c4ae9c ecdcc2 fdf6e2 ffffff'; TIP=Mat('5c3a2c 966440 cc9a62 f0cc94',bias=.04); TUFT=Mat('8c6a58 c8a488 f0dcbc fffaea',bias=.06)
P0=dict(x=0,y=0,lean=0,o=.24,drip=1.,ink=.26,h=70,eye='sad',mouth='shut',arm='wring',tear=2,sq=1.,sway=0,feet=0,size=1.,face=1,nub=0,droop=0,puddle=0,hy=26)
def profile(o,L,n):
    pe=(92-60*o) if o<=1 else 32-165*(o-1); pw=.24+.95*min(o,1.15); r,y=0.,0.; out=[(0.6,0.)]
    for i in range(1,n): t=(i-.5)/(n-1); a=pe*t**pw; r+=cosd(a)*L/(n-1); y-=sind(a)*L/(n-1); out.append((r,y))
    return out
def inkcap(p):
    q=dict(P0); q.update(p); n=N(); H=q['h']*q['sq']; B=n.at((q['x'],q['y'],0),rz(-q['lean'])); W=n
    if q['puddle']:
        r=q['puddle']; n.ell((q['x']*.5,-.6,0),(r,2.6,r*.72),INKF,2); [n.ell((x*r,-.6,z*r*.7),(k*r,2.0,k*r*.7),INKF,2) for x,z,k in((.86,.3,.34),(-.9,.2,.30),(.3,.95,.36),(-.4,.9,.28),(.1,-.9,.3))]
    if q['size']<=0 and q['h']<=0: return n
    # root feet
    for i in range(6):
        a=i*60+20+q['feet']*22*(1 if i%2 else -1); up=max(0,q['feet']*(1 if i%2 else -1))*5; e=A(cosd(a)*(10.5+abs(q['feet'])*2),0,sind(a)*9.5); b=B.P((0,7,0)); f=A(q['x'],q['y'],0)+e*A(1,0,1)+A(0,.9+up,0) if q['y']<3 else B.P(e*A(.6,0,.6)+A(-3,-5,0)); n.curve([b,(b+f)/2+A(cosd(a)*2.4,2.4,sind(a)*2),f,f+A(cosd(a)*3.4,.1,sind(a)*3)],2.6,.6,ROOT,8,.8)
    # stem with a long sad face
    g=n.grp(); top=A(q['sway'],H,0); B.curve([(0,4,0),(q['sway']*.2,H*.30,0),(q['sway']*.6,H*.72,0),top],5.6,3.6,STEM,8,1.4,g); hd=B.at((q['sway']*.3,H*.36,0),ry(-q['hy'])); hd.ell((0,0,0),(8.6,10.0,8.4),STEM,2.4,g); hd.ell((.6,-6.4,0),(9.4,7.0,9.2),STEM,2.4,g)
    B.ring((q['sway']*.2,H*.60,0),(0,1,0),5.4,1.5,RING,1,.4); [B.cone((q['sway']*.2+cosd(a)*5.6,H*.60,sind(a)*5.6),(q['sway']*.2+cosd(a)*7.4,H*.60-4.6-(k%2)*2,sind(a)*7.4),1.9,.5,RING,.6) for k,a in enumerate(range(0,360,36))]
    if q['face']:
        for z in(1,-1):
            pt=A(8.0,1.4,4.2*z); nv=(.82,.05,.5*z); E=q['eye']
            R={'sad':['..kk','kkkk','.kw.'],'shut':['k..k','.kk.'],'wide':['.kk.','kwwk','kwkk','.kk.'],'cross':['kk..','.kkk','.kw.'],'squint':['kk..','..kk','kk..']}[E]; R=R if z<0 or E not in('sad','cross','squint') else [r[::-1] for r in R]
            hd.stamp(pt,nv,R,{'k':'20162c','i':'454a96','w':'ffffff'},tol=4)
            if q['tear']: t=int(q['tear']*3); hd.stamp(pt+A(.7,-2-t*.5,.1*z),nv,['i']+['k']*t+['i'],{'k':'2c2a5e','i':'454a96'},tol=5)
        M={'shut':['.kk.','k..k'],'o':['kk','kk'],'wail':['.kkk.','krrrk','krrrk','.kkk.'],'flat':['kkkk'],'wob':['k.k.','.k.k']}[q['mouth']]; hd.stamp((9.8,-6.0,0),(1,0,0),M,{'k':'3a2030','r':'8a3a48'},tol=5)
    # thin root arms
    sh=[B.P((1,H*.24,7.6*z)) for z in(1,-1)]; am=q['arm']
    HN={'wring':[(13,H*.19,2.0),(13.5,H*.17,-2.0)],'up':[(5,H*.62,19),(5,H*.62,-19)],'out':[(8,H*.26,21),(8,H*.26,-21)],'cover':[(10.6,H*.38,4.6),(10.6,H*.38,-4.6)],'down':[(3,H*.10,10),(3,H*.10,-10)],'hold':[(9,H*.44,11),(9,H*.44,-11)],'fly':[(-12,H*.40,17),(3,H*.55,-19)]}[am]
    for s,hh,z in zip(sh,HN,(1,-1)): e=B.P(hh); m=(s+e)/2+B.D((-.5,-4.5 if am in('wring','cover','hold') else -1.5,6.5*z if am in('wring','cover') else 2*z)); n.curve([s,m,e],1.9,1.35,ROOT,7,.4); [n.cone(e,e+B.D((1.6*cosd(a)+.8,1.8*sind(a),.5*z)),1.0,.5,ROOT,.3) for a in(70,10,-50)]
    # the cap: outer shaggy skin, inner gills, wet black hem
    k=q['size']
    if k>.02:
        L=52*k; m=13; c=28; o=q['o']; T=B.at(top+A(0,7.5*k,0),rz(-q['droop'])); pr=profile(o,L,m); an=np.linspace(0,2*math.pi,c+1)
        wob=lambda a,t:1+.05*t*math.sin(a*5+1)+.03*t*math.sin(a*9)
        G=[[(r*wob(a,i/(m-1))*math.cos(a),y+.9*(i/(m-1))**2*math.sin(a*7),r*wob(a,i/(m-1))*math.sin(a)) for a in an] for i,(r,y) in enumerate(pr)]
        ih=1-q['ink']; hy=pr[-1][1]; ys=[y for _,y in pr]; rr=[r for r,_ in pr]
        def pcap(l,q_,n_):
            l=np.clip(l,0,.92)
            a=np.arctan2(q_[:,2],q_[:,0]); R_=np.hypot(q_[:,0],q_[:,2]); u=(np.interp(-q_[:,1],[-v for v in ys],np.linspace(0,1,m)) if o<.75 else np.interp(R_,rr,np.linspace(0,1,m))); rw=u*7.0; j=np.floor(rw); v=rw-j; w=(a/(2*math.pi)*(6+j*2.0)+j*.5)%1; e=ih+.07*np.sin(a*5+.6)+.05*np.sin(a*11+2)
            sc=(v>.62+.9*np.abs(w-.5)**1.4); ln=np.abs(w-.5)>.45; hem=np.clip(.6+l*3.1-1.0*(v>.86)+1.6*((v>.30)&(v<.52)&(np.abs(w-.42)<.13)&(l>.55)),0,5).astype(int); return l-.10*(v<.18)-.10*ln+.03,[(u<.085,TIP),(sc&(u<e)&(u>.12),TIP),*[((u>=e)&(hem==i),FLAT[i]) for i in range(6)]]
        OUT=Mat(CAPR,pat=pcap,bias=-.05,gain=.84); T.sheet(G,.75,OUT,0); Gi=[[(x*.93,y-1.5*(1 if o<1.2 else -1),z*.93) for x,y,z in r] for r in G[1:]]; T.sheet(Gi,.5,GILL,0); T.ell((0,-.6,0),(4.6*k+1,2.6*k,4.6*k+1),TIP,1)
        r=np.random.default_rng(4)
        for i in(3,5,7):   # curled tufts break the outline
            for j in range(0,c,4):
                jj=(j+i)%c; pt=A(*G[i][jj]); out=nrm(pt*A(1,0,1)); dn=nrm(A(*G[i+1][jj])-pt)
                if (i/(m-1))<ih-.05: T.cone(pt-dn*.6,pt+dn*3.4+out*2.6,1.7,.35,TUFT,.4)
        for j in range(0,c,2):
            pt=A(*G[-1][j]); l=(1.5+r.uniform(0,1)**2*9.5)*q['drip']*(k**.5); dv=T.R.T@A(0,-1,0); T.cone(pt,pt+dv*l,1.45,.75,INK,.6); 
            if l>4.5: T.ell(pt+dv*(l+.3),1.35,INK,.5)
    elif q['nub']: B.ell(top,(5.4,3.2,5.4),TIP,1); [B.cone(top+A(cosd(a)*4,-1,sind(a)*4),top+A(cosd(a)*5.2,-5-(i%3)*2,sind(a)*5.2),1.5,.6,INK,.5) for i,a in enumerate(range(0,360,45))]
    return n
C=dict(yaw=34,pitch=12,size=(184,176),foot=(84,20),zoom=1.0)
def P(**k): return k
ROWS=[('Idle','sobs quietly',[P(),P(o=.28,h=69,drip=1.15,eye='shut'),P(o=.33,h=67.5,drip=1.3,eye='shut',mouth='wob',lean=3),P(o=.27,h=69.5,drip=.8)],'14 12 16 12'),
 ('Move','hurries on its root ends',[P(feet=1,lean=6,o=.18,sway=2,arm='hold',h=68),P(feet=.1,lean=5,o=.34,h=72,y=2,arm='hold'),P(feet=-1,lean=6,o=.18,sway=-1,arm='hold',h=68),P(feet=-.1,lean=5,o=.34,h=72,y=2,arm='hold')],'8 7 8 7'),
 ('Warning 1','shuts itself up tight',[P(o=.12,h=62,eye='cross',arm='hold',drip=.8),P(o=0,h=54,drip=.5,arm='hold',eye='cross'),P(o=-.04,h=47,drip=.3,arm='hold',eye='cross',lean=-4)],'7 8 16'),
 ('Attack 1','snaps open and drenches everything (the ink drops are a separate effect)',[P(o=.95,h=78,drip=.2,mouth='wail',eye='squint',arm='up',lean=5),P(o=1.04,h=76,drip=.5,mouth='wail',eye='squint',arm='up',lean=8,x=3),P(o=.62,h=70,drip=.9,mouth='o',eye='shut',arm='out')],'3 18 9'),
 ('Warning 2','takes a run up',[P(o=.42,h=62,lean=-9,x=-5,eye='cross',arm='out',mouth='flat'),P(o=.62,h=54,lean=-14,x=-8,eye='cross',arm='out',mouth='flat')],'8 14'),
 ('Attack 2','jumps on you and closes, like a candle snuffer',[P(o=.95,h=64,y=32,x=12,lean=12,drip=.4,eye='wide',mouth='o',arm='up'),P(o=.80,h=62,y=44,x=30,lean=4,drip=1.0,eye='wide',mouth='o',arm='up'),P(o=-.06,h=45,x=38,drip=.3,ink=.30,arm='hold',eye='cross',lean=2),P(o=.2,h=62,x=22,drip=.8,arm='wring')],'5 6 20 10'),
 ('Hit','blown inside out',[P(o=1.52,h=62,lean=-22,x=-9,drip=.4,eye='wide',mouth='wail',arm='fly',droop=-14,tear=1)],'28'),
 ('Held in time','',[HELD(P(o=1.04,h=76,drip=.5,mouth='wail',eye='squint',arm='up',lean=8,x=3))],'hold'),
 ('Staggered','cannot get its cap to go back',[P(o=1.50,h=58,lean=8,drip=.6,eye='squint',mouth='wob',arm='up',droop=8,sway=3),P(o=1.42,h=57,lean=-3,drip=.6,eye='squint',mouth='wob',arm='up',droop=-9,sway=-3)],'14 14'),
 ('Defeated','cries itself away',[P(o=.26,h=58,ink=.62,drip=2.2,eye='shut',mouth='wail',arm='cover',puddle=14,size=.80),P(o=.30,h=50,ink=1.05,drip=2.0,eye='shut',mouth='wob',arm='cover',puddle=26,size=.48,droop=14),P(size=0,nub=1,h=42,puddle=36,eye='wide',mouth='flat',arm='down',tear=0)],'9 12 hold')]
if __name__=='__main__': main('weeping-inkcap','Weeping Inkcap','Cave foe, fungus. Opens and shuts like an umbrella. # drawings.',inkcap,C,ROWS,rough='the ink drops still have to be drawn as an effect.',move=-1.2,fx=450,effects=[
    'Ring of ink drops thrown outward when the cap snaps open: Attack 1, drawing 1, falling through drawing 2.',
    'Ink splash and a flat blot on the ground where it lands shut: Attack 2, drawing 3.',
    'Ink blot on the hero who was hit, fading after a few seconds (both attacks).',
    'Single ink tears that fall from the hem and dry up: Idle and Staggered.',
    'Ink puddle that stays a moment after the drawing goes: Defeated, drawing 3.'])
