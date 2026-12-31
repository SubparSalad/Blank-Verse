"""Interface art, drawn as vector shapes at 1280x720 and rendered with a transparent background."""
import sys; sys.path.insert(0,'scratch/w/src')
import base64,subprocess,io
from hd import *
F='scratch/w/fonts/'
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
def font(n,fam,w,st='normal'): 
    import glob; p=glob.glob(f'{F}fontsource-{n}-[0-9]*/package/files/{n}-latin-{w}-{st}.woff2')[0]
    return f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b64(p)})}}"
FONTS=font('alegreya','Aleg',700)+font('alegreya','Aleg',800,'italic')+font('alegreya','Aleg',900,'italic')+font('alegreya','Aleg',900)+font('alegreya-sc','AlegSC',800)+font('alegreya-sc','AlegSC',700)
def pic(f,i,box=None):
    im=src(f,i); im=im.crop(box) if box else im; b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),im.size
DEFS='''<defs>
<linearGradient id="pap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6dc"/><stop offset=".55" stop-color="#f8e9c6"/><stop offset="1" stop-color="#ecd4a4"/></linearGradient>
<linearGradient id="amb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd98a"/><stop offset="1" stop-color="#efa544"/></linearGradient>
<linearGradient id="cor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9563f"/><stop offset="1" stop-color="#a5322f"/></linearGradient>
<linearGradient id="nav" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46609c"/><stop offset="1" stop-color="#27396b"/></linearGradient>
<linearGradient id="hp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb35c"/><stop offset=".5" stop-color="#ea6a3c"/><stop offset="1" stop-color="#b93a31"/></linearGradient>
<linearGradient id="brs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe2a0"/><stop offset=".45" stop-color="#cf9a45"/><stop offset="1" stop-color="#7d5124"/></linearGradient>
<linearGradient id="num" x1="0" y1="0" x2="0" y2="1"><stop offset=".15" stop-color="#fffef0"/><stop offset=".55" stop-color="#ffdf7e"/><stop offset=".9" stop-color="#ff9238"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="paper" x="-3%" y="-10%" width="106%" height="125%"><feTurbulence type="fractalNoise" baseFrequency=".035 .06" numOctaves="3" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".02 .5" numOctaves="2" seed="3" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 .55 0 0 0 0 .38 0 0 0 0 .2 0 0 0 .32 -.10" result="gc"/><feComposite in="gc" in2="d" operator="in" result="gg"/><feMerge result="m"><feMergeNode in="d"/><feMergeNode in="gg"/></feMerge><feDropShadow in="m" dx="0" dy="6" stdDeviation="6" flood-color="#1a1430" flood-opacity=".45"/></filter>
<filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#1a1430" flood-opacity=".5"/></filter>
<symbol id="nt" viewBox="0 0 24 40" overflow="visible"><path d="M15.4 27.5V4.2c3.6 4.6 8.2 5.4 6.2 13-1-4.2-3.4-5.6-4.2-5.8v18.4c0 4-4 7.2-8.6 7.2C5 37 2.4 34.8 2.4 32c0-3.6 4-6.6 8.4-6.6 1.8 0 3.4.4 4.6 1.2z"/></symbol>
<symbol id="cv" viewBox="0 0 70 70" overflow="visible"><path d="M4 66V22C4 10 12 4 22 4h44" fill="none" stroke="#7a4a2c" stroke-width="2.4"/><path d="M11 40c0-16 9-28 26-28 8 0 12 5 12 10 0 6-5 9-9 9-4 0-7-3-7-6 0-3 2-5 5-5" fill="none" stroke="#b5702f" stroke-width="2.4" stroke-linecap="round"/><path d="M11 40c-2 5-1 9 3 12M49 12c5-3 9-3 12 0" fill="none" stroke="#b5702f" stroke-width="2.2" stroke-linecap="round"/><circle cx="4" cy="4" r="4.6" fill="url(#brs)" stroke="#5a3420" stroke-width="1.4"/></symbol>
</defs>'''
def corners(x,y,w,h,s=46):
    return ''.join(f'<g transform="translate({X},{Y}) scale({a},{b})"><use href="#cv" width="{s}" height="{s}"/></g>' for X,Y,a,b in((x,y,1,1),(x+w,y,-1,1),(x,y+h,1,-1),(x+w,y+h,-1,-1)))
