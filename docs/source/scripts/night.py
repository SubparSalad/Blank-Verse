"""Underfoot at night, the whole square, lit by its own lamps."""
from relight import *
import ui_hd as U
WARM=(1.,.58,.22); GOLD=(1.,.70,.34); RED=(1.,.36,.18)
def nightbase(cx=0,cy=0,Z=1.,k=1.):
    a=view('bgtown',cx,cy,Z,sat=.92); T=lambda x,y:((x-cx)*Z,(y-cy)*Z); A=lin(a); l=A.mean(-1,keepdims=True)
    A=l+(A-l)*.95; A=A/(1+A*.55)*1.25          # hold back the painted sunlight a little
    amb=np.array([.052,.082,.185])*k; moon=np.clip(1-yy/H*.35,0,1)[...,None]
    E=np.zeros((H,W,3))+amb*moon
    lamps=[(851,208,WARM,.9),(886,229,GOLD,.9),(931,251,RED,.9),(995,263,GOLD,1.),(1124,144,GOLD,.8)]
    L=[]; G=[]
    for x,y,c,s in lamps:
        X,Y=T(x,y); L.append((X,Y,95*Z,c,1.1*s)); G.append((X,Y,46*Z,c,.42*s)); G.append((X,Y,13*Z,(1,.86,.6),.8))
        L.append((X,T(0,470)[1],150*Z,c,.34*s,.34))
    X,Y=T(1041,300); L+= [(X,Y,120*Z,GOLD,1.9),(X-6,T(0,478)[1],190*Z,GOLD,1.05,.36)]; G+=[(X,Y,60*Z,GOLD,.55),(X,Y,15*Z,(1,.9,.7),.95)]
    X,Y=T(9,347); L+=[(X,Y,75*Z,WARM,1.6)]; G+=[(X,Y,44*Z,WARM,.5),(X,Y,12*Z,(1,.88,.6),.9)]
    X,Y=T(75,378); L+=[(X,Y,78*Z,GOLD,1.9)]
    X,Y=T(152,376); L+=[(X,Y,62*Z,WARM,3.0),(X+40*Z,T(0,480)[1],250*Z,WARM,1.45,.34)]; G+=[(X,Y,58*Z,WARM,.40)]
    X,Y=T(153,300); L+=[(X,Y,26*Z,WARM,1.6)]
    X,Y=T(1190,385); L+=[(X,Y,120*Z,GOLD,1.15)]
    X,Y=T(550,385); L+=[(X,Y,48*Z,GOLD,1.35),(X,T(0,452)[1],110*Z,GOLD,.55,.3)]
    X,Y=T(420,392); L+=[(X,Y,70*Z,(.45,.7,1.),.28)]
    E=E+field(L)
    # window glass lit from inside; the painted bars stay dark
    out=A*E; pane=np.clip((a[...,2]-a[...,0]*.80)*9+.15,0,1)
    for x0,y0,x1,y1,s in((191,150,211,178,1.),(15,178,42,220,.9),(449,212,462,229,1.),(431,255,449,278,.9),(434,302,451,322,1.),(612,219,622,240,.8),(601,250,613,268,.7),(622,255,634,276,.9),(664,295,672,308,.8),(652,343,662,362,1.),(704,322,714,340,1.),(725,324,733,338,.8),(1213,103,1232,121,1.),(202,328,226,346,.9),(707,248,711,256,.7),(355,222,362,232,.8)):
        X0,Y0=T(x0,y0); X1,Y1=T(x1,y1); b=(xx>=X0)&(xx<X1)&(yy>=Y0)&(yy<Y1); m=nd.gaussian_filter(b*pane,.6)*s; out+=m[...,None]*np.array([1.5,.80,.27])
        G.append(((X0+X1)/2,(Y0+Y1)/2,(X1-X0)*1.5,WARM,.20*s))
    # stars, only in open sky
    r=np.random.default_rng(6); sky=(a[...,2]>a[...,0]*1.32)&(a[...,2]>.62)&(yy<T(0,175)[1]); sky=nd.binary_erosion(sky,iterations=5)
    for _ in range(900):
        x,y=int(r.uniform(0,W))//2*2,int(r.uniform(0,H*.3))//2*2
        if sky[y,x]: out[y:y+2,x:x+2]+=r.uniform(.05,.6)**1.6*np.array([1,.95,.85])
    return out,L,G,np.array(amb),T,a
def night(ui=True):
    out,L,G,amb,T,raw=nightbase(0,18,1.03,1.05); hz=300
    who=[('town',0,232,492,1.0,0),('town',4,985,494,1.0,1),('town',1,560,498,.95,0),('town',5,1120,548,1.02,1),('sevb',2,690,560,1.0,1),('cazf',0,590,570,1.02,0),('town',2,390,560,.86,0)]
    ref={'town':590,'cazf':618,'sevb':425}
    a=out
    for f,i,x,y,m,fl in sorted(who,key=lambda t:t[3]):
        ht=(y-hz)*.64*m*1.03; s=fig(f,i,ht/ref[f]/2,sat=1.0); s=s[:,::-1] if fl else s; X,Y=T(x,y); X=int(X); Y=int(Y)//2*2
        groundshadow(a,s,X,Y,L,.7); LL=L+[(X-16 if f=='cazf' else X,Y-ht*.7,34,WARM,.0)]
        put(a,relit(s,X,Y,amb*2.4,L,rimk=1.5),X,Y)
        if f=='cazf': G.append((X-34,Y-ht*.66,16,WARM,.55))
        if f=='sevb': G.append((X+24,Y-ht*.80,12,WARM,.5))
    a=tone(a*1.9,2.2); glow(a,G); bloom(a,.72,16,.42)
    motes(a,70,(100,230,1240,560),(1,.80,.42),3,.55); vignette(a,.38)
    return a
if __name__=='__main__': img(night()).save(P+'hd/night.png')
