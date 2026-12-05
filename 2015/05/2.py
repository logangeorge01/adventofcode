

n = []

with open('input.txt') as f:
    for l in f:
        n.append(l.strip())


s = 0
for nn in n:
    good = False
    for i in range(len(nn)-1):
        if nn.count(nn[i:i+2]) > 1: good = True; break
    if not good: continue
    for i in range(len(nn)-2):
        t = nn[i:i+3]
        if t[0]==t[2]: s += 1; break

print(s)