def staff(x0,x1,y,g,op=.35,w=1.3): return ''.join(f'<line x1="{x0}" x2="{x1}" y1="{y+i*g}" y2="{y+i*g}" stroke="#a5763f" stroke-width="{w}" opacity="{op}"/>' for i in range(5))
def ribbon(x,y,t,fill,w,fs=26,h=38):
    return f'<g filter="url(#ds)"><path d="M{x-14} {y+7}h28v{h}h-28l10-{h/2}z" fill="#5f2224"/><path d="M{x+w+14} {y+7}h-28v{h}h28l-10-{h/2}z" fill="#5f2224"/><path d="M{x} {y}h{w}v{h}h-{w}z" fill="url(#{fill})" stroke="#4a2020" stroke-width="1.6"/><path d="M{x+4} {y+4}h{w-8}M{x+4} {y+h-4}h{w-8}" stroke="#ffe0a4" stroke-width="1.2" opacity=".75"/></g><text x="{x+w/2}" y="{y+h*.71}" text-anchor="middle" font-family="AlegSC" font-weight="800" font-size="{fs}" fill="#fff3d6" letter-spacing=".8" stroke="#4a1a1a" stroke-width="3" paint-order="stroke">{t}</text>'
INK='#43261f'
def slip(x,y,w,h,t,tail,fs=25):
    """amber slip: the talking weapon's own voice"""
    tx,ty=tail; return f'<g filter="url(#paper)"><path d="M{x+10} {y}H{x+w-10}L{x+w} {y+10}V{y+h-10}L{x+w-10} {y+h}H{tx+15}L{ty and tx-16} {ty}L{tx-9} {y+h}H{x+10}L{x} {y+h-10}V{y+10}Z" fill="url(#amb)" stroke="#7a4218" stroke-width="2.4"/></g><path d="M{x+12} {y+7}H{x+w-12}M{x+12} {y+h-7}H{x+w-12}" stroke="#a85f1c" stroke-width="1.3" opacity=".7"/><text x="{x+w/2}" y="{y+h*.5+fs*.31}" text-anchor="middle" font-family="Aleg" font-weight="800" font-style="italic" font-size="{fs}" fill="#4a2412">{t}</text>'
def render(body,name):
    open(f'{P}ui/{name}.html','w').write(f'<html><meta charset="utf-8"><style>{FONTS} body{{margin:0;background:transparent}}</style><body><svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">{DEFS}{body}</svg></body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--hide-scrollbars','--default-background-color=00000000','--window-size=1280,720','--virtual-time-budget=3000',f'--screenshot={P}ui/{name}.png',f'file://{P}ui/{name}.html'],check=True,capture_output=True,timeout=90)
    return np.asarray(Image.open(f'{P}ui/{name}.png').convert('RGBA')).astype(float)/255
def talk_ui():
    x,y,w,h=250,556,980,138; p,(pw,ph)=pic('cazp',2); H1=372; W1=H1*pw/ph
    b=f'<g filter="url(#paper)"><path d="M{x-120} {y+4}Q{x+w*.4} {y-5} {x+w} {y+2}L{x+w+4} {y+h-3}Q{x+w*.5} {y+h+7} {x-120} {y+h}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.6"/></g>'
    b+=f'<rect x="{x-108}" y="{y+11}" width="{w+101}" height="{h-21}" fill="none" stroke="#b98a50" stroke-width="1.5" opacity=".8"/>'
    b+=f'<g mask="none">{staff(x+130,x+w-24,y+88,8,.33)}</g>'+corners(x-114,y+5,w+113,h-9)
    b+=f'<image href="{p}" x="-2" y="{720-H1+6}" width="{W1}" height="{H1}" style="filter:drop-shadow(0 0 1.5px #fff4d6) drop-shadow(0 0 1.5px #fff4d6) drop-shadow(5px 5px 5px rgba(40,20,40,.45))"/>'
    b+=ribbon(x+56,y-21,'Caz','cor',104)
    b+=f'<text x="{x+76}" y="{y+66}" font-family="Aleg" font-weight="700" font-size="35" fill="{INK}">I looked up.</text>'
    b+=f'<g transform="translate({x+w-62},{y+86})" fill="#c4452f" stroke="#5a1f1c" stroke-width="1.6"><use href="#nt" width="25" height="40"/></g>'
    b+=slip(402,268,262,52,'Lad. Don’t look up.',(508,343))
    return render(b,'talk')
def bar(x,y,w,h,f,tail=.0):
    return f'<rect x="{x-2.5}" y="{y-2.5}" width="{w+5}" height="{h+5}" rx="{h/2+2}" fill="#4a2a22"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#8d6a55"/><rect x="{x}" y="{y}" width="{w*(f+tail)}" height="{h}" rx="{h/2}" fill="#fff0c0"/><rect x="{x}" y="{y}" width="{w*f}" height="{h}" rx="{h/2}" fill="url(#hp)"/><rect x="{x+4}" y="{y+1.6}" width="{max(0,w*f-8)}" height="{h*.26}" rx="1.5" fill="#fff" opacity=".55"/>'
