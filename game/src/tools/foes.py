"""Enemy bodies. Every function draws facing +z turned to screen right; p = pose name."""
from spr import *
S_=math.sin
BRASS=(1.2,.9,.42); ENAM=(1.35,1.32,1.2); BRONZE=(.5,.72,.6); DK=(.3,.3,.36); GLOW=(1.5,1.35,.7)
def ph(p): return {'idle0':0,'idle1':.5,'atk0':-1,'atk1':1,'hurt':-.6}[p]
def crab(c,p,C=(1.1,.42,.32)):
    a=p; b=.02*(a=='idle1'); y=.2-b+(.05 if a=='atk1' else 0)
    c.grp=1
    for s in(-1,1):
        for k in range(3):
            z=(k-1)*.1; A=V(s*.12,y,z*.8); K=V(s*(.27),y+.1-b,z*1.7); F=V(s*(.34),0,z*2.4+(.02 if p=='idle1' else 0)*(k-1)); c.grp=2+k; c.limb(A,K,.026,.022,C); c.limb(K,F,.022,.007,C)
    c.grp=6; c.ell((0,y+.03,0),(.24,.125,.19),C); c.ell((0,y+.07,-.02),(.17,.1,.13),[x*1.12 for x in C])
    for s in(-1,1):
        c.grp=7; e=V(s*.07,y+.24,.13); c.limb((s*.06,y+.1,.1),e,.013,.013,C); c.ell(e,.035,(1.55,1.5,1.35)); c.ell(e+V(0,.0,.028),.017,(.1,.1,.15))
        c.grp=8+(s>0); up={'atk0':.32,'atk1':.02,'hurt':.2}.get(p,.12); z={'atk0':.14,'atk1':.42,'hurt':.12}.get(p,.26); H=V(s*.2,y+up,z); c.limb((s*.16,y+.02,.1),(s*.26,y+up*.5,z*.6),.03,.026,C); c.limb((s*.26,y+up*.5,z*.6),H,.026,.03,C); c.ell(H+V(0,.03,.04),(.055,.085,.07),[x*1.1 for x in C]); c.limb(H+V(0,.08,.05),H+V(0,.12,.13),.03,.008,C); c.limb(H+V(0,.02,.06),H+V(0,.04,.13),.025,.008,C)
def quadruped(c,p,C=(.6,.55,.55),horn=None,mane=None,big=1,spike=0):
    a={'idle0':0,'idle1':.02,'atk0':-.06,'atk1':.12,'hurt':-.05}[p]; y=.34*big; ln=.2 if p=='atk1' else (-.12 if p=='atk0' else 0)
    for i,(s,z) in enumerate(((-1,.17),(1,.17),(-1,-.17),(1,-.17))):
        c.grp=1+i; f=V(s*.07,0,z*1.1+(ln*.7 if z>0 else -ln*.4)); A=V(s*.06,y,z+a*.3); K=(A+f)/2+V(0,0,.05 if z>0 else -.06); c.limb(A,K,.055,.04,C); c.limb(K,f+V(0,.03,0),.036,.026,C); c.ell(f+V(0,.02,.015),.034,[x*.6 for x in C])
    c.grp=5; B0=V(0,y+.03-a*.3,-.2+a*.4); B1=V(0,y+.06+a*.5,.2+a); c.limb(B0,B1,.1*big,.135*big,C)
    if spike: [c.limb(B0*(1-t)+B1*t+V(0,.08,0),B0*(1-t)+B1*t+V(0,.2,-.04),.035,.005,[x*1.3 for x in C]) for t in(0,.25,.5,.75,1)]
    if mane: c.ell(B1+V(0,.07,0),.15,mane); c.ell(B1+V(0,-.02,.03),.13,mane)
    c.grp=6; h=B1+V(0,.15+(-.12 if p=='atk1' else .06 if p=='atk0' else 0),.17); c.limb(B1,h,.09,.07,mane or C); c.grp=7; c.ell(h,(.075,.075,.09),C); c.limb(h,h+V(0,-.035,.14),.055,.036,C); c.ell(h+V(0,-.03,.165),.02,(.15,.1,.12))
    if p in('atk1','atk0'): c.limb(h+V(0,-.07,.03),h+V(0,-.1,.12),.03,.02,(.7,.2,.22))
    for s in(-1,1):
        c.ell(h+V(s*.052,.03,.06),.016,(1.5,1.2,.4)); 
        if horn: c.limb(h+V(s*.04,.06,0),h+V(s*.1,.16,-.04),.026,.02,horn); c.limb(h+V(s*.1,.16,-.04),h+V(s*.11,.14,.07),.02,.006,horn)
        else: c.limb(h+V(s*.05,.05,-.01),h+V(s*.06,.14,-.02),.025,.006,C)
    c.grp=8; c.limb(B0+V(0,.03,-.07),B0+V(0,.1+a,-.26),.03,.012,mane or C)
