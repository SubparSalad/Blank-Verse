import sys,importlib,out; m=importlib.import_module(sys.argv[1]); R=[r[1] for r in getattr(m,sys.argv[2])]
out.preview(m.shot,[('z',[R[int(a.split('.')[0])][int(a.split('.')[1])-1] for a in sys.argv[3].split(',')],'')],int(sys.argv[5]),int(sys.argv[4]),tuple(int(v) for v in sys.argv[6].split(',')) if len(sys.argv)>6 else (6,6,190,166))