def num(x,y,t,fs,rot=0,fill='url(#num)',st='#5e1a1c'):
    return f'<g transform="translate({x},{y}) rotate({rot})"><text text-anchor="middle" font-family="Aleg" font-weight="900" font-style="italic" font-size="{fs}" stroke="#2a1026" stroke-opacity=".55" stroke-width="{fs*.26}" stroke-linejoin="round" y="3">{t}</text><text text-anchor="middle" font-family="Aleg" font-weight="900" font-style="italic" font-size="{fs}" fill="{fill}" stroke="{st}" stroke-width="{fs*.17}" stroke-linejoin="round" paint-order="stroke">{t}</text></g>'
def battle_ui(boss=.62,tail=.07,kept=7,hit=True,say=True,name='battle'):
    y=628; b=f'<g filter="url(#paper)"><path d="M-20 {y+6}Q320 {y-6} 640 {y+4}T1300 {y+2}V750H-20Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.6"/></g><path d="M-10 {y+13}Q320 {y+1} 640 {y+11}T1290 {y+9}" fill="none" stroke="#b98a50" stroke-width="1.5"/>'
    b+=staff(0,1280,y+27,13,.26)
    for x,(f,i),nm,rf,hp,mx,v,lead in((20,('cazp',0),'Caz','cor',212,260,3.4,1),(452,('sevp',0),'Severine','nav',188,231,2.0,0)):
        p,(pw,ph)=pic(f,i); H1=164 if f=='cazp' else 178; W1=H1*pw/ph; k=f'c{x}'
        b+=f'<clipPath id="{k}"><path d="M{x-14} 480H{x+150}V720H{x-14}Z"/></clipPath><g clip-path="url(#{k})"><image href="{p}" x="{x+(0 if lead else -4)}" y="{582 if lead else 578}" width="{W1}" height="{H1}" style="filter:drop-shadow(0 0 1.4px #fff4d6) drop-shadow(0 0 1.4px #fff4d6) drop-shadow(4px 3px 4px rgba(40,20,40,.4))"/></g>'
        X=x+146; b+=f'<text x="{X}" y="{y+37}" font-family="AlegSC" font-weight="800" font-size="27" fill="{"#a5322f" if lead else "#2c4079"}">{nm}</text>'
        b+=f'<text x="{X}" y="{y+76}" font-family="Aleg" font-weight="900" font-size="34" fill="{INK}">{hp}<tspan font-size="18" font-weight="700" fill="#8a6244" dx="5">/ {mx}</tspan></text>'+bar(X+134,y+60,118,11,hp/mx)
        for n in range(4):
            f_=min(1,max(0,v-n)); nx=X+136+n*29; g=f'v{x}{n}'
            b+=f'<linearGradient id="{g}" x1="0" y1="1" x2="0" y2="0"><stop offset="{f_}" stop-color="#2f7fc4"/><stop offset="{f_}" stop-color="#dcc296"/></linearGradient><g transform="translate({nx},{y+12-(n%2)*4})" fill="url(#{g})" stroke="{"#173e6d" if f_>0 else "#a98a5e"}" stroke-width="1.5"><use href="#nt" width="23" height="38"/></g>'
    # what the next press does
    X=930; b+=f'<g filter="url(#ds)"><rect x="{X}" y="{y+25}" width="54" height="36" rx="10" fill="#4b4358" stroke="#241c30" stroke-width="2"/><rect x="{X+4}" y="{y+28}" width="46" height="13" rx="6" fill="#fff" opacity=".18"/></g><text x="{X+27}" y="{y+50}" text-anchor="middle" font-family="Aleg" font-weight="900" font-size="21" fill="#fff3d6">R1</text>'
    b+=f'<text x="{X+68}" y="{y+52}" font-family="AlegSC" font-weight="800" font-size="27" fill="{INK}">Let Go</text><text x="{X+162}" y="{y+51}" font-family="Aleg" font-weight="700" font-size="20" fill="#8a6244">{kept} Kept hits</text>'
    # boss plate
    b+=f'<g filter="url(#paper)"><path d="M826 22H1254L1262 34V72L1254 84H826L818 72V34Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.4"/></g><text x="838" y="53" font-family="AlegSC" font-weight="800" font-size="27" fill="{INK}">The Crane</text>'+bar(840,63,402,10,boss,tail)
    if hit: b+=num(958,508,'148',88,-5)
    if say: b+=slip(430,284,196,48,'One more, lad!',(592,366),24)
    return render(b,name)
if __name__=='__main__':
    a=talk_ui(); b=battle_ui(); print(a[...,3].mean(),b[...,3].mean())
