import glob
f=glob.glob('/input/*')[0];d=open(f).read().split();i=1;O=[]
for _ in' '*int(d[0]):
 R,C=map(int,d[i:i+2]);W=C+1;g='#'*W+'#'.join(d[i+2:i+2+R])+'#'*W;i+=2+R
 D={g.index('S'):0};q=[*D]
 for p in q:
  for n in p+1,p-1,p+W,p-W:
   if'#'!=g[n]and n not in D:D[n]=D[p]+1;q+=n,
 O+=str(D.get(g.index('E'),-1)),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(O))