def bird(c,p,C=(.95,.95,1.05),wing=(.6,.65,.8),beak=(1.3,.85,.3)):
    y=.52+(.03 if p=='idle1' else 0)+(-.14 if p=='atk1' else .1 if p=='atk0' else 0); f={'idle0':.24,'idle1':-.12,'atk0':.32,'atk1':.05,'hurt':.2}[p]; ln=.14 if p=='atk1' else 0
    c.grp=1; c.limb((0,y,-.1),(0,y+.03,.1+ln),.08,.1,C); c.grp=2; h=V(0,y+.12-ln*.7,.2+ln); c.limb((0,y+.03,.1+ln),h,.07,.06,C); c.ell(h,.068,C); c.limb(h+V(0,-.01,.05),h+V(0,-.05,.18),.028,.005,beak)
    for s in(-1,1):
        c.grp=3+(s>0); c.ell(h+V(s*.045,.02,.035),.016,(.1,.1,.15))
        A=V(s*.07,y+.05,.02); M=V(s*.26,y+.05+f*.7,-.02); E=V(s*.48,y+.02+f*.9,-.16)
        for i in range(6): t=i/5; q=A*(1-t)+M*t if 0 else A*(1-t)+E*t+V(0,f*.35*math.sin(t*3.14),0); c.limb(q,q+V(0,-.02,-.15+.03*t),.032,.014,wing)
        c.limb(A,M,.035,.028,wing); c.limb(M,E,.028,.012,wing)
    c.grp=5; c.limb((0,y,-.12),(0,y-.02,-.32),.04,.055,wing,flat=.4)
def moth(c,p,C=BRASS,W=ENAM):
    y=.55+(.03 if p=='idle1' else 0)+(-.1 if p=='atk1' else 0); f={'idle0':.2,'idle1':-.1,'atk0':.3,'atk1':-.05,'hurt':.1}[p]
    c.grp=1; c.limb((0,y-.12,-.14),(0,y,.05),.04,.075,C); c.ell((0,y+.04,.13),.065,C)
    for s in(-1,1):
        c.ell((s*.045,y+.06,.17),.03,GLOW,flatshade=4); c.limb((s*.03,y+.1,.14),(s*.12,y+.26,.22),.01,.006,C); c.ell((s*.12,y+.26,.22),.016,GLOW)
        c.grp=2+(s>0); a=V(s*.05,y+.04,.02); c.quad([a,V(s*.4,y+.12+f,.14),V(s*.46,y+f*.9,-.06),V(s*.2,y-.03,-.12)],W); c.quad([a,V(s*.2,y-.02,-.1),V(s*.3,y-.12+f*.4,-.3),V(s*.1,y-.12,-.22)],[x*.85 for x in W]); c.limb(a,V(s*.4,y+.12+f,.14),.014,.01,C); c.limb(a,V(s*.46,y+f*.9,-.06),.012,.008,C); c.ell((s*.32,y+.05+f*.8,.03),.03,(.8,.45,.25))
