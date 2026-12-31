"""Sketches of the game's screens, 1280x720. Pictures only: nothing here is game code."""
from book import *; import scenes as S
U.FONTS=U.FONTS+U.font('alegreya','Aleg',800)+U.font('alegreya','Aleg',700,'italic')
import pickle
def keep(n,f):
    p=P+f'hd/_{n}.npy'
    if not os.path.exists(p): np.save(p,f().astype('float32'))
    return np.load(p).astype(float)
import os
daytown=lambda:keep('daytown',lambda:S.town(False))
def nighttown():
    from more import square
    r=U.render; U.render=lambda b,n:np.zeros((H,W,4))
    try: return square()
    finally: U.render=r
nt=lambda:keep('nighttown',nighttown)
def bondnotes(x,y,lv,part=0,s=.42,gap=14):
    b=''
    for i in range(5):
        f=1 if i<lv else part if i==lv else 0; g=f'bn{int(x)}{int(y)}{i}'
        b+=f'<linearGradient id="{g}" x1="0" y1="1" x2="0" y2="0"><stop offset="{f}" stop-color="#e08a2c"/><stop offset="{f}" stop-color="#ecd9ae"/></linearGradient><g transform="translate({x+i*gap},{y}) scale({s})" fill="url(#{g})" stroke="{"#7a4218" if f else "#b08d58"}" stroke-width="2"><use href="#nt" width="24" height="40"/></g>'
    return b
BUST={'caz':('cazp',0),'sev':('sevp',2)}
def bust(k,x,y,w,h,scale=1.32,dy=0,i=None):
    """a portrait rising out of its row, or the plain space where one is still to be painted"""
    if k not in BUST: return blank(x+4,y+6,w-8,h-10,'',f'{HERO[k][0]}|portrait|to come',15)
    f,j=BUST[k]; return face(f,j if i is None else i,x,y+dy,h*scale,(x-6,y-26,w+12,h+26))
STAT={'caz':(16,632,632,'Galliard','Company',3,.23,'Attack'),'sev':(16,541,589,'Ottoline','Company',3,.6,'Hold for me'),'zen':(16,352,481,'Fennimore','Acquainted',2,.5,'Support'),'bri':(16,517,517,'Pell and Mell','Acquainted',2,.2,'Follow me')}
# ------------------------------------------------------------------ the main menu
def menu():
    a=world(daytown(),.8); b=book('Party')
    b+=head(78,596,'The Songbook','Day 14, late afternoon. Tor Kessel.')
    L=[('Party','four of you'),('Items','12 in the bag'),('Flourishes','1 new'),('Equipment','a better coat'),('Orders','all given'),('Songbook','4 verses of 7'),('Camp','food for 4 pots'),('Options','')]
    for i,(n,s) in enumerate(L):
        y=164+i*47; on=i==0
        if on: b+=sel(84,y-1,498,43)+lid(48,y-4,.80)
        c=AMB if on else INK; new=s in('1 new','a better coat')
        b+=icon(n,102,y+9,1.,c if on else '#8a6244')+tx(140,y+30,n,29,w=800,c=c)
        if s: b+=dots(152+tw(n,29,800),556-tw(s,21,700 if not new else 800),y+27)+tx(568,y+30,s,21,w=800 if new else 700,c='#b3362c' if new else (AMB if on else DIM),a='end')
    y=560; b+=rule(88,572,y-8)+note(94,y+8,.92)+tx(130,y+24,'Today',18,c=DIM,it=True,w=800)+tx(130,y+50,'Read the duty list at The Second Helping.',24,w=700)
    b+=head(652,1172,'The Party')
    for i,k in enumerate(('caz','sev','zen','bri')):
        nm,col,_=HERO[k]; lv,hp,mx,gr,bd,bn,pt,od=STAT[k]; y=140+i*112; X=784
        b+=bust(k,670,y+(4 if k=='caz' else 2),100,100,1.30)+f'<path d="M672 {y+103}H1166" stroke="#b98a50" stroke-width="1.400" opacity=".7"/>'
        b+=sc(X,y+30,nm,28,col)+tx(1166,y+29,f'Level {lv}',21,c=DIM,a='end')
        b+=tx(X,y+60,hp,27,w=900)+tx(X+4+tw(str(hp),27,900),y+59,f'/ {mx}',17,c=DIM)+U.bar(X+104,y+46,272,11,hp/mx)
        b+=bondnotes(X,y+69,bn,0,.52,15)+tx(X+88,y+88,f'{gr}: {bd}',19,c='#a35a14',it=True,w=800)+tx(1166,y+88,od,19,c=DIM,a='end')
    y=600; b+=f'<g>{tx(672,y+22,"1,240 marks",23,w=900)}{tx(926,y+22,"Food for 4 pots",21,c=DIM,a="middle")}{tx(1166,y+22,"9 h 12 min",21,c=DIM,a="end")}</g>'
    over(a,U.render(b,'menu')); return a

def friends(prev,nxt):
    """turn to the friend before or after with the shoulder buttons"""
    return key(84,64,'L1',46)+tx(107,113,prev,17,c=DIM,a='middle',it=True,w=800)+key(526,64,'R1',46)+tx(549,113,nxt,17,c=DIM,a='middle',it=True,w=800)
def chg(x,y,d,fs=21):
    if d==0: return tx(x,y,'same',fs-3,c=DIM,a='end',it=True,w=800)
    c=GRN if d>0 else RED; t=f'{abs(d)}'; w=tw(t,fs,900); p='M0 0l6 -9 6 9z' if d>0 else 'M0 -9l6 9 6 -9z'
    return tx(x,y,t,fs,w=900,c=c,a='end')+f'<path transform="translate({x-w-17},{y-2})" d="{p}" fill="{c}"/>'
