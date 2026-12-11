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

for i in range(1, n + 1):
    if i == n or num[i] != num[i-1]:
      if mode_cnt < cnt:
          mode_cnt = cnt
          mode = [num[i-1]]
      elif mode_cnt == cnt:
          mode.append(num[i-1])
      cnt = 1
    else:
        cnt += 1
if(len(mode) > 1) :
  print(mode[1])
else :
  print(mode[0])

#범위
print(num[-1] - num[0])