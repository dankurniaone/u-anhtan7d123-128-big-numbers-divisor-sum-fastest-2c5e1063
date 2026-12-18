import os
from math import*;del pow
P=b'\2\3\5\7\13\15\21\23\27\35\37%)+/'
F={}
def m(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P[:12]:
  x=pow(a,d,n)
  if 1<x<n-1:
   for _ in range(s-1):
    x=x*x%n
    if x==n-1:break
   else:return 1
def h(n):
 c=1
 while 1:
  y=2;r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    s=y
    for _ in range(min(256,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=256
   r*=2
  if g==n:
   g=1
   while g<2:s=(s*s+c)%n;g=gcd(x-s,n)
  if g-n:return g
  c+=1
def a(n):
 for p in P:
  while n%p<1:F[p]=F.get(p,0)+1;n//=p
 if n>1:
  r=isqrt(n)
  if r*r==n:a(r);a(r)
  elif m(n):d=h(n);a(d);a(n//d)
  else:F[n]=F.get(n,0)+1
i=os.getenv("MAKEFUN_INPUT_DIR","/input");o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
w=os.listdir(i)[0]
_,*v=map(int,open(i+"/"+w).read().split())
C={};L=[]
for x in v:
 if x not in C:F.clear();a(x);C[x]=str(prod((p**-~e-1)//~-p for p,e in F.items()))
 L.append(C[x])
open(o+"/"+w[:-2]+"out","w").write("\n".join(L))
