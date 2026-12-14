#import sys
#input = sys.stdin.readline

tmp = input()
ans = 0
for i in range(len(tmp)) :
  if i > 0 :
    if tmp[i] == tmp[i-1] :
      ans += 5
    else :
      ans += 10
  if i == 0 :
    ans += 10
print(ans)