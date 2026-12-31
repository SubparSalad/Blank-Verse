"""Torquil's second set of clothes: spring clothes. A sleeveless sea-green waistcoat to the thigh, a full cream shirt, a yellow sash the colour of the flower on his bow, tall turned-down boots.
Same body, head, red glove, bow and poses. python3 tor_clothes2.py look 3 | 1 | 2 | 3 | pair"""
from tor import *
import tor
VEST=Mat('0b2229 123c44 1d5c63 2f8286 5bada6 a3d6c6',bias=.05); VLIN=Mat('1a1518 3a2d2c 5c4940 7d6655',bias=.04); VEST.lin=VLIN; VSK=Mat('0b2229 123c44 1d5c63 2f8286 4b9d99 78bfb4',bias=-.10); VSK.lin=VLIN; VTRIM=Mat('174a52 2f8286 7cc2b4 c4e4d2',bias=.0)
LINEN=Mat('6b5c62 9c8b85 cbb9a3 ebdcbd fbf3dc fffdf0',bias=.10); LINS=Mat('6b5c62 9c8b85 cbb9a3 ebdcbd fbf3dc fffdf0',bias=.05)
SASH=Mat('7a460c b97814 e6ab25 f8d050 fdee9c',bias=.20); TROU=Mat('1c1614 332825 50403a 6e5b50 8f7a6a',bias=.03); BOOT2=Mat('1f110d 41261a 6b4229 936140 bf8d62',bias=.03,gloss=.15); CUFF=Mat('4a2f20 7a5437 ab7e55 d3ab7d',bias=.06); SOLE2=Mat('140c0a 241814 38281f')
def pvest(l,loc,n,info):
    if info is None: return l
    u,w=loc[:,0],loc[:,1]; return (l,[(((w>.86)&(w<.95))|(u<.05)|(u>.95),VTRIM)])
VSK.pat=pvest
def plin(l,loc,n,info): return l+.06*np.sign(np.sin(np.arctan2(loc[:,2],loc[:,1])*5))
def band(S,c,a,r_,t,m):
    a=nrm(a); x=nrm(np.cross(a,A(.13,.2,1))); S.ring(c,np.array([x,np.cross(a,x),a]).T,r_,t,m)
def leg2(S,j,s,q):
    """loose trousers tucked into tall boots with a turned-down top"""
    hip,kn,ank=j.hipj[s],j.kn[s],j.an[s]; g=S.grp(); d=nrm(kn-ank); S.cone(hip,kn,5.2,4.6,TROU,2,g); S.cone(kn,ank+d*13,4.6,4.1,TROU,2,g); b=S.grp()
    S.cone(ank+d*14.0,ank,4.0,3.1,BOOT2,1.6,b); S.cone(ank+d*16.2,ank+d*11.8,4.9,4.5,CUFF,.6); pt=q['p'+('R' if s>0 else 'L')]
    f=nrm(j.toe[s]*math.cos(math.radians(pt))+A(0,math.sin(math.radians(pt)),0)); up=nrm(A(0,1,0)-f*f[1]) if abs(f[1])<.98 else -j.toe[s]; F=frame(f,up); P=lambda *v_:ank+F@A(*v_)
    S.ell(P(1.8,-2.0,0),F,(5.8,3.6,3.3),BOOT2,1.8,b); S.ell(P(6.4,-2.9,0),F,(4.6,2.8,3.1),BOOT2,1.4,b); S.box(P(3.4,-5.2,0),F,(7.4,.8,3.1),.6,SOLE2); S.box(P(-2.8,-4.7,0),F,(2.0,1.6,2.7),.5,SOLE2)
