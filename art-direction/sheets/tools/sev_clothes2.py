from sev import *; import sev as _s
"""Severine's second set of clothes: her own, not the uniform. A sky-blue wrap coat with a full skirt that rises to a slit over the right leg, cream blouse, dark leggings, short leather boots, bare hands and one burnt-orange sash.
Head, hair, body sizes, spear and poses all come from sev.py. The skirt is real cloth: it hangs, is pushed by her legs and pulled by the wind of the pose, then held."""
SKY='262f5a 42568e 6886c0 92b1e1 c6dcf6'; INDIGO=Mat('10122a 1b2146 2c3668 455490 7384c0',bias=.08); LEGG=Mat('0f1026 1b2044 2d3565 47548c 7080b8',bias=.10)
BLOUSE=Mat('77707f a9a2a8 d6cec6 f4ecdc fffbf0',bias=.20); LINE=Mat('45456c 6f71a0 9a9ec8 c6cbe8',bias=.12); SASH=Mat('5a1f12 98380f cf6418 f09236 ffc877',bias=.08); HAND=Mat('7a3a34 b8705a e0a07a f6c69e ffe2c2',bias=.10)
LEATH=Mat('2b1611 55301d 87522d b57d45 deb277',bias=.06,gloss=.25); CUFF=Mat('5a3a26 936a42 c99f68 ecd09a',bias=.10); SOLE2=Mat('1a1012 2c1b18 46302a'); BRASS2=Mat('3a2412 7a4e18 c08c2c f0c95c fff3c0',gloss=.35,bias=.08)
def pbody(off):
    def f(l,loc,n,info):
        f_,u,r=loc[:,0],loc[:,1]+off,loc[:,2]; fr=f_>0
        out=5.2-(u-5.5)*.395; inn=.55+(u-16.8)*.34                      # the left side wraps over the right and closes at the right hip
        v=fr&(u>16.6)&(r>out)&(r<inn); b=fr&(np.abs(r-out)<.75); c=fr&(u>16.6)&(np.abs(r-inn)<.55)
        s=(~fr)&(np.abs(r)<.45)
        return (l-.14*s,[(v,BLOUSE),(b|c,INDIGO)])
    return f
CHEST2=Mat(SKY,bias=.06,pat=pbody(18.2)); WAIST2=Mat(SKY,bias=.06,pat=pbody(9.0)); COAT=Mat(SKY,bias=.06)
def pskirt(l,loc,N,info):
    if info is None: return l
    i=np.array(info); on=N@np.array([i[3][0],i[3][1],i[4][0]])>0; u,w=loc[:,0],loc[:,1]; ed=(u<.018)|(u>.982)
    return (l,[(~on,LINE),(on&((w>.87)|ed),INDIGO),(on&(w>.775)&(w<=.825)&~ed,BLOUSE)])