def sentry(c,p,B=BRASS,E=ENAM,club=1,scale=1):
    q=lambda *a:V(*a)*scale; r=lambda x:x*scale; ln={'atk1':.12,'atk0':-.08,'hurt':-.1}.get(p,0); y=.02*(p=='idle1')
    for s in(-1,1):
        c.grp=1+(s>0); hz=s*-.1; c.limb(q(s*.12,.4-y,0),q(s*.16,.22,hz+.05),r(.055),r(.05),B); c.limb(q(s*.16,.22,hz+.05),q(s*.15,.06,hz),r(.045),r(.065),B); c.box(q(s*.15,.03,hz+.03),(r(.14),r(.06),r(.2)),E)
    c.grp=3; c.limb(q(0,.38-y,0),q(0,.62-y,ln*.6),r(.13),r(.21),B); c.limb(q(0,.62-y,ln*.6),q(0,.74-y,ln),r(.21),r(.12),E); c.ell(q(0,.56,.17+ln*.6),r(.055),GLOW,flatshade=4)
    c.grp=4; h=q(0,.86-y,.04+ln*1.2); c.ell(h,r(.1),E); c.ell(h+q(0,.0,.075),r(.05),GLOW,flatshade=4); c.limb(h+q(0,.09,0),h+q(0,.16,0),r(.02),r(.01),B)
    ar={'idle0':((.32,.4,.16),(-.32,.42,.12)),'idle1':((.32,.39,.16),(-.32,.4,.12)),'atk0':((.26,1.0,-.12),(-.3,.5,.2)),'atk1':((.2,.4,.42),(-.32,.5,-.1)),'hurt':((.36,.6,-.05),(-.36,.6,-.05))}[p]
    for s,H in((1,ar[0]),(-1,ar[1])):
        c.grp=5+(s>0); S=q(s*.24,.66-y,ln); H=q(*H); e=ik(S,H,r(.2),r(.2),V(s,-.3,-.6)); c.ell(S,r(.085),E); c.limb(S,e,r(.05),r(.045),B); c.limb(e,H,r(.045),r(.055),B); c.ell(H,r(.055),B)
        if s>0 and club:
            c.grp=8; d={'atk0':V(0,.6,-.8),'atk1':V(0,-.35,.94),'hurt':V(0,.9,.2)}.get(p,V(0,.55,.83)); c.limb(H-d*r(.06),H+d*r(.22),r(.024),r(.03),WOOD); c.limb(H+d*r(.22),H+d*r(.42),r(.07),r(.085),B); c.limb(H+d*r(.3),H+d*r(.33),r(.095),r(.095),E)
def walker(c,p):
    y=.42-.02*(p=='idle1'); ln={'atk0':-.05,'atk1':.12}.get(p,0)
    for i in range(3):
        a=[.5,2.6,4.6][i]; c.grp=1+i; K=V(S_(a)*.2,y+.12,math.cos(a)*.22); F=V(S_(a)*.27,0,math.cos(a)*.32); c.limb((S_(a)*.1,y,math.cos(a)*.1),K,.03,.03,BRASS); c.limb(K,F,.026,.016,BRASS); c.ell(F+V(0,.015,0),.03,ENAM)
    c.grp=5; c.ell((0,y+.06,ln),(.17,.13,.17),ENAM); c.limb((0,y+.02,ln),(0,y+.06,ln),.18,.18,BRASS); c.ell((0,y+.07,.15+ln),.05,GLOW,flatshade=4); c.limb((0,y+.02,.12+ln),(0,y-.02,.34+ln*1.6),.035,.028,BRASS); c.limb((0,y+.17,ln),(0,y+.3,ln),.02,.012,BRASS); c.ell((0,y+.31,ln),.026,(1.4,.5,.3))