def build2(p):
    S=Scene(); j=solve(p,B); q=j.q; C,W=j.C,j.W; wd=A(*q['wind'])
    for s in(1,-1): leg2(S,j,s,q)
    S.ell(W(0,.8,0),j.Rp,(5.3,5.2,6.3),TROU,2)
    # shirt first, then the waistcoat open over it
    g=S.grp(); S.ell(C(.6,19.4,0),j.Rc,(5.8,8.0,5.4),LINEN,3,g); S.ell(C(.5,9.6,0),j.Rc,(5.0,8.0,5.2),LINEN,3,g)
    S.cone(C(.2,26,0),C(1.0,33.0,0),3.0,2.8,SKIN)
    g=S.grp(); S.ell(C(-1.3,18.6,0),j.Rc,(5.5,8.7,8.2),VEST,3,g); S.ell(C(-1.0,9.0,0),j.Rc,(4.8,7.4,6.2),VEST,3,g)
    for s in(1,-1): S.chain([C(1.6,23.8,5.6*s),C(3.5,17.4,4.6*s),C(4.0,10.0,3.2*s),C(4.2,5.0,2.4*s)],[2.6,2.5,2.2,2.0],VEST,1.4,g)
    for s in(1,-1): S.chain([C(3.4,25.6,3.6*s),C(5.9,20.4,2.5*s),C(6.2,14.6,.9*s),C(6.0,8.0,.7*s)],[.8,.9,.8,.6],VTRIM,.4)
    # soft open shirt collar, low standing collar of the waistcoat behind it
    for s in(1,-1): S.chain([C(-3.0,29.6,2.2*s),C(-.2,30.0,4.4*s),C(3.0,28.4,4.6*s),C(5.0,25.4,2.8*s)],[1.4,1.7,1.7,1.0],LINEN,.6); S.chain([C(-3.4,27.0,2.8*s),C(-.4,27.2,5.2*s),C(2.8,25.6,5.0*s)],[1.7,1.8,1.5],VEST,.6)
    S.chain([C(-3.0,29.6,2.2),C(-3.8,29.6,0),C(-3.0,29.6,-2.2)],[1.4,1.5,1.4],LINEN,.5); S.chain([C(-3.4,27,2.8),C(-4.4,27,0),C(-3.4,27,-2.8)],[1.7,1.9,1.7],VEST,.5)
    # strap for the quiver
    S.chain([C(.6,27.4,-6.4),C(5.4,23.6,-4.6),C(7.3,18.6,-1.4),C(7.0,13.0,2.4),C(5.2,8.6,5.4),C(1.0,6.4,7.6)],[1.05]*6,LEATH,.5); S.chain([C(.6,27.4,-6.4),C(-5.6,24.4,-4.6),C(-7.5,18.6,-1.0),C(-6.9,12.0,3.4),C(-4.4,8.0,6.6),C(1.0,6.4,7.6)],[1.05]*6,LEATH,.5)
    # waistcoat skirts to the thigh, open in front, split behind and cut away at the sides
    o=C(-.3,5.0,0)
    for a,b,n in((34,176,8),(184,326,8)): cs=np.linspace(a,b,n); skirt(S,j,o,j.Rc,20,6,cs,VSK,rad=(5.4,6.5),flare=3.4,side=1.6,wind=wd*.62,tip=1+.08*np.cos(np.radians(cs*2)),fold=1.0,nf=6.5,margin=1.2,legr=(5.1,4.8,4.8))
    # the sash: twice round, knotted on the bow side, one long tail and one short
    for y_,r_ in((5.9,1.35),(3.9,1.45)): S.chain([C(5.3,y_,3.4),C(6.0,y_-.2,0),C(5.3,y_,-3.6),C(0,y_+.2,-7.0),C(-5.4,y_+.4,-3.6),C(-5.9,y_+.4,0),C(-5.4,y_+.4,3.6),C(0,y_+.2,7.0),C(5.3,y_,3.4)],[r_]*9,SASH,.4)
    k=C(5.8,4.6,-3.4); S.ell(k,j.Rc,(2.0,2.2,2.2),SASH); fw=wd*.35; side=j.Rc[:,2]
    for i_,(z_,n_) in enumerate(((-1.6,4),(1.2,3))): strip(S,k,[A(*(j.Rc@A(1.5,-1.4,z_)))]+trail(k,n_,3.2,fw,.5,q['ph']+i_*2,1.1),lambda i:side*(1.25+.2*i),SASH)
    # and one long end from the back, the piece that shows every movement
    k=C(-6.2,4.6,-.6); S.ell(k,j.Rc,(1.7,2.0,2.2),SASH); sw=wd*1.5+j.Rc[:,0]*-1.5; sd=nrm(np.cross(sw+A(0,-6,.1),A(0,0,1))); sd=nrm(sd+j.Rc[:,2]*.5*np.sign(sd@j.Rc[:,2]+1e-6))
    strip(S,k,[A(*(j.Rc@A(-2.2,-1.0,0)))]+trail(k,11,3.3,sw,1.5,q['ph'],1.0),lambda i:sd*(1.5+.14*i),SASH)
    # quiver on the right hip
    qd=nrm(j.Rp@A(-.52,.82,.10)+wd*.004); qc=W(-4.4,3.0,8.8); S.cone(qc-qd*13,qc+qd*9,2.7,3.3,LEATH); S.cone(qc+qd*7.6,qc+qd*9.6,3.7,3.8,SILV); S.cone(qc-qd*13.4,qc-qd*11.6,3.0,3.1,SILV); Fq=frame(qd,j.Rp[:,2])
    for k_,(a,b) in enumerate(((1.2,.9),(-1.0,1.3),(.2,-1.4),(-1.7,-.6))[:q.get('left',4)]):
        t=qc+qd*(14.5+k_%2*1.4)+Fq@A(0,a*1.2,b*1.2); S.cone(t-qd*6,t+qd*3,.55,.55,SHAFT)
        for r_ in(0,120,240): Q=Fq@rx(r_+k_*30); S.plate(t+Q@A(-.4,1.1,0),Q,[(-2.6,-1),(2.4,-1),(2.4,.8),(-1.4,.6)],.1,.2,FLETQ)
    # full sleeves, gathered into the glove on one side and the bracer on the other
    for s,k_ in((1,'R'),(-1,'L')):
        sh,el,w,a=j.sh[s],j.el[s],j.wr[s],nrm(j.wr[s]-j.el[s]); u=nrm(el-sh); g=S.grp(); dn=A(0,-.9,0)*(1-abs(a[1]))
        S.ell(sh+j.Rc@A(0,-.6,-.6*s),j.Rc,(3.9,4.3,3.6),LINS,2,g); S.cone(sh,el,3.7,3.9,LINS,2,g); S.cone(el,w-a*8.6+dn,4.0,4.2 if s>0 else 3.9,LINS,1.6,g)
        S.chain([sh+j.Rc@A(2.6,2.6,-1.6*s),sh+j.Rc@A(-.4,4.0,-1.4*s),sh+j.Rc@A(-3.2,2.0,-1.6*s)],[1.2,1.4,1.2],VEST,.5)
        if s>0: S.cone(w-a*8.8,w-a*7.0,3.5,3.6,GLOVE); S.cone(w-a*7.2,w-a*1,2.8,2.1,GLOVE); hand(S,w,j.ad[s],GLOVE,q['g'+k_],up=q.get('u'+k_,(0,1,0)),side=s)
        else: S.cone(w-a*9.0,w-a*2.8,3.2,2.6,LEATH); S.cone(w-a*8.4,w-a*7.6,3.4,3.3,SILV); S.cone(w-a*4.4,w-a*3.8,3.0,2.95,SILV); S.cone(w-a*3,w-a*1,2.0,1.9,SKIN); hand(S,w,j.ad[s],SKIN,q['g'+k_],up=q.get('u'+k_,(0,1,0)),side=s)
    head(S,j.hc,j.Rh,q)
    if q.get('slung'): u=j.Rc@nrm(A(0,.86,.50)); bow(S,C(-7.6,16.0,1.0),u,j.Rc@A(1,0,0),None,0,wd,q['ph']); S.layer='body'
    elif q['wpn'] is not None:
        gp,u,f,pull,arr=q['wpn']; gp=j.wr[{'R':1,'L':-1}[gp]] if isinstance(gp,str) else A(*gp); pull=None if isinstance(pull,(int,float)) else j.wr[{'R':1,'L':-1}[pull]] if isinstance(pull,str) else A(*pull); bow(S,gp,A(*u),A(*f),pull,arr,wd,q['ph']); S.layer='body'
    for f in q['extra']: f(S,j)
    return S,j