# ------------------------------------------------------------------ equipment
def equip():
    a=world(daytown(),.8); b=book('Equipment')
    b+=head(140,518,'Caz','Level 16. Next level in 212.','#a5322f')+friends('Briska','Severine')
    b+=sprite('cazf',0,196,618,.325)
    S_=[('Edge','Ground Edge','Strength +8',(132,262)),('Armour','Padded Jacket','Guard +13',(212,322)),('Keepsake','Loft Cog','14 of 20 fights to a Habit',(214,440)),('Keepsake','Nothing yet','',(196,456))]
    for i,(l,n,d,(px,py)) in enumerate(S_):
        x,y,w,h=322,150+i*92,250,78; on=i==1
        b+=f'<path d="M{x} {y+h/2}L{x-22} {y+h/2}L{px} {py}" fill="none" stroke="#fff5da" stroke-width="5" opacity=".8"/><path d="M{x} {y+h/2}L{x-22} {y+h/2}L{px} {py}" fill="none" stroke="#8a4a22" stroke-width="1.800"/><circle cx="{px}" cy="{py}" r="5" fill="{"#efa544" if on else "#fff5da"}" stroke="#6b3f26" stroke-width="2"/>'
        b+=(sel(x,y,w,h) if on else f'<path d="M{x} {y+1}Q{x+w/2} {y-2} {x+w} {y}V{y+h}Q{x+w/2} {y+h+2} {x} {y+h}Z" fill="#fff8e2" fill-opacity=".72" stroke="#a5763f" stroke-width="1.500"/>')
        b+=sc(x+16,y+25,l,18,'#8a4a22' if on else DIM)+tx(x+16,y+(51 if d else 56),n,25,w=800,c=AMB if on else (INK if d else DIM),it=not d)+(tx(x+16,y+70,d,16,c='#7a4218' if on else DIM) if d else '')
    b+=tx(322,546,'Habits, learnt for good',18,c=DIM,it=True,w=800)+tx(322,574,'None yet. Wear a keepsake for',19)+tx(322,597,'twenty fights and Caz keeps it.',19)
    b+=head(658,1180,'Armour')
    rows=[('Kessel Scale',20,7),('Padded Jacket',13,0),('Smith’s Leather',7,-6),('Yard Coat',3,-10)]
    b+=tx(1030,138,'Guard',18,c=DIM,a='end',it=True,w=800)+tx(1166,138,'Change',18,c=DIM,a='end',it=True,w=800)
    for i,(n,g,d) in enumerate(rows):
        y=148+i*44; on=i==0
        if on: b+=sel(672,y,496,42)+lid(634,y-3,.80)
        b+=tx(690,y+30,n,26,w=800 if on else 700,c=AMB if on else INK)+dots(702+tw(n,26,800),988,y+27)+tx(1030,y+30,g,25,w=900,a='end',c=AMB if on else INK)
        b+=tx(1154,y+29,'worn now',18,c=DIM,a='end',it=True,w=800) if d==0 else chg(1154,y+30,d,25)
    y=346; b+=rule(676,1164,y)+tx(676,y+34,'Small iron plates on a wool coat. It rattles on the stairs.',19,c=DIM,it=True,w=700)
    b+=sc(676,y+74,'If Caz wears it',21,'#8a4a22')
    for i,(l,o,n) in enumerate((('Health',632,632),('Strength',104,104),('Guard',58,65),('Spirit',74,74),('Pace',100,100))):
        big=o!=n; X=676+(i%2)*256 if not big else 676
    G=[('Health',632),('Strength',104),('Spirit',74),('Pace',100)]
    b+=f'<path d="M676 {y+88}h230v98h-230z" fill="#dff0cf" fill-opacity=".75" stroke="{GRN}" stroke-width="1.500"/>'+tx(692,y+116,'Guard',22,w=800,c='#245c38')+tx(692,y+164,58,40,w=900)+arrow(750,y+150,GRN,30)+tx(794,y+164,65,46,w=900,c=GRN)+chg(892,y+162,7,26)
    for i,(l,v) in enumerate(G): Y=y+106+i*25; b+=tx(934,Y,l,20,c=DIM)+dots(944+tw(l,20),1108,Y-2)+tx(1164,Y,v,21,w=900,a='end')
    b+=rule(676,1164,574)+hints([('A','Wear it'),('X','Best of everything'),('B','Back')],1164,590)
    over(a,U.render(b,'equip')); return a
def sideslip(x,y,w,h,t,tx0,ty0,fs=23):
    """amber slip whose tail points left"""
    return f'<g filter="url(#paper)"><path d="M{x+10} {y}H{x+w-10}L{x+w} {y+10}V{y+h-10}L{x+w-10} {y+h}H{x+10}L{x} {y+h-10}V{ty0+9}L{tx0} {ty0+4}L{x} {ty0-7}V{y+10}Z" fill="url(#amb)" stroke="#7a4218" stroke-width="2.400"/></g><path d="M{x+12} {y+7}H{x+w-12}M{x+12} {y+h-7}H{x+w-12}" stroke="#a85f1c" stroke-width="1.300" opacity=".7"/>'+tx(x+w/2,y+h/2+fs*.31,t,fs,w=800,c=AMB,a='middle',it=True)
def axe():
    """Galliard, cut from the approved battle drawing just before Caz's hand"""
    im=np.asarray(src('cazb',0).crop((0,110,164,340))).copy(); h,w=im.shape[:2]; Y,X=np.mgrid[0:h,0:w]; im[(X>58)&(Y>204-(X-58)*.50)]=0; b=__import__('io').BytesIO(); Image.fromarray(im).save(b,'PNG'); return 'data:image/png;base64,'+__import__('base64').b64encode(b.getvalue()).decode(),w,h
