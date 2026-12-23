t=int(input())
for i in range(t):
    l=int(input())
    arr=list(map(int,input().split()))
    arr.sort()
    f=0
    for j in range(len(arr)):
        if j==0:
            num=arr[j]
            c=1
            continue
        if num==arr[j]:
            continue
        if num+1==arr[j]:
            c+=1
            num=arr[j]
        else:
            f=max(f,c)
            c=1
            num=arr[j]
    f=max(f,c)
    print(f)