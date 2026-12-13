import bisect,glob
a=map(int,open(f:=glob.glob('/input/*')[0]).read().split()[1:])
w=open('/output/'+f[7:-2]+'out','w').write
for n in a:
 t=[]
 for x in map(next,[a]*n):i=bisect.bisect_left(t,x);t[i:i+1]=x,
 w(f'{len(t)}\n')