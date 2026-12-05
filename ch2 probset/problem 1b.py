import random

p = (
    0.50, 3.14, 5.56, 7.51, 13.37, 
    20.38, 42.42, 50.00, 77.77, 100.00
)

def pulls(x):
    counter = 0
    for i in range(x):
        item = random.random()
        counter += 1

        if item * 100 <= p[i]:
            break

    return counter

total = 0
for _ in range(1000):
    x = pulls(10)
    total += x

print(f"{total/1000:.0f}")