SKIRT2=Mat(SKY,bias=.07,pat=pskirt)
A0,A1=42,394; HEM=([42,60,100,150,200,250,300,340,372,394],[15,19.5,23.5,26,26,25,23,21,17.5,13])
def drape(q,o,Rb,Rp,legs,wd,braid=(),n=8,m=23):
    """cloth settled round the legs: they swing from standing to the pose and carry it with them"""
    an=np.linspace(A0,A1,m); rad=np.radians(an); L=np.interp(an,*HEM); fl=q['flare']; seat=q['kR'] is not None and q['kL'] is not None and abs(q['fR'][1]-q['fL'][1])<1 and q['lean']<20 and q['roll']==0
    if seat: L=L+np.interp(an,[42,75,105,255,285,394],[13,10,-9,-9,2,14]); lat=np.sin(rad)*6.8*np.interp(an,[42,90,110,250,270,394],[1,1,0,0,1,1]); lat=lat[None]*(1+1.15*(np.arange(n)/(n-1))[:,None])
    dn=-Rp[:,1]; t=np.arange(n)/(n-1); wd=wd*min(1,20/(np.linalg.norm(wd)+1e-6)); wd=wd+A(0,max(0,wd[1]-6)*.30,0)
    out=np.stack([Rp@A(math.cos(a),0,math.sin(a)) for a in rad]); lap=np.where(an>360,.9,0)
    root=np.stack([o+Rb@A((5.4+l_)*math.cos(a),-.4,(6.8+l_)*math.sin(a)) for a,l_ in zip(rad,lap)])
    X=root[None]+out[None]*(np.where((an<105)|(an>255),5.,1. if seat else 5.)[None]*(t**1.1)[:,None])[...,None]+dn[None,None]*(L[None]*t[:,None])[...,None]
    seg=(np.linalg.norm(X[1]-X[0],axis=1))[None]*np.ones((n-1,1)); full=root[None]+out[None]*(9.0*fl*t**1.05)[:,None,None]+dn[None,None]*(L[None]*t[:,None])[...,None]; wide=np.linalg.norm(full[:,1:]-full[:,:-1],axis=2)
    air=min(q['fR'][1],q['fL'][1])>30 and q['wind'][1]>5
    g=A(0,-.62*(.25 if air else 1),0); f=(g[None,None]*(.72+.55*t)[:,None,None]+out[None]*(np.where((an<105)|(an>255),.30,.0 if seat else .30)[None]*fl*(1-.35*t)[:,None])[...,None]+wd[None,None]*(.032*np.where(an>296,.40,1.)[None]*(1.12-.42*t)[:,None])[...,None]); f[0]=0
    J=[]
    for hip,kn,ank in legs: a,b=nrm(kn-hip),nrm(ank-kn); J.append((hip,np.linalg.norm(kn-hip),np.linalg.norm(ank-kn),a,b))
    def caps(s):
        r=[]
        for hip,l1,l2,a,b in J:
            a_=nrm(dn*(1-s)+a*s+1e-6); b_=nrm(dn*(1-s)+b*s+1e-6); k=hip+a_*l1; r+=[(hip-a_*1.5,k,6.2,4.9),(k,k+b_*l2,4.8,4.4)]
        if seat: h_=(J[0][0]+J[1][0])/2; r.append((h_,h_+(r[0][1]-r[0][0]+r[2][1]-r[2][0])/2,6.0,5.2))   # the lap between her thighs carries the cloth
        return r
    N_=54; old=None
    for it in range(N_):
        s=min(1,it/30); s=s*s*(3-2*s); C_=caps(s)
        if old is not None:                                           # cloth touching a leg travels with it
            mv=np.zeros_like(X); wt=np.zeros(X.shape[:2])
            for (a,b,r1,r2),(a2,b2,_1,_2) in zip(old,C_):
                ba=b-a; h=np.clip(((X-a)@ba)/(ba@ba),0,1); D=np.linalg.norm(X-(a+ba*h[...,None]),axis=2); k=(D<r1+(r2-r1)*h+1.5)&(wt==0); mv[k]=((a2-a)+((b2-a2)-ba)*h[...,None])[k]; wt[k]=1
            mv[0]=0; X=X+mv*.92
        old=C_; X=X+f*(1 if it<40 else .5)
        for _ in range(3):
            for a,b,r1,r2 in C_:
                ba=b-a; h=np.clip(((X-a)@ba)/(ba@ba),0,1); c=a+ba*h[...,None]; d=X-c; D=np.linalg.norm(d,axis=2); r=r1+(r2-r1)*h+.7; k=(D<r); k[0]=False; X=np.where(k[...,None],c+d/np.maximum(D,1e-3)[...,None]*r[...,None],X)
            d=X[:,1:]-X[:,:-1]; D=np.linalg.norm(d,axis=2); e=np.maximum(D-wide,0)/np.maximum(D,1e-3)*.5; e[0]=0; c=d*e[...,None]*(0 if seat else .7); X[:,:-1]+=c; X[:,1:]-=c
            X[0]=root
            for i in range(1,n): d=X[i]-X[i-1]; D=np.linalg.norm(d,axis=1); X[i]=X[i-1]+d*(np.minimum(1,seg[i-1]/np.maximum(D,1e-3)))[:,None]
            for b,e in braid:                                          # the braid lies on the outside of the skirt
                d=X[1:]-o; al=d@e; lim=(b-o)@e-3.1; near=np.linalg.norm((X[1:]-b)-((X[1:]-b)@e)[...,None]*e,axis=2)<3.6; k=near&(al>lim)&(al>0); X[1:]-=(e*((al-lim)*k)[...,None])
            X[...,1]=np.maximum(X[...,1],1.2)
            if seat: X=X+((lat-(X-o)@Rp[:,2])*np.where((an<105)|(an>255),1,.0)[None])[...,None]*Rp[:,2]; k=((X-o)@Rp[:,0]<5); X[...,1]=np.where(k,np.maximum(X[...,1],o[1]-9.5),X[...,1])
    # soft pleats
    h=np.gradient(X,axis=1); vv=np.gradient(X,axis=0); nn=np.cross(h,vv); nn/=np.linalg.norm(nn,axis=2)[...,None]+1e-6
    X=X+nn*((np.where(np.arange(m)%2,1,-1)*(.3 if seat else .62))[None]*(t**.8)[:,None])[...,None]; X[...,1]=np.maximum(X[...,1],1.1)
    return X,nn
