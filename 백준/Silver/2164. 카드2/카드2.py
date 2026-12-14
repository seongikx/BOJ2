from collections import deque

n = int(input())
dq = deque()
for i in range(1,n+1) :
  dq.append(i)

res = []
for i in range(n) :
  res.append(dq.popleft())
  dq.rotate(-1)
print(res[-1])