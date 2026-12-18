import math

def softmax(values):
    maximum = max(values)

    exps = [math.exp(x - maximum) for x in values]
    total = sum(exps)

    return [x / total for x in exps]

def attention(q, k, v):
    L = len(q)
    d = len(q[0])

    result = []

    for i in range(L):
        scores = []

        # Считаем скалярные произведения Q[i] и K[j]
        for j in range(L):
            dot = sum(q[i][t] * k[j][t] for t in range(d))
            scores.append(dot / math.sqrt(d))

        # Нормализуем оценки
        weights = softmax(scores)

        # Получаем взвешенную сумму строк V
        row = []

        for t in range(d):
            value = sum(weights[j] * v[j][t] for j in range(L))
            row.append(value)

        result.append(row)

    return result