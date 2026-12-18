import sys
input = sys.stdin.readline

# 1 1 1 2 2 3 4 5 7 9 

# 1 1 1 2(1+1) 2(1+1) 3(2+1) 4(3+1) 5(4+1) 7(5+2) 9 (7+2) 12(9+3)
# 0 1 2 3      4      5      6      7      8      9       10
#                     4+0    5+1    6+2    7+3    8+4     9+3
#n[i] = n[i-1] [i-5]

t = int(input())

for _ in range(t) :
  n = int(input())
  arr = [1,1,1,2,2]

  if n > 5 :
    for i in range(5,n+1) :

      arr.append(arr[i-1] + arr[i-5])

  print(arr[n-1])
