import sys
input = sys.stdin.readline

n= int(input())

arr = []
for _ in range(n) :
    cmd = input().split()
    cnt = 0

    if cmd[0] == "add" :
        for i in range(len(arr)) :
            if int(cmd[1]) == arr[i] :
                cnt += 1
        if cnt < 1 :
            arr.append(int(cmd[1]))
    elif cmd[0] == 'remove' :
        for i in range(len(arr)) :
            if int(cmd[1]) == arr[i] :
                cnt += 1
        if cnt >= 1 :
            arr.remove(int(cmd[1]))
            cnt = 0
    elif cmd[0] == 'check' :
        for i in range(len(arr)) :
            if int(cmd[1]) == arr[i] :
                cnt += 1
        if cnt >= 1 :
            print(1)
            cnt = 0
        else :
            print(0)
    elif cmd[0] == 'toggle' :
        for i in range(len(arr)) :
            if int(cmd[1]) == arr[i] :
                cnt += 1
        if cnt >= 1 :
            arr.remove(int(cmd[1]))
            cnt = 0
        else :
            arr.append(int(cmd[1]))
    elif cmd[0] == 'all' :
        arr = []
        for i in range(1,21):
                arr.append(i)
    elif cmd[0] == 'empty':
        arr = []