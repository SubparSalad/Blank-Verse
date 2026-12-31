# sims.sh N fight...: like sim.sh but four at a time across all fights, one line per fight
cd .; N=$1; shift
for f in "$@"; do for i in $(seq $N); do echo $f; done; done | xargs -P4 -I{} sh -c 'timeout 30 ~/godotengine/godot/bin/godot.linuxbsd.template_debug.x86_64 --headless --path game -- "bot=fight:{}" 2>&1 | grep "^FIGHT\|SCRIPT ERR"' > scratch/sims.txt
python3 - <<'P'
import re,collections
D=collections.OrderedDict();err=set()
for l in open('scratch/sims.txt'):
    if 'ERR' in l: err.add(l[:200]);continue
    k=re.search(r'FIGHT (.*? vs \S+):',l)
    if not k: err.add(l[:200]);continue
    D.setdefault(k[1],[]).append(l)
for k,L in D.items():
    w=[l for l in L if ': WIN' in l];t=[float(re.search(r'in ([\d.]+)s',l)[1]) for l in w]
    hp=[sum(h)/len(h) for h in (eval(re.search(r'hp (\[.*\])',l)[1]) for l in w)]
    print(f"{k:48} win {len(w)}/{len(L)} t {sum(t)/max(1,len(t)):.0f} max {max(t or [0]):.0f} hp {sum(hp)/max(1,len(hp)):.0f}")
print(*list(err)[:5])
P
