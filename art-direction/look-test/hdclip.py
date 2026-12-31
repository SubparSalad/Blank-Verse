"""Approved look beside the smoother look: one picture and one clip."""
import os; os.environ['OMP_NUM_THREADS']='1'
from smooth import *; from caz_acts import *; from multiprocessing import Pool; from PIL import ImageFont; import subprocess,time
R={n:(p,t) for n,p,t,*_ in ROWS}; sp=Caz(); O='scratch/w/s3/out/'
SC=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); TX=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
SEQ=[('Ready',None),('Run',None),('Run',None),('Attack 1, chop',None),('Attack 3, rising spin',None),('Ready',None),('Victory',None)]
keys=[(n,i) for n in dict.fromkeys(s[0] for s in SEQ) for i in range(len(R[n][0]))]+[('Stand down',0)]
def one(k):
    p=R[k[0]][0][k[1]]; return hd(sp,p,4),shot(sp,p)
if __name__=='__main__':
    t0=time.time()
    with Pool(4) as P: F=dict(zip(keys,P.map(one,keys,chunksize=1)))
    print('drawings',len(keys),time.time()-t0); PAPER=(236,226,202)
    big=lambda k,s:Image.fromarray(F[k][1]).resize((160*s,152*s),0) ; sm=lambda k,s:Image.fromarray(F[k][0]) if s==4 else Image.fromarray(F[k][0]).resize((160*s,152*s),Image.BOX)
    # picture
    L=Image.new('RGB',(1920,1500),PAPER); d=ImageDraw.Draw(L)
    for r,(t,sub,f) in enumerate((('The approved look','Pixels, as on every sheet so far',big),('A smoother look','The same models and poses, drawn finer',sm))):
        y=20+r*740; d.text((40,y),t,font=SC(52),fill=(140,42,36)); d.text((40,y+58),sub,font=TX(28),fill=(110,80,62)); d.text((1500,y+20),'At game size',font=TX(26),fill=(110,80,62))
        for i,(k,x) in enumerate(((('Stand down',0),-110),(('Ready',0),330),(('Attack 1, chop',3),820))): im=f(k,4); L.paste(im,(x,y+120),im)
        for k,x,yy in((('Stand down',0),1390,60),(('Ready',0),1590,60),(('Attack 1, chop',3),1480,350)): im=f(k,2); L.paste(im,(x,y+yy),im)
        if r: d.line((40,745,1880,745),fill=(205,188,152),width=2)
    L.save(O+'caz_look_test.png')
    # clip
    TL=[]
    for n,_ in SEQ:
        ts=[int(''.join(c for c in t if c.isdigit())) for t in R[n][1].split()]; TL+=[((n,i),t) for i,t in enumerate(ts)]
    pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',O+'caz_look_test.mp4'],stdin=subprocess.PIPE); T=0
    for s,lab in((2,'at game size'),(4,'enlarged')):
        for k,t in TL:
            f=Image.new('RGB',(1280,720),PAPER); d=ImageDraw.Draw(f)
            for j,(tt,g) in enumerate((('The approved look',big),('A smoother look',sm))):
                d.text((640*j+40,20),tt,font=SC(38),fill=(140,42,36)); d.text((640*j+40,66),lab,font=TX(22),fill=(110,80,62)); im=g(k,s); f.paste(im,(640*j+(320-70*s if s==2 else 0),640-136*s),im)
            d.line((640,0,640,720),fill=(205,188,152),width=2); b=f.tobytes()
            for _ in range(t): pr.stdin.write(b)
            T+=t
    pr.stdin.close(); print('clip',pr.wait(),T/60,'s',time.time()-t0)
