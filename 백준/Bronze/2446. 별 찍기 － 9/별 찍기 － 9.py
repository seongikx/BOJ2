n = int(input())

# 공백과 별을 출력
# 별은 제일 첫줄부터 n , n+2 , (n+2) +2 , ...
# 2*(i-1)
for i in range (n,0,-1) :
  print(" "*(n-i) + "*" + "*" * (2*(i-1)))

for j in range (2,n+1) :
  print(" "*(n-j) + "*" + "*" * (2*(j-1)))