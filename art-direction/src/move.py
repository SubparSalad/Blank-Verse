"""The whole performance, tick by tick (60 a second), in world sheet pixels. Feet are planted in the world, never slid."""
import sys; sys.path.insert(0,'scratch/w/src'); from pose import *
from scipy.interpolate import PchipInterpolator
T_RUN=32; V=158/(.36*T_RUN)/1.0
KEYS=['Px','Py','lean','nx','ny','na','fx','fy','fa','hx','hy','dir','grip','head']
READY=dict(Px=0,Py=-157,lean=5,nx=58,ny=0,na=0,fx=-88,fy=0,fa=0,hx=40,hy=-190,dir=218,grip=92,head=2)
# time, then the numbers above; x is measured from where the attack starts
ATT=[(0, 0,-152,24, 52,0,0,  -62,0,34, -44,-122,190,130, 4),
 (5, 46,-138,31, 108,0,0, -62,0,46,  16,-172,158,100, 6),
 (8, 64,-136,25, 108,0,0, -62,0,48,  70,-178, 92,84, 4),
 (10,76,-144,10, 108,0,0, -60,0,48, 140,-176, 22,92, 0),
 (12,84,-157, 0, 108,0,0, -58,0,48, 150,-206,-38,92,-6),
 (17,88,-168,-9, 108,0,0, -50,0,40,  126,-280,-84, 92,-8),
 (25,80,-160,-14,110,0,0, -46,0,18,  62,-284,-138,94,-6),
 (32,76,-155,-16,128,-30,-12,-46,0,14,54,-278,-152,92,-4),
 (35,98,-159,-5, 168,-36,-14,-46,0,26,88,-294,-116,92,-2),
 (38,130,-142,18,196,-6,-6,-46,0,42,176,-262,-44,92,4),
 (40,143,-128,35,198,0,0, -46,0,50, 226,-186,  6,92,6),
 (42,152,-116,46,198,0,0, -46,0,54, 236,-104, 35,92,2),
 (48,156,-109,50,198,0,0, -46,0,56, 238, -94, 38,92,0),
 (58,153,-118,43,198,0,0, -44,0,52, 230,-108, 32,92,2),
 (68,160,-146,18,198,0,0, -10,-14,40,226,-180,-20,92,2),
 (78,168,-162, 4,198,0,0, 52,-18,12, 246,-214,-92,92,0),
 (88,168,-157,8,216,-14,0, 80,0,0, 208,-186,-144,92,3),
 (96,168,-157, 5,226,0,0, 80,0,0, 208,-190,-142,92,2)]
STEP=168; HITS=[11,42]; STOP={11:5,42:9}
def table(rows):
    t=[r[0] for r in rows]; f=[PchipInterpolator(t,[r[i+1] for r in rows]) for i in range(14)]; return lambda q:{k:float(g(q)) for k,g in zip(KEYS,f)}
GRIPF=48.
def full(d,x0,far=None,sway=0):
    """flat numbers -> pose dictionary; both hands on the axe unless a free fist is given"""
    h=pt(x0+d['hx'],d['hy']); u=pt(np.cos(d['dir']*D),np.sin(d['dir']*D)); f=h-u*min(44.,AXL-d['grip']-8); return dict(P=(x0+d['Px'],d['Py']),lean=d['lean'],nf=(x0+d['nx'],d['ny'],d['na']),ff=(x0+d['fx'],d['fy'],d['fa']),hand=h,fist=f if far is None else far,dir=d['dir'],grip=d['grip'],head=d['head'],sway=sway)
def mixp(a,b,k):
    if k<=0: return a
    if k>=1: return b
    o={}
    for n in a: o[n]=np.asarray(a[n],float)*(1-k)+np.asarray(b[n],float)*k if not np.isscalar(a[n]) else a[n]*(1-k)+b[n]*k
    return o
