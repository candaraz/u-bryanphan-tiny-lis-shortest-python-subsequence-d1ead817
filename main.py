import bisect,glob
a=glob.glob('/input/*')[0]
v=map(int,open(a).read().split())
w=open('/output/'+a[7:-2]+'out','w')
for _ in[0]*next(v):
 d=[]
 for _ in[0]*next(v):x=next(v);d[bisect.bisect_left(d,x):bisect.bisect_left(d,x)+1]=[x]
 print(len(d),file=w)
