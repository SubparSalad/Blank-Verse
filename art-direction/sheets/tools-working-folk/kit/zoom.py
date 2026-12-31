import sys; from PIL import Image
def z(d,files,out='scratch/w/out/z.png',k=7,box=(25,45,125,146)):
    W=Image.new('RGB',((box[2]-box[0])*k*len(files),(box[3]-box[1])*k),(150,146,136))
    for i,f in enumerate(files): a=Image.open(f'{d}/frames/{f}.png').crop(box); a=a.resize((a.width*k,a.height*k),0); W.paste(a,(i*a.width,0),a)
    W.save(out)
if __name__=='__main__': z(sys.argv[1],sys.argv[2].split(','),k=int(sys.argv[3]) if len(sys.argv)>3 else 7)