def bell(c,p,C=BRONZE):
    y=.34+(.02 if p=='idle1' else 0); tl={'atk0':-.35,'atk1':.4,'hurt':-.2}.get(p,0); u=nrm(V(0,1,tl)); f=np.cross(V(1,0,0),u); o=V(0,y,0)
    c.grp=1
    for i in range(20): t=i/19; r=.24-.1*t+.05*(1-t)**5; c.ell(o+u*(t*.36),(r,.03,r),C)
    c.ell(o+u*.38,.1,C); c.limb(o+u*.44,o+u*.53,.03,.03,GOLD); c.grp=2; c.limb(o+u*.02,o+u*.05,.292,.285,GOLD) if 0 else None
    for i in range(16): a=i*.3927; c.ell(o+u*.03+V(1,0,0)*S_(a)*.275+f*math.cos(a)*.275,.026,GOLD)
    c.grp=3; [c.ell(o+u*.22+f*.185+V(s*.07,0,0),.03,GLOW,flatshade=4) for s in(-1,1)]; c.limb(o,o-u*.12+V(0,0,-tl*.2),.02,.02,DK); c.ell(o-u*.14+V(0,0,-tl*.25),.06,GOLD)
    for s in(-1,1): c.grp=4+(s>0); F=V(s*.14,0,.03*(p=='atk1')); c.limb((s*.12,y-.03,0),F+V(0,.03,0),.03,.026,C); c.ell(F+V(0,.02,.03),.045,GOLD)
def fish(c,p,C=(.45,.75,.95),big=1,B=(1.35,1.35,1.3)):
    y=.45*big+(.03 if p=='idle1' else 0)+(.12 if p=='atk1' else 0); k=.12 if p=='idle1' else -.1; o=lambda x,a,z:V(x*big,y+a*big,z*big); C2=[x*.8 for x in C]
    c.grp=1; c.limb(o(0,0,-.2),o(0,0,.14),.1*big,.17*big,C,flat=1); c.limb(o(0,0,.14),o(0,-.02,.28),.17*big,.1*big,C); c.ell(o(0,-.06,.1),(.13*big,.12*big,.22*big),B)
    c.grp=2; c.limb(o(0,0,-.22),o(k*.5,0,-.36),.08*big,.03*big,C); c.quad([o(k*.5,0,-.34),o(k,.2,-.52),o(k,.05,-.44),o(k,-.18,-.5)],C2)
    c.quad([o(0,.14,.1),o(0,.32,-.06),o(0,.24,-.14),o(0,.1,-.14)],C2); 
    if p in('atk0','atk1'): c.grp=3; c.ell(o(0,-.05,.3),(.075*big,.07*big,.06*big),(.6,.15,.2)); [c.limb(o(s*.03,.02,.35),o(s*.03,-.03,.36),.014*big,.004*big,(1.5,1.5,1.4)) for s in(-1.5,-.5,.5,1.5)]
    for s in(-1,1): c.grp=4+(s>0); c.ell(o(s*.12,.05,.2),.034*big,(1.5,1.45,1.2)); c.ell(o(s*.14,.05,.215),.018*big,(.1,.1,.15)); c.quad([o(s*.12,-.05,.06),o(s*.32,-.14+k*.5,-.04),o(s*.26,-.16,-.12),o(s*.12,-.08,-.06)],C2)
def jelly(c,p,C=(.8,.7,1.2)):
    y=.5+(.04 if p=='idle1' else 0)+(-.1 if p=='atk1' else 0); sq={'atk0':.8,'atk1':1.2}.get(p,1); c.grp=1; c.ell((0,y,0),(.2*sq,.17/sq,.2*sq),C); c.ell((0,y-.03,0),(.215*sq,.06,.215*sq),[x*1.2 for x in C]); [c.ell((s*.07,y+.02,.17),.024,(.1,.1,.2)) for s in(-1,1)]
    for i in range(7): a=i*.9; c.grp=2+i; x,z=S_(a)*.13,math.cos(a)*.13; w=.04*(1 if p=='idle1' else -1); c.limb((x,y-.05,z),(x*1.2+w,y-.22,z*1.2+(.2 if p=='atk1' else 0)),.022,.016,C); c.limb((x*1.2+w,y-.22,z*1.2+(.2 if p=='atk1' else 0)),(x*1.1-w,y-.4,z*1.1+(.3 if p=='atk1' else 0)),.016,.007,C)
