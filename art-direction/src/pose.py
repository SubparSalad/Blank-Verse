"""Poses: a few numbers in, a drawn Caz out. Sheet pixels, x forward, y down, 0 = the ground."""
from rig import *
TS=pt(236,795); TV=pt(262,720)-TS; REST=ang(TS,pt(262,720))            # torso as drawn
L1,L2=[float(np.hypot(*(J['leg'][i+1]-J['leg'][i]))) for i in(0,1)]; FT=J['leg'][3]-J['leg'][2]; FA=ang(J['leg'][2],J['leg'][3])
A1,A2=[float(np.hypot(*(J['arm'][i+1]-J['arm'][i]))) for i in(0,1)]; HD=float(np.hypot(*(J['arm'][3]-J['arm'][2])))
G1,G2=[float(np.hypot(*(J['garm'][i+1]-J['garm'][i]))) for i in(0,1)]; G2*=1.12; GD=float(np.hypot(*(J['garm'][3]-J['garm'][2])))
AXL=float(np.hypot(*(J['axe'][1]-J['axe'][0]))); SOLE=35.
FAR=(.70,.70,.80)
def foot(x,y,a):
    """ankle and toe for a foot whose sole sits at x,y, tipped by a (heel up is positive), turning about the ball when the heel lifts"""
    if a>0: piv=pt(x+68,y); an=piv+rot(pt(-68,-SOLE),a)
    else: piv=pt(x-14,y); an=piv+rot(pt(14,-SOLE),a)
    return an,an+rot(FT,a)
def clear(h,at,m):
    """keep the end of a limb at least m away from its root, so it never folds through itself"""
    v=np.asarray(at[0],float)-h; L=np.hypot(*v); k=v*(np.hypot(L,m*np.exp(-(L/m)**2))/max(L,1e-3)-1); return tuple(p+k for p in at)
def pose(P0,lean,nf,ff,near,far,head=0,cape=(0,0,0),capelen=1,axe=None,hold=None,far_on_axe=None,shift=(0,0),order='run',hair=0):
    global HAIR; HAIR=hair
    """P0 hips; lean of the chest from upright; feet (x,y,tip); arms as (upper angle, elbow angle) in degrees or a point to reach"""
    P0=np.array(P0,'float32'); th=lean*D-np.pi/2-REST; tp=lambda v:P0+rot(pt(*v)-TS,th); T=[P0,P0+rot(TV,th)]
    hn=P0+pt(-7,14); hf=P0+pt(9,13)
    leg=lambda h,f:(lambda at:(lambda ke:[h,ke[0],ke[1],ke[1]+(at[1]-at[0])])(ik(h,at[0],L1,L2,-1)))(clear(h,foot(f[0],f[1],f[2]*D),64))
    Sn=tp((247,741))+pt(*shift); Sf=tp((271,744))-pt(*shift)
    def arm(S,tgt,l1,l2,hd):
        e,w=ik(S,clear(S,(pt(*tgt),),46)[0],l1,l2+.6*hd,1); u=(w-e)/np.hypot(*(w-e)); return [S,e,e+u*l2,e+u*(l2+hd)]
    u=pt(np.cos(axe[0]*D),np.sin(axe[0]*D)); N=arm(Sn,near,A1,A2,HD); F=arm(Sf,far,G1,G2,GD)
    hp=tp((268,720)); H=[hp,hp+rot(J['head'][1]-J['head'][0],head*D)]; nk=tp((264,744)); NK=[nk,hp]
    c0=tp((222,757)); C=[c0]; q=np.pi; 
    for i,l in enumerate((50,49,47)): q=cape[i]*D; C.append(C[-1]+l*capelen*pt(np.cos(q),np.sin(q)))
    La=[('cape',C,None,None)]; AX=None
    if axe is not None:
        d,grip=axe; h=N[2]+(N[3]-N[2])*.6; AX=[h+u*grip,h+u*(grip-AXL)]
    a_=[('axe',AX,None,None)] if AX is not None else []
    legs=[('leg',leg(hf,ff),FAR,'far'),('pelvis',T_(P0,lean),None,'near'),('leg',leg(hn,nf),None,'near')]
    body=[('neck',NK,None,None),('torso',T,None,None),('gear',T_(P0,lean*.5+8),None,None)]
    if order=='run': La=[('garm',F,(.86,.85,.92),None)]+La+legs+body+[('head',H,None,('hair',hair))]+a_+[('arm',N,None,None)]
    else: La=La+legs+body+[('head',H,None,('hair',hair)),('garm',F,None,None)]+a_+[('fist',F[2:],None,None),('arm',N,None,None)]
    return La
def T_(P0,lean): th=lean*D-np.pi/2-REST; return [P0,P0+rot(TV,th)]
def run_pose(p):
    """p: 0..1 through two steps"""
    s=lambda k,o=0:np.sin(2*np.pi*(k*p+o)); 
    def ft(q):
        q%=1; K=[(0,70,0,-18),(.05,50,0,0),(.22,-22,0,6),(.36,-88,0,50),(.47,-140,-14,72),(.60,-104,-26,66),(.76,16,-34,24),(.91,92,-20,-14),(1,70,0,-18)]
        t=[k[0] for k in K]; f=lambda i:np.interp(q,t,[k[i] for k in K]); 
        if q<=.36: x=70-(70+88)*q/.36; a=f(3); return x,0,a
        w=np.array([0,1.]) ; from_=lambda i:sm(q,t[3:],[k[i] for k in K[3:]]); return from_(1),min(0,from_(2)),from_(3)
    n=ft(p); f=ft(p+.5); hop=-np.cos(4*np.pi*(p-.10)); P0=(0,-166-13*hop)
    lean=17+3.5*np.sin(4*np.pi*(p-.02)); sw=s(1,.25+.02)      # +1 when the near foot is forward
    d=lambda a:pt(np.cos(a*D),np.sin(a*D)); th=lean*D-np.pi/2-REST; S=lambda x,y,k:pt(*P0)+rot(pt(x,y)-TS,th)+k*pt(-7*sw,1.5*sw)
    ua=124+16*sw+4*np.sin(4*np.pi*(p-.2)); hand=S(247,741,1)+A1*d(ua)+(A2+.6*HD)*d(ua-10-6*np.sin(4*np.pi*(p-.2)))
    ub=66+52*sw; fist=S(271,744,-1)+G1*d(ub)+(G2+.6*GD)*d(ub-88+14*sw)
    return dict(P=P0,lean=lean,nf=n,ff=f,hand=hand,fist=fist,dir=187+8*np.sin(4*np.pi*(p-.26))-4*sw,grip=128.,head=4+3*np.sin(4*np.pi*(p-.12)),sway=sw)
def layers(q,cape,hair=0,order='run'):
    return pose(q['P'],q['lean'],q['nf'],q['ff'],q['hand'],q['fist'],q['head'],cape,axe=(q['dir'],q['grip']),shift=(-7*q['sway'],1.5*q['sway']),order=order,hair=hair)
def sm(q,t,v):
    """smooth curve through points"""
    from scipy.interpolate import PchipInterpolator; return float(PchipInterpolator(t,v)(q))
