import sys
input = sys.stdin.readline

n = int(input())
stu = list(map(int, input().split()))
wait = []
line = []
pas = 1 
i = 0
while pas <= n :
  #print(pas, wait, i )
  if(i < len(stu) and stu[i] == pas) :
    pas += 1
    i += 1
  elif wait and wait[-1] == pas :
    wait.pop()
    pas += 1
  elif i < len(stu)-1 :
    wait.append(stu[i])
    i+=1
  elif wait and wait[-1] != pas :
    print("Sad")
    break

#print(wait)
if(len(wait) < 1) :
  print("Nice")

