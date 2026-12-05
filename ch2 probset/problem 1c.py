import random

p = (
    0.50, 3.14, 5.56, 7.51, 13.37, 
    20.38, 42.42, 50.00, 77.77, 100.00
)

def pulls():
    fstars = 0
    counter = 0
    for _ in range(100):
        item = random.random()

        if item * 100 <= p[counter]:
            fstars += 1
            counter = 0
        else: counter += 1

    return fstars

total = 0
for _ in range(1000):
    x = pulls()
    total += x

print(f"{total/1000:.0f}")