def lift(q,a,b,k,h=30,order=None):
    """a foot that has to travel is picked up and put down, never dragged; order staggers near then far"""
    q=dict(q)
    for n in('nf','ff'):
        kk=k if order is None else float(np.clip(k*2-(order.index(n)),0,1)); A,B=np.asarray(a[n],float),np.asarray(b[n],float); d=abs(B[0]-A[0])
        if order is not None: q[n]=tuple(A*(1-ease(kk))+B*ease(kk))
        if d>8: x,y,r=q[n]; q[n]=(x,min(y,-min(h,d*.45)*np.sin(np.pi*kk)),r)
    return q
def hopturn(add,x,mx):
    """a small hop on the spot, facing the other way when he lands"""
    for j in range(15):
        c=max(0,1-abs(j-1.5)/2.5)+max(0,1-abs(j-13)/2.5); h=np.sin(np.pi*np.clip((j-3)/9,0,1)); q=idle(x if j<8 else (0 if mx is not None else x),0) ; q['P']=(q['P'][0],q['P'][1]+11*c-30*h)
        for n in('nf','ff'): X,Y,A=q[n]; q[n]=(X,-24*h,14*h)
        q['hand']=q['hand']+pt(0,13*c-24*h); q['fist']=q['fist']+pt(0,13*c-24*h); yield j,q
def shifted(q,x): 
    q=dict(q); q['P']=(q['P'][0]+x,q['P'][1])
    for n in('nf','ff'): q[n]=(q[n][0]+x,q[n][1],q[n][2])
    for n in('hand','fist'): q[n]=q[n]+pt(x,0)
    return q
ease=lambda k:k*k*(3-2*k)
def idle(x,t):
    b=np.sin(2*np.pi*t/72); d=dict(READY); d['Py']+=2.6*b; d['hy']+=3.4*np.sin(2*np.pi*(t/72-.08)); d['lean']+=.9*b; d['dir']+=1.2*np.sin(2*np.pi*(t/72-.12)); return full(d,x)
def script(home,target):
    """returns the ticks. target: hip position where the attack begins"""
    out=[]; add=lambda q,order='chop',flip=False,**e:out.append(dict(q=q,order=order,flip=flip,**e))
    for t in range(44): add(idle(home,t))
    def go(x0,x1,flip):
        """gather, burst into the run, arrive"""
        n0=len(out); a=idle(x0,0)
        for i in range(7): k=ease((i+1)/7); d=dict(READY); d['Py']+=15*k; d['lean']+=10*k; d['Px']-=8*k; d['hy']+=14*k; add(full(d,x0),'chop',flip)
        c=out[-1]['q']; dist=x1-x0; n=round(dist/V); p0=.93; x=x0-8
        for i in range(1,n+1):
            q=run_pose(p0+i/T_RUN); xx=x0-8+(dist+8)*i/n; q=shifted(q,xx); k=ease(min(1,i/7)); add(lift(mixp(c,q,k),c,q,k,20) if k<1 else q,'run' if i>3 else 'chop',flip,run=(p0+i/T_RUN)%1)
        return out[-1]['q']
    last=go(home,target,False); f=table(ATT); t=0; s=0
    while t<=96:
        d=f(t); d=dict(d); q=full(d,target)
        if t<6: l=shifted(last,V*.9*(t+1)*(1-(t+1)/16)); l['nf'],l['ff']=last['nf'],last['ff']; q=lift(mixp(l,f0,ease(t/6)) if 0 else {**mixp(l,q,ease(t/6)),**{n:tuple(np.asarray(last[n],float)*(1-ease(t/6))+np.asarray(full(f(6),target)[n],float)*ease(t/6)) for n in('nf','ff')}},last,full(f(6),target),t/6,26); q['fist']=q['fist']+pt(26,44)*np.sin(np.pi*t/6)
        e={}
        if t in STOP and s==0: e['hit']=HITS.index(t)+1
        if t in STOP and s<STOP[t]:
            q=dict(q); j=(1.6 if s%2 else -1.6)*(1-s/STOP[t]); q['hand']=q['hand']+pt(j,j); s+=1; add(q,'chop',att=t,**e); continue
        s=0; add(q,'chop',att=t); t+=1
    x=target+STEP
    for t in range(26): add(idle(x,t))
    for j,q in hopturn(add,x,x): add(q,'chop',j>=8,**(dict(mx=x) if j>=8 else {}))
    m=len(out); go(0,x-home,True); L=out[-1]['q']; R=idle(x-home,0)
    for i in range(18): k=(i+1)/18; L2=shifted(L,V*5*(1-np.exp(-(i+1)/5))); L2['nf'],L2['ff']=L['nf'],L['ff']; add(lift(mixp(L2,R,ease(k)),L,R,k,22,('nf','ff')),'chop',True)
    for e in out[m:]: e['mx']=x
    for j,q in hopturn(add,x-home,1):
        if j<8: add(q,'chop',True,mx=x); 
        else: add(shifted(q,home),'chop')
    for t in range(14): add(idle(home,t))
    return follow(out)
