
with open('input.txt') as f:
    s = f.read().strip()


x1, y1 = 0, 0
x2, y2 = 0, 0

se = set([(0, 0)])

for ind, i in enumerate(s):
    if ind % 2 == 0:
        if i=='>': x1+=1
        elif i=='<': x1-=1
        elif i=='^': y1+=1
        elif i=='v': y1-=1
        se.add((x1, y1))
    else:
        if i=='>': x2+=1
        elif i=='<': x2-=1
        elif i=='^': y2+=1
        elif i=='v': y2-=1
        se.add((x2, y2))

print(len(se))


