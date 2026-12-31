"""The remaining pages of the Songbook: Items, Orders, Songbook, Camp, Options. Pictures only: nothing here is game code."""
from uis import *
def ncaz(n,k=2):
    """a frame from the new sprite sheet, feet at the bottom edge"""
    a=np.asarray(Image.open(P+f'gen/cz/{n}.png').convert('RGBA')).astype(float)/255; ys=np.flatnonzero(a[...,3].any(1)); xs=np.flatnonzero(a[...,3].any(0)); c=70-xs.min(); a=a[ys.min():ys.max()+1]; 
    r=max(70-xs.min(),xs.max()-70)+1; a=a[:,max(0,70-r):70+r]; return np.repeat(np.repeat(a,k,0),k,1)
def photo(a,x,y,w,h,r=-1.,box=None,cor=30):
    """a picture stuck in the book with paper corners"""
    if box: X,Y,bw,bh=box; a=a[Y:Y+bh,X:X+bw]
    im=img(a).resize((w*2,h*2),Image.LANCZOS); f=__import__('io').BytesIO(); im.save(f,'PNG'); d=__import__('base64').b64encode(f.getvalue()).decode()
    b=f'<g transform="rotate({r} {x+w/2} {y+h/2})"><g filter="url(#ds)"><rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+18}" fill="#fffaf0" stroke="#a5763f" stroke-width="1.200"/></g><image href="data:image/png;base64,{d}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/>'
    return b+''.join(f'<path d="M0 0H{cor}L0 {cor}Z" transform="translate({X},{Y}) rotate({q})" fill="#7a3a2c" stroke="#4a1f1c" stroke-width="1" opacity=".95"/>' for X,Y,q in((x-14,y-14,0),(x+w+14,y-14,90),(x+w+14,y+h+14,180),(x-14,y+h+14,270)))+'</g>'
