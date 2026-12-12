import os
from bisect import*
n=os.listdir("/input")[0]
a=list(map(int,open("/input/"+n).read().split()))
o="";i=1
while i<len(a):
 t=[]
 for x in a[i+1:i+a[i]+1]:
  j=bisect_left(t,x);t[j:j+1]=x,
 i+=a[i]+1;o+=str(len(t))+"\n"
open("/output/"+n[:-2]+"out","w").write(o)
