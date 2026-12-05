
with open('input.txt') as f:
    s = f.read().strip()


x, y = 0, 0

se = set()

for i in s:
    se.add((x, y))
    if i=='>': x+=1
    elif i=='<': x-=1
    elif i=='^': y+=1
    elif i=='v': y-=1

se.add((x, y))

print(len(se))

