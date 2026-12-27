import sys

input = sys.stdin.readline

N = int(input())
s = []

for _ in range(N):
    a = input().split()
    if a[0] == "push":
        s.append(int(a[-1]))
    elif a[0] == "top":
        if len(s) == 0:
            print(-1)
        else:
            print(int(s[-1]))
    elif a[0] == "size":
        print(len(s))
    elif a[0] == "empty":
        if len(s) == 0:
            print(1)
        else:
            print(0)
    elif a[0] == "pop":
        if len(s) == 0:
            print(-1)
        else:
            print(s.pop())