def scarecrow(c,p,C=(1.1,.85,.4)):   # a Skip of straw and lost clothes: field spirit
    t={'atk0':-.3,'atk1':.45,'hurt':-.35}.get(p,.05*(p=='idle1')); u=nrm(V(0,1,t)); c.grp=1; c.limb((0,0,0),u*.75,.022,.022,WOOD); c.grp=2; c.limb(u*.3,u*.66,.13,.1,(.5,.42,.35)); 
    for i in range(9): a=i*.7; c.limb(u*.3+V(S_(a)*.1,0,math.cos(a)*.1),u*.18+V(S_(a)*.16,0,math.cos(a)*.16),.03,.008,C)
    for s in(-1,1): c.grp=3+(s>0); e=u*.6+V(s*.36,.05+(.2 if p=='atk0' else 0),.2 if p=='atk1' else 0); c.limb(u*.6,e,.05,.04,(.5,.42,.35)); [c.limb(e,e+V(s*.1,.04*k,.06*k+(.1 if p=='atk1' else 0)),.02,.005,C) for k in(-1,0,1)]
    c.grp=6; h=u*.82; c.ell(h,.105,(1.15,1.0,.75)); c.ell(h+V(0,.07,0),(.2,.02,.2),(.45,.3,.22)); c.limb(h+V(0,.07,0),h+V(0,.2,-.03),.09,.05,(.45,.3,.22)); [c.ell(h+V(s*.04,.0,.09),.018,(.1,.08,.1)) for s in(-1,1)]
def pad(c,p,C=(1.3,1.2,1.15),R=(.9,.45,.5)):  # quilted orderly machine
    y=.02*(p=='idle1'); ln={'atk1':.14,'atk0':-.08,'hurt':-.1}.get(p,0); c.grp=1; c.ell((0,.09,0),(.2,.09,.17),R); c.grp=2
    for i in range(5): c.ell((0,.2+i*.09-y,ln*i/5),(.21-.012*abs(i-1.5),.075,.18-.01*abs(i-1.5)),C)
    c.grp=3; c.ell((0,.72-y,ln*1.2),(.13,.12,.12),C); c.limb((-.08,.78-y,ln*1.2),(.08,.78-y,ln*1.2),.09,.09,R); c.ell((0,.72-y,.1+ln*1.2),.036,(.4,1.0,1.1),flatshade=4)
    for s in(-1,1): c.grp=4+(s>0); H={'atk0':V(s*.32,.8,-.05),'atk1':V(s*.14,.45,.42),'hurt':V(s*.36,.6,0)}.get(p,V(s*.3,.3,.14)); c.limb((s*.2,.58,ln),(s*.33,.45 if p!='atk0' else .7,.03+ln),.055,.055,C); c.limb((s*.33,.45 if p!='atk0' else .7,.03+ln),H,.055,.06,C); c.ell(H,.085,R)
