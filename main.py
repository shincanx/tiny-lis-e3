import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
s=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):i=bisect_left(t,x:=next(a));t[i:i+1]=x,
 s+=f'{len(t)}\n'
open('/output/'+f[:-2]+'out','w').write(s)
