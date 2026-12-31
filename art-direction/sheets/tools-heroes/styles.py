"""shared command line for the styles: 'python3 zen_styles.py 2 0 6 3 6' previews rows, 'make 2' writes the sheet, 'test' draws the three Ready poses as black shapes"""
import sys,out,numpy as np
from PIL import Image
def main(slug,name,shot,ST,colour,first):
    a=sys.argv[1:]
    if a[0]=='make':
        n=int(a[1]); t_,rows=ST[n]; out.make(shot,rows,f'scratch/w/s3/out/{slug}-style-{n}',[(f'{name}, style {n}: {t_}',range(len(rows)))],colour); return
    if a[0]=='test':
        R=[next(r for r in rows if r[0].startswith('Ready'))[1][0] for rows in(first,ST[2][1],ST[3][1])]; I=[shot(p) for p in R]; W=Image.new('RGB',(192*3*3,168*2*3),(236,226,200))
        for i,m in enumerate(I):
            k=Image.fromarray(m).resize((576,504),0); W.paste(k,(i*576,0),k); b=np.zeros_like(m); b[...,3]=m[...,3]; b[...,:3]=(24,18,26); k=Image.fromarray(b).resize((576,504),0); W.paste(k,(i*576,504),k)
        W.save('scratch/w/h/v.png'); return
    out.preview(shot,ST[int(a[0])][1][int(a[1]):int(a[2])],int(a[3]),int(a[4]),(6,6,190,166))