# ------------------------------------------------------------------ small painted things, 64 square
O='stroke="#4a2a18" stroke-width="2.200" stroke-linejoin="round" stroke-linecap="round"'
ID='''<defs>
<linearGradient id="crst" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9a552"/><stop offset=".55" stop-color="#c47a35"/><stop offset="1" stop-color="#8a4b22"/></linearGradient>
<linearGradient id="crmb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1cc"/><stop offset="1" stop-color="#ecca8c"/></linearGradient>
<linearGradient id="chs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#e8a93c"/></linearGradient>
<linearGradient id="tin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2f6b58"/><stop offset=".35" stop-color="#5da085"/><stop offset="1" stop-color="#234f44"/></linearGradient>
<linearGradient id="gls" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f6c766"/><stop offset=".3" stop-color="#ffe9a8"/><stop offset="1" stop-color="#c77a22"/></linearGradient>
<linearGradient id="blu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4f86b8"/><stop offset=".3" stop-color="#a9d2ea"/><stop offset="1" stop-color="#2f5a88"/></linearGradient>
<linearGradient id="irn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a4350"/><stop offset=".28" stop-color="#8b8292"/><stop offset="1" stop-color="#2f2935"/></linearGradient>
</defs>'''
IT={
'bread':f'<path d="M8 42C4 24 16 12 34 13c16 1 24 10 23 22-1 9-5 14-9 15H16c-4 0-7-3-8-8z" fill="url(#crst)" {O}/><path d="M8 42C5 30 11 21 19 21s13 8 12 18c-1 7-4 11-8 11h-7c-4 0-7-3-8-8z" fill="url(#crmb)" {O}/><path d="M14 33c2-4 5-4 7-2M17 42c2 1 5 1 7-1" stroke="#cfa063" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M34 19c4 1 6 4 6 8M44 20c4 2 6 5 6 9" stroke="#ffe0a0" stroke-width="3" fill="none" stroke-linecap="round" opacity=".85"/>',
'pie':f'<path d="M6 34h52l-6 17c-1 3-3 4-6 4H18c-3 0-5-1-6-4z" fill="url(#irn)" {O}/><path d="M4 34c0-13 13-20 28-20s28 7 28 20c0 3-3 5-6 3-3 3-6 3-9 0-3 3-6 3-9 0-3 3-6 3-9 0-3 3-6 3-9 0-3 3-6 3-9 0-3 2-5 0-5-3z" fill="url(#crst)" {O}/><path d="M27 22l5 6M37 22l-5 6M20 27l-3 4M44 27l3 4" stroke="#7a3f1c" stroke-width="2.600" fill="none" stroke-linecap="round"/><path d="M12 28c3-6 8-9 14-10" stroke="#ffe0a0" stroke-width="3" fill="none" stroke-linecap="round" opacity=".85"/><path d="M28 9c-3-3 2-4 0-8M37 10c-3-3 2-4 0-7" stroke="#b08d58" stroke-width="2.200" fill="none" stroke-linecap="round" opacity=".8"/>',
'tea':f'<path d="M14 20h36v32c0 3-2 5-5 5H19c-3 0-5-2-5-5z" fill="url(#tin)" {O}/><path d="M12 13h40c1 0 2 1 2 2v7H10v-7c0-1 1-2 2-2z" fill="url(#brs)" {O}/><rect x="19" y="29" width="26" height="19" rx="2" fill="#fbeecb" {O}/><path d="M32 45c-7-3-7-10-1-13 7 3 7 10 1 13zM32 33v11" fill="#5da085" stroke="#2f6b58" stroke-width="1.600"/><path d="M19 24v3" stroke="#d6f0e0" stroke-width="3" stroke-linecap="round" opacity=".7"/>',
'cheese':f'<path d="M5 38L44 14c9 3 14 11 14 22v2z" fill="#ffeeb5" {O}/><path d="M5 38h53v14c0 2-1 3-3 3H8c-2 0-3-1-3-3z" fill="url(#chs)" {O}/><ellipse cx="19" cy="47" rx="5" ry="4" fill="#c98426"/><ellipse cx="37" cy="45" rx="3.500" ry="3" fill="#c98426"/><ellipse cx="49" cy="50" rx="4" ry="3" fill="#c98426"/><ellipse cx="41" cy="28" rx="5" ry="3" fill="#e0b355"/><path d="M10 42h16" stroke="#fff6d2" stroke-width="2.400" stroke-linecap="round" opacity=".8"/>',
'plaster':f'<g transform="rotate(-38 32 34)"><rect x="3" y="25" width="58" height="18" rx="9" fill="#e2ad80" {O}/><rect x="21" y="25" width="22" height="18" fill="#f3d3ac" stroke="#4a2a18" stroke-width="1.500"/><g fill="#a56a44"><circle cx="10" cy="31" r="1.500"/><circle cx="15" cy="36" r="1.500"/><circle cx="10" cy="38" r="1.500"/><circle cx="54" cy="31" r="1.500"/><circle cx="49" cy="36" r="1.500"/><circle cx="54" cy="38" r="1.500"/></g></g><g transform="rotate(38 32 34)"><rect x="3" y="25" width="58" height="18" rx="9" fill="#eebf92" {O}/><rect x="21" y="25" width="22" height="18" fill="#fbe3c2" stroke="#4a2a18" stroke-width="1.500"/><g fill="#a56a44"><circle cx="10" cy="31" r="1.500"/><circle cx="15" cy="36" r="1.500"/><circle cx="10" cy="38" r="1.500"/><circle cx="54" cy="31" r="1.500"/><circle cx="49" cy="36" r="1.500"/><circle cx="54" cy="38" r="1.500"/></g></g>',
'oil':f'<path d="M26 14h12v9c8 3 13 10 13 18 0 10-5 16-9 16H22c-4 0-9-6-9-16 0-8 5-15 13-18z" fill="#fff4d2" fill-opacity=".85" {O}/><path d="M15 38c6-4 11 2 17-1s11-2 17 0c1 11-3 18-7 18H22c-4 0-8-7-7-17z" fill="url(#gls)"/><path d="M26 14h12v9c8 3 13 10 13 18 0 10-5 16-9 16H22c-4 0-9-6-9-16 0-8 5-15 13-18z" fill="none" {O}/><rect x="25" y="5" width="14" height="11" rx="2.500" fill="#b5834e" {O}/><path d="M19 35c1-4 3-6 6-8" stroke="#fff" stroke-width="3.400" fill="none" stroke-linecap="round" opacity=".9"/><path d="M33 53c-6-2-5-8-1-12 4 4 6 9 1 12z" fill="#d9563f" stroke="#7a2418" stroke-width="1.500"/>',
'salts':f'<path d="M24 20h16v5c5 2 7 6 7 11v15c0 3-2 5-5 5H22c-3 0-5-2-5-5V36c0-5 2-9 7-11z" fill="url(#blu)" {O}/><path d="M32 3c6 0 9 3 9 7s-3 6-5 6v5h-8v-5c-2 0-5-2-5-6s3-7 9-7z" fill="#d8eef8" {O}/><rect x="17" y="35" width="30" height="13" fill="#fbeecb" stroke="#4a2a18" stroke-width="1.600"/><path d="M21 40h22M21 44h15" stroke="#8a6244" stroke-width="1.800" stroke-linecap="round"/><path d="M22 31c0-2 1-3 3-4" stroke="#fff" stroke-width="2.600" fill="none" stroke-linecap="round"/>',
'button':f'<circle cx="32" cy="33" r="22" fill="url(#brs)" {O}/><circle cx="32" cy="33" r="15" fill="none" stroke="#7a4a1c" stroke-width="2.200"/><g fill="#4a2a18"><circle cx="27" cy="28" r="2.600"/><circle cx="37" cy="28" r="2.600"/><circle cx="27" cy="38" r="2.600"/><circle cx="37" cy="38" r="2.600"/></g><path d="M15 27c3-7 8-10 14-11" stroke="#fff3cf" stroke-width="3" fill="none" stroke-linecap="round" opacity=".85"/>'}
def it(n,x,y,s=.62): return f'<g transform="translate({x},{y}) scale({s})" filter="url(#ds)">{IT[n]}</g>'
def turn(x0,x1,l,r,y=64):
    """turn to the page part before or after, inside the right page"""
    return key(x0,y,'L1',46)+tx(x0+23,y+49,l,17,c=DIM,a='middle',it=True,w=800)+key(x1-46,y,'R1',46)+tx(x1-23,y+49,r,17,c=DIM,a='middle',it=True,w=800)
