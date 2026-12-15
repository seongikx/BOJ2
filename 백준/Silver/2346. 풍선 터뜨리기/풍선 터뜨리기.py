import sys
from collections import deque
input = sys.stdin.readline

n = int(input())
tmp = list(map(int, input().split()))
arr = []
for i in range(n) :
  arr.append([i+1,tmp[i]])
dq = deque(arr)

res = []
for i in range(n) :
  target = dq[0][1]
  if target > 0 :
    target -= 1
  #else :
    #target += 1
  res.append(dq[0][0])
  dq.popleft()
  #print(dq)
  dq.rotate(-target)
  #print(dq)

print(*res)


# 1 2 3 4 5
# X 2 3 O 5
# X 2 3 X 5