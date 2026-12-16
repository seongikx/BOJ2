import sys
import heapq as hq
input = sys.stdin.readline

n = int(input())
a = []

for i in range(n) :
  x = int(input())

  if x == 0:
    if len(a) > 0 :
      absnum , num = map(int, hq.heappop(a))
      print(num)
    else :
      print(0)
  else :
    hq.heappush(a, (abs(x),x))