def small(k,x,y,w,h):
    return bust(k,x,y,w,h,1.30) if k in BUST else blank(x+4,y+6,w-10,h-10,'','portrait|to come',13)
# ------------------------------------------------------------------ Items
def items():
    a=world(daytown(),.8); b=book('Items')+ID; b+=head(140,518,'Items','12 in the bag')
    L=[('bread','Heel of Bread','for one friend',4),('pie','Underfoot Pie','for one friend',2),('tea','Pocket Tea','Verve, in a fight',2),('cheese','Hill Cheese','strength, in a fight',1),('plaster','Sticking Plaster','a cure, in a fight',1),('oil','Lamp Oil','to throw, in a fight',1),('salts','Smelling Salts','for a fallen friend',1)]
    for i,(k,n,w_,q) in enumerate(L):
        y=146+i*56; on=i==1
        if on: b+=sel(84,y,498,52)+lid(48,y+2,.80)
        c=AMB if on else INK; b+=it(k,98,y+6,.63)+tx(152,y+35,n,26,w=800 if on or i<2 else 700,c=c)+dots(164+tw(n,26,800),500-tw(w_,18),y+32)+tx(512,y+34,w_,18,c='#7a4218' if on else DIM,a='end')+tx(568,y+36,q,27,w=900,c=c,a='end')
    b+=rule(88,572,548)+tx(88,572,'Kept safe',17,c=DIM,it=True,w=800)+it('button',92,582,.62)+tx(146,608,'A Coat Button',23,w=800)+tx(146,630,'Severine’s. She said not to ask.',18,c=DIM)
    # right page: who gets it
    b+=head(658,1180,'Who gets it?')
    b+=f'<g><circle cx="722" cy="166" r="44" fill="#ffd98a" opacity=".55" filter="url(#soft)"/></g>'+it('pie',680,122,1.32)+tx(780,160,'Underfoot Pie',27,w=800)+tx(780,187,'Mends most of one friend’s health.',20,c=DIM)+tx(780,210,'Gravy included.',20,c=DIM,it=True)
    for i,k in enumerate(('caz','sev','zen','bri')):
        nm,col,_=HERO[k]; lv,hp,mx,*_r=STAT[k]; y=226+i*84; on=k=='zen'; full=hp==mx; new=min(mx,hp+int(mx*.7)); X=776
        if on: b+=sel(670,y+2,500,80)+lid(634,y+16,.80)
        b+=f'<g opacity="{.5 if full else 1}">'+(small(k,678,y+4,80,78) if k in BUST else blank(684,y+9,70,66,'','portrait|to come',13))+sc(X,y+31,nm,25,col)+'</g>'
        if full: b+=tx(1156,y+31,'does not need it',18,c=DIM,a='end',it=True,w=800)
        else:
            s=f'{new}'; b+=tx(1156,y+34,s,29,w=900,c=GRN,a='end'); z=1156-tw(s,29,900); b+=arrow(z-32,y+25,GRN,20)+tx(z-40,y+33,hp,23,w=800,a='end',c=INK)
        W_=376; b+=f'<g opacity="{.5 if full else 1}">'+U.bar(X+2,y+50,W_,12,hp/mx)+'</g>'
        if not full: x0=X+2+W_*hp/mx; b+=f'<rect x="{x0:.0f}" y="{y+51}" width="{W_*(new-hp)/mx-2:.0f}" height="10" rx="4" fill="#5fbf6e"/><rect x="{x0:.0f}" y="{y+52.5}" width="{W_*(new-hp)/mx-4:.0f}" height="3" rx="1.500" fill="#d3f5c8" opacity=".85"/>'
        if i<3 and not on and i!=1: b+=rule(676,1164,y+84,o=.5)
    b+=rule(676,1164,572)+hints([('A','Give it to her'),('X','Mend everybody'),('B','Back')],1164,590,20)
    over(a,U.render(b,'items')); return a
