"""The open songbook every menu page is written in. Drawn as vector shapes over the paused, softened world."""
from kit2 import *
HERO={'caz':('Caz','#a5322f','cor'),'sev':('Severine','#2c4079','nav'),'zen':('Zenobia','#7a4a86','plm'),'bri':('Briska','#2f6b45','grn')}
DIM='#8a6244'; GRN='#2e7d4a'; RED='#b3362c'; AMB='#4a2412'
BD='''<defs>
<linearGradient id="pgL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f1dcb0"/><stop offset=".07" stop-color="#fbeecb"/><stop offset=".62" stop-color="#fff5da"/><stop offset=".86" stop-color="#f3dfb4"/><stop offset=".965" stop-color="#cfa974"/><stop offset="1" stop-color="#8f6640"/></linearGradient>
<linearGradient id="pgR" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#efd9ab"/><stop offset=".07" stop-color="#faecc8"/><stop offset=".66" stop-color="#fff5da"/><stop offset=".89" stop-color="#f6e4bb"/><stop offset=".975" stop-color="#d9b783"/><stop offset="1" stop-color="#a27a4d"/></linearGradient>
<linearGradient id="pgV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#a8713a" stop-opacity=".22"/></linearGradient>
<linearGradient id="lea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8c3a30"/><stop offset=".5" stop-color="#6b2527"/><stop offset="1" stop-color="#43161d"/></linearGradient>
<linearGradient id="plm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8e5c9b"/><stop offset="1" stop-color="#57336a"/></linearGradient>
<linearGradient id="grn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c8f5f"/><stop offset="1" stop-color="#255339"/></linearGradient>
<linearGradient id="bkm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8f2a2c"/><stop offset=".45" stop-color="#cf4b3c"/><stop offset="1" stop-color="#8a2629"/></linearGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9 .55" numOctaves="2" seed="5" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .48 0 0 0 0 .32 0 0 0 0 .16 0 0 0 .34 -.115" result="c"/><feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="3" seed="12" result="b"/><feColorMatrix in="b" type="matrix" values="0 0 0 0 .66 0 0 0 0 .42 0 0 0 0 .18 0 0 0 .75 -.33" result="bc"/><feMerge result="m"><feMergeNode in="SourceGraphic"/><feMergeNode in="bc"/><feMergeNode in="c"/></feMerge><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>
<filter id="lgr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="3" seed="2" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .08 0 0 0 0 .02 0 0 0 0 .03 0 0 0 1.5 -.62" result="c"/><feMerge result="m"><feMergeNode in="SourceGraphic"/><feMergeNode in="c"/></feMerge><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>
<filter id="bsh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="16" stdDeviation="18" flood-color="#0c0716" flood-opacity=".75"/></filter>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".08" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2"/></filter>
</defs>'''
X0,X1,Y0,Y1,MX=52,1196,46,664,624
def lid(x,y,s=.72): return f'<g transform="translate({x},{y}) scale({s})" filter="url(#ds)"><path d="M6 32C8 16 18 11 28 11S48 16 50 32Z" fill="url(#brs)" stroke="#4a2a18" stroke-width="2"/><rect x="3" y="31" width="50" height="7" rx="3.5" fill="#a9692b" stroke="#4a2a18" stroke-width="2"/><circle cx="28" cy="8" r="4.6" fill="#d9563f" stroke="#5a1f1c" stroke-width="1.8"/><path d="M14 25C16 19 20 17 25 16" stroke="#fff3cf" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".8"/></g>'
ICON={ # little ink drawings for the page markers, 24 square
'Party':'<circle cx="8.5" cy="8" r="4"/><path d="M2 21c0-6 3-8 6.500-8s6.500 2 6.500 8z"/><circle cx="17" cy="9" r="3.200"/><path d="M16.500 21h6c0-5-2-7.500-5.500-7.500"/>',
'Items':'<path d="M6 9h12l3 9c0 3-2 4-9 4s-9-1-9-4z"/><path d="M8 9c0-7 8-7 8 0" fill="none" stroke-width="2.400"/>',
'Flourishes':'<path d="M9.500 17V3c3 4 8 4 7 11-1-3-3-5-4.500-5v9c0 3-2.500 4.500-5 4.500S3.500 21 3.500 19s2.500-3 6-2z"/>',
'Equipment':'<path d="M8 2l4 3 4-3 6 5-3 5-2-1v11H7V11l-2 1-3-5z"/>',
'Orders':'<path d="M4 2h2.600v20H4z"/><path d="M7.500 3c5-2 7 3 14 0v10c-7 3-9-2-14 0z"/>',
'Songbook':'<path d="M12 5C9 3 5 3 2 4v15c3-1 7-1 10 1 3-2 7-2 10-1V4c-3-1-7-1-10 1z"/><path d="M12 5v15" stroke="#fff3d6" stroke-width="1.600"/>',
'Camp':'<path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-4 2.500-6.500C10 9 10.500 10 11 11c1-3 1.500-6 1-9z"/>',
'Options':'<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h9M17 18h3" fill="none" stroke-width="2.600" stroke-linecap="round"/><circle cx="15" cy="6" r="2.600"/><circle cx="9" cy="12" r="2.600"/><circle cx="15" cy="18" r="2.600"/>'}
def icon(n,x,y,s=1.,c=INK): return f'<g transform="translate({x},{y}) scale({s})" fill="{c}" stroke="{c}" stroke-width=".6" stroke-linejoin="round">{ICON[n]}</g>'
def book(cur=None,marks=True):
    """cover, page edges, two bowed pages, the gutter, the cloth marker and the eight page markers down the right side"""
    b=BD+f'<g filter="url(#bsh)"><path d="M{X0-22} {Y0-12}Q{X0-22} {Y0-18} {X0-14} {Y0-18}H{X1+14}Q{X1+22} {Y0-18} {X1+22} {Y0-12}V{Y1+22}Q{X1+22} {Y1+30} {X1+14} {Y1+30}H{X0-14}Q{X0-22} {Y1+30} {X0-22} {Y1+22}Z" fill="url(#lea)" stroke="#2a0d12" stroke-width="2.500" filter="url(#lgr)"/></g>'
    b+=f'<path d="M{X0-16} {Y0-12}H{X1+16}V{Y1+24}H{X0-16}Z" fill="none" stroke="#e0a04c" stroke-width="1.300" opacity=".55"/>'
    if marks:
        for i,n in enumerate(ICON):
            y=Y0+26+i*70; on=n==cur; w=74 if on else 60
            b+=f'<g filter="url(#ds)"><path d="M{X1-14} {y}h{w-8}q8 0 8 8v40q0 8 -8 8h-{w-8}z" fill="{"url(#amb)" if on else "#e2c794"}" stroke="#6b3f26" stroke-width="1.800"/></g>'+icon(n,X1-14+w-30-(4 if on else 0),y+17,.92,AMB if on else '#7a5636')
    for i in range(9,0,-1):   # the block of pages underneath
        o=i*1.5; b+=f'<path d="M{X0-o} {Y0+4}L{X0-o} {Y1+o}Q{MX-300} {Y1+o-6} {MX} {Y1+14+o*.4}Q{MX+300} {Y1+o-6} {X1+o} {Y1+o}L{X1+o} {Y0+4}Z" fill="{"#e9d2a2" if i%2 else "#cda96f"}" stroke="#9b7242" stroke-width=".5"/>'
    L=f'M{MX} {Y0+13}C{MX-60} {Y0-7} {MX-250} {Y0-5} {X0} {Y0}L{X0} {Y1}C{MX-250} {Y1-5} {MX-60} {Y1-7} {MX} {Y1+13}Z'; R=f'M{MX} {Y0+13}C{MX+60} {Y0-7} {MX+250} {Y0-5} {X1} {Y0}L{X1} {Y1}C{MX+250} {Y1-5} {MX+60} {Y1-7} {MX} {Y1+13}Z'
    for p,g in((L,'pgL'),(R,'pgR')): b+=f'<g filter="url(#grain)"><path d="{p}" fill="url(#{g})"/><path d="{p}" fill="url(#pgV)"/></g><path d="{p}" fill="none" stroke="#7a4f2b" stroke-width="1.500" opacity=".8"/>'
    b+=f'<path d="M{MX} {Y0+13}V{Y1+13}" stroke="#54331c" stroke-width="2.200" opacity=".75"/>'
    for x0,x1 in((X0+16,MX-34),(MX+34,X1-16)): b+=f'<path d="M{x0} {Y0+15}H{x1}V{Y1-17}H{x0}Z" fill="none" stroke="#b98a50" stroke-width="1.300" opacity=".55"/>'
    # cloth marker lying in the gutter
    q=f'M{MX-7} {Y0+4}C{MX-7} 200 {MX+4} 330 {MX+7} 470S{MX+16} 600 {MX+14} {Y1+40}l8 -9 7 11C{MX+31} 600 {MX+24} 540 {MX+21} 465S{MX+7} 200 {MX+7} {Y0+4}Z'
    b+=f'<path d="{q}" fill="#4a2a14" opacity=".45" filter="url(#soft)" transform="translate(5,5)"/><path d="{q}" fill="url(#bkm)" stroke="#5a171b" stroke-width="1.200"/><path d="M{MX-2} {Y0+6}C{MX-2} 200 {MX+9} 330 {MX+12} 470S{MX+21} 600 {MX+20} {Y1+30}" fill="none" stroke="#f08a6a" stroke-width="1.300" opacity=".55"/>'
    return b
