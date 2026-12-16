import sys
from collections import deque
import heapq as hq
input = sys.stdin.readline

n = int(input())
a = []
arr = sorted(list(map(int, input().split())),reverse=True)

for i in range(1,n) :
  a = list(map(int, input().split()))
  for j in range (n):
    arr.append(a[j])
  arr = sorted(arr,reverse=True)[:n]
print(arr[-1])
