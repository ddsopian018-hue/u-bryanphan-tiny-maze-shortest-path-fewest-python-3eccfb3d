from glob import*
f,=glob('/input/*')
a=open(f).read().split()[1:];o=''
while a:
 r,c=map(int,a[:2]);g='#'.join(a[2:2+r])+'#'*-~c;a=a[2+r:];e=g.find('E');v=q={g.find('S')};d=0
 while q and e not in q:q={p+x for p in q for x in(1,-1,~c,-~c)if'#'<g[p+x]}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)