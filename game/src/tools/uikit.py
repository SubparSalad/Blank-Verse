"""Interface pieces for the 1280x720 look: vector shapes rendered with Chrome, then cut into PNGs. Our own art, no outside pictures."""
import subprocess,os,sys,re
from PIL import Image
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../game/art/ui/'; FN=HERE+'/../game/fonts/'; TMP='scratch/uikit/'; os.makedirs(OUT,exist_ok=True); os.makedirs(TMP,exist_ok=True)
FONTS=''.join(f"@font-face{{font-family:'{f}';font-weight:{w};font-style:{s};src:url(file://{os.path.abspath(FN+n)}.ttf)}}" for f,w,s,n in(('Aleg',700,'normal','text'),('Aleg',800,'italic','ital'),('Aleg',900,'italic','num'),('Aleg',900,'normal','bold'),('AlegSC',800,'normal','caps')))
DEFS=open(HERE+'/uikit_defs.svg').read()
def shot(name,w,h,body):
    open(f'{TMP}{name}.html','w').write(f'<html><meta charset="utf-8"><style>{FONTS} body{{margin:0;background:transparent}}</style><body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg></body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--default-background-color=00000000',f'--window-size={w},{h}','--virtual-time-budget=2000',f'--screenshot={TMP}{name}.png',f'file://{TMP}{name}.html'],check=True,capture_output=True,timeout=90)
    return Image.open(f'{TMP}{name}.png').convert('RGBA')
def corners(x,y,w,h,s=46):
    return ''.join(f'<g transform="translate({X},{Y}) scale({a},{b})"><use href="#cv" width="{s}" height="{s}"/></g>' for X,Y,a,b in((x,y,1,1),(x+w,y,-1,1),(x,y+h,1,-1),(x+w,y+h,-1,-1)))
