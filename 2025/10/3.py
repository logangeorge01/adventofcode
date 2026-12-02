
a, b, c = [], [], []

with open('input.txt') as f:
    for l in f:
        ll = l.strip().split(' ')
        a.append([0 if i=='.' else 1 for i in ll[0][1:-1]])
        b.append([[int(j) for j in i[1:-1].split(',')] for i in ll[1:-1]])
        c.append([int(i) for i in ll[-1][1:-1].split(',')])

def recur(d, t):
    global gmin
    if t == gmin:
        #print('rejected')
        return 1000
    if tuple(d) in cache:
        #print(d)
        #if cache[tuple(d)] + t < gmin: print(cache[tuple(d)] + t)
        gmin = min(gmin, cache[tuple(d)] + t)
        #print('gmin1', gmin)
        return cache[tuple(d)] + t
    
    #f = True
    if d == c[i]:
        #print('d', d, 'gmin', gmin, 't', t)
        gmin = min(gmin, t)
        #print('gmin2', gmin)
        return t
    for di in range(len(d)):
        #if d[di] == si: return
        if d[di] > c[i][di]:
            #print(d)
            return 1000
        #if d[di] != c[i][di]: f = False
    #if f:
    #    gmin = min(gmin, t)
    #    return
    asdf = 1000
    for bb in b[i]:
        dd = [ddd for ddd in d]
        for bbb in bb:
            dd[bbb]+=1
        asdf = min(asdf, recur(dd, t+1))
    cache[tuple(d)] = asdf - t
    return asdf

su = 0
for i in range(len(c)):
    print(i, '/', len(c)-1)
    #s, x = 0, 1
    #s = 0
    x = 1
    while True:
        print(x)
        gmin = x
    #cache = set()
        cache = dict()
        recur([0]*len(c[i]), 0)
    #print(gmin)
        if gmin < x: break
    #s = gmin
        x += 1
    #su += s
    #print(gmin)
    su += gmin

print(su)

