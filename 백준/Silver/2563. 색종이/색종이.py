import sys

input = sys.stdin.readline

n = int(input())

#색종이 수는 100 이하 , 색종이는 가로세로 10 10 정사각형
#색종이수 - 겹치는 부분 넓이

# 3,7 -> 3 , 13 || 7, 17 
# 15,7 -> 15 , 25 || 7 , 17 겹치지않음 (가로가 3, 15 니까)
# 5 ,2 -> 5 , 15 || 2 , 12 겹침 5~13 / 7~12 까지 겹침

## 겹치는 부분은 빼되 , 1개는 남겨야하고
# 만약에 여러개 겹치면 1개빼고 나머지 빼야하긴함

#한개씩 넣으면서 확인해야함 
#수정 1x1 배열로 boolean으로 판별 -> 3중 4중중첩 대비 

paper = []
res = 0

for i in range(n):
  a, b = map(int, input().split())
  paper.append([a,b])

board = [[False] * 100 for _ in range(100)]
#print(board)
# 3 , 7 || 3 ~ 13 7 ~ 13

for i in range(n) :
  for x in range(paper[i][0],paper[i][0]+10) :
    for y in range(paper[i][1],paper[i][1]+10):
      board[x][y] = True

for i in range(100):
  res = res + sum(board[i])
print(res)