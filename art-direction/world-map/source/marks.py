# every town, dungeon and landmark, built from simple solids
import math, random
import numpy as np
from kit import *
from layout import P
X=lambda u:u-8
Y=lambda v:4.5-v
def mats():
    g=globals()
    g['STONE']=mat('stone','8f9088','6f746f',moss='6d8a3c',nscale=16); g['RUST']=mat('rust','9a6a45','5f4a40',moss='7d8a48',nscale=22,mosst=(.7,1.1)); g['DARK']=mat('dark','2c2830'); g['OLD']=mat('old','c9b388','a18a68',moss='8a9a55',nscale=9,mosst=(.75,1.2))
    g['CREAM']=mat('cream','f0e2c4','dcc9a4'); g['WHITE']=mat('white','faf4e6','e8dec9'); g['GREY']=mat('greyw','b9b4ac','96929a'); g['TIMB']=mat('timb','a87c50','86603e'); g['PLAST']=mat('plast','e9d6b0','cfae80')
    g['RED']=mat('red','c8543a','a83f33',nscale=30); g['BLUE']=mat('blue','4f6c9c','3d547f',nscale=30); g['TEAL']=mat('teal','3aa6a0','2c8287'); g['ORNG']=mat('orng','e0793a','c95f30',nscale=30); g['GOLD']=mat('gold','f2bf3f','d9962c',rough=.35); g['SNOWR']=mat('snowr','f4f6fa','dfe7f2'); g['CIN']=mat('cin','c77f4d','a9653f'); g['CORAL']=mat('coral','ee7f66','d9604f'); g['YEL']=mat('yel','f3cf52','e2b03a'); g['SLATE']=mat('slate','565a70','43465a'); g['BONE']=mat('bone','f2e6cd','dccaa8')
    g['WIN']=mat('win','ffd27a',emit=2.2); g['LAMP']=mat('lamp','ffdf8e',emit=14); g['LAVA']=mat('lava','ff7a22',emit=6); g['AMB']=mat('amb','f5a623','ffd25c',emit=.35,rough=.2,nscale=6); g['AMBD']=mat('ambd','7a4a22','5a371f',nscale=10); g['CRANE']=mat('crane','e3a72c','a8702a',nscale=30); g['SAIL']=mat('sail','fdf6e2','efe0bd'); g['HULL']=mat('hull','8a5a38','6d452d'); g['FOAM']=mat('foam','ffffff','e9fbfa'); g['BASALT']=mat('basalt','4a3f45','332b33'); g['EYE']=mat('eye','ffcf6a',emit=3)
    g['FLAG']=mat('flag','c33d3a'); g['HEDGE']=mat('hedge','557a37','6f963f')
def colossus(k,x,y,z,s,face,pose='step',st=None,head=True,seed=0):
    """old war machine: barrel body, small domed head with one round eye, heavy forearms, broad toes. face = heading angle"""
    st=st or STONE; c,sn=math.cos(face),math.sin(face)
    def W(p): return (x+s*(p[0]*c-p[1]*sn),y+s*(p[0]*sn+p[1]*c),z+s*p[2])
    def limb(a,b,r0,r1): k.beam(W(a),W(b),r0*s,r1*s,st,10)
    def orb(p,r,m=None,sq=(1,1,1)): q=W(p); k.ball(*q,r*s*sq[0],r*s*sq[1],r*s*sq[2],m or st,14,9,rot=face)
    def foot(p):
        orb((p[0]+.05,p[1],p[2]),.115,sq=(1.35,1.0,.55))
        for i in range(4): orb((p[0]+.19-.012*abs(i-1.2),p[1]-.085+.057*i,p[2]-.012),.038,sq=(1.1,1,1.0))
    P_=dict(step=dict(pel=(0,0,.60),ch=(.05,0,.90),hd=(.13,0,1.15),l=[(0,.1,.57),(-.10,.1,.32),(-.15,.1,.08)],r=[(.02,-.1,.57),(.27,-.1,.58),(.30,-.1,.36)],al=[(.03,.25,.97),(-.12,.32,.74)],ar=[(.03,-.25,.97),(-.05,-.33,.72),(.09,-.35,.50)]),
     stand=dict(pel=(0,0,.60),ch=(.03,0,.88),hd=(.10,0,1.12),l=[(0,.1,.57),(.03,.11,.32),(0,.12,.06)],r=[(0,-.1,.57),(.02,-.11,.32),(0,-.12,.06)],al=[(.03,.25,.95),(.05,.33,.70),(.13,.33,.48)],ar=[(.03,-.25,.95),(0,-.32,.72)]),
     kneel=dict(pel=(0,0,.32),ch=(.12,0,.58),hd=(.25,0,.78),l=[(0,.1,.32),(.24,.12,.34),(.24,.12,.08)],r=[(0,-.1,.30),(.08,-.12,.06),(-.18,-.12,.05)],al=[(.12,.25,.64),(.22,.32,.40),(.36,.3,.18)],ar=[(.12,-.25,.64),(.2,-.33,.38),(.34,-.3,.12)]))[pose]
    orb(P_['pel'],.13,sq=(1,1.15,.9)); limb(P_['pel'],P_['ch'],.115,.15); orb(P_['ch'],.205,sq=(.92,1.12,.95)); ch=P_['ch']; orb((ch[0]+.15,ch[1],ch[2]-.01),.075,DARK,(.6,1,1))
    if head: hd=P_['hd']; limb(ch,hd,.08,.06); orb(hd,.095,sq=(1.05,1,1)); orb((hd[0]+.075,hd[1],hd[2]+.005),.04,DARK); orb((hd[0]+.102,hd[1],hd[2]+.005),.018,EYE)
    for q in('l','r'):
        a,b,d=P_[q]; limb(a,b,.085,.075); orb(b,.085); limb(b,d,.072,.09); foot(d)
    for q in('al','ar'):
        L=P_[q]; orb(L[0],.105); limb(L[0],L[1],.062,.06); orb(L[1],.07)
        if len(L)>2:
            limb(L[1],L[2],.065,.09); orb(L[2],.085)
            for i in range(4): limb((L[2][0]+.02,L[2][1]-.05+.034*i,L[2][2]-.04),(L[2][0]+.06,L[2][1]-.05+.034*i,L[2][2]-.15),.017,.013)
