n, t = [int(x) for x in input().split()]
friends = dict([input().split() for _ in range(n)])

for f in friends.keys():
    friends[f] = int(friends[f])

for _ in range(t):
    l = input().split()

    friends[l[0]] -= int(l[3])
    friends[l[2]] += int(l[3])

paid = True
for money in friends.values():
    if money < 0:
        paid = False
        break

if paid: print("Paid c:")
else: print("Uh-oh :c")