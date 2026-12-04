
n = []

with open('input.txt') as f:
    for l in f:
        n.append(l.strip())

s = 0

for nn in n:
    m = 1
    while True:
        works = True
        for i in range(m):
            if len(list(filter(lambda x:x!='?', set(nn[i::m])))) > 1: works = False; break
        if works: s += m; break
        m += 1

print(s)