# ------------------------------------------------------------------ Flourishes and the bond
def flour():
    a=world(nt(),.8); b=book('Flourishes')
    b+=head(140,518,'Galliard','The axe Caz pulled out of a Rest.','#a35a14')+friends('Pell, Mell','Ottoline')
    p,w,h=axe(); k=1.10; x,y=96,150
    b+=f'<defs><radialGradient id="pl" cx=".45" cy=".45" r=".75"><stop offset="0" stop-color="#ffe7ae"/><stop offset=".6" stop-color="#efb765"/><stop offset="1" stop-color="#b9742f"/></radialGradient><clipPath id="plc"><rect x="{x}" y="{y}" width="216" height="248" rx="10"/></clipPath></defs><g filter="url(#ds)"><rect x="{x}" y="{y}" width="216" height="248" rx="10" fill="url(#pl)" stroke="#6b3f26" stroke-width="2.500"/></g><g clip-path="url(#plc)">'+''.join(f'<path d="M{x+108} {y+118}L{x+108+300*np.cos(t):.0f} {y+118+300*np.sin(t):.0f}L{x+108+300*np.cos(t+.13):.0f} {y+118+300*np.sin(t+.13):.0f}Z" fill="#fff3cf" opacity=".22"/>' for t in np.arange(0,6.28,.392))
    b+=f'<image href="{p}" x="{x+18}" y="{y+6}" width="{w*1.22}" height="{h*1.22-12}" preserveAspectRatio="xMinYMin meet" style="image-rendering:pixelated;filter:drop-shadow(5px 7px 5px rgba(60,25,10,.5))"/></g><rect x="{x+7}" y="{y+7}" width="202" height="234" rx="6" fill="none" stroke="#fff0c4" stroke-width="1.500" opacity=".8"/>'
    b+=sc(332,176,'Caz’s touch',18,DIM)+tx(332,206,'Let Go',29,w=800)+tx(332,232,'Every hit you have kept on a',19)+tx(332,254,'foe lands at the same moment.',19)
    b+=sideslip(338,300,230,48,'I was magnificent.',312,318)
    b+=tx(332,384,'Fights together: 61',19,c=DIM)
    # the bond is a tune, one note for each step
    y=446; b+=sc(88,y-10,'Caz and Galliard',22,'#a35a14')+tx(94+tw('Caz and Galliard',22,800,'AlegSC')+12,y-10,'are Company',22,w=800,c='#a35a14',it=True)+U.staff(88,572,y+14,13,.6,1.4)
    N=[('Strangers','Hullsplitter'),('Acquainted','Cast Off'),('Company','Keelpost'),('Friends','All Hands'),('Old Friends','not yet known')]
    for i,(n,f) in enumerate(N):
        X=130+i*101; yy_=y+40-i*7; on=i<3; f_=1 if on else .23 if i==3 else 0; g=f'bd{i}'
        b+=f'<linearGradient id="{g}" x1="0" y1="1" x2="0" y2="0"><stop offset="{f_}" stop-color="#e58f2e"/><stop offset="{f_}" stop-color="#f3e2b8"/></linearGradient>'+(f'<circle cx="{X}" cy="{yy_+4}" r="26" fill="#ffc65a" opacity=".5" filter="url(#soft)"/>' if i==2 else '')
        b+=f'<g transform="translate({X-11},{yy_-30}) scale(1.150)" fill="url(#{g})" stroke="{"#7a3f14" if f_ else "#a98a5e"}" stroke-width="1.600"><use href="#nt" width="24" height="40"/></g>'
        b+=tx(X,y+100,n,18,w=800,a='middle',c=INK if on else DIM)+tx(X,y+121,f,17,a='middle',c='#a35a14' if on else '#a98a5e',it=True,w=800)
    b+=tx(330,y+170,'16 of 70 to the next note. Fight, cook and say good morning.',18,a='middle',c=DIM,it=True,w=700)
    # right page
    b+=head(658,1180,'Flourishes')
    SL=[('Alone','Hullsplitter'),('Side','Crane Swing'),('Up','Cast Off'),('Down','Dead Stop'),('+ L1',''),('+ R1','')]
    b+=tx(676,140,'On the buttons',18,c=DIM,it=True,w=800)
    for i,(s_,n) in enumerate(SL):
        X=676+(i%2)*248; Y=150+i//2*42; on=i==4
        b+=(f'<path d="M{X} {Y}h238v36h-238z" fill="{"#fff8e2"}" fill-opacity=".75" stroke="{"#b3362c" if on else "#a5763f"}" stroke-width="{2.4 if on else 1.4}"/>')+sc(X+12,Y+25,s_,18,DIM)+(tx(X+74,Y+26,n,22,w=800) if n else tx(X+74,Y+26,'room for one' if not on else 'put it here?',19,c='#b3362c' if on else '#a98a5e',it=True,w=800))
    b+=tx(676,308,'What Galliard knows',18,c=DIM,it=True,w=800)+tx(1164,308,'Verve',18,c=DIM,it=True,w=800,a='end')
    F=[('Cutting Torch',25,1,'new'),('Hullsplitter',15,1,'Alone'),('Dead Stop',25,1,'Down'),('Crane Swing',20,1,'Side'),('Cast Off',18,1,'Up'),('Keelpost',25,0,'Level 22'),('All Hands',30,0,'Friends')]
    for i,(n,c_,kn,wh) in enumerate(F):
        Y=316+i*33; on=i==0
        if on: b+=sel(672,Y,496,34)+lid(634,Y-7,.80)
        c=AMB if on else INK if kn else '#a98a5e'
        b+=tx(688,Y+25,n,23,w=800 if on or kn else 700,c=c)+dots(700+tw(n,23,800),930,Y+22)+tx(1040,Y+24,wh,19,a='end',it=True,w=800,c='#b3362c' if on else DIM if kn else '#a98a5e')
        b+=tx(1128,Y+25,c_,22,w=900,a='end',c=c)+(verve(1138,Y+4,25,.62) if kn else verve(1138,Y+4,25,.62,None,20,'#c9b184','#a98a5e'))
    y=556; b+=rule(676,1164,y)+tx(676,y+26,'A rising strike, white hot. Fire. Costs one full note.',20,w=700)
    b+=hints([('A','Put it here'),('X','Off for friends'),('B','Back')],1164,592,22)
    over(a,U.render(b,'flour')); return a
# ------------------------------------------------------------------ saving at a well
def duskstrand():
    from dusk import duskbase
    o,amb,T,raw,hz=duskbase(star=(700,206)); t=tone(o*1.75,2.4); bloom(t,.75,16,.4); return t
