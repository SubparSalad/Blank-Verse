# sim.sh N fight... : win rate, mean length, hp left, holds
cd .; python3 tools/gdx.py code game/src; N=$1; shift
for f in "$@"; do for i in $(seq $N); do timeout 100 ~/godotengine/godot/bin/godot.linuxbsd.template_debug.x86_64 --headless --path game -- bot=fight:$f 2>&1 | grep 'FIGHT\|SCRIPT ERR' & [ $((i%4)) = 0 ] && wait; done > scratch/sim.$$; wait
python3 - "$f" scratch/sim.$$ <<'P'
import re,sys
t=open(sys.argv[2]).read().split('\n');w=[l for l in t if ': WIN' in l];n=[l for l in t if 'FIGHT' in l]
T=[float(re.search(r'in ([\d.]+)s',l)[1]) for l in w];H=[int(re.search(r'holds (\d+)',l)[1]) for l in w];R=[int(re.search(r'release (\d+)',l)[1]) for l in w];P=[sum(eval(l.split('hp ')[1]))/len(eval(l.split('hp ')[1])) for l in w]
m=lambda a:round(sum(a)/len(a),1) if a else None
print(f"{sys.argv[1]:44} win {len(w)}/{len(n)}  time {m(T)}  hp% {m(P)}  holds {m(H)}  release {m(R)}",*set(l for l in t if 'ERR' in l),*[l[-60:] for l in n if 'WIN' not in l][:2])
P
done
