import glob,bisect
a=glob.glob('/input/*')[0]
v=map(int,open(a).read().split())
w=open('/output/'+a[7:-2]+'out','w').write
for _ in[0]*next(v):
 d=[]
 for _ in[0]*next(v):
  x=next(v)
  d[(j:=bisect.bisect_left(d,x)):j+1]=[x]
 w(f"{len(d)}\n")
