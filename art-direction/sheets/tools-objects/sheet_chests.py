from chests import *; from book import *
op=lambda **k:[dict(jolt=-.8,sway=6,**k),dict(o=.10,sway=-10,**k),dict(o=.45,lamp=.5,sway=-16,**k),dict(o=.82,lamp=.5,sway=10,**k),dict(o=1.05,lamp=0,sway=6,**k),dict(o=1,lamp=0,**k)]
OT='7 5 5 5 6 held'
def std(k={},extra=[],lampidle=True):
    I0=[dict(sway=s,**k) for s in(0,5,0,-5)] if lampidle else [dict(**k)]
    R=[('Shut',I0,'22 16 22 16' if lampidle else 'held'),('Opening',op(**k),OT),('Empty',[dict(o=1,lamp=0,full=0,**k)],'held')]+extra
    for nm,y in(('turned left',-32),('turned right',32)): R+=[(f'Shut, {nm}',[dict(**k)],'held',y),(f'Opening, {nm}',op(**k)[1:],OT[2:],y),(f'Empty, {nm}',[dict(o=1,lamp=0,full=0,**k)],'held',y)]
    return R
def spin(): return [dict(turn=0),dict(turn=30,jolt=.5),dict(turn=75),dict(turn=120,jolt=-.4),dict(turn=165),dict(o=.18,turn=165),dict(o=.55,turn=165,lamp=.5),dict(o=.9,turn=165,lamp=.5),dict(o=1.04,turn=165,lamp=0),dict(o=1,turn=165,lamp=0)]
def loc():
    R=[('Shut',[{}],'held'),('Opening',spin(),'8 5 5 5 9 5 5 5 6 held'),('Empty',[dict(o=1,turn=165,lamp=0,full=0)],'held')]
    for nm,y in(('turned left',-32),('turned right',32)): R+=[(f'Shut, {nm}',[{}],'held',y),(f'Opening, {nm}',spin()[4:],'9 5 5 5 6 held',y),(f'Empty, {nm}',[dict(o=1,turn=165,lamp=0,full=0)],'held',y)]
    return R
FILM=['Shut','Opening','Empty']; LP={'Shut':1}
IT=[dict(key='chest-trunk',name="Traveller’s trunk",what='the common chest. Locked, it rattles its chain',fn=trunk,solid=[44,28],rows=std(extra=[('Locked',[dict(lock=1)],'held'),('Rattles',[dict(lock=1,jolt=1.4,sway=14),dict(lock=1,jolt=-1.4,sway=-14),dict(lock=1,jolt=.7,sway=8),dict(lock=1)],'4 4 4 12')])),
 dict(key='chest-wreck',name='Wreck strongbox',what='shore, sea caves and ships',fn=wreck,solid=[40,26],rows=std()),
 dict(key='chest-domed',name='Domed coffer',what='old stone places. The copper cover tips back on its arm',fn=domed,solid=[36,36],rows=std(lampidle=False)),
 dict(key='chest-lamp',name='Lamp casket',what='old ruins with light in them. The glass leaves fold down',fn=lampcase,solid=[28,28],rows=std(lampidle=False)),
 dict(key='chest-grand',name='Grand coffer',what='the best finds. It opens in two leaves',fn=grand,solid=[52,30],rows=std()),
 dict(key='chest-tin',name='Biscuit tin',what='the small one, for kitchens and shelves',fn=tin,solid=[22,22],rows=[r for r in std(lampidle=False)[:3]]),
 dict(key='chest-locker',name='Old locker',what='old machines. The wheel turns, then the door swings',fn=locker,solid=[36,24],rows=loc()),
 dict(key='chest-held',name='Held trunk',what='stopped in amber. Once freed it is an ordinary trunk',fn=held,solid=[52,36],rows=[('Held',[{}],'held'),('Struck',[dict(crack=1,jolt=1),dict(crack=1,jolt=-1),dict(crack=1)],'4 4 held'),('Breaking free',[dict(crack=1,jolt=1),dict(crack=2),dict(crack=3),dict(crack=4)],'5 6 7 held'),('Held, turned left',[{}],'held',-32),('Held, turned right',[{}],'held',32)])]
for it in IT: it['film']=['Shut','Opening','Empty','Held','Struck','Breaking free']; it['loops']={'Shut':1}
if __name__=='__main__':
    laid=page('chests','Treasure chests','# drawings. A burning lamp means there is still something inside; it goes out when the chest is empty. Caz stands beside them for size. Times are in sixtieths of a second.',IT); film('chests_moving',laid,7)
