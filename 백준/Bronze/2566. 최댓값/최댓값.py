import sys

input = sys.stdin.readline

board = [list(map(int, input().split())) for _ in range(9)]
res = 0
tmp = 0
x = 0
y = 0
for i in range(9) :
  tmp = max(board[i])
  if max(res,tmp) > res :
    res = max(res, tmp)
    x = i 
    y = board[i].index(tmp)

print(res)
print(x+1,y+1)