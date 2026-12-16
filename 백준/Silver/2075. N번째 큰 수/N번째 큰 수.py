import sys
import heapq as hq
input = sys.stdin.readline

n = int(input())

a = list(map(int,input().split()))
hq.heapify(a)

for i in range(n-1) :
  for j in map(int,input().split()):
    if j > a[0] :
      hq.heapreplace(a, j)
print(a[0])
