import os
d,o=[os.getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f,=os.listdir(d)
n=open(d+'/'+f).read().split()[::-1].pop
F=open(o+'/'+f[:-2]+'out','w')
for _ in' '*int(n()):
 R=int(n());w=int(n())+1;g='#'*w+'#'.join(n()for _ in' '*R)+'#'*w;f=v={g.index('S')};e=g.index('E');d=0
 while f and e not in f:f={x+y for x in f for y in(1,-1,w,-w)if g[x+y]!='#'}-v;v|=f;d+=1
 print(d*(e in f)or-1,file=F)