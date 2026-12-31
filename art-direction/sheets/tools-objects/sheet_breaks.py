from breaks import *; from book import *
T_=(.05,.13,.25,.42,.62,.82); J=[dict(jolt=v) for v in(1,-.7,.35,0)]
def rows(plain_only=False):
    out=[]
    for tag,b in(('',0),) if plain_only else (('',0),(', with something inside',1)):
        out+=[(f'Standing{tag}',[dict(brass=b)],'held'),(f'Bumped{tag}',[dict(j,brass=b) for j in J],'4 4 4 held'),(f'Breaking{tag}',[dict(t=v,brass=b) for v in T_],'5 4 4 5 5 6'),(f'In pieces{tag}',[dict(t=1,brass=b)],'held')]
    return out
FILM=['Standing','Bumped','Breaking','In pieces','Full','Tipping over','Spilt']
def I(key,name,what,fn,r,solid): return dict(key=key,name=name,what=what,fn=fn,rows=r,solid=solid,film=FILM,loops={'Standing':2,'Full':2})
bk=[('Full',[dict()],'held'),('Bumped',J,'4 4 4 held'),('Tipping over',[dict(t=v) for v in(.1,.25,.4,.55,.72,.88)],'5 5 5 5 6 6'),('Spilt',[dict(t=1)],'held'),('Empty',[dict(full=0)],'held')]
ITEMS=[I('break-pot','Clay pot','one knock and it goes',pot,rows(),[24,24]),
 I('break-jar','Tall jar','the lid flies first',jar,rows(),[26,26]),
 I('break-crate','Crate','planks everywhere',crate,rows(),[28,28]),
 I('break-barrel','Barrel','staves drop and the hoops roll off',barrel,rows(),[29,29]),
 I('spill-basket','Fruit basket','it does not break, it spills',basket,bk,[26,26])]
if __name__=='__main__':
    laid=page('breaks','Pots, jars, crates and barrels','# drawings. Plain ones are there to break. A brass band or brass corners means something is inside. Caz stands beside them for size. Times are in sixtieths of a second.',ITEMS,big=((240,200),(120,50))); film('breaks_moving',laid,6,W=960,H=400)
