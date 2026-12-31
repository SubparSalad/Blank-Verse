import sys,importlib; m=importlib.import_module(sys.argv[1]); ys=[int(v) for v in sys.argv[2].split(',')]; k=int(sys.argv[3]); 
m.view([m.shot(m.turn(m.STAND,y)) for y in ys],len(ys),k,crop=tuple(int(v) for v in sys.argv[4].split(',')) if len(sys.argv)>4 else None)
