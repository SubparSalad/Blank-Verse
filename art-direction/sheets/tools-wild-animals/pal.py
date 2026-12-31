from kit import *
RUST=Mat('2a120c 4a2012 74351a 9c5024 c07034 dc9650',bias=.02); IRON=Mat('16161c 2a2a31 403f44 5a5756 7a736c 9c948a',gloss=.25); STEEL=Mat('56535a 8b888a bdb8b0 ebe5d6 fffdf0',gloss=.4,bias=.1)
BRASS=Mat('2f1c10 5a3916 86601f b4862e dcb14e ffe9a0',gloss=.3,gain=.85); ENAM=Mat('4e4a50 7d7873 aca697 d3ccb8 efe9d6 fffdf2',gloss=.25,bias=.06); COPPER=Mat('2c130e 54251a 86402a b5633c dc8f5a ffd0a0',gloss=.3,gain=.85)
BRONZE=Mat('14231f 21403a 356157 528476 7fab94 c0dcb8',gloss=.25,gain=.9); DARK=Mat('0e0c12 1b1820 2b2730 3f3a42'); BONE=Mat('5c4a3c 8f7a5c c2ad84 e6d8b0 fff6da',bias=.06)
AMB_=Mat('b0480c e07a14 ffae32 ffd668 fff4c0',bias=.35,gain=.7,glow=1); LAMP=Mat('d2540f f58a1c ffbe45 ffe08a fffbe0',bias=.42,gain=.6,gloss=.3,glow=1); FIRE=Mat('8a1c08 d2400c f5821c ffc040 fff0a0',bias=.3,gain=.8,glow=1)
WOOD=Mat('20140f 3a2518 573821 754f2c 967044'); LEATHER=Mat('1f1410 38241a 553823 74512f 95714a'); ROPE=Mat('4a3115 7d5a26 b0863c d8b361'); WEED=Mat('121a10 24341a 3c5226 5c7434 86964a'); MOUTH=Mat('3a0f12 6a1f1f 9a3b34 c8685a',bias=.1)
WHITE=Mat('6a6670 9a949a c8c2bc ece6d8 fffcf0',bias=.08)
AMBC=(255,170,60)
def rust(base,f=.16,t=.56,seed=0,to=RUST,ext=None):
    """paint worn through to rust in patches"""
    def p(l,q,n):
        v=fbm(q,f,seed); r=l+(noise(q,f*4,seed+5)-.5)*.10; m=v>t; e=(np.abs(v-t)<.022)
        r=np.where(e,r-.13,r); L=[(m,to)]; 
        if ext: r2,L2=ext(r,q,n); return r2,L+L2
        return r,L
    return base.w(p)
def weather(base,f=.2,amt=.12,seed=0): return base.w(lambda l,q,n:l+(fbm(q,f,seed)-.5)*amt*2)
def fur(ramp,k=.10,f=(1.2,.35,.9),seed=0,**kw): return Mat(ramp,pat=lambda l,q,n:l+(noise(q*np.array(f),1.,seed)-.5)*2*k,**kw)
def rock(ramp,**kw): return Mat(ramp,pat=lambda l,q,n:l+(fbm(q,.35,3)-.5)*.3,**kw)
def show(ims,out='scratch/s.png',z=4,cols=6,bg=(150,160,150)):
    ims=[Image.fromarray(i) if isinstance(i,np.ndarray) else i for i in ims]; w=max(i.width for i in ims); h=max(i.height for i in ims); r=-(-len(ims)//cols); W=Image.new('RGB',(w*z*min(cols,len(ims)),h*z*r),bg)
    for k,i in enumerate(ims): j=i.resize((i.width*z,i.height*z),0); W.paste(j,(k%cols*w*z,k//cols*h*z),j)
    W.save(out); return W.size
