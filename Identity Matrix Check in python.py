n=int(input())
a=[list(map(int,input().split())) for _ in range(n)]
ok=all(a[i][j]==(1 if i==j else 0) for i in range(n) for j in range(n))
print(ok)