def shot(p,layers=False,**k): return shoot(build2,FACE,p,layers,**k)
GREEN=(28,92,98); PLACE='scratch/w/s3/out/torquil/clothes-2/'
def pair(path):
    """both sets of clothes in the same six poses, in colour and in black"""
    from out import T,B_; from PIL import ImageDraw
    import tor_acts as K,tor_styles as Y
    g=lambda R,k,i:[r[1] for r in R if r[0].startswith(k)][0][i]; L=[g(K.TOWN,'Stand, half turned',0),g(Y.STYLE1,'Ready',0),g(Y.STYLE1,'Run',0),g(Y.STYLE2,'Attack 1',2),g(Y.STYLE3,'Ready',0),g(Y.STYLE3,'Attack 3',3)]; k=3
    D=Image.new('RGB',(3000,3000),(240,230,206)); d=ImageDraw.Draw(D); d.text((40,22),'Torquil, two sets of clothes',font=T(56),fill=GREEN); y=110; wid=0
    F=[[Image.fromarray(f(p)) for p in L] for f in(tor.shot,shot)]; B=[(min(a[i].getbbox()[0] for a in F)-2,max(a[i].getbbox()[2] for a in F)+2) for i in range(len(L))]; top=min(a.getbbox()[1] for r in F for a in r)-2
    for n,r in zip(('First: the long grey coat','Second: spring clothes'),F):
        for dark in(0,1):
            z=k if not dark else 1.5; x=40; h=int((SIZE[1]-8-top)*z)
            for a,(x0,x1) in zip(r,B):
                c=a.crop((x0,top,x1,SIZE[1]-8)); c=c.resize((int(c.width*z),h),0)
                if dark: m=c.getchannel('A'); c=Image.new('RGBA',c.size,(24,20,24,255)); c.putalpha(m)
                D.paste(c,(x,y),c); x+=c.width+int(12*z)
            wid=max(wid,x); y+=h+6
            if not dark: d.text((40,y),n,font=T(34),fill=(67,38,31)); y+=54
        y+=30
    D.crop((0,0,wid+30,y)).save(path); print(path,D.size,wid,y)