# ---- bosses
def toast(c,p):   # Grand Toastmaster: a clockwork host, tall hat, three arms, glass
    ln={'atk1':.12,'atk0':-.08,'hurt':-.1}.get(p,0); y=.015*(p=='idle1'); P_=(.6,.25,.4)
    c.grp=1; c.ell((0,.07,0),(.26,.07,.22),BRASS); c.limb((0,.08,0),(0,.4,0),.05,.05,BRASS); [c.box((s*.13,.12,.14),(.04,.13,.04),BRASS) for s in(-1,1)]
    c.grp=2; c.limb((0,.4-y,0),(0,.62-y,ln),.17,.23,P_); c.limb((0,.62-y,ln),(0,.86-y,ln),.23,.17,P_); c.ell((0,.62,.13+ln),(.12,.2,.12),(1.45,1.4,1.3)); [c.ell((0,.52+.1*i,.25+ln*.9),.02,GOLD) for i in range(3)]; c.limb((-.08,.88,.14+ln),(.08,.88,.14+ln),.035,.035,(1.3,.3,.3))
    c.grp=3; h=V(0,1.03-y,.04+ln*1.2); c.ell(h,.14,ENAM); c.limb(h+V(0,-.05,.1),h+V(0,-.05,.12),.07,.05,(.35,.12,.18)); [c.ell(h+V(s*.055,.03,.12),.028,GLOW,flatshade=4) for s in(-1,1)]; [c.limb(h+V(0,-.0,.14),h+V(s*.13,.04,.11),.018,.008,(.4,.25,.2)) for s in(-1,1)]
    c.grp=4; c.ell(h+V(0,.12,0),(.21,.025,.2),DK); c.limb(h+V(0,.13,0),h+V(0,.36,-.02),.125,.14,DK); c.limb(h+V(0,.15,0),h+V(0,.18,0),.133,.133,(1.3,.3,.3))
    A={'atk0':((.3,1.35,-.05),(-.35,.9,.1),(.36,.5,.1)),'atk1':((.16,.75,.5),(-.3,.6,.4),(.36,.5,.1)),'hurt':((.45,.9,0),(-.45,.9,0),(.4,.4,0))}.get(p,((.4,.95-y,.22),(-.42,.62-y,.2),(.38,.45,.08)))
    for i,(s,H) in enumerate(((1,A[0]),(-1,A[1]),(1,A[2]))): S=V(s*.22,.76-.12*(i==2),ln); H=V(*H); e=ik(S,H,.24,.24,V(s,-.5,-.4)); c.grp=5+i; c.limb(S,e,.045,.04,P_); c.limb(e,H,.036,.036,BRASS); c.ell(H,.045,(1.5,1.5,1.45))
    H=V(*A[0]); c.grp=9; c.limb(H,H+V(0,.12,.02),.012,.012,(1.2,1.4,1.5)); c.limb(H+V(0,.12,.02),H+V(0,.24,.03),.02,.06,(1.2,1.45,1.55)); c.ell(H+V(0,.22,.03),(.05,.015,.05),(1.5,.6,.5))
    H=V(*A[1]); c.grp=10; c.ell(H+V(0,.05,0),(.19,.015,.17),STEEL); c.ell(H+V(0,.09,0),(.11,.08,.11),STEEL)
def hush(c,p):    # Matron Hush: big soft machine with an apron and too many arms
    C=(1.4,1.32,1.28); R=(.62,.35,.45); ln={'atk1':.13,'atk0':-.08,'hurt':-.08}.get(p,0); y=.02*(p=='idle1'); c.grp=1
    for i in range(8): t=i/7; r=.4-.17*t; c.ell((0,.09+t*.56-y*t,ln*t),(r,.1,r*.85),R)
    c.grp=2; c.limb((0,.55,.12+ln*.8),(0,.1,.32),.17,.2,C,flat=.5); c.grp=3; c.limb((0,.66-y,ln),(0,.9-y,ln),.25,.24,C); [c.ell((x*.1,.72+z*.1,.22+ln),.018,R) for x in(-1,0,1) for z in(0,1)]
    c.grp=4; h=V(0,1.14-y,.05+ln*1.2); c.ell(h,(.2,.18,.18),C); c.ell(h+V(0,.1,-.03),(.235,.13,.21),(1.5,1.5,1.5)); c.limb(h+V(-.12,.13,.13),h+V(.12,.13,.13),.05,.05,(1.5,1.5,1.5)); [c.ell(h+V(s*.08,-.0,.16),.034,(.3,.9,1.0),flatshade=4) for s in(-1,1)]; c.limb(h+V(-.05,-.09,.15),h+V(.05,-.09,.15),.014,.014,R)
    for i,(s,b) in enumerate(((1,0),(-1,0),(1,1),(-1,1))):
        c.grp=5+i; H={'atk0':V(s*.5,1.25-.35*b,-.02),'atk1':V(s*(.2+.1*b),.7-.2*b,.55),'hurt':V(s*.6,.9-.3*b,0)}.get(p,V(s*(.5-.06*b),.62-.28*b+y,.24)); S=V(s*.25,.84-.12*b,ln); e=ik(S,H,.28,.28,V(s,-.2,-.5)); c.limb(S,e,.075,.07,C); c.limb(e,H,.065,.07,C); c.ell(H,.1,R)
