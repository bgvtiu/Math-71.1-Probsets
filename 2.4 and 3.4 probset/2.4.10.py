from itertools import product

str = int(input())
intel = int(input())

total = 0
hits = 0
for d in product(range(1, 7), repeat=4):
    for r in product(range(1, 13), repeat=3):
        total += 1
        if sum(d) + str > max(r) + intel:
            hits += 1

print(f"{hits/total:.16f}")