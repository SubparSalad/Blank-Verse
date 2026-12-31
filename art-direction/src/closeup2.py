"""The same battle without the interface, twice as large, the camera following him: game speed, then a quarter of it."""
import sys; sys.argv=['x']; sys.path.insert(0,'scratch/w/src'); import battle2_plain as B, numpy as np, subprocess
from battle2_plain import *
from scipy.ndimage import gaussian_filter1d as gf
if __name__=='__main__':
    B.setup(); n=len(B.TL); keys=sorted({B.shown(i) for i in range(n)})
    with Pool(4) as p: B.POSE=dict(p.map(B.pose,keys))
    with Pool(4) as p: V=[np.frombuffer(b,'uint8').reshape(720,1280,3)[::2,::2] for b in p.imap(B.frame,range(n),4)]
    hx=np.array([(e['mx']-e['q']['P'][0] if e['flip'] else e['q']['P'][0])*M.SC for e in B.TL]); cx=np.clip(gf(hx+25,14),160,480); np.save(P+'hd/plain.npy',np.array(V,'uint8'))
    lab={t:ui_hd.render(f'<text x="32" y="60" font-family="Aleg" font-weight="700" font-size="34" fill="#fff8e6" stroke="#43261f" stroke-width="7" paint-order="stroke">{t}</text>','lab')[:90,:330] for t in('Game speed','Quarter speed')}
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','60','-i','-','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',P+'hd/caz_closeup2.mp4'],stdin=subprocess.PIPE)
    for t_,r in(('Game speed',1),('Quarter speed',4)):
        l=lab[t_]
        for i in range(n):
            x=int(round(cx[i]*4))-640; f=V[i][140:320]; f=np.repeat(np.repeat(f,4,0),4,1)[:,x:x+1280].astype('float32')/255; f[:90,:330]=f[:90,:330]*(1-l[...,3:])+l[...,:3]*l[...,3:]; b=(f*255+.5).astype('uint8').tobytes()
            for _ in range(r): ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
