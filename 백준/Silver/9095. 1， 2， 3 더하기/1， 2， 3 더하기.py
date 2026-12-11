t = int(input())
num = [1,2,4,7,13,24,44,81,149,274,504]
n = []
for i in range(t) :
  n.append(int(input()))

for j in range(len(n)) :
  print(num[n[j]-1])
