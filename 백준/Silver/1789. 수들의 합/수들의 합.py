import sys

input = sys.stdin.readline

S = int(input())
i = 1
while True:
    if i * (i + 1) <= 2 * S:
        i += 1
    else:
        break
print(i - 1)
