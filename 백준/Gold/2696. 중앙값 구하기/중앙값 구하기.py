import sys
import heapq as hq
input = sys.stdin.readline

t = int(input())

for _ in range(t) :
  m = int(input())
  n = []

  for _ in range((m+9) // 10) :
    n.extend(map(int,input().split()))

    left = []
    right = []
    res = []

  for j in range(m) :
    x = n[j]

    if len(left) == len(right) :
      hq.heappush(left,-x)
    else :
      hq.heappush(right,x)

    if right and -left[0] > right[0]:
      a = -hq.heappop(left)
      b = hq.heappop(right)

      hq.heappush(left,-b)
      hq.heappush(right,a)

    if j%2 == 0 :
      res.append(-left[0])

  print(len(res))
  for i in range(0,len(res),10) :
    print(*res[i:i+10])