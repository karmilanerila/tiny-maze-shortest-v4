o=open
from os import*
g=getenv;chdir(g('MAKEFUN_INPUT_DIR'));n=listdir()[0];s=iter(o(n).read().split()[1:]);chdir(g('MAKEFUN_OUTPUT_DIR'));p=n[:-3]+'.out';o=o(p,'wb')
for r in s:
 C=int(next(s));w=C+1;g='#'.join(map(next,[s]*int(r)))+'#'*w;e=g.find('E')
 q=[g.find('S')];d={q[0]:0}
 for i in q:
  for j in(i-1,i+1,i-w,i+w):
   if g[j]!='#'and j not in d:d[j]=d[i]+1;q.append(j)
 o.write(f'{d.get(e,-1)}\n'.encode())
chmod(p,420)