ds=lambda:keep('duskstrand',duskstrand)
def save():
    a=world(nt(),.8); b=book('Songbook',False)
    b+=head(78,586,'Tell the well','Every page is a song so far.')
    L=[('Day 1. Sennet Strand.','One of them, and an axe that talks.',2,'0:24'),('Day 2. Underfoot.','Two of them now, and a pie.',5,'1:58'),('Day 3. Underfoot.','Two of them, and a foot that moved.',6,'2:41')]
    for i in range(6):
        y=146+i*76; on=i==2
        if on: b+=sel(84,y,492,70)+lid(48,y+10,.84)
        else: b+=rule(92,570,y+72,o=.5)
        c=AMB if on else INK; b+=tx(100,y+44,i+1,32,w=900,c='#a5642a' if on else '#b98a50')
        if i<3:
            d,t,lv,tm=L[i]; b+=tx(138,y+30,d,24,w=800,c=c)+tx(138,y+56,t,20,w=700,c='#7a4218' if on else DIM,it=True)+tx(562,y+30,tm,20,w=800,a='end',c=c)+tx(562,y+56,f'Level {lv}',18,a='end',c='#7a4218' if on else DIM)
        else: b+=tx(138,y+44,'a blank page',23,c='#a98a5e',it=True,w=700)+''.join(f'<path d="M270 {y+24+j*7}H562" stroke="#b98a50" stroke-width="1.200" opacity=".32"/>' for j in range(5))
    b+=tx(330,626,'9 more pages below',18,a='middle',c=DIM,it=True,w=800)
    b+=head(658,1180,'Page three')
    x,y,w,h=700,136,440,247; b+=f'<g transform="rotate(-1.200 {x+w/2} {y+h/2})"><g filter="url(#ds)"><rect x="{x-10}" y="{y-10}" width="{w+20}" height="{h+20}" fill="#fffaf0" stroke="#a5763f" stroke-width="1.200"/></g>'+pict(nt(),x,y,w,h)+''.join(f'<path d="M0 0H34L0 34Z" transform="translate({X},{Y}) rotate({r})" fill="#7a3a2c" stroke="#4a1f1c" stroke-width="1" opacity=".95"/>' for X,Y,r in((x-15,y-15,0),(x+w+15,y-15,90),(x+w+15,y+h+15,180),(x-15,y+h+15,270)))+'</g>'
    for X,t,rows,c,hl in((676,'On the page now',('Day 3, evening','Level 6','2 h 41 min'),DIM,0),(934,'What you would write',('Day 4, morning','Level 7','3 h 05 min'),'#8a4a22',1)):
        b+=(f'<path d="M{X} 420h230v124h-230z" fill="{"#ffe3a6" if hl else "#fff8e2"}" fill-opacity=".8" stroke="{"#a5642a" if hl else "#b98a50"}" stroke-width="1.500"/>')+sc(X+14,446,t,18,c)+''.join(tx(X+14,474+j*27,r,22,w=800 if hl else 700,c=INK if hl else DIM) for j,r in enumerate(rows))
    b+=arrow(908,482,'#a5642a',20)
    b+=tx(920,582,'This page has a song on it. Write over it?',24,w=800,a='middle')+hints([('A','Write over it'),('B','Choose another page')],1108,600,26)
    over(a,U.render(b,'save')); return a

# ------------------------------------------------------------------ battle, four fighters
def tag(side,y,k,t='',kw=0):
    """a friend who is off the screen: which side, and what they are doing"""
    nm,c,g=HERO[k]; w=tw(nm,23,800,'AlegSC')+46
    if side=='l': p=f'M-10 {y}H{w}l12 17 -12 17H-10z'; ar=f'M12 {y+17}l9 -7v14z'; X=30
    else: p=f'M1290 {y}H{1280-w}l-12 17 12 17H1290z'; ar=f'M1268 {y+17}l-9 -7v14z'; X=1280-w+8
    return f'<g filter="url(#ds)"><path d="{p}" fill="url(#{g})" stroke="#241a30" stroke-width="1.800"/></g><path d="{ar}" fill="#fff3d6"/>'+sc(X,y+25,nm,23,'#fff3d6')
def versed(x,y,w,t,k,fs=24):
    """a Verse being sung: the line is inked in as the song goes, and the spell lands on the last word"""
    L=tw(t,fs,800); X=x+(w-L)/2; b=f'<g filter="url(#paper)"><path d="M{x} {y+2}Q{x+w/2} {y-3} {x+w} {y+1}L{x+w-7} {y+22}L{x+w} {y+43}Q{x+w/2} {y+48} {x} {y+44}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2"/></g>'+''.join(rule(x+10,x+w-14,y+9+i*7,o=.28) for i in range(5))
    b+=tx(X,y+31,t,fs,w=800,c='#c4a673')+f'<clipPath id="vs"><rect x="{X-4}" y="{y}" width="{L*k+4}" height="50"/></clipPath><g clip-path="url(#vs)">{tx(X,y+31,t,fs,w=800,c="#5a2f6e")}</g>'
    return b+f'<g transform="translate({X+L*k-3},{y-9}) scale(.62)" fill="#8e5c9b" stroke="#3c1f4d" stroke-width="1.800"><use href="#nt" width="24" height="40"/></g>'