def follow(out):
    """cape and hair: springs dragged along by the body, each link later and looser than the one before"""
    a=np.array([112.,108,104]); w=np.zeros(3); h=0.; hw=0.; pp=None; pv=np.zeros(2)
    for rep in range(2):
        pp=None
        for i,e in enumerate(out):
            q=e['q']; th=q['lean']*D-np.pi/2-REST; r=pt(*q['P'])+rot(pt(222,757)-TS,th)
            if pp is None or e['flip']!=pf: v=pv*0
            else: v=np.clip(r-pp,-22,22)
            pp=r; pf=e['flip']; pv=pv*.55+v*.45; wind=pv*1.5; gust=np.array([np.sin(i*.31),np.sin(i*.31-.9),np.sin(i*.31-1.8)])
            sp=np.hypot(*pv); tx=-wind[0]-3.2; ty=7.5-wind[1]*1.1; tgt=np.degrees(np.arctan2(ty,tx)); tgt=tgt if tgt>-60 else tgt+360; lo=92+max(q['lean'],0)*1.0; tgt=np.clip(tgt,max(98,lo+6),250); prev=tgt
            for j in range(3):
                goal=prev+gust[j]*(2+min(sp,14)*.75)*(1+.45*j); K=(.17,.13,.10)[j]; C=(.62,.70,.76)[j]; w[j]=(w[j]+(goal-a[j])*K)*C; a[j]+=w[j]; prev=a[j]*.75+tgt*.25
            a[0]=max(a[0],lo+2); a[1]=max(a[1],lo-6); a[2]=max(a[2],lo-26); a[1]=np.clip(a[1],a[0]-42,a[0]+42); a[2]=np.clip(a[2],a[1]-46,a[1]+46); hg=np.clip(-pv[1]*2.2+pv[0]*.35,-24,24)+gust[0]*min(sp,14)*.22; hw=(hw+(hg-h)*.22)*.66; h+=hw; e['cape']=tuple(a); e['hair']=float(h)
    return out
def world(e):
    """canvas and where its left-top corner sits in the world, in world pixels"""
    q=e['q']; bx=int(round(q['P'][0]*SC)); im=draw(layers(shifted(q,-bx/SC),e['cape'],e['hair'],e['order'])); im[OY+3:]=0
    if e['flip']: return im[:,::-1],int(round(e['mx']*SC))-bx-(GW-1-OX),-OY
    return im,bx-OX,-OY
if __name__=='__main__':
    S=script(112/SC,300/SC); i0=next(i for i,e in enumerate(S) if 'att' in e); print(len(S),'ticks; attack from',i0)
    w=[int(a) for a in sys.argv[2:]] or [0,5,46,50]; w=[(i0+a if sys.argv[1]=='a' else a) for a in w]; F=[]
    for a in w: im,x,y=world(S[a]); bgc=np.array([.66,.68,.72]); f=im[...,:3]*im[...,3:]+bgc*(1-im[...,3:]); f[OY]*=.6; F.append(f[10:206,20:])
    n=4; F+= [F[0]*0+.66]*((-len(F))%n); a=np.concatenate([np.concatenate(F[i:i+n],1) for i in range(0,len(F),n)]); Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).resize((int(a.shape[1]*1.7),int(a.shape[0]*1.7)),0).save(P+'cz.png')
