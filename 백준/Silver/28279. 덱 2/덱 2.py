import sys
from collections import deque
input = sys.stdin.readline

n = int(input())
dq = deque([])

for i in range(n) :

  x = list(map(str,input().split()))

  #1 appendleft
  if x[0] == '1':
    dq.appendleft(int(x[1]))
  
  #2 append
  if x[0] == "2":
    dq.append(int(x[1]))

  #3 popleft
  if x[0] == "3":
    if len(dq) > 0:
      print(dq.popleft())
    else :
      print("-1")
  
  #4 pop
  if x[0] == "4":
    if len(dq) > 0:
      print(dq.pop())
    else :
      print("-1")
  
  #5 size 
  if x[0] == "5":
    print(len(dq))

  #6 empty
  if x[0] == "6" :
    if len(dq) > 0:
      print("0")
    else :
      print("1")
  
  #7 front
  if x[0] == "7":
    if len(dq) > 0:
      print(dq[0])
    else :
      print("-1")

  #8 back
  if x[0] == "8":
    if len(dq) > 0:
      print(dq[-1])
    else :
      print("-1")
