
# 1 лягушка
def f1(n):
    if n < 1:
        return 0
    d = [0] * (n + 1)
    d[1] = 1
    if n >= 2:
        d[2] = 1
    for i in range(3, n + 1):
        d[i] = d[i - 1] + d[i - 2] + d[i - 3]
    return d[n]


print("1. Лягушка, маршрутов до камня 5:", f1(5))


# 2 матрица
def f2(g):
    m = len(g)
    n = len(g[0])
    d = [[0] * n for _ in range(m)]
    d[0][0] = g[0][0]
    for j in range(1, n):
        d[0][j] = d[0][j - 1] + g[0][j]
    for i in range(1, m):
        d[i][0] = d[i - 1][0] + g[i][0]
    for i in range(1, m):
        for j in range(1, n):
            d[i][j] = g[i][j] + min(d[i - 1][j], d[i][j - 1])
    return d[m - 1][n - 1]


g = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
print("2. Матрица, мин сумма пути:", f2(g))


# 3 монеты
def f3(p, s):
    b = 999999
    d = [b] * (s + 1)
    d[0] = 0
    for x in range(1, s + 1):
        for c in p:
            if x >= c and d[x - c] < b:
                if d[x - c] + 1 < d[x]:
                    d[x] = d[x - c] + 1
    if d[s] == b:
        return -1
    return d[s]


p = [1, 2, 5]
print("3. Монеты, мин суммы 11:", f3(p, 11))


# 4 lis
def f4(a):
    n = len(a)
    if n == 0:
        return 0
    d = [1] * n
    r = 1
    for i in range(n):
        for j in range(i):
            if a[j] < a[i] and d[j] + 1 > d[i]:
                d[i] = d[j] + 1
        if d[i] > r:
            r = d[i]
    return r


a = [10, 9, 2, 5, 3, 7, 101, 18]
print("4. LIS, длина:", f4(a))


# 5 рюкзак
def f5(w, v, k):
    d = [0] * (k + 1)
    for i in range(len(w)):
        for u in range(k, w[i] - 1, -1):
            if d[u - w[i]] + v[i] > d[u]:
                d[u] = d[u - w[i]] + v[i]
    return d[k]


w = [2, 3, 4, 5]
v = [3, 4, 5, 6]
print("5. Рюкзак, макс ценность:", f5(w, v, 8))
