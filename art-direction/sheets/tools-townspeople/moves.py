"""Townspeople poses, in body space, so one pose fits every body. Hands: (forward, up, outward) from the shoulder in arm lengths. Feet: (forward, lift, outward) in hip heights."""
from props import *
def P_(*a,**k):
    d={}; [d.update(x) for x in a]; d.update(k); return d
# at rest nobody stands to attention: one arm a little bent, one looser, weight on one leg
REST=dict(hR=(.24,-.78,.17),hL=(.08,-.84,.22),eR=(-.8,-.1,.75),eL=(-.9,-.1,.45),fR=(.05,0,.20),fL=(-.03,0,.14),tR=26,tL=10,tilt=1.5)
REST0=dict(hR=(.16,-.86,.24),hL=(.16,-.86,.24),eR=(-.8,-.1,.5),eL=(-.8,-.1,.5))
def stand(yaw,ch=None):
    """rest, a breath in, a blink"""
    c=dict((ch or {}).get('stand',{})); b=P_(REST,c)
    if yaw==12 and (ch or {}).get('sidex'): b['hR']=(b['hR'][0]+ch['sidex'],)+tuple(b['hR'][1:])   # a tall thing in the hand stays clear of the face from the side
    up=lambda d:dict(hR=lift(b['hR'],d),hL=lift(b['hL'],d))
    return [P_(b,yaw=yaw),P_(b,up(.025),yaw=yaw,bob=.7,lean=b.get('lean',0)-1.5,hpitch=1.5),P_(b,yaw=yaw,eye='shut')]
# ways to stand: each person gets one
FOLDED=dict(hR=(.42,-.60,-.30),hL=(.40,-.62,-.32),eR=(-.5,-.3,1),eL=(-.5,-.3,1))          # hands folded in front
ONEHIP=dict(hR=(-.02,-.66,.22),eR=(-.4,0,1),hL=(.12,-.82,.20),eL=(-.9,-.1,.5))
BEHIND=dict(hR=(-.36,-.62,-.08),hL=(-.36,-.62,-.08),eR=(-.8,0,1),eL=(-.8,0,1))
STRAPS=dict(hR=(.36,-.34,-.06),hL=(.36,-.34,-.06),eR=(-.3,-.8,1),eL=(-.3,-.8,1))          # thumbs in the braces or lapels
POCKET=dict(hR=(.10,-.72,.06),hL=(.08,-.84,.22),eR=(-.8,0,1),eL=(-.9,-.1,.45))
def lift(h,d): return (h[0],h[1]+d,h[2])
def walk(yaw,ch=None):
    ch=ch or {}; g=O(dict(step=.27,up=.13,bob=1.0,arm=.36,sway=0,lean=3,out=.13)); g.update(ch.get('gait',{})); F=[]
    for i,s in enumerate((1,0,-1,0)):
        ps=0 if s else (1 if i==1 else -1)     # which foot stands while the other passes: i=1 the left passes
        f=lambda k:((g.step*s*k,.0 if s*k>0 else .035,g.out) if s else ((.0,0,g.out) if (i==1)==(k==1) else (.05,g.up,g.out)))
        pt=lambda k:((16 if s*k>0 else -26) if s else (0 if (i==1)==(k==1) else -16))
        p=dict(yaw=yaw,lean=g.lean,bob=(-1.3 if s else .5)*g.bob,twist=6*s,tilt=g.sway*(0 if s else (1 if i==1 else -1)),fR=f(1),fL=f(-1),pR=pt(1),pL=pt(-1),tR=9,tL=9,hR=(.12-g.arm*s,-.86+.05*abs(s),.22),hL=(.12+g.arm*s,-.86+.05*abs(s),.22),eR=(-1,-.1,.35),eL=(-1,-.1,.35),
            wind=tuple(ry(-yaw)@V(-(2.2+1.0*abs(s)),0,0)),shift=(0,(-.8 if i==1 else .8 if i==3 else 0)*(1 if g.sway else 0)))
        p.update(ch.get('hold',{})); 
        if ch.get('holdw'): p.update(ch['holdw'](i,s))
        if yaw==12 and ch.get('sidex'): p['hR']=(p['hR'][0]+ch['sidex'],)+tuple(p['hR'][1:])
        F.append(p)
    return F
