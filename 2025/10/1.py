
a, b, c = [], [], []

with open('input.txt') as f:
    for l in f:
        ll = l.strip().split(' ')
        a.append([0 if i=='.' else 1 for i in ll[0][1:-1]])
        b.append([[int(j) for j in i[1:-1].split(',')] for i in ll[1:-1]])
        c.append([int(i) for i in ll[-1][1:-1].split(',')])

def recur(d, t):
    global gmin
    if t == gmin: return
    if tuple(d) in cache:
        return
    
    f = True
    for di in range(len(d)):
        if d[di] == si: return
        if d[di] % 2 != a[i][di]: f = False
    if f:
        gmin = min(gmin, t)
        return
    for bb in b[i]:
        dd = [ddd for ddd in d]
        for bbb in bb:
            dd[bbb]+=1
        recur(dd, t+1)
    cache.add(tuple(d))

su = 0
for i in range(len(a)):
    print(i, '/', len(a)-1)
    s, si = 0, 1
    while True:
        gmin = 100
        cache = set()
        recur([0]*len(a[i]), 0)
        if s == gmin and s < 100: break
        s = gmin
        si += 1
    su += s

print(su)