if __name__=='__main__':
    import sys,out,tor_acts as T,tor_styles as Y
    a=sys.argv[1]; os.makedirs(PLACE,exist_ok=True)
    if a=='look':
        R={r[0]:r[1] for r in T.BATTLE+T.TOWN}; f=lambda k,i:[v for n_,v in R.items() if n_.startswith(k)][0][i]
        L=[f('No bow, stand down',0),f('Stand, half turned',0),f('Stand side',0),f('Stand up',0),f('Ready',0),Y.r2(0),Y.r3(0),f('Run',0),Y.A21[2],Y.A33[1],f('Attack 2',2),f('Sit',0)]
        out.preview(shot,[('look',L,'')],int(sys.argv[2]),4,(12,6,184,166))
    if a=='1': n=len(Y.STYLE1); Y.makeall(shot,Y.STYLE1+Y.TOWN1,PLACE+'style-1',[('sheet_torquil_spring_clothes_in_battle','Torquil, spring clothes, in battle',range(n)),('sheet_torquil_spring_clothes_in_town','Torquil, spring clothes, in town',range(n,n+len(Y.TOWN1)))],GREEN)
    if a=='2': Y.makeall(shot,Y.STYLE2,PLACE+'style-2',[('sheet_torquil_spring_clothes_style_2_trusting','Torquil, spring clothes, style 2: trusting',range(len(Y.STYLE2)))],GREEN)
    if a=='3': Y.makeall(shot,Y.STYLE3,PLACE+'style-3',[('sheet_torquil_spring_clothes_style_3_together','Torquil, spring clothes, style 3: together',range(len(Y.STYLE3)))],GREEN)
    if a=='pair': pair(PLACE+'two_sets_of_clothes.png')