def halfstride(c,p):   # walking war machine, with the general on its shoulder
    ln={'atk1':.1,'atk0':-.06,'hurt':-.05}.get(p,0); y=.02*(p=='idle1'); G=(.55,.6,.45)
    for s in(-1,1):
        c.grp=1+(s>0); z=s*.16+(0 if p!='atk1' else s*.05); c.limb((s*.2,.75-y,0),(s*.27,.46,z+.12),.11,.09,BRASS); c.limb((s*.27,.46,z+.12),(s*.25,.14,z-.02),.08,.11,G); c.box((s*.25,.06,z+.05),(.26,.12,.38),BRASS); [c.box((s*.25+k*.08,.05,z+.26),(.06,.1,.08),ENAM) for k in(-1,0,1)]
    c.grp=3; c.box((0,.92-y,ln*.5),(.62,.36,.44),G,(V(1,0,0),nrm(V(0,1,ln)),nrm(V(0,-ln,1)))); c.box((0,1.12-y,ln),(.5,.12,.38),BRASS); c.box((0,.92,.24+ln*.5),(.36,.16,.06),BRASS); [c.ell((x*.1,.92,.27+ln*.5),.035,GLOW,flatshade=4) for x in(-1,0,1)]
    c.grp=4; [c.limb((s*.2,1.16,-.16),(s*.2,1.4,-.2),.05,.045,BRASS) for s in(-1,1)]
    A={'atk0':((.46,1.25,-.1),(-.46,.9,.2)),'atk1':((.4,.6,.62),(-.46,.85,-.1)),'hurt':((.5,.9,0),(-.5,.9,0))}.get(p,((.48,.58-y,.24),(-.48,.62-y,.2)))
    for s,H in((1,A[0]),(-1,A[1])): c.grp=5+(s>0); S=V(s*.38,1.0-y,ln); H=V(*H); e=ik(S,H,.3,.3,V(s,.1,-.6)); c.ell(S,.12,BRASS); c.limb(S,e,.075,.07,G); c.limb(e,H,.07,.09,BRASS); c.box(H,(.17,.2,.2),ENAM)
    # general
    c.grp=9; o=V(-.12,1.18-y,ln); g=(.38,.48,.38); c.limb(o,o+V(0,.2,0),.07,.075,g); c.ell(o+V(0,.29,.01),.065,(1.35,.95,.78)); c.ell(o+V(0,.335,0),(.07,.035,.07),(.3,.36,.3)); c.ell(o+V(0,.32,.05),(.05,.01,.045),(.2,.25,.2)); c.limb(o+V(.07,.17,0),o+V(.12,.2 if p!='atk0' else .4,.14),.026,.024,g); c.limb(o+V(-.07,.17,0),o+V(-.12,.05,.05),.026,.024,g)
