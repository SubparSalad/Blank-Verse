import sys
from PIL import Image
n=sys.argv[1:];im=[Image.open(f'scratch/shots/{x}.png').convert('RGB') for x in n];w,h=im[0].size;c=3 if len(im)>4 else 2
if w<640: im=[i.resize((w*2,h*2),0) for i in im];w*=2;h*=2
s=Image.new('RGB',(w*c,h*((len(im)+c-1)//c)))
for k,i in enumerate(im): s.paste(i,(k%c*w,k//c*h))
s.save('scratch/shots/sheet.png')
