n , b = map(int , input().split())
digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
answer = ""

while n > 0 :
  answer = answer + digits[n % b]
  n = n // b

print(answer[::-1])