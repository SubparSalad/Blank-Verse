import sys,importlib; m=importlib.import_module(sys.argv[1]); R=dict((n,P) for n,P,*_ in getattr(m,sys.argv[2])); L=[]
for a in sys.argv[3].split(','): n,i=a.rsplit('.',1); L.append([P for k,P in R.items() if k.startswith(n)][0][int(i)-1])
import out; out.preview(m.shot,[("z",L,"")],int(sys.argv[5]),int(sys.argv[4]),tuple(int(v) for v in sys.argv[6].split(',')) if len(sys.argv)>6 else (24,24,168,158))
