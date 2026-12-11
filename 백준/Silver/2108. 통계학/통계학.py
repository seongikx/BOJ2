import sys
input = sys.stdin.readline

n = int(input())
num = []

for i in range(n) :
  num.append(int(input()))

num.sort()

#산술평균
print(int(round(sum(num)/n,0)))

#중앙값
median = 0
if n % 2 == 0 :
  median = (num[n//2 - 1] + num[n//2] )/ 2
else :
  median = (num[n//2])
print(median) 

#최빈값
mode = []
mode_cnt = 0
cnt = 1

if n == 1 :
  print(num[0])
else :
  for i in range(n-1): 
    if num[i] == num[i+1] :
      cnt = cnt + 1
      if i == n-2:
        if mode_cnt < cnt :
          mode.clear()
          mode_cnt = cnt
          mode.append(num[i])
        elif mode_cnt == cnt :
          mode.append(num[i])
          cnt = 1
    else :
      if mode_cnt < cnt :
        mode.clear()
        mode_cnt = cnt
        mode.append(num[i])
        cnt = 1
      elif mode_cnt == cnt :
        mode.append(num[i])
        cnt = 1
      elif mode_cnt > cnt :
        cnt = 1
  if(len(mode) > 1) :
    print(mode[1])
  elif mode_cnt < cnt :
    print(num[n-1])
  else :
    print(mode[0])

#범위
print(num[n-1] - num[0])