def hand(k,x,y,z,s,rot=0,st=None):
    st=st or STONE; c,sn=math.cos(rot),math.sin(rot); W=lambda p:(x+s*(p[0]*c-p[1]*sn),y+s*(p[0]*sn+p[1]*c),z+s*p[2])
    k.beam(W((0,0,-.2)),W((0,0,.12)),.15*s,.15*s,st); k.beam(W((0,0,.08)),W((0,.02,.40)),.16*s,.21*s,st,12,.5)
    for i,(a,l) in enumerate(((-.30,.30),(-.1,.37),(.1,.35),(.29,.27))):
        b=(a*.5,.02,.38); m=(a*.85,-.02,.38+l*.6); e=(a*1.0,-.12,.38+l); k.beam(W(b),W(m),.052*s,.047*s,st); k.ball(*W(m),.05*s,.05*s,.05*s,st); k.beam(W(m),W(e),.045*s,.032*s,st); k.ball(*W(e),.034*s,.034*s,.034*s,st)
    k.beam(W((-.15,0,.2)),W((-.34,-.06,.36)),.06*s,.05*s,st); k.beam(W((-.34,-.06,.36)),W((-.36,-.14,.50)),.048*s,.035*s,st)
def ship(k,x,y,s,r=0,sail=None):
    c,sn=math.cos(r),math.sin(r); W=lambda p:(x+s*(p[0]*c-p[1]*sn),y+s*(p[0]*sn+p[1]*c),s*p[2]); vs=[]
    for t,w,h in((-.5,.5,.32),(-.25,.9,.22),(.15,.9,.2),(.5,.55,.24),(.8,.02,.36)): vs+=[W((t,-.2*w,h)),W((t,.2*w,h)),W((t,.1*w,-.06)),W((t,-.1*w,-.06))]
    f=[]; 
    for i in range(4):
        for j in range(4): f.append((i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))
    k.add(vs,f,HULL); k.add(vs[:4],[(0,1,2,3)],HULL)
    for t,h,w in((-.15,.95,.62),(.35,.8,.5)):
        k.beam(W((t,0,.1)),W((t,0,h+.1)),.022*s,.015*s,HULL,5)
        a=[]; 
        for i in range(5):
            u=i/4; b=.16*math.sin(u*math.pi); a+=[W((t+.03+b,-w/2*(1-.25*u),.28+u*(h-.3))),W((t+.03+b,w/2*(1-.25*u),.28+u*(h-.3)))]
        k.add(a,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)],sail or SAIL,True)
