"""Caz and Severine at the approved size and at about 75%, same battle, same painted beach. Figures are resampled from the large drawing, not shrunk from the game size."""
import scenes as sc; from scenes import *; from PIL import ImageFont
def battle_at(q):
    of=sc.fig
    sc.fig=lambda f,i,s,**k: of(f,i,s*(q if f!='crane' else 1),**k)
    # keep the axe head on the same spot as the hit: pull Caz's feet toward it
    try: src=open('scratch/w/src/scenes.py').read()
    finally: pass
    code=src[src.index('def battle(ui=True):'):src.index("if __name__==")]
    dx=int((806-640)*(1-q))//2*2
    code=code.replace('cz=(640,592)',f'cz=({640+dx},592)').replace('slash(a,686,460,96,196',f'slash(a,{806-int(120*q)},{552-int(92*q)},{int(96*q)},{int(196*q)}').replace('burst(a,bx,by,104)',f'burst(a,bx,by,{int(104*q)})')
    ns=dict(vars(sc)); ns['fig']=sc.fig; exec(code,ns); r=ns['battle'](True); sc.fig=of; return r
if __name__=='__main__':
    A=img(battle_at(1)); B=img(battle_at(.75)); A.save(P+'sk/size_100.png'); B.save(P+'sk/size_75.png')
    for n in (1,.75): print(n,'Caz px in world',of_h:=fig('cazb',1,.25*n,1).shape, 'ready', fig('cazb',0,.25*n,1).shape)
