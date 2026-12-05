def levenshtein(a: str, b: str) -> int:
    _as = a.split()
    bs = b.split()
    matrix = [[0] * ( len(_as) + 1 ) for _ in range( len(bs) + 1 )]
    for i in range(len(_as) + 1):
        for j in range(len(bs) + 1):
            if i == 0 and j == 0:  # мы в левом верхнем углу
                matrix[0][0] = 0
            elif i == 0:  # мы сверху
                matrix[i][0] = matrix[i-1][0] + 1
            elif j == 0:  # мы с левого края
                matrix[0][j] = matrix[0][j-1] + 1
            elif _as[i-1] == bs[j-1]:
                matrix[i][j] = matrix[i-1][j-1]
            else:
                c1 = matrix[i-1][j-1]
                c2 = matrix[i][j-1]
                c3 = matrix[i-1][j]
                matrix[i][j] = min(c1, c2, c3) + 1
    return matrix[-1][-1]