"""Clean sketch sheet: Caz's few bold poses with silhouettes under them, and the size comparison."""
import sys; sys.path.insert(0,'scratch/w/src'); from hd import *; from PIL import ImageFont; import glob
O=P+'sk/'; ttf=None
from fontTools.ttLib import TTFont
def conv(n,w,st='normal'):
    f=TTFont(glob.glob(f'{P}fonts/fontsource-{n}-[0-9]*/package/files/{n}-latin-{w}-{st}.woff2')[0]); f.flavor=None; p=O+f'{n}{w}.ttf'; f.save(p); return p
SC,AL=conv('alegreya-sc',800),conv('alegreya',700); T=lambda s:ImageFont.truetype(SC,s); B=lambda s:ImageFont.truetype(AL,s)
def pieces(f):
    im=Image.open(P+f'gen/{f}.png'); a=np.asarray(im)[...,3]>100; l,n=nd.label(nd.binary_dilation(a,iterations=6)); R=[]
    for i,s in enumerate(nd.find_objects(l)):
        m=(l[s]==i+1)&a[s]
        if m.sum()<4000: continue
        c=np.asarray(im)[s].copy(); c[...,3]=np.where(m,255,0); R.append((s[0].stop>im.height*.6,s[1].start,Image.fromarray(c)))
    return [r[2] for r in sorted(R,key=lambda t:t[:2])]
def crisp(im,k):
    """onto the art's own coarse grid, then enlarged evenly"""
    a=np.asarray(im).astype('float32'); w,h=round(im.width*.33),round(im.height*.33); al=np.asarray(Image.fromarray(a[...,3]).resize((w,h),Image.BOX)); c=np.stack([np.asarray(Image.fromarray(a[...,i]*(a[...,3]>0)).resize((w,h),Image.BOX)) for i in range(3)],-1)*255/np.maximum(al,1)[...,None]
    o=np.dstack([np.clip(c,0,255),(al>127)*255]).astype('uint8'); return Image.fromarray(np.repeat(np.repeat(o,k,0),k,1))
if __name__=='__main__':
    ch,rn,cb=pieces('cazchop'),pieces('cazrun'),pieces('cazb'); print(len(ch),len(rn),len(cb),[c.size for c in ch])
    X=[('Ready',cb[0]),('Wind-up',ch[1]),('Drawn back',ch[2]),('Strike',ch[4]),('Impact',cb[1]),('Recover',ch[6]),('Run, reaching',rn[0]),('Run, pushing off',rn[7])]
    # sheets were drawn at different scales: match Caz's size
    for n,c in X: print(n,c.size)
    W_,H_=1920,1300; S=Image.new('RGB',(W_,H_),(240,230,206)); d=ImageDraw.Draw(S)
    d.text((60,34),'Caz: a few bold poses',font=T(54),fill=(150,46,38)); d.text((62,100),'Sketch sheet. Poses picked from drawings we already have. The dark shape shows whether each pose reads on its own.',font=B(26),fill=(90,62,48))
    for j,(n,c) in enumerate(X):
        k=2; s=crisp(c.resize((round(c.width*1.36),round(c.height*1.36)),Image.LANCZOS) if c not in (cb[0],cb[1]) else c,k)
        x=60+(j%4)*455+215; y=(560 if j<4 else 1130)
        sil=Image.new('RGBA',s.size,(66,44,60,255)); sil.putalpha(s.getchannel('A')); q=sil.resize((s.width*3//10,s.height*3//10),Image.LANCZOS)
        d.ellipse((x-150,y-14,x+150,y+16),fill=(222,208,176)); S.paste(s,(x-s.width//2,y-s.height),s); S.paste(q,(x+212-q.width,y+76-q.height+8),q)
        d.text((x-200,y+36),n,font=T(32),fill=(67,38,31))
    S.save(O+'caz_poses.png')
    a,b=(Image.open(O+f'size_{n}.png') for n in(100,75)); C=Image.new('RGB',(1280,1570),(240,230,206)); d=ImageDraw.Draw(C)
    for y,i,t in((0,a,'Heroes at the approved size'),(785,b,'Heroes at three quarters of that size')): d.text((24,y+10),t,font=T(38),fill=(67,38,31)); C.paste(i,(0,y+65))
    C.save(O+'size_compare.png')
