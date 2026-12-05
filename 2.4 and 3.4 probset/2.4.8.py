from itertools import product

str = int(input())
x = int(input())

total = 0
hits = 0
for d in product(range(1, 7), repeat=4):
    total += 1
    if sum(d) + str >= x:
        hits += 1

print(hits/total)