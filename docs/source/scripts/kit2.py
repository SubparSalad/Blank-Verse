"""Extra interface pieces for the new example screens."""
from relight import *; import ui_hd as U
INK=U.INK
def cslip(x,y,w,h,t,tail,fs=25,amber=False):
    s=U.slip(x,y,w,h,t,tail,fs)
    return s if amber else s.replace('url(#amb)','url(#pap)').replace('#a85f1c','#b98a50').replace('font-weight="800" font-style="italic"','font-weight="700"').replace('#4a2412',INK)
def panel(x,y,w,h,c=40,inner=True):
    b=f'<g filter="url(#paper)"><path d="M{x} {y+3}Q{x+w*.5} {y-4} {x+w} {y+2}L{x+w+2} {y+h-3}Q{x+w*.45} {y+h+5} {x} {y+h}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.6"/></g>'
    if inner: b+=f'<rect x="{x+9}" y="{y+10}" width="{w-18}" height="{h-20}" fill="none" stroke="#b98a50" stroke-width="1.5" opacity=".8"/>'
    return b+(U.corners(x+4,y+5,w-8,h-10,c) if c else '')
def tx(x,y,t,fs=24,f='Aleg',w=700,c=INK,a='start',it=False,ls=0,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="{w}" font-size="{fs}" fill="{c}" text-anchor="{a}"{" font-style=%sitalic%s"%(chr(34),chr(34)) if it else ""} letter-spacing="{ls}" {extra}>{t}</text>'
def sc(x,y,t,fs=24,c=INK,a='start',w=800,ls=.4): return tx(x,y,t,fs,'AlegSC',w,c,a,False,ls)
def note(x,y,s=1.,c='#c4452f',st='#5a1f1c'): return f'<g transform="translate({x},{y}) scale({s})" fill="{c}" stroke="{st}" stroke-width="1.6"><use href="#nt" width="24" height="39"/></g>'
def key(x,y,t,w=None):
    w=w or 34+max(0,len(t)-1)*12
    return f'<g filter="url(#ds)"><rect x="{x}" y="{y}" width="{w}" height="32" rx="9" fill="#4b4358" stroke="#241c30" stroke-width="2"/><rect x="{x+4}" y="{y+3}" width="{w-8}" height="11" rx="5" fill="#fff" opacity=".18"/></g>'+tx(x+w/2,y+23,t,19,w=900,c='#fff3d6',a='middle')
def rule(x0,x1,y,c='#b98a50',o=.75): return f'<path d="M{x0} {y}H{x1}" stroke="{c}" stroke-width="1.5" opacity="{o}"/>'
def face(f,i,x,y,h,clip=None,flip=False,frame=True):
    """portrait cut-out with a paper edge"""
    p,(pw,ph)=U.pic(f,i); w=h*pw/ph; k=f'q{int(x)}{int(y)}'; st='drop-shadow(0 0 1.5px #fff4d6) drop-shadow(0 0 1.5px #fff4d6) drop-shadow(5px 5px 5px rgba(40,20,40,.45))' if frame else 'none'
    im=f'<image href="{p}" x="{0 if not flip else -w}" y="0" width="{w}" height="{h}" transform="translate({x},{y}){" scale(-1,1)" if flip else ""}" style="filter:{st}"/>'
    return (f'<clipPath id="{k}"><rect x="{clip[0]}" y="{clip[1]}" width="{clip[2]}" height="{clip[3]}"/></clipPath><g clip-path="url(#{k})">{im}</g>') if clip else im
