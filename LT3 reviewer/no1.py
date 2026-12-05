import copy

r, c = [int(x) for x in input().split()]
canvas = [list(input()) for _ in range(r)]
fin = copy.deepcopy(canvas)

def color(x, y, s, o): #s, o: self, other
    start = canvas[x].index(s) + 1
    for j in range(start, y):
        if canvas[x][j] == s:
            break
        elif fin[x][j] == o: 
            fin[x][j] = "P"
        else: 
            fin[x][j] = s

def paint(row, col):
    global canvas, fin
    for i in range(row):
        if canvas[i].count("R") == 2:
            color(i, col, "R", "B")
            break
        
    for i in range(row):
        if canvas[i].count("B") == 2:
            color(i, col, "B", "R")
            break
    canvas = [list(l) for l in zip(*canvas)]  
    fin = [list(l) for l in zip(*fin)]
            
paint(r, c)
paint(c, r)

for row in fin:
    print("".join(row))