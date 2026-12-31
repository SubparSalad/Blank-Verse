from doors import *; from book import *
V3=(-32,32); NM={-32:'turned left',32:'turned right'}
def turned(rows):
    out=list(rows)
    for y in V3:
        for r in rows:
            if r[0] in('Shut','Open'): out.append((f'{r[0]}, {NM[y]}',r[1][:1],'held',y))
    return out
def sw(**k): return [dict(sway=s,**k) for s in(0,5,0,-5)]
IDLE='22 16 22 16'
house_rows=[('Shut',sw(),IDLE),('Locked',[dict(lamp=0)],'held'),('Rattles',[dict(lamp=0,jolt=.9),dict(lamp=0,jolt=-.9),dict(lamp=0,jolt=.5),dict(lamp=0)],'4 4 4 12'),('Opening',[dict(o=v,sway=s) for v,s in((.08,6),(.3,-10),(.6,8),(.9,-5),(1,0))],'7 5 5 6 held'),('Open',[dict(o=1,sway=0)],'held'),('Boarded up',[dict(lamp=0,boards=3)],'held'),('Boards come down',[dict(lamp=0,boards=3,jolt=1),dict(lamp=0,boards=3,fall=.35),dict(lamp=0,boards=3,fall=1),dict(lamp=1)],'6 5 6 held')]
shop_rows=[('Shut',[dict()],'held'),('Opening, the bell rings',[dict(o=.1,ring=0),dict(o=.35,ring=30),dict(o=.6,ring=-26),dict(o=.85,ring=18),dict(o=1,ring=-12),dict(o=1,ring=6),dict(o=1,ring=0)],'6 5 6 6 6 7 held'),('Open',[dict(o=1)],'held'),('Shut for the night',[dict(lamp=0)],'held')]
inn_rows=[('Shut',sw(),IDLE),('Opening',[dict(o=v,sway=s) for v,s in((.08,5),(.3,-9),(.6,7),(.9,-4),(1,0))],'7 5 5 6 held'),('Open',[dict(o=1)],'held'),('Locked',[dict(lamp=0),dict(lamp=0,jolt=.8),dict(lamp=0,jolt=-.8),dict(lamp=0)],'30 4 4 20')]
slab_rows=[('Shut',[dict()],'held'),('Ready',[dict(lamp=2)],'held'),('Sinking',[dict(lamp=2,shake=1),dict(lamp=2,o=.12,shake=-1),dict(lamp=2,o=.3,shake=1),dict(lamp=2,o=.5,shake=-1),dict(lamp=2,o=.72,shake=.6),dict(o=.9),dict(o=1)],'8 6 6 6 6 8 held'),('Open',[dict(o=1)],'held')]
port_rows=[('Shut',[dict()],'held'),('Lifting',[dict(shake=.8),dict(o=.16,shake=-.8),dict(o=.34,shake=.8),dict(o=.52,shake=-.8),dict(o=.72),dict(o=.9,shake=.5),dict(o=.86),dict(o=.9)],'6 7 7 7 7 5 5 held'),('Dropping',[dict(o=.9),dict(o=.66),dict(o=.3),dict(),dict(o=.05),dict()],'5 4 3 6 5 held'),('Open',[dict(o=.9)],'held')]
garden_rows=[('Shut',[dict()],'held'),('Latch',[dict(jolt=.7),dict(jolt=-.7),dict()],'5 5 10'),('Swinging open',[dict(o=v) for v in(.1,.35,.65,.92,1.04,1)],'6 5 5 6 6 held'),('Open',[dict(o=1)],'held')]
hatch_rows=[('Shut',[dict()],'held'),('Unlocking',[dict(turn=v) for v in(20,55,95,140,180)],'6 6 6 6 8'),('Rolling away',[dict(turn=180,o=v) for v in(.06,.22,.45,.7,.92,1)],'8 6 6 6 6 held'),('Open',[dict(o=1)],'held'),('Dead',[dict(lamp=0)],'held')]
lamp_rows=[('No lamps lit',[dict(n=0)],'held'),('One lit',[dict(n=1)],'held'),('Two lit',[dict(n=2)],'held'),('Three lit, shudders',[dict(n=3,shake=1),dict(n=3,shake=-1),dict(n=3)],'6 6 24'),('Parting',[dict(n=3,o=v,shake=s) for v,s in((.1,.6),(.3,-.6),(.55,.6),(.8,0),(1,0))],'7 7 7 7 held'),('Open',[dict(n=3,o=1)],'held')]
scrap_rows=[('Shut',[dict()],'held'),('Tugged',[dict(jolt=.8),dict(jolt=-.8),dict()],'4 4 16'),('Going up',[dict(o=v,jolt=j) for v,j in((.06,.6),(.2,-.7),(.4,.7),(.62,-.6),(.82,.4),(.96,-.3),(.9,0))],'8 6 6 6 6 6 held'),('Open',[dict(o=.9)],'held')]
trap_rows=[('Shut',[dict()],'held'),('Rattles',[dict(jolt=.8),dict(jolt=-.8),dict()],'4 4 16'),('Opening',[dict(o=v) for v in(.12,.4,.72,1.04,1)],'7 6 6 6 held'),('Open',[dict(o=1)],'held')]
def I(key,name,what,fn,rows,solid,turn=True): return dict(key=key,name=name,what=what,fn=fn,rows=turned(rows) if turn else rows,solid=solid,film=['Shut','Locked','Opening','Opening, the bell rings','Open','Sinking','Lifting','Dropping','Swinging open','Unlocking','Rolling away','Parting','Three lit, shudders','Going up','Boards come down'],loops={'Shut':1})
ITEMS=[I('door-house','House door','the lamp burns when you can go in',house,house_rows,[52,16]),
 I('door-shop','Shop door','a little bell over it jumps when the door knocks it',shop,shop_rows,[52,16]),
 I('door-inn','Inn doors','two leaves and two lamps',inn,inn_rows,[80,20]),
 I('gate-garden','Garden gate','yards and orchards',garden,garden_rows,[52,8]),
 I('door-slab','Stone slab','dungeons. It sinks into the floor when the ring is pushed',slab,slab_rows,[80,18],False),
 I('gate-portcullis','Portcullis','forts and prisons. A chain and weight lift it',portcullis,port_rows,[88,18],False),
 I('door-hatch','Round hatch','old machine places. It unlocks, then rolls away behind the wall',hatch,hatch_rows,[90,18],False),
 I('door-lamps','Three lamp door','each lamp lit somewhere else shows here. With all three the leaves part',lampdoor,lamp_rows,[90,18],False),
 I('door-scrap','Salvage door','made of what the sea brought. A bucket of stones lifts it',scrap,scrap_rows,[60,10],False),
 I('door-trap','Trapdoor','cellars, lofts and the way down',trap,trap_rows,[50,40],False)]
if __name__=='__main__':
    laid=page('doors','Doors and gates','# drawings. The rule: a burning lamp means you can go in. Caz stands beside them for size. Times are in sixtieths of a second.',ITEMS,big=((240,220),(120,48))); film('doors_moving',laid,8,W=960,H=480)
