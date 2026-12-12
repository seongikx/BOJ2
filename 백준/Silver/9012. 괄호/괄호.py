import sys
input = sys.stdin.readline

t = int(input())


for _ in range(t) :
  s = input()
  stack = []
  vps = True

  for i in range(len(s)) :
    
    if s[i] == "(" :
      stack.append(s[i])
    elif s[i] == ")" :
      if stack :
        stack.pop()
      else :
        vps = False
        break
  
  if vps == True and len(stack) == 0 :
    print("YES")
  else :
    print("NO")
    