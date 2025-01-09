def fib(n):
    cnt = 0
    a,b = 0,1
    while (cnt<n):
        yield a
        cnt+=1
        a,b = b,a+b
    
ctr = fib(5)
for n in ctr:
    print(n)
