from runlab import *
def fit(f,ref,scales): 
    out=[]
    for k in scales:
        t=np.stack([np.asarray(Image.fromarray(ref[...,i].astype('float32')).resize((round(ref.shape[1]*k),round(ref.shape[0]*k)),Image.BILINEAR)) for i in range(3)],-1); m=match(f,t); out.append((round(float(m[2]),3),round(float(k),2),m[0],m[1]))
    return sorted(out)[:3]
if __name__=='__main__':
    B=sheet('cazb'); R=sheet('cazrun'); g=R[155:195,295:345]
    print(fit(B[420:620,250:450],g,np.arange(1,1.7,.04)))
