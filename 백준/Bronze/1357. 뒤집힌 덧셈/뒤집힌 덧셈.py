import sys
input = sys.stdin.readline

x,y = map(str , input().split())
x = int(x[::-1])
y = int(y[::-1])
print(int(str(x+y)[::-1]))