"""heads only, much enlarged: python3 heads.py yaw cast2:baker,smith ..."""
import sys,importlib; from folk import *; from moves import *; from PIL import Image
pairs=[(m,n) for a in sys.argv[2:] for m,ns in [a.split(':')] for n in ns.split(',')]; W=Image.new('RGB',(240*min(8,len(pairs)),240*((len(pairs)+7)//8)),(190,182,166))
for i,(m,n) in enumerate(pairs):
    ch=importlib.import_module(m).CAST[n]; a=Image.fromarray(render_fig(ch,stand(float(sys.argv[1]),ch)[0])); y=a.getbbox()[1]; x=70; a=a.crop((x-19,y-1,x+21,y+39)).resize((240,240),0); W.paste(a,((i%8)*240,(i//8)*240),a)
W.save('scratch/w/out/heads.png')