# ------------------------------------------------------------------ Orders
def ordpic():
    """what the order does, shown once: Severine stops the hook on its way to Caz"""
    from fight import putcrane,halfpix
    b=bg('bgstrand',sat=.92); far=np.clip((400-yy)/60,0,1)[...,None]; bl=np.stack([nd.gaussian_filter(b[...,i],1.) for i in range(3)],-1); b=b*(1-far)+(bl*.92+np.array([.80,.90,.97])*.08)*far
    a=S.grid(b); C,cx=putcrane(46,1010); cr=(cx,590); sv=(452,560); cz=(716,606)
    l=a.mean(-1,keepdims=True); a[:]=(l+(a-l)*.82)*np.array([.78,.80,.92]); d=((xx-1000)/330)**2+((yy-450)/340)**2; p=halfpix(np.clip(1.18-d,0,1)**.8); p=np.round(p*14)/14; mix=np.clip(p*.80,0,.94)[...,None]; am=np.clip(l*1.15,0,1)**.9*np.array([1.34,.86,.30])+np.array([.10,.045,.0]); a[:]=a*(1-mix)+am*mix
    V=lit(fig('sevb',1,.205)); Z=lit(ncaz('05_guard_1')); shadow(a,C,cr[0],cr[1]-16,dx=.42,sq=.17,k=.5,soft=3)
    c=C.copy(); lum=c[...,:3].mean(-1,keepdims=True); ramp=np.clip(lum**.80*1.25,0,1)*np.array([1.22,.80,.30])+np.array([.10,.03,.0]); c[...,:3]=np.clip(c[...,:3]*.26+ramp*.80,0,1); m=c[...,3]>0; e=m&~nd.binary_erosion(m,iterations=2,border_value=0); c[e,:3]=c[e,:3]*.25+np.array([1,.90,.55])*.75
    G=layer(c,*cr); screen(a,nd.gaussian_filter(G[...,3],11)[...,None]*np.array([.60,.33,.08])); over(a,G)
    shadow(a,V,*sv,dx=.6,sq=.2,k=.7); over(a,layer(V,*sv)); shadow(a,Z,*cz,dx=.6,sq=.2,k=.7); over(a,layer(Z,*cz)); bloom(a,.84,13,.26); return a
def orders():
    a=world(daytown(),.8); b=book('Orders'); b+=head(78,596,'Orders','What each friend does while you play another.')
    O_={'caz':('Attack','Fights the nearest foe.'),'sev':('Hold for me','Freezes what is about to hit you.'),'zen':('Support','Heals first, then casts.'),'bri':('Follow me','Goes for the foe you are fighting.')}
    for i,k in enumerate(('caz','sev','zen','bri')):
        nm,col,_=HERO[k]; y=146+i*120; on=k=='sev'; X=202
        if on: b+=sel(84,y+2,498,114)+lid(48,y+34,.80)
        b+=bust(k,92,y+6,100,106,1.24)+sc(X,y+34,nm,27,col)
        if k=='caz': b+=tx(568,y+33,'you play Caz now',18,c=DIM,a='end',it=True,w=800)
        o,d=O_[k]; b+=f'<path d="M{X} {y+45}h366v36h-366z" fill="#fff8e2" fill-opacity="{.92 if on else .6}" stroke="{"#a5642a" if on else "#b98a50"}" stroke-width="{2 if on else 1.4}"/>'+tx(X+183,y+71,o,23,w=800,a='middle',c=AMB if on else INK)
        if on: b+=f'<path d="M{X+20} {y+63}l12 -9v18zM{X+346} {y+63}l-12 -9v18z" fill="#a5322f"/>'
        b+=tx(X,y+103,d,19,c='#7a4218' if on else DIM)
        if i<3 and i not in(0,1): b+=rule(88,572,y+119,o=.5)
    b+=head(658,1180,'Hold for me')
    b+=photo(ordpic(),690,136,460,214,-1.,(196,104,1084,504))
    b+=tx(920,394,'Saves Verve, and freezes whatever is',21,a='middle')+tx(920,420,'about to hit the friend you are playing.',21,a='middle')
    L=[('Attack',['caz']),('Defend',[]),('Support',['zen']),('Follow me',['bri']),('Hold for me',['sev']),('Load up',[])]
    for i,(n,w_) in enumerate(L):
        x=676+(i%2)*248; y=440+i//2*42; on=i==4
        b+=(sel(x,y,238,36) if on else f'<path d="M{x} {y}h238v36h-238z" fill="#fff8e2" fill-opacity=".7" stroke="#b98a50" stroke-width="1.400"/>')+tx(x+14,y+26,n,22,w=800 if on or w_ else 700,c=AMB if on else INK)
        for j,k in enumerate(w_): nm,col,_=HERO[k]; b+=sc(x+226,y+25,nm,17,col,'end')
    b+=rule(676,1164,574)+hints([('A','Give the order'),('X','Give it to all'),('B','Back')],1164,590,20)
    over(a,U.render(b,'orders')); return a
