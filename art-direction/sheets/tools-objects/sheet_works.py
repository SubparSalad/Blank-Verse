from works import *; from book import *
NM={-32:'turned left',32:'turned right'}
def T_(rows,names): return rows+[(f'{r[0]}, {NM[y]}',r[1][:1],'held',y) for y in(-32,32) for r in rows if r[0] in names]
def E(a,**k): return [dict(a=v,**k) for v in a]
lever_rows=[('Left',[dict(a=-1)],'held'),('Pulled across',[dict(a=-1,jolt=.6),*E((-.5,.2,.85,1.14,1))],'6 4 4 4 6 held'),('Right',[dict(a=1)],'held'),('Pulled back',[dict(a=1,jolt=-.6),*E((.5,-.2,-.85,-1.14,-1))],'6 4 4 4 6 held'),('Stuck',[dict(lamp=0,jolt=v) for v in(1,-1,.5,0)],'4 4 4 20'),('Handle missing',[dict(bare=1)],'held')]
wheel_rows=[('Still',[dict()],'held'),('Turning',[dict(turn=i*45) for i in range(8)],'6 6 6 6 6 6 6 6'),('Jammed',[dict(lamp=0,jolt=1,turn=10),dict(lamp=0,jolt=-1,turn=-5),dict(lamp=0)],'4 4 18')]
plate_rows=[('Up',[dict()],'held'),('Stepped on',[dict(d=.5),dict(d=1),dict(d=.92),dict(d=1,lit=1)],'4 4 4 held'),('Held down',[dict(d=1,lit=1)],'held'),('Comes back up',[dict(d=.55),dict(d=.15),dict(d=-.1),dict(d=0)],'5 5 5 held')]
lift_rows=[('Waiting',[dict()],'held'),('You step on',[dict(dip=1.6),dict(dip=-.7),dict()],'6 6 held'),('Lever pulled',[dict(a=.45),dict(a=1,dip=.6),dict(a=1)],'5 8 held'),('Travelling',[dict(a=1,ph=k*5.8/4,dip=v) for k,v in enumerate((.5,0,-.5,0))],'5 5 5 5'),('Arrives',[dict(a=1,dip=2.2),dict(a=1,dip=-1.1),dict(a=1,dip=.5),dict(a=1)],'5 5 6 held'),('Broken',[dict(broke=1)],'held')]
def br(s):
    B=lambda **k: dict(s=s,**k)
    return [('Up',[B()],'held'),('Let down',[B(o=v) for v in(.1,.3,.55,.8,1.0,.95,1)],'8 7 6 5 6 6 held'),('Down',[B(o=1)],'held'),('Hauled up',[B(o=v) for v in(.88,.72,.55,.37,.18,0)],'8 8 8 8 8 held'),('Stuck halfway',[B(o=.45,lamp=0,jolt=v) for v in(2,-2,0)],'5 5 24')]
def push(d):
    return [('Resting',[dict()],'held'),
     ('Shoved',[dict(tilt=-d*v,jolt=d*j) for v,j in((2,0),(4,.6),(1.5,1),(0,0))],'6 6 6 held'),
     ('Sliding',[dict(tilt=-d*v,jolt=d*j) for v,j in((2.5,.8),(1.4,-.3),(2.5,.2),(1.4,-.8))],'6 6 6 6')]
block_rows=[push(1)[0]]+[(f'{n} {w}',p,t) for d,w in((1,'to the right'),(-1,'to the left')) for n,p,t in push(d)[1:]]+[('Clicks into place',[dict(frame_=1),dict(frame_=1,sink=3),dict(frame_=1,sink=5,lit=1),dict(frame_=1,sink=4,lit=1)],'6 6 8 held'),('Set',[dict(frame_=1,sink=4,lit=1)],'held'),('Its place, empty',[dict(frame_=2)],'held')]
FILM=['Left','Pulled across','Right','Pulled back','Still','Turning','Up','Stepped on','Held down','Comes back up','Waiting','You step on','Lever pulled','Travelling','Arrives','Let down','Down','Hauled up','Resting','Shoved to the right','Sliding to the right','Clicks into place','Set']
def I(key,name,what,fn,rows,solid): return dict(key=key,name=name,what=what,fn=fn,rows=rows,solid=solid,film=FILM,loops={'Turning':2,'Travelling':3,'Sliding to the right':2})
ITEMS=[I('lever','Floor lever','pull the brass knob',lever,T_(lever_rows,['Left','Right']),[42,26]),
 I('wheel','Winding wheel','for gates and water',wheel,T_(wheel_rows,['Still']),[26,26]),
 I('plate','Pressure plate','stand on it, or push a block onto it',plate,plate_rows,None),
 I('lift','Chain lift','step on, pull the lever',lift,lift_rows,None),
 I('bridge-left','Drawbridge, hinged on the left','the far end comes down to you',bridge,br(1),None),
 I('bridge-right','Drawbridge, hinged on the right','the same bridge the other way round',bridge,br(-1),None),
 I('block','Pushing block','a brass bar on the faces you can push',block,T_(block_rows,['Resting']),[46,46])]
if __name__=='__main__':
    laid=page('works','Levers, plates, lifts and bridges','# drawings. Brass is the part you touch. A lit stud or lamp means it will answer. Caz stands beside them for size. Times are in sixtieths of a second.',ITEMS,big=((300,240),(150,60))); film('works_moving',laid,9,W=960,H=480)
