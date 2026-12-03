import sys

input = sys.stdin.readline

n = int(input())

human = []
rank = []

for i in range(n):
  a, b = map(int, input().split())
  human.append([a,b])

for i in range(n) :
  rank.append(1)

# 덩치 x,y p,q 일때 x>p y>q이여야 덩치크다고 판별 아니면 동일
# 자신보다 덩치 큰사람이 k명이면 자신은 k+1

for i in range(n) :
  for j in range(n) :
   # if(j+1 <= n):
    if (human[j][0] > human[i][0]) & (human[j][1] > human[i][1]) :
      rank[i] = rank[i] + 1

#print(human)
print(*rank)


