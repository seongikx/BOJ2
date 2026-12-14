import sys
from collections import deque
input = sys.stdin.readline

n = int(input())
dq = deque([])

for i in range(n) :
  com = input()
  if com[1] == "u" :
    x, y = map(str, com.split())
  else :
    x = com

  #1 push
  if x[1] == "u":
    dq.append(int(y))

  #2 pop
  if x[1] == "o":
    if len(dq) > 0:
      print(dq.popleft())
    else :
      print("-1")
  
  #3 size 
  if x[0] == "s":
    print(len(dq))

  #4 empty
  if x[0] == "e" :
    if len(dq) > 0:
      print("0")
    else :
      print("1")
  
  #5 front
  if x[0] == "f":
    if len(dq) > 0:
      print(dq[0])
    else :
      print("-1")

  #5 back
  if x[0] == "b":
    if len(dq) > 0:
      print(dq[-1])
    else :
      print("-1")
