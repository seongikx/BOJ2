import sys
input = sys.stdin.readline

while True :
  text = input()
  if text == "" :
    break
  text = text.rstrip("\n")
  low = 0
  up = 0
  num = 0
  space = 0 

  for c in text :

    if c.islower() :
      low += 1
    elif c.isupper() :
      up += 1
    elif c.isdigit() :
      num +=1
    elif c.isspace() :
      space += 1

  print(low,up,num,space)