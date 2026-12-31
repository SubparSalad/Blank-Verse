"""heads from the side and three quarters, enlarged: python3 faces.py cast2 baker,smith"""
import sys,importlib; from folk import *; from moves import *; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
pairs=[(m,n) for a in sys.argv[1:] for m,ns in [a.split(':')] for n in ns.split(',')]; k=5; B=(35,26,105,150)
W=Image.new('RGB',(70*k*0+ (70*3)*4*len(pairs)//2,124*4*2),(190,182,166)); 
for i,(m,n) in enumerate(pairs):
    ch=importlib.import_module(m).CAST[n]; 
    for j,y in enumerate((90,12,55)): a=Image.fromarray(render_fig(ch,stand(y,ch)[0])).crop(B).resize((280,496),0); half=(len(pairs)+1)//2; W.paste(a,((i%half)*840+j*280,(i//half)*496),a)
W.save('scratch/w/out/faces.png'); print(W.size)
