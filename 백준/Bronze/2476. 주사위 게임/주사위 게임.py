import sys
input = sys.stdin.readline

n = int(input())
res = []

for i in range(n) :
  x,y,z = map(int, input().split())

  if x==y and y==z :
    res.append(10000+x*1000)
  elif x==y :
    res.append(1000+x*100)
  elif y==z :
    res.append(1000+y*100)
  elif x==z :
    res.append(1000+x*100)
  elif x!=y and y!=z and x!=z :
    res.append(max(x,y,z) * 100)

print(max(res))