def talk(ch=None,yaw=62):
    """the far hand does the talking, so it never crosses the chest"""
    ch=ch or {}; c=dict(ch.get('hold',{})); near=ch.get('near',{}); T=lambda **k:P_(REST,near,dict(yaw=yaw,eL=(-.5,-1,.35)),k,c)
    if 'hL' in c: T=lambda **k:P_(REST,dict(yaw=yaw),{q:v for q,v in k.items() if q not in('hL','gL','eL')},c)
    return [T(mouth='talk',hL=(.62,-.34,.30),gL='palm'),T(mouth='flat',hL=(.60,-.20,.42),gL='palm',htilt=5),T(mouth='talk',hpitch=-5,hL=(.56,-.46,.20),bob=-.4)]
# --- feelings: strong, still drawings
def laugh(yaw=66,**k): return [P_(REST,yaw=yaw,lean=-8,hpitch=12,eye='happy',mouth='laugh',hR=(.38,-.52,-.28),eR=(-.2,-.6,1),hL=(.38,-.56,-.26),eL=(-.2,-.6,1),**k),P_(REST,yaw=yaw,lean=-3,hpitch=5,bob=-1.0,eye='happy',mouth='laugh',hR=(.38,-.52,-.28),eR=(-.2,-.6,1),hL=(.38,-.56,-.26),eL=(-.2,-.6,1),**k)]
def smile(yaw=70,**k): return [P_(REST,dict(yaw=yaw,eye='happy',mouth='smile',htilt=6,blush=1),k)]
def sad(yaw=70,**k): return [P_(REST,dict(yaw=yaw,lean=8,hpitch=-20,bob=-.6,eye='sad',brow=1,mouth='frown',hR=(.22,-.80,.10),hL=(.22,-.80,.10)),k)]
def angry(yaw=60,**k): return [P_(REST,dict(yaw=yaw,lean=11,hpitch=4,eye='glare',brow=-1,mouth='shout',hR=(-.02,-.84,.36),hL=(-.02,-.84,.36),eR=(-1,.2,.6),eL=(-1,.2,.6),fR=(.10,0,.24),fL=(-.08,0,.22)),k)]
def shock(yaw=62,**k): return [P_(REST,dict(yaw=yaw,lean=-10,bob=1.0,eye='wide',brow=2,mouth='oh',hR=(.50,-.02,.42),hL=(.50,-.02,.42),eR=(-.2,-1,.5),eL=(-.2,-1,.5),gR='open',gL='open',fR=(-.16,.0,.2),fL=(.12,0,.2)),k)]
def think(yaw=70,**k): return [P_(REST,dict(yaw=yaw,htilt=8,hpitch=-4,eye='side',brow=2,mouth='flat',hR=(.40,.10,-.30),eR=(.1,-1,.4),hL=(.44,-.44,-.42),eL=(-.2,-.6,.8)),k)]
CROSSED=dict(hR=(.40,-.50,-.44),eR=(-.1,-.6,1),hL=(.44,-.42,-.46),eL=(-.1,-.6,1))
def shrug(yaw=70,**k): return [P_(REST,dict(yaw=yaw,htilt=8,eye='shut',brow=2,mouth='smirk',hR=(.34,-.38,.50),hL=(.34,-.38,.50),eR=(-.5,-1,.3),eL=(-.5,-1,.3),gR='palm',gL='palm'),k)]
HIPS=dict(hR=(-.02,-.66,.22),hL=(-.02,-.66,.22),eR=(-.4,0,1),eL=(-.4,0,1))
SIT=dict(bob=0,fR=(.52,0,.2),fL=(.52,0,.2),kR=(.4,1,.25),kL=(.4,1,.25))
def base_rows(ch):
    R=[('Stand down',stand(ch.get('yawd',90),ch),'44 44 6'),('Stand side',stand(12,ch),'44 44 6'),('Stand up',stand(-90,ch),'44 44 6'),('Walk down',walk(ch.get('yawd',90),ch),'8 8 8 8'),('Walk side',walk(12,ch),'8 8 8 8'),('Walk up',walk(-90,ch),'8 8 8 8'),('Talk',ch['talk'] if ch.get('talk') else talk(ch),'10 8 10')]
    return R+ch.get('rows',[])
