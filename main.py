import os
from bisect import*
i=os.listdir('/input')[0]
n=iter(map(int,open('/input/'+i).read().split()))
o=[]
for _ in[0]*next(n):
 d=[]
 for x in[next(n)for _ in[0]*next(n)]:
  j=bisect_left(d,x);d[j:j+1]=x,
 o+=len(d),
print(*o,sep='\n',file=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+i[:-3]+'.out','w'))
