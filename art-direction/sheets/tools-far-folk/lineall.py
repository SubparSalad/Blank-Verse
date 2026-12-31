import sys,json; from PIL import Image,ImageDraw,ImageFont
sys.path[:0]=['scratch/w/folk']; import lineup
lineup.line(sys.argv[1],sys.argv[2],[s+':Stand down:0' for s in sys.argv[3].split(',')],k=3,per=int(sys.argv[4]) if len(sys.argv)>4 else 8)