def head(x0,x1,t,sub='',c=INK):
    """a page title over five music lines that run out to nothing on both sides"""
    m=(x0+x1)/2; w=len(t)*17.5+34
    s=''.join(f'<path d="M{x0} {Y0+34+i*7}H{x1}" stroke="url(#hl)" stroke-width="1.300"/>' for i in range(5))
    g=f'<linearGradient id="hl" gradientUnits="userSpaceOnUse" x1="{x0}" x2="{x1}" y1="0" y2="0"><stop offset="0" stop-color="#a5763f" stop-opacity="0"/><stop offset=".18" stop-color="#a5763f" stop-opacity=".6"/><stop offset="{.5-w/2/(x1-x0):.3f}" stop-color="#a5763f" stop-opacity=".55"/><stop offset="{.5-w/2/(x1-x0)+.03:.3f}" stop-color="#a5763f" stop-opacity="0"/><stop offset="{.5+w/2/(x1-x0)-.03:.3f}" stop-color="#a5763f" stop-opacity="0"/><stop offset="{.5+w/2/(x1-x0):.3f}" stop-color="#a5763f" stop-opacity=".55"/><stop offset=".82" stop-color="#a5763f" stop-opacity=".6"/><stop offset="1" stop-color="#a5763f" stop-opacity="0"/></linearGradient>'.replace('id="hl"',f'id="hl{int(x0)}"')
    return g+s.replace('#hl',f'#hl{int(x0)}')+sc(m,Y0+60,t,36,c,'middle',800,.8)+(tx(m,Y0+88,sub,19,c=DIM,a='middle',it=True,w=800) if sub else '')
