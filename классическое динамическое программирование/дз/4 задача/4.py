f = open("классическое динамическое программирование/дз/4 задача/input.txt")

n = int(f.readline().strip())
s = list(map(int , f.readline().split()))

dp = [1] * n 

for i in range(n):
    for j in range(i):
        if s[j] < s[i]:
            dp[i] = max(dp[i] , dp[j] + 1)
print(max(dp))