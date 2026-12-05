import random

p = (
    0.50, 3.14, 5.56, 7.51, 13.37, 
    20.38, 42.42, 50.00, 77.77, 100.00
)

def pulls(x):
    s = False
    for i in range(x):
        item = random.random()

        if item * 100 <= p[i]:
            s = True
            break

    return s

def rate(x, s):
    success = []
    for _ in range(1000):
        prob = pulls(x)
        success.append(prob)

    print(success.count(s)/1000 * 100)

rate(5, True)
rate(7, True)
rate(9, False)