def brine(c,p): fish(c,p,(.35,.55,.7),2.1,(1.1,1.2,1.2)); c.grp=20; y=.45*2.1; [c.limb((s*.16,y-.12,.6),(s*.22,y-.36,.74+(.1 if p=='idle1' else 0)),.018,.006,(1.2,1.3,1.3)) for s in(-1,-.5,.5,1)]; [c.ell((x,y+.22+z*.1,.1*z),.05,(1.1,1.1,1.0)) for x,z in((.2,1),(-.2,-1),(.24,-2),(-.22,2))]
BODY=dict(crab=crab,quad=quadruped,bird=bird,moth=moth,sentry=sentry,walker=walker,bell=bell,fish=fish,jelly=jelly,scare=scarecrow,pad=pad,toast=toast,hush=hush,half=halfstride,brine=brine)
# id: body, kwargs, scale, size
F={
'crab':('crab',{},72),'crabb':('crab',{'C':(.45,.65,.85)},84),'dog':('quad',{'C':(.62,.5,.42),'spike':1},76),'goat':('quad',{'C':(1.2,1.15,1.05),'horn':(.6,.5,.4)},74),
'wolf':('quad',{'C':(.5,.52,.62),'mane':(.8,.82,.9)},84),'boar':('quad',{'C':(.45,.32,.28),'mane':(.3,.22,.22),'horn':(1.4,1.35,1.2)},88),'elk':('quad',{'C':(.75,.55,.38),'mane':(1.1,1.0,.85),'horn':(.95,.8,.55),'big':1.3},84),
'gull':('bird',{},76),'crow':('bird',{'C':(.28,.26,.34),'wing':(.2,.2,.3)},72),'moth':('moth',{},80),'mothb':('moth',{'W':(.75,.95,1.3)},84),
'sentry':('sentry',{},84),'sentryb':('sentry',{'B':(.75,.45,.35),'E':(.7,.72,.8)},92),'furn':('sentry',{'B':(.5,.3,.26),'E':(1.2,.5,.25)},92),'walker':('walker',{},84),
'bell':('bell',{},78),'bellb':('bell',{'C':(.75,.5,.35)},92),'pike':('fish',{},76),'eel':('fish',{'C':(.5,.8,.55)},84),'jelly':('jelly',{},84),'jellyb':('jelly',{'C':(1.2,.6,.75)},92),
'straw':('scare',{},82),'strawb':('scare',{'C':(.8,.8,.95)},90),'pad':('pad',{},84),'padb':('pad',{'R':(.4,.5,.8)},92),
'toast':('toast',{},92),'hush':('hush',{},92),'half':('half',{},94),'brine':('brine',{},72)}
SZ={'toast':(184,196),'hush':(184,172),'half':(190,190),'brine':(190,160),'elk':(148,130),'sentry':(160,146),'sentryb':(168,154),'furn':(168,154)}
# people as foes: look, weapon kind (bat pose set), scale
HF={
'kar':('grd','spear',64),'kare':('grd','hammer',68),'sola':('sol','spear',64),'solb':('sol','bow',64),'late':('lam','spear',64),'lateb':('lam','axe',66),'brask':('bra','spear',76),'torb':('tor','bow',72),'lull':('lul','sword',72),'steer':('gil','axe',74),'dreyf':('dre','sword',66),'thief':('mer','dagger',62),'bellm':('sch','staff',64)}
PO=['idle0','idle1','atk0','atk1','hurt']
def drawfoe(k,p,yaw=1.0):
    b,kw,sc=F[k]; w,h=SZ.get(k,(112,104)); c=Canvas(w,h+8,w/2,h-8,sc,yaw,.14); BODY[b](c,p,**kw); return c.out()
if __name__=='__main__':
    R=[]; row=[]
    for k in F:
        if k in SZ: continue
        row+=[drawfoe(k,'idle0'),drawfoe(k,'atk1')]
        if len(row)>=12: R.append(row); row=[]
    if row: R.append(row)
    S=sheet(R); S.resize((S.width,S.height),0).save('scratch/s.png')
    R=[[drawfoe(k,p) for p in PO] for k in('toast','hush','half','brine')]; S=sheet(R); S.save('scratch/s2.png')
