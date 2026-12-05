# Найдите самую длинную подстроку-палиндром. Шаблон уже переводит строку
# в вид с разделителями «#», чтобы чётные и нечётные центры искались одним
# проходом, и заводит массив self.radii той же длины.
# Допишите build. Для каждого центра i:
# радиус self.radii[i] — сколько символов преобразованной строки можно
# отступить от i в одну сторону, не считая сам центр;
# если центр ещё внутри уже раскрытого палиндрома, начните радиус с зеркала
# и не перешагивайте текущую правую границу;
# дальше расширяйте центр, пока символы слева и справа совпадают.
# longest_palindrome возвращает подстроку исходной строки, без «#».
# Если палиндромов одной длины несколько, верните тот, что начинается раньше.
# abacaba
# [0 1 0 3 0 1 0]
# 01234
# aba
# #a#b#a#
# [0 1 0 3 0 1 0]

# #a#b#a#b#c#
# 

# c = 3, r = 6, i = 5

# abacabax
# #a#b#a#c#a#b#a#x#

class Manacher:
    def __init__(self, s: str) -> None:
        self.s = s
        self.t = "#" + "#".join(s) + "#"
        self.radii = [0] * len(self.t)

    def build(self) -> None:
        n = len(self.s)
        center = 0
        right = 0

        for i in range(n):
            if i == 0 :
                continue

            if i <= right:
                self.radii[i] = min(right - i, self.radii[2 * center - i])
                
            while (i + self.raddi[i] + 1 < n and 
                i - self.radii[i] - 1 >= 0 and
                self.s[i-self.radii[i]] == self.s[i + self.radii[i]]):
                    self.radii[i] += 1

            if i + self.radii[i] > right:
                right = i + self.radii[i]
                center = i

        best_c = 0
        best_r = 0
        for c, r in enumerate(self.radii):
            if r > best_r:
                best_r = r
                best_c = c

        start = (best_c - best_r) // 2
        return self.s[start : start + best_r]

    def longest_palindrome(self) -> str:
        raise NotImplementedError