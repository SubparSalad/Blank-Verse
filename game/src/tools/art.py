import sys,json,os,math
sys.argv=['x']
from ps1 import *
import ps1
OUT=os.path.expanduser('~/bv/art/')
L=json.load(open('looks.json'))
EX=['base','smile','sad','angry','open','shut']
def sv(a,n): Image.fromarray((np.clip(a*127,0,255)).astype('uint8')).save(OUT+n+'.png')
# ---- extra textures
def t_brick(w=16,h=8,m=.55,j=.12):
    t=noise(64,64,.05)
    for y in range(64):
        r=y//h
        for x in range(64):
            c=((x+(w//2 if r%2 else 0))//w)
            t[y,x]*=1+((r*7+c*13)%5-2)*j*.25
            if y%h==0 or (x+(w//2 if r%2 else 0))%w==0: t[y,x]*=m
    return t
def t_roof():
    t=noise(64,64,.05)
    for y in range(64):
        for x in range(64):
            o=4 if (y//8)%2 else 0; d=((x+o)%8-3.5)/4; k=y%8
            t[y,x]*=.8+.35*(k/8) if k>1+3*d*d else .55
    return t
def t_tile():
    t=noise(64,64,.03)
    for y in range(64):
        for x in range(64):
            if ((x//16)+(y//16))%2: t[y,x]*=.86
            if x%16==0 or y%16==0: t[y,x]*=.8
    return t
def t_carpet():
    t=noise(64,64,.05)
    for y in range(64):
        for x in range(64):
            a=abs((x%32)-16)+abs((y%32)-16)
            if a in(6,7,14,15): t[y,x]*=v(1.35,1.2,.8)
            if a<3: t[y,x]*=v(1.4,1.25,.8)
    return t
def t_pad():
    t=noise(64,64,.03)
    for y in range(64):
        for x in range(64):
            a=(x+y)%16; b=(x-y)%16; d=min(a,16-a,b,16-b); t[y,x]*=.62+.06*d
            if (x%16==0 and y%16==0) or (x%16==8 and y%16==8): t[y,x]*=.5
    return t
def t_bronze():
    t=noise(64,64,.08)
    for y in range(64):
        for x in range(64):
            if y%16<2: t[y,x]*=.6
            if (y%16 in(7,8)) and x%8<4: t[y,x]*=1.3
    for _ in range(20):
        x=rng.integers(0,64);y=rng.integers(0,48);t[y:y+12,x]*=v(.7,1.15,1.0)
    return t
def t_water():
    t=noise(64,64,.05,1,2)
    for y in range(64):
        for x in range(64):
            s=math.sin(x/64*4*math.pi+math.sin(y/64*2*math.pi)*2)+math.sin(y/64*6*math.pi+x/64*2*math.pi)
            t[y,x]*=1+.1*s
            if s>1.7: t[y,x]*=1.25
    return t
def t_rock():
    a=noise(64,64,.2,1,3); b=noise(64,64,.08,1,1); return a*b
def t_plaster(): 
    t=noise(64,64,.04,1,2); t[58:]*=.75; t[:2]*=.8; return t
def t_facade():
    t=t_plaster()
    t[18:44,10:26]=v(.35,.42,.55); t[18:44,38:54]=v(.35,.42,.55)
    for x0 in(10,38):
        t[16:18,x0-2:x0+18]=v(.7,.5,.35); t[44:47,x0-2:x0+18]=v(.8,.6,.42); t[18:44,x0+7:x0+9]=v(.75,.6,.45); t[30:32,x0:x0+16]=v(.75,.6,.45); t[20:26,x0+2:x0+5]=v(.7,.8,.95)
    return t
def t_book():
    t=np.ones((64,64,3))*.4
    for sh in range(4):
        x=2
        while x<61:
            w=int(rng.integers(2,5)); h=int(rng.integers(9,14)); c=[v(1,.4,.3),v(.4,.55,.9),v(.45,.75,.45),v(.95,.8,.45),v(.6,.4,.6),v(.9,.85,.8)][rng.integers(6)]
            t[sh*16+15-h:sh*16+15,x:x+w]=c; t[sh*16+15-h+2,x:x+w]*=1.3; t[sh*16+15-h:sh*16+15,x]*=.7; x+=w
        t[sh*16+15]=v(.75,.5,.3)
    return t
def t_gear():
    t=noise(64,64,.04)*.8
    for y in range(64):
        for x in range(64):
            dx,dy=x-32,y-32; r=math.hypot(dx,dy); a=math.atan2(dy,dx)
            R=27+(3 if math.sin(a*12)>0 else 0)
            t[y,x]*=(1.25 if r<R else .5)*(.6 if 14<r<17 or r<5 else 1)
            if 17<r<24 and math.sin(a*5)>.4: t[y,x]*=.5
    return t
def t_names():
    t=noise(64,64,.03,1,1)
    for y in range(3,62,5):
        x=3
        while x<58:
            w=int(rng.integers(3,9)); 
            for i in range(w):
                if rng.random()<.8: t[y+int(rng.integers(0,2)),x+i]*=.5; t[y+1,x+i]*=.55
            x+=w+2
    return t
def t_glow():
    Y,X=np.mgrid[0:64,0:64]; d=np.hypot(X-31.5,Y-31.5)/32; return (np.clip(1-d,0,1)**1.6)[...,None]*np.ones(3)*2
T=dict(plate=TX['plate'],sand=TX['sand'],grass=TX['grass'],grass2=TX['grass2'],cobble=TX['cobble'],cobble2=TX['cobble2'],plank=TX['plank'],stripe=TX['stripe'],plain=np.tile(TX['plain'],(2,2,1)),brick=t_brick(),block=t_brick(32,16,.6,.2),roof=t_roof(),tile=t_tile(),carpet=t_carpet(),pad=t_pad(),bronze=t_bronze(),water=t_water(),rock=t_rock(),plaster=t_plaster(),facade=t_facade(),book=t_book(),gear=t_gear(),names=t_names(),glow=t_glow(),white=np.ones((8,8,3)))
for n,t in T.items(): sv(t,'t_'+n)
# ---- faces
def face(k,ex):
    l=L[k]; skin=l['skin']; q=lambda c,m=127:tuple(int(min(255,x*m)) for x in c)
    im=Image.new('RGB',(64,64),q(skin)); d=ImageDraw.Draw(im)
    if l.get('sil'): return np.asarray(im)/127.
    if ex=='base': ex=l.get('base','flat')
    e=q(l['eye']); b=q([x*.8 for x in l.get('brow',l['hair'])]); dk=q([x*.72 for x in skin]); lip=(120,50,45)
    for s in(-1,1):
        x=32+s*7
        if ex in('shut','grin'):
            y=33; pts=[(x-4,y),(x-1,y+2),(x+1,y+2),(x+4,y)] if ex=='shut' else [(x-4,y+2),(x-1,y),(x+1,y),(x+4,y+2)]
            d.line(pts,fill=(50,30,30),width=2)
        else:
            t=28 if ex=='open' else 29
            d.rectangle([x-3,t,x+3,36],fill=(230,230,226)); d.rectangle([x-1-(s>0),t+(1 if ex=='open' else 0),x+1+(s<0),35],fill=e); d.rectangle([x-(s>0),32,x+(s<0),34],fill=(30,24,30)); d.point([(x,31)],fill=(255,255,255))
            d.line([x-4,t,x+4,t],fill=(50,30,30))
            if ex=='sad': d.line([x-4*s*-1,t+1,x+4*s*-1,t-0],fill=(50,30,30))
        i,o=x-4*s,x+4*s
        dy={'angry':(27,23),'sad':(22,26),'open':(22,22)}.get(ex,(25,25))
        d.line([i,dy[0],o,dy[1]],fill=b,width=2)
        if l.get('glasses'): d.ellipse([x-6,27,x+6,39],outline=(230,200,90)); d.line([32-2,32,32+2,32],fill=(230,200,90))
        if l.get('cheek') or ex=='grin': d.rectangle([x-2+s*3,39,x+1+s*3,40],fill=q([min(1.9,skin[0]*1.12),skin[1]*.86,skin[2]*.86]))
        if l.get('old'): d.line([x-3,38,x+2,39],fill=dk); d.line([32+s*6,41,32+s*8,46],fill=dk)
        if ex=='sad' and l is not None and False: pass
    d.line([32,36,33,40],fill=dk); d.point([(31,40)],fill=dk)
    if ex=='smile': d.line([27,43,30,46,34,46,37,43],fill=lip,width=1); 
    elif ex=='grin': d.polygon([(27,43),(37,43),(34,48),(30,48)],fill=(110,35,40)); d.line([28,43,36,43],fill=(245,245,240))
    elif ex=='open': d.ellipse([28,42,36,51],fill=(110,35,40)); d.line([30,43,34,43],fill=(240,240,235))
    elif ex=='sad': d.line([28,47,31,45,33,45,36,47],fill=lip)
    elif ex=='angry': d.rectangle([28,44,36,47],fill=(110,35,40)); d.line([29,45,35,45],fill=(240,240,235))
    else: d.line([29,45,35,45],fill=lip)
    return np.asarray(im)/127.
pw=48
A=Image.new('RGB',(pw*6,pw*len(L)))
def bust(k,ex):
    l=L[k]; s=Scene((.16,1.45,1.42),(0,1.385,0),fov=30,sun=(.5,.6,.8))
    bg={'gal':((40,50,80),(16,18,40))}.get(k,((104,132,176),(48,56,96))); s.sky([(0,[c/255 for c in bg[0]]),(H,[c/255 for c in bg[1]])])
    skin=l['skin']; hs=l['hs']; top=tuple(l['top']); hair=tuple(l['hair']); fc=face(k,ex); hat=tuple(l.get('hat',hair))
    base=hs if hs in('wild','braid','bun','long','wind','bob','short') else {'tail':'short','curly':'bob','hood':'long','scarf':'bob','helm':'short','cap':'short','crown':'long','bald':'none'}[hs]
    P={**STAND,'hd':(0,1.40,.02+(.02 if ex=='open' else 0))}
    n=7; g=lambda q:v(*q)
    s.limb(v(0,.95,0),v(0,1.24,0),.16,.21,top,8,flat=.75); s.limb(v(0,1.2,0),v(0,1.28,0),.21,.09,top,8,flat=.75)
    for q in(-1,1): s.limb(v(q*.2,1.18,0),v(q*.31,.93,-.02),.09,.075,skin if l.get('slv') else top,n); s.ball(v(q*.2,1.18,0),.092,top,7,4)
    if l.get('cape'): s.limb(v(0,1.26,-.02),v(-.08,.9,-.08),.18,.34,tuple(l['cape']),8,flat=.6)
    s.limb(v(0,1.2,0),v(0,1.4,.02),.075,.075,skin,6)
    h=v(*P['hd'])+v(0,.06,0); ang=.16; F=v(math.sin(ang),0,math.cos(ang)); R=v(math.cos(ang),0,-math.sin(ang)); U=v(0,1,0)
    s.ball(h,.2,skin,12,9,face=fc,ang=ang,sy=1.08)
    for q in(-1,1): s.ball(h+R*q*.195-F*.01,.035,skin,5,4)
    hc=hat if hs in('hood','scarf','helm') else hair
    if hs!='bald':
        for i in range(12):
            for j in range(4):
                pa=lambda a,b:h+(R*math.sin(a)*math.sin(b)+F*math.cos(a)*math.sin(b)+U*math.cos(b)*1.08)*(.232 if hs in('hood','helm','scarf') else .222)
                a0,a1=2*math.pi*i/12,2*math.pi*(i+1)/12
                lim=lambda a:(.98+.1*math.sin(a*9) if math.cos(a)>.5 else 2.0 if math.cos(a)<-.3 else (2.15 if base in('bob','braid','long','wind') else 1.6))
                s.quad(pa(a0,lim(a0)*j/4),pa(a1,lim(a1)*j/4),pa(a1,lim(a1)*(j+1)/4),pa(a0,lim(a0)*(j+1)/4),hc)
    if hs=='wild':
        for a,b,ln in((0,.55,.17),(.7,.5,.2),(-.7,.5,.2),(1.5,.8,.22),(-1.5,.8,.22),(2.3,1.1,.24),(-2.3,1.1,.24),(3.1,.7,.26),(0,-.2,.2)):
            d=(R*math.sin(a)*math.sin(b)+F*math.cos(a)*math.sin(b)+U*math.cos(b)); s.limb(h+d*.15,h+d*(.19+ln)+U*.03-F*.04,.1,.005,hair,5,cap=False)
    if l.get('goggles'):
        for q in(-1,1): s.limb(h+F*.17+R*q*.075+U*.14,h+F*.22+R*q*.075+U*.15,.052,.05,(1.2,.9,.4),8); s.ball(h+F*.222+R*q*.075+U*.15,.036,(.6,.9,1.0),7,4)
    if hs=='braid': 
        p=h-F*.1+R*.17-U*.12
        for kk in range(4): p2=p-U*.1+F*.03; s.limb(p,p2,.055,.045,hair,6); p=p2
    if hs=='bun': s.ball(h-F*.12+U*.2,.1,hair,8,5)
    if hs in('long','hood','crown'): s.limb(h-F*.08+U*.02,h-F*.12-U*.36,.2,.2,hc if hs=='hood' else hair,8,flat=.6)
    if hs=='wind': s.limb(h-F*.08,h-F*.12-R*.33-U*.12,.19,.1,hair,7,flat=.6)
    if hs=='tail': s.limb(h-F*.15-U*.02,h-F*.12-R*.22-U*.28,.09,.02,hair,6)
    if hs=='curly':
        for i in range(11):
            a=i*2*math.pi/11; b=1.25 if math.cos(a)<.6 else .85; s.ball(h+(R*math.sin(a)*math.sin(b)+F*math.cos(a)*math.sin(b)+U*math.cos(b))*.215,.085,hair,6,4)
        for i in range(5): a=i*1.256; s.ball(h+U*.2+(R*math.sin(a)+F*math.cos(a))*.09,.08,hair,6,4)
    if hs=='scarf': s.ball(h-U*.2+F*.12,.05,hat,6,4)
    if hs=='helm': s.limb(h+U*.09,h+U*.13,.255,.23,tuple(x*1.15 for x in hat),12); s.limb(h+U*.2,h+U*.34,.05,.01,tuple(x*1.2 for x in hat),6)
    if hs=='cap': s.limb(h+U*.1,h+U*.22,.235,.2,hat,10); s.limb(h+U*.1+F*.12,h+U*.11+F*.12,.2,.2,tuple(x*.8 for x in hat),10,flat=.8)
    if hs=='crown':
        for i in range(9):
            a=i*2*math.pi/9; p=h+U*.16+(R*math.sin(a)+F*math.cos(a))*.19; s.limb(p,p+U*.11,.05,.012,hat,4)
    if l.get('beard'): bc=tuple(l['beard']); s.ball(h-U*.17+F*.1,.105,bc,8,5,sy=.9); [s.limb(h-U*.13+R*q*.13+F*.09,h-U*.02+R*q*.18+F*.03,.05,.03,bc,5) for q in(-1,1)]; s.limb(h+F*.205-U*.055-R*.07,h+F*.205-U*.055+R*.07,.018,.018,bc,4)
    s.limb(v(0,1.2,0),v(0,1.26,.01),.125,.105,tuple(x*1.15 for x in top),8,cap=False)
    return s.out().crop((40,0,280,240)).resize((pw,pw),Image.LANCZOS)
only=os.environ.get('ONLY')
fa=Image.new('RGB',(64*6,64*len(L)))
for r,k in enumerate(L):
    for c,ex in enumerate(EX):
        fa.paste(Image.fromarray(np.clip(face(k,ex)*127,0,255).astype('uint8')),(64*c,64*r))
        A.paste(bust(k,ex),(pw*c,pw*r))
A.save(OUT+'portraits.png'); fa.save(OUT+'faces.png')
# ---- font: 5x7 table to an 8x8 grid, with widths
src=open('game/browser-draft/11-font.js').read(); F5=src.split("F5='")[1].split("'")[0].split()
f=Image.new('L',(128,64)); wd=[]
F5=(F5+['0000000000']*96)[:96]; F5[ord('_')-32]='4040404040'
for i,h in enumerate(F5):
    c=[int(h[k*2:k*2+2],16) for k in range(5)]; a=0;b=4
    while a<4 and not c[a]:a+=1
    while b>a and not c[b]:b-=1
    for x in range(a,b+1):
        for y in range(8):
            if c[x]>>y&1: f.putpixel((i%16*8+x-a,i//16*8+y),255)
    wd.append(4 if i==0 else b-a+2)
f=Image.merge('RGBA',(Image.new('L',f.size,255),)*3+(f,)); f.save(OUT+'font.png')
json.dump(wd,open(OUT+'font.json','w'))
# ---- logo
from PIL import ImageFilter
for fill in(0,1):
    F4=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',150); lay=Image.new('L',(W*4,400),0); dl=ImageDraw.Draw(lay); bx=0
    for tx,y,sp in(('BLANK',10,34),('VERSE',162,34)):
        w=sum(dl.textlength(c,font=F4) for c in tx)+sp*(len(tx)-1); x=(W*4-w)/2
        if y==10:bx=x
        for c in tx: dl.text((x,y),c,font=F4,fill=255); x+=dl.textlength(c,font=F4)+sp
    if not fill:
        bb=(int(bx)-6,10,int(bx+dl.textlength('B',font=F4))+6,172); b=lay.crop(bb); er=b.filter(ImageFilter.MinFilter(9)); b.paste(0,(0,0),er); lay.paste(b,bb[:2])
    mk=np.asarray(lay.resize((W,100),Image.LANCZOS))/255.; ys=np.arange(100); g=np.zeros((100,W,3))
    for c in range(3): g[:,:,c]=np.interp(ys,[8,40,46,82],[[255,246,214][c],[232,190,112][c],[255,240,204][c],[222,164,92][c]])[:,None]
    sh=np.roll(np.roll(mk,2,0),2,1); al=np.maximum(mk,sh*.7); col=g*mk[...,None]/np.maximum(al,1e-3)[...,None]
    Image.fromarray(np.dstack([np.clip(col,0,255),al*255]).astype('uint8')).save(OUT+'logo%d.png'%fill)
