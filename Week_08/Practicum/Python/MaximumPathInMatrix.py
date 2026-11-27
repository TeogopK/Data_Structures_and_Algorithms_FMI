# https://www.hackerrank.com/contests/sda-2022-2023-test7-123-43/challenges/1-454/problem

n = int(input())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))

k = int(input())
diag = set()
for _ in range(k):
    x, y = map(int, input().split())
    diag.add((x, y))

NEG = float("-inf")
prev = [NEG] * n  # dp на предишния ред
for i in range(n):
    cur = [NEG] * n  # dp на текущия ред
    for j in range(n):
        if i == 0 and j == 0:
            cur[0] = a[0][0]
            continue
        best = prev[j]  # отгоре
        if j > 0 and cur[j - 1] > best:  # отляво
            best = cur[j - 1]
        if i > 0 and j > 0 and (i, j) in diag and prev[j - 1] > best:  # диагонал
            best = prev[j - 1]
        cur[j] = best + a[i][j]
    prev = cur

print(prev[n - 1])
