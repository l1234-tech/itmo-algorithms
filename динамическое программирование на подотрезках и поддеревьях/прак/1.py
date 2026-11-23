def min_palindrome_deletions(s: str) -> int:
    n = len(s)

    dp = [[0] * n for _ in range(n)]
    # мин кол-во удалений

    for _len in range(2, n + 1):
        for l in range(n - _len + 1):
            r = l + _len - 1

            if s[l] == s[r]:
                dp[l][r] = dp[l + 1][r - 1]
                # уже края совпадают - решаем для подзадачи 
            else:
                dp[l][r] = 1 + min(dp[l + 1][r], dp[l][r - 1])
                # решаем удалить левй или правый 
    if n > 0:
        return dp[0][n - 1]
    else:
        return 0

print(min_palindrome_deletions("abbas"))