"""Original bust portraits, painted from curves at 8x and reduced to 64x80."""
import math,json,os,random
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np
K=8; W,H=64,80; BIG=False
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'looks.json')))
def col(c,m=1,t=None,k=0):
    v=[min(1,max(0,x/1.55))**.85*m for x in c]
    if t: v=[a*(1-k)+b*k for a,b in zip(v,t)]
    return tuple(int(min(1,x)*255) for x in v)
def tones(c): return dict(o=col(c,.30,(.12,.04,.16),.35),d=col(c,.62,(.25,.12,.38),.16),m=col(c,.82,(.3,.15,.35),.06),l=col(c,1.0),h=col(c,1.0,(1,.97,.88),.45))
def smooth(P,n=8,closed=True):
    o=[]; N=len(P)
    for i in range(N if closed else N-1):
        g=lambda j:P[j%N] if closed else P[min(max(j,0),N-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n; o.append(tuple(.5*((2*b[q])+(-a[q]+c[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(-a[q]+3*b[q]-3*c[q]+d[q])*t**3) for q in(0,1)))
    if not closed: o.append(P[-1])
    return o
class Pt:
    def __init__(s,a,b):
        s.im=Image.new('RGB',(W*K,H*K)); d=ImageDraw.Draw(s.im)
        for y in range(H*K): t=y/(H*K); d.line([0,y,W*K,y],fill=tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3)))
        s.d=d
    def poly(s,P,f,o=None,w=1.0,sm=True):
        Q=smooth(P) if sm else P; Q=[(x*K,y*K) for x,y in Q]; s.d.polygon(Q,fill=f)
        if o: s.d.line(Q+[Q[0]],fill=o,width=int(w*K),joint='curve')
        return Q
    def shade(s,mask_pts,P,f,sm=True):
        """fill P only inside mask polygon"""
        m=Image.new('L',s.im.size,0); ImageDraw.Draw(m).polygon(mask_pts,fill=255); m2=Image.new('L',s.im.size,0); Q=smooth(P) if sm else P; ImageDraw.Draw(m2).polygon([(x*K,y*K) for x,y in Q],fill=255); s.im.paste(f,(0,0),ImageChops.multiply(m,m2)); s.d=ImageDraw.Draw(s.im)
    def line(s,P,f,w=1.0,taper=False):
        Q=[(x*K,y*K) for x,y in smooth(P,10,False)]
        n=len(Q)
        for i,(x,y) in enumerate(Q):
            t=i/(n-1); r=w*K/2*(math.sin(math.pi*min(max(t,.08),.92))**.7 if taper else 1); s.d.ellipse([x-r,y-r,x+r,y+r],fill=f)
        if not taper: s.d.line(Q,fill=f,width=int(w*K))
    def ell(s,x,y,rx,ry,f,o=None,w=.7): s.d.ellipse([(x-rx)*K,(y-ry)*K,(x+rx)*K,(y+ry)*K],fill=f,outline=o,width=int(w*K))
def lock(p,root,tip,wd,t,bend=0,hl=True):
    (x0,y0),(x1,y1)=root,tip; dx,dy=x1-x0,y1-y0; L_=math.hypot(dx,dy)+1e-6; nx,ny=-dy/L_,dx/L_; mx,my=(x0+x1)/2+nx*bend,(y0+y1)/2+ny*bend
    A=[(x0+nx*wd,y0+ny*wd),(mx+nx*wd*.8,my+ny*wd*.8),(x1,y1),(mx-nx*wd*.8,my-ny*wd*.8),(x0-nx*wd,y0-ny*wd)]
    q=[(x0-nx*wd,y0-ny*wd),(mx-nx*wd*.75,my-ny*wd*.75),(x1,y1),(mx+nx*wd*.75,my+ny*wd*.75),(x0+nx*wd,y0+ny*wd)]
    Q=smooth(q,8,False); Q=[(a*K,b*K) for a,b in Q]; p.d.polygon(Q,fill=t['l']); p.d.line(Q,fill=t['o'],width=int(.75*K),joint='curve')
    p.poly([(x0+nx*wd*.15,y0+ny*wd*.15),(mx+nx*wd*.1,my+ny*wd*.1),(x1,y1),(mx+nx*wd*.55,my+ny*wd*.55),(x0+nx*wd*.7,y0+ny*wd*.7)],t['d'])
    if hl: p.line([(x0*.7+x1*.3-nx*wd*.35,y0*.7+y1*.3-ny*wd*.35),(mx-nx*wd*.4,my-ny*wd*.4)],t['h'],wd*.22,True)
def cut(k,ex='base'):
    a=np.asarray(bust(k,ex,(255,0,255))).astype(int); b=np.asarray(bust(k,ex,(0,255,0))).astype(int); m=np.abs(a-b).sum(-1)<200; im=bust(k,ex,(120,90,90)).convert('RGBA'); im.putalpha(Image.fromarray((m*255).astype('uint8'))); return im
def bust(k,ex='base',flat=None):
    l=L[k]; 
    if ex=='base': ex=l.get('base','flat')
    bg={'gal':((36,40,66),(14,14,30))}.get(k); acc=[x*.45+.35 for x in l['top']]
    a=col(acc,.75,(.35,.3,.25),.45); b=col(acc,.35,(.12,.08,.12),.5)
    p=Pt(*((flat,flat) if flat else (bg or (a,b)))); sk=tones(l['skin']); hr=tones(l['hair']); tp=tones(l['top']); ht=tones(l.get('hat',l['hair'])); hs=l['hs']; old=l.get('old'); sm=l.get('small'); fem=l.get('fem',k in('sev','zen','bri','ott','dag','cel','isa','mum','gra','mir','que','sen','elo','wom','crn','gir','mil')); GO=tones((1.35,1.02,.38))
    # sil overrides
    fy=2 if sm else 0; cx=32; fw=13.5 if not sm else 13.2
    jaw=(9.2 if fem else 10.4)*(1.12 if l.get('wide') else 1); ch=52.5+fy*.3-(1 if fem else 0)-(2 if sm else 0); wide=l.get('wide',1)
    # back hair
    if hs in('long','crown','wind','bob','braid','hood','scarf'):
        ln={'long':74,'crown':70,'wind':60,'bob':55,'braid':56,'hood':78,'scarf':58}[hs]; T=ht if hs in('hood','scarf') else hr; w=17.5 if hs!='hood' else 21
        p.poly([(cx-w,30),(cx-w-.5,44),(cx-w+1.5,ln),(cx,ln+2),(cx+w-1.5,ln),(cx+w+.5,44),(cx+w,30),(cx,12)],T['d'],T['o'])
    if hs=='wind': [lock(p,(cx-10,30+i*5),(2-i*2,34+i*9),4.5,hr,3) for i in range(4)]
    if hs=='tail': lock(p,(cx+8,28),(cx+25,58),5.5,hr,-5); 
    if hs=='curly': [p.ell(cx+math.sin(a)*17,30-math.cos(a)*15,7,7,hr['m'],hr['o']) for a in[i*.45-2.1 for i in range(10)]]
    if hs=='wild': [lock(p,(cx+math.sin(a)*8,27-math.cos(a)*8),(cx+math.sin(a)*(26+(i%3)*2.5),25-math.cos(a)*(24+(i%2)*4)),6.5,hr,2*(-1)**i) for i,a in enumerate([-2.0,-1.55,-1.15,-.75,-.35,.1,.5,.9,1.3,1.7,2.1])]
    if l.get('cape'): ct=tones(l['cape']); p.poly([(4,80),(8,64),(20,57),(44,57),(56,64),(60,80)],ct['l'],ct['o'])
    # neck, body
    sw=(23 if not fem else 20)*wide*(1 if not sm else .82); by=60+(2 if sm else 0)
    p.poly([(cx-5,44),(cx-5.2,58),(cx-9,64),(cx+9,64),(cx+5.2,58),(cx+5,44)],sk['l'],sk['o'],.8); p.poly([(cx-5,50),(cx+5,49),(cx+5,56),(cx-1,55)],sk['d'])
    BP=p.poly([(cx-sw-1,84),(cx-sw+1,70),(cx-sw+7,by+3),(cx-7,by-1.5),(cx,by+3),(cx+7,by-1.5),(cx+sw-7,by+3),(cx+sw-1,70),(cx+sw+1,84)],tp['l'],tp['o'],.9)
    p.shade(BP,[(cx+4,by),(cx+8,72),(cx+6,86),(cx+sw+6,86),(cx+sw+3,66),(cx+sw-8,by+1)],tp['m']); p.shade(BP,[(cx+sw-7,68),(cx+sw-8,86),(cx+sw+6,86),(cx+sw+3,68)],tp['d']); p.line([(cx-sw+7,by+6),(cx-sw+4,72)],tp['h'],.9,True)
    if l.get('slv'): 
        for s in(-1,1): Q=p.poly([(cx+s*(sw-1),84),(cx+s*(sw+1),70),(cx+s*(sw-5),by+4),(cx+s*(sw-9),by+7),(cx+s*(sw-9),84)],sk['l'],sk['o']); p.shade(Q,[(cx+s*(sw-9),84),(cx+s*(sw-9),70),(cx+s*(sw-5),74),(cx+s*(sw-5),84)],sk['d'])
    # collars
    if k in('sev','kin','dre','gil','lam','grd','sol','eva'): 
        for s in(-1,1): p.poly([(cx+s*2,by+5),(cx+s*8.5,by-6),(cx+s*11,by-1),(cx+s*7,by+8)],tp['m'] if s>0 else tp['l'],tp['o'],.8,False)
        p.line([(cx,by+6),(cx,82)],tp['o'],.6); [p.ell(cx+2.6,by+9+i*5,1.1,1.1,GO['l'],GO['o'],.4) for i in range(3)]
    elif k in('lul','zen','tor','sch','cel'):
        sh=tones((1.4,1.35,1.25)); p.poly([(cx-6,by-1),(cx,by+13),(cx+6,by-1)],sh['l'],tp['o'],.7,False)
        for s in(-1,1): p.poly([(cx+s*7,by-4),(cx+s*12,by+1),(cx+s*8,by+10),(cx+s*1,by+19)],tp['m'] if s>0 else tp['l'],tp['o'],.8,False)
    elif not l.get('scarfc'): p.line([(cx-7.5,by-1),(cx,by+5),(cx+7.5,by-1)],tp['d'],1.6)
    if l.get('scarfc'): st=tones(l['scarfc']); p.poly([(cx-10,by-3),(cx,by+2),(cx+10,by-3),(cx+9,by+5),(cx,by+9),(cx-9,by+5)],st['l'],st['o']); p.poly([(cx,by+2),(cx+10,by-3),(cx+9,by+5),(cx+2,by+8)],st['d']); 
    if l.get('apron'): ap=tones(l['apron']); p.poly([(cx-9,84),(cx-8,by+10),(cx+8,by+10),(cx+9,84)],ap['l'],ap['o'],.7,False); [p.line([(cx+s*7,by+10),(cx+s*8,by)],ap['m'],1.8) for s in(-1,1)]
    if k=='bri': [p.line([(cx-sw+4,by+4),(cx-2,74),(cx+10,84)],c,w_) for c,w_ in((tp['o'],4.4),((206,170,110),3)) ]
    if k=='caz': [p.line([(cx-sw+8,by+4),(cx+12,84)],c,w_) for c,w_ in(((60,36,34),4.6),((120,78,52),3.2))]
    if k=='bra': [p.ell(cx+s*17,by+7,8,6,GO['m'],GO['o']) for s in(-1,1)]; p.ell(cx,by+14,4,4,(255,232,150),GO['o'])
    # ears
    for s in(-1,1):
        if hs in('hood','scarf','helm','bob','long','braid','crown') : continue
        p.ell(cx+s*(fw-.2),38+fy*.6,2.6,4,sk['m'] if s>0 else sk['l'],sk['o'])
    # face
    F=[(cx-fw,30),(cx-fw+.3,39),(cx-jaw,46.5),(cx-3.6,ch-.6),(cx,ch),(cx+3.6,ch-.6),(cx+jaw,46.5),(cx+fw-.3,39),(cx+fw,30),(cx,16)]
    FP=p.poly(F,sk['l'],sk['o'],.9); p.shade(FP,[(cx+fw-3.4,28),(cx+fw-4,40),(cx+jaw-4,47),(cx+2,ch-1),(cx+4,ch+3),(cx+20,46),(cx+18,26)],sk['m'])
    if hs!='bald': p.shade(FP,[(cx-16,14),(cx-16,31),(cx-8,29.5),(cx,31.5),(cx+8,29.5),(cx+16,31),(cx+16,14)],sk['m'])
    if not l.get('sil'):
        ey=38.4+fy; big=1.18 if sm else 1.0 if fem else .9; big*=.82 if old else 1; e=tones(l['eye']); ink=(44,22,34); bc=tones(l.get('brow',l['hair'] if not old else [.75,.72,.72])); ofs=-.5
        for s in(-1,1):
            x=cx+s*6.3+ofs; ew=3.5*(1.06 if fem or sm else 1); eh=4.1*big
            if ex in('shut','grin'):
                P_=[(x-ew,ey+.2),(x,ey+2.2),(x+ew,ey+.2)] if ex=='shut' else [(x-ew,ey+1.8),(x,ey-1.2),(x+ew,ey+1.8)]; p.line(P_,ink,1.35,True)
            else:
                h_=eh*(1.18 if ex=='open' else .84 if ex in('sad','angry') else 1); lid={'angry':(.9,-.7),'sad':(-.6,.7)}.get(ex,(0,0)); yi,yo=ey-h_*.62+lid[0],ey-h_*.62+lid[1]; xi,xo=x-s*ew,x+s*ew
                E=[(xi,ey-.2+max(0,lid[0])),(x-s*ew*.35,yi-.5),(x+s*ew*.4,yo-.6),(xo,ey-.6),(x+s*ew*.55,ey+h_*.62),(x-s*ew*.5,ey+h_*.62)]; EP=p.poly(E,(252,250,246))
                p.shade(EP,[(x-ew-1,ey-9),(x-ew-1,ey-h_*.3),(x+ew+1,ey-h_*.3),(x+ew+1,ey-9)],(206,200,216))
                ix=x-.25; r=2.35*(1.05 if fem or sm else .92); ry=h_*.66; m=Image.new('L',p.im.size,0); ImageDraw.Draw(m).polygon(EP,fill=255); lay=p.im.copy(); d=ImageDraw.Draw(lay)
                ee=lambda x_,y_,a_,b_,f: d.ellipse([(x_-a_)*K,(y_-b_)*K,(x_+a_)*K,(y_+b_)*K],fill=f)
                ee(ix,ey,r,ry,e['o']); ee(ix,ey+.25,r*.84,ry*.86,e['m']); ee(ix,ey+ry*.45,r*.68,ry*.42,e['h']); ee(ix,ey-.1,r*.42,ry*.46,(26,16,26)); p.im.paste(lay,(0,0),m); p.d=ImageDraw.Draw(p.im)
                p.ell(ix-r*.38,ey-ry*.42,.95,1.05,(255,255,255)); p.ell(ix+r*.4,ey+ry*.42,.45,.5,(255,255,255))
                p.line([(xi+s*.1,ey-.2+max(0,lid[0])),(x-s*ew*.35,yi-.6),(x+s*ew*.45,yo-.7),(xo+s*.5,ey-.2)],ink,1.5 if fem or sm else 1.25,True)
                if fem: p.line([(xo,ey-.8),(xo+s*1.4,ey-2)],ink,.8)
                p.line([(x-s*ew*.4,ey+h_*.66),(x+s*ew*.6,ey+h_*.62)],sk['o'],.45,True)
            by_=ey-(6.6 if not sm else 7.4)-(1.2 if ex=='open' else 0); di,do={'angry':(1.9,-1.0),'sad':(-1.5,1.4)}.get(ex,(.2,.2) if fem else (.5,.0))
            p.line([(x-s*3.6,by_+di),(x+s*.6,by_-.7+(di+do)*.3),(x+s*4.1,by_+do+.7)],bc['o'] if not old else bc['d'],(1.0 if fem else 1.5)*(1.35 if old and not fem else 1),True)
            if l.get('cheek') or ex=='grin' or sm: p.line([(x-1.8+s*1.6,ey+5.6),(x+1.8+s*1.6,ey+5.6)],col([min(1.55,l['skin'][0]*1.1),l['skin'][1]*.78,l['skin'][2]*.76]),1.9,True)
            if old: p.line([(x-2.6,ey+3.8),(x+2.4,ey+4.1)],sk['d'],.6,True); p.line([(cx+s*4.4,44.5),(cx+s*6.3,48)],sk['d'],.7,True)
            if ex=='sad' : pass
        p.line([(cx-1.0,41.8+fy*.6),(cx-1.6,43.6+fy*.6),(cx-.1,44.1+fy*.6)],sk['d'],.8,True); my=47.4+fy*.4
        lip=(142,58,58)
        if ex=='smile': p.line([(cx-3.6,my-.6),(cx-.4,my+.7),(cx+3.2,my-.7)],lip,.95,True)
        elif ex=='grin': Q=p.poly([(cx-3.8,my-1.2),(cx,my-.8),(cx+3.6,my-1.3),(cx+1.8,my+2),(cx-1.8,my+2)],(128,38,46),(80,24,34),.6); p.d.line([((cx-2.9)*K,(my-.5)*K),((cx+2.8)*K,(my-.5)*K)],fill=(255,252,246),width=int(1.0*K))
        elif ex=='open': p.poly([(cx-2.3,my-1.4),(cx,my-1.9),(cx+2.2,my-1.4),(cx+1.8,my+2.4),(cx-1.8,my+2.4)],(128,38,46),(80,24,34),.6); p.ell(cx,my+1.7,1.2,.7,(214,110,110))
        elif ex=='angry': p.poly([(cx-3.2,my+1),(cx-2.4,my-.9),(cx+2.4,my-.9),(cx+3.2,my+1)],(128,38,46),(80,24,34),.6); p.d.line([((cx-2.4)*K,(my-.2)*K),((cx+2.4)*K,(my-.2)*K)],fill=(255,252,246),width=int(1.0*K))
        elif ex=='sad': p.line([(cx-2.8,my+.8),(cx-.2,my-.5),(cx+2.5,my+.8)],lip,.9,True)
        else: p.line([(cx-2.6,my),(cx,my+.15),(cx+2.4,my-.1)],lip,.85,True)
    if l.get('beard'):
        bt=tones(l['beard']); full=k in('kin','old','mer','bra'); 
        if full or k=='lul': 
            p.poly([(cx-jaw-2.2,43),(cx-jaw+1.8,48.4),(cx-4,46.3),(cx,45.8),(cx+4,46.3),(cx+jaw-1.8,48.4),(cx+jaw+2.2,43),(cx+jaw+.5,52),(cx+4,58 if full else 56),(cx,60 if full else 57),(cx-4,58 if full else 56),(cx-jaw-.5,52)],bt['l'],bt['o'],.8); p.poly([(cx+1,51),(cx+jaw-.5,48),(cx+jaw-.6,53),(cx+2,58)],bt['d'])
            p.poly([(cx-6.2,48.2),(cx-3,45.6),(cx,46.2),(cx+3,45.6),(cx+6,48.2),(cx,47.6)],bt['h'],bt['o'],.6); p.line([(cx-2.2,49.6),(cx+2,49.5)],(120,50,52),.9,True)
        else: p.poly([(cx-3.6,51),(cx,50),(cx+3.6,51),(cx+1.6,57),(cx-1.6,57)],bt['l'],bt['o'],.7); [p.line([(cx,45.8),(cx+s*3.4,46.6),(cx+s*4.2,48.8)],bt['o'],1.1,True) for s in(-1,1)]
    # front hair
    T=ht if hs in('hood','scarf') else hr
    if hs=='bald': [p.poly([(cx+s*12,30),(cx+s*16,33),(cx+s*15,42),(cx+s*12.6,40)],hr['l'],hr['o'],.8) for s in(-1,1)]
    elif hs in('hood','scarf'):
        OP=[(cx-19,42),(cx-18,24),(cx,8),(cx+18,24),(cx+19,42),(cx+15.5,56 if hs=='hood' else 50),(cx+12.6,44),(cx+12,31),(cx,22.5),(cx-12,31),(cx-12.6,44),(cx-15.5,56 if hs=='hood' else 50)]; Q=p.poly(OP,ht['l'],ht['o'],.9); p.shade(Q,[(cx+9,10),(cx+12,26),(cx+13,56),(cx+22,56),(cx+22,16)],ht['d']); p.line([(cx-14,26),(cx-7,15)],ht['h'],1.2,True)
        if hs=='hood': wt=tones((1.45,1.45,1.42)); p.poly([(cx-13,32),(cx-8,24),(cx,21),(cx+8,24),(cx+13,32),(cx+8,28),(cx,25.5),(cx-8,28)],wt['l'],wt['o'],.7)
        else: [lock(p,(cx+i*3,22),(cx+i*4.6,30.5),2.6,hr,1,False) for i in(-2,-1,0,1,2)]
    else:
        # crown of the head
        Q=p.poly([(cx-15.6,36),(cx-16.5,25),(cx-10,13.5),(cx,10.5),(cx+10,13.5),(cx+16.5,25),(cx+15.6,36),(cx+12,29),(cx,23),(cx-12,29)],hr['l'],hr['o'],.9); p.shade(Q,[(cx+8,12),(cx+11,24),(cx+14,38),(cx+20,36),(cx+18,18)],hr['d'])
        if hs not in('wild','curly'): p.line([(cx-12.5,22.5),(cx-6,18.4),(cx+1,17.6),(cx+8,20)],hr['h'],1.7,True)
        if hs=='wild': [lock(p,(cx+x0,17),(cx+x1,y1),3.6,hr,b_) for x0,x1,y1,b_ in((-9,-16,35,1),(9,16.5,34,-1),(-6,-9.5,32.5,1.5),(7,8.5,33,-1),(-1,-2.5,34.5,2),(3,4,31.5,1))]; [lock(p,(cx+x0,22),(cx+x1,y1),5,hr,b_) for x0,x1,y1,b_ in((-8,-15,3,-2),(8,17,4,2),(0,2,-1,1))]
        elif hs=='curly': [p.ell(cx+math.sin(a)*r_,24-math.cos(a)*r_*.8,5.2,4.8,hr['l'],hr['o']) or p.ell(cx+math.sin(a)*r_-1.2,22.6-math.cos(a)*r_*.8,1.5,1.0,hr['h']) for a,r_ in[(i*.52-1.6,13) for i in range(7)]+[(i*.7-1.05,6) for i in range(4)]]; [p.ell(cx+x_,29+abs(x_)*.12,3.7,3.4,hr['l'],hr['o']) for x_ in(-12,-7,-2,3,8,12.5)]
        else:
            part=-4 if fem else 5; n={'bob':5}.get(hs,5)
            tips=[(-15,38),(-10.5,33.5),(-5,32),(1.5,33),(7.5,32.5),(12.5,34),(15.4,39)] if hs in('bob','long','braid','crown','wind') else [(-14.6,34),(-10,31.5),(-5,30),(0,31.4),(5.5,29.8),(10.5,31.5),(14.6,34)]
            if hs=='bun' or k in('dre','kin'): tips=[(-14.8,35),(-13,30),(-9,25.5),(9,25.2),(13,30),(14.8,35)]
            for i,(tx,ty) in enumerate(tips): lock(p,(cx+part+(tx-part)*.42,17.5),(cx+tx,ty),3.3,hr,(1.6 if tx<part else -1.6),i%2==0)
        if hs in('bob','braid','long','wind','crown'): [lock(p,(cx+s*13.5,24),(cx+s*(14.6 if hs!='bob' else 13),56 if hs in('long','braid') else 52),3.6,hr,s*-2.6) for s in(-1,1)]
        if hs=='braid':
            x,y=cx-15,56
            for i in range(4): p.ell(x+math.sin(i*2)*1.0,y+i*5.4,4.2-.3*i,3.6,hr['l'],hr['o']); p.line([(x-2,y+i*5.4-1),(x+1,y+i*5.4+1.5)],hr['d'],1)
        if hs=='bun': Q=p.ell(cx+3,8.5,8,6.4,hr['l'],hr['o'],.9); p.line([(cx-2,8),(cx+3,5),(cx+8,7)],hr['h'],1.1,True); p.line([(cx-3,11),(cx+4,13),(cx+9,10)],hr['d'],1.2,True)
    if hs=='helm': Q=p.poly([(cx-18,30),(cx-17,18),(cx-8,8),(cx,6),(cx+8,8),(cx+17,18),(cx+18,30),(cx,25)],ht['l'],ht['o']); p.shade(Q,[(cx+6,6),(cx+10,18),(cx+10,32),(cx+22,32),(cx+20,8)],ht['d']); p.poly([(cx-19,27),(cx,22),(cx+19,27),(cx+19,32),(cx,27),(cx-19,32)],GO['l'],GO['o'],.8); p.line([(cx-11,19),(cx-5,11)],ht['h'],1.8,True); p.poly([(cx-2,7),(cx,-1),(cx+2,7)],GO['l'],GO['o'],.7)
    if hs=='cap': Q=p.poly([(cx-17,25),(cx-17,14),(cx,7),(cx+17,14),(cx+17,25),(cx,22)],ht['l'],ht['o']); p.shade(Q,[(cx+6,6),(cx+9,26),(cx+20,28),(cx+20,10)],ht['d']); p.poly([(cx-18,25),(cx,20.5),(cx+18,25),(cx+16,29.5),(cx,26),(cx-16,29.5)],ht['m'],ht['o'],.8); p.line([(cx-12,16),(cx-4,11)],ht['h'],1.5,True)
    if hs=='crown': p.poly([(cx-14,20),(cx-15,9),(cx-8,14),(cx-6,5),(cx,12),(cx+6,5),(cx+8,14),(cx+15,9),(cx+14,20),(cx,16)],GO['l'],GO['o'],.8,False); [p.ell(cx+x_,16+abs(x_)*.12,1.2,1.4,(200,60,70)) for x_ in(-8,0,8)]
    if l.get('goggles'):
        p.line([(cx-16,24),(cx,18),(cx+16,24)],(72,42,34),3.2)
        for s in(-1,1): p.ell(cx+s*7.2,20.5,6.2,5.4,GO['m'],GO['o'],.9); p.ell(cx+s*7.2,20.5,4.3,3.7,(70,150,170),(40,60,70),.6); p.line([(cx+s*7.2-2.6,19.8),(cx+s*7.2+.4,18.4)],(214,246,250),1.2,True)
    if l.get('glasses'): [p.ell(cx+s*6.5-.4,38.8+fy,5.4,5.2,None,GO['o'],1.3) or p.ell(cx+s*6.5-.4,38.8+fy,5.2,5.0,None,GO['l'],.75) for s in(-1,1)]; p.line([(cx-1.8,38),(cx+1,38)],GO['m'],.9)
    if l.get('sil'):
        g=p.im.convert('L'); a=np.asarray(p.im).copy(); m=np.asarray(g); 
    if BIG: return p.im
    out=p.im.resize((W,H),Image.LANCZOS); out=out.filter(ImageFilter.UnsharpMask(1,60,0)); return out.quantize(48,dither=0).convert('RGB')
EX=['base','smile','sad','angry','open','shut']
if __name__=='__main__':
    ks=list(L); S=Image.new('RGB',(64*13,80*3+80*2))
    for i,k in enumerate(ks): S.paste(bust(k),(i%13*64,i//13*80))
    for i,(k,e) in enumerate([(k,e) for k in('caz','sev') for e in EX]): S.paste(bust(k,e),(i%13*64,240))
    S.resize((S.width*2,S.height*2),0).save('scratch/s.png')
