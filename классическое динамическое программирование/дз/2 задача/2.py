import sys

input = sys.stdin.readline

rows, columns = map(int, input().split())

dp = [None] * columns

for i in range(rows):
    line = input().split()

    for j in range(columns):
        if line[j] == '#':
            dp[j] = None
            continue

        value = int(line[j])

        if i == 0 and j == 0:
            dp[j] = value
            continue

        up = dp[j]

        if j > 0:
            left = dp[j - 1]
        else:
            left = None

        if up is None and left is None:
            dp[j] = None
        elif up is None:
            dp[j] = left + value
        elif left is None:
            dp[j] = up + value
        else:
            dp[j] = max(up, left) + value

if dp[columns - 1] is None:
    print("IMPOSSIBLE")
else:
    print(dp[columns - 1])