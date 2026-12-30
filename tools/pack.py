import numpy as np,json,glob,os,struct
out=b'';idx={}
for f in sorted(glob.glob('/home/claude/bl/'+{'home':'mdl2','wear':'mdl3','market':'mdl4','rides':'mdl5'}.get((__import__('sys').argv+[''])[1],'mdl')+'/*.npz')):
    n=os.path.basename(f)[:-4];d=np.load(f);V,N,C,I=d['V'],d['N'],d['C'],d['I'];s=float(np.abs(V).max())
    V=V.copy();o=np.lexsort((V[:,1],V[:,0],V[:,2])) if False else np.arange(len(V));p=np.zeros((len(V),4),'<i2');p[:,:3]=np.round(V/s*4095)*8;nn=np.zeros((len(V),4),'i1');nn[:,:3]=np.round(N/np.linalg.norm(N,axis=1,keepdims=True).clip(1e-6)*127);c=np.zeros((len(V),4),'<u2');c[:,:3]=(np.round(np.clip(C,0,1)**(1/2.2)*255)/255)**2.2*65535
    ix=I.astype('<u4' if len(V)>65535 else '<u2').ravel();b=p.tobytes()+nn.tobytes()+c.tobytes()+ix.tobytes();b+=b'\0'*(-len(b)%4);idx[n]=[len(out),len(V),len(ix),s];out+=b
h=json.dumps(idx,separators=(',',':')).encode();h+=b' '*(-len(h)%4);import gzip
z=gzip.compress(struct.pack('<I',len(h))+h+out,9);open('/home/claude/bereishit-reading-game/assets/'+((__import__('sys').argv+['models'])[1])+'.dat','wb').write(z);print(len(out)//1024,'KB ->',len(z)//1024)
