"""Night square with an Aside, the shop counter, and the meeting on the beach."""
from kit2 import *; from night import nightbase,WARM,GOLD; from dusk import duskbase
from PIL import ImageEnhance
def square():
    out,L,G,amb,T,raw=nightbase(0,18,1.03,1.05); hz=300
    who=[('town',0,232,492,1.0,0),('town',4,985,494,1.0,1),('town',1,455,498,.95,0),('town',5,1120,548,1.02,1),('sevb',2,700,560,1.0,1),('cazf',0,585,570,1.02,0),('town',2,372,566,.86,0)]
    ref={'town':590,'cazf':618,'sevb':425}; a=out
    L+=[(640,470,150,(1.,.72,.42),.55)]
    for f,i,x,y,m,fl in sorted(who,key=lambda t:t[3]):
        ht=(y-hz)*.64*m*1.03; s=fig(f,i,ht/ref[f]/2,sat=1.0); s=s[:,::-1] if fl else s; X,Y=T(x,y); X=int(X); Y=int(Y)//2*2
        groundshadow(a,s,X,Y,L[:-1],.7); put(a,relit(s,X,Y,amb*2.6,L,rimk=1.5),X,Y)
        if f=='cazf': G.append((X-34,Y-ht*.66,16,WARM,.55))
        if f=='sevb': G.append((X+24,Y-ht*.80,12,WARM,.5))
    a=tone(a*1.95,2.2); glow(a,G); bloom(a,.72,16,.42)
    motes(a,46,(100,230,1240,560),(1,.80,.42),3,.55); vignette(a,.38)
    u=cslip(708,262,330,46,'Severine has a joke, you know.',(742,366),23,True)+cslip(330,300,226,46,'Has she? What is it?',(566,392),23)
    over(a,U.render(u,'square')); return a
def cook(): return None
SHOP=[('Heel of Bread',20,'cor'),('Underfoot Pie',70,'cor'),('Pocket Tea',45,'nav'),('Sticking Plaster',30,'cor'),('Lamp Oil',50,'brs'),('Smith’s Leather',140,'brs'),('Ground Edge',160,'brs')]
def shopui():
    x,y,w,h=650,54,572,486; b=panel(x,y,w,h,44)+U.ribbon(x+150,y-20,'What’ll it be?','cor',272,27,40)
    b+=sc(x+34,y+58,'Buy',22,'#a5322f')+sc(x+86,y+58,'Sell',22,'#a08058')+f'<g filter="url(#ds)"><rect x="{x+w-158}" y="{y+34}" width="126" height="32" rx="16" fill="#f3dba8" stroke="#a5763f" stroke-width="1.6"/></g>'+tx(x+w-95,y+57,'312 marks',20,w=800,a='middle',c='#6b4326')+rule(x+30,x+w-30,y+74)
    for i,(n,p,_) in enumerate(SHOP):
        Y=y+106+i*37; on=n=='Smith’s Leather'
        if on: b+=f'<path d="M{x+24} {Y-25}H{x+w-24}V{Y+10}H{x+24}Z" fill="url(#amb)" stroke="#a5642a" stroke-width="1.6"/>'+note(x+34,Y-26,.78)
        b+=tx(x+62,Y,n,25,w=800 if on else 700,c='#4a2412' if on else INK)+f'<path d="M{x+70+len(n)*11.6} {Y-4}H{x+w-92}" stroke="#a5763f" stroke-width="2" stroke-dasharray="1.5 7" stroke-linecap="round" opacity=".7"/>'+tx(x+w-40,Y,p,25,w=900,a='end',c='#4a2412' if on else INK)
    Y=y+372; b+=rule(x+30,x+w-30,Y-12)
    for k,(f,i,nm,o,n,c) in enumerate((('cazp',0,'Caz',3,7,'#a5322f'),('sevp',2,'Severine',5,7,'#2c4079'))):
        X=x+34+k*262; b+=face(f,i,X-2,Y+4 if k==0 else Y,112 if k==0 else 120,(X-6,Y-6,92,104),frame=True)
        b+=sc(X+94,Y+26,nm,23,c)+tx(X+94,Y+54,'Defence',18,c='#8a6244')+tx(X+94,Y+86,o,28,w=900)+f'<path d="M{X+118} {Y+77}h22m-7-6l8 6-8 6" fill="none" stroke="#a5763f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'+tx(X+150,Y+86,n,32,w=900,c='#2e7d4a')+tx(X+174,Y+85,f'+{n-o}',19,w=800,c='#2e7d4a')
    b+=cslip(690,560,492,50,'Bought. Will Caz wear it now?',(560,470),25).replace('L575 470L','L700 585L') if 0 else ''
    b+=f'<g>{panel(650,566,572,64,0,False)}</g>'+tx(676,606,'Bought! Shall Caz wear it now?',25,w=800)+key(1040,582,'A')+sc(1080,605,'Yes',22)+key(1130,582,'B')+sc(1170,605,'No',22)
    b+=cslip(262,214,300,48,'It turns rain. And opinions.',(330,356),23)
    return b