def staff(x0,x1,y,g,op=.35,w=1.3): return ''.join(f'<line x1="{x0}" x2="{x1}" y1="{y+i*g}" y2="{y+i*g}" stroke="#a5763f" stroke-width="{w}" opacity="{op}"/>' for i in range(5))
def paper(x,y,w,h,fill='pap',st='#6b3f26',c=8): return f'<g filter="url(#paper)"><path d="M{x+c} {y}H{x+w-c}L{x+w} {y+c}V{y+h-c}L{x+w-c} {y+h}H{x+c}L{x} {y+h-c}V{y+c}Z" fill="url(#{fill})" stroke="{st}" stroke-width="2.4"/></g>'
def kit():
    b=''; C={}
    def add(n,x,y,w,h,s): nonlocal b; b+=f'<g transform="translate({x},{y})">{s}</g>'; C[n]=(x,y,x+w,y+h)
    # nine-patch papers: 16 px clear edge all round for the shadow
    add('big',0,0,632,392,paper(16,16,600,360)+f'<rect x="26" y="26" width="580" height="340" fill="none" stroke="#b98a50" stroke-width="1.4" opacity=".75"/>'+corners(21,21,590,350,40))
    add('card',640,0,332,152,paper(16,16,300,120))
    add('amber',640,160,332,152,paper(16,16,300,120,'amb','#7a4218')+'<path d="M28 24H304M28 128H304" stroke="#a85f1c" stroke-width="1.3" opacity=".7"/>')
    add('tail',984,0,48,72,'<path d="M8 12L4 60L34 12Z" fill="#efa544"/><path d="M8 11L4 60L34 11" fill="none" stroke="#7a4218" stroke-width="2.4" stroke-linejoin="round"/>')
    add('tailp',1040,0,48,72,'<path d="M8 12L4 60L34 12Z" fill="#ecd4a4"/><path d="M8 11L4 60L34 11" fill="none" stroke="#6b3f26" stroke-width="2.4" stroke-linejoin="round"/>')
    add('ribe',984,80,36,60,'<path d="M4 11h28v38h-28l10-19z" fill="#fff"/>')
    add('ribb',1030,80,130,60,'<path d="M4 4h122v38h-122z" fill="url(#gry)"/>')
    add('ribl',1170,80,130,60,'<path d="M4 4h122v38h-122z" fill="none" stroke="#2a1218" stroke-opacity=".8" stroke-width="1.8"/><path d="M8 8.5h114M8 37.5h114" stroke="#ffe0a4" stroke-width="1.2" opacity=".75"/>')
    for i,(f,s) in enumerate((('#2f7fc4','#173e6d'),('#dcc296','#a98a5e'),('#c4452f','#5a1f1c'))): add('note%d'%i,984+40*i,150,36,48,f'<g transform="translate(5,4)" fill="{f}" stroke="{s}" stroke-width="1.5"><use href="#nt" width="23" height="38"/></g>')
    add('key',1110,150,64,48,'<g filter="url(#ds)"><rect x="5" y="4" width="54" height="36" rx="10" fill="#4b4358" stroke="#241c30" stroke-width="2"/><rect x="9" y="7" width="46" height="13" rx="6" fill="#fff" opacity=".18"/></g>')
    add('bart',984,210,140,24,'<rect x="3" y="3" width="134" height="16" rx="8" fill="#4a2a22"/><rect x="5.5" y="5.5" width="129" height="11" rx="5.5" fill="#8d6a55"/>')
    for i,g in enumerate(('hp','lowg','ambg','blug','trl')): add('bar%d'%i,984,240+i*22,140,20,f'<rect x="5.5" y="3.5" width="129" height="11" rx="5.5" fill="url(#{g})"/>'+('<rect x="9.5" y="5" width="121" height="2.9" rx="1.5" fill="#fff" opacity=".5"/>' if i<4 else ''))
    add('lid',1140,210,56,48,'<g filter="url(#ds)"><path d="M6 32C8 16 18 11 28 11S48 16 50 32Z" fill="url(#brs)" stroke="#4a2a18" stroke-width="2"/><rect x="3" y="31" width="50" height="7" rx="3.5" fill="#a9692b" stroke="#4a2a18" stroke-width="2"/><circle cx="28" cy="8" r="4.6" fill="#d9563f" stroke="#5a1f1c" stroke-width="1.8"/><path d="M14 25C16 19 20 17 25 16" stroke="#fff3cf" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    add('strip',0,410,1320,130,f'<g filter="url(#paper)"><path d="M-20 24Q340 12 660 22T1340 20V150H-20Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.6"/></g><path d="M-10 31Q340 19 660 29T1330 27" fill="none" stroke="#b98a50" stroke-width="1.5"/>'+staff(0,1320,45,13,.24))
    x,y,w,h=18,24,1100,138
    add('talk',0,580,1140,190,f'<g filter="url(#paper)"><path d="M{x} {y+4}Q{x+w*.45} {y-5} {x+w} {y+2}L{x+w+4} {y+h-3}Q{x+w*.5} {y+h+7} {x} {y+h}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.6"/></g><rect x="{x+12}" y="{y+11}" width="{w-19}" height="{h-21}" fill="none" stroke="#b98a50" stroke-width="1.5" opacity=".8"/>'+corners(x+6,y+5,w-7,h-9))
    add('talka',0,780,1140,190,f'<g filter="url(#paper)"><path d="M{x} {y+4}Q{x+w*.45} {y-5} {x+w} {y+2}L{x+w+4} {y+h-3}Q{x+w*.5} {y+h+7} {x} {y+h}Z" fill="url(#amb)" stroke="#7a4218" stroke-width="2.6"/></g><rect x="{x+12}" y="{y+11}" width="{w-19}" height="{h-21}" fill="none" stroke="#a85f1c" stroke-width="1.5" opacity=".7"/>'+corners(x+6,y+5,w-7,h-9))
    S=shot('kit',1320,980,b)
    for n,c in C.items(): S.crop(c).save(f'{OUT}{n}.png')
def nums():
    b='';fs=88
    for r,(g,st) in enumerate((('num','#5e1a1c'),('grn','#14422a'),('pal','#7a1420'))):
        for i in range(10): b+=f'<g transform="translate({40+i*80},{96+r*130})"><text text-anchor="middle" font-family="Aleg" font-weight="900" font-style="italic" font-size="{fs}" stroke="#2a1026" stroke-opacity=".5" stroke-width="{fs*.24}" stroke-linejoin="round" y="3">{i}</text><text text-anchor="middle" font-family="Aleg" font-weight="900" font-style="italic" font-size="{fs}" fill="url(#{g})" stroke="{st}" stroke-width="{fs*.17}" stroke-linejoin="round" paint-order="stroke">{i}</text></g>'
    S=shot('nums',800,390,b); S.save(OUT+'nums.png'); S.resize((400,195),Image.LANCZOS).save(OUT+'nums_s.png')
def title():
    import random; R=random.Random(4)
    def cloud(cx,cy,s,c,o): return ''.join(f'<ellipse cx="{cx+R.uniform(-1,1)*s*2.6:.0f}" cy="{cy+R.uniform(-.25,.2)*s:.0f}" rx="{s*R.uniform(.7,1.6):.0f}" ry="{s*R.uniform(.16,.34):.0f}" fill="{c}" opacity="{o}"/>' for _ in range(16))
    def scene(dawn):
        sky=('#0d1230','#3a2d5c','#b5566a','#ffb070') if not dawn else ('#6fb1dc','#a9d2e6','#ffe3b0','#fff3d0'); sea=('#5b4468','#141a38') if not dawn else ('#e9d9b4','#3f86a5'); land='#0c0b1c' if not dawn else '#4a4a5c'; far='#2c2549' if not dawn else '#8fa7bd'
        s=f'<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in zip((0,.45,.8,1),sky))+f'</linearGradient><linearGradient id="se" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sea[0]}"/><stop offset="1" stop-color="{sea[1]}"/></linearGradient><radialGradient id="gl"><stop offset="0" stop-color="#fff2c0"/><stop offset=".12" stop-color="#ffd070" stop-opacity=".85"/><stop offset="1" stop-color="#ffb050" stop-opacity="0"/></radialGradient><filter id="soft"><feGaussianBlur stdDeviation="9"/></filter>'
        s+='<rect width="1280" height="500" fill="url(#sk)"/>'
        if not dawn: s+=''.join(f'<circle cx="{R.uniform(0,1280):.0f}" cy="{R.uniform(0,250):.0f}" r="{R.uniform(.6,1.7):.1f}" fill="#fff2d8" opacity="{R.uniform(.3,.95):.2f}"/>' for _ in range(110))
        s+=f'<g filter="url(#soft)">'+cloud(240,330,70,'#ff9a78' if not dawn else '#ffffff',.18)+cloud(760,380,90,'#ffb887' if not dawn else '#ffffff',.17)+cloud(1120,300,60,'#e5788a' if not dawn else '#ffffff',.16)+'</g>'
        # a still giant lying along the horizon
        s+=f'<path d="M560 490C590 452 640 446 676 456C700 410 742 404 770 432C800 396 880 372 950 402C1010 372 1070 384 1096 420C1130 410 1180 440 1290 452V500H560Z" fill="{far}"/><path d="M950 402C962 330 984 306 996 300C1012 312 1010 352 1024 388Z" fill="{far}"/>'
        s+=f'<rect y="488" width="1280" height="232" fill="url(#se)"/>'
        lx,ly=948,312
        s+=''.join(f'<rect x="{lx-R.uniform(8,70)*(1+i*.06):.0f}" y="{496+i*7}" width="{R.uniform(20,120):.0f}" height="2.4" rx="1.2" fill="#ffd890" opacity="{.75-i*.028:.2f}"/>' for i in range(22))
        s+=''.join(f'<rect x="{R.uniform(-50,1280):.0f}" y="{500+R.uniform(0,1)**1.5*170:.0f}" width="{R.uniform(30,180):.0f}" height="1.6" rx=".8" fill="#fff" opacity="{R.uniform(.04,.16):.2f}"/>' for _ in range(70))
        # the small lamp barge that stopped in the air
        s+=f'<circle cx="{lx}" cy="{ly}" r="190" fill="url(#gl)" opacity="{.8 if not dawn else .55}"/><g transform="translate({lx},{ly})" stroke-linejoin="round"><path d="M-62 26C-48 48 44 50 66 20L58 18C30 28 -30 30 -58 20Z" fill="#3a2230" stroke="#1a1020" stroke-width="2"/><path d="M-4 24V-66M-4 -60L40 14M-4 -60L-44 18" stroke="#2a1826" stroke-width="3" fill="none"/><path d="M-1 -56C34 -38 40 -10 38 10L-1 14Z" fill="#ffe2a0" opacity=".95"/><rect x="-32" y="-4" width="22" height="24" rx="4" fill="#fff4cc" stroke="#6b3f26" stroke-width="2.4"/><path d="M-34 -4L-21 -15L-8 -4Z" fill="#7a4a2c"/></g>'
        s+=f'<path d="M-10 720V560C60 548 90 580 150 574C210 566 240 604 320 612C430 622 470 650 560 660C680 672 760 700 860 730Z" fill="{land}"/>'
        s+=f'<path d="M70 590V470L88 456L106 470V590ZM112 600V500H150V600ZM112 500L131 484L150 500Z" fill="{land}"/><rect x="82" y="482" width="9" height="13" fill="#ffd27a"/><rect x="124" y="514" width="8" height="11" fill="#ffc05c"/>'
        # one small figure looking up
        s+=f'<g transform="translate(402,618)" fill="{land}"><path d="M-8 6L-6 -22C-10 -34 10 -36 8 -22L10 6Z"/><circle cx="1" cy="-40" r="8.5"/><path d="M-6 -46L-12 -54L-2 -49L0 -58L5 -49L13 -53L9 -44Z"/><path d="M8 -28L27 -50M22 -58C34 -56 36 -46 30 -42Z" stroke="{land}" stroke-width="3.4"/></g>'
        return s
    shot('t0',1280,720,scene(0)).convert('RGB').save(OUT+'title0.png'); R.seed(4); shot('t1',1280,720,scene(1)).convert('RGB').save(OUT+'title1.png')
    def logo(hollow):
        F='font-family="AlegSC" font-weight="800" font-size="150" letter-spacing="5"'; x=[70,176]
        t=f'<text x="70" y="180" {F} stroke="#1a1026" stroke-width="26" stroke-linejoin="round" stroke-opacity=".6">Blank Verse</text><text x="70" y="174" {F} fill="url(#lg)" stroke="#54231c" stroke-width="13" stroke-linejoin="round" paint-order="stroke">Blank Verse</text>'
        if hollow: t=f'<text x="70" y="180" {F} stroke="#1a1026" stroke-width="26" stroke-linejoin="round" stroke-opacity=".6">Blank Verse</text><text x="70" y="174" {F} fill="url(#lg)" stroke="#54231c" stroke-width="13" stroke-linejoin="round" paint-order="stroke"><tspan fill="#2a1c3c" stroke="#ffe3a4" stroke-width="7">B</tspan>lank Verse</text>'
        return f'<linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" stop-color="#fffbe6"/><stop offset=".6" stop-color="#ffd67c"/><stop offset=".95" stop-color="#ee7a3a"/></linearGradient>'+''.join(f'<path d="M0 {92+i*20}C300 {60+i*20} 700 {124+i*20} 1040 {82+i*20}" stroke="#ffe6b0" stroke-width="2" fill="none" opacity=".5"/>' for i in range(5))+t+'<g transform="translate(958,58)" fill="#ffd98a" stroke="#54231c" stroke-width="1.6"><use href="#nt" width="44" height="70"/></g>'
    for n in(0,1): shot('l%d'%n,1040,240,logo(n)).save(OUT+'logo%d.png'%n)
if __name__=='__main__':
    for f in sys.argv[1:] or ['kit','nums','title']: globals()[f]()