# ------------------------------------------------------------------ the song itself
def song():
    a=world(nt(),.8); b=book('Songbook')+ID; b+=head(78,596,'Seven Went Down','Every town sings it. One verse is missing.')
    V=['One went down with an axe in hand,','Two went down where the lances stand,','Three went down with a tune half planned,','Four went down, and she took a friend,']; K=['caz','sev','zen','bri']; G=['Galliard','Ottoline','Fennimore','Pell and Mell']
    for i in range(7):
        y=150+i*62; f=i<4
        b+=('' if f else U.staff(284 if i<6 else 140,572,y+3 if i==6 else y+10,8 if i==6 else 6,.5,1.2))+tx(98,y+36,i+1,30,w=900,c='#a35a14' if f else '#b98a50')
        if f:
            nm,col,_=HERO[K[i]]; b+=tx(146,y+30,V[i],23,w=800)+note(128,y+2,.0)+tx(146,y+52,f'{G[i]}, with {nm}',17,c=col,it=True,w=800)
        elif i<6: b+=tx(146,y+30,'not heard yet',21,c='#a98a5e',it=True,w=700)
        else: b+=f'<path d="M136 {y-3}h442v45h-442z" fill="#ffd98a" opacity=".42" filter="url(#soft)"/>'+U.staff(140,572,y+3,8,.75,1.4)+tx(146,y+30,'',20)
    b+=tx(330,612,'Nobody anywhere sings a seventh.',20,a='middle',c=DIM,it=True,w=700)
    b+=head(720,1118,'Errands','The Second Helping, Tor Kessel')+turn(676,1164,'Said','Tunes')
    E=[('One goat, on the library roof.','bri',('caz','zen')),('One library book, thirty-four years overdue.','zen',('sev','bri')),('One pump, public. It groans.','caz',('sev','zen'))]
    for i,(t,p,q) in enumerate(E):
        y=146+i*78; on=i==0
        if on: b+=sel(672,y,496,72)+lid(634,y+12,.80)
        b+=f'<rect x="690" y="{y+14}" width="20" height="20" rx="3" fill="#fff8e2" stroke="{"#a5642a" if on else "#a5763f"}" stroke-width="2"/>'+tx(724,y+32,t,23,w=800 if on else 700,c=AMB if on else INK)
        x=724; b+=sc(x,y+58,HERO[p][0],19,HERO[p][1]); x+=tw(HERO[p][0],19,800,'AlegSC')+8
        b+=tx(x-6,y+58,', with',18,c='#7a4218' if on else DIM); x+=tw(', with',18)-3
        for j,k in enumerate(q):
            b+=sc(x,y+58,HERO[k][0],19,HERO[k][1]); x+=tw(HERO[k][0],19,800,'AlegSC')+7
            if j==0: b+=tx(x,y+58,'or',18,c='#7a4218' if on else DIM); x+=tw('or',18)+7
        if i in(1,): b+=rule(680,1160,y+75,o=.5)
    y=388; b+=rule(676,1164,y)+sc(676,y+28,'Done in Underfoot',20,'#8a4a22')
    for i,t in enumerate(('Hallowmast: fetch one pie.','One bolt, loose.','One swing, too low.','One saying, out of date.')):
        x=676+(i%2)*262; Y=y+58+i//2*30; b+=f'<path d="M{x+2} {Y-8}l6 7 11 -15" fill="none" stroke="{GRN}" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round"/>'+tx(x+28,Y,t,19,c=DIM)
    y=500; b+=rule(676,1164,y)+sc(676,y+28,'How they sing it here',20,'#8a4a22')+tx(676,y+56,'Kessel kitchens: “Down with the barrels,',20,it=True)+tx(1164,y+56,'the third from the wall.”',20,it=True,a='end') if False else rule(676,1164,y)+sc(676,y+28,'How they sing it here',20,'#8a4a22')+tx(676,y+53,'“Down with the barrels, the third from the wall.”',21,it=True)
    b+=rule(676,1164,574)+hints([('A','Show me on the map'),('B','Back')],1164,590,24)
    over(a,U.render(b,'song')); return a