def ribbon4():
    y=620; b=f'<g filter="url(#paper)"><path d="M-20 {y+6}Q320 {y-6} 640 {y+4}T1300 {y+2}V760H-20Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.600"/></g><path d="M-10 {y+13}Q320 {y+1} 640 {y+11}T1290 {y+9}" fill="none" stroke="#b98a50" stroke-width="1.500"/>'+U.staff(0,1280,y+28,14,.24)
    for i,(k,hp,mx,v) in enumerate((('caz',588,632,2.4),('sev',541,589,1.0),('zen',352,481,3.),('bri',129,517,4.))):
        nm,c,_=HERO[k]; x=10+i*252; X=x+98; low=hp/mx<.3
        if i==0: b+=f'<path d="M{x-12} {y+16}H{x+246}V730H{x-12}Z" fill="#ffd98a" opacity=".55"/><path d="M{x+246} {y+16}V730" stroke="#a5642a" stroke-width="1.500" opacity=".6"/>'
        else: b+=f'<path d="M{x+246} {y+18}V730" stroke="#b98a50" stroke-width="1.300" opacity=".6"/>' if i<3 else ''
        if k in BUST: f,j=BUST[k]; b+=face(f,1 if k=='caz' else 0,x-4,y-26 if k=='caz' else y-24,142 if k=='caz' else 146,(x-10,y-40,102,150))
        else: b+=blank(x+4,y+15,82,80,'',f'{nm}|portrait|to come',14)
        b+=sc(X,y+35,nm,24,c)+tx(X,y+65,hp,29,w=900,c=RED if low else INK)+tx(X+4+tw(str(hp),29,900),y+64,f'/ {mx}',15,c=DIM)+U.bar(X+1,y+76,142,10,hp/mx)
        for n in range(4):
            f_=min(1,max(0,v-n)); g=f'w{i}{n}'; b+=f'<linearGradient id="{g}" x1="0" y1="1" x2="0" y2="0"><stop offset="{f_}" stop-color="#2f7fc4"/><stop offset="{f_}" stop-color="#ecd9ae"/></linearGradient><g transform="translate({X+85+n*16},{y+42-(n%2)*3}) scale(.62)" fill="url(#{g})" stroke="{"#173e6d" if f_>0 else "#a98a5e"}" stroke-width="1.900"><use href="#nt" width="24" height="40"/></g>'
    b+=key(1030,y+19,'R1',48)+sc(1088,y+43,'Let Go',25,'#a98a5e')+tx(1172,y+42,'nothing held',18,c=DIM,it=True,w=800)+key(1030,y+58,'L2',48)+sc(1088,y+82,'Call',25)+tx(1088+tw('Call',25,800,'AlegSC')+12,y+81,'Briska is ready',18,c=GRN,w=800)
    return b
def plate(x,y,w,t,f,tail): return f'<g filter="url(#paper)"><path d="M{x+8} {y}H{x+w-8}L{x+w} {y+12}V{y+50}L{x+w-8} {y+62}H{x+8}L{x} {y+50}V{y+12}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.400"/></g>'+sc(x+20,y+31,t,27)+U.bar(x+22,y+41,w-42,10,f,tail)
def fight():
    from fight import putcrane, halfpix
    b=bg('bgstrand',sat=.92); far=np.clip((400-yy)/60,0,1)[...,None]; bl=np.stack([nd.gaussian_filter(b[...,i],1.) for i in range(3)],-1); b=b*(1-far)+(bl*.92+np.array([.80,.90,.97])*.08)*far
    a=S.grid(b); C,cx=putcrane(22,1034); cr=(cx,582); sv=(676,556); cz=(330,594)
    V=lit(fig('sevb',1,.25)); Z=lit(fig('cazb',0,.25,sat=1.08))
    S.reflect(a,C,*cr,k=.42); S.reflect(a,V,*sv,k=.35); S.reflect(a,Z,*cz,k=.35)
    shadow(a,C,cr[0],cr[1]-16,dx=.42,sq=.17,k=.56,soft=3); S.contact(a,[(928,578,66),(1128,562,50),(1228,566,52)],.72); shadow(a,V,*sv,dx=.6,sq=.2,k=.72); shadow(a,Z,*cz,dx=.6,sq=.22,k=.76)
    over(a,layer(C,*cr)); over(a,layer(V,*sv))
    r=np.random.default_rng(3); bx,by=872,398     # a thrust: speed lines, then the point
    for i in range(9):
        y0=int(by+r.normal(0,15))//2*2; x1=int(bx-r.uniform(20,60)); L=int(r.uniform(70,190)); m=np.zeros((H,W)); m[y0:y0+2,max(0,x1-L):x1]=np.linspace(0,1,x1-max(0,x1-L)); screen(a,m[...,None]*np.array([.9,.95,1.])*.55)
    S.burst(a,bx,by,78,14,5)
    for _ in range(60):
        t=r.uniform(-1.2,1.2); l=r.gamma(2.,34); x=int(bx+l*np.cos(t))//2*2; y=int(by+l*np.sin(t))//2*2; z=int(r.choice([2,2,4])); a[y:y+z,x:x+z]=((1,.95,.72),(1,.72,.30),(.86,.93,1.))[int(r.integers(3))]
    over(a,layer(Z,*cz))
    for x,y,R,c in((1030,394,60,(.8,.32,.08)),(980,286,44,(.9,.42,.1))): screen(a,(np.exp(-((xx-x)**2+(yy-y)**2)/R**2)*.5)[...,None]*np.array(c))
    ray=np.clip(1-np.hypot((xx+40)/900,(yy+60)/600),0,1)**1.7; screen(a,ray[...,None]*np.array([.36,.27,.13])); bloom(a,.86,12,.22); vignette(a,.24)
    u=ribbon4()+plate(818,20,444,'The Crane',.46,.05)
    u+=tag('l',150,'zen')+versed(132,142,474,'Come in, sit down, and let me see that knee.',.62)+tag('r',300,'bri')
    u+=U.num(884,332,'64',74,-5)+f'<g transform="translate(560,96)">'+U.num(0,0,'9',64,-4)+f'<text x="30" y="2" font-family="AlegSC" font-weight="800" font-size="27" fill="#fff3d2" stroke="#5a2a14" stroke-width="7" stroke-linejoin="round" paint-order="stroke">hits</text></g>'
    over(a,U.render(BD+u,'fight')); return a
