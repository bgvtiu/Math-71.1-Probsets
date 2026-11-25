n, k = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
b = [sum(a[:k])]

for i in range(n-k):
    b.append(b[i] - a[i] + a[i+k])

print(*b)