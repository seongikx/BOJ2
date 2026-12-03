import sys

input = sys.stdin.readline

n, m = map(int ,input().split())

res = []
for i in range(n) :
  res.append(i+1)

#print(res)

for i in range(m) :
  a , b = map(int , input().split())
  a = a-1
  res[a:b] = res[a:b][::-1]
print(*res)
