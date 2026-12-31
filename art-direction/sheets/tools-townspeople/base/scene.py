"""Caz's new frames inside the approved battle: one still, and a short clip."""
import sys; sys.path[:0]=['scratch/w/src','scratch/w/s3']; import scenes as sc; from scenes import *; import subprocess, acts
def big(m):
    a=np.asarray(m).astype(float)/255; a=a.copy(); a[...,:3]=a[...,:3]*a[...,3:]*0+a[...,:3]; return np.repeat(np.repeat(a,2,0),2,1)
def pad(m): a=np.asarray(m); ys=np.flatnonzero(a[...,3].any(1)); return a[:ys.max()+1]
def battle_with(m,imp=True,dx=0,ui=True):
    """m: one frame (uint8 RGBA, ground point 70,16 from the bottom left)"""
    of=sc.fig; code=open('scratch/w/src/scenes.py').read(); code=code[code.index('def battle(ui=True):'):code.index("if __name__==")]
    mm=np.asarray(m); w=big(mm)
    sc.fig=lambda f,i,s,**k: w if f=='cazb' else of(f,i,s*(.75 if f!='crane' else 1),**k)
    dx+=40; cx=690+dx+ (mm.shape[1]//2-70)*2; code=code.replace('cz=(640,592)',f'cz=({cx//2*2},{592+32})')
    code=code.replace('reflect(a,Z,*cz,k=.35)','pass')
    if imp: code=code.replace('slash(a,686,460,96,196',f'slash(a,{690+dx+20},{592-66},{60},{124}').replace('bx,by=806,552',f'bx,by={690+dx+140},560').replace('burst(a,bx,by,104)','burst(a,bx,by,78)')
    else:
        i=code.index('    slash(a'); j=code.index('    over(a,layer(Z',i); code=code[:i]+code[j:]; i=code.index('    # wet sand'); j=code.index('    # the furnace'); code=code[:i]+code[j:]
    ns=dict(vars(sc)); ns['fig']=sc.fig; exec(code,ns); r=ns['battle'](ui); sc.fig=of; return img(r)
if __name__=='__main__':
    R={n:f for n,f,t in acts.ROWS}; m=acts.shot(R['Attack 1: overhead chop'][3]); im=battle_with(m); im.save('scratch/w/s3/out/battle.png'); print(im.size)
