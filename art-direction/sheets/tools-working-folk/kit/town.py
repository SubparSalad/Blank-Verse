"""People walking and working in the approved town painting, at game size and speed: python3 town.py out.mp4 seconds"""
import json,subprocess,sys,numpy as np; from PIL import Image,ImageFilter,ImageDraw
ROOT='scratch/w/out/sheets/'
class Sp:
    def __init__(s,n): s.g=Image.open(ROOT+n+'/grid.png'); s.j=json.load(open(ROOT+n+'/grid.json')); s.r={r['name']:r for r in s.j['rows']}
    def at(s,row,t,flip=False):
        r=s.r[row]; ts=[60 if x in('hold','held') else int(x) for x in r['times'].split()]; t=t%sum(ts); i=0
        while t>=ts[i]: t-=ts[i]; i+=1
        a=s.g.crop((i*160,r['row']*152,i*160+160,r['row']*152+152)); return a.transpose(0) if flip else a
def bg(p='art-direction/source-art/bgtown.png'):
    b=Image.open(p).convert('RGB'); w,h=b.size; k=max(640/w,360/h); b=b.resize((round(w*k),round(h*k)),Image.LANCZOS); x=(b.width-640)//2; y=b.height-360; return b.crop((x,y,x+640,y+360)).convert('RGBA')
def put(L,sh,im,x,y,flip):
    ox=x-(90 if flip else 70); oy=y-(152-16); a=np.asarray(im); L.append((y,im,int(round(ox)),int(round(oy))))
    m=Image.fromarray(a[...,3]); m2=m.transform((230,180),Image.AFFINE,(1,-1.83,1.83*135,0,-3.33,135+3.33*135),Image.NEAREST); sh.paste(118,(int(round(ox)),int(round(oy))),m2); fx=x; ImageDraw.Draw(sh).ellipse((fx-13,y-4,fx+15,y+3),fill=120)
def frame_(B,actors,t):
    im=B.copy(); L=[]; sh=Image.new('L',(640,360),0)
    for sp,fn in actors: row,x,y,fl=fn(t); put(L,sh,sp.at(row,t,fl),x,y,fl)
    im=Image.composite(Image.new('RGBA',im.size,(44,26,52,255)),im,sh.filter(ImageFilter.GaussianBlur(.7)))
    for y,a,ox,oy in sorted(L,key=lambda q:q[0]): im.alpha_composite(a,(max(0,ox),max(0,oy)),(max(0,-ox),max(0,-oy)))
    return im
def film(actors,out,secs=8,fps=30,still=None,B=None):
    B=B or bg(); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r',str(fps),'-i','-','-pix_fmt','yuv420p','-crf','16','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(secs*fps)): p.stdin.write(frame_(B,actors,i*60//fps).convert('RGB').resize((1280,720),0).tobytes())
    p.stdin.close(); p.wait()
    if still is not None: frame_(B,actors,still).convert('RGB').resize((1280,720),0).save(out.replace('.mp4','.png'))
def go(x0,y,v,x1=None):   # walk across and come back
    def f(t):
        s=t/60*v; W=abs(x1-x0); u=s%(2*W); back=u>W; x=x0+(u if not back else 2*W-u)*(1 if x1>x0 else -1); return 'Walk side',x,y,back^(x1<x0)
    return f
def seq(x,y,*steps,flip=False):
    tot=sum(d for _,d in steps)
    def f(t):
        u=t%tot
        for r,d in steps:
            if u<d: return r,x,y,flip
            u-=d
    return f
if __name__=='__main__':
    S={n:Sp(n) for n in('gran_grizzel','lars','wyn','marl','old_perrin','tam','nan')}
    A=[(S['gran_grizzel'],seq(120,300,('More soup: stirring',240),('Hears what suits her',90),('Serving',68*2))),(S['lars'],lambda t:('Carries a sack',200+t/60*24,262,False)),(S['old_perrin'],seq(520,318,('Talk',84),('Has an opinion',80),('Stand side',66),flip=True)),
       (S['tam'],seq(300,322,('Skip Crab',112),('I’m a crane!',138),('Cheer',64))),(S['nan'],seq(385,300,('Skipping: Seven went down',270),('Laugh',60))),(S['marl'],seq(585,286,('Serves',72*2),('Wipes his hands',96),flip=True)),(S['wyn'],go(180,340,34,460))]
    film(A,'scratch/w/out/yard.mp4',float(sys.argv[1]) if len(sys.argv)>1 else 6,still=100)
