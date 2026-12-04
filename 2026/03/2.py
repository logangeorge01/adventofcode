s = set()

c = 0
with open('input.txt') as f:
    for l in f:
        ll = l.strip()
        for i, v in enumerate(ll):
            if v == '#':
                s.add((c, i))
        c += 1

l = list(s)

ret = 0
for i in range(len(l)):
    for j in range(len(l)):
        x1, y1 = l[i]
        x2, y2 = l[j]
        if l[i] == l[j] or x1 > x2 or y1 <= y2: continue
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        p3 = (x1 + dy, y1 + dx)
        p4 = (x2 + dy, y2 + dx)
        if p3 in s and p4 in s: ret += 1

print(ret)
