import sys
from collections import deque

input = sys.stdin.readline

N = int(input())
q = deque()

for _ in range(N):
    a = input().split()
    length = len(q)
    if a[0] == "push":
        q.append(int(a[-1]))
    elif a[0] == "pop":
        if length == 0:
            print(-1)
        else:
            print(q.popleft())
    elif a[0] == "size":
        print(length)
    elif a[0] == "empty":
        if length == 0:
            print(1)
        else:
            print(0)
    elif a[0] == "front":
        if length == 0:
            print(-1)
        else:
            print(q[0])
    elif a[0] == "back":
        if length == 0:
            print(-1)
        else:
            print(q[-1])