# ------------------------------------------------------------------ Camp
def flame(a,x,y,w,h,seed=3):
    """a fire in the same square pixels as the figures: three tongues, leaning with the wind"""
    r_=np.random.default_rng(seed); n=nd.gaussian_filter(r_.random((360,640)),(7,3)); n=(n-n.min())/(n.max()-n.min()); X=(xx[::2,::2]-x)/w; Y=(y-yy[::2,::2])/h; v=np.full((360,640),-1.)
    for cx,wd,ht,ln,ph in((-.02,.34,1.0,.10,.2),(-.27,.20,.60,-.07,1.7),(.25,.21,.70,.13,3.1),(.10,.16,.84,.22,4.4)):
        t=np.clip(Y/ht,0,1); mid=cx+ln*t**1.6+.055*np.sin(t*7+ph)*t; hw=wd*(1-t)**.62*(.72+.5*np.sin(np.clip(t*3.1+.55,0,3.14159))); u=1-np.abs(X-mid)/np.maximum(hw,1e-3); u=np.where((Y>0)&(Y<ht),u-t*.30+(n-.5)*.42*t,-1); v=np.maximum(v,u)
    for th,c in((.0,(.70,.17,.07)),(.17,(.95,.38,.09)),(.38,(1.,.64,.17)),(.60,(1.,.86,.42)),(.80,(1.,.97,.78))): m=np.repeat(np.repeat(v>th,2,0),2,1); a[m]=np.array(c)
    for _ in range(22): py=int(y-h*r_.uniform(.8,2.3))//2*2; px=int(x+r_.normal(0,w*.35)+(y-py)*.10)//2*2; a[py:py+2,px:px+2]=(1.,.70,.28)
def logs(o,x,y,s=1.):
    """split logs round the fire, on the pixel grid"""
    from PIL import ImageDraw
    im=Image.new('RGBA',(640,360)); d=ImageDraw.Draw(im); X,Y=x//2,y//2
    for dx,dy,ex,ey,c in((-26,2,14,-6,(86,52,36)),(26,2,-14,-6,(74,44,32)),(-20,6,22,5,(104,64,42))):
        d.line((X+dx,Y+dy,X+ex,Y+ey),fill=(36,20,20),width=9); d.line((X+dx,Y+dy,X+ex,Y+ey),fill=c,width=7); d.line((X+dx,Y+dy-2,X+ex,Y+ey-2),fill=tuple(int(v*1.5) for v in c),width=1); d.ellipse((X+dx-3,Y+dy-4,X+dx+3,Y+dy+4),fill=(196,142,92),outline=(36,20,20))
    for i in range(11): t=i/10*6.283; px=X+int(38*np.cos(t)); py=Y+4+int(9*np.sin(t)); d.ellipse((px-5,py-4,px+5,py+3),fill=(92,84,98) if np.sin(t)>0 else (70,62,80),outline=(34,28,42)); d.line((px-2,py-3,px+2,py-3),fill=(150,138,146))
    m=np.asarray(im).astype(float)/255; return np.repeat(np.repeat(m,2,0),2,1)
def camppic():
    from dusk import duskbase
    o,amb,T,raw,hz=duskbase(0,40,1.10,star=None,pool=.0,huts=False); o=o*np.array([.17,.22,.46]); amb=np.array([.10,.11,.22])
    fx,fy=640,560; L=[(fx,fy-50,300,(1.,.56,.20),2.6)]; E=field([(fx,fy-30,330,(1.,.52,.18),1.9,.42),(fx,fy-60,210,(1.,.50,.18),.7)]); o+=lin(raw)*E
    M=np.asarray(Image.open(P+'gen/strand_sky.png').convert('L').resize((640,360),Image.BOX,box=(0,40,W/1.10,40+H/1.10))); M=nd.minimum_filter(np.repeat(np.repeat(M,2,0),2,1),5); r=np.random.default_rng(8)
    for _ in range(300):
        x,y=int(r.uniform(0,W))//2*2,int(r.uniform(0,1)**1.4*200)//2*2; o[y:y+2,x:x+2]+=r.uniform(.05,.5)*np.array([1,.94,.86])*(M[y,x]>230)
    Z=ncaz('01_idle_in_town_1',2); V=fig('sevb',2,.200); 
    for s,x,y in((Z,480,560),(V,806,556)): groundshadow(o,s,x,y,[(fx,fy-20,260,(1,1,1),1.)],.7); put(o,relit(s,x,y,amb*1.7,L,rimk=1.8),x,y)
    g=logs(o,fx,fy); m=g[...,3:]; o[:]=o*(1-m)+m*lin(g[...,:3])*np.array([2.0,1.25,.8])
    a=tone(o*1.9,2.4); flame(a,fx,fy-2,78,118); glow(a,[(fx,fy-56,120,(1,.5,.16),.55),(fx,fy-40,44,(1,.8,.5),.5)]); bloom(a,.72,16,.45); vignette(a,.34); return a
