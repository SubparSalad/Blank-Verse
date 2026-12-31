"""Placeholder battle stages, 640x360 world pixels tall: a far layer that drifts and a near layer the fight stands on. Flat vector shapes of our own."""
import random,sys
from PIL import Image
from uikit import shot,HERE
OUT=HERE+'/../game/art/bg/'
P=dict(beach=dict(sky=('#5f9fd0','#a9d3e8','#fbe6c0'),far='#7d9db8',mid='#5f7f9a',g=('#e2c892','#b9925c'),sea=1,st='#8d6a45',giant=1),
 field=dict(sky=('#5ba0d4','#aed8e6','#f3efcf'),far='#7fae9b',mid='#5d9068',g=('#a9b765','#6f8542'),st='#4d6a35',giant=1),
 border=dict(sky=('#44597e','#8b9bb0','#d8d2cc'),far='#6e7a94',mid='#4f5a72',g=('#a7a59c','#6d6c70'),st='#4b4a55',giant=0),
 amber=dict(sky=('#a4541f','#e79a43','#ffe4a0'),far='#b8682c',mid='#8a4420',g=('#e0a552','#94551f'),st='#6b3818',giant=1),
 knee=dict(sky=('#4d86bb','#9cc6de','#f2e3c4'),far='#8296a8',mid='#5f6d7c',g=('#b8aa93','#776a5c'),st='#4e443e',giant=0,plates=1),
 leg=dict(sky=('#1d1a26','#3a2f38','#6a4c3a'),far='#2e2831',mid='#4a3a34',g=('#8c6a48','#4c3828'),st='#2f2218',giant=0,gears=1))
def gear(x,y,r,c,n=12):
    import math; return f'<g fill="{c}" transform="translate({x:.0f},{y:.0f})"><circle r="{r}"/>'+''.join(f'<rect x="{-r*.13:.1f}" y="{-r*1.18:.1f}" width="{r*.26:.1f}" height="{r*.3:.1f}" transform="rotate({360*i/n})"/>' for i in range(n))+f'<circle r="{r*.62:.0f}" fill="#000" opacity=".22"/><circle r="{r*.2:.0f}" fill="#000" opacity=".35"/></g>'
