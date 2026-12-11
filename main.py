import glob,bisect
g=glob.glob('/input/*')[0]
i=map(int,open(g).read().split())
o=open('/output/'+g[7:-2]+'out','w')
for _ in[0]*next(i):
 t=[]
 for _ in[0]*next(i):y=next(i);t[bisect.bisect_left(t,y):bisect.bisect_left(t,y)+1]=[y]
 print(len(t),file=o)
