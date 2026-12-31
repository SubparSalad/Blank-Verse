"""both sets of clothes side by side, in colour, in black, and small in grey"""
import zen_clothes2 as K, zen_acts as Z, zen, zen_styles as Y
from PIL import Image; import numpy as np
P=[dict((r[0],r[1]) for r in Z.TOWN)['Stand down'][0],Z.ready(0),Y.STYLE2[1][1][0],Y.STYLE3[1][1][0]]
W=Image.new('RGB',(1720,1290),(236,226,200)); y=0
for n,s in enumerate((zen.shot,K.shot)):
    for i,p in enumerate(P):
        a=s(p); im=Image.fromarray(a).crop((20,0,163,168)); big=im.resize((429,504),0); W.paste(big,(i*430,n*500-20),big)
        b=a.copy(); b[...,:3]=(24,18,26); bi=Image.fromarray(b).crop((20,0,163,168)).resize((143*3//2,252),0); W.paste(bi,(n*860+i*215,1010),bi)
W.save('scratch/w/s3/out/zenobia-clothes-2/two_sets_of_clothes.png')
g=Image.new('L',(600,170),200)
for n,s in enumerate((zen.shot,K.shot)):
    im=Image.fromarray(s(P[0])); g.paste(im.convert('L'),(n*150,0),im); h=im.resize((96,84),Image.BOX); g.paste(h.convert('L'),(320+n*100,60),h)
g.resize((1800,510),0).save('v.png')