def camp():
    cp=camppic(); a=world(cp,.7); b=book('Camp')+ID; b+=head(78,596,'Camp','Day 3, nightfall. The shore road.')
    b+=photo(cp,118,158,428,222,-1.,(262,196,776,403))
    L=[('Cook something','3 things for the pot'),('Sleep until morning','mends everybody'),('Quick save','keeps one page'),('Move on','')]
    for i,(n,s) in enumerate(L):
        y=412+i*47; on=i==0
        if on: b+=sel(84,y-1,498,43)+lid(48,y-4,.80)
        c=AMB if on else INK; b+=tx(108,y+30,n,27,w=800,c=c)+(dots(120+tw(n,27,800),556-tw(s,20),y+27)+tx(568,y+30,s,20,c='#7a4218' if on else DIM,a='end') if s else '')
    b+=tx(330,622,'The fire’s going. A night’s sleep mends everybody.',18,a='middle',c=DIM,it=True,w=700)
    b+=head(658,1180,'The Pot','A good meal lasts until the next rest.')
    D=[('Gran’s Soup','2','Health','+12%'),('Tinned Anything','1','Guard','+12%'),('Tide Porridge','2','Strength','+12%')]
    b+=tx(990,162,'It needs',17,c=DIM,a='end',it=True,w=800)+tx(1164,162,'It gives',17,c=DIM,a='end',it=True,w=800)
    for i in range(6):
        y=170+i*42
        if i<3:
            n,q,s,p=D[i]; on=i==0; c=AMB if on else INK
            if on: b+=sel(672,y,496,40)+lid(634,y-4,.80)
            b+=tx(690,y+29,n,25,w=800 if on else 700,c=c)+dots(702+tw(n,25,800),958,y+26)+tx(984,y+29,q,24,w=900,a='end',c=c)+tx(1100,y+28,s,20,a='end',c='#7a4218' if on else DIM)+tx(1156,y+29,p,21,w=900,a='end',c=GRN)
        else: b+=tx(690,y+28,'a dish still to learn',20,c='#a98a5e',it=True,w=700)+f'<path d="M864 {y+24}H1156" stroke="#b98a50" stroke-width="1.300" opacity=".4"/>'
    y=432; b+=rule(676,1164,y)+sc(676,y+30,'If you make Gran’s Soup',21,'#8a4a22')
    for i,(k,o_,n) in enumerate((('caz',348,int(348*1.12)),('sev',325,int(325*1.12)))):
        x=676+i*248; nm,col,_=HERO[k]; b+=f'<path d="M{x} {y+44}h238v82h-238z" fill="#dff0cf" fill-opacity=".7" stroke="{GRN}" stroke-width="1.400"/>'+face(*BUST[k],x+2,y+30,104,(x-6,y+26,86,100))+sc(x+84,y+72,nm,22,col)+tx(x+84,y+110,o_,23,w=800)+arrow(x+84+tw(str(o_),23,800)+7,y+103,GRN,18)+tx(x+160,y+111,n,29,w=900,c=GRN)
    b+=rule(676,1164,574)+tx(676,612,'Galliard will ask how it tastes.',18,c=DIM,it=True,w=700)+hints([('A','Cook it'),('B','Back')],1164,590,20)
    over(a,U.render(b,'camp')); return a
# ------------------------------------------------------------------ Options
def biglid(x,y,s,rot=0,dy=0,string=False,rattle=False):
    """Pottle's pot, with the lid as the player has left it"""
    p=f'<g transform="translate({x},{y}) scale({s})">'
    p+=f'<ellipse cx="0" cy="62" rx="44" ry="6" fill="#6b4326" opacity=".30"/><path d="M-36 8h72c2 22-2 42-14 52h-44C-34 50-38 30-36 8z" fill="url(#irn)" {O}/><path d="M-41 4h82c3 0 3 8 0 8h-82c-3 0-3-8 0-8z" fill="#5d5565" {O}/><path d="M-41 14c-12 0-12 16-2 16M41 14c12 0 12 16 2 16" fill="none" stroke="#4a2a18" stroke-width="7" stroke-linecap="round"/><path d="M-41 14c-12 0-12 16-2 16M41 14c12 0 12 16 2 16" fill="none" stroke="#8b8292" stroke-width="3" stroke-linecap="round"/><path d="M-26 20c0 14 2 24 7 32" stroke="#c9c1d0" stroke-width="3.600" fill="none" stroke-linecap="round" opacity=".6"/>'
    if rattle: p+='<path d="M-20 -4c4 3 36 3 42 -4" stroke="#fff" stroke-width="5" opacity=".7" stroke-linecap="round" fill="none"/>'
    p+=f'<g transform="translate(0,{dy}) rotate({rot})"><path d="M-37 1C-34 -22 -17 -30 0 -30S34 -22 37 1Z" fill="url(#brs)" {O}/><rect x="-41" y="-1" width="82" height="8" rx="4" fill="#a9692b" {O}/><circle cx="0" cy="-35" r="7" fill="#d9563f" stroke="#5a1f1c" stroke-width="2.200"/><path d="M-25 -9C-22 -18 -14 -22 -6 -23" stroke="#fff3cf" stroke-width="4" fill="none" stroke-linecap="round" opacity=".85"/></g>'
    if rattle: p+='<g stroke="#a5322f" stroke-width="3" stroke-linecap="round" fill="none"><path d="M-50 -14c-6 -5 -6 -13 0 -18M-59 -10c-9 -8 -9 -20 0 -28M48 -30c7 -4 8 -12 3 -18M57 -28c10 -6 12 -18 5 -27"/></g>'
    if string: p+='<g fill="none" stroke-linecap="round"><path d="M-18 -26C-22 0 -22 40 -16 60M18 -26C22 0 22 40 16 60M-40 22C-14 30 14 30 40 22" stroke="#4a2a18" stroke-width="6.400"/><path d="M-18 -26C-22 0 -22 40 -16 60M18 -26C22 0 22 40 16 60M-40 22C-14 30 14 30 40 22" stroke="#ecd3a0" stroke-width="3.400"/><path d="M0 28C-16 14 -24 30 0 29C24 30 16 14 0 28M-2 30l-9 15M2 30l10 14" stroke="#4a2a18" stroke-width="6.400"/><path d="M0 28C-16 14 -24 30 0 29C24 30 16 14 0 28M-2 30l-9 15M2 30l10 14" stroke="#ecd3a0" stroke-width="3.400"/></g>'
    return p+'</g>'
