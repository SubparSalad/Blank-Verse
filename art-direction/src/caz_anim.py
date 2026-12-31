"""Caz's animation frames: every frame cut from its sheet, lined up on one anchor and one ground line, then put on the game's pixel grid."""
from anim import *
import json
SC={'cazrun':.335}
def grid_frame(c,x,y,ax,gy,sc,box=(110,175,175,12),sat=1.1,sharp=.45):
    """box = pixels of the 640x360 world kept left, right, above and below the anchor"""
    l,r,u,d=box; w,h=l+r,u+d; big=np.zeros((round(h/sc),round(w/sc),4)); ox=round(l/sc)-ax+x; oy=round(u/sc)-gy+y; big[oy:oy+c.shape[0],ox:ox+c.shape[1]]=c/255.
    rs=lambda v:np.asarray(Image.fromarray(v.astype('float32')).resize((w,h),Image.HAMMING)); A=rs(big[...,3]); C=np.stack([rs(big[...,i]**2.2*big[...,3]) for i in range(3)],-1)/np.maximum(A,1e-3)[...,None]; C=np.clip(C,0,1)**(1/2.2)
    b=np.stack([nd.gaussian_filter(C[...,i]*A,.8) for i in range(3)],-1)/np.maximum(nd.gaussian_filter(A,.8),1e-3)[...,None]; C=C+(C-b)*sharp; q=C.mean(-1,keepdims=True); C=np.clip(q+(C-q)*sat,0,1); M=A>.5
    k,n=nd.label(M,np.ones((3,3)))
    for i in range(1,n+1):
        if (k==i).sum()<6: M[k==i]=False
    return np.dstack([C*M[...,None],M.astype(float)])
def poly(shape,pts):
    im=Image.new('L',shape[::-1]); ImageDraw.Draw(im).polygon(pts,fill=1); return np.asarray(im)>0
def trim(a):
    y,x=np.where(a[...,3]>100); return a[y.min():y.max()+1,x.min():x.max()+1],x.min(),y.min()
def main(a,xr):
    """keep only the connected figure standing between these columns"""
    l,n=nd.label(a[...,3]>100,np.ones((3,3))); k=np.bincount(l[:,xr[0]:xr[1]].ravel())[1:].argmax()+1; a=a.copy(); a[l!=k]=0; return a
def chop_cells():
    """the sheet's frames 6 and 7 touch: cut along the blade's edge, then give 7 back the boot the blade was hiding"""
    A=np.asarray(Image.open(P+'gen/cazchop.png').convert('RGBA')).copy(); z=lambda q:[(760+x/7,800+y/7) for x,y in q]
    edge=z([(640,415),(724,452),(784,512),(824,556),(856,620),(888,676),(908,780),(928,800),(924,900),(892,1016)]); left=poly(A.shape[:2],[(400,600),(800,600),(800,858)]+edge+[(edge[-1][0],1000),(400,1000)])
    S=A.copy(); S[~left]=0; S[poly(A.shape[:2],z([(742,905),(800,912),(832,972),(744,985)]))]=0; S[:600]=0
    T=A.copy(); T[left]=0; T[:600]=0; T=main(T,(980,1100)); S=main(S,(600,700))
    B=np.zeros_like(A); B[850:960,20+772:112+772]=A[850:960,20:112]; m=(T[...,3]<100)&(B[...,3]>100); T[m]=B[m]
    out=cells('cazchop'); C=[(c,x,y) for c,x,y in out if c.shape[1]<600]; six=trim(S); sev=trim(T); return C[:5]+[six,sev]+C[5:]
FEET=[107,498,930,1172,30,424,765,1175]   # what stays planted in each chop frame, in sheet pixels
CH=.345; STEP=round((245-173)*CH)          # world pixels gained by one chop
def face_x():
    from runlab import sheet,match
    R=sheet('cazrun'); A=sheet('cazchop'); q=R[150:225,285:345]; return match(A[190:340,200:340],q)[0]+200-107
def chop(): return [grid_frame(c,x,y,f,526 if i<4 else 946,CH) for i,((c,x,y),f) in enumerate(zip(chop_cells(),FEET))]
def run():
    fr=round(face_x()*CH/SC['cazrun']); face=[285,671,1025,1401,311,681,1040,1422]; ground=[474,474,477,474,934,934,938,943]   # frames 4 and 8 leave the ground
    return [grid_frame(c,x,y,fx-fr,g,SC['cazrun']) for (c,x,y),fx,g in zip(cells('cazrun'),face,ground)]
def strip(F,cols=4,k=2,bgc=(.47,.51,.59)):
    h,w=F[0].shape[:2]; R=[]
    for i in range(0,len(F),cols):
        R.append(np.concatenate([f[...,:3]*f[...,3:]+np.array(bgc)*(1-f[...,3:]) for f in F[i:i+cols]],1))
    return img(np.repeat(np.repeat(np.concatenate(R,0),k,0),k,1))
def gif(F,ms,fn,k=2,bgc=(.47,.51,.59)):
    P_=[strip([f],1,k,bgc).convert('P',palette=Image.ADAPTIVE,colors=200) for f in F]; P_[0].save(fn,save_all=True,append_images=P_[1:],duration=ms,loop=0)
if __name__=='__main__':
    R=run(); K=chop(); strip(K).save(P+'cz.png'); np.savez_compressed(P+'hd/caz_frames.npz',run=np.array(R),chop=np.array(K)); print(face_x(),R[0].shape,STEP)