# ------------------------------------------------------------------ after the fight
def victory():
    from dusk import duskbase
    o,amb,T,raw,hz=duskbase(star=None,pool=.85); L=[(-80,250,640,(1.,.50,.22),1.5),(640,430,300,(1.,.62,.34),.55)]
    Z=fig('cazf',0,.235,sat=1.06); V=fig('sevb',2,.262)
    for s,x,y in((Z,400,522),(V,580,516)): groundshadow(o,s,x,y,[(120,300,300,(1,1,1),1.)],.6)
    put(o,relit(V,690,516,amb*1.15,L,rimk=1.7),580,516); put(o,relit(Z,470,522,amb*1.15,L,rimk=1.7),400,522)
    a=tone(o*1.75,2.4); glow(a,[(362,320,22,(1,.6,.24),.55),(554,306,18,(1,.6,.24),.5)]); bloom(a,.72,16,.42); motes(a,40,(200,120,1000,520),(1,.84,.5),8,.5); vignette(a,.36)
    y=546; b=f'<g filter="url(#paper)"><path d="M-20 {y+6}Q320 {y-6} 640 {y+4}T1300 {y+2}V760H-20Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.600"/></g><path d="M-10 {y+13}Q320 {y+1} 640 {y+11}T1290 {y+9}" fill="none" stroke="#b98a50" stroke-width="1.500"/>'
    for i,(k,nm,l0,l1,f,g,st_) in enumerate((('caz','Galliard',5,6,.10,60,(('Health',320,348),('Strength',43,48),('Guard',20,22))),('sev','Ottoline',5,5,.90,60,()))):
        x=14+i*640; X=x+196; c=HERO[k][1]; f_,j=BUST[k]; h=222 if k=='caz' else 232
        b+=face(f_,j,x-6,y-46 if k=='caz' else y-52,h,(x-10,y-70,196,260))+(f'<path d="M640 {y+26}V712" stroke="#b98a50" stroke-width="1.400" opacity=".7"/>' if i else '')
        b+=sc(X,y+46,HERO[k][0],30,c); w=tw(HERO[k][0],30,800,'AlegSC')+20
        b+=(tx(X+w,y+45,'Level 5',22,c=DIM)+arrow(X+w+78,y+38,'#a5642a',22)+tx(X+w+112,y+46,'Level 6',28,w=900,c='#b3362c') if l1>l0 else tx(X+w,y+45,'Level 5',22,c=DIM))
        b+=tx(x+610,y+45,'+60',22,w=900,a='end',c='#a35a14')+U.staff(X,x+610,y+62,6,.6,1.3)   # experience runs along the stave like a sung line
        L_=x+610-X; b+=f'<path d="M{X+7} {y+74}H{X+L_*f}" stroke="#e58f2e" stroke-width="13" stroke-linecap="round" opacity=".92"/><path d="M{X+7} {y+71}H{X+L_*f}" stroke="#ffe7ae" stroke-width="3" stroke-linecap="round" opacity=".8"/>'+note(X+L_*f-6,y+48,.95,'#c4452f')
        if st_:
            q=X
            for l,o_,n in st_: b+=tx(q,y+122,l,18,c=DIM)+tx(q+tw(l,18)+6,y+122,o_,18,w=800,c=DIM); z=q+tw(l,18)+8+tw(str(o_),18,800); b+=arrow(z+3,y+116,GRN,13)+tx(z+22,y+123,n,24,w=900,c=GRN); q=z+22+tw(str(n),24,900)+13
        else: b+=tx(X,y+122,'17 more to level 6',20,c=DIM)
        b+=bondnotes(X,y+136,2,0,.52,15)+tx(X+88,y+155,f'{nm}: Acquainted, +1',19,c='#a35a14',it=True,w=800)
    b+=f'<g transform="translate(640,108) rotate(-2)"><text text-anchor="middle" font-family="AlegSC" font-weight="800" font-size="92" letter-spacing="3" stroke="#1a1026" stroke-width="24" stroke-linejoin="round" stroke-opacity=".55" y="5">Well sung!</text><text text-anchor="middle" font-family="AlegSC" font-weight="800" font-size="92" letter-spacing="3" fill="url(#num)" stroke="#54231c" stroke-width="13" stroke-linejoin="round" paint-order="stroke">Well sung!</text></g>'
    # what came of it
    x,y=916,176; b+=panel(x,y,330,212,38)+sc(x+165,y+40,'Found',22,'#8a4a22','middle')
    for i,(l,v) in enumerate((('Marks','48'),('Lamp Oil','1'),('Hill Cheese','1'))): Y=y+78+i*36; b+=tx(x+34,Y,l,24,w=800)+dots(x+46+tw(l,24,800),x+262,Y-3)+tx(x+296,Y,v,24,w=900,a='end')
    b+=tx(x+165,y+190,'360 marks in the purse',18,c=DIM,a='middle',it=True,w=800)
    b+=cslip(166,176,232,46,'Two tons. Easily.',(372,262),24)+cslip(486,196,300,46,'Please stop weighing people.',(622,286),22)
    # a new move goes on a button here, without opening a menu
    x,y=916,408; b+=f'<g filter="url(#paper)"><path d="M{x} {y+2}H{x+330}L{x+324} {y+48}L{x+330} {y+94}H{x}L{x+6} {y+48}Z" fill="url(#amb)" stroke="#7a4218" stroke-width="2.200"/></g>'+tx(x+24,y+36,'New Flourish',18,c='#8a4a1a',it=True,w=800)+tx(x+24,y+68,'Crane Swing',28,w=900,c=AMB)+key(x+206,y+30,'X')+tx(x+248,y+44,'Put it',18,w=800,c=AMB)+tx(x+248,y+64,'on Side',18,w=800,c=AMB)
    over(a,U.render(BD+b,'victory')); return a

