import sys
import heapq as hq
input = sys.stdin.readline

n, k = map(int,input().split())

jewel = []
for i in range(n) :
  a,b = map(int,input().split())
  jewel.append([a,b])
jewel.sort()

bag = []
for i in range(k) :
  bag.append(int(input()))
bag.sort()

ans = 0
can = []
j = 0


for i in range(k):
  while j < n and bag[i] >= jewel[j][0] :
    hq.heappush(can,-jewel[j][1])
    j += 1

  if len(can) > 0:
    ans += -hq.heappop(can)
print(ans)