def make(n,p):
    R=random.Random(n); H=206; s=''; a,b,c=p['sky']
    s+=f'<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient><filter id="s"><feGaussianBlur stdDeviation="5"/></filter><rect width="1100" height="360" fill="url(#k)"/>'
    if not p.get('gears'):
        for _ in range(7):
            x,y,z=R.uniform(0,1100),R.uniform(25,130),R.uniform(16,40); puffs=[(x+R.uniform(-2.4,2.4)*z,y+R.uniform(-.5,.1)*z,z*R.uniform(.5,1)) for _ in range(9)]
            s+=f'<g opacity=".9">'+''.join(f'<circle cx="{u:.0f}" cy="{v+4:.0f}" r="{r:.0f}" fill="{b}"/>' for u,v,r in puffs)+''.join(f'<circle cx="{u-2:.0f}" cy="{v:.0f}" r="{r*.88:.0f}" fill="#fff8e8" opacity=".85"/>' for u,v,r in puffs)+f'</g>'
    def ridge(y,h,col,step):
        q=f'M-10 {H+4}'; x=-10
        while x<1130: q+=f' Q{x+step/2} {y-R.uniform(.2,1)*h:.0f} {x+step} {y-R.uniform(0,.3)*h:.0f}'; x+=step
        return f'<path d="{q}V{H+4}Z" fill="{col}"/>'
    s+=ridge(180,70,p['far'],150)
    if p['giant']: s+=f'<g fill="{p["mid"]}" opacity=".75"><path d="M690 206L700 120C690 96 700 70 728 64C730 44 762 44 764 64C796 70 806 98 794 122L806 206H772L760 150H740L728 206Z"/><path d="M800 110L842 158L834 166L792 128Z"/><path d="M250 206C262 176 300 170 330 182C340 160 384 158 396 184L420 206Z"/></g>'
    if p.get('gears'): s+=''.join(gear(R.uniform(0,1100),R.uniform(20,190),R.uniform(24,70),R.choice((p['far'],p['mid'])),R.choice((10,12,16))) for _ in range(16))+''.join(f'<rect x="{x}" width="16" height="360" fill="{p["mid"]}"/>' for x in range(60,1100,210))
    s+=ridge(200,34,p['mid'],90)
    if p.get('sea'): s+=f'<rect y="172" width="1100" height="40" fill="#4f9fbc"/><rect y="172" width="1100" height="2" fill="#dff3ee"/>'+''.join(f'<rect x="{R.uniform(0,1090):.0f}" y="{R.uniform(176,204):.0f}" width="{R.uniform(8,50):.0f}" height="1.4" fill="#d8f1ee" opacity=".7"/>' for _ in range(90))
    shot('f_'+n,1100,360,s).convert('RGB').quantize(128,dither=0).save(OUT+f'bt_{n}_far.png')
    g1,g2=p['g']; s=f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g1}"/><stop offset="1" stop-color="{g2}"/></linearGradient><path d="M0 {H}'+''.join(f'Q{x+40} {H+R.uniform(-5,3):.0f} {x+80} {H+R.uniform(-2,2):.0f}' for x in range(0,1600,80))+f'V360H0Z" fill="url(#g)"/>'
    for _ in range(420):
        t=R.random()**.7; y=H+4+t*150; w=(6+t*46)*R.uniform(.5,1.4); s+=f'<ellipse cx="{R.uniform(0,1600):.0f}" cy="{y:.0f}" rx="{w:.0f}" ry="{.6+t*1.8:.1f}" fill="{R.choice((g2,p["st"],"#fff4d0"))}" opacity="{R.uniform(.08,.3):.2f}"/>'
    if p.get('plates') or p.get('gears'):
        for x in range(-1600,3200,120): s+=f'<path d="M{800+(x-800)*.55:.0f} {H}L{x} 360" stroke="{p["st"]}" stroke-width="2" opacity=".4"/>'
        for y in (214,232,262,308): s+=f'<path d="M0 {y}H1600" stroke="{p["st"]}" stroke-width="2" opacity=".35"/>'
    for _ in range(46):   # stones or tufts, behind the line and in front of it
        x=R.uniform(0,1600); fr=R.random()<.35; y=R.uniform(322,350) if fr else R.uniform(H,226); z=R.uniform(9,20) if fr else R.uniform(4,11)
        if n in('field',) : s+=f'<path d="M{x-z:.0f} {y:.0f}L{x-z*.6:.0f} {y-z*1.3:.0f}L{x-z*.1:.0f} {y-2:.0f}L{x+z*.2:.0f} {y-z*1.7:.0f}L{x+z*.5:.0f} {y-2:.0f}L{x+z:.0f} {y-z:.0f}L{x+z:.0f} {y:.0f}Z" fill="{p["st"]}"/>'
        else: s+=f'<path d="M{x-z*1.4:.0f} {y:.0f}L{x-z:.0f} {y-z*.8:.0f}L{x:.0f} {y-z:.0f}L{x+z*1.1:.0f} {y-z*.6:.0f}L{x+z*1.5:.0f} {y:.0f}Z" fill="{p["st"]}"/><path d="M{x-z:.0f} {y-z*.8:.0f}L{x:.0f} {y-z:.0f}L{x+z*.3:.0f} {y-z*.5:.0f}L{x-z*.9:.0f} {y-z*.3:.0f}Z" fill="#fff0cc" opacity=".38"/>'
    im=shot('n_'+n,1600,360,s); im.quantize(200,method=Image.FASTOCTREE,dither=0).save(OUT+f'bt_{n}.png')
if __name__=='__main__': [make(n,P[n]) for n in sys.argv[1:] or P]
