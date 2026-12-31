import sys; from PIL import Image
o=sys.argv[1]; I=[Image.open(f'scratch/w/out/sheets/{n}/sheet.png').convert('RGB') for n in sys.argv[2:]]
c=Image.new('RGB',(1960,sum(i.height for i in I))); y=0
for i in I: c.paste(i,(0,y)); y+=i.height
c.save(f'scratch/w/out/{o}.png')
