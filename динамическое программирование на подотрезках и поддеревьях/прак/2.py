def min_monitored_devices(n: int, edges: list[tuple[int, int]]) -> int:
    tree = [[] for _ in range(n)]

    for a, b in edges:
        tree[a].append(b)
        tree[b].append(a)
    parent = [-1] * n
    order = [0]
    # ставим родителей и детей
    for v in order:
        for child in tree[v]:
            if child != parent[v]:
                parent[child] = v
                order.append(child)

    take = [1] * n
    skip = [0] * n
    # считаем мин поставленных прог
    for v in reversed(order):
        for child in tree[v]:
            if child == parent[v]:
                continue

            take[v] += min(take[child], skip[child])
            skip[v] += take[child]

    return min(take[0], skip[0])

n = ...
edges = [(...,...),...]
print(min_monitored_devices(n,edges))