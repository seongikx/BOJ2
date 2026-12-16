import sys
import heapq as hq
input = sys.stdin.readline

t = int(input())

for i in range(t) :

  n = []
  m = int(input())
  if m > 10 :
    for i in range(m//10+1) :
      n.extend(map(int,input().split()))
  else :
    n = list(map(int,input().split()))
  #hq.heapify(n)

  a = []
  res = []
  for j in range(m) :
    a.append(n[j])
    a.sort()
    if (j+1) % 2 == 1:
      res.append(a[(j//2+1)-1])
  if len(res) > 10 :
    print(len(res))
    for i in range(0,len(res),10) :
      print(*res[i:i+10])
  else :
    print(len(res))
    print(*res)
      
