import sys
from collections import deque
input = sys.stdin.readline

# 삽입 y 
# 큐면 x y -> x pop (swap)
# 스택 x y -> y pop 삽입X

#2-> 1 2 3 4
#    0 1 1 0
#    2 2 3 1 -> 4
# 
# 2-> [1,4]     

n = int(input())
ds = list(map(int, input().split()))
num = list(map(int, input().split()))
t = int(input())
c = list(map(int,input().split()))

arr = []
for i in range(len(ds)) :
  if(ds[i] == 0):
    arr.append(num[i])
dq = deque(reversed(arr))
res = []
for i in range(t) :
  dq.append(c[i])
  res.append(dq.popleft())

print(*res)
  

