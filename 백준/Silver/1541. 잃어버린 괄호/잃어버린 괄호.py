import sys
input = sys.stdin.readline

k = input()
ar2 = list(map(int, k.replace("-","+").split("+")))
tmp = ar2[0]
sign = 0
cnt = 1
  
for i in range(len(k)-1) :
   if k[i] == "-" : 
    sign = 1
    tmp -= ar2[cnt]
    cnt += 1
   elif k[i] == "+" :
    if sign == 1 :
      tmp -= ar2[cnt]
    else :
      tmp += ar2[cnt]
    cnt +=1      

print(tmp)