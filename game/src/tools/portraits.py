"""Placeholder portraits at the size the 1280x720 screen needs: 6 faces, 296x370 each, clean edges."""
import sys,os,port,numpy as np
from PIL import Image,ImageFilter
from multiprocessing import Pool
port.BIG=True; OUT=os.path.dirname(os.path.abspath(__file__))+'/../game/art/'; W,H=296,370
def one(k):
    S=Image.new('RGBA',(W*6,H))
    for i,e in enumerate(port.EX):
        a,b=[np.asarray(port.bust(k,e,c).resize((W-8,H-6),Image.LANCZOS)).astype(float) for c in((255,0,255),(0,255,0))]
        al=np.clip(1-np.abs(a-b).mean(-1)/255,0,1); rgb=np.clip((a-(1-al[...,None])*np.array([255,0,255]))/np.maximum(al[...,None],.05),0,255)
        im=Image.fromarray(np.dstack([rgb,al*255]).astype('uint8')); A=Image.new('L',(W,H)); A.paste(im.getchannel('A'),(4,6))
        rim=A.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8)); base=Image.new('RGBA',(W,H),(255,244,214,0)); base.putalpha(rim); base.alpha_composite(im,(4,6)); S.paste(base,(i*W,0))
    S.quantize(255,method=Image.FASTOCTREE,dither=0).save(OUT+'p_%s.png'%k); return k
if __name__=='__main__': print(len(Pool(4).map(one,sys.argv[1:] or list(port.L))))
