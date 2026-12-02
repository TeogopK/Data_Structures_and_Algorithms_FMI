# https://www.hackerrank.com/contests/sda-2021-2022-test5-8dec/challenges/challenge-3157/problem

from collections import defaultdict

n = int(input())

d = defaultdict(int)

for _ in range(n):
    num = input()
    d[num] += 1

s = 0

for num, count in d.items():
    if count % 2 == 1:
        s += int(num) * count

print(s)
