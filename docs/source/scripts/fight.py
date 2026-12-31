"""Two new battle pictures: a foe held in time, and the moment it is let go."""
import inspect
from dusk import *; import scenes as S, ui_hd as U
def cranefig(ang=0,scale=.25):
    """the yard crane with its hook swung out: hook and cables turn together about the wheel at the end of the arm"""
    im=src('crane',0); a=np.asarray(im).copy(); h,w=a.shape[:2]; pad=380; A=np.zeros((h+20,w+pad,4),'uint8'); A[:h,pad:]=a
    if ang:
        Y,X=np.mgrid[0:A.shape[0],0:A.shape[1]]; x=X-pad; part=(x<150)&(Y>124)&(Y<545)&~((x>112)&(Y<232)); part&=~((x>128)&(Y>500)); P0=np.where(part[...,None],A,0).astype('uint8'); A=np.where(part[...,None],0,A).astype('uint8')
        r=Image.fromarray(P0).rotate(-ang,resample=Image.BICUBIC,center=(pad+76,104)); B=Image.fromarray(A); C=Image.new('RGBA',B.size); C.alpha_composite(r); C.alpha_composite(B); A=np.asarray(C)
    key=f'crane{ang}'; _s=sys.modules['hd']._s; _s[key]=[Image.fromarray(A)]
    aa=np.asarray(_s[key][0])[...,3]>100; ys=np.where(aa.any(1))[0]; xs=np.where(aa.any(0))[0]
    s=fig(key,0,scale); return s,pad   # feet centre moves right by pad*scale*2/2
def putcrane(ang,x): s,pad=cranefig(ang); return s,int(x-pad*.25)//2*2
def ribbonui(party,right,boss,extra='',name='rib',foe='The Crane'):
    s=inspect.getsource(U.battle_ui); import re
    i=s.index('for x,(f,i),nm'); j=s.index(':\n',i); s=s[:i]+'for x,(f,i),nm,rf,hp,mx,v,lead in PARTY'+s[j:]
    i=s.index("    b+=f'<text x=\"{X+68}\""); j=s.index('    # boss plate'); s=s[:i]+'    b+=RIGHT(X,y)\n'+s[j:]
    s=s.replace('    return render(b,name)','    b+=EXTRA\n    return render(b,name)').replace('The Crane',foe)
    g=dict(U.__dict__); g.update(PARTY=party,RIGHT=right,EXTRA=extra); exec(s,g); return g['battle_ui'](boss=boss[0],tail=boss[1],hit=False,say=False,name=name)
