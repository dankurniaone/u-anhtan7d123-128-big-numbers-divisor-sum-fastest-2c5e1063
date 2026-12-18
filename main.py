import os
from math import gcd,isqrt,prod
P=2,3,5,7,11,13,17,19,23,29,31,37,41,43,47
F={}
def prime(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P[:12]:
  x=pow(a,d,n)
  if 1<x<n-1:
   for _ in range(s-1):
    x=x*x%n
    if x==n-1:break
   else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=2;r=q=g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    s=y
    for _ in range(min(256,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=256
   r*=2
  if g==n:
   g=1
   while g==1:s=(s*s+c)%n;g=gcd(x-s,n)
  if g<n:return g
  c+=1
def add(n):
 for p in P:
  while n%p==0:F[p]=F.get(p,0)+1;n//=p
 if n>1:
  r=isqrt(n)
  if r*r==n:add(r);add(r)
  elif prime(n):F[n]=F.get(n,0)+1
  else:d=rho(n);add(d);add(n//d)
i=os.getenv("MAKEFUN_INPUT_DIR","/input");o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
name=os.listdir(i)[0]
nums=map(int,open(i+"/"+name).read().split());next(nums)
cache={};lines=[]
for x in nums:
 if x not in cache:
  F.clear();add(x)
  cache[x]=prod((p**(e+1)-1)//(p-1) for p,e in F.items())
 lines.append(cache[x])
open(o+"/"+name[:-2]+"out","w").write("\n".join(map(str,lines)))
