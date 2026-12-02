# https://www.hackerrank.com/contests/sda-2021-2022-test5-8dec/challenges/challenge-3156/problem

from collections import defaultdict

n = int(input())

lst = []
d = defaultdict(int)

for _ in range(n):
    s = input()
    lst.append(s)
    d[s] += 1

print(*[d[s] for s in lst])
