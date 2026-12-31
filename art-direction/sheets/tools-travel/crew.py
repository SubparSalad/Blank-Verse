"""People from the townspeople kit, posed for boats and carts. Install that kit first: sh ../tools-townspeople/setup.sh
person() gives a Buf like tk.shot(), so a rower or a driver can sit inside a boat or a coach with the right things in front of him."""
import sys; sys.path.insert(0,'scratch/w/folk')
import folk as fk, core as co, numpy as np, importlib
from tk import Buf,mix
_C={}
def cast(n):
    if not _C:
        for m in('cast1','cast2','cast3','cast4'): _C.update(importlib.import_module(m).CAST)
    return _C[n]
def person(ch,pose,size=(160,152),foot=(70,16)):
    F=fk.Fig(ch,pose); k={}
    def keep(img,al,Z,T): k.update(img=img.copy(),al=al.copy(),Z=Z.copy())
    co.render(F.S,fk.VIEW,stamps=[fk.stamp(F),keep]); return Buf(k['img'],k['al'],k['Z'],None,foot),F
def reach(ch,pose,tR=None,tL=None):
    """pose with the hands set on two points of the scene, measured from the person's feet (x right, y up, z to the viewer)"""
    p=dict(pose); p['held']=None; F=fk.Fig(ch,p); al=F.b.ua+F.b.fa
    for k,t,n in((1,tR,'hR'),(-1,tL,'hL')):
        if t is None: continue
        sh=F.C(0,F.b.tl,F.b.sw*k); v=F.Rp.T@(np.asarray(t,float)-sh)/al; p[n]=(v[0],v[1],v[2]*k)
    p['held']=pose.get('held'); return p
def board(b,ch,pose,at,nudge=0):
    """seat a person in b. at: the spot under their feet in scene coordinates"""
    P,F=person(ch,pose); x,y,z=b.px(at); return mix(b,P,int(round(x))-70,int(round(y))-(152-16),z+nudge)
