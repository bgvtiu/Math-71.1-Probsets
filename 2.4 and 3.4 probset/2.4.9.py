from itertools import product

intel = int(input())
x = int(input())

total = 0
hits = 0
for d in product(range(1, 13), repeat=3):
    total += 1
    if max(d) + intel >= x:
        hits += 1

print(hits/total)