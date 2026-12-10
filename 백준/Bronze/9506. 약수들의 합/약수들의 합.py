import sys
input = sys.stdin.readline


while True :
  n = int(input())

  if(n == -1) :
    break

  di = []
  for i in range(1,n) :
    if n%i == 0 :
      di.append(i)

  if sum(di) == n :
    print(str(n) + " = " + " + ".join(map(str,di)))
  else :
    print(str(n)+" is NOT perfect.")