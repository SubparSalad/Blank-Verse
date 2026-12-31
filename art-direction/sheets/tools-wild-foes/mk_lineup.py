"""All finished wild foes in two rows: python3 mk_lineup.py -> out/finished.png"""
from wild import *
from lineup import lineup
from PIL import Image
A_=[('coneback','Coneback','forest'),('falsetwig','Falsetwig','forest'),('casque-runner','Casque Runner','forest'),('cairn-marmot','Cairn Marmot','mountain'),('scree-lynx','Scree Lynx','mountain')]
B_=[('kitetail','Kitetail','mountain'),('bellows-toad','Bellows Toad','swamp'),('marsh-romp','Marsh Romp','swamp'),('snagjaw','Snagjaw','swamp')]
o=sheet.OUT
lineup(o+'_a.png',A_,'Wild foes, forest and mountain')
lineup(o+'_b.png',B_,'Wild foes, mountain and swamp')
a,b=Image.open(o+'_a.png'),Image.open(o+'_b.png')
S=Image.new('RGB',(max(a.width,b.width),a.height+b.height),sheet.CREAM); S.paste(a,(0,0)); S.paste(b,(0,a.height)); S.save(o+'finished.png',optimize=True)
import os; os.remove(o+'_a.png'); os.remove(o+'_b.png'); print(S.size)
