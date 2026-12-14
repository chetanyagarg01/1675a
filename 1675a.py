t=int(input())
for i in range(t):
    a,b,c,x,y=map(int,input().split())
    d = max(x-a, 0)
    e = max(y-b, 0)
    if d+e<=c:
        print("YES")
    else:
        print("NO")

    