def town(k,cx,cy,H,R,n,sz,walls,roofs,seed,avoid=(),win=None,rmin=0,filt=None,facing=None):
    rn=random.Random(seed); pts=[]; t=0
    while len(pts)<n and t<6000:
        t+=1; a=rn.random()*6.283; r=R*math.sqrt(rn.random()); x=cx+r*math.cos(a); y=cy+r*math.sin(a)*.85
        if r<rmin or any(math.hypot(x-p,y-q)<sz*1.55 for p,q in pts) or any(math.hypot(x-p,y-q)<d for p,q,d in avoid): continue
        z=H(x,y); 
        if z<.012 or (filt and not filt(x,y)): continue
        pts.append((x,y)); k.house(x,y,z,sz*(.85+.35*rn.random()),rn.choice(walls),rn.choice(roofs),(rn.choice((0,0,math.pi/2))+rn.uniform(-.25,.25)),rn,win)
def build(H,RO,only=None):
    """H(x,y) ground height, RO(x,y) distance to road"""
    mats(); rd=lambda x,y:RO(x,y)>.05; w=lambda n:(X(P[n][0]),Y(P[n][1]))
    # Saltbreak: yard of dead machines on a grey beach
    k=Kit('saltbreak'); x,y=w('saltbreak'); town(k,x+.02,y+.02,H,.27,17,.075,[TIMB,PLAST,RUST],[RUST,RED,CIN],3,win=WIN,filt=rd)
    for i in range(7): k.arc((x-.42+i*.075,y-.26-.012*i,-.02),math.pi/2+.25,.15-.006*abs(i-3),.018,RUST,.12,math.pi*.62,9,.45,6,1.75); k.arc((x-.42+i*.075,y-.26-.012*i,-.02),math.pi/2+.25,.15-.006*abs(i-3),.018,RUST,math.pi-.12,math.pi*.60,9,.45,6,1.75)
    cx,cy=x-.27,y+.2; z=max(H(cx,cy),0); 
    for a in range(4): k.beam((cx+.07*math.cos(a*1.57+.7),cy+.07*math.sin(a*1.57+.7),z-.02),(cx,cy,z+.22),.014,.012,RUST,5)
    k.box(cx,cy,z+.2,.09,.08,.08,CRANE); k.beam((cx,cy,z+.26),(cx-.26,cy-.04,z+.47),.02,.012,CRANE,4); k.beam((cx,cy,z+.26),(cx+.12,cy+.02,z+.35),.018,.02,CRANE,4); k.beam((cx-.25,cy-.04,z+.46),(cx-.25,cy-.04,z+.2),.004,.004,DARK,4); k.box(cx-.25,cy-.04,z+.17,.03,.03,.04,RUST)
    colossus(k,x-.62,y+.62,-.22,.82,math.radians(200),'stand'); colossus(k,x-.95,y-.1,-.30,.62,math.radians(250),'kneel'); colossus(k,x+.02,y-.78,-.05,.5,math.radians(230),'kneel',head=False); k.done()
    # Underfoot and Grandstride
    k=Kit('underfoot'); x,y=w('underfoot'); town(k,x,y-.02,H,.30,26,.078,[PLAST,CREAM],[RED,RED,ORNG,BLUE],5,win=WIN,filt=rd,rmin=.06); k.cyl(x,y,H(x,y),.035,.035,.015,GREY,12); k.cyl(x,y,H(x,y),.008,.02,.05,GREY,8)
    s=1.25; fa=math.radians(205); fx,fy=.38*s,-.1*s; ox=x-(fx*math.cos(fa)-fy*math.sin(fa)); oy=y-(fx*math.sin(fa)+fy*math.cos(fa)); colossus(k,ox,oy,H(ox-.1,oy+.1)-.02,s,fa,'step'); k.done()
    # Tor Kessel
    k=Kit('torkessel'); x,y=w('torkessel'); z0=H(x,y); n=12
    for r,h,zz in((.30,.07,H(x+.27,y)),): 
        for i in range(n):
            a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; p=(x+r*math.cos(a),y+.87*r*math.sin(a)); q=(x+r*math.cos(b),y+.87*r*math.sin(b)); z=min(H(*p),H(*q),z0); m=((p[0]+q[0])/2,(p[1]+q[1])/2); k.box(*m,z-.08,math.dist(p,q)*1.05,.03,h+.09,GREY,math.atan2(q[1]-p[1],q[0]-p[0])); k.cyl(*p,H(*p)-.08,.030,.030,h+.13,GREY,8); k.cyl(*p,H(*p)+h+.05,.038,0,.07,BLUE,8)
    town(k,x,y,H,.255,24,.066,[GREY,CREAM],[BLUE,SLATE,BLUE],8,win=WIN,avoid=[(x,y+.05,.15)])
    k.box(x,y+.06,z0-.02,.24,.17,.17,GREY); k.box(x,y+.07,z0+.14,.15,.12,.14,GREY)
    for a,b,r,h in((-.12,-.03,.034,.27),(.12,-.03,.034,.27),(-.12,.14,.034,.31),(.12,.14,.034,.31),(0,.08,.046,.50),(-.055,.03,.022,.36),(.055,.03,.022,.36)): k.cyl(x+a,y+b,z0-.02,r,r*.92,h,GREY,10); k.cyl(x+a,y+b,z0-.02+h,r*1.3,0,r*3.4,BLUE,10); k.beam((x+a,y+b,z0+h+r*3.2),(x+a,y+b,z0+h+r*3.2+.05),.004,.004,GOLD,4)
    k.box(x+.03,y+.08,z0+.675,.055,.004,.03,FLAG); k.done()
    # Gloamwater and the wedding isle
    k=Kit('gloamwater'); x,y=w('gloamwater'); town(k,x,y,H,.24,17,.078,[PLAST,CREAM,TIMB],[RED,ORNG,TEAL],12,win=WIN,filt=rd)
    for a,b in((-.14,.24),(.0,.29),(.13,.27),(.24,.22),(-.05,.38)):
        for p,q in((-.03,-.03),(.03,-.03),(.03,.03),(-.03,.03)): k.beam((x+a+p,y+b+q,-.05),(x+a+p,y+b+q,.035),.005,.005,TIMB,4)
        k.box(x+a,y+b,.028,.10,.09,.008,TIMB); k.house(x+a,y+b,.036,.062,PLAST,RED,.1,random.Random(int(a*100)),WIN)
    k.beam((x-.14,y+.2,.03),(x+.24,y+.2,.03),.012,.012,TIMB,4); k.beam((x,y+.15,.03),(x,y+.36,.03),.012,.012,TIMB,4)
    for a,b,r in((-.4,.42,.3),(.5,.25,2),(.1,.62,1.2)): ship(k,x+a,y+b,.09,r)
    x,y=w('held'); z=H(x,y); k.box(x,y,z-.02,.13,.08,.10,WHITE); k.gable(x,y,z+.08,.13,.08,.05,BLUE); k.cyl(x-.06,y,z,.022,.022,.14,WHITE,8); k.cyl(x-.06,y,z+.14,.028,0,.06,BLUE,8); k.cyl(x+.06,y,z,.022,.022,.14,WHITE,8); k.cyl(x+.06,y,z+.14,.028,0,.06,BLUE,8); k.done()
    # Low Road gates
    k=Kit('lowroad')
    for n,sg in(('lowroad',1),('lowroad2',-1)):
        x,y=w(n); z=H(x,y); k.box(x,y+.07*sg,z-.02,.20,.06,.17,OLD,0,.85); k.box(x,y+.035*sg,z,.085,.01,.10,DARK); k.ball(x,y+.035*sg,z+.10,.042,.012,.04,DARK)
        for a in(-.13,.13): k.cyl(x+a,y+.02*sg,z-.02,.022,.018,.20,OLD,8); k.ball(x+a,y+.02*sg,z+.20,.018,.018,.018,LAMP,8,6)
    k.done()
    # Coldhearth
    k=Kit('coldhearth'); x,y=w('coldhearth'); town(k,x,y+.0,H,.23,16,.08,[TIMB,CIN],[SNOWR,SNOWR,RED],21,win=WIN,filt=rd); z=H(x,y+.08); k.cyl(x,y+.08,z,.05,.04,.26,CIN,10); k.cyl(x,y+.08,z+.26,.055,.055,.03,SNOWR,10); k.ball(x,y+.08,z+.30,.03,.03,.03,LAMP); k.done()
    # Emberspan: a giant road into the sky, broken over the gulf, once reaching the volcano
    k=Kit('emberspan'); x0,y0=w('emberspan'); x1,y1=X(13.45),Y(1.72); n=11; L=math.dist((x0,y0),(x1,y1)); an=math.atan2(y1-y0,x1-x0); zt=.46; step=L/n
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t; g=max(H(x,y),-.1); br={5:.62,6:.0,7:.42,8:.78}.get(i,1); top=(zt)*br
        if br==0: k.box(x+.05,y-.1,-.03,.2,.12,.09,OLD,.6); continue
        k.box(x,y,g-.05,.10,.17,top-g+.03,OLD,an,.8,.9)
        if i<n and br==1 and i not in(4,):
            xm,ym=x+math.cos(an)*step/2,y+math.sin(an)*step/2; k.box(xm,ym,zt-.0,step*1.0,.19,.05,OLD,an)
            for sd in(-.085,.085): k.box(xm-math.sin(an)*sd,ym+math.cos(an)*sd,zt+.05,step,.016,.03,OLD,an)
            m=9; r=step/2-.045
            for sd in(-1,1):
                q=[]; 
                for j in range(m): a=math.pi*j/(m-1); q+=[(xm+math.cos(an)*r*math.cos(a)-math.sin(an)*.085*sd,ym+math.sin(an)*r*math.cos(a)+math.cos(an)*.085*sd,zt-.17+.155*math.sin(a)),(xm+math.cos(an)*r*math.cos(a)-math.sin(an)*.085*sd,ym+math.sin(an)*r*math.cos(a)+math.cos(an)*.085*sd,zt+.01)]
                k.add(q,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(m-1)],OLD)
        if i==4: xm,ym=x+math.cos(an)*step*.22,y+math.sin(an)*step*.22; k.box(xm,ym,zt,step*.5,.19,.05,OLD,an)
        if i%2==0 and br==1: k.cyl(x-math.sin(an)*.1,y+math.cos(an)*.1,zt+.05,.012,.01,.09,OLD,6); k.ball(x-math.sin(an)*.1,y+math.cos(an)*.1,zt+.15,.016,.016,.016,LAMP if i<4 else DARK,8,6)
    z=H(x0-.1,y0); k.box(x0-.1,y0+.02,z-.05,.32,.26,zt-z+.05,OLD,an,.92); 
    for a,b in((-.2,.1),(-.02,.1)): k.cyl(x0+a,y0+b,zt,.045,.04,.16,OLD,10); k.cyl(x0+a,y0+b,zt+.16,.06,0,.09,TEAL,10)
    town(k,x0-.18,y0-.16,H,.2,8,.07,[TIMB,CIN],[SNOWR,RED],31,win=WIN,filt=rd); k.done()
    # Solanterre: white terraces, gold dome, harbour
    k=Kit('solanterre'); x,y=w('solanterre'); z=H(x,y)
    for r,h in((.36,.035),(.28,.085),(.20,.14),(.125,.20)): k.cyl(x,y+.03,z-.06,r*1.02,r,h+.06,WHITE,28,False)
    rn=random.Random(4)
    for r,h,n in((.32,.035,19),(.24,.085,14),(.162,.14,9)):
        for i in range(n):
            a=2*math.pi*(i+.3*rn.random())/n; hx,hy=x+r*math.cos(a),y+.03+r*math.sin(a); q=rn.random()
            if q<.22: k.cyl(hx,hy,z+h-.01,.03,.03,.055,WHITE,10); k.ball(hx,hy,z+h+.045,.033,.033,.033,rn.choice([TEAL,GOLD]),12,8,0)
            else: k.house(hx,hy,z+h,.062,rn.choice([WHITE,CREAM]),rn.choice([ORNG,ORNG,RED,TEAL]),a+math.pi/2,rn,WIN,False)
    k.cyl(x,y+.03,z+.19,.075,.07,.10,WHITE,14); k.ball(x,y+.03,z+.29,.08,.08,.085,GOLD,18,10,0); k.beam((x,y+.03,z+.36),(x,y+.03,z+.44),.007,.003,GOLD,5)
    for a in range(4): b=a*1.571+.785; k.cyl(x+.1*math.cos(b),y+.03+.1*math.sin(b),z+.19,.016,.015,.15,WHITE,8); k.cyl(x+.1*math.cos(b),y+.03+.1*math.sin(b),z+.34,.022,0,.05,TEAL,8)
    for i in range(4): k.box(x+.44+.0*i,y-.30+.09*i,-.03,.17,.018,.055,TIMB)
    ship(k,x+.62,y-.26,.17,.3); ship(k,x+.66,y-.02,.14,2.8,None); ship(k,x+1.0,y-.42,.19,.5)
    # the Wick
    wx,wy=w('wick'); z=max(H(wx,wy),0); k.cyl(wx,wy,z-.08,.13,.11,.13,WHITE,14,False); k.cyl(wx,wy,z+.04,.07,.04,.80,WHITE,12)
    for t in(.25,.5,.75): k.cyl(wx,wy,z+.04+.8*t,.075-.03*t+.012,.075-.03*t+.012,.02,GOLD,14)
    k.cyl(wx,wy,z+.84,.07,.075,.025,GOLD,14); 
    for a in range(6): k.cyl(wx+.052*math.cos(a*1.047),wy+.052*math.sin(a*1.047),z+.86,.006,.006,.08,WHITE,5)
    k.cyl(wx,wy,z+.94,.075,0,.10,TEAL,12); k.ball(wx+.02,wy-.02,z+1.22,.035,.035,.045,LAMP,14,10); k.done()
    # Tarriance and its long table
    k=Kit('tarriance'); x,y=w('tarriance'); town(k,x-.03,y+.03,H,.24,15,.074,[PLAST,CREAM],[CIN,RED,ORNG],41,win=WIN,filt=lambda a,b:rd(a,b) and b>y-.09); k.box(x+.05,y-.15,H(x+.05,y-.15)+.012,.34,.028,.008,WHITE,-.1); k.done()
    # Glasswell and the Open Hand
    k=Kit('glasswell'); x,y=w('glasswell'); rn=random.Random(6); pond=mat('pond','3fc3bd','2aa0b0',rough=.1); k.cyl(x+.04,y-.03,H(x,y),.085,.085,.004,pond,24); k.cyl(x+.04,y-.03,H(x,y)-.01,.10,.10,.0125,HEDGE,24)
    pts=[]
    while len(pts)<17:
        a=rn.random()*6.283; r=.13+.17*rn.random(); hx,hy=x+.03+r*math.cos(a),y+.85*r*math.sin(a)
        if any(math.hypot(hx-p,hy-q)<.085 for p,q in pts) or not rd(hx,hy): continue
        pts.append((hx,hy)); z=H(hx,hy); s=.055+.02*rn.random(); k.box(hx,hy,z-.02,s*1.4,s*1.3,s*.8+.02,rn.choice([BONE,CIN,BONE]),rn.uniform(-.3,.3),.9)
        if rn.random()<.55: k.ball(hx,hy,z+s*.78,s*.55,s*.55,s*.5,rn.choice([BONE,TEAL,GOLD]),12,8,0)
        elif rn.random()<.6: k.box(hx+.045,hy-.045,z+s*.75,.07,.06,.005,rn.choice([TEAL,CORAL]),.3)
    k.cyl(x-.12,y+.12,H(x,y),.03,.022,.26,CIN,10); k.ball(x-.12,y+.12,H(x,y)+.28,.034,.034,.045,TEAL,12,8)
    hx,hy=w('hand'); hand(k,hx,hy,H(hx,hy)-.03,.85,.25); hand(k,hx-.62,hy-.55,H(hx-.62,hy-.55)-.2,.55,1.9); k.done()
    # Farmooring
    k=Kit('farmooring'); x,y=w('farmooring'); rn=random.Random(9)
    def hut(hx,hy,s,m):
        z=max(H(hx,hy),0)+.03
        for p,q in((-.4,-.4),(.4,-.4),(.4,.4),(-.4,.4)): k.beam((hx+p*s,hy+q*s,z-.1),(hx+p*s,hy+q*s,z),.006,.006,TIMB,4)
        k.box(hx,hy,z,s*1.1,s*1.1,.008,TIMB); k.box(hx,hy,z,s*.8,s*.8,s*.5,BONE); k.ball(hx,hy,z+s*.45,s*.72,s*.55,s*.62,m,12,8,0)
    for a,b in((-.14,-.10),(0,-.14),(.14,-.09),(.26,.0),(-.25,.0),(-.04,.0),(.1,.06),(-.14,.08),(.34,-.12),(-.34,-.12)): hut(x+a,y+b,.075,rn.choice([CORAL,YEL,TEAL,CORAL]))
    for u,v in((12.95,7.0),(14.75,6.85)): hut(X(u),Y(v),.075,YEL); hut(X(u)+.1,Y(v)-.05,.07,CORAL)
    ship(k,x+.1,y-.45,.16,2.6,CORAL); ship(k,x-.55,y+.1,.15,.6,YEL); k.done()
    # sea traffic
    k=Kit('ships'); 
    for u,v,r,s in((11.7,7.9,.4,.2),(2.6,8.7,.2,.19),(13.6,5.7,2.4,.2),(4.3,.75,.3,.19),(9.0,8.75,2.9,.2),(15.3,4.9,1.9,.18)): ship(k,X(u),Y(v),s,r)
    k.done()
    # the Quiet House
    k=Kit('quiet'); x,y=w('quiet'); z=H(x,y); k.box(x,y,z-.03,.24,.10,.15,GREY); k.gable(x,y,z+.12,.24,.10,.07,SLATE)
    for a in(-.12,.12): k.box(x+a,y-.03,z-.03,.08,.16,.17,GREY); k.gable(x+a,y-.03,z+.14,.16,.08,.07,SLATE,math.pi/2)
    for a in(-.09,-.03,.03,.09): k.box(x+a,y+.02,z+.13,.016,.016,.10,GREY)
    k.box(x,y-.06,z,.03,.01,.06,WIN); k.done()
    # Lamp Temple in the Mantlewood
    k=Kit('lamptemple'); x,y=w('lamptemple'); z=H(x,y); k.cyl(x,y,z-.02,.17,.16,.035,OLD,16,False); k.cyl(x,y,z+.0,.12,.115,.03,OLD,16,False)
    for i in range(9): 
        a=i*.698; h=(.26,.24,.10,.26,.26,.16,.26,.06,.22)[i]; k.cyl(x+.13*math.cos(a),y+.13*math.sin(a),z,.02,.017,h,OLD,8)
    k.arc((x,y+.1,z+.2),0,.13,.016,OLD,0,math.pi,10); k.cyl(x,y,z+.03,.03,.02,.10,OLD,8); k.ball(x,y,z+.165,.032,.032,.04,LAMP); k.done()
    # Drowned works in the fen
    k=Kit('drowned'); x,y=w('drowned'); colossus(k,x+.12,y+.12,-.22,.75,math.radians(240),'stand'); k.box(x-.12,y-.02,-.03,.18,.13,.14,OLD,.3,.8); k.arc((x-.02,y-.15,-.02),.3,.12,.022,RUST,0,math.pi,12); k.arc((x-.02,y-.08,-.02),.3,.12,.022,RUST,0,math.pi*.7,10); k.done()
    # Amberwold: two stopped lines of machines, spikes of amber
    k=Kit('amberwold'); x,y=w('amberwold'); rn=random.Random(2)
    for i in range(6): 
        a=x-.42+rn.uniform(-.04,.04); b=y+.32-.13*i; colossus(k,a,b,H(a,b)-.03,.30+.08*rn.random(),rn.uniform(-.15,.15),rn.choice(['step','stand']),AMBD); a=x+.36+rn.uniform(-.04,.04); colossus(k,a,b-.03,H(a,b)-.03,.30+.08*rn.random(),math.pi+rn.uniform(-.15,.15),rn.choice(['step','stand']),AMBD)
    for i in range(110):
        a=rn.random()*6.283; r=math.sqrt(rn.random()); hx,hy=x+.95*r*math.cos(a),y+.6*r*math.sin(a); 
        if abs(hx-x)<.55 and abs(hy-y)<.40 and rn.random()<.75: continue
        s=.05+.12*rn.random()**2; dx,dy=rn.uniform(-.3,.3),rn.uniform(-.2,.2); z=H(hx,hy); k.beam((hx,hy,z-.03),(hx+dx*s,hy+dy*s,z+s*.75),s*.17,s*.15,AMB,6,1,False); k.beam((hx+dx*s,hy+dy*s,z+s*.75),(hx+dx*s*1.4,hy+dy*s*1.4,z+s*1.1),s*.15,.001,AMB,6,1,False)
    k.done()
    # Mount Cindral, the First Forge
    k=Kit('forge'); x,y=w('forge'); k.cyl(x,y,.47,.066,.066,.005,LAVA,20)
    fx,fy=x-.33,y-.36; z=H(fx,fy); k.box(fx,fy,z-.06,.22,.16,.20,BASALT,.3,.8); k.box(fx-.01,fy-.075,z,.05,.02,.09,LAVA,.3)
    for a,b,h in((-.11,.05,.34),(.10,.08,.42),(.0,.09,.28)): k.cyl(fx+a,fy+b,z-.05,.03,.022,h,BASALT,8); k.cyl(fx+a,fy+b,z-.05+h,.028,.028,.02,LAVA,8)
    k.done()
    # uncharted isle
    k=Kit('blank'); x,y=w('blank'); 
    for i in range(7): a=i*.898; hx,hy=x+.13*math.cos(a),y+.11*math.sin(a); k.box(hx,hy,H(hx,hy)-.02,.035,.022,.12+.03*(i%3),OLD,a+1.57,.8)
    k.done()
    # relics that lie about the world
    k=Kit('relics')
    for u,v,s,p,f in((5.0,5.35,.42,'kneel',200),(8.75,4.0,.45,'kneel',300),(11.0,5.55,.42,'kneel',160),(7.5,8.05,.55,'stand',230),(2.75,6.2,.42,'kneel',280),(10.5,2.45,.5,'kneel',250)):
        x,y=X(u),Y(v); colossus(k,x,y,H(x,y)-(.12 if p=='kneel' else .38)*s*1.0,s,math.radians(f),p,head=(u!=5.0))
    k.done()
    # windmills
    k=Kit('mills')
    for u,v in((3.3,5.3),(6.45,4.95),(8.1,5.05),(9.15,4.1),(6.75,3.95),(10.55,4.7),(11.95,3.55)):
        x,y=X(u),Y(v); z=H(x,y)
        if z<.02: continue
        k.cyl(x,y,z-.02,.034,.024,.12,WHITE,10); k.cyl(x,y,z+.10,.030,0,.045,RED,10)
        for a in range(4): b=a*1.571+u; k.beam((x,y-.032,z+.105),(x+.075*math.cos(b),y-.036,z+.105+.075*math.sin(b)),.005,.014,SAIL,4,.2)
    k.done()
