import sys

input = sys.stdin.readline
X = int(input())

sum = 0
i = 0
while True:
    sum += i
    if sum > X:
        sum -= i
        break
    elif sum == X:
        break
    i += 1

if sum == X:
    pos = i
else:
    pos = X - sum  # 해당 라인에서 순번

if i % 2 != 0:  # 홀수면
    print(f"{i+1-pos}/{pos}")
else:  # 짝수면
    print(f"{pos}/{i+1-pos}")
