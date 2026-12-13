from glob import*
f,=glob('/input/*')
p=open(f).read().split().pop
o=open('/output'+f[6:-2]+'out','w')
for _ in[0]*int(p(0)):
 R=int(p(0));w=int(p(0))+1;g='#'.join(map(p,[0]*R))+'#'*w
 F=g.find;q=v={F('S')};e=F('E');d=0
 while q and{e}-q:
  v|=q;q={p+x for p in q for x in(1,-1,w,-w)if g[p+x]>'#'}-v;d+=1
 print(d*(e in q)or-1,file=o)
