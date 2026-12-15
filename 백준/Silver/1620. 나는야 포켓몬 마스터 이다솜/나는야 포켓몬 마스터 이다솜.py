import sys
input = sys.stdin.readline

n, m = map(int, input().split())
arr = []
dic = {}

for i in range(n) :
  name = input().rstrip('\n')
  arr.append([i+1,name])
  dic[name] = i+1

for j in range(m) :
  x = input().rstrip('\n')
  if x.isdigit() :
    print(arr[int(x)-1][1])
  if x.isalpha() :
    print(dic[x])