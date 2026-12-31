import sys,os,math,json
import spr,foes,port
from PIL import Image
from multiprocessing import Pool
OUT=os.path.expanduser('~/bv/game/art/')
def im(a): return a if isinstance(a,Image.Image) else Image.fromarray(a)
FP=['idle0','idle1','blink']+['walk%d'%i for i in range(6)]; EM=['nod','shake','jump','slump','laugh','point','cheer','hips','think','sit','kneel','lie','reach','shout']
BF=['idle0','idle1','run0','run1','run2','run3','run4','run5','back','a1','a2','a3','b1','b2','c1','c2','jump','fall','guard','hurt','kneel','cast0','cast1','win0','win1','down']
def field(k):
    P=spr.field_poses(k); S=Image.new('RGBA',(48*14,56*7))
    for r in range(5):
        for c,n in enumerate(FP): S.paste(im(spr.fdraw(k,P[n][0],r*math.pi/4,P[n][1])),(c*48,r*56))
    E=spr.emotes()
    for r,y in enumerate((.4,-.4+math.pi*0)):
        if r: break
        for c,n in enumerate(EM):
            q=E[n]; S.paste(im(spr.fdraw(k,q[0],y,q[1])),(c*48,5*56))
    for c,n in enumerate(EM):  # seen from the side
        q=E[n]; S.paste(im(spr.fdraw(k,q[0],math.pi/2*.9,q[1])),(c*48,6*56))
    S.save(OUT+'f_%s.png'%k); return k
def btl(a):
    k,look,kind,sc=a; B=spr.bat({'sword':'axe'}.get(kind,kind)); w,h=spr.BW,spr.BH; S=Image.new('RGBA',(w*7,h*4))
    for i,n in enumerate(BF):
        p,e=B[n] if n!='down' else ('down','shut')
        if kind=='sword' and p!='down' and p.get('wp'): p=dict(p); p['wp']=('sword',)+tuple(p['wp'][1:])
        S.paste(im(spr.bdraw(look,p,e,scale=sc)),(i%7*w,i//7*h))
    S.save(OUT+'b_%s.png'%k); return k
def foe(k):
    a=[im(foes.drawfoe(k,p)) for p in foes.PO]; w,h=a[0].size; S=Image.new('RGBA',(w*5,h)); [S.paste(x,(i*w,0)) for i,x in enumerate(a)]; S.save(OUT+'e_%s.png'%k); return k
def small(k):
    b,kw,sc=foes.F[k]; a=[]
    for p in('idle0','idle1'): c=foes.Canvas(80,72,40,64,sc*.56,1.0,.3); foes.BODY[b](c,p,**kw); a.append(im(c.out()))
    S=Image.new('RGBA',(160,72)); [S.paste(x,(i*80,0)) for i,x in enumerate(a)]; S.save(OUT+'g_%s.png'%k); return k
def por(k):
    a=[port.cut(k,e) for e in port.EX]; S=Image.new('RGBA',(384,80)); [S.paste(x,(i*64,0)) for i,x in enumerate(a)]; S.save(OUT+'p_%s.png'%k)
    H=Image.new('RGBA',(192,30))
    for i,x in enumerate(a):
        q=x.crop((6,2,58,54)); al=q.split()[3].resize((30,30),Image.BOX).point(lambda v:255 if v>110 else 0); q=q.convert('RGB').resize((30,30),Image.LANCZOS); q.putalpha(al); H.paste(q,(i*32+1,0))
    H.save(OUT+'h_%s.png'%k); return k
def job(j): return globals()[j[0]](j[1])
if __name__=='__main__':
    ks=list(spr.LOOK if hasattr(spr,'LOOK') else port.L); J=[]; w=sys.argv[1:] or ['f','b','e','p']
    if 'f' in w: J+=[('field',k) for k in ks]
    if 'b' in w: J+=[('btl',(k,k,spr.WPN[k],66)) for k in spr.WPN]+[('btl',(k,)+tuple(v)) for k,v in foes.HF.items()]
    if 'e' in w: J+=[('foe',k) for k in foes.F]
    if 'g' in w: J+=[('small',k) for k in foes.F]
    if 'p' in w: J+=[('por',k) for k in ks]
    with Pool(4) as p:
        for r in p.imap_unordered(job,J): pass
    print(len(J),'sheets')
