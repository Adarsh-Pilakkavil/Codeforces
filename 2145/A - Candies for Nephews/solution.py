def foo():
    t=int(input())
    while t>0:
        y=int(input())
        k=3-(y%3)
        if k==3:
            print(0)
        else:
            print(k)
        t-=1
foo()