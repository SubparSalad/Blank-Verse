"""checks saved sheets: clipped or empty drawings, feet that jump in stand and walk rows. python3 check.py slug ..."""
import sys,json; from PIL import Image
D='art-direction/sheets/'; bad=0; total=0
for s in sys.argv[1:]:
    j=json.load(open(D+s+'/grid.json')); g=Image.open(D+s+'/grid.png').convert('RGBA')
    for r in j['rows']:
        low=[]; 
        for i in range(r['frames']):
            total+=1; b=g.crop((i*160,r['row']*152,i*160+160,r['row']*152+152)).getbbox()
            if not b: print(s,r['name'],i,'EMPTY'); bad+=1; continue
            if b[0]<=0 or b[1]<=0 or b[2]>=160 or b[3]>=152: print(s,r['name'],i,'TOUCHES EDGE',b); bad+=1
            low.append(b[3])
        lim=2 if r['name'].startswith('Stand') else 6 if r['name'].startswith('Walk') else None
        if lim and max(low)-min(low)>lim: print(s,r['name'],'feet jump',low); bad+=1
print(len(sys.argv)-1,'sheets',total,'drawings',bad,'flags')