def options():
    a=world(daytown(),.8); b=book('Options')+ID; b+=head(78,596,'Options')
    L=[('Music',7),('Sounds',9),('Voices',8),('Words appear','Normal'),('Word size','Large'),('Difficulty','Normal'),('Battle control','Assisted'),('Pottle’s lid','Sitting normally'),('Screen','Full')]
    for i,(n,v) in enumerate(L):
        y=134+i*46; on=i==7; c=AMB if on else INK
        if on: b+=sel(84,y-1,498,43)+lid(48,y-4,.80)
        b+=tx(108,y+29,n,25,w=800 if on else 700,c=c)
        if isinstance(v,int):
            for j in range(10): b+=f'<g transform="translate({366+j*20},{y+7+(j%2)*-2}) scale(.6)" fill="{"#e08a2c" if j<v else "#ecd9ae"}" stroke="{"#7a4218" if j<v else "#b9996a"}" stroke-width="1.900"><use href="#nt" width="24" height="40"/></g>'
        else: b+=dots(120+tw(n,25,800),(540 if on else 556)-tw(v,21,800)-(22 if on else 0),y+26)+tx(544 if on else 568,y+29,v,21,w=800 if on else 700,c=c if on else DIM,a='end')
        if on: w=tw(v,21,800); b+=f'<path d="M{544-w-22} {y+21}l11 -8v16zM{568} {y+21}l-11 -8v16z" fill="#a5322f"/>'
    b+=rule(88,572,556)+tx(108,592,'Back to the title',25)+tx(108,620,'You will be asked first.',18,c=DIM,it=True)
    b+=head(658,1180,'Pottle’s Lid','How often trouble finds you between towns.')
    for i,(n,d,kw) in enumerate((('Loose','More fights',dict(rot=-13,dy=-13,rattle=True)),('Sitting normally','Now and then',dict()),('Tied down','Hardly any',dict(string=True)))):
        x=676+i*166; on=i==1
        b+=(sel(x,152,156,186) if on else f'<path d="M{x} 152h156v186h-156z" fill="#fff8e2" fill-opacity=".7" stroke="#b98a50" stroke-width="1.400"/>')+biglid(x+78,232,.92,**kw)+tx(x+78,310,n,20,w=800,a='middle',c=AMB if on else INK)+tx(x+78,330,d,17,a='middle',c='#7a4218' if on else DIM)
    b+=tx(920,368,'The lid rattles a few steps before a fight comes.',19,a='middle',c=DIM,it=True,w=700)
    b+=rule(676,1164,386)+sc(676,414,'The buttons',21,'#8a4a22')
    B=[('A','Yes, and Flourish'),('L1','Line Break'),('B','No, and guard'),('R1','Let Go'),('X','Attack'),('L2','Call a friend'),('Y','Open the Songbook'),('R2','Next foe')]
    for i,(k,t) in enumerate(B): x=676+(i%2)*262; y=426+i//2*36; b+=f'<g transform="translate({x},{y}) scale(.86)">{key(0,0,k,46)}</g>'+tx(x+50,y+21,t,20)
    b+=rule(676,1164,574)+hints([('A','Change'),('X','Set the buttons'),('B','Back')],1164,590,20)
    over(a,U.render(b,'options')); return a
if __name__=='__main__':
    for n in sys.argv[1:]: img(globals()[n]()).save(P+f'hd/{n}.png'); print(n)
