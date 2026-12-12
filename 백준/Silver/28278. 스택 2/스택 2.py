import sys
input = sys.stdin.readline

n = int(input())
stack = []

for i in range(n) :
  com = input()
  if com[0] == '1' :
    x, y = map(int, com.split())
  else :
    x = int(com)

  #1 정수 x를 스택에 삽입
  if x == 1:
    stack.append(y)

  #2 스택 정수 있으면 맨위 정수 빼고 출력 없으면 -1
  if x == 2:
    if len(stack) > 0:
      print(stack.pop())
    else :
      print("-1")
  #3 스택 정수 개수 
  if x == 3:
    print(len(stack))

  #4 스택이 비어있으면 1, 아니면 0
  if x ==4 :
    if len(stack) > 0:
      print("0")
    else :
      print("1")

  #5 스택에 정수가 있다면 맨위 정수 출력 없다면 -1
  if x == 5:
    if len(stack) > 0:
      print(stack[-1])
    else :
      print("-1")
