n, k = map(int, input().split())

circle = []
for i in range(n) :
  circle.append(i+1)

#print(circle)

cnt = 1
index = 0
ans = []
while len(circle) > 0 :
  #print(cnt , index)
  if index >= n :
    index = 0

  if cnt == k :
    ans.append(circle.pop(index))
    cnt = 1
    n = n - 1
    index = index - 1
  else : 
    cnt = cnt + 1

  index = index + 1

#print(ans)
final = "<"
for j in range(len(ans)) :
   
  if(j == len(ans)-1) :
    final = final +""+str(ans[j])+ ">"
  else:
    final = final +""+str(ans[j])+", "
print(final)