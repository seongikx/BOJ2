import sys
input = sys.stdin.readline

n, k = map(int , input().split())
score = list(map(int, input().split()))

score.sort()
score = score[::-1]
print(score[k-1])