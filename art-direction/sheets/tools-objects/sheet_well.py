from doors import *; from book import *
W=[k*14/12.8 for k in range(4)]   # one full ripple cycle in four drawings
def loop(**k): return [dict(t=t,sway=s,**k) for t,s in zip(W,(0,4,0,-4))]
NM={-32:'turned left',32:'turned right'}
rows=[('Asleep',[dict(lamp=0,t=t) for t in W],'30 30 30 30'),
 ('Waiting',loop(lamp=1,glow=0),'22 16 22 16'),
 ('You come near',loop(lamp=1,glow=1),'16 12 16 12'),
 ('Telling it your day',[dict(glow=2,studs=n,t=W[n%4]) for n in range(9)],'10 10 10 10 10 10 10 10 24'),
 ('It has it',[dict(glow=2,studs=8,t=W[0],sway=6),dict(glow=1,studs=8,t=W[1],sway=-4),dict(glow=2,studs=8,t=W[2],sway=2),dict(glow=1,studs=0,t=W[3])],'12 12 12 held'),
 ('A dry well',[dict(cold=1,lamp=0)],'held')]
for y in(-32,32): rows+=[(f'Waiting, {NM[y]}',[dict(lamp=1)],'held',y),(f'A dry well, {NM[y]}',[dict(cold=1,lamp=0)],'held',y)]
ITEMS=[dict(key='save-well',name='Save well',what='tell it about your day and it keeps it. A stud lights for each thing you tell',fn=well,rows=rows,solid=[62,46],film=['Asleep','Waiting','You come near','Telling it your day','It has it'],loops={'Waiting':2,'You come near':2})]
if __name__=='__main__':
    laid=page('well','The save well','# drawings. Its lamp burns when it can listen. Caz stands beside it for size. Times are in sixtieths of a second.',ITEMS,big=((240,220),(120,48))); film('well_moving',laid,8,W=320,H=240,k=4)
