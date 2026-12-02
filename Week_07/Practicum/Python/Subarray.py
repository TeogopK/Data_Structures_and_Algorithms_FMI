# https://www.hackerrank.com/contests/exam-2020-02-06-sda/challenges/challenge-2854/problem

n = int(input())
nums = input().split()

last_seen = {}  # number -> last index where it was seen
start = 0  # start of the current window with distinct numbers
best = 0

for i, num in enumerate(nums):
    if num in last_seen and last_seen[num] >= start:
        start = last_seen[num] + 1

    last_seen[num] = i
    best = max(best, i - start + 1)

print(best)