def sheetcloth(S,P,r,m,k):
    g=S.grp(); n,c=P.shape[:2]
    for i in range(n-1):
        for j in range(c-1):
            a,b,d,e=P[i,j],P[i,j+1],P[i+1,j],P[i+1,j+1]; U=lambda u,w:(u/(c-1),w/(n-1))
            for tri,uv in(((a,b,d),(U(j,i),U(j+1,i),U(j,i+1))),((b,e,d),(U(j+1,i),U(j+1,i+1),U(j,i+1)))):
                nn=nrm(np.cross(tri[1]-tri[0],tri[2]-tri[0])) if tri[0] is a else nrm(np.cross(b-e,d-e)*-1); nn=VIEW@nn; S.tri(*tri,r,m,k,g,uv+((nn[0],nn[1]),(nn[2],0)))
    return g
def lboot(S,kn,ank,toe,pitch):
    """short boot, turned-down cuff at mid-calf"""
    d=kn-ank; b=S.grp(); S.cone(ank+d*.52,ank+d*.30,3.7,3.2,LEATH,1,b); S.cone(ank+d*.30,ank,3.2,2.7,LEATH,1,b); S.cone(ank+d*.60,ank+d*.46,4.35,3.95,CUFF)
    f=nrm(nrm(toe)*math.cos(math.radians(pitch))+A(0,math.sin(math.radians(pitch)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -nrm(toe); F=frame(f,up); P=lambda q:ank+F@np.asarray(q,float)
    S.cone(P((-.6,-1.6,0)),P((4.6,-3.2,0)),3.0,2.7,LEATH,1.4,b); S.cone(P((4.6,-3.3,0)),P((8.6,-4.1,0)),2.7,1.8,LEATH,1.0,b)
    S.box(P((-2.0,-4.6,0)),F,(1.3,1.6,1.8),.4,SOLE2); S.box(P((5.2,-5.6,0)),F,(3.7,.5,2.1),.4,SOLE2)
class Severine2(Severine):
    colour=(70,98,164)
    def leg(s,S,hip,ank,pole,toe,pitch,side):
        kn,ank=ik(hip,ank,s.thigh,s.shin,pole); g=S.grp(); S.cone(hip,kn,5.0,3.6,LEGG,2,g); S.cone(kn,ank+(kn-ank)*.3,3.6,2.9,LEGG,2,g); lboot(S,kn,ank,toe,pitch)
        S.legs=getattr(S,'legs',[])+[(hip,kn,ank)]
    def trunk(s,S,C,Rc,W,Rp,q):
        g=S.grp(); S.ell(W((0,.6,0)),Rp,(5.3,5.1,6.8),LEGG,2,g)
        g=S.grp(); S.ell(C((0,18.2,0)),Rc,s.chest,CHEST2,3,g); S.ell(C((-.2,9.0,0)),Rc,(4.4,7.0,5.1),WAIST2,3,g)
        S.cone(C((.1,23.6,0)),C((.7,27.0,0)),3.2,3.0,BLOUSE); S.cone(C((.75,27.6,0)),C((.9,28.4,0)),3.15,3.1,INDIGO)
    def lower(s,S,q,o,Rb,Rp,wd,W):
        D_=Scene(); hc=q['C']((1.0,34.2+s.neck,0))+q['Rh']@A(.6,0,0); Severine.head(s,D_,hc,q['Rh'],-wd[0]*.05,q); br=[]
        for i,(p,m_) in enumerate(zip(D_.p,D_.m)):
            if p[0]==1 and m_ is HAIR and abs(p[14]-(2.75-.0)*.80)<.75 and i>12:
                b=A(*p[19:22]); e=(b-o)-Rp[:,1]*((b-o)@Rp[:,1]); l=np.linalg.norm(e)
                if l>7 and -30<(b-o)@Rp[:,1]<1: br.append((b,e/l))
        X,nn=drape(q,o,Rb,Rp,S.legs,wd,br); sheetcloth(S,X,.5,SKIRT2,.35); m=X.shape[1]
        # sash: a broad band, a knot on the right hip and two short ends
        for y,r_ in((-.2,6.3),(1.7,6.05)): S.add(5,[*(o+Rb@A(0,y,0)),*Rb[:,0],*Rb[:,2],r_,1.35,.88],o+Rb@A(0,y,0),9.4,SASH)
        a=math.radians(66); kc=o+Rb@A(6.6*math.cos(a),.6,8.2*math.sin(a)); S.ell(kc,Rb,(2.0,1.9,2.0),SASH)
        P_=lambda a_,r: (lambda c_,j0,i0: ((1-(c_-j0))*((1-(r-i0))*X[i0,j0]+(r-i0)*X[i0+1,j0])+(c_-j0)*((1-(r-i0))*X[i0,j0+1]+(r-i0)*X[i0+1,j0+1])+nrm(nn[i0,j0]+nn[i0+1,j0+1])*1.7))((a_-A0)/(A1-A0)*(m-1),int((a_-A0)/(A1-A0)*(m-1)),int(r))
        for a1,L0 in((55,12.0),(73,7.2)):                             # the ends lie on the cloth and go where it goes
            S.chain([kc]+[P_(64+(a1-64)*u,max(.6,u*L0*7/21)) for u in(.4,.7,1)],[1.0,1.3,1.5,1.55],SASH,.3)
        # notebook in a leather case, riding on the skirt behind the hip
        j=int(round((128-A0)/(A1-A0)*(m-1))); c=X[1,j]*.4+X[2,j]*.6; d=nrm(X[2,j]-X[1,j]); nv=nrm(nn[1,j]); F=frame(nv,-d); S.box(c+nv*1.5,F,(1.5,3.3,2.8),.6,LEATH); S.box(c+nv*1.9-d*1.6,F,(1.5,1.6,3.0),.5,CUFF); S.box(c+nv*3.2-d*.3,F,(.5,.8,.8),.3,BRASS2)
    def arm(s,S,sh,el,w,a,side,Rc,op,q):
        d=nrm(w-el); u=nrm(el-sh); g=S.grp(); S.ell(sh,Rc,(3.5,3.6,3.4),COAT,2,g); S.cone(sh,el,3.1,2.7,COAT,2,g); S.cone(el,el+d*2.2,2.7,3.1,COAT,1.4,g); S.cone(el+d*2.4,el+d*3.6,3.35,3.5,INDIGO)
        S.cone(el+d*3,w-a*4.0,2.5,2.2,BLOUSE,1); S.cone(w-a*3.7,w-a*2.5,2.35,2.3,INDIGO); S.cone(w-a*2.6,w-a*1.2,1.9,1.9,HAND)
        openhand(S,w,a,A(0,1,.01),HAND) if op else fist(S,w,a,HAND,2.35)
# ---------------------------------------------------------------- the rows: the same poses as her first clothes
import sev_acts as _a, sev_styles as _b
class Floor:
    """Passes every shape on to the scene, but lays the spear's ribbon on the ground where it would hang through it."""
    def __init__(s,S): s.S=S
    def __getattr__(s,k): return getattr(s.S,k)
    def cloth(s,G,r,mat,*a):
        if mat is RIB:
            G=np.array(G,float); M=G[:,1].copy(); M[-1,1]=G[-1,0,1]+1.6; F=M.copy(); f=.9; dn=False
            for k in range(1,len(F)):
                v=M[k]-M[k-1]; F[k]=F[k-1]+v
                if F[k,1]<f:
                    dn=True; dy=F[k-1,1]-f; h=math.sqrt(max(np.linalg.norm(v)**2-dy*dy,.5)); F[k]=F[k-1]+A(-.90,0,.42)*h; F[k,1]=f+.7*(k%2)
            if dn:
                for k in range(len(F)):
                    w=A(1,0,.55) if F[k,1]>4 else A(.42,.55,.9)
                    for j in range(3): G[k,j]=F[k]+w*(j-1)*1.75
                G[...,1]=np.maximum(G[...,1],.5)
        return s.S.cloth(G,r,mat,*a)
def grip(p,g,d,gap,back):
    """the same pose with the spear held a little further out"""
    g,d=A(*g),nrm(A(*d)); q=dict(p); q.update(hR=tuple(g),hL=tuple(g+d*gap),wpn=(tuple(g),tuple(d),(-d[1],d[0],0),back)); return q
# six drawings where the shaft used to run through her head or chest
MEND=[(_a.RANKS,1,((0,54,15),(.95,.24,-.06),30,18)),(_a.SWEEP,3,((5,48,13),(.62,.42,-.62),20,20)),(_b.A21,1,((12,58,15),(.84,.54,-.12),20,28)),(_b.A21,2,((27,62,16),(.36,-.92,-.14),17,26)),(_b.AIR2,1,((21,76,14),(.07,-.97,-.22),17,17)),(_b.AIR2,2,((22,71,14),(.05,-.97,-.22),17,13))]
def _weapon(s,S,q,*k,**kw): Severine.weapon(s,Floor(S),q,*k,**kw)
Severine2.weapon=_weapon
def mended(rows):
    m={id(P[i]):grip(P[i],*k) for P,i,k in MEND}; return [(n.replace('her gloves','her cuffs').replace('the cape','the coat'),[m.get(id(p),p) for p in P],t) for n,P,t in rows]
BATTLE,TOWN,STYLE2,STYLE3=mended(_a.BATTLE),mended(_a.TOWN),mended(_b.STYLE2),mended(_b.STYLE3); ROWS=BATTLE+TOWN
OUT='scratch/w/s3/out/'
def make():
    import sheet; sp=Severine2(); nb=len(BATTLE)
    sheet.make(sp,ROWS,OUT+'sev','Severine',groups=[('Severine, second clothes, in battle',range(nb)),('Severine, second clothes, in town',range(nb,len(ROWS)))])
    sheet.make(sp,STYLE2,OUT+'sev_2','Severine style 2',groups=[('Severine, second clothes, style 2: trusting',range(len(STYLE2)))])
    sheet.make(sp,STYLE3,OUT+'sev_3','Severine style 3',groups=[('Severine, second clothes, style 3: together',range(len(STYLE3)))])
PAL=[('Hair','HAIR'),('Skin','FACE'),('Coat','COAT'),('Edges, hem, cuffs','INDIGO'),('Coat lining','LINE'),('Blouse','BLOUSE'),('Leggings','LEGG'),('Sash','SASH'),('Boots','LEATH'),('Boot tops','CUFF'),('Shaft','SHAFT'),('Spear head','BLADE'),('Ribbon','RIB'),('Amber','AMBER')]
NOTES=['Sky-blue wrap coat. The left side crosses over and closes at the right hip, with a dark blue edge.','The skirt of the coat is long behind and rises to a slit over the right leg. Dark blue hem with one thin cream line. It falls and flies like real cloth.','Pale violet lining, seen when the skirt opens.','Cream blouse at the neck and wrists. No gloves: her hands are bare.','One burnt-orange sash, knotted on the right hip, with two short ends. It is the only warm colour in the clothes.','A small leather notebook case on the sash behind the right hip.','Dark blue leggings. Short tan boots with a pale turned-down top.','No cape and no knee guards.','Head, hair, the long braid with its gold tip, body and spear are the same as in her first clothes. Straight back in every pose.']
def page(src,rep):
    c=open('scratch/w/s3/'+src).read()
    for x,y in rep: assert x in c,x; c=c.replace(x,y)
    exec(compile(c,src,'exec'),{'__name__':'page'})
def pages():
    import sys; sys.argv=['x','sev']
    page('handover.py',[("sm=importlib.import_module(cls.__module__)","sm=importlib.import_module('sev_clothes2'); sp=sm.Severine2(); M=type('M',(),dict(ready=staticmethod(M.ready),ROWS=sm.ROWS))"),("W,H=1960,2400;","INFO=dict(INFO,pal=sm.PAL,notes=sm.NOTES); W,H=1960,2400;"),("d.text((50,28),C,","d.text((50,28),'Severine, second clothes',")])
    page('stances.py',[("N[0]+', three fighting styles'","N[0]+', second clothes, three fighting styles'"),("L.paste(s,(x+(cw-s.width)//2,740-s.height),s)","L.paste(s,(x+(cw-s.width)//2-70,735-s.height),s)")])
if __name__=='__main__':
    import sys
    # Python would load this file twice under two names; use the imported one
    import sev_clothes2 as me; w=sys.argv[1:] or ['make','pages']
    if 'make' in w: me.make()
    if 'pages' in w: me.pages()
