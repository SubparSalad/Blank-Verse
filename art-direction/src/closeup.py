"""Caz alone, enlarged: run in place and axe chop, at game speed, then at a quarter of it."""
import sys; sys.argv=['x']; from battle_move import *
LAB={t:ui_hd.render(f'<text x="32" y="54" font-family="Aleg" font-weight="700" font-size="32" fill="#43261f">{t}</text>','lab') for t in('Game speed','Quarter speed')}
F={k:lit(np.repeat(np.repeat(v,2,0),2,1))[::2,::2] for k,v in RAW.items()}
CS=[('c0',18),('c1',6),('c2',8),('c3',3),('c4',3),('c5',17),('c6',7),('c7',6)]; CT=[k for k,n in CS for _ in range(n)]
def pic(t,label):
    a=np.ones((240,427,3))*np.array([.80,.74,.63]); a[:]*=(1.05-.18*np.mgrid[0:240,0:427][0]/240)[...,None]; g=208; a[g:]*=np.array([.86,.84,.84])
    for i in range(12):
        x=int((i*40-t*V)%480)-40; q=slice(max(0,x),max(0,min(195,x+14))); a[g+6:g+8,q]*=.72
    a[:,212:214]*=.8
    for k,x in((f'r{int(t//RT)%8}',58),(CT[int(t)%len(CT)],258)):
        f=F[k]; y0=g-AY; x0=x-AX; xa=max(0,x0); r=f[:240-y0,xa-x0:xa-x0+427-xa]; r=r.copy()
        if x<200: r[:,max(0,210-xa):]=0
        else: r[:,:max(0,216-xa)]=0
        m=r[...,3:]; w=a[y0:y0+r.shape[0],xa:xa+r.shape[1]]; w[:]=w*(1-m)+r[...,:3]*m
    o=np.ones((720,1280,3)); q=np.repeat(np.repeat(a,3,0),3,1)[:720,:1280]; o[:]=q[:,-1:]; o[:,:q.shape[1]]=q; l=LAB[label][:70,:300]; o[:70,:300]=o[:70,:300]*(1-l[...,3:])+l[...,:3]*l[...,3:]; return img(o)
if __name__=='__main__':
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',P+'hd/caz_closeup.mp4'],stdin=subprocess.PIPE); n=len(CT)
    for t in range(n*4): ff.stdin.write(pic(t,'Game speed').tobytes())
    for t in range(n*4): ff.stdin.write(pic(t/4,'Quarter speed').tobytes())
    ff.stdin.close(); ff.wait(); pic(33,'Game speed').save(P+'cz2.png')
    from caz_anim import strip
    strip([F[f'r{i}'] for i in range(8)]+[F[f'c{i}'] for i in range(8)],8,1,(.80,.74,.63)).save(P+'hd/caz_frames.png')
