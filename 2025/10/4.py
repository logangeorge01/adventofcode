
a, b, c = [], [], []

with open('input.txt') as f:
    for l in f:
        ll = l.strip().split(' ')
        a.append([0 if i=='.' else 1 for i in ll[0][1:-1]])
        b.append([[int(j) for j in i[1:-1].split(',')] for i in ll[1:-1]])
        c.append([int(i) for i in ll[-1][1:-1].split(',')])

def recur(d, bi, i):
    #print(d, i)
    if d[i] < 0: return 10000
    if d[i] == 0:
        if i == len(d)-1: return 0
        return recur(d, bi, i+1)
    o = 1000
    for bb in b[bi]:
        if bb[0] != i: continue
        #print(bb)
        dd = [ddd for ddd in d]
        for bbb in bb: dd[bbb] -= 1
        o = min(o, 1 + recur(dd, bi, i))
    #if o != 1000: print(d, o)
    return o

s = 0
for i in range(len(c)):
    #one = recur([1]*len(c[i]), i, 0)
    ss = recur(c[i], i, 0)
    #ss = recur([ii - min(c[i]) for ii in c[i]], i, 0)
    #print(i, ss+(one*min(c[i])))
    print(i, ss)
    #s += ss+(one*min(c[i]))
    s += ss

print(s)