def rt(a,b): return lambda X,y:f'<text x="{X+68}" y="{y+52}" font-family="AlegSC" font-weight="800" font-size="27" fill="{U.INK}">{a}</text><text x="{X+162}" y="{y+51}" font-family="Aleg" font-weight="700" font-size="20" fill="#8a6244">{b}</text>'
def halfpix(f): return np.repeat(np.repeat(f[::2,::2],2,0),2,1)
def hold():
    b=bg('bgstrand',sat=.92); far=np.clip((400-yy)/60,0,1)[...,None]; bl=np.stack([nd.gaussian_filter(b[...,i],1.0) for i in range(3)],-1); b=b*(1-far)+(bl*.92+np.array([.80,.90,.97])*.08)*far
    a=S.grid(b); C,cx=putcrane(46,1030); cr=(cx,590); sv=(664,594); cz=(420,462)
    # the world dims for half a second, and one patch of it turns amber
    l=a.mean(-1,keepdims=True); a[:]=(l+(a-l)*.72)*np.array([.60,.64,.80])
    d=((xx-1010)/300)**2+((yy-470)/330)**2; p=halfpix(np.clip(1.18-d,0,1)**.8*np.clip((yy+260)/300,0,1)); p=np.round(p*14)/14
    pool=np.exp(-(((xx-1000)/330)**2+((yy-590)/62)**2)); mix=np.clip(p*.80+pool*.45,0,.94)[...,None]; am=np.clip(l*1.15,0,1)**.9*np.array([1.34,.86,.30])+np.array([.10,.045,.0]); a[:]=a*(1-mix)+am*mix
    Z=lit(fig('cazb',2,.25,sat=1.08)); V=lit(fig('sevb',1,.25))
    S.reflect(a,C,*cr,k=.35); shadow(a,C,cr[0],cr[1]-16,dx=.42,sq=.17,k=.5,soft=3); S.contact(a,[(924,586,66),(1124,570,50),(1224,574,52)],.7)
    shadow(a,V,*sv,dx=.6,sq=.2,k=.7); e=np.exp(-(((xx-470)/92)**2+((yy-598)/15)**2)**1.6); a*=1-(e*.55)[...,None]*np.array([.8,.75,.5])
    # where the blow will land: a white outline on the sand
    Y=yy; ring=np.abs(np.hypot((xx-566)/104,(Y-596)/22)-1); th=np.arctan2((Y-596)/22,(xx-566)/104); dash=(np.sin(th*11)>-.35); o=halfpix(((ring<.10)&dash).astype(float)); screen(a,nd.gaussian_filter(o,5)[...,None]*.8); a[:]=a*(1-o[...,None])+o[...,None]
    # the held machine: amber glass over its own colours
    c=C.copy(); lum=c[...,:3].mean(-1,keepdims=True); ramp=np.clip(lum**.80*1.25,0,1)*np.array([1.22,.80,.30])+np.array([.10,.03,.0]); c[...,:3]=np.clip(c[...,:3]*.26+ramp*.80,0,1)
    m=c[...,3]>0; e=m&~nd.binary_erosion(m,iterations=2,border_value=0); c[e,:3]=c[e,:3]*.25+np.array([1,.90,.55])*.75
    G=layer(c,*cr); screen(a,nd.gaussian_filter(G[...,3],11)[...,None]*np.array([.60,.33,.08])); over(a,G)
    r=np.random.default_rng(9)      # dust and spray that has stopped in the air
    for _ in range(170):
        x=int(1005+r.normal(0,1)*165)//2*2; y=int(r.uniform(96,590))//2*2; z=int(r.choice([2,2,2,4]))
        if 0<x<W-6 and ((x-1010)/300)**2+((y-470)/390)**2<1: a[y:y+z,x:x+z]=a[y:y+z,x:x+z]*.25+np.array([1,.93,.66])*.75
    K=(.46,.30,.16)
    over(a,layer(V,*sv)); S.burst(a,862,436,60,12,5)
    v=layer(V,*sv); rim=halfpix(((v[...,3]>0)&(np.roll(v[...,3],-4,1)==0)).astype(float)); screen(a,rim[...,None]*np.array(K)*1.4)
    over(a,layer(Z,*cz)); v=layer(Z,*cz); rim=halfpix(((v[...,3]>0)&(np.roll(v[...,3],-4,1)==0)).astype(float)); screen(a,rim[...,None]*np.array(K))
    bloom(a,.84,13,.26); vignette(a,.34)
    N=[(980,262,31),(1086,330,36),(940,356,52),(1040,412,33),(1150,404,38),(1008,486,54),(1104,508,35),(912,512,57)]
    x=''.join(f'<g transform="translate({X},{Y}) rotate({(-7,5,-3,8,-5,4,-8,6)[i]})"><path d="M-27 -21H27L31 -15V15L27 21H-27L-31 15V-15Z" fill="url(#pap)" stroke="#7a4218" stroke-width="2" filter="url(#ds)"/><circle cx="0" cy="-16" r="3.4" fill="#b5702f" stroke="#5a3420"/><text y="11" text-anchor="middle" font-family="Aleg" font-weight="900" font-style="italic" font-size="30" fill="#8a2f22">{n}</text></g>' for i,(X,Y,n) in enumerate(N))
    x+=U.num(862,392,'57',58,-5)
    x+=f'<g transform="translate(1108,122)"><text font-family="AlegSC" font-weight="800" font-size="30" fill="#fff3d2" stroke="#5a2a14" stroke-width="7" stroke-linejoin="round" paint-order="stroke">Held</text>'+''.join(f'<circle cx="{84+i*21}" cy="-9" r="7" fill="{"#ffc95e" if i<2 else "#6b4326"}" stroke="#5a2a14" stroke-width="2.4"/>' for i in range(3))+'</g>'
    x+=U.slip(96,196,246,50,'Mind the hook, lad!',(330,262),25)
    ui=ribbonui([(20,('cazp',1),'Caz','cor',231,260,2.4,1),(452,('sevp',0),'Severine','nav',204,231,1.0,0)],rt('Let Go','8 Kept hits'),(.55,0),x,'hold'); over(a,ui); return a