def sel(x,y,w,h): return f'<g filter="url(#ds)"><path d="M{x} {y+2}Q{x+w/2} {y-2} {x+w} {y+1}L{x+w+1} {y+h-1}Q{x+w/2} {y+h+2} {x} {y+h}Z" fill="url(#amb)" stroke="#a5642a" stroke-width="1.600"/></g><path d="M{x+6} {y+5}H{x+w-6}" stroke="#fff1c4" stroke-width="1.600" opacity=".7"/>'
def dots(x0,x1,y): return f'<path d="M{x0} {y}H{x1}" stroke="#a5763f" stroke-width="2" stroke-dasharray="1.5 7" stroke-linecap="round" opacity=".6"/>' if x1>x0 else ''
def tw(t,fs,w=700,f='Aleg'):
    """measured width of a line of our own typeface"""
    from PIL import ImageFont; import glob
    k=(f,w,fs)
    if k not in _F:
        n='alegreya' if f=='Aleg' else 'alegreya-sc'; p=glob.glob(f'{U.F}ttf/{n}-{w}.ttf')[0]; _F[k]=ImageFont.truetype(p,int(fs*4))
    return _F[k].getlength(t.replace('&#160;',' '))/4
_F={}
def arrow(x,y,c='#a5763f',w=22): return f'<path d="M{x} {y}h{w}m-7 -6l8 6 -8 6" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
def verve(x,y,cost,s=.56,n=None,gap=17,c='#2f7fc4',st='#173e6d'):
    """a price in notes: 25 to a note, the last one part filled"""
    import math; n=n or math.ceil(cost/25); b=''
    for i in range(n):
        f=min(1,max(0,cost/25-i)); g=f'vv{int(x*10)}{int(y)}{i}'
        b+=f'<linearGradient id="{g}" x1="0" y1="1" x2="0" y2="0"><stop offset="{f}" stop-color="{c}"/><stop offset="{f}" stop-color="#ecd9ae"/></linearGradient><g transform="translate({x+i*gap},{y}) scale({s})" fill="url(#{g})" stroke="{st}" stroke-width="1.700"><use href="#nt" width="24" height="40"/></g>'
    return b
