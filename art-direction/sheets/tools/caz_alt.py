"""Second version of Caz's two heavy swings: back turned in the wind-up, and a smear in place of the clean axe while it moves. The approved sheet in caz_acts.py is untouched."""
from caz_acts import *; import caz_acts as M; from PIL import ImageDraw,ImageFont; import sys,os
SM=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in '3a3236 6a6468 a8a4a2 e4dccb fffdf0'.split()],float)
def smear(full,body,w,piv,span,edge=(0,),sign=1,seed=3):
    """w: the clean axe. Its head becomes a crescent that trails back along the swing. piv: centre of the swing, span: degrees of trail"""
    H,W=w.shape[:2]; yy,xx=np.mgrid[:H,:W]; dx,dy=xx-piv[0],piv[1]-yy; r=np.hypot(dx,dy); a=np.degrees(np.arctan2(dy,dx)); m=w[...,3]>0; far=r[m].max(); inn=far*.60; head=m&(r>inn); lb,nl=nd.label(m&~head); szs=nd.sum(m,lb,range(1,nl+1)); m=m&~np.isin(lb,[i+1 for i,z in enumerate(szs) if z<12])
    lead=np.median(a[head]); lo,hi=np.percentile(a[head],[6,94]); lead=lo if sign>0 else hi; t=((a-lead)*sign-7*np.sin(np.clip((r-inn)/(far-inn),0,1)*np.pi))%360/span
    rng=np.random.default_rng(seed); u=(r-inn)/(far-inn); q=(t>=0)&(t<=1); ri=.02+.80*np.clip(t,0,1)**1.25; ro=1.0-.10*np.clip(t,0,1)**2; band=q&(u>=ri)&(u<=ro)
    v=np.clip((u-ri)/np.maximum(ro-ri,.02),0,1); lane=(r/1.0).astype(int); jt=t+rng.uniform(-.09,.09,400)[np.clip(lane,0,399)]; gap=rng.uniform(.45,1.25,400)[np.clip(lane,0,399)]; band&=t<gap   # the tail breaks into lines
    lev=np.where(v>.80,4,np.where(v>.55,3,np.where(v>.28,2,1)))-(jt>.34).astype(int)-(jt>.62).astype(int); lev=np.where((jt<.05)&(v>.3),4,lev); lev=np.clip(lev,0,4)
    out=np.zeros_like(w); keep=m&~head; out[keep]=w[keep]; out[band,:3]=SM[lev[band]]; am=band&(v<.16)&(jt<.55); out[am,:3]=np.array([[255,226,120],[245,138,28],[176,66,16]])[np.clip((jt[am]*5).astype(int),0,2)]; out[band,3]=255
    o=nd.binary_dilation(band)&~band&(t<.35)&(u>.5); out[o]=(34,22,28,255)
    f=body.copy(); front=out[...,3]>0; hidden=(body[...,3]>0)&band&(t>.55); front&=~hidden; f[front]=out[front]; out[hidden]=0; return f,body,out
from scipy import ndimage as nd
CHOP2=list(CHOP); SPLIT2=list(SPLIT)
CHOP2[1]=B((-5,34,0),(-15,6,6),(12,13,-6),(-13,67,-7),(-.72,.10,-.40),(-.25,.95,0),yaw=-42,hyaw=44,lean=-4,twist=-14,pL=10,gap=11,eR=(.3,-.8,.5),eL=(-.6,-.5,-.6),wind=(-6,3,3),face='angry')
SPLIT2[1]=B((-7,28,0),(-20,6,6),(10,6,-6),(-17,44,-6),(-.80,-.42,-.35),(-.42,.85,0),yaw=-48,hyaw=50,lean=14,twist=-12,gap=11,eR=(.2,-.7,.6),eL=(-.6,-.4,-.7),face='angry',wind=(-6,8,3))
def draw(sp,p,s=None):
    f,b,w=shot(sp,p,layers=True)
    return smear(f,b,w,*s) if s else (f,b,w)
SME={('c',2):((76,152-16-50),118),('s',3):((76,152-16-52),128)}
if __name__=='__main__':
    sp=Caz(); T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); X=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
    R=[('Chop, approved',CHOP,'4 10 4 20 4* 6',''),('Chop, second version',CHOP2,'4 10 4 20 4* 6','c'),('Hullsplitter, approved',SPLIT,'8 10 10 4 26 8* 6',''),('Hullsplitter, second version',SPLIT2,'8 10 10 4 26 8* 6','s')]
    out='scratch/w/s3/out/caz_alt'; os.makedirs(out+'/frames',exist_ok=True); L=Image.new('RGB',(2330,1400),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,20),'Caz, heavy swings, two versions',font=T(50),fill=sp.colour); y=100
    for n,P,tm,k in R:
        F=[draw(sp,p,SME.get((k,i))) for i,p in enumerate(P)]
        for i,(f,b,w) in enumerate(F):
            c=Image.fromarray(f).resize((320,304),0); L.paste(c,(30+i*320,y-4),c); d.text((50+i*320+60,y+290),tm.split()[i],font=X(20),fill=(110,80,62))
            if k: s=f"{'chop' if k=='c' else 'hullsplitter'}_{i+1}"; [Image.fromarray(q).save(f'{out}/frames/{s}{e}.png') for q,e in((f,''),(b,'_body'),(w,'_weapon'))]
        d.text((40,y),n,font=T(28),fill=(67,38,31)); y+=322
    L.crop((0,0,2330,y+10)).save(out+'/two_versions.png')