def wave():
    """the Standing Wave: a tidal wave stopped at its peak"""
    prof=np.array([(.95,-.02),(.62,.10),(.38,.30),(.20,.58),(.06,.86),(-.10,1.02),(-.28,1.04),(-.43,.95),(-.50,.80),(-.42,.82),(-.30,.84),(-.17,.74),(-.08,.55),(-.06,.33),(-.13,.13),(-.30,-.02)]); from scipy.interpolate import CubicSpline
    t=np.arange(len(prof)); tt=np.linspace(0,len(prof)-1,70); pr=np.c_[CubicSpline(t,prof[:,0])(tt),CubicSpline(t,prof[:,1])(tt)]; S=np.linspace(-1,1,150); x0,y0=X(P['wave'][0]),Y(P['wave'][1]); fa=math.radians(208); c,s=math.cos(fa),math.sin(fa); rn=np.random.default_rng(1); vs=[];cs=[]
    from scipy.ndimage import gaussian_filter1d as g1; lip=g1(rn.normal(size=150),1.6)*.10+g1(rn.normal(size=150),6)*.2; rib=g1(rn.normal(size=150),1.2)
    for i,q in enumerate(S):
        A=(1-abs(q)**2.3)**.8*(.93+.07*math.sin(q*5)); 
        for j,(a,b) in enumerate(pr):
            u=j/69; L=math.exp(-((u-.53)/.10)**2)*lip[i]*A; f=-(a*(.45+.5*A))+L*1.0+ .22*q*q; z=max(b*A*.98-L*.35,-.03)+.006*rib[i]*math.sin(u*3.14); l=q*1.0
            vs.append((x0+f*c-l*s,y0+f*s+l*c,z)); fo=np.clip(1-abs(u-.50)/.13+.55*rib[i],0,1)*A+.35*max(0,rib[i])*np.exp(-((u-.75)/.2)**2)+.3*max(0,-rib[i])*np.exp(-((u-.3)/.15)**2)+(1-A)*.5; base=np.array(lin('14607f')[:3])*(1-min(1,max(z,0)*1.1))+np.array(lin('46c6bd')[:3])*min(1,max(z,0)*1.1); fo=np.clip(fo,0,1); cs.append(tuple(base*(1-fo)+np.array([.95,1,.98])*fo)+(1,))
    n=70; f=[(i*n+j,i*n+n+j,i*n+n+j+1,i*n+j+1) for i in range(149) for j in range(n-1)]; me=bpy.data.meshes.new('wave'); me.from_pydata(vs,[],f); at=me.color_attributes.new('c','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.array(cs,dtype=np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('wave',me); bpy.context.scene.collection.objects.link(o)
    m=bpy.data.materials.new('wave'); m.use_nodes=True; N=m.node_tree.nodes; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.3; v=N.new('ShaderNodeVertexColor'); v.layer_name='c'; m.node_tree.links.new(v.outputs[0],b.inputs['Base Color']); m.node_tree.links.new(v.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.12; me.materials.append(m)
    k=Kit('foam'); 
    for i in range(170):
        q=rn.uniform(-.95,.95); ii=int((q+1)/2*149); A=(1-abs(q)**2.3)**.8; j=rn.integers(33,40); p=np.array(vs[ii*70+j]); r=.018+.035*rn.random()*A; k.ball(p[0]+rn.normal()*.02,p[1]+rn.normal()*.02,p[2]+rn.normal()*.015,r,r,r*.85,FOAM,8,6)
    for i in range(140): q=rn.uniform(-1.05,1.05); r=.02+.03*rn.random(); f=.32+rn.normal()*.05-.1*q*q*-1; k.ball(x0+f*c-q*s,y0+f*s+q*c,0,r*1.3,r*1.3,r*.6,FOAM,8,6)
    k.done(); return