def street(cx,cy,Z,who,hz=335):
    """the approved square seen closer, with the approved light"""
    full=Image.open(P+'gen/bgtown.png').convert('RGB'); a=np.asarray(full.resize((640,360),Image.LANCZOS,box=(cx,cy,cx+W/Z,cy+H/Z))).astype(float)/255; l=a.mean(-1,keepdims=True); a=np.repeat(np.repeat(np.clip(l+(a-l)*.94,0,1),2,0),2,1); raw=a.copy(); ref={'town':590,'cazf':600,'sevb':425}; at={}
    for f,i,x,y,m,fl in sorted(who,key=lambda t:t[3]):
        ht=(y-hz)*.80*m*Z; s=fig(f,i,ht/ref[f]/2,sat=.98); X=int((x-cx)*Z); Y=int((y-cy)*Z)//2*2; s=s[:,::-1] if fl else s
        L=float(raw[max(0,min(H-1,Y)-6):min(H,Y+6),max(0,X-24):X+24].mean()) if Y<H+6 else .5; g=np.clip(.62+L*.62,.80,1.06); s=lit(s,rim=.30 if L>.5 else .08); s[...,:3]=np.clip(s[...,:3]*g*(np.array([1,1,1]) if L>.5 else np.array([.94,.97,1.08])),0,1)
        shadow(a,s,X,Y,dx=.75,sq=.26,k=.62 if L>.5 else .40,soft=1.8); over(a,layer(s,X,Y)); at[f+str(i)]=(X,Y,s.shape)
    ray=np.clip(1-np.hypot((xx+60)/900,(yy+80)/620),0,1)**1.6; screen(a,ray[...,None]*np.array([.42,.31,.14])*.8); bloom(a,.82,14,.28); vignette(a,.24)
    r=np.random.default_rng(4)
    for _ in range(34): x,y=int(r.uniform(120,1150))//2*2,int(r.uniform(120,520))//2*2; a[y:y+2,x:x+2]=a[y:y+2,x:x+2]*.45+np.array([1,.95,.72])*.55
    return a,at
def box(x=250,y=548,w=980,h=146):
    b=f'<g filter="url(#paper)"><path d="M{x-120} {y+4}Q{x+w*.4} {y-5} {x+w} {y+2}L{x+w+4} {y+h-3}Q{x+w*.5} {y+h+7} {x-120} {y+h}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.600"/></g><rect x="{x-108}" y="{y+11}" width="{w+101}" height="{h-21}" fill="none" stroke="#b98a50" stroke-width="1.500" opacity=".8"/>'
    return b+U.corners(x-114,y+5,w+113,h-9)
def controls(it,x,y):
    """what the buttons do during a scene, on a small slip hanging under the talk"""
    b='';X=x
    for k,t in reversed(it): w=tw(t,17,700); X-=w; b+=tx(X,y+16,t,17,c='#fff3d6',extra='stroke="#2a1a24" stroke-width="4" stroke-linejoin="round" paint-order="stroke"'); kw=26+max(0,len(k)-1)*9; X-=kw+6; b+=f'<rect x="{X}" y="{y}" width="{kw}" height="22" rx="7" fill="#4b4358" stroke="#241c30" stroke-width="1.600"/>'+tx(X+kw/2,y+16,k,14,w=900,c='#fff3d6',a='middle'); X-=16
    return b
# ------------------------------------------------------------------ dialogue
def talk():
    a,at=street(330,128,1.55,[('town',0,398,470,.95,0),('town',1,490,462,.9,0),('town',3,1010,470,1.,0),('cazf',0,664,484,1.12,0),('sevb',2,830,482,1.06,0),('town',2,965,496,.86,1)])
    x,y=250,548; b=box(x,y); p,(pw,ph)=U.pic('sevp',0); h=392; w=h*pw/ph
    b+=f'<g>{U.staff(x+130,x+954,y+98,8,.26)}</g><image href="{p}" x="-14" y="{720-h+12}" width="{w}" height="{h}" style="filter:drop-shadow(0 0 1.5px #fff4d6) drop-shadow(0 0 1.5px #fff4d6) drop-shadow(5px 5px 5px rgba(40,20,40,.45))"/>'
    b+=U.ribbon(x+66,y-21,'Severine','nav',164)+tx(x+76,y+58,'That is an unregistered Graver. Carrying one without papers',29)+tx(x+76,y+94,'is an offence under the Treaty of Vaults, article nine.',29)+note(x+922,y+92,.98)
    X,Y,_=at['sevb2']; b+=cslip(X-150,Y-330,322,50,'Arrest him gently, darling.',(X-32,Y-206),25,True)
    b+=controls([('A','Next'),('L2','Hold to hurry'),('Y','What was said')],1222,696)
    over(a,U.render(b,'talk2')); return a
def choice():
    """a townsperson speaks (name only, no portrait), and Caz chooses"""
    from night import nightbase
    o,L,G,amb,T,raw=nightbase(0,186,1.35,1.7); L+=[(470,470,300,(1.,.66,.34),.6)]
    for f,i,x,y,k,fl in(('town',0,392,532,.228,0),('cazf',0,590,540,.196,0)):
        s=fig(f,i,k,sat=1.02); s=s[:,::-1] if fl else s; groundshadow(o,s,x,y,L,.7); put(o,relit(s,x,y,amb*2.,L,rimk=1.5),x,y)
    a=tone(o*1.8,2.3); glow(a,G); bloom(a,.74,18,.40); motes(a,30,(60,200,1200,540),(1,.80,.42),4,.5); vignette(a,.34)
    x,y,w,h=70,560,1140,130; b=panel(x,y,w,h,44)+U.ribbon(x+44,y-21,'Dora, at The Big Toe','grn',330)
    b+=tx(x+58,y+62,'Beds are ten marks. The crack’s been there since my grandmother.',30)+tx(x+58,y+99,'It hasn’t come down yet.',30)
    x,y=794,336; b+=panel(x,y,392,166,34)+tx(x+32,y+38,'312 marks in the purse',18,c=DIM,it=True,w=800)
    b+=sel(x+20,y+52,352,44)+lid(x-16,y+48,.80)+tx(x+44,y+83,'Stay the night',26,w=800,c=AMB)+tx(x+356,y+82,'10 marks',21,w=800,c=AMB,a='end')+tx(x+44,y+130,'Not now',26)
    b+=controls([('A','Choose'),('B','Not now'),('Y','What was said')],1206,694)
    over(a,U.render(BD+b,'choice')); return a
