"""private look at effects at game size on the lit battle stage. Not a scene for anyone else."""
import sys, json, glob; from PIL import Image; import numpy as np; from fx import HERE, os
BG=[p for p in(HERE+'/../tools-foes/stage/bgstrand.png',HERE+'/../ref/stage/bgstrand.png') if os.path.exists(p)][0]
B='art-direction/sheets/'; FT=dict(caz=(70,16),severine=(84,16),zenobia=(84,20),briska=(76,16),evariste=(84,20),torquil=(84,20)); _g={}
def bg():
    i=Image.open(BG).convert('RGB'); return i if i.size==(640,360) else i.resize((640,360),Image.LANCZOS)
def hero(im,h,row,n,x,y,flip=False):
    f=Image.open(sorted(glob.glob(f'{B}{h}/frames/{row:02d}_*_{n}.png'))[0]).convert('RGBA'); a,b=FT[h]
    if flip: f=f.transpose(0); a=f.width-a
    im.paste(f,(x-a,y-f.height+b),f)
def fx(im,key,row,n,x,y,flip=False,dim=0):
    """row: part of the row's name"""
    d=HERE+'/out/'+key; g=_g.setdefault(key,json.load(open(d+'/grid.json'))); r=[r for r in g['rows'] if row.lower() in r['name'].lower()][0]; f=Image.open(f'{d}/frames/{r["frames"][n-1]}').convert('RGBA'); a,b=g['anchor']
    if flip: f=f.transpose(0); a=f.width-a
    if r['blend']=='add':
        b_=np.asarray(im).astype(int).copy(); q=np.zeros((360,640,4),int); X,Y=x-a,y-b; A=np.asarray(f); x0,y0=max(X,0),max(Y,0); x1,y1=min(X+f.width,640),min(Y+f.height,360); q[y0:y1,x0:x1]=A[y0-Y:y1-Y,x0-X:x1-X]; m=q[...,3]>0; b_[m]=np.clip(b_[m]+q[m][:,:3]*6//10,0,255); im.paste(Image.fromarray(b_.astype('uint8')))
    else: im.paste(f,(x-a,y-b),f)
def dim(im,k=.45): im.paste(Image.fromarray((np.asarray(im)*np.array([k*.9,k*.95,k*1.15])).clip(0,255).astype('uint8')))
def out(im,p,z=2): im.resize((640*z,360*z),0).save(p)