def letgo():
    o,amb,T,raw,hz=duskbase(star=None,pool=.6); C,cx=putcrane(0,1006); cr=(cx,590); cz=(634,594); sv=(322,540); bx,by=846,470
    L=[(bx,by,330,(1.,.72,.36),3.1),(-80,250,560,(1.,.46,.20),.8)]
    E=field([(bx,by,300,(1.,.66,.30),1.7),(bx,590,330,(1.,.62,.30),1.5,.26)]); o+=lin(raw)*E
    for s,x,y in((C,cx,590),(lit(fig('sevb',0,.25),rim=0),*sv),(lit(fig('cazb',1,.25,sat=1.08),rim=0),*cz)): groundshadow(o,s,x,y,[(bx,by-40,300,(1,1,1),1.)],.62)
    S.contact(o,[(906-6,586,66),(1100,570,50),(1200,574,52)],.72)
    sc,sz,sv_=C,fig('cazb',1,.25,sat=1.08),fig('sevb',0,.25)
    put(o,relit(sc,cx,590,amb*.75,L+[(1003,402,70,(1.,.42,.12),1.6)],rimk=1.5,flat=.6),cx,590); put(o,relit(sv_,*sv,amb*.95,L,rimk=1.7),*sv)
    a=tone(o*1.7,2.4)
    S.slash(a,686,462,98,206,-132,52,(1.0,.74,.32),(1.0,.44,.14),(-26,12)); S.slash(a,700,452,150,232,-120,30,(1.0,.55,.22),(1.0,.36,.12),(-22,12),.55)
    z=np.zeros((H,W,3)); Zr=relit(sz,*cz,amb*.95,L,rimk=1.9); q=Zr.copy(); q[...,:3]=tone(Zr[...,:3]*1.7,2.4); over(a,layer(q,*cz))
    # everything that was waiting arrives at once
    r=np.random.default_rng(21); d=np.hypot(xx-bx,(yy-by)*1.08)
    for R,w,k in((214,9,.5),(150,14,.42)): screen(a,halfpix(np.exp(-((d-R)/w)**2)*(.55+.45*np.sin(np.arctan2(yy-by,xx-bx)*3+R)))[...,None]*np.array([1.,.74,.36])*k)
    for _ in range(210):
        t=r.uniform(0,6.283); l=abs(r.normal(0,1))*150+50; x=int(bx+l*np.cos(t)*1.2)//2*2; y=int(by+l*np.sin(t)*.95)//2*2; n=int(r.integers(1,7)); c=((1,.95,.70),(1,.72,.30),(1,.50,.20),(1,.90,.55))[int(r.integers(4))]
        for i in range(n):
            X=int(x+i*2*np.cos(t))//2*2; Y=int(y+i*2*np.sin(t))//2*2
            if 0<=X<W-2 and 60<Y<622: a[Y:Y+2,X:X+2]=c
    for x,y,q in((730,600,34),(790,606,46),(860,604,50),(930,602,40),(690,602,28),(980,606,34)):
        for j in range(5):
            X=x+r.uniform(-q,q)*.9; Y=y-r.uniform(0,q)*.6; R=q*r.uniform(.35,.62); m=halfpix((np.hypot(xx-X,(yy-Y)*1.2)<R).astype(float))>0; up=np.clip((Y-yy)/R*.5+.5,0,1)[...,None]; a[m]=(a*.68+(np.array([1,.86,.62])*up+np.array([.62,.42,.52])*(1-up))*.32)[m]
    S.burst(a,bx,by,170,20,8); S.burst(a,1010,360,64,12,3); S.burst(a,1090,520,52,12,6)
    bloom(a,.80,18,.40); vignette(a,.34)
    N=[(1010,214,31,40,-9),(1098,268,36,42,6),(1168,336,38,42,10),(938,196,52,44,-4),(1184,430,35,38,4),(1070,172,54,44,3),(1144,506,33,38,-6),(960,150,57,44,-7)]
    x=''.join(U.num(X,Y,str(n),f,t) for X,Y,n,f,t in N)+U.num(846,356,'497',132,-6)
    x+=U.slip(452,250,214,50,'And… let go!',(588,392),26)
    ui=ribbonui([(20,('cazp',0),'Caz','cor',231,260,2.6,1),(452,('sevp',2),'Severine','nav',204,231,1.2,0)],rt('Let Go','8 hits land'),(.34,.21),x,'letgo'); over(a,ui); return a
if __name__=='__main__':
    for n in sys.argv[1:] or ['hold','letgo']: img(globals()[n]()).save(P+f'hd/{n}.png')