def blank(x,y,w,h,t,sub='portrait to come',fs=16):
    """an honest gap: a paper space with a name on it, where a portrait has not been painted"""
    r=8; return f'<g filter="url(#ds)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#e6cc98" stroke="#8a6244" stroke-width="1.500"/></g><rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="{r-3}" fill="none" stroke="#8a6244" stroke-width="1.500" stroke-dasharray="5 5" opacity=".75"/>'+''.join(tx(x+w/2,y+h/2+5+(i-(len(sub.split("|"))-1)/2)*fs*1.05,s,fs,c='#7a5636',a='middle',it=True,w=800) for i,s in enumerate(sub.split('|')))
def label(t): return ''
def sprite(f,i,x,y,scale,flip=False,sh=True):
    """a pixel figure standing on the page, square pixels kept"""
    s=fig(f,i,scale); s=s[:,::-1] if flip else s; im=img(s) if s.shape[-1]==3 else Image.fromarray((np.clip(s,0,1)*255+.5).astype('uint8'),'RGBA'); b=__import__('io').BytesIO(); im.save(b,'PNG'); h,w=s.shape[:2]
    e=f'<ellipse cx="{x}" cy="{y-3}" rx="{w*.42}" ry="{w*.075}" fill="#6b4326" opacity=".38" filter="url(#soft)"/>' if sh else ''
    return e+f'<image href="data:image/png;base64,{__import__("base64").b64encode(b.getvalue()).decode()}" x="{x-w/2:.0f}" y="{y-h}" width="{w}" height="{h}" style="image-rendering:pixelated"/>'
def pict(a,x,y,w,h,k='png'):
    """a finished picture (0..1 array) set into the page"""
    im=img(a).resize((w*2,h*2),Image.LANCZOS); b=__import__('io').BytesIO(); im.save(b,'PNG'); return f'<image href="data:image/png;base64,{__import__("base64").b64encode(b.getvalue()).decode()}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/>'
def world(a,dark=.62,blur=6,warm=(.30,.17,.06),tint=(.86,.80,1.0)):
    """the game, paused behind the book: out of focus, dimmed, with a little lamplight"""
    o=np.stack([nd.gaussian_filter(np.clip(a[...,i],0,1)**2.2,blur) for i in range(3)],-1)**(1/2.2)
    o=o*dark*np.array(tint); screen(o,(np.exp(-(((xx-640)/620)**2+((yy-380)/380)**2))*.9)[...,None]*np.array(warm)); vignette(o,.42); return o
def hints(items,x,y,gap=20):
    """right to left: key then what it does"""
    b=''; X=x
    for k,t in reversed(items):
        w=tw(t,20,700,'AlegSC'); X-=w; b+=sc(X,y+23,t,20,'#5c3a28',w=700); kw=34+max(0,len(k)-1)*12; X-=kw+8; b+=key(X,y,k); X-=gap
    return b
