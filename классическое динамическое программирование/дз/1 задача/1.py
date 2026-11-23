import sys
from functools import lru_cache

f = open("классическое динамическое программирование/дз/1 задача/input.txt")
n, k, b = map(int, f.readline().split())
if b == 0:
    broken = []
else:
    broken = list(map(int, f.readline().split()))

sys.setrecursionlimit(100000)

MOD = 10**9 + 7

# @lru_cache(None)
# def path(n,  curr):
#     if curr == n:
#         return 1 

#     if curr > n:
#         return 0

#     if curr in broken:
#         return 0 

#     count = 0

#     for i in range(1, k + 1):
#         _next =  curr + i
#         count += path(n, _next)


#     return count % MOD

# print(path(n, 0))

dp = [0] * (n + 1)

dp[0] = 1

for curr in range(1, n + 1):
    if curr in broken:
        continue

    for i in range(1, k + 1):
        if curr - i >= 0:
            dp[curr] += dp[curr - i]

    dp[curr] %= MOD

print(dp[n])