def shop():
    out,L,G,amb,T,raw=nightbase(0,112,2.,1.9); a=out
    X,Y=T(75,418); L+=[(420,420,330,(1.,.66,.34),.75)]
    for f,i,x,y,sc_,fl in(('town',0,350,648,.27,0),('cazf',2,540,716,.272,0)):
        s=fig(f,i,sc_,sat=1.02); s=s[:,::-1] if fl else s
        groundshadow(a,s,x,y,L,.7); put(a,relit(s,x,y,amb*1.9,L,rimk=1.4),x,y)
    a=tone(a*1.75,2.3); glow(a,G); bloom(a,.74,18,.40); motes(a,26,(60,200,640,600),(1,.80,.42),4,.5); vignette(a,.34)
    over(a,U.render(shopui(),'shop')); return a
def meetui():
    x,y,w,h=60,556,980,138; b=f'<g filter="url(#paper)"><path d="M{x} {y+4}Q{x+w*.4} {y-5} {x+w+190} {y+2}L{x+w+194} {y+h-3}Q{x+w*.5} {y+h+7} {x} {y+h}Z" fill="url(#pap)" stroke="#6b3f26" stroke-width="2.6"/></g><rect x="{x+12}" y="{y+11}" width="{w+166}" height="{h-21}" fill="none" stroke="#b98a50" stroke-width="1.5" opacity=".8"/>'
    b+=U.staff(x+30,x+w-110,y+88,8,.33)+U.corners(x+6,y+5,w+180,h-9)
    b+=face('sevp',0,1276,312,470,flip=True)
    b+=U.ribbon(x+36,y-21,'Severine','nav',164)
    b+=tx(x+48,y+62,'That is an unregistered Graver. Carrying one without',30)+tx(x+48,y+100,'papers is an offence under the Treaty of Vaults.',30)+note(x+w-178,y+84,1.02)
    b+=cslip(520,196,318,50,'Arrest him gently, darling.',(642,312),25,True)
    return b
def meet():
    a=view('bgtown',500,92,1.8,sat=.98); L=(1.10,1.02,.88)
    for f,i,x,y,k,fl in(('cazf',0,360,552,.27,0),('sevb',2,640,548,.385,0)):
        s=lit(fig(f,i,k,sat=1.06)); s=s[:,::-1] if fl else s; shadow(a,s,x,y,dx=.55,sq=.28,k=.62); over(a,layer(s,x,y))
    bloom(a,.84,16,.28); vignette(a,.26); over(a,U.render(meetui(),'meet')); return a
if __name__=='__main__':
    for n in sys.argv[1:] or ['square','shop','meet']: img(globals()[n]()).save(P+f'hd/{n}.png')