# ------------------------------------------------------------------ the shop
def shop2():
    a,at=street(560,122,1.78,[('town',4,1118,505,1.05,1),('cazf',2,1010,522,1.05,0)])
    x,y,w,h=34,58,610,612; b=panel(x,y,w,h,44)+U.ribbon(x+155,y-22,'Underfoot Market','cor',300,28,42)
    b+=key(x+30,y+34,'L1',46)+sc(x+86,y+58,'Buy',25,'#a5322f')+sc(x+142,y+58,'Sell',25,'#b0905f')+key(x+202,y+34,'R1',46)
    b+=f'<g filter="url(#ds)"><rect x="{x+w-168}" y="{y+33}" width="136" height="34" rx="17" fill="#f3dba8" stroke="#a5763f" stroke-width="1.600"/></g>'+tx(x+w-100,y+57,'312 marks',21,w=800,a='middle',c='#6b4326')+rule(x+28,x+w-28,y+80)
    I=[('Heel of Bread',20,4),('Underfoot Pie',70,1),('Pocket Tea',45,2),('Sticking Plaster',30,0),('Lamp Oil',50,1),('Smith’s Leather',140,0),('Ground Edge',160,0)]
    b+=tx(x+430,y+102,'In the bag',16,c=DIM,it=True,w=800,a='end')+tx(x+w-44,y+102,'Marks',16,c=DIM,it=True,w=800,a='end')
    for i,(n,p,q) in enumerate(I):
        Y=y+132+i*35; on=i==5
        if on: b+=sel(x+26,Y-27,w-52,37)+lid(x-16,Y-31,.80)
        c=AMB if on else INK; b+=tx(x+46,Y,n,25,w=800 if on else 700,c=c)+dots(x+58+tw(n,25,800),x+372,Y-4)+tx(x+430,Y,q if q else 'none',20,c=c if on else DIM,a='end')+tx(x+w-44,Y,p,25,w=900,c=c,a='end')
    Y=y+372; b+=rule(x+28,x+w-28,Y)+tx(x+46,Y+28,'A coat with opinions. Guard 7.',19,c=DIM,it=True,w=700)+tx(x+w-44,Y+28,'172 marks left after',19,c=DIM,a='end')
    for k,(hn,o,n) in enumerate((('caz',25,29),('sev',29,31))):
        X=x+30+k*280; on=k==0; nm,c,_=HERO[hn]; yy_=Y+44
        b+=(sel(X,yy_,270,108) if on else f'<path d="M{X} {yy_}h270v108h-270z" fill="#fff8e2" fill-opacity=".7" stroke="#b98a50" stroke-width="1.400"/>')
        f,j=BUST[hn]; b+=face(f,j,X+4,yy_-14 if on else yy_-10,136,(X,yy_-24,99,131))
        b+=sc(X+104,yy_+32,nm,24,c)+tx(X+104,yy_+56,'Guard',17,c='#7a4218' if on else DIM)+tx(X+104,yy_+91,o,27,w=900)+arrow(X+104+tw(str(o),27,900)+7,yy_+83,GRN,20)+tx(X+168,yy_+92,n,34,w=900,c=GRN)+chg(X+254,yy_+90,n-o,21)
    b+=hints([('A','Buy, and Caz wears it'),('X','Just buy it'),('B','Leave')],x+w-34,y+h-54,18)
    X_,Y_,_=at['town4']; b+=cslip(X_-196,Y_-372,300,48,'It hardly smells of fish.',(X_-6,Y_-262),24)
    over(a,U.render(BD+b,'shop2')); return a
# ------------------------------------------------------------------ an Aside
def aside():
    """stand still and they talk: Caz has turned round to check on the sea, because Galliard asked"""
    from dusk import duskbase
    o,amb,T,raw,hz=duskbase(150,30,1.25,star=(742,214),pool=.7); SX,SY=T(742,214); L=[(SX,SY,560,(1.,.55,.30),1.1),(-80,250,640,(1.,.50,.22),1.2)]
    s=fig('cazf',2,.262,sat=1.06); X,Y=470,650; groundshadow(o,s,X,Y,[(SX,SY,300,(1,1,1),1.)],.6); ax_,ay_=X+44,Y-246
    put(o,relit(s,X,Y,amb*.95,L+[(ax_,ay_,80,(1.,.55,.18),1.1)],rimk=1.8,flat=.6),X,Y)
    a=tone(o*1.75,2.4); glow(a,[(ax_-6,ay_+10,40,(1,.6,.24),.55),(ax_-6,ay_+10,12,(1,.85,.6),.5)]); bloom(a,.72,16,.42); motes(a,40,(200,120,1100,600),(1,.84,.5),8,.5); vignette(a,.36)
    b=''
    for x,y,s_,r,o_ in((ax_+34,ay_-62,1.0,8,1),(ax_+66,ay_-104,.84,-8,.85),(ax_+58,ay_-142,.68,9,.62),(ax_+92,ay_-172,.54,-6,.4)): b+=f'<g transform="translate({x},{y}) rotate({r}) scale({s_})" fill="#ffc65a" stroke="#5a2a14" stroke-width="1.800" opacity="{o_}"><use href="#nt" width="24" height="40"/></g>'
    b+=cslip(128,226,316,52,'It’s behind us. It’s still there.',(416,356),24)+sideslip(602,376,392,54,'Check, would you? Every so often.',ax_+30,ay_+6,26)
    b+=f'<g filter="url(#paper)"><path d="M28 652H330L322 672 330 694H28L36 672Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2"/></g>'+tx(178,680,'Sennet Strand, day 1, evening',19,a='middle',w=700)
    b+=tx(1240,686,'Walk on, and they stop',18,c='#fff3d6',a='end',extra='stroke="#2a1a24" stroke-width="4" stroke-linejoin="round" paint-order="stroke"')
    over(a,U.render(BD+b,'aside')); return a
if __name__=='__main__':
    for n in sys.argv[1:]: img(globals()[n]()).save(P+f'hd/{n}.png'); print(n)
