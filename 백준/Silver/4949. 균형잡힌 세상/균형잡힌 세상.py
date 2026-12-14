import sys
#from collections import deque
input = sys.stdin.readline

while True :

  n = input()
  arr = []
  if n[0] == "." :
    break

  for i in range(len(n)) :
    #print(arr)
    if n[i] == "(" :
      arr.append(n[i])
    elif n[i] == "[" :
      arr.append(n[i])
    elif n[i] == ")" :
      if len(arr) < 1: 
        print("no")
        break
      elif arr.pop() == "(":
        continue
      else :
        print("no")
        break
    elif n[i] == "]" :
      if len(arr) < 1: 
              print("no")
              break
      elif arr.pop() == "[" :
        continue
      else :
        print("no")
        break
    elif n[i] == "." and len(arr) > 0:
      print("no")
    elif n[i] == "." and len(arr) < 1:
      print("yes")
