import sys

input = sys.stdin.readline

n , k= map(int , input().split())
money = []
for i in range(n) :
  money.append(int(input()))

money.sort(reverse=True)
res = 0
for i in range(n) :
    res += k // money[i]
    k = k % money[i]

print(res)