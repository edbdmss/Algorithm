import sys

input = sys.stdin.readline

N = int(input())
store = list(map(int, input().split()))
stack = []

for i in store:
    if len(stack) == 0:
        if i == 0:
            stack.append(i)
    else:
        if i == (stack[-1] + 1) % 3:
            stack.append(i)

print(len(stack))
